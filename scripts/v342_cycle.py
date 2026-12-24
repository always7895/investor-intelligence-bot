#!/usr/bin/env python3
_A,_B,_C,_D,_E,_F,_G,_H,_I,_J,_K,_L,_M,_N,_O,_P,_Q,_R,_S,_T,_U,_V,_W,_Y,_Z,_d,_f,_k,_o,_p,_t,_u,_0,_1='status','READBACK_CONFIRMED','data/v342-sec-core/output/v342-seal-latest.json','V342_DEPLOYED_WORKER_BINDING_MISMATCH','config/v342-publication-cadence.json','pointer_state','V342_CHILD_STEP_FAILED','objects.json','publication_attempted','V213_LINE_ACCESS_MODE','scheduled','V342_SCHEDULED_CYCLE_FAILED','V21_SCHEDULED_PUSH_ENABLED','objects_verified','pointer.raw.json','recovery','utf-8','--if-older-than-hours','real_sync','V342_[A-Z0-9_]{1,60}','RETAINED_LAST_GOOD','%Y-%m-%d','tier0_stale_prices','future_filed_rows','retention_reason','NO_CHANGE','cycle','kv_puts','verdict','all_friends','FAILED','market','mode','run_id'
import sys as _sys_p,pathlib as _pl_p;_sd_p=str(_pl_p.Path(__file__).resolve().parent);_sd_p in _sys_p.path or _sys_p.path.insert(0,_sd_p);import argparse,contextlib,io,json,os,re,shutil,subprocess,sys,time,tomllib,uuid;from datetime import datetime,timedelta,timezone;from pathlib import Path;import core_primitives as core,ranking_write_policy as write_policy,sync_sealed_snapshot_kv as sync,ranking_write_policy as carry,v342_cadence as cadence,v342_put_ledger as put_ledger;products=_v=write_policy;clock=put_ledger.clock;ROOT=Path(__file__).resolve().parents[1];_w=re.compile(r"^\d{8}T\d{6}Z-[0-9a-f]{12}$");CYCLE_BLOBS_MAX=cadence.CYCLE_BLOBS_MAX;MARKET_PUTS_MAX=cadence.MARKET_PUTS_PER_CYCLE;_r=600;_g=1320;_a=3000;_h=1000;_n=120;_e=2300;_b=600;_q=120;_m=20;CycleDenied=type('CycleDenied',(RuntimeError,),{})
def _req(cond,msg='',cls=CycleDenied):
 if cond:return
 raise cls(msg)
_deny=lambda fn,exc,msg:core.try_do(lambda:fn(),lambda:(core.throw(CycleDenied(msg),None),None)[-1],exc);_x=lambda c,a=False,b=(OSError,ValueError):core.try_do(lambda:c(),lambda:a,b)
def runtime_root(root=None):root=(root or ROOT).resolve();_req(root==ROOT.resolve()and(root/'scripts/v342_cadence.py').is_file()and(root/_E).is_file(),'V342_ROOT_INVALID');_deny(lambda:core.assert_no_reparse(root,check_file=False),ValueError,'V342_ROOT_REPARSE_REFUSED');return root
def config(root):x=_deny(lambda:json.loads((root/_E).read_text(_Q)),(OSError,ValueError),'V342_CADENCE_CONFIG_UNAVAILABLE');a={'schema':'V342_PUBLICATION_CADENCE_V1','auto_retry_failed_slot_once':True,'publication_utc_hours':list(cadence.UTC_SLOTS),'max_scheduled_publish_slots_per_utc_day':3,'max_signed_recovery_slots_per_utc_day':2,'retry_inclusive_puts_per_cycle':cadence.PUTS_PER_CYCLE,'conservative_partition_total_upper_bound':cadence.ACCOUNT_WORST,'minimum_margin':cadence.MARGIN,'utc_day_put_ledger_cap':cadence.PUT_LEDGER_CAP,'named_other_partitions_daily_worst':dict(cadence.NAMED_PARTITIONS_WORST),'other_products_partition_limit':cadence.OTHER_PARTITIONS_WORST,'other_products_partition_limit_owner_approval':cadence.OTHER_PARTITIONS_OWNER_APPROVAL};_req(not any(x.get(k)!=v for k,v in a.items())and cadence.proof()['deterministic_partition_worst_case_daily']==cadence.ACCOUNT_WORST,'V342_CADENCE_CONFIG_DRIFT');return x
def verify_worker_binding(root):
 _req((c:=root/'cloud/wrangler.v342.production.toml').is_file(),'V342_DEPLOYED_WORKER_CONFIG_REQUIRED')
 try:
  with c.open('rb')as s:b=tomllib.load(s)
  v=b['vars'];a=[i for i in b['kv_namespaces']if i.get('binding')=='PUBLIC_CACHE'];_req(b.get('main')=='src/v213/v342-production-worker.ts'and len(a)==1 and a[0].get('id')==sync.NS and b.get('triggers',{}).get('crons')==['0 2 * * *','0 10 * * *','0 18 * * *','40 * * * *']and v.get('V342_SEC_ONLY_MODE')=='true'and v.get('GENERAL_QA_ENABLED')=='false'and v.get('FREE_RELAY_ENABLED')=='false'and(_J not in v or v[_J]in('owner_only',_p))and(_M not in v or v[_M]in('true','false')),_D);_req(v.get(_J)!=_p or any(isinstance(x,dict)and x.get('name')=='V213_FRIEND_QA_GATE'and x.get('class_name')=='V213FriendQaGate'for x in b.get('durable_objects',{}).get('bindings')or[]),_D)
 except(OSError,ValueError,KeyError,TypeError):raise CycleDenied('V342_DEPLOYED_WORKER_CONFIG_INVALID')from None
