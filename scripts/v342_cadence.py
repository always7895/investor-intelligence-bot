import functools,json,os,re,sys;from datetime import datetime,timedelta,timezone;from pathlib import Path
_sd=str(Path(__file__).resolve().parent);_sd in sys.path or sys.path.insert(0,_sd)
import ranking_write_policy as ob,core_primitives as cp;from core_primitives import atomic_write_bytes
_PC=cp.py_cat();_K=_PC['os_cad'].split('\t');SCHEMA,_H,_I,_D,_B,_C,_E=_K[0],_K[1],_K[2],_K[3],_K[4],_K[5],_K[6];_F,_G,_M='utc_day','%Y-%m-%d','schema'
ADMITTED,UTC_SLOTS,SCHEDULED_MAX,RECOVERY_MAX,SLOT_TASK_LIMIT_MINUTES,COLLECTOR_TASK_LIMIT_MINUTES,RETRY_ATTEMPTS,OPTION_BLOBS,VIEW_MODEL_BLOBS=(_H,_I),(1,9,17),3,2,55,45,3,4,3
VIEW_MODEL_BLOBS_MAX=5;v346_flag=lambda n:os.environ.get(n,'1')!='0';PRICE_MARKETS=tuple(_PC['s3k'].split());CYCLE_BLOBS_MAX=OPTION_BLOBS+VIEW_MODEL_BLOBS_MAX+len(PRICE_MARKETS)
RANKING_PUTS_PER_CYCLE,PRICE_PUTS_PER_CYCLE,MARKET_PUTS_PER_CYCLE=48,len(PRICE_MARKETS)*RETRY_ATTEMPTS,CYCLE_BLOBS_MAX*RETRY_ATTEMPTS;PUTS_PER_CYCLE=RANKING_PUTS_PER_CYCLE+MARKET_PUTS_PER_CYCLE
RANKING_WORST=(SCHEDULED_MAX+RECOVERY_MAX)*RANKING_PUTS_PER_CYCLE;_l=(SCHEDULED_MAX+RECOVERY_MAX)*PUTS_PER_CYCLE
NAMED_PARTITIONS_WORST={'options':60,_K[7]:135,_K[8]:195,_K[9]:195,_K[10]:45};OTHER_PARTITIONS_WORST=630;OTHER_PARTITIONS_OWNER_APPROVAL=_K[11]
PUT_LEDGER_CAP,PUT_DAILY_LIMIT,DAILY_TARGET_CEILING,ACCOUNT_WORST=600,549,800,RANKING_WORST+OTHER_PARTITIONS_WORST;MARGIN=950-ACCOUNT_WORST;RUN_LOG_MAX_BYTES=5000000
class CadenceDenied(ValueError):pass
_R=lambda c,m:cp.req(c,m,CadenceDenied)
def utc(now):_R(isinstance(now,datetime)and now.utcoffset()is not None,_K[12]);return now.astimezone(timezone.utc)
def slot(now):return u.hour if(u:=utc(now)).hour in UTC_SLOTS and u.minute<10 else None
def overlaps_slot(now,run_minutes=COLLECTOR_TASK_LIMIT_MINUTES):
 u=utc(now);c=u+timedelta(minutes=run_minutes)
 return any(u<b+timedelta(minutes=SLOT_TASK_LIMIT_MINUTES)and c>b-timedelta(minutes=5)for d in(-1,0,1)for a in UTC_SLOTS for b in[(u+timedelta(days=d)).replace(hour=0,minute=0,second=0,microsecond=0)+timedelta(hours=a)])
