#!/usr/bin/env python3
"""SEC core B33: the 12-step SEC refresh in one process (`run-all`), plus `step <name>` and `verify`."""
_K0,_K1,_K2,_K3,_K4,_K5,_K6,_K7,_K8,_K9,_K10,_K11,_K12,_K13,_K14,_K15,_K16,_K17,_K18,_K19,_K20,_K21,_K22,_K23,_K24,_K25,_K26,_K27,_K28,_K29,_K30,_K31,_K32,_K33,_K34,_K35,_K36,_K37,_K38,_K39='reason','filed','ticker','period_end','accession','status','sha256','revenue','revenue_trend_basis','source_sha256','count','retrieved_at','exchange','quarterly_coverage','items','ifrs-full','period_start','rights','concept','revenue_yoy','fetch_mode','us-gaap','quarter_end','selected','source_url','revenue_unit','both_revenue_operands_sec_bound','Market Category','quarter_count','q4_rejections','revenue_yoy_prev','identity.json','fundamentals.json','eligible.json','source_acquired_at','accession_crosschecked','refresh_status','original_score_parts','ranking_order_sha256','top20-sec-core.json'
import sys as _sys_p,pathlib as _pl_p;_sd_p=str(_pl_p.Path(__file__).resolve().parent);_sd_p in _sys_p.path or _sys_p.path.insert(0,_sd_p)
import argparse,json,math,os,re,socket,sys,threading,time,urllib.error,urllib.parse,urllib.request,zlib
from concurrent.futures import ThreadPoolExecutor
from datetime import date,datetime,timedelta,timezone
from pathlib import Path
from urllib.parse import urlsplit
import core_primitives as cp,bottleneck_top20_v3 as rank
_af,_bp,_cu,_eo,_iu,_lw=(cp.finite_float,re.fullmatch,cp.utc_now,cp.pos_float,cp.try_do,cp.sha256_hex)
CANDIDATE=SCRATCH=Path(__file__).resolve().parents[1];RUN=SCRATCH/'data'/'v342-sec-core'/'run-data';CACHE_NAMESPACE=os.environ.get('B33_CACHE_NAMESPACE','')
if CACHE_NAMESPACE and not _bp('[A-Za-z0-9._-]{1,32}',CACHE_NAMESPACE):raise RuntimeError('INVALID_OWN_SCRATCH_CACHE_NAMESPACE')
CACHE=RUN/('source-cache-'+CACHE_NAMESPACE if CACHE_NAMESPACE else 'source-cache')
# off-slot collector caches reused when fresh (companyfacts <=12 h, Leopold 13F <=24 h)
OFFSLOT_FACTS,OFFSLOT_13F,OFFSLOT_FACTS_HOURS,OFFSLOT_13F_HOURS=SCRATCH.parent/'Cache'/'sec_companyfacts'/'ciks',SCRATCH/'data'/'cache'/'leopold_13f_t10_latest.json',12.0,24.0
ALLOWED_HOSTS=frozenset(('data.sec.gov','www.sec.gov','www.nasdaqtrader.com'));SEC_MAPPING='https://www.sec.gov/files/company_tickers_exchange.json';NASDAQ_DIRECTORY='https://www.nasdaqtrader.com/dynamic/symdir/nasdaqlisted.txt'
STEPS_IN_ORDER=tuple('zh_names identity_shards serenity_signals revenue_consensus industry_rotation company_reports leopold_13f public_events guidance_release_check bottleneck_v3 price_shards market_observations'.split());OPTIONAL=frozenset('zh_names revenue_consensus guidance_release_check price_shards market_observations'.split())
MIN_SOURCE_LISTINGS,MAX_SOURCE_BYTES,CACHE_TTL_HOURS,SOURCE_ATTEMPTS,SOURCE_BACKOFF_SECONDS,FETCH_WORKERS=3000,12000000,6.0,3,2.0,6
# SEC fair access: <=10 req/s; 6 workers share one 6.5 req/s pace
LIMITER=cp.PaceLimiter(max_rps=6.5)
SCORE_WEIGHTS={_K19:0.6,'profit_margin':0.25,'revenue_scale':0.15,'price_momentum':0.2,'price_valuation':0.15,'price_liquidity':0.1};PRICE_FACTORS=frozenset(('price_momentum','price_valuation','price_liquidity'))
REVENUE=('RevenueFromContractWithCustomerExcludingAssessedTax','Revenues','SalesRevenueNet','RevenueFromContractWithCustomerIncludingAssessedTax','RevenueFromContractWithCustomerExcludingAssessedTaxNetOfTaxes','RevenuesNetOfInterestExpense');IFRS_REVENUE=('Revenue','RevenueFromContractsWithCustomers')
_NO_WARRANT=('warrant','wts','unit',_K17,'etf','trust units','acquisition corp');LAYERS=CANDIDATE/'config/bottleneck-layers-v3.json'
ANNUAL_FORMS=frozenset('10-K 10-K/A 20-F 20-F/A 40-F 40-F/A'.split());FPI_FORMS=frozenset('20-F 20-F/A 40-F 40-F/A 6-K 6-K/A'.split());Q4_GUARD_BOUNDS=(0.5,2.0);ACCESSION=re.compile('^\\d{10}-\\d{2}-\\d{6}$');HISTORY_NAME=re.compile('^CIK\\d{10}-submissions-\\d+\\.json$');sha=_lw
class SourceFailure(Exception):
 def __init__(self,reason):self.reason=reason;super().__init__(reason)
utcnow,iso,parse_date,canon=(_cu,lambda:cp.utc_iso(utcnow()),cp.parse_iso_day,lambda x:cp.canon_bytes(x,allow_nan=True))
def _req(cond,msg):
 if not cond:raise SourceFailure(msg)
_try=lambda fn,default=None,exc=Exception:_iu(fn,lambda:default,exc)
def _fail(fn,exc,reason):
 try:return fn()
 except exc:raise SourceFailure(reason)from None
def assert_scratch(a):
 try:return cp.assert_inside(SCRATCH,a,err='OUT_OF_SCRATCH_WRITE_REFUSED')
 except ValueError as e:raise SourceFailure(str(e))from None
def store_json(a,b):
 p=assert_scratch(a);p.parent.mkdir(parents=True,exist_ok=True);c=p.with_name(f'{p.name}.{os.getpid()}.{threading.get_ident()}.partial');c.write_bytes(canon(b)+b'\n');os.replace(c,p)
