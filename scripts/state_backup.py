#!/usr/bin/env python3
"""Daily verified copy of the state no source will hand out again, and the way back.

  state_backup.py backup  --runtime-root R [--target DIR] [--accept-shrink]
  state_backup.py list    [--target DIR]
  state_backup.py verify  [--target DIR | --from FILE]
  state_backup.py restore --runtime-root R [--target DIR | --from FILE] [--apply] [--overwrite]

Not in a backup, because a collector fetches or rebuilds it: prices older than two weeks and the bar files, SEC company
facts, identity, filings, macro, quotes, TAIFEX, pit_eval_cache and system_one_cache. Not in a backup on purpose: secrets
(alphavantage-key.local.txt, wrangler login, LINE tokens); they are entered again by hand.

Once a week a full copy of the database is written beside the backups. The hourly collector puts it back by itself when
the database is damaged (repair), with the newer rows of the last backup on top."""
import argparse,contextlib,ctypes,hashlib,json,lzma,os,re,shutil,sqlite3,sys,time,zipfile
from datetime import datetime,timedelta,timezone
from itertools import chain
from pathlib import Path,PurePosixPath
from typing import NamedTuple
sys.path.insert(0,str(Path(__file__).resolve().parent))
import core_primitives as cp,global_universe as store,ranking_write_policy as carry,v342_cadence as cadence

SCHEMA='II_STATE_BACKUP_V1'
CONFIG='config/state-backup-v1.json'
MANIFEST='MANIFEST.json'
# scripts/retention.py and other cleaners: these two patterns are all this script ever leaves in its target folder,
# and it prunes them itself
NAME=re.compile(r'state-(\d{8})T\d{6}Z\.zip')
TMP=re.compile(r'\.state-\d{8}T\d{6}Z\.zip\.tmp')
ASIDE='data/restore-aside' # files a restore replaced, one folder per restore; safe to delete once the result is accepted
DB=store.DEFAULT_REL.as_posix()
FULL='pit-full.sqlite' # the weekly copy; one file, replaced in place
FULL_TMP='.pit-full.sqlite.tmp'
FULL_DAYS=7
DAMAGED='data/pit-damaged' # databases a repair replaced; retention deletes them after 7 days
REPAIR_SECONDS=600 # a repair is not started with less time left
RECENT_DAYS=14 # must cover the age a weekly copy can reach
# a full table scan would read every price; this asks once per symbol
RECENT_PRICES="""WITH RECURSIVE s(y) AS(SELECT min(symbol) FROM prices_daily UNION ALL
SELECT(SELECT min(symbol) FROM prices_daily WHERE symbol>y) FROM s WHERE y IS NOT NULL)
SELECT p.* FROM s CROSS JOIN prices_daily p WHERE p.symbol=y AND p.trade_date>=?"""
MB=1<<20
CHUNK_ROWS=5000
XZ_PRESET=1
COLLECTOR_MUTEX=r'Global\InvestorIntelligenceV345OffslotCollect'
OPERATION_MUTEXES=r'Global\InvestorIntelligence_V213_R75_OPERATION',r'Local\InvestorIntelligence_V213_R75_OPERATION'

RUN_LOG='data/v342-publication/run.log*'


class Keep(NamedTuple):
    root: str      # 'runtime' or 'install' (its parent)
    pattern: str   # glob below that root
    floor: float   # below this share of the last backup the live copy counts as damaged; 0 = it may shrink or vanish
    why: str


KEEP=(
    Keep('runtime','data/cache/active_pool.json',.3,'pool members and the ranks they entered with'),
    Keep('runtime','data/cache/active_pool_ledger.json',.5,'daily pool entries, exits and scores'),
    Keep('runtime','data/cache/estimate_scorecard/*.json*',.9,'our own forecasts, frozen when they were made'),
    Keep('runtime','data/cache/track_record.jsonl',.9,'every published Top20 with the prices and estimates of its day; cannot be rebuilt'),
    Keep('runtime','data/cache/nonsec_fundamentals/latest.json*',.9,'when each name was fetched'),
    Keep('runtime','data/cache/nonsec_fundamentals/shards/*.json',.9,'up to 20 quarters; the feed returns 5, and one round takes weeks'),
    Keep('runtime','data/cache/nonus_revenue/latest.json*',.5,'monthly revenue; the feeds only show the last month'),
    Keep('runtime','data/cache/tw_monthly_feeds/*.json',0,'last monthly feed of both Taiwan boards'),
    Keep('runtime','data/cache/news_radar/heat/*.json',0,'news counts per day'),
    Keep('runtime','data/cache/nonus_events_latest.json',0,'non-US exchange announcements'),
    Keep('runtime','data/cache/source_marks_latest.json',0,'external source silence timers'),
    Keep('runtime','data/cache/company_profile_latest.json',0,'products, customers and CapEx extracted from filings'),
    Keep('runtime','data/cache/revenue_consensus_quarterly.json',0,'analyst consensus as of that day'),
    Keep('runtime','data/cache/v21/order_timing/*.json',.9,'order schedules read out of filings by a tool that no longer exists'),
    Keep('runtime','data/v342-options/options_carry_forward.json',0,'last good option chains'),
    Keep('runtime','data/v342-macro/top5_history.json',0,'industry ranks per day'),
    Keep('runtime','data/cache/kv-blob-ledger.json',0,'which blobs KV already holds'),
    Keep('runtime','data/cache/*-kv-write-budget.json',0,'KV writes of the day'),
    Keep('install','V342State/put-ledger.json',0,'KV writes of the day, all partitions'),
    Keep('install','V342State/wrangler.v342.production.toml*',0,'Worker settings and KV namespace ids; no secrets'),
    Keep('runtime','data/v342-publication/cadence-state.json',0,'slots already published'),
    Keep('runtime',RUN_LOG,0,'operating history'),
    Keep('runtime','data/v342-snapshots/.ranking-*.json',0,'which sealed run is live'),
    Keep('runtime','data/v342-snapshots/<live>/*.json',0,'that sealed run; the next seal falls back to it'),
)


