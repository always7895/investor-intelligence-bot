import json,os,random,re,sys,time;from contextlib import contextmanager;from datetime import datetime,timezone;from pathlib import Path
_sd=str(Path(__file__).resolve().parent);_sd in sys.path or sys.path.insert(0,_sd)
import core_primitives as cp;from core_primitives import req as _req,sha256_hex,assert_no_reparse,atomic_write_bytes,parse_utc_iso
_PC=cp.py_cat();_K=_PC['os_rwp'].split('\t');_W=_K[27].split(',');_as,_7=timezone.utc,isinstance
_F,_m=re.compile(_K[0]),re.compile(_K[1]);_c,_i,_j,_k,_n,_v,_y,_B,_E,_O,_P,_U5,_U6,_U9='ranking','market','generated_at','core_run_id','objects','reserved','sha256','manifest','blob:v1:','pointer','stopped','run_id','aux_digest','schema'
_MB,CONFIRMED_NAME,AMBIGUOUS_NAME,_PR,_OJ,_PS,_OS,_SS,_UB=*_W,;_D=SEAL_KEY=SEALED_MANIFEST_KEY=_PC['sle'];PIPELINE_KEY=_PC['slf'];_TF=_PC['slg']
def _C(a):_req(_7(a,datetime)and a.utcoffset()is not None,_K[3]);return a.astimezone(_as)
def _x(a):
 _req(_7(b:=a.get(_j,a.get('asof_utc')),str),_K[3])
 try:return _C(datetime.fromisoformat(b.replace('Z','+00:00')))
 except ValueError:raise ValueError(_K[3])from None
def _g(c):
 b=c.get('top',c.get('records',c.get('ranked')))if _7(c,dict)else None;_req(_7(b,list)and 10<=len(b)<=20,_K[5])
 a=[r.get('symbol',r.get('ticker'))if _7(r,dict)else r for r in b];_req(all(_7(s,str)and _F.fullmatch(s)for s in a)and len(set(a))==len(a),_K[5]);return sha256_hex(json.dumps(a,separators=(',',':')).encode('ascii'))
def publication_due(previous,candidate,now):
 now,d,b=_C(now),_g(candidate),_x(candidate);_req(b<=now,_K[4])
 if previous is None:return'INITIAL'
 c,a=_g(previous),_x(previous);_req(a<=now and b>=a,_K[4]);return'CHANGED'if d!=c or _U6 in previous and _U6 in candidate and previous[_U6]!=candidate[_U6]else'HEARTBEAT'if(now-a).total_seconds()>4800 else'NO_CHANGE'
_safe_path=lambda p:cp.assert_no_reparse(p,check_file=True,err=_K[6])
def _z(e,d):
 if os.name=='nt':a=__import__('msvcrt');os.lseek(e,0,os.SEEK_SET);a.locking(e,a.LK_NBLCK if d else a.LK_UNLCK,1)
 else:b=__import__('fcntl');b.flock(e,b.LOCK_EX|b.LOCK_NB if d else b.LOCK_UN)
@contextmanager
def _locked(path,*,create=True):
 _safe_path(path);c,a=os.open(str(path),(os.O_CREAT if create else 0)|os.O_RDWR|getattr(os,'O_BINARY',0),384),False
 try:
  if os.name=='nt'and create and os.fstat(c).st_size==0:os.write(c,b'0')
  for b in range(7):
   try:_z(c,True);break
   except OSError:
    if b==6:raise
    time.sleep(random.uniform(.25,1.)*.075)
  a=True;yield
 finally:
  if a:_z(c,False)
  os.close(c)
class DailyWriteBudget:
 def __init__(s,path,*,daily_limit=1000,reserve=600):_req(type(daily_limit)is int and type(reserve)is int and 0<=reserve<=daily_limit,_K[7]);s.path,s.daily_limit,s.other_products_reserve,s.allowance,s._stopped_day=Path(path),daily_limit,reserve,daily_limit-reserve,None
 def _load(s,day):
  n={_U9:_PC['sll'],'day':day,_v:0,_P:False};_safe_path(s.path)
  try:v=json.loads(cp.read_bounded_bytes(s.path,4096,err=_K[2]),object_pairs_hook=cp._no_dup_pairs)
  except FileNotFoundError:return n
  except ValueError:
   if cp.corrupt_json(s.path):return n
   raise ValueError(_K[2])from None
  _req(_7(v,dict)and set(v)==set(n)and v[_U9]==n[_U9]and cp.canonical_day(v['day'])and type(v[_v])is int and v[_v]>=0 and type(v[_P])is bool and v['day']<=day,_K[2]);return n if v['day']<day else v
 def _try_state(s,day,fn):
  try:
   _safe_path(s.path);s.path.parent.mkdir(parents=True,exist_ok=True);_safe_path(a:=s.path.with_name(s.path.name+'.lock'))
   with _locked(a):return fn(s._load(day))
  except(OSError,ValueError,UnicodeError):return False
 def _put(s,v,**k):v.update(k);cp.atomic_write_json(s.path,v,ensure_ascii=True,fsync_dir=True);return True
 def reserve(s,count,now):_req(type(count)is int and count>0,_K[8]);a=_C(now).date().isoformat();return s._stopped_day!=a and s._try_state(a,lambda v:not(v[_P]or v[_v]+count>s.allowance)and s._put(v,reserved=v[_v]+count))
 def stop_until_reset(s,now):s._stopped_day=a=_C(now).date().isoformat();s._try_state(a,lambda v:s._put(v,stopped=True))
