from __future__ import annotations
_C=isinstance
_l,_n,_u,_v,_x,_y,_z,_A,_B,_E,_G,_I,_J,_K,_L,_M,_N,_O,_P,_R,_S,_T,_V,_W,_aa,_ab,_ac,_ad,_af,_ag,_ai,_aj,_ak,_al,_am,_an,_ao,_ap,_aq,_ar,_as,_at,_au,_av,_aw,_ay,_az,_aA,_aC,_aD,_aE,_aF,_aG,_aH,_aI,_aJ,_aK,_aL,_aM,_aN,_aO,_aP,_aQ,_aR,_aS,_aT,_aU,_aV,_aW,_aX,_aY,_aZ,_a0,_a2,_a3,_a4,_a5,_a7,_a8,_a9,_ba,_bb,_bc,_be,_bg,_K14,_K18='end','us-gaap','start','val','filed','ifrs-full','vision_vl','utf-8','symbol','mode','reasoner','choice','base_url','probabilities','answers','type','derived','unit','noul','standalone_deterministic','model','capturers','status','engine','members','score','confidence','layers','scores','application/json','127.0.0.1','criteria','instructions','verdict','enabled','ram_gb','cached','role','data','%Y-%m-%dT%H:%M:%SZ','piccolo_model_dir','revenue_quarters','piccolo_server','piccolo_python','source_sha256','disk_installs','nemotron_gguf','llama_server','generated_at','quarter_end','waiting_tw','cpu_cores','yoy_prev','hardware','cfg_path','name_zh','venues','Accept','reason','ticker','NVIDIA-Nemotron-3.5-Decision-8B-Q4_K_M','ContractWithCustomerLiability','InvestorIntelligence/Models','CUDA_VISIBLE_DEVICES','dual_complementary','PAYLOAD_TOO_LARGE','single_piccolo_vl','sec_core_reserve','canonical_suffix','InterestExpense','DeferredRevenue','discovery_radar','single_nemotron','annual_minus_9m','FILE_TOO_LARGE','waiting_global','card_complete','/proc/meminfo','Content-Type','URL_REFUSED','GrossProfit','6m_minus_q2','User-Agent','chain_rank','其他細分產業','revenue','operands'
import atexit,base64,calendar,ctypes,email.utils,functools,gc,gzip,hashlib,io,ipaddress,json,math,os,platform,re,shutil,socket,sqlite3,ssl,stat,subprocess,tempfile,threading,time,urllib.error,urllib.parse,urllib.request,xml.etree.ElementTree as ET,zlib
from concurrent.futures import ThreadPoolExecutor
from contextlib import suppress
from datetime import date,datetime,timedelta,timezone
from pathlib import Path
from typing import Mapping
from urllib.parse import urlsplit
_UTC_Z_RE,_DTD_RE=re.compile(r"^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z$"),re.compile(r"<!\s*(?:DOCTYPE|ENTITY)",re.I)
_MISSING,_DAY_CACHE,_ORD_CACHE,_MAX_DAY_CACHE,NASDAQ_MAX_BYTES=object(),{},{},65536,16*1024*1024
CONTACT_RE,CONTROL_CHARS_RE,_PRINTABLE_ASCII_RE=re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$"),re.compile(r"[\x00-\x1f\x7f-\x9f]"),re.compile(r"^[\x20-\x7e]+$")
DEFAULT_PRODUCT="Investor Intelligence/2.1"
_CONTROL_MESSAGE="SEC contact or User-Agent must not contain control characters"
class SecContactError(RuntimeError):pass
def req(cond,msg="INVALID",exc_cls=ValueError):
 if not cond:raise exc_cls(msg)
_req=req
_a=lambda value:CONTROL_CHARS_RE.search(value)is not None
_c=lambda value:1<=len(value)<=512 and _PRINTABLE_ASCII_RE.fullmatch(value)is not None
def sec_identity_headers(product=DEFAULT_PRODUCT):
 c=os.getenv("SEC_CONTACT_EMAIL","")
 if _a(c):raise SecContactError(_CONTROL_MESSAGE)
 b=c.strip()
 if not CONTACT_RE.fullmatch(b):raise SecContactError('SEC_CONTACT_EMAIL must be configured locally as a valid contact address')
 if _a(product)or not(e:=product.strip()):raise SecContactError('product label must be a non-empty visible label')
 a=os.getenv("SEC_USER_AGENT",None)
 if a is not None and _a(a):raise SecContactError(_CONTROL_MESSAGE)
 d=f"{e} {b}"if a is None else a.strip()
 if _a(d):raise SecContactError(_CONTROL_MESSAGE)
 if b not in d:raise SecContactError('SEC_USER_AGENT must include SEC_CONTACT_EMAIL')
 if not _c(b)or not _c(d):raise SecContactError('SEC_IDENTITY_HEADERS_UNADMITTED')
 return{_bc:d,"From":b}
def try_call(fn,default=None,exc=Exception):
 try:return fn()
 except exc:return default
def try_do(fn,default=None,exc=Exception):
 try:return fn()
 except exc:return default()if callable(default)else default
def throw(exc,*cause):
 if cause:raise exc from cause[0]
 raise exc
def within(cm,fn):
 with cm as v:return fn(v)
_try=try_call
rjson=lambda path,enc=_A:json.loads(read_shared(path).decode(enc))
compact_json=lambda val,*,allow_nan=False,ensure_ascii=False:json.dumps(val,ensure_ascii=ensure_ascii,separators=(",",":"),allow_nan=allow_nan)
utc_now=lambda*,floor_sec=False:datetime.now(timezone.utc).replace(microsecond=0)if floor_sec else datetime.now(timezone.utc)
utc_iso=lambda dt=None:(dt or utc_now()).astimezone(timezone.utc).replace(microsecond=0).strftime(_ar)
def parse_utc_iso(raw,*,strict_z=False):
 if not _C(raw,str)or not(s:=raw if strict_z else raw.strip())or strict_z and not _UTC_Z_RE.fullmatch(s):return None
 try:dt=datetime.strptime(s,_ar).replace(tzinfo=timezone.utc)if strict_z else datetime.fromisoformat(s.replace("Z","+00:00").replace("z","+00:00"))
 except ValueError:return None
 dt=dt.replace(tzinfo=timezone.utc)if dt.tzinfo is None else dt.astimezone(timezone.utc);return dt if not strict_z or utc_iso(dt)==s else None
