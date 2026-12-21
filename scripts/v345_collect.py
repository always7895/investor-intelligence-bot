#!/usr/bin/env python3
_K0,_K1,_K2,_K3,_K4,_K5,_K6,_K7,_K8,_K9,_K10,_K11,_K12,_K13,_K14,_K15,_K16,_K17,_K18,_K19,_K20,_K21,_K22,_K23,_K24,_K25,_K26,_K27,_K28,_K29,_K30,_K31,_K32,_K33,_K34,_K35,_K36,_K37,_K38,_K39,_K40,_K41,_K42,_K43,_K44,_K45,_K46,_K47,_K48,_K49,_K50,_K51,_K52,_K53,_K54,_K55,_K56,_K57,_K58,_K59,_K60,_K61,_K62,_K63,_K64,_K65,_K66,_K67,_K68,_K69,_K70,_K71,_K72,_K73,_K74,_K75,_K76,_K77,_K78,_K79,_K80,_K81,_K82,_K83,_K84,_K85,_K86,_K87,_K88,_K89,_K90,_K91,_K92,_K93,_K94,_K95,_K96,_K97,_K98,_K99,_K100,_K101,_K102,_K103,_K104,_K105,_K106,_K107,_K108,_K109,_K110,_K111,_K112,_K113,_K114,_K115,_K116,_K117,_K118,_K119,_K120,_K121,_K122,_K123,_K124,_K125,_K126,_K127,_K128,_K129,_K130,_K131,_K132='status','collector','cik','filed','max_age_hours','requests','form','refresh_hours','end','ticker','cusip','failed','name','universe_prices','reason','tickers','shares','timeout_seconds','symbol','records','payload','nonsec_fundamentals','sec_companyfacts','event_date','leopold_13f','SKIPPED_FRESH','source_sha256','facts','action','identity_shards','sec_universe','nonus_revenue','prices_fx','value','issuer','accessionNumber','filingDate','symbols','FAILED','sources','source_url','subject','SKIPPED_SEC_BUSY','PARTIAL','accession','value_usd','sec_filings','news_radar','reason_zh','put_call','asOfDate','confidential_omitted','schema','max_rps','utf-8','start','items','filings','macro_industry','tw_regulatory','percent_of_class','primaryDocument','period','rotation','currency','replace','SKIPPED_DEADLINE','generated_at','cursor','complete','members','reporting_owner_verified','put_notional_usd','call_notional_usd','seconds','recent','long_shares','www.sec.gov','degraded_feeds','sec_pit','receipt','remaining','quarterlyTotalRevenue','revenue_trend_basis','scanned','FETCH_FAILED','long_value_usd','RECON_MISMATCH','public_events','zh_names','entries_ok','value_ok','acceptanceDateTime','universe','positions','ifrs-full','collected_at','revenue_twd','company_tickers_exchange.json','RECON_UNKNOWN','refresh_status','window_days','issuer_monthly_revenue','--if-older-than-hours','SKIPPED_RIGHTS_GATE','call_shares','currencyCode','NOT_REACHED','DOCUMENT_UNAVAILABLE','toxic_terms','latest_month','open_until','records_since','reportedValue','CONFIDENTIAL_OMITTED','data/cache/active_pool.json','universe_count','company_tickers.json','annualTotalRevenue','%Y-%m-%dT%H:%M:%SZ','V345_OFFSLOT_RUN_V1','quarters_emitted','payload_sha256','data/cache/identity_shards_latest.json','reconciliation','ownership_reconciliation','config/dynamic-pool-v1.json','shares_change_pct','statutory_financial_filings','SEC_FILINGS_BUDGET_EXHAUSTED','SEC_SUBMISSIONS_CIK_MISMATCH','quarterlyOrdinarySharesNumber','DELISTING_OR_DEREGISTRATION'
_U0,_U1,_U2,_U3,_U4,_U5,_U6,_U7,_U8,_U9,_U10,_U11,_U12,_U13,_U14,_U15,_U16,_U17,_U18,_U19,_U20,_U21,_U22,_U23,_U24,_U25,_U26,_U27,_U28,_U29,_U30,_U31,_U32,_U33,_U34,_U35,_U36,_U37,_U38,_U39,_U40,_U41,_U42,_U43,_U44,_U45,_U46,_U47,_U48,_U49,_U50,_U51,_U52,_U53,_U54,_U55,_U56,_U57,_U58,_U59,_U60,_U61,_U62,_U63,_U64,_U65,_U66,_U67,_U68,_U69,_U70,_U71,_U72,_U73,_U74,_U75,_U76,_U77,_U78,_U79,_U80,_U81,_U82,_U83,_U84,_U85,_U86,_U87,_U88,_U89='val','ciks','type','cache','date','.TW','panel','unit','code','lines','.TWO','cusips','fail','config','entries','factor','count','stale','error','filers','title','13F-HR/A','--output','providers','utf-8-sig','source_id','default','gate_ok','enabled','ttl_hours','<[^>]+>','owned_after','data.sec.gov','exchange','fullindex','fetched','summary','processed','data/cache/yahoo_rate_state.json','primary','quarterly','period_end','filed_date','results','real_kv_puts','options','history','billion','quarter_end','ytd_rejected','breaker','mentions','first_seen','last_seen','nameOfIssuer','\\d{4}-\\d{2}-\\d{2}','transactions','exchange_notice_metadata','listing_directory','tw_quarterly','revenue_consensus','native_relative','industry_rotation.py','cached_count','skipped_fresh','tickers_source','mapping_sha256','sec_universe_shards','anchor_audit','observed_at_utc','monthly_revenue_twd','global_nonus_total','default_cache_dir','price_shards','SKIPPED_RIGHTS_GATE:','primary_doc.xml','NEW HOLDINGS','principal_usd','schema_version','long_book_usd','filers_total','min_filers_for_signal','quarter_count','revenue_trend','adr_identity','\\d{4}-\\d{2}','missing_prior_ytd','fail_threshold','requests_per_run','dropped_per_document'
import argparse,calendar,html,http.client,inspect,json,math,os,re,sqlite3,subprocess,sys,time,urllib.error,urllib.parse,urllib.request,xml.etree.ElementTree as ET;from collections import Counter;from contextlib import contextmanager;from datetime import date,datetime,timedelta,timezone;from pathlib import Path;from typing import Mapping;from urllib.parse import urlparse;ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT/'scripts'));import core_primitives as cp,ranking_write_policy as sec_lock,v342_cadence as cadence;_ac,_af,_as,_cg,_cl,_dz,_ed,_eg,_fb,_hn,_ji,_mu,_mv,_qp,_ss,_ur,_vm,_xi=(sec_lock.SecLockBusy,re.fullmatch,re.compile,cp.safe_read_json,re.search,math.isfinite,re.sub,timezone.utc,cp.sha256_hex,cp.req,cp.parse_iso_day,cp.read_bounded_stream,cp.pos_float,cp.utc_iso,cp.try_do,cp.finite_float,cp.throw,html.unescape);CIK='0002045724';SUBMISSIONS=f'https://data.sec.gov/submissions/CIK{CIK}.json';TICKERS=ROOT/'data'/_U3/'v21'/_K98;CUSIP_MAP=ROOT/_U13/'leopold-cusip-map-v1.json';_n4=ROOT/_U13/'leopold-regime-events-v1.json';_e1=('SC 13D','SC 13D/A','SC 13G','SC 13G/A','SCHEDULE 13D','SCHEDULE 13D/A','SCHEDULE 13G','SCHEDULE 13G/A');_j3=0.25;_o2=0.5;_t4=('3','3/A','4','4/A');_h6=20;_j0=('P','S');_k8=0.005;STALE_13F_DAYS=200;_n2=24*1024*1024;_s5=_as('\\b(?:inc|incorporated|corp|corporation|co|company|ltd|limited|plc|holdings?|group|sa|nv|ag|se|class [a-z]|cl [a-z]|com|common stock|new|del|adr|ads|sponsored|the)\\b')
def normalize(name):a=_ed('[^a-z0-9 ]',' ',name.lower().replace('&',' and '));return _ed('\\s+',' ',_s5.sub(' ',a)).strip()
def ticker_index(path=TICKERS):
 a=json.loads(path.read_text(_K54));c=a['fields'];b={}
 for f in a['data']:
  d=dict(zip(c,f));e=normalize(str(d[_K12]))
  if e and e not in b:b[e]=str(d[_K9])
 return b
import operator as _op
def _j9(d,b):
 c=normalize(d)
 if not c:return
 if c in b:return b[c]
 a={e for f,e in b.items()if len(c)>=6 and(f.startswith(c)or c.startswith(f+' '))};return next(iter(a))if len(a)==1 else None
def parse_info_table(raw):
 k=cp.safe_parse_xml(raw);i=[]
 for h in k.iter():
  if h.tag.endswith('infoTable'):e=lambda j:next((f.text or '' for f in h.iter()if f.tag.endswith(j)),'');g=float(e(_K33));d=float(e('sshPrnamt'));b=e('putCall').strip().upper()or None;a=e('sshPrnamtType').strip().upper()or 'SH';_hn(not(not all((_dz(c)and c>=0 for c in(g,d)))or b not in(None,'PUT','CALL')or a not in('SH','PRN')),'LEOPOLD_TABLE_ROW_INVALID');i.append({_K34:e(_U54).strip(),_K10:e(_K10).strip().upper(),_K45:g,_K16:d,_K49:b,'prn_type':a})
 return i
_S=lambda a:not a[_K49]and a.get('prn_type','SH')!='PRN'
def _c0(a):
 a=(a or '').strip().upper()
 if len(a)!=9 or not a[8].isdigit():return False
 d=0
 for i,c in enumerate(a[:8]):
  if c.isdigit():b=int(c)
  elif 'A'<=c<='Z':b=ord(c)-55
  elif c in '*@#':b=36+'*@#'.index(c)
  else:return False
  if i%2==1:b*=2
  d+=b//10+b%10
 return int(a[8])==(10-d%10)%10
_i2=lambda a:json.loads(a.read_text(_K54))
def load_cusip_map(path=CUSIP_MAP):
 a=dict(_i2(path)[_U14])
 for b in a:
  if not _c0(b):_vm(ValueError(f'LEOPOLD_CUSIP_MAP_INVALID: {b}'))
 return a
_i6=lambda a=_n4:list(_i2(a)['events'])
def _n0(e,c,f,b):
 if not _c0(c):return(None,'NONE')
 d=b.get(c)
 if d is not None:a=d.get(_K9);return(a,'CUSIP_MAP')if a else(None,'NONE')
 a=_j9(e,f);return(a,'NAME')if a else(None,'NONE')
_l2=lambda root:None if root is None else next((' '.join((a.text or '').upper().split())for a in root.iter()if a.tag.endswith('amendmentType')and(a.text or '').strip()),None)
def _o7(e):
 if e is None:return
 a={}
 for d in e.iter():
  c=_c4(d.tag)
  if c in('tableEntryTotal','tableValueTotal','isConfidentialOmitted')and c not in a:a[c]=(d.text or '').strip()
 b=_b8(a.get('tableEntryTotal'));f=_b8(a.get('tableValueTotal'));return{_U14:None if b is None else int(b),_K33:f,_K51:a.get('isConfidentialOmitted','').lower()in('true','1','yes')}
def _s3(e,a):
 if a is None or a[_U14]is None or a[_K33]is None or(a[_K33]<0)or(a[_K33]==0 and a[_U14]!=0):return{_K90:None,_K91:None,_K51:bool(a and a[_K51]),_K0:_K99}
 b=len(e)==a[_U14];c=abs(sum((f[_K45]for f in e))-a[_K33])<=_k8*a[_K33];d=_K87 if not(b and c)else _K114 if a[_K51]else 'RECON_OK';return{_K90:b,_K91:c,_K51:a[_K51],_K0:d}
_p5=(_K87,_K99,_K114,'RECON_OK')
def _l(b):
 if not b:return{_K90:None,_K91:None,_K51:False,_K0:_K99}
 def a(key):d=[c[key]for c in b];return None if any((e is None for e in d))else all(d)
 return{_K90:a(_K90),_K91:a(_K91),_K51:any((c[_K51]for c in b)),_K0:min((c[_K0]for c in b),key=_p5.index)}
_c4=lambda a:a.rsplit('}',1)[-1];_b8=lambda b:cp.try_call(lambda:((a:=float(str(b).replace(',','').strip())),a if _dz(a)and a>=0 else None)[-1],None,(TypeError,ValueError))
def _a9(a):
 a=(a or '').strip();b=_af('(\\d{2})[/-](\\d{2})[/-](\\d{4})',a)
 if b:a=f'{b.group(3)}-{b.group(1)}-{b.group(2)}'
 return cp.try_call(lambda:date.fromisoformat(a).isoformat()if _af(_U55,a)else None,None,ValueError)
def _b9(g,a):b=_ed('\\s+',' ',_ed(_U30,' ',g));e=_cl('CUSIP(?: No\\.?| Number)?[:\\s]+([0-9A-Z]{9})\\b',b,re.I);a[_K10]=e.group(1).upper()if e else None;f=_cl('Date of Event[^0-9]{0,80}(\\d{2}/\\d{2}/\\d{4})',b,re.I);a[_K23]=_a9(f.group(1))if f else None;d=_cl('Aggregate Amount Beneficially Owned[^0-9]{0,80}([\\d,]{4,})',b,re.I);a[_K16]=_b8(d.group(1))if d else None;c=_cl('Percent of Class[^0-9]{0,80}(\\d+(?:\\.\\d+)?)\\s*%?',b,re.I);a[_K60]=_b8(c.group(1))if c else None;return a
_k5=lambda c,b:next((a.text.strip()if(a.text or '').strip()else next(((d.text or '').strip()for d in a if _c4(d.tag)==_K33),'')for a in c.iter()if _c4(a.tag)==b),'')
def _c7(g):
 c=cp.safe_parse_xml(g);e=[_k5(b,'rpOwnerCik')for b in c.iter()if _c4(b.tag)=='reportingOwner'];a=[]
 for f in c.iter():
  b=f
  if not _c4(b.tag)!='nonDerivativeTransaction':a.append({_U4:_a9(_k5(b,'transactionDate')),_U8:_k5(b,'transactionCode').upper(),_K16:_b8(_k5(b,'transactionShares')),_U31:_b8(_k5(b,'sharesOwnedFollowingTransaction')),'nature':_k5(b,'directOrIndirectOwnership').upper()})
 return{_K18:_k5(c,'issuerTradingSymbol').upper(),_K34:_k5(c,'issuerName'),'owners':[d for d in e if d],_U56:a}
def _m2(a):
 for b in a:
  try:
   if int(b)==int(CIK):return True
  except ValueError:pass
 return False
def _g3(b):
 a=[c for c in b if c[_U8]in _j0 and c[_U31]is not None and c[_U4]]
 if not a:return(None,None)
 if len({c['nature']for c in a})>1:
  a=[c for c in a if c['nature']=='D']
  if not a:return(None,None)
 d=max(range(len(a)),key=lambda i:(a[i][_U4],i));return(a[d][_U31],a[d][_U4])
def currency(item,*,small_book,regimes,event,recon_mismatch=False):
 c=1.0;b=[]
 if small_book:c*=_j3;b.append('SMALL_BOOK')
 e=(event or{}).get(_K23)or(event or{}).get(_K3)or '';a=(event or{}).get(_K16);f=event is not None and a is not None and(item[_K76]>0)
 for d in regimes:
  if not(f and e>=d[_U4]):c*=float(d[_U15]);b.append('REGIME_'+d['id'])
 if event is not None:
  if f:c*=min(1.0,a/item[_K76]);b.append(f"EVENT_{event['form']}_{event['filed']}")
  elif a is None:b.append('EVENT_SHARES_UNKNOWN')
 if recon_mismatch:c*=_o2;b.append(_K87)
 return(c,b)
def _C(e):f=(_K6,_K35,_K36,'reportDate');_hn(not(not isinstance(e,dict)or not all((isinstance(e.get(d),list)for d in f))or len({len(e[d])for d in f})!=1),'LEOPOLD_SUBMISSION_SHAPE');a={d:list(e[d])for d in f};c=e.get(_K61,['']*len(a[_K6]));_hn(not(not isinstance(c,list)or len(c)!=len(a[_K6])),'LEOPOLD_SUBMISSION_LENGTH');a[_K61]=list(c);b=e.get(_K92,['']*len(a[_K6]));_hn(not(not isinstance(b,list)or len(b)!=len(a[_K6])or(not all((isinstance(g,str)for g in b)))),'LEOPOLD_ACCEPTANCE_TIME_SHAPE');a[_K92]=list(b);return a
def _y(c,j):
 f={};g={}
 for i,h in enumerate(c[_K6]):
  d=_a9(c[_K36][i]);_hn(not d is None,'LEOPOLD_FILING_DATE_INVALID')
  if not date.fromisoformat(d)>j and(not h not in('13F-HR',_U21)):
   b=_a9(c['reportDate'][i]);_hn(not(b is None or b[5:]not in('03-31','06-30','09-30','12-31')or b>d),'LEOPOLD_REPORT_PERIOD_INVALID');a=c[_K35][i];_G(a);e=(a,d,b,h)
   if a in g:_hn(not g[a]!=e,'LEOPOLD_ACCESSION_CONFLICT')
   else:g[a]=e;f.setdefault(b,[]).append(e)
 return f
def stale_quarter(period,now):b=(now.date()-date.fromisoformat(period)).days;a=b>STALE_13F_DAYS;return{_K62:period,'age_days':b,'threshold_days':STALE_13F_DAYS,_U15:0.0 if a else 1.0,_K0:'STALE_QUARTER'if a else 'LAGGED_QUARTER_END','applied_by':'RANKING_AGE_GATE',_K48:'申報季末超過 200 天，投資線索權重歸零。'if a else '13F 僅代表申報季末部位，並非即時持股。'}
_i8='V345_OFFSLOT_CACHE_V1';_f4=8.0;DEFAULT_SEC_RPS=6.5;_s=250;SEC_TICKERS_URL='https://www.sec.gov/files/company_tickers.json';SEC_TICKERS_EXCHANGE_URL='https://www.sec.gov/files/company_tickers_exchange.json';_f6='https://data.sec.gov/api/xbrl/companyfacts/CIK{cik:010d}.json';_q='https://data.sec.gov/submissions/CIK{cik:010d}.json';_e8=32*1024*1024;_a4=4*1024**3;_L=30.0;SEC_LOCK_WAIT_SECONDS=60.0;_i7=frozenset((_K77,_U32));_b1='Cache';_e9=(_K58,_K88,_K89,_K29);_b0=(cadence.COLLECTOR_TASK_LIMIT_MINUTES-5)*60.0;DEGRADED_RETRY_HOURS=24.0;_n3=2.0;_h9=250;_d9=800;_Y=3;_e4=40000;_e6=8;_e5=90;_p9=('twse_openapi_public','TW','TWSE_OPENAPI');_p8=('tpex_openapi_public','TW','TPEX_OPENAPI');_p2={_K58:(('bls_public_data_ppi','US','BLS_PUBLIC_API','macro_ppi_series'),(*_p9,_K102),(*_p8,_K102)),_K88:((*_p9,_U57),(*_p8,_U57)),_K89:(('wikidata_zh_labels','GLOBAL','WIKIDATA_SPARQL','issuer_zh_names'),),_K29:((*_p9,_U58),(*_p8,_U58)),_K31:((*_p9,_K102),(*_p8,_K102)),_U59:((*_p9,_K128),(*_p8,_K128)),_U60:(('yahoo_finance_earnings_trend','GLOBAL','YAHOO_EARNINGS_TREND','analyst_consensus'),),_K21:(('yahoo_finance_fundamentals_timeseries','GLOBAL','YAHOO_FUNDAMENTALS_TIMESERIES','issuer_fundamentals_timeseries'),)};_a={_K58:{_K7:8.0,_K4:24.0,_K17:600},_K88:{_K7:6.0,_K4:24.0,_K17:480},_K89:{_K7:48.0,_K4:192.0,_K17:600},_K29:{_K7:24.0,_K4:192.0,_K17:480},'sec_bulk':{_K7:168.0,_K4:336.0,_K17:1800},_K22:{_K7:1.0,_K4:168.0,_K17:900},_K31:{_K7:8.0,_K4:72.0,_K17:900},_K21:{_K7:1.0,_K4:96.0,_K17:600},'asia_filings':{_K7:24.0,_K4:96.0,_K17:600},_K59:{_K7:6.0,_K4:36.0,_K17:120},_K32:{_K7:6.0,_K4:96.0,_K17:900},_K24:{_K7:20.0,_K4:96.0,_K17:900},_K46:{_K7:4.0,_K4:72.0,_K17:900},_K30:{_K7:1.0,_K4:72.0,_K17:2700},_K13:{_K7:1.0,_K4:72.0,_K17:900},_K47:{_K7:0.75,_K4:12.0,_K17:600}};COLLECTOR_ORDER=tuple('macro_industry public_events zh_names identity_shards news_radar sec_companyfacts nonus_revenue prices_fx nonsec_fundamentals tw_regulatory leopold_13f sec_filings universe_prices sec_universe'.split());_s8=_as('^[a-z][a-z0-9_]{0,39}$');_o4=_as('^CIK(\\d{10})\\.json$');_j4=3;_o1=200;_h0=3;_g9=7;_a5=6.0;_a1=7.0;_h1=400;_z=3;_i0=('10-K','10-K405','10-KT','10-K/A');_b5=400;_a7=900.0;_a0=0.6;_M=150;_V=7;_b2=100;_U=1000;_g7=1.0;NONSEC_MAX_STORED_SYMBOLS=45000;_a6=200;NONSEC_FUND_BATCH_PER_RUN=150;_e7=300.0;COLLECTOR_SAFE_STOP_SECONDS=1650.0;_I=25;GLOBAL_PRICES_ROSTER_SEED=200;TASK_STOP_SECONDS=2280.0;POST_STEP_MIN_SECONDS=180.0;_c9=300.0;LEOPOLD_13F_MAX_REQUESTS=400;_g6=4.0;_d0=6.0;_d2=120.0;SEC_FILINGS_MAX_REQUESTS=800;_c1=3;_W=lambda:cp.utc_now(floor_sec=True);_iso=_qp;_n=lambda r:cp.parse_utc_iso(r,strict_z=True);_canon_bytes=cp.canon_bytes;_F=_fb;_b=cp.assert_inside;atomic_write_bytes=cp.atomic_write_bytes;_req=_hn;atomic_write_json=lambda p,v:cp.atomic_write_json(p,v,newline=True);companyfacts_cache_dir=lambda root:Path(root).resolve().parent/_b1/_K22;_rj=cp.rjson;_try=lambda fn,default=None,exc=(OSError,ValueError,KeyError,TypeError):_ss(fn,default,exc);_n5=lambda a,cache_dir:(lambda b:(_req(b!=a and a not in b.parents,'SEC_CACHE_INSIDE_RUNTIME'),b)[1])(Path(cache_dir).resolve()if cache_dir is not None else companyfacts_cache_dir(a))
class _d(urllib.request.HTTPRedirectHandler):
 def __init__(self,check):self._check=check;return
 def redirect_request(self,req,fp,code,msg,headers,newurl):
  if callable(self._check):self._check(newurl)
  else:raise ValueError(self._check)
  return super().redirect_request(req,fp,code,msg,headers,newurl)
_h2=lambda a:urllib.request.build_opener(_d(a))
def _c5(a,*,b,d,c,f=45.0,h=None):
 from core_primitives import sec_identity_headers;e=sec_identity_headers();g=_h2(b)
 def i(j):
  a(urlparse(j))
  if h is not None:time.sleep(h)
  return cp.within(g.open(urllib.request.Request(j,headers=e),timeout=f),lambda r:_mu(r,c,err=d,exc_cls=ValueError))
 return i
def _c8(h,f,p,*,g=_a4,b=_L,l=frozenset()):
 n=sorted(((k.stat().st_mtime,k.stat().st_size,k,m.group(1))for k in Path(h).iterdir()if(m:=_o4.fullmatch(k.name))and k.is_file()and(not k.is_symlink())),key=lambda r:r[0]);j=p.timestamp();i=[];a=0;c=0
 for o in n:
  d=o
  if j-d[0]>b*86400.0:d[2].unlink();f.pop(d[3],None);a=a+1
  else:i.append(d)
 e=sum((r[1]for r in i))
 for d in i:
  if e<=g or((d[2].unlink(),f.pop(d[3],None),(e:=_op.isub(e,d[1])),(c:=(c+1)))if d[3]not in l else None,False)[-1]:break
 return{'removed_age':a,'removed_size':c,'bytes':max(e,0)}