class Refused(Exception):
    """A backup or restore that must not go on; the text is the code for run.log."""


def need(ok,code):
    if not ok:
        raise Refused(code)


def production_root():
    local=os.environ.get('LOCALAPPDATA')
    return Path(local)/'InvestorIntelligence/V213Runtime' if local else None


def is_production(runtime):
    home=production_root()
    return home is not None and os.path.normcase(os.path.abspath(runtime))==os.path.normcase(os.path.abspath(home))


def load_config(runtime):
    cfg=json.loads((runtime/CONFIG).read_text('utf-8'))
    limits=[cfg.get(k) for k in('keep_newest','keep_months','max_total_mb','min_free_mb')]
    need(isinstance(cfg.get('target'),str) and all(type(v) is int and v>0 for v in limits),'CONFIG_INVALID')
    return cfg


def disk_number(path):
    """Physical disk behind a drive letter, or None where Windows cannot tell."""
    if os.name!='nt':
        return None
    k=ctypes.WinDLL('kernel32')
    k.CreateFileW.restype=ctypes.c_void_p
    handle=ctypes.c_void_p(k.CreateFileW('\\\\.\\'+Path(os.path.abspath(path)).drive,0,3,None,3,0,None))
    out,used=(ctypes.c_uint32*64)(),ctypes.c_uint32()
    ok=k.DeviceIoControl(handle,0x560000,None,0,out,256,ctypes.byref(used),None) # IOCTL_VOLUME_GET_VOLUME_DISK_EXTENTS
    k.CloseHandle(handle)
    return out[2] if ok and out[0]==1 else None


@contextlib.contextmanager
def hold(names):
    """Own the named mutexes, or refuse. The collector and the publication take the same ones and skip when they are held."""
    held=[]
    k=ctypes.WinDLL('kernel32') if os.name=='nt' else None
    try:
        for name in names if k else ():
            k.CreateMutexW.restype=ctypes.c_void_p
            handle=ctypes.c_void_p(k.CreateMutexW(None,False,name))
            need(handle,'BUSY')
            if k.WaitForSingleObject(handle,0) not in(0,0x80):
                k.CloseHandle(handle)
                raise Refused('BUSY')
            held.append(handle)
        yield
    finally:
        for handle in held:
            k.ReleaseMutex(handle)
            k.CloseHandle(handle)


def publication_near(runtime,now,seconds):
    import v345_collect # its _slot_busy knows that the hour of a slot is free again once the publication is done
    return v345_collect._slot_busy(runtime,now,seconds/60) or v345_collect._in_flight(runtime,now)


def live_runs(folder):
    """Folder names of the confirmed and the pending sealed run, with the core run they were built on."""
    names=set()
    for pointer in(carry.CONFIRMED_NAME,carry.AMBIGUOUS_NAME):
        run=(cp.safe_read_json(folder/pointer,{}) or {}).get('run_id')
        objects=cp.safe_read_json(folder/run/'objects.json',{}) if isinstance(run,str) and re.fullmatch(r'[0-9TZa-f-]+',run) else None
        if isinstance(objects,dict):
            names|={run,*(m[1] for key in objects if (m:=re.match(r'snapshot:(\d{8}T\d{6}Z-[0-9a-f]{12}):',key)))}
    return names


def find(runtime,keep):
    base=runtime if keep.root=='runtime' else runtime.parent
    patterns=[keep.pattern]
    if '<live>' in keep.pattern:
        patterns=[keep.pattern.replace('<live>',run) for run in sorted(live_runs(base/'data/v342-snapshots'))]
    return [p for pattern in patterns for p in sorted(base.glob(pattern)) if p.is_file() and not p.name.endswith(('.lock','.tmp'))]


def destination(runtime,member):
    """Where a member goes. A backup lies in a folder others can write to, so its names are not trusted."""
    root,_,rel=member.partition('/')
    path=PurePosixPath(rel)
    rules=[re.escape(k.pattern).replace(r'\*','[^/]*').replace('<live>',r'\d{8}T\d{6}Z-[0-9a-f]{12}') for k in KEEP if k.root==root]
    need('..' not in path.parts and '\\' not in rel and ':' not in rel and any(re.fullmatch(r,rel) for r in rules),'MEMBER_NAME_REFUSED')
    out=(runtime if root=='runtime' else runtime.parent)/rel
    cp.assert_no_reparse(out)
    return out


