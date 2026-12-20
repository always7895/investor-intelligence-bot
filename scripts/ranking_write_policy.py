import sys as _sys_p,pathlib as _pl_p;_sd_p=str(_pl_p.Path(__file__).resolve().parent);_sd_p in _sys_p.path or _sys_p.path.insert(0,_sd_p);import json,os,random,re,time;from contextlib import contextmanager;from datetime import datetime,timezone;from pathlib import Path;import core_primitives as cp;from core_primitives import req as _req,sha256_hex,assert_no_reparse,atomic_write_bytes,parse_utc_iso;CF_req=_req;_as=timezone.utc;_F=re.compile('[A-Z0-9][A-Z0-9.^=-]{0,15}\\Z');_m=re.compile('^\\d{8}T\\d{6}Z-[0-9a-f]{12}$')
def _C(a):_req(isinstance(a,datetime)and a.utcoffset()is not None,'RANKING_CLOCK_INVALID');return a.astimezone(_as)
def _x(a):
 _req(isinstance(b:=a.get('generated_at',a.get('asof_utc')),str),'RANKING_CLOCK_INVALID')
 try:return _C(datetime.fromisoformat(b.replace('Z','+00:00')))
 except ValueError:raise ValueError('RANKING_CLOCK_INVALID')from None
def _g(c):b=c.get('top',c.get('records',c.get('ranked')))if isinstance(c,dict)else None;_req(isinstance(b,list)and 10<=len(b)<=20,'RANKING_TOP_INVALID');a=[r.get('symbol',r.get('ticker'))if isinstance(r,dict)else r for r in b];_req(all(isinstance(s,str)and _F.fullmatch(s)for s in a)and len(set(a))==len(a),'RANKING_TOP_INVALID');return sha256_hex(json.dumps(a,separators=(',',':')).encode('ascii'))
def publication_due(previous,candidate,now):
 now=_C(now);d=_g(candidate);b=_x(candidate);_req(b<=now,'RANKING_CLOCK_FUTURE')
 if previous is None:return 'INITIAL'
 c=_g(previous);a=_x(previous);_req(a<=now and b>=a,'RANKING_CLOCK_FUTURE');return 'CHANGED'if d!=c or('aux_digest'in previous and'aux_digest'in candidate and previous['aux_digest']!=candidate['aux_digest'])else 'HEARTBEAT'if(now-a).total_seconds()>=21600 else 'NO_CHANGE'
_safe_path=lambda path:cp.assert_no_reparse(path,check_file=True,err='RANKING_BUDGET_UNSAFE_PATH')
def _z(e,d):
 if os.name=='nt':a=__import__('msvcrt');os.lseek(e,0,os.SEEK_SET);a.locking(e,a.LK_NBLCK if d else a.LK_UNLCK,1)
 else:b=__import__('fcntl');b.flock(e,b.LOCK_EX|b.LOCK_NB if d else b.LOCK_UN)
@contextmanager
def _locked(path,*,create=True):
 _safe_path(path);c=os.open(str(path),(os.O_CREAT if create else 0)|os.O_RDWR|getattr(os,'O_BINARY',0),384);a=False
 try:
  if os.name=='nt'and create and os.fstat(c).st_size==0:os.write(c,b'0')
  for b in range(7):
   try:_z(c,True);break
   except OSError:
    if b==6:raise
    time.sleep(random.uniform(0.25,1.0)*0.075)
  a=True;yield
 finally:
  if a:_z(c,False)
  os.close(c)
class DailyWriteBudget:
 def __init__(self,path,*,daily_limit=1000,reserve=600):_req(type(daily_limit)is int and type(reserve)is int and 0<=reserve<=daily_limit,'RANKING_BUDGET_LIMIT_INVALID');self.path,self.daily_limit,self.other_products_reserve,self.allowance,self._stopped_day=Path(path),daily_limit,reserve,daily_limit-reserve,None
 def _load(self,day):
  n={'schema':'ranking-kv-budget-v1','day':day,'reserved':0,'stopped':False};_safe_path(self.path)
  try:v=json.loads(cp.read_bounded_bytes(self.path,4096,err='RANKING_BUDGET_INVALID'),object_pairs_hook=cp._no_dup_pairs)
  except FileNotFoundError:return n
  except ValueError:raise ValueError('RANKING_BUDGET_INVALID')from None
  _req(isinstance(v,dict)and set(v)==set(n)and v['schema']==n['schema']and cp.canonical_day(v['day'])and type(v['reserved'])is int and v['reserved']>=0 and type(v['stopped'])is bool and v['day']<=day,'RANKING_BUDGET_INVALID');return n if v['day']<day else v
 _save=lambda self,value:cp.atomic_write_json(self.path,value,ensure_ascii=True,fsync_dir=True)
 def _try_state(self,day,fn):
  try:
   _safe_path(self.path);self.path.parent.mkdir(parents=True,exist_ok=True);_safe_path(a:=self.path.with_name(self.path.name+'.lock'))
   with _locked(a):return fn(self._load(day))
  except(OSError,ValueError,UnicodeError):return False
 def _put(self,v,**k):v.update(k);self._save(v);return True
 def reserve(self,count,now):_req(type(count)is int and count>0,'RANKING_BUDGET_COUNT_INVALID');a=_C(now).date().isoformat();return self._stopped_day!=a and self._try_state(a,lambda v:not(v['stopped']or v['reserved']+count>self.allowance)and self._put(v,reserved=v['reserved']+count))
 def stop_until_reset(self,now):self._stopped_day=a=_C(now).date().isoformat();self._try_state(a,lambda v:self._put(v,stopped=True))
