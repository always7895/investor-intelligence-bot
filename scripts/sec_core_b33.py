import argparse,http.client,json,math,os,re,sys,time,urllib.error,urllib.parse,urllib.request,zlib;from concurrent.futures import ThreadPoolExecutor;from datetime import date,datetime,timedelta,timezone;from pathlib import Path;from urllib.parse import urlsplit
_sd=str(Path(__file__).resolve().parent);_sd in sys.path or sys.path.insert(0,_sd)
import core_primitives as cp,bottleneck_top20_v3 as rank
_PC=cp.py_cat();_Q=_PC['os_b33'].split('\t');_7,_af,_bp,_cu,_eo,_iu,sha=isinstance,cp.finite_float,re.fullmatch,cp.utc_now,cp.pos_float,cp.try_do,cp.sha256_hex
_T37=_Q[37].split(',',4);_aQ,_aR,_aS,_aT,_aU=_T37[0],_T37[1],_T37[2],_T37[3],_T37[4];_T38=_Q[38].split(',');_av,_ay,_aF,_aG=_T38[0],_T38[1],_T38[2],_T38[3];_T39=_Q[39].split(',');_B,_E,_ah,_at,_au,_aw,_az,_K35=_T39[0],_T39[1],_T39[2],_T39[3],_T39[4],_T39[5],_T39[6],_T39[7]
_T40=_Q[40].split(',');_aV,_a2,_aW,_aZ,_a0,_aX,_a3,_a4,_a5,_a6,_a8,_a9,_ba,_be=_T40[0],_T40[1],_T40[2],_T40[3],_T40[4],_T40[5],_T40[6],_T40[7],_T40[8],_T40[9],_T40[10],_T40[11],_T40[12],_T40[13];_T41=_Q[41].split(',');_bb,_bd=_T41[0],_T41[1]
_Q22,_Q23,_Q24,_Q25,_Q26,_Q27,_Q28,_Q29,_Q30,_Q31,_Q32,_Q33,_Q43,_Q44,_Q45,_Q46=_Q[22].split(','),_Q[23].split(','),_Q[24].split(','),_Q[25].split(','),_Q[26].split(','),_Q[27].split(','),_Q[28].split(','),_Q[29].split(','),_Q[30].split(','),_Q[31].split(','),_Q[32].split(','),_Q[33].split(','),_Q[43].split(','),_Q[44].split(','),_Q[45].split(','),_Q[46].split(',')
_c,_i,_j,_k,_l,_n,_u,_v,_x,_y,_z,_A,_G,_I,_K,_L,_M,_N,_O,_P,_R,_S,_T,_V,_W,_aa,_ab,_ac,_ad,_ag,_ai,_aj,_ak,_al,_am,_an,_ao,_ap,_aq,_ar,_as,_aA,_aC,_aD,_aE,_aH,_aI,_aJ,_aK,_aL,_aM,_aN,_aO,_aP,_bc,_bf,_bg,_bh,_bj,_bk,_bl,_K14,_K18='cik','reason','filed','ticker','period_end','accession','status','form','val','end','OK','sha256','revenue','count','retrieved_at','exchange','name','DEGRADED_OPTIONAL','period_start','ifrs-full','unit','rights','facts','ranks','revenue_yoy','quarter_end','fetch_mode','selected','us-gaap','units','revenue_unit','source_url','operands','NO_QUOTE','filings','recent','schema','layer','start','data','INVALID_SAMPLE_CONFIG','revenue_yoy_prev','refresh_status','quarter_count','q4_rejections','status_code','revenue_tag','reportDate','filingFrom','quarterly','positions','filingTo','fields','symbol','fundamentals','UNAVAILABLE','revenue_usd','price_state','PUBLIC_GET','last_price','quote_date','items','concept'
CANDIDATE=SCRATCH=Path(__file__).resolve().parents[1];RUN=SCRATCH/_ar/_Q[0]/'run-data';CACHE_NAMESPACE=os.environ.get('B33_CACHE_NAMESPACE','')
if CACHE_NAMESPACE and not _bp(_aU,CACHE_NAMESPACE):raise RuntimeError(_Q[1])
CACHE=RUN/('source-cache-'+CACHE_NAMESPACE if CACHE_NAMESPACE else'source-cache')
OFFSLOT_FACTS,OFFSLOT_13F,OFFSLOT_FACTS_HOURS,OFFSLOT_13F_HOURS=SCRATCH.parent/'Cache'/_PC['s7y']/'ciks',SCRATCH/_ar/'cache'/_Q[2],12.,24.
ALLOWED_HOSTS,SEC_MAPPING,STEPS_IN_ORDER,OPTIONAL=frozenset((_bb,_bd)),_Q[3],tuple(_PC['smx'].split()),frozenset(_PC['smy'].split())
MAX_SOURCE_BYTES,CACHE_TTL_HOURS,SOURCE_ATTEMPTS,SOURCE_BACKOFF_SECONDS,FETCH_WORKERS,LIMITER=12000000,6.,3,2.,6,cp.PaceLimiter(max_rps=6.5)
SCORE_WEIGHTS,PRICE_FACTORS={_W:.6,_a5:.25,_a6:.15,_a2:.2,_aW:.15,_aX:.1},frozenset((_a2,_aW,_aX))
REVENUE,IFRS_REVENUE=(_PC['smh'],'Revenues','SalesRevenueNet',_PC['smi'],_PC['smj'],_PC['smk']),('Revenue',_PC['sml'])
LAYERS,ANNUAL_FORMS,FPI_FORMS,Q4_GUARD_BOUNDS,ACCESSION,HISTORY_NAME=CANDIDATE/_Q[4],frozenset(_PC['smz'].split()),frozenset(_PC['sn0'].split()),(.5,2.),re.compile(_PC['smm']),re.compile(_Q[5])
class SourceFailure(Exception):
 def __init__(s,reason):s.reason=reason;super().__init__(reason)
