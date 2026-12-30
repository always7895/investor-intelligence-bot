#!/usr/bin/env python3
import argparse,ctypes,json,math,os,re,shutil,sqlite3,stat,subprocess,sys,tempfile,time,uuid
from datetime import datetime,timezone
from pathlib import Path
from typing import NamedTuple
sys.path.insert(0,str(Path(__file__).resolve().parent))
import core_primitives as cp,ranking_write_policy as carry,v342_cadence as cadence
_PC=cp.py_cat()

DAY=86400.
MB=1<<20
LOW_DISK_BYTES=25<<30
COMPACT_MIN_BYTES=50*MB
STATE='data/v342-publication/retention.json'
HEX='[0-9a-f]{32}'


class Rule(NamedTuple):
    key: str
    root: str
    folder: str
    name: str
    keep: int
    days: float
    max_mb: float
    why: str


INF=float('inf')
_RCFG=(cp.safe_read_json(Path(__file__).resolve().parents[1]/'config/bottleneck-search-catalog-v1.json')or{}).get('retention_cfg')or{}
RULES=tuple(Rule(k,rt,fd,nm,kp,dy,INF if mx is None else mx,wy)for k,rt,fd,nm,kp,dy,mx,wy in _RCFG.get('rules',()))

DATABASES=tuple((k,rt,rel,tuple(stmts))for k,rt,rel,stmts in _RCFG.get('databases',()))

COMPRESSED=(('install',_PC['slm']),('runtime',_PC['sb1']),('runtime','data/cache/nonsec_fundamentals'))


def is_link(entry):
    return entry.is_symlink() or entry.is_junction()


def roots(runtime):
    runtime=Path(os.path.abspath(runtime))
    cp.assert_no_reparse(runtime,check_file=False,err='RETENTION_ROOT_REFUSED')
    install=runtime.parent
    if not ((runtime/'scripts/v342_cycle.py').is_file() and (runtime/'data/cache').is_dir() and (install/'V342State').is_dir()):
        raise ValueError('RETENTION_ROOT_REFUSED')
    found={'runtime':runtime,'install':install,'backups':install.with_name(install.name+'-Backups')}
    local=os.environ.get('LOCALAPPDATA')
    if local and os.path.normcase(install)==os.path.normcase(os.path.abspath(Path(local)/_PC['sls'])):
        found.update(temp=Path(tempfile.gettempdir()),home=Path.home())
        if os.environ.get('APPDATA'):
            found['appdata']=Path(os.environ['APPDATA'])
    return found


def complete_runtime(path):
    return all((path/name).is_file() for name in('scripts/v342_cycle.py','config/v342-publication-cadence.json',_PC['slp']))


def complete_backup(path):
    return cp.safe_read_json(path/'BACKUP-COMPLETE.json',{}).get('schema')=='V342_WRAPPER_BACKUP_V1' and complete_runtime(path/'runtime')


COMPLETE={'previous':complete_runtime,'backups':complete_backup}


def version_of(path):
    return next((v for p in(path,path/'runtime') if (v:=cp.safe_read_json(p/'config/v342-publication-cadence.json',{}).get('version'))),None)


def last_used(rule,path):
    log={'previous':path/_PC['slp'],'backups':path/'BACKUP-COMPLETE.json'}.get(rule.key)
    return (log if log and log.is_file() else path).stat().st_mtime


def protected(rule,base,folder):
    if rule.key=='snapshots':
        names=set()
        try:
            for pointer in(carry.CONFIRMED_NAME,carry.AMBIGUOUS_NAME):
                if (folder/pointer).exists():
                    run=json.loads((folder/pointer).read_text('utf-8'))['run_id']
                    objects=json.loads((folder/run/'objects.json').read_text('utf-8'))
                    names|={run,*(m[1] for k in objects if (m:=re.match(_PC['slu'],k)))}
                    names.add(json.loads(objects.get(f'snapshot:{run}:{carry.SEALED_MANIFEST_KEY}') or '{}').get('core_run_id'))
        except(OSError,ValueError,KeyError,TypeError):
            return None
        return names
    if rule.key=='v3_facts':
        cache=base.parent/'Cache'
        newer=lambda path:any(p.is_file() and p.stat().st_mtime>path.stat().st_mtime for p in(cache/_PC['s4j']/path.name,cache/'sec_pit'/(path.name+'.gz')))
        return {path.name for path in folder.iterdir() if not newer(path)}
    return set()