def whole(path):
    """A power cut leaves NUL blocks in files that were being written. False for such a file and for cut-off JSON."""
    first=last=b''
    with path.open('rb') as f:
        while block:=f.read(MB):
            if b'\0' in block:
                return False
            first=first or block.lstrip()[:1]
            last=block.rstrip()[-1:] or last
    return path.suffix!='.json' or (first,last) in((b'{',b'}'),(b'[',b']'))


def tables(con):
    # pit_rev counts the writes per symbol: triggers fill it again, for more symbols than it had
    names=[n for n,in con.execute("SELECT name FROM sqlite_master WHERE type='table' AND name NOT LIKE 'sqlite_%' AND name!='pit_rev' ORDER BY name")]
    return [n for n in names if re.fullmatch(r'[a-z_]\w*',n)]


def is_damage(error):
    """'malformed' or 'not a database'. A lock, a full disk or a read error says nothing about the content.
    A damaged schema page can put bytes into the message that are no text: Python then raises UnicodeDecodeError instead."""
    return isinstance(error,UnicodeDecodeError) or (getattr(error,'sqlite_errorcode',None) or 0)&0xff in(sqlite3.SQLITE_CORRUPT,sqlite3.SQLITE_NOTADB)


def count(con,table):
    return con.execute(f'SELECT count(*) FROM {table}').fetchone()[0]


class Writer:
    """Adds xz members to the zip and keeps their checksums. Every member is a plain .xz file, so 7-Zip opens a backup too."""

    def __init__(self,archive,stop):
        self.archive,self.stop,self.members=archive,stop,{}

    def add(self,name,chunks,**meta):
        digest,size=hashlib.sha256(),0
        with self.archive.open(name+'.xz','w',force_zip64=True) as raw,lzma.open(raw,'wb',preset=XZ_PRESET) as out:
            for chunk in chunks:
                need(not self.stop(),'DEADLINE')
                digest.update(chunk)
                size+=len(chunk)
                out.write(chunk)
        self.members[name]={'sha256':digest.hexdigest(),'bytes':size,**meta}


def blocks(path):
    with path.open('rb') as f:
        while block:=f.read(MB):
            yield block


def table_chunks(con,table,seen,since):
    """One JSON line of columns per 5000 rows; columns pack twice as well as rows."""
    cursor=con.execute(RECENT_PRICES,(since,)) if table=='prices_daily' else con.execute(f'SELECT * FROM {table}')
    while rows:=cursor.fetchmany(CHUNK_ROWS):
        seen[0]+=len(rows)
        yield json.dumps(list(zip(*rows)),separators=(',',':'),ensure_ascii=False).encode()+b'\n'


def archives(target,now=None):
    """Finished backups, newest first. One dated after tomorrow was made with a wrong clock: it would stay the newest until that day."""
    last=((now or datetime.now(timezone.utc))+timedelta(days=1)).strftime('state-%Y%m%dT%H%M%SZ.zip')
    return sorted((p for p in target.iterdir() if NAME.fullmatch(p.name) and p.name<=last and p.is_file()),reverse=True) if target.is_dir() else []


def read_manifest(archive):
    doc=json.loads(archive.read(MANIFEST))
    need(isinstance(doc,dict) and doc.get('schema')==SCHEMA,'SCHEMA_UNKNOWN')
    return doc


def member_chunks(archive,name,entry):
    """The bytes of one member. Raises unless they match the manifest."""
    digest=hashlib.sha256()
    size=0
    with archive.open(name+'.xz') as raw,lzma.open(raw) as f:
        while block:=f.read(MB):
            size+=len(block)
            need(size<=entry['bytes'],'CHECKSUM_MISMATCH')
            digest.update(block)
            yield block
    need(size==entry['bytes'] and digest.hexdigest()==entry['sha256'],'CHECKSUM_MISMATCH')


def verify(path,stop=lambda:False):
    """Read a backup from end to end; returns its manifest or raises Refused."""
    try:
        with zipfile.ZipFile(path) as archive:
            doc=read_manifest(archive)
            need({n+'.xz' for n in doc['members']}|{MANIFEST}==set(archive.namelist()),'MEMBERS_MISMATCH')
            for name,entry in doc['members'].items():
                for _ in member_chunks(archive,name,entry):
                    need(not stop(),'DEADLINE')
            return doc
    except(OSError,EOFError,ValueError,KeyError,TypeError,AttributeError,zipfile.BadZipFile,lzma.LZMAError) as e:
        raise Refused('ARCHIVE_DAMAGED') from e


def prune(target,cfg,now=None):
    """Keep the newest few and the newest of each month, then the oldest go until the folder fits. The newest always stays."""
    found=archives(target,now)
    months={}
    for path in found:
        months.setdefault(NAME.fullmatch(path.name)[1][:6],path)
    keep={*found[:cfg['keep_newest']],*list(months.values())[:cfg['keep_months']]}
    total=0
    for n,path in enumerate(found):
        total+=path.stat().st_size
        if n and (path not in keep or total>cfg['max_total_mb']*MB):
            total-=path.stat().st_size
            path.unlink()


