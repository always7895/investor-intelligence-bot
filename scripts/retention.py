#!/usr/bin/env python3
"""Delete this project's own old files. Lists only by default; --apply deletes.

Runs once a day from v345_collect.main and at the end of an install. Two prunes stay with their collector, because
it edits the matching in-memory ledger in the same step: Cache/sec_companyfacts (4 GB, 30 days) and the bar files of
names no roster lists (30 days)."""
import argparse,ctypes,json,os,re,shutil,sqlite3,stat,subprocess,sys,tempfile,time,uuid
from datetime import datetime,timezone
from pathlib import Path
from typing import NamedTuple
sys.path.insert(0,str(Path(__file__).resolve().parent))
import core_primitives as cp,ranking_write_policy as carry,v342_cadence as cadence

DAY=86400.
MB=1<<20
LOW_DISK_BYTES=25<<30
COMPACT_MIN_BYTES=50*MB
STATE='data/v342-publication/retention.json'
HEX='[0-9a-f]{32}'


class Rule(NamedTuple):
    key: str      # class name in run.log
    root: str     # which allow-listed root
    folder: str   # folder below the root, may hold a wildcard
    name: str     # full match on the entry name
    keep: int     # newest entries that always stay
    days: float   # older than this goes
    max_mb: float # then the oldest go until the class fits
    why: str


INF=float('inf')
# Never add data/cache/track_record.jsonl: it is the only copy of what we published.
RULES=(
    Rule('trash','install','',rf'V342\.trash\.{HEX}',0,0,INF,'folder this script had already condemned when it was stopped'),
    Rule('trash','backups','',rf'V342\.trash\.{HEX}',0,0,INF,'same, among the backups'),
    Rule('previous','install','',rf'V342\.previous\.{HEX}',1,0,INF,'replaced runtime, one per install; the newest is the way back'),
    Rule('staging','install','',rf'(V342\.(stage|unconfirmed|previous\.(rbaside|probe))|V342Src)\.{HEX}',0,2,INF,'left by an interrupted install or rollback'),
    Rule('backups','backups','',r'[\w.-]+',1,14,INF,'install backup; the newest complete one is the rollback base, older ones for when that one is the bad release'),
    Rule('aside','runtime','data/restore-aside',r'\d{8}T\d{6}Z',0,30,INF,'files a restore replaced'),
    Rule('pit_damaged','runtime','data/pit-damaged',r'\d{8}T\d{6}Z',0,7,INF,'damaged database the collector replaced'),
    Rule('tmp','runtime','data/cache',r'(freshness-read|sealed-sync)-[0-9a-f]{32}\.json|sealed-sync-retry-\d{8}T\d{6}Z-[0-9a-f]{12}\.json',0,1,INF,'upload staging of a publication that was killed'),
    Rule('tmp','runtime','data/**',r'\..+\.tmp|.+\.sqlite\.compact',0,1,INF,'write that never finished'),
    Rule('tmp','install','Cache/**',r'\..+\.tmp|.+\.sqlite\.compact',0,1,INF,'write that never finished'),
    Rule('snapshots','runtime','data/v342-snapshots',r'\d{8}T\d{6}Z-[0-9a-f]{12}',30,0,INF,'sealed runs; the confirmed and the pending one stay as well'),
    Rule('outcomes','runtime','data/v342-publication/outcomes',rf'{HEX}\.json',10,0,INF,'one receipt per publication'),
    Rule('logs','runtime','data/v342-publication',r'run\.log\.1',0,30,INF,'rotated log'),
    Rule('news','runtime','data/cache/news_radar/http',r'.+\.json',0,2,INF,'feed responses; no feed is cached longer'),
    Rule('sec_core','runtime','data/v342-sec-core/run-data/source-cache*',r'[0-9a-f]{64}\.(body|meta\.json)',0,2,INF,'sec_core_b33 refuses entries older than 24 h'),
    Rule('free_src','runtime','data/cache/free_sources',rf'{HEX}\.bin',0,14,INF,'response of a URL no config lists any more'),
    Rule('v3_facts','runtime','data/cache/v3/companyfacts',r'CIK\d{10}\.json',0,2,INF,'November copy that readers prefer to the fresh one in Cache'),
    Rule('legacy','runtime','data/cache/v21',r'companyfacts|business_profiles|candidate_seed.*\.json|.+\.source-v1\.json',0,14,INF,'no reader since v3'),
    Rule('legacy','runtime','data/cache',r'v21[23]_.+\.(json|txt)|v21_public_snapshot_upload\.json|top20_public_latest\.json|source_plan_public_latest\.json|company_deep_reports_latest\.json|options_carry_forward\.json|market_quotes_options\.json|revenue_guidance_release_checks\.json|public_snapshot_metadata\.json|freshness-watch\.jsonl|leopold_positions_latest\.json|cision_interim_revenue\.json|alphavantage-budget\.json|sec_universe_shards',0,14,INF,'no reader, or the reader ignores a file this old'),
    Rule('legacy','runtime','data/cache',r'taifex_options_eod_latest\.json',0,1,INF,'duplicate of taifex-options-eod-latest.json'),
    Rule('legacy','runtime','data',r'bootstrap|sources',0,14,INF,'no reader since v21'),
    Rule('legacy','runtime','data/cache',r'(alphavantage-budget|cision_interim_revenue)\.json',0,14,INF,'no reader'),
    Rule('legacy','runtime','data/v342-sec-core/output',r'(b36-sec-universe|v342-options-filtered|v345-macro-cached-rotation)\.json',0,14,INF,'no reader and no writer since v19.5.0'),
    Rule('legacy','runtime','data/v342-sec-core/run-data',r'(filings|guidance-status|leopold-original-proof|leopold_original|leopold_positions_latest|market-disclosures|original_bottleneck|original_method-calls|prices-no-quote|serenity_original|serenity_signals_latest|verification)\.json|steps',0,14,INF,'same; the four files of the last run have other names'),
    Rule('taifex','install','local-observations/taifex',r'.+\.(json|tmp)',1,14,INF,'the scheduled download overwrites one file'),
    Rule('wrangler','runtime','cloud/node_modules/.cache/wrangler',r'.+',0,7,INF,'account cache; wrangler rebuilds it'),
    Rule('wrangler','appdata','xdg.config/.wrangler/logs',r'wrangler-.+\.log',0,3,50,'one log per KV call'),
    Rule('wrangler','home','.wrangler/logs',r'wrangler-.+\.log',0,3,50,'one log per KV call'),
    Rule('temp','temp','',r'(rwc|kvr|klc|kvm|sk|t13p1)-[a-z0-9_]{8}|v342w-empty-'+HEX+r'|s1-seed-\d{8}T\d{6}Z\.tar\.gz',0,1,INF,'left by our tests, by v342.ps1 and by an upload of the standby seed that was cut off'),
)