_q7=lambda a:type(a).__name__+(':'+m if(m:=cadence.sanitize_text(a))else '')
def cache_path(root,name):_req(_s8.fullmatch(name),'OFFSLOT_COLLECTOR_NAME_INVALID');return _b(root,Path(root)/'data/cache'/name/'latest.json')
def write_stamped_cache(root,name,payload,*,now=None,max_age_hours=None,source_meta=None):_req((a:=float(max_age_hours if max_age_hours is not None else _a.get(name,{}).get(_K4,24.0)))>0,'OFFSLOT_MAX_AGE_INVALID');b=cache_path(root,name);c=_F(_canon_bytes(payload));atomic_write_json(b,{_K52:_i8,_K1:name,_K96:_iso(now or _W()),_K4:a,_K122:c,_K20:payload,**({'meta':source_meta}if source_meta is not None else{})});_try(lambda:_stamp_ok(b,c,_vstamp(b),True),None,OSError);return b
_VS={};_vstamp=lambda h:(lambda t:f'{t.st_size} {t.st_mtime_ns}')(h.stat())
def _stamp_ok(h,s,t,write=False):
 if write:h.with_name(h.name+'.stamp').write_text(f'{t} {s}',encoding='ascii');_VS[str(h)]=(t,s);return True
 return _VS.get(str(h))==(t,s)or _try(lambda:h.with_name(h.name+'.stamp').read_text('ascii')==f'{t} {s}',False,(OSError,UnicodeError))
def _q3(j,i,k,b,f):
 if not(h:=cache_path(j,i)).is_file():return
 t=_vstamp(h)
 if not isinstance((d:=_rj(h)),dict)or d.get(_K52)!=_i8 or(d.get(_K1)!=i)or(_K20 not in d)or((g:=_n(d.get(_K96)))is None)or(not isinstance((a:=d.get(_K4)),(int,float)))or isinstance(a,bool)or(a<=0):return
 c=float(a)if b is None else min(float(a),float(b));e=((k or _W()).astimezone(_eg)-g).total_seconds()
 if c<=0 or e<-300 or(not f and e>max(0.0,c*3600.0-120.0))or not isinstance(s:=d.get(_K122),str):return
 if _stamp_ok(h,s,t):return d
 if s!=_F(_canon_bytes(d[_K20])):return
 if _vstamp(h)==t:_try(lambda:_stamp_ok(h,s,t,True),None,OSError);_VS[str(h)]=(t,s)
 return d
load_fresh_cache=lambda root,name,now=None,*,max_age_hours=None,ignore_age=False,merge_shards=True:_j5(root,name,_try(lambda:_q3(root,name,now,max_age_hours,ignore_age),None,(OSError,ValueError,TypeError,KeyError,UnicodeError)),merge_shards);_e2=lambda root,a:cache_path(root,'prices')if a==_K32 else _b(root,Path(root)/'data/cache/leopold_13f_t10_latest.json');_l3=lambda c,a=0.0,b=15.0:(lambda f,e:any((0.0<(e+timedelta(days=d,hours=h)-f).total_seconds()<b*60.0 for d in(0,1)for h in cadence.UTC_SLOTS)))(cadence.utc(c)+timedelta(seconds=max(0.0,a)),(cadence.utc(c)+timedelta(seconds=max(0.0,a))).replace(hour=0,minute=0,second=0,microsecond=0));_w=lambda a,f,d,b=None,*,g=None:(lambda c:(a.__setitem__(0,c)if isinstance(a,list)and a[0]is None else None,(e:=(c-(a[0]if isinstance(a,list)else a)))>=COLLECTOR_SAFE_STOP_SECONDS or(b is not None and c>=b)or _l3(f,e))[1])(d()if g is None else g);_O=lambda err:isinstance(err,urllib.error.HTTPError)and err.code==429 or getattr(err,_U8,None)==429 or(isinstance(err,RuntimeError)and '429'in str(err));stall_next=lambda prev,now,failed,records,busy:(lambda p:(lambda a:{'failed_streak':a+1 if failed>0 else a if busy else 0,_K19:records,_K112:p.get(_K112)if p.get(_K19)==records and _n(p.get(_K112))else _iso(now)})(int(p.get('failed_streak')or 0)))(prev if isinstance(prev,dict)else{});fail_reason=lambda err:(f'HTTP_{err.code}',not(400<=err.code<500 and err.code not in(403,429)))if isinstance(err,urllib.error.HTTPError)else(_q7(err),isinstance(err,OSError));fail_record=lambda fails,key,reason,retryable,now:(lambda a,b:(fails.__setitem__(key,{_K14:reason,'first':b.get('first',a),'last':a,_U16:int(b.get('count')or 0)+1,'retry':retryable}if isinstance(b,dict)and str(b.get(_K14)).split(':',1)[0]==reason.split(':',1)[0]else{_K14:reason,'first':a,'last':a,_U16:1,'retry':retryable}),[fails.pop(k,None)for k in sorted(fails,key=lambda k:(not fails[k].get('retry',True),str(fails[k].get('last'))))[:max(0,len(fails)-_o1)]]))(now.date().isoformat(),fails.get(key))and None;_T=lambda a:isinstance(a,dict)and int(a.get('count')or 0)>=_h0 and(not a.get('retry',True))
def stale_lines(root,now):p=Path(root)/_K115;return[*_sl0(root,now),*([f'STALE active_pool: generated {g}']if p.is_file()and(g:=cp.pool_stale(cp.safe_read_json(p),now))else[])]
def _sl0(root,now):return[]if not isinstance((b:=(a:=((load_fresh_cache(root,_K22,now,ignore_age=True)or{}).get(_K20)or{})).get('stall')),dict)else[*([f"STALE sec_companyfacts: failed > 0 for {b['failed_streak']} consecutive runs"]if int(b.get('failed_streak')or 0)>=_j4 else[]),*([f"STALE sec_companyfacts: PIT records unchanged at {b.get('records')} of {a.get('universe_count')} for {_a5:g} h or more"]if(c:=_n(b.get(_K112)))and(now-c).total_seconds()>=_a5*3600.0 and(int(b.get(_K19)or 0)+int(a.get('quarantined_uncovered')or 0)<int(a.get(_K116)or 0))else[])]
_B,_n8,_e=(lambda target,now,hours,allow_future=False:(a:=_try(lambda:_n(_rj(target).get(_K67)),None,(OSError,ValueError)))is not None and(-300.0 if allow_future else 0.0)<=(now-a).total_seconds()<hours*3600.0,lambda root,name,now:load_fresh_cache(root,name,now,merge_shards=False)is not None if name not in(_K32,_K24)else _B(_e2(root,name),now,_a[name][_K4],allow_future=True),lambda root,name,now,refresh_hours:refresh_hours>0 and load_fresh_cache(root,name,now,max_age_hours=refresh_hours,merge_shards=False)is not None)
class SecRateLimiter:
 def __init__(self,max_rps=DEFAULT_SEC_RPS,*,clock_fn=time.monotonic,sleep_fn=time.sleep):_req(not isinstance(max_rps,bool)and isinstance(max_rps,(int,float))and(0<max_rps<=_f4),'SEC_RATE_LIMIT_EXCEEDED');self.max_rps,self.min_interval,self._clock,self._sleep,self._last_at,self.requests=(float(max_rps),1.0/float(max_rps),clock_fn,sleep_fn,None,0)
 def acquire(self):
  b=self._clock();a=0.0
  if self._last_at is not None and(c:=(self.min_interval-(b-self._last_at)))>0:self._sleep(c);a=c;b=self._clock()
  self._last_at=b;self.requests+=1;return a
def _s1(b):
 import winreg
 with winreg.OpenKey(winreg.HKEY_CURRENT_USER,'Environment')as a:v=winreg.QueryValueEx(a,b)[0]
 return v if isinstance(v,str)and v else None
def _N():
 a=dict(os.environ)|{'PYTHONUTF8':'1','PYTHONDONTWRITEBYTECODE':'1'}
 for b in('SEC_CONTACT_EMAIL','SEC_CORE_USER_AGENT','SEC_USER_AGENT'):
  if not a.get(b)and(c:=_try(lambda v=b:_s1(v),None,(ImportError,OSError,ValueError))):a[b]=c
 return a
_g=lambda a,cwd,timeout,env:subprocess.run(a,cwd=str(cwd),stdout=subprocess.PIPE,stderr=subprocess.PIPE,encoding=_K54,errors=_K65,timeout=timeout,env=env).returncode
def _v(b,n,d,f,l,g,a,*,k,i):
 j=_a[d];c=False
 if d==_K58 and(not i)and(m:=(b/_U13/'industry-rotation-v1.json')).is_file():import industry_rotation as ir;p=_old_payload(b,d,n);c=not isinstance(p,dict)or p.get('config_sha256')!=ir.config_sha256(ir.load_config(m))
 if not i and(not c)and _e(b,d,n,j[_K7]):return{_K1:d,_K0:_K25}
 e=_b(b,b/f);e.parent.mkdir(parents=True,exist_ok=True)
 if(o:=k([sys.executable,'-B',str(b/'scripts'/l),*g,_K103,'0',_U22,str(e)],b,int(j[_K17]),_N()))!=0 or not e.is_file():return{_K1:d,_K0:_K38,'exit_code':o}
 h=_rj(e)
 if d==_K58:atomic_write_bytes(_b(b,b/'data/cache/industry_rotation_latest.json'),e.read_bytes())
 write_stamped_cache(b,d,h,now=n,max_age_hours=j[_K4],source_meta={_U61:f});return{_K1:d,_K0:'OK',**({a:len(h.get(a,{}if a=='names'else[]))}if a else{})}
collect_macro_industry=lambda root,now,*,runner=_g,force=False:_v(root,now,_K58,'data/v342-macro/industry_rotation_latest.json',_U62,('--refresh',),None,k=runner,i=force);_f1=lambda root,now,*,runner=_g,force=False:_v(root,now,_K88,'data/cache/public_event_research_latest.json',_U62,('--public-events','--refresh-sec'),'events',k=runner,i=force);_k2=lambda root,now,*,runner=_g,force=False:_v(root,now,_K89,'data/cache/zh_names_latest.json','build_identity_shards.py',('--zh-names',),'names',k=runner,i=force)
def _d5(d):
 import build_identity_shards as bis;c=_try(lambda:_rj(d),None)
 if not isinstance(c,dict):return[]
 a=[f for f in c.get('feeds')or()if isinstance(f,dict)];b={str(f.get('id'))for f in a}|{str(f.get('fallback_for'))for f in a if f.get('fallback_for')};b|={str(f)for f in[*(c.get('skipped_optional_feeds')or()),*(c.get(_K78)or())]};return sorted(set(bis.FEEDS)-b)
def collect_identity_shards(root,now,*,runner=_g,force=False):
 k=_a[_K29];e=load_fresh_cache(root,_K29,now);c=_b(root,root/_K123);a=_d5(c);b=DEGRADED_RETRY_HOURS if bool(e and e[_K20].get('degraded'))else k[_K7]
 if not force and(not a)and _e(root,_K29,now,b):return{_K1:_K29,_K0:_K25}
 c.parent.mkdir(parents=True,exist_ok=True);j=0.0 if force or a else b;h=runner([sys.executable,'-B',str(root/'scripts/build_identity_shards.py'),_K103,str(j),_U22,str(c)],root,int(k[_K17]),_N())
 if h not in(0,2)or not c.is_file():return{_K1:_K29,_K0:_K38,'exit_code':h}
 m=c.read_bytes();d=json.loads(m);i={_K52:d.get(_K52),_K67:d.get(_K67),_K19:d.get(_K19,0),'symbol_shards':len(d.get('symbol_shards',{})),'name_shards':len(d.get('name_shards',{})),'token_shards':len(d.get('token_shards',{})),'degraded':(g:=(h==2 or bool(d.get(_K78))or d.get('degraded')is True)),_K78:d.get(_K78,[]),'native_sha256':_F(m)};write_stamped_cache(root,_K29,i,now=now,max_age_hours=k[_K4],source_meta={_U61:_K123})
 if not g:return{_K1:_K29,_K0:'OK',**({'new_feeds':a}if a else{})}
 if i[_K78]:l='DEGRADED_US_FALLBACK+DEGRADED_FEEDS'if any((f.get('fallback_for')for f in d.get('feeds',[])))else 'DEGRADED_FEEDS';return{_K1:_K29,_K0:l,_K14:','.join(i[_K78])}
 return{_K1:_K29,_K0:'DEGRADED_US_FALLBACK'}
def parse_sec_universe(raw):
 e=json.loads(raw.decode());_req(isinstance(e,dict)and(not(isinstance(e.get('fields'),list)and isinstance(e.get('data'),list)and(not{_K2,_K9,_K12}.issubset(e['fields'])))),'SEC_UNIVERSE_SCHEMA_INVALID');a={}
 for g,b,h,d in cp.iter_sec_tickers(e):
  if g>0 and b:f=a.setdefault(g,{_K2:g,_K15:[],_K12:h,_U33:d});b not in f[_K15]and f[_K15].append(b)
 return[{**a[c],_K15:sorted(a[c][_K15])}for c in sorted(a)]
_r=lambda:_c5(lambda p:_req(p.scheme=='https'and p.hostname in _i7 and(p.port in(None,443))and(not(p.username or p.password or p.fragment or p.query)),'SEC_URL_REFUSED'),b='SEC_REDIRECT_REFUSED',d='SEC_PAYLOAD_TOO_LARGE',c=_e8)
def _old_payload(root,name,now):return p if(c:=load_fresh_cache(root,name,now,ignore_age=True))and isinstance((p:=c.get(_K20)),dict)else{}
_j7=lambda root,b,max_rps,cache_dir:(lambda c,a:(_req(c.max_rps<=_f4,'SEC_RATE_LIMIT_EXCEEDED'),(a,_n5(a,cache_dir),c))[1])(b or SecRateLimiter(max_rps=max_rps),Path(root).resolve());_r1=lambda a,now:a.is_file()and 0<=(now-datetime.fromtimestamp(a.stat().st_mtime,_eg)).total_seconds()<24*3600
def _Q(c,e,b,d,*,a=False):
 if _r1(c,d):return True
 try:atomic_write_bytes(c,b(e));return True
 except _ac:return False
 except(OSError,ValueError):
  if a and c.is_file():return True
  raise
def _fetch_retry(fn,url,sleep_fn=time.sleep):return _ss(lambda:fn(url),lambda:(sleep_fn(1.0),fn(url))[-1],(http.client.IncompleteRead,http.client.RemoteDisconnected))
def _j(j,l,e,k,*,f=None,n='',d=None,c=None,g=False,a=None,h=time.sleep):
 def b(m):
  for i in(0,1):
   if f is not None and(a[_K5]if a is not None else l.requests)>=f or(d is not None and c is not None and(c()>=d)):_vm(TimeoutError(n))
   if a is not None:a[_K5]=a[_K5]+1
   l.acquire()
   try:
    if g and(not(urlparse(m).hostname or '').endswith('sec.gov')):return e(m)
    with sec_lock.sec_fair_access(j,wait_seconds=k):return e(m)
   except(http.client.IncompleteRead,http.client.RemoteDisconnected):
    if i or(h(1.0),False)[-1]:raise
 return b
def collect_sec_companyfacts(root,now,*,fetch=None,limiter=None,batch_size=_s,max_rps=DEFAULT_SEC_RPS,item_ttl_hours=168.0,cache_dir=None,cache_max_bytes=_a4,cache_max_age_days=_L,lock_wait_seconds=SEC_LOCK_WAIT_SECONDS,deadline=None,clock_fn=time.monotonic,force=None):
 if(_req(0<batch_size<=2000,'SEC_BATCH_SIZE_INVALID'),[((D:=b6),(g:=b7),(J:=b8))for b6,b7,b8 in[_j7(root,limiter,max_rps,cache_dir)]],((w:=_b(g,g/_U1)),(z:=_b(g,g/_K117))),w.mkdir(parents=True,exist_ok=True),(y:=_j(D,J,fetch or _r(),lock_wait_seconds)),not _Q(z,SEC_TICKERS_URL,y,now))[-1]or(_req((a:=parse_sec_universe(z.read_bytes())),'SEC_UNIVERSE_EMPTY'),False)[-1]:return{_K1:_K22,_K0:_K42}
 import core_primitives as active_pool,build_identity_shards as sec_full_index,global_universe as pit_store;H=len(a);b2={it[_K2]for it in a};a+=[{_K2:c,_K15:[],_K12:h[_K12],_U33:''}for c,h in sorted(sec_full_index.load_cached(cache_path(D,_K13).parent/_U34,now.date()).items(),key=lambda kv:kv[1]['lf'],reverse=True)if c not in b2];C=_old_payload(root,_K22,now);d=dict(C[_U1])if isinstance(C.get('ciks'),dict)else{};G=C[_K68]%len(a)if isinstance(C.get(_K68),int)and C[_K68]>=0 else 0;R=C.get('stall');F=len(a);s=0;a2=_try(lambda:set(active_pool.symbols(D)),set);l=[n for n,e in enumerate(a)if a2.intersection(e[_K15])];a7=frozenset((f"{a[n]['cik']:010d}" for n in l));t=g.parent/_K79;o={};pit_written=0;pit_failed=0;E=now.timestamp()-pit_store.REFRESH_DAYS*86400.0;m=set()
 try:o=pit_store.listing(t);T=_try(lambda:{x[_K2]for x in pit_store.parse_exchange_lines((g/_K98).read_bytes())if x[_U33].lower()in pit_store.US_EXCHANGES},None,(OSError,ValueError));m={c for n in l if(c:=a[n][_K2])in o and(not(w/f'CIK{c:010d}.json').is_file())and(pit_store.read(t,c,min_version=pit_store.VERSION)is None)};l=sorted(l,key=lambda n:a[n][_K2]not in m)if m else l;V=set(l);l+=sorted((n for n in range(F)if a[n][_K2]not in o and n not in V),key=lambda n:(n>=H,T is not None and a[n][_K2]not in T,n if n>=H else a[n][_K2]));l+=sorted((n for n in range(F)if o.get(a[n][_K2],E)<E and n not in V),key=lambda n:o[a[n][_K2]]);q=None
 except Exception as W:q=type(W).__name__
 if force is False and q is None and(not m)and all((o.get(int(k),0.0)>0.0 for k in a7))and _e(D,_K22,now,_a[_K22][_K7]):return{_K1:_K22,_K0:_K25}
 L={k:v for k,v in(C.get('empty')or{}).items()if v>=(now-timedelta(days=pit_store.REFRESH_DAYS)).date().isoformat()};r={k:v for k,v in(C.get('fails')or{}).items()if isinstance(v,dict)};p=(now-timedelta(days=_g9)).date().isoformat();O={k for k,v in r.items()if _T(v)and str(v.get('last'))>p};i=[0,0,0,False,0];f={};P=item_ttl_hours*3600.0;a0=[None]
 def I(b9,cik,b5):
  nonlocal pit_written,pit_failed
  try:pit_store.write(t,pit_store.record(b9,cik,now.date(),b5.stat().st_mtime_ns));o[cik]=now.timestamp();pit_written+=1;return True
  except Exception:pit_failed+=1;return False
 while(l or i[2]<F)and s+i[4]<batch_size and(not _w(a0,now,clock_fn,deadline)):
  b0,Y=(l.pop(0),False)if l else(G,True);Q=a[b0];aa=Q[_K2];b=f"{Q['cik']:010d}";j=_b(g,w/f'CIK{b}.json');a8=d.get(b);a9=aa not in m and(isinstance(a8,dict)and j.is_file()and((b4:=_n(a8.get(_K96)))is not None)and(0<=(now-b4).total_seconds()<P)or(b in L or(not Q[_K15]and o.get(aa,0.0)>=E)))or b in O or b in f
  if a9:
   i[0]+=1
   if j.is_file()and(o.get(aa,0.0)<=0.0 or pit_store.read(t,aa,min_version=pit_store.VERSION)is None)and(not _try(lambda cf=j,c=aa:I(_rj(cf),c,cf),False,(OSError,ValueError,UnicodeError))):pit_failed+=1
  else:
   try:
    a4=y(_f6.format(cik=aa));N=json.loads(a4.decode());_req(isinstance(N,dict)and int(N.get(_K2,-1))==aa,'SEC_COMPANYFACTS_CIK_MISMATCH');atomic_write_bytes(j,a4);X=I(N,aa,j)
    if Q[_K15]:d[b]={_K2:aa,_K15:Q[_K15],_K96:_iso(now),'sha256':_F(a4),'bytes':len(a4)}
    elif X:j.unlink(missing_ok=True)
    else:L[b]=now.date().isoformat()
    s+=1;r.pop(b,None);f.pop(b,None)
   except _ac:i[3]=True;break
   except urllib.error.HTTPError as W:
    if W.code!=404:f[b]=fail_reason(W)
    else:r.pop(b,None);f.pop(b,None);i[4]=i[4]+1;L[b]=now.date().isoformat();pit_failed+=int(_try(lambda:(pit_store.write(t,{'v':pit_store.VERSION,_K2:aa,'at':now.date().isoformat(),'m':None,'i':[],'r':{},'c':None,_K27:{}}),o.__setitem__(aa,now.timestamp()),False)[2],True,OSError))
   except(http.client.HTTPException,OSError,ValueError,TypeError,KeyError,UnicodeError)as W:f[b]=fail_reason(W)
  if Y:G=(G+1)%F;i[2]=i[2]+1
 u,B,_,a6,S=i;a1=now.date().isoformat();M=len(f);U=a1 if s+S>0 else str(C.get('ok_day')or '');K=M>=20 or(M>=3 and M*10>=J.requests)
 for b1,(a5,b3)in()if K else f.items():fail_record(r,b1,a5,b3 or U<(r.get(b1)or{}).get('first',a1),now);i[1]=i[1]+int(not _T(r.get(b1)))
 B=i[1]+(M if K else 0);A=[k for k,v in r.items()if _T(v)and str(v.get('last'))>p];a3=_c8(w,d,now,g=cache_max_bytes,b=cache_max_age_days,l=a7);Z={_K116:F,_U63:len(d),'cache_pruned':a3,'pit':{'written':pit_written,_K11:pit_failed,_K19:len(o)},'stall':stall_next(R,now,B,len(o),a6),'empty':L,'fails':r,'ok_day':U,'quarantined_uncovered':sum((1 for k in A if int(k)not in o)),'quarantined':len(A),_K68:G,_K53:J.max_rps,'batch_size':batch_size,'last_run':{_U35:s,_U64:u,_K11:B,_K5:J.requests},_U1:d};write_stamped_cache(root,_K22,Z,now=now,max_age_hours=_a[_K22][_K4],source_meta={_U65:SEC_TICKERS_URL,_K53:J.max_rps});return{_K1:_K22,_K0:_K42 if a6 else 'OK'if B==0 else _K43,_K116:F,_U63:len(d),_U35:s,_U64:u,_K11:B,'quarantined':len(A),'pit_written':pit_written,'pit_failed':pit_failed,**({'pit_error':q}if q else{}),_K53:J.max_rps}