def _e(a):_req(isinstance(a,dict)and set(a)<={'ranking','market'}and all(type(c)is int and c>=0 for c in a.values()),'PUBLICATION_BUDGET_COUNT_INVALID');return{k:a.get(k,0)for k in('ranking','market')}
class PublicationWriteBudget:
 def __init__(self,ranking_path):self.parts={'ranking':DailyWriteBudget(ranking_path),'market':DailyWriteBudget(Path(ranking_path).with_name('market-kv-write-budget.json'),reserve=400)}
 def stop_until_reset(self,now):
  for b in self.parts.values():b.stop_until_reset(now)
class PublicationWriteReservation:
 def __init__(self,budget,counts):_req(any((c:=_e(counts)).values()),'PUBLICATION_BUDGET_COUNT_INVALID');self.budget=budget;self.left={n:v for n,v in c.items()if v};self.day={};self.reserved_by_product={'ranking':0,'market':0};self.attempted={'ranking':0,'market':0};self.selected='ranking'if'ranking'in self.left else'market'
 remaining=property(lambda self:sum(self.left.values()));reserved=property(lambda self:sum(self.reserved_by_product.values()))
 def select(self,product):_req(product in self.left,'PUBLICATION_BUDGET_PRODUCT_INVALID');self.selected=product
 def _auth(self,n,now):
  a=_C(now).date().isoformat();d=self.day.get(n)
  if self.left[n]<=0 or d is not None and a<d:return False
  if a==d:return True
  if not self.budget.parts[n].reserve(self.left[n],now):return False
  self.day[n]=a;self.reserved_by_product[n]+=self.left[n];return True
 authorize=lambda self,now:all(v==0 or self._auth(n,now)for n,v in self.left.items())
 def retire(self,count):_req(type(count)is int and 0<=count<=self.left[self.selected],'RANKING_BUDGET_COUNT_INVALID');self.left[self.selected]-=count
 def launch(self,now):
  if not self.authorize(now)or not self._auth(n:=self.selected,now):return False
  self.left[n]-=1;self.attempted[n]+=1;return True
SecLockBusy=type('SecLockBusy',(ValueError,),{})
@contextmanager
def sec_fair_access(root,*,wait_seconds=None,clock_fn=time.monotonic,sleep_fn=time.sleep):
 c=Path(root)/'data/v342-publication/sec-fair-access.lock';_safe_path(c);c.parent.mkdir(parents=True,exist_ok=True);b=clock_fn()+max(0.0,float(120.0 if wait_seconds is None else wait_seconds))
 while True:
  a=_locked(c)
  try:a.__enter__();break
  except OSError:
   if clock_fn()>=b:raise SecLockBusy('V345_SEC_LOCK_BUSY')from None
   sleep_fn(0.05)
 try:yield
 finally:a.__exit__(None,None,None)
