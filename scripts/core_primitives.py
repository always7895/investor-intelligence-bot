from __future__ import annotations
_C=isinstance;import atexit,calendar,copy,ctypes,email.utils,functools,gc,gzip,hashlib,io,ipaddress,json,math,os,platform,re,shutil,socket,sqlite3,ssl,stat,subprocess,tempfile,threading,time,urllib.error,urllib.parse,urllib.request,xml.etree.ElementTree as ET,zlib;from concurrent.futures import ThreadPoolExecutor;from contextlib import suppress;from datetime import date,datetime,timedelta,timezone;from pathlib import Path;from typing import Mapping;from urllib.parse import urlsplit;_PY_CAT_CACHE={}
def py_cat(a=None):
 p=Path(__file__).resolve().parents[1]/'config/py-catalog-v1.json'
 try:st=p.stat();c=(st.st_mtime_ns,st.st_size)
 except OSError:raise RuntimeError('PY_CATALOG_MISSING')from None
 if _PY_CAT_CACHE.get('sig')!=c:
  try:b=json.loads(p.read_bytes().decode())
  except(OSError,ValueError,UnicodeError):b=None
  if not _C(b,dict)or not b:raise RuntimeError('PY_CATALOG_INVALID')
  _PY_CAT_CACHE['sig'],_PY_CAT_CACHE['data']=c,b
 d=_PY_CAT_CACHE['data'];return d if a is None else d[a]
_PC=py_cat();Z_=_PC['sm_cp_z'].split('\n')
if 1:_l,_u,_v,_x,_y,_z,_A,_B,_E,_G,_I,_J,_K,_L,_M,_N,_O,_P,_R,_S,_T,_V,_W,_aa,_ab,_ac,_ad,_af,_ag,_ai,_aj,_ak,_al,_am,_an,_ao,_ap,_aq,_ar,_as,_at,_au,_av,_aw,_ay,_az,_aA,_aC,_aD,_aE,_aF,_aG,_aH,_aI,_aJ,_aK,_aL,_aM,_aN,_aO,_aQ,_aR,_aS,_aT,_aU,_aV,_aW,_aZ,_a0,_a2,_a3,_a4,_a5,_a7,_a8,_a9,_bb,_bc,_be,_bg,_K14,_K18=_PC['sm_cp_t0'].split('\n')
_UTC_Z_RE,_DTD_RE=re.compile(Z_[32]),re.compile(Z_[65],re.I);_MISSING,_DAY_CACHE,_ORD_CACHE,_MAX_DAY_CACHE,NASDAQ_MAX_BYTES=object(),{},{},65536,16*1024*1024;CONTACT_RE,CONTROL_CHARS_RE,_PRINTABLE_ASCII_RE=re.compile(Z_[52]),re.compile(Z_[73]),re.compile(Z_[101]);DEFAULT_PRODUCT=Z_[61];_CONTROL_MESSAGE=Z_[14]
class SecContactError(RuntimeError):pass
def req(a,b=Z_[182],exc_cls=ValueError):
 if not a:raise exc_cls(b)
_req=req;_a=lambda value:CONTROL_CHARS_RE.search(value)is not None;_c=lambda value:1<=len(value)<=512 and _PRINTABLE_ASCII_RE.fullmatch(value)is not None
def sec_identity_headers(f=DEFAULT_PRODUCT):
 c=os.getenv("SEC_CONTACT_EMAIL","")
 if _a(c):raise SecContactError(_CONTROL_MESSAGE)
 b=c.strip()
 if not CONTACT_RE.fullmatch(b):raise SecContactError(Z_[11])
 if _a(f)or not(e:=f.strip()):raise SecContactError(Z_[22])
 a=os.getenv("SEC_USER_AGENT",None)
 if a is not None and _a(a):raise SecContactError(_CONTROL_MESSAGE)
 d=f"{e} {b}"if a is None else a.strip()
 if _a(d):raise SecContactError(_CONTROL_MESSAGE)
 if b not in d:raise SecContactError(Z_[26])
 if not _c(b)or not _c(d):raise SecContactError(Z_[45])
 return{_bc:d,"From":b}
def try_call(fn,default=None,exc=Exception):
 try:return fn()
 except exc:return default
def try_do(fn,default=None,exc=Exception):
 try:return fn()
 except exc:return default()if callable(default)else default
def throw(exc,*a):
 if a:raise exc from a[0]
 raise exc
def within(cm,fn):
 with cm as v:return fn(v)
_try=try_call;rjson=lambda path,a=_A:json.loads(read_shared(path).decode(a));compact_json=lambda val,*,allow_nan=False,ensure_ascii=False:json.dumps(val,ensure_ascii=ensure_ascii,separators=(",",":"),allow_nan=allow_nan);utc_now=lambda*,floor_sec=False:datetime.now(timezone.utc).replace(microsecond=0)if floor_sec else datetime.now(timezone.utc);utc_iso=lambda dt=None:(dt or utc_now()).astimezone(timezone.utc).replace(microsecond=0).strftime(_ar)
def parse_utc_iso(a,*,strict_z=False):
 if not _C(a,str)or not(s:=a if strict_z else a.strip())or strict_z and not _UTC_Z_RE.fullmatch(s):return None
 try:dt=datetime.strptime(s,_ar).replace(tzinfo=timezone.utc)if strict_z else datetime.fromisoformat(s.replace("Z",Z_[157]).replace("z",Z_[157]))
 except ValueError:return None
 dt=dt.replace(tzinfo=timezone.utc)if dt.tzinfo is None else dt.astimezone(timezone.utc);return dt if not strict_z or utc_iso(dt)==s else None
def parse_utc_flex(a):
 if(dt:=parse_utc_iso(a))is not None or not _C(a,str)or not a.strip():return dt
 with suppress(TypeError,ValueError,IndexError):dt=email.utils.parsedate_to_datetime(a.strip());return(dt.replace(tzinfo=timezone.utc)if dt.tzinfo is None else dt.astimezone(timezone.utc))if dt else None
 return None
def _cache_day(val):
 if len(val)==10 and val[4]=="-"and val[7]=="-"and val.isascii()and val[:4].isdigit()and val[5:7].isdigit()and val[8:10].isdigit():
  with suppress(ValueError):
   dt=date(int(val[:4]),int(val[5:7]),int(val[8:10]))
   if len(_DAY_CACHE)>=_MAX_DAY_CACHE:_DAY_CACHE.clear();_ORD_CACHE.clear()
   _DAY_CACHE[val]=dt;_ORD_CACHE[val]=dt.toordinal();return dt
 if len(_DAY_CACHE)>=_MAX_DAY_CACHE:_DAY_CACHE.clear();_ORD_CACHE.clear()
 _DAY_CACHE[val]=None;return None
def _k(val):
 o=(date(int(val[:4]),int(val[5:7]),int(val[8:10]))if _C(val,str)and len(val)==10 and val[4]=="-"and val[7]=="-"else date.fromisoformat(val)).toordinal()
 if len(_ORD_CACHE)>=_MAX_DAY_CACHE:_ORD_CACHE.clear()
 _ORD_CACHE[val]=o;return o
