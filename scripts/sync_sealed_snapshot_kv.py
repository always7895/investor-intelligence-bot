import argparse,json,os,re,shutil,subprocess,sys,time;from datetime import datetime,timedelta,timezone;from pathlib import Path
_sd=str(Path(__file__).resolve().parent);_sd in sys.path or sys.path.insert(0,_sd)
import core_primitives as cp_mod,public_options_provider_gate as core,ranking_write_policy as write_policy
carry=write_policy;ROOT=Path(__file__).resolve().parents[1];_3,_4,_H,_af,_ap,_cq=carry.plain_path,core.req,timezone.utc,re.compile,re.search,re.fullmatch
_PC=cp_mod.py_cat();_S=_PC['os_ssk'].split('\t');_S31=_S[31].split(',');_S32=_S[32].split(',')
_y,_A,_G,_L,_WA,_M,_O,_ag,_ai,_RA,_MA,_DL,_K,_U9,_N=_S31[0],_S31[1],_S31[2],_S31[3],_S31[4],_S31[5],_S31[6],_S31[7],_S31[8],_S31[9],_S31[10],_S31[11],_S31[12],_S31[13],_S31[14];_am,_an,_PL,_DD=_S32[0],_S32[1],_S32[2],_S32[3]
CLOUD_DIR=ROOT/'cloud';NS='96142af40b5d4213862d5483fe3a66da';REMOTE='--remote';ATTEMPTS=3;RETRY_SECONDS=5.;AUTH_RETRY_SECONDS=15.
LAST_ERROR=[];LAST_CALL={'attempts':0,'exit_code':None,_y:'NONE'};LAST_CALL_DETAIL={_A:None,_G:None};TOTAL_ATTEMPTS=PUT_ATTEMPTS=0;ACTIVE_WRITE_BUDGET=ACTIVE_WRITE_RESERVATION=ACTIVE_PUT_GATE=None;CLOCK_PROVEN=False
BLOB_PREFIX='blob:v1:';RUN_KEY_TTL_SECONDS=BLOB_TTL_SECONDS=30*86400;BLOB_REUSE_SECONDS=20*86400;LEDGER=ROOT/_S[0];RUN_ID=_af(_S[1]);_l=_af('[0-9a-f]{64}');KV_DAILY_LIMIT='DAILY_KV_LIMIT'
TRANSIENT_CATEGORIES={'NETWORK_FAILURE','TRANSIENT_HTTP','TIMEOUT'};KV_GET_HTTP_STATUS=_af(_S[2]);_n=_af(r"\x1b\[[0-?]*[ -/]*[@-~]");CRLF='\r\n';_m=frozenset(_S[3].split())
OUTCOME_WIRE_VALUES={op:{k:frozenset(v)for k,v in f.items()}for op,f in((cp_mod.safe_read_json(ROOT/_S[4])or{}).get('sync_wire_cfg')or{}).items()}
sha,_try,D0=core.sha256_text,cp_mod._try,json.loads
class CliUnavailable(RuntimeError):pass
class WriteBudgetUnavailable(RuntimeError):pass
_u,_v,_x,_z,_B,_E,_I,_J,_P,_R,_SO,_T,_V,_W,_aa,_ab,_ac,_ad,_ah,_aj,_ak,_al,_ao,_U5,_U6='run_id','utf-8',_PC['slk'],'phase','UNKNOWN','NONE',_S[5],'AUTHENTICATION_ERROR','NO_CHANGE','wrangler','objects','--path',_S[6],_PC['spa'],_S[7],_S[8],_PC['spb'],_PC['spc'],_S[9],_S[10],'generated_at','WRITE_BUDGET','assignment','core_run_id','manifest'
def _cli_command():
 try:j=lambda p:D0(p.read_text(_v));d=CLOUD_DIR/_am/_R;b=d/'bin'/'wrangler.js';a=os.getenv('PROJECT_NODE')or os.getenv('NODE_FOR_RUNNER')or shutil.which('node');v=j(CLOUD_DIR/_PL)['packages'][_PC['spm']]['version'];_4(a and Path(a).is_file()and b.is_file()and j(CLOUD_DIR/_an)[_DD][_R]==v==j(d/_an)['version'],'',CliUnavailable);return[str(Path(a).resolve()),str(b)]
 except(OSError,ValueError,KeyError,TypeError)as c:raise CliUnavailable()from c