utcnow,iso,parse_date,canon=_cu,lambda:cp.utc_iso(utcnow()),cp.parse_iso_day,lambda x:cp.canon_bytes(x,allow_nan=True)
def _req(cond,msg):
 if not cond:raise SourceFailure(msg)
_try=lambda fn,default=None,exc=Exception:_iu(fn,lambda:default,exc)
def _fail(fn,exc,reason):
 try:return fn()
 except exc:raise SourceFailure(reason)from None
def assert_scratch(a):
 try:return cp.assert_inside(SCRATCH,a,err=_Q[6])
 except ValueError as e:raise SourceFailure(str(e))from None
store_json=lambda a,b:cp.atomic_write_bytes(assert_scratch(a),canon(b)+b'\n')
load_json=lambda a:_fail(lambda:cp.loads_quiet(Path(a).read_text('utf-8')),(ValueError,OSError,UnicodeError),_Q[7])
def log(msg):
 with assert_scratch(SCRATCH/'PROGRESS.log').open('a',encoding='utf-8')as f:f.write(f'{iso()} B32 {msg}\n')
def env_int(b,a,d,c):n=_fail(lambda:int(os.getenv(b,str(a))),ValueError,_as);_req(d<=n<=c,_as);return n
def declared_agent():
 b=os.environ.get('SEC_CORE_USER_AGENT','').strip();b=_PC['sn1']+a if not b and(a:=os.environ.get('SEC_CONTACT_EMAIL','').strip())and _bp(_PC['sn4'],a)else b
 _req(b and len(b)<=260 and'\r'not in b and'\n'not in b and'@'in b,_Q[8]);return b
assert_allowed_url=lambda a:(u:=urlsplit(a),_req(u.scheme=='https'and u.hostname in ALLOWED_HOSTS and not u.username and not u.password and u.port in(None,443)and not u.fragment,_Q[9]))and None
class SameAllowedRedirect(urllib.request.HTTPRedirectHandler):
 def redirect_request(s,req,fp,code,msg,hdrs,newurl):assert_allowed_url(newurl);return super().redirect_request(req,fp,code,msg,hdrs,newurl)
_OPENER=urllib.request.build_opener(urllib.request.HTTPSHandler(context=__import__('build_price_shards')._ctx()),urllib.request.ProxyHandler({}),SameAllowedRedirect)
def _gz(raw):d=zlib.decompressobj(16+zlib.MAX_WBITS);b=d.decompress(raw,MAX_SOURCE_BYTES+1);_req(len(b)<=MAX_SOURCE_BYTES and not d.unconsumed_tail,_aT);return b
_SOK={}
def _cached(n,url,ttl):
 b,c=CACHE/f'{n}.body',CACHE/f'{n}.meta.json'
 if not(b.exists()and c.exists()):return
 f,h=cp.safe_read_json(c)or{},_try(b.read_bytes,b'',OSError);p,k=cp.parse_utc_iso(str(f.get(_K)or'')),(_try(lambda:(b.stat().st_mtime_ns,len(h))),f.get(_A))
 if not(o:=k[0]is not None and _SOK.get(n)==k)and(o:=f.get(_A)==sha(h))and k[0]is not None:_SOK[n]=k
 return(h,{**f,_ab:_a3})if f.get(_aj)==url and o and f.get(_aH)==200 and p and 0<=(utcnow()-p).total_seconds()<=ttl*3600 else None
def source_get(d,*,a=CACHE_TTL_HOURS,i=False):
 assert_allowed_url(d);_req(_7(a,(int,float))and 0<=a<=24,_Q[10]);n=sha(d.encode());CACHE.mkdir(parents=True,exist_ok=True)
 if(k:=_cached(n,d,a))is not None:return k
 o=urllib.request.Request(d,headers={'User-Agent':declared_agent(),'Accept':_PC['s1h']if d.endswith('.json')else'text/plain',_PC['sn5']:'gzip'},method='GET')
 for g in range(SOURCE_ATTEMPTS):
  LIMITER.wait()
  try:
   with _OPENER.open(o,timeout=17)as j:
    _req(j.getcode()==200,_Q[11]);h=cp.read_bounded_stream(j,MAX_SOURCE_BYTES,err=_aT,exc_cls=SourceFailure)
    if getattr(j,'length',0):raise http.client.IncompleteRead(h)
    m=str(j.headers.get('Content-Type',''))[:128]
    if'gzip'in str(j.headers.get('Content-Encoding','')).lower():h=_gz(h)
   break
  except urllib.error.HTTPError as e:
   if(e.code==429 or 500<=e.code<=599)and g+1<SOURCE_ATTEMPTS:time.sleep(SOURCE_BACKOFF_SECONDS*2**g);continue
   if e.code==404 and i:return None,{_aH:404,_i:_Q[12],_aj:d}
   s='sec.gov'in d;raise SourceFailure(('SEC_HTTP'if s else'PUBLIC_SOURCE_')+('403_ACCESS_DENIED'if e.code==403 and s else'429_RATE_LIMITED'if s else'ACCESS_DENIED'if e.code==403 else'RATE_LIMITED'))if e.code in(403,429)else SourceFailure(_Q[13])
  except(OSError,http.client.HTTPException):_req(g+1<SOURCE_ATTEMPTS,_Q[14]);time.sleep(SOURCE_BACKOFF_SECONDS*2**g)
 f={_aj:d,_K:iso(),_aH:200,_A:sha(h),'content_type':m,'rights_class':_Q[15]};cp.atomic_write_bytes(assert_scratch(CACHE/f'{n}.body'),h);store_json(CACHE/f'{n}.meta.json',f);return h,{**f,_ab:_bj}