_g1=lambda g,h,c,f,a,d:(lambda e:((b:=e.summary(c[_K19],a)),write_stamped_cache(g,_K30,{**c,_U36:b,_K69:d,_U66:e.mapping_sha256(),'gate':e.gate(b,(c.get(_K80)or{}).get('anchor_audit')or{})},now=h,max_age_hours=_a[_K30][_K4],source_meta={_U65:SEC_TICKERS_URL,_K53:DEFAULT_SEC_RPS}))[1])(__import__('global_universe'))
def _g2(p,l,*,V=None,L=None,N=DEFAULT_SEC_RPS,B=None,h=SEC_LOCK_WAIT_SECONDS,H=None,G=time.monotonic,W=False,o=None,M=None):
 import global_universe as t11;P,d,O=_j7(p,L,N,B);g=d/_K117;c=_j(P,O,V or _r(),h)
 if not _Q(g,SEC_TICKERS_URL,c,l,a=True):return{_K1:_K30,_K0:_K42}
 b=parse_sec_universe(g.read_bytes());C=_old_payload(p,_K30,l);f={_K19:dict(C.get(_K19,{})),**({_K63:C[_K63]}if C.get(_K63)else{})};a=f[_K19];Z=l.date().isoformat();J=(l-timedelta(days=_a1)).date().isoformat()
 if not(U:=sorted((Y for Y in b if W or not a.get(f"{Y['cik']:010d}")or(a[f"{Y['cik']:010d}"].get('u')or '')<J),key=lambda Y:((a.get(f"{Y['cik']:010d}")or{}).get('u')or '',Y[_K2]))):return{_K1:_K30,_K0:_K25,_K93:len(b),_K19:len(a)}
 x=t11.load_mapping();F=d/_U1;w=0;m=0;R=0;q=False;Q=[None]
 for j in U:
  if(_w(Q,l,G,H)or(o is not None and w>=o))or(((s:=j[_K2]),(K:=f"{j['cik']:010d}")),False)[-1]:break
  try:D=json.loads(c(_q.format(cik=s)).decode());_req(int(D.get(_K2,-1))==s,_K130)
  except _ac:q=True;break
  except(http.client.HTTPException,OSError,ValueError,TypeError,KeyError,UnicodeError):X=a.get(K)or{};n=int(X.get('f',0))+1;a[K]={**X,'f':n}if X.get('st')not in(None,_K85,'NO_SUBMISSIONS')and n<_z else{'c':s,'t':j[_K15][0]if j[_K15]else None,'n':j[_K12][:40],'s':None,'l':None,'b':None,'h':0,'sc':0.0,'sb':'NO_REVENUE_BASIS','q':None,'y':None,_U17:False,'st':'NO_SUBMISSIONS'if n>=_z else _K85,'f':n,'u':Z if n>=_z else None};m+=1;continue
  a2=str(D.get('sic')or '')or None;I=_cg(F/f'CIK{K}.json')or({_K2:s,_K27:z[_K27]}if(z:=t11.read(d.parent/_K79,s))and isinstance(z.get(_K27),dict)else None);y=t11.facts_metrics(I if isinstance(I,dict)else None,s,l.date());E=None
  if t11.needs_text(a2,y,x)and(a1:=next(((T,a3,a0)for T,a3,a0 in zip(*((D.get(_K57)or{}).get(_K75,{}).get(k,[])for k in(_K6,_K35,_K61)))if T in _i0 and a0),None)):
   try:E=t11.item1_text(c(f"https://www.sec.gov/Archives/edgar/data/{s}/{a1[1].replace('-','')}/{a1[2].rsplit('/',1)[-1]}"));R+=1
   except _ac:q=True;break
   except(http.client.HTTPException,OSError,ValueError,UnicodeError):E=None
  a[K]={**t11.build_record(s,j[_K15][0]if j[_K15]else None,str(D.get(_K12)or j[_K12]),a2,y,E,x,Z),**({'fk':S}if E is None and(S:=(a.get(K)or{}).get('fk'))else{})};w+=1
  if w%_h1==0:_g1(p,l,f,d,len(b),False)
 u=sum((1 for i in b if(r:=a.get(f"{i['cik']:010d}"))and(r.get('u')or '')>=J and(r.get('st')!=_K85)));e=not q and u==len(b);A=e or(not q and u>=0.985*len(b)and(load_fresh_cache(p,_U67,l,max_age_hours=24.0)is None));f[_K80]={_U66:t11.mapping_sha256(),_U68:t11.anchor_audit(a,{t:i[_K2]for i in b for t in i[_K15]})}
 if e:f[_K63]=t11.advance_from_records(a,C.get(_K63),M if M is not None else _l9(p,l),l)
 if f.get(_K63):f[_K63]={k:{**v,'label':t11.gate(t11.summary(a,[i[_K2]for i in b]),f[_K80][_U68])['label']}if isinstance(v,dict)else v for k,v in f[_K63].items()}
 _g1(p,l,f,d,[i[_K2]for i in b],e)
 if A:write_stamped_cache(p,_U67,t11.lookup_shards(a),now=l,max_age_hours=_a[_K30][_K4])
 return{_K1:_K30,_K0:_K42 if q else 'OK'if e and m==0 else _K43,_K93:len(b),_U37:w,_K11:m,'texts':R,_K81:len(U)-w-m,_K5:O.requests,_K69:e,_K53:O.max_rps}
def _d6(a,c,b,d):
 if a is None:return
 try:
  if c:b(a,c)
 finally:d.close_safely(a)
def _c3(root,now,*,fetch=None,sec_fetch=None,limiter=None,max_rps=DEFAULT_SEC_RPS,max_names=_b5,min_interval=_a0,max_seconds=_a7,rebuild_seconds=None,candidate_cap=_U,universe_only=False,cache_dir=None,lines_dir=None,pit_dir=None,lock_wait_seconds=SEC_LOCK_WAIT_SECONDS,deadline=None,clock_fn=time.monotonic,sleep_fn=time.sleep):
 import build_price_shards as t05;U=t05;a=Path(root).resolve()
 if not universe_only and(not t05.price_gate.price_provider_admitted(t05.PROVIDER_ID,a,today=now.date())):return{_K1:_K13,_K0:_K104,_U23:[t05.PROVIDER_ID]}
 a,D,b5=_j7(root,limiter,max_rps,cache_dir);K=[sec_fetch];g=now.date();b1=now.date().isoformat();i=_j(a,b5,lambda u:(K[0]or K.__setitem__(0,_r())or K[0])(u),lock_wait_seconds);F=(Path(lines_dir).resolve()if lines_dir is not None else D)/_K98
 if not _Q(F,SEC_TICKERS_EXCHANGE_URL,i,now,a=True):return{_K1:_K13,_K0:_K42}
 q=dict(_old_payload(a,_K13,now));c=q.setdefault('names',{});Q=q.setdefault('terms',{});T=q.get(_K93);L=clock_fn();p=universe_only or not T or(g-date.fromisoformat(T['asof'])).days>=_V
 def B():return _w(L,now,clock_fn,deadline,g=(b8:=clock_fn()))or(max_seconds is not None and b8-L>=max_seconds)
 def a5():q['settle']={k:v for k,v in U.settle(q[_K93][_K70],c,g,Q).items()if k!='eligible_rows'};return write_stamped_cache(a,_K13,q,now=now,max_age_hours=_a[_K13][_K4],source_meta={'provider':t05.PROVIDER_ID,'min_interval':min_interval,'kv':False})
 if p:
  import core_primitives as active_pool,build_identity_shards as sec_full_index,global_universe as t11;C=_old_payload(a,_K30,now).get(_K19)or{};h={int(k):v[_K15][0]for k,v in(_old_payload(a,_K22,now).get('ciks')or{}).items()if v.get(_K15)};h.update({int(k):r['t']for k,r in C.items()if r.get('t')and int(k)not in h});a6=_try(lambda:active_pool.symbols(a),[]);a0=cache_path(a,_K13).parent/_U34;V=_try(lambda:sec_full_index.refresh(a0,g,now,i),{_U35:0,_K11:0,'busy':True},_ac);b0=min((x for x in(rebuild_seconds if rebuild_seconds is not None else U.REBUILD_MAX_SECONDS,None if deadline is None else max(0.0,deadline-clock_fn()),None if max_seconds is None else max(0.0,max_seconds-(clock_fn()-L)))if x is not None));f=U.rebuild(F.read_bytes(),D/_U1,Path(pit_dir).resolve()if pit_dir is not None else D.parent/_K79,g,historical=sec_full_index.load_cached(a0,g),sic={int(k):r.get('s')for k,r in C.items()},last_tickers=h,names={int(k):r.get('n','')for k,r in C.items()},cohort_tickers=a6,top_ciks=[r['c']for r in t11.ranked(C)[:U.TOP_N]],cap=candidate_cap,max_seconds=b0,clock_fn=clock_fn,listing={int(k):v.get('xd')or v.get('x301d')for k,v in Q.items()if 'xd'in v})
  if f[_K69]:
   T=q[_K93]={k:f[k]for k in('asof',_K80,_K70)}|{'rebuild_seconds':f[_K74],'full_index':V};a8=U.prune_bars(cache_path(a,_K13).parent/'bars',{t for m in T[_K70]for t in m[_U9]}|set(_global_price_targets(a,now,c)),now.timestamp())
   for t in a8:c.pop(t,None)
   T['bars_pruned']=len(a8)
  else:
   if not T:return{_K1:_K13,_K0:'PARTIAL_UNIVERSE_SCAN',_K84:f[_K84],_K81:f[_K81],_K74:f[_K74]}
   p=False
 if universe_only or((H:=T[_K70]),((S:=sorted((t for m in H for t in m[_U9]))),(I:=U.plan(H,c,g,now_ts=int(now.timestamp())))),False)[-1]:
  if not p:return{_K1:_K13,_K0:'PARTIAL_UNIVERSE_SCAN',_K84:f[_K84],_K81:f[_K81],_K74:f[_K74]}
  a5();return{_K1:_K13,_K0:'UNIVERSE_OK',_K74:f[_K74],_K84:f[_K84],_K80:T[_K80]}
 import core_primitives as ap_mod
 if((c0:=_try(lambda:['NVDA','MSFT','AAPL',*(s for s in ap_mod.symbols(a)if '.'not in s),*(s for s in ap_mod.evicted(a,g)if '.'not in s)],['NVDA','MSFT','AAPL'])),(O:=[t for t in dict.fromkeys(c0)if t in set(I)]),((a2:=[*O,*(t for t in I if t not in set(O))]),(l:=[s for s in _global_price_targets(a,now,c)if(c.get(s)or{}).get('u')!=b1 and(not _price_backoff(c.get(s),g))]),(M:=(cache_path(a,_K13).parent/'bars'))),(o:=(lambda:[m for m in H if U.needs_terminal(m,c,g,Q)])),not a2 and(not l)and(not o())and(not p))[-1]or(((b3:=t05.RateLimiter(min_interval,sleep_fn=sleep_fn)),(W:=(fetch or t05.default_http_fetch)),(Z:=0),(w:=0),(z:=0),(A:=0),(j:=0),(a3:=False),(R:=0)),(cd0:=fetch is None and _yc(a)),(P:=[3 if cd0 else R]),False)[-1]:return{_K1:_K13,_K0:_K25,_U9:len(S)}
 def G(c3):
  try:c1=W(c3);P[0]=0;return c1
  except Exception as b9:P[0]=P[0]+1 if _O(b9)else 0;raise
 a7=_old_payload(a,'prices',now);d=[];e=0;X=[50];a4={str(k).upper():t05.normalize_quote_currency(v.get(_K64),'')for k,v in(a7.get(_K37)or{}).items()if isinstance(v,dict)and isinstance(v.get(_K64),str)and v.get(_K64).strip()};import global_universe as gps;E=_try(lambda:gps.connect(a/gps.DEFAULT_REL),None,(ValueError,OSError,gps.sqlite3.Error))if l else None;b2=int((_try(lambda:_rj(a/_K126),{}).get('candidates')or{}).get('global_price_batch_per_run',_a6))
 try:
  for n,c2 in((False,a2),(True,l)):
   for t in c2:
    if(P[0]>=3 or(j>=b2 if n else w>=max_names)or B())or([c.__setitem__(t,b6)for b6 in[U.refresh(t,c.get(t),M,G,b3,g,sleep_fn,X,now_ts=int(now.timestamp()))]],(z:=_op.iadd(z,c[t]['s']==_K85)),(Z:=(Z+1)),(w:=_op.iadd(w,int(not n))),(j:=_op.iadd(j,int(n))),((b7:=(c[t].get('c')or a4.get(t.upper())or('GBX'if t.endswith('.L')else t05.symbol_market_currency(t)[1]))),d.extend(({_K18:t,'trade_date':f'{(ds:=str(b[0]))[:4]}-{ds[4:6]}-{ds[6:8]}','close':b[1],'adj_close':b[2],'volume':b[3],**({'open':b[4],'high':b[5],'low':b[6]}if len(b)>=7 else{}),'ccy':b7}for b in U.load_bars(M,t)[-260:]if isinstance(b,list)and len(b)>=4)),(e:=(e+1)),(gps.upsert_prices(E,d),d.clear(),(e:=0))if e>=_I else None)if n and E is not None and(c[t].get('s')=='OK')else None,a5()if Z%_b2==0 else None,False)[-1]:break
 finally:_d6(E,d,gps.upsert_prices,gps)
 fetch is None and not cd0 and(P[0]>=3 or(Z and P[0]==0))and U.yahoo_mark(P[0]>=3,path=a/_U38)
 for m in o():
  if(A>=_M or B())or((a9:=next((t for t in m[_U9]if t in c),None)),False)[-1]:break
  try:
   b4=json.loads(i(_q.format(cik=m[_K2])).decode());Y=(c.get(a9)or{}).get('last')or m.get('lf');y=(b4.get(_K57)or{}).get(_K75)or{};a1=U.terminal_reason(y,date.fromisoformat(Y)if Y else None,g,str(b4.get('sic')or '')or None)
   if m.get('bt'):Q[f"{m['cik']:010d}"]={'term':U.LIVE_OTC if m.get('own')and any((U.is_live(c[t])for t in m[_U9]if t in c))else a1,'xd':U.delisting_day(y),'x301d':U.item_day(y,'3.01'),'x103d':U.item_day(y,'1.03'),'tu':b1}
   else:c[a9].update(term=a1,x301d=U.item_day(y,'3.01'),x103d=U.item_day(y,'1.03'),tu=b1)
   A+=1
  except _ac:a3=True;break
  except(http.client.HTTPException,OSError,ValueError,TypeError,KeyError,UnicodeError):z+=1;A+=1
 a5();J=q['settle'];N=not a3 and J[_K69]and(w>=len(a2))and(z==0);return{_K1:_K13,_K0:_K42 if a3 else 'OK'if N else _K43,_U9:len(S),_U37:Z,_K11:z,_K81:len(a2)-w,'terminal_lookups':A,_K70:J[_K70],'eligible':J['eligible'],_K69:N,'universe_rebuilt':p}
def _h8(name,fn,*args,catch_busy=False,**kwargs):
 try:return fn(*args,**kwargs)
 except _ac if catch_busy else():return{_K1:name,_K0:_K42}
 except Exception as a:return{_K1:name,_K0:'FAILED_SOURCE',_U18:type(a).__name__}
collect_universe_prices=lambda*a,**kw:_h8(_K13,_c3,*a,catch_busy=True,**kw);_i5=lambda*a,**b:_h8(_K47,collect,*a,**b);_l9=lambda a,b:c[_K20]if(c:=load_fresh_cache(a,_K58,b,ignore_age=True))and isinstance(c.get(_K20),dict)else None
def rights_gate(root,name,now):
 if not(a:=_p2.get(name)):return[]
 import public_options_provider_gate as gate;b=gate.load_public_data_policy(Path(root),today=now.date());return sorted({c[0]for c in a if gate.public_data_source_admission({'provider_id':c[0],'jurisdiction':c[1],'venue':c[2],'data_kind':c[3],'publication_scope':'public_line_display'},b)is not None})
def _g0(f,g,j,a,e,h=None):
 d=f"https://www.sec.gov/Archives/edgar/data/{j}/{a['acc'].replace('-','')}/";c=[a[_U39]];b=False
 while c:
  if(k:=f.parse_sec_6k_exhibit((l:=e((m:=(d+c.pop(0))))),filed=a[_K3],source_url=m,accession=a['acc'],default_currency=h)):return k
  if(b or len(l)>_e4)or(((b:=True),(c:=[i[_K12]for i in json.loads(e(d+'index.json').decode()).get('directory',{}).get('item',[])if str(i.get(_K12,'')).lower().endswith(('.htm','.html'))and '-index'not in i[_K12]and(i[_K12]!=a[_U39])][:_Y])),False)[-1]:return[]
 return[]
def _f0(q,E,*,R=None,T=False,D=None,C=time.monotonic,F=time.sleep,I=_n3):
 Q=_a[_K31]
 if not T and _e(q,_K31,E,Q[_K7]):return{_K1:_K31,_K0:_K25}
 import global_universe as pit_store;X=_try(lambda:_rj(cache_path(q,_K21).parent/'shards'/'US.json')[_K37],{});A=Path(q).resolve().parent/'Cache'
 def G(t,c):return _observed_ccy(X.get(t))or((Y:=(_cg(A/_K22/_U1/f'CIK{c:010d}.json')or({_K2:c,_K27:M[_K27]}if(A/_K79).is_dir()and(M:=pit_store.read(A/_K79,c))and isinstance(M.get(_K27),dict)else None)))and canonical_fpi_currency(Y,t,default=None)[0])
 e=sys.modules[__name__];w=SecRateLimiter(max_rps=I,sleep_fn=F);a2=R or(lambda u:e.fetch_public_bytes(u)[0]);b={_K5:0,_K11:0};k=Path(q).resolve();U=_j(k,w,a2,SEC_LOCK_WAIT_SECONDS,f=_h9,n='NONUS_BUDGET_EXHAUSTED',d=D,c=C,g=True,a=b);B=_old_payload(q,_K31,E);J={t:dict(v)for t,v in(B.get('sec6k')or{}).items()};g={s:dict(v)for s,v in(B.get('tw_months')or{}).items()};z={};x={};d={};K=(E.date()-timedelta(days=_d9)).isoformat();P=False
 for m,L in e.fpi_issuers(k).items():
  j=J.setdefault(m,{});V=G(m,L)
  try:
   l=json.loads(U(_q.format(cik=L)).decode())[_K57][_K75];S=b[_K5]
   for h in[{'acc':a,_K3:f,_U39:p}for a,Z,f,p in zip(l[_K35],l[_K6],l[_K36],l[_K61])if Z in('6-K','6-K/A')and f>=K and p and(a not in j or 0<j[a].get(_K11,0)<3)]:
    if len({o[_K8]for v in j.values()for o in v.get('obs',[])})>=_e6 or b[_K5]-S>=_e5:break
    try:j[h['acc']]={_K3:h[_K3],'obs':_g0(e,m,L,h,U,V)}
    except(_ac,TimeoutError):raise
    except(http.client.HTTPException,OSError,ValueError,KeyError,TypeError,e.NonUsSourceError):b[_K11]+=1;j[h['acc']]={_K3:h[_K3],'obs':[],_K11:j.get(h['acc'],{}).get(_K11,0)+1}
  except _ac:P=True
  except(http.client.HTTPException,TimeoutError,OSError,ValueError,KeyError,TypeError)as a1:b[_K11]+=0 if isinstance(a1,TimeoutError)else 1
  for a0 in[a for a,v in j.items()if v.get(_K3,'')<K]:j.pop(a0,None)
  d[m]=e.build_basis_from_quarters([o for v in j.values()for o in v.get('obs',[])],report_day=E.date(),source_label='SEC 6-K exhibits',source_url=f'https://www.sec.gov/cgi-bin/browse-edgar?action=getcompany&CIK={L}&type=6-K')
 for i,W,O in(('TWSE',e.TWSE_MONTHLY_URL,_U5),('TPEX',e.TPEX_MONTHLY_URL,_U10)):
  y=[s for s in e.tw_issuers(k)if s.endswith(O)]
  try:n=U(W);_b3(k,i,n);H=e.parse_tw_monthly_feed(n,source_id=i,source_url=W,symbols=y)
  except(http.client.HTTPException,TimeoutError,OSError,ValueError,e.NonUsSourceError):b[_K11]+=1;H={}
  for r,M in H.items():g[r]=e.merge_monthly_history(g.get(r),M['months'])
  for r in y:d[r]=e.aggregate_tw_monthly_to_trend_basis(r,g.get(r,{}),report_day=E.date(),source_id=i,source_url=W)
 for r,N in d.items():
  if N.get(_K0)=='OK'and N.get(_K83)is not None:z[r]=N[_K83]
  else:x[r]=str(N.get(_K14)or 'NO_DATA')
 write_stamped_cache(q,_K31,{'bases':z,'reasons':x,'sec6k':J,'tw_months':g,_K5:b[_K5],'coverage':e.summarize_t04a_coverage(d,d.keys())},now=E,max_age_hours=Q[_K4],source_meta={_K53:w.max_rps});return{_K1:_K31,_K0:_K42 if P else 'OK'if b[_K11]==0 else _K43,'bases':len(z),'targets':len(d),_K5:b[_K5],_K11:b[_K11]}
_b3=lambda d,b,a:_try(lambda:isinstance((c:=json.loads(a.decode(_U24))),list)and c and atomic_write_bytes(_b(d,Path(d)/'data/cache/tw_monthly_feeds'/('twse.json'if b=='TWSE'else 'tpex.json')),a),exc=(OSError,ValueError,UnicodeError))
def _price_backoff(st,today):a=_ji(max(str((st or{}).get('a')or ''),str((st or{}).get('u')or '')));return bool(st)and st.get('s')in(_K85,'NO_YAHOO_DATA')and(a is not None)and((today-a).days<(1,3,7,14)[min(max(int(st.get('f')or 1),1),4)-1])
def _global_price_targets(root,now,names=None):
 import build_price_shards as yts,global_universe as gu,core_primitives as active_pool;a=cache_path(root,_K13).parent/'bars';c=gu.nonsec_priority_anchors(Path(root));h=gu.interleave_nonsec_markets(_old_payload(root,_K21,now).get(_K37)or());n=lambda s:0<len(s)<=15 and set(s)<=yts._TICKER_OK and(not s.startswith('.'));e=_try(lambda:[str(s).upper()for s in active_pool.global_symbols(Path(root))],[],Exception);f=[s for s in dict.fromkeys([*c,*h,*e])if n(s)];d=[s for s in f if not(a/cp.bar_cache_name(s)).is_file()];j=sorted((s for s in f if(a/cp.bar_cache_name(s)).is_file()),key=lambda s:str(((names or{}).get(s)or{}).get('u')or ''));i=gu.load_global_identity_roster_file(Path(root)/_K123)[0];l=set(f);m=(now.date()-timedelta(days=7)).isoformat();g={};names=names or{}
 for s in gu.interleave_nonsec_markets(i):
  o=names.get(s)or{}
  if s not in l and n(s)and(max(str(o.get('a')or ''),str(o.get('u')or ''))<m)and(not(a/cp.bar_cache_name(s)).is_file()):g.setdefault(s.rpartition('.')[2],[]).append(s)
 k=gu.fair_nonsec_schedule(g,GLOBAL_PRICES_ROSTER_SEED);b=set(c);return[*(s for s in d if s in b),*k,*(s for s in d if s not in b),*j]
def _append_pit_obs(pit_rows,sym,old_sym,parsed,now_stamp,known=None):
 import global_universe as gps
 for c,e in parsed.items():
  for a,g in(({str(r.get(_K50)):float(r[_K113]['raw'])for r in old_sym.get(c)or()if isinstance(r,dict)and r.get(_K50)and isinstance((r.get(_K113)or{}).get('raw'),(int,float))},gps.NONSEC_LAG_DAYS[_U40 if c.startswith(_U40)else 'annual']),):pit_rows.extend(({_K18:sym,'metric':c,_U41:b,_U42:d,_U69:now_stamp,_K33:f,'ccy':r.get(_K106),'tier':2,_U25:'nonsec-timeseries-lag'}for r in e for b,f in((r[_K50],float(r[_K113]['raw'])),)if(not(b in a and abs(a[b]-f)<=1e-12)or(known is not None and(c,b)not in known))and(d:=min((date.fromisoformat(b)+timedelta(days=g)).isoformat(),now_stamp[:10]))>=b))
_MS={}
def _j5(d,c,b,a):
 if b is None or c!=_K21 or(not a)or(b[_K20].get('sharded')is not True):return b
 import global_universe as gu;k=(str(cache_path(d,c)),b[_K122])
 if(m:=_MS.get(k))is None:
  _MS.clear();m=_MS[k]=gu.merge_nonsec_shards(cache_path(d,c),b[_K20])
 return{**b,_K20:m}
def _evict_nonsec(symbols,fetched_at,keep,cap):
 b=len(symbols)-cap
 if b<=0:return[]
 a=sorted((k for k in symbols if k not in keep),key=lambda k:(fetched_at.get(k,''),k))[:b]
 for k in a:symbols.pop(k,None);fetched_at.pop(k,None)
 return a
def _write_nonsec_store(root,payload,old,*,now,max_age_hours,source_meta):
 import global_universe as gu;b=payload.pop(_K37);a=old.get(_K37)or{};e=old.get('shards')if old.get('sharded')is True and isinstance(old.get('shards'),dict)else{};f={}
 for r,s in b.items():f.setdefault(gu.market_code_of(r),{})[r]=s
 j={gu.market_code_of(k)for k in b.keys()|a.keys()if b.get(k)is not a.get(k)};c=cache_path(root,_K21).parent/'shards';d={}
 for i,n in sorted(f.items()):
  g=_b(root,c/f'{i}.json');h=e.get(i)
  if i in j or not isinstance(h,dict)or(not g.is_file()):m=_canon_bytes({'market':i,_K37:n});atomic_write_bytes(g,m);h={_U16:len(n),'sha256':_F(m)}
  d[i]=h
 o={**payload,'sharded':True,'shards':d,'symbol_count':len(b)};q=write_stamped_cache(root,_K21,o,now=now,max_age_hours=max_age_hours,source_meta=source_meta)
 for l in(p for p in c.glob('*.json')if p.stem not in d):_try(lambda p=l:p.unlink(missing_ok=True),None,(OSError,))
 return q