def _permit():_4(ACTIVE_PUT_GATE is not None and ACTIVE_WRITE_RESERVATION is not None,_S[11],WriteBudgetUnavailable);_4(ACTIVE_PUT_GATE.permit(),_S[12],WriteBudgetUnavailable);_4(ACTIVE_WRITE_RESERVATION.launch(ACTIVE_PUT_GATE.now()),_S[13],WriteBudgetUnavailable)
def _run_cli(args,products=()):
 a=_cli_command()
 if args[:3]==['kv','key','put']:_permit()
 _4(args[:3]!=['kv','bulk','put']or products,_S[11],WriteBudgetUnavailable)
 for p in products:
  if ACTIVE_WRITE_RESERVATION is not None:ACTIVE_WRITE_RESERVATION.select(p)
  _permit()
 return subprocess.run([*a,*args],cwd=str(CLOUD_DIR),capture_output=True,text=True,encoding=_v,errors='replace',timeout=300)
def _f(l,j):
 d=[_n.sub('',s or'')for s in(l,j)];a='\n'.join(d);h={int(c)for c in re.findall(_PC['spn'],a,re.I)if 1<=int(c)<=999999};b={int(v)for v in re.findall(_PC['spo'],a,re.I)}|{int(v)for v in KV_GET_HTTP_STATUS.findall(a)if 100<=int(v)<=599};g=bool(_ap(_PC['spl'],a,re.I))
 for m in d:
  for n in m,*m.splitlines():
   if isinstance(i:=_try(lambda c=n:D0(c),None,(ValueError,TypeError)),dict):
    if i.get('success')is False:h.update(e['code']for e in i.get('errors')or[]if isinstance(e,dict)and type(e.get('code'))is int and 1<=e['code']<=999999);b.update(v for f in('status','status_code','statusCode')if type(v:=i.get(f))is int and 100<=v<=599)
    g=g or i.get('name')==_PC['sps']and any(isinstance(i.get(k),str)for k in('message','stack'))
 return a,h,b,g
def classify_cli_error(stdout,stderr):a,b,_,c=_f(stdout,stderr);d=int(m[1])if(m:=KV_GET_HTTP_STATUS.search(a))else None;return _J if 10000 in b or c else KV_DAILY_LIMIT if 10048 in b or _ap(_PC['spp'],a,re.I)else _aj if 7009 in b or _ap(_PC['spq'],a,re.I)else'NETWORK_FAILURE'if _ap(_PC['spr'],a,re.I)else _aj if d is not None and(d==429 or 500<=d<=599)else _B
_cli_failure_detail=lambda so,se:(lambda b,a:{_A:next(iter(a))if len(a)==1 else None,_G:next(iter(b))if len(b)==1 else None})(*_f(so,se)[1:3])
_g=lambda a:_try(lambda:bool((c:=a[3]).startswith(BLOB_PREFIX)and _T in a and(b:=_run_cli(['kv','key','get',c,_N,NS,REMOTE])).returncode==0 and b.stdout.rstrip(CRLF)==Path(a[a.index(_T)+1]).read_bytes().decode().rstrip(CRLF)),False,(OSError,ValueError,IndexError,UnicodeError,CliUnavailable,WriteBudgetUnavailable,subprocess.SubprocessError))
def _run_with_retry(args,attempts=None):
 global TOTAL_ATTEMPTS,PUT_ATTEMPTS;attempts,a,f,b=attempts or ATTEMPTS,0,args[:3]==['kv','key','put'],0;LAST_ERROR.clear();j=lambda q=None,o='',e='':subprocess.CompletedProcess(args,q,o,e)
 for i in range(1,attempts+1):
  d=ACTIVE_WRITE_RESERVATION.remaining if f and ACTIVE_WRITE_RESERVATION is not None else None
  try:p=_run_cli(args);a+=1;g=_E if p.returncode==0 else classify_cli_error(p.stdout,p.stderr)
  except CliUnavailable:p,g=j(),_S[14]
  except WriteBudgetUnavailable:p,g=j(),_I
  except subprocess.TimeoutExpired as k:a+=1;l,n=(v.decode(_v,'replace')if isinstance(v,bytes)else v or''for v in(k.stdout,k.stderr));p=j(None,l,n);g='TIMEOUT'if(c:=classify_cli_error(l,n))==_B else c
  except OSError:a+=1;p,g=j(),_S[15]
  if d is not None:b+=d-ACTIVE_WRITE_RESERVATION.remaining
  LAST_CALL.update(attempts=a,exit_code=p.returncode,error_category=g);LAST_CALL_DETAIL.update(_cli_failure_detail(p.stdout,p.stderr)if p.returncode!=0 else{_A:None,_G:None})
  if p.returncode==0:break
  LAST_ERROR[:]=[g]
  if f and g in TRANSIENT_CATEGORIES and _g(args):p=j(0);LAST_CALL.update(attempts=a,exit_code=0,error_category=_E);LAST_ERROR.clear();break
  m=KV_GET_HTTP_STATUS.search(f"{p.stdout or''}\n{p.stderr or''}");h=g==_J or g==_B and p.returncode is not None and bool(m and int(m[1])==401)
  if g not in TRANSIENT_CATEGORIES and not h or i==attempts:break
  time.sleep((AUTH_RETRY_SECONDS if h else RETRY_SECONDS)*i)
 TOTAL_ATTEMPTS+=a;PUT_ATTEMPTS+=int(f)*a
 if f and ACTIVE_WRITE_RESERVATION is not None:ACTIVE_WRITE_RESERVATION.retire(attempts-b)
 if LAST_CALL[_y]==KV_DAILY_LIMIT and ACTIVE_WRITE_BUDGET is not None:ACTIVE_WRITE_BUDGET.stop_until_reset(datetime.now(_H))
 return p