def _e(a):_req(_7(a,dict)and set(a)<={_c,_i}and all(type(c)is int and c>=0 for c in a.values()),_K[9]);return{k:a.get(k,0)for k in(_c,_i)}
class PublicationWriteBudget:
 def __init__(s,rp):s.parts={_c:DailyWriteBudget(rp),_i:DailyWriteBudget(Path(rp).with_name(_MB),reserve=400)}
 def stop_until_reset(s,now):
  for b in s.parts.values():b.stop_until_reset(now)
class PublicationWriteReservation:
 def __init__(s,budget,counts):_req(any((c:=_e(counts)).values()),_K[9]);s.budget,s.left,s.day,s.reserved_by_product,s.attempted,s.selected=budget,{n:v for n,v in c.items()if v},{},{_c:0,_i:0},{_c:0,_i:0},_c if _c in c and c[_c]else _i
 remaining=property(lambda s:sum(s.left.values()));reserved=property(lambda s:sum(s.reserved_by_product.values()))
 def select(s,product):_req(product in s.left,_K[10]);s.selected=product
 def _auth(s,n,now):
  a,d=_C(now).date().isoformat(),s.day.get(n)
  if s.left[n]<=0 or d is not None and a<d:return False
  if a==d:return True
  if not s.budget.parts[n].reserve(s.left[n],now):return False
  s.day[n]=a;s.reserved_by_product[n]+=s.left[n];return True
 authorize=lambda s,now:all(v==0 or s._auth(n,now)for n,v in s.left.items())
 def retire(s,count):_req(type(count)is int and 0<=count<=s.left[s.selected],_K[8]);s.left[s.selected]-=count
 def launch(s,now):
  if not s.authorize(now)or not s._auth(n:=s.selected,now):return False
  s.left[n]-=1;s.attempted[n]+=1;return True
class SecLockBusy(ValueError):pass
@contextmanager
def sec_fair_access(root,*,wait_seconds=None,clock_fn=time.monotonic,sleep_fn=time.sleep):
 c=Path(root)/_PC['slj'];_safe_path(c);c.parent.mkdir(parents=True,exist_ok=True);b=clock_fn()+max(0.,float(120. if wait_seconds is None else wait_seconds))
 while 1:
  a=_locked(c)
  try:a.__enter__();break
  except OSError:
   if clock_fn()>=b:raise SecLockBusy(_K[26])from None
   sleep_fn(.05)
 try:yield
 finally:a.__exit__(None,None,None)
digest=lambda raw:sha256_hex(raw.encode()if _7(raw,str)else raw);stamp=lambda now:now.astimezone(_as).strftime(_PC['s5x'])
def instant(raw):_req(_7(raw,str)and(a:=cp.parse_utc_iso(raw))is not None and a.tzinfo is not None and a.utcoffset().total_seconds()==0,_K[11]);return a.astimezone(_as)
_M={_PC['slh'],_TF,*(_PC['skq']+s for s in('',':s1',':s2',':s3',':s4'))};_h=lambda a:a in _M or a.startswith('v213:vm:')
def _A():from publish_sealed_snapshot import MACRO_KEY,OBJECT_KEYS;return*OBJECT_KEYS,MACRO_KEY
def parts(objects,pointer):
 _req(_7(h:=pointer.get(_U5),str)and _m.fullmatch(h),_K[12]);n=objects[f'snapshot:{h}:{SEAL_KEY}'];_req(digest(n)==pointer.get(_SS),_K[13]);_req((d:=json.loads(n)).get(_U5)==h and _7(d.get(_n),dict),_K[14]);o=_A();instant(d[_j]);f,k,j={},{},{}
 for a,g in d[_n].items():_req(_7(g,dict),_K[15]);m=f'snapshot:{h}:{a}'if a in o else _E+g[_y];i=objects[m];_req(digest(i)==g.get(_y)and len(i.encode())==g.get(_UB),_K[16]);(f if a in o else k)[a]=i;j[m]=a
 return{'core':f,'lazy':k,_B:d,_O:pointer,_k:h,'physical':j}
_r=lambda a:any(str(k).startswith('v213:options')for k in a or())
options_restored=lambda cand,prev:_7(cand,dict)and _r(cand.get('lazy'))and _7(prev,dict)and cp.try_call(lambda:not _r(parts(prev[_n],prev[_O]).get('lazy')),False,(KeyError,TypeError,ValueError))
def write_plan(objects,pointer,ledger,now,attempts=3,reuse_seconds=20*86400):
 f=f"snapshot:{pointer[_U5]}:{SEAL_KEY}";a,e,d=parts(objects,pointer)if f in objects else None,set(),{}
 for k in objects:
  c=a['physical'].get(k)if a else None;d[k]=_c if k==f or c==PIPELINE_KEY else _i if c and _h(c)else _c
  if k.startswith(_E)and 0<=now.timestamp()-ledger.get(k[8:],0.)<reuse_seconds:e.add(k)
 d[_PC['slk']]=_c;g={_c:0,_i:0}
 for k,b in d.items():
  if k not in e:g[b]+=attempts
 return{'counts':g,'reused':e,'assignment':d}
