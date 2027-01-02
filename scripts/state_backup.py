import argparse,contextlib,ctypes,hashlib,json,lzma,os,re,shutil,sqlite3,sys,time,zipfile;from datetime import datetime,timedelta,timezone;from itertools import chain;from pathlib import Path,PurePosixPath;from typing import NamedTuple
sys.path.insert(0,str(Path(__file__).resolve().parent))
import core_primitives as cp,global_universe as store,ranking_write_policy as carry,v342_cadence as cadence
_PC=cp.py_cat();_K=_PC['os_sb'].split('\t');_LK=_K[7].split(',')
SCHEMA,CONFIG,MANIFEST,NAME,TMP,ASIDE,DB,FULL,FULL_TMP=_K[0],_K[1],_K[2],re.compile(_PC['sor']),re.compile(_PC['sos']),_PC['soo'],store.DEFAULT_REL.as_posix(),_K[3],_K[4]
FULL_DAYS,DAMAGED,REPAIR_SECONDS,RECENT_DAYS,RECENT_PRICES,MB,CHUNK_ROWS,XZ_PRESET,COLLECTOR_MUTEX,OPERATION_MUTEXES,RUN_LOG=7,_K[5],600,14,_PC['sop'],1<<20,5000,1,_PC['slr'],(_PC['sln'],_PC['slo']),_PC['soq']
class Keep(NamedTuple):root:str;pattern:str;floor:float
KEEP=tuple(Keep(r,p,f)for r,p,f in((cp.safe_read_json(Path(__file__).resolve().parents[1]/_K[6])or{}).get('state_backup_cfg')or{}).get('keep',()))
class Refused(Exception):pass
def need(ok,code):
 if not ok:raise Refused(code)
production_root=lambda:(Path(l)/_PC['sou'])if(l:=os.environ.get('LOCALAPPDATA'))else None
is_production=lambda rt:(h:=production_root())is not None and os.path.normcase(os.path.abspath(rt))==os.path.normcase(os.path.abspath(h))
def load_config(rt):
 cfg=json.loads((rt/CONFIG).read_text('utf-8'));need(isinstance(cfg.get('target'),str)and all(type(cfg.get(k))is int and cfg[k]>0 for k in _LK),_K[8]);return cfg
def disk_number(path):
 if os.name!='nt':return
 k=ctypes.WinDLL('kernel32');k.CreateFileW.restype=ctypes.c_void_p;h=ctypes.c_void_p(k.CreateFileW('\\\\.\\'+Path(os.path.abspath(path)).drive,0,3,None,3,0,None))
 out,u=(ctypes.c_uint32*64)(),ctypes.c_uint32();ok=k.DeviceIoControl(h,0x560000,None,0,out,256,ctypes.byref(u),None);k.CloseHandle(h);return out[2]if ok and out[0]==1 else None
@contextlib.contextmanager
def hold(names):
 hd,k=[],ctypes.WinDLL('kernel32')if os.name=='nt'else None
 try:
  for n in names if k else():
   k.CreateMutexW.restype=ctypes.c_void_p;need(h:=ctypes.c_void_p(k.CreateMutexW(None,False,n)),'BUSY')
   if k.WaitForSingleObject(h,0)not in(0,0x80):k.CloseHandle(h);raise Refused('BUSY')
   hd.append(h)
  yield
 finally:
  for h in hd:k.ReleaseMutex(h);k.CloseHandle(h)
def publication_near(rt,now,sec):import v345_collect as vc;return vc._slot_busy(rt,now,sec/60)or vc._in_flight(rt,now)
def live_runs(fd):
 nms=set()
 for pt in carry.CONFIRMED_NAME,carry.AMBIGUOUS_NAME:
  r=(cp.safe_read_json(fd/pt,{})or{}).get('run_id');ob=cp.safe_read_json(fd/r/'objects.json',{})if isinstance(r,str)and re.fullmatch(r'[0-9TZa-f-]+',r)else None
  if isinstance(ob,dict):nms|={r,*(m[1]for k in ob if(m:=re.match(_PC['slu'],k)))}
 return nms