parse_iso_day=lambda val,a=_DAY_CACHE.get:None if not _C(val,str)else _cache_day(val)if(dt:=a(val,_MISSING))is _MISSING else dt;_day_ord=lambda val,a=_ORD_CACHE.get:o if(o:=a(val))is not None else _k(val)
def _us_holidays(y):a=y%19;b,c=divmod(y,100);h=(19*a+b-b//4-(b-(b+8)//25+1)//3+15)%30;l=(32+2*(b%4)+2*(c//4)-h-c%4)%7;q=h+l-7*((a+11*h+22*l)//451)+114;return{date(y,q//31,q%31+1)-timedelta(2),*(d+timedelta((d.weekday()==6)-(d.weekday()==5 and m>1))for m,n in((1,1),(6,19),(7,4),(12,25))if m!=6 or y>2021 for d in[date(y,m,n)]),*(d+timedelta((w-d.weekday())%7)for m,n,w in((1,15,0),(2,15,0),(5,25,0),(9,1,0),(11,22,3))for d in[date(y,m,n)])}
canonical_day=lambda val:parse_iso_day(val)is not None
def finite_float(val,*,allow_str=False):
 tv=type(val)
 if tv is float:return val if math.isfinite(val)else None
 if tv is int and val.bit_length()<1024:return float(val)
 if val is None or _C(val,bool)or not allow_str and not _C(val,(int,float)):return None
 try:return x if math.isfinite(x:=float(val))else None
 except(TypeError,ValueError,OverflowError):return None
def pos_float(val,*,allow_str=False):
 tv=type(val)
 if tv is float:return val if val>0. and math.isfinite(val)else None
 if tv is int and val.bit_length()<1024:return float(val)if val>0 else None
 return x if(x:=finite_float(val,allow_str=allow_str))is not None and x>0. else None
def is_synthetic_full_gm(c,b,a):
 if a:return False
 r,g=finite_float(b),finite_float(c);return r is not None and r>0. and g is not None and g/r>=.985
def flat_fx(a):return{str(k).upper():r for k,v in(a or{}).items()if(r:=pos_float(v.get(Z_[133])if _C(v,Mapping)else v))}
def resolve_total_debt(td,sd,ld,ie,b=None,assets=None,a=None,c=False):
 td,sd,ld,ie,eq,ta,dr=(finite_float(x)for x in(td,sd,ld,ie,b,assets,a))
 if td is not None and td>=0.:return td
 if sd is not None or ld is not None:return((sd or 0.)+(ld or 0.))if(sd is None or sd>=0.)and(ld is None or ld>=0.)else None
 if c or(ie is not None and ie!=0.):return None
 if eq is not None and ta is not None:return 0. if eq>0. and ta>=eq and(ta-eq-max(0.,dr or 0.))<=.5*ta else None
 return 0. if ie==0. else None
def operating_roic_fallback(c,debt,e,a,ebit_ttm,b,f=.79):
 ic,d,eq,cs,eb,rv,tx=(finite_float(x)for x in(c,debt,e,a,ebit_ttm,b,f))
 if None in(ic,eq,cs,eb,rv,tx)or ic>0. or rv<=0. or eq<=0. or tx<=0.:return None
 d0=0. if d is None else d
 if d0<0. or cs<=d0 or d0+eq<.05*rv:return None
 io=min(d0+eq,max(ic+min(cs,.05*rv),.08*rv));return max(-2.,min(2.,tx*eb/io))if io>=.05*rv else None
def op_ic(debt,eq,a,rev):d,e,c,r=(finite_float(x)for x in(debt,eq,a,rev));return None if None in(d,e,c,r)or d<0. or r<=0. else d+e-max(0.,c-.05*r)
def calc_iroic(b,c,d,a,r1,r0=None,e=None,f=None,g=False,i=.79):
 b,c,d,a,r1,r0,e,f,tx=(finite_float(x)for x in(b,c,d,a,r1,r0,e,f,i))
 if g or None in(b,c,d,a,r1,tx)or r1<=0. or r0 is not None and r0<=0. or tx<=0.:return None,False
 if a<=0. or e is not None and e<=0. and d<=0. or f is not None and f<=0. and a<=0.:return None,False
 h=d-a
 if h<=0.:return None,b>c
 return(None,False)if h<.05*max(r1,a)else(max(-2.,min(2.,tx*(b-c)/h)),False)
def calc_gpa(gp,ta,rev=None,is_fin=False,cogs_missing=False):
 gp,ta,rv=(finite_float(x)for x in(gp,ta,rev))
 if is_fin or cogs_missing or gp is None or ta is None or ta<=0. or rv is not None and(rv<=0. or abs(gp)>1.05*rv):return None
 return max(-1.,min(2.,gp/ta))
def calc_yields(bb,b,c,mcap_usd,fx=1.,quarantine=False,shares_yoy=None):
 bb,dv,sb,mc,fx,a=(finite_float(x)for x in(bb,b,c,mcap_usd,fx,shares_yoy))
 if quarantine or not mc or mc<=0. or not fx or fx<=0.:return None,None
 cl=lambda v:max(-.5,min(.5,v));nb=cl((abs(bb or 0.)-abs(sb))*fx/mc)if sb is not None else cl(abs(bb)*fx/mc)if bb is not None and a is not None and a<=.01 else None;sy=None if bb is None and dv is None and sb is None else cl((abs(bb or 0.)+abs(dv or 0.)-abs(sb or 0.))*fx/mc);return nb,sy
def split_mult(a,c,b):
 sf,si=1.,int(str(c).replace("-","")[:8])
 for sp in a or():
  if _C(sp,(list,tuple))and len(sp)>=2 and si<int(str(sp[0]).replace("-","")[:8])<=b:
   d=sp[2]if len(sp)>2 else 1.
   if d:sf*=sp[1]/d
 return sf
def bar_mcap_usd(c,nd,root,today,k,j,bars_cache,e):
 if not _C(nd,dict):return None
 import global_universe as gu,publish_sealed_snapshot as pub;b,l=today.isoformat(),int(today.strftime("%Y%m%d"));d,_,_=gu._ccy_guard(nd,b);g=gu._pit_rows(d,Z_[47],b)or gu._pit_rows(d,Z_[57],b)
 if not g:return None
 h,i=g[-1];sd=parse_iso_day(str(h)[:10])
 if not(pos_float(i)and sd and 0<=(today-sd).days<=450):return None
 pub._O(root,c,a=bars_cache);bs=[r for r in(bars_cache or{}).get(c)or()if _C(r,list)and len(r)>=2 and _C(r[0],int)and r[0]<=l and pos_float(r[1])]
 if not bs:return None
 lb=bs[-1];f=str(lb[0]);bd=parse_iso_day(f"{f[:4]}-{f[4:6]}-{f[6:8]}")if len(f)==8 else None
 if not(bd and 0<=(today-bd).days<=14):return None
 cf=pub.quote_currency(c);qf=gu.fx_usd(cf[0],k)if cf else None
 if not qf:return None
 sf=split_mult(((e or{}).get(c)or{}).get("sp"),h,lb[0]);ar=pos_float((j or{}).get(c))or 1.;return round(float(lb[1])*cf[1]*qf*(i*sf/ar),2)
canon_bytes=lambda val,*,ensure_ascii=False,indent=None,newline=False,allow_nan=False:(json.dumps(val,ensure_ascii=ensure_ascii,sort_keys=True,separators=None if indent is not None else(",",":"),indent=indent,allow_nan=allow_nan)+("\n"if newline else"")).encode();sha256_hex=lambda a:hashlib.sha256(a if _C(a,(bytes,bytearray))else str(a).encode()).hexdigest();_d=frozenset(("CON","PRN","AUX","NUL",*(f"COM{i}"for i in range(1,10)),*(f"LPT{i}"for i in range(1,10))));bar_cache_name=lambda a:f"_{a}.json"if str(a).upper().split(".",1)[0]in _d else f"{a}.json";bar_cache_sym=lambda name:(a[1:]if a.startswith("_")and a[1:].upper().split(".",1)[0]in _d else a)if(a:=name[:-5]if name.endswith(".json")else"")else""
def assert_no_reparse(path,*,check_file=True,err=Z_[138]):
 a=getattr(stat,Z_[50],0)
 for c in reversed((path.absolute(),*path.absolute().parents)):
  with suppress(FileNotFoundError):b=c.lstat();req(not(stat.S_ISLNK(b.st_mode)or getattr(b,Z_[91],0)&a),err)
 req(not(check_file and path.exists()and not path.is_file()),err)
def assert_inside(root,target,*,err=Z_[62]):r,t=Path(root).resolve(),Path(target).resolve();req(t==r or r in t.parents,err);return t
def _no_dup_pairs(b):
 a={}
 for k,v in b:req(k not in a,f"DUPLICATE_KEY:{k}");a[k]=v
 return a
def read_bounded_bytes(path,max_bytes,*,check_reparse=False,err=_a3):
 if check_reparse:assert_no_reparse(path,err=err)
 req(path.stat().st_size<=max_bytes and len(a:=path.read_bytes())<=max_bytes,err);return a
read_json=lambda path,*,max_bytes=None,strict_dup=False,check_reparse=False,err=_a3:json.loads((read_bounded_bytes(path,max_bytes,check_reparse=check_reparse,err=err)if max_bytes is not None else path.read_bytes()).decode(),object_pairs_hook=_no_dup_pairs if strict_dup else None);read_shared=lambda path:https_fetch_retry(lambda p:Path(p).read_bytes(),path,pauses=(.04,)*5,retry_exc=PermissionError);safe_read_json=lambda path,default=None,*,encoding=_A:try_call(lambda:loads_quiet(read_shared(path).decode(encoding)),default,(OSError,ValueError,UnicodeError))
def stat_memo(path,cache,cap,load,default=None):
 try:st=path.stat();b=str(path),st.st_mtime_ns,st.st_size
 except OSError:return default
 if(c:=cache.get(b))is not None:return c
 a=load(path)
 if len(cache)>=cap:cache.clear()
 cache[b]=a;return a
def atomic_write_bytes(path,c,*,fsync_dir=True):
 path.parent.mkdir(parents=True,exist_ok=True);a:str|None=None
 try:
  with tempfile.NamedTemporaryFile(mode="wb",dir=str(path.parent),prefix=f".{path.name}.{os.getpid()}.{threading.get_ident()}.",suffix=".tmp",delete=False)as fh:a=fh.name;fh.write(c);fh.flush();os.fsync(fh.fileno())
  https_fetch_retry(lambda p:os.replace(a,p),path,pauses=(.04,)*5,retry_exc=PermissionError);a=None
  if fsync_dir and hasattr(os,Z_[173]):
   with suppress(OSError):
    b=os.open(str(path.parent),os.O_RDONLY)
    try:os.fsync(b)
    finally:os.close(b)
 finally:
  if a is not None:
   with suppress(OSError):Path(a).unlink()
nul_file=lambda path:bool(b:=try_call(path.read_bytes,b"",OSError))and not b.strip(b"\0");corrupt_json=lambda p:(b:=try_call(p.read_bytes))is not None and not _C(try_call(lambda:json.loads(b)),dict);atomic_write_json=lambda path,val,*,ensure_ascii=False,indent=None,newline=False,allow_nan=False,fsync_dir=True:atomic_write_bytes(path,canon_bytes(val,ensure_ascii=ensure_ascii,indent=indent,newline=newline,allow_nan=allow_nan),fsync_dir=fsync_dir);atomic_write_gzip_json=lambda path,val,*,compresslevel=6,mtime=0,ensure_ascii=False,allow_nan=False,fsync_dir=False:atomic_write_bytes(path,gzip.compress(json.dumps(val,separators=(",",":"),ensure_ascii=ensure_ascii,allow_nan=allow_nan).encode(),compresslevel,mtime=mtime),fsync_dir=fsync_dir);safe_read_gzip_json=lambda path,default=None:try_call(lambda:loads_quiet(gzip.decompress(read_shared(path)).decode()),default,(OSError,ValueError,EOFError,UnicodeError,zlib.error))
class gc_paused:
 def __enter__(a):a.on=gc.isenabled();gc.disable();return a
 def __exit__(a,*_):
  if a.on:gc.enable()
  return False
loads_quiet=lambda a:within(gc_paused(),lambda _:json.loads(a))
def safe_parse_xml(b,*,err=Z_[100],exc_cls=ValueError):a=b.decode(_A,Z_[184])if _C(b,(bytes,bytearray))else str(b);req(not _DTD_RE.search(re.sub(Z_[29],"",a,flags=re.S)),err,exc_cls);return ET.fromstring(a)
def check_https_url(d,*,allowed_hosts=None,allow_query=True,err=_a9,exc_cls=ValueError):a=urlsplit(str(d or"").strip());c=(a.hostname or"").lower();b={h.lower()for h in allowed_hosts}if allowed_hosts is not None else None;req(not(a.scheme!="https"or not c or a.username is not None or a.password is not None or a.port is not None or b is not None and c not in b or not allow_query and a.query),err,exc_cls);return a
class NoRedirectHandler(urllib.request.HTTPRedirectHandler):
 def redirect_request(self,*a,**k):return None
def read_bounded_stream(b,max_bytes,*,err=_aT,exc_cls=ValueError):a=try_do(lambda:b.read(max_bytes+1),lambda:b.read(),TypeError);req(len(a)<=max_bytes,err,exc_cls);return a
def make_https_getter(*,allowed_hosts=None,headers=None,timeout=30.,max_bytes=12000000,allow_redirects=False,allow_query=True,no_proxy=True,use_certifi=False,err=_a9,exc_cls=RuntimeError):
 hosts,b={h.lower()for h in allowed_hosts}if allowed_hosts is not None else None,None
 class _Guard(urllib.request.HTTPRedirectHandler):
  def redirect_request(self,r,fp,code,msg,hdrs,newurl):req(allow_redirects,f"{err}:REDIRECT_{code}",exc_cls);check_https_url(newurl,allowed_hosts=hosts,allow_query=allow_query,err=err,exc_cls=exc_cls);return super().redirect_request(r,fp,code,msg,hdrs,newurl)
 if use_certifi:
  with suppress(ImportError):import certifi;b=certifi.where()
 c=urllib.request.build_opener(urllib.request.HTTPSHandler(context=ssl.create_default_context(cafile=b)if b else _SSL_CTX),_Guard(),*[urllib.request.ProxyHandler({})]if no_proxy else[]);a=dict(headers or{})
 def _fetch(b,*,extra_headers=None,data=None):
  check_https_url(b,allowed_hosts=hosts,allow_query=allow_query,err=err,exc_cls=exc_cls)
  with c.open(urllib.request.Request(b,data=data,headers={**a,**(extra_headers or{})}),timeout=timeout)as d:return read_bounded_stream(d,max_bytes,err=_aT,exc_cls=exc_cls)
 return _fetch
def https_fetch_retry(b,c,*,pauses=(1.,2.,4.),retry_codes=(429,500,502,503,504),retry_exc=(OSError,TimeoutError,urllib.error.URLError),sleep_fn=time.sleep):
 for a in range(len(pauses)+1):
  try:return b(c)
  except urllib.error.HTTPError as err:
   if err.code not in retry_codes or a>=len(pauses):raise
  except retry_exc:
   if a>=len(pauses):raise
  sleep_fn(pauses[a])
class _i:
 def __init__(self,data):self._data=data
 def __enter__(a):return a
 def __exit__(a,*b):return False
 def read(b,size=-1):a,b._data=b._data,b"";return a
_TL=threading.local()
def open_nasdaq(d,timeout=None,max_bytes=None,*,retry_429=False):
 e=NASDAQ_MAX_BYTES if max_bytes is None else max_bytes;s=getattr(_TL,"nq",None)
 if s is None:from curl_cffi import requests as curl_requests;s=_TL.nq=curl_requests.Session(impersonate="chrome")
 for w in((.5,0.)if retry_429 else(0.,)):
  a=s.get(d.full_url,timeout=timeout,allow_redirects=False,stream=True,headers=dict(d.header_items()))
  try:
   if a.status_code==429 and w:time.sleep(w);continue
   if a.status_code>=300:raise urllib.error.HTTPError(d.full_url,a.status_code,Z_[151],None,None)
   b=bytearray()
   for c in a.iter_content(chunk_size=65536):b+=c;req(len(b)<=e,Z_[59])
   return _i(bytes(b))
  finally:a.close()
_h=lambda h:bool(h)and h!=Z_[105]and not h.endswith(Z_[149])and(ip.is_global if(ip:=try_call(lambda:ipaddress.ip_address(h),None,ValueError))is not None else":"not in h and not re.fullmatch(Z_[20],h))
class SafeRedirectHandler(urllib.request.HTTPRedirectHandler):
 def redirect_request(d,r,fp,code,f,e,c):
  p=urlsplit(c);a=(p.hostname or"").lower().rstrip(".");req(p.scheme=="https"and _h(a),f"REDIRECT_REFUSED_{code}");b=urllib.request.HTTPRedirectHandler.redirect_request(d,r,fp,code,f,e,c)
  if b is not None and a!=(urlsplit(r.full_url).hostname or"").lower().rstrip("."):
   for h in"Origin",Z_[187],Z_[123],"Cookie":b.remove_header(h)
  return b
_SSL_CTX=ssl.create_default_context();try_call(lambda:_SSL_CTX.load_verify_locations(__import__("certifi").where()));_SSL_CTX.set_alpn_protocols([Z_[168]]);_SAFE_OPENER=urllib.request.build_opener(SafeRedirectHandler,urllib.request.HTTPSHandler(context=_SSL_CTX));opener_for=lambda a:open_nasdaq if urllib.parse.urlsplit(a).hostname==Z_[116]else _SAFE_OPENER.open;LSE_API=Z_[15]
def lse_post(g,e,*,timeout=120.):
 a=[]
 for n in range(0,5000,500):
  f={k:{Z_[150]:"set","values":[v]}for k,v in((Z_[178],"Equity"),(Z_[153],g.split(Z_[167],1)[1]))};b=json.dumps({"type":Z_[94],"group":False,Z_[132]:"LSE",Z_[179]:n,"endRow":n+500,Z_[163]:[{"colId":"tidm","sort":"asc"}],Z_[146]:f}).encode();c=within(_SAFE_OPENER.open(urllib.request.Request(LSE_API,data=b,method="POST",headers={_bc:e,_a8:_ag,_aL:_ag}),timeout=timeout),lambda r:json.loads(r.read()))["Data"];a+=(d:=[r for r in c if r.get("type")==Z_[94]])
  if len(d)<500:break
 return json.dumps(a).encode()
class PaceLimiter:
 def __init__(self,*,max_rps=None,min_interval=None,clock_fn=time.monotonic,sleep_fn=time.sleep):self.min_interval=float(min_interval if min_interval is not None else 1./max(.1,4. if max_rps is None else float(max_rps)));self._clock,self._sleep,self._lock,self._next=clock_fn,sleep_fn,threading.Lock(),0.
 def wait(c):
  with c._lock:
   b=c._clock();a=max(0.,c._next-b)
   if a>0:c._sleep(a);b=c._clock()
   c._next=max(c._next,b)+c.min_interval;return a
 acquire=wait
def iter_sec_tickers(doc):
 if _C(doc,dict)and _C(doc.get(Z_[156]),list)and _C(doc.get(_aq),list):e={d:i for i,d in enumerate(doc[Z_[156]])if _C(d,str)};b=lambda a,k:a[e[k]]if k in e and e[k]<len(a)else"";return[(int(c),s,str(b(a,"name")or b(a,"title")or"").strip(),str(b(a,Z_[125])or"").strip())for a in doc[_aq]if _C(a,(list,tuple))and(s:=str(b(a,_aN)or"").strip().upper())and str((c:=b(a,"cik"))or"").isdigit()]
 if _C(doc,dict):return[(int(c),s,str(a.get("title")or a.get("name")or"").strip(),str(a.get(Z_[125])or"").strip())for a in doc.values()if _C(a,dict)and(s:=str(a.get(_aN)or"").strip().upper())and str((c:=a.get(Z_[196],a.get("cik")))or"").isdigit()]
 return[]
fact_revision_key=lambda a:(str(a.get(_x)or""),json.dumps(a,sort_keys=True,separators=(",",":"),ensure_ascii=True));fact_operand=lambda a,unit:{k:a[k]for k in(_u,_l,_x,_v)}|{_O:unit};valid_filed_fact=lambda c:_C(c,dict)and _C(b:=c.get(_l),str)and _C(a:=c.get(_x),str)and a>=b and parse_iso_day(b)is not None and parse_iso_day(a)is not None and finite_float(c.get(_v))is not None
def _b(rows):
 n=len(rows)
 if n<=1:return rows
 rows.sort(key=lambda r:str(r.get(_x)or""));i=0
 while i<n-1:
  if(rows[i+1].get(_x)or"")==(a:=rows[i].get(_x)or""):
   j=i+2
   while j<n and(rows[j].get(_x)or"")==a:j+=1
   rows[i:j],i=sorted(rows[i:j],key=fact_revision_key),j
  else:i+=1
 return rows
def _drop_mistagged_years(rows):
 if not 350<=_day_ord(rows[0]["end"])-_day_ord(rows[0]["start"])<=385:return rows
 b=[r for r in rows if str(r.get("form")).startswith(("10-K","20-F","40-F"))]
 if not b:return rows
 a=max(b,key=lambda r:r["filed"])["val"];return[r for r in rows if not str(r.get("form")).startswith("10-Q")or not a or.6<=r["val"]/a<=1.67]
def latest_facts(rows,*,duration,conflicted_ends=None,sort_output=True):
 i,h,k,ff,f={},_DAY_CACHE,_cache_day,finite_float,_MISSING
 for j in rows:
  if not _C(j,dict)or not(_C(e:=j.get(_l),str)and _C(d:=j.get(_x),str)and d>=e):continue
  if(k(e)if(de:=h.get(e,f))is f else de)is None or(k(d)if(df:=h.get(d,f))is f else df)is None or ff(j.get(_v))is None:continue
  if duration:
   if not _C(c:=j.get(_u),str)or(k(c)if(ds:=h.get(c,f))is f else ds)is None:continue
   m=c,e
  else:m=e,
  i.setdefault(m,[]).append(j)
 b=[]
 for g in i.values():
  if len(g)>1 and duration:g=_drop_mistagged_years(g)
  if len(g)==1:b.append(g[0])
  else:
   l=max(r[_x]for r in g);a=[r for r in g if r[_x]==l];v0=a[0][_v]
   if any(r[_v]!=v0 for r in a[1:]):
    if conflicted_ends is not None:conflicted_ends.add(a[0][_l])
   else:b.append(a[0]if len(a)==1 else max(a,key=fact_revision_key))
 return _b(b)if sort_output else b
def near_period(series,end,days,d=20):
 if not series:return None
 a=_day_ord(end)-days;b=min(((c,k)for k in series if(c:=abs(_day_ord(k)-a))<=d),default=None,key=lambda x:x[0]);return series[b[1]]if b else None
def scan_unit_quarter_buckets(rows,unit):
 d,j,g,i,a,f={},{},{},[],set(),_day_ord
 for e in latest_facts(rows,duration=True,conflicted_ends=a,sort_output=False):
  c,b=e[_l],e[_u];h=f(c)-f(b)
  if 80<=h<=105:
   k=d.get(c)
   if k is None or e[_x]>k[_x]or e[_x]==k[_x]and fact_revision_key(e)>fact_revision_key(k):d[c]={**e,_O:unit}
  elif 170<=h<=195:j[b,c]=e
  elif 260<=h<=285:g[b,c]=e
  elif 350<=h<=385:i.append(e)
 return d,j,g,i,a
def unit_slip(a,year):return any(.25<=a*k/year<=1. for k in(1e3,1e6))if a>0 and year>0 else False
derive_q4_candidates=lambda series,annual,e,conflicted_ends,unit:{a[_l]:d for o in(_day_ord,)for a in _b(list(annual))if(b:=[r for r in e.values()if r[_l]not in conflicted_ends and abs(o(r[_u])-o(a[_u]))<=5 and 81<=o(a[_l])-o(r[_l])<=105 and not unit_slip(r[_v],a[_v])])and a[_l]not in conflicted_ends and(a[_l]not in series or series[a[_l]].get(_N)==_a2)and valid_filed_fact(d:={**a,_v:a[_v]-(c:=b[0]if len(b)==1 else max(b,key=lambda r:(r[_u]==a[_u],fact_revision_key(r))))[_v],_O:unit,_N:_a2,_u:date.fromordinal(o(c[_l])+1).isoformat(),_x:max(a[_x],c[_x]),_K18:[fact_operand(a,unit),fact_operand(c,unit)]})};derive_q1_candidates=lambda series,e,conflicted_ends,unit:{b:d for o in(_day_ord,)for a in _b(list(e.values()))if a[_l]not in conflicted_ends and(q2:=series.get(a[_l]))and not q2.get(_N)and 80<=o(q2[_l])-o(q2[_u])<=105 and 80<=(c:=o(q2[_u])-1)-o(a[_u])<=105 and(b:=date.fromordinal(c).isoformat())not in conflicted_ends and(b not in series or series[b].get(_N)==_bb)and valid_filed_fact(d:={**a,_u:a[_u],_l:b,_x:max(a[_x],q2[_x]),_v:a[_v]-q2[_v],_O:unit,_N:_bb,_K18:[fact_operand(a,unit),fact_operand(q2,unit)]})};derive_q2_q3_candidates=lambda series,i,j,conflicted_ends,unit:{a[_l]:g for o in(_day_ord,)for f,a,c in((k,y,sh)for k,h,sh in((Z_[147],i,list(series.values())),(Z_[148],j,list(i.values())))for y in _b(list(h.values())))if(e:=a[_l])not in conflicted_ends and(e not in series or series[e].get(_N))and(d:=[r for r in c if not r.get(_N)and r[_l]not in conflicted_ends and abs(o(r[_u])-o(a[_u]))<=5 and 81<=o(e)-o(r[_l])<=105])and valid_filed_fact(g:={**a,_u:date.fromordinal(o((b:=max(d,key=lambda r:(r[_u]==a[_u],fact_revision_key(r))))[_l])+1).isoformat(),_v:a[_v]-b[_v],_O:unit,_N:f,_x:max(a[_x],b[_x]),_K18:[fact_operand(a,unit),fact_operand(b,unit)]})};ttm_sum=lambda series,f=None,d=None:sum(float(series[k][_v])for k in c)if len(c:=sorted(e for e in series if f is None or e<=f)[-4:])==4 and(d is None or f is None or _day_ord(f)-_day_ord(c[-1])<=d)and all(65<=_day_ord(b)-_day_ord(a)<=125 for a,b in zip(c,c[1:]))else None
def ttm_daily(series,end,c):
 d,f=ttm_sum(series,end),ttm_sum(series,c)
 if d is None or f is None:return d,f
 sp=lambda e:[_day_ord(series[k][_l])-_day_ord(series[k][_u])+1 if parse_iso_day(series[k].get(_u))else 0 for k in sorted(x for x in series if x<=e)[-4:]];a,b=sp(end),sp(c);return(d,f*sum(a)/sum(b))if all(80<=x<=105 for x in a+b)and 350<=sum(a)<=380 and 350<=sum(b)<=380 else(d,f)
yoy_ratio=lambda b,a:finite_float(c/p-1.)if(c:=finite_float(b))is not None and(p:=finite_float(a))is not None and p>0 else None;gross_margin_from=lambda rev,a,b=None:finite_float(gp/r)if(r:=finite_float(rev))is not None and r>0 and(gp:=g if(g:=finite_float(a))is not None else r-c if(c:=finite_float(b))is not None else None)is not None else None;_CXT=(safe_read_json(Path(__file__).resolve().parents[1]/Z_[9])or{}).get(Z_[115])or{};_cxl=lambda k:[(a,b)for a,b in(_CXT.get("lists")or{}).get(k,())]
if 1:REVENUE_TAGS,GROSS_TAGS,COST_TAGS,RPO_TAGS,SHARES_TAGS,NI_TAGS,OI_TAGS,CFO_TAGS,CAPEX_TAGS,CASH_TAGS,AR_TAGS,INV_TAGS,IE_TAGS,STD_TAGS,LTD_TAGS,LTD_TOTAL_TAGS,STI_TAGS,RCF_TAGS,GW_TAGS,TA_TAGS,SBC_TAGS,AMORT_TAGS,DA_TAGS,DR_TAGS,EQ_TAGS,INTANG_TAGS,NI_DISC_TAGS,NI_CONT_TAGS,CFO_DISC_TAGS,FV_GAIN_TAGS,SPLIT_TAGS,FL_TAGS,II_TAGS=map(_cxl,Z_[1].split())
DILUTED_SHARES_TAG,ACQUIREE_TAG=tuple((_CXT.get(Z_[164])or{}).get(Z_[86],())),tuple((_CXT.get(Z_[164])or{}).get(Z_[130],()));ACQ_SPEND_TAGS=tuple((a,b)for a,b in(_CXT.get(Z_[158])or()));DR_SPLIT=[[(a,b)for a,b in c]for c in(_CXT.get(Z_[174])or())];_ug=lambda*ts:[(Z_[185],t)for t in ts];ltd_resolve=lambda a,b,c:a if a is not None else None if b is None else max(0.,b-(c or 0.));QUALITY_TAGS=tuple(REVENUE_TAGS+GROSS_TAGS+NI_TAGS+[ACQUIREE_TAG,*ACQ_SPEND_TAGS]+OI_TAGS+CFO_TAGS+CAPEX_TAGS+CASH_TAGS+AR_TAGS+INV_TAGS+IE_TAGS+STD_TAGS+LTD_TAGS+LTD_TOTAL_TAGS+STI_TAGS+RCF_TAGS+GW_TAGS+TA_TAGS+SBC_TAGS+DA_TAGS+DR_TAGS+EQ_TAGS+INTANG_TAGS+sum(DR_SPLIT,[])+NI_DISC_TAGS+NI_CONT_TAGS+CFO_DISC_TAGS+FV_GAIN_TAGS+RPO_TAGS+FL_TAGS+II_TAGS);PIT_CONCEPTS=frozenset([(a,b)for a,b in(_CXT.get(Z_[166])or())]+list(QUALITY_TAGS)+SPLIT_TAGS);GROWTH_FLOOR,GROWTH_CAP,YOY_FAULT,MAX_ANCHOR_DAYS,QUARTERS,QUARTER_GAP_DAYS,Q4_NEIGHBOUR_BOUNDS=-.5,1.,3.,200,4,(76,106),(.5,2.);CURRENCY,SHA256_RE,BASIS_KEYS,FACT_KEYS,_num=re.compile(Z_[139]),re.compile(Z_[102]),frozenset((_aD,"yoy",_aG,_at,_K18,_aw)),frozenset((_u,_l,_x,_v,_O)),finite_float;_day=lambda value:d if(d:=parse_iso_day(value))is not None and 1990<=d.year<=2100 else None
def quarters_of(series,i):
 g=lambda v:v if _C(v,str)else getattr(v,Z_[159],lambda:None)();d={t[:10]:h for k,v in series.items()if _C(t:=g(k),str)and _day(t[:10])is not None and(h:=_num(v))is not None};c=t[:10]if _C(t:=g(i),str)else None
 if _day(c)is None or c not in d:return None
 f=sorted(e for e in d if e<=c)[-QUARTERS:]
 if len(f)!=QUARTERS or f[-1]!=c or any(not QUARTER_GAP_DAYS[0]<=(_day(b)-_day(a)).days<=QUARTER_GAP_DAYS[1]for a,b in zip(f,f[1:])):return None
 return[{_l:e,_K14:d[e]}for e in f]
_middle=lambda values:(lambda s,n:s[(n-1)//2]if n%2 else(s[n//2-1]+s[n//2])/2)(sorted(values),len(values))
def _e(g,h,*,exact_keys):
 if not _C(g,list)or len(g)!=QUARTERS or any(not _C(a,Mapping)or exact_keys and set(a.keys())!={_l,_K14}or _day(a.get(_l))is None or(f:=_num(a.get(_K14)))is None or f<=0 for a in g):return None
 c=[{_l:e[_l],_K14:_num(e[_K14])}for e in g];d=[_day(q[_l])for q in c];return c if d[-1]==h and all(QUARTER_GAP_DAYS[0]<=(b-a).days<=QUARTER_GAP_DAYS[1]for a,b in zip(d,d[1:]))else None
def validate_basis(basis,report_day=None):
 if not _C(basis,Mapping)or set(basis.keys())!=BASIS_KEYS or(w:=_day(l:=basis.get(_aD)))is None or not _C(o:=basis.get(_aw),str)or not SHA256_RE.fullmatch(o):return None
 g,e=basis.get("yoy"),basis.get(_aG);z,i=None if g is None else _num(g),None if e is None else _num(e)
 if g is not None and z is None or e is not None and i is None or(c:=_e(basis.get(_at),w,exact_keys=True))is None or not _C(m:=basis.get(_K18),list)or len(m)!=QUARTERS:return None
 b,j=None,[]
 for v,(q,h)in enumerate(zip(c,m)):
  if not _C(h,list)or not 1<=len(h)<=4:return None
  a=[]
  for f in h:
   if not _C(f,Mapping)or set(f.keys())!=FACT_KEYS:return None
   fs,fe,ff,fv,fu=_day(f.get(_u)),_day(f.get(_l)),_day(f.get(_x)),_num(f.get(_v)),f.get(_O)
   if None in(fs,fe,ff,fv)or fs>fe or ff<fe or report_day is not None and ff>report_day or not _C(fu,str)or not CURRENCY.fullmatch(fu)or b is not None and fu!=b:return None
   b=fu;a.append({_u:f[_u],_l:f[_l],_x:f[_x],_v:fv,_O:fu})
  if len(a)==1:
   if a[0][_l]!=q[_l]or not 80<=(_day(a[0][_l])-_day(a[0][_u])).days<=105 or not math.isclose(a[0][_v],q[_K14],rel_tol=1e-9,abs_tol=1e-6):return None
  elif len(a)>2:
   if(ab:=derive_ytd_gap_candidates({op[_l]:op for op in a[1:]},{},{},[a[0]],(),b).get(q[_l]))is None or not math.isclose(ab[_v],q[_K14],rel_tol=1e-9,abs_tol=1e-6):return None
  else:
   k,n=a;s0,s1=(_day(k[_l])-_day(k[_u])).days,(_day(n[_l])-_day(n[_u])).days;y=k[_u]==n[_u]and k[_l]==q[_l]and 81<=(_day(k[_l])-_day(n[_l])).days<=105;x=y and 350<=s0<=385 and 260<=s1<=285;r=y and(170<=s0<=195 and 80<=s1<=105 or 260<=s0<=285 and 170<=s1<=195);p=(_day(n[_u])-timedelta(days=1)).isoformat()if n[_u]>k[_u]else None;u=p==q[_l]and k[_l]==n[_l]and 170<=s0<=195 and 80<=s1<=105 and 80<=(_day(p)-_day(k[_u])).days<=105;d=k[_v]-n[_v]
   if not(x or u or r)or not math.isfinite(d)or d<=0 or not math.isclose(d,q[_K14],rel_tol=1e-9,abs_tol=1e-6):return None
   if(v>0 or u or r)and(aa:=([c[v-1][_K14]]if v>0 else[])+([c[v+1][_K14]]if v+1<QUARTERS else[]))and all(not Q4_NEIGHBOUR_BOUNDS[0]*nb<=d<=Q4_NEIGHBOUR_BOUNDS[1]*nb for nb in aa):return None
  j.append(a)
 return{_aD:l,"yoy":z,_aG:i,_at:c,_K18:j,_aw:o}if b else None
build=lambda fund,report_day,basis=None:validate_basis(basis if basis is not None else(fund or{}).get(Z_[82]),report_day);LEAD_GRAPH_REL,LINK_HALF_DAYS,LINK_OFF_DAYS=Path(Z_[104])/Z_[44],400,550
def link_life(b,day):
 a,c=parse_iso_day(b.get(Z_[188])or b.get(Z_[124])),parse_iso_day(day)
 if b.get("status")==Z_[140]or a is None or c is None:return 0.
 d=(c-a).days;return 1. if d<=LINK_HALF_DAYS else.5 if d<=LINK_OFF_DAYS else 0.
POOL_REL,LAYERS_REL=Path(_aq)/"cache"/Z_[95],Path(Z_[104])/Z_[63];_rj=lambda path,default=None:try_do(lambda:json.loads(Path(path).read_text(_A)),lambda:default,(OSError,ValueError));load=lambda root:a if _C(a:=_rj(Path(root)/POOL_REL),dict)and _C(a.get(_aa),list)and a[_aa]else None;_j=lambda root,a=None:_rj(a or Path(root)/LAYERS_REL,{_ad:[]});symbols=lambda root,d=None:list(dict.fromkeys(str(c[_B]).strip().upper()for b in _j(root,d).get(_ad,[])for c in b.get(_T,[])))if(a:=load(root))is None else[str(m[_B]).upper()for m in sorted(a[_aa],key=lambda m:m.get("rank")or 9999)];layers_doc=lambda root,a=None:apply_pool(root,_j(root,a))
def apply_pool(root,p):
 if(j:=load(root))is None:return p
 h={str(c[_B]).upper():(g,c)for g in p.get(_ad,[])for c in g.get(_T,[])};e,a={},sorted(j[_aa],key=lambda m:m.get("rank")or 9999);d={str(m[_B]).upper()for m in a}
 for n in j.get(_aV)or():
  f=str(n.get(_B)or"").upper()
  if f and f not in d and len(a)<60:a.append(n);d.add(f)
 for b in a:
  l=str(b[_B]).upper()
  if l in h:g,o=h[l];i=g["id"];e.setdefault(i,{**{k:v for k,v in g.items()if k!=_T},_aJ:b.get(Z_[90])or g.get(_aJ)or _bg,_be:1,_T:[]})[_T].append(o)
  else:i=f"sic-{b['sic']}"if b.get("sic")else str(b.get(Z_[90])or Z_[165]);e.setdefault(i,{"id":i,_aJ:b.get(Z_[90])or _bg,"chain":"pool",_be:1,Z_[92]:"",Z_[76]:"",Z_[134]:[],_T:[]})[_T].append({_B:l,_ap:Z_[84],Z_[189]:Z_[75],Z_[152]:None,Z_[143]:None})
 return{**{k:v for k,v in p.items()if k!=_ad},_ad:list(e.values())}
def evicted(root,today):
 a=load(root);d,c=int((a or{}).get(Z_[93])or 14),{}
 for b in(a or{}).get(Z_[103],[]):
  with suppress(KeyError,ValueError,TypeError):
   if today-date.fromisoformat(b[Z_[154]])<=timedelta(days=d):c[str(b[_B]).upper()]=b
 return c
global_symbols=lambda root:[s for s in symbols(root)if"."in s]if(pool:=load(root))is None else list(dict.fromkeys(s for s in[str(m[_B]).upper()for m in sorted(pool[_aa],key=lambda m:m.get("rank")or 9999)]+[str(r.get(_B)).upper()for r in pool.get(_aZ)or()if _C(r,dict)]+[str(s).upper()for s in pool.get(_a4,[])]+[str(s).upper()for s in pool.get(_aE,[])]if"."in s))
@functools.cache
def _markets():
 b,a={m["suffix"]:m for m in read_json(Path(__file__).resolve().parents[1]/Z_[104]/Z_[111])[Z_[190]]},{}
 for m in b.values():
  for v in m[_aK]:
   if a.setdefault(v,m[_aW])!=m[_aW]:raise ValueError(f"MARKETS_DUPLICATE_VENUE:{v}")
 return b
_f=lambda m:{**m,_aK:list(m[_aK])}
def markets_registry():return{k:_f(m)for k,m in _markets().items()}
_g=frozenset(Z_[183])
def market_record(symbol):b,up=_markets(),str(symbol).strip().upper();a=""if"."not in up else".SS"if(s:="."+up.rsplit(".",1)[1])==".SH"else s;m=b.get(a)or(b[""]if len(a)==2 and a[1]in _g else None);return None if m is None else _f(m)
def derive_ytd_gap_candidates(series,u,t,annual,s,unit):
 m,o={},_day_ord;qs=[(o(q[_u]),o(q[_l]),q)for q in sorted((q for q in series.values()if not q.get(_N)),key=lambda q:q[_u])]
 for g in sorted([*u.values(),*t.values(),*annual],key=lambda r:(r[_x],r[_l])):
  lo,hi=o(g[_u]),o(g[_l]);c=[q for a,b,q in qs if a>=lo-5 and b<=hi+5];h=list(zip([lo]+[o(q[_l])+1 for q in c],[o(q[_u])for q in c]+[hi+1]));f=[(a,b-1)for a,b in h if b-a>5]
  if g[_l]in s or any(q[_l]in s for q in c)or any(b-a<-5 for a,b in h)or len(c)!=round((hi-lo)/91.3)-1 or len(f)!=1 or not 80<=f[0][1]-f[0][0]<=119:continue
  i,e=(date.fromordinal(d).isoformat()for d in f[0]);j=g[_v]-sum(q[_v]for q in c);p=[r[_v]for k,r in series.items()if 65<=abs(o(k)-f[0][1])<=125 and r[_v]>0]
  if j<=0 or e in s or e in series or any(not.5*nb<=j<=2*nb for nb in p):continue
  n=[g,*c];l={**g,_u:i,_l:e,_v:j,_O:unit,_N:Z_[87],_x:max(op[_x]for op in n),_K18:[fact_operand(op,unit)for op in n]}
  if valid_filed_fact(l):m[e]=l
 return m
def ltm_from_ytd(pit,tag_name,series,*,signed=False):
 if not series or not tag_name or":"not in tag_name:return None
 c,o=max(series),_day_ord;n,p=tag_name.split(":",1);j=series[c].get(_O);l=pit.get("facts",{}).get(n,{}).get(p,{}).get("units",{}).get(j)
 if not l:return None
 q1,m,f,h,b=scan_unit_quarter_buckets(l,j);ai=[r for r in sorted((r for r in[*q1.values(),*m.values(),*f.values()]if r[_l]not in b),key=lambda r:(r[_x],r[_l]),reverse=True)if valid_filed_fact(r)];di=[r for r in ai if r[_l]==c];g=series[c].get(_v)or 0
 for fy in reversed(_b(h)):
  if not valid_filed_fact(fy)or fy[_l]in b:continue
  if fy[_l]==c:return fy[_v]if signed or fy[_v]>0 else None
  for d in di:
   for a in ai:
    if abs(o(d[_u])-o(fy[_l])-1)<=5 and abs(o(a[_u])-o(fy[_u]))<=5 and abs(o(a[_l])-o(a[_u])-o(d[_l])+o(d[_u]))<=10:
     v=fy[_v]+d[_v]-a[_v]
     if signed:return v
     k,e=fy[_v]-a[_v],round((o(d[_l])-o(d[_u]))/91.3);ok=d[_v]>0 and a[_v]>0 and d[_v]>=max(g,0)and k>0 and 1<=e<=3 and.25<=k/(4-e)/(d[_v]/e)<=4.;return v if ok and v>0 else None
 return None
utc_stamp=lambda:datetime.now(timezone.utc).strftime(_ar)
def pool_stale(doc,now,h=8):
 d=doc if _C(doc,dict)else{};p=parse_utc_iso(str(d.get(_aC)or''));a=parse_iso_day(d.get('asof'))
 if p is None or not timedelta(0)<=now-p<=timedelta(hours=h):return str(d.get(_aC)or d.get('asof')or f'{now:%Y-%m-%d}')[:16]
 return f'{a}T21:00'if a and(now.date()-a).days>6 else None
def card_universe_symbols(root,*,bnk_limit=None,include_options=True,include_evicted=True,include_layers=True):
 r,o=Path(root),[];rj=lambda rel:d if _C(d:=safe_read_json(r/rel),dict)else{};a=rj(POOL_REL)
 for rel in Z_[16],Z_[21],Z_[35]:
  d=rj(rel);d=d[Z_[141]]if _C(d.get(Z_[141]),dict)else d
  for k in("ranks",Z_[170]):
   for it in d.get(k)or():
    if _C(it,Mapping)and(s:=str(it.get(_aN)or it.get(_B)or"").strip().upper()):o.append(s)
 for k in(Z_[74],_aa,_aZ):
  for it in a.get(k)or():
   if s:=str((it.get(_B)if _C(it,Mapping)else it)or"").strip().upper():o.append(s)
 for it in rj(Z_[38]).get("ranks")or():
  if _C(it,Mapping)and(s:=str(it.get(_aN)or it.get(_B)or"").strip().upper()):o.append(s)
 bw=list(a.get(Z_[36])or())
 for it in(bw[:bnk_limit]if bnk_limit is not None else bw):
  if s:=str((it.get(_B)if _C(it,Mapping)else it)or"").strip().upper():o.append(s)
 if include_evicted:
  for it in a.get(Z_[103])or():
   if s:=str((it.get(_B)if _C(it,Mapping)else it)or"").strip().upper():o.append(s)
 if include_layers and(r/LAYERS_REL).is_file():
  for g in layers_doc(r).get(_ad)or():
   for c in g.get(_T)or():
    if _C(c,Mapping)and(s:=str(c.get(_B)or"").strip().upper()):o.append(s)
 for b,e in(rj(Z_[49]).get(Z_[175])or{}).items():
  if _C(e,Mapping):
   if include_options is False and b:o.append(str(b).strip().upper())
   if e.get("adr"):o.append(str(e["adr"]).strip().upper())
   if include_options and b:o.append(str(b).strip().upper())
 for t in rj(Z_[9]).get("topics")or():
  for it in(_C(t,Mapping)and t.get(Z_[191]))or():
   if _C(it,list)and it and(s:=str(it[0]or"").strip().upper()):o.append(s)
 if include_options:
  tx={**(rj(Z_[25]).get(Z_[37])or{}),**(rj(Z_[30]).get(Z_[37])or{})}
  for f in tx:
   if c:=str(f or"").strip().upper():o.append(c if"."in c else c+".TW")
  op=rj(Z_[43])
  for it in[*(op.get("us")or()),*(op.get("sweden")or{})]:
   if s:=str(it or"").strip().upper():o.append(s)
 return list(dict.fromkeys(s for s in o if s))
def price_target_symbols(root,a=None):
 r,o=Path(root),list(symbols(root,a))
 for g in _j(r,a).get(_ad)or():
  for c in g.get(_T)or():
   if _C(c,Mapping)and(s:=str(c.get(_B)or"").strip().upper()):o.append(s)
 if _C(p:=_rj(r/POOL_REL),dict):
  for k in _aa,Z_[74],_aZ,Z_[36],_aV,Z_[103],_a4,_aE:
   for it in p.get(k)or():
    if s:=str((it.get(_B)if _C(it,Mapping)else it)or"").strip().upper():o.append(s)
 for s in card_universe_symbols(r,include_layers=False):o.append(s)
 return list(dict.fromkeys(o))
_S1_PORTS,_S1_LOCK,_S1_MEMO,_S1_SPAWNED,_S1_DEC_MEMO,_S1_DB,_S1_SPENT,_S1_BAD=(9931,9932,10615,8781,11434),threading.Lock(),{},{},{},[None,None],[0.],set();_LOOPBACK_OPENER=urllib.request.build_opener(urllib.request.ProxyHandler({}),NoRedirectHandler())
def _loopback_base(a):
 if not(s:=str(a or"").strip().rstrip("/")):return None
 p=urlsplit(s);h=(p.hostname or"").lower()
 if p.scheme!="http"or h not in(_ai,Z_[105],"::1")or p.username is not None or p.password is not None or p.query or p.fragment:return None
 pt=try_call(lambda:p.port);return(f"http://[::1]:{pt}"if h=="::1"else f"http://127.0.0.1:{pt}")if pt and 1024<=pt<=65535 and p.path in("","/v1")else None
def hardware_profile(target_path=None):
 ram,free=8.,0.
 if os.name=="nt":
  class _MS(ctypes.Structure):_fields_=[(Z_[176],ctypes.c_ulong),(Z_[131],ctypes.c_ulong),*((k,ctypes.c_ulonglong)for k in(Z_[135],Z_[136],Z_[98],Z_[99],Z_[113],Z_[114],Z_[66]))]
  ms=_MS();ms.dwLength=ctypes.sizeof(_MS)
  if try_call(lambda:ctypes.windll.kernel32.GlobalMemoryStatusEx(ctypes.byref(ms)),0):ram,free=(round(v/1024**3,2)for v in(ms.ullTotalPhys,ms.ullAvailPhys))
 elif Path(_a7).is_file()and(m:=re.search(Z_[69],try_call(lambda:Path(_a7).read_text("ascii","ignore"),""))):ram=round(int(m.group(1))/1024**2,2)
 dp=Path(target_path or Path.cwd()).resolve();du=try_call(lambda:shutil.disk_usage(dp if dp.exists()else dp.anchor or"."));return{"os":platform.system()or os.name,"arch":platform.machine()or Z_[186],_aF:int(os.cpu_count()or 1),_an:ram,Z_[78]:free,Z_[128]:round(du.free/1024**3,2)if du else 0.,Z_[96]:_aS if ram>=14. else _a0 if ram>=7. else _aU if ram>=5. else _R}
def _probe_s1_base(c,timeout=.75):
 if not(b:=_loopback_base(c)):return None
 pt=int(b.rsplit(":",1)[1]);d="::1"if"[::1]"in b else _ai
 try:
  with socket.create_connection((d,pt),timeout=.25):pass
 except OSError:return None
 e=try_call(lambda:within(_LOOPBACK_OPENER.open(urllib.request.Request(f"{b}/v1/models",headers={_aL:_ag}),timeout=timeout),lambda r:read_bounded_stream(r,262144)));f=try_call(lambda:json.loads(e.decode()),{})if e else{};a=[str(it["id"])for it in f.get(_aq)or()if _C(it,Mapping)and it.get("id")]
 if not a:
  hr=try_call(lambda:within(_LOOPBACK_OPENER.open(urllib.request.Request(f"{b}/health"),timeout=timeout),lambda r:read_bounded_stream(r,65536)if r.status==200 else None))
  if not hr:return None
  a=[str(try_call(lambda:json.loads(hr.decode()),{}).get(_S)or f"systemone-{pt}")]
 g=" ".join(a).lower();vl=any(t in g for t in(Z_[110],"vl","vision"))or b==_loopback_base(os.getenv("II_SYSTEM_ONE_VL_URL"));h=next((x for x in a if any(t in x.lower()for t in((Z_[110],"vl")if vl else(Z_[126],Z_[181],"jev")))),a[0]);return{_J:b,"port":pt,_S:h,"models":a,_ap:_z if vl else _G,Z_[33]:vl}
def _disk_s1_installs():
 la=os.getenv("LOCALAPPDATA","").strip();rs,o=[],[None]*5;G=_aO
 if la:rs.append(Path(la)/_aQ)
 rs.append(Path("D:/LLM"))
 for r in rs:
  if not try_call(r.is_dir,False):continue
  for i,cs in(1,(Z_[60],Z_[72],Z_[41],Z_[42])),(0,(f"nemotron/{G}.gguf",f"Models/{G}/{G}.gguf",f"Models/{G}.gguf",f"{G}.gguf")),(2,(Z_[46],Z_[34])),(3,(Z_[39],Z_[55],Z_[28],Z_[40])):
   for c in cs:
    if o[i]is None and try_call((r/c).is_file,False):o[i]=str(r/c)
  for c in Z_[121],Z_[77]:
   if o[4]is None and try_call((r/c/_S).is_dir,False):o[4]=str(r/c)
 return dict(zip((_az,_aA,_au,_av,_as),o))
def detect_system_one(root=None,*,force_refresh=False):
 ek=os.getenv("B33_NO_MODEL",""),os.getenv("B37_OFFLINE_NO_NETWORK",""),os.getenv("II_SYSTEM_ONE_URL",""),os.getenv("II_SYSTEM_ONE_VL_URL",""),os.getenv("II_SYSTEM_ONE_URLS",""),os.getenv("II_S1_CACHE_ONLY");tm=time.monotonic()
 with _S1_LOCK:
  if not force_refresh and(d:=_S1_MEMO.get(ek))is not None and tm-d[0]<15.:return dict(d[1])
 hw,a=hardware_profile(root),_disk_s1_installs()
 if"1"in(ek[0],ek[1],ek[5])or hw[_an]<5.:c={_am:False,_E:_R,_aM:Z_[71],_G:None,_z:None,Z_[67]:[],_ay:a,_aH:hw}
 else:
  cs=[]
  for u in ek[2],ek[3],*ek[4].split(","),*(f"http://127.0.0.1:{p}"for p in _S1_PORTS),*(v[_J]for v in _S1_SPAWNED.values()):
   if(b:=_loopback_base(u))and b not in cs and b not in _S1_BAD:cs.append(b)
  with ThreadPoolExecutor(max_workers=8)as ex:es=[x for x in ex.map(lambda b:try_call(lambda:_probe_s1_base(b)),cs)if x is not None]
  es=[e for i,e in enumerate(es)if e[_S]not in[x[_S]for x in es[:i]]];f=next((e for e in es if e[_J]==_loopback_base(ek[2])),None)or next((e for e in es if e[_ap]==_G),None);g=next((e for e in es if e[_J]==_loopback_base(ek[3])),None)or next((e for e in es if e[_ap]==_z),None);md=(Z_[83]if len(es)>2 else _aS if len(es)>1 else next((v for t,v in((Z_[126],_a0),(Z_[110],_aU))if t in es[0][_S].lower()),Z_[194]+es[0][_ap]))if es else _R;c={_am:bool(f or g),_E:md,_G:f,_z:g,Z_[67]:es,_ay:a,_aH:hw}
 with _S1_LOCK:_S1_MEMO[ek]=tm,c
 return dict(c)
def shutdown_spawned_system_one():
 with _S1_LOCK:b=list(_S1_SPAWNED.values());_S1_SPAWNED.clear();_S1_MEMO.clear();_S1_DEC_MEMO.clear();_s1_db_close()
 for a in b:
  if(pr:=a.get("proc"))is not None and pr.poll()is None:
   try:pr.terminate();pr.wait(timeout=5)
   except subprocess.TimeoutExpired:
    if hasattr(pr,"kill"):
     with suppress(OSError,subprocess.TimeoutExpired):pr.kill();pr.wait(timeout=2)
   except OSError:pass
  if c:=a.get(_aI):
   with suppress(OSError):Path(c).unlink(missing_ok=True)
atexit.register(shutdown_spawned_system_one)
def _free_loopback_port():
 with socket.socket(socket.AF_INET,socket.SOCK_STREAM)as s:s.bind((_ai,0));return int(s.getsockname()[1])
def ensure_system_one_live(role="any",*,root=None,allow_spawn=False,wait_seconds=90.):
 b=detect_system_one(root,force_refresh=allow_spawn)
 if not allow_spawn or b.get(_aM):return b
 a,hw,d=b[_ay],b[_aH],False;e=lambda p:bool(p and(la:=os.getenv("LOCALAPPDATA","").strip())and try_call(lambda:Path(p).resolve().is_relative_to((Path(la)/_aQ).resolve()),False))
 if role in("any",_G)and b[_G]is None and hw[_an]>=7. and e(a[_aA])and a[_az]and _G not in _S1_SPAWNED:
  pt=_free_loopback_port();pr=try_call(lambda:subprocess.Popen([a[_aA],"-m",a[_az],"--host",_ai,"--port",str(pt),"-ngl","0","-c","4096","-b","2048","-ub","2048","-t",str(max(1,min(4,hw[_aF]//2 or 1))),Z_[193],_aO],stdin=subprocess.DEVNULL,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL,env={**os.environ,_aR:""},creationflags=getattr(subprocess,Z_[56],0)))
  if pr is not None:
   with _S1_LOCK:_S1_SPAWNED[_G]={"proc":pr,_J:f"http://127.0.0.1:{pt}",_aI:None}
   d=True
 if role in("any",_z)and b[_z]is None and hw[_an]>=5. and e(a[_au])and e(a[_av])and e(a[_as])and _z not in _S1_SPAWNED:
  pt=_free_loopback_port();md=Path(a[_as]);fd,f=tempfile.mkstemp(prefix=Z_[109],suffix=".json");os.close(fd);Path(f).write_text(compact_json({"host":_ai,"port":pt,"dtype":Z_[177],Z_[160]:str(md/_S),Z_[144]:str(md/Z_[144]),Z_[145]:str(md/Z_[145])}),_A);pr=try_call(lambda:subprocess.Popen([a[_av],"-B",a[_au]],stdin=subprocess.DEVNULL,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL,env={**os.environ,_aR:"",Z_[118]:"1",Z_[112]:str(max(1,min(6,hw[_aF]//2 or 1))),Z_[70]:"1",Z_[119]:f}))
  if pr is not None:
   with _S1_LOCK:_S1_SPAWNED[_z]={"proc":pr,_J:f"http://127.0.0.1:{pt}",_aI:f}
   d=True
  else:
   with suppress(OSError):Path(f).unlink(missing_ok=True)
 if d:
  dl=time.monotonic()+wait_seconds
  while time.monotonic()<dl:
   with _S1_LOCK:c=list(_S1_SPAWNED.values())
   if c and all((p:=v.get("proc"))is not None and p.poll()is not None for v in c):break
   b=detect_system_one(root,force_refresh=True)
   if role==_G and b[_G]or role==_z and b[_z]or role=="any"and(b[_G]or b[_z])and all(_probe_s1_base(v[_J])is not None for v in c):break
   time.sleep(.5)
 return detect_system_one(root,force_refresh=True)if d else b
def _s1_cache_db(root,fn,b=False):
 if os.getenv("II_FAST_CACHE_DISABLE")=="1":return None
 fc,la=os.getenv("II_FAST_CACHE_DIR","").strip(),os.getenv("LOCALAPPDATA","").strip();d=Path(fc)if fc else Path(la)/Z_[58]if la else None
 if d is None:return None
 if root is not None and(rr:=try_call(lambda:Path(root).resolve()))is not None and(dr:=try_call(d.resolve))is not None and(dr==rr or rr in dr.parents):return None
 try:
  assert_no_reparse(d,check_file=False);d.mkdir(parents=True,exist_ok=True);a=d/Z_[68];assert_no_reparse(a,check_file=False)
  with _S1_LOCK:
   if b:_s1_db_close();[Path(f"{a}{x}").unlink(True)for x in("","-wal","-shm")]
   if _S1_DB[0]!=str(a):_s1_db_close();c=sqlite3.connect(str(a),timeout=5.,check_same_thread=False);_S1_DB[:]=[str(a),c];c.executescript(Z_[0])
   return fn(_S1_DB[1])
 except Exception as e:_s1_db_close();return _s1_cache_db(root,fn,True)if type(e)is sqlite3.DatabaseError and not b else None
def _s1_db_close():
 with suppress(Exception):_S1_DB[1].close()
 _S1_DB[:]=[None,None]
def _norm_simplex(a,b):
 c=[finite_float(a.get(k))if _C(a,Mapping)else None for k in b]
 if any(v is None or v<-1e-6 for v in c):return None
 d=[max(0.,float(v))for v in c];s=sum(d);return{k:round(v/s,6)for k,v in zip(b,d)}if.98<=s<=1.02 and s>0. else None
def _normalize_s1_questions(a,b=""):
 e,c,f={},{},str(b or"").strip()
 for d,q in a.items()if _C(a,Mapping)else():
  if not _C(q,Mapping):continue
  qt,qq=str(q.get(_M)or _I).lower(),str(q.get(_ak)or q.get(Z_[180])or"").strip()
  if f:qq=f"{f} {qq}".strip()
  if qt==_P:e[d]={_M:_P,_ak:qq};c[d]=_P,()
  elif qt==_ab:cr=list(q.get(_aj)or q.get("items")or());e[d]={_M:_ab,_ak:qq,_aj:cr};c[d]=_ab,tuple(str(x)for x in cr)
  else:cr=q.get(_aj);cm={str(k):str(v)for k,v in cr.items()}if _C(cr,Mapping)else{str(o):str(o)for o in cr or q.get(Z_[195])or()};e[d]={_M:_I,_ak:qq,_aj:cm};c[d]=_I,tuple(cm.keys())
 return e,c
def _call_s1_engine(eng,payload,meta,*,has_images=False,timeout=15.,budget_clamped=False):
 if not(b:=_loopback_base(eng.get(_J))):return None
 f=compact_json({**payload,_S:eng[_S]}).encode();g={_a8:_ag,_aL:_ag,**({Z_[53]:"true"}if has_images else{})}
 try:h=within(_LOOPBACK_OPENER.open(urllib.request.Request(f"{b}/v1/systemone",data=f,method="POST",headers=g),timeout=timeout),lambda r:read_bounded_stream(r,1048576))
 except Exception as x:
  if not budget_clamped and getattr(x,"code",0)in(0,404,405):
   with _S1_LOCK:_S1_BAD.add(b+"#"*(b+"#"not in _S1_BAD)if has_images else b+"#t"*bool(eng.get(Z_[33])));_S1_MEMO.clear()
  return None
 if has_images:_S1_BAD.discard(b+"#")
 j=try_call(lambda:json.loads(h.decode()),None)if h else None
 if not _C(j,Mapping)or not _C(am:=j.get(_L),Mapping):return None
 d={}
 for e,(qt,c)in meta.items():
  if not _C(a:=am.get(e),Mapping):return None
  if qt==_P:
   p=finite_float(a.get(_P))
   if p is None or not-1e-6<=p<=1.+1e-6:return None
   p=min(1.,max(0.,float(p)));cf=finite_float(a.get(_ac));d[e]=_nl(p,cf if cf is not None and 0.<=cf<=1. else abs(2.*p-1.))
  elif qt==_I:
   pr=_norm_simplex(a.get(_K),c)
   if pr is None or not c:return None
   d[e]=_ch(pr,c)
  elif qt==_ab:
   ik=tuple(str(i)for i in range(len(c)))
   if c and(pr:=_norm_simplex(a.get(_K),ik))is not None:d[e]=_sv(pr,len(c))
   elif _C(sc:=a.get(_af),Mapping)and len(sm:={k:round(min(1.,max(0.,float(v))),6)for k in c if(v:=finite_float(sc.get(k)))is not None})==len(c):d[e]=_ss(sm)
   else:return None
 return d
_ORIG_CALL_S1=_call_s1_engine;_nl=lambda p,cf:{_M:_P,_P:round(p,6),_al:p>=.5,_ac:round(cf,6)};_ch=lambda pr,a:{_M:_I,_I:(b:=max(a,key=lambda k:(pr[k],-a.index(k)))),_K:pr,_ac:pr[b]};_sv=lambda pr,n:{_M:_ab,_ab:round(sv:=sum(i*pr[str(i)]for i in range(n)),6),"norm":round(sv/max(1,n-1),6),_K:pr,_ac:max(pr.values())};_ss=lambda sm:{_M:_ab,_af:sm,_ac:round(sum(abs(2.*v-1.)for v in sm.values())/max(1,len(sm)),6)}
def _s1_cache_get(ck,root,mode):
 if not ck or _call_s1_engine is not _ORIG_CALL_S1 or os.getenv("II_FAST_CACHE_DISABLE")=="1":return None
 with _S1_LOCK:b=_S1_DEC_MEMO.get(ck)
 if b and(cd:=try_call(lambda:json.loads(b[1]))):return{_V:"OK",_ao:True,_E:mode,_W:b[0],_L:cd}
 a=_s1_cache_db(root,lambda c:c.execute(Z_[24],(ck,)).fetchone())
 with _S1_LOCK:
  if a and(cd:=try_call(lambda:json.loads(a[1]))):
   if len(_S1_DEC_MEMO)>=512:_S1_DEC_MEMO.clear()
   _S1_DEC_MEMO[ck]=a[0],a[1];return{_V:"OK",_ao:True,_E:mode,_W:a[0],_L:cd}
def _s1_cache_put(ck,a,val,root):
 if not ck or _call_s1_engine is not _ORIG_CALL_S1 or os.getenv("II_FAST_CACHE_DISABLE")=="1":return
 js=compact_json(val)
 with _S1_LOCK:
  if len(_S1_DEC_MEMO)>=512:_S1_DEC_MEMO.clear()
  _S1_DEC_MEMO[ck]=a,js
 _s1_cache_db(root,lambda c:(c.execute(Z_[10],(ck,a,js,int(time.time()))),c.commit()))
def combine_system_one_answers(c,d,h,a=.6):
 if d is None:return c
 if c is None:return d
 ag=lambda f:a1.get(f)is not None and a1.get(f)==a2.get(f)and a1.get(Z_[54])is not False;w1=min(1.,max(0.,float(a)));w2=1.-w1;g={}
 for e,(qt,b)in h.items():
  a1,a2=c[e],d[e];mx=lambda ks:(lambda a:{k:round(v/(sum(a.values())or 1.),6)for k,v in a.items()})({k:w1*a1[_K][k]+w2*a2[_K][k]for k in ks})
  if qt==_P:p=min(1.,max(0.,w1*a1[_P]+w2*a2[_P]));g[e]={**_nl(p,abs(2.*p-1.)),Z_[54]:ag(_al)}
  elif qt==_I:g[e]={**_ch(mx(b),b),Z_[54]:ag(_I)}
  elif _K in a1 and _K in a2:g[e]=_sv(mx(tuple(str(i)for i in range(len(b)))),len(b))
  elif _af in a1 and _af in a2:g[e]=_ss({k:round(min(1.,max(0.,w1*a1[_af][k]+w2*a2[_af][k])),6)for k in b})
  else:g[e]=a1
 return g
_s1_st=lambda am,x:Z_[120]if x and any(v.get(_M)!=_ab and v.get(Z_[54])is not True for v in am.values())else"OK"
def system_one_decide(state,questions,*,instructions="",root=None,fallback=None,cross_check=False,assets=None,allow_spawn=False,timeout=15.,_det=None,_nocache=False):
 fb=lambda r=Z_[79]:{_V:Z_[171],_E:_R,_W:_R,_aM:r,_L:fallback()if callable(fallback)else fallback or{}};nq,C=_normalize_s1_questions(questions,instructions)
 if not nq:return fb(Z_[106])
 hi=bool(assets);ck=None if _nocache or"1"in(os.getenv("B33_NO_MODEL"),os.getenv("B37_OFFLINE_NO_NETWORK"))else sha256_hex(canon_bytes({"v":2,"s":state,"q":nq,"x":bool(cross_check),**({"a":{str(k):sha256_hex(compact_json(v).encode())for k,v in assets.items()}}if hi else{})}))
 if(d:=_s1_cache_get(ck,root,_ao))is not None:return{**d,_V:_s1_st(d[_L],cross_check)}
 if os.getenv("II_S1_CACHE_ONLY")=="1":return fb(Z_[107])
 if not hi and _S1_SPENT[0]>19.:return fb(Z_[48])
 b=_det or ensure_system_one_live(_z if hi else"any",root=root,allow_spawn=allow_spawn)
 if not b[_am]:return fb(b.get(_aM)or Z_[97])
 if hi and b[_z]is None:return fb(Z_[80])
 pl,A={"state":state,Z_[108]:nq,**({"assets":assets}if hi else{})},{}
 for e in None if hi else b[_G],b[_z],*b.get(Z_[67],()):
  if e and e[_J]not in _S1_BAD and(e is b[_z]or e.get(Z_[33])if hi else e[_J]+"#t"not in _S1_BAD):A.setdefault(e[_J],e)
 A,t0=list(A.values()),time.monotonic();B=lambda:20.-_S1_SPENT[0]-time.monotonic()+t0
 if cross_check and ck and len(A)==1 and(d:=_s1_cache_get(f"{ck}|{A[0][_S]}",root,b[_E])):return{**d,_V:_s1_st(d[_L],1),Z_[64]:False}
 def ask(e):t,c=(max(timeout,45.),99.)if hi else(max(timeout,25.)if cross_check and e is not A[0]else timeout,B());return _call_s1_engine(e,pl,C,has_images=hi,timeout=min(t,max(.05,c)),**{Z_[117]:True}if not hi and c<t else{})
 if cross_check and len(A)>1:
  with ThreadPoolExecutor(max_workers=len(A))as ex:rs=[(e,a)for e,a in zip(A,ex.map(ask,A))if a is not None]
 else:
  rs=[]
  for e in A:
   if rs or not hi and B()<1.:break
   if(a:=ask(e))is not None:rs=[(e,a)]
 if not hi:_S1_SPENT[0]+=time.monotonic()-t0
 if not rs:return fb(Z_[88]if hi else Z_[48]if _S1_SPENT[0]>19. else Z_[89])
 fa,n=rs[0][1],len(rs)
 for k in range(1,n):fa=combine_system_one_answers(fa,rs[k][1],C,(.6+.4*(k-1)/(n-1))/(.6+.4*k/(n-1)))
 ue="+".join(e[_S]for e,_ in rs);_s1_cache_put(ck and(ck if n>1 or not cross_check else f"{ck}|{ue}"),ue,fa,root);return{_V:_s1_st(fa,cross_check),_ao:False,_E:b[_E],_W:ue,Z_[64]:n>1,_L:fa}
S1_CONFIG=Path(__file__).resolve().parent.parent/Z_[104]/Z_[85];S1_QUEUE_MAX,S1_ROWS_MAX,S1_KEEP_DAYS,S1_TRIES_MAX=2000,20000,180,3;S1_SPAWN_FREE_GB=24.
@functools.lru_cache(maxsize=2)
def s1_kinds(path=S1_CONFIG):return read_json(Path(path),max_bytes=200000,strict_dup=True)["kinds"]
def s1_text(text,limit):text=re.sub(Z_[129]," ",str(text));text=re.sub(Z_[2],"",text,flags=re.I);text=re.split(Z_[13],text,flags=re.I)[0]or text;text=re.sub(Z_[5],"",text).strip();a=limit*2//5;return text if len(text)<=limit else text[:a]+" ... "+text[-(limit-a):]
def _s1_question(c,a):
 b=s1_kinds().get(c)
 if not b or not b[Z_[142]]:return None
 a={k:s1_text(v,b[Z_[161]])if _C(v,str)else v for k,v in a.items()};return b,a,sha256_hex(canon_bytes({"kind":c,Z_[81]:b[Z_[81]],"state":a}))
def s1_key(b,a):return(try_call(lambda:_s1_question(b,a))or(None,)*3)[2]
def _s1_look(key,root,d=None,priority=5):
 def look(b):
  c=int(time.time());a=b.execute(Z_[17],(key,)).fetchone()
  if a is None and d:b.execute(Z_[7],(key,*d,priority,c,c))
  elif a and c-a[2]>86400:b.execute(Z_[31],(c,key))
  b.commit();return a[1]if a and a[0]==Z_[122]else None
 if"1"in(os.getenv("B33_NO_MODEL"),os.getenv("II_FAST_CACHE_DISABLE")):return None
 return try_call(lambda:_s1_cache_db(root,look))
def s1_ask(c,b,*,priority=5,root=None):
 a=try_call(lambda:_s1_question(c,b))
 if a is None:return None
 d,b,e=a;return _s1_look(e,root,(c,d[Z_[81]],compact_json(b)),priority)
s1_answer=lambda key,*,root=None:_s1_look(key,root)
def s1_verdict(cfg,b):
 c={d:max(p,key=p.get)for d,p in b.items()}
 if len(c)==2:a=set(c.values());ok=len(a)==1 and min(b[r][t]for r,t in c.items())>=cfg[Z_[162]]
 elif c:
  (d,f),=c.items();e=cfg["alone"].get(d)
  if e is None or b[d][f]<e:return"WAIT",None
  a,ok={f},True
 else:return"WAIT",None
 return(Z_[122],a.pop())if ok and a!={Z_[192]}else("REVIEW",None)
def _s1_prune(b):
 f=int(time.time());d={k:c[Z_[81]]for k,c in s1_kinds().items()if c[Z_[142]]}
 for e,a in b.execute(Z_[23]).fetchall():
  if d.get(e)!=a:b.execute(Z_[19],(e,a))
 b.execute(Z_[12],(f-S1_KEEP_DAYS*86400,f-14*86400));b.execute(Z_[3],(S1_QUEUE_MAX,));b.execute(Z_[6],(S1_ROWS_MAX,));b.commit()
def s1_drain(root,seconds,*,clock=time.monotonic):
 y=clock()+seconds;i={"asked":0,Z_[169]:0,"review":0,Z_[155]:0,"queue":0,Z_[67]:{}};o=Z_[4];p=_s1_cache_db(root,lambda a:(_s1_prune(a),a.execute(o,(int(time.time()),)).fetchall())[1])
 if not p:return i
 e=any(_G not in(try_call(lambda a=a:json.loads(a),{})or{})for*_,a,_ in p)
 try:
  q=detect_system_one(root,force_refresh=True)
  if e and q[_G]is None and seconds>=360 and q[_aH].get(Z_[78],0.)>=S1_SPAWN_FREE_GB:q=ensure_system_one_live(_G,root=root,allow_spawn=True,wait_seconds=seconds/2)
  d={b:q[b]for b in(_G,_z)if q.get(b)};f={b:0 for b in d};r={b:[]for b in d}
  if d:
   for B,z,j,c,h in p:
    s=s1_kinds()[z];j,c=json.loads(j),json.loads(c);l=n=False
    for b,u in d.items():
     w=y-clock()
     if b in c or f[b]>=2 or w<20:continue
     t=clock();l=True;A=_call_s1_engine(u,{"state":j,Z_[108]:{"a":{_M:_I,_ak:s[Z_[137]],_aj:s[Z_[127]]}}},{"a":(_I,tuple(s[Z_[127]]))},timeout=min(240.,w),budget_clamped=True)
     if A:c[b]=A["a"][_K];f[b]=0;r[b].append(clock()-t)
     else:f[b]+=1;n=True
    if not l:
     if y-clock()<20 or all(m>=2 for m in f.values()):break
     continue
    g,v=s1_verdict(s,c);i["asked"]+=1
    if g!="WAIT":i[g.lower()]+=1
    x=int(time.time());k=0
    if g=="WAIT"and n:
     h+=1;k=x+3600*2**h;i[Z_[155]]+=1
     if h>=S1_TRIES_MAX:h,k=0,x+7*86400
    C=g,v,compact_json(c),h,k,x,B;_s1_cache_db(root,lambda a:(a.execute(Z_[8],C),a.commit()))
  i[Z_[67]]={b:round(sorted(t)[len(t)//2],1)for b,t in r.items()if t}
 finally:shutdown_spawned_system_one()
 i["queue"]=_s1_cache_db(root,lambda a:a.execute(Z_[18]).fetchone()[0])or 0;return i
ABOVE_NORMAL=getattr(subprocess,Z_[51],0)
def raise_priority():
 if os.name=='nt':k=ctypes.WinDLL(Z_[172]);k.GetCurrentProcess.restype=ctypes.c_void_p;k.SetPriorityClass(ctypes.c_void_p(k.GetCurrentProcess()),ABOVE_NORMAL)
class FrozenDict(dict):
 def _ro(self,*a,**k):raise TypeError(Z_[27])
 def __deepcopy__(a,m):d={};m[id(a)]=d;d.update((copy.deepcopy(k,m),copy.deepcopy(v,m))for k,v in a.items());return d
 __setitem__=__delitem__=pop=popitem=clear=update=setdefault=__ior__=_ro
class FrozenList(list):
 def _ro(self,*a,**k):raise TypeError(Z_[27])
 def __deepcopy__(a,m):l=[];m[id(a)]=l;l.extend(copy.deepcopy(x,m)for x in a);return l
 __setitem__=__delitem__=append=extend=insert=pop=remove=clear=sort=reverse=__iadd__=__imul__=_ro
def freeze_list(v):return FrozenList(freeze_list(x)if _C(x,list)else x for x in v)
def freeze_hook(d):return FrozenDict({k:freeze_list(v)if _C(v,list)else v for k,v in d.items()})
