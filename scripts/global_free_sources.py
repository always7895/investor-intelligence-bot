import hashlib,json,posixpath,re,sys,time,urllib.request;from concurrent.futures import ThreadPoolExecutor;from datetime import datetime,timedelta,timezone;from pathlib import Path;from urllib.parse import unquote,urlsplit
ROOT=Path(__file__).resolve().parents[1];str(ROOT/'scripts')in sys.path or sys.path.insert(0,str(ROOT/'scripts'))
import core_primitives as cp;from core_primitives import NoRedirectHandler,_SSL_CTX,atomic_write_bytes,check_https_url,finite_float,parse_iso_day,read_bounded_stream,read_shared,req
_PC=cp.py_cat();_K=_PC['os_gfs'].split('\t');_A,_C,_D='disposition','tw_regulatory','urls'
CFG=json.loads((ROOT/_K[0]).read_text('utf-8'));SRC,_g,ALLOWED=CFG['sources'],CFG[_K[3]],frozenset(CFG[_K[4]]);_q=[f for r in _g.values()for f in r if f[0]!='_'];_a=ROOT/CFG[_K[5]];_HEADERS={'User-Agent':_K[1],'Accept':_K[2]};_OPENER=urllib.request.build_opener(NoRedirectHandler(),urllib.request.HTTPSHandler(context=_SSL_CTX))
for _m in SRC.values():_m[_D]={k:v if v[:8]=='https://'else _m['base']+v for k,v in _m[_D].items()}
_assert_allowed_host=lambda u:check_https_url(u,allowed_hosts=ALLOWED).hostname
def _http_get(u):
 _assert_allowed_host(u)
 with _OPENER.open(urllib.request.Request(u,headers=_HEADERS),timeout=90)as b:return read_bounded_stream(b,16000000)
def _i(src,fetch,cd,key):
 b=SRC[src][_D][key];_assert_allowed_host(b);a=cd and Path(cd)/(hashlib.sha256(b.encode()).hexdigest()[:32]+'.bin')
 if a and a.is_file()and time.time()-a.stat().st_mtime<SRC[src][_K[6]]:return read_shared(a)
 c=fetch(b);a and _rows(c)and atomic_write_bytes(a,c);return c
def _rows(raw):a=json.loads(raw.decode('utf-8-sig'));return[dict(zip(a['fields'],r))for r in a.get('data')or[]]if isinstance(a,dict)else a
_b=lambda a:finite_float(a.replace(',','').strip()if isinstance(a,str)else a,allow_str=True)
def fetch_taiwan_full_market(cache_dir=_a,fetch_fn=None):
 i=[(s,d)for s in('twse','tpex')for d in SRC[s][_D]]
 with ThreadPoolExecutor(8)as c:r=[f.exception()or f.result()for f in[c.submit(lambda j:_rows(_i(j[0],fetch_fn or _http_get,cache_dir,j[1])),j)for j in i]]
 e,l=[j for j,f in zip(i,r)if isinstance(f,Exception)],{}
 for(g,d),f in zip(i,r):
  for o in()if(g,d)in e else f:
   if not(p:=next((str(o[k]).strip()for k in CFG[_K[7]]if o.get(k)),'')):continue
   b=l.setdefault(p+SRC[g]['suffix'],{**dict.fromkeys(_q),_K[8]:{'source_id':g,'roles':[],_K[9]:[x for s,x in e if s==g]}});b[_K[8]]['roles'].append(d)
   for a,q in _g[d].items():
    m=next((v for x in q for k,v in o.items()if str(k).strip().startswith(x)),None)
    if(h:=str(m).strip()or None if m is not None and'name'in a else _b(m))is not None:b[a]=h
 for b in l.values():
  n=b.pop('_rev',None);b['name_zh']=b['name_zh']or b.pop('_name',None)
  for a,w in('gm_pct','_gp'),('om_pct','_op'),('nm_pct','_ni'):
   if(h:=b.pop(w,None))is not None and b[a]is None and n and n>0:b[a]=round(100*h/n,2)
 return l
_h=lambda a:[d for y,m,x in re.findall(_K[10],str(a or''))if(d:=parse_iso_day(f"{int(y)+1911}-{m}-{x}"))is not None]
def parse_tw_regulatory_notices(payloads,as_of=None):
 req(bool(payloads),_K[11]);h,as_of={},as_of or datetime.now(timezone(timedelta(hours=8))).date()
 for c,i in payloads.items():
  a=json.loads(i.decode('utf-8-sig'));req(isinstance(a,list)and all(isinstance(r,dict)for r in a)and(not a or any(k in r for r in a for k in('Code',_K[12]))),_K[11]+':'+c);e,g='.TW'if c.startswith('twse')else'.TWO',_A if c.endswith(_A)else'attention'
  for r in a:
   f=str(r.get('Code')or r.get(_K[12])or'').strip().upper();d,b=_h(r.get(_K[13]))if g==_A else[],_h(r.get('Date'))
   if re.fullmatch(_K[14],f)and not(len(d)>=2 and not d[0]<=as_of<=d[1])and not(b and b[0]>as_of):h.setdefault(f+e,{'attention':False,_A:False})[g]=True
 return h
def fetch_tw_regulatory_notices(cache_dir=_a,fetch_fn=None,as_of=None):
 if as_of is not None and as_of<datetime.now(timezone.utc).date():return
 a,d=SRC[_C][_K[15]],fetch_fn or _http_get
 def b(e):req('..'not in(f:=unquote(urlsplit(e).path)).split('/')and posixpath.normpath(f).startswith(a.get(_assert_allowed_host(e),'\x00')),_K[16]);return d(e)
 try:return parse_tw_regulatory_notices({c:_i(_C,b,cache_dir,c)for c in SRC[_C][_D]},as_of)
 except Exception:return