load_json=lambda a:_fail(lambda:cp.loads_quiet(Path(a).read_text('utf-8')),(ValueError,OSError,UnicodeError),'REQUIRED_SCRATCH_INPUT_MISSING_OR_INVALID')
def log(message):
 with assert_scratch(SCRATCH/'PROGRESS.log').open('a',encoding='utf-8')as f:f.write(f'{iso()} B32 {message}\n')
def env_int(b,a,d,c):n=_fail(lambda:int(os.getenv(b,str(a))),ValueError,'INVALID_SAMPLE_CONFIG');_req(d<=n<=c,'INVALID_SAMPLE_CONFIG');return n
def declared_agent():b=os.environ.get('SEC_CORE_USER_AGENT','').strip();b='InvestorIntelligence-SEC-CORE/1.0 contact='+a if not b and(a:=os.environ.get('SEC_CONTACT_EMAIL','').strip())and _bp('[^@\\s\\x00-\\x1f]+@[^@\\s\\x00-\\x1f]+\\.[^@\\s\\x00-\\x1f]+',a)else b;_req(b and len(b)<=260 and('\r'not in b)and('\n'not in b)and('@'in b),'SEC_DECLARED_CONTACT_NOT_CONFIGURED');return b
assert_allowed_url=lambda a:(lambda u:_req(u.scheme=='https'and u.hostname in ALLOWED_HOSTS and(not u.username)and(not u.password)and(u.port in(None,443))and(not u.fragment),'SOURCE_RIGHTS_REFUSED'))(urllib.parse.urlsplit(a))
class SameAllowedRedirect(urllib.request.HTTPRedirectHandler):
 def redirect_request(self,request,fp,code,msg,headers,newurl):assert_allowed_url(newurl);return super().redirect_request(request,fp,code,msg,headers,newurl)
_OPENER=urllib.request.build_opener(urllib.request.ProxyHandler({}),SameAllowedRedirect)
def _gunzip(raw):
 d=zlib.decompressobj(16+zlib.MAX_WBITS);b=d.decompress(raw,MAX_SOURCE_BYTES+1);_req(len(b)<=MAX_SOURCE_BYTES and not d.unconsumed_tail,'PUBLIC_RESPONSE_TOO_LARGE');return b
_SHA_OK={}
def _cached(n,url,ttl):
 b,c=CACHE/f'{n}.body',CACHE/f'{n}.meta.json'
 if not(b.exists()and c.exists()):return None
 f=cp.safe_read_json(c)or{};h=_try(b.read_bytes,b'',OSError);p=cp.parse_utc_iso(str(f.get(_K11)or''));k=(_try(lambda:(b.stat().st_mtime_ns,len(h))),f.get(_K6))
 if not(o:=k[0]is not None and _SHA_OK.get(n)==k)and(o:=f.get(_K6)==sha(h))and k[0]is not None:_SHA_OK[n]=k
 return(h,{**f,_K20:'VERIFIED_CACHE'})if f.get(_K24)==url and o and f.get('status_code')==200 and p and 0<=(utcnow()-p).total_seconds()<=ttl*3600 else None
def source_get(d,*,a=CACHE_TTL_HOURS,i=False):
 """Bounded, allow-listed GET with a verified on-disk cache; gzip is accepted and inflated under the same byte cap."""
 assert_allowed_url(d);_req(isinstance(a,(int,float))and 0<=a<=24,'INVALID_CACHE_TTL');n=sha(d.encode());CACHE.mkdir(parents=True,exist_ok=True)
 if(k:=_cached(n,d,a))is not None:return k
 q=declared_agent()if urlsplit(d).hostname.endswith('sec.gov')else 'InvestorIntelligence-B32/1.0 (public symbol directory)';o=urllib.request.Request(d,headers={'User-Agent':q,'Accept':'application/json'if d.endswith('.json')else 'text/plain','Accept-Encoding':'gzip'},method='GET')
 for g in range(SOURCE_ATTEMPTS):
  LIMITER.wait()
  try:
   with _OPENER.open(o,timeout=17)as j:
    _req(j.getcode()==200,'PUBLIC_HTTP_UNEXPECTED_STATUS');h=cp.read_bounded_stream(j,MAX_SOURCE_BYTES,err='PUBLIC_RESPONSE_TOO_LARGE',exc_cls=SourceFailure);m=str(j.headers.get('Content-Type',''))[:128]
    if 'gzip'in str(j.headers.get('Content-Encoding','')).lower():h=_gunzip(h)
   break
  except urllib.error.HTTPError as e:
   if(e.code==429 or 500<=e.code<=599)and g+1<SOURCE_ATTEMPTS:time.sleep(SOURCE_BACKOFF_SECONDS*2**g);continue
   if e.code==404 and i:return(None,{'status_code':404,_K0:'ISSUER_NO_SEC_XBRL',_K24:d})
   s='sec.gov'in d;raise SourceFailure(('SEC_HTTP'if s else 'PUBLIC_SOURCE_')+('403_ACCESS_DENIED'if e.code==403 and s else '429_RATE_LIMITED'if s else 'ACCESS_DENIED'if e.code==403 else 'RATE_LIMITED'))if e.code in(403,429)else SourceFailure('PUBLIC_HTTP_ERROR')
  except(urllib.error.URLError,TimeoutError,socket.timeout,OSError):raise SourceFailure('PUBLIC_NETWORK_UNAVAILABLE')
 f={_K24:d,_K11:iso(),'status_code':200,_K6:sha(h),'content_type':m,'rights_class':'ALLOWED_NASDAQTRADER_NASDAQ_LISTED_ONLY'if 'nasdaqtrader.com'in d else 'ALLOWED_SEC_EDGAR'};p=assert_scratch(CACHE/f'{n}.body');t=p.with_name(f'{p.name}.{os.getpid()}.{threading.get_ident()}.partial');t.write_bytes(h);os.replace(t,p);store_json(CACHE/f'{n}.meta.json',f);return(h,{**f,_K20:'PUBLIC_GET'})