_run=lambda cmd,cwd,*,seconds,env=None:subprocess.run(cmd,cwd=cwd,stdout=subprocess.PIPE,stderr=subprocess.PIPE,encoding=_Q,errors='replace',timeout=seconds,creationflags=core.ABOVE_NORMAL,**{}if env is None else{'env':env});invoke_step=lambda cmd,cwd,*,seconds,env=None:_req(_run(cmd,cwd,seconds=seconds,env=env).returncode==0,_G)
def real_refresh(root):
 o=''
 try:
  with _v.sec_fair_access(root):r=_run([sys.executable,'-B',str(root/'scripts/sec_core_b33.py'),'run-all'],root,seconds=600,env={**_y(),'PYTHONPATH':str(root/'scripts/v342_guard'),'B33_CACHE_NAMESPACE':'V342-FULL','B33_COHORT_SEED':'V342-FULL','B33_COHORT_LIMIT':'80','B33_NO_MODEL':'1'});o=r.stdout;_req(r.returncode==0,_G)
 except _v.SecLockBusy:raise CycleDenied('V342_SEC_LOCK_BUSY')from None
 except subprocess.TimeoutExpired as x:o=x.stdout;raise
 finally:refresh_step_log(root,o)
def refresh_step_log(root,out):
 text=out.decode(_Q,'replace')if isinstance(out,bytes)else out or''
 for m in re.finditer(r'(?m)^STEP ([a-z0-9_]{1,40}) exit=(-?\d{1,4}) seconds=(\d{1,6})',text):cadence.append_run_log(root,'refresh',m[1],f'exit={m[2]}:s={m[3]}')
 # the 13F card part ends silently when the filing is too old; the step itself still exits 0
 for m in re.finditer(r'(?m)^B32_STEP leopold_13f DEGRADED_OPTIONAL ([A-Z0-9_]{1,60})',text):cadence.append_run_log(root,'refresh','leopold_13f_degraded',m[1])
def _y():
 b={**os.environ,'PYTHONUTF8':'1'}
 for a in'SEC_CONTACT_EMAIL','SEC_CORE_USER_AGENT':
  if not b.get(a):
   try:
    import winreg
    with winreg.OpenKey(winreg.HKEY_CURRENT_USER,'Environment')as d:
     c,_=winreg.QueryValueEx(d,a)
     if isinstance(c,str)and c:b[a]=c
   except(ImportError,OSError,ValueError):pass
 return b
_j=lambda a:json.loads(a.read_text(_Q))
def real_macro(root,*,seconds=_b):
 if os.environ.get('V343_OPTIONS_DISABLED')=='1'or os.environ.get('V344_MACRO_DISABLED')=='1':return False
 try:
  (a:=root/'data/v342-macro/industry_rotation_latest.json').parent.mkdir(parents=True,exist_ok=True)
  with _v.sec_fair_access(root,wait_seconds=30):invoke_step([sys.executable,'-B',str(root/'scripts/industry_rotation.py'),'--refresh',_R,str(_m),'--output',str(a)],root,seconds=max(1,min(_b,int(seconds))),env=_y())
  return a.is_file()
 except(CycleDenied,subprocess.TimeoutExpired,OSError,ValueError):return False