def refuse_shrink(target,kind,now,clock=None):
    """Compare sizes with the last readable backup. Without this a damaged runtime would push the good backups out of
    the folder within days."""
    floors={k.pattern:k.floor for k in KEEP}|{'prices_daily':0} # two weeks of prices are fewer around holidays
    for path in archives(target,clock):
        try:
            with zipfile.ZipFile(path) as archive:
                old=read_manifest(archive)[kind]
        except(OSError,ValueError,KeyError,zipfile.BadZipFile,Refused):
            continue
        lost=[PurePosixPath(k).name for k,v in old.items() if now.get(k,0)<floors.get(k,.9 if kind=='rows' else 0)*v]
        need(not lost,'SHRUNK_'+'+'.join(lost))
        return


def backup(runtime,target,cfg,*,seconds=900.,accept_shrink=False,now=None):
    """Write, read back and only then publish one backup. Returns (path, manifest)."""
    end=time.monotonic()+seconds
    stop=lambda:time.monotonic()>end
    now=now or datetime.now(timezone.utc)
    target.mkdir(parents=True,exist_ok=True)
    cp.assert_no_reparse(target,check_file=False)
    for old in target.iterdir():
        if TMP.fullmatch(old.name):
            old.unlink()
    need(shutil.disk_usage(target).free>cfg['min_free_mb']*MB,'LOW_DISK')
    final=target/now.strftime('state-%Y%m%dT%H%M%SZ.zip')
    tmp=target/f'.{final.name}.tmp'
    files=[(keep,p) for keep in KEEP for p in find(runtime,keep)]
    stamp=lambda:[(s.st_mtime_ns,s.st_size) for s in(p.stat() for _,p in files)]
    before=stamp()
    damaged=[]
    for keep,path in files:
        if not whole(path):
            need(not keep.floor,'DAMAGED_'+path.name)
            damaged.append(path)
    need((runtime/DB).is_file(),'NO_DATABASE')
    con=store.connect(runtime/DB,readonly=True)
    try:
        con.execute('PRAGMA cache_size=-65536')
        version=con.execute('PRAGMA data_version').fetchone()
        con.execute('BEGIN') # one consistent view even if a writer starts now
        names,classes=tables(con),{}
        for (keep,path),(_,size) in zip(files,before):
            classes[keep.pattern]=classes.get(keep.pattern,0)+size
        accept_shrink or refuse_shrink(target,'classes',classes,now)
        with tmp.open('w+b') as raw:
            with zipfile.ZipFile(raw,'w',zipfile.ZIP_STORED) as archive:
                out=Writer(archive,stop)
                for (keep,path),(mtime,_) in zip(files,before):
                    if path not in damaged:
                        base=runtime if keep.root=='runtime' else runtime.parent
                        out.add(f'{keep.root}/{path.relative_to(base).as_posix()}',blocks(path),mtime_ns=mtime)
                rows={}
                since=str(now.date()-timedelta(days=RECENT_DAYS))
                for table in names:
                    seen=[0]
                    sql,=con.execute("SELECT sql FROM sqlite_master WHERE type='table' AND name=?",(table,)).fetchone()
                    columns=[c[1] for c in con.execute(f'PRAGMA table_info({table})')]
                    out.add('table/'+table,table_chunks(con,table,seen,since),columns=columns,sql=sql)
                    rows[table]=seen[0]
                accept_shrink or refuse_shrink(target,'rows',rows,now)
                doc={'schema':SCHEMA,'created_utc':now.strftime('%Y-%m-%dT%H:%M:%SZ'),'rows':rows,'classes':classes,
                     'damaged':[p.name for p in damaged],'members':out.members}
                archive.writestr(MANIFEST,json.dumps(doc,indent=1,sort_keys=True))
            raw.flush()
            os.fsync(raw.fileno())
        con.execute('COMMIT')
        # run.log only grows, and the publisher writes to it at any time
        same=all(a==b for (keep,_),a,b in zip(files,stamp(),before) if keep.pattern!=RUN_LOG)
        need(con.execute('PRAGMA data_version').fetchone()==version and same,'CHANGED_MEANWHILE')
        verify(tmp,stop)
        os.replace(tmp,final)
    except OSError as e:
        raise Refused('IO_'+type(e).__name__) from e
    except(sqlite3.Error,ValueError,KeyError,zipfile.BadZipFile) as e:
        raise Refused('DATABASE_DAMAGED' if is_damage(e) else 'READ_'+type(e).__name__) from e
    finally:
        con.close()
        with contextlib.suppress(OSError):
            tmp.unlink(missing_ok=True)
    prune(target,cfg,now)
    return final,doc


def full_copy_due(target,now):
    """A week after the last full copy. One that was cut short left its temp file and is tried again a day later."""
    young=lambda name,days:(target/name).is_file() and 0<=now.timestamp()-(target/name).stat().st_mtime<days*86400
    return not(young(FULL,FULL_DAYS) or young(FULL_TMP,1))


