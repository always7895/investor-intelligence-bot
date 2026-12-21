from __future__ import annotations
_K0,_K1,_K2,_K3,_K4,_K5,_K6,_K7,_K8,_K9,_K10,_K11,_K12,_K13,_K14,_K15,_K16,_K17,_K18,_K19,_K20,_K21,_K22,_K23,_K24,_K25,_K26,_K27,_K28,_K29,_K30,_K31,_K32,_K33,_K34='end','us-gaap','start','val','ifrs-full','filed','vision_vl','utf-8','noul','type','symbol','reasoner','choice','base_url','revenue','derived','confidence','capturers','operands','members','standalone_deterministic','answers','question','probabilities','127.0.0.1','application/json','criteria','%Y-%m-%dT%H:%M:%SZ','CLEAN_COMPLETE','revenue_quarters','piccolo_server','piccolo_python','piccolo_model_dir','NVIDIA-Nemotron-3.5-Decision-8B-Q4_K_M','ContractWithCustomerLiability'
import atexit,base64,calendar,ctypes,email.utils,functools,gc,gzip,hashlib,io,ipaddress,json,math,os,platform,re,shutil,socket,sqlite3,ssl,stat,subprocess,tempfile,threading,time,urllib.error,urllib.parse,urllib.request,xml.etree.ElementTree as ET,zlib
from concurrent.futures import ThreadPoolExecutor
from contextlib import suppress
from datetime import date,datetime,timedelta,timezone
from pathlib import Path
from typing import Any,Callable,Iterable,Mapping
from urllib.parse import urlsplit
_UTC_Z_RE,_DAY_RE,_DTD_RE=re.compile(r"^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z$"),re.compile(r"^\d{4}-\d{2}-\d{2}$"),re.compile(r"<!\s*(?:DOCTYPE|ENTITY)",re.I)
_MISSING,_DAY_CACHE,_ORD_CACHE,_MAX_DAY_CACHE,NASDAQ_MAX_BYTES=object(),{},{},65536,16*1024*1024
CONTACT_RE,CONTROL_CHARS_RE,_PRINTABLE_ASCII_RE=re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$"),re.compile(r"[\x00-\x1f\x7f-\x9f]"),re.compile(r"^[\x20-\x7e]+$")
DEFAULT_PRODUCT="Investor Intelligence/2.1"
_MISSING_CONTACT_MESSAGE,_OVERRIDE_MESSAGE="SEC_CONTACT_EMAIL must be configured locally as a valid contact address","SEC_USER_AGENT must include SEC_CONTACT_EMAIL"
_CONTROL_MESSAGE,_PRODUCT_MESSAGE,_UNADMITTED_MESSAGE="SEC contact or User-Agent must not contain control characters","product label must be a non-empty visible label","SEC_IDENTITY_HEADERS_UNADMITTED"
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
 if not CONTACT_RE.fullmatch(b):raise SecContactError(_MISSING_CONTACT_MESSAGE)
 if _a(product)or not(e:=product.strip()):raise SecContactError(_PRODUCT_MESSAGE)
 a=os.getenv("SEC_USER_AGENT",None)
 if a is not None and _a(a):raise SecContactError(_CONTROL_MESSAGE)
 d=f"{e} {b}"if a is None else a.strip()
 if _a(d):raise SecContactError(_CONTROL_MESSAGE)
 if b not in d:raise SecContactError(_OVERRIDE_MESSAGE)
 if not _c(b)or not _c(d):raise SecContactError(_UNADMITTED_MESSAGE)
 return{"User-Agent":d,"From":b}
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
rjson=lambda path,enc=_K7:json.loads(Path(path).read_text(encoding=enc))
compact_json=lambda val,*,allow_nan=False,ensure_ascii=False:json.dumps(val,ensure_ascii=ensure_ascii,separators=(",",":"),allow_nan=allow_nan)
utc_now=lambda*,floor_sec=False:datetime.now(timezone.utc).replace(microsecond=0)if floor_sec else datetime.now(timezone.utc)
utc_iso=lambda dt=None:(dt or utc_now()).astimezone(timezone.utc).replace(microsecond=0).strftime(_K27)
def parse_utc_iso(raw,*,strict_z=False):
 if not isinstance(raw,str)or not(s:=raw if strict_z else raw.strip())or(strict_z and not _UTC_Z_RE.fullmatch(s)):return None
 try:dt=datetime.strptime(s,_K27).replace(tzinfo=timezone.utc)if strict_z else datetime.fromisoformat(s.replace("Z","+00:00").replace("z","+00:00"))
 except ValueError:return None
 dt=dt.replace(tzinfo=timezone.utc)if dt.tzinfo is None else dt.astimezone(timezone.utc);return dt if(not strict_z or utc_iso(dt)==s)else None
def parse_utc_flex(raw):
 if(dt:=parse_utc_iso(raw))is not None or not isinstance(raw,str)or not raw.strip():return dt
 with suppress(TypeError,ValueError,IndexError):
  dt=email.utils.parsedate_to_datetime(raw.strip());return(dt.replace(tzinfo=timezone.utc)if dt.tzinfo is None else dt.astimezone(timezone.utc))if dt else None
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
 o=(date(int(val[:4]),int(val[5:7]),int(val[8:10]))if isinstance(val,str)and len(val)==10 and val[4]=="-"and val[7]=="-"else date.fromisoformat(val)).toordinal()
 if len(_ORD_CACHE)>=_MAX_DAY_CACHE:_ORD_CACHE.clear()
 _ORD_CACHE[val]=o;return o
parse_iso_day=lambda val,_get=_DAY_CACHE.get:None if not isinstance(val,str)else(_cache_day(val)if(dt:=_get(val,_MISSING))is _MISSING else dt)
_day_ord=lambda val,_get=_ORD_CACHE.get:o if(o:=_get(val))is not None else _k(val)
canonical_day=lambda val:parse_iso_day(val)is not None
def finite_float(val,*,allow_str=False):
 tv=type(val)
 if tv is float:return val if math.isfinite(val)else None
 if tv is int:return float(val)
 if val is None or isinstance(val,bool)or(not allow_str and not isinstance(val,(int,float))):return None
 try:return x if math.isfinite(x:=float(val))else None
 except(TypeError,ValueError,OverflowError):return None
def pos_float(val,*,allow_str=False):
 tv=type(val)
 if tv is float:return val if val>0.0 and math.isfinite(val)else None
 if tv is int:return float(val)if val>0 else None
 return x if(x:=finite_float(val,allow_str=allow_str))is not None and x>0.0 else None
def is_synthetic_full_gm(gp_val,rev_val,has_cost):
 if has_cost:return False
 r,g=finite_float(rev_val),finite_float(gp_val);return r is not None and r>0.0 and g is not None and(g/r)>=0.985
canon_bytes=lambda val,*,ensure_ascii=False,indent=None,newline=False,allow_nan=False:(json.dumps(val,ensure_ascii=ensure_ascii,sort_keys=True,separators=None if indent is not None else(",",":"),indent=indent,allow_nan=allow_nan)+("\n"if newline else "")).encode(_K7)
sha256_hex=lambda raw:hashlib.sha256(raw if isinstance(raw,(bytes,bytearray))else str(raw).encode(_K7)).hexdigest()
_d=frozenset(("CON","PRN","AUX","NUL",*(f"COM{i}" for i in range(1,10)),*(f"LPT{i}" for i in range(1,10))))
bar_cache_name=lambda sym:f"_{sym}.json"if str(sym).upper().split(".",1)[0]in _d else f"{sym}.json"
bar_cache_sym=lambda name:(a[1:]if a.startswith("_")and a[1:].upper().split(".",1)[0]in _d else a)if(a:=name[:-5]if name.endswith(".json")else "")else ""
def assert_no_reparse(path,*,check_file=True,err="UNSAFE_PATH"):
 a=getattr(stat,"FILE_ATTRIBUTE_REPARSE_POINT",0)
 for c in reversed((path.absolute(),*path.absolute().parents)):
  with suppress(FileNotFoundError):
   b=c.lstat();req(not(stat.S_ISLNK(b.st_mode)or(getattr(b,"st_file_attributes",0)&a)),err)
 req(not(check_file and path.exists()and not path.is_file()),err)
def assert_inside(root,target,*,err="OFFSLOT_PATH_OUTSIDE_ROOT"):
 r,t=Path(root).resolve(),Path(target).resolve();req(t==r or r in t.parents,err);return t
def _no_dup_pairs(pairs):
 a={}
 for k,v in pairs:
  req(k not in a,f"DUPLICATE_KEY:{k}");a[k]=v
 return a
def read_bounded_bytes(path,max_bytes,*,check_reparse=False,err="FILE_TOO_LARGE"):
 if check_reparse:assert_no_reparse(path,err=err)
 req(path.stat().st_size<=max_bytes and len(a:=path.read_bytes())<=max_bytes,err);return a
read_json=lambda path,*,max_bytes=None,strict_dup=False,check_reparse=False,err="FILE_TOO_LARGE":json.loads((read_bounded_bytes(path,max_bytes,check_reparse=check_reparse,err=err)if max_bytes is not None else path.read_bytes()).decode(_K7),object_pairs_hook=_no_dup_pairs if strict_dup else None)
safe_read_json=lambda path,default=None,*,encoding=_K7:try_call(lambda:loads_quiet(Path(path).read_text(encoding=encoding)),default,(OSError,ValueError,UnicodeError))
def stat_memo(path,cache,cap,load,default=None):
 try:
  st=path.stat();b=(str(path),st.st_mtime_ns,st.st_size)
 except OSError:
  return default
 if(c:=cache.get(b))is not None:return c
 a=load(path)
 if len(cache)>=cap:cache.clear()
 cache[b]=a;return a
def atomic_write_bytes(path,raw,*,fsync_dir=True):
 path.parent.mkdir(parents=True,exist_ok=True);a:str|None=None
 try:
  with tempfile.NamedTemporaryFile(mode="wb",dir=str(path.parent),prefix=f".{path.name}.{os.getpid()}.{threading.get_ident()}.",suffix=".tmp",delete=False)as fh:
   a=fh.name;fh.write(raw);fh.flush();os.fsync(fh.fileno())
  os.replace(a,path);a=None
  if fsync_dir and hasattr(os,"O_RDONLY"):
   with suppress(OSError):
    b=os.open(str(path.parent),os.O_RDONLY)
    try:os.fsync(b)
    finally:os.close(b)
 finally:
  if a is not None:
   with suppress(OSError):Path(a).unlink()