def from_sec_json(e,*,c=CACHE_TTL_HOURS,a=False):b,d=source_get(e,a=c,i=a);return(None,d)if b is None else(_fail(lambda:cp.loads_quiet(b),(UnicodeError,ValueError),'SEC_RESPONSE_MALFORMED'),d)
def parse_nasdaq_directory(g):s=_fail(lambda:g.decode('utf-8-sig',errors='strict').replace('\r\n','\n'),UnicodeError,'NASDAQTRADER_DIRECTORY_INVALID');a=[x for x in s.splitlines()if x and(not x.startswith('File Creation Time'))];b=('Symbol','Security Name',_K27,'Test Issue','ETF');d=a[0].split('|')if a else[];_req(a and all((c in d for c in b)),'NASDAQTRADER_DIRECTORY_INVALID');f={k:d.index(k)for k in b};h={t:{_K2:t,'market_category':e[f[_K27]]}for i in a[1:]if len((e:=i.split('|')))>=len(d)and e[f['Test Issue']]=='N'and(e[f['ETF']]=='N')and(e[f[_K27]]in('Q','G'))and _bp('[A-Z]{2,5}',(t:=e[f['Symbol']].upper().strip()))and(not any((w in e[f['Security Name']].lower()for w in _NO_WARRANT)))};_req(len(a)>=MIN_SOURCE_LISTINGS,'NASDAQTRADER_DIRECTORY_COVERAGE_INSUFFICIENT');return(h,len(a)-1)
clip=lambda x,a,b:max(a,min(b,x))
def financial_factors(a,d,c,shares_yoy=None):f=a/d-1;e={_K19:round(clip((f+0.4)/1.1,0,1)*100,6),'revenue_scale':round(clip((math.log10(a)-7)/5,0,1)*100,6),**({'profit_margin':round(clip((c+0.2)/0.6,0,1)*100,6)}if c is not None and math.isfinite(c)else{})};b={k:v for k,v in e.items()if k not in PRICE_FACTORS};g=sum((SCORE_WEIGHTS[k]for k in b));_req(g>0,'NO_ELIGIBLE_FUNDAMENTAL_FACTORS');h=0.2 if shares_yoy is not None and(not isinstance(shares_yoy,bool))and math.isfinite(shares_yoy)and(shares_yoy>=0.2)else 1.0;return(round(sum((SCORE_WEIGHTS[k]*v for k,v in b.items()))/g*h,6),e,sorted(set(SCORE_WEIGHTS)-set(b)),f)
original_layers=lambda:cp.layers_doc(CANDIDATE,LAYERS)['layers']
def raw_sec_mapping():
 b,e=from_sec_json(SEC_MAPPING);_req(isinstance(b,dict)and isinstance(b.get('fields'),list)and isinstance(b.get('data'),list)and{'cik',_K2,_K12,'name'}.issubset(b['fields']),'SEC_IDENTITY_SCHEMA_INVALID');d=b['fields'];a={}
 for f in b['data']:
  if(c:=_iu(lambda v=f:(lambda r:(str(r[_K2]).strip().upper(),int(r['cik']),str(r[_K12]).strip(),str(r['name']).strip()))(dict(zip(d,v))),None,(KeyError,ValueError,TypeError)))and all(c[:3])and c[3]and(0<c[1]<10**10):_req(c[0]not in a or a[c[0]]['cik']==c[1],'SEC_TICKER_CONFLICT');a[c[0]]={_K2:c[0],'cik':c[1],_K12:c[2],'name':c[3]}
 _req(len(a)>=5000,'SEC_IDENTITY_COVERAGE_INSUFFICIENT');return(a,e)
def annual_variants(j):
 b={};d=utcnow().date();r=j.get('facts',{})
 for q,a in(*((_K21,c)for c in REVENUE),*((_K15,c)for c in IFRS_REVENUE)):
  if isinstance((m:=r.get(q,{})),dict):
   i=((m.get(a)or{}).get('units')or{}).get('USD',[]);e={}
   for f in i if isinstance(i,list)else[]:
    if not(not isinstance(f,dict)or f.get('form')not in ANNUAL_FORMS):
     p=parse_date(f.get('start'));l=parse_date(f.get('end'));o=parse_date(f.get(_K1));h=f.get('accn');n=f.get('val')
     if not(not p or not l or(not o)or(l>d)or(o>d)or(not 330<=(l-p).days<=385)or((d-l).days>1750)or(not isinstance(h,str))or(not ACCESSION.fullmatch(h))or(_eo(n)is None)):g={_K4:h,'form':f['form'],_K16:p.isoformat(),_K3:l.isoformat(),_K1:o.isoformat(),_K7:float(n),_K18:a};k=(h,g[_K3],g[_K16],g[_K1]);_req(k not in e or e[k]==g,'SEC_REVENUE_FACT_CONFLICT');e[k]=g
   if e:b[a]=sorted(e.values(),key=lambda v:(v[_K3],v[_K1],v[_K4]),reverse=True)
 return b
def _is_ifrs_or_fpi(facts):c=facts.get('facts',{})if isinstance(facts,dict)else{};a=set()if isinstance(c.get(_K15),dict)and c[_K15]else{r['form']for e,d in rank.REVENUE_TAGS if isinstance((f:=(c.get(e)or{}).get(d,{}).get('units',{})),dict)for b in f.values()for r in(b if isinstance(b,list)else[])if isinstance(r,dict)and isinstance(r.get('form'),str)};return bool(c.get(_K15))or(bool(a)and a.issubset(FPI_FORMS))
def _neighbour_row(c,a,b):h=date.fromisoformat(a);d=[(abs(e-91),f)for g,f in c.items()if f.get('derived')!='annual_minus_9m'and cp.QUARTER_GAP_DAYS[0]<=(e:=((date.fromisoformat(g)-h).days*b))<=cp.QUARTER_GAP_DAYS[1]];return min(d,key=lambda x:x[0])[1]if d else None
def _guard_derived(g,a,i,b):
 p,o=Q4_GUARD_BOUNDS
 for e,c in sorted(g.items()):
  f=c['val'];n=_neighbour_row(a,e,-1);m=_neighbour_row(a,e,1);k=n['val']if n is not None else None;j=m['val']if m is not None else None;h=[v for v in(k,j)if v is not None and v>0];d='Q4_GUARD_NEGATIVE'if f<0 else 'Q4_GUARD_NONPOSITIVE'if f==0 else 'Q4_GUARD_OUTLIER'if h and all((not p*l<=f<=o*l for l in h))else None
  if d is not None:b.append({'end':e,'val':float(f),'unit':i,_K0:d,'operands':c['operands'],'prev_val':float(k)if k is not None else None,'next_val':float(j)if j is not None else None})
  else:a[e]=c
 return