def budget_plan(sizes_mb,protected_names,max_mb,keep=1):
    if not isinstance(sizes_mb,(list,tuple)) or isinstance(keep,bool) or not isinstance(keep,int) or keep<0:
        return []
    if isinstance(max_mb,bool) or not isinstance(max_mb,(int,float)):
        return []
    try:
        cap=float(max_mb)
    except OverflowError:
        cap=INF if max_mb>0 else -INF
    if math.isnan(cap) or cap<=0.0:
        return []
    if math.isinf(cap):
        return []
    safe={n for n in protected_names if isinstance(n,str) and n} if isinstance(protected_names,(set,frozenset,list,tuple)) else set()
    seen,gone,used,idx=set(),[],0.0,0
    for row in sizes_mb:
        if not isinstance(row,(list,tuple)) or len(row)!=2:
            continue
        name,raw=row
        if not isinstance(name,str) or not name or name in seen or isinstance(raw,bool) or not isinstance(raw,(int,float)):
            continue
        try:
            sz=float(raw)
        except OverflowError:
            continue
        if not math.isfinite(sz) or sz<0.0:
            continue
        seen.add(name)
        if idx<keep or name in safe:
            used+=sz
        elif used+sz>cap:
            gone.append(name)
        else:
            used+=sz
        idx+=1
    return gone


def plan(rule,base,now,strict=False,running=None):
    days=max(1.,rule.days/4) if strict and rule.days>1 else rule.days
    keep=min(rule.keep,10) if strict else rule.keep
    items,safe=[],set()
    for folder in (base.glob(rule.folder) if rule.folder else [base]):
        if not folder.is_dir():
            continue
        cp.assert_no_reparse(folder,check_file=False,err='RETENTION_LINK_REFUSED')
        with os.scandir(folder) as entries:
            found=[Path(e.path) for e in entries if re.fullmatch(rule.name,e.name) and not is_link(e)]
        names=protected(rule,base,folder) if found else set()
        if names is None:
            continue
        safe|=names
        items+=[(last_used(rule,p),p) for p in found]
    items.sort(reverse=True)
    complete=COMPLETE.get(rule.key)
    broken=[(when,p) for when,p in items if complete and not complete(p)]
    items=[i for i in items if i not in broken]
    if rule.key=='backups':
        safe|=set([p.name for _,p in items if version_of(p) not in(None,running)][:1])
    gone,total=[],0
    for n,(when,path) in enumerate(items):
        size=tree_bytes(path) if rule.max_mb<INF else path.stat().st_size
        old=not days or now-when>days*DAY
        full=total+size>rule.max_mb*MB and (n>0 or now-when>DAY)
        if n>=keep and path.name not in safe and (old or full):
            gone.append(path)
        else:
            total+=size
    if items:
        ours=lambda p:rule.key=='previous' or (p/'quiesce/PRE-COMPLETE.json').is_file() or (p/'BACKUP-COMPLETE.json').is_file()
        gone+=[p for when,p in broken if now-when>2*DAY and ours(p)]
    return gone


def tree_bytes(path):
    if not path.is_dir():
        return path.stat().st_size
    total=0
    with os.scandir(path) as entries:
        for e in entries:
            if not is_link(e):
                total+=tree_bytes(Path(e.path)) if e.is_dir(follow_symlinks=False) else e.stat(follow_symlinks=False).st_size
    return total


def remove(path,stop):
    if path.is_dir() and not is_link(path):
        freed=0
        with os.scandir(path) as entries:
            children=list(entries)
        for e in children:
            if stop():
                raise TimeoutError('RETENTION_DEADLINE')
            freed+=remove(Path(e.path),stop)
        path.rmdir()
        return freed
    info=path.lstat()
    try:
        path.unlink()
    except PermissionError:
        if is_link(path):
            raise
        os.chmod(path,stat.S_IWRITE)
        path.unlink()
    return info.st_size