def _o5(a,c):import build_identity_shards as fi;b=_try(lambda:fi.load_cached(cache_path(a,_K13).parent/_U34,c.date()),{});d=_old_payload(a,_K30,c).get(_K19)or{};return{str(r['t']).upper()for k,r in d.items()if str(k).isdigit()and isinstance(r,dict)and r.get('t')and((b.get(int(k))or{}).get(_K6)in('20-F','40-F'))}
def _new_pit_rows(conn,rows):
 b=[];g={};u={(r[_K18],r['metric'],r[_U41],r[_U42]):r for r in rows}
 for y in{k[0]for k in u}:
  for s_,m,p,f,i,v in _try(lambda:conn.execute('SELECT symbol,metric,period_end,filed_date,source_id,value FROM fundamentals_pit WHERE symbol=? ORDER BY observed_at_utc',(y,)).fetchall(),[],(sqlite3.Error,)):g[(s_,m,p,f,i)]=(v,)
 for k,r in u.items():
  a=g.get((*k,r[_U25]))
  if not a or abs(a[0]-r[_K33])>1e-09*max(1.0,abs(r[_K33])):b.append(r)
 return b
def _observed_ccy(series):
 for a in(_K82,_K118):
  for r in reversed((series or{}).get(a)or[]):
   if isinstance(r,dict)and CCY_RE.fullmatch(str(r.get(_K106))):return r[_K106]
 return
_yc=lambda root:__import__('build_price_shards').yahoo_cooldown(path=Path(root)/_U38)>0
def collect_nonsec_fundamentals(root,now,*,fetch=None,force=False,deadline=None,clock_fn=time.monotonic,sleep_fn=time.sleep,max_rps=_g7):
 spec=_a[_K21]
 if(denied:=rights_gate(root,_K21,now)):return{_K1:_K21,_K0:_K104,_U23:denied}
 if not force and _e(root,_K21,now,spec[_K7]):return{_K1:_K21,_K0:_K25}
 if fetch is None and _yc(root):return{_K1:_K21,_K0:'YAHOO_COOLDOWN_CARRY_FORWARD'}
 import core_primitives as active_pool,build_price_shards as t05,dynamic_pool as dp,global_universe as gps,global_universe as gu;t04a=twq=sys.modules[__name__];yts=t05;runtime=Path(root).resolve();raw=lambda u,f=fetch or(lambda u:t05.default_http_fetch(u)[0]):_fetch_retry(f,u,sleep_fn);limiter=SecRateLimiter(max_rps=max_rps,sleep_fn=sleep_fn);started=[None];old=_old_payload(root,_K21,now);symbols=dict(old.get(_K37)or{});fetched_at={str(k).upper():str(v)for k,v in(old.get('fetched_at')or{}).items()}if isinstance(old.get('fetched_at'),dict)else{};tw=dict(old.get('tw')or{});reasons={};failed=0;streak_429=0;now_stamp=now.strftime(_K119);p2=int(now.timestamp());pool_cfg=_try(lambda:dp.load_config(runtime/_K126)if(runtime/_K126).is_file()else dp.load_config(),{},(OSError,ValueError));batch_n=int((pool_cfg.get('candidates')or{}).get('global_fund_batch_per_run',NONSEC_FUND_BATCH_PER_RUN));prev_cursor=int(old.get(_K68)or 0)if isinstance(old.get(_K68),int)else 0;fpi=_o5(runtime,now);targets,next_cursor,total_global=gu.select_nonsec_batch(runtime,cursor=prev_cursor,batch_size=batch_n,cfg=pool_cfg,store=old,now=now,**{'fpi_symbols':fpi}if 'fpi_symbols'in inspect.signature(gu.select_nonsec_batch).parameters else{});pit_conn=_try(lambda:gps.connect(runtime/gps.DEFAULT_REL),None,(ValueError,OSError,gps.sqlite3.Error));pit_rows=[];pit_syms=0;tw_ytd=dict(old.get('tw_ytd_state')or{});fetch_cap=max(batch_n+80,330);fetched_now=0;stopped_early=False
 def _clean_fresh(sym):return not force and(ts:=fetched_at.get(sym))is not None and((dt:=_n(ts))is not None)and(0<=(now-dt).total_seconds()<7*86400)and('.'not in sym or not gu.nonsec_needs_repair(symbols.get(sym),fetched_at_ts=ts,now=now,market=gu.market_code_of(sym)))or(not force and(fa:=failed_at.get(sym))is not None and((fdt:=_n(fa))is not None)and(0<=(now-fdt).total_seconds()<86400))
 streak_net=0;known_by={};pit_curs=[];fail_cutoff=(now-timedelta(days=30)).strftime(_K119);b_res=int((pool_cfg.get('candidates')or{}).get('nonsec_backfill_reserve',40));main_cap=max(1,fetch_cap-b_res)if any((len((symbols.get(s)or{}).get(_K82)or())<6 for s in targets))else fetch_cap;failed_at={str(k).upper():str(v)for k,v in(old.get('failed_at')or{}).items()if str(v)>=fail_cutoff}
 try:
  for sym in(sym for _u0 in targets if((sym:=_u0),not _clean_fresh(sym))[-1]):
   if(fetched_now>=main_cap or streak_429>=3 or streak_net>=8 or _w(started,now,clock_fn,deadline))or(limiter.acquire(),(fetched_now:=(fetched_now+1)),False)[-1]:
    stopped_early=True
    if streak_429>=3 or streak_net>=8 or _w(started,now,clock_fn,deadline):reasons[sym]='HTTP_429_BREAKER'if streak_429>=3 else 'NETWORK_BREAKER'if streak_net>=8 else 'FEED_BREAKER_OR_DEADLINE';continue
    break
   try:
    parsed=yts.parse(raw(yts.url_for(sym,p2-4*365*86400,p2)));old_sym=symbols.get(sym)or{};symbols[sym],fetched_at[sym],streak_429,streak_net=(yts.merge_series(old_sym,parsed),now_stamp,0,0);failed_at.pop(sym,None)
    if pit_conn is not None:
     _append_pit_obs(pit_rows,sym,old_sym,parsed,now_stamp,known_by.setdefault(sym,_try(lambda s=sym:{(m_,e_)for m_,e_ in pit_conn.execute('SELECT DISTINCT metric, period_end FROM fundamentals_pit WHERE symbol=?',(s.upper(),))},None,(gps.sqlite3.Error,))));pit_curs.append((sym.upper(),'nonsec-timeseries-fpi'if sym in fpi or '.'not in sym else gps.JURISDICTIONS[gps.jurisdiction_of(sym)][0],max((min((date.fromisoformat(str(r[_K50])[:10])+timedelta(days=gps.NONSEC_LAG_DAYS[_U40])).isoformat(),now_stamp[:10])for r in parsed.get(_K82)or()if cp.canonical_day(str(r.get(_K50))[:10])),default=None),now_stamp,None));pit_syms=pit_syms+1
     if pit_syms>=_I:gps.upsert_fundamentals(pit_conn,pit_rows,pit_curs);pit_rows.clear();pit_curs.clear();pit_syms=0
   except(http.client.HTTPException,OSError,ValueError,KeyError,TypeError)as err:failed+=1;streak_429=streak_429+1 if _O(err)else 0;streak_net=streak_net+1 if isinstance(err,(OSError,http.client.HTTPException))and(not _O(err))else 0;reasons[sym]=fail_reason(err)[0];failed_at[sym]=now_stamp
  for sym in targets:
   if streak_429>=3 or streak_net>=8 or fetched_now>=fetch_cap or _w(started,now,clock_fn,deadline):break
   if fetched_at.get(sym)!=now_stamp or len((cur_sym:=(symbols.get(sym)or{})).get(_K82)or())>=6:continue
   limiter.acquire();fetched_now+=1
   try:
    hist=yts.parse(raw(yts.url_windows_for(sym,p2)[0]));symbols[sym]=yts.merge_series(cur_sym,hist)
    if pit_conn is not None:_append_pit_obs(pit_rows,sym,cur_sym,hist,now_stamp,known_by.get(sym))
    streak_429=streak_net=0
   except Exception as err:streak_429=streak_429+1 if _O(err)else 0;streak_net=streak_net+1 if isinstance(err,(OSError,http.client.HTTPException))and(not _O(err))else 0
  if not rights_gate(root,_U59,now)and(not _w(started,now,clock_fn,deadline)):
   tw_months_map=_try(lambda:_old_payload(root,_K31,now).get('tw_months')or{},{});twq_ser,tw_ytd,twq_pit,_=_try(lambda:twq.collect_tw_quarterly(raw,prev_ytd=tw_ytd,tw_months=tw_months_map,today=now.date()),({},tw_ytd,[],{}),Exception)
   for tsym,tser in twq_ser.items():
    if(clean_ser:={k:v for k,v in tser.items()if not k.startswith('_')}):symbols.__setitem__(tsym,yts.merge_series(symbols.get(tsym),clean_ser))or fetched_at.setdefault(tsym,now_stamp)
   if pit_conn is not None and twq_pit:pit_rows.extend(_new_pit_rows(pit_conn,twq_pit))
 finally:
  try:
   if pit_conn is not None and(pit_rows or pit_curs):gps.upsert_fundamentals(pit_conn,pit_rows,pit_curs)
  finally:_d6(pit_conn,[],gps.upsert_fundamentals,gps)
 fetch is None and(streak_429>=3 or now_stamp in fetched_at.values())and t05.yahoo_mark(streak_429>=3,path=runtime/_U38)
 if len(symbols)>NONSEC_MAX_STORED_SYMBOLS:keep_now=set(targets)|_try(lambda:{str(s).upper()for s in active_pool.global_symbols(runtime)},set());_evict_nonsec(symbols,fetched_at,keep_now,NONSEC_MAX_STORED_SYMBOLS)
 parents=_try(lambda:[str(v['listing']).upper()for v in t05.load_adr_map(runtime/'config/option-adr-map-v1.json').values()if str(v.get('listing','')).upper().endswith((_U5,_U10))],[]);issuers=list(dict.fromkeys([*t04a.tw_issuers(runtime),*parents]))
 if not rights_gate(root,_K31,now)and(not _w(started,now,clock_fn,deadline)):
  for source_id,url,suffix in(('TWSE',t04a.TWSE_MONTHLY_URL,_U5),('TPEX',t04a.TPEX_MONTHLY_URL,_U10)):
   try:
    limiter.acquire();feed_raw=raw(url);_b3(runtime,source_id,feed_raw)
    for sym,rec in t04a.parse_tw_monthly_feed(feed_raw,source_id=source_id,source_url=url,symbols=[s for s in issuers if s.endswith(suffix)]).items():tw[sym]={k:rec[k]for k in(_K110,_U70,'monthly_yoy','ytd_yoy',_K64,_K40)}
   except(http.client.HTTPException,OSError,ValueError,t04a.NonUsSourceError):failed+=1
 next_cursor=next_cursor if not stopped_early or any((now_stamp in(fetched_at.get(s),failed_at.get(s))for s in targets))else prev_cursor;_write_nonsec_store(root,{_K37:symbols,'fetched_at':fetched_at,'failed_at':failed_at,'tw':tw,'tw_ytd_state':tw_ytd,'reasons':reasons,_K68:next_cursor,_U71:total_global},old,now=now,max_age_hours=spec[_K4],source_meta={_K53:max_rps});return{_K1:_K21,_K0:'OK'if failed==0 else _K43,_K37:len(symbols),'tw':len(tw),_K11:failed,_U71:total_global}
def collect_tw_regulatory(root,now,*,force=False):
 b=_a[_K59]
 if not force and _e(Path(root),_K59,now,b[_K7]):return{_K1:_K59,_K0:_K25}
 import global_free_sources as gfs;a=gfs.fetch_tw_regulatory_notices(cache_dir=Path(root)/gfs.CFG[_U72],as_of=(now+timedelta(hours=8)).date())
 if not isinstance(a,dict):return{_K1:_K59,_K0:'FAILED_OR_EMPTY'}
 write_stamped_cache(root,_K59,{'notices':a,_U16:len(a)},now=now,max_age_hours=b[_K4]);return{_K1:_K59,_K0:'OK',_U16:len(a)}
us_close_boundary=lambda now:(lambda c:c if c<=now else c-timedelta(days=1))(now.replace(hour=21,minute=0,second=0,microsecond=0))
def collect_prices_fx_job(root,now,*,force=False,deadline=None,clock_fn=time.monotonic,collect=None):
 g=_a[_K32];import core_primitives as active_pool,build_price_shards as t05,revenue_consensus_quarterly as ladder_inputs
 rt=Path(root)
 if deadline is not None and deadline-clock_fn()<_e7:return{_K1:_K32,_K0:_K66}
 if collect is None and not force and _yc(root):return{_K1:_K32,_K0:'YAHOO_COOLDOWN_CARRY_FORWARD'}
 b=_b(root,rt/'data/cache/prices/latest.json');a=_cg(b)if not force and b.is_file()else None
 miss=_try(lambda:bool(active_pool.load(rt)is not None and isinstance(cs:=a.get(_K37),dict)and cs and(set(active_pool.price_target_symbols(rt))-set(cs))),False,Exception)if isinstance(a,dict)else False
 if isinstance(a,dict)and(f:=_n(a.get(_K67)))is not None and 0<=(now-f).total_seconds()<g[_K7]*3600.0 and f>=us_close_boundary(now)and not miss:return{_K1:_K32,_K0:_K25}
 d=_try(lambda:{j:m for o in(ladder_inputs.facts_index(rt,now),)for j in active_pool.price_target_symbols(rt)if(l:=o.get(j.upper(),(None,None))[1])and(p:=ladder_inputs._read_facts_file(l))and(m:=t05.extract_sec_dei_shares(p))},dict)
 try:fn=collect or t05.collect_prices_fx;h=inspect.signature(fn).parameters;e=any((p.kind is inspect.Parameter.VAR_KEYWORD for p in h.values()));c=fn(now=now,shares_map=d,root=rt,**{k:v for k,v in(('deadline',deadline),('monotonic_fn',clock_fn))if e or k in h})
 except t05.price_gate.PublicPricesProviderError:return{_K1:_K32,_K0:_K104,_U23:[t05.PROVIDER_ID]}
 t05.write_cache_atomic(b,c)
 import global_universe as gps;dbp=_b(rt.resolve(),rt.resolve()/gps.DEFAULT_REL)
 if isinstance(c.get('fx'),dict):_try(lambda:t05.sync_fx_to_pit_store(c,db_path=dbp),None,(ValueError,OSError,gps.sqlite3.Error))
 bd=rt/'data/cache/universe_prices/bars'
 if dbp.is_file()and bd.is_dir()and isinstance(c.get(_K37),dict):
  def _sync_px():
   conn=gps.connect(dbp);rows=[]
   try:
    for sym,sr in c[_K37].items():
     if not isinstance(sr,dict)or sr.get('price_state')!='QUOTED':continue
     ccy=str(sr.get(_K64)or t05.symbol_market_currency(sym)[1])
     for br in t05.load_bars(bd,sym)[-120:]:
      if isinstance(br,list)and len(br)>=4 and br[1]>0 and br[3]>0:
       ds=str(br[0]);rows.append({_K18:sym,'trade_date':f'{ds[:4]}-{ds[4:6]}-{ds[6:8]}','close':br[1],'adj_close':br[2],'volume':br[3],**({'open':br[4],'high':br[5],'low':br[6]}if len(br)>=7 else{}),'ccy':ccy})
    if rows:gps.upsert_prices(conn,rows)
   finally:gps.close_safely(conn)
  _try(_sync_px,None,Exception)
 return{_K1:_K32,_K0:'OK','quoted':c[_U36]['quoted'],'no_quote':c[_U36]['no_quote']}
def collect_leopold_13f(root,now,*,fetch=None,force=False,deadline=None,clock_fn=time.monotonic,sleep_fn=time.sleep,max_rps=_g6):
 m=_a[_K24];e=_e2(root,_K24);c=e.with_name('leopold_13f_t10_attempt.json')
 if deadline is not None and deadline-clock_fn()<_c9:return{_K1:_K24,_K0:_K66}
 if not force and _B(e,now,m[_K7]):return{_K1:_K24,_K0:_K25}
 if not force and _B(c,now,_d0)or(((j:=SecRateLimiter(max_rps=max_rps,sleep_fn=sleep_fn)),(g:=Path(root).resolve()),(d:={_K5:0})),(h:=(lambda p:(atomic_write_bytes(c,json.dumps({_K67:_iso(now)}).encode()),p)[1])),False)[-1]:return{_K1:_K24,_K0:'SKIPPED_BACKOFF'}
 try:k=load_panel();o=fetch or sec_fetcher(tuple((f[_K2]for f in k[_U19])),pace=0.0);l=_j(g,j,o,SEC_LOCK_WAIT_SECONDS,f=LEOPOLD_13F_MAX_REQUESTS,n='LEOPOLD_13F_BUDGET_EXHAUSTED',d=deadline,c=clock_fn,a=d);b=l(SUBMISSIONS);i=ticker_index(g/'data/cache/v21/company_tickers_exchange.json');a=build(lambda u:b if u==SUBMISSIONS else l(u),i,now);_o6(l,a,json.loads(b.decode()),i,now,i=k)
 except _ac:return{_K1:_K24,_K0:_K42,_K5:d[_K5]}
 except Exception as n:return h({_K1:_K24,_K0:'FAILED_SOURCE',_U18:type(n).__name__,_K5:d[_K5]})
 if a.get(_K100)!='COMPLETE':return h({_K1:_K24,_K0:'PARTIAL_KEPT_PREVIOUS',_K100:a.get(_K100),_K5:d[_K5]})
 c.unlink(missing_ok=True);atomic_write_bytes(e,json.dumps(a,ensure_ascii=False,allow_nan=False).encode());return{_K1:_K24,_K0:'OK',_K62:a['filing'][_K62],_K5:d[_K5],'extras':a.get('extras_status')}
_s0=lambda v:[str(r[0])for r in v.get('k8')or()if isinstance(r,(list,tuple))and r]+[str(r[1])for r in v.get('kl')or()if isinstance(r,(list,tuple))and len(r)>1]+[str(x[0])for k,x in((v.get('atm')or{}).items()if isinstance(v.get('atm'),dict)else())if k!='b5'and isinstance(x,(list,tuple))and x]+[str(d)for d in((v.get('atm')or{}).get('b5')or()if isinstance(v.get('atm'),dict)else())if isinstance(d,str)]
def collect_sec_filings(root,now,*,fetch=None,limiter=None,max_rps=DEFAULT_SEC_RPS,lock_wait_seconds=SEC_LOCK_WAIT_SECONDS,deadline=None,clock_fn=time.monotonic,force=False,cache_dir=None):
 G=_a[_K46]
 if deadline is not None and deadline-clock_fn()<_d2:return{_K1:_K46,_K0:_K66}
 u=load_fresh_cache(root,_K46,now,max_age_hours=G[_K7])if G[_K7]>0 else None;import core_primitives as active_pool,bottleneck_top20_v3 as actions,global_universe as gu;b=Path(root).resolve();A=active_pool.load(b)or{};C=_cg(b/'data/cache/active_pool_ledger.json')or{};g=(now.date()-timedelta(days=400)).isoformat();l=(now.date()-timedelta(days=365)).isoformat();N=lambda P:{s for s in(str(x or '').upper()for x in P)if '.'not in s and actions.SYMBOL.fullmatch(s)};h=sorted(N(active_pool.symbols(b))|N((r.get(_K18)for r in A.get('bottleneck_watchlist')or()if isinstance(r,dict)))|N((r.get(_K18)for r in A.get('evicted')or()if isinstance(r,dict)and str(r.get('evicted_on')or '')>=l))|N((s for d,e in((C.get('days')or{}).items()if isinstance(C,dict)and isinstance(C.get('days'),dict)else())if str(d)>=l and isinstance(e,dict)for s in e.get('exited')or{})))
 if not force and u is not None and(u.get(_K20)or{}).get(_K69)and _try(lambda:not any((s not in(O:=((u.get(_K20)or{}).get(_K19)or{}))or(not O[s].get('u')and O[s].get('st')!='NO_CIK')for s in h)),True,Exception):return{_K1:_K46,_K0:_K25}
 b,i,B=_j7(root,limiter,max_rps,cache_dir);fetch=fetch or _r();y={'busy':False};c=_j(b,B,fetch,lock_wait_seconds,f=SEC_FILINGS_MAX_REQUESTS,n=_K129);m=C.get('days')if isinstance(C,dict)and isinstance(C.get('days'),dict)else{};n=m[max(m)]if m and isinstance(m[max(m)],dict)else{};I=[*(A.get('waiting')or()if isinstance(A.get('waiting'),(list,dict))else()),*(n.get('waiting')or{}if isinstance(n.get('waiting'),dict)else()),*(r.get(_K18)for r in A.get('discovery_radar')or()if isinstance(r,dict))]
 try:J={t:e[_K2]for e in parse_sec_universe((i/_K117).read_bytes())for t in e[_K15]};p=list(dict.fromkeys([*h,*sorted(N(I)-set(h)),*sorted(N((r.get('t')for r in _try(lambda:gu.ranked(_old_payload(root,_K30,now).get(_K19)or{})[:240],[],Exception)))-set(h))]))
 except(http.client.HTTPException,OSError,ValueError,KeyError,TypeError):return{_K1:_K46,_K0:'FAILED_NO_COHORT'}
 o=dict(_old_payload(root,_K46,now).get(_K19,{}));a={k:v for k,v in o.items()if isinstance(v,dict)and(str(v.get('u')or '')>=g or max(_s0(v),default='')>=g)};L=now.date().isoformat();z=0;K=0;D=set(h)
 for f in sorted(p,key=lambda s:(s not in D,str((o.get(s)or{}).get('u')or ''))):
  if deadline is not None and clock_fn()>=deadline:a[f]=o.get(f)or{'st':_K107};continue
  if type((E:=J.get(f)))is not int:a[f]={'st':'NO_CIK'};continue
  try:H=json.loads(c(_q.format(cik=E)).decode());_req(int(H.get(_K2,-1))==E,_K130);F=_cg(i/_U1/f'CIK{E:010d}.json');a[f]={'u':L,_K2:E,**_m7((H.get(_K57)or{}).get(_K75),E,now.date(),c,F if isinstance(F,dict)else None,o.get(f),str(H.get(_K12)or ''))};K+=1
  except _ac:y['busy']=True;a[f]=o.get(f)or{'st':_K107};break
  except(http.client.HTTPException,OSError,ValueError,TypeError,KeyError,UnicodeError)as M:
   if isinstance(M,TimeoutError)and str(M)==_K129:a[f]=o.get(f)or{'st':_K107};break
   w=o.get(f)or{};q=int(w.get('f',0))+1;a[f]={**w,'f':q}if w.get('u')and q<_c1 else{'st':_K85,'f':q};z+=1
 [a.setdefault(f,o.get(f)or{'st':_K107})for f in h];j=not y['busy']and all(((a[s].get('u')or '')==L for s in h if a[s].get('st')!='NO_CIK'));write_stamped_cache(root,_K46,{'as_of':L,_K19:a,_K69:j,_K5:B.requests},now=now,max_age_hours=G[_K4]);return{_K1:_K46,_K0:_K42 if y['busy']else 'OK'if j else _K43,'names':len(p),_U37:K,_K11:z,_K5:B.requests,_K53:B.max_rps}
_D=8.0;_Z=600;_H=12.0;_b4=300
def heal_stale_caches(root,now,*,runner=_g,tw_bulk=None):
 a=_b(root,root/'data/cache/price_shards_latest.json');b={}
 if _B(a,now,_D):b[_U73]=_K25
 else:d=runner([sys.executable,'-B',str(root/'scripts/build_price_shards.py'),_K103,str(_D),_U22,str(a)],root,_Z,_N());b[_U73]={0:'OK',2:_K43}.get(d,f'FAILED:{d}')
 if(c:=rights_gate(root,_K31,now)):b['tw_bulk']=_U74+','.join(c)
 else:import global_free_sources as gfs;e=_try(lambda:(tw_bulk or gfs.fetch_taiwan_full_market)(Path(root)/gfs.CFG[_U72]),None,Exception);b['tw_bulk']=_K38 if not e else f'OK:{len(e)}'
 t=_b(root,root/'data/cache/taifex-options-eod-latest.json');n=min((now.timestamp()-q.stat().st_mtime for q in(t,Path(root).parent/'local-observations/taifex/taifex-options-eod-latest.json')if q.is_file()),default=None)
 if not(root/'config/taifex-stock-option-underlyings-v1.json').is_file():pass
 elif n is not None and(n<=18*3600 or(now+timedelta(hours=8)).weekday()>=5):b['taifex_eod']=_K25
 else:d=runner([sys.executable,'-B',str(root/'scripts/fetch_public_source_observations.py'),'--fetch','--source','taifex_options_eod',_U22,str(t)],root,_Z,_N());b['taifex_eod']='OK'if d==0 else f'FAILED:{d}'
 if(root/'scripts/build_market_quotes_options.py').is_file():import build_market_quotes_options as mq;u=_b(root,root/'data/cache/options_universe.json');b['options_universe']='OK'if _try(lambda:mq.collect(['u'],lambda _:mq._h9(now,u,max_age_hours=24.0),time.monotonic()+300.0)['u']['us'],None,Exception)else _K38
 return b