def find(rt,kp):
 bs=rt if kp.root=='runtime'else rt.parent;ps=[kp.pattern.replace('<live>',r)for r in sorted(live_runs(bs/_PC['sp8']))]if'<live>'in kp.pattern else[kp.pattern]
 return[p for pt in ps for p in sorted(bs.glob(pt))if p.is_file()and not p.name.endswith(('.lock','.tmp'))]
def destination(rt,mb):
 r,_,rl=mb.partition('/');rls=[re.escape(k.pattern).replace(r'\*','[^/]*').replace('<live>',_PC['sov'])for k in KEEP if k.root==r]
 need('..'not in PurePosixPath(rl).parts and'\\'not in rl and':'not in rl and any(re.fullmatch(x,rl)for x in rls),_K[9]);out=(rt if r=='runtime'else rt.parent)/rl;cp.assert_no_reparse(out);return out
def whole(path):
 f0=l0=b''
 with path.open('rb')as f:
  while bk:=f.read(MB):
   if b'\0'in bk:return False
   f0,l0=f0 or bk.lstrip()[:1],bk.rstrip()[-1:]or l0
 return path.suffix!='.json'or(f0,l0)in((b'{',b'}'),(b'[',b']'))
tables=lambda con:[n for n,in con.execute(_PC['sp3'])if re.fullmatch(r'[a-z_]\w*',n)]
is_damage=lambda e:isinstance(e,UnicodeDecodeError)or(getattr(e,'sqlite_errorcode',None)or 0)&0xff in(sqlite3.SQLITE_CORRUPT,sqlite3.SQLITE_NOTADB)
count=lambda con,t:con.execute(f'SELECT count(*) FROM {t}').fetchone()[0]
class Writer:
 def __init__(s,ar,st):s.archive,s.stop,s.members=ar,st,{}
 def add(s,nm,cks,**mt):
  dg,sz=hashlib.sha256(),0
  with s.archive.open(nm+'.xz','w',force_zip64=True)as rw,lzma.open(rw,'wb',preset=XZ_PRESET)as out:
   for ck in cks:need(not s.stop(),'DEADLINE');dg.update(ck);sz+=len(ck);out.write(ck)
  s.members[nm]={'sha256':dg.hexdigest(),'bytes':sz,**mt}
def blocks(p):
 with p.open('rb')as f:
  while bk:=f.read(MB):yield bk
def table_chunks(con,tb,sn,sc):
 cur=con.execute(RECENT_PRICES,(sc,))if tb=='prices_daily'else con.execute(f'SELECT * FROM {tb}')
 while rs:=cur.fetchmany(CHUNK_ROWS):sn[0]+=len(rs);yield json.dumps(list(zip(*rs)),separators=(',',':'),ensure_ascii=False).encode()+b'\n'
def archives(tg,now=None):
 ls=((now or datetime.now(timezone.utc))+timedelta(days=1)).strftime(_PC['sot'])
 return sorted((p for p in tg.iterdir()if NAME.fullmatch(p.name)and p.name<=ls and p.is_file()),reverse=True)if tg.is_dir()else[]
def read_manifest(ar):doc=json.loads(ar.read(MANIFEST));need(isinstance(doc,dict)and doc.get('schema')==SCHEMA,_K[10]);return doc
def member_chunks(ar,nm,en):
 dg,sz=hashlib.sha256(),0
 with ar.open(nm+'.xz')as rw,lzma.open(rw)as f:
  while bk:=f.read(MB):sz+=len(bk);need(sz<=en['bytes'],_K[11]);dg.update(bk);yield bk
 need(sz==en['bytes']and dg.hexdigest()==en['sha256'],_K[11])
def verify(path,stop=lambda:False):
 try:
  with zipfile.ZipFile(path)as ar:
   doc=read_manifest(ar);need({n+'.xz'for n in doc['members']}|{MANIFEST}==set(ar.namelist()),_K[12])
   for nm,en in doc['members'].items():
    for _ in member_chunks(ar,nm,en):need(not stop(),'DEADLINE')
   return doc
 except(OSError,EOFError,ValueError,KeyError,TypeError,AttributeError,zipfile.BadZipFile,lzma.LZMAError)as e:raise Refused(_K[13])from e