def full_copy(runtime,target,cfg,*,seconds=900.,now=None):
    """Copy the whole database, prices too, check the copy and only then replace the last one. Returns the path.

    sqlite copies page by page and starts over when another process writes, so the copy is always one consistent state."""
    end=time.monotonic()+seconds
    stop=lambda:time.monotonic()>end
    live,final,tmp=runtime/DB,target/FULL,target/FULL_TMP
    need(live.is_file(),'NO_DATABASE')
    target.mkdir(parents=True,exist_ok=True)
    cp.assert_no_reparse(target,check_file=False)
    tmp.unlink(missing_ok=True)
    need(shutil.disk_usage(target).free>cfg['min_free_mb']*MB+live.stat().st_size,'LOW_DISK')
    source,copy=store.connect(live,readonly=True),sqlite3.connect(tmp)
    try:
        need(seconds>0 and not stop(),'DEADLINE')
        source.backup(copy,pages=4096,progress=lambda *_:need(not stop(),'DEADLINE'))
        copy.execute('PRAGMA journal_mode=DELETE') # one file, no log beside it
        copy.set_progress_handler(stop,100000)
        need(copy.execute('PRAGMA quick_check(1)').fetchone()==('ok',) and tables(copy),'DATABASE_DAMAGED')
        copy.close()
        with tmp.open('r+b') as f:
            os.fsync(f.fileno())
        # an emptied database must not push out the good copy
        need(not final.exists() or tmp.stat().st_size>=.5*final.stat().st_size,'SHRUNK_'+FULL)
        if now:
            os.utime(tmp,(now.timestamp(),)*2)
        os.replace(tmp,final)
        return final
    except OSError as e:
        raise Refused('IO_'+type(e).__name__) from e
    except sqlite3.Error as e:
        raise Refused('DATABASE_DAMAGED' if is_damage(e) else 'DEADLINE' if stop() else 'READ_'+type(e).__name__) from e
    finally:
        source.close()
        copy.close()
        if tmp.exists():
            with contextlib.suppress(OSError):
                tmp.write_bytes(b'') # its time stops a second try today
                if now:
                    os.utime(tmp,(now.timestamp(),)*2)


def run_daily(runtime,seconds,now=None,full=False):
    """A last step of the collector: the daily backup, or the weekly full copy. Never raises; returns what it also wrote to run.log."""
    runtime=Path(runtime)
    now=now or datetime.now(timezone.utc)
    # a test or a sandbox copy of the runtime must not write into the owner's backup folder
    if not is_production(runtime):
        return 'SKIPPED_NOT_PRODUCTION'
    status,code='SKIPPED',''
    try:
        cfg=load_config(runtime)
        target=Path(cfg['target'])
        if not full_copy_due(target,now) if full else any(NAME.fullmatch(p.name)[1]==now.strftime('%Y%m%d') for p in archives(target,now)):
            return 'SKIPPED_NOT_DUE'
        need(Path(target.anchor).is_dir(),'NO_SECOND_DRIVE')
        need(not publication_near(runtime,now,seconds),'PUBLICATION')
        status='FAILED'
        started=time.monotonic()
        path,doc=(full_copy(runtime,target,cfg,seconds=seconds,now=now),{'damaged':()}) if full else backup(runtime,target,cfg,seconds=seconds,now=now)
        disk=disk_number(target)
        same='.SAME_DISK' if disk is not None and disk==disk_number(runtime) else ''
        status,code='OK',f'mb={path.stat().st_size//MB}.s={time.monotonic()-started:.0f}.damaged={len(doc["damaged"])}{same}'
    except Refused as e:
        code=str(e)
    except Exception as e: # the collector's own result must not depend on a backup
        code=type(e).__name__
    cadence.append_run_log(runtime,'full_copy' if full else 'backup',status,re.sub(r'[^A-Za-z0-9_=.:~-]+','_',code)[:80])
    return f'{status}_{code}'


def insert_rows(con,name,entry,archive,newer=False,stop=lambda:False):
    """Add the rows the database does not have; a row that is there stays as it is, unless the backup is the newer one."""
    table=name.partition('/')[2]
    columns=entry['columns']
    need(re.fullmatch(r'[a-z_]\w*',table) and all(re.fullmatch(r'\w+',c) for c in columns),'MEMBER_NAME_REFUSED')
    if not con.execute("SELECT 1 FROM sqlite_master WHERE type='table' AND name=?",(table,)).fetchone():
        need(re.match(rf'CREATE TABLE "?{table}"?\s*\(',entry['sql']),'MEMBER_NAME_REFUSED')
        con.execute(entry['sql'])
    mine,theirs=(','.join(p+c for c in columns) for p in('','excluded.'))
    # a terminal status never changes and its table refuses updates
    newer=newer and table!='symbol_terminal'
    sql=f"INSERT {'' if newer else 'OR IGNORE '}INTO {table}({mine}) VALUES({','.join('?'*len(columns))})"
    if newer:
        sql+=f' ON CONFLICT DO UPDATE SET({mine})=({theirs}) WHERE({mine})IS NOT({theirs})'
    rest=b''
    for chunk in chain(member_chunks(archive,name,entry),[b'\n']):
        need(not stop(),'DEADLINE')
        *lines,rest=(rest+chunk).split(b'\n')
        for line in lines:
            if line:
                con.executemany(sql,zip(*json.loads(line)))


