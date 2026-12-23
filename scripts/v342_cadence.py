#!/usr/bin/env python3
_B,_C,_D,_E,_F,_G,_H,_I,_J,_K='reserved_tries','scheduled_slots','CADENCE_LEDGER_INVALID','recovery_count','utc_day','%Y-%m-%d','ADMITTED_RESERVED','ADMITTED_CATCHUP','market_prices','schema'
# KV PUTs per cycle, every retry counted: (4 option + 5 view-model + 9 price blobs) x 3 + 48 ranking = 102. A new blob raises the sum: change the constant, the assert below and config/v342-publication-cadence.json together.
import sys as _sys_p,pathlib as _pl_p;_sd_p=str(_pl_p.Path(__file__).resolve().parent);_sd_p in _sys_p.path or _sys_p.path.insert(0,_sd_p);import functools,json,os,re;from datetime import datetime,timedelta,timezone;from pathlib import Path;import ranking_write_policy as old_budget,core_primitives as cp;from core_primitives import atomic_write_bytes;ADMITTED=_H,_I;SCHEMA='V342_SEC_CADENCE_V1';UTC_SLOTS=1,9,17;SCHEDULED_MAX=3;RECOVERY_MAX=2;_g=5;SLOT_TASK_LIMIT_MINUTES=55;COLLECTOR_TASK_LIMIT_MINUTES=45;_m=14;_n=1;_i=1;RETRY_ATTEMPTS=3;OPTION_BLOBS=4;VIEW_MODEL_BLOBS=3;_h=2;VIEW_MODEL_BLOBS_MAX=VIEW_MODEL_BLOBS+_h;v346_flag=lambda name:os.environ.get(name,'1')!='0';PRICE_MARKETS=tuple('US TAIWAN SWEDEN EUROPE JAPAN KOREA UK HK CANADA'.split());_q=len(PRICE_MARKETS);CYCLE_BLOBS_MAX=OPTION_BLOBS+VIEW_MODEL_BLOBS_MAX+_q;RANKING_PUTS_PER_CYCLE=(_m+_n+_i)*RETRY_ATTEMPTS;_a=OPTION_BLOBS*RETRY_ATTEMPTS;_b=VIEW_MODEL_BLOBS_MAX*RETRY_ATTEMPTS;PRICE_PUTS_PER_CYCLE=_q*RETRY_ATTEMPTS;MARKET_PUTS_PER_CYCLE=CYCLE_BLOBS_MAX*RETRY_ATTEMPTS;PUTS_PER_CYCLE=RANKING_PUTS_PER_CYCLE+MARKET_PUTS_PER_CYCLE;_j=48,60,66,93,96;RANKING_WORST=(SCHEDULED_MAX+RECOVERY_MAX)*RANKING_PUTS_PER_CYCLE;_l=(SCHEDULED_MAX+RECOVERY_MAX)*PUTS_PER_CYCLE;NAMED_PARTITIONS_WORST={'options':60,_J:135,'estimate_blobs':195,'identity_shards':195,'leopold_13f':45};OTHER_PARTITIONS_WORST=sum(NAMED_PARTITIONS_WORST.values());OTHER_PARTITIONS_OWNER_APPROVAL='OWNER_APPROVED_D2_2026-12-01_600_TO_630';PUT_LEDGER_CAP=600;PUT_DAILY_LIMIT=549;DAILY_TARGET_CEILING=800;_e=950;ACCOUNT_WORST=RANKING_WORST+OTHER_PARTITIONS_WORST;MARGIN=_e-ACCOUNT_WORST;assert(RANKING_PUTS_PER_CYCLE,_a,_b,PRICE_PUTS_PER_CYCLE,MARKET_PUTS_PER_CYCLE,PUTS_PER_CYCLE,OTHER_PARTITIONS_WORST,RANKING_WORST,ACCOUNT_WORST,MARGIN,_l)==(48,12,15,27,54,102,630,240,870,80,510);assert SCHEDULED_MAX*PUTS_PER_CYCLE<=PUT_DAILY_LIMIT<PUT_LEDGER_CAP<=ACCOUNT_WORST and PUT_LEDGER_CAP<DAILY_TARGET_CEILING;assert NAMED_PARTITIONS_WORST[_J]>=(SCHEDULED_MAX+RECOVERY_MAX)*PRICE_PUTS_PER_CYCLE and NAMED_PARTITIONS_WORST['options']>=(SCHEDULED_MAX+RECOVERY_MAX)*_a;CadenceDenied=type('CadenceDenied',(ValueError,),{})
def utc(now):cp.req(isinstance(now,datetime)and now.utcoffset()is not None,'UTC_CLOCK_INVALID',CadenceDenied);return now.astimezone(timezone.utc)
def slot(now):return u.hour if(u:=utc(now)).hour in UTC_SLOTS and u.minute<10 else None
overlaps_slot=lambda now,run_minutes=COLLECTOR_TASK_LIMIT_MINUTES:(lambda u,c:any(u<b+timedelta(minutes=SLOT_TASK_LIMIT_MINUTES)and c>b-timedelta(minutes=_g)for d in(-1,0,1)for a in UTC_SLOTS for b in[(u+timedelta(days=d)).replace(hour=0,minute=0,second=0,microsecond=0)+timedelta(hours=a)]))(utc(now),utc(now)+timedelta(minutes=run_minutes));empty=lambda day:{_K:SCHEMA,_F:day,_C:[],_E:0,_B:0};_A=re.compile('[A-Za-z][A-Za-z0-9+.-]*://\\S+');_x=re.compile(r"\S+@\S+");_z=re.compile(r"(?i)\bbearer\s+\S+|\beyJ[\w-]{5,}\.[\w-]{5,}\.[\w-]*");_w=re.compile(r"(?i:[A-Za-z]:[\\/](?:Users|Documents and Settings)|/(?:home|Users))[\\/][^\r\n]*");_y=re.compile(r'(?:[A-Za-z]:[\\/]|\\\\)(?:[^\\/:*?"<>|\r\n]+[\\/])*|(?<![\w.:/])/(?:[^/\r\n]+/)+');_v=re.compile(r"\b[0-9A-Fa-f]{16,}\b|(?<![A-Za-z0-9+/_=-])(?![A-Z][A-Z0-9_]*(?![A-Za-z0-9_]))[A-Za-z0-9+/_=-]{20,}")
def sanitize_text(text,limit=40):return re.sub('\\s+',' ',functools.reduce(lambda s,a:a[0].sub(a[1],s),((_A,'~'),(_x,'~'),(_z,'~'),(_w,'~'),(_y,''),(_v,'~')),str(text))).strip()[:limit]
RUN_LOG_MAX_BYTES=5000000;_r=re.compile('[A-Za-z0-9_=.:~-]{0,80}')
def append_run_log(root,phase,status,code=''):
 try:
  a=Path(root)/'data/v342-publication/run.log';a.parent.mkdir(parents=True,exist_ok=True);old_budget._safe_path(a);old_budget._safe_path(a.with_name('run.log.1'))
  if a.is_file()and a.stat().st_size>RUN_LOG_MAX_BYTES:os.replace(a,a.with_name('run.log.1'))
  with a.open('a',encoding='utf-8',newline='\n')as f:f.write('\t'.join([datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),*(v if _r.fullmatch(v)else'INVALID'for v in(phase,status,code))])+'\n')
  return True
 except(OSError,ValueError):return False