def prune(tg,cfg,now=None):
 fd,ms,tot=archives(tg,now),{},0
 for p in fd:ms.setdefault(NAME.fullmatch(p.name)[1][:6],p)
 kp={*fd[:cfg[_LK[0]]],*list(ms.values())[:cfg[_LK[1]]]}
 for n,p in enumerate(fd):
  sz=p.stat().st_size;tot+=sz
  if n and(p not in kp or tot>cfg[_LK[2]]*MB):tot-=sz;p.unlink()
def refuse_shrink(tg,kd,now,clk=None):
 fl={k.pattern:k.floor for k in KEEP}|{'prices_daily':0}
 for p in archives(tg,clk):
  try:
   with zipfile.ZipFile(p)as ar:old=read_manifest(ar)[kd]
  except(OSError,ValueError,KeyError,zipfile.BadZipFile,Refused):continue
  need(not(lt:=[PurePosixPath(k).name for k,v in old.items()if now.get(k,0)<fl.get(k,.9 if kd=='rows'else 0)*v]),'SHRUNK_'+'+'.join(lt));return
def backup(rt,tg,cfg,*,seconds=900.,accept_shrink=False,now=None):
 end,now=time.monotonic()+seconds,now or datetime.now(timezone.utc);stop=lambda:time.monotonic()>end;tg.mkdir(parents=True,exist_ok=True);cp.assert_no_reparse(tg,check_file=False)
 for o in tg.iterdir():
  if TMP.fullmatch(o.name):o.unlink()
 need(shutil.disk_usage(tg).free>cfg[_LK[3]]*MB,'LOW_DISK');fn=tg/now.strftime(_PC['sot']);tmp=tg/f'.{fn.name}.tmp'
 fs=[(kp,p)for kp in KEEP for p in find(rt,kp)];stp=lambda:[(s.st_mtime_ns,s.st_size)for _,p in fs for s in(p.stat(),)];bf,dm=stp(),[]
 for kp,p in fs:
  if not whole(p):need(not kp.floor,'DAMAGED_'+p.name);dm.append(p)
 need((rt/DB).is_file(),_K[14]);con=store.connect(rt/DB,readonly=True)
 try:
  con.execute(_PC['sow']);ver=con.execute(_PC['scw']).fetchone();con.execute('BEGIN');nms,cls=tables(con),{}
  for(kp,_),(_,sz)in zip(fs,bf):cls[kp.pattern]=cls.get(kp.pattern,0)+sz
  accept_shrink or refuse_shrink(tg,'classes',cls,now)
  with tmp.open('w+b')as rw:
   with zipfile.ZipFile(rw,'w',zipfile.ZIP_STORED)as ar:
    out,rs,sc=Writer(ar,stop),{},str(now.date()-timedelta(days=RECENT_DAYS))
    for(kp,p),(mt,_)in zip(fs,bf):
     if p not in dm:out.add(f"{kp.root}/{p.relative_to(rt if kp.root=='runtime'else rt.parent).as_posix()}",blocks(p),mtime_ns=mt)
    for tb in nms:
     sn,[sq]=[0],con.execute(_PC['sp9'],(tb,)).fetchone();out.add('table/'+tb,table_chunks(con,tb,sn,sc),columns=[c[1]for c in con.execute(f'PRAGMA table_info({tb})')],sql=sq);rs[tb]=sn[0]
    accept_shrink or refuse_shrink(tg,'rows',rs,now);doc={'schema':SCHEMA,'created_utc':now.strftime(_PC['s5x']),'rows':rs,'classes':cls,'damaged':[p.name for p in dm],'members':out.members}
    ar.writestr(MANIFEST,json.dumps(doc,indent=1,sort_keys=True))
   rw.flush();os.fsync(rw.fileno())
  con.execute('COMMIT');need(con.execute(_PC['scw']).fetchone()==ver and all(a==b for(kp,_),a,b in zip(fs,stp(),bf)if kp.pattern!=RUN_LOG),_K[15]);verify(tmp,stop);os.replace(tmp,fn)
 except OSError as e:raise Refused('IO_'+type(e).__name__)from e
 except(sqlite3.Error,ValueError,KeyError,zipfile.BadZipFile)as e:raise Refused(_K[16]if is_damage(e)else'READ_'+type(e).__name__)from e
 finally:
  con.close()
  with contextlib.suppress(OSError):tmp.unlink(missing_ok=True)
 prune(tg,cfg,now);return fn,doc