def from_sec_json(e,*,c=CACHE_TTL_HOURS,a=False):b,d=source_get(e,a=c,i=a);return(None,d)if b is None else(_fail(lambda:cp.loads_quiet(b),(UnicodeError,ValueError),_Q[16]),d)
clip=lambda x,a,b:max(a,min(b,x))
def financial_factors(a,d,c,shares_yoy=None):
 f=a/d-1;e={_W:round(clip((f+.4)/1.1,0,1)*100,6),_a6:round(clip((math.log10(a)-7)/5,0,1)*100,6),**({_a5:round(clip((c+.2)/.6,0,1)*100,6)}if c is not None and math.isfinite(c)else{})}
 b={k:v for k,v in e.items()if k not in PRICE_FACTORS};_req((g:=sum(SCORE_WEIGHTS[k]for k in b))>0,_Q[17])
 h=.2 if shares_yoy is not None and not _7(shares_yoy,bool)and math.isfinite(shares_yoy)and shares_yoy>=.2 else 1.
 return round(sum(SCORE_WEIGHTS[k]*v for k,v in b.items())/g*h,6),e,sorted(set(SCORE_WEIGHTS)-set(b)),f
original_layers=lambda:cp.layers_doc(CANDIDATE,LAYERS)['layers']
def raw_sec_mapping():
 b,e=from_sec_json(SEC_MAPPING);_req(_7(b,dict)and _7(b.get(_aO),list)and _7(b.get(_ar),list)and{_c,_k,_L,_M}.issubset(b[_aO]),_Q[18]);d,a=b[_aO],{}
 for f in b[_ar]:
  if(c:=_iu(lambda v=f:(lambda r:(str(r[_k]).strip().upper(),int(r[_c]),str(r[_L]).strip(),str(r[_M]).strip()))(dict(zip(d,v))),None,(KeyError,ValueError,TypeError)))and all(c[:3])and c[3]and 0<c[1]<10**10:_req(c[0]not in a or a[c[0]][_c]==c[1],_Q[19]);a[c[0]]={_k:c[0],_c:c[1],_L:c[2],_M:c[3]}
 _req(len(a)>=5000,_Q[20]);return a,e
def annual_variants(j):
 b,d,r={},utcnow().date(),j.get(_T,{})
 for q,a in*((_ad,c)for c in REVENUE),*((_P,c)for c in IFRS_REVENUE):
  if _7(m:=r.get(q,{}),dict):
   i,e=((m.get(a)or{}).get(_ag)or{}).get('USD',[]),{}
   for f in i if _7(i,list)else():
    if _7(f,dict)and f.get(_v)in ANNUAL_FORMS:
     p,l,o,h,n=parse_date(f.get(_aq)),parse_date(f.get(_y)),parse_date(f.get(_j)),f.get('accn'),f.get(_x)
     if p and l and o and l<=d and o<=d and 330<=(l-p).days<=385 and(d-l).days<=1750 and _7(h,str)and ACCESSION.fullmatch(h)and _eo(n)is not None:
      g={_n:h,_v:f[_v],_O:p.isoformat(),_l:l.isoformat(),_j:o.isoformat(),_G:float(n),_K18:a};k=h,g[_l],g[_O],g[_j];_req(k not in e or e[k]==g,_Q[21]);e[k]=g
   if e:b[a]=sorted(e.values(),key=lambda v:(v[_l],v[_j],v[_n]),reverse=True)
 return b
def _is_ifrs_or_fpi(facts):
 c=facts.get(_T,{})if _7(facts,dict)else{};a=set()if _7(c.get(_P),dict)and c[_P]else{r[_v]for e,d in rank.REVENUE_TAGS if _7(f:=(c.get(e)or{}).get(d,{}).get(_ag,{}),dict)for b in f.values()for r in(b if _7(b,list)else())if _7(r,dict)and _7(r.get(_v),str)}
 return bool(c.get(_P))or bool(a)and a.issubset(FPI_FORMS)
def _nr(c,a,b):
 h=date.fromisoformat(a);d=[(abs(e-91),f)for g,f in c.items()if f.get('derived')!='annual_minus_9m'and cp.QUARTER_GAP_DAYS[0]<=(e:=(date.fromisoformat(g)-h).days*b)<=cp.QUARTER_GAP_DAYS[1]]
 return min(d,key=lambda x:x[0])[1]if d else None
