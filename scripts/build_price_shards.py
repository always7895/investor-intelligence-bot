#!/usr/bin/env python3
_K0,_K1,_K2,_K3,_K4,_K5,_K6,_K7,_K8,_K9,_K10,_K11,_K12,_K13,_K14,_K15,_K16,_K17,_K18,_K19,_K20,_K21,_K22,_K23,_K24,_K25,_K26,_K27,_K28,_K29,_K30,_K31,_K32,_K33,_K34,_K35,_K36,_K37,_K38,_K39,_K40,_K41,_K42,_K43,_K44,_K45,_K46,_K47,_K48,_K49,_K50,_K51,_K52,_K53,_K54='rows','EUROPE','date','generated_at','sources','cagr_2y','outlier_note','ret_6m','symbol','usd_per_unit','source','price_state','status','shards','splits','schema','market','QUOTED','regular_way_start','ret_2y','reason','currency','source_url','retrieved_at','PENDING','event_date','max_drawdown_12m','long_term_basis','complete','FETCH_FAILED','suspect_split','asOfDate','reportedValue','nasdaq-us-screener','twse-day-all','related_entity','market_cap_usd','history_start','common_shares','drawdown_start','benchmarks','denominator','yahoo-daily-close','NO_TERMINAL_FORM','tpex-daily-close','euronext-equities','lse-main-market','skipped_optional_feeds','history_request_start','YAHOO_CHART_EMPTY','https://query1.finance.yahoo.com/','https://query2.finance.yahoo.com/','OUTLIER_MOVE_GT_60PCT_NO_SPLIT','nasdaq-stockholm-first-north','company_tickers_exchange.json'
import sys as _sys_p,pathlib as _pl_p;_sd_p=str(_pl_p.Path(__file__).resolve().parent);_sd_p in _sys_p.path or _sys_p.path.insert(0,_sd_p);import argparse,csv,http.client,io,json,math,os,re,sqlite3,ssl,statistics,sys,time,urllib.error,urllib.parse,urllib.request,xml.etree.ElementTree as ET;from collections import Counter;from datetime import date,datetime,timedelta,timezone;from pathlib import Path;from typing import Mapping;import core_primitives as cp,public_options_provider_gate as price_gate;from core_primitives import LSE_API,LSE_COMPONENT,atomic_write_bytes,finite_float,lse_rows,opener_for,parse_utc_iso,sha256_hex;ROOT=Path(__file__).resolve().parents[1];_5,_ac,_fc,_fl,_hm,_hn,_ho,_jo=(cp.pos_float,timezone.utc,math.isfinite,re.fullmatch,cp.parse_iso_day,cp.try_do,cp.parse_utc_iso,cp.sha256_hex);OUTPUT=Path(__file__).resolve().parents[1]/'data/cache/price_shards_latest.json';_d5=Path(__file__).resolve().parents[1]/'data/cache/identity_shards_latest.json';_d0='https://finance.yahoo.com/';_J={'JAPAN':{'TSE':'T'},'KOREA':{'KRX':'KS','KOSDAQ':'KQ'},'UK':{'LSE':'L'},'HK':{'HKEX':'HK'},'CANADA':{'TSX':'TO','TSXV':'V'},_K1:{'SIX':'SW','NASDAQ COPENHAGEN':'CO','NASDAQ HELSINKI':'HE','OSLO BORS':'OL','EURONEXT OSLO':'OL','GPW':'WA','BME':'MC','EURONEXT LISBON':'LS','EURONEXT DUBLIN':'IR','WBAG':'VI','XETRA':'DE'}};_XM={x:m for m,v in _J.items()for x in v};_a5={'JAPAN':2000,'KOREA':1200,'UK':300,'HK':1500,'CANADA':1000,_K1:800};_R=40;_c9={'JAPAN':'JPY','KOREA':'KRW','UK':'GBX','HK':'HKD','CANADA':'CAD'};_M=timedelta(days=5);SCHEMA='v213-price-shard-v1';_a0='Mozilla/5.0 (Windows NT 10.0; Win64; x64) InvestorIntelligence public price directory';FEEDS={_K33:('US','https://api.nasdaq.com/api/screener/stocks?tableonly=true&download=true'),_K34:('TAIWAN','https://openapi.twse.com.tw/v1/exchangeReport/STOCK_DAY_ALL'),_K44:('TAIWAN','https://www.tpex.org.tw/openapi/v1/tpex_mainboard_daily_close_quotes'),'nasdaq-stockholm-main':('SWEDEN','https://api.nasdaq.com/api/nordic/screener/shares?category=MAIN_MARKET&tableonly=false&market=STO'),_K53:('SWEDEN','https://api.nasdaq.com/api/nordic/screener/shares?category=FIRST_NORTH&tableonly=false&market=STO'),_K45:(_K1,'https://live.euronext.com/en/pd_es/data/stocks/download?mics=dm_all_stock&initialLetter=&fe_type=csv&fe_decimal_separator=.&fe_date_format=d%2Fm%2FY'),_K46:('UK','https://api.londonstockexchange.com/api/v1/components/refresh#markets=MAINMARKET'),'lse-aim':('UK','https://api.londonstockexchange.com/api/v1/components/refresh#markets=AIM')};_c0='https://api.nasdaq.com/api/screener/stocks?tableonly=true&limit=1';OPTIONAL_FEEDS={_K46,'lse-aim'};MINIMUM_ROWS={_K33:3000,_K34:800,_K44:600,'nasdaq-stockholm-main':250,_K53:150,_K45:800,_K46:800,'lse-aim':400};_y={'Euronext Paris':'EURONEXT PARIS','Euronext Growth Paris':'EURONEXT PARIS','Euronext Amsterdam':'EURONEXT AMSTERDAM','Euronext Brussels':'EURONEXT BRUSSELS','Euronext Growth Brussels':'EURONEXT BRUSSELS','Euronext Milan':'BORSA ITALIANA','Euronext Growth Milan':'BORSA ITALIANA','Euronext Lisbon':'EURONEXT LISBON','Euronext Growth Lisbon':'EURONEXT LISBON','Euronext Dublin':'EURONEXT DUBLIN','Euronext Growth Dublin':'EURONEXT DUBLIN','Oslo Børs':'EURONEXT OSLO','Euronext Growth Oslo':'EURONEXT OSLO'};_d6={m:i for i,m in enumerate(tuple('Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec'.split()),1)};PriceShardError=type('PriceShardError',(RuntimeError,),{});_try=cp.try_call;_req=cp.req;_rj=cp.rjson;_jd=cp.compact_json;write_cache_atomic=lambda path,doc:cp.atomic_write_bytes(path,_jd(doc).encode(),fsync_dir=False);lse_post=lambda url:cp.lse_post(url,_a0)
def http_get(url):
 if url.startswith(LSE_API):return lse_post(url)
 for a in range(3):
  try:
   with opener_for(url)(urllib.request.Request(url,headers={'User-Agent':_a0,'Accept':'application/json, text/csv, */*'}),timeout=120)as r:return r.read()
  except http.client.IncompleteRead as b:
   if a!=2:time.sleep(3)
   else:raise b
number=lambda value:finite_float(str(value if value is not None else '').replace('$','').replace(',','').replace('%','').strip(),allow_str=True);_e1=lambda v:f'{int(m.group(1))+1911:04d}-{m.group(2)}-{m.group(3)}'if(m:=_fl('(\\d{2,3})(\\d{2})(\\d{2})',str(v or '').strip()))else None;_X=lambda b,a:None if b is None or a is None or b-a<=0 else round(a/(b-a)*100,3);_T=lambda a:f'{m.group(3)}-{_d6[m.group(1)]:02d}-{int(m.group(2)):02d}'if(m:=re.search('([A-Z][a-z]{2})\\s+(\\d{1,2}),\\s+(\\d{4})',str(a or '')))and m.group(1)in _d6 else None
def parse_feed(feed,raw,retrieved,asof_hint=None):
 if feed==_K33:b=json.loads(raw.decode())['data'];g=_T(b.get('asOf')or b.get('asof')or '')or asof_hint;return{f:[d,number(r.get('pctchange')),g,'USD']for r in b[_K0]if(f:=str(r.get(_K8)or '').strip().upper().replace('/','.').replace('^','-'))and(d:=number(r.get('lastsale')))and(d>0)}
 if feed in(_K34,_K44):l,j=('Code','ClosingPrice')if feed==_K34 else('SecuritiesCompanyCode','Close');return{str(r[l]).strip():[a,_X(a,number(r.get('Change'))),_e1(r.get('Date')),'TWD']for r in json.loads(raw.decode())if r.get(l)and(a:=number(r.get(j)))and(a>0)}
 if feed.startswith(('nasdaq-stockholm','lse-')):k,n,j,h,m,c,i=(json.loads(raw.decode())['data']['instrumentListing'][_K0],_K8,'lastSalePrice','percentageChange','assetClass','SHARES','SEK')if feed.startswith('nasdaq-stockholm')else(lse_rows(raw),'tidm','lastprice','percentualchange','category','EQUITY','GBX');return{f:[d,number(r.get(h)),None,str(r.get(_K21)or i)]for r in k if(f:=str(r.get(n)or '').strip().upper())and(d:=number(r.get(j)))and(d>0)and(str(r.get(m)or c).upper()==c)}
 return{f'{_y[r[3]]}|{r[2].strip().upper()}':[d,None,f'{e.group(3)}-{e.group(2)}-{e.group(1)}'if(e:=_fl('(\\d{2})/(\\d{2})/(\\d{4})',r[14].strip()[:10]))else None,r[4].strip()or 'EUR']for r in csv.reader(io.StringIO(raw.decode('utf-8-sig','replace')),delimiter=';')if len(r)>=15 and r[3]in _y and r[2].strip()and(d:=(number(r[13])or number(r[8])))and(d>0)}if feed==_K45 else{}