full_copy_due=lambda tg,now:not any((tg/n).is_file()and 0<=now.timestamp()-(tg/n).stat().st_mtime<d*86400 for n,d in((FULL,FULL_DAYS),(FULL_TMP,1)))
def full_copy(rt,tg,cfg,*,seconds=900.,now=None):
 end=time.monotonic()+seconds;stop=lambda:time.monotonic()>end;lv,fn,tmp=rt/DB,tg/FULL,tg/FULL_TMP;need(lv.is_file(),_K[14]);tg.mkdir(parents=True,exist_ok=True);cp.assert_no_reparse(tg,check_file=False);tmp.unlink(missing_ok=True)
 need(shutil.disk_usage(tg).free>cfg[_LK[3]]*MB+lv.stat().st_size,'LOW_DISK');src,cpy=store.connect(lv,readonly=True),sqlite3.connect(tmp)
 try:
  need(seconds>0 and not stop(),'DEADLINE');src.backup(cpy,pages=4096,progress=lambda*_:need(not stop(),'DEADLINE'));cpy.execute(_PC['slq']);cpy.set_progress_handler(stop,100000)
  need(cpy.execute(_PC['slt']).fetchone()==('ok',)and tables(cpy),_K[16]);cpy.close()
  with tmp.open('r+b')as f:os.fsync(f.fileno())
  need(not fn.exists()or tmp.stat().st_size>=.5*fn.stat().st_size,'SHRUNK_'+FULL)
  if now:os.utime(tmp,(now.timestamp(),)*2)
  os.replace(tmp,fn);return fn
 except OSError as e:raise Refused('IO_'+type(e).__name__)from e
 except sqlite3.Error as e:raise Refused(_K[16]if is_damage(e)else'DEADLINE'if stop()else'READ_'+type(e).__name__)from e
 finally:
  src.close();cpy.close()
  if tmp.exists():
   with contextlib.suppress(OSError):
    tmp.write_bytes(b'')
    if now:os.utime(tmp,(now.timestamp(),)*2)
def run_daily(rt,seconds,now=None,full=False):
 rt,now=Path(rt),now or datetime.now(timezone.utc)
 if not is_production(rt):return _K[17]
 st,cd='SKIPPED',''
 try:
  cfg=load_config(rt);tg=Path(cfg['target'])
  if not full_copy_due(tg,now)if full else any(NAME.fullmatch(p.name)[1]==now.strftime('%Y%m%d')for p in archives(tg,now)):return _K[18]
  need(Path(tg.anchor).is_dir(),_K[19]);need(not publication_near(rt,now,seconds),_K[20]);st,t0='FAILED',time.monotonic()
  p,doc=(full_copy(rt,tg,cfg,seconds=seconds,now=now),{'damaged':()})if full else backup(rt,tg,cfg,seconds=seconds,now=now)
  dk=disk_number(tg);st,cd='OK',f"mb={p.stat().st_size//MB}.s={time.monotonic()-t0:.0f}.damaged={len(doc['damaged'])}{'.SAME_DISK'if dk is not None and dk==disk_number(rt)else''}"
 except Refused as e:cd=str(e)
 except Exception as e:cd=type(e).__name__
 cadence.append_run_log(rt,'full_copy'if full else'backup',st,re.sub(_PC['s8s'],'_',cd)[:80]);return f'{st}_{cd}'