atomic_write_json=lambda path,val,*,ensure_ascii=False,indent=None,newline=False,allow_nan=False,fsync_dir=True:atomic_write_bytes(path,canon_bytes(val,ensure_ascii=ensure_ascii,indent=indent,newline=newline,allow_nan=allow_nan),fsync_dir=fsync_dir)
atomic_write_gzip_json=lambda path,val,*,compresslevel=6,mtime=0,ensure_ascii=False,allow_nan=False,fsync_dir=False:atomic_write_bytes(path,gzip.compress(json.dumps(val,separators=(",",":"),ensure_ascii=ensure_ascii,allow_nan=allow_nan).encode(_K7),compresslevel,mtime=mtime),fsync_dir=fsync_dir)
safe_read_gzip_json=lambda path,default=None:try_call(lambda:loads_quiet(gzip.decompress(Path(path).read_bytes()).decode(_K7)),default,(OSError,ValueError,EOFError,UnicodeError,zlib.error))
class gc_paused:
 def __enter__(self):self.on=gc.isenabled();gc.disable();return self
 def __exit__(self,*_):
  if self.on:gc.enable()
  return False
loads_quiet=lambda raw:within(gc_paused(),lambda _:json.loads(raw))
def safe_parse_xml(raw,*,err="XML_DTD_REFUSED",exc_cls=ValueError):
 a=raw.decode(_K7,"replace")if isinstance(raw,(bytes,bytearray))else str(raw);req(not _DTD_RE.search(re.sub(r"<!--.*?-->|<\?.*?\?>|<!\[CDATA\[.*?\]\]>","",a,flags=re.S)),err,exc_cls);return ET.fromstring(a)
def check_https_url(url,*,allowed_hosts=None,allow_query=True,err="URL_REFUSED",exc_cls=ValueError):
 a=urlsplit(str(url or "").strip());c=(a.hostname or "").lower();b={h.lower()for h in allowed_hosts}if allowed_hosts is not None else None;req(not(a.scheme!="https"or not c or a.username is not None or a.password is not None or a.port is not None or(b is not None and c not in b)or(not allow_query and a.query)),err,exc_cls);return a
class NoRedirectHandler(urllib.request.HTTPRedirectHandler):
 def redirect_request(self,*a,**k):return None
def read_bounded_stream(resp,max_bytes,*,err="PAYLOAD_TOO_LARGE",exc_cls=ValueError):
 a=try_do(lambda:resp.read(max_bytes+1),lambda:resp.read(),TypeError);req(len(a)<=max_bytes,err,exc_cls);return a
def make_https_getter(*,allowed_hosts=None,headers=None,timeout=30.0,max_bytes=12_000_000,allow_redirects=False,allow_query=True,no_proxy=True,use_certifi=False,err="URL_REFUSED",exc_cls=RuntimeError):
 hosts,b=({h.lower()for h in allowed_hosts}if allowed_hosts is not None else None),None
 class _Guard(urllib.request.HTTPRedirectHandler):
  def redirect_request(self,r,fp,code,msg,hdrs,newurl):
   req(allow_redirects,f"{err}:REDIRECT_{code}",exc_cls);check_https_url(newurl,allowed_hosts=hosts,allow_query=allow_query,err=err,exc_cls=exc_cls);return super().redirect_request(r,fp,code,msg,hdrs,newurl)
 if use_certifi:
  with suppress(ImportError):
   import certifi;b=certifi.where()
 c=urllib.request.build_opener(urllib.request.HTTPSHandler(context=ssl.create_default_context(cafile=b)),_Guard(),*([urllib.request.ProxyHandler({})]if no_proxy else[]));a=dict(headers or{})
 def _fetch(url,*,extra_headers=None,data=None):
  check_https_url(url,allowed_hosts=hosts,allow_query=allow_query,err=err,exc_cls=exc_cls)
  with c.open(urllib.request.Request(url,data=data,headers={**a,**(extra_headers or{})}),timeout=timeout)as d:
   return read_bounded_stream(d,max_bytes,err="PAYLOAD_TOO_LARGE",exc_cls=exc_cls)
 return _fetch
def https_fetch_retry(fetcher,url,*,pauses=(1.0,2.0,4.0),retry_codes=(429,500,502,503,504),retry_exc=(OSError,TimeoutError,urllib.error.URLError),sleep_fn=time.sleep):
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
 def read(self,size=-1):
  a,self._data=self._data,b"";return a
def open_nasdaq(request,timeout=None,max_bytes=NASDAQ_MAX_BYTES):
 from curl_cffi import requests as curl_requests;a=curl_requests.get(request.full_url,impersonate="chrome",timeout=timeout,allow_redirects=False,stream=True,headers=dict(request.header_items()))
 try:
  if a.status_code>=300:raise urllib.error.HTTPError(request.full_url,a.status_code,"HTTP error",None,None)
  b=bytearray()
  for c in a.iter_content(chunk_size=65536):
   b+=c;req(len(b)<=max_bytes,"PUBLIC_RESPONSE_SIZE_LIMIT")
  return _i(bytes(b))
 finally:
  a.close()
_h=lambda h:bool(h)and h!="localhost"and not h.endswith(".localhost")and(ip.is_global if(ip:=try_call(lambda:ipaddress.ip_address(h),None,ValueError))is not None else ":"not in h and not re.fullmatch(r"(?:0x[0-9a-f]*|\d+)(?:\.(?:0x[0-9a-f]*|\d+)){0,3}",h))
class SafeRedirectHandler(urllib.request.HTTPRedirectHandler):
 def redirect_request(self,r,fp,code,msg,hdrs,newurl):
  p=urlsplit(newurl);a=(p.hostname or "").lower().rstrip(".");req(p.scheme=="https"and _h(a),f"REDIRECT_REFUSED_{code}");b=urllib.request.HTTPRedirectHandler.redirect_request(self,r,fp,code,msg,hdrs,newurl)
  if b is not None and a!=(urlsplit(r.full_url).hostname or "").lower().rstrip("."):
   for h in("Origin","Referer","Authorization","Cookie"):b.remove_header(h)
  return b
_SAFE_OPENER=urllib.request.build_opener(SafeRedirectHandler)
opener_for=lambda url:open_nasdaq if urllib.parse.urlsplit(url).hostname=="api.nasdaq.com"else _SAFE_OPENER.open
LSE_API,LSE_COMPONENT="https://api.londonstockexchange.com/api/v1/components/refresh","block_content:9524a5dd-7053-4f7a-ac75-71d12db796b4"
lse_post=lambda url,user_agent,*,timeout=120.0:within(_SAFE_OPENER.open(urllib.request.Request(LSE_API,data=json.dumps({"path":"live-markets/market-data-dashboard/price-explorer","parameters":"","components":[{"componentId":LSE_COMPONENT,"parameters":f"markets={url.split('#markets=', 1)[1]}&categories=EQUITY&page=0&size=3000"}]}).encode(_K7),method="POST",headers={"User-Agent":user_agent,"Content-Type":_K25,"Accept":_K25}),timeout=timeout),lambda r:r.read())
def lse_rows(raw):
 a=next((list(it["value"]["content"])for b in json.loads(raw.decode(_K7))for it in b.get("content")or[]if it.get("name")=="priceexplorersearch"),None);req(a is not None,"LSE_PRICE_EXPLORER_MISSING");return a
class PaceLimiter:
 def __init__(self,*,max_rps=None,min_interval=None,clock_fn=time.monotonic,sleep_fn=time.sleep):
  self.min_interval=float(min_interval if min_interval is not None else 1.0/max(0.1,4.0 if max_rps is None else float(max_rps)));self._clock,self._sleep,self._lock,self._next=clock_fn,sleep_fn,threading.Lock(),0.0
 def wait(self):
  with self._lock:
   b=self._clock();a=max(0.0,self._next-b)
   if a>0:self._sleep(a);b=self._clock()
   self._next=max(self._next,b)+self.min_interval;return a
 acquire=wait
def iter_sec_tickers(doc):
 if isinstance(doc,dict)and isinstance(doc.get("fields"),list)and isinstance(doc.get("data"),list):
  e={d:i for i,d in enumerate(doc["fields"])if isinstance(d,str)};b=lambda row,k:row[e[k]]if k in e and e[k]<len(row)else "";return[(int(c),s,str(b(a,"name")or b(a,"title")or "").strip(),str(b(a,"exchange")or "").strip())for a in doc["data"]if isinstance(a,(list,tuple))and(s:=str(b(a,"ticker")or "").strip().upper())and str((c:=b(a,"cik"))or "").isdigit()]
 if isinstance(doc,dict):
  return[(int(c),s,str(a.get("title")or a.get("name")or "").strip(),str(a.get("exchange")or "").strip())for a in doc.values()if isinstance(a,dict)and(s:=str(a.get("ticker")or "").strip().upper())and str((c:=a.get("cik_str",a.get("cik")))or "").isdigit()]
 return[]
fact_revision_key=lambda row:(str(row.get(_K5)or ""),json.dumps(row,sort_keys=True,separators=(",",":"),ensure_ascii=True))
fact_operand=lambda row,unit:{k:row[k]for k in(_K2,_K0,_K5,_K3)}|{"unit":unit}
valid_filed_fact=lambda row:isinstance(row,dict)and isinstance(b:=row.get(_K0),str)and isinstance(a:=row.get(_K5),str)and a>=b and parse_iso_day(b)is not None and parse_iso_day(a)is not None and finite_float(row.get(_K3))is not None
def _b(rows):
 n=len(rows)
 if n<=1:return rows
 rows.sort(key=lambda r:str(r.get(_K5)or ""));i=0
 while i<n-1:
  if(rows[i+1].get(_K5)or "")==(a:=rows[i].get(_K5)or ""):
   j=i+2
   while j<n and(rows[j].get(_K5)or "")==a:j+=1
   rows[i:j],i=sorted(rows[i:j],key=fact_revision_key),j
  else:
   i+=1
 return rows