digest=lambda raw:sha256_hex(raw.encode()if isinstance(raw,str)else raw);SEAL_KEY=SEALED_MANIFEST_KEY='v213:snapshot-seal:v1';PIPELINE_KEY='last_successful_pipeline_timestamp';RANKING_KEYS=frozenset({'v213:bottleneck-top20:v3','v213:revenue-guidance-binding:v1'});_w={'market','prices','identity'};encoded=cp.compact_json;stamp=lambda now:now.astimezone(_as).strftime('%Y-%m-%dT%H:%M:%SZ')
def instant(raw):_req(isinstance(raw,str)and(a:=cp.parse_utc_iso(raw)).tzinfo is not None and a.utcoffset().total_seconds()==0,'PRODUCT_CLOCK_INVALID');return a.astimezone(_as)
_M={'v213:quotes:v1','v213:options:v1','v213:options-coverage:v1','v213:taifex-eod:v1',*('v213:options:v2'+s for s in('',':s1',':s2',':s3',':s4'))};product=lambda logical:'identity'if logical.startswith('v213:identity:v2:')else'prices'if logical.startswith('v213:prices:v1:')else'market'if logical in _M else None;_h=lambda a:product(a)is not None or a.startswith(('v213:vm:','v213:13f:','v213:scorecard:','v213:estimates:'))
def _A():from publish_sealed_snapshot import MACRO_KEY,OBJECT_KEYS;return(*OBJECT_KEYS,MACRO_KEY)
def parts(objects,pointer):
 _req(isinstance(h:=pointer.get('run_id'),str)and _m.fullmatch(h),'PRODUCT_RUN_INVALID');n=objects[f'snapshot:{h}:{SEAL_KEY}'];_req(digest(n)==pointer.get('seal_sha256'),'PRODUCT_SEAL_DIGEST');_req((d:=json.loads(n)).get('run_id')==h and isinstance(d.get('objects'),dict),'PRODUCT_SEAL_INVALID');_req((b:='core_run_id'in d)==('ranking_persisted_at'in d)and isinstance(c:=d.get('core_run_id',h),str)and _m.fullmatch(c),'PRODUCT_CORE_METADATA');l=instant(d['generated_at']);o=_A();e=d.get('product_persisted_at',{});_req(instant(d.get('ranking_persisted_at',d['generated_at']))<=l and isinstance(e,dict)and set(e)<=_w and not any(instant(v)>l for v in e.values()),'PRODUCT_CLOCK_INVALID');f={};k={};j={}
 for a,g in d['objects'].items():_req(isinstance(g,dict),'PRODUCT_OBJECT_INVALID');m=f'snapshot:{h if b and a==PIPELINE_KEY else c}:{a}'if a in o else'blob:v1:'+g['sha256'];i=objects[m];_req(digest(i)==g.get('sha256')and len(i.encode())==g.get('utf8_bytes'),'PRODUCT_OBJECT_DIGEST');(f if a in o else k)[a]=i;j[m]=a
 if b:_req(set(objects)==set(j)|{f'snapshot:{h}:{SEAL_KEY}'}and set(f)==set(o),'PRODUCT_OBJECT_NAMESPACE');_req(instant(f[PIPELINE_KEY])==l,'PRODUCT_PIPELINE_CLOCK')
 return{'core':f,'lazy':k,'manifest':d,'pointer':pointer,'core_run_id':c,'physical':j}
_r=lambda a:any(str(k).startswith('v213:options')for k in a or())
def options_restored(candidate,previous):return isinstance(candidate,dict)and _r(candidate.get('lazy'))and isinstance(previous,dict)and cp.try_call(lambda:not _r(parts(previous['objects'],previous['pointer']).get('lazy')),False,(KeyError,TypeError,ValueError))
ps_env=lambda:{k:v for k,v in os.environ.items()if k.upper()!='PSMODULEPATH'}
def write_plan(objects,pointer,ledger,now,attempts=3,reuse_seconds=20*86400):
 j=_A();i=pointer['run_id'];f=f'snapshot:{i}:{SEAL_KEY}';a=parts(objects,pointer)if f in objects else None;h='ranking'if not a or instant(a['manifest'].get('ranking_persisted_at',a['manifest']['generated_at']))==instant(a['manifest']['generated_at'])else'market';e=set();d={}
 for k in objects:
  c=a['physical'].get(k)if a else None;d[k]=h if k==f or c==PIPELINE_KEY else'market'if c and _h(c)else'ranking'
  if c in j and c!=PIPELINE_KEY and a and a['core_run_id']!=i or k.startswith('blob:v1:')and 0<=now.timestamp()-ledger.get(k[8:],0.0)<reuse_seconds:e.add(k)
 d['snapshot:current']=h;g={'ranking':0,'market':0}
 for k,b in d.items():
  if k not in e:g[b]+=attempts
 return{'counts':g,'reused':e,'assignment':d}