def parse_utc_flex(raw):
 if(dt:=parse_utc_iso(raw))is not None or not _C(raw,str)or not raw.strip():return dt
 with suppress(TypeError,ValueError,IndexError):dt=email.utils.parsedate_to_datetime(raw.strip());return(dt.replace(tzinfo=timezone.utc)if dt.tzinfo is None else dt.astimezone(timezone.utc))if dt else None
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
parse_iso_day=lambda val,_get=_DAY_CACHE.get:None if not _C(val,str)else _cache_day(val)if(dt:=_get(val,_MISSING))is _MISSING else dt
_day_ord=lambda val,_get=_ORD_CACHE.get:o if(o:=_get(val))is not None else _k(val)
def _us_holidays(y):
 # NYSE/Nasdaq full-day closures; Saturday Jan 1 has no observed closure (nyse.com calendar 2028)
 a=y%19;b,c=divmod(y,100);h=(19*a+b-b//4-(b-(b+8)//25+1)//3+15)%30;l=(32+2*(b%4)+2*(c//4)-h-c%4)%7;q=h+l-7*((a+11*h+22*l)//451)+114
 return{date(y,q//31,q%31+1)-timedelta(2),*(d+timedelta((d.weekday()==6)-(d.weekday()==5 and m>1))for m,n in((1,1),(6,19),(7,4),(12,25))if m!=6 or y>2021 for d in[date(y,m,n)]),*(d+timedelta((w-d.weekday())%7)for m,n,w in((1,15,0),(2,15,0),(5,25,0),(9,1,0),(11,22,3))for d in[date(y,m,n)])}
canonical_day=lambda val:parse_iso_day(val)is not None
def finite_float(val,*,allow_str=False):
 tv=type(val)
 if tv is float:return val if math.isfinite(val)else None
 if tv is int:return float(val)
 if val is None or _C(val,bool)or not allow_str and not _C(val,(int,float)):return None
 try:return x if math.isfinite(x:=float(val))else None
 except(TypeError,ValueError,OverflowError):return None
def pos_float(val,*,allow_str=False):
 tv=type(val)
 if tv is float:return val if val>0. and math.isfinite(val)else None
 if tv is int:return float(val)if val>0 else None
 return x if(x:=finite_float(val,allow_str=allow_str))is not None and x>0. else None
def is_synthetic_full_gm(gp_val,rev_val,has_cost):
 if has_cost:return False
 r,g=finite_float(rev_val),finite_float(gp_val);return r is not None and r>0. and g is not None and g/r>=.985
canon_bytes=lambda val,*,ensure_ascii=False,indent=None,newline=False,allow_nan=False:(json.dumps(val,ensure_ascii=ensure_ascii,sort_keys=True,separators=None if indent is not None else(",",":"),indent=indent,allow_nan=allow_nan)+("\n"if newline else"")).encode()
sha256_hex=lambda raw:hashlib.sha256(raw if _C(raw,(bytes,bytearray))else str(raw).encode()).hexdigest()
_d=frozenset(("CON","PRN","AUX","NUL",*(f"COM{i}"for i in range(1,10)),*(f"LPT{i}"for i in range(1,10))))
bar_cache_name=lambda sym:f"_{sym}.json"if str(sym).upper().split(".",1)[0]in _d else f"{sym}.json"
bar_cache_sym=lambda name:(a[1:]if a.startswith("_")and a[1:].upper().split(".",1)[0]in _d else a)if(a:=name[:-5]if name.endswith(".json")else"")else""
def assert_no_reparse(path,*,check_file=True,err="UNSAFE_PATH"):
 a=getattr(stat,"FILE_ATTRIBUTE_REPARSE_POINT",0)
 for c in reversed((path.absolute(),*path.absolute().parents)):
  with suppress(FileNotFoundError):b=c.lstat();req(not(stat.S_ISLNK(b.st_mode)or getattr(b,"st_file_attributes",0)&a),err)
 req(not(check_file and path.exists()and not path.is_file()),err)
def assert_inside(root,target,*,err="OFFSLOT_PATH_OUTSIDE_ROOT"):r,t=Path(root).resolve(),Path(target).resolve();req(t==r or r in t.parents,err);return t
def _no_dup_pairs(pairs):
 a={}
 for k,v in pairs:req(k not in a,f"DUPLICATE_KEY:{k}");a[k]=v
 return a
def read_bounded_bytes(path,max_bytes,*,check_reparse=False,err=_a3):
 if check_reparse:assert_no_reparse(path,err=err)
 req(path.stat().st_size<=max_bytes and len(a:=path.read_bytes())<=max_bytes,err);return a
read_json=lambda path,*,max_bytes=None,strict_dup=False,check_reparse=False,err=_a3:json.loads((read_bounded_bytes(path,max_bytes,check_reparse=check_reparse,err=err)if max_bytes is not None else path.read_bytes()).decode(),object_pairs_hook=_no_dup_pairs if strict_dup else None)
# Windows refuses a read for a moment while another process replaces or scans the file; giving up at once would look like missing data
read_shared=lambda path:https_fetch_retry(lambda p:Path(p).read_bytes(),path,pauses=(.04,)*5,retry_exc=PermissionError)
safe_read_json=lambda path,default=None,*,encoding=_A:try_call(lambda:loads_quiet(read_shared(path).decode(encoding)),default,(OSError,ValueError,UnicodeError))
def stat_memo(path,cache,cap,load,default=None):
 try:st=path.stat();b=str(path),st.st_mtime_ns,st.st_size
 except OSError:return default
 if(c:=cache.get(b))is not None:return c
 a=load(path)
 if len(cache)>=cap:cache.clear()
 cache[b]=a;return a
def atomic_write_bytes(path,raw,*,fsync_dir=True):
 path.parent.mkdir(parents=True,exist_ok=True);a:str|None=None
 try:
  with tempfile.NamedTemporaryFile(mode="wb",dir=str(path.parent),prefix=f".{path.name}.{os.getpid()}.{threading.get_ident()}.",suffix=".tmp",delete=False)as fh:a=fh.name;fh.write(raw);fh.flush();os.fsync(fh.fileno())
  # held by a Windows reader
  https_fetch_retry(lambda p:os.replace(a,p),path,pauses=(.04,)*5,retry_exc=PermissionError);a=None
  if fsync_dir and hasattr(os,"O_RDONLY"):
   with suppress(OSError):
    b=os.open(str(path.parent),os.O_RDONLY)
    try:os.fsync(b)
    finally:os.close(b)
 finally:
  if a is not None:
   with suppress(OSError):Path(a).unlink()
# power loss leaves full-length all-NUL files
nul_file=lambda path:bool(b:=try_call(path.read_bytes,b"",OSError))and not b.strip(b"\0")
# not if missing or locked
corrupt_json=lambda p:(b:=try_call(p.read_bytes))is not None and not _C(try_call(lambda:json.loads(b)),dict)
atomic_write_json=lambda path,val,*,ensure_ascii=False,indent=None,newline=False,allow_nan=False,fsync_dir=True:atomic_write_bytes(path,canon_bytes(val,ensure_ascii=ensure_ascii,indent=indent,newline=newline,allow_nan=allow_nan),fsync_dir=fsync_dir)
atomic_write_gzip_json=lambda path,val,*,compresslevel=6,mtime=0,ensure_ascii=False,allow_nan=False,fsync_dir=False:atomic_write_bytes(path,gzip.compress(json.dumps(val,separators=(",",":"),ensure_ascii=ensure_ascii,allow_nan=allow_nan).encode(),compresslevel,mtime=mtime),fsync_dir=fsync_dir)
safe_read_gzip_json=lambda path,default=None:try_call(lambda:loads_quiet(gzip.decompress(read_shared(path)).decode()),default,(OSError,ValueError,EOFError,UnicodeError,zlib.error))
class gc_paused:
 def __enter__(self):self.on=gc.isenabled();gc.disable();return self
 def __exit__(self,*_):
  if self.on:gc.enable()
  return False
loads_quiet=lambda raw:within(gc_paused(),lambda _:json.loads(raw))
def safe_parse_xml(raw,*,err="XML_DTD_REFUSED",exc_cls=ValueError):a=raw.decode(_A,"replace")if _C(raw,(bytes,bytearray))else str(raw);req(not _DTD_RE.search(re.sub(r"<!--.*?-->|<\?.*?\?>|<!\[CDATA\[.*?\]\]>","",a,flags=re.S)),err,exc_cls);return ET.fromstring(a)
def check_https_url(url,*,allowed_hosts=None,allow_query=True,err=_a9,exc_cls=ValueError):a=urlsplit(str(url or"").strip());c=(a.hostname or"").lower();b={h.lower()for h in allowed_hosts}if allowed_hosts is not None else None;req(not(a.scheme!="https"or not c or a.username is not None or a.password is not None or a.port is not None or b is not None and c not in b or not allow_query and a.query),err,exc_cls);return a
class NoRedirectHandler(urllib.request.HTTPRedirectHandler):
 def redirect_request(self,*a,**k):return None
def read_bounded_stream(resp,max_bytes,*,err=_aT,exc_cls=ValueError):a=try_do(lambda:resp.read(max_bytes+1),lambda:resp.read(),TypeError);req(len(a)<=max_bytes,err,exc_cls);return a
def make_https_getter(*,allowed_hosts=None,headers=None,timeout=30.,max_bytes=12000000,allow_redirects=False,allow_query=True,no_proxy=True,use_certifi=False,err=_a9,exc_cls=RuntimeError):
 hosts,b={h.lower()for h in allowed_hosts}if allowed_hosts is not None else None,None
 class _Guard(urllib.request.HTTPRedirectHandler):
  def redirect_request(self,r,fp,code,msg,hdrs,newurl):req(allow_redirects,f"{err}:REDIRECT_{code}",exc_cls);check_https_url(newurl,allowed_hosts=hosts,allow_query=allow_query,err=err,exc_cls=exc_cls);return super().redirect_request(r,fp,code,msg,hdrs,newurl)
 if use_certifi:
  with suppress(ImportError):import certifi;b=certifi.where()
 c=urllib.request.build_opener(urllib.request.HTTPSHandler(context=ssl.create_default_context(cafile=b)if b else _SSL_CTX),_Guard(),*[urllib.request.ProxyHandler({})]if no_proxy else[]);a=dict(headers or{})
 def _fetch(url,*,extra_headers=None,data=None):
  check_https_url(url,allowed_hosts=hosts,allow_query=allow_query,err=err,exc_cls=exc_cls)
  with c.open(urllib.request.Request(url,data=data,headers={**a,**(extra_headers or{})}),timeout=timeout)as d:return read_bounded_stream(d,max_bytes,err=_aT,exc_cls=exc_cls)
 return _fetch
def https_fetch_retry(fetcher,url,*,pauses=(1.,2.,4.),retry_codes=(429,500,502,503,504),retry_exc=(OSError,TimeoutError,urllib.error.URLError),sleep_fn=time.sleep):
 for a in range(len(pauses)+1):
  try:return fetcher(url)
  except urllib.error.HTTPError as err:
   if err.code not in retry_codes or a>=len(pauses):raise
  except retry_exc:
   if a>=len(pauses):raise
  sleep_fn(pauses[a])
class _i:
 def __init__(self,data):self._data=data
 def __enter__(self):return self
 def __exit__(self,*exc):return False
 def read(self,size=-1):a,self._data=self._data,b"";return a
def open_nasdaq(request,timeout=None,max_bytes=NASDAQ_MAX_BYTES):
 from curl_cffi import requests as curl_requests;a=curl_requests.get(request.full_url,impersonate="chrome",timeout=timeout,allow_redirects=False,stream=True,headers=dict(request.header_items()))
 try:
  if a.status_code>=300:raise urllib.error.HTTPError(request.full_url,a.status_code,"HTTP error",None,None)
  b=bytearray()
  for c in a.iter_content(chunk_size=65536):b+=c;req(len(b)<=max_bytes,"PUBLIC_RESPONSE_SIZE_LIMIT")
  return _i(bytes(b))
 finally:a.close()
_h=lambda h:bool(h)and h!="localhost"and not h.endswith(".localhost")and(ip.is_global if(ip:=try_call(lambda:ipaddress.ip_address(h),None,ValueError))is not None else":"not in h and not re.fullmatch(r"(?:0x[0-9a-f]*|\d+)(?:\.(?:0x[0-9a-f]*|\d+)){0,3}",h))
class SafeRedirectHandler(urllib.request.HTTPRedirectHandler):
 def redirect_request(self,r,fp,code,msg,hdrs,newurl):
  p=urlsplit(newurl);a=(p.hostname or"").lower().rstrip(".");req(p.scheme=="https"and _h(a),f"REDIRECT_REFUSED_{code}");b=urllib.request.HTTPRedirectHandler.redirect_request(self,r,fp,code,msg,hdrs,newurl)
  if b is not None and a!=(urlsplit(r.full_url).hostname or"").lower().rstrip("."):
   for h in"Origin","Referer","Authorization","Cookie":b.remove_header(h)
  return b
# Python sees only the roots Windows has installed so far, and Windows adds one when a browser meets it. certifi has all of them
_SSL_CTX=ssl.create_default_context();try_call(lambda:_SSL_CTX.load_verify_locations(__import__("certifi").where()));_SSL_CTX.set_alpn_protocols(["http/1.1"]);_SAFE_OPENER=urllib.request.build_opener(SafeRedirectHandler,urllib.request.HTTPSHandler(context=_SSL_CTX))
opener_for=lambda url:open_nasdaq if urllib.parse.urlsplit(url).hostname=="api.nasdaq.com"else _SAFE_OPENER.open
LSE_API="https://apidata.londonstockexchange.com/search/v1/query"
def lse_post(url,user_agent,*,timeout=120.):
 """The equities of one London market (#markets=MAIN or AIM), 500 a page. The instruments come first, then each once more as a document of its issuer."""
 a=[]
 for n in range(0,5000,500):
  f={k:{"filterType":"set","values":[v]}for k,v in(("typology","Equity"),("marketCode",url.split("#markets=",1)[1]))}
  b=json.dumps({"type":"instrument","group":False,"tradingVenue":"LSE","startRow":n,"endRow":n+500,"sortModel":[{"colId":"tidm","sort":"asc"}],"filterModel":f}).encode()
  c=within(_SAFE_OPENER.open(urllib.request.Request(LSE_API,data=b,method="POST",headers={_bc:user_agent,_a8:_ag,_aL:_ag}),timeout=timeout),lambda r:json.loads(r.read()))["Data"]
  a+=(d:=[r for r in c if r.get("type")=="instrument"])
  if len(d)<500:break
 return json.dumps(a).encode()
class PaceLimiter:
 def __init__(self,*,max_rps=None,min_interval=None,clock_fn=time.monotonic,sleep_fn=time.sleep):self.min_interval=float(min_interval if min_interval is not None else 1./max(.1,4. if max_rps is None else float(max_rps)));self._clock,self._sleep,self._lock,self._next=clock_fn,sleep_fn,threading.Lock(),0.
 def wait(self):
  with self._lock:
   b=self._clock();a=max(0.,self._next-b)
   if a>0:self._sleep(a);b=self._clock()
   self._next=max(self._next,b)+self.min_interval;return a
 acquire=wait
def iter_sec_tickers(doc):
 if _C(doc,dict)and _C(doc.get("fields"),list)and _C(doc.get(_aq),list):e={d:i for i,d in enumerate(doc["fields"])if _C(d,str)};b=lambda row,k:row[e[k]]if k in e and e[k]<len(row)else"";return[(int(c),s,str(b(a,"name")or b(a,"title")or"").strip(),str(b(a,"exchange")or"").strip())for a in doc[_aq]if _C(a,(list,tuple))and(s:=str(b(a,_aN)or"").strip().upper())and str((c:=b(a,"cik"))or"").isdigit()]
 if _C(doc,dict):return[(int(c),s,str(a.get("title")or a.get("name")or"").strip(),str(a.get("exchange")or"").strip())for a in doc.values()if _C(a,dict)and(s:=str(a.get(_aN)or"").strip().upper())and str((c:=a.get("cik_str",a.get("cik")))or"").isdigit()]
 return[]
fact_revision_key=lambda row:(str(row.get(_x)or""),json.dumps(row,sort_keys=True,separators=(",",":"),ensure_ascii=True))
fact_operand=lambda row,unit:{k:row[k]for k in(_u,_l,_x,_v)}|{_O:unit}
valid_filed_fact=lambda row:_C(row,dict)and _C(b:=row.get(_l),str)and _C(a:=row.get(_x),str)and a>=b and parse_iso_day(b)is not None and parse_iso_day(a)is not None and finite_float(row.get(_v))is not None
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
 """A 10-Q that files last year's quarter under the dates of the whole year (Comfort Systems, 2026-04-23: 1.83B for 2025 instead of 9.10B).
 Such values are 0.11 to 0.28 of the annual report's figure; true recasts (discontinued operations) are 0.65 to 1.1 and stay."""
 if not 350<=_day_ord(rows[0]["end"])-_day_ord(rows[0]["start"])<=385:return rows
 year=[r for r in rows if str(r.get("form")).startswith(("10-K","20-F","40-F"))]
 if not year:return rows
 filed=max(year,key=lambda r:r["filed"])["val"]
 return[r for r in rows if not str(r.get("form")).startswith("10-Q")or not filed or .6<=r["val"]/filed<=1.67]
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
def near_period(series,end,days,tol=20):
 if not series:return None
 a=_day_ord(end)-days;b=min(((c,k)for k in series if(c:=abs(_day_ord(k)-a))<=tol),default=None,key=lambda x:x[0]);return series[b[1]]if b else None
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
def unit_slip(nine_months,year):
 """The nine-month row was filed in thousands or millions: scaled up it is a normal part of the year (PLXS 0.74, TYGO 0.71). A tiny real figure is not (FDMT 1.40, DTIL 1.75)."""
 return any(.25<=nine_months*k/year<=1. for k in(1e3,1e6))if nine_months>0 and year>0 else False
derive_q4_candidates=lambda series,annual,nine_month,conflicted_ends,unit:{a[_l]:d for o in(_day_ord,)for a in _b(list(annual))if(b:=[r for r in nine_month.values()if r[_l]not in conflicted_ends and abs(o(r[_u])-o(a[_u]))<=5 and 81<=o(a[_l])-o(r[_l])<=105 and not unit_slip(r[_v],a[_v])])and a[_l]not in conflicted_ends and(a[_l]not in series or series[a[_l]].get(_N)==_a2)and valid_filed_fact(d:={**a,_v:a[_v]-(c:=b[0]if len(b)==1 else max(b,key=lambda r:(r[_u]==a[_u],fact_revision_key(r))))[_v],_O:unit,_N:_a2,_u:date.fromordinal(o(c[_l])+1).isoformat(),_x:max(a[_x],c[_x]),_K18:[fact_operand(a,unit),fact_operand(c,unit)]})}
derive_q1_candidates=lambda series,six_month,conflicted_ends,unit:{b:d for o in(_day_ord,)for a in _b(list(six_month.values()))if a[_l]not in conflicted_ends and(q2:=series.get(a[_l]))and not q2.get(_N)and 80<=o(q2[_l])-o(q2[_u])<=105 and 80<=(c:=o(q2[_u])-1)-o(a[_u])<=105 and(b:=date.fromordinal(c).isoformat())not in conflicted_ends and(b not in series or series[b].get(_N)==_bb)and valid_filed_fact(d:={**a,_u:a[_u],_l:b,_x:max(a[_x],q2[_x]),_v:a[_v]-q2[_v],_O:unit,_N:_bb,_K18:[fact_operand(a,unit),fact_operand(q2,unit)]})}
derive_q2_q3_candidates=lambda series,six_month,nine_month,conflicted_ends,unit:{a[_l]:g for o in(_day_ord,)for f,a,c in((k,y,sh)for k,h,sh in(("6m_minus_q1",six_month,list(series.values())),("9m_minus_6m",nine_month,list(six_month.values())))for y in _b(list(h.values())))if(e:=a[_l])not in conflicted_ends and(e not in series or series[e].get(_N))and(d:=[r for r in c if not r.get(_N)and r[_l]not in conflicted_ends and abs(o(r[_u])-o(a[_u]))<=5 and 81<=o(e)-o(r[_l])<=105])and valid_filed_fact(g:={**a,_u:date.fromordinal(o((b:=max(d,key=lambda r:(r[_u]==a[_u],fact_revision_key(r))))[_l])+1).isoformat(),_v:a[_v]-b[_v],_O:unit,_N:f,_x:max(a[_x],b[_x]),_K18:[fact_operand(a,unit),fact_operand(b,unit)]})}
ttm_sum=lambda series,upto=None,max_lag_days=None:sum(float(series[k][_v])for k in c)if len(c:=sorted(e for e in series if upto is None or e<=upto)[-4:])==4 and(max_lag_days is None or upto is None or _day_ord(upto)-_day_ord(c[-1])<=max_lag_days)and all(65<=_day_ord(b)-_day_ord(a)<=125 for a,b in zip(c,c[1:]))else None
def ttm_daily(series,end,prior_end):
 """Theorem 66: (TTM now, TTM prior) with the prior rescaled to the current day count when all 8 quarters span 80..105 days and each 4Q window 350..380 days, so a 53-week year shows no phantom growth.""";now,pri=ttm_sum(series,end),ttm_sum(series,prior_end)
 if now is None or pri is None:return now,pri
 sp=lambda e:[_day_ord(series[k][_l])-_day_ord(series[k][_u])+1 if parse_iso_day(series[k].get(_u))else 0 for k in sorted(x for x in series if x<=e)[-4:]];a,b=sp(end),sp(prior_end);return(now,pri*sum(a)/sum(b))if all(80<=x<=105 for x in a+b)and 350<=sum(a)<=380 and 350<=sum(b)<=380 else(now,pri)
yoy_ratio=lambda cur,prior:finite_float(c/p-1.)if(c:=finite_float(cur))is not None and(p:=finite_float(prior))is not None and p>0 else None
gross_margin_from=lambda rev,gross,cost=None:finite_float(gp/r)if(r:=finite_float(rev))is not None and r>0 and(gp:=g if(g:=finite_float(gross))is not None else r-c if(c:=finite_float(cost))is not None else None)is not None else None
REVENUE_TAGS=[(_n,"Revenues"),(_n,"RevenueFromContractWithCustomerExcludingAssessedTax"),(_n,"RevenueFromContractWithCustomerIncludingAssessedTax"),(_n,"SalesRevenueNet"),(_y,"Revenue"),(_y,"RevenueFromContractsWithCustomers"),*((_n,t)for t in("SalesRevenueGoodsNet","ElectricUtilityRevenue","RegulatedAndUnregulatedOperatingRevenue","RealEstateRevenueNet","OperatingLeaseLeaseIncome","RevenuesNetOfInterestExpense")),(_y,"RevenueFromSaleOfGoods")]
GROSS_TAGS,COST_TAGS,RPO_TAGS,SHARES_TAGS,DILUTED_SHARES_TAG=[(_n,_ba),(_y,_ba)],[(_n,"CostOfRevenue"),(_n,"CostOfGoodsAndServicesSold"),(_y,"CostOfSales")],[(_n,"RevenueRemainingPerformanceObligation")],[("dei","EntityCommonStockSharesOutstanding")],(_n,"WeightedAverageNumberOfDilutedSharesOutstanding")
ACQUIREE_TAG,ACQ_SPEND_TAGS=(_n,"BusinessCombinationRevenueOfAcquireeSinceAcquisitionDateActual"),((_n,"PaymentsToAcquireBusinessesNetOfCashAcquired"),(_n,"BusinessCombinationConsiderationTransferred1"))
NI_TAGS,OI_TAGS,CFO_TAGS,CAPEX_TAGS=[(_n,"NetIncomeLoss"),(_y,"ProfitLoss")],[(_n,"OperatingIncomeLoss"),(_y,"ProfitLossFromOperatingActivities")],[(_n,"NetCashProvidedByUsedInOperatingActivities"),(_y,"CashFlowsFromUsedInOperatingActivities")],[(_n,"PaymentsToAcquirePropertyPlantAndEquipment"),(_y,"PurchaseOfPropertyPlantAndEquipmentClassifiedAsInvestingActivities")]
CASH_TAGS,AR_TAGS,INV_TAGS=[(_n,"CashAndCashEquivalentsAtCarryingValue"),(_n,"CashCashEquivalentsAndShortTermInvestments"),(_y,"CashAndCashEquivalents"),(_n,"Cash"),(_n,"CashCashEquivalentsRestrictedCashAndRestrictedCashEquivalents")],[(_n,"AccountsReceivableNetCurrent"),(_y,"TradeAndOtherCurrentReceivables")],[(_n,"InventoryNet"),(_y,"Inventories")]
IE_TAGS,STD_TAGS,LTD_TAGS,LTD_TOTAL_TAGS=[(_n,_aX),(_n,"InterestExpenseNonoperating"),(_n,"InterestExpenseDebt"),(_y,_aX),(_y,"FinanceCosts")],[(_n,"DebtCurrent"),(_n,"LongTermDebtCurrent"),(_n,"ShortTermBorrowings"),(_y,"CurrentBorrowingsAndCurrentPortionOfNoncurrentBorrowings"),(_y,"ShorttermBorrowings")],[(_n,"LongTermDebtNoncurrent"),(_y,"LongtermBorrowings"),*((_n,t)for t in("ConvertibleDebtNoncurrent","ConvertibleNotesPayable","ConvertibleDebt","SeniorNotes","NotesPayable","LongTermDebtAndCapitalLeaseObligations"))],[(_n,"LongTermDebt")]
ltd_resolve=lambda noncurrent,total,std:noncurrent if noncurrent is not None else None if total is None else max(0.,total-(std or 0.))
STI_TAGS,RCF_TAGS,GW_TAGS,TA_TAGS=[(_n,"ShortTermInvestments"),(_n,"MarketableSecuritiesCurrent"),(_n,"AvailableForSaleSecuritiesDebtSecuritiesCurrent")],[(_n,"LineOfCreditFacilityRemainingBorrowingCapacity")],[(_n,"Goodwill"),(_y,"Goodwill")],[(_n,"Assets"),(_y,"Assets")]
SBC_TAGS,AMORT_TAGS=[(_n,"ShareBasedCompensation"),(_n,"AllocatedShareBasedCompensationExpense"),(_y,"AdjustmentsForSharebasedPayments")],[(_n,"AmortizationOfIntangibleAssets"),(_n,"AdjustmentForAmortization"),(_n,"AmortizationOfAcquiredIntangibleAssets"),(_y,"AmortisationIntangibleAssets")]
DA_TAGS=[(_n,"DepreciationDepletionAndAmortization"),(_n,"DepreciationAndAmortization"),(_n,"DepreciationAmortizationAndAccretionNet"),(_y,"DepreciationAndAmortisationExpense"),*AMORT_TAGS]
DR_TAGS,EQ_TAGS,INTANG_TAGS=[(_n,_aP),(_n,"ContractWithCustomerLiabilityCurrent"),(_n,_aY),(_n,"DeferredRevenueCurrent"),(_y,"ContractLiabilities")],[(_n,"StockholdersEquity"),(_y,"EquityAttributableToOwnersOfParent"),(_y,"Equity")],[(_n,"IntangibleAssetsNetExcludingGoodwill"),(_n,"FiniteLivedIntangibleAssetsNet"),(_y,"IntangibleAssetsOtherThanGoodwill")]
_ug=lambda*ts:[(_n,t)for t in ts]
DR_SPLIT=[_ug(_aP+s,_aY+s)for s in("Current","Noncurrent")]+[_ug(t)for t in("CustomerDepositsCurrent","CustomerAdvancesCurrent","CustomerDepositsNoncurrent")]
NI_DISC_TAGS,NI_CONT_TAGS,CFO_DISC_TAGS,FV_GAIN_TAGS,SPLIT_TAGS=_ug("IncomeLossFromDiscontinuedOperationsNetOfTaxAttributableToReportingEntity","IncomeLossFromDiscontinuedOperationsNetOfTax"),_ug("IncomeLossFromContinuingOperations"),_ug("CashProvidedByUsedInOperatingActivitiesDiscontinuedOperations"),_ug("EquitySecuritiesFvNiUnrealizedGainLoss","GainLossOnInvestments"),_ug("WeightedAverageNumberOfSharesOutstandingBasic","CommonStockSharesOutstanding","StockholdersEquityNoteStockSplitConversionRatio1")
FL_TAGS=[(_n,"FinanceLeasePrincipalPayments"),(_y,"PaymentsOfLeaseLiabilitiesClassifiedAsFinancingActivities")]
II_TAGS=[(_n,"InvestmentIncomeInterest"),(_n,"InterestIncomeOther"),(_n,"InterestAndDividendIncomeOperating"),(_n,"InvestmentIncomeInterestAndDividend"),(_y,"FinanceIncome"),(_y,"InterestRevenueCalculatedUsingEffectiveInterestMethod")]
QUALITY_TAGS=tuple(REVENUE_TAGS+GROSS_TAGS+NI_TAGS+[ACQUIREE_TAG,*ACQ_SPEND_TAGS]+OI_TAGS+CFO_TAGS+CAPEX_TAGS+CASH_TAGS+AR_TAGS+INV_TAGS+IE_TAGS+STD_TAGS+LTD_TAGS+LTD_TOTAL_TAGS+STI_TAGS+RCF_TAGS+GW_TAGS+TA_TAGS+SBC_TAGS+DA_TAGS+DR_TAGS+EQ_TAGS+INTANG_TAGS+sum(DR_SPLIT,[])+NI_DISC_TAGS+NI_CONT_TAGS+CFO_DISC_TAGS+FV_GAIN_TAGS+RPO_TAGS+FL_TAGS+II_TAGS)
PIT_CONCEPTS=frozenset([(_n,t)for t in"CostOfGoodsAndServicesSold CostOfRevenue GoodwillImpairmentLoss IncomeLossFromContinuingOperationsBeforeIncomeTaxesExtraordinaryItemsNoncontrollingInterest IncomeTaxExpenseBenefit Liabilities PaymentsForCapitalImprovements PaymentsForRepurchaseOfCommonStock PaymentsOfDividends PaymentsOfDividendsCommonStock PaymentsToAcquireOtherPropertyPlantAndEquipment PaymentsToAcquireProductiveAssets ProfitLoss ResearchAndDevelopmentExpense ResearchAndDevelopmentExpenseExcludingAcquiredInProcessCost StockholdersEquityIncludingPortionAttributableToNoncontrollingInterest WeightedAverageNumberOfDilutedSharesOutstanding".split()]+[(_y,t)for t in"Borrowings CashFlowsFromUsedInOperatingActivitiesContinuingOperations CostOfSales CurrentTradeReceivables DividendsPaidClassifiedAsFinancingActivities ExpenseFromSharebasedPaymentTransactionsWithEmployees IncomeTaxExpenseContinuingOperations IssuedCapital Liabilities NoncurrentPortionOfNoncurrentBondsIssued NoncurrentPortionOfNoncurrentLoansReceived NoncurrentPortionOfNoncurrentNotesAndDebenturesIssued PaymentsToAcquireOrRedeemEntitysShares ProfitLossAttributableToOwnersOfParent ProfitLossBeforeTax PurchaseOfPropertyPlantAndEquipment WeightedAverageShares".split()]+[("dei",t)for t in"EntityCommonStockSharesOutstanding EntityPublicFloat".split()]+list(QUALITY_TAGS)+SPLIT_TAGS)
GROWTH_FLOOR,GROWTH_CAP,YOY_FAULT,MAX_ANCHOR_DAYS,QUARTERS,QUARTER_GAP_DAYS,Q4_NEIGHBOUR_BOUNDS=-.5,1.,3.,200,4,(76,106),(.5,2.)
CURRENCY,SHA256_RE,BASIS_KEYS,FACT_KEYS,_num=re.compile(r"^[A-Z]{3}$"),re.compile(r"^[0-9a-f]{64}$"),frozenset((_aD,"yoy",_aG,_at,_K18,_aw)),frozenset((_u,_l,_x,_v,_O)),finite_float
_day=lambda value:d if(d:=parse_iso_day(value))is not None and 1990<=d.year<=2100 else None
def quarters_of(series,latest_end):
 g=lambda v:v if _C(v,str)else getattr(v,"isoformat",lambda:None)();d={t[:10]:h for k,v in series.items()if _C(t:=g(k),str)and _day(t[:10])is not None and(h:=_num(v))is not None};c=t[:10]if _C(t:=g(latest_end),str)else None
 if _day(c)is None or c not in d:return None
 f=sorted(e for e in d if e<=c)[-QUARTERS:]
 if len(f)!=QUARTERS or f[-1]!=c or any(not QUARTER_GAP_DAYS[0]<=(_day(b)-_day(a)).days<=QUARTER_GAP_DAYS[1]for a,b in zip(f,f[1:])):return None
 return[{_l:e,_K14:d[e]}for e in f]
_middle=lambda values:(lambda s,n:s[(n-1)//2]if n%2 else(s[n//2-1]+s[n//2])/2)(sorted(values),len(values))
def _e(raw,anchor,*,exact_keys):
 if not _C(raw,list)or len(raw)!=QUARTERS or any(not _C(a,Mapping)or exact_keys and set(a.keys())!={_l,_K14}or _day(a.get(_l))is None or(f:=_num(a.get(_K14)))is None or f<=0 for a in raw):return None
 c=[{_l:e[_l],_K14:_num(e[_K14])}for e in raw];d=[_day(q[_l])for q in c];return c if d[-1]==anchor and all(QUARTER_GAP_DAYS[0]<=(b-a).days<=QUARTER_GAP_DAYS[1]for a,b in zip(d,d[1:]))else None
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
build=lambda fund,report_day,basis=None:validate_basis(basis if basis is not None else(fund or{}).get("revenue_trend_basis"),report_day)
LEAD_GRAPH_REL,LINK_HALF_DAYS,LINK_OFF_DAYS=Path("config")/"supply-chain-lead-graph-v1.json",400,550
def link_life(link,day):
 """Share of its weight that a supply-chain link still passes on: nothing without a document, half when its last check is old, then nothing."""
 checked,today=parse_iso_day(link.get("checked")or link.get("verified_asof")),parse_iso_day(day)
 if link.get("status")=="UNSUPPORTED"or checked is None or today is None:return 0.
 age=(today-checked).days;return 1. if age<=LINK_HALF_DAYS else .5 if age<=LINK_OFF_DAYS else 0.
POOL_REL,LAYERS_REL=Path(_aq)/"cache"/"active_pool.json",Path("config")/"bottleneck-layers-v3.json"
_rj=lambda path,default=None:try_do(lambda:json.loads(Path(path).read_text(_A)),lambda:default,(OSError,ValueError))
load=lambda root:a if _C(a:=_rj(Path(root)/POOL_REL),dict)and _C(a.get(_aa),list)and a[_aa]else None
_j=lambda root,layers_path=None:_rj(layers_path or Path(root)/LAYERS_REL,{_ad:[]})
symbols=lambda root,layers_path=None:list(dict.fromkeys(str(c[_B]).strip().upper()for b in _j(root,layers_path).get(_ad,[])for c in b.get(_T,[])))if(a:=load(root))is None else[str(m[_B]).upper()for m in sorted(a[_aa],key=lambda m:m.get("rank")or 9999)]
layers_doc=lambda root,layers_path=None:apply_pool(root,_j(root,layers_path))
def apply_pool(root,static):
 if(j:=load(root))is None:return static
 h={str(c[_B]).upper():(g,c)for g in static.get(_ad,[])for c in g.get(_T,[])};e,a={},sorted(j[_aa],key=lambda m:m.get("rank")or 9999);d={str(m[_B]).upper()for m in a}
 for n in j.get(_aV)or():
  f=str(n.get(_B)or"").upper()
  if f and f not in d and len(a)<60:a.append(n);d.add(f)
 for b in a:
  l=str(b[_B]).upper()
  if l in h:g,o=h[l];i=g["id"];e.setdefault(i,{**{k:v for k,v in g.items()if k!=_T},_aJ:b.get("industry")or g.get(_aJ)or _bg,_be:1,_T:[]})[_T].append(o)
  else:i=f"sic-{b['sic']}"if b.get("sic")else str(b.get("industry")or"sic-other");e.setdefault(i,{"id":i,_aJ:b.get("industry")or _bg,"chain":"pool",_be:1,"leopold_constraint":"","leopold_constraint_zh":"","filing_terms":[],_T:[]})[_T].append({_B:l,_ap:"dynamic pool member","role_zh":"動態觀察池成員","source_url":None,"source_date":None})
 return{**{k:v for k,v in static.items()if k!=_ad},_ad:list(e.values())}
def evicted(root,today):
 a=load(root);d,c=int((a or{}).get("evicted_keep_days")or 14),{}
 for b in(a or{}).get("evicted",[]):
  with suppress(KeyError,ValueError,TypeError):
   if today-date.fromisoformat(b["evicted_on"])<=timedelta(days=d):c[str(b[_B]).upper()]=b
 return c
global_symbols=lambda root:[s for s in symbols(root)if"."in s]if(pool:=load(root))is None else list(dict.fromkeys(s for s in[str(m[_B]).upper()for m in sorted(pool[_aa],key=lambda m:m.get("rank")or 9999)]+[str(r.get(_B)).upper()for r in pool.get(_aZ)or()if _C(r,dict)]+[str(s).upper()for s in pool.get(_a4,[])]+[str(s).upper()for s in pool.get(_aE,[])]if"."in s))
@functools.cache
def _markets():
 b,a={m["suffix"]:m for m in read_json(Path(__file__).resolve().parents[1]/"config"/"markets-v1.json")["markets"]},{}
 for m in b.values():
  for v in m[_aK]:
   if a.setdefault(v,m[_aW])!=m[_aW]:raise ValueError(f"MARKETS_DUPLICATE_VENUE:{v}")
 return b
_f=lambda m:{**m,_aK:list(m[_aK])}
def markets_registry():return{k:_f(m)for k,m in _markets().items()}
_g=frozenset("ABCUWRK")
def market_record(symbol):b,up=_markets(),str(symbol).strip().upper();a=""if"."not in up else".SS"if(s:="."+up.rsplit(".",1)[1])==".SH"else s;m=b.get(a)or(b[""]if len(a)==2 and a[1]in _g else None);return None if m is None else _f(m)
def derive_ytd_gap_candidates(series,six_m,nine_m,annual,conflicted,unit):
 m,o={},_day_ord;qs=[(o(q[_u]),o(q[_l]),q)for q in sorted((q for q in series.values()if not q.get(_N)),key=lambda q:q[_u])]
 for g in sorted([*six_m.values(),*nine_m.values(),*annual],key=lambda r:(r[_x],r[_l])):
  lo,hi=o(g[_u]),o(g[_l]);c=[q for a,b,q in qs if a>=lo-5 and b<=hi+5];h=list(zip([lo]+[o(q[_l])+1 for q in c],[o(q[_u])for q in c]+[hi+1]));f=[(a,b-1)for a,b in h if b-a>5]
  if g[_l]in conflicted or any(q[_l]in conflicted for q in c)or any(b-a<-5 for a,b in h)or len(c)!=round((hi-lo)/91.3)-1 or len(f)!=1 or not 80<=f[0][1]-f[0][0]<=119:continue
  i,e=(date.fromordinal(d).isoformat()for d in f[0]);j=g[_v]-sum(q[_v]for q in c);p=[r[_v]for k,r in series.items()if 65<=abs(o(k)-f[0][1])<=125 and r[_v]>0]
  if j<=0 or e in conflicted or e in series or any(not.5*nb<=j<=2*nb for nb in p):continue
  n=[g,*c];l={**g,_u:i,_l:e,_v:j,_O:unit,_N:"ytd_minus_quarters",_x:max(op[_x]for op in n),_K18:[fact_operand(op,unit)for op in n]}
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
 """The time of the last good pool when it is late, else None. An hourly run without new closes rewrites the same session: a new file, an old list."""
 d=doc if _C(doc,dict)else{};p=parse_utc_iso(str(d.get(_aC)or''));a=parse_iso_day(d.get('asof'))
 if p is None or not timedelta(0)<=now-p<=timedelta(hours=h):return str(d.get(_aC)or d.get('asof')or f'{now:%Y-%m-%d}')[:16]
 return f'{a}T21:00'if a and(now.date()-a).days>6 else None # Thursday to Wednesday morning, a holiday on Friday included, is 6 days
def price_target_symbols(root,layers_path=None):
 r,o=Path(root),list(symbols(root,layers_path))
 for g in _j(r,layers_path).get(_ad)or():
  for c in g.get(_T)or():
   if _C(c,Mapping)and(s:=str(c.get(_B)or"").strip().upper()):o.append(s)
 if _C(p:=_rj(r/POOL_REL),dict):
  for k in _aa,"global_top20",_aZ,"bottleneck_watchlist",_aV,"evicted",_a4,_aE:
   for it in p.get(k)or():
    if s:=str((it.get(_B)if _C(it,Mapping)else it)or"").strip().upper():o.append(s)
 for rel in"data/v342-sec-core/output/v342-sec-growth-report.json","data/v342-sec-growth/v342-sec-growth-report.json","data/cache/v342_sec_growth_latest.json":
  d=_rj(r/rel);d=d["payload"]if _C(d,dict)and _C(d.get("payload"),dict)else d
  if _C(d,dict):
   for k in"ranks","universe":
    for it in d.get(k)or():
     if _C(it,Mapping)and(s:=str(it.get(_aN)or it.get(_B)or"").strip().upper()):o.append(s)
 return list(dict.fromkeys(o))
_S1_PORTS,_S1_LOCK,_S1_MEMO,_S1_SPAWNED,_S1_DEC_MEMO,_S1_DB,_S1_SPENT,_S1_BAD=(9931,9932,10615,8781,11434),threading.Lock(),{},{},{},[None,None],[0.],set()
_LOOPBACK_OPENER=urllib.request.build_opener(urllib.request.ProxyHandler({}),NoRedirectHandler())
def _loopback_base(raw):
 if not(s:=str(raw or"").strip().rstrip("/")):return None
 p=urlsplit(s);h=(p.hostname or"").lower()
 if p.scheme!="http"or h not in(_ai,"localhost","::1")or p.username is not None or p.password is not None or p.query or p.fragment:return None
 pt=try_call(lambda:p.port);return(f"http://[::1]:{pt}"if h=="::1"else f"http://127.0.0.1:{pt}")if pt and 1024<=pt<=65535 and p.path in("","/v1")else None
def hardware_profile(target_path=None):
 ram,free=8.,0.
 if os.name=="nt":
  class _MS(ctypes.Structure):_fields_=[("dwLength",ctypes.c_ulong),("dwMemoryLoad",ctypes.c_ulong),*((k,ctypes.c_ulonglong)for k in("ullTotalPhys","ullAvailPhys","ullTotalPageFile","ullAvailPageFile","ullTotalVirtual","ullAvailVirtual","sullAvailExtendedVirtual"))]
  ms=_MS();ms.dwLength=ctypes.sizeof(_MS)
  if try_call(lambda:ctypes.windll.kernel32.GlobalMemoryStatusEx(ctypes.byref(ms)),0):ram,free=(round(v/1024**3,2)for v in(ms.ullTotalPhys,ms.ullAvailPhys))
 elif Path(_a7).is_file()and(m:=re.search(r"MemTotal:\s*(\d+)\s*kB",try_call(lambda:Path(_a7).read_text("ascii","ignore"),""))):ram=round(int(m.group(1))/1024**2,2)
 dp=Path(target_path or Path.cwd()).resolve();du=try_call(lambda:shutil.disk_usage(dp if dp.exists()else dp.anchor or"."));return{"os":platform.system()or os.name,"arch":platform.machine()or"UNKNOWN",_aF:int(os.cpu_count()or 1),_an:ram,"free_ram_gb":free,"free_disk_gb":round(du.free/1024**3,2)if du else 0.,"recommended_tier":_aS if ram>=14. else _a0 if ram>=7. else _aU if ram>=5. else _R}
def _probe_s1_base(base,timeout=.75):
 if not(b:=_loopback_base(base)):return None
 pt=int(b.rsplit(":",1)[1]);host="::1"if"[::1]"in b else _ai
 try:
  with socket.create_connection((host,pt),timeout=.25):pass
 except OSError:return None
 raw=try_call(lambda:within(_LOOPBACK_OPENER.open(urllib.request.Request(f"{b}/v1/models",headers={_aL:_ag}),timeout=timeout),lambda r:read_bounded_stream(r,262144)));doc=try_call(lambda:json.loads(raw.decode()),{})if raw else{};ids=[str(it["id"])for it in doc.get(_aq)or()if _C(it,Mapping)and it.get("id")]
 if not ids:
  hr=try_call(lambda:within(_LOOPBACK_OPENER.open(urllib.request.Request(f"{b}/health"),timeout=timeout),lambda r:read_bounded_stream(r,65536)if r.status==200 else None))
  if not hr:return None
  ids=[str(try_call(lambda:json.loads(hr.decode()),{}).get(_S)or f"systemone-{pt}")]
 low=" ".join(ids).lower();vl=any(t in low for t in("piccolo","vl","vision"))or b==_loopback_base(os.getenv("II_SYSTEM_ONE_VL_URL"));mid=next((x for x in ids if any(t in x.lower()for t in(("piccolo","vl")if vl else("nemotron","decision","jev")))),ids[0]);return{_J:b,"port":pt,_S:mid,"models":ids,_ap:_z if vl else _G,"supports_vision":vl}
def _disk_s1_installs():
 la=os.getenv("LOCALAPPDATA","").strip();rs,o=[],[None]*5;G=_aO
 if la:rs.append(Path(la)/_aQ)
 rs.append(Path("D:/LLM"))
 for r in rs:
  if not try_call(r.is_dir,False):continue
  for i,cs in(1,("llama-cpu/llama-server.exe","llama-cpu/llama-server","Engines/llama-cpu/llama-server.exe","Engines/llama_cpu/llama-server.exe")),(0,(f"nemotron/{G}.gguf",f"Models/{G}/{G}.gguf",f"Models/{G}.gguf",f"{G}.gguf")),(2,("piccolo_vl/piccolo_vl_server.py","Engines/piccolo_vl/piccolo_vl_server.py")),(3,("piccolo_vl/.venv/Scripts/python.exe","piccolo_vl/.venv/bin/python","Engines/piccolo_vl/.venv/Scripts/python.exe","Engines/piccolo_vl/.venv/bin/python")):
   for c in cs:
    if o[i]is None and try_call((r/c).is_file,False):o[i]=str(r/c)
  for c in"Piccolo-4B-VL","Models/Piccolo-4B-VL":
   if o[4]is None and try_call((r/c/_S).is_dir,False):o[4]=str(r/c)
 return dict(zip((_az,_aA,_au,_av,_as),o))
def detect_system_one(root=None,*,force_refresh=False):
 ek=os.getenv("B33_NO_MODEL",""),os.getenv("B37_OFFLINE_NO_NETWORK",""),os.getenv("II_SYSTEM_ONE_URL",""),os.getenv("II_SYSTEM_ONE_VL_URL",""),os.getenv("II_SYSTEM_ONE_URLS",""),os.getenv("II_S1_CACHE_ONLY");tm=time.monotonic()
 with _S1_LOCK:
  if not force_refresh and(hit:=_S1_MEMO.get(ek))is not None and tm-hit[0]<15.:return dict(hit[1])
 hw,inst=hardware_profile(root),_disk_s1_installs()
 if"1"in(ek[0],ek[1],ek[5])or hw[_an]<5.:res={_am:False,_E:_R,_aM:"DISABLED_BY_ENV_OR_RAM",_G:None,_z:None,"engines":[],_ay:inst,_aH:hw}
 else:
  cs=[]
  for u in ek[2],ek[3],*ek[4].split(","),*(f"http://127.0.0.1:{p}"for p in _S1_PORTS),*(v[_J]for v in _S1_SPAWNED.values()):
   if(b:=_loopback_base(u))and b not in cs and b not in _S1_BAD:cs.append(b)
  with ThreadPoolExecutor(max_workers=8)as ex:es=[x for x in ex.map(lambda b:try_call(lambda:_probe_s1_base(b)),cs)if x is not None]
  es=[e for i,e in enumerate(es)if e[_S]not in[x[_S]for x in es[:i]]]  # one model behind two ports is not a consensus
  re0=next((e for e in es if e[_J]==_loopback_base(ek[2])),None)or next((e for e in es if e[_ap]==_G),None);ve0=next((e for e in es if e[_J]==_loopback_base(ek[3])),None)or next((e for e in es if e[_ap]==_z),None);md=("multi_complementary"if len(es)>2 else _aS if len(es)>1 else next((v for t,v in(("nemotron",_a0),("piccolo",_aU))if t in es[0][_S].lower()),"single_"+es[0][_ap]))if es else _R;res={_am:bool(re0 or ve0),_E:md,_G:re0,_z:ve0,"engines":es,_ay:inst,_aH:hw}
 with _S1_LOCK:_S1_MEMO[ek]=tm,res
 return dict(res)
def shutdown_spawned_system_one():
 with _S1_LOCK:its=list(_S1_SPAWNED.values());_S1_SPAWNED.clear();_S1_MEMO.clear();_S1_DEC_MEMO.clear();_s1_db_close()
 for inf in its:
  if(pr:=inf.get("proc"))is not None and pr.poll()is None:
   try:pr.terminate();pr.wait(timeout=5)
   except subprocess.TimeoutExpired:
    if hasattr(pr,"kill"):
     with suppress(OSError,subprocess.TimeoutExpired):pr.kill();pr.wait(timeout=2)
   except OSError:pass
  if cp0:=inf.get(_aI):
   with suppress(OSError):Path(cp0).unlink(missing_ok=True)
atexit.register(shutdown_spawned_system_one)
def _free_loopback_port():
 with socket.socket(socket.AF_INET,socket.SOCK_STREAM)as s:s.bind((_ai,0));return int(s.getsockname()[1])
def ensure_system_one_live(role="any",*,root=None,allow_spawn=False,wait_seconds=90.):
 det=detect_system_one(root,force_refresh=allow_spawn)
 if not allow_spawn or det.get(_aM):return det
 inst,hw,spw=det[_ay],det[_aH],False;own=lambda p:bool(p and(la:=os.getenv("LOCALAPPDATA","").strip())and try_call(lambda:Path(p).resolve().is_relative_to((Path(la)/_aQ).resolve()),False))
 if role in("any",_G)and det[_G]is None and hw[_an]>=7. and own(inst[_aA])and inst[_az]and _G not in _S1_SPAWNED:
  pt=_free_loopback_port();pr=try_call(lambda:subprocess.Popen([inst[_aA],"-m",inst[_az],"--host",_ai,"--port",str(pt),"-ngl","0","-c","4096","-b","2048","-ub","2048","-t",str(max(1,min(4,hw[_aF]//2 or 1))),"--alias",_aO],stdin=subprocess.DEVNULL,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL,env={**os.environ,_aR:""},creationflags=getattr(subprocess,"BELOW_NORMAL_PRIORITY_CLASS",0)))
  if pr is not None:
   with _S1_LOCK:_S1_SPAWNED[_G]={"proc":pr,_J:f"http://127.0.0.1:{pt}",_aI:None}
   spw=True
 if role in("any",_z)and det[_z]is None and hw[_an]>=5. and own(inst[_au])and own(inst[_av])and own(inst[_as])and _z not in _S1_SPAWNED:
  pt=_free_loopback_port();md=Path(inst[_as]);fd,cp0=tempfile.mkstemp(prefix="ii_piccolo_cfg_",suffix=".json");os.close(fd);Path(cp0).write_text(compact_json({"host":_ai,"port":pt,"dtype":"bfloat16","model_dir":str(md/_S),"ocr_det":str(md/"ocr_det"),"ocr_rec":str(md/"ocr_rec")}),_A);pr=try_call(lambda:subprocess.Popen([inst[_av],"-B",inst[_au]],stdin=subprocess.DEVNULL,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL,env={**os.environ,_aR:"","HF_HUB_OFFLINE":"1","OMP_NUM_THREADS":str(max(1,min(6,hw[_aF]//2 or 1))),"PYTHONDONTWRITEBYTECODE":"1","PICCOLO_CONFIG":cp0}))
  if pr is not None:
   with _S1_LOCK:_S1_SPAWNED[_z]={"proc":pr,_J:f"http://127.0.0.1:{pt}",_aI:cp0}
   spw=True
  else:
   with suppress(OSError):Path(cp0).unlink(missing_ok=True)
 if spw:
  dl=time.monotonic()+wait_seconds
  while time.monotonic()<dl:
   with _S1_LOCK:sp_vals=list(_S1_SPAWNED.values())
   if sp_vals and all((p:=v.get("proc"))is not None and p.poll()is not None for v in sp_vals):break
   det=detect_system_one(root,force_refresh=True)
   if role==_G and det[_G]or role==_z and det[_z]or role=="any"and(det[_G]or det[_z])and all(_probe_s1_base(v[_J])is not None for v in sp_vals):break
   time.sleep(.5)
 return detect_system_one(root,force_refresh=True)if spw else det
def _s1_cache_db(root,fn,heal=False):
 if os.getenv("II_FAST_CACHE_DISABLE")=="1":return None
 fc,la=os.getenv("II_FAST_CACHE_DIR","").strip(),os.getenv("LOCALAPPDATA","").strip();d=Path(fc)if fc else Path(la)/"InvestorIntelligence/Cache"if la else None
 if d is None:return None
 if root is not None and(rr:=try_call(lambda:Path(root).resolve()))is not None and(dr:=try_call(d.resolve))is not None and(dr==rr or rr in dr.parents):return None
 try:
  assert_no_reparse(d,check_file=False);d.mkdir(parents=True,exist_ok=True);dbp=d/"system_one_cache.sqlite";assert_no_reparse(dbp,check_file=False)
  with _S1_LOCK:
   if heal:_s1_db_close();[Path(f"{dbp}{x}").unlink(True)for x in("","-wal","-shm")]
   if _S1_DB[0]!=str(dbp):_s1_db_close();c=sqlite3.connect(str(dbp),timeout=5.,check_same_thread=False);_S1_DB[:]=[str(dbp),c];c.executescript("PRAGMA journal_mode=WAL;PRAGMA synchronous=NORMAL;PRAGMA busy_timeout=5000;CREATE TABLE IF NOT EXISTS s1_decisions (k TEXT PRIMARY KEY, mode TEXT NOT NULL, val TEXT NOT NULL, ts INTEGER NOT NULL);CREATE TABLE IF NOT EXISTS s1_questions (k TEXT PRIMARY KEY, kind TEXT NOT NULL, version INTEGER NOT NULL, state TEXT NOT NULL, priority INTEGER NOT NULL, added INTEGER NOT NULL, seen INTEGER NOT NULL, status TEXT NOT NULL DEFAULT 'WAIT', answer TEXT, answers TEXT NOT NULL DEFAULT '{}', tries INTEGER NOT NULL DEFAULT 0, retry_at INTEGER NOT NULL DEFAULT 0, done INTEGER)")
   return fn(_S1_DB[1])
 # rebuild once if corrupt, not locked
 except Exception as e:_s1_db_close();return _s1_cache_db(root,fn,True)if type(e)is sqlite3.DatabaseError and not heal else None
def _s1_db_close():
 with suppress(Exception):_S1_DB[1].close()
 _S1_DB[:]=[None,None]
def _norm_simplex(probs,keys):
 raw=[finite_float(probs.get(k))if _C(probs,Mapping)else None for k in keys]
 if any(v is None or v<-1e-6 for v in raw):return None
 pos=[max(0.,float(v))for v in raw];s=sum(pos);return{k:round(v/s,6)for k,v in zip(keys,pos)}if.98<=s<=1.02 and s>0. else None
def _normalize_s1_questions(questions,instructions=""):
 out,meta,pre={},{},str(instructions or"").strip()
 for qid,q in questions.items()if _C(questions,Mapping)else():
  if not _C(q,Mapping):continue
  qt,qq=str(q.get(_M)or _I).lower(),str(q.get(_ak)or q.get('question')or"").strip()
  if pre:qq=f"{pre} {qq}".strip()
  if qt==_P:out[qid]={_M:_P,_ak:qq};meta[qid]=_P,()
  elif qt==_ab:cr=list(q.get(_aj)or q.get("items")or());out[qid]={_M:_ab,_ak:qq,_aj:cr};meta[qid]=_ab,tuple(str(x)for x in cr)
  else:cr=q.get(_aj);cm={str(k):str(v)for k,v in cr.items()}if _C(cr,Mapping)else{str(o):str(o)for o in cr or q.get("options")or()};out[qid]={_M:_I,_ak:qq,_aj:cm};meta[qid]=_I,tuple(cm.keys())
 return out,meta
def _call_s1_engine(eng,payload,meta,*,has_images=False,timeout=15.,budget_clamped=False):
 if not(b:=_loopback_base(eng.get(_J))):return None
 body=compact_json({**payload,_S:eng[_S]}).encode();hdrs={_a8:_ag,_aL:_ag,**({"TypeSafe-Danger-Zone-Images":"true"}if has_images else{})}
 try:raw=within(_LOOPBACK_OPENER.open(urllib.request.Request(f"{b}/v1/systemone",data=body,method="POST",headers=hdrs),timeout=timeout),lambda r:read_bounded_stream(r,1048576))
 except Exception as x:
  # one timeout/connection failure (or no such endpoint) trips this engine for the whole process; vision engine: text trips only #t, images need 2 #
  if not budget_clamped and getattr(x,"code",0)in(0,404,405):
   with _S1_LOCK:_S1_BAD.add(b+"#"*(b+"#"not in _S1_BAD)if has_images else b+"#t"*bool(eng.get("supports_vision")));_S1_MEMO.clear()
  return None
 if has_images:_S1_BAD.discard(b+"#")
 doc=try_call(lambda:json.loads(raw.decode()),None)if raw else None
 if not _C(doc,Mapping)or not _C(am:=doc.get(_L),Mapping):return None
 out={}
 for qid,(qt,keys)in meta.items():
  if not _C(a:=am.get(qid),Mapping):return None
  if qt==_P:
   p=finite_float(a.get(_P))
   if p is None or not-1e-6<=p<=1.+1e-6:return None
   p=min(1.,max(0.,float(p)));cf=finite_float(a.get(_ac));out[qid]=_nl(p,cf if cf is not None and 0.<=cf<=1. else abs(2.*p-1.))
  elif qt==_I:
   pr=_norm_simplex(a.get(_K),keys)
   if pr is None or not keys:return None
   out[qid]=_ch(pr,keys)
  elif qt==_ab:
   ik=tuple(str(i)for i in range(len(keys)))
   if keys and(pr:=_norm_simplex(a.get(_K),ik))is not None:out[qid]=_sv(pr,len(keys))
   elif _C(sc:=a.get(_af),Mapping)and len(sm:={k:round(min(1.,max(0.,float(v))),6)for k in keys if(v:=finite_float(sc.get(k)))is not None})==len(keys):out[qid]=_ss(sm)
   else:return None
 return out
_ORIG_CALL_S1=_call_s1_engine
_nl=lambda p,cf:{_M:_P,_P:round(p,6),_al:p>=.5,_ac:round(cf,6)}
_ch=lambda pr,keys:{_M:_I,_I:(b:=max(keys,key=lambda k:(pr[k],-keys.index(k)))),_K:pr,_ac:pr[b]}
_sv=lambda pr,n:{_M:_ab,_ab:round(sv:=sum(i*pr[str(i)]for i in range(n)),6),"norm":round(sv/max(1,n-1),6),_K:pr,_ac:max(pr.values())}
_ss=lambda sm:{_M:_ab,_af:sm,_ac:round(sum(abs(2.*v-1.)for v in sm.values())/max(1,len(sm)),6)}
def _s1_cache_get(ck,root,mode):
 if not ck or _call_s1_engine is not _ORIG_CALL_S1 or os.getenv("II_FAST_CACHE_DISABLE")=="1":return None
 with _S1_LOCK:hit=_S1_DEC_MEMO.get(ck)
 if hit and(cd:=try_call(lambda:json.loads(hit[1]))):return{_V:"OK",_ao:True,_E:mode,_W:hit[0],_L:cd}
 row=_s1_cache_db(root,lambda c:c.execute("SELECT mode, val FROM s1_decisions WHERE k = ?",(ck,)).fetchone())
 with _S1_LOCK:
  if row and(cd:=try_call(lambda:json.loads(row[1]))):
   if len(_S1_DEC_MEMO)>=512:_S1_DEC_MEMO.clear()
   _S1_DEC_MEMO[ck]=row[0],row[1];return{_V:"OK",_ao:True,_E:mode,_W:row[0],_L:cd}
def _s1_cache_put(ck,eng,val,root):
 if not ck or _call_s1_engine is not _ORIG_CALL_S1 or os.getenv("II_FAST_CACHE_DISABLE")=="1":return
 js=compact_json(val)
 with _S1_LOCK:
  if len(_S1_DEC_MEMO)>=512:_S1_DEC_MEMO.clear()
  _S1_DEC_MEMO[ck]=eng,js
 _s1_cache_db(root,lambda c:(c.execute("INSERT OR REPLACE INTO s1_decisions (k, mode, val, ts) VALUES (?, ?, ?, ?)",(ck,eng,js,int(time.time()))),c.commit()))
def combine_system_one_answers(a_pri,a_sec,meta,weight_primary=.6):
 if a_sec is None:return a_pri
 if a_pri is None:return a_sec
 ag=lambda f:a1.get(f)is not None and a1.get(f)==a2.get(f)and a1.get("agreement")is not False;w1=min(1.,max(0.,float(weight_primary)));w2=1.-w1;out={}
 for qid,(qt,keys)in meta.items():
  a1,a2=a_pri[qid],a_sec[qid];mx=lambda ks:(lambda raw:{k:round(v/(sum(raw.values())or 1.),6)for k,v in raw.items()})({k:w1*a1[_K][k]+w2*a2[_K][k]for k in ks})
  if qt==_P:p=min(1.,max(0.,w1*a1[_P]+w2*a2[_P]));out[qid]={**_nl(p,abs(2.*p-1.)),"agreement":ag(_al)}
  elif qt==_I:out[qid]={**_ch(mx(keys),keys),"agreement":ag(_I)}
  elif _K in a1 and _K in a2:out[qid]=_sv(mx(tuple(str(i)for i in range(len(keys)))),len(keys))
  elif _af in a1 and _af in a2:out[qid]=_ss({k:round(min(1.,max(0.,w1*a1[_af][k]+w2*a2[_af][k])),6)for k in keys})
  else:out[qid]=a1
 return out
# cross_check OK requires >=2 agreeing engines
_s1_st=lambda am,x:"REVIEW_NEEDED"if x and any(v.get(_M)!=_ab and v.get("agreement")is not True for v in am.values())else"OK"
def system_one_decide(state,questions,*,instructions="",root=None,fallback=None,cross_check=False,assets=None,allow_spawn=False,timeout=15.,_det=None,_nocache=False):
 fb=lambda r="STANDALONE_FALLBACK":{_V:"FALLBACK",_E:_R,_W:_R,_aM:r,_L:fallback()if callable(fallback)else fallback or{}};nq,C=_normalize_s1_questions(questions,instructions)
 if not nq:return fb("EMPTY_QUESTIONS")
 hi=bool(assets);ck=None if _nocache or"1"in(os.getenv("B33_NO_MODEL"),os.getenv("B37_OFFLINE_NO_NETWORK"))else sha256_hex(canon_bytes({"v":2,"s":state,"q":nq,"x":bool(cross_check),**({"a":{str(k):sha256_hex(compact_json(v).encode())for k,v in assets.items()}}if hi else{})}))
 if(hit:=_s1_cache_get(ck,root,_ao))is not None:return{**hit,_V:_s1_st(hit[_L],cross_check)}
 if os.getenv("II_S1_CACHE_ONLY")=="1":return fb("CACHE_ONLY_MISS")
 # 45s image limit; 20s text budget
 if not hi and _S1_SPENT[0]>19.:return fb("BUDGET_EXHAUSTED")
 det=_det or ensure_system_one_live(_z if hi else"any",root=root,allow_spawn=allow_spawn)
 if not det[_am]:return fb(det.get(_aM)or"NO_ENGINE_ONLINE")
 if hi and det[_z]is None:return fb("NO_VISION_VL_ONLINE")
 pl,A={"state":state,"questions":nq,**({"assets":assets}if hi else{})},{}
 for e in None if hi else det[_G],det[_z],*det.get("engines",()):
  if e and e[_J]not in _S1_BAD and(e is det[_z]or e.get("supports_vision")if hi else e[_J]+"#t"not in _S1_BAD):A.setdefault(e[_J],e)
 A,t0=list(A.values()),time.monotonic();B=lambda:20.-_S1_SPENT[0]-time.monotonic()+t0
 # lone-engine cross-check caches per engine
 if cross_check and ck and len(A)==1 and(hit:=_s1_cache_get(f"{ck}|{A[0][_S]}",root,det[_E])):return{**hit,_V:_s1_st(hit[_L],1),"dual_consensus":False}
 def ask(e):t,c=(max(timeout,45.),99.)if hi else(max(timeout,25.)if cross_check and e is not A[0]else timeout,B());return _call_s1_engine(e,pl,C,has_images=hi,timeout=min(t,max(.05,c)),**{"budget_clamped":True}if not hi and c<t else{})
 if cross_check and len(A)>1:
  with ThreadPoolExecutor(max_workers=len(A))as ex:rs=[(e,a)for e,a in zip(A,ex.map(ask,A))if a is not None]
 else:
  rs=[]
  for e in A:
   if rs or not hi and B()<1.:break
   if(a:=ask(e))is not None:rs=[(e,a)]
 if not hi:_S1_SPENT[0]+=time.monotonic()-t0
 if not rs:return fb("VISION_CALL_FAILED"if hi else"BUDGET_EXHAUSTED"if _S1_SPENT[0]>19. else"ENGINE_CALL_FAILED")
 fa,n=rs[0][1],len(rs)
 for k in range(1,n):fa=combine_system_one_answers(fa,rs[k][1],C,(.6+.4*(k-1)/(n-1))/(.6+.4*k/(n-1)))
 ue="+".join(e[_S]for e,_ in rs);_s1_cache_put(ck and(ck if n>1 or not cross_check else f"{ck}|{ue}"),ue,fa,root);return{_V:_s1_st(fa,cross_check),_ao:False,_E:det[_E],_W:ue,"dual_consensus":n>1,_L:fa}
# System One questions: callers ask and get a stored answer or None; the off-slot drain asks the engines later.
S1_CONFIG=Path(__file__).resolve().parent.parent/"config"/"system-one-v1.json"
S1_QUEUE_MAX,S1_ROWS_MAX,S1_KEEP_DAYS,S1_TRIES_MAX=2000,20000,180,3
S1_SPAWN_FREE_GB=24.

@functools.lru_cache(maxsize=2)
def s1_kinds(path=S1_CONFIG):
    return read_json(Path(path),max_bytes=200000,strict_dup=True)["kinds"]

def s1_text(text,limit):
    """Plain filing text without its item heading, defined-term brackets and boilerplate; a long text keeps its start and its end."""
    text=re.sub(r"[\s\u200b]+"," ",str(text))
    text=re.sub(r"^\W*item\s*\d\.\d\d.{0,230}(?:Transfer of Listing|Sheet Arrangement|Direct Financial Obligation|Bankruptcy or Receivership|Listing Rule or Standard)\W*","",text,flags=re.I)
    text=re.split(r"(?:Cautionary (?:Note|Statement)|Forward[- ]Looking Statements)",text,flags=re.I)[0]or text
    text=re.sub(r" ?\((?:the|each|collectively|as|such|together|this|\W)[^()]{0,200}[\u201c\u201d\"][^()]{0,60}\)","",text).strip()
    head=limit*2//5
    return text if len(text)<=limit else text[:head]+" ... "+text[-(limit-head):]

def _s1_question(kind,state):
    """(kind config, trimmed state, content key), or None when the kind is unknown or switched off."""
    cfg=s1_kinds().get(kind)
    if not cfg or not cfg["enabled"]:return None
    state={k:s1_text(v,cfg["max_chars"])if _C(v,str)else v for k,v in state.items()}
    return cfg,state,sha256_hex(canon_bytes({"kind":kind,"version":cfg["version"],"state":state}))

def s1_key(kind,state):
    """Store this beside a text that is read only once; s1_answer finds the answer later without the text."""
    return(try_call(lambda:_s1_question(kind,state))or(None,)*3)[2]

def _s1_look(key,root,question=None,priority=5):
    def look(con):
        now=int(time.time())
        row=con.execute("SELECT status,answer,seen FROM s1_questions WHERE k=?",(key,)).fetchone()
        if row is None and question:
            con.execute("INSERT INTO s1_questions(k,kind,version,state,priority,added,seen)VALUES(?,?,?,?,?,?,?)",(key,*question,priority,now,now))
        elif row and now-row[2]>86400:con.execute("UPDATE s1_questions SET seen=? WHERE k=?",(now,key))
        con.commit()
        return row[1]if row and row[0]=="ACCEPTED"else None
    if"1"in(os.getenv("B33_NO_MODEL"),os.getenv("II_FAST_CACHE_DISABLE")):return None
    return try_call(lambda:_s1_cache_db(root,look))

def s1_ask(kind,state,*,priority=5,root=None):
    """The accepted answer (a label of the kind) or None. An open question is queued; lower priority numbers are asked first. Never waits for an engine, never raises."""
    question=try_call(lambda:_s1_question(kind,state))
    if question is None:return None
    cfg,state,key=question
    return _s1_look(key,root,(kind,cfg["version"],compact_json(state)),priority)

s1_answer=lambda key,*,root=None:_s1_look(key,root)

def s1_verdict(cfg,answers):
    """(status, answer) from {engine role: {label: probability}}. Two engines must agree above the threshold; one alone counts only where its own threshold is set."""
    tops={role:max(p,key=p.get)for role,p in answers.items()}
    if len(tops)==2:
        labels=set(tops.values())
        ok=len(labels)==1 and min(answers[r][t]for r,t in tops.items())>=cfg["threshold"]
    elif tops:
        (role,top),=tops.items();alone=cfg["alone"].get(role)
        if alone is None or answers[role][top]<alone:return"WAIT",None
        labels,ok={top},True
    else:return"WAIT",None
    return("ACCEPTED",labels.pop())if ok and labels!={"UNCLEAR"}else("REVIEW",None)

def _s1_prune(con):
    now=int(time.time());current={k:c["version"]for k,c in s1_kinds().items()if c["enabled"]}
    for kind,version in con.execute("SELECT DISTINCT kind,version FROM s1_questions").fetchall():
        if current.get(kind)!=version:con.execute("DELETE FROM s1_questions WHERE kind=? AND version=?",(kind,version))
    con.execute("DELETE FROM s1_questions WHERE seen<? OR status='WAIT' AND seen<?",(now-S1_KEEP_DAYS*86400,now-14*86400))
    con.execute("DELETE FROM s1_questions WHERE status='WAIT' AND k NOT IN(SELECT k FROM s1_questions WHERE status='WAIT' ORDER BY priority,added LIMIT ?)",(S1_QUEUE_MAX,))
    con.execute("DELETE FROM s1_questions WHERE k NOT IN(SELECT k FROM s1_questions ORDER BY seen DESC LIMIT ?)",(S1_ROWS_MAX,))
    con.commit()

def s1_drain(root,seconds,*,clock=time.monotonic):
    """Ask the engines the queued questions until the time is used; starts the project's own Nemotron only when no reasoner runs, and stops only that one."""
    end=clock()+seconds;out={"asked":0,"accepted":0,"review":0,"failed":0,"queue":0,"engines":{}}
    waiting="SELECT k,kind,state,answers,tries FROM s1_questions WHERE status='WAIT' AND retry_at<=? ORDER BY priority,added"
    rows=_s1_cache_db(root,lambda con:(_s1_prune(con),con.execute(waiting,(int(time.time()),)).fetchall())[1])
    if not rows:return out
    needs_reasoner=any(_G not in(try_call(lambda a=a:json.loads(a),{})or{})for*_,a,_ in rows)
    try:
        det=detect_system_one(root,force_refresh=True)
        if needs_reasoner and det[_G]is None and seconds>=360 and det[_aH].get("free_ram_gb",0.)>=S1_SPAWN_FREE_GB:det=ensure_system_one_live(_G,root=root,allow_spawn=True,wait_seconds=seconds/2)
        engines={role:det[role]for role in(_G,_z)if det.get(role)};misses={role:0 for role in engines};times={role:[]for role in engines}
        if engines:
         for key,kind,state,answers,tries in rows:
            cfg=s1_kinds()[kind];state,answers=json.loads(state),json.loads(answers);called=missed=False
            for role,engine in engines.items():
                left=end-clock()
                if role in answers or misses[role]>=2 or left<20:continue
                t=clock();called=True
                got=_call_s1_engine(engine,{"state":state,"questions":{"a":{_M:_I,_ak:cfg["instructions"],_aj:cfg["criteria"]}}},{"a":(_I,tuple(cfg["criteria"]))},timeout=min(240.,left),budget_clamped=True)
                if got:answers[role]=got["a"][_K];misses[role]=0;times[role].append(clock()-t)
                else:misses[role]+=1;missed=True
            if not called:
                if end-clock()<20 or all(m>=2 for m in misses.values()):break
                continue
            status,answer=s1_verdict(cfg,answers);out["asked"]+=1
            if status!="WAIT":out[status.lower()]+=1
            now=int(time.time());retry=0
            if status=="WAIT"and missed:
                tries+=1;retry=now+3600*2**tries;out["failed"]+=1
                if tries>=S1_TRIES_MAX:tries,retry=0,now+7*86400
            row=status,answer,compact_json(answers),tries,retry,now,key
            _s1_cache_db(root,lambda con:(con.execute("UPDATE s1_questions SET status=?,answer=?,answers=?,tries=?,retry_at=?,done=? WHERE k=?",row),con.commit()))
        out["engines"]={role:round(sorted(t)[len(t)//2],1)for role,t in times.items()if t}
    finally:
        shutdown_spawned_system_one()
    out["queue"]=_s1_cache_db(root,lambda con:con.execute("SELECT COUNT(*)FROM s1_questions WHERE status='WAIT'").fetchone()[0])or 0
    return out
# The PC runs many other programs. At normal priority a pool run of 90 s took over 10 minutes and was cut off (2026-12-23).
ABOVE_NORMAL=getattr(subprocess,'ABOVE_NORMAL_PRIORITY_CLASS',0)
def raise_priority():
 """Children do not inherit this class, so every child is started with ABOVE_NORMAL as well."""
 if os.name=='nt':
  k=ctypes.WinDLL('kernel32');k.GetCurrentProcess.restype=ctypes.c_void_p;k.SetPriorityClass(ctypes.c_void_p(k.GetCurrentProcess()),ABOVE_NORMAL)