client_put=lambda key,lp,ttl=None,attempts=None:_run_with_retry(['kv','key','put',key,_T,str(lp),_N,NS,REMOTE,*(['--ttl',str(ttl)]if ttl else[])],attempts).returncode==0
def client_get(key):return p.stdout.rstrip(CRLF)if(p:=_run_with_retry(['kv','key','get',key,_N,NS,REMOTE])).returncode==0 else None
load_ledger=lambda path=None:_try(lambda:{str(k):float(v)for k,v in a.items()}if isinstance(a:=D0(_3(path or LEDGER).read_text(_v)),dict)else{},{},(OSError,ValueError,TypeError))
save_ledger=lambda ledger,path=None:core.atomic_write_json(_3(path or LEDGER),{k:v for k,v in ledger.items()if v>=time.time()-BLOB_TTL_SECONDS})
def validate_outcome_wire(b):a=OUTCOME_WIRE_VALUES.get(b.get('operation'));_4(a is not None and not any(b.get(f)not in c for f,c in a.items()),_S[16])
_o=lambda op:{'schema_version':1,'operation':op,'status':'FAILED',_z:'INPUT',_y:_B,_O:'NOT_ATTEMPTED',_u:'',_PC['spd']:0,_PC['spe']:0,_PC['spf']:None,_ac:0,_ai:0,_ad:0,_M:[],_L:0,_WA:0,_RA:400,_MA:600,_DL:1000,_PC['spg']:0,_PC['sph']:0,_PC['spi']:0,_PC['spj']:0,_ag:None,_PC['spk']:None}
def _a(a,b=None):
 a.update({_PC['spd']:TOTAL_ATTEMPTS,_PC['spe']:LAST_CALL['attempts'],_PC['spf']:LAST_CALL['exit_code'],_y:b or LAST_CALL[_y],_WA:PUT_ATTEMPTS})
 if(r:=ACTIVE_WRITE_RESERVATION)is not None:a[_L]=r.reserved;[a.update({k+s:v for k,v in c.items()})for s,c in(('_writes_reserved',r.reserved_by_product),('_writes_attempted',r.attempted))]
