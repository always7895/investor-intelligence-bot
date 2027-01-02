#!/usr/bin/env python3
import argparse,ctypes,json,math,os,re,shutil,sqlite3,stat,subprocess,sys,tempfile,time,uuid;from datetime import datetime,timezone;from pathlib import Path;from typing import NamedTuple;sys.path.insert(0,str(Path(__file__).resolve().parent));import core_primitives as cp,ranking_write_policy as carry,v342_cadence as cadence;_PC=cp.py_cat()
if 1:g,h,j,l,o,q,u,w,x,y,z,A,B,C,D,E,F,G,H,I,J,K,L,M,N,O,P,Q,R,S,T,U,V,W,X,Y,Z,aa,ab,ac,ad,ae,af,ag,ah,ai,aj,ak,al,am,an,ao,aq,ar,at,au,av,aw,ax,ay,az,aA,aB,aC,aD=_PC['ch_rt']
_7=isinstance;DAY=86400.;MB=1<<20;LOW_DISK_BYTES=25<<30;COMPACT_MIN_BYTES=50*MB;STATE=A;aO=aa
class Rule(NamedTuple):
 key:str;root:str;folder:str;name:str;keep:int;days:float;max_mb:float;why:str
INF=float('inf');aL=(cp.safe_read_json(Path(__file__).resolve().parents[1]/z)or{}).get(Y)or{};RULES=tuple(Rule(k,a,b,c,d,e,INF if f is None else f,g)for k,a,b,c,d,e,f,g in aL.get('rules',()));DATABASES=tuple((k,c,b,tuple(a))for k,c,b,a in aL.get(am,()));aJ=((C,_PC['slm']),(C,I),(u,_PC['sb1']),(u,o))
def aF(a):return a.is_symlink()or a.is_junction()
def aN(a):
 a=Path(os.path.abspath(a));cp.assert_no_reparse(a,check_file=False,err=w);b=a.parent
 if not((a/y).is_file()and(a/ai).is_dir()and(b/an).is_dir()):raise ValueError(w)
 c={u:a,C:b,q:b.with_name(b.name+at)};d=os.environ.get('LOCALAPPDATA')
 if d and os.path.normcase(b)==os.path.normcase(os.path.abspath(Path(d)/_PC['sls'])):
  c.update(temp=Path(tempfile.gettempdir()),home=Path.home())
  if os.environ.get('APPDATA'):c[ax]=Path(os.environ['APPDATA'])
 return c
def aE(a):return all((a/b).is_file()for b in(y,g,_PC['slp']))
def aH(a):return cp.safe_read_json(a/l,{}).get('schema')==N and aE(a/u)
COMPLETE={G:aE,q:aH}
def aI(a):return next((v for p in(a,a/u)if(v:=cp.safe_read_json(p/g,{}).get(aB))),None)
def aK(a,b):
 c={G:b/_PC['slp'],q:b/l}.get(a.key);return(c if c and c.is_file()else b).stat().st_mtime
def protected(g,h,c):
 if g.key==aj:
  d=set()
  try:
   for a in(carry.CONFIRMED_NAME,carry.AMBIGUOUS_NAME):
    if(c/a).exists():
     j=json.loads((c/a).read_text(ac))['run_id'];b=json.loads((c/j/ad).read_text(ac));d|={j,*(m[1]for k in b if(m:=re.match(_PC['slu'],k)))};d.add(json.loads(b.get(f'snapshot:{j}:{carry.SEALED_MANIFEST_KEY}')or'{}').get(ag))
  except(OSError,ValueError,KeyError,TypeError):return None
  return d
 if g.key==ao:
  e=h.parent/'Cache';f=lambda l:any(p.is_file()and p.stat().st_mtime>l.stat().st_mtime for p in(e/_PC['s4j']/l.name,e/aD/(l.name+'.gz')));return{l.name for l in c.iterdir()if not f(l)}
 return set()
def aM(v,a=False):
 if _7(v,bool)or not _7(v,(int,float)):return None
 try:f=float(v)
 except OverflowError:f=INF if v>0 else-INF
 return f if(math.isfinite(f)or(a and f>0 and math.isinf(f)))else None