def read_state(path,now):
 a=utc(now).strftime(_G);old_budget._safe_path(path)
 if not path.exists():return empty(a)
 cp.req(path.stat().st_size<=2048,_D,CadenceDenied)
 try:
  x=json.loads(path.read_text('utf-8'));s=x[_C];r=x[_E];cp.req(set(x)==set(empty(a))and x[_K]==SCHEMA and datetime.strptime(x[_F],_G).strftime(_G)==x[_F]<=a and type(s)==list and all(type(i)==int and i in UTC_SLOTS for i in s)and s==sorted(set(s))and type(r)==int and 0<=r<=RECOVERY_MAX,_D,CadenceDenied)
  if x[_F]==a:b=len(s)+r;cp.req(type(x[_B])==int and x[_B]in(b*PUTS_PER_CYCLE,*(b*c for c in _j)),_D,CadenceDenied);x[_B]=b*PUTS_PER_CYCLE
 except(ValueError,TypeError,KeyError,OverflowError):raise CadenceDenied(_D)from None
 return empty(a)if x[_F]<a else x
def evaluate(state,now,mode,*,signed_allowance=False,snapshot_age_hours=None):
 cp.req(state[_F]==(u:=utc(now)).strftime(_G),'DAY_STATE_MISMATCH',CadenceDenied);g=state[_C];b={**state,_C:list(g)};c=_H;h=snapshot_age_hours
 if mode=='scheduled':
  if(s:=slot(u))in g:return'DUPLICATE_SCHEDULED_SLOT',state
  if s is None:
   # v15: any-minute catch-up of missed slots; 00:xxZ advances slot 1 only when the local snapshot is stale
   c=_I;d=[x for x in UTC_SLOTS if x<=u.hour]or([1]if h is not None and(h>=12 or u.minute<50 and h>=8)else[])
  else:d=[x for x in UTC_SLOTS if x<=s]
  if not(a:=[x for x in d if x not in g]):return'OUTSIDE_PUBLICATION_WINDOW',state
  if len(g)>=SCHEDULED_MAX:return'SCHEDULED_DAILY_LIMIT',state
  b[_C]=sorted([*g,*a]);b[_B]+=PUTS_PER_CYCLE*(len(a)-1)
 elif mode=='recovery':
  if not signed_allowance:return'SIGNED_RECOVERY_ALLOWANCE_REQUIRED',state
  if state[_E]>=RECOVERY_MAX:return'RECOVERY_DAILY_LIMIT',state
  b[_E]+=1
 else:raise CadenceDenied('MODE_INVALID')
 b[_B]+=PUTS_PER_CYCLE;cp.req(b[_B]<=_l,'RANKING_CADENCE_OVER_BUDGET',CadenceDenied);cp.req((len(b[_C])+b[_E])*RANKING_PUTS_PER_CYCLE+OTHER_PARTITIONS_WORST<=ACCOUNT_WORST,'ACCOUNT_CADENCE_OVER_BUDGET',CadenceDenied);return c,b
def _s(a,b):old_budget._safe_path(a);return atomic_write_bytes(a,json.dumps(b,sort_keys=True,separators=(',',':')).encode(),fsync_dir=False)
def admit(path,now,mode,*,signed_allowance=False,commit=False,snapshot_age_hours=None):
 now=utc(now);old_budget._safe_path(path);c=path.with_name(path.name+'.lock');old_budget._safe_path(c);e=lambda:evaluate(read_state(path,now),now,mode,signed_allowance=signed_allowance,snapshot_age_hours=snapshot_age_hours)
 if not commit:return e()
 path.parent.mkdir(parents=True,exist_ok=True)
 with old_budget._locked(c):
  a,b=e()
  if a in ADMITTED:_s(path,b)
  return a,b
proof=lambda:{_K:'B36_DETERMINISTIC_KV_DAILY_WORST_V1','retry_inclusive_puts_per_cycle':PUTS_PER_CYCLE,'named_other_partitions_daily_worst':dict(NAMED_PARTITIONS_WORST),'deterministic_partition_worst_case_daily':ACCOUNT_WORST,'headroom_margin':MARGIN,'put_ledger_cap':PUT_LEDGER_CAP,'real_cloudflare_kv_puts':0}