# database, statements that shrink it. No query uses the two indexes, and no bar older than the three years a card draws is read.
DATABASES=(
    ('pit','runtime','data/cache/global_pit.sqlite',("DROP INDEX IF EXISTS ix_fund_pit_scan","DROP INDEX IF EXISTS ix_prices_day","DELETE FROM prices_daily WHERE trade_date<date('now','-1110 days')")),
    ('pit_eval','install','Cache/pit_eval_cache.sqlite',()),
    ('s1','install','Cache/system_one_cache.sqlite',("DELETE FROM s1_decisions WHERE ts<CAST(strftime('%s','now','-30 days')AS INTEGER)",)),
)

# Marked for NTFS compression: the thousands of JSON files here take 60-70% less room, each from its next write on.
COMPRESSED=(('install','Cache/sec_companyfacts/ciks'),('runtime','data/cache/universe_prices/bars'))


def is_link(entry):
    return entry.is_symlink() or entry.is_junction()


def roots(runtime):
    """The folders this script may touch. Raises unless `runtime` is an installed runtime of ours."""
    runtime=Path(os.path.abspath(runtime))
    cp.assert_no_reparse(runtime,check_file=False,err='RETENTION_ROOT_REFUSED')
    install=runtime.parent
    if not ((runtime/'scripts/v342_cycle.py').is_file() and (runtime/'data/cache').is_dir() and (install/'V342State').is_dir()):
        raise ValueError('RETENTION_ROOT_REFUSED')
    found={'runtime':runtime,'install':install,'backups':install.with_name(install.name+'-Backups')}
    local=os.environ.get('LOCALAPPDATA')
    # the per-user folders belong to the production install, not to a sandbox copy of it
    if local and os.path.normcase(install)==os.path.normcase(os.path.abspath(Path(local)/'InvestorIntelligence')):
        found.update(temp=Path(tempfile.gettempdir()),home=Path.home())
        if os.environ.get('APPDATA'):
            found['appdata']=Path(os.environ['APPDATA'])
    return found


def complete_runtime(path):
    return all((path/name).is_file() for name in('scripts/v342_cycle.py','config/v342-publication-cadence.json','data/v342-publication/run.log'))


def complete_backup(path):
    return cp.safe_read_json(path/'BACKUP-COMPLETE.json',{}).get('schema')=='V342_WRAPPER_BACKUP_V1' and complete_runtime(path/'runtime')


COMPLETE={'previous':complete_runtime,'backups':complete_backup}


def version_of(path):
    """Version of a runtime, or of the runtime inside an install backup."""
    return next((v for p in(path,path/'runtime') if (v:=cp.safe_read_json(p/'config/v342-publication-cadence.json',{}).get('version'))),None)


def last_used(rule,path):
    """A moved or copied runtime keeps the folder time of its own install, so its last log line dates it."""
    log={'previous':path/'data/v342-publication/run.log','backups':path/'BACKUP-COMPLETE.json'}.get(rule.key)
    return (log if log and log.is_file() else path).stat().st_mtime