def _c(a,b):
 if not a[_M]:c=b.split(':',2)[1]if b.startswith('v213:')else'';a[_M].append({'key_kind':BLOB_PREFIX if b.startswith(BLOB_PREFIX)else'snapshot:'if b.startswith('snapshot:')else('v213:'+c if _cq('[a-z0-9_-]{1,32}',c)else'v213:other')if b.startswith('v213:')else'unknown',_A:LAST_CALL_DETAIL[_A],_G:LAST_CALL_DETAIL[_G],'attempt_count':LAST_CALL['attempts']})
def _j(a,c=None,b=None):
 _a(a,b)
 if c is not None:_c(a,c)
 return 1
def _i(b,a,c):
 _a(b,_S[17]if a is None else _E);b[_ag]=c
 if a is not None:b.update(status=_S[18],phase='COMPLETE',retained_run_id=a[_u])
 return 1 if a is None else 0
def _d(b,e):_4(isinstance(b,dict)and isinstance(d:=b.get('sha256'),str)and _l.fullmatch(d)and type(f:=b.get('utf8_bytes'))is int and 0<=f,'');c=client_get(e);_4(c is None or len(c.encode())==f and sha(c)==d,'');return c
def _e():
 if(h:=client_get(_x))is None:return
 e=D0(h);_4(isinstance(e,dict)and isinstance(g:=e.get(_u),str)and RUN_ID.fullmatch(g),'')
 if(c:=client_get(f:=f'snapshot:{g}:{carry.SEALED_MANIFEST_KEY}'))is None:return
 _4(sha(c)==e.get('seal_sha256'),'');b=D0(c);d=b.get(_U5,g);_4(isinstance(b,dict)and b.get(_u)==g and isinstance(b.get(_SO),dict)and isinstance(d,str)and RUN_ID.fullmatch(d),'');return h,e,f,c,b,d
READBACK_TRIES,READBACK_POLL_SECONDS,READBACK_BUDGET_SECONDS,_RB_SPENT=12,10.,120.,[0.]
_ptr=lambda q:_try(lambda:RUN_ID.fullmatch(D0(q)[_u])[0],None,(ValueError,KeyError,TypeError))
def _bulk(keys,f):
 global TOTAL_ATTEMPTS
 if not LAST_CALL['attempts']:return{}
 TOTAL_ATTEMPTS+=1
 return _try(lambda:(f.write_text(json.dumps(keys[:100]),_v),o:=_run_cli(['kv','bulk','get',str(f),_N,NS,REMOTE]).stdout)and{k:v.get('value')if isinstance(v,dict)else v for k,v in D0(o[o.index('{'):]).items()},{},Exception)
def _bulk_put(items,stage):
 global TOTAL_ATTEMPTS,PUT_ATTEMPTS;r=ACTIVE_WRITE_RESERVATION
 if len(items)<2 or r is None or r.remaining<len(items):return ATTEMPTS
 f,n=stage/'__puts.json',r.remaining;f.write_text(json.dumps([{'key':k,'value':p.read_bytes().decode(),'expiration_ttl':t}for k,p,t,_ in items]),_v)
 try:p=_run_cli(['kv','bulk','put',str(f),_N,NS,REMOTE],[i[3]for i in items])
 except Exception:p=None
 if not(n:=n-r.remaining):return ATTEMPTS
 TOTAL_ATTEMPTS+=1;PUT_ATTEMPTS+=n
 if p is None or p.returncode!=0:
  g=_B if p is None else classify_cli_error(p.stdout,p.stderr);LAST_CALL.update(attempts=1,exit_code=None if p is None else p.returncode,error_category=g);LAST_CALL_DETAIL.update(_cli_failure_detail(p.stdout,p.stderr)if p is not None else{_A:None,_G:None})
  if g==KV_DAILY_LIMIT and ACTIVE_WRITE_BUDGET is not None:ACTIVE_WRITE_BUDGET.stop_until_reset(datetime.now(_H))
  return ATTEMPTS-1
 LAST_CALL.update(attempts=1,exit_code=0,error_category=_E);LAST_CALL_DETAIL.update({_A:None,_G:None})
 for*_,pr in items:r.select(pr);r.retire(ATTEMPTS-1)
 return 0