def real_options(root,*,seconds=_g):
 if os.environ.get('V343_OPTIONS_DISABLED')=='1':return False
 def c():
  (a:=root/'data/v342-options/market_quotes_options.json').parent.mkdir(parents=True,exist_ok=True);b=a.with_name(a.name+'.tmp');b.unlink(missing_ok=True)
  try:invoke_step([sys.executable,'-B',str(root/'scripts/build_market_quotes_options.py'),'--output',str(b),_R,'0'],root,seconds=max(1,min(_g,int(seconds))));_req(b.is_file(),_G);core.atomic_write_bytes(a,b.read_bytes());return True
  finally:b.unlink(missing_ok=True)
 return _x(c,False,(CycleDenied,subprocess.TimeoutExpired,OSError,ValueError))
_i=lambda run:_x(lambda:len(_j(run/_H)),0);_s=lambda root,run:_x(lambda:a if(b:=_j(root/_C).get('fallback_seal_relative'))is not None and(a:=(root/b).resolve())and(root in a.parents)and _w.fullmatch(a.name)and(a!=run)and a.is_dir()else None,None,(OSError,ValueError,TypeError,KeyError))
def would_retain_no_change(run):return _x(lambda:(c:=products.parts(b:=_j(run/_H),a:=_j(run/_O)))['core_run_id']==a[_1]and(e:=carry.ranking_from_objects(b,a))is not None and(d:=carry.confirmed_snapshot(run.parent))is not None and write_policy.publication_due(d['ranking'],e,datetime.now(timezone.utc)+timedelta(seconds=_a))==_d and not products.options_restored(c,d),False,Exception)
def upload_option_blobs(root, run):
 if not(g:=[(k,v)for k,v in _j(run/_H).items()if k.startswith(sync.BLOB_PREFIX)]):return True
 c=write_policy.PublicationWriteBudget(sync.LEDGER.with_name('ranking-kv-write-budget.json'));h=write_policy.PublicationWriteReservation(c,{_u:MARKET_PUTS_MAX});b=run/'.kv-stage-blobs';sync.ACTIVE_PUT_GATE,sync.ACTIVE_WRITE_BUDGET,sync.ACTIVE_WRITE_RESERVATION=put_ledger.PutGate(root),c,h
 try:
  if not h.authorize(datetime.now(timezone.utc)):return False
  b.mkdir(exist_ok=True);a=sync.load_ledger();e=time.time();n=[]
  for i,(d,f)in enumerate(g):
   if isinstance(l:=a.get(d[len(sync.BLOB_PREFIX):]),(int,float))and 0<=e-l<.5*sync.BLOB_TTL_SECONDS:continue
   (m:=b/f'blob-{i}.bin').write_bytes(f.encode());n.append((d,m,sync.BLOB_TTL_SECONDS,_u,f))
  if sync.put_all([x[:4]for x in n],b)<len(n):return False
  r=sync._bulk([x[0]for x in n],b/'keys.json')if n else{}
  if any(r.get(d)!=f and sync.client_get(d)!=f for d,*_,f in n):return False
  a.update({x[0][len(sync.BLOB_PREFIX):]:time.time()for x in n});sync.save_ledger(a);return True
 except(OSError,ValueError,KeyError,TypeError,sync.WriteBudgetUnavailable):return False
 finally:sync.ACTIVE_PUT_GATE=sync.ACTIVE_WRITE_RESERVATION=sync.ACTIVE_WRITE_BUDGET=None;shutil.rmtree(b,ignore_errors=True)
def real_assemble(root):
 for b in'scripts/v342_sec_seal.py',:invoke_step([sys.executable,'-B',str(root/b)],root,seconds=180)
 return _deny(lambda:(_req(isinstance(a:=_j(root/_C)['local_seal_relative'],str)and not a.startswith(('/',chr(92)))and'..'not in Path(a).parts,'',ValueError),_req(root in(run:=(root/a).resolve()).parents and _w.fullmatch(run.name),'',ValueError),run)[2],(OSError,KeyError,ValueError,TypeError),'V342_SEAL_NOT_CREATED')