def latest_facts(rows,*,duration,conflicted_ends=None,sort_output=True):
 i,h,k,ff,f={},_DAY_CACHE,_cache_day,finite_float,_MISSING
 for j in rows:
  if not isinstance(j,dict)or not(isinstance(e:=j.get(_K0),str)and isinstance(d:=j.get(_K5),str)and d>=e):
   continue
  if(k(e)if(de:=h.get(e,f))is f else de)is None or(k(d)if(df:=h.get(d,f))is f else df)is None or ff(j.get(_K3))is None:
   continue
  if duration:
   if not isinstance(c:=j.get(_K2),str)or(k(c)if(ds:=h.get(c,f))is f else ds)is None:
    continue
   m=(c,e)
  else:
   m=(e,)
  i.setdefault(m,[]).append(j)
 b=[]
 for g in i.values():
  if len(g)==1:
   b.append(g[0])
  else:
   l=max(r[_K5]for r in g);a=[r for r in g if r[_K5]==l];v0=a[0][_K3]
   if any(r[_K3]!=v0 for r in a[1:]):
    if conflicted_ends is not None:conflicted_ends.add(a[0][_K0])
   else:
    b.append(a[0]if len(a)==1 else max(a,key=fact_revision_key))
 return _b(b)if sort_output else b
def near_period(series,end,days,tol=20):
 if not series:return None
 a=_day_ord(end)-days;b=min(((c,k)for k in series if(c:=abs(_day_ord(k)-a))<=tol),default=None,key=lambda x:x[0]);return series[b[1]]if b else None
def scan_unit_quarter_buckets(rows,unit):
 d,j,g,i,a,f={},{},{},[],set(),_day_ord
 for e in latest_facts(rows,duration=True,conflicted_ends=a,sort_output=False):
  c,b=e[_K0],e[_K2];h=f(c)-f(b)
  if 80<=h<=105:
   k=d.get(c)
   if k is None or e[_K5]>k[_K5]or e[_K5]==k[_K5]and fact_revision_key(e)>fact_revision_key(k):
    d[c]={**e,"unit":unit}
  elif 170<=h<=195:
   j[(b,c)]=e
  elif 260<=h<=285:
   g[(b,c)]=e
  elif 350<=h<=385:
   i.append(e)
 return d,j,g,i,a
derive_q4_candidates=lambda series,annual,nine_month,conflicted_ends,unit:{a[_K0]:d for o in(_day_ord,)for a in _b(list(annual))if(b:=[r for r in nine_month.values()if r[_K0]not in conflicted_ends and abs(o(r[_K2])-o(a[_K2]))<=5 and 81<=o(a[_K0])-o(r[_K0])<=105])and a[_K0]not in conflicted_ends and(a[_K0]not in series or series[a[_K0]].get(_K15)=="annual_minus_9m")and valid_filed_fact(d:={**a,_K3:a[_K3]-(c:=b[0]if len(b)==1 else max(b,key=lambda r:(r[_K2]==a[_K2],fact_revision_key(r))))[_K3],"unit":unit,_K15:"annual_minus_9m",_K2:date.fromordinal(o(c[_K0])+1).isoformat(),_K5:max(a[_K5],c[_K5]),_K18:[fact_operand(a,unit),fact_operand(c,unit)]})}
derive_q1_candidates=lambda series,six_month,conflicted_ends,unit:{b:d for o in(_day_ord,)for a in _b(list(six_month.values()))if a[_K0]not in conflicted_ends and(q2:=series.get(a[_K0]))and not q2.get(_K15)and 80<=o(q2[_K0])-o(q2[_K2])<=105 and 80<=(c:=o(q2[_K2])-1)-o(a[_K2])<=105 and(b:=date.fromordinal(c).isoformat())not in conflicted_ends and(b not in series or series[b].get(_K15)=="6m_minus_q2")and valid_filed_fact(d:={**a,_K2:a[_K2],_K0:b,_K5:max(a[_K5],q2[_K5]),_K3:a[_K3]-q2[_K3],"unit":unit,_K15:"6m_minus_q2",_K18:[fact_operand(a,unit),fact_operand(q2,unit)]})}
derive_q2_q3_candidates=lambda series,six_month,nine_month,conflicted_ends,unit:{a[_K0]:g for o in(_day_ord,)for f,a,c in((k,y,sh)for k,h,sh in(("6m_minus_q1",six_month,list(series.values())),("9m_minus_6m",nine_month,list(six_month.values())))for y in _b(list(h.values())))if(e:=a[_K0])not in conflicted_ends and(e not in series or series[e].get(_K15))and(d:=[r for r in c if not r.get(_K15)and r[_K0]not in conflicted_ends and abs(o(r[_K2])-o(a[_K2]))<=5 and 81<=o(e)-o(r[_K0])<=105])and valid_filed_fact(g:={**a,_K2:date.fromordinal(o((b:=max(d,key=lambda r:(r[_K2]==a[_K2],fact_revision_key(r))))[_K0])+1).isoformat(),_K3:a[_K3]-b[_K3],"unit":unit,_K15:f,_K5:max(a[_K5],b[_K5]),_K18:[fact_operand(a,unit),fact_operand(b,unit)]})}
ttm_sum=lambda series,upto=None,max_lag_days=None:sum(float(series[k][_K3])for k in c)if len(c:=sorted(e for e in series if upto is None or e<=upto)[-4:])==4 and(max_lag_days is None or upto is None or _day_ord(upto)-_day_ord(c[-1])<=max_lag_days)and all(65<=_day_ord(b)-_day_ord(a)<=125 for a,b in zip(c,c[1:]))else None
def ttm_daily(series,end,prior_end):
 """Theorem 66: (TTM now, TTM prior) with the prior rescaled to the current day count when all 8 quarters span 80..105 days and each 4Q window 350..380 days, so a 53-week year shows no phantom growth."""
 now,pri=ttm_sum(series,end),ttm_sum(series,prior_end)
 if now is None or pri is None:return now,pri
 sp=lambda e:[_day_ord(series[k][_K0])-_day_ord(series[k][_K2])+1 if parse_iso_day(series[k].get(_K2))else 0 for k in sorted(x for x in series if x<=e)[-4:]]
 a,b=sp(end),sp(prior_end);return(now,pri*sum(a)/sum(b))if all(80<=x<=105 for x in a+b)and 350<=sum(a)<=380 and 350<=sum(b)<=380 else(now,pri)