def _gd(g,a,i,b):
 p,o=Q4_GUARD_BOUNDS
 for e,c in sorted(g.items()):
  f,n,m=c[_x],_nr(a,e,-1),_nr(a,e,1);k,j=n[_x]if n is not None else None,m[_x]if m is not None else None;h=[v for v in(k,j)if v is not None and v>0]
  d=_Q22[0]if f<0 else _Q22[1]if f==0 else _Q22[2]if h and all(not p*l<=f<=o*l for l in h)else None
  if d is not None:b.append({_y:e,_x:float(f),_R:i,_i:d,_ak:c[_ak],'prev_val':float(k)if k is not None else None,'next_val':float(j)if j is not None else None})
  else:a[e]=c
def _extract_quarter_series_guarded(facts):
 d,q=[],facts.get(_T,{})if _7(facts,dict)else{}
 for v,(t,s)in enumerate(rank.REVENUE_TAGS):
  for g,p in(u if _7(u:=(q.get(t)or{}).get(s,{}).get(_ag,{}),dict)else{}).items():
   if not _7(p,list)or not _7(g,str)or not cp.CURRENCY.fullmatch(g):continue
   a,n,l,j,f=cp.scan_unit_quarter_buckets(p,g);b=[]
   for fn in(cp.derive_q4_candidates(a,j,l,f,g),cp.derive_q1_candidates(a,n,f,g),cp.derive_ytd_gap_candidates(a,n,l,j,f,g)):_gd(fn,a,g,b)
   if a or b:h,o=max(a)if a else'',max([*a.keys(),*(r[_y]for r in b)]);d.append((f'{t}:{s}',g,a,b,bool(a)and not any(r[_y]>h for r in b)and bool(cp.quarters_of({e:r[_x]for e,r in a.items()if r.get(_R)==g},h)),h,o,cp.ttm_sum(a)or 0.,v))
 if not d:return None,None,{},[]
 i=(date.fromisoformat(max(c[6]for c in d))-timedelta(days=100)).isoformat();k=max(d,key=lambda c:(c[6]>=i,len(c[2])>=5,len(c[2])>=4,c[4],c[1]=='USD',c[5],c[7],len(c[2])+len(c[3]),-c[8]));return k[0],k[1],k[2],k[3]
def derive_quarterly_revenue(facts,source_sha256,*,report_day=None):
 m=report_day or utcnow().date();x,g,b,c=_extract_quarter_series_guarded(facts);d=lambda B,t=None,u=g,z=len(b),v=c,w=x:{_u:_bf,_i:B,_aI:w,_aa:t,_ai:u,_aD:z,_aE:v,_B:None}
 if not b:return d(max(c,key=lambda r:r[_y])[_i])if c else d(_a4 if _is_ifrs_or_fpi(facts)else _Q22[3],None,None,0,[],None)
 a=max(b);l=date.fromisoformat(a)
 if s:=[r for r in c if r[_y]>a]:return d(max(s,key=lambda r:r[_y])[_i],a)
 if not(f:=cp.quarters_of({e:r[_x]for e,r in b.items()if r.get(_R)==g},a)):
  n=[r for r in c if 0<=(l-date.fromisoformat(r[_y])).days<=310];return d(max(n,key=lambda r:r[_y])[_i]if n else(_a4 if _is_ifrs_or_fpi(facts)else _Q22[4])if len(b)<cp.QUARTERS else'GAP',a)
 if any(not _eo(q[_G])for q in f):return d(_Q22[5],a)
 A,k,j=b[a],rank._near(b,a,364),rank._near(b,a,91);i=rank._near(b,j[_y],364)if j else None
 y,h=A[_x]/k[_x]-1 if k and k.get(_R)==g and k[_x]>0 else None,j[_x]/i[_x]-1 if j and i and j.get(_R)==g and i.get(_R)==g and i[_x]>0 else None
 o={_aa:a,'yoy':float(y)if _af(y)is not None else None,'yoy_prev':float(h)if _af(h)is not None else None,_PC['s6']:f,_ak:[b[q[_y]].get(_ak)or[rank._fact_operand(b[q[_y]],g)]for q in f],_E:source_sha256}
 return d(_Q22[6],a)if(p:=cp.validate_basis(o,m))is None else d(_Q22[7],a)if not 0<=(m-l).days<=cp.MAX_ANCHOR_DAYS else{_u:_z,_i:None,_aI:x,_aa:a,_ai:g,_aD:len(b),_aE:c,_B:p}
def submissions_rows(a):
 c=_PC['se'],_v,'filingDate',_aJ;_req(_7(a,dict)and all(_7(a.get(k),list)for k in c),_Q23[0]if not _7(a,dict)else _Q23[1]);_req(len({len(a[k])for k in c})==1,_Q23[2]);out=[]
 for b in zip(*(a[k]for k in c)):
  _req(all(_7(v,str)for v in b),_aS)
  if b[1]in ANNUAL_FORMS:out.append({_n:b[0],_v:b[1],_j:b[2],_aJ:b[3]})
 return out