def budget_plan(b,a,c,keep=1):
 i=aM(c,True)
 if not _7(b,(list,tuple))or _7(keep,bool)or not _7(keep,int)or keep<0 or i is None or i<=0. or math.isinf(i):return[]
 d={n for n in a if _7(n,str)and n}if _7(a,(set,frozenset,list,tuple))else set();e,f,g,j=set(),[],0.,0
 for k in b:
  if not(_7(k,(list,tuple))and len(k)==2 and _7(h:=k[0],str)and h and h not in e):continue
  l=aM(k[1])
  if l is None or l<0.:continue
  e.add(h)
  if j<keep or h in d or g+l<=i:g+=l
  else:f.append(h)
  j+=1
 return f
def plan(k,m,now,strict=False,running=None):
 o=max(1.,k.days/4)if strict and k.days>1 else k.days;r=min(k.keep,10)if strict else k.keep;f,s=[],set()
 for c in(m.glob(k.folder)if k.folder else[m]):
  if not c.is_dir():continue
  cp.assert_no_reparse(c,check_file=False,err=O)
  with os.scandir(c)as b:g=[Path(e.path)for e in b if re.fullmatch(k.name,e.name)and not aF(e)]
  h=protected(k,m,c)if g else set()
  if h is None:continue
  s|=h;f+=[(aK(k,p),p)for p in g]
 f.sort(reverse=True);a=COMPLETE.get(k.key);d=[(A,p)for A,p in f if a and not a(p)];f=[i for i in f if i not in d]
 if k.key==q:s|=set([p.name for _,p in f if aI(p)not in(None,running)][:1])
 t,j=[],0
 for n,(u,v)in enumerate(f):
  w=aG(v)if k.max_mb<INF else v.stat().st_size;z=not o or now-u>o*DAY;x=j+w>k.max_mb*MB and(n>0 or now-u>DAY)
  if n>=r and v.name not in s and(z or x):t.append(v)
  else:j+=w
 if f:
  y=lambda p:k.key==G or(p/K).is_file()or(p/l).is_file();t+=[p for A,p in d if now-A>2*DAY and y(p)]
 return t
def aG(c):
 if not c.is_dir():return c.stat().st_size
 b=0
 with os.scandir(c)as a:
  for e in a:
   if not aF(e):b+=aG(Path(e.path))if e.is_dir(follow_symlinks=False)else e.stat(follow_symlinks=False).st_size
 return b
def remove(path,stop):
 if path.is_dir()and not aF(path):
  c=0
  with os.scandir(path)as b:a=list(b)
  for e in a:
   if stop():raise TimeoutError(S)
   c+=remove(Path(e.path),stop)
  path.rmdir();return c
 d=path.lstat()
 try:path.unlink()
 except PermissionError:
  if aF(path):raise
  os.chmod(path,stat.S_IWRITE);path.unlink()
 return d.st_size
def delete(a,path,stop):
 if a.key in COMPLETE or a.key==av:path=path.rename(path.with_name(af+uuid.uuid4().hex))
 return remove(Path(az+str(path))if os.name=='nt'else path,stop)