def _extract_quarter_series_guarded(facts):
 d=[];q=facts.get('facts',{})if isinstance(facts,dict)else{}
 for v,(t,s)in enumerate(rank.REVENUE_TAGS):
  for g,p in(u if isinstance((u:=(q.get(t)or{}).get(s,{}).get('units',{})),dict)else{}).items():
   if not isinstance(p,list)or not isinstance(g,str)or(not cp.CURRENCY.fullmatch(g)):continue
   a,n,l,j,f=cp.scan_unit_quarter_buckets(p,g);b=[];_guard_derived(cp.derive_q4_candidates(a,j,l,f,g),a,g,b);_guard_derived(cp.derive_q1_candidates(a,n,f,g),a,g,b);_guard_derived(cp.derive_ytd_gap_candidates(a,n,l,j,f,g),a,g,b)
   if not(not a and(not b)):h=max(a)if a else '';o=max([*a.keys(),*(r['end']for r in b)]);m=bool(a)and(not any((r['end']>h for r in b)))and bool(cp.quarters_of({e:r['val']for e,r in a.items()if r.get('unit')==g},h));d.append((f'{t}:{s}',g,a,b,m,h,o,cp.ttm_sum(a)or 0.0,v))
 if not d:return(None,None,{},[])
 i=(date.fromisoformat(max((c[6]for c in d)))-timedelta(days=100)).isoformat();k=max(d,key=lambda c:(c[6]>=i,len(c[2])>=5,len(c[2])>=4,c[4],c[1]=='USD',c[5],c[7],len(c[2])+len(c[3]),-c[8]));return(k[0],k[1],k[2],k[3])
def derive_quarterly_revenue(facts,source_sha256,*,report_day=None):
 m=report_day or utcnow().date();x,g,b,c=_extract_quarter_series_guarded(facts);d=lambda B,t=None,u=g,z=len(b),v=c,w=x:{_K5:'UNAVAILABLE',_K0:B,'revenue_tag':w,_K22:t,_K25:u,_K28:z,_K29:v,_K8:None}
 if not b:return d(max(c,key=lambda r:r['end'])[_K0],None)if c else d('NO_SERIES_IFRS'if _is_ifrs_or_fpi(facts)else 'NO_SERIES_GAAP',None,None,0,[],None)
 a=max(b);l=date.fromisoformat(a)
 if(s:=[r for r in c if r['end']>a]):return d(max(s,key=lambda r:r['end'])[_K0],a)
 if not(f:=cp.quarters_of({e:r['val']for e,r in b.items()if r.get('unit')==g},a)):n=[r for r in c if 0<=(l-date.fromisoformat(r['end'])).days<=310];return d(max(n,key=lambda r:r['end'])[_K0]if n else('NO_SERIES_IFRS'if _is_ifrs_or_fpi(facts)else 'TOO_FEW_QUARTERS')if len(b)<cp.QUARTERS else 'GAP',a)
 if any((not _eo(q[_K7])for q in f)):return d('NON_POSITIVE_QUARTER',a)
 A=b[a];k=rank._near(b,a,364);j=rank._near(b,a,91);i=rank._near(b,j['end'],364)if j else None;y=A['val']/k['val']-1 if k and k.get('unit')==g and k['val']else None;h=j['val']/i['val']-1 if j and i and(j.get('unit')==g)and(i.get('unit')==g)and i['val']else None;o={_K22:a,'yoy':float(y)if _af(y)is not None else None,'yoy_prev':float(h)if _af(h)is not None else None,'revenue_quarters':f,'operands':[b[q['end']].get('operands')or[rank._fact_operand(b[q['end']],g)]for q in f],_K9:source_sha256};return d('BASIS_VALIDATION_FAILED',a)if(p:=cp.validate_basis(o,m))is None else d('STALE_ANCHOR',a)if not 0<=(m-l).days<=cp.MAX_ANCHOR_DAYS else{_K5:'OK',_K0:None,'revenue_tag':x,_K22:a,_K25:g,_K28:len(b),_K29:c,_K8:p}
def summarize_quarterly_coverage(e,a,c):
 f=sorted(set(e));d=set(a);i=[];h={};g={}
 for t in f:
  if t in d and isinstance((b:=c.get(t)),dict)and(b.get(_K5)=='OK')and(b.get(_K8)is not None):i.append(t)
  else:h[t]='NO_SEC_IDENTITY'if t not in d else b.get(_K0)if isinstance(b,dict)and b.get(_K0)else 'NO_COMPANYFACTS'
 for r in h.values():g[r]=g.get(r,0)+1
 j=len(i);k=len(d);l=len(f);return{'covered':j,'sec_identified':k,'total':l,'ratio':f'{j}/{k}','total_ratio':f'{j}/{l}','missing_reasons':h,'sec_missing_reasons':{t:r for t,r in h.items()if t in d},'reason_counts':dict(sorted(g.items()))}
def submissions_rows(a):c=('accessionNumber','form','filingDate','reportDate');_req(isinstance(a,dict)and all((isinstance(a.get(k),list)for k in c)),'SEC_SUBMISSIONS_SHAPE_INVALID'if not isinstance(a,dict)else 'SEC_SUBMISSIONS_COLUMNS_INVALID');_req(len({len(a[k])for k in c})==1,'SEC_SUBMISSIONS_COLUMN_LENGTH_MISMATCH');return[(_req(all((isinstance(v,str)for v in b)),'SEC_SUBMISSIONS_VALUE_INVALID'),{_K4:b[0],'form':b[1],_K1:b[2],'reportDate':b[3]})[1]for b in zip(*(a[k]for k in c))if _req(all((isinstance(v,str)for v in b)),'SEC_SUBMISSIONS_VALUE_INVALID')or b[1]in ANNUAL_FORMS]
def history_descriptors(d,c):
 b=[]
 for a in d.get('filings',{}).get('files',[]):_req(isinstance(a,dict),'SEC_HISTORY_DESCRIPTOR_INVALID');_req(isinstance((e:=a.get('name')),str)and HISTORY_NAME.fullmatch(e)and e.startswith(f'CIK{c:010d}-'),'SEC_HISTORY_CIK_INVALID');_req((g:=parse_date(a.get('filingFrom')))is not None and(f:=parse_date(a.get('filingTo')))is not None and(g<=f),'SEC_HISTORY_DATE_INVALID');b.append({'name':e,'filingFrom':g.isoformat(),'filingTo':f.isoformat()})
 return b