yoy_ratio=lambda cur,prior:(c/p-1.0)if(c:=finite_float(cur))is not None and(p:=finite_float(prior))is not None and p>0 else None
gross_margin_from=lambda rev,gross,cost=None:(gp/r)if(r:=finite_float(rev))is not None and r>0 and(gp:=g if(g:=finite_float(gross))is not None else((r-c)if(c:=finite_float(cost))is not None else None))is not None else None
REVENUE_TAGS=[(_K1,"Revenues"),(_K1,"RevenueFromContractWithCustomerExcludingAssessedTax"),(_K1,"RevenueFromContractWithCustomerIncludingAssessedTax"),(_K1,"SalesRevenueNet"),(_K4,"Revenue"),(_K4,"RevenueFromContractsWithCustomers"),*((_K1,t)for t in("SalesRevenueGoodsNet","ElectricUtilityRevenue","RegulatedAndUnregulatedOperatingRevenue","RealEstateRevenueNet","OperatingLeaseLeaseIncome","RevenuesNetOfInterestExpense")),(_K4,"RevenueFromSaleOfGoods")]
GROSS_TAGS,COST_TAGS,RPO_TAGS,SHARES_TAGS,DILUTED_SHARES_TAG=[(_K1,"GrossProfit"),(_K4,"GrossProfit")],[(_K1,"CostOfRevenue"),(_K1,"CostOfGoodsAndServicesSold"),(_K4,"CostOfSales")],[(_K1,"RevenueRemainingPerformanceObligation")],[("dei","EntityCommonStockSharesOutstanding")],(_K1,"WeightedAverageNumberOfDilutedSharesOutstanding")
ACQUIREE_TAG,ACQ_SPEND_TAGS=(_K1,"BusinessCombinationRevenueOfAcquireeSinceAcquisitionDateActual"),((_K1,"PaymentsToAcquireBusinessesNetOfCashAcquired"),(_K1,"BusinessCombinationConsiderationTransferred1"))
NI_TAGS,OI_TAGS,CFO_TAGS,CAPEX_TAGS=[(_K1,"NetIncomeLoss"),(_K4,"ProfitLoss")],[(_K1,"OperatingIncomeLoss"),(_K4,"ProfitLossFromOperatingActivities")],[(_K1,"NetCashProvidedByUsedInOperatingActivities"),(_K4,"CashFlowsFromUsedInOperatingActivities")],[(_K1,"PaymentsToAcquirePropertyPlantAndEquipment"),(_K4,"PurchaseOfPropertyPlantAndEquipmentClassifiedAsInvestingActivities")]
CASH_TAGS,AR_TAGS,INV_TAGS=[(_K1,"CashAndCashEquivalentsAtCarryingValue"),(_K1,"CashCashEquivalentsAndShortTermInvestments"),(_K4,"CashAndCashEquivalents")],[(_K1,"AccountsReceivableNetCurrent"),(_K4,"TradeAndOtherCurrentReceivables")],[(_K1,"InventoryNet"),(_K4,"Inventories")]
IE_TAGS,STD_TAGS,LTD_TAGS,LTD_TOTAL_TAGS=[(_K1,"InterestExpense"),(_K1,"InterestExpenseNonoperating"),(_K1,"InterestExpenseDebt"),(_K4,"InterestExpense"),(_K4,"FinanceCosts")],[(_K1,"DebtCurrent"),(_K1,"LongTermDebtCurrent"),(_K1,"ShortTermBorrowings"),(_K4,"CurrentBorrowingsAndCurrentPortionOfNoncurrentBorrowings"),(_K4,"ShorttermBorrowings")],[(_K1,"LongTermDebtNoncurrent"),(_K4,"LongtermBorrowings"),*((_K1,t)for t in("ConvertibleDebtNoncurrent","ConvertibleNotesPayable","ConvertibleDebt","SeniorNotes","NotesPayable"))],[(_K1,"LongTermDebt")]
ltd_resolve=lambda noncurrent,total,std:noncurrent if noncurrent is not None else None if total is None else max(0.0,total-(std or 0.0))
STI_TAGS,RCF_TAGS,GW_TAGS,TA_TAGS=[(_K1,"ShortTermInvestments"),(_K1,"MarketableSecuritiesCurrent"),(_K1,"AvailableForSaleSecuritiesDebtSecuritiesCurrent")],[(_K1,"LineOfCreditFacilityRemainingBorrowingCapacity")],[(_K1,"Goodwill"),(_K4,"Goodwill")],[(_K1,"Assets"),(_K4,"Assets")]
SBC_TAGS,AMORT_TAGS=[(_K1,"ShareBasedCompensation"),(_K1,"AllocatedShareBasedCompensationExpense"),(_K4,"AdjustmentsForSharebasedPayments")],[(_K1,"AmortizationOfIntangibleAssets"),(_K1,"AdjustmentForAmortization"),(_K1,"AmortizationOfAcquiredIntangibleAssets"),(_K4,"AmortisationIntangibleAssets")]
DA_TAGS=[(_K1,"DepreciationDepletionAndAmortization"),(_K1,"DepreciationAndAmortization"),(_K1,"DepreciationAmortizationAndAccretionNet"),(_K4,"DepreciationAndAmortisationExpense"),*AMORT_TAGS]
DR_TAGS,EQ_TAGS,INTANG_TAGS=[(_K1,_K34),(_K1,"ContractWithCustomerLiabilityCurrent"),(_K1,"DeferredRevenue"),(_K1,"DeferredRevenueCurrent"),(_K4,"ContractLiabilities")],[(_K1,"StockholdersEquity"),(_K4,"EquityAttributableToOwnersOfParent"),(_K4,"Equity")],[(_K1,"IntangibleAssetsNetExcludingGoodwill"),(_K1,"FiniteLivedIntangibleAssetsNet"),(_K4,"IntangibleAssetsOtherThanGoodwill")]
_ug=lambda*ts:[(_K1,t)for t in ts]
DR_SPLIT=[_ug(_K34+s,"DeferredRevenue"+s)for s in("Current","Noncurrent")]+[_ug(t)for t in("CustomerDepositsCurrent","CustomerAdvancesCurrent","CustomerDepositsNoncurrent")]
NI_DISC_TAGS,NI_CONT_TAGS,CFO_DISC_TAGS,FV_GAIN_TAGS,SPLIT_TAGS=_ug("IncomeLossFromDiscontinuedOperationsNetOfTaxAttributableToReportingEntity","IncomeLossFromDiscontinuedOperationsNetOfTax"),_ug("IncomeLossFromContinuingOperations"),_ug("CashProvidedByUsedInOperatingActivitiesDiscontinuedOperations"),_ug("EquitySecuritiesFvNiUnrealizedGainLoss"),_ug("WeightedAverageNumberOfSharesOutstandingBasic","CommonStockSharesOutstanding","StockholdersEquityNoteStockSplitConversionRatio1")
FL_TAGS=[(_K1,"FinanceLeasePrincipalPayments"),(_K4,"PaymentsOfLeaseLiabilitiesClassifiedAsFinancingActivities")]
II_TAGS=[(_K1,"InvestmentIncomeInterest"),(_K1,"InterestIncomeOther"),(_K1,"InterestAndDividendIncomeOperating"),(_K1,"InvestmentIncomeInterestAndDividend"),(_K4,"FinanceIncome"),(_K4,"InterestRevenueCalculatedUsingEffectiveInterestMethod")]
QUALITY_TAGS=tuple(REVENUE_TAGS+GROSS_TAGS+NI_TAGS+[ACQUIREE_TAG,*ACQ_SPEND_TAGS]+OI_TAGS+CFO_TAGS+CAPEX_TAGS+CASH_TAGS+AR_TAGS+INV_TAGS+IE_TAGS+STD_TAGS+LTD_TAGS+LTD_TOTAL_TAGS+STI_TAGS+RCF_TAGS+GW_TAGS+TA_TAGS+SBC_TAGS+DA_TAGS+DR_TAGS+EQ_TAGS+INTANG_TAGS+sum(DR_SPLIT,[])+NI_DISC_TAGS+NI_CONT_TAGS+CFO_DISC_TAGS+FV_GAIN_TAGS+RPO_TAGS+FL_TAGS+II_TAGS)
PIT_CONCEPTS=frozenset([(_K1,t)for t in "CashCashEquivalentsRestrictedCashAndRestrictedCashEquivalents CostOfGoodsAndServicesSold CostOfRevenue IncomeLossFromContinuingOperationsBeforeIncomeTaxesExtraordinaryItemsNoncontrollingInterest IncomeTaxExpenseBenefit Liabilities PaymentsForCapitalImprovements PaymentsForRepurchaseOfCommonStock PaymentsOfDividends PaymentsOfDividendsCommonStock PaymentsToAcquireOtherPropertyPlantAndEquipment PaymentsToAcquireProductiveAssets ProfitLoss ResearchAndDevelopmentExpense ResearchAndDevelopmentExpenseExcludingAcquiredInProcessCost StockholdersEquityIncludingPortionAttributableToNoncontrollingInterest WeightedAverageNumberOfDilutedSharesOutstanding".split()]+[(_K4,t)for t in "Borrowings CashFlowsFromUsedInOperatingActivitiesContinuingOperations CostOfSales CurrentTradeReceivables DividendsPaidClassifiedAsFinancingActivities ExpenseFromSharebasedPaymentTransactionsWithEmployees IncomeTaxExpenseContinuingOperations IssuedCapital Liabilities NoncurrentPortionOfNoncurrentBondsIssued NoncurrentPortionOfNoncurrentLoansReceived NoncurrentPortionOfNoncurrentNotesAndDebenturesIssued PaymentsToAcquireOrRedeemEntitysShares ProfitLossAttributableToOwnersOfParent ProfitLossBeforeTax PurchaseOfPropertyPlantAndEquipment WeightedAverageShares".split()]+[("dei",t)for t in "EntityCommonStockSharesOutstanding EntityPublicFloat".split()]+list(QUALITY_TAGS)+SPLIT_TAGS)
GROWTH_FLOOR,GROWTH_CAP,YOY_FAULT,MAX_ANCHOR_DAYS,QUARTERS,QUARTER_GAP_DAYS,Q4_NEIGHBOUR_BOUNDS=-0.5,1.0,3.0,200,4,(76,106),(0.5,2.0)
CURRENCY,SHA256_RE,BASIS_KEYS,FACT_KEYS,_num=re.compile(r"^[A-Z]{3}$"),re.compile(r"^[0-9a-f]{64}$"),frozenset(("quarter_end","yoy","yoy_prev",_K29,_K18,"source_sha256")),frozenset((_K2,_K0,_K5,_K3,"unit")),finite_float
_day=lambda value:d if(d:=parse_iso_day(value))is not None and 1990<=d.year<=2100 else None
def quarters_of(series,latest_end):
 g=lambda v:v if isinstance(v,str)else getattr(v,"isoformat",lambda:None)();d={t[:10]:h for k,v in series.items()if isinstance(t:=g(k),str)and _day(t[:10])is not None and(h:=_num(v))is not None};c=t[:10]if isinstance(t:=g(latest_end),str)else None
 if _day(c)is None or c not in d:return None
 f=sorted(e for e in d if e<=c)[-QUARTERS:]
 if len(f)!=QUARTERS or f[-1]!=c or any(not QUARTER_GAP_DAYS[0]<=(_day(b)-_day(a)).days<=QUARTER_GAP_DAYS[1]for a,b in zip(f,f[1:])):
  return None
 return[{_K0:e,_K14:d[e]}for e in f]