def refresh_revenue_consensus(root,now,*,runner=_g):
 if(b:=rights_gate(root,_U60,now)):return _U74+','.join(b)
 a=_b(root,Path(root)/'data/cache/revenue_consensus_quarterly.json')
 if _try(lambda:-300<=now.timestamp()-a.stat().st_mtime<_H*3600,False):return _K25
 try:c=runner([sys.executable,'-B',str(Path(root)/'scripts/revenue_consensus_quarterly.py'),_K103,str(_H),'--cache-path',str(a)],Path(root),_b4,_N())
 except(OSError,subprocess.TimeoutExpired)as d:return 'FAILED:'+type(d).__name__
 return 'OK'if c==0 else f'FAILED:{c}'
def refresh_dynamic_pool(root,now,*,runner=_g):
 if cadence.overlaps_slot(now,10):return 'SKIPPED_SLOT_NEAR'
 try:c=runner([sys.executable,'-B',str(Path(root)/'scripts/dynamic_pool.py'),'seal','--root',str(root)],Path(root),_Z,_N())
 except(OSError,subprocess.TimeoutExpired)as d:return 'FAILED:'+type(d).__name__
 return 'OK'if c==0 else f'FAILED:{c}'
_HV=frozenset((_K30,_K22,_K21,_K13))
def overdue(root,name,now):h=0.5*_a[name][_K4]if name in _HV else min(2*_a[name][_K7],_a[name][_K4]);return _try(lambda:not(_B(_e2(root,name),now,h,allow_future=True)if name in(_K32,_K24)else _e(root,name,now,h)),True)
def prioritize_offslot_collectors(root,collectors,now):
 base=sorted(collectors,key=lambda c:2 if not overdue(root,c,now)else int(c in _HV))
 ov=[c for c in base if overdue(root,c,now)and c not in _HV];rt={}
 for c in ov:
  p=_e2(root,c)if c in(_K32,_K24)else cache_path(root,c)
  if not p.is_file():continue
  d=_cg(p)or{};ts=_n(d.get(_K67 if c in(_K32,_K24)else _K96))
  if ts is not None:rt[c]=round(max(0.0,(now-ts).total_seconds()/3600.0)/max(1.0,float(_a[c][_K4])),4)
 tied=[c for c in ov if c in rt and any(k!=c and abs(rt[k]-rt[c])<=0.20 for k in rt)]
 if len(tied)<2:return base
 lv=['low','medium','high','critical'];res=cp.system_one_decide({'overdue_collectors':{c:{'age_ratio':rt[c],_K7:_a[c][_K7]}for c in tied}},{c:{_U2:'score','instructions':f'Rate urgency of overdue collector {c} for investor card completeness.','criteria':lv}for c in tied},root=root,fallback={c:{_U2:'score','score':round(3.0-i*0.1,4),'confidence':0.0}for i,c in enumerate(tied)})
 am=res.get('answers')if res.get(_K0)=='OK'else None
 if not isinstance(am,Mapping):return base
 ord_t=iter(sorted(tied,key=lambda c:(-float((am.get(c)or{}).get('score',0.0)),tied.index(c))))
 return[next(ord_t)if c in tied else c for c in base]
def _cycle_done_since(root,mtime):
 p=Path(root)/'data/v342-publication/run.log'
 if not p.is_file():return False
 with p.open('rb')as f:f.seek(max(0,p.stat().st_size-65536));t=f.read().decode(_K54,_K65)
 return any(x[1]=='cycle'and _try(lambda:datetime.strptime(x[0],_K119).replace(tzinfo=timezone.utc).timestamp()>=int(mtime),False)for x in(l.split('\t')for l in t.splitlines())if len(x)>=2)
_in_flight=lambda root,a:_try(lambda:-300<=a.timestamp()-(m:=(Path(root)/'data/v342-publication/cadence-state.json').stat().st_mtime)<cadence.SLOT_TASK_LIMIT_MINUTES*60 and not _cycle_done_since(root,m),False)
def run_all(root,*,collectors=COLLECTOR_ORDER,now=None,sec_batch_size=_s,sec_max_rps=DEFAULT_SEC_RPS,force=False,deadline_seconds=_b0,clock_fn=time.monotonic):
 e=clock_fn();i=[e];a=now or _W();d=[];b=e+min(deadline_seconds,COLLECTOR_SAFE_STOP_SECONDS);collectors=prioritize_offslot_collectors(root,collectors,a)if collectors==COLLECTOR_ORDER else collectors;f=lambda m,n,h,o:_g(m,n,max(1,min(h,int(b-clock_fn()))),o)
 def g(m,n,h,o):
  with sec_lock.sec_fair_access(root,wait_seconds=SEC_LOCK_WAIT_SECONDS):return f(m,n,h,o)
 if _in_flight(root,a):return{_K52:_K120,'ran_at':_iso(a),_U43:[],_K11:0,'skipped':'PUBLICATION_IN_FLIGHT',_U44:0}
 if cadence.overlaps_slot(a,cadence.COLLECTOR_TASK_LIMIT_MINUTES):return{_K52:_K120,'ran_at':_iso(a),_U43:[],_K11:0,'skipped':'SLOT_WINDOW_OVERLAP',_U44:0}
 j={_K58:collect_macro_industry,_K88:_f1,_K89:_k2,_K29:collect_identity_shards};l={_K22:lambda:collect_sec_companyfacts(root,a,batch_size=sec_batch_size,max_rps=sec_max_rps,deadline=b,clock_fn=clock_fn,force=force),_K31:lambda:_f0(root,a,T=force,D=b,C=clock_fn),_K32:lambda:collect_prices_fx_job(root,a,force=force,deadline=b,clock_fn=clock_fn),_K21:lambda:collect_nonsec_fundamentals(root,a,force=force,deadline=b,clock_fn=clock_fn),_K59:lambda:collect_tw_regulatory(root,a,force=force),_K24:lambda:collect_leopold_13f(root,a,force=force,deadline=b,clock_fn=clock_fn),_K46:lambda:collect_sec_filings(root,a,force=force,deadline=b,clock_fn=clock_fn,max_rps=sec_max_rps),_K47:lambda:_i5(root,a,force=force,deadline=b,clock_fn=clock_fn,max_rps=sec_max_rps),_K13:lambda:collect_universe_prices(root,a,deadline=b,clock_fn=clock_fn,max_rps=sec_max_rps),_K30:lambda:_g2(root,a,W=False,H=b,G=clock_fn,N=sec_max_rps)}
 for c in(c for c in collectors if(_req(c in _a,f'UNKNOWN_COLLECTOR:{c}'),not(_w(i,a,clock_fn,b)and(d.append({_K1:c,_K0:_K66}),True)[-1]))[-1]if not((k:=rights_gate(root,c,a))and(d.append({_K1:c,_K0:_K104,_U23:k}),True)[-1])):
  try:
   if c in _e9:p=_ss(lambda:j[c](root,a,force=force,runner=g),lambda:{_K1:c,_K0:_K42},_ac)
   else:p=l[c]()
  except(http.client.HTTPException,OSError,ValueError,TypeError,subprocess.TimeoutExpired)as q:p={_K1:c,_K0:_K38,_U18:type(q).__name__}
  d.append(p)
 return{_K52:_K120,'ran_at':_iso(a),_U43:d,_K11:sum((1 for r in d if r.get(_K0)==_K38)),_U44:0}
def main(argv=None):
 p=argparse.ArgumentParser(description=__doc__)
 for k,t in(('--runtime-root',{_U2:Path,_U26:ROOT}),('--collectors',{_U26:','.join(COLLECTOR_ORDER)}),('--sec-batch-size',{_U2:int,_U26:_s}),('--sec-max-rps',{_U2:float,_U26:DEFAULT_SEC_RPS}),('--force',{_K28:'store_true'}),('--offline-check',{_K28:'store_true'})):p.add_argument(k,**t)
 d=p.parse_args(argv);c=d.runtime_root.resolve();b=tuple((i.strip()for i in d.collectors.split(',')if i.strip()))
 if(j:=[s for m,s in((not(c/'scripts/v345_collect.py').is_file(),'V345_COLLECT_ROOT_INVALID'),(d.sec_max_rps<=0 or d.sec_max_rps>_f4,'V345_COLLECT_RATE_LIMIT_INVALID'),(not b or any((i not in _a for i in b)),'V345_COLLECT_SELECTOR_INVALID'))if m]):print(j[0],file=sys.stderr);return 1
 if d.offline_check:l=_W();print(json.dumps({_K0:'V345_OFFSLOT_CHECK_OK','fresh':{n:_n8(c,n,l)for n in b},_K53:d.sec_max_rps,_U17:stale_lines(c,l)},sort_keys=True));return 0
 u=time.monotonic();f=lambda o,q,h,r:_try(lambda:_g(o,q,max(1,min(h,int(u+TASK_STOP_SECONDS-time.monotonic()))),r),124,subprocess.TimeoutExpired);pre=None
 if not _in_flight(c,_W())and _try(lambda:bool(cp.pool_stale(cp.safe_read_json(c/_K115),_W())),False):pre=refresh_dynamic_pool(c,_W(),runner=f);cadence.append_run_log(c,'pool','OK'if pre=='OK'else 'SKIPPED'if pre.startswith('SKIPPED')else _K38,('pre:'+pre.split(':',1)[-1])[:40])
 try:a=run_all(c,collectors=b,sec_batch_size=d.sec_batch_size,sec_max_rps=d.sec_max_rps,force=d.force)
 except Exception as e:cadence.append_run_log(c,'offslot','CRASHED',type(e).__name__);raise
 g=lambda:u+TASK_STOP_SECONDS-time.monotonic()
 if not a.get('skipped'):
  a['pool']=ps=(pre if pre=='OK'else refresh_dynamic_pool(c,_W(),runner=f)if g()>120.0 else _K66);cadence.append_run_log(c,'pool','OK'if ps=='OK'else 'SKIPPED'if ps.startswith('SKIPPED')else _K38,ps.split(':',1)[1]if ':'in ps else ps);a['self_heal']=heal_stale_caches(c,_W(),runner=f)if g()>POST_STEP_MIN_SECONDS else _K66;a['consensus']=refresh_revenue_consensus(c,_W(),runner=f)if g()>POST_STEP_MIN_SECONDS else _K66;import revenue_consensus_quarterly as estimate_scorecard;a['scorecard']=estimate_scorecard.run(c,_W())if g()>POST_STEP_MIN_SECONDS else _K66
 a[_K11]+=str(a.get('pool')).startswith(_K38)
 a[_U17]=stale_lines(c,_W());[cadence.append_run_log(c,_U17,re.sub('[^A-Za-z0-9_=.:~-]+','_',x)[:80])for x in a[_U17]];print(json.dumps(a,sort_keys=True,separators=(',',':')));cadence.append_run_log(c,'offslot','OK'if a[_K11]==0 else _K38,f"failed={a['failed']}");return 0 if a[_K11]==0 else 1
_v4=ROOT/_U13/'leopold-13f-panel-v1.json';_r7='situational awareness lp';_f5=0.01;_c2=45;_g8=0.1;_p6=('NEW','ADD','TRIM','EXIT','UNCHANGED');_m0=lambda a,d,b:c.get(_K9)if(c:=b.get(a[_K10]or ''))else _j9(a[_K41],d)if a[_K41]else None;sec_fetcher=lambda extra_ciks=(),pace=0.15:(lambda a:_c5(lambda p:_req(p.scheme=='https'and(p.hostname==_U32 and p.path.startswith('/submissions/')or(p.hostname==_K77 and p.path.startswith(a)))and(not p.username)and(not p.password)and(p.port in(None,443))and(not p.query)and(not p.fragment),'LEOPOLD_SEC_URL_REFUSED'),b='LEOPOLD_SEC_REDIRECT_REFUSED',d='LEOPOLD_SEC_PAYLOAD_LIMIT',c=_n2,f=60.0,h=pace))(tuple((f'/Archives/edgar/data/{int(b)}/' for b in(CIK,*extra_ciks))))
def _G(accession,cik=CIK):_req(isinstance(accession,str)and _af('\\d{10}-\\d{2}-\\d{6}',accession),'LEOPOLD_ACCESSION_INVALID');return f"https://www.sec.gov/Archives/edgar/data/{int(cik)}/{accession.replace('-','')}/"
def _o8(d,b,f=CIK):c=_G(b,f);a=[(i,parse_info_table(h))for e in json.loads(d(c+'index.json').decode())['directory']['item']if isinstance((g:=e.get(_K12)),str)and _af('[A-Za-z0-9._-]+\\.xml',g,re.I)and('primary_doc'not in g.lower())and(_c4(cp.safe_parse_xml((h:=d((i:=(c+g))))).tag)=='informationTable')];_req(len(a)==1,'LEOPOLD_INFO_TABLE_MISSING_OR_AMBIGUOUS');return a[0]
_q2=lambda a,accession,cik=CIK:_try(lambda:cp.safe_parse_xml(a(_G(accession,cik)+_U75)),exc=(ET.ParseError,OSError,KeyError,ValueError))
def _a8(s,d,j=None,*,c=None,A=CIK):
 _req(d and len({m[2]for m in d})==1,'LEOPOLD_MIXED_OR_EMPTY_PERIOD');g={};r={}
 for C,D in(c or{}).items():
  h=C;u=D
  if u:E=datetime.fromisoformat(u.replace('Z','+00:00'));_req(E.tzinfo is not None,'LEOPOLD_ACCEPTANCE_TIME_UNVERIFIED');g[h]=E.astimezone(_eg)
 [r.setdefault(i,[]).append(h)for h,i,_,o in d if o==_U21];_req(not any((len(l)>1 and(any((a not in g for a in l))or len({g[a]for a in l})!=len(l))for l in r.values())),'LEOPOLD_AMENDMENT_ORDER_UNKNOWN');f=sorted(d,key=lambda B:(B[1],g.get(B[0],datetime.min.replace(tzinfo=_eg)),B[3]==_U21,B[0]));z='';v=[];e=[];b=False
 for h,i,p,o in f:
  w,k=_o8(s,h,A);q=_q2(s,h,A)
  if q is not None and(x:=next(((n.text or '').strip()for n in q.iter()if _c4(n.tag)in('reportCalendarOrQuarter','periodOfReport')),None))is not None:_req(_a9(x)==p,'LEOPOLD_COVER_PERIOD_MISMATCH')
  y=_s3(k,_o7(q))if j is not None else None
  if o==_U21:
   t=_l2(q);e.append({_K44:h,_K3:i,_K62:p,_U2:t});_req(t in(_U76,'RESTATEMENT'),'LEOPOLD_AMENDMENT_TYPE_UNKNOWN')
   if t==_U76:
    _req(b,'LEOPOLD_AMENDMENT_BASE_MISSING');v.extend(k);z=w
    if y is not None:j.append(y)
    continue
  else:_req(o=='13F-HR'and(not b),'LEOPOLD_DUPLICATE_OR_INVALID_BASE')
  v=k;b=True;z=w
  if y is not None:j.__setitem__(slice(None),[y])
 return(z,v,e,(f[-1][0],f[-1][1]))
def _g4(e):
 a={_K41:None,_K10:None,_K23:None,_K16:None,_K60:None,_K71:False}
 try:i=cp.safe_parse_xml(e)
 except(ET.ParseError,ValueError):return _b9(e.decode(_K54,errors=_K65),a)
 b=[];c=set()
 for n in i.iter():
  h=_c4(n.tag);f=(n.text or '').strip()
  if h=='filerCredentials':c|={(g.text or '').strip().lstrip('0')for g in n if _c4(g.tag)==_K2}
  elif h in('issuerName',_U54)and f and(not a[_K41]):a[_K41]=f
  elif h in('issuerCusipNumber','issuerCusip',_K10)and f and(not a[_K10]):a[_K10]=f
  elif h in('dateOfEvent','eventDateRequiresFilingThisStatement')and f and(not a[_K23]):a[_K23]=_a9(f)
  elif h in('reportingPersonInfo','coverPageHeaderReportingPersonDetails'):b.append({_c4(g.tag):(g.text or '').strip()for g in n.iter()})
 if len((d:=[p for p in b if p.get('reportingPersonCIK','').lstrip('0')==CIK.lstrip('0')or(CIK.lstrip('0')in c and ' '.join(p.get('reportingPersonName','').lower().split())==_r7)]))==1:a[_K16],a[_K60],a[_K71]=(_b8(d[0].get('aggregateAmountOwned')or d[0].get('reportingPersonBeneficiallyOwnedAggregateNumberOfShares')),_b8(d[0].get('percentOfClass')or d[0].get('classPercent')),True)
 return _b9(e.decode(_K54,errors=_K65),a)if not b and(not a[_K10])else a
def _d4(b,c,a):
 for d in dict.fromkeys([_U75]+([str(a).rsplit('/',1)[-1]]if a else[])):
  try:u=_G(c)+d;return(_g4(b(u)),u)
  except(OSError,KeyError,ValueError):pass
 return(None,None)
def _m8(k,a,d,l,b=None):
 h=sorted(((str(a[_K36][i]),a[_K35][i],i)for i,f in enumerate(a[_K6])if f in _t4 and str(a[_K36][i])>d),reverse=True)
 if len(h)>_h6 and b is not None:b.append({_K0:'FORM4_WINDOW_TRUNCATED',_K48:'公開持股異動超過單次讀取上限，不能宣稱完整更新。'})
 j=set(l.values());g=[]
 for o,p,q in h[:_h6]:
  e=o;m=p;i=q
  if not(r:=(a.get(_K61)or[None]*(i+1))[i]):
   if b is not None:b.append({_K6:a[_K6][i],_K3:e,_K0:_K108,_K48:'公開持股異動缺原始文件；不能視為沒有異動。'})
  else:
   n=_G(m)+str(r).rsplit('/',1)[-1]
   if(c:=_try(lambda:_c7(k(n)),exc=(ET.ParseError,OSError,KeyError,ValueError,TypeError)))is None:
    if b is not None:b.append({_K6:a[_K6][i],_K3:e,_K0:_K108,_K48:'公開持股異動原文無法讀取或解析；保留未驗證。'})
   elif _m2(c['owners']):t,s=_g3(c[_U56]);g.append({_K6:a[_K6][i],_K44:m,_K3:e,_K23:s,_K41:c[_K34]or None,_K10:None,_K9:c[_K18]if c[_K18]in j else None,_K16:t,_K60:None,_K40:n,_K71:True})
 return g
def _k3(k,c,b,l,f,d=None):
 h=[]
 for i,j in enumerate(c[_K6]):
  if not(j not in _e1 or str(c[_K36][i])<=b):
   n=c[_K35][i];g=c[_K36][i];o=(c.get(_K61)or[None]*(i+1))[i];a,m=_d4(k,n,o);a=a or{_K41:None,_K10:None,_K23:None,_K16:None,_K60:None}
   if m is None and d is not None:d.append({_K6:j,_K3:g,_K0:_K108,_K48:'公開 13D／G 原文無法取得；不能宣稱完整更新。'})
   if not a.get(_K71):
    a[_K16]=None;a[_K60]=None
    if m is not None and d is not None:d.append({_K6:j,_K3:g,_K0:'OWNER_IDENTITY_UNVERIFIED',_K48:'未能從原文確認基金申報人身分，不採用其他申報人的持股數。'})
   h.append({_K6:j,_K44:n,_K3:g,_K23:a[_K23],_K41:a[_K41],_K10:a[_K10],_K9:_m0(a,l,f),_K16:a[_K16],_K60:a[_K60],_K40:m,_K71:a.get(_K71,False)})
 return sorted(h+_m8(k,c,b,l,d),key=lambda e:(e[_K3],e[_K44]),reverse=True)
def _h(f,h,b):
 a={};d={'long_usd':sum((r[_K45]for r in f if not r[_K49])),_K72:0.0,_K73:0.0}
 for j in f:
  r=j;c,i=_n0(r[_K34],r[_K10],h,b);e=a.setdefault(c or f"CUSIP:{r['cusip']}",{_K9:c,_K34:r[_K34],_K10:r[_K10],'match':i,_U11:[],_K86:0.0,_K76:0.0,_K105:0.0,_U77:0.0,_U45:[],_K72:0.0,_K73:0.0})
  if r[_K10]not in e[_U11]:e[_U11].append(r[_K10])
  if r[_K49]:
   e[_U45].append({_U2:r[_K49],_K45:r[_K45],_K16:r[_K16]});g=_K72 if r[_K49]=='PUT'else _K73;e[g]+=r[_K45];d[g]+=r[_K45]
   if r[_K49]=='CALL'and r.get('prn_type','SH')!='PRN':e[_K105]=e[_K105]+r[_K16]
  else:e[_K86]+=r[_K45];e[_K76 if _S(r)else _U77]+=r[_K16]if _S(r)else r[_K45]
 return(a,d)
qoq_action,_a3=(lambda before,after:('NEW'if after>0 else 'UNCHANGED')if not before else 'EXIT'if after<=0 else 'ADD'if(a:=(after/before-1))>_f5 else 'TRIM'if a<-_f5 else 'UNCHANGED',lambda prior,current:(lambda exp:[{'key':c,_K9:(a or b)[_K9],_K34:(a or b)[_K34],_K28:qoq_action((d:=(exp(b)or None)),(e:=exp(a))),'shares_before':d,'shares_after':e,_K127:None if not d else round(e/d-1,4),'value_after_usd':a[_K86]if a else 0.0,'value_before_usd':b[_K86]if b else 0.0,'put_before_usd':b[_K72]if b else 0.0,'put_after_usd':a[_K72]if a else 0.0,'call_before_usd':b[_K73]if b else 0.0,'call_after_usd':a[_K73]if a else 0.0}for c in sorted(set(prior)|set(current))for b,a in((prior.get(c),current.get(c)),)])(lambda it:it[_K76]+it[_K105]if it else 0.0))
def filing_lag(period,filed):
 b=date.fromisoformat(period);c=date.fromisoformat(filed);a=b+timedelta(days=_c2)
 while a.weekday()>=5:a+=timedelta(days=1)
 return{'days':(c-b).days,'deadline':a.isoformat(),'late_days':max(0,(c-a).days),'usable_from':filed}