def history_descriptors(d,c):
 b=[]
 for a in d.get(_am,{}).get('files',[]):_req(_7(a,dict),_Q23[3]);_req(_7(e:=a.get(_M),str)and HISTORY_NAME.fullmatch(e)and e.startswith(f'CIK{c:010d}-'),_Q23[4]);_req((g:=parse_date(a.get(_aK)))is not None and(f:=parse_date(a.get(_aN)))is not None and g<=f,_Q23[5]);b.append({_M:e,_aK:g.isoformat(),_aN:f.isoformat()})
 return b
exact_accession_match=lambda b,a:(d:=parse_date(b.get(_O)))is not None and(c:=parse_date(b.get(_l)))is not None and a.get(_n)==b.get(_n)and a.get(_v)==b.get(_v)and a.get(_v)in ANNUAL_FORMS and a.get(_j)==b.get(_j)and a.get(_aJ)==b.get(_l)and ACCESSION.fullmatch(str(b.get(_n,'')))is not None and 330<=(c-d).days<=385
def load_historical(f,b,a):
 if(d:=(f,b[_M]))not in a:c,e=from_sec_json(_Q[42]+b[_M]);_req(_7(c,dict),_Q23[6]);a[d]=submissions_rows(c),e
 return a[d]
def bind_fact_to_submissions(d,b,c,ix=None):
 if b.get(_c)!=d.get(_c):return False,_Q24[0]
 if a:=ix.get(d.get(_n))if ix is not None else[r for r in b.get(_an,[])if r.get(_n)==d.get(_n)]:return len(a)==1 and exact_accession_match(d,a[0]),_be
 if(e:=parse_date(d.get(_j)))is None:return False,_Q24[1]
 for f in(h for h in b.get('history',[])if h[_aK]<=e.isoformat()<=h[_aN]):
  if a:=[r for r in _try(lambda:load_historical(b[_c],f,c)[0],(),SourceFailure)if r.get(_n)==d.get(_n)]:return len(a)==1 and exact_accession_match(d,a[0]),_az
 return False,_Q24[2]
def strict_net_margin(b,a):
 f,e=(_P,_PC['sn2'])if a[_K18]in IFRS_REVENUE else(_ad,'NetIncomeLoss')
 if not _7(d:=b.get(_T,{}).get(f,{}).get(e,{}).get(_ag,{}).get('USD',[]),list):return
 c=[float(i[_x])for i in d if _7(i,dict)and i.get('accn')==a[_n]and i.get(_v)==a[_v]and i.get(_j)==a[_j]and i.get(_aq)==a[_O]and i.get(_y)==a[_l]and _af(i.get(_x))is not None]
 return c[0]/a[_G]if len(c)==1 and a[_G]>0 else None
def choose_bound_pair(d,h,g):
 a,c,l,ix=[],{_be:0,_az:0},utcnow().date(),{}
 for r in h.get(_an,[]):ix.setdefault(r.get(_n),[]).append(r)
 for j in d.values():
  for r in j:
   f={**r,_c:h[_c]};s,o=bind_fact_to_submissions(f,h,g,ix)
   if s:a.append(f);c[o]+=1
 if not a:return None,c
 e,n=None,lambda x:(x[_l],x[_j],str(x[_v]).endswith('/A'))
 for k in*REVENUE,*IFRS_REVENUE:
  i=sorted([x for x in a if x[_K18]==k],key=n,reverse=True)
  for b in i:
   if(l-parse_date(b[_j])).days<=540 and(t:=next((p for p in i if 340<=(parse_date(b[_l])-parse_date(p[_l])).days<=390 and p[_j]<=b[_j]),None)):
    if e is None or b[_l]>e[0][_l]:e=b,t
    break
 for b in(q:=sorted(a,key=n,reverse=True)):
  if e is not None and b[_l]<=e[0][_l]:break
  if(l-parse_date(b[_j])).days<=540 and(m:=[p for p in q if 340<=(parse_date(b[_l])-parse_date(p[_l])).days<=390 and p[_j]<=b[_j]]):e=b,sorted(m,key=lambda p:p[_K18]!=b[_K18])[0];break
 if e:nw,ol=e;e=nw,next((r for r in d.get(nw[_K18],())if r[_n]==nw[_n]and r[_l]==ol[_l]),ol)
 return e,c
def _cf_shares_yoy(g,b,m):
 if(c:=_try(lambda:rank.split_adjusted_shares(g,b[_l])))and _7(c,(tuple,list))and _af(c[0])is not None:return float(c[0])
 n,j,l=g.get(_T)or{}if _7(g,dict)else{},parse_date(b[_l]),parse_date(m[_l])
 if not(j and l):return
 for i,h,d in('dei',_PC['s37'],False),(_ad,_PC['s38'],False),(_P,_PC['s39'],False),(_ad,_PC['s3a'],True),(_ad,_PC['sn3'],True),(_P,_PC['s6o'],True):
  e=[r for r in(((n.get(i)or{}).get(h)or{}).get(_ag)or{}).get('shares')or()if _7(r,dict)and _eo(r.get(_x))and parse_date(r.get(_y))and(not d and _aq not in r or d and(q:=parse_date(r.get(_aq)))and 330<=(parse_date(r[_y])-q).days<=385)]
  fn=lambda k,f:next((float(r[_x])for r in sorted(e,key=lambda r:(r.get('accn')!=f,abs((parse_date(r[_y])-k).days),str(r.get(_j)or'')))if abs((parse_date(r[_y])-k).days)<=45),None)
  if(o:=fn(j,b.get(_n)))and(p:=fn(l,m.get(_n))):return o/p-1.
