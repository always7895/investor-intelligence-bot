#!/usr/bin/env python3
import sys as _sys_p,pathlib as _pl_p;_sd_p=str(_pl_p.Path(__file__).resolve().parent);_sd_p in _sys_p.path or _sys_p.path.insert(0,_sd_p);import argparse,hashlib,json,os,sys;from datetime import datetime,timezone;from pathlib import Path;import core_primitives as cp,ranking_write_policy as policy,v342_cadence as cadence
ENV='V342_CLOCK_UTC'
def _d():
 if(a:=os.environ.get(ENV))is None:return datetime.now(timezone.utc)
 cp.req((t:=cp.parse_utc_iso(a,strict_z=True))is not None,'V342_CLOCK_OVERRIDE_INVALID');return t
class clock:ENV=ENV;now=staticmethod(_d)
now=_d;LEDGER_SCHEMA,ENABLE_SCHEMA='V342_UTC_DAY_PUT_LEDGER_V1','V342_PUBLICATION_ENABLE_V1';DAY_CAP,DAY_LIMIT,LEGACY_CAPS=cadence.PUT_LEDGER_CAP,cadence.PUT_DAILY_LIMIT,frozenset({240});MAX_BYTES=1024
class LedgerDenied(ValueError):pass
_req=lambda ok,msg,cls=LedgerDenied:cp.req(ok,msg,cls);state_dir=lambda root:Path(root).resolve().parent/'V342State';ledger_path=lambda root:state_dir(root)/'put-ledger.json';enable_path=lambda root:state_dir(root)/'publication-enabled.json';_day=lambda t:cadence.utc(t).strftime('%Y-%m-%d');_lock=lambda p:policy._locked(p.with_name(p.name+'.lock'));_e=lambda root:hashlib.sha256(os.path.normcase(str(Path(root).resolve())).encode()).hexdigest();_new=lambda d,u=0:{'schema':LEDGER_SCHEMA,'utc_day':d,'used':u,'cap':DAY_CAP}
def _g(path,doc):policy._safe_path(path);cp.atomic_write_bytes(path,json.dumps(doc,sort_keys=True,separators=(',',':')).encode('ascii'),fsync_dir=False)
def _c(path):
 policy._safe_path(path)
 try:
  with path.open('rb')as s:r=s.read(MAX_BYTES+1)
 except FileNotFoundError:raise LedgerDenied('PUT_LEDGER_MISSING')from None
 try:a=json.loads(r.decode('utf-8'),object_pairs_hook=cp._no_dup_pairs);b=a['cap'];_req(len(r)<=MAX_BYTES and set(a)=={'schema','utc_day','used','cap'}and a['schema']==LEDGER_SCHEMA and type(a['used'])is int and type(b)is int and(b==DAY_CAP or b in LEGACY_CAPS and b<DAY_CAP)and 0<=a['used']<=b and datetime.strptime(a['utc_day'],'%Y-%m-%d').strftime('%Y-%m-%d')==a['utc_day'],'PUT_LEDGER_INVALID')
 except(ValueError,TypeError,KeyError):raise LedgerDenied('PUT_LEDGER_INVALID')from None
 return r,a
def _load(path,now,*,locked=False):
 b=_day(now)
 def u():
  c,a=_c(path);_req(a['utc_day']<=b,'PUT_LEDGER_CLOCK_REGRESSION')
  if a['cap']!=DAY_CAP:policy._safe_path(k:=path.with_name(f"{path.name}.cap-{a['cap']}.{a['utc_day']}.bak"));cp.atomic_write_bytes(k,c,fsync_dir=False);_g(path,a:=_new(a['utc_day'],a['used']))
  return a
 if locked or _c(path)[1]['cap']==DAY_CAP:a=u()
 else:
  with _lock(path):a=u()
 return _new(b)if a['utc_day']<b else a
def peek(path,now):_,b=_c(Path(path));a=_day(now);_req(b['utc_day']<=a,'PUT_LEDGER_CLOCK_REGRESSION');return _new(a)if b['utc_day']!=a else b
read=lambda path,now:_load(Path(path),now)
def reserve(path,now):
 path=Path(path)
 try:
  with _lock(path):
   a=_load(path,now,locked=True)
   if a['used']+1>DAY_LIMIT:return False
   a['used']+=1;_g(path,a);return True
 except(OSError,ValueError,UnicodeError):return False
def init(path,now,seed_used=0):
 path=Path(path);_req(type(seed_used)is int and 0<=seed_used<=DAY_CAP,'PUT_LEDGER_INVALID');policy._safe_path(path);path.parent.mkdir(parents=True,exist_ok=True)
 with _lock(path):
  if path.exists():_load(path,now,locked=True);return'EXISTS'
  _g(path,_new(_day(now),seed_used));return'CREATED'
def enabled(root):
 try:
  policy._safe_path(a:=enable_path(root))
  with a.open('rb')as s:c=s.read(MAX_BYTES+1)
  return len(c)<=MAX_BYTES and json.loads(c.decode('utf-8'),object_pairs_hook=cp._no_dup_pairs)=={'schema':ENABLE_SCHEMA,'runtime_root_sha256':_e(root)}
 except(OSError,ValueError,UnicodeError):return False
def enable(root,now):_load(ledger_path(root),now);_g(enable_path(root),{'schema':ENABLE_SCHEMA,'runtime_root_sha256':_e(root)})
disable=lambda root:enable_path(root).unlink(missing_ok=True)
class PutGate:
 def __init__(self,root,now_fn=_d):self.root,self.now=Path(root),now_fn
 permit=lambda self:enabled(self.root)and reserve(ledger_path(self.root),self.now())
def main(argv=None):
 p=argparse.ArgumentParser();p.add_argument('command',choices=['init','enable','disable','status']);p.add_argument('--runtime-root',type=Path,required=True);b=p.parse_args(argv);a=b.runtime_root.resolve()
 try:
  _req((a/'scripts/v342_put_ledger.py').is_file(),'V342_ROOT_INVALID');t=clock.now()
  if b.command=='init':print('V342_PUT_LEDGER '+init(ledger_path(a),t,min(int(cadence.read_state(a/'data/v342-publication/cadence-state.json',t)['reserved_tries']),DAY_CAP)))
  elif b.command=='enable':enable(a,t);print('V342_PUBLICATION_ENABLED')
  elif b.command=='disable':disable(a);print('V342_PUBLICATION_DISABLED')
  else:c=peek(ledger_path(a),t);print(json.dumps({'enabled':enabled(a),'utc_day':c['utc_day'],'used':c['used'],'cap':c['cap'],'limit':DAY_LIMIT,'cap_state':'CURRENT'if c['cap']==DAY_CAP else'LEGACY_CAP'},sort_keys=True))
  return 0
 except(LedgerDenied,cadence.CadenceDenied,OSError,ValueError)as err:print(str(err)if isinstance(err,LedgerDenied)else'V342_PUT_LEDGER_FAILED',file=sys.stderr);return 1
if __name__=='__main__':sys.exit(main())