_e3=lambda d,c,b,*,a=None:(_req(isinstance(b,list)and len(b)<=8,'LEOPOLD_HISTORY_WINDOW_UNVERIFIED'),[(_req(_af('CIK\\d{10}-submissions-\\d+\\.json',(g:=f.get(_K12,'')))and(not a or g.startswith(f'CIK{a}-')),'LEOPOLD_HISTORY_SOURCE_INVALID'),(e:=_C(json.loads(d('https://data.sec.gov/submissions/'+g)))),[c[k].extend(e[k])for k in c])for f in b])and None
def build(fetch,index,now,cusip_map=None,regime_events=None):
 cusip_map=load_cusip_map()if cusip_map is None else cusip_map;regime_events=_i6()if regime_events is None else regime_events;V=json.loads((L:=fetch(SUBMISSIONS)).decode());_req(V.get(_K2)is None or int(V[_K2])==int(CIK),'LEOPOLD_FUND_IDENTITY_MISMATCH');g=_C(V[_K57][_K75]);h=_y(g,now.date());N=sorted(h,reverse=True)[:2]
 if len(N)<2 or any((not any((m[3]=='13F-HR' for m in h[p]))for p in N)):_e3(fetch,g,V[_K57].get('files',[]),a=CIK);h=_y(g,now.date())
 Z=[i for i,f in enumerate(g[_K36])if date.fromisoformat(f)<=now.date()];g={k:[v[i]for i in Z]for k,v in g.items()};R=dict(zip(g[_K35],g[_K92]));_req(h,'LEOPOLD_NO_13F');u=sorted(h,reverse=True);Q=[];d=u[0];X,D,M,(W,F)=_a8(fetch,h[d],Q,c=R);b=_l(Q);z=[];y=[];j=None
 if len(u)>1:_,y,P,np=_a8(fetch,h[u[1]],z,c=R);j=(np[0],np[1],u[1]);M+=P
 s={}
 for r in y:
  if not r[_K49]:s[r[_K10]]=s.get(r[_K10],0.0)+(r[_K16]if _S(r)else 0.0)
 w=sum((1 for r in D if not _c0(r[_K10])));q=sum((r[_K45]for r in D if not r[_K49]));A=sum((r[_K45]for r in y if not r[_K49]));t,O=_h(D,index,cusip_map);K,_=_h(y,index,cusip_map);l=[{_K0:'PRIOR_QUARTER_UNVERIFIED',_K48:'前季比較基準未完整核對；不能將持股變動標為完整更新。'}]if j is not None and _l(z)[_K0]!='RECON_OK'else[];C=_k3(fetch,g,d,index,cusip_map,l);H=stale_quarter(d,now);a=[e for e in regime_events if d<e['superseded_by_13f_period_on_or_after']and d<e[_U4]];Y=now.strftime('%Y-%m-%d');l.extend(({_K6:e[_K6],_K3:e[_K3],_K0:'EVENT_DATE_UNVERIFIED',_K48:'持股異動日期晚於申報日期，未核實前不覆寫季末部位線索。'}for e in C if e.get(_K23)and e[_K23]>e[_K3]));G=any((Y>e['review_by']for e in a));J=bool(A)and q<0.1*A;o=_a3(K,t)if j is not None else[];S={r['key']:r for r in o}
 for k,E in t.items():E['qoq'],E['long_weight'],E['stale_quarter_factor']=(S.get(k),round(E[_K86]/q,4)if q else 0.0,H[_U15]);I=[s[c]for c in E[_U11]if c in s];B=sum(I)if I else None;E['prior_shares'],E['shares_change'],E[_K0]=(B,None if B is None else E[_K76]-B,'UNKNOWN_PRIOR'if j is None else 'NEW'if E['qoq'][_K28]=='NEW'else 'HELD');nw=next((e for e in C if(e[_K10]==E[_K10]or(E[_K9]and e[_K9]==E[_K9]))and(e.get(_K23)is None or d<e[_K23]<=e[_K3])),None);E['post_period_event']=nw;E['currency_factor'],E['currency_reason']=currency(E,small_book=J,regimes=a,event=nw,recon_mismatch=b[_K0]==_K87)
 U={'id':(a or regime_events)[0]['id'],'applies':bool(a),_U15:round(math.prod((float(e[_U15])for e in a)),6)if a else 1.0,'review_overdue':G}if regime_events else None;T='13F shows quarter-end holdings filed up to 45 days later; later trades are not visible.'+(f" Regime event {a[0]['id']} ({a[0]['kind']}, {a[0]['date']}, press reports of one lineage, no primary confirmation) is later than the 13F period: positions are discounted by currency_factor."if a else '')
 if b[_K0]in(_K99,_K87,_K114):l.append({_K0:b[_K0],_K48:'申報表核對未完整通過或含保密省略，不可宣稱完整持股更新。'})
 if w:l.append({_K0:'ISSUER_IDENTITY_UNVERIFIED',_K48:'部分申報證券識別碼無法核實，不能自動建立股票身分。'})
 return{_U78:2,_K67:_qp(now),'submissions_sha256':_fb(L),_K100:_K43 if l else 'COMPLETE','freshness_status':'NOT_FULLY_VERIFIED'if l else 'VERIFIED_QUARTER_END_ONLY','source_issues':l,'stale_quarter':H,'fund':'Situational Awareness LP',_K2:CIK,'authority':'LEAD_ONLY_NOT_COMPANY_FACT','filing':{_K44:W,_K3:F,_K62:d,'url':X,_K124:b,'invalid_cusips':w},'prior_filing':None if j is None else{_K44:j[0],_K3:j[1],_K62:j[2],_K124:_l(z)},'filing_lag':filing_lag(d,F),'exits':[r for r in o if r[_K28]=='EXIT'],'qoq_counts':{n:sum((1 for r in o if r[_K28]==n))for n in _p6},'amendments':M,_U79:q,'options_book':O,_K94:sorted(t.values(),key=lambda x:-x[_K86]),'events':C,'regime':U,'regime_review_overdue':G,'caveat':T}
LP_folder_url=_G;LP_build=build
def load_panel(path=_v4):
 a=_i2(path)
 for f in a[_U19]:_G('0000000000-00-000000',f[_K2])
 return a
_full_recent=lambda fetch,submissions,today:(lambda a:(lambda b:{k:[v[i]for i in b]for k,v in a.items()})([i for i,f in enumerate(a[_K36])if date.fromisoformat(f)<=today]))((lambda r:(_e3(fetch,r,submissions[_K57].get('files',[])),r)[1])(_C(submissions[_K57][_K75])));cusip_coverage=lambda seen,cusip_map:(lambda a:(lambda b:{_U11:len(seen),'invalid_check_digit':sorted((c for c in seen if c not in a)),'in_map':len(a)-len(b),'map_complete':not b,'not_in_map':[{_K10:c,_K34:a[c][_K34],'routed_by':a[c]['match'],_K9:a[c][_K9]}for c in b],'map_null_ticker':sorted((c for c in a if c in cusip_map and(not cusip_map[c].get(_K9))))})(sorted((c for c in a if c not in cusip_map))))({c:r for c,r in seen.items()if _c0(c)})
def build_history(fetch,recent,index,cusip_map,now):
 b=_y(recent,now.date());m=dict(zip(recent[_K35],recent[_K92]));a=[];j={};l={};g=None
 for p in sorted(b):
  h=[];_,k,i,(q,e)=_a8(fetch,b[p],h,c=m);f,d=_h(k,index,cusip_map)
  for o in f.values():
   for c in o[_U11]:l.setdefault(c,{_K34:o[_K34],_K9:o[_K9],'match':o['match']})
  s=_a3(g,f)if g is not None else[];a.append({_K62:p,_K44:q,_K3:e,'lag':filing_lag(p,e),'rows':len(k),_K94:len(f),_U79:d['long_usd'],_K72:d[_K72],_K73:d[_K73],'amendments':len(i),_K124:_l(h)[_K0],'qoq':{n:sum((1 for r in s if r[_K28]==n))for n in _p6}});j[p],g=(f,f)
 return({'periods':a,'cusip_coverage':cusip_coverage(l,cusip_map)},j)
def _h5(q,c,b,s,f):
 e=sorted(b);u=[]
 for i,g in((i,g)for i,g in enumerate(c[_K6])if g in _e1):
  v=c[_K35][i];m=c[_K36][i];a,_=_d4(q,v,(c.get(_K61)or[None]*(i+1))[i]);y={_K6:g,_K44:v,_K3:m,_K41:(a or{}).get(_K41),_K23:(a or{}).get(_K23)}
  if a is None:u.append({**y,_K0:_K108})
  else:k=_m0(a,s,f);t=k or(f"CUSIP:{a['cusip']}"if a[_K10]else None);w=a[_K23]or m;n=next((p for p in reversed(e)if p<=w),None);l=next((p for p in e if p>=w),None);j={p:b[p][t][_K76]for p in(n,l)if p and t in b[p]};d={p:j[p]+sum((o[_K16]for o in b[p][t][_U45]if o[_U2]=='CALL'))for p in j};z=a[_K16]if a[_K71]else None;x=lambda h:h>0 and abs(z/h-1)<=_g8;A='SHARES_UNKNOWN'if z is None else 'NO_13F_HOLDING'if not d else 'PENDING_13F'if l is None else 'CONSISTENT'if any((x(h)for h in(*j.values(),*d.values())))or(len(d)==2 and min(d.values())<=z<=max(d.values()))else 'DIVERGENT';u.append({**y,_K9:k,_K16:z,_K0:A,'thirteen_f_shares':j,'thirteen_f_shares_with_calls':d})
 return sorted(u,key=lambda r:(r[_K3],r[_K44]),reverse=True)
def _q6(h,i,n,j,d,o):
 b=[];l={}
 for f in i[_U19]:
  try:
   q=json.loads(h(f"https://data.sec.gov/submissions/CIK{int(f['cik']):010d}.json").decode());_req(int(q.get(_K2,-1))==int(f[_K2]),'LEOPOLD_PANEL_IDENTITY_MISMATCH');c=_C(q[_K57][_K75])
   if len(_y(c,o.date()))<2:c=_full_recent(h,q,o.date())
   g=_y(c,o.date());e=sorted(g,reverse=True)[:2];_req(len(e)>=2,'LEOPOLD_PANEL_NEEDS_TWO_PERIODS');s=dict(zip(c[_K35],c[_K92]));a=[(p,_a8(h,g[p],c=s,A=f[_K2]))for p in e];y=_a3(_h(a[1][1][1],j,d)[0],(u:=_h(a[0][1][1],j,d)[0]))
  except(OSError,KeyError,ValueError,TypeError,ET.ParseError)as m:b.append({_K2:f[_K2],_K12:f[_K12],_K0:'UNAVAILABLE',_K14:str(m)[:60]if isinstance(m,ValueError)else type(m).__name__});continue
  w=a[0][1][3][1];b.append({_K2:f[_K2],_K12:f[_K12],_K0:'OK',_K62:a[0][0],_K3:w,'lag':filing_lag(a[0][0],w),'prior_period':a[1][0],_K94:len(u)})
  for k in y:
   if k[_K9]in n:l.setdefault(k[_K9],[]).append({_K2:f[_K2],_K28:k[_K28],_K127:k[_K127]})
 return{'version':i[_U78],'filers_ok':sum((x[_K0]=='OK' for x in b)),_U80:len(b),_U81:i[_U81],_U19:b,'by_ticker':{t:{'holders':sum((r[_K28]in('NEW','ADD','TRIM','UNCHANGED')for r in v)),'adds':sum((r[_K28]in('NEW','ADD')for r in v)),'trims':sum((r[_K28]in('TRIM','EXIT')for r in v)),'exits':sum((r[_K28]=='EXIT' for r in v)),_U19:v}for t,v in l.items()}}
def _o6(d,a,e,f,l,b=None,i=None):
 b=load_cusip_map()if b is None else b;c={};g=(OSError,KeyError,ValueError,TypeError,ET.ParseError)
 try:h=_full_recent(d,e,l.date());a[_U46],n=build_history(d,h,f,b,l);a[_K125]=_h5(d,h,n,f,b);c[_U46]=c[_K125]='OK'
 except g as j:c[_U46]=c[_K125]=f'UNAVAILABLE:{type(j).__name__}'
 try:
  k={m[_K9]for m in a[_K94]if m[_K9]}|{r[_K9]for r in a['exits']if r[_K9]};a[_U6]=_q6(d,load_panel()if i is None else i,k,f,b,l)
  for m in a[_K94]:m.update({_U6:a[_U6]['by_ticker'].get(m[_K9])if m[_K9]else None})
  c[_U6]='OK'if a[_U6]['filers_ok']==a[_U6][_U80]else _K43
 except g as j:c[_U6]=f'UNAVAILABLE:{type(j).__name__}'
 a['extras_status']=c
EDGAR='https://www.sec.gov/Archives/edgar/data/';_l7=30;_p3=2;_J=1
def _read(get,url):
 try:return get(url)
 except(_ac,TimeoutError):raise
 except(OSError,ValueError):return
_X=lambda cik,accession,a:(lambda c,b:f'{int(cik)}/{b}/{c}'if _af('\\d{18}',b)and _af('[A-Za-z0-9_.-]{1,120}',c)else None)(str(a).rsplit('/',1)[-1],str(accession).replace('-',''))
def _rows(recent):return[]if not isinstance(recent,dict)or len((b:=[recent.get(k)for k in(_K6,_K36,_K35,_K61)]))!=4 or any((not isinstance(c,list)for c in b))or(len({len(c)for c in b})!=1)else[(f,d,a,p,str(i))for f,d,a,p,i in zip(*b,recent.get(_K56)if isinstance(recent.get(_K56),list)and len(recent.get(_K56))==len(b[0])else['']*len(b[0]))if all((isinstance(x,str)for x in(f,d,a,p)))]
_q8=ROOT/_U13/'v352-8k-items-v1.json';_n7=lambda:_rj(_q8);_q1=lambda filed,today:_ji(filed)and(today-date.fromisoformat(filed)).days if _af(_U55,str(filed or ''))and _ji(filed)else None;_s2=lambda e,m,h:(lambda d:sorted(sorted(sorted({f:[b,f,k]for j,b,a,c,g in reversed(sorted(_rows(e),key=lambda r:(r[1],r[2]),reverse=True))if j in('8-K','8-K/A')and(l:=_q1(b,h))is not None and(0<=l<=int(d[_K101]))and(k:=_X(m,a,c))for f in{i.strip()for i in g.split(',')}&d[_K56].keys()}.values(),key=lambda r:(r[0],r[1]),reverse=True),key=lambda r:d[_K56][r[1]]['tag']!='利空')[:int(d['max_per_name'])],key=lambda r:(r[0],r[1]),reverse=True))(_n7());_r3=lambda c,i,e,f=_l7:[[g,d,h]for g,d,a,b in sorted(__import__('bottleneck_top20_v3').merger_rows(c,e,f),key=lambda r:r[1],reverse=True)if(h:=_X(i,a,b))][:_p3];SHELF_FORMS=('S-3','S-3ASR','F-3','F-3ASR');_j2=3*365;_K=365;_R=135;_f7=6000000;_f2=8000;_u7=_as('(?:aggregate\\s+(?:initial\\s+)?offering\\s+price|aggregate\\s+amount)\\s+(?:of\\s+)?(?:up\\s+to\\s+)?(?:approximately\\s+)?\\$\\s?([\\d,]+(?:\\.\\d+)?)\\s*(million|billion)?',re.I);_v6=_as('\\b(?:sold|issued|received|raised|generated|sales\\s+of)\\b',re.I);_u9=_as('\\$\\s?([\\d,]+(?:\\.\\d+)?)\\s*(million|billion)?',re.I);_r9=_as('(?:proceeds\\s+(?:to\\s+(?:us|the\\s+company)\\s+)?(?:of|totall?ing|was|were)\\s+(?:approximately\\s+)?\\$\\s?([\\d,]+(?:\\.\\d+)?)\\s*(million|billion)?|\\$\\s?([\\d,]+(?:\\.\\d+)?)\\s*(million|billion)?\\s+(?:in|of)\\s+(?:aggregate\\s+)?(?:gross\\s+|net\\s+)?proceeds)',re.I);_v8=_as('AtTheMarket|AtMarket|ATMOffering|AtmOffering|ATMProgram|AtmProgram|ATM[A-Z]');plain=lambda raw:_ed('\\s+',' ',_xi(_ed(_U30,' ',(raw.decode(_K54,_K65)if isinstance(raw,bytes)else raw)[:_f7*3]))).strip()[:_f7];_usd=lambda amount,unit:float(amount.replace(',',''))*{'million':1000000.0,_U47:1000000000.0}.get((unit or '').lower(),1.0);_s4=lambda a:_usd(m[1],m[2])if(m:=_u7.search(plain(a)[:60000]))else None;_r6=lambda a,b,c,d:max(e,key=lambda r:r[1])if(e:=[r for r in _rows(a)if r[0]in b and(f:=_q1(r[1],c))is not None and(0<=f<=d)])else None
def killers_meta(recent,cik,today,days=None):
 import global_universe as t09a;h=2*(t09a.KILLER_WINDOW_DAYS if days is None else int(days));e={};k=_rows(recent);s=today.isoformat();t=recent.get('reportDate')if isinstance(recent,dict)else None;m={(r[0],r[1],r[2]):str(p or '')for r,p in zip(zip(recent[_K6],recent[_K36],recent[_K35]),t)}if isinstance(t,list)and len(t)==len(recent.get(_K6)or())else{};n=[(f,d,m.get((f,d,a),''))for f,d,a,u,v in k if d<=s]
 for c,b,o,u,l in sorted(k,key=lambda r:(r[1],r[2]),reverse=True):
  if(q:=_q1(b,today))is None or not 0<=q<=h:continue
  if c in t09a.TERMINAL_FORMS:e.setdefault((_K132,b,c),[_K132,b,c])
  elif c.startswith('NT '):e.setdefault(('LATE_FILING_NOTICE',b,c),['LATE_FILING_NOTICE',b,c,t09a.nt_cured_on(n,c,b,(j:=m.get((c,b,o),''))),*([j]if j else[])])
  elif c in('8-K','8-K/A'):
   for g in(i.strip()for i in l.split(',')):
    if g in t09a.KILLER_ITEMS:e.setdefault((t09a.KILLER_ITEMS[g],b,g),[t09a.KILLER_ITEMS[g],b,g])
 return sorted(e.values(),key=lambda r:(r[1],r[0],r[2]),reverse=True)
def shelf_and_prospectus(recent,cik,today,get,prev=None):
 import global_universe as t09a;h={};j=(prev or{}).get('atm')or{}if(prev or{}).get('pv')==_J else{}
 if(g:=_r6(recent,SHELF_FORMS,today,_j2))and(d:=_X(cik,g[2],g[3])):
  f=j.get('sh');l=_read(get,EDGAR+d)if not(f and f[2]==d)and g[0]in('S-3','F-3')else b''
  if l is not None:h['sh']=f if f and f[2]==d else[g[0],g[1],d,_s4(l)if g[0]in('S-3','F-3')else None]
 a=sorted((r for r in _rows(recent)if r[0]=='424B5'and(o:=_q1(r[1],today))is not None and(0<=o<=_K)),key=lambda r:(r[1],r[2]),reverse=True)
 if(g:=(a[0]if a else None))and(d:=_X(cik,g[2],g[3])):
  h['b5']=[r[1]for r in a[:12]];f=j.get('p');b=j.get('tx');c=isinstance(b,list)and len(b)==3 and bool(b[2])and((m:=_q1(str(b[0]),today))is not None)and(0<=m<=_K)
  if f and f[1]==d:
   h['p']=f
   if c:h['tx']=b
  elif(l:=_read(get,EDGAR+d))is not None:
   e=t09a.parse_offering_text(plain(l)[:_f2],'424B5');h['p']=[g[1],d,1 if e['atm']else 0,e['capacity_usd']]
   if e.get(_K109):h['tx']=[g[1],d,list(e[_K109])]
   elif c:h['tx']=b
  if 'tx'not in h and len(a)>1 and callable(get):
   for i in a[1:6]:
    if(p:=_X(cik,i[2],i[3]))and(not(f and f[1]==p))and((n:=_read(get,EDGAR+p))is not None)and(k:=t09a.parse_offering_text(plain(n)[:_f2],'424B5')).get(_K109):h['tx']=[i[1],p,list(k[_K109])];break
 return h
_d8=lambda f,e,k,g:None if(c:=max(((r[_K3],float(r[_U0]),str(r['accn']))for b in((f or{}).get(_K27)or{}).values()for i,h in(b or{}).items()if _v8.search(i)for r in((h or{}).get('units')or{}).get('USD')or[]if r.get(_K6)=='10-Q'and isinstance(r.get('val'),(int,float))and(r[_U0]>0)and r.get(_K3)and r.get('accn')and((j:=_q1(str(r[_K3]),g))is not None)and(0<=j<=_R)),key=lambda x:x[0],default=None))is None else[c[0],None,c[1],'tag',next((_X(k,a,d)for _,_,a,d,_ in _rows(e)if a==c[2]),None)];_t0=lambda a,f,e:a if len(a)<=200 else(lambda b:(lambda d:(lambda c:('…'if b else '')+(c[:k]if d<len(a)and(k:=c.rfind(' '))>=e-b else c)+('…'if d<len(a)else ''))(a[b:d]))(b+200 if e-b<=200 else e))(0 if e<=200 else a.rfind(' ',0,max(0,f-80))+1)
def _i4(b):
 import global_universe as t09a
 for s in re.split('(?<=[.;])\\s+(?=[A-Z])',plain(b)):
  if len(s)<=700 and t09a._ATM.search(s)and _v6.search(s):
   a,(d,c)=(_usd(m[1]or m[3],m[2]or m[4]),m.span())if(m:=_r9.search(s))else(None,(0,0))
   if a is not None or _u9.search(s):return(_t0(s,d,c),a)
 return
_h4=lambda a,h,c,f,k,e=None:None if(g:=_r6(a,('10-Q',),c,_R))is None else d if(d:=_d8(f,a,h,c))else None if not(b:=_X(h,g[2],g[3]))else j if(j:=(((e or{}).get('atm')or{}).get('q')if(e or{}).get('pv')==_J else None))and j[4]==b else[g[1],i[0],i[1],'text',b]if(l:=_read(k,EDGAR+b))is not None and(i:=_i4(l))else None;_p4=('1.01','7.01','8.01');_d1=60;_k0=4;_h7=2;_j1=240;_v0=_as('\\b(?:purchase\\s+orders?|(?:new|follow[- ]on|repeat|production|volume)\\s+orders?|orders?\\s+(?:from|worth|valued|totall?ing)|order\\s+backlog|backlog|supply\\s+(?:agreements?|contracts?)|(?:was|were|been|being|has|have)\\s+awarded|contract\\s+awards?|awarded\\s+(?:a\\s+|an\\s+)?(?:\\w+\\s+){0,3}?(?:contract|order|agreement))',re.I);_q9=_as('financ|credit|\\bloans?\\b|\\bnotes?\\b|indenture|debenture|convertible|revolv|underwrit|\\boffering|prospectus|registration|\\bATM\\b|at[\\s-]the[\\s-]market|equity\\s+distribution|sales\\s+agreement|\\bleas(?:e|es|ed|ing)\\b|litigation|lawsuit|plaintiff|\\bcourt\\b|settlement|arbitration|securities\\s+purchase|stock\\s+purchase|share\\s+purchase|asset\\s+purchase|equity\\s+purchase|purchase\\s+price|repurchase|merger|acquisition|dividend|restricted\\s+stock|equity\\s+awards?|stock\\s+units?|\\bRSUs?\\b|grants?\\s+of|options?\\s+to\\s+purchase|outlook|guidance|terminat|non-binding|\\bMOU\\b|memorand|letter\\s+of\\s+intent',re.I);_r8=_as("\\b(?:from|with|by|for|to)\\s+((?:[A-Z][\\w&.'-]*\\s+){0,3}(?:Inc\\.?|Corp\\.?|Corporation|Co\\.|Company|LLC|Ltd\\.?|Limited|plc|AG|GmbH|S\\.A\\.|N\\.V\\.|B\\.V\\.|Holdings|Technologies|Systems))\\b");_t8=_as('(?:US)?\\$\\s?(\\d[\\d,]*(?:\\.\\d+)?)\\s*(million|billion)?',re.I)
def _l5(f,a=''):
 e=[]
 for b in re.split('(?<=[.;!?])\\s+(?=[A-Z\\"(])',plain(f)):
  if len(b)<=700 and _v0.search(b)and(not _q9.search(b))and(b.count('$')<=3)and(len(re.findall('[A-Za-z]{3,}',b))>=8):
   c=_usd(m[1],m[2])if(m:=_t8.search(b))else None;d=next((m[1].strip()for m in _r8.finditer(b)if a[:12].lower()not in m[1].lower()or not a),None)
   if c is not None or d is not None:e.append((b if len(b)<=_j1 else b[:_j1].rsplit(' ',1)[0]+'…',c,d[:60]if d else None))
 return e
_t1=lambda a:next((n for n in sorted(_try(lambda:[str(i.get(_K12,''))for i in json.loads(a.decode())['directory']['item']],(),(ValueError,KeyError,TypeError,UnicodeError)))if _cl('ex[-_.]?99',n,re.I)and _af('[A-Za-z0-9_.-]{1,120}\\.(?:htm|html|txt)',n)),None)
def _r5(h,y,o,B,e='',m=None):
 w=(m or{}).get('pv')==_J;t=set((m or{}).get('nx')or[])if w else set();C=[r for r in(m or{}).get('on')or[]if w and isinstance(r,list)and(len(r)==5)];v=sorted((r for r in _rows(h)if r[0]in('8-K','8-K/A')and any((i.strip()in _p4 for i in r[4].split(',')))and((x:=_q1(r[1],o))is not None)and(0<=x<=_d1)),key=lambda r:r[1],reverse=True)[:_k0];l=[];n=set()
 for k,f,b,d,_ in((k,f,b,d,_)for E,F,G,H,I in v if((k:=E),(f:=F),(b:=G),(d:=H),(_:=I),((p:=b.replace('-','')),not(p in t or not(A:=_X(y,b,d))))[-1])[-1]):
  s=[A];c=True;g=_read(B,f'{EDGAR}{y}/{p}/index.json');c=c if g is not None else False
  if g is not None and(L:=_t1(g)):s.append(f'{y}/{p}/{L}')
  for u in s:
   if(J:=_read(B,EDGAR+u))is None:c=False
   else:l.extend(([f,j,q,K,u]for j,q,K in _l5(J,e)[:_h7]))
  if not c:n.add(p)
 D=sorted((t|{r[2].replace('-','')for r in v}-n)&{a.replace('-','')for _,_,a,_,_ in _rows(h)});z=[r for r in C+l if(x:=_q1(str(r[0]),o))is not None and 0<=x<=_d1];return(sorted({(r[0],r[1]):r for r in z}.values(),key=lambda r:(r[0],r[4]),reverse=True)[:_h7],D)