def insert_rows(con,nm,en,ar,newer=False,stop=lambda:False):
 tb,cols=nm.partition('/')[2],en['columns'];need(re.fullmatch(r'[a-z_]\w*',tb)and all(re.fullmatch(r'\w+',c)for c in cols),_K[9])
 if not con.execute(_PC['sp7'],(tb,)).fetchone():need(re.match(rf'CREATE TABLE "?{tb}"?\s*\(',en['sql']),_K[9]);con.execute(en['sql'])
 (mn,th),nw=(','.join(p+c for c in cols)for p in('','excluded.')),newer and tb!='symbol_terminal'
 sql=f"INSERT {''if nw else'OR IGNORE '}INTO {tb}({mn}) VALUES({','.join('?'*len(cols))})"+(_K[28].format(mn,th)if nw else'');rst=b''
 for ck in chain(member_chunks(ar,nm,en),[b'\n']):
  need(not stop(),'DEADLINE');*ls,rst=(rst+ck).split(b'\n')
  for ln in ls:
   if ln:con.executemany(sql,zip(*json.loads(ln)))
def database_state(path,stop=lambda:False):
 if not path.is_file()or not path.stat().st_size:return'MISSING'
 con=None
 try:con=store.connect(path,readonly=True);con.set_progress_handler(stop,100000);return'PRESENT'if con.execute(_PC['slt']).fetchone()==('ok',)and tables(con)else'DAMAGED'
 except(sqlite3.Error,UnicodeDecodeError)as e:return'DAMAGED'if is_damage(e)else'UNREADABLE'
 finally:con and con.close()
def rebuild_indexes(con):
 for nm,in con.execute(_PC['sp4']).fetchall():con.execute(f'REINDEX "{nm}"')
def build_database(path,doc,ar,base=None,*,more=None,stop=lambda:False):
 nms,tmp=[n for n in doc['members']if n.startswith('table/')]if doc else[],path.with_name(f'.{path.name}.restore.tmp')
 for sf in'','-wal','-shm','-journal':Path(str(tmp)+sf).unlink(missing_ok=True)
 if base:
  with tmp.open('wb')as f:
   for bk in blocks(base):need(not stop(),'DEADLINE');f.write(bk)
 con=None
 try:
  con=store.connect(tmp);[con.execute(_PC[k])for k in('sox','soy','soz')];rebuild_indexes(con)
  with con:
   nw=base and nms and cp.parse_utc_iso(doc['created_utc']).timestamp()>base.stat().st_mtime
   for nm in nms:insert_rows(con,nm,doc['members'][nm],ar,nw,stop)
   need(base or all(count(con,t)==n for t,n in doc['rows'].items()),_K[21])
   if more:more(con)
   con.execute(_PC['sp5'],(int(time.time()),))
  need(con.execute(_PC['slt']).fetchone()==('ok',),_K[22]);con.execute(_PC['sa5'])
 except(sqlite3.Error,UnicodeDecodeError)as e:raise Refused(_K[22]if is_damage(e)else'BUILD_'+type(e).__name__)from e
 finally:con and con.close()
 with tmp.open('r+b')as f:os.fsync(f.fileno())
 return tmp
def swap_in(tmp,path,aside):
 mv,kp=[],aside/path.name
 try:
  aside.mkdir(parents=True,exist_ok=True)
  for o in(Path(str(path)+sf)for sf in('-wal','-shm')):
   if o.exists():os.replace(o,aside/o.name);mv.append(o)
  if path.exists():os.link(path,kp)
  os.replace(tmp,path)
 except OSError as e:
  for o in mv:
   with contextlib.suppress(OSError):os.replace(aside/o.name,o)
  kp.unlink(missing_ok=True)
  with contextlib.suppress(OSError):aside.rmdir()
  raise Refused('IN_USE')from e