empty=lambda day:{_M:SCHEMA,_F:day,_C:[],_E:0,_B:0}
_RX=((re.compile(_PC['spx']),'~'),(re.compile(r'\S+@\S+'),'~'),(re.compile(_PC['spy']),'~'),(re.compile(_PC['spz']),'~'),(re.compile(_PC['sq0']),''),(re.compile(_PC['sq1']),'~'));_RL=re.compile(_PC['sq2'])
sanitize_text=lambda text,limit=40:re.sub(r'\s+',' ',functools.reduce(lambda s,a:a[0].sub(a[1],s),_RX,str(text))).strip()[:limit]
def append_run_log(root,phase,status,code=''):
 try:
  a=Path(root)/_PC['slp'];a.parent.mkdir(parents=True,exist_ok=True);ob._safe_path(a);ob._safe_path(b:=a.with_name('run.log.1'))
  if a.is_file()and a.stat().st_size>RUN_LOG_MAX_BYTES:os.replace(a,b)
  with a.open('a',encoding='utf-8',newline='\n')as f:f.write('\t'.join([datetime.now(timezone.utc).strftime(_PC['s5x']),*(v if _RL.fullmatch(v)else'INVALID'for v in(phase,status,code))])+'\n')
  return True
 except(OSError,ValueError):return False
def read_state(path,now):
 a=utc(now).strftime(_G);ob._safe_path(path)
 if not path.exists():return empty(a)
 _R(path.stat().st_size<=2048,_D)
 try:
  x=json.loads(path.read_text('utf-8'));s,r=x[_C],x[_E];_R(set(x)==set(empty(a))and x[_M]==SCHEMA and datetime.strptime(x[_F],_G).strftime(_G)==x[_F]<=a and type(s)is list and all(type(i)is int and i in UTC_SLOTS for i in s)and s==sorted(set(s))and type(r)is int and 0<=r<=RECOVERY_MAX,_D)
  if x[_F]==a:b=len(s)+r;_R(type(x[_B])is int and x[_B]in(b*PUTS_PER_CYCLE,*(b*c for c in(48,60,66,93,96))),_D);x[_B]=b*PUTS_PER_CYCLE
 except(ValueError,TypeError,KeyError,OverflowError):raise CadenceDenied(_D)from None
 return empty(a)if x[_F]<a else x
def evaluate(state,now,mode,*,signed_allowance=False,snapshot_age_hours=None):
 _R(state[_F]==(u:=utc(now)).strftime(_G),_K[13]);g=state[_C];b,c,h={**state,_C:list(g)},_H,snapshot_age_hours
 if mode=='scheduled':
  if(s:=slot(u))in g:return _K[14],state
  d=([x for x in UTC_SLOTS if x<=u.hour]or([1]if h is not None and(h>=12 or u.minute<50 and h>=8)else[]))if s is None else[x for x in UTC_SLOTS if x<=s]
  if s is None:c=_I
  if not(a:=[x for x in d if x not in g]):return _K[15],state
  if len(g)>=SCHEDULED_MAX:return _K[16],state
  b[_C]=sorted([*g,*a]);b[_B]+=PUTS_PER_CYCLE*(len(a)-1)
 elif mode=='recovery':
  if not signed_allowance:return _K[17],state
  if state[_E]>=RECOVERY_MAX:return _K[18],state
  b[_E]+=1
 else:raise CadenceDenied(_K[19])
 b[_B]+=PUTS_PER_CYCLE;_R(b[_B]<=_l,_K[20]);_R((len(b[_C])+b[_E])*RANKING_PUTS_PER_CYCLE+OTHER_PARTITIONS_WORST<=ACCOUNT_WORST,_K[21]);return c,b
def _s(a,b):ob._safe_path(a);return atomic_write_bytes(a,json.dumps(b,sort_keys=True,separators=(',',':')).encode(),fsync_dir=False)
def admit(path,now,mode,*,signed_allowance=False,commit=False,snapshot_age_hours=None):
 now=utc(now);ob._safe_path(path);ob._safe_path(c:=path.with_name(path.name+'.lock'));e=lambda:evaluate(read_state(path,now),now,mode,signed_allowance=signed_allowance,snapshot_age_hours=snapshot_age_hours)
 if not commit:return e()
 path.parent.mkdir(parents=True,exist_ok=True)
 with ob._locked(c):
  a,b=e()
  if a in ADMITTED:_s(path,b)
  return a,b
proof=lambda:{_M:'B36_DETERMINISTIC_KV_DAILY_WORST_V1',_PC['sq3']:PUTS_PER_CYCLE,_PC['sq4']:dict(NAMED_PARTITIONS_WORST),_PC['sq5']:ACCOUNT_WORST,'headroom_margin':MARGIN,'put_ledger_cap':PUT_LEDGER_CAP,_PC['sq6']:0}