def valid_plan(run):
 def j():a=_j(run/_H);m=(run/_O).read_text(_Q);b=json.loads(m);_req(_w.fullmatch(str(b.get(_1,'')))and 15<=len(a)<=15+CYCLE_BLOBS_MAX,'',ValueError);g=products.parts(a,b);i=carry.ranking_from_objects(a,b);_req(set(a)==set(g['physical'])|{f"snapshot:{b['run_id']}:{products.SEAL_KEY}"}and i is not None and len(i.get('records',[]))==20,'',ValueError);f=json.loads(g['core']['v213:top20-report:latest']);_req(f.get('schema')=='V342_SEC_GROWTH_TOP20_V2'and f.get('published')is True and f.get('publication_status')=='QUALIFIED'and f.get('records')==f.get('ranks'),'',ValueError);l=f['coverage'];d=datetime.now(timezone.utc);_req(all(0<=(d-core.parse_utc_iso(l[k])).total_seconds()<=90*60 for k in('sec_identity_retrieved_at','sec_annual_retrieved_at')),'',ValueError);h=products.write_plan(a,b,{},d,attempts=3);e=h['counts']['ranking'];c=h['counts'][_u];_req(0<e<=cadence.RANKING_PUTS_PER_CYCLE and c<=MARKET_PUTS_MAX and(c==0 if len(a)==15 else c==(len(a)-15)*cadence.RETRY_ATTEMPTS),'',ValueError);return a,m,e
 return _deny(j,(ValueError,KeyError,TypeError,OSError,OverflowError),'V342_SNAPSHOT_PLAN_INVALID')
def _l(run):_,_,a=valid_plan(run);_req(a<=cadence.RANKING_PUTS_PER_CYCLE,'V342_PLAN_OVER_CADENCE_PER_CYCLE');return a
def actual_sync(root,run):
 outcome=root/'data/v342-publication/outcomes'/(uuid.uuid4().hex+'.json');outcome.parent.mkdir(parents=True,exist_ok=True);c=sys.argv;e=io.StringIO();d=io.StringIO();sync.ACTIVE_PUT_GATE=put_ledger.PutGate(root)
 try:
  args=["sync_sealed_snapshot_kv.py",'--run-dir',str(run),'--outcome-path',str(outcome)];sys.argv=args
  with contextlib.redirect_stdout(e),contextlib.redirect_stderr(d):b=sync.main()
 finally:sys.argv=c;sync.ACTIVE_PUT_GATE=None
 a=_deny(lambda:json.loads(outcome.read_text(_Q)),(OSError,ValueError,TypeError),'V342_SYNC_OUTCOME_UNAVAILABLE')
 # needs a read pointer
 if b==0 and a.get(_A)==_U and a.get('phase')=='COMPLETE'and a.get(_Z)==_d and(a.get('last_cli_exit_code',0)==0 or a['retained_run_id']>a[_1]):return{_A:_U,_Z:_d,_N:0,_F:_B,_S:False}
 if not(ok:=b==0 and a.get(_A)=='SUCCEEDED'and a.get('phase')=='COMPLETE'and a.get(_F)==_B):cadence.append_run_log(root,'sync',str(a.get('phase')),str(a.get(_Z)or a.get('error_category')))
 _req(ok,'V342_SYNC_READBACK_NOT_CONFIRMED');return{_A:'PUBLISHED_READBACK_CONFIRMED',_N:a.get(_N,0),_F:_B,_S:True}
def _heal(root):
 # power-loss damage; a MISSING publication-enabled.json is Contain, never recreated
 p=root/'data/v342-snapshots'/carry.CONFIRMED_NAME;c=root/_CFG;k=put_ledger.state_dir(root)/c.name;e=put_ledger.enable_path(root);v=core.canon_bytes({'schema':put_ledger.ENABLE_SCHEMA,put_ledger._E:put_ledger._e(root)})
 def h():
  carry._safe_path(e)
  with e.open('r+b')as s:s.write(v);s.truncate()
 for f,b,g in(p,core.corrupt_json(p),lambda:os.replace(p,p.with_name(p.name+'.nul'))),(c,_x(lambda:not tomllib.loads(c.read_text(_Q)),True,(FileNotFoundError,ValueError)),lambda:(_req(core.sha256_hex(b:=k.read_bytes())==_sha(k).read_text(),'',ValueError),core.atomic_write_bytes(c,b))),(e,(x:=_x(e.read_bytes,v))!=v and v.startswith(x.rstrip(b'\0')),h):
  if b:cadence.append_run_log(root,'heal',_x(lambda:(g(),'OK')[1],_t),f.name)