def protected(rule,base,folder):
    """Names that stay whatever their age. None means it cannot be decided, so nothing of the class goes."""
    if rule.key=='snapshots':
        names=set()
        try:
            for pointer in(carry.CONFIRMED_NAME,carry.AMBIGUOUS_NAME):
                if (folder/pointer).exists():
                    run=json.loads((folder/pointer).read_text('utf-8'))['run_id']
                    objects=json.loads((folder/run/'objects.json').read_text('utf-8'))
                    names|={run,*(m[1] for k in objects if (m:=re.match(r'snapshot:(\d{8}T\d{6}Z-[0-9a-f]{12}):',k)))}
                    names.add(json.loads(objects.get(f'snapshot:{run}:{carry.SEALED_MANIFEST_KEY}') or '{}').get('core_run_id'))
        except(OSError,ValueError,KeyError,TypeError):
            return None
        return names
    if rule.key=='v3_facts':
        cache=base.parent/'Cache'
        newer=lambda path:any(p.is_file() and p.stat().st_mtime>path.stat().st_mtime for p in(cache/'sec_companyfacts/ciks'/path.name,cache/'sec_pit'/(path.name+'.gz')))
        return {path.name for path in folder.iterdir() if not newer(path)}
    return set()


def plan(rule,base,now,strict=False,running=None):
    """Paths of one class that should go, oldest last."""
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
        # after a repair or a second try of a release the newest copy holds the running version, and that is no way back
        safe|=set([p.name for _,p in items if version_of(p) not in(None,running)][:1])
    gone,total=[],0
    for n,(when,path) in enumerate(items):
        size=path.stat().st_size
        old=not days or now-when>days*DAY
        full=total+size>rule.max_mb*MB and (n>0 or now-when>DAY)
        if n>=keep and path.name not in safe and (old or full):
            gone.append(path)
        else:
            total+=size
    if items:
        # an unfinished backup may be the one an install is writing now, and any other folder there is not ours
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
    """Delete a file or a tree without following links; returns the bytes freed."""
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
        # a rename is atomic and fails while anything inside is open, so no half-deleted copy can pass for a rollback base
        path=path.rename(path.with_name('V342.trash.'+uuid.uuid4().hex))
    return remove(Path('\\\\?\\'+str(path)) if os.name=='nt' else path,stop)


def compact(path,statements,last_mb,stop):
    """When the file has grown 25% since the last time, run `statements` and rewrite it without its holes.

    The copy is synced before it replaces the original, so a power cut leaves one of the two whole. A writer that is
    connected, or that wrote in between, keeps the original. Returns (bytes freed, size now in MB)."""
    before=path.stat().st_size
    if before<max(COMPACT_MIN_BYTES,1.25*last_mb*MB) or shutil.disk_usage(path.parent).free<2*before:
        return 0,last_mb
    copy=path.with_name(path.name+'.compact')
    wal=path.with_name(path.name+'-wal')
    stamp=lambda:(path.stat().st_mtime_ns,path.stat().st_size,wal.exists())
    con=sqlite3.connect(path,timeout=5)
    try:
        con.set_progress_handler(lambda:int(stop()),100000)
        for sql in statements:
            con.execute(sql)
        con.commit()
        copy.unlink(missing_ok=True)
        mode=con.execute('PRAGMA journal_mode=DELETE').fetchone()
        if not mode or str(mode[0]).lower()!='delete' or wal.exists():
            return 0,last_mb
        start=stamp()
        con.execute('VACUUM INTO ?',(str(copy),))
        with sqlite3.connect(copy) as check:
            good=check.execute('PRAGMA quick_check(1)').fetchone()==('ok',)
        check.close()
        con.close()
        with copy.open('r+b') as f:
            os.fsync(f.fileno())
        if not good or start[2] or stamp()!=start:
            return 0,last_mb
        os.replace(copy,path)
        with sqlite3.connect(path,timeout=5) as c2:
            c2.execute('PRAGMA journal_mode=WAL')
        size=path.stat().st_size
        return before-size,-(-size//MB)
    finally:
        con.close()
        copy.unlink(missing_ok=True)


def mutex_busy(name):
    """True while another process holds the named mutex; an unreadable one counts as held."""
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
    """Why nothing may be deleted now, or ''."""
    import v345_collect
    if cadence.overlaps_slot(now,minutes) or v345_collect._in_flight(runtime,now) or mutex_busy(r'Global\InvestorIntelligence_V213_R75_OPERATION') or mutex_busy(r'Local\InvestorIntelligence_V213_R75_OPERATION'):
        return 'PUBLICATION'
    return '' if in_collector or not mutex_busy(r'Global\InvestorIntelligenceV345OffslotCollect') else 'COLLECTOR'


def run(runtime,*,apply=False,in_collector=False,daily=False,seconds=900.,now=None,echo=print):
    """Apply every rule. Returns {class: bytes freed (or, in a dry run, bytes that would go)}."""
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
        # a publication may start by hand at any time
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
    for root,name in COMPRESSED if apply and os.name=='nt' else ():
        folder=where[root]/name
        try:
            if folder.is_dir() and not folder.stat().st_file_attributes&stat.FILE_ATTRIBUTE_COMPRESSED:
                cp.assert_no_reparse(folder,check_file=False)
                subprocess.run(['compact','/c',str(folder)],capture_output=True,timeout=60,check=True)
        except(OSError,ValueError,subprocess.SubprocessError):
            failed+=1
    if apply:
        # cut short: the next hourly run goes on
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