strict_ranked_fund=lambda c,d,b:None if(a:=b.get(c))is None or a[_c]!=d or not a[_ah]else{'source':_Q25[0],_aj:_Q25[1].format(d),_v:a[_v],_j:a[_j],_n:a[_n],_G:a[_bg],_ai:'USD',_aa:a[_l],_W:a[_W],_aA:a.get(_aA),_PC['s9t']:None,'rpo_yoy':None,'shares_yoy':None,'rpo':None,_Q25[2]:a[_E],_Q25[3]:True,**({_B:a[_B]}if a.get(_B)is not None else{})}
def _facts(cik):
 p=OFFSLOT_FACTS/f'CIK{cik:010d}.json'
 if(m:=_try(lambda:p.stat().st_mtime,None,OSError))is not None and 0<=time.time()-m<=OFFSLOT_FACTS_HOURS*3600 and(h:=_try(p.read_bytes,b'',OSError))and _7(b:=_try(lambda:cp.loads_quiet(h),None,ValueError),dict)and int(b.get(_c,-1))==cik:return b,{_A:sha(h),_K:cp.utc_iso(datetime.fromtimestamp(m,timezone.utc)),_ab:_a8}
 return from_sec_json(_Q25[1].format(cik),a=True)
def _pmap(fn,items):
 with ThreadPoolExecutor(FETCH_WORKERS)as x:return list(x.map(fn,items))
class Run:
 def __init__(s):s.now,s.mem=_cu(floor_sec=True),{}
 def get(s,k,make):
  if k not in s.mem:s.mem[k]=make()
  return s.mem[k]
 identity=property(lambda s:s.get('identity',lambda:load_json(RUN/_aF)));fundamentals=property(lambda s:s.get(_bc,lambda:load_json(RUN/_ay)));eligible=property(lambda s:s.get('eligible',lambda:load_json(RUN/_aG)))
 def facts(s,ciks):
  m=s.mem.setdefault(_T,{});w=sorted({c for c in ciks if c not in m})
  for c,r in zip(w,_pmap(lambda x:_try(lambda:_facts(x),(None,{}),SourceFailure),w)):m[c]=r
  return m
step_zh_names=lambda r:{_i:_Q26[0],_S:_Q26[1],_u:_N}
def step_identity_shards(r):
 d,m=raw_sec_mapping();r.mem['mapping']=d;a={c[_aP]for l in original_layers()for c in l['capturers']};b=[d[t]for t in a if t in d];_req(len(b)>=20,_Q26[2])
 _req(_bp(_aU,j:=os.environ.get('B33_COHORT_SEED','B33-A')),_as);g=env_int('B33_COHORT_LIMIT',len(b),20,120);b=sorted(b,key=lambda x:sha((j+':'+x[_k]).encode('ascii')))[:min(g,len(b))]
 k={_ao:_Q26[3],_K:iso(),_PC['smn']:len(a&set(d)),_PC['smo']:len(a),_Q44[0]:m[_A],_Q44[1]:len(b)<len(a&set(d)),_Q44[2]:j,_Q44[3]:g,_ac:b,_PC['smp']:sorted(a)};store_json(RUN/_aF,k);r.mem['identity']=k;return{_u:_z,_i:_Q26[4],_I:len(b)}
def step_serenity_signals(r):
 i=r.identity;a,k,e,d,F=[],{},{},{_bj:0,_a3:0,_a8:0},r.facts([m[_c]for m in i[_ac]])
 for m in i[_ac]:
  j,t=m[_c],m[_k];b,f=F[j]
  if b is None:k[t]={_u:_bf,_i:_Q27[0],_aI:None,_aa:None,_ai:None,_aD:0,_aE:[],_B:None};continue
  _req(_7(b,dict)and int(b.get(_c,-1))==j,_Q27[1]);k[t]=q=derive_quarterly_revenue(b,f[_A])
  if not(g:=annual_variants(b)):e[t]=q
  else:a.append({_c:j,_k:t,_L:m[_L],_E:f[_A],_aw:f[_K],_aV:g,_aL:q});d[f[_ab]]=d.get(f[_ab],0)+1
 _req(len(a)>=20,_Q27[2]);r.mem[_bc]=o={_ao:_Q27[3],'generated_at':iso(),_PC['smq']:len(a),_Q44[4]:d,_Q44[5]:e,_K14:a};store_json(RUN/_ay,o);return{_u:_z,_i:_Q27[4],_I:len(a)}
step_revenue_consensus=lambda r:{_u:_N,_i:_Q28[0],_S:_Q28[1]}
def _filing(d):
 b,c=from_sec_json(f"{_Q[42]}CIK{d[_c]:010d}.json");_req(_7(b,dict)and int(b.get(_c,-1))==d[_c],_Q28[2])
 return{_c:d[_c],_k:d[_k],_E:c[_A],_K:c[_K],_PC['smr']:str(b.get('sicDescription')or'UNKNOWN')[:120],_an:submissions_rows(b.get(_am,{}).get(_an)),'history':history_descriptors(b,d[_c])}