_CFG='cloud/wrangler.v342.production.toml';_sha=lambda k:k.with_name(k.name+'.sha256')
def _keep_config(root):
 # verified copy that _heal restores from
 b=(root/_CFG).read_bytes();k=put_ledger.state_dir(root)/Path(_CFG).name;s=core.sha256_hex(b)
 if _x(lambda:(_sha(k).read_text(),core.sha256_hex(k.read_bytes())))!=(s,s):core.atomic_write_bytes(k,b);core.atomic_write_bytes(_sha(k),s.encode())
def _server_time():
 """The Date header of the KV host, or None without an answer. A certificate that is expired or not valid yet by our clock is an answer as well."""
 import http.client,ssl,urllib.error,urllib.request;from email.utils import parsedate_to_datetime
 try:
  try:return parsedate_to_datetime(urllib.request.urlopen(urllib.request.Request('https://api.cloudflare.com/client/v4/',method='HEAD'),timeout=10).headers['Date'])
  except urllib.error.HTTPError as e:return parsedate_to_datetime(e.headers['Date'])
 except(OSError,ValueError,TypeError,http.client.HTTPException)as e:
  x=getattr(e,'reason',e);_req(not(isinstance(x,ssl.SSLCertVerificationError)and x.verify_code in(9,10)),'V342_CLOCK_WRONG');return None
def _clock_proven(now):
 """True when the KV host agrees with this clock, False without an answer; a wrong clock stops the publication before it writes a date anywhere."""
 t=_server_time();_req(t is None or abs((cadence.utc(t)-now).total_seconds())<=600,'V342_CLOCK_WRONG');return t is not None
def _ahead(f,today):
 """A ledger dated after today."""
 d=_x(lambda:(x:=_j(f)).get('utc_day')or x['day'],'',(OSError,ValueError,KeyError,AttributeError));return bool(core.canonical_day(d))and d>today
def _kv_calibrate(root,now,g,ahead=()):
 # today's online snapshot:<day> runs (PC + cloud) are the floor for spent slots and PUTs, and rebuild corrupt state; runs past the pointer cost no slot
 if not(root/_CFG).is_file():return None
 d=now.strftime('%Y%m%d');p=sync._run_with_retry(['kv','key','list','--prefix','snapshot:'+(''if ahead else d),'--namespace-id',sync.NS,sync.REMOTE])
 if p.returncode!=0 or(q:=sync.client_get('snapshot:current'))is None and sync.LAST_CALL_DETAIL['http_status']!=404:return False
 r=set(re.findall(rf'snapshot:({d}T\d{{6}}Z-[0-9a-f]{{12}}):',p.stdout));l=put_ledger.ledger_path(root);k={x for x in re.findall(r'snapshot:\d{8}T[^"\s]+',p.stdout)if x[9:17]>=d};u=min(len(k)+len({x[9:38]for x in k})*(1+CYCLE_BLOBS_MAX),put_ledger.DAY_CAP)
 for f in g,l:f.parent.mkdir(parents=True,exist_ok=True)
 # only with a proven clock: these files were written while it was ahead. Their writes count for today, on top of every run KV holds from today on
 y=now.strftime(_V)
 for f in ahead:
  cadence.append_run_log(root,'heal','FUTURE_LEDGER',f.name)
  if f not in(g,l):
   with put_ledger._lock(f):core.atomic_write_json(f,{**_j(f),'day':y})
 with put_ledger._lock(g):
  s=cadence.empty(y)if(z:=g in ahead or core.corrupt_json(g))else cadence.read_state(g,now);n=sorted({*s[cadence._C],*(x for t in r if t<=(sync._ptr(q)or'~')for x in cadence.UTC_SLOTS if x<=max(1,int(t[9:11])))})
  if n!=s[cadence._C]or z:cadence._s(g,{**s,cadence._C:n,cadence._B:(len(n)+s[cadence._E])*cadence.PUTS_PER_CYCLE})
 with put_ledger._lock(l):
  if l in ahead:u=min(u+put_ledger._c(l)[1]['used'],put_ledger.DAY_CAP)
  a=put_ledger._new(y)if(z:=l in ahead or core.corrupt_json(l))else put_ledger._load(l,now,locked=True)
  if z or a['used']<u:put_ledger._g(l,{**a,'used':max(a['used'],u)})
 return True