def plain_path(path):assert_no_reparse(p:=Path(os.path.abspath(path)),check_file=False,err=_K[17]);return p
def ranking_from_objects(objects,pointer):
 _req(_7(h:=pointer.get(_U5),str)and _m.fullmatch(h),_K[18])
 if(b:=objects.get(f'snapshot:{h}:{SEAL_KEY}'))is None:return
 _req(sha256_hex(b)==pointer.get(_SS),_K[19]);a=json.loads(b);_req(a.get(_U5)==h and _7(a.get(_n),dict),_K[20]);f=_PC['sli']
 if not _7(c:=a[_n].get(f),dict):return
 d=objects.get(f'snapshot:{h}:{f}');_req(_7(d,str)and sha256_hex(d)==c.get(_y)and len(d.encode())==c.get(_UB),_K[21]);_req(_7(e:=json.loads(d),dict),_K[22])
 if not _7(k:=e.get('top',e.get('records')),list)or not 10<=len(k)<=20:return
 publication_due(None,e,parse_utc_iso(g:=a[_j]));return{**e,_j:g,**_aux_digest(a,objects)}
def _l(a,b):a=plain_path(a);plain_path(a.with_name(a.name+'.tmp'));atomic_write_bytes(a,b,fsync_dir=True)
def mark_pointer_pending(run_dir):
 run_dir=plain_path(run_dir);b=plain_path(run_dir/_PR).read_bytes();a=json.loads(b);_req(_7(a,dict)and _m.fullmatch(str(a.get(_U5,''))),_K[23])
 _l(run_dir.parent/AMBIGUOUS_NAME,json.dumps({'schema_version':1,_U5:a[_U5],_PS:sha256_hex(b)},separators=(',',':')).encode())
def confirmed_snapshot(snapshot_root):
 e=plain_path(snapshot_root)
 if plain_path(e/AMBIGUOUS_NAME).exists()or not(j:=plain_path(e/CONFIRMED_NAME)).exists():return
 d=json.loads(j.read_text('utf-8'));f=d.get(_U5);_req(d.get('schema_version')==1 and _7(f,str)and _m.fullmatch(f),_K[24]);a=plain_path(e/f);b,c=plain_path(a/_OJ).read_bytes(),plain_path(a/_PR).read_bytes()
 _req(sha256_hex(b)==d.get(_OS)and sha256_hex(c)==d.get(_PS),_K[25]);_req((i:=json.loads(c)).get(_U5)==f,_K[23]);g=json.loads(b);h=ranking_from_objects(g,i);return{_U5:f,_c:h,_O:i,_n:g,'run_dir':a}if h is not None else None
def confirm_snapshot(run_dir):
 run_dir=plain_path(run_dir);c,d=plain_path(run_dir/_OJ).read_bytes(),plain_path(run_dir/_PR).read_bytes();a=json.loads(d)
 if ranking_from_objects(json.loads(c),a)is None:return
 _l(run_dir.parent/CONFIRMED_NAME,json.dumps({'schema_version':1,_U5:a[_U5],_OS:sha256_hex(c),_PS:sha256_hex(d)},separators=(',',':')).encode())
 if(b:=plain_path(run_dir.parent/AMBIGUOUS_NAME)).exists():
  b.unlink()
  if os.name!='nt':
   f=os.open(str(run_dir.parent),os.O_RDONLY|getattr(os,'O_DIRECTORY',0))
   try:os.fsync(f)
   finally:os.close(f)
def _aux_digest(seal,objects):
 try:
  o=seal[_n];h=o[_PC['ski']][_y];b=objects[_E+h];_req(sha256_hex(b)==h,'AUX');a=json.loads(b);g=lambda k:a[k]if _7(a.get(k),dict)else{};d={k:[r[1]for r in a[k]['rows']]for k in('gt20','rdr')if _7(a.get(k),dict)}
  try:t=(o.get(_TF)or{}).get(_y);x=objects.get(_E+str(t));_req(sha256_hex(x)==t,'AUX');x=json.loads(x);x={'trade_date':x.get('trade_date'),'symbols':x['symbols']}if _7(x.get('symbols'),dict)else None
  except Exception:x=None
  for k,v in('nm',{k:g(k)['names']for k in('gt20','rdr')if _7(g(k).get('names'),dict)}),('bnk',g('bnk').get('items')),('taifex',x),('ma',{k:g(k)['ma']for k in('gt20','rdr','bnk')if'ma'in g(k)}):
   if v:d[k]=sha256_hex(json.dumps(v,sort_keys=True,separators=(',',':'),ensure_ascii=False))[:16]
  return{_U6:d}
 except Exception:return{}