def put_all(items,stage):
 if not(n:=_bulk_put(items,stage)):return len(items)
 if n<ATTEMPTS and LAST_CALL[_y]in{KV_DAILY_LIMIT,_I}:return 0
 for i,(k,p,t,pr)in enumerate(items):
  ACTIVE_WRITE_RESERVATION.select(pr)
  if not client_put(k,p,t,*([n]if n<ATTEMPTS else[])):return i
 return len(items)
def _readback(key,want_sha):
 for a in range(READBACK_TRIES):
  c=time.monotonic();b=client_get(key);_RB_SPENT[0]+=time.monotonic()-c if a else 0.
  if b is not None and sha(b)==want_sha or a==READBACK_TRIES-1 or LAST_CALL[_y]in{KV_DAILY_LIMIT,_J}or _RB_SPENT[0]+READBACK_POLL_SECONDS>READBACK_BUDGET_SECONDS:return b
  time.sleep(READBACK_POLL_SECONDS);_RB_SPENT[0]+=READBACK_POLL_SECONDS
_h=lambda a:_3(a/carry.AMBIGUOUS_NAME).unlink(missing_ok=True)
def _recover_pending(root):
 global TOTAL_ATTEMPTS;c=dict(LAST_CALL),dict(LAST_CALL_DETAIL),TOTAL_ATTEMPTS
 try:
  d=D0(_3(root/carry.AMBIGUOUS_NAME).read_text(_v));g,f=d[_u],d['pointer_sha256']
  if not(isinstance(g,str)and RUN_ID.fullmatch(g)and isinstance(f,str)and _l.fullmatch(f)):return False
  a=_3(root/g);j,h=_3(a/_K).read_bytes(),client_get(_x)
  if carry.sha256_hex(j)!=f or h is None or sha(h)!=sha(j.decode().strip()):return False
  i=min(time.time(),datetime.strptime(g[:16],'%Y%m%dT%H%M%SZ').replace(tzinfo=_H).timestamp());e,b=D0(_3(a/_U9).read_text(_v)),load_ledger()
  b.update({k[8:]:i for k in e if k.startswith(BLOB_PREFIX)and k[8:]not in b});save_ledger(b);carry.confirm_snapshot(a);_h(root);shutil.rmtree(a/'.kv-stage',ignore_errors=True);return True
 except(OSError,ValueError,KeyError,TypeError):return False
 finally:LAST_CALL.update(c[0]);LAST_CALL_DETAIL.update(c[1]);TOTAL_ATTEMPTS=c[2]
def _discover_last_good(sr):
 from publish_sealed_snapshot import MACRO_KEY,OBJECT_KEYS
 try:
  if(k:=_e())is None:return None,LAST_CALL_DETAIL[_A]==404
  q,s,i,g,c,h=k;t,o=s[_u],c[_SO];_4(1<=len(o)<=4096,'');l,e,a=f'snapshot:{t}:',f'snapshot:{h}:',{i:g}
  for d,j in o.items():
   p=(l if _U5 in c and d==_PC['slf']else e)+d if d in(*OBJECT_KEYS,MACRO_KEY)else f"{BLOB_PREFIX}{j.get('sha256','')}"
   if p not in a:
    if(r:=_d(j,p))is None:return None,False
    a[p]=r
  if carry.ranking_from_objects(a,s)is None:return None,client_get(_x)==q
  if client_get(_x)!=q:return None,False
  f=_3(sr/t)
  for d,m in(_U9,json.dumps(a,ensure_ascii=False,separators=(',',':')).encode()),(_K,q.encode()):
   if(n:=_3(f/d)).exists()and not cp_mod.corrupt_json(n):
    if(D0(rb)!=a if d==_U9 else rb!=m)if(rb:=n.read_bytes())is not None else False:return None,False
   else:cp_mod.atomic_write_bytes(n,m)
  carry.confirm_snapshot(f);return carry.confirmed_snapshot(sr),False
 except(ValueError,KeyError,TypeError):return None,False