def delete(rule,path,stop):
    if rule.key in COMPLETE or rule.key=='staging':
        path=path.rename(path.with_name('V342.trash.'+uuid.uuid4().hex))
    return remove(Path('\\\\?\\'+str(path)) if os.name=='nt' else path,stop)


def compact(path,statements,last_mb,stop):
    before=path.stat().st_size
    if before<max(COMPACT_MIN_BYTES,1.25*last_mb*MB) or shutil.disk_usage(path.parent).free<2*before:
        return 0,last_mb
    copy=path.with_name(path.name+'.compact')
    wal=path.with_name(path.name+'-wal')
    stamp=lambda:(path.stat().st_mtime_ns,path.stat().st_size,wal.exists())
    con=sqlite3.connect(path,timeout=5)
    try:
        con.execute('PRAGMA busy_timeout=5000')
        if wal.exists():
            busy_wal=con.execute('PRAGMA wal_checkpoint(PASSIVE)').fetchone()
            if busy_wal and busy_wal[0]:
                return 0,last_mb
        con.set_progress_handler(lambda:int(stop()),100000)
        for sql in statements:
            con.execute(sql)
        con.commit()
        copy.unlink(missing_ok=True)
        if wal.exists():
            con.execute('PRAGMA wal_checkpoint(TRUNCATE)')
        mode=con.execute(_PC['slq']).fetchone()
        if not mode or str(mode[0]).lower()!='delete' or wal.exists():
            return 0,last_mb
        start=stamp()
        con.execute('VACUUM INTO ?',(str(copy),))
        with sqlite3.connect(copy) as check:
            good=check.execute(_PC['slt']).fetchone()==('ok',)
        check.close()
        con.close()
        with copy.open('r+b') as f:
            os.fsync(f.fileno())
        if not good or start[2] or stamp()!=start:
            return 0,last_mb
        os.replace(copy,path)
        with sqlite3.connect(path,timeout=5) as c2:
            c2.execute(_PC['sa5'])
        size=path.stat().st_size
        return before-size,-(-size//MB)
    finally:
        con.close()
        copy.unlink(missing_ok=True)


def mutex_busy(name):
    if os.name!='nt':
        return False
    k=ctypes.WinDLL('kernel32')
    k.CreateMutexW.restype=ctypes.c_void_p
    handle=ctypes.c_void_p(k.CreateMutexW(None,False,name))
    if not handle:
        return True
    try:
        if k.WaitForSingleObject(handle,0) not in(0,0x80):
            return True
        k.ReleaseMutex(handle)
        return False
    finally:
        k.CloseHandle(handle)


def busy(runtime,now,minutes,in_collector):
    import v345_collect
    if cadence.overlaps_slot(now,minutes) or v345_collect._in_flight(runtime,now) or mutex_busy(_PC['sln']) or mutex_busy(_PC['slo']):
        return 'PUBLICATION'
    return '' if in_collector or not mutex_busy(_PC['slr']) else 'COLLECTOR'


def run(runtime,*,apply=False,in_collector=False,daily=False,seconds=900.,now=None,echo=print):
    where=roots(runtime)
    runtime=where['runtime']
    now=now or datetime.now(timezone.utc)
    low={d for p in where.values() if p.is_dir() and shutil.disk_usage(p).free<LOW_DISK_BYTES for d in[p.drive]}
    state=cp.safe_read_json(runtime/STATE,{}) or {}
    if daily and state.get('day')==str(now.date()) and not low:
        return {}
    end=time.monotonic()+seconds
    checked=[time.monotonic(),'']
    def stop():
        if not checked[1] and time.monotonic()-checked[0]>5:
            checked[:]=time.monotonic(),busy(runtime,datetime.now(timezone.utc),1,in_collector)
        return bool(checked[1]) or time.monotonic()>end
    reason=busy(runtime,now,seconds/60,in_collector) if apply else ''
    if reason:
        cadence.append_run_log(runtime,'retention','SKIPPED','BUSY_'+reason)
        echo(f'skipped, nothing deleted: a {reason.lower()} is running or due; the collector tries again every hour')
        return {}
    if low:
        free=min(shutil.disk_usage(p).free for p in where.values() if p.is_dir())>>30
        echo(f'WARNING low disk space: {free} GB free, stricter limits apply')
        apply and cadence.append_run_log(runtime,'retention','LOW_DISK',f'free_gb={free}')
    freed,failed={},0
    for rule in RULES:
        base=where.get(rule.root)
        if base is None or not base.is_dir():
            continue
        try:
            doomed=plan(rule,base,now.timestamp(),base.drive in low,version_of(runtime))
        except(OSError,ValueError):
            failed+=1
            continue
        for path in doomed:
            if apply and stop():
                break
            try:
                size=delete(rule,path,stop) if apply else tree_bytes(path)
            except(OSError,ValueError):
                failed+=1
                continue
            freed[rule.key]=freed.get(rule.key,0)+size
            apply or echo(f'{rule.key:10}{size/MB:10.1f} MB  {path}  ({rule.why})')
    sizes=dict(state.get('db_mb') or {})
    for key,root,name,statements in DATABASES if apply else ():
        path=where[root]/name
        if path.is_file() and not stop():
            try:
                cp.assert_no_reparse(path)
                got,sizes[key]=compact(path,statements,sizes.get(key,0),stop)
                freed[key]=got
            except(OSError,ValueError,sqlite3.Error):
                failed+=1
    comp_dirs=[where[r]/n for r,n in COMPRESSED if r in where]
    for sub in(_PC['sb1'],'data/cache/nonsec_fundamentals'):
        comp_dirs+=[*where['install'].glob(f'V342.previous.*/{sub}'),*(where['backups'].glob(f'*/runtime/{sub}') if where['backups'].is_dir() else ())]
    for folder in (comp_dirs if apply and os.name=='nt' else ()):
        if stop():
            break
        try:
            if folder.is_dir():
                need=not (folder.stat().st_file_attributes&stat.FILE_ATTRIBUTE_COMPRESSED)
                if not need:
                    with os.scandir(folder) as it:
                        need=any(not is_link(e) and not (e.stat(follow_symlinks=False).st_file_attributes&stat.FILE_ATTRIBUTE_COMPRESSED) for e in it)
                if need:
                    cp.assert_no_reparse(folder,check_file=False)
                    subprocess.run(['compact','/c',f'/s:{folder}'],capture_output=True,timeout=max(60,int(end-time.monotonic())),check=True)
        except(OSError,ValueError,subprocess.SubprocessError):
            failed+=1
    if apply:
        cp.atomic_write_json(runtime/STATE,{'day':'' if stop() else str(now.date()),'db_mb':sizes})
        parts=[f'{k}={v//MB}' for k,v in sorted(freed.items(),key=lambda i:-i[1]) if v>=MB]
        line=f'mb={sum(freed.values())//MB}'+(f'.failed={failed}' if failed else '')
        for part in parts:
            line+='.'+part if len(line)+len(part)<80 else ''
        cadence.append_run_log(runtime,'retention','OK',line)
    echo(f"{'freed' if apply else 'would free'} {sum(freed.values())/MB:.1f} MB "+json.dumps({k:round(v/MB,1) for k,v in freed.items()})+f' failed={failed}')
    return freed


def main(argv=None):
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--runtime-root',type=Path,required=True)
    p.add_argument('--apply',action='store_true')
    p.add_argument('--seconds',type=float,default=900.)
    a=p.parse_args(argv)
    try:
        if a.apply:
            import state_backup
            with state_backup.hold([state_backup.COLLECTOR_MUTEX] if state_backup.is_production(a.runtime_root) else []):
                run(a.runtime_root,apply=True,seconds=a.seconds)
        else:
            run(a.runtime_root,apply=False,seconds=a.seconds)
    except Exception as e:
        if type(e).__name__=='Refused' or isinstance(e,ValueError):
            print('RETENTION_REFUSED',e,file=sys.stderr)
            return 2
        raise
    return 0


if __name__=='__main__':
    sys.exit(main())