def database_state(path,stop=lambda:False):
    """MISSING, PRESENT, DAMAGED, or UNREADABLE when it is locked or the check was cut short: that proves nothing."""
    if not path.is_file() or not path.stat().st_size:
        return 'MISSING'
    con=None
    try:
        con=store.connect(path,readonly=True)
        con.set_progress_handler(stop,100000)
        return 'PRESENT' if con.execute('PRAGMA quick_check(1)').fetchone()==('ok',) and tables(con) else 'DAMAGED'
    except(sqlite3.Error,UnicodeDecodeError) as e:
        return 'DAMAGED' if is_damage(e) else 'UNREADABLE'
    finally:
        con and con.close()


def rebuild_indexes(con):
    """An index that no longer fits its table passes quick_check, and every read through it fails."""
    for name, in con.execute("SELECT name FROM sqlite_master WHERE type='index' AND sql IS NOT NULL").fetchall():
        con.execute(f'REINDEX "{name}"')


def build_database(path,doc,archive,base=None,*,more=None,stop=lambda:False):
    """A whole database beside path: the full copy `base` or an empty one, plus the rows of a backup. Returns its path."""
    names=[n for n in doc['members'] if n.startswith('table/')] if doc else []
    tmp=path.with_name(f'.{path.name}.restore.tmp')
    for suffix in('','-wal','-shm','-journal'):
        Path(str(tmp)+suffix).unlink(missing_ok=True)
    if base:
        with tmp.open('wb') as f:
            for block in blocks(base):
                need(not stop(),'DEADLINE')
                f.write(block)
    con=None
    try:
        con=store.connect(tmp)
        # a cut-off build is only a .tmp file, so it needs no journal
        con.execute('PRAGMA journal_mode=MEMORY')
        con.execute('PRAGMA synchronous=OFF')
        con.execute('PRAGMA cache_size=-524288')
        rebuild_indexes(con) # the copy may be older than the discovery of the damage
        with con:
            newer=base and names and cp.parse_utc_iso(doc['created_utc']).timestamp()>base.stat().st_mtime
            for name in names:
                insert_rows(con,name,doc['members'][name],archive,newer,stop)
            need(base or all(count(con,t)==n for t,n in doc['rows'].items()),'ROWS_MISMATCH')
            if more:
                more(con)
            # the pool reads a symbol again only when its counter differs from the last run, so no counter may repeat an old value
            con.execute('UPDATE pit_rev SET n=n+?',(int(time.time()),))
        need(con.execute('PRAGMA quick_check(1)').fetchone()==('ok',),'COPY_DAMAGED')
        con.execute('PRAGMA journal_mode=WAL')
    except(sqlite3.Error,UnicodeDecodeError) as e:
        raise Refused('COPY_DAMAGED' if is_damage(e) else 'BUILD_'+type(e).__name__) from e
    finally:
        con and con.close()
    with tmp.open('r+b') as f:
        os.fsync(f.fileno())
    return tmp


def swap_in(tmp,path,aside):
    """Put tmp in the place of path and keep the old files in aside. Windows refuses to rename a file that any process has
    open, so this fails, and changes nothing, while the database is in use."""
    moved=[]
    kept=aside/path.name
    try:
        aside.mkdir(parents=True,exist_ok=True)
        # the log of the old database would be replayed into the new one, so it goes first
        for old in(Path(str(path)+suffix) for suffix in('-wal','-shm')):
            if old.exists():
                os.replace(old,aside/old.name)
                moved.append(old)
        if path.exists():
            os.link(path,kept) # a second name instead of a move: a collector that finds no database would start an empty one
        os.replace(tmp,path)
    except OSError as e:
        for old in moved:
            with contextlib.suppress(OSError):
                os.replace(aside/old.name,old)
        kept.unlink(missing_ok=True)
        with contextlib.suppress(OSError):
            aside.rmdir()
        raise Refused('IN_USE') from e


def digest(path):
    h=hashlib.sha256()
    for block in blocks(path):
        h.update(block)
    return h.hexdigest()