YAHOO_STATE=ROOT/'data'/'cache'/'yahoo_rate_state.json';_RL=re.compile('RateLimit|Too Many Requests|429');_YB=(15,45,120);_ys=lambda p:_try(lambda:json.loads(p.read_text('utf-8')),{})or{}
def yahoo_cooldown(now=None,path=None):return max(0.0,float(_ys(path or YAHOO_STATE).get('until')or 0)-(time.time()if now is None else now))
def yahoo_mark(hit,now=None,path=None):
 p=path or YAHOO_STATE;t=time.time()if now is None else now;o=_ys(p);n=int(o.get('strikes')or 0)+1 if hit else 0
 if not(hit or o.get('strikes')or o.get('until')):return 0
 _try(lambda:(p.parent.mkdir(parents=True,exist_ok=True),atomic_write_bytes(p,json.dumps({'until':t+_YB[min(n,3)-1]if n else 0,'strikes':n}).encode(),fsync_dir=False)));return n
def _cap(s,keep,limit=245000):
 # shortcut: rows carry no liquidity, so non-priority rows go oldest quote first; rank by ADV once rows carry it
 r=s[_K0];x=sorted((k for k in r if k.rpartition('|')[2]not in keep),key=lambda k:(str(r[k][2]if isinstance(r[k],list)and len(r[k])>2 else ''),k))
 while x and(z:=len(_jd(s).encode()))>limit:n=max(50,(z-limit)//64);[r.pop(k,None)for k in x[:n]];x=x[n:]
 return s
def _carry(s,p):
 f=p.get(_K4)or[];m={}
 for k,v in(p.get(_K0)or{}).items():
  if k not in s[_K0]and isinstance(v,list)and v and type(v[-1])is int and 0<=v[-1]<len(f):
   if v[-1]not in m:m[v[-1]]=len(s[_K4]);s[_K4].append({**f[v[-1]],'partial_carry':True})
   s[_K0][k]=[*v[:-1],m[v[-1]]]
 return s
def build(fetch=http_get,now=None):
 now=now or datetime.now(_ac);f=now.strftime('%Y-%m-%dT%H:%M:%SZ');e={};c=[];b=[]
 for a,(i,m)in FEEDS.items():
  h=b if a in OPTIONAL_FEEDS else c
  try:l=fetch(m);j=_try(lambda:_T(json.loads(fetch(_c0).decode())['data'].get('asof')or ''))if a==_K33 else None;d=parse_feed(a,l,f,j)
  except Exception as n:h.append(f'{a}:{type(n).__name__}');continue
  if len(d)<MINIMUM_ROWS[a]:h.append(f'{a}:TOO_SMALL:{len(d)}')
  else:
   g=e.setdefault(i,{_K15:SCHEMA,_K16:i,_K3:f,_K4:[],_K0:{}});o=len(g[_K4]);g[_K4].append({'id':a,'url':m,_K23:f,'sha256':sha256_hex(l),_K0:len(d)})
   for k,r in d.items():g[_K0].setdefault(k,[*r,o])
 _req(e,'PRICE_FEEDS_ALL_FAILED '+','.join([*c,*b]),PriceShardError);return{_K15:SCHEMA,_K3:f,'failed':c,_K47:b,_K13:e}
def yahoo_symbols(identity=_d5):
 d={m:{}for m in _J};a={}
 for g in _rj(identity)['symbol_shards'].values():
  for r in g[_K0]:a.setdefault((r[1],r[0]),[]).append(r)
 for(c,e),f in a.items():
  if(m:=_XM.get(c))and len({r[2]for r in f})==1 and all(r[6]=='COMMON_STOCK' for r in f):d[m][(e if m in('JAPAN','KOREA','UK')else e.replace('.','-').replace(' ','-'))+'.'+_J[m][c]]=(f'{c}|{e}'if m==_K1 else e,f[0][7]if m in('HK',_K1)else _c9[m])
 return d
def yahoo_shard(market,symbols,now,download=None):
 if(r:=download is None):download=__import__('yfinance').download
 g=now.strftime('%Y-%m-%dT%H:%M:%SZ');a={};e=sorted(symbols,key=lambda y:(y.endswith('.DE'),y));L=[];H=__import__('logging').Handler();H.emit=lambda z:L.append(z.getMessage());r and __import__('logging').getLogger('yfinance').addHandler(H)
 for c in(e[i:i+_R]for i in range(0,len(e),_R)):
  if r and yahoo_cooldown()>0:break
  L.clear()
  try:d=download(c,period='7d',interval='1d',group_by='column',threads=2,progress=False,auto_adjust=False)['Close']
  except Exception as z:d=None;L.append(repr(z))
  if r and((rl:=any(_RL.search(z)for z in L))or not getattr(d,'empty',True)):yahoo_mark(rl)
  for y in c if d is not None else():
   if y in getattr(d,'columns',[])and not(s:=d[y].dropna()).empty and(h:=float(s.iloc[-1]))>0:f=float(s.iloc[-2])if len(s)>1 else None;k,j=symbols[y];a[k]=[round(h,4),round((h/f-1)*100,3)if f else None,str(s.index[-1].date()),j,0]
 r and __import__('logging').getLogger('yfinance').removeHandler(H)
 return{_K15:SCHEMA,_K16:market,_K3:g,_K4:[{'id':_K42,'url':_d0,_K23:g,'sha256':sha256_hex(json.dumps(a,sort_keys=True)),_K0:len(a)}],_K0:a}if len(a)>=_a5[market]else None
def _eu_merge(t,y,yr,limit=245000):
 t[_K0]={**{k:v for k,v in t[_K0].items()if k.split('|')[0]not in _J[_K1]},**yr};t[_K4]=[*(s for s in t[_K4]if s.get('id')!=_K42),y];x=[k for k in yr][::-1]
 while x and len(_jd(t).encode())>limit:
  for k in x[:100]:t[_K0].pop(k,None)
  x=x[100:]
 return t
def main(argv=None):
 p=argparse.ArgumentParser(description=__doc__,formatter_class=argparse.RawDescriptionHelpFormatter)
 for k,t,d in(('--output',Path,OUTPUT),('--if-older-than-hours',float,0.0),('--yahoo-every-hours',float,20.0)):p.add_argument(k,type=t,default=d)
 c=p.parse_args(argv);g=datetime.now(_ac);h=lambda d:(g-parse_utc_iso(d[_K3])).total_seconds()/3600;e=_try(lambda:_rj(c.output));i=_try(lambda:h(e))if e is not None else None
 if i is not None and i<c.if_older_than_hours:print(json.dumps({_K12:'SKIPPED_FRESH','age_hours':round(i,1)}));return 0
 try:a=build(now=g)
 except PriceShardError as n:print(json.dumps({_K12:'FAILED','error':str(n)}));return 1
 q=(e or{}).get(_K13)or{};ys=_try(yahoo_symbols)or{}
 for f,l in ys.items():
  if f!=_K1 and not f in a[_K13]and(not((j:=_try(lambda m=f:h(q.get(m))))is not None and j<c.yahoo_every_hours)):
   if(o:=yahoo_shard(f,l,g)):a[_K13][f]=o
   else:a['failed'].append(f'yahoo-{f.lower()}:TOO_SMALL')
 for x in[*a['failed'],*a[_K47]]:
  if(m:=FEEDS.get(x.split(':',1)[0],(None,))[0])in a[_K13]and isinstance(q.get(m),dict)and _try(lambda m=m:g-parse_utc_iso(q[m][_K3])<=_M,False):_carry(a[_K13][m],q[m])
 for m,s in q.items():
  if _try(lambda s=s:g-parse_utc_iso(s[_K3])<=_M,False):a[_K13].setdefault(m,s)
 if ys.get(_K1):
  y=next((s for s in(q.get(_K1)or{}).get(_K4)or()if s.get('id')==_K42),None);yr={k:v for k,v in((q.get(_K1)or{}).get(_K0)or{}).items()if k.split('|')[0]in _J[_K1]}
  if not(y and yr and _try(lambda:h({_K3:y[_K23]})<c.yahoo_every_hours,False)):
   if(o:=yahoo_shard(_K1,ys[_K1],g)):y,yr=o[_K4][0],o[_K0]
   else:a['failed'].append('yahoo-europe:TOO_SMALL')
  if y and yr:a[_K13][_K1]=_eu_merge(a[_K13].get(_K1)or{_K15:SCHEMA,_K16:_K1,_K3:y[_K23],_K4:[],_K0:{}},y,yr)
 K=_try(lambda:{y.rsplit('.',1)[0]if symbol_market_currency(y)[0]!='US'else y for y in[*_a7(ROOT),*(v for k,o in load_adr_map().items()for v in(k,*o.get('all_listings',())))]},set())
 for o in a[_K13].values():_cap(o,K)
 if(b:=max((len(_jd(o).encode())for o in a[_K13].values())))>1900000:print(json.dumps({_K12:'FAILED','error':f'PRICE_SHARD_TOO_LARGE {b}'}));return 1
 write_cache_atomic(c.output,a);print(json.dumps({_K12:'OK','markets':{m:len(s[_K0])for m,s in a[_K13].items()},'failed':a['failed'],_K47:a[_K47],'largest_shard_bytes':b}));return 0 if not a['failed']else 2
_e5=ROOT/'config'/'listing-lineage-v1.json';KINDS=('SPINOFF','RESUMPTION','IPO','NEW_EQUITY');_d4=('kind',_K25,_K18,_K35);_U=('kind',_K25,_K18);_r=60;_x=7;_L=365;_D=730;_b9=4;_e2=re.compile('^[A-Z0-9][A-Z0-9.\\-]{0,11}$');_g=_hm;_l=cp.finite_float;_e4=lambda v,b,a:v if isinstance(v,str)and b<=len(v.strip())<=a else None
def _b4(d):
 if not isinstance(d,dict)or d.get('kind')not in KINDS or(l:=_g(d.get(_K25)))is None or((h:=_g(d.get(_K18)))is None)or(not timedelta(0)<=h-l<=timedelta(days=_r))or((g:=d.get(_K35)),g is not None if d['kind']=='IPO'else not isinstance(g,dict)or not _e4(g.get('name'),1,80)or((i:=g.get(_K8))is not None and(not(isinstance(i,str)and _e2.match(i)))))[-1]:return
 f=None if d['kind']=='IPO'else{'name':g['name'].strip(),_K8:i}
 if not isinstance((a:=d.get(_K4)),list)or not 1<=len(a)<=_b9 or any((not isinstance(s,dict)or not(isinstance((j:=s.get('url')),str)and j.startswith('https://')and(len(j)<=400))or _g(s.get('published_at'))is None or(not _e4(s.get('evidence'),10,400))or(not isinstance((k:=s.get('claims')),list))or(not k)or any((c not in _d4 for c in k))for s in a)):return
 b=[{'url':s['url'],'published_at':s['published_at'],'claims':sorted(set(s['claims']),key=_d4.index),'evidence':s['evidence'].strip()}for s in a];e={c for s in a for c in s['claims']};return None if not set(_U)<=e or(f is not None and _K35 not in e)else{'kind':d['kind'],_K25:d[_K25],_K18:d[_K18],_K35:f,_K4:b}
def load(path=None):return(lambda a:(_req(a.get('schema_version')==1 and isinstance(a.get('listings'),dict),'LISTING_LINEAGE_SCHEMA'),{b:d if(d:=_b4(c))is not None else(_ for _ in()).throw(ValueError(f'LISTING_LINEAGE_RECORD {b}'))for b,c in a['listings'].items()})[1])(_rj(path or _e5))
request_start=lambda asof,years=3:_hn(lambda:asof.replace(year=asof.year-years),lambda:asof.replace(year=asof.year-years,day=28),ValueError);_d1=lambda a,b,days:_try(lambda:_l((b/a)**(365.25/days)-1),exc=(OverflowError,ZeroDivisionError))if _fc(a)and _fc(b)and(a>0)and(b>0)and(days>=_L)else None;_d2=lambda a,requested_from:(lambda f,w:f is not None and w is not None and((f-w).days>_x))(_g(a),_g(requested_from))
def long_term_returns(bars,lineage,requested_from):
 f=sorted(((d,float(c))for d,c in bars if isinstance(c,(int,float))and _fc(float(c))and(float(c)>0)));h=_g(lineage[_K18])if lineage else None;a=[(d,c)for d,c in f if h is None or d>=h];g={_K37:str(f[0][0])if f else None,_K48:str(requested_from),'lineage':lineage or{'kind':'UNKNOWN'},_K7:None,'ret_1y':None,_K5:None,'cagr_listed':None,'cagr_listed_start':None,'cagr_listed_span_days':None,_K27:'UNAVAILABLE','history_truncated':_d2(str(f[0][0])if f else None,str(requested_from))}
 if not a:return g
 b=a[0][0];e=a[-1][0];i=a[-1][1];g.update(asof=str(e),price=i)
 for n,j in((_K7,182),('ret_1y',365),(_K19,_D)):g[n]=_try(lambda:_l(i/l-1),exc=(OverflowError,ZeroDivisionError))if(l:=next((c for d,c in reversed(a)if d<=e-timedelta(days=j)),None))and(e-b).days>=j-5 else None
 k=g.pop(_K19);g[_K5]=_try(lambda:_l((1+k)**0.5-1),exc=(OverflowError,ZeroDivisionError))if k is not None and k>-1 else None
 if g[_K5]is not None:g[_K27]='TWO_YEAR'
 else:h is not None and b==h and((o:=_d1(a[0][1],i,(m:=(e-b).days)))is not None)and g.update(cagr_listed=o,cagr_listed_start=str(b),cagr_listed_span_days=m,long_term_basis='SINCE_REGULAR_WAY')
 return g
BASES_Q=tuple('TotalRevenue OperatingRevenue CostOfRevenue GrossProfit NetIncome OperatingIncome PretaxIncome FreeCashFlow OperatingCashFlow CapitalExpenditure EBITDA TotalDebt CashAndCashEquivalents CashCashEquivalentsAndShortTermInvestments StockholdersEquity AccountsReceivable OrdinarySharesNumber Inventory CurrentDeferredRevenue DeferredRevenue TotalAssets CurrentDebt LongTermDebt InterestExpense InterestIncomeNonOperating InterestIncome StockBasedCompensation RepurchaseOfCapitalStock CashDividendsPaid Goodwill OtherIntangibleAssets RepaymentOfCapitalLeaseObligations FinanceLeasePrincipalPayments'.split());BASES_A=BASES_Q;TYPES=tuple(('quarterly'+b for b in BASES_Q))+tuple(('annual'+b for b in BASES_A))+tuple((p+b for b in('NonCurrentDeferredRevenue','NetIncomeContinuousOperations','NetIncomeDiscontinuousOperations','CashFlowFromContinuingOperatingActivities','IssuanceOfCapitalStock')for p in('quarterly','annual')))+tuple(('trailing'+b for b in('TotalRevenue','OperatingRevenue','GrossProfit','OperatingIncome','NetIncome','OperatingCashFlow','FreeCashFlow')));URL='https://query1.finance.yahoo.com/ws/fundamentals-timeseries/v1/finance/timeseries/{symbol}?symbol={symbol}&type={types}&period1={p1}&period2={p2}&merge=false';NON_SEC_SUFFIXES=tuple((s for s,m in cp.markets_registry().items()if m['non_sec']));url_for,url_windows_for=(lambda symbol,p1,p2:URL.format(symbol=urllib.parse.quote(symbol,safe=''),types=','.join(TYPES),p1=p1,p2=p2),lambda symbol,now_ts:(url_for(symbol,now_ts-8*365*86400,now_ts-487*86400),url_for(symbol,now_ts-4*365*86400,now_ts)))
def parse(raw):
 a={}
 for e in json.loads(raw.decode())['timeseries']['result']or[]:
  for b in TYPES:
   if(c:=[{_K31:i[_K31],'currencyCode':i.get('currencyCode'),_K32:{'raw':float(i[_K32]['raw'])}}for i in e.get(b)or[]if i and isinstance((i.get(_K32)or{}).get('raw'),(int,float))and(not isinstance(i[_K32]['raw'],bool))]):a[b]=sorted(c,key=lambda r:r[_K31])
 for d,s in(('quarterlyTotalRevenue','quarterlyOperatingRevenue'),('annualTotalRevenue','annualOperatingRevenue')):
  if not a.get(d)and a.get(s):a[d]=a[s]
 _req(any((r[_K32]['raw']>0 for k in('quarterlyTotalRevenue','annualTotalRevenue','trailingOperatingRevenue','trailingTotalRevenue')for r in a.get(k,[]))),'NO_REVENUE_ROWS');return a
def merge_series(old,new,max_quarters=20,max_annuals=8):return{b:[a[d]for d in sorted(a)[-(max_quarters if b.startswith('quarterly')else max_annuals):]]for b in sorted(set((old or{}).keys())|set(new.keys()))if(a:={str(r[_K31]):r for g in((old or{}).get(b)or(),new.get(b)or())for r in g if isinstance(r,dict)and r.get(_K31)})}
_a8=ROOT/'config'/'option-adr-map-v1.json';_O=ROOT/'data'/'cache'/'v21'/_K54;_a3=ROOT/'data'/'cache'/'v3'/'companyfacts';_w='v346-prices-fx-v1';SHARD_SCHEMA='v213-price-shard-v1';PROVIDER_ID='yahoo_finance_daily_prices';_q='Yahoo Finance adjusted daily close (unofficial)';T05_USER_AGENT='InvestorIntelligence/12.0.0 (+public-research)';YAHOO_USER_AGENT='Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36';_ua_for_url=lambda url:YAHOO_USER_AGENT if(urllib.parse.urlsplit(str(url)).hostname or '').lower().endswith('.yahoo.com')else T05_USER_AGENT;BENCHMARKS=('QQQ','SOXX');TARGET_CURRENCIES=tuple('TWD KRW JPY EUR SEK CAD GBP HKD AUD CHF INR SGD DKK NOK ISK CNY BRL NZD MXN ZAR ILS MYR IDR THB PLN SAR'.split());_h='https://www.ecb.europa.eu/stats/eurofxref/eurofxref-daily.xml';_b0='http://www.ecb.int/vocabulary/2002-08-01/eurofxref';_z='https://query1.finance.yahoo.com/v8/finance/chart/{symbol}?period1={period1}&period2={period2}&interval=1d&events=div%2Csplits';_b1='https://query1.finance.yahoo.com/v8/finance/chart/{pair}?range=5d&interval=1d';_n=0.55;_b8=3;_j=(1.0,2.0);_i=0.6;_B=100000;MAX_CACHE_AGE=timedelta(days=4);COMPATIBLE_PRICE_MARKETS=tuple('US TAIWAN SWEDEN EUROPE JAPAN KOREA UK HK CANADA'.split());SUFFIX_MARKET_CURRENCY={s:(m.get('price_market',m[_K16]),m.get('quote_ccy')or m['ccy'])for s,m in cp.markets_registry().items()};SHARES_TAGS=(('dei','EntityCommonStockSharesOutstanding',_K38),('us-gaap','CommonStockSharesOutstanding',_K38),('ifrs-full','NumberOfSharesIssued',_K38),('us-gaap','WeightedAverageNumberOfDilutedSharesOutstanding','diluted_weighted_average'));_a4=(2,3,4,5,10);_e0=lambda:cp.utc_now(floor_sec=True);_iso=cp.utc_iso;_K=_jo;_a1=lambda e,d,n:None if len((f:=[c for c in e[-(n+1):]]))<n+1 or any((not(isinstance(c,(int,float))and(not isinstance(c,bool))and(c>0))for c in f))else round(statistics.stdev([math.log(b/a)for a,b in zip(f,f[1:])])*math.sqrt(d)*100.0,1);SUBUNIT_CCY={'GBX':'GBP','ZAC':'ZAR','ILA':'ILS'}
def normalize_quote_currency(raw,fallback='USD'):return 'GBX'if(s:=str(raw if raw is not None and str(raw).strip()else fallback).strip())in('GBp','GBx','GBX')else s.upper()
def symbol_market_currency(symbol):return SUFFIX_MARKET_CURRENCY.get('.'+a.rsplit('.',1)[1],('US','USD'))if '.'in(a:=symbol.strip().upper())else('US','USD')
def _a7(b):a=__import__('core_primitives');return a.price_target_symbols(b)
def load_adr_map(path=_a8):
 c={}
 for a,b in sorted((_rj(path).get('listings')or{}).items()):
  if(e:=str(b['adr']).strip().upper())and(d:=_5(b['ratio']))is not None:c[e]={'listing':a,'ratio':d,'name_zh':b.get('name_zh'),'all_listings':[*c.get(e,{}).get('all_listings',[]),a]}
 return c
class RateLimiter:
 def __init__(self,min_interval=_n,*,monotonic_fn=time.monotonic,sleep_fn=time.sleep):self.min_interval,self._monotonic,self._sleep,self._last=(max(0.0,float(min_interval)),monotonic_fn,sleep_fn,None)
 def wait(self):a=self._monotonic();self._last=(self._sleep(b),self._monotonic())[1]if self._last is not None and(b:=(self.min_interval-(a-self._last)))>0 else a;return
def default_http_fetch(url,*,timeout=30.0):
 with urllib.request.urlopen(((b:=ssl.create_default_context()),_try(lambda:b.load_verify_locations(cafile=__import__('certifi').where()),None,ImportError),urllib.request.Request(url,headers={'User-Agent':_ua_for_url(url),'Accept':'application/json, application/xml, text/xml, */*'}))[-1],timeout=timeout,context=b)as a:return(a.read(),a.headers.get('Content-Type','application/octet-stream'))
_yahoo_failover_url=lambda url,attempt:url if attempt<=0 or attempt%2==0 else url.replace(_K50,_K51,1)if url.startswith(_K50)else url.replace(_K51,_K50,1)if url.startswith(_K51)else url
def _m(i,d,h,*,c=_b8,e=time.sleep):
 b=None
 for f in(a for a in range(max(1,c))if(a and e(_j[min(a-1,len(_j)-1)]),h.wait())):
  try:return d(_yahoo_failover_url(i,f))
  except urllib.error.HTTPError as g:b=g;g.code in(400,401,403,404,410)and(_ for _ in()).throw(g)
  except(urllib.error.URLError,TimeoutError,http.client.HTTPException,OSError)as g:b=g
 assert b is not None;raise b
def _I(f):_req('<!DOCTYPE'not in(d:=f.decode()).upper()and '<!ENTITY'not in d.upper(),'ECB_XML_DTD_FORBIDDEN');_req((a:=next((i for i in ET.fromstring(d).iter(f'{{{_b0}}}Cube')if i.attrib.get('time')),None))is not None,'ECB_XML_DATE_MISSING');b=str(a.attrib['time']).strip();date.fromisoformat(b);c={'EUR':1.0,**{e:g for h in a if _fl('[A-Z]{3}',(e:=h.attrib.get(_K21,'').strip().upper()))and(g:=_5(h.attrib.get('rate','').strip(),allow_str=True))}};_req('USD'in c,'ECB_XML_USD_MISSING');return(b,c)
def sync_fx_to_pit_store(fx_doc,*,pit_conn=None,db_path=None):
 if not isinstance((d:=(((fx_doc.get('fx')if isinstance(fx_doc.get('fx'),Mapping)else fx_doc)or{}).get('rates')if isinstance(fx_doc,Mapping)else None)),Mapping)or(pit_conn is None and db_path is None)or(not(e:=[{'ccy':str(c).upper(),'rate_date':a['as_of'],_K9:a[_K9],'source_id':str(a.get(_K10)or 't05_fx')}for c,a in d.items()if isinstance(a,Mapping)and cp.canonical_day(a.get('as_of'))and(_5(a.get(_K9))is not None)])):return 0
 import global_universe as gps;b=pit_conn if pit_conn is not None else gps.connect(db_path)
 try:return gps.upsert_fx_daily(b,e)
 finally:pit_conn is None and gps.close_safely(b)
def _W(*,t,j,n,g=TARGET_CURRENCIES,l=time.sleep,k=None):
 i=_iso(t);d={'USD':{_K9:1.0,'as_of':t.date().isoformat(),_K10:'identity',_K22:None}};h={};e=None;f=None;b={};a=None
 try:
  a,b=_I(_m(_h,j,n,e=l)[0])
  if e is None and 'USD'in b:e=b['USD'];f=a;d['EUR']={_K9:round(e,8),'as_of':a,_K10:'eu_ecb_eurofxref_daily',_K22:_h}
 except Exception as r:h['ecb_daily_xml']=type(r).__name__
 _5(e)and b and(o:=_5(b.get('USD',e)))and[d.__setitem__(m,{_K9:o/u,'as_of':a or f,_K10:'eu_ecb_fx_reference_cross',_K22:_h})for m in sorted(set(g)|set(b))if m not in d and(u:=_5(b.get(m)))]
 for m in(c for c in g if c not in d):
  try:
   q=f'{m}USD=X'
   if(p:=_s(_m(_b1.format(pair=urllib.parse.quote(q,safe='')),j,n,e=l)[0])['bars']):d[m]={_K9:round(p[-1][1],10),'as_of':p[-1][0].isoformat(),_K10:'yahoo_fx_fallback_unofficial',_K22:f'https://finance.yahoo.com/quote/{q}'}
   else:h[m]='YAHOO_FX_EMPTY'
  except Exception as r:h[m]=type(r).__name__
 s={'base':'USD',_K3:i,'ecb_as_of':f or a,'rates':d,'errors':h}
 if k is not None:sync_fx_to_pit_store(s,pit_conn=k)
 return s
def _s(m):
 e=(json.loads(m.decode()).get('chart')or{}).get('result')or[];_req(e and isinstance(e[0],dict),_K49);h=e[0];f=h.get('timestamp')or[];l=h.get('indicators')or{};b=(l.get('adjclose')or[{}])[0].get('adjclose');a=(l.get('quote')or[{}])[0].get('close');_req(b is not None,'ADJUSTED_HISTORY_UNAVAILABLE');_req(len(f)==len(b)and len(f)<=4096,'MARKET_HISTORY_BOUND');g={};c=0
 for i,n in enumerate(f):
  if(j:=(_5(b[i])if type(n)is int else None))is None:c=c+1
  else:g.__setitem__(datetime.fromtimestamp(n,_ac).date(),(j,_5(a[i])if isinstance(a,list)and i<len(a)else None))
 return{'meta':h.get('meta')or{},'bars':[(d,v[0],v[1])for d,v in sorted(g.items())],_K14:{datetime.fromtimestamp(k[_K2],_ac).date():{_K2:datetime.fromtimestamp(k[_K2],_ac).date().isoformat(),'numerator':k.get('numerator'),_K41:k.get(_K41),'splitRatio':k.get('splitRatio')}for k in(((h.get('events')or{}).get(_K14)or{}).values()if isinstance((h.get('events')or{}).get(_K14),dict)else[])if isinstance(k,dict)and type(k.get(_K2))is int},'missing_bars':c}
_td=lambda a,b:sum((1 for i in range(1,abs((b-a).days)+1)if(min(a,b)+timedelta(days=i)).weekday()<5));_d9=lambda r,a:(lambda n,d:bool(n and d)and any((abs(r/x-1.0)<=0.05 for x in(n/d,d/n))))(_5(a.get('numerator')),_5(a.get(_K41)));_S=lambda r:any((abs(r/k-1.0)<=0.03 or abs(r*k-1.0)<=0.03 for k in _a4))
def _E(g,j,b,d=False):
 f=[];a=[];m=lambda l,h,v,w,k:{_K20:l,_K2:h.isoformat(),'adj_move_pct':round(v*100.0,2),'raw_move_pct':round(w*100.0,2),'split_event':k}
 for i in range(1,len(g)):
  (_,o,q),(h,n,p)=(g[i-1],g[i]);c=abs(n/o-1.0);e=abs(p/q-1.0)if q and p else abs(n/o-1.0);k=next((s for u,s in j.items()if _td(h,u)<=2),None);r=_S(n/o)
  if(c>b or(k and(_S(n/o)or _d9(n/o,k))))and(k or not d):return(m('SPLIT_UNADJUSTED_OUTLIER'if k else _K52,h,c,e,k),f,a)
  if d and r and(not k):f.append({_K2:h.isoformat(),'move_pct':round((p/q-1.0 if e>=c and q and p else n/o-1.0)*100.0,2),_K30:True});continue
  if max(c,e)<=b:continue
  if e>b and c<=b and k:a.append(k);continue
  if not d:return(m(_K52,h,c,e,None),f,a)
  f.append({_K2:h.isoformat(),'move_pct':round((p/q-1.0 if e>=c and q and p else n/o-1.0)*100.0,2)})
 if g:t={s[_K2]for s in a};a+=[k for u,k in sorted(j.items())if g[0][0]<=u<=g[-1][0]and k[_K2]not in t]
 return(None,f,a)
_P=lambda c,b,a=_i:(lambda q,_,v:(q,v))(*_E(c,b,a));assess_outliers=lambda bars,splits,threshold=_i:_E(bars,splits,threshold,True)
def _jump_sy(info,jumps):
 if not isinstance(info,Mapping):return None
 sy0=_l(info.get('shares_yoy'));ok0=info.get('shares_continuous')is True or(sy0 is not None and-0.25<=sy0<=0.35)
 if not jumps:return(sy0 if sy0 is not None else 0.0)if ok0 else None
 ss=info.get('shares_series');sr=sorted((d,v)for r in(ss if isinstance(ss,list)else())if isinstance(r,(list,tuple))and len(r)==2 and(d:=_hm(r[0]))is not None and(v:=_5(r[1])))
 if not sr and ok0 and(d0:=_hm(info.get('shares_prior_asof')))is not None and(d1:=_hm(info.get('asof')))is not None and d0<d1:sr=[(d0,1.0),(d1,1.0+(0.0 if sy0 is None else sy0))]
 if not sr:return None
 ws=0.0
 for j in jumps:
  if not isinstance(j,Mapping)or(jd:=_hm(j.get(_K2)))is None:return None
  b0,a0=max(((d,v)for d,v in sr if d<jd and(jd-d).days<=460),default=None),min(((d,v)for d,v in sr if d>=jd and(d-jd).days<=460),default=None)
  if b0 is None or a0 is None or(a0[0]-b0[0]).days>460 or not-0.25<=(r0:=a0[1]/b0[1]-1.0)<=0.35:return None
  if abs(r0)>abs(ws):ws=r0
 return ws
def adjudicate_price_jumps(root,symbol,bars,splits,jumps,shares_info=None):
 if not jumps:return(False,[],'NO_JUMPS')
 if(sy:=_jump_sy(shares_info,jumps))is None:return(False,list(jumps),'SUSPECT_SPLIT_OR_DISCONTINUOUS_SHARES')
 cj=[{k:v for k,v in j.items()if k!=_K30}for j in jumps]
 if abs(sy)<=0.2 or not any(j.get(_K30)for j in jumps):return(True,cj,'SHARES_CONTINUOUS_VERIFIED')
 c=max(jumps,key=lambda j:str(j[_K2]));r=cp.system_one_decide({_K8:str(symbol or '').upper(),'bars':len(bars or()),_K14:len(splits or{}),'shares_yoy':round(sy,6),'jump':c},{'v':{'type':'choice','question':'Genuine fundamental repricing or 3:2 split with buyback?','criteria':{'GENUINE':'Genuine price move with continuous shares.','QUARANTINE':'Unrecorded split or distribution.'}}},root=root,cross_check=True,fallback={'v':{'type':'choice','choice':'GENUINE','probabilities':{'GENUINE':1.0,'QUARANTINE':0.0},'confidence':1.0}})
 a=(r.get('answers')or{}).get('v')or{};ok=r.get(_K12)!='OK'or not(a.get('choice')=='QUARANTINE'and(_l(a.get('confidence'))or 0.0)>=0.75)
 return(ok,cj if ok else list(jumps),'SHARES_CONTINUOUS_VERIFIED'if ok else'QUARANTINED_WINDOW')
def mask_jump_windows(metrics,jumps,*,shares_continuous=False):
 a=dict(metrics)
 if not jumps:return a
 c=max(jumps,key=lambda j:str(j[_K2]))
 if shares_continuous:
  a[_K6]=f"含 {c['date']} 單日 {c['move_pct']:+.0f}%{(f' 等 {len(jumps)} 次跳動'if len(jumps)>1 else '')}，股數連續已查核";return a
 b=[str(j[_K2])for j in jumps];had_c2=a.get(_K5)is not None;r2_0=_l(a.get(_K19))
 for k in(_K7,'ret_1y',_K19):
  if(e:=a.get(k+'_start'))is not None and any((e<=d for d in b)):a.update({k:None})
 a[_K5]=None if a.get(_K19)is None else a.get(_K5);a[_K26]=None if a.get(_K39)is not None and any((a[_K39]<=d for d in b))else a.get(_K26)
 if a.get(_K5)is None and(had_c2 or((d1:=_hm(a.get('asof')))is not None and(d0:=_hm(a.get(_K37)))is not None and(d1-d0).days>=725 and(r2_0 is None or r2_0>-1.0))):
  rr=dict(a.get('return_reasons')or{});rr[_K5]='DISTRIBUTION_IN_WINDOW';a['return_reasons']=rr
 a[_K6]=f"含 {c['date']} 單日 {c['move_pct']:+.0f}%{(f' 等 {len(jumps)} 次跳動'if len(jumps)>1 else '')}，已查核"+('（疑似未還原分割，無分割事件佐證）'if c.get(_K30)else '');return a
def _a(n,*,h=None,g=None):
 b=[(d,a)for d,a,_ in n];r={'asof':None,'price':None,'previous_close':None,'change_pct':None,_K7:None,'ret_6m_start':None,'ret_1y':None,'ret_1y_start':None,_K19:None,'ret_2y_start':None,_K5:None,_K26:None,_K39:None,_K27:'UNAVAILABLE'}
 if not b:return r
 e,f=b[-1];u=long_term_returns(b,h,g or request_start(e,years=3));E=_g(h[_K18])if h else None
 if not(q:=[(d,c)for d,c in b if E is None or d>=E]):return r
 def j(days):return w[-1]if(w:=[(d,c)for d,c in q if d<=e-timedelta(days=days)])and(e-q[0][0]).days>=days-5 else None
 z=j(182);m=j(365);t=j(730);D,y,s=(_l(f/a[1]-1.0)if a else None for a in(z,m,t));p=_l((1.0+s)**0.5-1.0)if s is not None and s>-1.0 else None;o=None;i=None
 if m and 360<=(e-m[0]).days<=370:
  i=m[0].isoformat();l=0.0;k=0.0
  for d,c in(x for x in q if x[0]>=m[0]):l=max(l,c);k=min(k,(c-l)/l)if l>0 else k
  o=round(k,6)
 A=n[-1][2];C=n[-2][2]if len(n)>=2 else None;B=A if A is not None else f;v=C if A is not None and C is not None else b[-2][1]if len(b)>=2 else None;return{'asof':e.isoformat(),'price':round(B,6),'adjusted_close':round(f,6),'previous_close':round(v,6)if v is not None else None,'change_pct':round((B/v-1.0)*100.0,3)if v and v>0 else None,_K7:round(D,6)if D is not None else None,'ret_6m_start':z[0].isoformat()if z else None,'ret_1y':round(y,6)if y is not None else None,'ret_1y_start':m[0].isoformat()if m else None,_K19:round(s,6)if s is not None else None,'ret_2y_start':t[0].isoformat()if t else None,_K5:round(p,6)if p is not None else None,_K26:o,_K39:i,_K27:u[_K27],_K37:u[_K37],_K48:u[_K48]}
def extract_sec_dei_shares(facts):
 if not isinstance((b:=facts.get('facts')),Mapping):return None
 for f,e,c in SHARES_TAGS:
  pts={}
  for r in((b.get(f)or{}).get(e)or{}).get('units',{}).get('shares')or[]:
   if isinstance(r,Mapping)and(h:=_5(r.get('val')))and cp.canonical_day((g:=str(r.get('end')or '')))and cp.canonical_day((d:=str(r.get('filed')or ''))):
    if g not in pts or(d,h)>pts[g]:pts[g]=(d,h)
  if pts:
   g0=max(pts);d0,h0=pts[g0];dt0=date.fromisoformat(g0);pri=min(((abs((dt0-date.fromisoformat(gp)).days-365),gp,vp)for gp,(_,vp)in pts.items()if 270<=(dt0-date.fromisoformat(gp)).days<=460 and vp>0),default=None)
   sy=round(h0/pri[2]-1.0,6)if pri else None;ss=[[g,vp]for g,(_,vp)in sorted(pts.items())[-24:]]
   return{'shares':h0,'asof':g0,'filed':d0,'tag':f'{f}:{e}','basis':c,_K10:'SEC_EDGAR_DEI','shares_series':ss,**({'shares_prior_asof':pri[1],'shares_prior':pri[2],'shares_yoy':sy,'shares_continuous':-0.25<=sy<=0.35}if pri and sy is not None else{})}
 return None
def _C(e,*,a=_O,b=_a3,root=None):
 rt=Path(root)if root is not None else a.parents[3]if len(a.parents)>=4 else ROOT;ca=rt.resolve().parent/'Cache';d={}
 for tp in(a,ca/'sec_companyfacts/company_tickers_exchange.json',ca/'sec_companyfacts/company_tickers.json'):
  if tp.is_file():
   for c0,t0,_,_ in _try(lambda p=tp:cp.iter_sec_tickers(_rj(p)),(),(OSError,ValueError,KeyError,TypeError)):d.setdefault(t0.upper(),c0)
 su=cp.safe_read_json(rt/'data/cache/sec_universe/latest.json',{})
 for k,v in(((su.get('payload')if isinstance(su,Mapping)and isinstance(su.get('payload'),Mapping)else su).get('records')if isinstance(su,Mapping)else None)or{}).items():
  if isinstance(v,Mapping)and v.get('t')and str(k).isdigit():d.setdefault(str(v['t']).upper(),int(k))
 if not d:return{}
 out,pd={},ca/'sec_pit'
 for sym in e:
  if(c:=d.get(u:=str(sym or '').upper()))is None:continue
  doc=next((x for fp in(b/f'CIK{c:010d}.json',ca/'sec_companyfacts/ciks'/f'CIK{c:010d}.json')if fp.is_file()and isinstance(x:=cp.safe_read_json(fp),Mapping)),None)
  if doc is None and pd.is_dir()and isinstance(rc:=_try(lambda c=c:pit_store.read(pd,c),None,Exception),Mapping)and isinstance(rc.get('facts'),Mapping):doc={'cik':c,'facts':rc['facts']}
  if isinstance(doc,Mapping)and(g:=_try(lambda d0=doc:extract_sec_dei_shares(d0),None,Exception)):out[u]=g
 return out
def compute_market_cap(price_local,fx_usd_per_unit,shares_info,*,adr_ratio=None):
 if price_local is None or(a:=(_5(shares_info.get('shares'))if shares_info else None))is None:return{'market_cap_local':None,_K36:None,'shares':None,'effective_shares':None,'shares_source':None,'adr_ratio':adr_ratio}
 c=str(shares_info.get('basis')or _K38);d=a/adr_ratio if adr_ratio is not None and adr_ratio>0 and(adr_ratio!=1.0)and(c!='ads')else a;b=round(price_local*d,2);return{'market_cap_local':b,_K36:round(b*fx_usd_per_unit,2)if _5(fx_usd_per_unit)else None,'shares':a,'effective_shares':d,'shares_asof':shares_info.get('asof'),'shares_basis':c,'shares_source':shares_info.get(_K10)or shares_info.get('tag'),'adr_ratio':adr_ratio}
def _tw_alt(l,Y,f,G,e):a,_,b=l.rpartition('.');n=f'{a}.{"TW"if b=="TWO"else "TWO"}';return _try(lambda:r if(r:=(lambda W:(W,_s(W)))(_m(Y.replace(urllib.parse.quote(l,safe=''),urllib.parse.quote(n,safe=''),1),f,G,e=e)[0]))[1]['bars']else None)
def _pit_fb(root,l,ccy,asof_iso):
 db=Path(root)/'data/cache/global_pit.sqlite'
 if not db.is_file():return None
 def _go():
  con=pit_store.connect(db,readonly=True);Q='SELECT trade_date,adj_close,close,ccy FROM prices_daily WHERE symbol=? AND trade_date<=? ORDER BY trade_date'
  try:
   rows=con.execute(Q,(l,asof_iso)).fetchall()
   if not rows and l.endswith(('.TW','.TWO')):
    a,_,b=l.rpartition('.');rows=con.execute(Q,(f'{a}.{"TWO"if b=="TW"else"TW"}',asof_iso)).fetchall()
   bs=[(date.fromisoformat(d),float(ac if ac is not None else cl),float(cl if cl is not None else ac))for d,ac,cl,_ in rows if(ac or cl)and(ac or cl)>0]
   return(b'PIT_FALLBACK',{'bars':bs,'splits':{},'meta':{_K21:rows[-1][3]or ccy},'missing_bars':0})if bs else None
  finally:con.close()
 return _try(_go)
def collect_prices_fx(*,now=None,symbols=None,fetch_fn=default_http_fetch,shares_map=None,lineage_map=None,adr_map=None,min_interval=_n,monotonic_fn=time.monotonic,sleep_fn=time.sleep,root=ROOT,pit_conn=None,deadline=None):
 i=(now or _e0()).astimezone(_ac).replace(microsecond=0);_req(price_gate.price_provider_admitted(PROVIDER_ID,root,today=i.date()),'YAHOO_PRICES_PROVIDER_NOT_ADMITTED',price_gate.PublicPricesProviderError);G=RateLimiter(min_interval,monotonic_fn=monotonic_fn,sleep_fn=sleep_fn);y=list(symbols)if symbols is not None else _a7(root);T=dict(adr_map)if adr_map is not None else load_adr_map(root/'config'/'option-adr-map-v1.json');lineage_map=_try(lambda:load(root/'config'/'listing-lineage-v1.json'),{})if lineage_map is None else lineage_map;u=_C(y,a=root/'data'/'cache'/'v21'/_K54,b=root/'data'/'cache'/'v3'/'companyfacts',root=root)
 if shares_map:u.update({k.upper():dict(v)for k,v in shares_map.items()})
 C=_W(t=i,j=fetch_fn,n=G,l=sleep_fn,k=pit_conn)
 if pit_conn is None and Path(root).resolve()!=ROOT.resolve()and(O:=(Path(root)/'data'/'cache'/'global_pit.sqlite')).is_file():sync_fx_to_pit_store(C,db_path=O)
 z=C['rates'];h=request_start(i.date(),years=3);p2=int(i.timestamp());p1=int(datetime(h.year,h.month,h.day,tzinfo=_ac).timestamp());q=lambda l,K,B,st,Z,**Q:{_K8:l,_K16:K,_K21:B,_K11:'NO_QUOTE',_K12:st,_K20:Z,_K10:_q,_K22:f'https://finance.yahoo.com/quote/{l}',**Q}
 yp=Path(root)/'data/cache/yahoo_rate_state.json';yl=fetch_fn is default_http_fetch;ad=i.date().isoformat()
 def x(l):
  K,F=symbol_market_currency(l);Y=_z.format(symbol=urllib.parse.quote(l,safe=''),period1=p1,period2=p2);cd=yl and yahoo_cooldown(path=yp)>0
  try:_req(not cd,'YAHOO_COOLDOWN');W,_=_m(Y,fetch_fn,G,e=sleep_fn);w=_s(W);yl and yahoo_mark(False,path=yp)
  except Exception as X:
   yl and getattr(X,'code',0)==429 and yahoo_mark(True,path=yp)
   V=(_tw_alt(l,Y,fetch_fn,G,sleep_fn)if K=='TAIWAN'and not cd else None)or(_pit_fb(root,l,F,ad)if yl else None)
   if not V:return q(l,K,F,_K29,type(X).__name__)
   W,w=V
  if not w['bars']:
   V=(_tw_alt(l,Y,fetch_fn,G,sleep_fn)if K=='TAIWAN'and not cd else None)or(_pit_fb(root,l,F,ad)if yl else None)
   if V:W,w=V
  p=w['bars'];B=normalize_quote_currency(w['meta'].get(_K21),F)
  if not p:return q(l,K,B,'EMPTY_HISTORY','NO_BARS')
  g,A=_P(p,w[_K14]);m=[];e=None
  if g is None or g[_K20]==_K52:
   g,m,A=assess_outliers(p,w[_K14])
   if g is None and m and(m[-1][_K2]==p[-1][0].isoformat()):e=m.pop();p=p[:-1]
  if g is not None:return q(l,K,B,'QUARANTINED',g[_K20],quarantine=g)
  sc_ok,m,_=adjudicate_price_jumps(root,l,p,w[_K14],m,u.get(l))if m else(False,[],'NO_JUMPS')
  f=mask_jump_windows(_a(p,h=lineage_map.get(l),g=h),m,shares_continuous=sc_ok)if m else _a(p,h=lineage_map.get(l),g=h);f[_K6]=(f.get(_K6,'')+'；'if m else '')+f"最新報價跳動未確認（{e['date']} 單日 {e['move_pct']:+.0f}%，沿用前一日收盤）"if e else f.get(_K6);not e and _K6 in f and(f[_K6]is None)and f.pop(_K6,None)
  if f['asof']is None or f['price']is None:return q(l,K,B,'NO_ELIGIBLE_BARS','NO_ELIGIBLE_BARS')
  L=z.get(SUBUNIT_CCY.get(B,B));D=L[_K9]if L else None;M=(round(D*0.01,10)if B in SUBUNIT_CCY else D)if D is not None else None;o=T.get(l);V=compute_market_cap(f['price'],M,u.get(l),adr_ratio=o['ratio']if o else None);return{_K8:l,_K16:K,_K21:B,_K11:_K17,_K12:'OK',_K10:_q,_K22:f'https://finance.yahoo.com/quote/{l}','source_sha256':_K(W),_K23:_iso(i),'bar_count':len(p),'missing_bars':w['missing_bars'],_K14:A,**({'outlier_jumps':m+([e]if e else[])}if m or e else{}),**({'hv30':hv}if not any((j[_K2]>=p[max(0,len(p)-22)][0].isoformat()for j in m))and(hv:=_a1([a for _,a,_ in p],252,21))is not None else{}),**f,'fx_usd_per_unit':M,'closes_w':[[d.isoformat(),round(a,4)]for d,a,_ in p[::-1][:5*156:5][::-1]],'fx_source':L[_K10]if L else None,'price_usd':round(f['price']*M,6)if M is not None else None,**V,**({'adr_underlying':o['listing'],'adr_name_zh':o.get('name_zh')}if o else{})}
 t={P:x(P)for P in BENCHMARKS if deadline is None or monotonic_fn()<deadline};I=tuple('source source_url asof ret_6m ret_6m_start ret_1y ret_2y cagr_2y max_drawdown_12m drawdown_start'.split());c={};s=[]
 for l in y:
  if deadline is not None and monotonic_fn()>=deadline:R,J=symbol_market_currency(l);c[l]=q(l,R,J,'SKIPPED_DEADLINE','DEADLINE_EXCEEDED')
  else:
   E=x(l)
   if E[_K11]==_K17:
    E[_K40]={n:{k:P[k]for k in I}for n in BENCHMARKS if(P:=(t.get(n)or{})).get(_K11)==_K17}
    for S,U in(('relative_qqq_6m','QQQ'),('relative_soxx_6m','SOXX')):P=E[_K40].get(U);E[S]=round(E[_K7]-P[_K7],6)if E.get(_K7)is not None and P and(P.get(_K7)is not None)else None
   else:E.get(_K12)=='QUARANTINED'and s.append({_K8:l,**E['quarantine']})
   c[l]=E
 N=sum((1 for r in c.values()if r[_K11]==_K17));H=sum((1 for r in c.values()if r.get(_K12)=='SKIPPED_DEADLINE'));return{_K15:_w,_K3:_iso(i),'age_stamp_epoch':int(i.timestamp()),'provider_id':PROVIDER_ID,'rights_status':price_gate.OPERATOR_ACCEPTED_STATUS,'audience':'all_friends','fx':C,_K40:t,'symbols':c,'quarantined':s,'summary':{'total_symbols':len(c),'quoted':N,'no_quote':len(c)-N,'quarantined':len(s),'skipped_deadline':H,'benchmarks_quoted':sum((1 for b in t.values()if b[_K11]==_K17)),'fx_currencies':sorted(z),'market_cap_populated':sum((1 for r in c.values()if r.get(_K36)is not None))}}
_a6=tuple('price_usd market_cap_usd ret_6m ret_6m_start ret_1y ret_2y cagr_2y max_drawdown_12m drawdown_start relative_qqq_6m relative_soxx_6m adr_ratio'.split());_b2=('price_usd',_K36,_K7,'ret_1y',_K5,_K26);_V=lambda a,minimal=False:{_K11:'NO_QUOTE',_K20:a.get(_K20)or a.get(_K12)or 'NO_QUOTE'}if a.get(_K11)!=_K17 else{_K11:_K17,**{k:a.get(k)for k in(_b2 if minimal else _a6)},**({_K6:a[_K6]}if a.get(_K6)else{})}
def build_sealed_price_shards(cache_doc,now,*,max_bytes=_B,include_extended_markets=False):
 if cache_doc.get(_K15)!=_w or(s:=_ho(str(cache_doc.get(_K3)or ''),strict_z=True))is None or(not timedelta(minutes=-5)<=now.astimezone(_ac)-s<=MAX_CACHE_AGE):return({},{_K20:'SCHEMA_INVALID'if cache_doc.get(_K15)!=_w else 'TIMESTAMP_INVALID'if _ho(str(cache_doc.get(_K3)or ''),strict_z=True)is None else 'CACHE_STALE'})
 a={}
 for t,j in sorted((cache_doc.get('symbols')or{}).items()):a.setdefault(str(j.get(_K16)or symbol_market_currency(t)[0]).upper(),[]).append(j)
 for _,j in sorted((cache_doc.get(_K40)or{}).items()):a.setdefault('US',[]).append(j)
 e=set(COMPATIBLE_PRICE_MARKETS);b={};d=[];n=[];p={c:f.get(_K9)for c,f in sorted(((cache_doc.get('fx')or{}).get('rates')or{}).items())if isinstance(f,Mapping)and f.get(_K9)is not None}
 for g,o in sorted(a.items()):
  if not include_extended_markets and g not in e:d.append(g);continue
  h={str(r[_K8]).upper():[r['price'],r.get('change_pct'),r.get('asof'),r.get(_K21),0]for r in o if r.get(_K11)==_K17 and r.get('price')is not None};l={_K15:SHARD_SCHEMA,_K16:g,_K3:str(cache_doc[_K3]),'rights_status':price_gate.OPERATOR_ACCEPTED_STATUS,'audience':'all_friends',_K4:[{'id':_K42,'url':'https://query1.finance.yahoo.com/v8/finance/chart/',_K23:str(cache_doc[_K3]),'sha256':_K(_jd(h).encode()),_K0:len(h)}],_K0:h}
  if(i:=next((q for m in('full','minimal','rows_only')if len((q:=_jd(dict(l)if m=='rows_only'else{**l,'fx_usd_per_unit':p,'metrics':{str(r[_K8]).upper():_V(r,minimal=m=='minimal')for r in o}})).encode())<=max_bytes),None))is None:n.append(g)
  else:b[f'v213:prices:v1:{g}']=i
 return(b,{'shard_count':len(b),'shard_bytes':{k:len(v.encode())for k,v in b.items()},'incompatible_markets':d,'oversized_markets':n})
_G=1.0;_b=500000.0;_d8=60;_e=20;_c4=10;HISTORY_YEARS=3;REBUILD_MAX_SECONDS=900.0;TOP_N=200;_d7={'0.3M':300000.0,'0.5M':_b,'1M':1000000.0};_c3=frozenset(('DEFM14A','PREM14A','DEFM14C','SC TO-T','SC 14D9'));_a9=frozenset('25 25-NSE 15-12B 15F-12B 15F-12G 15F-15D'.split());_b7=re.compile('merger agreement|agreement and plan of merger|(?:scheme|plan) of arrangement|recommended (?:cash )?(?:offer|acquisition)|tender offer|to be acquired|business combination agreement',re.I);_b6=frozenset(('15-12G','15-15D'));_A=frozenset(('25','25-NSE','15-12B','15F-12B'));LIVE_OTC='LIVE_OTC';_N=3;_v=7200;_TICKER_OK=frozenset('ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789.-');_Z=lambda d:d.year*10000+d.month*100+d.day;_b5=lambda n:date(n//10000,n//100%100,n%100);_c6=lambda a,today:{'v':pit_store.VERSION,'cik':a,'at':today.isoformat(),'m':None,'i':[],'r':{},'c':None,'facts':{}}
def _e3(c):
 f={}
 for e in((c.get('events')or{}).get(_K14)or{}).values():
  b,a=(_l(e.get(k))if isinstance(e,dict)else None for k in('numerator',_K41))
  if b and a and(b>0)and(a>0)and(b!=a)and(type(e.get(_K2))is int):f[_Z(datetime.fromtimestamp(e[_K2],_ac).date())]=[b,a]
 return[[d,*f[d]]for d in sorted(f)]
def _b3(a):b=(((a.get('meta')or{}).get('currentTradingPeriod')or{}).get('regular')or{}).get('end');return b if type(b)is int and b>0 else None
def _c1(c,a):k=c.get('k');b=c.get('re');return a is not None and type(k)is int and(type(b)is int)and(k<b<=a)and(a-k>=_v)
def parse_bars_with_meta(raw):
 b=((json.loads(raw.decode()).get('chart')or{}).get('result')or[None])[0];_req(isinstance(b,dict),_K49);f=b.get('timestamp')or[];n=b.get('indicators')or{};q=(n.get('quote')or[{}])[0];g=q.get('close')or[];p=q.get('volume')or[];j=(n.get('adjclose')or[{}])[0].get('adjclose')or[];t=q.get('open')or[];m=q.get('high')or[];s=q.get('low')or[];_req(len(f)<=4096 and len(g)==len(f),'MARKET_HISTORY_BOUND');e={}
 for i,u in enumerate(f):
  if not(type(u)is not int or(c:=_l(g[i]))is None or c<=0):d=_Z(datetime.fromtimestamp(u,_ac).date());a=_l(j[i])if i<len(j)else None;v=_l(p[i])if i<len(p)else None;o,h,r=(_l(l[i])if i<len(l)else None for l in(t,m,s));e[d]=[d,c,a if a and a>0 else c,int(v)if v and v>0 else 0,*([o,h,r]if o is not None and h is not None and(r is not None)and(0<r<=min(o,c))and(max(o,c)<=h)else())]
 return([e[k]for k in sorted(e)],normalize_quote_currency((b.get('meta')or{}).get(_K21),'')or None,_e3(b),_b3(b))
_c7=lambda e,d,today:(lambda c,a:[a[k]for k in sorted(a)if k>=c])(_Z(request_start(today,HISTORY_YEARS)-timedelta(days=10)),{b[0]:b for b in e}|{b[0]:b for b in d})
def bars_file(bars_dir,ticker):_req(ticker and len(ticker)<=15 and(set(ticker)<=_TICKER_OK)and(not ticker.startswith('.')),'UNIVERSE_TICKER_INVALID');return bars_dir/cp.bar_cache_name(ticker)
def prune_bars(bars_dir,live,now_ts,days=30.0):return[]if(a:=_try(lambda:list(os.scandir(bars_dir)),exc=OSError))is None else sorted([cp.bar_cache_sym(e.name)for e in a if e.is_file()and e.name.endswith('.json')and(cp.bar_cache_sym(e.name)not in live)and(now_ts-e.stat().st_mtime>days*86400.0)and(not Path(e.path).unlink(missing_ok=True))])
class SortedBars(list):
 __slots__=('_sorted_ok',)
 def __init__(self,it=(),*,sorted_ok=True):super().__init__(it);self._sorted_ok=sorted_ok
 def __setitem__(self,k,v):self._sorted_ok=False;return super().__setitem__(k,v)
 def append(self,v):self._sorted_ok=False;return super().append(v)
 def extend(self,it):self._sorted_ok=False;return super().extend(it)
 def insert(self,i,v):self._sorted_ok=False;return super().insert(i,v)
 sort=list.sort
def load_bars(bars_dir,ticker):return _hn(lambda:[]if not isinstance((a:=json.loads(bars_file(bars_dir,ticker).read_text('utf-8'))),list)else SortedBars(a,sorted_ok=True)if((c:=0),bool(a)and all((type(b)is list and len(b)>=2 and(type(b[0])is int)and(19000101<=b[0]<=99991231)and(b[0]>=c)and[(c:=b[0])]for b in a)))[-1]else a,list,(OSError,ValueError))
_fetch_bars_with_meta=lambda ticker,fetch_fn,limiter,start,end,sleep_fn:(lambda a:parse_bars_with_meta(_m(_z.format(symbol=urllib.parse.quote(ticker,safe=''),period1=a(start),period2=a(end)+86400),fetch_fn,limiter,e=sleep_fn)[0]))(lambda d:int(datetime(d.year,d.month,d.day,tzinfo=_ac).timestamp()));fetch_bars=lambda ticker,fetch_fn,limiter,start,end,sleep_fn:_fetch_bars_with_meta(ticker,fetch_fn,limiter,start,end,sleep_fn)[0];_H=fetch_bars
def liquidity(bars,asof):return None if not(a:=[b for b in bars if b[0]<=_Z(asof)])else(lambda c,d:{'last':_b5(a[-1][0]).isoformat(),'px':a[-1][1],'dv60':round(d,2),'n60':len(c),'price_ok':a[-1][1]>=_G,'dv_ok':len(c)>=_e and d>=_b,'tiers':{k:len(c)>=_e and d>=v for k,v in _d7.items()}})(a[-_d8:],statistics.median((b[1]*b[3]for b in a[-_d8:])))
def terminal_reason(recent,last_bar,today,sic=None):
 m=pit_store;p=(last_bar or request_start(today,HISTORY_YEARS))-timedelta(days=365);o=(last_bar or today)+timedelta(days=120);c=[];h=set();a=set();n=len(recent.get('form',[]))
 for b,j,i,l in zip(recent.get('form',[]),recent.get('filingDate',[]),recent.get('items',[])or['']*n,recent.get('primaryDocDescription',[])or['']*n):
  b=='8-K'and a.update(str(i).split(','))
  if(k:=_hm(j))and p<=k<=o:c.append(('6-K DEAL'if b=='6-K'and _b7.search(str(l or ''))else b,k));b=='8-K'and h.update(str(i).split(','))
 return 'BANKRUPTCY'if '1.03'in h else 'SPAC_SHELL'if sic in m.SPAC_SIC and '2.01'not in a else('MERGER'if any((f in _c3|{'6-K DEAL'}and g-timedelta(days=365)<=d<=g for f,d in c))else 'DELISTED')if(e:=[d for f,d in c if f in _a9])and(g:=min(e))else 'DEREGISTERED'if any((f in _b6 for f,_ in c))else _K43
def item_day(recent,item):return min(a)if(a:=[d for f,d,i in zip(recent.get('form',[]),recent.get('filingDate',[]),recent.get('items',[])or['']*len(recent.get('form',[])))if f=='8-K'and item in str(i).split(',')and isinstance(d,str)and pit_store._DAY.fullmatch(d)])else None
def delisting_day(recent):return max(a)if(a:=[d for f,d in zip(recent.get('form',[]),recent.get('filingDate',[]))if f in _A and isinstance(d,str)and pit_store._DAY.fullmatch(d)])else None
_c5=lambda b,c,a:b.__setitem__('f',_N if isinstance(c,urllib.error.HTTPError)and c.code in(400,404,410)or(isinstance(c,ValueError)and str(c)in a)else b.get('f',0)+1)
def _c2(a):c=[b[1]for b in a if len(b)>=4 and b[1]>0];return any((min(r)>=1.85 or max(r)<=0.55 for t in range(1,len(c)-4)for r in[(c[t]/c[t-1],sum(c[t:t+5])/5/c[t-1])]))
def _rebase(old,new,splits,prev):
 if not new or any((len(b)<4 for b in(*old,*new))):return False
 e={b[0]:b for b in new}
 for s,c,a in splits:
  if not(_5(c)and _5(a)):continue
  d=[b for b in old if b[0]<s];f=[b[1]/e[b[0]][1]for b in d if b[0]in e and e[b[0]][1]>0]
  if[s,c,a]not in prev and d and(f and abs(statistics.median(f)*a/c-1)<=0.2 or(new[0][0]>=s and new[0][1]>0 and(abs(d[-1][1]/new[0][1]*a/c-1)<=0.35))):
   for b in d:b[1:3],b[3],b[4:]=([x*a/c for x in b[1:3]],int(round(b[3]*c/a)),[x*a/c for x in b[4:]])
 f=[(b,e[b[0]])for b in old if b[0]in e and min(b[1],b[2],e[b[0]][1],e[b[0]][2])>0]
 if not f:return bool(old)and old[-1][1]>0 and(abs(new[0][1]/old[-1][1]-1)>0.25)
 k=statistics.median((n[2]/b[2]for b,n in f))
 for b in old:
  if b[0]<new[0][0]and abs(k-1)>0.02:b[2]*=k
 return abs(statistics.median((b[1]/n[1]for b,n in f))-1)>0.05
def refresh(ticker,state,bars_dir,fetch_fn,limiter,today,sleep_fn,repair=None,now_ts=None):
 f=dict(state or{});i=load_bars(bars_dir,ticker);h=None;j=request_start(today,HISTORY_YEARS);l=bool(i)and(not f.get('sp_ok'))and _c2(i)
 if(m:=(l and bool(repair)and(repair[0]>0))):repair[0]-=1
 d=[]if m else[list(b)for b in i];n=lambda s:_fetch_bars_with_meta(ticker,fetch_fn,limiter,s,today,sleep_fn)if fetch_bars is _H else(fetch_bars(ticker,fetch_fn,limiter,s,today,sleep_fn),None,[]);e=None
 try:
  a,h,o,*g=n(_b5(d[-1][0])-timedelta(days=7)if d else j)
  if d and _rebase(d,a,o,f.get('sp')or[]):a,h,o,*g=n(j);d=[]
  e=g[0]if g else None;c=_c7(d,a,today);f['f']=0
  if(o:={s[0]:s for s in[*(f.get('sp')or[]),*o]}):f['sp']=sorted(o.values())[-8:]
  if a and(m or not l):f['sp_ok']=1
 except(urllib.error.HTTPError,ValueError,OSError,urllib.error.URLError,TimeoutError)as p:c=i;_c5(f,p,(_K49,))
 if c:write_cache_atomic(bars_file(bars_dir,ticker),c);f.update(s='OK',first=_b5(c[0][0]).isoformat(),n=len(c),**{k:v for k,v in(liquidity(c,today)or{}).items()if k in('last','px','dv60','n60')},**{'c':h}if h else{})
 else:f['s']='NO_YAHOO_DATA'if f.get('f',0)>=_N else _K29
 f['u'if f['s']!=_K29 else 'a']=today.isoformat()
 if now_ts is not None:f.update(k=int(now_ts),**{'re':int(e)}if e else{})
 return f
def _c8(f,a,h,*,b,d=time.monotonic):
 j=pit_store;g=d();k=pit_store.listing(a);c=0;i=[(int(e.name[3:13]),e)for e in sorted((e for e in os.scandir(f)if e.is_file()and j.CIK_FILE.fullmatch(e.name)),key=lambda e:e.name)if int(e.name[3:13])not in k or k[int(e.name[3:13])]<e.stat().st_mtime]
 for l,e in i:
  if b is not None and d()-g>=b:break
  j.write(a,_hn(lambda:j.record(_rj(e.path),l,h,e.stat().st_mtime_ns),lambda:_c6(l,h),(OSError,ValueError,UnicodeError,AttributeError)));c+=1
 return{'scan':j.scan_all(a),'scanned':c,'remaining':len(i)-c,_K28:c==len(i)}
_Y=lambda h,n,d,g,i:(lambda e,a:([a.setdefault(c,o)for o,j in(('cohort',sorted(set(d))),('top200',list(g)))for c in j if c in e],[a.__setitem__(c,'kept_rules')for _,_,c in sorted(((-f.count('PASS'),-(l.get('c')or 0.0),c)for c in sorted(e-set(a))for l in(n.get(f'{c:010d}')or{},)for f in([(l.get('r')or{}).get(r)for r in pit_store.SCAN_RULES],)if 'FAIL'not in f and 'PASS'in f))],(lambda b:(b,{**{k:sum((1 for c in b if a[c]==k))for k in('cohort','top200','kept_rules')},'cap':i,'dropped_by_cap':len(a)-len(b)}))(list(a)[:i]))[-1])({m['cik']for m in h if not m.get('bt')},{})
def rebuild(lines_raw,ciks_dir,store_dir,today,*,historical,sic,last_tickers,names,cohort_tickers,top_ciks,cap,max_seconds,clock_fn=time.monotonic,listing=None):
 q=pit_store;f=clock_fn();j=_c8(ciks_dir,store_dir,today,b=max_seconds,d=clock_fn)
 if not j[_K28]:return{_K28:False,'scanned':j['scanned'],'remaining':j['remaining'],'seconds':round(clock_fn()-f,1)}
 a=j['scan'];g=q.parse_exchange_lines(lines_raw);d={x['cik']for x in g};h=sorted(({int(k)for k in a}|set(historical))-d);e={c:[tuple(x)for x in a[f'{c:010d}']['i']]if f'{c:010d}'in a else None for c in d};e.update({c:[tuple(x)for x in a[f'{c:010d}']['i']]if f'{c:010d}'in a else[(historical[c]['lf'],historical[c]['form'])]for c in h});b=q.build(today,g,e,sic,[{'cik':c,'ticker':last_tickers.get(c),'name':names.get(c)or(historical.get(c)or{}).get('name','')}for c in h],listing);o={x['ticker']:x['cik']for x in g};l,n=_Y(b['members'],a,[o[t]for t in cohort_tickers if t in o],top_ciks,cap);p=set(l);i=[{**{k:m[k]for k in('cik','filer','lines')},**({'bt':True,'lf':(historical.get(m['cik'])or{}).get('lf'),**({'own':True}if m.get('own')else{}),**({'xd':m['xd']}if m.get('xd')else{})}if m.get('bt')else{}),**({'cand':True}if m['cik']in p else{})}for m in b['members']];return{_K28:True,'asof':b['asof'],'receipt':{**b['receipt'],'candidates':n},'members':i,'scanned':j['scanned'],'seconds':round(clock_fn()-f,1)}
_d3,plan,is_live,_a2=(lambda ticker:int(_jo(ticker),16)%7,lambda members,names,today,now_ts=None:[t for _,_,t in sorted({(u,not m.get('cand'),t)for m in members for t in m['lines']for u in((names.get(t)or{}).get('u')or '',)if not u or(u<today.isoformat()and(m.get('cand')or _d3(t)==today.weekday()or u<=(today-timedelta(days=8)).isoformat()))or(u==today.isoformat()and _c1(names[t],now_ts))})],lambda s:s.get('s')=='OK'and(date.fromisoformat(s['u'])-date.fromisoformat(s['last'])).days<=_c4,lambda entry,today:bool(entry and entry.get('term')and(entry['term']!=_K43 or entry.get('tu','')>=(today-timedelta(days=30)).isoformat())))
def needs_terminal(m,names,today,terms=None):
 b=[names[t]for t in m['lines']if t in names]
 if m.get('bt'):a=(terms or{}).get(f"{m['cik']:010d}");return False if m.get('own')and(m['lines']and(not b)or any((s.get('s')==_K29 for s in b)))else True if a and 'x301d'not in a else not any((is_live(s)for s in b))if a and a.get('term')==LIVE_OTC else not _a2(a,today)
 return bool(b)and(not any((_a2(s,today)for s in b)))and all((s.get('s')in('OK','NO_YAHOO_DATA')for s in b))and(not any((is_live(s)for s in b)))
def _F(b,d,g=None):
 f=Counter();a=Counter()
 for m in b:
  for c in([d[t]for t in m['lines']if t in d],):f[_K24 if m['lines']and(not c)or any((s.get('s')==_K29 for s in c))else 'REUSED_TICKER_REJECTED'if any((is_live(s)for s in c))and(not m.get('own'))else 'PRICED'if any((s.get('s')=='OK' for s in c))else 'PRICE_MISSING']+=1;a[next((e['term']for e in[(g or{}).get(f"{m['cik']:010d}"),*c]if e and e.get('term')),_K24)]+=1
 return{'members':len(b),'outcome':dict(sorted(f.items())),'terminal':dict(sorted(a.items()))}
def settle(members,names,asof,terms=None):
 b=list(members);c=_F([m for m in b if m.get('bt')],names,terms);b=[m for m in b if not m.get('bt')];i=Counter();j=Counter();d=[];a=Counter();g=0;o=(asof-timedelta(days=_D)).isoformat()
 for m in b:
  n=[(t,names[t])for t in sorted(m['lines'])if t in names]
  if(l:=[(t,s)for t,s in n if is_live(s)]):
   t,s=min(l,key=lambda x:(-x[1]['dv60'],x[0]));g+=len(l)-1
   if s['px']>=_G:j.update((k for k,v in _d7.items()if s['n60']>=_e and s['dv60']>=v))
   f='FLOOR_PRICE'if s['px']<_G else 'FLOOR_LIQUIDITY'if s['n60']<_e or s['dv60']<_b else 'ELIGIBLE'
   if f=='ELIGIBLE':d.append({'cik':m['cik'],'ticker':t,'px':s['px'],'dv60':s['dv60'],'first':s['first']})
   i[f]+=1;a['HISTORY_2Y'if s['first']<=o else 'RECENT_LISTING']+=1
  else:
   e=next((s['term']for _,s in n if s.get('term')and s['term']!=_K43),None);h=[s for _,s in n if s.get('s')in('OK','NO_YAHOO_DATA')];i[f'TERMINAL_{e}'if e else(_K43 if all((s.get('term')for s in h))else 'TERMINAL_PENDING')if h else _K24]+=1
   if e:a[f'TERMINAL_{e}']=a[f'TERMINAL_{e}']+1
 return{'asof':asof.isoformat(),'members':len(b),'buckets':dict(sorted(i.items())),'duplicate_lines_dropped':g,'eligible':len(d),'tier_counts_price_ok':{k:j[k]for k in _d7},'history':dict(sorted(a.items())),'with_2y_or_reason_pct':round(100*sum(a.values())/len(b),2)if b else 0.0,_K28:not(i[_K24]or i['TERMINAL_PENDING']or c['outcome'].get(_K24)or c['terminal'].get(_K24)),'floors':{'min_price':_G,'min_dollar_volume_60d':_b},'backtest_only':c,'eligible_rows':d}
import global_universe as pit_store
if __name__=="__main__":raise SystemExit(main())