def _filings(r):a=[x for x in _pmap(lambda d:_try(lambda:_filing(d),None,SourceFailure),r.fundamentals[_K14])if x];_req(len(a)>=20,_Q28[3]);return{x[_k]:x for x in a}
step_industry_rotation=lambda r:{_u:_z,_i:_Q28[4],_I:len(r.get(_am,lambda:_filings(r)))}
def step_company_reports(r):
 k,w,l,a,e,b,g=r.fundamentals,r.get(_am,lambda:_filings(r)),cp.load(CANDIDATE)is None,[],{},0,0;F=r.facts([c[_c]for c in k[_K14]])
 u=[i for i,v in F.items()if v==(None,{})]+[c[_c]for c in k[_K14]if c[_k]not in w];_req(len(u)<2,_Q29[0]);u and print(f'STEP unreadable_cik_{u[0]} exit=0 seconds=0')
 for c in k[_K14]:
  if(n:=w.get(c[_k]))is None or n[_c]!=c[_c]:b+=1;continue
  o,q=choose_bound_pair(c[_aV],n,e);g+=q[_az]
  if o is None:b+=1;continue
  d,p=o;v,fm=F[c[_c]];_req(_7(v,dict)and int(v.get(_c,-1))==c[_c]and fm.get(_A)==c[_E],_Q29[1]);f=strict_net_margin(v,d);s,i,t,m=financial_factors(d[_G],p[_G],f,_cf_shares_yoy(v,d,p)if l else None);u0=c.get(_aL)if _7(c.get(_aL),dict)else None;h=u0.get(_B)if u0 and u0.get(_u)==_z else None
  a.append({_k:c[_k],_c:c[_c],_L:c[_L],_Q43[4]:d[_K18],_bg:d[_G],_PC['sn6']:p[_G],_W:round(m,8),_aA:None,_PC['smb']:round(f,8)if f is not None else None,_O:d[_O],_l:d[_l],_PC['sn7']:p[_O],_Q43[0]:p[_l],_j:d[_j],_Q43[1]:p[_j],_n:d[_n],_Q43[2]:p[_n],_v:d[_v],_Q43[3]:p[_v],_PC['sn8']:n[_E],_E:c[_E],_aw:c[_aw],_K35:True,_ah:True,'score':s,_a9:i,_Q43[5]:t,_Q43[6]:_Q29[2],**({_B:h}if h is not None else{}),**({_Q43[7]:u0.get(_i)}if u0 and u0.get(_i)else{})})
 _req(len(a)>=20,_Q29[3]);r.mem['eligible']=x={_ao:_Q29[4],_K:iso(),_Q43[8]:len(a),_PC['sms']:b,_PC['smt']:g,_PC['smu']:len(e),_K14:a};store_json(RUN/_aG,x);return{_u:_z,_i:_Q29[5],_I:len(a),'history_hits':g,'history_pages':len(e)}
def _leopold(r):
 try:return _leopold_book(r)
 except Exception as e:return{_aM:[],'filing':None,_aC:_bf,_i:e.reason if _7(e,SourceFailure)else _Q30[0]}
def _leopold_book(r):
 import v345_collect as lp;f,c=r.now,None
 if(m:=_try(lambda:OFFSLOT_13F.stat().st_mtime,None,OSError))is not None and 0<=time.time()-m<=OFFSLOT_13F_HOURS*3600:c=_try(lambda:load_json(OFFSLOT_13F),None,SourceFailure)
 if not _7(c,dict)or c.get(_aC)!='COMPLETE':
  e,k={},f'/Archives/edgar/data/{int(lp.CIK)}/'
  for x in(r.mem.get('mapping')or raw_sec_mapping()[0]).values():
   if g:=lp.normalize(x[_M]):e.setdefault(g,x[_k])
  def fetch(h):p=urlsplit(h);_req(p.scheme=='https'and not p.username and not p.password and p.port in(None,443)and not p.query and not p.fragment and(p.hostname==_bd and p.path.startswith(k)or p.hostname==_bb and(p.path==f'/submissions/CIK{lp.CIK}.json'or p.path.startswith(f'/submissions/CIK{lp.CIK}-submissions-')and p.path.endswith('.json'))),_Q30[1]);return source_get(h)[0]
  c=lp.LP_build(fetch,e,f)
 a=c.get('filing')or{};_req(c.get(_Q45[0])==2 and _7(c.get(_aM),list)and c[_aM]and _7(c.get(_ba),(int,float))and c[_ba]>0 and a.get(_n)and a.get('period')and a.get(_j)and(a.get(_Q45[1])or{}).get(_u)==_Q45[2]and c.get(_Q45[3]),_Q30[2]);_req((f.date()-parse_date(a['period'])).days<=lp.STALE_13F_DAYS,_Q30[3]);return c