def _m7(a,d,b,h,f=None,g=None,c=''):
 i,l=_r5(a,d,b,h,c,g);j={k:v for k,v in(('on',i),('nx',l),('ma',_r3(a,d,b)),('k8',_s2(a,d,b)),('kl',killers_meta(a,d,b)))if v};e=shelf_and_prospectus(a,d,b,h,g)
 if(e.get('p',[0,0,0])[2]or e.get('sh')or _d8(f,a,d,b))and(q:=_h4(a,d,b,f,h,g)):e['q']=q
 return{**j,**({'atm':e}if e else{}),**({'pv':_J}if j or e else{})}
CCY_RE=_as('^[A-Z]{3}$')
def canonical_fpi_currency(facts,ticker=None,default='USD'):
 import revenue_consensus_quarterly as m351;i=(facts or{}).get(_K27)or{};d={};f={};c={}
 for l,j in(('us-gaap',m351.TAGS['rev']),(_K95,m351.IFRS_TAGS['rev'])):
  for k in j:
   for a,g in((i.get(l)or{}).get(k)or{}).get('units',{}).items():
    if isinstance(a,str)and CCY_RE.fullmatch(a)and isinstance(g,list):
     for r in g:
      if isinstance(r,dict)and r.get(_K6)in m351.FORMS and r.get(_K8)and(_K55 in r)and(_ur(r.get('val'))is not None):e=str(r[_K8]);d.setdefault(e,set()).add(a);f[a]=f.get(a,0)+1;c[a]=max(c.get(a,''),e)
 if not f:return(default,[])
 b=max(c.values());h=f'{int(b[:4])-1}{b[4:]}'if b[:4].isdigit()else '';return(max(f,key=lambda u:(c[u]>=h,f[u],c[u],u!='USD')),['CURRENCY_MIX_QUARANTINE']if any((len(m)>1 for m in d.values()))else[])
_n1=frozenset((_U32,_K77,'openapi.twse.com.tw','www.tpex.org.tw'));TWSE_MONTHLY_URL='https://openapi.twse.com.tw/v1/opendata/t187ap05_L';TPEX_MONTHLY_URL='https://www.tpex.org.tw/openapi/v1/mopsfin_t187ap05_O';_b6=((_K95,'Revenue'),(_K95,'RevenueFromContractsWithCustomers'));_d3={'ASX':1122411,'CCJ':1009001,'NBIS':1513845,'POET':1437424,'TSM':1046179};_k9=('3006.TW','3363.TWO','3661.TW','5351.TWO','6451.TW');_k7=0.22;_l6=12000000;_c=0.0;_i1={**{n:i for i,n in enumerate(tuple('january february march april may june july august september october november december'.split()),1)},**{n:i for i,n in enumerate(tuple('jan feb mar apr may jun jul aug sep oct nov dec'.split()),1)},'sept':9};_a2={1:('01-01','03-31'),2:('04-01','06-30'),3:('07-01','09-30'),4:('10-01','12-31')};_l0={q:tuple((f'{m:02d}' for m in range(q*3-2,q*3+1)))for q in(1,2,3,4)}
def tw_issuers(root):return tuple((a:=__import__('core_primitives')).tw_symbols(root))or(_k9 if a.load(root)is None else())
def fpi_issuers(root):
 import core_primitives as active_pool,global_universe as pit_store,sec_core_b33 as sec_b33
 if(h:=active_pool.load(root))is None:return dict(_d3)
 k=set(active_pool.symbols(root));e=Path(root).resolve().parent/'Cache';g={t:c for t,c in _d3.items()if t in k};d=e/_K22/_U1;b=e/_K79
 for m in h.get(_K70,[]):
  if(j:=str(m.get(_K18)or '').upper())and j not in g and((l:=m.get(_K2))is not None)and((a:=_try(lambda c=l:int(c),None,(TypeError,ValueError)))is not None)and(f:=(_cg(d/f'CIK{a:010d}.json')or({_K2:a,_K27:i[_K27]}if b.is_dir()and(i:=pit_store.read(b,a))and isinstance(i.get(_K27),dict)else None)))and sec_b33._is_ifrs_or_fpi(f):g[j]=a
 return g
class NonUsSourceError(RuntimeError):
 def __init__(self,reason):self.reason = reason;super().__init__(reason)
_sha256=_fb;_g5=lambda b,a,cls=NonUsSourceError:_hn(b,a,cls);_x=lambda a:(lambda p:_g5(p.scheme=='https'and p.hostname in _n1 and(not(p.username or p.password))and(p.port in(None,443))and(not p.fragment),'NONUS_HOST_NOT_ALLOWED'))(urllib.parse.urlsplit(a))
def fetch_public_bytes(url,*,timeout=30):
 import sec_core_b33 as sec_b32;global _c;_x(url);d=sec_b32.declared_agent()if(urllib.parse.urlsplit(url).hostname or '').endswith('sec.gov')else 'InvestorIntelligence-T04a/1.0 (public exchange OpenAPI)'
 if(b:=(_c+_k7-time.monotonic()))>0:time.sleep(b)
 _c=time.monotonic()
 with urllib.request.build_opener(urllib.request.ProxyHandler({}),_d(_x)).open(urllib.request.Request(url,headers={'User-Agent':d,'Accept':'application/json,text/html,*/*','Accept-Encoding':'identity'},method='GET'),timeout=timeout)as a:_g5(a.getcode()==200,'NONUS_HTTP_UNEXPECTED_STATUS');c=_mu(a,_l6,err='NONUS_BODY_TOO_LARGE',exc_cls=NonUsSourceError)
 return(c,_sha256(c))
_E=lambda b,a:(f'{b:04d}-{_a2[a][0]}',f'{b:04d}-{_a2[a][1]}');_m=lambda b:None if not(a:=b.replace(',','').replace('$','').replace('NT','').replace('US','').replace('CA','').strip())or a in('-','—','–','N/A','n/a','n/m')else _ur('-'+a[1:-1].strip()if a.startswith('(')and a.endswith(')')else a,allow_str=True);_t2=lambda s:_xi(_ed(_U30,' ',s)).replace('\xa0',' ').replace('\u200b',' ');_k1=lambda a:'\n'.join((_ed('[ \\t]+',' ',b).strip()for b in _t2(_ed('(?i)</(td|th)[^>]*>',' | ',_ed('(?i)</(tr|p|div|li|h[1-6]|br)[^>]*>','\n',_ed('(?is)<(script|style)[^>]*>.*?</\\1>',' ',a)))).splitlines()if b.strip()));_f8=lambda a:[b for f in re.finditer('(?is)<table\\b[^>]*>(.*?)</table>',a)if(b:=[r for e in re.finditer('(?is)<tr\\b[^>]*>(.*?)</tr>',f.group(1))if(r:=[c for d in re.finditer('(?is)<t[dh]\\b[^>]*>(.*?)</t[dh]>',e.group(1))if(c:=_ed('\\s+',' ',_t2(d.group(1))).strip())])])]
def extract_ifrs_companyfacts(facts,source_sha256,*,report_day):
 import bottleneck_top20_v3 as rank,sec_core_b33 as sec_b33;f=(facts.get(_K27,{})if isinstance(facts,dict)else{}).get(_K95)or{};b=[];a=[]
 for _,i in _b6:
  for g in((f.get(i)or{}).get('units',{}),):
   if isinstance(g,dict):
    for d,h in g.items():
     if isinstance(d,str)and cp.CURRENCY.fullmatch(d)and isinstance(h,list):
      if d not in a:a.append(d)
      b.extend(({'tag':f'ifrs-full:{i}',_K55:s,_K8:e,_K3:r[_K3],_U0:float(r[_U0]),_U7:d,_K6:r.get(_K6),_K44:r.get('accn')}for r in rank._latest_facts(h,duration=True)if cp.canonical_day((s:=r.get(_K55)))and cp.canonical_day((e:=r.get(_K8)))and(330<=(date.fromisoformat(e)-date.fromisoformat(s)).days<=385)and(r[_U0]>0)))
 b.sort(key=lambda r:(r[_K8],r[_K3]),reverse=True);return{'primary_currency':next((c for c in a if c!='USD'),a[0]if a else None),'currencies':a,'annual_rows':b[:6],'direct_quarterly':sec_b33.derive_quarterly_revenue({_K2:facts.get(_K2),_K27:{_K95:{t:f[t]for _,t in _b6 if t in f}}},source_sha256,report_day=report_day)}
_l8=(('CAD','(?i)canadian\\s+dollars|\\bCAD\\b|C\\$'),('TWD','(?i)NT\\$|New\\s+Taiwan|\\bTWD\\b'),('EUR','(?i)\\bEUR\\b|€|\\beuros?\\b'),('GBP','(?i)\\bGBP\\b|£|pounds?\\s+sterling'),('JPY','(?i)\\bJPY\\b|¥|\\byen\\b'),('ILS','(?i)\\bILS\\b|\\bNIS\\b'),('AUD','(?i)\\bAUD\\b|A\\$'),('USD','(?i)U\\.?S\\.?\\s*dollars|\\bUSD\\b|US\\$'));_j6=lambda b:_try(lambda:date(int(m.group(3))+(2000 if len(m.group(3))==2 else 0),a,int(m.group(1))),None,ValueError)if(m:=_af('(\\d{1,2})-([A-Za-z]{3,9})-(\\d{2,4})',(d:=b.strip().replace(',',''))))and(a:=_i1.get(m.group(2).lower()))else _try(lambda:date(int(c.group(3)),a,int(c.group(2))),None,ValueError)if(c:=_af('([A-Za-z]{3,9})\\.?\\s+(\\d{1,2})\\s+(\\d{4})',d))and(a:=_i1.get(c.group(1).lower()))else None;_P=lambda a:next((f'{a.year:04d}-{s}' for s,e in _a2.values()if a.strftime('%m-%d')==e),(a-timedelta(days=90)).isoformat());_f9=lambda a,d,b,mode='p1':(1000000.0 if _cl('(?i)in\\s+millions|\\$M\\b'if mode=='p2'else '(?i)millions',a)else 1000.0 if _cl('(?i)in\\s+thousands'if mode=='p2'else '(?i)thousands',a)else 1.0,next((c for e in((a,d[:8000])if mode=='p1'else(a,))for c,f in(_l8 if mode=='p1'else(*_l8[-1:],*_l8[:-1]))if e and _cl(f,e)),b));_c6=lambda d,a:next((b for r in d if r and _af('(?i)(?:total\\s+|net\\s+)?revenues?',r[0].strip())and(len((b:=[n for c in r[1:]if(n:=_m(c))is not None]))>=a)),None)
def parse_sec_6k_exhibit(raw_bytes,*,filed,source_url,accession='',default_currency=None):
 _x(source_url);_g5(urllib.parse.urlsplit(source_url).hostname==_K77,'SEC_6K_HOST_MUST_BE_WWW_SEC_GOV');H=_sha256(raw_bytes);s=raw_bytes.decode(_K54,errors=_K65);q=_k1(s);k=_f8(s);a={};e=_ed('\\s+',' ',q);f=lambda m,o,B,g:a.__setitem__(o,{_K55:m,_K8:o,_K3:filed,_U0:float(B),_U7:g,_K44:accession,_K40:source_url,_K26:H})if _mv(B)and cp.CURRENCY.fullmatch(g or '')and all((cp.canonical_day(d)for d in(m,o,filed)))and(80<=(date.fromisoformat(o)-date.fromisoformat(m)).days<=100)and(filed>=o)else None
 if(p:=_cl('(?i)consolidated\\s+revenue\\s+of\\s+NT\\$\\s*([\\d,]+(?:\\.\\d+)?)\\s*(billion|million)',e))and(x:=_m(p.group(1)))and(O:=_cl('(?i)\\b(first|second|third|fourth)\\s+quarter\\b',e[:1500]))and(P:=_cl('\\b(20\\d{2})\\b',e[:1000])):w={'first':1,'second':2,'third':3,'fourth':4}[O.group(1).lower()];v=int(P.group(1));z=date.fromisoformat(filed);v-=w==4 and v==z.year and(z.month<=3);f(*_E(v,w),round(x*(1000000000.0 if p.group(2).lower()==_U47 else 1000000.0),2),'TWD');return sorted(a.values(),key=lambda r:r[_K8])
 if(j:=_cl('(?i)net\\s+revenues\\s+of\\s+NT\\$\\s*([\\d,]+(?:\\.\\d+)?)\\s*(million|billion)\\s+for\\s+([1-4])Q(\\d{2})',e))and(x:=_m(j.group(1))):f(*_E(2000+int(j.group(4)),int(j.group(3))),round(x*(1000000000.0 if j.group(2).lower()==_U47 else 1000000.0),2),'TWD');return sorted(a.values(),key=lambda r:r[_K8])
 for b in k:
  if 3<=len(b)<=35 and(D:=next((i for i,r in enumerate(b[:4])if len([c for c in r if _af('Q[1-4]',c.strip(),re.I)])>=4),None))is not None and(y:=[int(c)for r in b[:D+1]for c in r if _af('20\\d{2}',c.strip())]):
   u,(A,g),J,h,G=([c.upper()for c in b[D]if _af('Q[1-4]',c.strip(),re.I)],_f9(' '.join((' '.join(r)for r in b[:D+1])),q,default_currency),y[0],[],None)
   for I in u:w=int(I[1]);J-=1 if G is not None and w>G else 0;h.append((J,w));G=w
   if(l:=_c6(b[D+1:],len(h))):
    for(v,w),n in zip(h,l):f(*_E(v,w),n*A,g)
   if a:return sorted(a.values(),key=lambda r:r[_K8])
 for b in k:
  if 2<=len(b)<=40 and(t:=next(((i,E)for i,r in enumerate(b[:5])if len((E:=[d for c in r if(d:=_j6(c))]))>=4),None)):
   A,g=_f9(' '.join((' '.join(r)for r in b[:t[0]+1])),'',default_currency,mode='p2')
   if(l:=_c6(b[t[0]+1:],len(t[1]))):
    for K,n in zip(t[1],l):f(_P(K),K.isoformat(),n*A,g)
   if a:return sorted(a.values(),key=lambda r:r[_K8])
 for b in k:
  if 3<=len(b)<=40 and(M:=_cl('(?i)three\\s+months\\s+ended\\s+([A-Za-z]{3,9})\\.?\\s+(\\d{1,2})',(N:=' '.join((' '.join(r)for r in b[:6])))))and(F:=_i1.get(M.group(1).lower())):
   C,(A,g)=(next((Q[:2]for r in b[:6]if len((Q:=[int(_ed('\\D','',c))for c in r if _af('20\\d{2}\\*?',c.strip())]))>=2),[]),_f9(N,'',default_currency,mode='p3'))
   if len(C)>=2 and(l:=_c6(b,2)):
    for v,n in zip(C,l[:2]):_try(lambda v=v,n=n:(L:=date(v,F,int(M.group(2))))and f(_P(L),L.isoformat(),n*A,g),None,ValueError)
   if a:return sorted(a.values(),key=lambda r:r[_K8])
 return[]
_d7=lambda b,a=None,c=None,count=0,adr=None:{_K0:'UNAVAILABLE',_K14:b,_U48:a,_K64:c,_U82:count,_K83:None,_U83:None,**({_U84:adr}if adr else{})}
def build_basis_from_quarters(observations,*,report_day,source_label,source_url,adr_identity=None):
 b={}
 for p in observations:
  r=p;e=r.get(_K8);s=r.get(_K55);f=r.get(_K3);u=r.get('unit');v=r.get('val');n=r.get(_K26)
  if all((cp.canonical_day(d)for d in(e,s,f)))and _mv(v)and isinstance(u,str)and cp.CURRENCY.fullmatch(u)and isinstance(n,str)and cp.SHA256_RE.fullmatch(n)and(e not in b or f>=b[e][_K3]):b[e]={_K55:s,_K8:e,_K3:f,_U0:float(v),_U7:u,_K26:n,_K40:r.get(_K40)or source_url}
 if not b:return _d7('NO_QUARTERLY_OBSERVATIONS',adr=adr_identity)
 a=max(b);c=b[a][_U7];h={e:r for e,r in b.items()if r[_U7]==c};o=cp.quarters_of({e:r[_U0]for e,r in h.items()},a)
 if not o:return _d7('TOO_FEW_QUARTERS'if len(h)<cp.QUARTERS else 'GAP',a,c,len(h),adr_identity)
 k=h[a];i=cp.near_period(h,a,91);l=cp.near_period(h,a,364);j=cp.near_period(h,i[_K8],364)if i else None;m={_U48:a,'yoy':cp.yoy_ratio(k[_U0],l[_U0])if l else None,'yoy_prev':cp.yoy_ratio(i[_U0],j[_U0])if i and j else None,'revenue_quarters':o,'operands':[[{_K55:h[q[_K8]][_K55],_K8:q[_K8],_K3:h[q[_K8]][_K3],_U0:h[q[_K8]][_U0],_U7:c}]for q in o],_K26:k[_K26]};return _d7('BASIS_VALIDATION_FAILED',a,c,len(h),adr_identity)if(g:=cp.validate_basis(m,report_day))is None else _d7('STALE_ANCHOR',a,c,len(h),adr_identity)if not 0<=(report_day-date.fromisoformat(a)).days<=cp.MAX_ANCHOR_DAYS else _d7('TREND_BUILD_FAILED',a,c,len(h),adr_identity)if(t:=cp.build({'source':source_label,_K40:k[_K40],_K83:g},report_day,basis=g))is None else{_K0:'OK',_K14:None,_U48:a,_K64:c,_U82:len(h),_K26:k[_K26],'exhibit_sha256_by_quarter':{q[_K8]:h[q[_K8]][_K26]for q in o},_K83:g,_U83:t,**({_U84:adr_identity}if adr_identity else{})}
_m4=lambda a:f'{y:04d}-{m:02d}'if _af('\\d{4,5}',(s:=str(a or '').strip()))and 1990<=(y:=(int(s[:-2])+1911))<=2100 and(1<=(m:=int(s[-2:]))<=12)else None;_l4=lambda a:s.isoformat()if(s:=_q5(a))is not None else None;_o0=lambda c,a:f'{(b:=(int(c[:4])*12+int(c[5:7])-1+a))//12:04d}-{b%12+1:02d}'
def parse_tw_monthly_feed(raw_bytes,*,source_id,source_url,symbols):
 _x(source_url);t=_sha256(raw_bytes);n=json.loads(raw_bytes.decode(_U24));_g5(isinstance(n,list),'TW_FEED_SHAPE_INVALID');i={s.upper().partition('.')[0]:s.upper()for s in symbols if source_id=='TWSE'and s.upper().endswith(_U5)or(source_id=='TPEX'and s.upper().endswith(_U10))};q={}
 for r in n:
  if not(not isinstance(r,dict)or not(u:=i.get((o:=str(r.get('公司代號','')).strip())))):
   m=_m4(r.get('資料年月',''));c=_l4(r.get('出表日期',''));b=_m(str(r.get('營業收入-當月營收','')));y,x=(int(m[:4]),int(m[5:7]))if m else(0,0)
   if not(not m or not c or(not b)or(b<=0)or(c<f'{y:04d}-{x:02d}-{calendar.monthrange(y,x)[1]:02d}')):l,g,d,a=(_m(str(r.get(f,'')))for f in('營業收入-上月營收','營業收入-去年當月營收','累計營業收入-當月累計營收','累計營業收入-去年累計營收'));j=_m(str(r.get('營業收入-去年同月增減(%)','')));h=_m(str(r.get('累計營業收入-前期比較增減(%)','')));e={p:{'ym':p,_K97:round(w*1000.0,2),_K3:c,_K40:source_url,_K26:t}for p,w in((m,b),(_o0(m,-1),l),(_o0(m,-12),g))if w is not None and w>0};e[m].update({k:round(v*1000.0,2)for k,v in(('revenue_ly_twd',g),('cum_revenue_twd',d),('cum_revenue_ly_twd',a))if v and v>0});q[u]={_K18:u,_U8:o,_U25:source_id,_K40:source_url,_K26:t,_K64:'TWD',_K110:m,_K3:c,_U70:round(b*1000.0,2),'monthly_yoy':round(j/100.0,6)if j is not None else None,'ytd_revenue_twd':round(d*1000.0,2)if d and d>0 else None,'ytd_prior_revenue_twd':round(a*1000.0,2)if a and a>0 else None,'ytd_yoy':round(h/100.0,6)if h is not None else None,'months':e}
 return q
merge_monthly_history=lambda existing,fresh_months:dict(sorted({**{b:dict(a)for b,a in(existing or{}).items()},**{b:{**(existing or{}).get(b,{}),**a}for b,a in fresh_months.items()if _af(_U85,b)and(b not in(existing or{})or str(a.get(_K3,''))>=str((existing or{})[b].get(_K3,'')))}}.items()))
def aggregate_tw_monthly_to_trend_basis(symbol,monthly_rows,*,report_day,source_id,source_url,adr_identity=None):return(lambda a:(lambda b:{**(_d7('MONTHLY_HISTORY_INSUFFICIENT',b[-1][_K8]if b else None,'TWD',0,adr_identity)if len(b)<cp.QUARTERS else build_basis_from_quarters(b,report_day=report_day,source_label=f'{source_id} OpenAPI monthly revenue',source_url=source_url,adr_identity=adr_identity)),_K18:symbol.upper(),_K110:max(a)if a else None,'months_observed':len(a),'complete_quarters':len(b)})([{_K55:_E(f,g)[0],_K8:i,_K3:c,_U0:round(sum((float(a[k][_K97])for k in d)),2),_U7:'TWD',_K26:a[d[-1]][_K26],_K40:a[d[-1]].get(_K40)or source_url}for f in sorted({int(e[:4])for e in a})for g,h in _l0.items()for d in([f'{f:04d}-{m}' for m in h],)if all((k in a for k in d))and(c:=max((str(a[k][_K3])for k in d)))>=(i:=_E(f,g)[1])]))({e:dict(r)for e,r in monthly_rows.items()if _af(_U85,e)and _mv(r.get(_K97))and cp.canonical_day(r.get(_K3))and isinstance(r.get(_K26),str)and cp.SHA256_RE.fullmatch(r[_K26])})
def summarize_t04a_coverage(results_by_symbol,target_symbols):return(lambda b:(lambda g,a,f:([g.append(e)if isinstance((c:=results_by_symbol.get(e)),Mapping)and c.get(_K0)=='OK'and(c.get(_K83)is not None)else(f.__setitem__(e,str(c.get(_K14)if isinstance(c,Mapping)and c.get(_K14)else 'NO_DATA')),a.append(e)if isinstance(c,Mapping)and c.get(_K110)else None)for e in b],(n:=len(b)),(h:=len(g)),(d:=(h+len(a))),{'quarterly_covered':h,'monthly_only_covered':len(a),'any_revenue_covered':d,'total':n,'quarterly_ratio':f'{h}/{n}','any_revenue_ratio':f'{d}/{n}','missing_reasons':f})[4])([],[],{}))(sorted(set(target_symbols)))
TWSE_IS='https://openapi.twse.com.tw/v1/opendata/t187ap06_L_ci';_t7='https://openapi.twse.com.tw/v1/opendata/t187ap07_L_ci';_s6='https://openapi.twse.com.tw/v1/opendata/t187ap14_L';_t6='https://www.tpex.org.tw/openapi/v1/mopsfin_t187ap06_O_ci';_t5='https://www.tpex.org.tw/openapi/v1/mopsfin_t187ap07_O_ci';_u6=_as('^\\s*新台幣\\s*(\\d+(?:\\.\\d+)?)\\s*元\\s*$');_p7=_as('^\\d{6,7}$');_s9={1:'03-31',2:'06-30',3:'09-30',4:'12-31'};_v9=lambda a:None if isinstance(a,bool)or a is None else(float(a)if _dz(a)else None)if isinstance(a,(int,float))else None if not(s:=str(a).replace(',','').strip())or s in('-','--','N/A','n/a','—','–')else _try(lambda:v if _dz((v:=float(s)))else None,None,ValueError);_h3=lambda a:v if isinstance(a,str)and(m:=_u6.fullmatch(a))and((v:=_try(lambda:float(m.group(1)),None,ValueError))is not None)and _dz(v)and(v>0)else None;_q5,_r0=(lambda raw:_try(lambda:date(int(s[:-4])+1911,int(s[-4:-2]),int(s[-2:])),None,ValueError)if _p7.fullmatch((s:=str(raw or '').strip()))else None,lambda raw,period_end,q,today:(lambda pe:max(pe,min(a if(a:=_q5(raw))is not None and a>pe else pe+timedelta(days=90 if q==4 else 45),today)).isoformat())(date.fromisoformat(period_end)))
def _q4(r):
 try:a=int(str(r.get('年度')or r.get('Year')or '').strip());b=int(str(r.get('季別')or r.get('Season')or '').strip());return(c,b)if b in _s9 and 1990<=(c:=(a+1911 if a<1900 else a))<=2100 else None
 except(ValueError,TypeError):return