def _k(b,c,d,f,a,i):
 e=a.parts(c[_SO],c['pointer']);_4(b[_U5]==e[_U5]and{k:v for k,v in b['core'].items()if k!=a.PIPELINE_KEY}=={k:v for k,v in e['core'].items()if k!=a.PIPELINE_KEY},_S[19]);g,h=b[_U6][_W],e[_U6].get(_W,e[_U6][_ak])
 if a.instant(g)==a.instant(h):_4({k:v for k,v in b['lazy'].items()if k in a.RANKING_KEYS}=={k:v for k,v in e['lazy'].items()if k in a.RANKING_KEYS},_S[20])
 else:_4(a.instant(g)==a.instant(b[_U6][_ak])and d is not None and i.publication_due(c['ranking'],d,f)!=_P,_S[21])
def sync_run(c,a):
 global ACTIVE_WRITE_BUDGET,ACTIVE_WRITE_RESERVATION;l=write_policy;c=_3(c);e=D0(_3(c/_U9).read_text(_v));h=D0(t:=_3(c/_K).read_text(_v).strip());_4(isinstance(e,dict)and e and all(isinstance(k,str)and isinstance(v,str)for k,v in e.items()),'');_4(isinstance(h,dict)and RUN_ID.fullmatch(str(h.get(_u,''))),'');a[_u]=h[_u];n=f"snapshot:{a[_u]}:";f=l.parts(e,h)if n+carry.SEALED_MANIFEST_KEY in e else None;q=set(f['physical'])|{n+carry.SEALED_MANIFEST_KEY}if f else None
 for A,r in e.items():
  _4(not r.endswith(('\r','\n')),'')
  if A.startswith(BLOB_PREFIX):_4(_l.fullmatch(d:=A[8:])and sha(r)==d,'')
  elif q is not None and _U5 in f[_U6]and A not in q or(q is None or _U5 not in f[_U6])and(not A.startswith(n)or A==n):cp_mod.throw(ValueError())
 _RB_SPENT[0]=0.;_recover_pending(c.parent);x,a[_z],i=sorted(e.items()),'PREFLIGHT',carry.ranking_from_objects(e,h);b=_try(lambda:carry.confirmed_snapshot(c.parent),None,(OSError,ValueError,KeyError,TypeError));B=ACTIVE_WRITE_BUDGET=write_policy.PublicationWriteBudget(LEDGER.with_name(_S[22]));m,s,V=False,datetime.now(_H),None
 late=lambda r:bool(CLOCK_PROVEN and r)and r[:16]>(s+timedelta(minutes=20)).strftime('%Y%m%dT%H%M%SZ')
 if b and b[_u]>h[_u]and not late(b[_u]):return _i(a,b,_P)
 if f is not None:
  if(r:=client_get(_x))is None and LAST_CALL_DETAIL[_A]!=404:return _j(a,_x)
  V=_ptr(r)
 if f is not None and(b is None or V and V!=b[_u]):W,m=_discover_last_good(c.parent);b=W or b
 if(r:=max(''if late(V)else V or'',b[_u]if b and not late(b[_u])else''))>h[_u]:return _i(a,{_u:r},_P)
 if f is not None and i is None and(b is not None or not m):return _i(a,b,_V)
 if f is not None and f[_U5]!=h[_u]:
  if b is None:return _i(a,None,_V)
  _k(f,b,i,s,l,write_policy)
 elif i is not None and(f is None or V)and write_policy.publication_due(b['ranking']if b and not late(b[_u])else None,i,s)==_P and not write_policy.options_restored(f,b):return _i(a,b,_P)
 w,H=load_ledger(),time.time();z=l.write_plan(e,h,w,s,ATTEMPTS,BLOB_REUSE_SECONDS);o,C=z['reused'],z['counts'];g=ACTIVE_WRITE_RESERVATION=write_policy.PublicationWriteReservation(B,C)
 if not g.authorize(datetime.now(_H)):return _i(a,b,_al)
 a[_L],a[_ai]=g.reserved,len(o);p=_3(c/'.kv-stage');p.mkdir(exist_ok=True);j={k:F for G,(k,r)in enumerate(x)if k not in o and((F:=p/f'object-{G}.bin').write_bytes(r.encode())or 1)};(D:=p/'__pointer.bin').write_bytes(t.encode());a[_z]=_S[23]
 n=[(k,F,BLOB_TTL_SECONDS if k.startswith(BLOB_PREFIX)else RUN_KEY_TTL_SECONDS,z[_ao][k])for k,F in j.items()];a[_ac]=put_all(n,p)
 if a[_ac]<len(n):
  _a(a)
  if a[_y]in{KV_DAILY_LIMIT,_I}:return _i(a,b,KV_DAILY_LIMIT if a[_y]==KV_DAILY_LIMIT else _al)
  _c(a,n[a[_ac]][0]);return 1
 print(f"OBJECTS_UPLOADED {a[_ac]} BLOBS_REUSED {len(o)}");a[_z]=_S[24];R=_bulk([k for k,_ in x],p/'__keys.json')
 for k,r in x:
  if R.get(k)!=r and((E:=_readback(k,sha(r)))is None or sha(E)!=sha(r)):
   if k in o and w.pop(k[8:],None):save_ledger(w)
   _j(a,k,_ab if E is not None else None);return _i(a,b,KV_DAILY_LIMIT)if a[_y]==KV_DAILY_LIMIT else 1
  a[_ad]+=1
 print(f"READBACK_VERIFIED {a[_ad]}");a[_z]=_S[25]
 if f is not None:
  W=_ptr(r:=client_get(_x))
  if W is None and(V or r is None and LAST_CALL_DETAIL[_A]!=404):return _j(a,_x)
  if W not in(None,V,b and b[_u],h[_u]):return _i(a,{_u:W},_P)
 try:carry.mark_pointer_pending(c)
 except(OSError,ValueError):return _j(a,b=_ah)
 y=PUT_ATTEMPTS;g.select(z[_ao][_x])
 if(I:=client_put(_x,D))or PUT_ATTEMPTS>y or LAST_CALL[_y]!=_I:a[_O]=_S[27]
 if not I:return _j(a,_x)
 a[_z]=_S[26]
 if(u:=_readback(_x,sha(t)))is None or sha(u)!=sha(t):return _j(a,_x,_ab if u is not None else None)
 a[_O]=_S[28];print(f"POINTER_LAST {a[_u]}");a[_z]=_S[29];w.update({k[8:]:H for k in j if k.startswith(BLOB_PREFIX)and k not in o});save_ledger(w);carry.confirm_snapshot(c);_h(c.parent);shutil.rmtree(p,ignore_errors=True);_a(a,_E);a.update(status='SUCCEEDED',phase='COMPLETE');return 0