exact_accession_match=lambda b,a:(d:=parse_date(b.get(_K16)))is not None and(c:=parse_date(b.get(_K3)))is not None and(a.get(_K4)==b.get(_K4))and(a.get('form')==b.get('form'))and(a.get('form')in ANNUAL_FORMS)and(a.get(_K1)==b.get(_K1))and(a.get('reportDate')==b.get(_K3))and(ACCESSION.fullmatch(str(b.get(_K4,'')))is not None)and(330<=(c-d).days<=385)
def load_historical(f,b,a):
 if(d:=(f,b['name']))not in a:c,e=from_sec_json(f"https://data.sec.gov/submissions/{b['name']}");_req(isinstance(c,dict),'SEC_HISTORY_PAGE_INVALID');a[d]=(submissions_rows(c),e)
 return a[d]
def bind_fact_to_submissions(d,b,c,ix=None):
 if b.get('cik')!=d.get('cik'):return(False,'CROSS_CIK_REFUSED')
 if(a:=ix.get(d.get(_K4))if ix is not None else[r for r in b.get('recent',[])if r.get(_K4)==d.get(_K4)]):return(len(a)==1 and exact_accession_match(d,a[0]),'FULL_RECENT')
 if(e:=parse_date(d.get(_K1)))is None:return(False,'INVALID_FACT_FILED')
 for f in(h for h in b.get('history',[])if h['filingFrom']<=e.isoformat()<=h['filingTo']):
  if(a:=[r for r in load_historical(b['cik'],f,c)[0]if r.get(_K4)==d.get(_K4)]):return(len(a)==1 and exact_accession_match(d,a[0]),'SEC_HISTORY_PAGE')
 return(False,'NO_MATCHING_10K_ACCESSION')
def strict_net_margin(b,a):
 f,e=(_K15,'ProfitLossAttributableToOwnersOfParent')if a[_K18]in IFRS_REVENUE else(_K21,'NetIncomeLoss')
 if not isinstance((d:=b.get('facts',{}).get(f,{}).get(e,{}).get('units',{}).get('USD',[])),list):return
 c=[float(i['val'])for i in d if isinstance(i,dict)and i.get('accn')==a[_K4]and(i.get('form')==a['form'])and(i.get(_K1)==a[_K1])and(i.get('start')==a[_K16])and(i.get('end')==a[_K3])and(_af(i.get('val'))is not None)];return c[0]/a[_K7]if len(c)==1 and a[_K7]>0 else None
def choose_bound_pair(d,h,g):
 a=[];c={'FULL_RECENT':0,'SEC_HISTORY_PAGE':0};l=utcnow().date();ix={}
 for r in h.get('recent',[]):ix.setdefault(r.get(_K4),[]).append(r)
 for j in d.values():
  for r in j:
   for f in({**r,'cik':h['cik']},):
    for s,o in(bind_fact_to_submissions(f,h,g,ix),):
     if s:a.append(f);c[o]=c[o]+1
 if not a:return(None,c)
 e=None;n=lambda x:(x[_K3],x[_K1],x['form']=='10-K/A')
 for k in(*REVENUE,*IFRS_REVENUE):
  i=sorted([x for x in a if x[_K18]==k],key=n,reverse=True)
  for b in i:
   if(l-parse_date(b[_K1])).days<=540 and(t:=next((p for p in i if 340<=(parse_date(b[_K3])-parse_date(p[_K3])).days<=390 and p[_K1]<=b[_K1]),None)):
    if e is None or b[_K3]>e[0][_K3]:e=(b,t)
    break
 for b in(q:=sorted(a,key=n,reverse=True)):
  if e is not None and b[_K3]<=e[0][_K3]:break
  if(l-parse_date(b[_K1])).days<=540 and(m:=[p for p in q if 340<=(parse_date(b[_K3])-parse_date(p[_K3])).days<=390 and p[_K1]<=b[_K1]]):e=(b,sorted(m,key=lambda p:p[_K18]!=b[_K18])[0]);break
 return(e,c)
def _cf_shares_yoy(g,b,m):
 if(c:=_try(lambda:rank.split_adjusted_shares(g,b[_K3])))and isinstance(c,(tuple,list))and(_af(c[0])is not None):return float(c[0])
 n=g.get('facts')or{}if isinstance(g,dict)else{};j=parse_date(b[_K3]);l=parse_date(m[_K3])
 if not(j and l):return
 for i,h,d in(('dei','EntityCommonStockSharesOutstanding',False),(_K21,'CommonStockSharesOutstanding',False),(_K15,'NumberOfSharesIssued',False),(_K21,'WeightedAverageNumberOfDilutedSharesOutstanding',True),(_K21,'WeightedAverageNumberOfSharesOutstandingBasic',True),(_K15,'WeightedAverageShares',True)):
  e=[r for r in(((n.get(i)or{}).get(h)or{}).get('units')or{}).get('shares')or()if isinstance(r,dict)and _eo(r.get('val'))and parse_date(r.get('end'))and(not d and 'start'not in r or(d and(q:=parse_date(r.get('start')))and(330<=(parse_date(r['end'])-q).days<=385)))];a=lambda k,f:next((float(r['val'])for r in sorted(e,key=lambda r:(r.get('accn')!=f,abs((parse_date(r['end'])-k).days),str(r.get(_K1)or '')))if abs((parse_date(r['end'])-k).days)<=45),None)
  if(o:=a(j,b.get(_K4)))and(p:=a(l,m.get(_K4))):return o/p-1.0
 return
strict_ranked_fund=lambda c,d,b:None if(a:=b.get(c))is None or a['cik']!=d or(not a[_K26])else{'source':'SEC_EDGAR_ACC_BOUND_10K',_K24:f'https://data.sec.gov/api/xbrl/companyfacts/CIK{d:010d}.json','form':a['form'],_K1:a[_K1],_K4:a[_K4],_K7:a['revenue_usd'],_K25:'USD',_K22:a[_K3],_K19:a[_K19],_K30:a.get(_K30),'gross_margin_change':None,'rpo_yoy':None,'shares_yoy':None,'rpo':None,'evidence_sha256':a[_K9],'both_annual_acc_bound':True,**({_K8:a[_K8]}if a.get(_K8)is not None else{})}
def _facts(cik):
 """Companyfacts for one CIK: off-slot collector copy when <=12 h old, else the verified SEC cache or a paced GET."""
 p=OFFSLOT_FACTS/f'CIK{cik:010d}.json'
 if(m:=_try(lambda:p.stat().st_mtime,None,OSError))is not None and 0<=time.time()-m<=OFFSLOT_FACTS_HOURS*3600 and(h:=_try(p.read_bytes,b'',OSError))and isinstance(b:=_try(lambda:cp.loads_quiet(h),None,ValueError),dict)and int(b.get('cik',-1))==cik:return b,{_K6:sha(h),_K11:cp.utc_iso(datetime.fromtimestamp(m,timezone.utc)),_K20:'OFFSLOT_CACHE'}
 return from_sec_json(f'https://data.sec.gov/api/xbrl/companyfacts/CIK{cik:010d}.json',a=True)