CONFIRMED_NAME='.ranking-last-good.json';AMBIGUOUS_NAME='.ranking-pointer-pending.json';_a='v213:bottleneck-top20:v3'
def plain_path(path):assert_no_reparse(p:=Path(os.path.abspath(path)),check_file=False,err='UNSAFE_RANKING_PATH');return p
def ranking_from_objects(objects,pointer):
 _req(isinstance(h:=pointer.get('run_id'),str)and _m.fullmatch(h),'SEALED_RANKING_RUN')
 if(b:=objects.get(f'snapshot:{h}:{SEAL_KEY}'))is None:return
 _req(sha256_hex(b)==pointer.get('seal_sha256'),'SEALED_RANKING_DIGEST');a=json.loads(b);_req(a.get('run_id')==h and isinstance(a.get('objects'),dict)and('core_run_id'in a)==('ranking_persisted_at'in a),'SEALED_RANKING_MANIFEST')
 if'core_run_id'in a:_req(isinstance(a['core_run_id'],str)and _m.fullmatch(a['core_run_id']),'SEALED_RANKING_MANIFEST');j=parse_utc_iso(a['ranking_persisted_at']);i=parse_utc_iso(a['generated_at']);_req(j is not None and i is not None and j<=i,'SEALED_RANKING_MANIFEST')
 f=_a if _a in a['objects']else'v213:top20-report:latest'
 if not isinstance(c:=a['objects'].get(f),dict):return
 d=objects.get('blob:v1:'+str(c.get('sha256'))if f==_a else f"snapshot:{a.get('core_run_id',h)}:{f}");_req(isinstance(d,str)and sha256_hex(d)==c.get('sha256')and len(d.encode())==c.get('utf8_bytes'),'SEALED_RANKING_BODY');_req(isinstance(e:=json.loads(d),dict),'SEALED_RANKING_DOCUMENT');k=e.get('top',e.get('records'))
 if e.get('schema')!='v213-bottleneck-top20-v3-sealed'and(not isinstance(k,list)or not 10<=len(k)<=20):return
 g=a.get('ranking_persisted_at',a['generated_at']);publication_due(None,e,parse_utc_iso(g));return{**e,'generated_at':g,**_aux_digest(a,objects)}
def mark_pointer_pending(run_dir):run_dir=plain_path(run_dir);b=plain_path(run_dir/'pointer.raw.json').read_bytes();a=json.loads(b);_req(isinstance(a,dict)and _m.fullmatch(str(a.get('run_id',''))),'LAST_GOOD_POINTER');_l(run_dir.parent/AMBIGUOUS_NAME,json.dumps({'schema_version':1,'run_id':a['run_id'],'pointer_sha256':sha256_hex(b)},separators=(',',':')).encode())
def confirmed_snapshot(snapshot_root):
 e=plain_path(snapshot_root)
 if plain_path(e/AMBIGUOUS_NAME).exists()or not(j:=plain_path(e/CONFIRMED_NAME)).exists():return
 d=json.loads(j.read_text('utf-8'));f=d.get('run_id');_req(d.get('schema_version')==1 and isinstance(f,str)and _m.fullmatch(f),'LAST_GOOD_RECEIPT');a=plain_path(e/f);b=plain_path(a/'objects.json').read_bytes();c=plain_path(a/'pointer.raw.json').read_bytes();_req(sha256_hex(b)==d.get('objects_sha256')and sha256_hex(c)==d.get('pointer_sha256'),'LAST_GOOD_IMMUTABLE_BYTES');_req((i:=json.loads(c)).get('run_id')==f,'LAST_GOOD_POINTER');g=json.loads(b);h=ranking_from_objects(g,i);return{'run_id':f,'ranking':h,'pointer':i,'objects':g,'run_dir':a}if h is not None else None
def confirm_snapshot(run_dir):
 run_dir=plain_path(run_dir);c=plain_path(run_dir/'objects.json').read_bytes();d=plain_path(run_dir/'pointer.raw.json').read_bytes();a=json.loads(d)
 if ranking_from_objects(json.loads(c),a)is None:return
 _l(run_dir.parent/CONFIRMED_NAME,json.dumps({'schema_version':1,'run_id':a['run_id'],'objects_sha256':sha256_hex(c),'pointer_sha256':sha256_hex(d)},separators=(',',':')).encode())
 if(b:=plain_path(run_dir.parent/AMBIGUOUS_NAME)).exists():
  b.unlink()
  if os.name!='nt':
   f=os.open(str(run_dir.parent),os.O_RDONLY|getattr(os,'O_DIRECTORY',0))
   try:os.fsync(f)
   finally:os.close(f)
def _aux_digest(seal,objects):
 try:h=seal['objects']['v213:vm:top20:v1']['sha256'];b=objects['blob:v1:'+h];_req(sha256_hex(b)==h,'AUX');a=json.loads(b);return{'aux_digest':{k:[r[1]for r in a[k]['rows']]for k in('gt20','rdr')if isinstance(a.get(k),dict)}}
 except Exception:return{}
def _l(a,b):a=plain_path(a);plain_path(a.with_name(a.name+'.tmp'));atomic_write_bytes(a,b,fsync_dir=True)