digest=lambda p:hashlib.file_digest(p.open('rb'),'sha256').hexdigest()
def restore(rt,src,*,apply=False,overwrite=False,now=None,echo=print):
 doc,now=verify(src),now or datetime.now(timezone.utc);asd,act=rt/ASIDE/now.strftime('%Y%m%dT%H%M%SZ'),{}
 def mva(p):
  if p.exists():to=asd/p.relative_to(rt if p.is_relative_to(rt)else rt.parent);to.parent.mkdir(parents=True,exist_ok=True);os.replace(p,to)
 with zipfile.ZipFile(src)as ar:
  for nm,en in doc['members'].items():
   if nm.startswith('table/'):continue
   p=destination(rt,nm);st='MISSING'if not p.is_file()else'DAMAGED'if not whole(p)else'SAME'if digest(p)==en['sha256']else'DIFFERENT'
   wr=st in('MISSING','DAMAGED')or st=='DIFFERENT'and overwrite;act[nm]=f"{st} {'RESTORE'if wr else'KEEP'}"
   if wr and apply:rw=b''.join(member_chunks(ar,nm,en));mva(p);cp.atomic_write_bytes(p,rw);os.utime(p,ns=(en['mtime_ns'],)*2)
  p=rt/DB;cp.assert_no_reparse(p);st=database_state(p);need(st!='UNREADABLE',_K[23]);act['database']=f"{st} {_K[24]if st=='PRESENT'else'REBUILD'}"
  if apply:
   p.parent.mkdir(parents=True,exist_ok=True)
   if st=='PRESENT':
    con=store.connect(p)
    try:
     with con:
      con.execute(_PC['sd5'])
      for nm in doc['members']:
       if nm.startswith('table/'):insert_rows(con,nm,doc['members'][nm],ar,newer=overwrite)
    finally:store.close_safely(con)
   else:fl=src.parent/FULL;swap_in(build_database(p,doc,ar,fl if fl.is_file()and database_state(fl)=='PRESENT'else None),p,asd/p.parent.relative_to(rt))
 for nm,ac in act.items():ac=='SAME KEEP'or echo(f'{ac:26} {nm}')
 echo(json.dumps({'backup':src.name,'created_utc':doc['created_utc'],'applied':apply,'rows':doc['rows'],'same':sum(a=='SAME KEEP'for a in act.values())}));return act
def probe(rt):
 p=Path(rt)/DB
 if not p.is_file()or not p.stat().st_size:return'MISSING'
 con=None
 try:
  con=store.connect(p,readonly=True);nms=tables(con)
  for nm in nms:con.execute(f'SELECT * FROM {nm} LIMIT 1').fetchone()
  return''if nms else'NO_TABLES'
 except(sqlite3.Error,UnicodeDecodeError)as e:return str(e)if is_damage(e)else''
 finally:con and con.close()
def repair(rt,why,seconds,now=None):
 rt=Path(rt)
 if not is_production(rt):return False
 now,end=now or datetime.now(timezone.utc),time.monotonic()+seconds;stop,p=lambda:time.monotonic()>end,rt/DB
 lg=lambda st,cd='':cadence.append_run_log(rt,'pit_repair',st,re.sub(_PC['s8s'],'_',str(cd))[:80])
 stp=lambda:[(q.stat().st_mtime_ns,q.stat().st_size)for q in(p,Path(f'{p}-wal'))if q.exists()and q.stat().st_size];lg('SUSPECT',why)
 try:
  tg=Path(load_config(rt)['target']);fl=tg/FULL
  def usb():need(fl.is_file()or archives(tg,now),'NO_BACKUP');need(not any((rt/DAMAGED).glob(now.strftime('%Y%m%dT*'))),'DONE_TODAY')
  why in('step','pool')or usb();need(seconds>=REPAIR_SECONDS,'NO_TIME');need(not publication_near(rt,now,seconds),_K[20]);cp.assert_no_reparse(p);bf,st=stp(),database_state(p,stop)
  if st=='PRESENT'and why in('step','pool'):
   con=store.connect(p)
   try:con.set_progress_handler(stop,100000);rebuild_indexes(con)
   except sqlite3.Error as e:
    if is_damage(e):st='DAMAGED'
    else:raise
   finally:con.close()
   if st=='PRESENT':raise Refused('REINDEXED')
  usb();need(st in('MISSING','DAMAGED'),'HEALTHY'if st=='PRESENT'else st);lg('CONFIRMED',st)
  try:p.exists()and os.rename(p,p)
  except OSError as e:raise Refused('IN_USE')from e
  p.parent.mkdir(parents=True,exist_ok=True);need(shutil.disk_usage(p.parent).free>2*max((q.stat().st_size for q in(fl,p)if q.is_file()),default=0),'LOW_DISK');src=doc=None
  for src in archives(tg,now):
   with contextlib.suppress(Refused):doc=verify(src,stop);break
  import v345_collect as vc;tmp,tl=None,b''
  with contextlib.suppress(OSError):tl=(rt/_PC['slp']).read_bytes()[-65536:]
  for n,bs in enumerate(([fl]*2 if fl.is_file()else[])+([None]if doc else[])):
   if bs and not bs.is_file():continue
   ag,sc=f"age_h={(now.timestamp()-bs.stat().st_mtime)/3600:.0f}"if bs else'NONE',str((datetime.fromtimestamp(bs.stat().st_mtime,timezone.utc)-timedelta(days=1)).date())if bs else''
   lg('COPY',f"full={ag}.backup={src.stem[6:]if doc else'NONE'}")
   try:
    with zipfile.ZipFile(src)if doc else contextlib.nullcontext()as ar:tmp=build_database(p,doc,ar,bs,more=lambda con:lg('BARS',f'symbols={vc.refill_prices(rt,con,sc,stop)}'),stop=stop)
    break
   except(Refused,OSError)as e:
    lg('COPY_FAILED',e if isinstance(e,Refused)else type(e).__name__);need(not stop(),'DEADLINE')
    if bs and database_state(bs,stop)=='DAMAGED':bs.unlink()
    elif bs and n:need(st=='MISSING'or b'\tCOPY_NOT_READ'in tl,_K[26])
  need(tmp,_K[25])
  with hold(OPERATION_MUTEXES):need(stp()==bf,_K[15]);swap_in(tmp,p,asd:=rt/DAMAGED/now.strftime('%Y%m%dT%H%M%SZ'))
  lg('OK',f's={time.monotonic()-end+seconds:.0f}.old_file={asd.name}');return True
 except Refused as e:lg('REFUSED',e)
 except Exception as e:lg('FAILED',type(e).__name__)
 finally:
  with contextlib.suppress(OSError):p.with_name(f'.{p.name}.restore.tmp').unlink(missing_ok=True)
 return False