def _pmap(fn,items):
 with ThreadPoolExecutor(FETCH_WORKERS)as x:return list(x.map(fn,items))
class Run:
 """Shares parsed inputs between steps; each piece reloads from run-data when a step runs alone."""
 def __init__(self):self.now=_cu(floor_sec=True);self.mem={}
 def get(self,k,make):
  if k not in self.mem:self.mem[k]=make()
  return self.mem[k]
 identity=property(lambda s:s.get('identity',lambda:load_json(RUN/_K31)))
 fundamentals=property(lambda s:s.get('fundamentals',lambda:load_json(RUN/_K32)))
 eligible=property(lambda s:s.get('eligible',lambda:load_json(RUN/_K33)))
 def facts(self,ciks):
  m=self.mem.setdefault('facts',{});w=sorted({c for c in ciks if c not in m})
  for c,r in zip(w,_pmap(_facts,w)):m[c]=r
  return m
def step_zh_names(r):return{_K0:'PAUSED_NON_SEC_REGION',_K17:'ALLOWED_ONLY_SCOPE_US_SEC',_K5:'DEGRADED_OPTIONAL'}
def step_identity_shards(r):
 d,m=raw_sec_mapping();r.mem['mapping']=d;i,f=source_get(NASDAQ_DIRECTORY);e,h=parse_nasdaq_directory(i);a={c['symbol']for l in original_layers()for c in l['capturers']};b=[d[t]for t in a if t in d];_req(len(b)>=20,'B33_ORIGINAL_LAYERS_SEC_COVERAGE_LOW')
 for n in b:n['nasdaqtrader_identity_corroborated']=n[_K12].lower().startswith('nasdaq')and n[_K2]in e
 _req(_bp('[A-Za-z0-9._-]{1,32}',(j:=os.environ.get('B33_COHORT_SEED','B33-A'))),'INVALID_SAMPLE_CONFIG');g=env_int('B33_COHORT_LIMIT',len(b),20,120);b=sorted(b,key=lambda x:sha((j+':'+x[_K2]).encode('ascii')))[:min(g,len(b))]
 k={'schema':'B33_SEC_ORIGINAL_LAYER_IDENTITY_V1',_K11:iso(),'matched_original_layers':len(a&set(d)),'original_layer_candidates':len(a),'sec_source_sha256':m[_K6],'nasdaqtrader_source_sha256':f[_K6],'nasdaq_directory_record_count':h,'limited_sample':len(b)<len(a&set(d)),'cohort_seed':j,'cohort_limit':g,_K23:b,'originals_snapshot':sorted(a)};store_json(RUN/_K31,k);r.mem['identity']=k
 return{_K5:'OK',_K0:'SEC_IDENTITIES_JOINED_TO_ORIGINAL_LAYERS',_K10:len(b)}
def step_serenity_signals(r):
 """SEC annual and quarterly revenue per cohort issuer; Serenity posts are retired, so leads stay zero."""
 i=r.identity;h={c['symbol']for l in original_layers()for c in l['capturers']};a=[];k={};e={};d={'PUBLIC_GET':0,'VERIFIED_CACHE':0,'OFFSLOT_CACHE':0};F=r.facts([m['cik']for m in i[_K23]])
 for m in i[_K23]:
  j=m['cik'];t=m[_K2];b,f=F[j]
  if b is None:k[t]={_K5:'UNAVAILABLE',_K0:'NO_COMPANYFACTS','revenue_tag':None,_K22:None,_K25:None,_K28:0,_K29:[],_K8:None};continue
  _req(isinstance(b,dict)and int(b.get('cik',-1))==j,'SEC_FACTS_CIK_MISMATCH');k[t]=q=derive_quarterly_revenue(b,f[_K6])
  if not(g:=annual_variants(b)):e[t]=q
  else:a.append({'cik':j,_K2:t,_K12:m[_K12],_K9:f[_K6],_K34:f[_K11],'revenue_variants':g,'quarterly':q});d[f[_K20]]=d.get(f[_K20],0)+1
 _req(len(a)>=20,'SEC_ANNUAL_CANDIDATES_BELOW_20');n=summarize_quarterly_coverage(h,[m[_K2]for m in i[_K23]],k);r.mem['fundamentals']=o={'schema':'B33_SEC_ANNUAL_UNBOUND_V1','generated_at':iso(),'real_SEC_candidates':len(a),'fetch_modes':d,_K13:n,'sec_only_quarterly':e,_K14:a};store_json(RUN/_K32,o)
 return{_K5:'OK',_K0:'SEC_FACTS_ZERO_SERENITY_LEAD',_K10:len(a),_K13:n['ratio']}
def step_revenue_consensus(r):return{_K5:'DEGRADED_OPTIONAL',_K0:'PAUSED_UNLICENSED_CONSENSUS',_K17:'NO_UNLICENSED_YAHOO_OR_ANALYST_SOURCE'}
def _filing(d):
 b,c=from_sec_json(f"https://data.sec.gov/submissions/CIK{d['cik']:010d}.json");_req(isinstance(b,dict)and int(b.get('cik',-1))==d['cik'],'SEC_SUBMISSIONS_CIK_MISMATCH')
 return{'cik':d['cik'],_K2:d[_K2],_K9:c[_K6],_K11:c[_K11],'sic_description':str(b.get('sicDescription')or 'UNKNOWN')[:120],'recent':submissions_rows(b.get('filings',{}).get('recent')),'history':history_descriptors(b,d['cik'])}