_m3=lambda r,*a:next((v*1000.0 for k in a if(v:=_v9(r.get(k)))is not None),None);_r2=lambda a:[r for r in b if isinstance(r,dict)]if isinstance((b:=_try(lambda:json.loads(a.decode(_U24)if isinstance(a,bytes)else a),None,(ValueError,UnicodeError))),list)else[]
def collect_tw_quarterly(fetch_fn,*,prev_ytd=None,tw_months=None,today=None):
 C=today or datetime.now(_eg).date();B=_qp();c={str(k):dict(v)for k,v in(prev_ytd or{}).items()if isinstance(v,dict)};g={};f={'issuers':0,_K121:0,_U86:0,_U49:0,'errors':0}
 for O,N,A in((TWSE_IS,_U5,'is'),(_t7,_U5,'bs'),(_s6,_U5,'eps'),(_t6,_U10,'is'),(_t5,_U10,'bs')):
  try:K=_r2(fetch_fn(O))
  except Exception:f['errors']+=1;continue
  for L in K:
   r=L;H=str(r.get('公司代號')or r.get('SecuritiesCompanyCode')or '').strip().upper()
   if _af('[A-Z0-9]{4,6}',H)and(Q:=_q4(r)):
    j,(D,q)=(f'{H}{N}',Q);m=g.setdefault((j,D,q),{_K8:f'{D:04d}-{_s9[q]}'});m[_K3]=max(m.get(_K3,''),_r0(r.get('出表日期')or r.get('Date'),m[_K8],q,C))
    if A in('is','eps'):
     for d,v in(('rev',_m3(r,'營業收入')),('gp',_m3(r,'營業毛利（毛損）淨額','營業毛利（毛損）')),('oi',_m3(r,'營業利益（損失）','營業利益')),('ni',_m3(r,'本期淨利（淨損）','淨利（淨損）歸屬於母公司業主','稅後淨利'))):
      if v is not None and(A=='is'or d not in m):m[d]=v
     if A=='eps'and(n:=str(r.get('普通股每股面額')or '').strip()):
      m['par_raw']=n
      if(M:=_h3(n))is not None:m['par']=M
    else:
     for d,v in(('assets',_m3(r,'資產總計','資產總額')),('eq',_m3(r,'歸屬於母公司業主之權益合計','權益總計','權益總額')),('cap',_m3(r,'股本'))):
      if v is not None:m[d]=v
 [c.__setitem__(f'{j}|{D}|Q{q}',{k:a[k]for k in('rev','gp','oi','ni',_K8,_K3)if k in a})for(j,D,q),a in g.items()if a.get('rev')is not None];h={};l=[];i=set()
 for j,D,q in sorted(g):
  a=g[j,D,q];i.add(j);x=h.setdefault(j,{});z=a[_K8];J=a[_K3];e=lambda key,E,w=None:(x.setdefault(key,[]).append({_K50:z,_K106:'TWD',_K113:{'raw':float(E)}}),l.append({_K18:j,'metric':w,_U41:z,_U42:J,_U69:B,_K33:float(E),'ccy':'TWD','tier':1,_U25:'tw-mops-openapi'})if w else None)if E is not None and _dz(E)else None
  for G,d in(('quarterlyTotalAssets','assets'),('quarterlyStockholdersEquity','eq')):e(G,a.get(d),G)
  if(y:=a.get('cap'))and y>0:
   e(_K131,y/10.0,_K131)
   if a.get('par')or not a.get('par_raw'):e('quarterlyActualShares',y/(a.get('par')or 10.0),'quarterlyActualShares')
   if a.get('par'):x.setdefault('_tw_share_meta',[]).append({_K50:z,'par_value_twd':a['par'],'raw_shares':y/a['par'],'econ_shares':y/10.0})
  if(u:=a.get('rev'))is None:continue
  if q==1:o={'rev':0.0,'gp':0.0,'oi':0.0,'ni':0.0}
  elif not isinstance((o:=c.get(f'{j}|{D}|Q{q-1}')),dict)or o.get('rev')is None:
   f[_U86]+=1
   for b,v in(('TotalRevenue',u),('GrossProfit',a.get('gp')),('OperatingIncome',a.get('oi')),('NetIncome',a.get('ni'))):e(f'ytd{b}_Q{q}',v,f'ytd{b}_Q{q}')
   x.setdefault('_diag',[]).append({_K50:z,_U8:'MISSING_PRIOR_YTD_OPERAND'});continue
  t=u-float(o['rev']);p=sum((float(P[f'{D:04d}-{3*(q-1)+k:02d}'][_K97])for k in(1,2,3)))if tw_months and isinstance((P:=tw_months.get(j)),dict)and all((isinstance((P.get(f'{D:04d}-{3*(q-1)+k:02d}')or{}).get(_K97),(int,float))for k in(1,2,3)))else None
  if t<=0 or(p and p>0 and(abs(t/p-1.0)>0.15)):f[_U49]=f[_U49]+1;x.setdefault('_diag',[]).append({_K50:z,_U8:'YTD_NON_MONOTONE_OR_RESTATED'})
  else:
   f[_K121]=f[_K121]+1;e(_K82,t,_K82)
   for I,d in(('quarterlyGrossProfit','gp'),('quarterlyOperatingIncome','oi'),('quarterlyNetIncome','ni')):
    if a.get(d)is not None and o.get(d)is not None:e(I,float(a[d])-float(o[d]),I)
   if q==4 and u>0:
    e(_K118,u,_K118)
    for F,d in(('annualGrossProfit','gp'),('annualOperatingIncome','oi'),('annualNetIncome','ni')):e(F,a.get(d),F)
 f['issuers']=len(i);return({s:{k:sorted(v,key=lambda r:r[_K50])for k,v in x.items()}for s,x in h.items()},c,l,f)
_i9='config/news-radar-v1.json';_b7='V352_NEWS_RADAR_V1';_f3=2*1024*1024;_o3='https://www.sec.gov/cgi-bin/browse-edgar?action=getcurrent&type={type}&company=&dateb=&owner=include&start={start}&count={count}&output=atom';_A='{http://www.w3.org/2005/Atom}';_v1=_as('^(?P<form>.+?) - (?P<name>.+) \\((?P<cik>\\d{10})\\) \\((?P<role>[^()]+)\\)$');_s7=_as('(?<![\\w$])\\$([A-Za-z][A-Za-z0-9.\\-]{0,7})(?![A-Za-z0-9])');_v5=_as('\\b(?i:NASDAQ|NYSE(?: American| Arca)?|NYSEARCA|NYSEAMERICAN|AMEX|CBOE|OTCMKTS|OTC)\\s*:\\s*([A-Z][A-Z0-9.\\-]{0,7})(?![A-Za-z0-9])');_v2=_as("[A-Za-z0-9&]+(?:'s)?");_t9=frozenset(tuple('inc incorporated corp corporation co company ltd limited plc llc lp holdings holding group sa nv ag'.split()));_DAY=_as('^\\d{4}-\\d{2}-\\d{2}\\.json$');_q0=frozenset('ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789-._~');_Bound=type('_Bound',(Exception,),{});load_config=lambda root:_rj(Path(root)/_i9);_v3=lambda a:_fb(a)[:12];_dt=cp.parse_utc_flex;_k4=lambda a,b:Path(a)/(_fb(b)[:32]+'.json');_m6=lambda b,e,a,d:_try(lambda:c if(f:=_n((c:=_rj(_k4(b,e))).get('at')))is not None and 0<=(d-f).total_seconds()<=a*3600.0 else None,None,(OSError,ValueError,AttributeError));_k6=lambda b,c,now,a:atomic_write_json(_k4(b,c),{'at':_iso(now),**a})
def _n6(c,d,a,f,g):
 if(e:=_m6(c,d,a,f))is not None and isinstance(e.get('body'),str):return e['body']
 b=g(d).decode(_U24,_K65);_k6(c,d,f,{'body':b});return b
def _m1(d):
 a=d.encode();b=[];i=0
 while i<len(a):
  c=a[i]
  if c==37 and i+2<len(a)and _af(b'[0-9A-Fa-f]{2}',a[i+1:i+3]):v=int(a[i+1:i+3],16);b.append(chr(v)if chr(v)in _q0 else f'%{v:02X}');i=i+3
  else:b.append(f'%{c:02X}'if c>=128 else chr(c));i=i+1
 return ''.join(b)
def _n9(n,h,q):
 c={};b=[];e=False
 for f,o,l in(t.split('#',1)[0].partition(':')for t in n.lstrip('\ufeff').splitlines()):
  if o:
   f=f.strip().lower();l=l.strip()
   if f=='user-agent':b,e=([],False)if e else(b,False);b.append(l.lower());c.setdefault(l.lower(),[])
   elif f in('allow','disallow')and b:
    e=True
    for a in b:c[a].append((f=='allow',l))
 u=h.lower();p=urllib.parse.urlparse(q);j=[a for a in c if a!='*'and a and(a in u)];m=_m1((p.path or '/')+('?'+p.query if p.query else ''));d=-1;g=True
 for k,i in((_m1(r),s)for s,r in(c.get(max(j,key=len))if j else c.get('*'))or()if r):
  if re.match(re.escape(k.removesuffix('$')).replace('\\*','.*')+('$'if k.endswith('$')else ''),m)and(len(k)>d or(len(k)==d and i)):d=len(k);g=i
 return g
_e0=lambda a,b:(u:=_n(a.get(_K111)))is not None and b<u;_m5=lambda a,c,now,cfg,b=None:a.clear()if c else(a.update(fails=int(a.get('fails',0))+1,last_error=b or _K38),a.__setitem__(_K111,_iso(now+timedelta(hours=cfg[_U50]['cooldown_hours'])))if a['fails']>=cfg[_U50][_U87]else None)and None;_t3=lambda a:(lambda w:tuple(w[:next((i for i in range(len(w)-1,-1,-1)if w[i]not in _t9),-1)+1]))(re.findall('[a-z0-9&]+',a.lower().replace("'",'')))
class Matcher:
 def __init__(self,records,cfg):
  self.drops,self.t2c,self.names,self.conf_words,a=(Counter(),{},{},frozenset(cfg['confusable_words']),frozenset(cfg['confusable_names']))
  for b in records:
   for t in b[_K15]:self.t2c[t]=b[_K2]if self.t2c.get(t,b[_K2])==b[_K2]else None
   if(c:=_t3(b[_K12]))and(not(len(c)==1 and(len(c[0])<5 or c[0]in a))):self.names.setdefault(c,set()).add(b[_K2])
  self.maxn,self.trusted=(min(4,max((len(k)for k in self.names),default=1)),set());return
 cik_of=lambda self,ticker:(lambda u:self.t2c.get(u,self.t2c.get(u.replace('.','-'))))(ticker.upper().rstrip('.'))
 def _tag(self,raw):
  if(a:=self.cik_of(raw))is not None:return a
  self.drops['AMBIGUOUS'if raw.upper().rstrip('.')in self.t2c else 'UNMAPPED']+=1;return
 def find(self,text,*,names=True):
  if((b:={c for h in(_s7,_v5)for m in h.finditer(text)if(c:=self._tag(m.group(1)))is not None}),not names)[-1]or(((e:=(b|self.trusted)),(a:=[m.group()for m in _v2.finditer(text)])),((f:=[t.lower().removesuffix("'s")for t in a]),(i:=0)),False)[-1]:return b
  while i<len(a):
   for n in range(min(self.maxn,len(a)-i),0,-1):
    d=self.names.get(tuple(f[i:i+n]));g=a[i].removesuffix("'s")
    if not(d is None or not g[0].isupper()or((f[i]in self.conf_words or len(f[i])<=3)and g!=g.upper())):
     if len(d)!=1:self.drops.update(('AMBIGUOUS',))
     elif n>1 or d<=e:b.__ior__(d)
     else:self.drops.update(('SINGLE_WORD_UNCONFIRMED',))
     i+=n-1;break
   i+=1
  return b
_v7=lambda a:cp.safe_parse_xml(a,err='RADAR_XML_DTD_REFUSED');_ct=lambda a,b:next((c.text.strip()for c in a if c.tag.rsplit('}',1)[-1]==b and c.text),'');_m9=lambda f,c,d,g,a:[h for e in _v7(f).iter(_A+'entry')if((b:=(e.findtext(_A+_U20)or '').strip()),(m:=_v1.match(b)))and((m is not None and m['role']in d)and(h:=(c,_v3((e.findtext(_A+'id')or b).split('accession-number=')[-1]),int(m[_K2]),_iso(_dt(e.findtext(_A+'updated'))or g)))or(a.update((('SEC_TITLE'if m is None else 'SEC_ROLE'),))and False))]
def parse_feed(text):return[{_U20:_ct(a,_U20),'key':_v3(e or b),'ts':_dt(d)}for a in _v7(text).iter()if(f:=a.tag.rsplit('}',1)[-1])in('item','entry')for e,b,d in((_ct(a,'link'),_ct(a,'guid'),_ct(a,'pubDate')or _ct(a,_U4))if f=='item'else(next((c.get('href','')for c in a if c.tag.rsplit('}',1)[-1]=='link'),''),_ct(a,'id'),_ct(a,'updated')or _ct(a,'published')),)]
def _o9(i,f,d,g,b,c,a):
 h=[]
 for r in parse_feed(i):
  if(l:=r['ts'])is None or g-l>timedelta(days=b):c['NO_TIME'if l is None else 'OLD_ITEM']+=1
  else:e=d.find(r[_U20].rsplit(' - ',1)[0]if a else r[_U20]);c['NO_COMPANY']=c['NO_COMPANY']+(0 if e else 1);h.extend(((f,r['key'],j,_iso(min(l,g)))for j in sorted(e)))
 return h
def _r4(f,a,b,n):
 f.mkdir(parents=True,exist_ok=True);l=a-timedelta(days=b-1);d={};j={}
 for e in(m for m in sorted(f.iterdir())if _DAY.fullmatch(m.name)and m.is_file()):
  try:
   if date.fromisoformat(e.stem)<l or((h:=_rj(e)[_K56]),d.update(h),j.update(h)if e.stem==a.isoformat()else None,False)[-1]:e.unlink();continue
  except(OSError,ValueError,KeyError):pass
 for g,i,c,o in n:
  if(k:=f'{g}|{i}|{c}')not in d:j[k]=d.setdefault(k,o)
 atomic_write_json(f/f'{a.isoformat()}.json',{_K52:_b7,'day':a.isoformat(),_K56:j});return d
def heat_rows(d,e):
 a={}
 for h,f in((h,f)for h,f in d.items()if not h.startswith('serenity|')):g,_,c=h.split('|');r=a.setdefault(int(c),{_K2:int(c),_U51:0,_K39:set(),_U52:f,_U53:f});r[_U51]+=1;r[_K39].add(g);r[_U52],r[_U53]=(min(r[_U52],f),max(r[_U53],f))
 b=sorted([{**r,'eight_k':'sec_8k'in r[_K39],_K39:sorted(r[_K39]),'n_sources':len(r[_K39]),_U27:'sec_8k'in r[_K39]or len(r[_K39])>=2}for r in a.values()],key=lambda r:(not r[_U27],-r['n_sources'],-r[_U51],r[_K2]));return(b[:e],max(0,len(b)-e))
def _p0(d,a):
 b=cp.make_https_getter(allowed_hosts=d,headers={'User-Agent':a,'Accept':'application/rss+xml, application/atom+xml, application/xml, text/xml, text/plain;q=0.5'},timeout=20.0,max_bytes=_f3,allow_redirects=True,no_proxy=False,err='RADAR_URL_REFUSED',exc_cls=ValueError)
 def c(f):
  try:return b(f)
  except ValueError as e:raise ValueError('RADAR_PAYLOAD_TOO_LARGE'if str(e)=='PAYLOAD_TOO_LARGE'else str(e))from None
 return c
_i3=lambda:(lambda a,b:lambda c:a(c)if not(p:=urlparse(c)).query and p.hostname==_K77 else b(c))(_r(),_c5(lambda p:_req(p.scheme=='https'and p.hostname==_K77 and(p.port in(None,443))and(not(p.username or p.password or p.fragment))and(p.path=='/cgi-bin/browse-edgar')and(urllib.parse.parse_qs(p.query).get(_K28)==['getcurrent']),'SEC_URL_REFUSED'),b='SEC_REDIRECT_REFUSED',d='SEC_PAYLOAD_TOO_LARGE',c=_f3,f=30.0))
def _j8(a):
 p=Path(a);ap=cp.safe_read_json(p/_K115)or{}
 return list(dict.fromkeys(str(x).strip().upper()for x in[*(r.get(_K18)for k in('global_top20','discovery_radar')for r in(ap.get(k)or())if isinstance(r,dict)),*__import__('core_primitives').symbols(p),*(r.get(_K18)for r in(ap.get('sec_core_reserve')or())if isinstance(r,dict))]if x))
def collect(root,now,*,force=False,deadline=None,clock_fn=time.monotonic,sleep_fn=time.sleep,fetch=None,sec_fetch=None,max_rps=DEFAULT_SEC_RPS,limit=None,tickers_file=None,candidates=None,config=None):
 if(((g:=Path(root).resolve()),(l:=(config or load_config(Path(root).resolve())))),not force and 'serenity'not in((load_fresh_cache(g,_K47,now,max_age_hours=l[_K7])or{_K20:{_K39:{'serenity':0}}})[_K20].get(_K39)or{}))[-1]or((W:=_b(g,g/'data'/_U3/_K47)),(m:=(W/'http')),(S:=load_fresh_cache(g,_K47,now,ignore_age=True)),(j:=dict(S[_K20].get('breakers')or{}if S and isinstance(S.get(_K20),dict)else{})),((U:=clock_fn()),(B:=Counter()),(a:={}),(V:=[]),(a5:=SecRateLimiter(max_rps=max_rps)),(sec:=sec_fetch)),((a0:=(lambda n:n if limit is None else min(n,limit))),(A:=(lambda:deadline is not None and clock_fn()>=deadline or clock_fn()-U>l['max_seconds']))),False)[-1]:return{_K1:_K47,_K0:_K25}
 def M(I):
  nonlocal sec;sec=sec or _i3();a5.acquire()
  with sec_lock.sec_fair_access(g,wait_seconds=SEC_LOCK_WAIT_SECONDS):return sec(I)
 b1=fetch or _p0(frozenset((urllib.parse.urlparse(u).hostname for f in l['rss']['feeds'].values()for u in f.get('urls')or[f.get('url','')]if u)),l['user_agent']);L={}
 def Q(I):
  h=urllib.parse.urlparse(I).hostname or ''
  if(w:=(l['rss']['min_interval_seconds']-(clock_fn()-L.get(h,-1000000000.0))))>0:sleep_fn(w)
  L[h]=clock_fn();return b1(I)
 def F(p,C,a7,Y,X):
  st=j.setdefault(p,{})
  if _e0(st,now):a[p]={_K0:'BREAKER_OPEN','until':st[_K111]};return
  s=a[p]={_K0:'OK',_K5:0,_U3:0,_U12:0,'ok':0,_K56:0};D=0;y=None
  for I,b0 in C:
   if A():s[_K14]='DEADLINE';break
   try:
    if(a1:=_m6(m,I,b0,now))is not None and isinstance(a1.get('obs'),list):x=[tuple(o)for o in a1['obs']];a2=_U3
    elif s[_K5]>=X:_vm(_Bound())
    else:s[_K5]=s[_K5]+1;x=Y(a7(I).decode(_K54,_K65));a2='net';_k6(m,I,now,{'obs':x})
   except _Bound:s[_K14]='BOUND';break
   except _ac:s[_K14],s[_K5]=('SEC_BUSY',s[_K5]-1);break
   except Exception as P:
    s[_U12],D,y=(s[_U12]+1,D+1,type(P).__name__)
    if D>=l[_U50][_U87]:s[_K14]='RUN_FAIL_LIMIT';break
    continue
   s[_U3 if a2==_U3 else 'ok']+=1;D=0;s[_K56]+=len(x);V.extend(x)
  if s['ok']+s[_U12]:_m5(st,s['ok']>0,now,l,y)
  s[_K0]=_K38 if s[_U12]and(not(s['ok']or s[_U3]))else _K43 if s[_U12]else 'OK'
  if y:s[_U18]=y
 E=Path(tickers_file)if tickers_file else companyfacts_cache_dir(g)/_K98;_try(lambda:None if E.is_file()and 0<=(now-datetime.fromtimestamp(E.stat().st_mtime,_eg)).total_seconds()<86400 else(parse_sec_universe((a8:=M(SEC_TICKERS_EXCHANGE_URL))),atomic_write_bytes(E,a8)),exc=Exception);d=_try(lambda:Matcher(parse_sec_universe(E.read_bytes()),l)if E.is_file()else None,None,(OSError,ValueError,KeyError));G=l['sec'];J=l['sec'][_U88]
 for p,e in G['feeds'].items():
  if not e[_U28]:a[p]={_K0:'OFF',_K14:'DISABLED'}
  else:C=[(_o3.format(type=urllib.parse.quote(t),start=i*G['feed_count'],count=G['feed_count']),e[_U29])for t in e['types']for i in range(e['pages'])];F(p,C,M,lambda b,k=p,f=e:_m9(b,k,f['roles'],now,B),min(J,a0(len(C))));J=max(0,J-a[p].get(_K5,0))
 K={};ua=l['user_agent']
 def N(I):
  O=urllib.parse.urlparse(I).hostname or ''
  def a6(u):
   try:return Q(u)
   except urllib.error.HTTPError as P:
    if 400<=P.code<500:return b'User-agent: *\nDisallow: /\n'if P.code in(401,403)else b''
    raise
  return _n9(K.setdefault(O,_n6(m,f'https://{O}/robots.txt',l['rss']['robots_ttl_hours'],now,a6)if O not in K else K[O]),ua,I)
 H=candidates if candidates is not None else([s for s in _j8(g)if d.cik_of(s)is not None]if d is not None else[s for s in _j8(g)if'.'not in s])
 if d is not None:d.trusted={c for c in map(d.cik_of,H)if c is not None}
 for p,e in l['rss']['feeds'].items():
  if(not e[_U28]or d is None or _e0(j.get(p,{}),now)or A())or((C:=([(e['url'].format(q=urllib.parse.quote_plus(q+' when:2d')),e[_U29])for q in e['queries'].values()]+[(e['url'].format(q=urllib.parse.quote_plus(f'"{s}" stock when:2d')),e['candidate_ttl_hours'])for s in H]if e['kind']=='google_query'else[(e['url'].format(s=urllib.parse.quote(s)),e[_U29])for s in H]if e['kind']==_K18 else[(u,e[_U29])for u in e['urls']])),False)[-1]:a[p]={_K0:'BREAKER_OPEN','until':j[p][_K111]}if e[_U28]and d is not None and _e0(j.get(p,{}),now)else{_K0:'OFF',_K14:'DISABLED'if not e[_U28]else 'NO_TICKER_MAP'if d is None else 'DEADLINE'};continue
  try:z=[(u,t)for u,t in C if N(u)]
  except Exception as P:a[p]={_K0:'OFF',_K14:'ROBOTS_UNREADABLE',_U18:type(P).__name__};continue
  if not z:a[p]={_K0:'OFF',_K14:'ROBOTS_DISALLOWED'}
  else:
   F(p,z,Q,lambda b,k=p,f=e:_o9(b,f['group'],d,now,l['item_max_age_days'],B,k=='google_news'),a0(e[_U88]))
   if len(z)<len(C):a[p]['robots_disallowed']=len(C)-len(z)
 if d is not None:B.update(d.drops)
 for a4 in m.glob('*.json')if m.is_dir()else():
  if now.timestamp()-a4.stat().st_mtime>2*86400:a4.unlink()
 T,Z=heat_rows(_r4(W/'heat',now.date(),l[_K101],V),l['heat_rows_max']);R={_K52:_b7,'asof':_iso(now),_K101:l[_K101],'heat':T,'heat_truncated':Z,_K39:a,'breakers':{k:v for k,v in j.items()if v},_U89:dict(sorted(B.items()))};write_stamped_cache(g,_K47,R,now=now,max_age_hours=_a[_K47][_K4]);a3=[v for v in a.values()if v[_K0]in('OK',_K43)];return{_K1:_K47,_K0:'OK'if a3 else 'DEGRADED','heat_rows':len(T),_U27:sum((r[_U27]for r in T)),'new_observations':len(V),_K5:sum((v.get(_K5,0)for v in a.values())),_K39:{k:v[_K0]+(':'+v[_K14]if v.get(_K14)else '')for k,v in a.items()},_U89:dict(sorted(B.items()))}
if __name__=='__main__':raise SystemExit(main())