def cycle(root=None,*,mode=_K,now=None):
 root=runtime_root(root);config(root);_req(mode==_K,'V342_MODE_INVALID')
 # a caller that gives the time answers for it
 sync.CLOCK_PROVEN=ok=now is None and clock.ENV not in os.environ and _clock_proven(clock.now());now=cadence.utc(now or clock.now());g=root/'data/v342-publication/cadence-state.json';sa=_snapshot_age(root,now)if now.hour==0 else None;kv=lambda:_x(lambda:_kv_calibrate(root,now,g,ahead),None,(cadence.CadenceDenied,OSError,ValueError));ev=lambda:_deny(lambda:cadence.evaluate(cadence.read_state(g,now),now,_K,snapshot_age_hours=sa),(cadence.CadenceDenied,OSError,ValueError),'V342_CADENCE_PREFLIGHT_REJECTED')[0]
 files=g,put_ledger.ledger_path(root),*sync.LEDGER.parent.glob('*-kv-write-budget.json');ahead=[f for f in files if ok and _ahead(f,now.strftime(_V))]
 if n:=bool(ahead)or any(map(core.corrupt_json,files)):_req(kv(),'V342_STATE_NUL_KV_UNREADABLE')
 # calibration only ever adds spent slots, so a non-admitted hour needs no KV call
 b=ev()
 if not n and(b in cadence.ADMITTED or _retry_due(root,now,g)):
  # Cloudflare down or the wrangler sign-in dead: nothing is spent, so the slot is made up in the first hour that works
  if(k:=kv())is False:time.sleep(300);k=kv()
  _req(k is not False,'V342_KV_'+sync.LAST_CALL['error_category'])
  if k:b=ev()
 rt=b not in cadence.ADMITTED and _retry_due(root,now,g)
 if b not in cadence.ADMITTED and not rt:return{_A:b,_I:False,_k:0}
 if b=='ADMITTED_CATCHUP'and not _x(lambda:(put_ledger.enabled(root),put_ledger.read(put_ledger.ledger_path(root),now))[0],False,(put_ledger.LedgerDenied,OSError,ValueError)):return{_A:'CATCHUP_SKIPPED_PUBLICATION_UNAVAILABLE',_I:False,_k:0}
 _req(put_ledger.enabled(root),'V342_PUBLICATION_NOT_ENABLED');_deny(lambda:put_ledger.read(put_ledger.ledger_path(root),now),(put_ledger.LedgerDenied,OSError,ValueError),'V342_PUT_LEDGER_UNAVAILABLE')
 if rt:_x(lambda:_rt(root).unlink(),None,OSError)
 h,_=_deny(lambda:cadence.admit(g,now,_P if rt else _K,signed_allowance=rt,commit=True,snapshot_age_hours=sa),(cadence.CadenceDenied,OSError,ValueError),'V342_CADENCE_ADMISSION_REFUSED');_req(h in cadence.ADMITTED,'V342_CADENCE_ALREADY_SPENT')
 if rt:cadence.append_run_log(root,'retry','ADMITTED',_P)
 # A15-01: unconfirmed/killed slot -> one retry next hour
 else:_x(lambda:core.atomic_write_json(_rt(root),{'utc_day':now.strftime(_V),'hour':now.hour}))
 r=_publish(root,now);_x(lambda:_rt(root).unlink(),None,OSError);return r
_rt=lambda root:root/'data/v342-publication/slot-retry.json'
def _snapshot_age(root,now):
 # local confirmed snapshot only (0 KV/network); inf when absent or unreadable
 try:d=carry.confirmed_snapshot(root/'data/v342-snapshots');return(now-datetime.strptime(d[_1][:16],'%Y%m%dT%H%M%SZ').replace(tzinfo=timezone.utc)).total_seconds()/3600
 except(OSError,ValueError,KeyError,TypeError):return float('inf')