def main():
 global TOTAL_ATTEMPTS,PUT_ATTEMPTS,ACTIVE_WRITE_BUDGET,ACTIVE_WRITE_RESERVATION;TOTAL_ATTEMPTS=PUT_ATTEMPTS=0;ACTIVE_WRITE_BUDGET=ACTIVE_WRITE_RESERVATION=None;LAST_CALL.update(attempts=0,exit_code=None,error_category=_E);LAST_CALL_DETAIL.update({_A:None,_G:None});g=argparse.ArgumentParser();g.add_argument('--run-dir',required=True);g.add_argument('--outcome-path',type=Path);c=g.parse_args();a,b,d=_o('SYNC'),None,1
 if c.outcome_path is not None:
  try:b=c.outcome_path.open('x',encoding=_v)
  except(OSError,ValueError):_a(a,_aa)
 try:
  if c.outcome_path is None or b is not None:d=sync_run(Path(c.run_dir),a)
 except(ValueError,KeyError,TypeError):_a(a,_S[30])
 except OSError:_a(a,_ah)
 except Exception:_a(a,_B)
 ACTIVE_WRITE_BUDGET=ACTIVE_WRITE_RESERVATION=None;validate_outcome_wire(a)
 if b is not None:
  try:
   with b:json.dump(a,b,separators=(',',':'),allow_nan=False)
  except(OSError,ValueError):a.update(status='FAILED',error_category=_aa);d=1
 print('SYNC_OUTCOME '+json.dumps(a,separators=(',',':'),allow_nan=False))
 if d:print(f"SYNC_OUTCOME_FAILED phase={a[_z]} category={a[_y]} attempts={a[_PC['spe']]} pointer_state={a[_O]}",file=sys.stderr)
 return d
if __name__=='__main__':sys.exit(main())