def compact(path,a,d,stop):
 e=path.stat().st_size;b=e>=max(COMPACT_MIN_BYTES,1.25*d*MB)
 if e<COMPACT_MIN_BYTES or(not b and(not a or e<32*MB))or shutil.disk_usage(path.parent).free<2*e:return 0,d
 k=path.with_name(path.name+ar);o=path.with_name(path.name+'-wal');g=lambda:(path.stat().st_mtime_ns,path.stat().st_size,o.exists());p=sqlite3.connect(path,timeout=5)
 try:
  p.execute(L)
  if o.exists():
   c=p.execute(E).fetchone()
   if c and c[0]:return 0,d
  p.set_progress_handler(lambda:int(stop()),100000)
  for q in a:p.execute(q)
  p.commit()
  if not b:
   r=(p.execute(P).fetchone()or(0,))[0];s=(p.execute(W).fetchone()or(4096,))[0]
   if r*s<32*MB:
    if p.total_changes and o.exists():p.execute(j)
    return 0,d
  k.unlink(missing_ok=True)
  if o.exists():p.execute(j)
  l=p.execute(_PC['slq']).fetchone()
  if not l or str(l[0]).lower()!='delete'or o.exists():return 0,d
  h=g();p.execute(Z,(str(k),))
  with sqlite3.connect(k)as i:m=i.execute(_PC['slt']).fetchone()==('ok',)
  i.close();p.close()
  with k.open('r+b')as f:os.fsync(f.fileno())
  if not m or h[2]or g()!=h:return 0,d
  os.replace(k,path)
  with sqlite3.connect(path,timeout=5)as t:t.execute(_PC['sa5'])
  n=path.stat().st_size;return e-n,-(-n//MB)
 finally:
  p.close();k.unlink(missing_ok=True)
def mutex_busy(name):
 if os.name!='nt':return False
 k=ctypes.WinDLL(aq);k.CreateMutexW.restype=ctypes.c_void_p;a=ctypes.c_void_p(k.CreateMutexW(None,False,name))
 if not a:return True
 try:
  if k.WaitForSingleObject(a,0)not in(0,0x80):return True
  k.ReleaseMutex(a);return False
 finally:k.CloseHandle(a)
def busy(a,now,minutes,in_collector):
 import v345_collect
 if cadence.overlaps_slot(now,minutes)or v345_collect._in_flight(a,now)or mutex_busy(_PC['sln'])or mutex_busy(_PC['slo']):return ae
 return''if in_collector or not mutex_busy(_PC['slr'])else ak
def prune_pit_bars(b,now_ts,*,apply=False,stop=lambda:False,echo=lambda _:None,days=14.):
 n,o=b/H,b/_PC['sb1']
 if not(n.is_file()and o.is_dir()):return 0
 cp.assert_no_reparse(n);cp.assert_no_reparse(o,check_file=False);j=sqlite3.connect(f'file:{n.as_posix()}?mode=ro',uri=True,timeout=2)
 try:a={str(r[0]).upper()for r in j.execute(h)if r and r[0]}
 finally:j.close()
 if not a:return 0
 g=set()
 for q in(lambda:cp.price_target_symbols(b),lambda:cp.symbols(b),lambda:cp.global_symbols(b),lambda:cp.card_universe_symbols(b)):g|={str(s).upper()for s in(cp.try_call(q,(),Exception)or())if s}
 t=cp.safe_read_json(b/J,{})or{}
 for v in(t.values()if _7(t,dict)else()):
  if _7(v,list):
   for u in v:
    s=u.get('symbol')if _7(u,dict)else u
    if _7(s,str)and s:g.add(s.upper())
 w=cp.safe_read_json(b/B,{})or{};i=((w.get(U)if _7(w.get(U),dict)else w).get(ay)if _7(w,dict)else None)or{}
 for r in(i.values()if _7(i,dict)else()):
  if _7(r,dict)and r.get('t'):g.add(str(r['t']).upper())
 y=b.parent/M
 for z in(b/x,y/F,y/Q):
  if z.is_file():
   for _,A,_,_ in(cp.try_call(lambda p=z:cp.iter_sec_tickers(cp.rjson(p)),(),Exception)or()):
    if A:g.add(str(A).upper())
 g|={str(s).upper()for s in(cp.try_call(lambda:__import__('track_record').tracked(b,datetime.fromtimestamp(now_ts,timezone.utc),True),(),Exception)or())if s};l=[];cp.try_call(lambda:__import__('global_universe').select_nonsec_batch(b,admitted=l,cursor=0,batch_size=1,store={},now=datetime.fromtimestamp(now_ts,timezone.utc)),None,Exception);g|={str(s).upper()for s in l if s};C=(cp.safe_read_json(o.parent/V,{})or{}).get('rows')or{}
 if not l and _7(C,dict):g|={str(k).upper()for k,v in C.items()if _7(v,list)and len(v)>=3 and _7(v[2],(int,float))and v[2]>0}
 d=0
 with os.scandir(o)as c:f=[e for e in c if e.name.endswith('.json')and not aF(e)and e.is_file(follow_symlinks=False)]
 for e in f:
  if apply and stop():break
  m=cp.bar_cache_sym(e.name).upper()
  if not m or'.'not in m or m.endswith(('.TW','.TWO'))or m in g or m not in a:continue
  D=e.stat(follow_symlinks=False)
  if now_ts-D.st_mtime<=days*DAY:continue
  p=Path(e.path);E=remove(p,stop)if apply else D.st_size;d+=E;apply or echo(f"{'pit_bars':10}{E/MB:10.1f} MB  {p}  (dormant foreign bar in global_pit.sqlite)")
 return d
def run(c,*,apply=False,in_collector=False,daily=False,seconds=900.,now=None,echo=print):
 s=aN(c);c=s[u];now=now or datetime.now(timezone.utc);P={d for p in s.values()if p.is_dir()and shutil.disk_usage(p).free<LOW_DISK_BYTES for d in[p.drive]};t=cp.safe_read_json(c/STATE,{})or{}
 if daily and t.get('day')==str(now.date())and not P:return{}
 Q=time.monotonic()+seconds;f=[time.monotonic(),'']
 def A():
  if not f[1]and time.monotonic()-f[0]>5:f[:]=time.monotonic(),busy(c,datetime.now(timezone.utc),1,in_collector)
  return bool(f[1])or time.monotonic()>Q
 h=busy(c,now,seconds/60,in_collector)if apply else''
 if h:
  cadence.append_run_log(c,D,aw,'BUSY_'+h);echo(f'skipped, nothing deleted: a {h.lower()} is running or due; the collector tries again every hour');return{}
 if P:
  B=min(shutil.disk_usage(p).free for p in s.values()if p.is_dir())>>30;echo(f'WARNING low disk space: {B} GB free, stricter limits apply');apply and cadence.append_run_log(c,D,au,f'free_gb={B}')
 w,j={},0
 for E in RULES:
  F=s.get(E.root)
  if F is None or not F.is_dir():continue
  try:l=plan(E,F,now.timestamp(),F.drive in P,aI(c))
  except(OSError,ValueError):
   j+=1;continue
  for G in l:
   if apply and A():break
   try:H=delete(E,G,A)if apply else aG(G)
   except(OSError,ValueError):
    j+=1;continue
   w[E.key]=w.get(E.key,0)+H;apply or echo(f'{E.key:10}{H/MB:10.1f} MB  {G}  ({E.why})')
 try:
  if x:=prune_pit_bars(c,now.timestamp(),apply=apply,stop=A,echo=echo):w[R]=w.get(R,0)+x
 except(OSError,ValueError,sqlite3.Error):j+=1
 y=dict(t.get(ab)or{});I=dict(t.get(X)or{})
 for S,J,K,a in DATABASES if apply else():
  G=s[J]/K
  if G.is_file()and not A():
   try:
    cp.assert_no_reparse(G);L=cp.sha256_hex('\n'.join(a))[:12];g=y.get(S,0)if I.get(S)==L else 0;T,y[S]=compact(G,a,g,A);I[S]=L;w[S]=T
   except(OSError,ValueError,sqlite3.Error):j+=1
 b=[s[r]/n for r,n in aJ if r in s]
 for U in(_PC['sb1'],o):b+=[*s[C].glob(f'V342.previous.*/{U}'),*(s[q].glob(f'*/runtime/{U}')if s[q].is_dir()else())]
 for m in(b if apply and os.name=='nt'else()):
  if A():break
  try:
   if m.is_dir():
    M=not(m.stat().st_file_attributes&stat.FILE_ATTRIBUTE_COMPRESSED)
    if not M:
     with os.scandir(m)as V:M=any(not aF(e)and not(e.stat(follow_symlinks=False).st_file_attributes&stat.FILE_ATTRIBUTE_COMPRESSED)for e in V)
    if M:
     cp.assert_no_reparse(m,check_file=False);subprocess.run([aC,'/c',f'/s:{m}'],capture_output=True,timeout=max(60,int(Q-time.monotonic())),check=True)
  except(OSError,ValueError,subprocess.SubprocessError):j+=1
 if apply:
  cp.atomic_write_json(c/STATE,{'day':''if A()else str(now.date()),ab:y,X:I});z=[f'{k}={v//MB}'for k,v in sorted(w.items(),key=lambda i:-i[1])if v>=MB];N=f'mb={sum(w.values())//MB}'+(f'.failed={j}'if j else'')
  for O in z:N+='.'+O if len(N)+len(O)<80 else''
  cadence.append_run_log(c,D,'OK',N)
 echo(f"{'freed'if apply else'would free'} {sum(w.values())/MB:.1f} MB "+json.dumps({k:round(v/MB,1)for k,v in w.items()})+f' failed={j}');return w
def main(b=None):
 p=argparse.ArgumentParser();p.add_argument('--runtime-root',type=Path,required=True);p.add_argument('--apply',action=ah);p.add_argument(al,type=float,default=900.);a=p.parse_args(b)
 try:
  if a.apply:
   import state_backup
   with state_backup.hold([state_backup.COLLECTOR_MUTEX]if state_backup.is_production(a.runtime_root)else[]):run(a.runtime_root,apply=True,seconds=a.seconds)
  else:run(a.runtime_root,apply=False,seconds=a.seconds)
 except Exception as e:
  if type(e).__name__==aA or _7(e,ValueError):
   print(T,e,file=sys.stderr);return 2
  raise
 return 0
if __name__=='__main__':sys.exit(main())