step_leopold_13f=lambda r:{_u:_N,_i:c[_i]}if(c:=r.get('leopold',lambda:_leopold(r))).get('filing')is None else{_u:_z,_i:_Q30[4],_I:len(c[_aM]),_Q45[4]:c.get(_aC)}
def step_public_events(r):_req((a:=sum(bool(x.get(_K35)and x.get(_ah))for x in r.eligible[_K14]))>=20,_Q31[0]);return{_u:_z,_i:_Q31[1],_I:a}
def step_bottleneck_v3(r):
 h,e=r.eligible,r.get('leopold',lambda:_leopold(r));n={x[_k]:x for x in h[_K14]};a=rank.build(None,r.now,ciks={t:x[_c]for t,x in n.items()},fundamentals=lambda t,j:strict_ranked_fund(t,j,n),leopold=e);k=a['top'];_req(len(k)>=20,_Q31[2]);c,d,pl={},[],cp.load(CANDIDATE)
 for i,b in enumerate(k[:20],1):
  _req((t:=b[_aP])in n,_Q31[3]);c[b[_ap]]=c.get(b[_ap],0)+1;_req(c[b[_ap]]<=rank.MAX_PER_LAYER or pl,_Q31[4]);l=b['score_parts'];_req(l.get(_a0)==_aQ and l.get('confirmation')is None and l.get('size')is None and b.get(_PC['snc'])is None,_Q31[5])
  d.append({**n[t],'rank':i,'score':b['score'],_Q46[5]:b[_ap],_PC['sn9']:b['archetype'],_au:l,_PC['sna']:b.get('direction_reason'),_bk:None,_bl:None,_bh:_al,_PC['s0']:True})
 _req(len({x[_k]for x in d})==20,_Q32[0]);f={_ao:_Q32[1],_Q46[0]:iso(),'published':False,_Q46[1]:_al,_PC['smv']:e.get(_aC),_Q46[2]:len(a['all_scores']),_Q46[3]:len(a['excluded']),_at:sha(canon([x[_k]for x in d])),_V:d};store_json(RUN/_av,f);_iu(lambda:cp.atomic_write_json(RUN.parents[1]/_Q32[2],f));r.mem['top20']=f;return{_u:_z,_i:_Q32[3],_I:20,_Q46[4]:f[_at]}
def step_price_shards(r):_req(len(r.get('top20',lambda:load_json(RUN/_av))[_V])==20,_Q32[4]);return{_u:_N,_i:_al,_I:20,_S:_Q32[5]}
def step_market_observations(r):step_price_shards(r);return{_u:_N,_i:_Q32[6],_I:20,_S:_Q32[7]}
HANDLERS={n:globals()[f'step_{n}']for n in STEPS_IN_ORDER}
def run_step(a,r=None):
 t,r=time.monotonic(),r or Run()
 if a not in HANDLERS:print('B32_STEP UNKNOWN FAILED_REQUIRED');return 2
 try:c=HANDLERS[a](r);d=c.get(_u);_req(d in(_z,_N),_Q33[0]);_req(not(d==_N and a not in OPTIONAL),_Q33[1]);b,x=c[_i],0
 except SourceFailure as e:d,b,x=_aZ,e.reason,1
 except Exception:d,b,x=_aZ,_Q30[0],1
 log(f'step={a} status={d} reason={b}');print(f'B32_STEP {a} {d} {b}');print(f'STEP {a} exit={x} seconds={int(time.monotonic()-t)}',flush=True);return x
def verify_run():
 w,u,b=(load_json(RUN/f)for f in(_aF,_aG,_av));load_json(RUN/_ay);q,A={x[_k]for x in w[_ac]},{x[_k]:x for x in u[_K14]};_req(20<=len(q)and 20<=len(A)and set(A)<=q,_Q33[2]);_req(len(b[_V])==20 and sorted(x['rank']for x in b[_V])==list(range(1,21)),_Q33[3])
 for x in b[_V]:_req(x[_bk]is None and x[_bl]is None and x[_bh]==_al,_Q33[4]);_req(x[_E]and parse_date(x[_j])and x[_k]in A,_Q33[5]);_req(not any(k in x[_a9]for k in PRICE_FACTORS),_Q33[6]);_req(x.get(_ah)and x.get(_K35)and x[_au].get(_a0)==_aQ and x[_au].get(_PC['sc'])==75,_Q33[7])
 _req(b[_at]==sha(canon([x[_k]for x in b[_V]])),_Q33[8]);log(_PC['smw']);print(_Q[34]);print(_Q[35]);return 0
def verify():
 try:return verify_run()
 except SourceFailure as e:log(_PC['snb']+e.reason);print('B32_VERIFY FAILED '+e.reason);return 1
def run_all():
 t,r=time.monotonic(),Run()
 if f:=[n for n in STEPS_IN_ORDER if run_step(n,r)]:print('V342_SEC_12STEP FAILED required='+','.join(f));return 1
 if verify():print('V342_SEC_12STEP FAILED VERIFICATION');return 1
 print(f'V342_SEC_12STEP OK seconds={int(time.monotonic()-t)}');return 0
def main(argv=None):
 if os.environ.get('B33_NETWORK_GUARD_ACTIVE')!='1':print(_Q[36]);return 1
 c=argparse.ArgumentParser();c.add_argument('command',choices=('run-all','step','verify'));c.add_argument(_M,nargs='?');a=c.parse_args(argv);return run_all()if a.command=='run-all'else verify()if a.command=='verify'else 2 if a.name is None else run_step(a.name)
if __name__=='__main__':sys.exit(main())