def main(argv=None):
 p=argparse.ArgumentParser();A=p.add_argument;A('job',choices=('backup','list','verify','restore'));A('--runtime-root',type=Path,default=Path(__file__).resolve().parents[1]);A('--target',type=Path);A('--from',dest='source',type=Path);A('--seconds',type=float,default=900.);A('--accept-shrink',action='store_true',help=_PC['sp0']);A('--apply',action='store_true',help=_PC['sp1']);A('--overwrite',action='store_true',help=_PC['sp2']);a=p.parse_args(argv);rt=Path(os.path.abspath(a.runtime_root))
 try:
  need((rt/_K[29]).is_file(),_K[27]);cp.assert_no_reparse(rt,check_file=False);cfg=load_config(rt);tg,now,rl=a.target or Path(cfg['target']),datetime.now(timezone.utc),is_production(rt)
  if a.job=='list':
   for q in[*archives(tg),*tg.glob(FULL)]:print(f'{q.stat().st_size/MB:8.1f} MB  {q}')
   return 0
  if a.job=='backup':
   need(not(rl and publication_near(rt,now,a.seconds)),_K[20])
   with hold([COLLECTOR_MUTEX]if rl else[]):q,doc=backup(rt,tg,cfg,seconds=a.seconds,accept_shrink=a.accept_shrink,now=now)
   print(json.dumps({'backup':str(q),'mb':round(q.stat().st_size/MB,1),'rows':doc['rows'],'damaged':doc['damaged']}));return 0
  src=a.source or next(iter(archives(tg)),None);need(src is not None and src.is_file(),'NO_BACKUP')
  if a.job=='verify':doc=verify(src);print(json.dumps({'verified':str(src),'created_utc':doc['created_utc'],'rows':doc['rows']}));return 0
  need(not(rl and a.apply and publication_near(rt,now,a.seconds)),_K[20])
  with hold([COLLECTOR_MUTEX,*OPERATION_MUTEXES]if rl and a.apply else[]):restore(rt,src,apply=a.apply,overwrite=a.overwrite,now=now)
  a.apply or print(_PC['sp6']);return 0
 except(Refused,OSError,ValueError,sqlite3.Error)as e:print('STATE_BACKUP_REFUSED',e if isinstance(e,Refused)else f'{type(e).__name__} {e}',file=sys.stderr);return 2
if __name__=='__main__':sys.exit(main())