_middle=lambda values:(lambda s,n:s[(n-1)//2]if n%2 else(s[n//2-1]+s[n//2])/2)(sorted(values),len(values))
def _e(raw,anchor,*,exact_keys):
 if not isinstance(raw,list)or len(raw)!=QUARTERS or any(not isinstance(a,Mapping)or(exact_keys and set(a.keys())!={_K0,_K14})or _day(a.get(_K0))is None or(f:=_num(a.get(_K14)))is None or f<=0 for a in raw):
  return None
 c=[{_K0:e[_K0],_K14:_num(e[_K14])}for e in raw];d=[_day(q[_K0])for q in c];return c if d[-1]==anchor and all(QUARTER_GAP_DAYS[0]<=(b-a).days<=QUARTER_GAP_DAYS[1]for a,b in zip(d,d[1:]))else None
def validate_basis(basis,report_day=None):
 if not isinstance(basis,Mapping)or set(basis.keys())!=BASIS_KEYS or(w:=_day(l:=basis.get("quarter_end")))is None or not isinstance(o:=basis.get("source_sha256"),str)or not SHA256_RE.fullmatch(o):
  return None
 g,e=basis.get("yoy"),basis.get("yoy_prev");z,i=(None if g is None else _num(g)),(None if e is None else _num(e))
 if(g is not None and z is None)or(e is not None and i is None)or(c:=_e(basis.get(_K29),w,exact_keys=True))is None or not isinstance(m:=basis.get(_K18),list)or len(m)!=QUARTERS:
  return None
 b,j=None,[]
 for v,(q,h)in enumerate(zip(c,m)):
  if not isinstance(h,list)or not 1<=len(h)<=4:return None
  a=[]
  for f in h:
   if not isinstance(f,Mapping)or set(f.keys())!=FACT_KEYS:return None
   fs,fe,ff,fv,fu=_day(f.get(_K2)),_day(f.get(_K0)),_day(f.get(_K5)),_num(f.get(_K3)),f.get("unit")
   if None in(fs,fe,ff,fv)or fs>fe or ff<fe or(report_day is not None and ff>report_day)or not isinstance(fu,str)or not CURRENCY.fullmatch(fu)or(b is not None and fu!=b):
    return None
   b=fu;a.append({_K2:f[_K2],_K0:f[_K0],_K5:f[_K5],_K3:fv,"unit":fu})
  if len(a)==1:
   if a[0][_K0]!=q[_K0]or not 80<=(_day(a[0][_K0])-_day(a[0][_K2])).days<=105 or not math.isclose(a[0][_K3],q[_K14],rel_tol=1e-9,abs_tol=1e-6):
    return None
  elif len(a)>2:
   if(ab:=derive_ytd_gap_candidates({op[_K0]:op for op in a[1:]},{},{},[a[0]],(),b).get(q[_K0]))is None or not math.isclose(ab[_K3],q[_K14],rel_tol=1e-9,abs_tol=1e-6):
    return None
  else:
   k,n=a;s0,s1=(_day(k[_K0])-_day(k[_K2])).days,(_day(n[_K0])-_day(n[_K2])).days;y=k[_K2]==n[_K2]and k[_K0]==q[_K0]and 81<=(_day(k[_K0])-_day(n[_K0])).days<=105;x=y and 350<=s0<=385 and 260<=s1<=285;r=y and((170<=s0<=195 and 80<=s1<=105)or(260<=s0<=285 and 170<=s1<=195));p=(_day(n[_K2])-timedelta(days=1)).isoformat()if n[_K2]>k[_K2]else None;u=p==q[_K0]and k[_K0]==n[_K0]and 170<=s0<=195 and 80<=s1<=105 and 80<=(_day(p)-_day(k[_K2])).days<=105;d=k[_K3]-n[_K3]
   if not(x or u or r)or not math.isfinite(d)or d<=0 or not math.isclose(d,q[_K14],rel_tol=1e-9,abs_tol=1e-6):
    return None
   if(v>0 or u or r)and(aa:=([c[v-1][_K14]]if v>0 else[])+([c[v+1][_K14]]if v+1<QUARTERS else[]))and all(not Q4_NEIGHBOUR_BOUNDS[0]*nb<=d<=Q4_NEIGHBOUR_BOUNDS[1]*nb for nb in aa):
    return None
  j.append(a)
 return{"quarter_end":l,"yoy":z,"yoy_prev":i,_K29:c,_K18:j,"source_sha256":o}if b else None
build=lambda fund,report_day,basis=None:validate_basis(basis if basis is not None else(fund or{}).get("revenue_trend_basis"),report_day)
POOL_REL,LAYERS_REL=Path("data")/"cache"/"active_pool.json",Path("config")/"bottleneck-layers-v3.json"
_rj=lambda path,default=None:try_do(lambda:json.loads(Path(path).read_text(encoding=_K7)),lambda:default,(OSError,ValueError))
load=lambda root:a if isinstance(a:=_rj(Path(root)/POOL_REL),dict)and isinstance(a.get(_K19),list)and a[_K19]else None
_j=lambda root,layers_path=None:_rj(layers_path or Path(root)/LAYERS_REL,{"layers":[]})
symbols=lambda root,layers_path=None:list(dict.fromkeys(str(c[_K10]).strip().upper()for b in _j(root,layers_path).get("layers",[])for c in b.get(_K17,[])))if(a:=load(root))is None else[str(m[_K10]).upper()for m in sorted(a[_K19],key=lambda m:m.get("rank")or 9999)]
layers_doc=lambda root,layers_path=None:apply_pool(root,_j(root,layers_path))
def apply_pool(root,static):
 if(j:=load(root))is None:return static
 h={str(c[_K10]).upper():(g,c)for g in static.get("layers",[])for c in g.get(_K17,[])};e,a={},sorted(j[_K19],key=lambda m:m.get("rank")or 9999);d={str(m[_K10]).upper()for m in a}
 for n in j.get("sec_core_reserve")or():
  f=str(n.get(_K10)or "").upper()
  if f and f not in d and len(a)<60:
   a.append(n);d.add(f)
 for b in a:
  l=str(b[_K10]).upper()
  if l in h:
   g,o=h[l];i=g["id"];e.setdefault(i,{**{k:v for k,v in g.items()if k!=_K17},"name_zh":b.get("industry")or g.get("name_zh")or "其他細分產業","chain_rank":1,_K17:[]})[_K17].append(o)
  else:
   i=f"sic-{b.get('sic') or 'other'}";e.setdefault(i,{"id":i,"name_zh":b.get("industry")or "其他細分產業","chain":"pool","chain_rank":1,"leopold_constraint":"","leopold_constraint_zh":"","filing_terms":[],_K17:[]})[_K17].append({_K10:l,"role":"dynamic pool member","role_zh":"動態觀察池成員","source_url":None,"source_date":None})
 return{**{k:v for k,v in static.items()if k!="layers"},"layers":list(e.values())}
def evicted(root,today):
 a=load(root);d,c=int((a or{}).get("evicted_keep_days")or 14),{}
 for b in(a or{}).get("evicted",[]):
  with suppress(KeyError,ValueError,TypeError):
   if today-date.fromisoformat(b["evicted_on"])<=timedelta(days=d):
    c[str(b[_K10]).upper()]=b
 return c
tw_symbols=lambda root:[]if(a:=load(root))is None else list(dict.fromkeys(s for s in[str(m[_K10]).upper()for m in a[_K19]]+[str(s).upper()for s in a.get("waiting_tw",[])]if s.endswith((".TW",".TWO"))))
global_symbols=lambda root:[s for s in symbols(root)if "."in s]if(pool:=load(root))is None else list(dict.fromkeys(s for s in[str(m[_K10]).upper()for m in sorted(pool[_K19],key=lambda m:m.get("rank")or 9999)]+[str(r.get(_K10)).upper()for r in pool.get("discovery_radar")or()if isinstance(r,dict)]+[str(s).upper()for s in pool.get("waiting_global",[])]+[str(s).upper()for s in pool.get("waiting_tw",[])]if "."in s))
@functools.cache
def _markets():
 b,a={m["suffix"]:m for m in read_json(Path(__file__).resolve().parents[1]/"config"/"markets-v1.json")["markets"]},{}
 for m in b.values():
  for v in m["venues"]:
   if a.setdefault(v,m["canonical_suffix"])!=m["canonical_suffix"]:raise ValueError(f"MARKETS_DUPLICATE_VENUE:{v}")
 return b
_f=lambda m:{**m,"venues":list(m["venues"])}
def markets_registry():return{k:_f(m)for k,m in _markets().items()}
_g=frozenset("ABCUWRK")
def market_record(symbol):
 b,up=_markets(),str(symbol).strip().upper();a=""if "."not in up else ".SS"if(s:="."+up.rsplit(".",1)[1])==".SH"else s;m=b.get(a)or(b[""]if len(a)==2 and a[1]in _g else None);return None if m is None else _f(m)
def derive_ytd_gap_candidates(series,six_m,nine_m,annual,conflicted,unit):
 m,o={},_day_ord;qs=[(o(q[_K2]),o(q[_K0]),q)for q in sorted((q for q in series.values()if not q.get(_K15)),key=lambda q:q[_K2])]
 for g in sorted([*six_m.values(),*nine_m.values(),*annual],key=lambda r:(r[_K5],r[_K0])):
  lo,hi=o(g[_K2]),o(g[_K0]);c=[q for a,b,q in qs if a>=lo-5 and b<=hi+5];h=list(zip([lo]+[o(q[_K0])+1 for q in c],[o(q[_K2])for q in c]+[hi+1]));f=[(a,b-1)for a,b in h if b-a>5]
  if g[_K0]in conflicted or any(q[_K0]in conflicted for q in c)or any(b-a<-5 for a,b in h)or len(c)!=round((hi-lo)/91.3)-1 or len(f)!=1 or not 80<=f[0][1]-f[0][0]<=119:
   continue
  i,e=(date.fromordinal(d).isoformat()for d in f[0]);j=g[_K3]-sum(q[_K3]for q in c);p=[r[_K3]for k,r in series.items()if 65<=abs(o(k)-f[0][1])<=125 and r[_K3]>0]
  if j<=0 or e in conflicted or e in series or any(not 0.5*nb<=j<=2*nb for nb in p):
   continue
  n=[g,*c];l={**g,_K2:i,_K0:e,_K3:j,"unit":unit,_K15:"ytd_minus_quarters",_K5:max(op[_K5]for op in n),_K18:[fact_operand(op,unit)for op in n]}
  if valid_filed_fact(l):
   m[e]=l
 return m
def ltm_from_ytd(pit,tag_name,series,*,signed=False):
 if not series or not tag_name or ":"not in tag_name:return None
 c,o=max(series),_day_ord;n,p=tag_name.split(":",1);j=series[c].get("unit");l=pit.get("facts",{}).get(n,{}).get(p,{}).get("units",{}).get(j)
 if not l:return None
 _,m,f,h,b=scan_unit_quarter_buckets(l,j);ai=[r for r in sorted((r for r in[*m.values(),*f.values()]if r[_K0]not in b),key=lambda r:(r[_K5],r[_K0]),reverse=True)if valid_filed_fact(r)];di=[r for r in ai if r[_K0]==c];g=series[c].get(_K3)or 0
 for fy in reversed(_b(h)):
  if not valid_filed_fact(fy)or fy[_K0]in b:continue
  if fy[_K0]==c:return fy[_K3]if signed or fy[_K3]>0 else None
  for d in di:
   for a in ai:
    if abs(o(d[_K2])-o(fy[_K0])-1)<=5 and abs(o(a[_K2])-o(fy[_K2]))<=5 and abs(o(a[_K0])-o(a[_K2])-o(d[_K0])+o(d[_K2]))<=10:
     v=fy[_K3]+d[_K3]-a[_K3]
     if signed:return v
     k,e=fy[_K3]-a[_K3],round((o(d[_K0])-o(d[_K2]))/91.3);ok=d[_K3]>0 and a[_K3]>0 and d[_K3]>=max(g,0)and k>0 and 1<=e<=3 and 0.25<=(k/(4-e))/(d[_K3]/e)<=4.0;return v if ok and v>0 else None
 return None

deep_reports=lambda d,days=7:r if isinstance(d,dict)and isinstance(r:=d.get('reports'),dict)and(p:=parse_utc_iso(str(d.get('generated_at')or'')))is not None and timedelta(0)<=datetime.now(timezone.utc)-p<=timedelta(days=days)else{}
utc_stamp=lambda:datetime.now(timezone.utc).strftime(_K27)
pool_stale=lambda doc,now,h=8:None if isinstance(doc,dict)and(p:=parse_utc_iso(str(doc.get('generated_at')or'')))is not None and timedelta(0)<=now-p<=timedelta(hours=h)else str((d:=doc if isinstance(doc,dict)else{}).get('generated_at')or d.get('asof')or f'{now:%Y-%m-%d}')[:16]
def price_target_symbols(root,layers_path=None):
 r,o=Path(root),list(symbols(root,layers_path))
 for g in _j(r,layers_path).get("layers")or():
  for c in g.get(_K17)or():
   if isinstance(c,Mapping)and(s:=str(c.get(_K10)or"").strip().upper()):o.append(s)
 if isinstance(p:=_rj(r/POOL_REL),dict):
  for k in(_K19,"global_top20","discovery_radar","bottleneck_watchlist","sec_core_reserve","evicted","waiting_global","waiting_tw"):
   for it in p.get(k)or():
    if s:=str((it.get(_K10)if isinstance(it,Mapping)else it)or"").strip().upper():o.append(s)
 for rel in("data/v342-sec-core/output/v342-sec-growth-report.json","data/v342-sec-growth/v342-sec-growth-report.json","data/cache/v342_sec_growth_latest.json"):
  d=_rj(r/rel);d=d["payload"]if isinstance(d,dict)and isinstance(d.get("payload"),dict)else d
  if isinstance(d,dict):
   for k in("ranks","universe"):
    for it in d.get(k)or():
     if isinstance(it,Mapping)and(s:=str(it.get("ticker")or it.get(_K10)or"").strip().upper()):o.append(s)
 return list(dict.fromkeys(o))
_S1_PORTS,_S1_LOCK,_S1_MEMO,_S1_SPAWNED,_S1_DEC_MEMO,_S1_DB=(9931,9932,10615,8781),threading.Lock(),{},{},{},[None,None]
_LOOPBACK_OPENER=urllib.request.build_opener(urllib.request.ProxyHandler({}),NoRedirectHandler())
def _loopback_base(raw):
 if not(s:=str(raw or"").strip().rstrip("/")):return None
 p=urlsplit(s);h=(p.hostname or"").lower()
 if p.scheme!="http"or h not in(_K24,"localhost","::1")or p.username is not None or p.password is not None or p.query or p.fragment:return None
 pt=try_call(lambda:p.port)
 return(f"http://[::1]:{pt}"if h=="::1"else f"http://127.0.0.1:{pt}")if pt and 1024<=pt<=65535 and p.path in("","/v1")else None
def hardware_profile(target_path=None):
 ram=8.0
 if os.name=="nt":
  class _MS(ctypes.Structure):_fields_=[("dwLength",ctypes.c_ulong),("dwMemoryLoad",ctypes.c_ulong),*( (k,ctypes.c_ulonglong)for k in("ullTotalPhys","ullAvailPhys","ullTotalPageFile","ullAvailPageFile","ullTotalVirtual","ullAvailVirtual","sullAvailExtendedVirtual"))]
  ms=_MS();ms.dwLength=ctypes.sizeof(_MS)
  if try_call(lambda:ctypes.windll.kernel32.GlobalMemoryStatusEx(ctypes.byref(ms)),0):ram=round(ms.ullTotalPhys/(1024**3),2)
 elif Path("/proc/meminfo").is_file()and(m:=re.search(r"MemTotal:\s*(\d+)\s*kB",try_call(lambda:Path("/proc/meminfo").read_text("ascii","ignore"),""))):ram=round(int(m.group(1))/(1024**2),2)
 dp=Path(target_path or Path.cwd()).resolve();du=try_call(lambda:shutil.disk_usage(dp if dp.exists()else dp.anchor or"."))
 return{"os":platform.system()or os.name,"arch":platform.machine()or"UNKNOWN","cpu_cores":int(os.cpu_count()or 1),"ram_gb":ram,"free_disk_gb":round(du.free/(1024**3),2)if du else 0.0,"recommended_tier":"dual_complementary"if ram>=14.0 else"single_nemotron"if ram>=7.0 else"single_piccolo_vl"if ram>=5.0 else _K20}
def _probe_s1_base(base,timeout=0.75):
 if not(b:=_loopback_base(base)):return None
 pt=int(b.rsplit(":",1)[1]);host="::1"if"[::1]"in b else _K24
 try:
  with socket.create_connection((host,pt),timeout=0.25):pass
 except OSError:return None
 raw=try_call(lambda:within(_LOOPBACK_OPENER.open(urllib.request.Request(f"{b}/v1/models",headers={"Accept":_K25}),timeout=timeout),lambda r:read_bounded_stream(r,262144)))
 doc=try_call(lambda:json.loads(raw.decode(_K7)),{})if raw else{};ids=[str(it["id"])for it in(doc.get("data")or())if isinstance(it,Mapping)and it.get("id")]
 if not ids:
  hr=try_call(lambda:within(_LOOPBACK_OPENER.open(urllib.request.Request(f"{b}/health"),timeout=timeout),lambda r:read_bounded_stream(r,65536)if r.status==200 else None))
  if not hr:return None
  ids=[str(try_call(lambda:json.loads(hr.decode(_K7)),{}).get("model")or"systemone-local")]
 low=" ".join(ids).lower();vl=any(t in low for t in("piccolo","vl","vision"))
 mid=next((x for x in ids if any(t in x.lower()for t in(("piccolo","vl")if vl else("nemotron","decision","jev")))),ids[0])
 return{_K13:b,"port":pt,"model":mid,"models":ids,"role":_K6 if vl else _K11,"supports_vision":vl}
def _disk_s1_installs():
 la=os.getenv("LOCALAPPDATA","").strip();rs,o=[],[None]*5;G=_K33
 if la:rs.append(Path(la)/"InvestorIntelligence/Models")
 rs.append(Path("D:/LLM"))
 for r in rs:
  if not try_call(r.is_dir,False):continue
  for i,cs in((1,("llama-cpu/llama-server.exe","llama-cpu/llama-server","Engines/llama-cpu/llama-server.exe","Engines/llama_cpu/llama-server.exe")),(0,(f"nemotron/{G}.gguf",f"Models/{G}/{G}.gguf",f"Models/{G}.gguf",f"{G}.gguf")),(2,("piccolo_vl/piccolo_vl_server.py","Engines/piccolo_vl/piccolo_vl_server.py")),(3,("piccolo_vl/.venv/Scripts/python.exe","piccolo_vl/.venv/bin/python","Engines/piccolo_vl/.venv/Scripts/python.exe","Engines/piccolo_vl/.venv/bin/python"))):
   for c in cs:
    if o[i]is None and try_call((r/c).is_file,False):o[i]=str(r/c)
  for c in("Piccolo-4B-VL","Models/Piccolo-4B-VL"):
   if o[4]is None and try_call(((r/c)/"model").is_dir,False):o[4]=str(r/c)
 return dict(zip(("nemotron_gguf","llama_server",_K30,_K31,_K32),o))
def detect_system_one(root=None,*,force_refresh=False):
 ek=(os.getenv("B33_NO_MODEL",""),os.getenv("B37_OFFLINE_NO_NETWORK",""),os.getenv("II_SYSTEM_ONE_URL",""),os.getenv("II_SYSTEM_ONE_VL_URL",""));tm=time.monotonic()
 with _S1_LOCK:
  if not force_refresh and(hit:=_S1_MEMO.get(ek))is not None and tm-hit[0]<15.0:return dict(hit[1])
 hw,inst=hardware_profile(root),_disk_s1_installs()
 if ek[0]=="1"or ek[1]=="1"or hw["ram_gb"]<5.0:
  res={"enabled":False,"mode":_K20,"reason":"DISABLED_BY_ENV_OR_RAM",_K11:None,_K6:None,"engines":[],"disk_installs":inst,"hardware":hw}
 else:
  cs=[]
  for u in(ek[2],ek[3],*(f"http://127.0.0.1:{p}"for p in _S1_PORTS),*(v[_K13]for v in _S1_SPAWNED.values())):
   if(b:=_loopback_base(u))and b not in cs:cs.append(b)
  with ThreadPoolExecutor(max_workers=4)as ex:es=[x for x in ex.map(_probe_s1_base,cs)if x is not None]
  re0=next((e for e in es if e[_K13]==_loopback_base(ek[2])),None)or next((e for e in es if e["role"]==_K11),None)
  ve0=next((e for e in es if e[_K13]==_loopback_base(ek[3])),None)or next((e for e in es if e["role"]==_K6),None)
  md="dual_complementary"if(re0 and ve0 and re0[_K13]!=ve0[_K13])else"single_nemotron"if re0 else"single_piccolo_vl"if ve0 else _K20
  res={"enabled":bool(re0 or ve0),"mode":md,_K11:re0,_K6:ve0,"engines":es,"disk_installs":inst,"hardware":hw}
 with _S1_LOCK:_S1_MEMO[ek]=(tm,res)
 return dict(res)
def shutdown_spawned_system_one():
 with _S1_LOCK:its=list(_S1_SPAWNED.values());_S1_SPAWNED.clear();_S1_MEMO.clear();_S1_DEC_MEMO.clear();_s1_db_close()
 for inf in its:
  if(pr:=inf.get("proc"))is not None and pr.poll()is None:
   with suppress(OSError):pr.terminate();pr.wait(timeout=5)
  if cp0:=inf.get("cfg_path"):
   with suppress(OSError):Path(cp0).unlink(missing_ok=True)
atexit.register(shutdown_spawned_system_one)
def _free_loopback_port():
 with socket.socket(socket.AF_INET,socket.SOCK_STREAM)as s:s.bind((_K24,0));return int(s.getsockname()[1])
def ensure_system_one_live(role="any",*,root=None,allow_spawn=False,wait_seconds=90.0):
 det=detect_system_one(root,force_refresh=allow_spawn)
 if not allow_spawn or os.getenv("B33_NO_MODEL")=="1"or os.getenv("B37_OFFLINE_NO_NETWORK")=="1":return det
 inst,hw,spw=det["disk_installs"],det["hardware"],False
 own=lambda p:bool(p and(la:=os.getenv("LOCALAPPDATA","").strip())and try_call(lambda:Path(p).resolve().is_relative_to((Path(la)/"InvestorIntelligence/Models").resolve()),False))
 if role in("any",_K11)and det[_K11]is None and hw["ram_gb"]>=7.0 and own(inst["llama_server"])and inst["nemotron_gguf"]and _K11 not in _S1_SPAWNED:
  pt=_free_loopback_port();pr=try_call(lambda:subprocess.Popen([inst["llama_server"],"-m",inst["nemotron_gguf"],"--host",_K24,"--port",str(pt),"-ngl","0","-c","4096","-t",str(max(1,min(8,hw["cpu_cores"]//2 or 1))),"--alias",_K33],stdin=subprocess.DEVNULL,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL,env={**os.environ,"CUDA_VISIBLE_DEVICES":""}))
  if pr is not None:_S1_SPAWNED[_K11]={"proc":pr,_K13:f"http://127.0.0.1:{pt}","cfg_path":None};spw=True
 if role in("any",_K6)and det[_K6]is None and hw["ram_gb"]>=5.0 and own(inst[_K30])and own(inst[_K31])and own(inst[_K32])and _K6 not in _S1_SPAWNED:
  pt=_free_loopback_port();md=Path(inst[_K32]);fd,cp0=tempfile.mkstemp(prefix="ii_piccolo_cfg_",suffix=".json");os.close(fd)
  Path(cp0).write_text(compact_json({"host":_K24,"port":pt,"dtype":"bfloat16","model_dir":str(md/"model"),"ocr_det":str(md/"ocr_det"),"ocr_rec":str(md/"ocr_rec")}),encoding=_K7)
  pr=try_call(lambda:subprocess.Popen([inst[_K31],"-B",inst[_K30]],stdin=subprocess.DEVNULL,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL,env={**os.environ,"CUDA_VISIBLE_DEVICES":"","HF_HUB_OFFLINE":"1","OMP_NUM_THREADS":str(max(1,min(6,hw["cpu_cores"]//2 or 1))),"PYTHONDONTWRITEBYTECODE":"1","PICCOLO_CONFIG":cp0}))
  if pr is not None:_S1_SPAWNED[_K6]={"proc":pr,_K13:f"http://127.0.0.1:{pt}","cfg_path":cp0};spw=True
  else:
   with suppress(OSError):Path(cp0).unlink(missing_ok=True)
 if spw:
  dl=time.monotonic()+wait_seconds
  while time.monotonic()<dl:
   det=detect_system_one(root,force_refresh=True)
   if(role==_K11 and det[_K11])or(role==_K6 and det[_K6])or(role=="any"and(det[_K11]or det[_K6])and all(_probe_s1_base(v[_K13])is not None for v in _S1_SPAWNED.values())):break
   time.sleep(0.5)
 return detect_system_one(root,force_refresh=True)if spw else det
def _s1_cache_db(root=None):
 if os.getenv("II_FAST_CACHE_DISABLE")=="1":return None
 fc,la=os.getenv("II_FAST_CACHE_DIR","").strip(),os.getenv("LOCALAPPDATA","").strip()
 d=Path(fc)if fc else(Path(la)/"InvestorIntelligence/Cache"if la else None)
 if d is None:return None
 if root is not None and(rr:=try_call(lambda:Path(root).resolve()))is not None and(dr:=try_call(d.resolve))is not None and(dr==rr or rr in dr.parents):return None
 try:
  assert_no_reparse(d,check_file=False);d.mkdir(parents=True,exist_ok=True);dbp=d/"system_one_cache.sqlite";assert_no_reparse(dbp,check_file=False)
  with _S1_LOCK:
   if _S1_DB[0]!=str(dbp):
    _s1_db_close();c=sqlite3.connect(str(dbp),timeout=5.0,check_same_thread=False);c.executescript("PRAGMA journal_mode=WAL;PRAGMA synchronous=NORMAL;PRAGMA busy_timeout=5000;CREATE TABLE IF NOT EXISTS s1_decisions (k TEXT PRIMARY KEY, mode TEXT NOT NULL, val TEXT NOT NULL, ts INTEGER NOT NULL)");_S1_DB[:]=[str(dbp),c]
   return _S1_DB[1]
 except Exception:return None
def _s1_db_close():
 with suppress(Exception):_S1_DB[1].close()
 _S1_DB[:]=[None,None]
def _norm_simplex(probs,keys):
 raw=[finite_float(probs.get(k))if isinstance(probs,Mapping)else None for k in keys]
 if any(v is None or v<-1e-6 for v in raw):return None
 pos=[max(0.0,float(v))for v in raw];s=sum(pos)
 return{k:round(v/s,6)for k,v in zip(keys,pos)}if 0.98<=s<=1.02 and s>0.0 else None
def _normalize_s1_questions(questions,instructions=""):
 out,meta,pre={},{},str(instructions or"").strip()
 for qid,q in(questions.items()if isinstance(questions,Mapping)else()):
  if not isinstance(q,Mapping):continue
  qt,qq=str(q.get(_K9)or _K12).lower(),str(q.get("instructions")or q.get(_K22)or"").strip()
  if pre:qq=f"{pre} {qq}".strip()
  if qt==_K8:out[qid]={_K9:_K8,"instructions":qq};meta[qid]=(_K8,())
  elif qt=="score":cr=list(q.get(_K26)or q.get("items")or());out[qid]={_K9:"score","instructions":qq,_K26:cr};meta[qid]=("score",tuple(str(x)for x in cr))
  else:
   cr=q.get(_K26);cm={str(k):str(v)for k,v in cr.items()}if isinstance(cr,Mapping)else{str(o):str(o)for o in(cr or q.get("options")or())}
   out[qid]={_K9:_K12,"instructions":qq,_K26:cm};meta[qid]=(_K12,tuple(cm.keys()))
 return out,meta
def _call_s1_engine(eng,payload,meta,*,has_images=False,timeout=15.0):
 if not(b:=_loopback_base(eng.get(_K13))):return None
 body=compact_json({**payload,"model":eng["model"]}).encode(_K7);hdrs={"Content-Type":_K25,"Accept":_K25,**({"TypeSafe-Danger-Zone-Images":"true"}if has_images else{})}
 raw=try_call(lambda:within(_LOOPBACK_OPENER.open(urllib.request.Request(f"{b}/v1/systemone",data=body,method="POST",headers=hdrs),timeout=timeout),lambda r:read_bounded_stream(r,1048576)))
 doc=try_call(lambda:json.loads(raw.decode(_K7)),None)if raw else None
 if not isinstance(doc,Mapping)or not isinstance(am:=doc.get(_K21),Mapping):return None
 out={}
 for qid,(qt,keys)in meta.items():
  if not isinstance(a:=am.get(qid),Mapping):return None
  if qt==_K8:
   p=finite_float(a.get(_K8))
   if p is None or not(-1e-6<=p<=1.0+1e-6):return None
   p=min(1.0,max(0.0,float(p)));cf=finite_float(a.get(_K16));out[qid]=_nl(p,cf if cf is not None and 0.0<=cf<=1.0 else abs(2.0*p-1.0))
  elif qt==_K12:
   pr=_norm_simplex(a.get(_K23),keys)
   if pr is None or not keys:return None
   out[qid]=_ch(pr,keys)
  elif qt=="score":
   ik=tuple(str(i)for i in range(len(keys)))
   if keys and(pr:=_norm_simplex(a.get(_K23),ik))is not None:
    out[qid]=_sv(pr,len(keys))
   elif isinstance(sc:=a.get("scores"),Mapping)and len(sm:={k:round(min(1.0,max(0.0,float(v))),6)for k in keys if(v:=finite_float(sc.get(k)))is not None})==len(keys):
    out[qid]=_ss(sm)
   else:return None
 return out
_ORIG_CALL_S1=_call_s1_engine
_nl=lambda p,cf:{_K9:_K8,_K8:round(p,6),"verdict":p>=0.5,_K16:round(cf,6)}
_ch=lambda pr,keys:{_K9:_K12,_K12:(b:=max(keys,key=lambda k:(pr[k],-keys.index(k)))),_K23:pr,_K16:pr[b]}
_sv=lambda pr,n:{_K9:"score","score":round(sv:=sum(i*pr[str(i)]for i in range(n)),6),"norm":round(sv/max(1,n-1),6),_K23:pr,_K16:max(pr.values())}
_ss=lambda sm:{_K9:"score","scores":sm,_K16:round(sum(abs(2.0*v-1.0)for v in sm.values())/max(1,len(sm)),6)}
_tg=lambda me:min(768,max(640,try_call(lambda:int(me),728)))
def _prep_vl_image(raw,max_edge=728):
 b=bytes(raw);fmt="png"if b[:8]==b"\x89PNG\r\n\x1a\n"else"jpeg"if b[:2]==b"\xff\xd8"else"webp"if b[:4]==b"RIFF"else"png";tg=_tg(max_edge)
 def _go():
  from PIL import Image,ImageOps
  with Image.open(io.BytesIO(b))as im0:
   im=ImageOps.exif_transpose(im0)
   if im.mode in("RGBA","LA")or(im.mode=="P"and"transparency"in im.info):
    ra=im.convert("RGBA");bg=Image.new("RGB",ra.size,(255,255,255));bg.paste(ra,mask=ra.split()[3]);im=bg
   else:im=im.convert("RGB")
   w,h=im.size;mx=max(w,h);s=tg/float(mx)if mx>tg else 1.0;nw=min(756,max(28,int(round(w*s/28.0))*28));nh=min(756,max(28,int(round(h*s/28.0))*28))
   if(nw,nh)!=(w,h):im=im.resize((nw,nh),Image.Resampling.LANCZOS)
   buf=io.BytesIO();im.save(buf,format="JPEG",quality=85,subsampling=0);return buf.getvalue(),"jpeg",(nw,nh)
 return try_call(_go,(b,fmt,None))
def _s1_cache_get(ck,root,mode):
 if not ck or _call_s1_engine is not _ORIG_CALL_S1 or os.getenv("II_FAST_CACHE_DISABLE")=="1":return None
 with _S1_LOCK:hit=_S1_DEC_MEMO.get(ck)
 if hit and(cd:=try_call(lambda:json.loads(hit[1]))):return{"status":"OK","cached":True,"mode":mode,"engine":hit[0],_K21:cd}
 if(conn:=_s1_cache_db(root))is None:return None
 with _S1_LOCK:
  row=try_call(lambda:conn.execute("SELECT mode, val FROM s1_decisions WHERE k = ?",(ck,)).fetchone())
  if row and(cd:=try_call(lambda:json.loads(row[1]))):
   if len(_S1_DEC_MEMO)>=512:_S1_DEC_MEMO.clear()
   _S1_DEC_MEMO[ck]=(row[0],row[1]);return{"status":"OK","cached":True,"mode":mode,"engine":row[0],_K21:cd}
def _s1_cache_put(ck,eng,val,root):
 if not ck or _call_s1_engine is not _ORIG_CALL_S1 or os.getenv("II_FAST_CACHE_DISABLE")=="1":return
 js=compact_json(val)
 with _S1_LOCK:
  if len(_S1_DEC_MEMO)>=512:_S1_DEC_MEMO.clear()
  _S1_DEC_MEMO[ck]=(eng,js)
 if(conn:=_s1_cache_db(root))is not None:
  with _S1_LOCK,suppress(Exception):conn.execute("INSERT OR REPLACE INTO s1_decisions (k, mode, val, ts) VALUES (?, ?, ?, ?)",(ck,eng,js,int(time.time())));conn.commit()
def combine_system_one_answers(a_pri,a_sec,meta,weight_primary=0.6):
 if a_sec is None:return a_pri
 if a_pri is None:return a_sec
 w1=min(1.0,max(0.0,float(weight_primary)));w2=1.0-w1;out={}
 for qid,(qt,keys)in meta.items():
  a1,a2=a_pri[qid],a_sec[qid]
  mx=lambda ks:(lambda raw:{k:round(v/(sum(raw.values())or 1.0),6)for k,v in raw.items()})({k:w1*a1[_K23][k]+w2*a2[_K23][k]for k in ks})
  if qt==_K8:p=min(1.0,max(0.0,w1*a1[_K8]+w2*a2[_K8]));out[qid]={**_nl(p,abs(2.0*p-1.0)),"agreement":a1.get("verdict")==a2.get("verdict")}
  elif qt==_K12:out[qid]={**_ch(mx(keys),keys),"agreement":a1.get(_K12)==a2.get(_K12)}
  elif _K23 in a1 and _K23 in a2:out[qid]=_sv(mx(tuple(str(i)for i in range(len(keys)))),len(keys))
  elif"scores"in a1 and"scores"in a2:out[qid]=_ss({k:round(min(1.0,max(0.0,w1*a1["scores"][k]+w2*a2["scores"][k])),6)for k in keys})
  else:out[qid]=a1
 return out
def system_one_decide(state,questions,*,instructions="",root=None,fallback=None,cross_check=False,assets=None,allow_spawn=False,timeout=15.0,_det=None,_nocache=False):
 fb=lambda r="STANDALONE_FALLBACK":{"status":"FALLBACK","mode":_K20,"engine":_K20,"reason":r,_K21:fallback()if callable(fallback)else(fallback or{})}
 nq,meta=_normalize_s1_questions(questions,instructions)
 if not nq:return fb("EMPTY_QUESTIONS")
 hi=bool(assets);det=_det or ensure_system_one_live(_K6 if hi else"any",root=root,allow_spawn=allow_spawn)
 if not det["enabled"]:return fb(det.get("reason")or"NO_ENGINE_ONLINE")
 if hi and det[_K6]is None:return fb("NO_VISION_VL_ONLINE")
 asig={str(k):sha256_hex(compact_json(v).encode(_K7))for k,v in sorted((assets or{}).items())}if hi else None
 pri=det[_K6]if hi else det[_K11]or det[_K6];alt=det[_K6]if(not hi and det[_K11]and det[_K6]and det[_K11][_K13]!=det[_K6][_K13])else None;sec=alt if cross_check else None;pe=pri["model"]+(f"+{sec['model']}"if sec else"")
 ck=None if _nocache else sha256_hex(canon_bytes({"m":det["mode"],"e":pe,"s":state,"q":nq,"x":bool(cross_check),**({"a":asig}if hi else{})}))
 if(hit:=_s1_cache_get(ck,root,det["mode"]))is not None:return hit
 pl={"state":state,"questions":nq,**({"assets":assets}if hi else{})}
 if hi:
  av=_call_s1_engine(pri,pl,meta,has_images=True,timeout=max(timeout,45.0))
  if av is None:return fb("VISION_CALL_FAILED")
  _s1_cache_put(ck,pe,av,root);return{"status":"OK","cached":False,"mode":det["mode"],"engine":pe,_K21:av}
 if sec:
  with ThreadPoolExecutor(max_workers=2)as ex:f2=ex.submit(_call_s1_engine,sec,pl,meta,timeout=max(timeout,25.0));a1=_call_s1_engine(pri,pl,meta,timeout=timeout);a2=f2.result()
  if a1 is None:a1,a2,pri,sec=a2,None,sec,None
 else:
  a1,a2=_call_s1_engine(pri,pl,meta,timeout=timeout),None
  if a1 is None and alt:a1,pri=_call_s1_engine(alt,pl,meta,timeout=timeout),alt
 if a1 is None:return fb("ENGINE_CALL_FAILED")
 fa=combine_system_one_answers(a1,a2,meta,0.6)if a2 is not None else a1;ue=f"{pri['model']}+{sec['model']}"if a2 is not None else pri["model"]
 if ue==pe:_s1_cache_put(ck,ue,fa,root)
 return{"status":"OK","cached":False,"mode":det["mode"],"engine":ue,"dual_consensus":a2 is not None,_K21:fa}
def _fill_vl_complete(res):
 am=res.get(_K21)
 if isinstance(am,dict)and isinstance(dc:=am.get("defect_class"),Mapping)and"card_complete"not in am:
  pr=dc.get(_K23)if isinstance(dc.get(_K23),Mapping)else{};p0=round(min(1.0,max(0.0,float(finite_float(pr.get(_K28))or 0.0))),6)
  am["card_complete"]={**_nl(p0,abs(2.0*p0-1.0)),"verdict":dc.get(_K12)==_K28 and p0>=0.5}
 return res
def system_one_visual_audit(image_source,*,symbol="",expected_summary="",root=None,allow_spawn=False,timeout=None,max_edge=728,_prepped=None,_det=None):
 raw=image_source if isinstance(image_source,(bytes,bytearray))else try_call(lambda:Path(image_source).read_bytes())
 if not raw or len(raw)>12_000_000:return{"status":"INVALID_IMAGE","mode":_K20,"engine":_K20,_K21:{}}
 sym,tg=str(symbol or"").upper(),_tg(max_edge);det=_det or ensure_system_one_live(_K6,root=root,allow_spawn=allow_spawn);vk=_vk(det,sha256_hex(bytes(raw)),sym,expected_summary,tg)
 if vk and(hit:=_s1_cache_get(vk,root,det["mode"]))is not None:return _vl_hit(hit)
 rb,fmt,sz=_prepped if _prepped is not None else _prep_vl_image(raw,tg)
 cr={_K28:"Complete Chinese stock card with valid returns, localized industry, clean percentages, and valid confidence/bottleneck data.","FALSE_UNDER_2Y_OR_JUMP_WIPE":"Shows '股價歷史不足兩年' or wiped 1Y/2Y returns on a multi-year listing.","RAW_SIC_OR_TEXT_DEFECT":"Shows raw 'sic-' code, '+0.0%'/'-0.0%', duplicate '非已簽約', or '來源無｜時點未知'.","DATE_SHIFT_OR_MISSING_BOTTLENECK":"Shows shifted prior-day close date or lacks bottleneck supply-chain section."}
 res=_fill_vl_complete(system_one_decide({_K10:sym,"card_image":"<image:1>",**({"expected":expected_summary}if expected_summary else{})},{"defect_class":{_K9:_K12,_K22:"Classify the visual state of <image:1>.",_K26:cr}},instructions="Inspect <image:1> with OCR and layout reading before judging completeness.",root=root,assets={"<image:1>":{_K9:"image","format":fmt,"data_base64":base64.b64encode(rb).decode("ascii")}},allow_spawn=allow_spawn,timeout=(45.0 if sz else 90.0)if timeout is None else timeout,_det=det,_nocache=True,fallback={"defect_class":{_K9:_K12,_K12:_K28,_K23:{k:0.5 if k==_K28 else round(0.5/3,6)for k in cr},_K16:0.0}}))
 if sz:res["resized_wh"]=list(sz)
 if vk and res.get("status")=="OK":_s1_cache_put(vk,res["engine"],{**res[_K21],**({"_wh":list(sz)}if sz else{})},root)
 return res
_vk=lambda det,h,sym,exp,tg:sha256_hex(canon_bytes({"v":"vl3","b":h,"s":sym,"e":exp,"g":tg,"m":det["mode"],"md":det[_K6]["model"]}))if det["enabled"]and det[_K6]is not None else None
def _vl_hit(hit):
 if w:=hit[_K21].pop("_wh",None):hit["resized_wh"]=w
 return _fill_vl_complete(hit)
def system_one_visual_audit_batch(items,*,root=None,allow_spawn=False,timeout=None,max_edge=728):
 tg=_tg(max_edge);norm=[(x["image"],str(x.get(_K10)or""),str(x.get("expected_summary")or""))if isinstance(x,Mapping)else(x[0],str(x[1])if len(x)>1 else"",str(x[2])if len(x)>2 else"")if isinstance(x,(tuple,list))else(x,"","")for x in items]
 raws=[im if isinstance(im,(bytes,bytearray))else try_call(lambda p=im:Path(p).read_bytes())for im,_,_ in norm];uniq,out={},[None]*len(norm)
 for i,(raw,(_,sym,exp))in enumerate(zip(raws,norm)):
  k=(sha256_hex(bytes(raw)),sym.upper(),exp)if raw and len(raw)<=12_000_000 else None
  if k is not None:uniq.setdefault(k,[raw,sym,exp,[]])[3].append(i)
  else:out[i]={"status":"INVALID_IMAGE","mode":_K20,"engine":_K20,_K21:{}}
 if uniq:
  det=ensure_system_one_live(_K6,root=root,allow_spawn=allow_spawn);todo=[]
  for k,(raw,sym,exp,idxs)in uniq.items():
   if(vk:=_vk(det,k[0],k[1],exp,tg))and(hit:=_s1_cache_get(vk,root,det["mode"]))is not None:_fan(out,idxs,_vl_hit(hit))
   else:todo.append((raw,sym,exp,idxs))
  if todo:
   with ThreadPoolExecutor(max_workers=min(4,max(1,len(todo))))as ex:preps=list(ex.map(lambda t:_prep_vl_image(t[0],tg),todo))
   for(raw,sym,exp,idxs),pr in zip(todo,preps):
    _fan(out,idxs,system_one_visual_audit(raw,symbol=sym,expected_summary=exp,root=root,allow_spawn=allow_spawn,timeout=timeout,max_edge=tg,_prepped=pr,_det=det))
 return out
def _fan(out,idxs,r):
 for n,j in enumerate(idxs):out[j]=r if n==0 else json.loads(compact_json(r))
