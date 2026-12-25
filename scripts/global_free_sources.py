_A,_B,_C,_D,_E='disposition','SecuritiesCompanyCode','tw_regulatory','urls','source_meta'
import sys as _sys_p,pathlib as _pl_p;_sd_p=str(_pl_p.Path(__file__).resolve().parent);_sd_p in _sys_p.path or _sys_p.path.insert(0,_sd_p);import hashlib,json,posixpath,re,time,urllib.request;from concurrent.futures import ThreadPoolExecutor;from datetime import date,datetime,timedelta,timezone;from pathlib import Path;from urllib.parse import unquote,urlsplit;from core_primitives import NoRedirectHandler,_SSL_CTX,atomic_write_bytes,check_https_url,finite_float,parse_iso_day,read_bounded_stream,read_shared,req;ROOT=Path(__file__).resolve().parents[1];CFG=json.loads((ROOT/'config/global-free-sources-v1.json').read_text('utf-8'));SRC=CFG['sources'];_g=CFG['taiwan_fields'];ALLOWED=frozenset(CFG['allowed_hosts']);_q=[f for role in _g.values()for f in role if f[0]!='_'];_a=ROOT/CFG['default_cache_dir'];_HEADERS={'User-Agent':'InvestorIntelligence/12.0.0 (+public-research)','Accept':'application/json,*/*'};_OPENER=urllib.request.build_opener(NoRedirectHandler(),urllib.request.HTTPSHandler(context=_SSL_CTX))
for _m in SRC.values():_m[_D]={k:v if v[:8]=='https://'else _m['base']+v for k,v in _m[_D].items()}
_assert_allowed_host=lambda url:check_https_url(url,allowed_hosts=ALLOWED).hostname
def _http_get(url):
 _assert_allowed_host(url)
 with _OPENER.open(urllib.request.Request(url,headers=_HEADERS),timeout=90)as b:return read_bounded_stream(b,16000000)
def _i(src,fetch,cache_dir,key):
 b=SRC[src][_D][key];_assert_allowed_host(b);a=cache_dir and Path(cache_dir)/(hashlib.sha256(b.encode()).hexdigest()[:32]+'.bin')
 if a and a.is_file()and time.time()-a.stat().st_mtime<SRC[src]['ttl_seconds']:return read_shared(a)
 c=fetch(b);a and _rows(c)and atomic_write_bytes(a,c);return c # never keep an error page or an empty list for 6 hours
def _rows(raw):a=json.loads(raw.decode('utf-8-sig'));return[dict(zip(a['fields'],r))for r in a.get('data')or[]]if isinstance(a,dict)else a
_b=lambda a:finite_float(a.replace(',','').strip()if isinstance(a,str)else a,allow_str=True)
def fetch_taiwan_full_market(cache_dir=_a,fetch_fn=None):
 i=[(s,d)for s in('twse','tpex')for d in SRC[s][_D]]
 with ThreadPoolExecutor(8)as c:r=[f.exception()or f.result()for f in[c.submit(lambda j:_rows(_i(j[0],fetch_fn or _http_get,cache_dir,j[1])),j)for j in i]]
 e=[j for j,f in zip(i,r)if isinstance(f,Exception)];l={}
 for(g,d),f in zip(i,r):
  for o in[]if(g,d)in e else f:
   if not(p:=next((str(o[k]).strip()for k in CFG['taiwan_code_keys']if o.get(k)),'')):continue
   b=l.setdefault(p+SRC[g]['suffix'],{**dict.fromkeys(_q),_E:{'source_id':g,'roles':[],'failed_roles':[r for s,r in e if s==g]}});b[_E]['roles'].append(d)
   for a,q in _g[d].items():
    m=next((v for x in q for k,v in o.items()if str(k).strip().startswith(x)),None)
    if(h:=str(m).strip()or None if m is not None and'name'in a else _b(m))is not None:b[a]=h
 for b in l.values():
  n=b.pop('_rev',None);b['name_zh']=b['name_zh']or b.pop('_name',None)
  for a,w in('gm_pct','_gp'),('om_pct','_op'),('nm_pct','_ni'):
   if(h:=b.pop(w,None))is not None and b[a]is None and n and n>0:b[a]=round(100*h/n,2)
 return l
_h=lambda a:[dt for y,m,d in re.findall(r"(\d{3})[/.-]?(\d{2})[/.-]?(\d{2})",str(a or''))if(dt:=parse_iso_day(f"{int(y)+1911}-{m}-{d}"))is not None]
def parse_tw_regulatory_notices(payloads,as_of=None):
 req(bool(payloads),'TW_REGULATORY_SCHEMA');h={};as_of=as_of or datetime.now(timezone(timedelta(hours=8))).date()
 for c,i in payloads.items():
  a=json.loads(i.decode('utf-8-sig'));req(isinstance(a,list)and all(isinstance(r,dict)for r in a)and(not a or any(k in r for r in a for k in('Code',_B))),'TW_REGULATORY_SCHEMA:'+c);e='.TW'if c.startswith('twse')else'.TWO';g=_A if c.endswith(_A)else'attention'
  for r in a:
   f=str(r.get('Code')or r.get(_B)or'').strip().upper();d=_h(r.get('DispositionPeriod'))if g==_A else[];b=_h(r.get('Date'))
   if re.fullmatch(r'(?:[1-9][0-9]{3}|00[0-9]{2,4})[A-Z]?',f)and not(len(d)>=2 and not d[0]<=as_of<=d[1])and not(b and b[0]>as_of):h.setdefault(f+e,{'attention':False,_A:False})[g]=True
 return h
def fetch_tw_regulatory_notices(cache_dir=_a,fetch_fn=None,as_of=None):
 if as_of is not None and as_of<datetime.now(timezone.utc).date():return
 a=SRC[_C]['path_prefixes'];d=fetch_fn or _http_get
 def b(e):req('..'not in(f:=unquote(urlsplit(e).path)).split('/')and posixpath.normpath(f).startswith(a.get(_assert_allowed_host(e),'\x00')),'TW_REGULATORY_URL_REFUSED');return d(e)
 try:return parse_tw_regulatory_notices({c:_i(_C,b,cache_dir,c)for c in SRC[_C][_D]},as_of)
 except Exception:return