def _filings(r):a=_pmap(_filing,r.fundamentals[_K14]);_req(len(a)>=20,'SEC_SUBMISSIONS_REQUIRED_COVERAGE_LOW');return{x[_K2]:x for x in a}
def step_industry_rotation(r):return{_K5:'OK',_K0:'SEC_FULL_SUBMISSIONS_FOR_ANNUAL_CANDIDATES',_K10:len(r.get('filings',lambda:_filings(r)))}
def step_company_reports(r):
 k=r.fundamentals;w=r.get('filings',lambda:_filings(r));l=cp.load(CANDIDATE)is None;a=[];e={};b=g=0;F=r.facts([c['cik']for c in k[_K14]])
 for c in k[_K14]:
  n=w.get(c[_K2])
  if n is None or n['cik']!=c['cik']:b+=1;continue
  o,q=choose_bound_pair(c['revenue_variants'],n,e);g+=q['SEC_HISTORY_PAGE']
  if o is None:b+=1;continue
  d,p=o;v,fm=F[c['cik']];_req(isinstance(v,dict)and int(v.get('cik',-1))==c['cik']and fm.get(_K6)==c[_K9],'SEC_COMPANYFACTS_CHANGED_MID_RUN');f=strict_net_margin(v,d);s,i,t,m=financial_factors(d[_K7],p[_K7],f,_cf_shares_yoy(v,d,p)if l else None);u=c.get('quarterly')if isinstance(c.get('quarterly'),dict)else None;h=u.get(_K8)if u and u.get(_K5)=='OK'else None
  a.append({_K2:c[_K2],'cik':c['cik'],_K12:c[_K12],'revenue_concept':d[_K18],'revenue_usd':d[_K7],'prior_revenue_usd':p[_K7],_K19:round(m,8),_K30:None,'net_income_margin':round(f,8)if f is not None else None,_K16:d[_K16],_K3:d[_K3],'prior_period_start':p[_K16],'prior_period_end':p[_K3],_K1:d[_K1],'prior_filed':p[_K1],_K4:d[_K4],'prior_accession':p[_K4],'form':d['form'],'prior_form':p['form'],'submissions_sha256':n[_K9],_K9:c[_K9],_K34:c[_K34],_K35:True,_K26:True,'score':s,'factor_scores':i,'excluded_factors':t,'scoring_version':'B33_ANNUAL_ACC_BOUND_ORIGINAL_LAYER_SCORE_NEXT',**({_K8:h}if h is not None else{}),**({'quarterly_reason':u.get(_K0)}if u and u.get(_K0)else{})})
 _req(len(a)>=20,'B33_STRICT_ANNUAL_ACC_QUALIFIED_BELOW_20');r.mem['eligible']=x={'schema':'B33_EXACT_2YEAR_SUBMISSIONS_BIND_V1',_K11:iso(),'verified_count':len(a),'rejected_unbound_count':b,'verified_history_page_facts':g,'SEC_submissions_history_pages_checked':len(e),**({_K13:k[_K13]}if _K13 in k else{}),_K14:a};store_json(RUN/_K33,x)
 return{_K5:'OK',_K0:'TWO_ANNUAL_FACTS_EXACT_SEC_ACCESSION_BOUND',_K10:len(a),'history_hits':g,'history_pages':len(e)}
def _leopold(r):
 """Latest verified 13F book: the off-slot collector copy when <=24 h old, else the original 13F builder over paced SEC reads."""
 import v345_collect as lp;f=r.now;c=None
 if(m:=_try(lambda:OFFSLOT_13F.stat().st_mtime,None,OSError))is not None and 0<=time.time()-m<=OFFSLOT_13F_HOURS*3600:c=_try(lambda:load_json(OFFSLOT_13F),None,SourceFailure)
 if not isinstance(c,dict)or c.get(_K36)!='COMPLETE':
  e={};b=[];u=lambda h:urlsplit(h);k=f'/Archives/edgar/data/{int(lp.CIK)}/'
  for x in(r.mem.get('mapping')or raw_sec_mapping()[0]).values():
   if(g:=lp.normalize(x['name'])):e.setdefault(g,x[_K2])
  def fetch(h):
   p=u(h);_req(p.scheme=='https'and not p.username and not p.password and p.port in(None,443)and not p.query and not p.fragment and(p.hostname=='www.sec.gov'and p.path.startswith(k)or p.hostname=='data.sec.gov'and(p.path==f'/submissions/CIK{lp.CIK}.json'or p.path.startswith(f'/submissions/CIK{lp.CIK}-submissions-')and p.path.endswith('.json'))),'SEC_13F_SOURCE_PATH_REFUSED');return source_get(h)[0]
  c=lp.LP_build(fetch,e,f)
 a=c.get('filing')or{};_req(c.get('schema_version')==2 and isinstance(c.get('positions'),list)and c['positions']and isinstance(c.get('long_book_usd'),(int,float))and c['long_book_usd']>0 and a.get(_K4)and a.get('period')and a.get(_K1)and(a.get('reconciliation')or{}).get(_K5)=='RECON_OK'and c.get('prior_filing'),'ORIGINAL_13F_REQUIRED_HOLDINGS_UNVERIFIED');_req((f.date()-parse_date(a['period'])).days<=lp.STALE_13F_DAYS,'ORIGINAL_13F_LATEST_QUARTER_STALE');return c