def _retry_due(root,now,g):
 # any minute, >=15 min after the failure (marker mtime, else slot hour) on the same UTC day; stale markers are cleared
 try:
  m=_j(p:=_rt(root));d=m['utc_day'];y=now.strftime(_V)
  if d<y:p.unlink();return False
  t=datetime.fromtimestamp(p.stat().st_mtime,timezone.utc)
  if t.strftime(_V)!=d:t=datetime.strptime(d,_V).replace(hour=int(m['hour']),tzinfo=timezone.utc)
  return d==y and now-t>=timedelta(minutes=15)and cadence.evaluate(cadence.read_state(g,now),now,_P,signed_allowance=True)[0]in cadence.ADMITTED
 except(OSError,ValueError,AttributeError,KeyError,TypeError):return False
def _step(root,name,fn):
 t,ok=time.monotonic(),_t
 try:v=fn();ok=ok if v is False else'OK';return v
 finally:cadence.append_run_log(root,'step',name,f'{ok}:s={int(time.monotonic()-t)}')
_TWS=lambda s:str(s).upper().endswith(('.TW','.TWO'));_TWB=lambda n:bool(re.search(r'&#\d+;|\b(?:Inc|Ltd|Limited|Corp|Corporation|Holding|Holdings|Technology|Technologies|Co\.)(?!\w)',str(n)))
def _tw_leaks(o,p=''):
 # Taiwan names live in gt20/rdr .names, lk.rows {s,n} and company-deep {sym:{nm}}; TWSE short names like GIS-KY/M31 are legitimate
 if isinstance(o,list):return sum(_tw_leaks(v,p)for v in o)
 return sum(_TWB(v[0]if isinstance(v,list)and v else v)if p=='names'and _TWS(k)else _tw_leaks(v,k)for k,v in o.items())+(_TWS(o.get('s',''))and _TWB(o.get('n')))+(_TWS(p)and'nm'in o and _TWB(o['nm']))if isinstance(o,dict)else 0
def _s1_pit(root,t):
 # v18: read-only PIT freshness; no DB or corrupt pool -> False
 import sqlite3;from datetime import date,timedelta;from urllib.parse import quote;from build_price_shards import symbol_market_currency as smc;p=root/'data/cache/global_pit.sqlite';t=t.date()if hasattr(t,'date')else t
 if not p.is_file():return 0,False
 u=quote(p.resolve().as_posix(),safe='/:');c=sqlite3.connect(f"file://{''if u.startswith('/')else'/'}{u}?mode=ro",uri=True,timeout=1);q=lambda s,a:c.execute(s,a).fetchone()[0]
 try:return q('SELECT COUNT(*) FROM fundamentals_pit WHERE filed_date>?',((t+timedelta(days=1)).isoformat(),)),not core.corrupt_json(root/'data/cache/active_pool.json')and sum(not(d:=q('SELECT MAX(trade_date) FROM prices_daily WHERE symbol=?',(s:=str(m.get('symbol')).upper(),)))or(t-date.fromisoformat(d[:10])).days>(5 if smc(s)[0]=='US'else 10)for m in(_x(lambda:_j(root/'data/cache/active_pool.json'),{}).get('global_top20')or())[:20]if isinstance(m,dict))
 finally:c.close()
def _s1_publish_gate(root,run):
 # advisory seal triage from counts; never blocks
 cs='CLEAN','WARN_PARTIAL','WARN_ANOMALY'
 try:a=_j(run/_H);g=products.parts(a,_j(run/_O))['lazy'];tw=sum(_tw_leaks(_x(lambda:json.loads(v),0))for v in(*a.values(),*g.values()));m={'objects':len(a),'option_blobs':sum(k.startswith('v213:options:v2')for k in g),'tw_name_leaks':tw};z=_x(lambda:_s1_pit(root,cadence.utc(clock.now()).date()),(0,False),Exception);m[_Y],m[_W]=map(int,z);m['pit_unreadable']=u=int(z[1]is False);fv=cs[2]if m[_Y]or m[_W]else cs[1]if tw+u else cs[0];res={_A:'OK',_0:'standalone_deterministic','engine':'none',_o:fv,**m}
 except Exception as e:res={_A:'SKIPPED',_0:'standalone_deterministic','engine':'none',_o:'UNKNOWN','reason':type(e).__name__}
 cadence.append_run_log(root,'s1_gate',re.sub('[^\\w.:=~-]','~',res['engine'],flags=re.A)[:80],res[_o]);return res