def restore(runtime,source,*,apply=False,overwrite=False,now=None,echo=print):
    """Compare one backup with the runtime and, with apply, put back what is missing or damaged.

    Returns {member: action}. A file that is whole but different stays unless overwrite is set. Running it again after
    an interruption finishes the job."""
    doc=verify(source)
    now=now or datetime.now(timezone.utc)
    aside=runtime/ASIDE/now.strftime('%Y%m%dT%H%M%SZ')
    actions={}
    def move_aside(path):
        if path.exists():
            base=runtime if path.is_relative_to(runtime) else runtime.parent
            to=aside/path.relative_to(base)
            to.parent.mkdir(parents=True,exist_ok=True)
            os.replace(path,to)
    with zipfile.ZipFile(source) as archive:
        for name,entry in doc['members'].items():
            if name.startswith('table/'):
                continue
            path=destination(runtime,name)
            state='MISSING' if not path.is_file() else 'DAMAGED' if not whole(path) else 'SAME' if digest(path)==entry['sha256'] else 'DIFFERENT'
            write=state in('MISSING','DAMAGED') or state=='DIFFERENT' and overwrite
            actions[name]=f"{state} {'RESTORE' if write else 'KEEP'}"
            if write and apply:
                raw=b''.join(member_chunks(archive,name,entry))
                move_aside(path)
                cp.atomic_write_bytes(path,raw)
                # the file keeps its real age, so the collectors know it is due
                os.utime(path,ns=(entry['mtime_ns'],)*2)
        path=runtime/DB
        cp.assert_no_reparse(path)
        state=database_state(path)
        need(state!='UNREADABLE','DATABASE_BUSY')
        actions['database']=f"{state} {'ADD_MISSING_ROWS' if state=='PRESENT' else 'REBUILD'}"
        if apply:
            path.parent.mkdir(parents=True,exist_ok=True)
            if state=='PRESENT':
                con=store.connect(path)
                try:
                    with con:
                        con.execute('BEGIN IMMEDIATE')
                        for name in doc['members']:
                            if name.startswith('table/'):
                                insert_rows(con,name,doc['members'][name],archive,newer=overwrite)
                finally:
                    store.close_safely(con)
            else:
                full=source.parent/FULL
                base=full if full.is_file() and database_state(full)=='PRESENT' else None
                swap_in(build_database(path,doc,archive,base),path,aside/path.parent.relative_to(runtime))
    for name,action in actions.items():
        action=='SAME KEEP' or echo(f'{action:26} {name}')
    echo(json.dumps({'backup':source.name,'created_utc':doc['created_utc'],'applied':apply,'rows':doc['rows'],'same':sum(a=='SAME KEEP' for a in actions.values())}))
    return actions


def probe(runtime):
    """Why the database needs a repair, or ''. Reads the first page of every table: that finds a lost header and a cut file
    in milliseconds. A hole in the middle is found by the pool step and by the weekly copy."""
    path=Path(runtime)/DB
    if not path.is_file() or not path.stat().st_size:
        return 'MISSING'
    con=None
    try:
        con=store.connect(path,readonly=True)
        names=tables(con)
        for name in names:
            con.execute(f'SELECT * FROM {name} LIMIT 1').fetchone()
        return '' if names else 'NO_TABLES'
    except(sqlite3.Error,UnicodeDecodeError) as e:
        return str(e) if is_damage(e) else ''
    finally:
        con and con.close()


def repair(runtime,why,seconds,now=None):
    """Put a verified copy in the place of a damaged database. Never raises; True when the database was replaced.

    Only for the hourly collector: it owns the collector mutex, so no other collector writes. Nothing is touched unless
    quick_check finds the damage itself, no publication is near, no process has the file open and it did not change
    since the check. The damaged file stays in data/pit-damaged for 7 days, and its folder limits repairs to one a day."""
    runtime=Path(runtime)
    if not is_production(runtime):
        return False
    now=now or datetime.now(timezone.utc)
    end=time.monotonic()+seconds
    stop=lambda:time.monotonic()>end
    path=runtime/DB
    log=lambda status,code='':cadence.append_run_log(runtime,'pit_repair',status,re.sub(r'[^A-Za-z0-9_=.:~-]+','_',str(code))[:80])
    stamp=lambda:[(p.stat().st_mtime_ns,p.stat().st_size) for p in(path,Path(f'{path}-wal')) if p.exists() and p.stat().st_size] # looking leaves an empty log behind
    log('SUSPECT',why)
    try:
        target=Path(load_config(runtime)['target'])
        full=target/FULL
        def usable():
            need(full.is_file() or archives(target,now),'NO_BACKUP')
            need(not any((runtime/DAMAGED).glob(now.strftime('%Y%m%dT*'))),'DONE_TODAY')
        if why not in('step','pool'): # those may need no more than new indexes
            usable()
        need(seconds>=REPAIR_SECONDS,'NO_TIME')
        need(not publication_near(runtime,now,seconds),'PUBLICATION')
        cp.assert_no_reparse(path)
        before=stamp()
        state=database_state(path,stop)
        if state=='PRESENT' and why in('step','pool'): # a real read failed
            con=store.connect(path)
            try:
                con.set_progress_handler(stop,100000)
                rebuild_indexes(con)
            except sqlite3.Error as e:
                if is_damage(e):
                    state='DAMAGED'
                else:
                    raise
            finally:
                con.close()
            if state=='PRESENT':
                raise Refused('REINDEXED')
        usable()
        need(state in('MISSING','DAMAGED'),'HEALTHY' if state=='PRESENT' else state)
        log('CONFIRMED',state)
        try:
            path.exists() and os.rename(path,path) # Windows refuses this while any process has the file open
        except OSError as e:
            raise Refused('IN_USE') from e
        path.parent.mkdir(parents=True,exist_ok=True)
        need(shutil.disk_usage(path.parent).free>2*max((p.stat().st_size for p in(full,path) if p.is_file()),default=0),'LOW_DISK')
        source=doc=None
        for source in archives(target,now):
            with contextlib.suppress(Refused):
                doc=verify(source,stop)
                break
        import v345_collect
        tmp,tail=None,b''
        with contextlib.suppress(OSError):
            tail=(runtime/'data/v342-publication/run.log').read_bytes()[-65536:]
        for n,base in enumerate(([full]*2 if full.is_file() else [])+([None] if doc else [])): # a passing disk error gets a second try
            if base and not base.is_file():
                continue
            age=f'age_h={(now.timestamp()-base.stat().st_mtime)/3600:.0f}' if base else 'NONE'
            since=str((datetime.fromtimestamp(base.stat().st_mtime,timezone.utc)-timedelta(days=1)).date()) if base else ''
            log('COPY',f'full={age}.backup={source.stem[6:] if doc else "NONE"}')
            try:
                with zipfile.ZipFile(source) if doc else contextlib.nullcontext() as archive:
                    tmp=build_database(path,doc,archive,base,more=lambda con:log('BARS',f'symbols={v345_collect.refill_prices(runtime,con,since,stop)}'),stop=stop)
                break
            except(Refused,OSError) as e: # the copy is read as a plain file: a bad sector or a lock is an OSError
                log('COPY_FAILED',e if isinstance(e,Refused) else type(e).__name__)
                need(not stop(),'DEADLINE')
                if base and database_state(base,stop)=='DAMAGED':
                    base.unlink() # makes room for a new one within the hour
                elif base and n: # the next hour tries again, but not for good, and never while there is no database at all
                    need(state=='MISSING' or b'\tCOPY_NOT_READ' in tail,'COPY_NOT_READ')
        need(tmp,'NO_USABLE_COPY')
        with hold(OPERATION_MUTEXES):
            need(stamp()==before,'CHANGED_MEANWHILE')
            swap_in(tmp,path,aside:=runtime/DAMAGED/now.strftime('%Y%m%dT%H%M%SZ'))
        log('OK',f's={time.monotonic()-end+seconds:.0f}.old_file={aside.name}')
        return True
    except Refused as e:
        log('REFUSED',e)
    except Exception as e: # the collection goes on without the database
        log('FAILED',type(e).__name__)
    finally:
        with contextlib.suppress(OSError):
            path.with_name(f'.{path.name}.restore.tmp').unlink(missing_ok=True)
    return False


