import argparse,hashlib,json,os,sys;from datetime import datetime,timezone;from pathlib import Path
_sd=str(Path(__file__).resolve().parent);_sd in sys.path or sys.path.insert(0,_sd)
import core_primitives as cp,ranking_write_policy as policy,v342_cadence as cadence
_PC=cp.py_cat();_K=_PC['os_pl'].split('\t');ENV='V342_CLOCK_UTC'
def _d():
 if(a:=os.environ.get(ENV))is None:return datetime.now(timezone.utc)
 cp.req((t:=cp.parse_utc_iso(a,strict_z=True))is not None,_K[0]);return t
class clock:ENV,now=ENV,staticmethod(_d)
now=_d;LEDGER_SCHEMA,ENABLE_SCHEMA,DAY_CAP,DAY_LIMIT,LEGACY_CAPS,MAX_BYTES=_K[1],_K[2],cadence.PUT_LEDGER_CAP,cadence.PUT_DAILY_LIMIT,frozenset({240}),1024
_A,_D,_E,_F,_G,_H='utc_day','used',_K[6],'schema','cap','%Y-%m-%d'
class LedgerDenied(ValueError):pass
_req=lambda ok,msg:cp.req(ok,msg,LedgerDenied);state_dir=lambda root:Path(root).resolve().parent/'V342State';ledger_path=lambda root:state_dir(root)/_K[7];enable_path=lambda root:state_dir(root)/_K[8];_day=lambda t:cadence.utc(t).strftime(_H);_lock=lambda p:policy._locked(p.with_name(p.name+'.lock'));_e=lambda root:hashlib.sha256(os.path.normcase(str(Path(root).resolve())).encode()).hexdigest();_new=lambda d,u=0:{_F:LEDGER_SCHEMA,_A:d,_D:u,_G:DAY_CAP}
def _g(path,doc):policy._safe_path(path);cp.atomic_write_bytes(path,json.dumps(doc,sort_keys=True,separators=(',',':')).encode('ascii'),fsync_dir=False)
def _c(path):
 policy._safe_path(path)
 try:r=path.open('rb').read(MAX_BYTES+1)
 except FileNotFoundError:raise LedgerDenied(_K[5])from None
 try:a=json.loads(r.decode(),object_pairs_hook=cp._no_dup_pairs);b=a[_G];_req(len(r)<=MAX_BYTES and set(a)=={_F,_A,_D,_G}and a[_F]==LEDGER_SCHEMA and type(a[_D])is int and type(b)is int and(b==DAY_CAP or b in LEGACY_CAPS and b<DAY_CAP)and 0<=a[_D]<=b and datetime.strptime(a[_A],_H).strftime(_H)==a[_A],_K[3])
 except(ValueError,TypeError,KeyError):raise LedgerDenied(_K[3])from None
 return r,a
def _load(path,now,*,locked=False):
 b=_day(now)
 def u():
  c,a=_c(path);_req(a[_A]<=b,_K[4])
  if a[_G]!=DAY_CAP:policy._safe_path(k:=path.with_name(f"{path.name}.cap-{a[_G]}.{a[_A]}.bak"));cp.atomic_write_bytes(k,c,fsync_dir=False);_g(path,a:=_new(a[_A],a[_D]))
  return a
 if locked or _c(path)[1][_G]==DAY_CAP:a=u()
 else:
  with _lock(path):a=u()
 return _new(b)if a[_A]<b else a
def peek(path,now):_,b=_c(Path(path));a=_day(now);_req(b[_A]<=a,_K[4]);return _new(a)if b[_A]!=a else b
def read(path,now):return _load(Path(path),now)
def reserve(path,now):
 path=Path(path)
 try:
  with _lock(path):
   a=_load(path,now,locked=True)
   if a[_D]>=DAY_LIMIT:return False
   a[_D]+=1;_g(path,a);return True
 except(OSError,ValueError,UnicodeError):return False
def init(path,now,seed_used=0):
 path=Path(path);_req(type(seed_used)is int and 0<=seed_used<=DAY_CAP,_K[3]);policy._safe_path(path);path.parent.mkdir(parents=True,exist_ok=True)
 with _lock(path):
  if path.exists():_load(path,now,locked=True);return'EXISTS'
  _g(path,_new(_day(now),seed_used));return'CREATED'
def enabled(root):
 try:policy._safe_path(a:=enable_path(root));c=a.open('rb').read(MAX_BYTES+1);return len(c)<=MAX_BYTES and json.loads(c.decode(),object_pairs_hook=cp._no_dup_pairs)=={_F:ENABLE_SCHEMA,_E:_e(root)}
 except(OSError,ValueError,UnicodeError):return False
def enable(root,now):_load(ledger_path(root),now);_g(enable_path(root),{_F:ENABLE_SCHEMA,_E:_e(root)})
disable=lambda root:enable_path(root).unlink(missing_ok=True)
class PutGate:
 def __init__(s,root,now_fn=_d):s.root,s.now=Path(root),now_fn
 permit=lambda s:enabled(s.root)and reserve(ledger_path(s.root),s.now())
def main(argv=None):
 p=argparse.ArgumentParser();p.add_argument('command',choices=['init','enable','disable','status']);p.add_argument('--runtime-root',type=Path,required=True);b=p.parse_args(argv);a=b.runtime_root.resolve()
 try:
  _req((a/_K[9]).is_file(),_K[10]);t=clock.now()
  if b.command=='init':print(_K[13]+init(ledger_path(a),t,min(int(cadence.read_state(a/_K[11],t)[_K[12]]),DAY_CAP)))
  elif b.command=='enable':enable(a,t);print(_K[14])
  elif b.command=='disable':disable(a);print(_K[15])
  else:c=peek(ledger_path(a),t);print(json.dumps({'enabled':enabled(a),_A:c[_A],_D:c[_D],_G:c[_G],'limit':DAY_LIMIT,'cap_state':'CURRENT'if c[_G]==DAY_CAP else'LEGACY_CAP'},sort_keys=True))
  return 0
 except(LedgerDenied,cadence.CadenceDenied,OSError,ValueError)as e:print(str(e)if isinstance(e,LedgerDenied)else _K[16],file=sys.stderr);return 1
if __name__=='__main__':sys.exit(main())