def _publish(root,now):
 # A15-01: no dynamic_pool here (cold run hit 600 s); off-slot owns it
 e=time.monotonic();_step(root,'refresh',lambda:real_refresh(root))
 # exits at once when the result is under 20 h old and from the installed code; the first slot after a release rebuilds it
 if(i:=_a-_h-(time.monotonic()-e))>=_q:_step(root,'macro',lambda:_x(lambda:real_macro(root,seconds=min(_b,int(i))),False,Exception))
 if(i:=_a-_h-(time.monotonic()-e))>=_n:_step(root,'options',lambda:real_options(root,seconds=int(i)))
 run=_step(root,'assemble',lambda:real_assemble(root));_req(run.is_dir()and root in run.resolve().parents,'V342_STAGED_RUN_OUT_OF_ROOT');d=False
 try:c=_l(run)
 except CycleDenied:
  if(f:=_s(root,run)if _i(run)>15 else None)is None:raise
  run=f;c=_l(run);d=True
 _req(cadence.utc(clock.now()).date()==now.date(),'V342_SLOT_DAY_CHANGED');a=False;q=lambda u=0:_x(lambda:put_ledger.read(put_ledger.ledger_path(root),now)['used']-u,None,Exception);u=q()
 if _i(run)>15 and not d:
  if would_retain_no_change(run):pass
  elif time.monotonic()-e<=_e and _step(root,'upload',lambda:upload_option_blobs(root,run)):a=True
  else:_req((f:=_s(root,run))is not None,'V342_OPTION_FALLBACK_UNAVAILABLE');run=f;c=_l(run)
 s1=_s1_publish_gate(root,run)
 try:resp=_step(root,'sync',lambda:actual_sync(root,run))
 finally:n=q(u);cadence.append_run_log(root,'puts','ACTUAL',str(n))
 _req(resp.get("status") in ("PUBLISHED_READBACK_CONFIRMED", "RETAINED_LAST_GOOD")and resp.get(_F)==_B,'V342_POINTER_UNCONFIRMED');return{_A:resp[_A],_I:True,'kv_plan_max':c,'actual_puts':n,_F:_B,'source':'SEC_ACC_BOUND','options_published':a,_S:bool(resp.get(_S,False)),'system_one_gate':s1}
def main(argv=None):
 p=argparse.ArgumentParser()
 for a,d in(('--runtime-root',),{'type':Path,'default':ROOT}),(('--mode',),{'choices':[_K],'default':_K}),(('--preflight-only',),{'action':'store_true'}):p.add_argument(*a,**d)
 args=p.parse_args(argv);root=None
 try:
  root=runtime_root(args.runtime_root)
  if args.preflight_only:config(root);c={_A:'V342_INSTALLED_PREFLIGHT_OK','executed':False,_k:0}
  else:
   # scheduled publication only reads the System One cache unless the operator sets II_S1_CACHE_ONLY=0
   os.environ.setdefault('II_S1_CACHE_ONLY','1');_heal(root);verify_worker_binding(root);_x(lambda:_keep_config(root));c=cycle(root,mode=args.mode)
  print(json.dumps(c,sort_keys=True,separators=(',',':')))
  if not args.preflight_only:cadence.append_run_log(root,_f,'OK',str(c.get(_A,'')))
  return 0
 except CycleDenied as e:
  b=str(e);print(_L+(' code='+b if re.fullmatch(_T,b)else''),file=sys.stderr)
  if root is not None:cadence.append_run_log(root,_f,_t,b if re.fullmatch(_T,b)else'')
  return 1
 except(subprocess.TimeoutExpired,OSError,ValueError)as e:
  print(_L,file=sys.stderr)
  if root is not None:cadence.append_run_log(root,_f,_t,type(e).__name__)
  return 1
 except Exception as e:
  if root is not None:cadence.append_run_log(root,_f,'CRASHED',type(e).__name__)
  raise
if __name__=='__main__':
 core.raise_priority()
 # on a silent network every wrangler call lasts 5 minutes: without an end the lock outlives the task and the next slots are refused
 if os.name=='nt':_x(lambda:__import__('v345_collect')._end_with_wrapper(ROOT,cadence.SLOT_TASK_LIMIT_MINUTES*60-60,_f),None,Exception)
 sys.exit(main())