def main(argv=None):
    p=argparse.ArgumentParser(description=__doc__,formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument('job',choices=('backup','list','verify','restore'))
    p.add_argument('--runtime-root',type=Path,default=Path(__file__).resolve().parents[1])
    p.add_argument('--target',type=Path)
    p.add_argument('--from',dest='source',type=Path)
    p.add_argument('--seconds',type=float,default=900.)
    p.add_argument('--accept-shrink',action='store_true',help='the live state really did get smaller')
    p.add_argument('--apply',action='store_true',help='restore: write; without it nothing changes')
    p.add_argument('--overwrite',action='store_true',help='restore: replace whole files that differ, too')
    a=p.parse_args(argv)
    runtime=Path(os.path.abspath(a.runtime_root))
    try:
        need((runtime/'scripts/v342_cycle.py').is_file(),'NOT_A_RUNTIME')
        cp.assert_no_reparse(runtime,check_file=False)
        cfg=load_config(runtime)
        target=a.target or Path(cfg['target'])
        now=datetime.now(timezone.utc)
        real=is_production(runtime)
        if a.job=='list':
            for path in [*archives(target),*target.glob(FULL)]:
                print(f'{path.stat().st_size/MB:8.1f} MB  {path}')
            return 0
        if a.job=='backup':
            need(not(real and publication_near(runtime,now,a.seconds)),'PUBLICATION')
            with hold([COLLECTOR_MUTEX] if real else []):
                path,doc=backup(runtime,target,cfg,seconds=a.seconds,accept_shrink=a.accept_shrink,now=now)
            print(json.dumps({'backup':str(path),'mb':round(path.stat().st_size/MB,1),'rows':doc['rows'],'damaged':doc['damaged']}))
            return 0
        source=a.source or next(iter(archives(target)),None)
        need(source is not None and source.is_file(),'NO_BACKUP')
        if a.job=='verify':
            doc=verify(source)
            print(json.dumps({'verified':str(source),'created_utc':doc['created_utc'],'rows':doc['rows']}))
            return 0
        need(not(real and a.apply and publication_near(runtime,now,a.seconds)),'PUBLICATION')
        with hold([COLLECTOR_MUTEX,*OPERATION_MUTEXES] if real and a.apply else []):
            restore(runtime,source,apply=a.apply,overwrite=a.overwrite,now=now)
        a.apply or print('Dry run. Add --apply to write.')
        return 0
    except(Refused,OSError,ValueError,sqlite3.Error) as e:
        print('STATE_BACKUP_REFUSED',e if isinstance(e,Refused) else f'{type(e).__name__} {e}',file=sys.stderr)
        return 2


if __name__=='__main__':
    sys.exit(main())