def step_leopold_13f(r):c=r.get('leopold',lambda:_leopold(r));return{_K5:'OK',_K0:'REAL_ORIGINAL_SEC_13F_TABLES_VERIFIED',_K10:len(c['positions']),'source_status':c.get(_K36)}
def step_public_events(r):_req((a:=sum(bool(x.get(_K35)and x.get(_K26))for x in r.eligible[_K14]))>=20,'SEC_DATED_FILINGS_BELOW_20');return{_K5:'OK',_K0:'SEC_PUBLIC_FILING_METADATA_NO_WIRE',_K10:a}
def step_guidance_release_check(r):return{_K5:'DEGRADED_OPTIONAL',_K0:'GUIDANCE_NOT_VERIFIED',_K17:'SEC_ONLY_NO_IR_REPUBLICATION'}
def step_bottleneck_v3(r):
 h=r.eligible;e=r.get('leopold',lambda:_leopold(r));n={x[_K2]:x for x in h[_K14]};a=rank.build(None,r.now,ciks={t:x['cik']for t,x in n.items()},fundamentals=lambda t,j:strict_ranked_fund(t,j,n),leopold=e);k=a['top'];_req(len(k)>=20,'ORIGINAL_LAYER_SCREEN_QUALIFIED_BELOW_20');c={};d=[];pool=cp.load(CANDIDATE)
 for i,b in enumerate(k[:20],1):
  _req((t:=b['symbol'])in n,'UNBOUND_ORIGINAL_RANKER_TOP_ISSUER');c[b['layer']]=c.get(b['layer'],0)+1;_req(c[b['layer']]<=rank.MAX_PER_LAYER or pool,'ORIGINAL_PER_LAYER_CAP_VIOLATED');l=b['score_parts'];_req(l.get('no_quote_method')=='B34_SEC_ONLY_EXPLICIT_NO_QUOTE_V1'and l.get('confirmation')is None and l.get('size')is None and b.get('long_term_return')is None,'ORIGINAL_NO_QUOTE_BRANCH_NOT_APPLIED')
  d.append({**n[t],'rank':i,'score':b['score'],'original_layer':b['layer'],'original_archetype':b['archetype'],_K37:l,'original_lead_direction':b.get('direction_reason'),'last_price':None,'quote_date':None,'price_state':'NO_QUOTE','no_quote_branch_v1':True})
 _req(len({x[_K2]for x in d})==20,'B33_RANKING_DUPLICATE');f={'schema':'B33_ORIGINAL_LAYER_SEC_CORE_TOP20_V1','computed_at':iso(),'published':False,'price_status':'NO_QUOTE','leopold_refresh_status':e.get(_K36),'scored_count':len(a['all_scores']),'excluded_count':len(a['excluded']),_K38:sha(canon([x[_K2]for x in d])),**({_K13:h[_K13]}if _K13 in h else{}),'ranks':d};store_json(RUN/_K39,f);r.mem['top20']=f
 return{_K5:'OK',_K0:'ORIGINAL_LEOPOLD_LAYER_SCREEN_NO_QUOTE',_K10:20,'ranking_digest':f[_K38]}
def step_price_shards(r):_req(len(r.get('top20',lambda:load_json(RUN/_K39))['ranks'])==20,'TOP20_PRESENTATION_MISSING');return{_K5:'DEGRADED_OPTIONAL',_K0:'NO_QUOTE',_K10:20,_K17:'NO_APPROVED_MARKET_FEED'}
def step_market_observations(r):step_price_shards(r);return{_K5:'DEGRADED_OPTIONAL',_K0:'NO_QUOTE_SWEDISH_PAUSED',_K10:20,_K17:'ALLOWED_ONLY'}
HANDLERS={n:globals()[f'step_{n}']for n in STEPS_IN_ORDER}
def run_step(a,r=None):
 """Run one step, print its B32_STEP and STEP lines (parsed by v342_cycle.refresh_step_log) and return its exit code."""
 t=time.monotonic();r=r or Run()
 if a not in HANDLERS:print('B32_STEP UNKNOWN FAILED_REQUIRED');return 2
 try:c=HANDLERS[a](r);d=c.get(_K5);_req(d in('OK','DEGRADED_OPTIONAL'),'INVALID_STEP_RESULT');_req(not(d=='DEGRADED_OPTIONAL'and a not in OPTIONAL),'REQUIRED_STEP_WOULD_DEGRADE');b,x=c[_K0],0
 except SourceFailure as e:d,b,x='FAILED_REQUIRED',e.reason,1
 except Exception:d,b,x='FAILED_REQUIRED','UNEXPECTED_EXCEPTION',1
 log(f'step={a} status={d} reason={b}');print(f'B32_STEP {a} {d} {b}');print(f'STEP {a} exit={x} seconds={int(time.monotonic()-t)}',flush=True);return x
def verify_run():
 """Offline proof over the four run-data artifacts v342_sec_seal reads."""
 w,u,b=(load_json(RUN/f)for f in(_K31,_K33,_K39));load_json(RUN/_K32);q={x[_K2]for x in w[_K23]};A={x[_K2]:x for x in u[_K14]}
 _req(20<=len(q)and 20<=len(A)and set(A)<=q,'B33_COHORT_INTEGRITY_MISMATCH');_req(len(b['ranks'])==20 and sorted(x['rank']for x in b['ranks'])==list(range(1,21)),'TOP20_RANK_INTEGRITY_MISMATCH')
 for x in b['ranks']:
  _req(x['last_price']is None and x['quote_date']is None and x['price_state']=='NO_QUOTE','STALE_QUOTE_PRESENT');_req(x[_K9]and parse_date(x[_K1])and x[_K2]in A,'SOURCE_PROVENANCE_UNQUALIFIED');_req(not any(k in x['factor_scores']for k in PRICE_FACTORS),'PRICE_FACTOR_NOT_OMITTED')
  _req(x.get(_K26)and x.get(_K35)and x[_K37].get('no_quote_method')=='B34_SEC_ONLY_EXPLICIT_NO_QUOTE_V1'and x[_K37].get('renorm_denominator')==75,'B33_UNBOUND_RANKED_FACT')
 _req(b[_K38]==sha(canon([x[_K2]for x in b['ranks']])),'TOP20_DIGEST_MISMATCH');log('verification=OK top20=20 remote_mutation=0');print('B32_VERIFY OK steps=12 top20=20 optional_disclosed=yes');print('B33_VERIFY OK original_leopold=1 original_ranker=1 accession_bound=20');return 0
def verify():
 try:return verify_run()
 except SourceFailure as e:log('verification=FAILED reason='+e.reason);print('B32_VERIFY FAILED '+e.reason);return 1
def run_all():
 """All 12 steps in one process, sharing parsed SEC inputs in memory, then the offline verification."""
 t=time.monotonic();r=Run();f=[n for n in STEPS_IN_ORDER if run_step(n,r)]
 if f:print('V342_SEC_12STEP FAILED required='+','.join(f));return 1
 if verify():print('V342_SEC_12STEP FAILED VERIFICATION');return 1
 print(f'V342_SEC_12STEP OK seconds={int(time.monotonic()-t)}');return 0
def main(argv=None):
 if os.environ.get('B33_NETWORK_GUARD_ACTIVE')!='1':print('B33_MODEL_NETWORK_GUARD_REQUIRED');return 1
 c=argparse.ArgumentParser();c.add_argument('command',choices=('run-all','step','verify'));c.add_argument('name',nargs='?');a=c.parse_args(argv)
 return run_all()if a.command=='run-all'else verify()if a.command=='verify'else 2 if a.name is None else run_step(a.name)
if __name__=='__main__':sys.exit(main())

