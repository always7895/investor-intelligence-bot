#!/usr/bin/env python3
_7=isinstance
_c,_k,_u,_aa,_ab,_ad,_af,_ag,_ah,_ai,_aj,_ak,_al,_am,_an,_ao,_ap,_aq,_ar,_as,_at,_au,_av,_aw,_ay,_az,_aA,_aB,_aC,_aD,_aE,_aF,_aG,_aH,_aI,_aJ,_aK,_aL,_aM,_aN,_aO,_aP,_aQ,_aR,_aS,_aT,_aU,_aV,_aW,_aX,_aY,_aZ,_ba,_bb,_bc,_bd,_be,_bf,_bg,_bh,_bi,_bj,_bk,_bl,_bm,_bn,_bo,_bp,_br,_bs,_bt,_bu,_bv,_bw,_bx,_by,_bz,_bB,_bC,_bD,_bE,_bF,_bG,_bH,_bI,_bK,_bL,_bM,_bN,_bO,_bP,_bQ,_bR,_bS,_bT,_bU,_bV,_bW,_bX,_bY,_bZ,_ca,_cb,_cc,_cd,_cf,_cg,_ch,_cj,_ck,_cl,_cm,_cn,_co,_cp,_cq,_cr,_cs,_cu,_cv,_cw,_cx,_cy,_cz,_cA,_cB,_cC,_cD,_cE,_cF,_cG,_cH,_cI,_cJ,_cK,_cL,_cM,_cN,_cO,_cP,_cQ,_cR,_cS,_cT,_cU,_cV,_cW,_K14,_K18,_K35='rows','date','EUROPE','generated_at','sources','asof','shards','outlier_note','cagr_2y','cik','usd_per_unit','price_state','ret_6m','symbol','source','status','USD','data','term','currency','schema','market','QUOTED','kind','failed','ret_2y','reason','price','lines','bars','dv60','retrieved_at','source_url','PENDING','ret_1y','cache','as_of','meta','form','url','max_drawdown_12m','long_term_basis','reportedValue','FETCH_FAILED','event_date','complete','asOfDate','scanned','members','shares','facts','name','skipped_optional_feeds','nasdaq-us-screener','yahoo-daily-close','NO_TERMINAL_FORM','market_cap_usd','drawdown_start','history_start','common_shares','suspect_split','twse-day-all','missing_bars','denominator','benchmarks','numerator','adjclose','TAIWAN','config','claims','choice','JAPAN','KOREA','rates','https://query1.finance.yahoo.com/','https://query2.finance.yahoo.com/','OUTLIER_MOVE_GT_60PCT_NO_SPLIT','history_request_start','euronext-equities','YAHOO_CHART_EMPTY','tpex-daily-close','lse-main-market','EURONEXT LISBON','EURONEXT DUBLIN','EURONEXT OSLO','NO_YAHOO_DATA','published_at','all_listings','change_pct','shares_yoy','filingDate','QUARANTINE','remaining','quarterly','evidence','NO_QUOTE','listings','lse-aim','strikes','name_zh','GENUINE','CANADA','result','ticker','sha256','company_tickers_exchange.json','nasdaq-stockholm-first-north','SHARES_CONTINUOUS_VERIFIED','listing-lineage-v1.json','option-adr-map-v1.json','nasdaq-stockholm-main','quarterlyTotalRevenue','MARKET_HISTORY_BOUND','v213-price-shard-v1','%Y-%m-%dT%H:%M:%SZ','annualTotalRevenue','EURONEXT BRUSSELS','shares_continuous','shares_prior_asof','market_cap_local','effective_shares','nasdaq-stockholm','NO_ELIGIBLE_BARS','SKIPPED_DEADLINE','TERMINAL_PENDING','fx_usd_per_unit','EURONEXT PARIS','BORSA ITALIANA','previous_close','return_reasons','shares_series','shares_source','rights_status','companyfacts','ret_6m_start','ret_1y_start','ret_2y_start','currencyCode','UNAVAILABLE','quarantined','all_friends','QUARANTINED','indicators','splitRatio','confidence','kept_rules','User-Agent','splits','regular_way_start','related_entity'
import sys as _sys_p,pathlib as _pl_p;_sd_p=str(_pl_p.Path(__file__).resolve().parent);_sd_p in _sys_p.path or _sys_p.path.insert(0,_sd_p);import argparse,csv,functools,http.client,io,json,math,os,re,sqlite3,ssl,statistics,sys,threading,time,urllib.error,urllib.parse,urllib.request,xml.etree.ElementTree as ET;from collections import Counter;from datetime import date,datetime,timedelta,timezone;from pathlib import Path;from typing import Mapping;import core_primitives as cp,public_options_provider_gate as price_gate;from core_primitives import LSE_API,LSE_COMPONENT,atomic_write_bytes,finite_float,lse_rows,opener_for,parse_utc_iso,sha256_hex;ROOT=Path(__file__).resolve().parents[1];_5,_ac,_fc,_fl,_hm,_hn,_ho,_jo=cp.pos_float,timezone.utc,math.isfinite,re.fullmatch,cp.parse_iso_day,cp.try_do,cp.parse_utc_iso,cp.sha256_hex;_DI=date.fromisoformat;_qt=lambda s:urllib.parse.quote(s,safe='');OUTPUT=ROOT/'data/cache/price_shards_latest.json';_d5=ROOT/'data/cache/identity_shards_latest.json';_d0='https://finance.yahoo.com/';_J={_bu:{'TSE':'T'},_bv:{'KRX':'KS','KOSDAQ':'KQ'},'UK':{'LSE':'L'},'HK':{'HKEX':'HK'},_ca:{'TSX':'TO','TSXV':'V'},_u:{'SIX':'SW','NASDAQ COPENHAGEN':'CO','NASDAQ HELSINKI':'HE','OSLO BORS':'OL',_bI:'OL','GPW':'WA','BME':'MC',_bG:'LS',_bH:'IR','WBAG':'VI','XETRA':'DE'}};_XM={x:m for m,v in _J.items()for x in v};_a5={_bu:2000,_bv:1200,'UK':300,'HK':1500,_ca:1000,_u:800};_R=40;_c9={_bu:'JPY',_bv:'KRW','UK':'GBX','HK':'HKD',_ca:'CAD'};_M=timedelta(5);_H2=timedelta(hours=2);SCHEMA=_co;_a0='Mozilla/5.0 (Windows NT 10.0; Win64; x64) InvestorIntelligence public price directory';FEEDS={_bb:('US','https://api.nasdaq.com/api/screener/stocks?tableonly=true&download=true'),_bj:(_bp,'https://openapi.twse.com.tw/v1/exchangeReport/STOCK_DAY_ALL'),_bE:(_bp,'https://www.tpex.org.tw/openapi/v1/tpex_mainboard_daily_close_quotes'),**{k:('SWEDEN',f'https://api.nasdaq.com/api/nordic/screener/shares?category={c}&tableonly=false&market=STO')for k,c in((_cl,'MAIN_MARKET'),(_cg,'FIRST_NORTH'))},_bC:(_u,'https://live.euronext.com/en/pd_es/data/stocks/download?mics=dm_all_stock&initialLetter=&fe_type=csv&fe_decimal_separator=.&fe_date_format=d%2Fm%2FY'),_bF:('UK','https://api.londonstockexchange.com/api/v1/components/refresh#markets=MAINMARKET'),_bW:('UK','https://api.londonstockexchange.com/api/v1/components/refresh#markets=AIM')};_c0='https://api.nasdaq.com/api/screener/stocks?tableonly=true&limit=1';OPTIONAL_FEEDS={_bF,_bW};MINIMUM_ROWS={_bb:3000,_bj:800,_bE:600,_cl:250,_cg:150,_bC:800,_bF:800,_bW:400};_y={'Euronext Paris':_cC,'Euronext Amsterdam':'EURONEXT AMSTERDAM','Euronext Brussels':_cr,'Euronext Milan':_cD,'Euronext Lisbon':_bG,'Euronext Dublin':_bH,'Oslo Børs':'OSLO BORS','Euronext Oslo':_bI};_d6={m:i for i,m in enumerate('Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec'.split(),1)};PriceShardError=type('PriceShardError',(RuntimeError,),{});_try=cp.try_call;_req=cp.req;_rj=cp.rjson;_jd=cp.compact_json;write_cache_atomic=lambda path,doc:cp.atomic_write_bytes(path,_jd(doc).encode(),fsync_dir=False);lse_post=lambda url:cp.lse_post(url,_a0)
D0=json.loads
def http_get(url):
 if url.startswith(LSE_API):return lse_post(url)
 for a in range(3):
  try:
   with opener_for(url)(urllib.request.Request(url,headers={_cW:_a0,'Accept':'application/json, text/csv, */*'}),timeout=120)as r:return r.read()
  except http.client.IncompleteRead as b:
   if a!=2:time.sleep(3)
   else:raise b
number=lambda value:finite_float(str(value if value is not None else'').replace('$','').replace(',','').replace('%','').strip(),allow_str=True);_e1=lambda v:d if(m:=_fl(r'(\d{2,4})(/?)(\d\d)\2(\d\d)',str(v or'').strip()))and _hm(d:=f'{int(m[1])+1911*(len(m[1])<4)}-{m[3]}-{m[4]}')else None;_X=lambda b,a:None if b is None or a is None or b-a<=0 else round(a/(b-a)*100,3);_T=lambda a:f'{m.group(3)}-{_d6[m.group(1)]:02d}-{int(m.group(2)):02d}'if(m:=re.search('([A-Z][a-z]{2})\\s+(\\d{1,2}),\\s+(\\d{4})',str(a or'')))and m.group(1)in _d6 else None
TWSE_CSV='https://www.twse.com.tw/exchangeReport/STOCK_DAY_ALL?response=open_data'
def tw_rows(raw):
 t=raw if _7(raw,str)else raw.decode('utf-8-sig')
 if t.lstrip()[:1]in('[','{'):return D0(t)
 h,*r=csv.reader(io.StringIO(t));_req(h[3:9:5]==['成交股數','收盤價'],'TWSE_CSV_HEADER');return[dict(zip('Date Code Name TradeVolume TradeValue OpeningPrice HighestPrice LowestPrice ClosingPrice Change'.split(),x))for x in r]
# has today's close hours before OpenAPI
twse_csv=lambda f:_try(lambda:r if len([*filter(lambda v:v[2],parse_feed(_bj,r:=f(TWSE_CSV),'').values())])>=MINIMUM_ROWS[_bj]else None)
_eud=lambda v:_hm('-'.join(v.strip()[:10].split('/')[::-1]))
def parse_feed(feed,raw,retrieved,asof_hint=None):
 if feed==_bb:b=D0(raw.decode())[_aq];g=_T(b.get('asOf')or b.get(_ad)or'')or asof_hint;return{f:[d,number(r.get('pctchange')),g,_ap]for r in b[_c]if(f:=str(r.get(_am)or'').strip().upper().replace('/','.').replace('^','-'))and(d:=number(r.get('lastsale')))and d>0}
 if feed in(_bj,_bE):l,j=('Code','ClosingPrice')if feed==_bj else('SecuritiesCompanyCode','Close');return{str(r[l]).strip():[a,_X(a,number(r.get('Change'))),_e1(r.get('Date')),'TWD']for r in tw_rows(raw)if r.get(l)and(a:=number(r.get(j)))and a>0}
 if feed.startswith((_cx,'lse-')):k,n,j,h,m,c,i=(D0(raw.decode())[_aq]['instrumentListing'][_c],_am,'lastSalePrice','percentageChange','assetClass','SHARES','SEK')if feed.startswith(_cx)else(lse_rows(raw),'tidm','lastprice','percentualchange','category','EQUITY','GBX');return{f:[d,number(r.get(h)),None,str(r.get(_as)or i)]for r in k if(f:=str(r.get(n)or'').strip().upper())and(d:=number(r.get(j)))and d>0 and str(r.get(m)or c).upper()==c}
 return{f'{_y[x]}|{r[2].strip().upper()}':[d,None,str(t if(t:=_eud(r[9]))and(c-t).days>10 else c)if(c:=_eud(r[14]))else None,r[4].strip()or'EUR']for r in csv.reader(io.StringIO(raw.decode('utf-8-sig','replace')),delimiter=';')if len(r)>=15 and(x:=r[3].split(',')[0].strip().replace(' Growth',''))in _y and r[2].strip()and(d:=number(r[13])or number(r[8]))and d>0}if feed==_bC else{}
YAHOO_STATE=ROOT/_aq/_aJ/'yahoo_rate_state.json';_RL=re.compile('RateLimit|Too Many Requests|429');_YB=15,45,120;_ys=lambda p:_try(lambda:D0(p.read_text('utf-8')),{})or{}
def yahoo_cooldown(now=None,path=None):return max(0.,float(_ys(path or YAHOO_STATE).get('until')or 0)-(time.time()if now is None else now))
def yahoo_mark(hit,now=None,path=None):
 p=path or YAHOO_STATE;t=time.time()if now is None else now;o=_ys(p);n=int(o.get(_bX)or 0)+1 if hit else 0
 if not(hit or o.get(_bX)or o.get('until')):return 0
 _try(lambda:(p.parent.mkdir(parents=True,exist_ok=True),atomic_write_bytes(p,json.dumps({'until':t+_YB[min(n,3)-1]if n else 0,_bX:n}).encode(),fsync_dir=False)));return n
# winter-time close + >=30 min in UTC minutes; unknown markets wait for the whole UTC day
CLOSE_UTC={_bp:390,_bu:420,_bv:420,'HK':520,'UK':1035,_u:1035,'SWEDEN':1035,'US':1290,_ca:1290}
def bar_final(m,d,at):
 n=CLOSE_UTC.get(m,1440)
 # undated quotes final outside weekday 07:00 UTC..close (Asia 00:00)
 return at>=datetime.fromisoformat(d).replace(tzinfo=_ac)+timedelta(minutes=n)if d is not None else at.weekday()>4 or not 420*(n>600)<=at.hour*60+at.minute<n
def row_final(m,r,s,g=None):a=s.get(_ab)or();return _try(lambda:bar_final(m,r[2],_ho(((a[r[-1]]if type(r[-1])is int and-1<r[-1]<len(a)else None)or{}).get(_aF)or s.get(_aa)or g)),False)
def _us_holidays(y):
 # NYSE/Nasdaq full-day closures; Saturday Jan 1 has no observed closure (nyse.com calendar 2028)
 a=y%19;b,c=divmod(y,100);h=(19*a+b-b//4-(b-(b+8)//25+1)//3+15)%30;l=(32+2*(b%4)+2*(c//4)-h-c%4)%7;q=h+l-7*((a+11*h+22*l)//451)+114
 return{date(y,q//31,q%31+1)-timedelta(2),*(d+timedelta((d.weekday()==6)-(d.weekday()==5 and m>1))for m,n in((1,1),(6,19),(7,4),(12,25))if m!=6 or y>2021 for d in[date(y,m,n)]),*(d+timedelta((w-d.weekday())%7)for m,n,w in((1,15,0),(2,15,0),(5,25,0),(9,1,0),(11,22,3))for d in[date(y,m,n)])}
def last_session(mins,at,m=None):
 d=(at-timedelta(minutes=mins)).date()
 while d.weekday()>4 or m=='US'and d in _us_holidays(d.year):d-=timedelta(1)
 return d
_age=lambda s,t,k=_aa:_try(lambda:t-parse_utc_iso(s[k]),timedelta(99));_mode=lambda R:max(set(v),key=v.count)if(v:=[r[2]for r in R if r[2]])else None
def lagging(m,s,now):
 # session missed by a source/venue with >=2% of the rows
 l=str(last_session(CLOSE_UTC.get(m,1440),now,m));r=(s or{}).get(_c)or{};g={}
 for k,v in r.items():g.setdefault((v[-1],k.rpartition('|')[0]),[]).append(v)
 return l if any(len(v)*50>=len(r)and(_mode(v)or l)<l for v in g.values())else None
def close_due(m,at,now,s=None):
 # lagging: retry every 2 h, 3 times a session (holidays)
 n=CLOSE_UTC.get(m,1440);return last_session(n,at,m)<last_session(n,now,m)or now-at>=_H2 and bool(l:=lagging(m,s,now))and(r:=s.get('retry')or[])[:2]!=[l,3]and _age(r,now,2)>=_H2
_JK='.*[$^-].*|.+\\.(WS?|U|RT?)(\\..*)?|[A-Z]{4}[WRU]|[A-Z]{6,}'
def _cap(s,keep,limit=245000):
 # rows lack ADV: drop warrants/units/prefs, then oldest/cheapest
 r=s[_c];m=s.get(_au);w=m==_bp and __import__('v345_collect')._TWC;c=len(r)
 def o(k):v=r[k];return not(w and not _fl(w,k)or m=='US'and(_fl(_JK,k)or len(k)==5 and k[4]in'MNOPZ'and k[:4]in r)),*((str(v[2]),v[0])if _7(v,list)and len(v)>2 else('',0)),k
 x=sorted((k for k in r if k.rpartition('|')[2]not in keep),key=o)
 while x and(z:=len(_jd(s).encode()))>limit:n=max(50,(z-limit)//64);[r.pop(k,None)for k in x[:n]];x=x[n:]
 if len(r)<c:s['trimmed']=s.get('trimmed',0)+c-len(r)
 return s
def _carry(s,p,now=None,i=None):
 # generated_at is renewed by every run
 f=p.get(_ab)or[];m={};o=[j for j,x in enumerate(f)if i in(None,x.get('id'))and(now is None or _age({_aF:p.get(_aa),**x},now,_aF)<=_M)]
 for k,v in(p.get(_c)or{}).items():
  if k not in s[_c]and _7(v,list)and v and v[-1]in o:
   if v[-1]not in m:m[v[-1]]=len(s[_ab]);s[_ab].append({**f[v[-1]],'partial_carry':True})
   s[_c][k]=[*v[:-1],m[v[-1]]]
 return s
_kept=lambda p,now,i=None:_carry({**p,_ab:[],_c:{}},p,now,i)
def _tail(o,p,now,F,m):
 n=sum(k not in o[_c]for k in p.get(_c)or())
 if n and(yahoo_cooldown()>0 or n*20>len(p[_c])):F.append(f'yahoo-{m.lower()}:PARTIAL');_carry(o,p,now)
 return o
def _misdated(d,p):
 # older than kept, or a new session's closes under the old date
 o=[(r,p[k])for k,r in d.items()if k in p];a=_mode(d.values());b=_mode(v for _,v in o);s=[abs(r[0]/v[0]-1)>5e-4 for r,v in o if r[2]==v[2]==a and v[0]];return a and b and(a<b or a==b and len(s)>=50 and sum(s)*2>len(s))
def build(fetch=http_get,now=None,prev=None):
 now=now or datetime.now(_ac);f=now.strftime(_cp);e={};c=[];b=[];D={};J=set();q=prev or{}
 for a,(i,m)in FEEDS.items():
  h=b if a in OPTIONAL_FEEDS else c
  try:
   if l:=a==_bj and twse_csv(fetch):m=TWSE_CSV
   l=l or fetch(m);j=_try(lambda:_T(D0(fetch(_c0).decode())[_aq].get(_ad)or''))if a==_bb else None;d=parse_feed(a,l,f,j)
  except Exception as n:h.append(f'{a}:{type(n).__name__}');continue
  if len(d)<MINIMUM_ROWS[a]:h.append(f'{a}:TOO_SMALL:{len(d)}')
  # new closes can come under the old date
  elif i=='US'and(_mode(d.values())or'')<str(last_session(CLOSE_UTC[i],now,i))or _misdated(d,(q.get(i)or{}).get(_c)or{}):h.append(f'{a}:STALE_ASOF');J.add(i)
  else:
   g=e.setdefault(i,{_at:SCHEMA,_au:i,_aa:f,_ab:[],_c:{}});o=len(g[_ab]);g[_ab].append({'id':a,_aN:m,_aF:f,_cd:sha256_hex(l),_c:len(d)})
   for k,r in d.items():
    if row_final(i,r:=[*r,o],g):g[_c].setdefault(k,r)
    else:D.setdefault(i,set()).add(k)
 # an unfinished session keeps the last finished close
 for i,k in D.items():
  if _age(p:=q.get(i),now)<=_M:_carry(e[i],{**p,_c:{x:v for x,v in p[_c].items()if x in k and row_final(i,v,p)}},now)
 for i in J:
  if _age(p:=q.get(i),now)<=_M and(r:=_carry(e[i],p,now)if i in e else _kept(p,now))[_c]:e[i]=r
 _req(e,'PRICE_FEEDS_ALL_FAILED '+','.join([*c,*b]),PriceShardError);return{_at:SCHEMA,_aa:f,_ay:c,_ba:b,_af:e}
def _sane(b,sp):
 # >20x off the recent median (incl. 100x GBP/GBX flips), no split
 i=max(0,len(b)-7);w=b[i:]
 if len(w)<2:return b
 m=statistics.median_low([r[1]for r in w][:len(w)-1]);P=math.prod(n/d for t,n,d in sp if t>=w[0][0]);return b[:i]+[r for r in w if any(.05<=r[1]/m*f<=20 for f in(1,P,1/P))]
def yahoo_symbols(identity=_d5):
 d={m:{}for m in _J};a={}
 for g in _rj(identity)['symbol_shards'].values():
  for r in g[_c]:a.setdefault((r[1],r[0]),[]).append(r)
 for(c,e),f in a.items():
  if(m:=_XM.get(c))and len({r[2]for r in f})==1 and all(r[6]=='COMMON_STOCK'or r[6]=='REVIEW_REQUIRED'and c in('HKEX','TSX','TSXV')for r in f):d[m][(e.zfill(4)if m=='HK'and e.isdigit()and len(e)<4 else e if m in(_bu,_bv)else e.rstrip('.').replace('.','-').replace(' ','-'))+'.'+_J[m][c]]=f'{c}|{e}'if m==_u else e,f[0][7]if m in('HK','UK',_u)else _ap if m==_ca and e.endswith('.U')else _c9[m]
 return d
def yahoo_shard(market,symbols,now,download=None):
 if r:=download is None:download=__import__('yfinance').download
 g=now.strftime(_cp);a={};e=sorted(symbols,key=lambda y:(y.endswith('.DE'),y));L=[];import logging;H=logging.Handler();H.emit=lambda z:L.append(z.getMessage());Y=logging.getLogger('yfinance');r and Y.addHandler(H)
 for c in(e[i:i+_R]for i in range(0,len(e),_R)):
  if r and yahoo_cooldown()>0:break
  L.clear()
  try:D=download(c,period='7d',interval='1d',group_by='column',threads=2,progress=False,auto_adjust=False,actions=True);d=D['Close'];S=D.get('Stock Splits')
  except Exception as z:d=None;L.append(repr(z))
  if r and((rl:=any(_RL.search(z)for z in L))or not getattr(d,'empty',True)):yahoo_mark(rl)
  for y in c if d is not None else():
   if y in getattr(d,'columns',[])and(s:=_sane([(n,float(v))for t,v in d[y].items()if v>0 and bar_final(market,n:=str(t.date()),now)],[(str(t.date()),v,1)for t,v in S[y].items()if v>0]if y in getattr(S,'columns',())else())):*s,(n,h)=s;f=s.pop()[1]if s else None;k,j=symbols[y];a[k]=[round(h,4),round((h/f-1)*100,3)if f else None,n,j,0]
 r and Y.removeHandler(H);return{_at:SCHEMA,_au:market,_aa:g,_ab:[{'id':_bc,_aN:_d0,_aF:g,_cd:sha256_hex(json.dumps(a,sort_keys=True)),_c:len(a)}],_c:a}if len(a)>=_a5[market]else None
def _eu_merge(t,y,yr):
 f=[i for i,s in enumerate(t[_ab])if s.get('id')!=_bc];r={k:[*v[:-1],f.index(v[-1])]for k,v in t[_c].items()if v[-1]in f}
 for k,(*v,n)in yr.items():
  if k not in r or(v[2]or'')>=(r[k][2]or''):r[k]=[*v,len(f)+n]
 return{**t,_ab:[*(t[_ab][i]for i in f),*(y if _7(y,list)else[y])],_c:r}
def main(argv=None):
 p=argparse.ArgumentParser()
 for k,t,d in('--output',Path,OUTPUT),('--if-older-than-hours',float,0.),('--yahoo-every-hours',float,20.):p.add_argument(k,type=t,default=d)
 c=p.parse_args(argv);g=datetime.now(_ac);h=lambda d:(g-parse_utc_iso(d[_aa])).total_seconds()/3600;e=_try(lambda:_rj(c.output));i=_try(lambda:h(e))if e is not None else None
 if i is not None and i<c.if_older_than_hours:print(json.dumps({_ao:'SKIPPED_FRESH','age_hours':round(i,1)}));return 0
 q=(e or{}).get(_af)or{}
 try:a=build(now=g,prev=q)
 except PriceShardError as n:print(json.dumps({_ao:'FAILED','error':str(n)}));return 1
 F=lambda m,t:_try(lambda:h({_aa:t})<c.yahoo_every_hours and not close_due(m,parse_utc_iso(t),g,q.get(m)),False);ys=_try(yahoo_symbols)or{}
 for f,l in ys.items():
  if f!=_u and f not in a[_af]and not F(f,(q.get(f)or{}).get(_aa)):
   if o:=yahoo_shard(f,l,g):a[_af][f]=_tail(o,q.get(f)or{},g,a[_ay],f)
   else:a[_ay].append(f'yahoo-{f.lower()}:TOO_SMALL')
 for x in[*a[_ay],*a[_ba]]:
  if(m:=FEEDS.get(x.split(':',1)[0],(None,))[0])in a[_af]and _age(q.get(m),g)<=_M:_carry(a[_af][m],q[m],g)
 for m,s in q.items():
  if m not in a[_af]and _age(s,g)<=_M and(r:=_kept(s,g))[_c]:a[_af][m]=r
 if ys.get(_u):
  p=q.get(_u)or{};n=lambda:max((x.get(_aF)or''for x in Y[_ab]),default='');Y=_kept(p,g,_bc)
  if not F(_u,n()):
   if o:=yahoo_shard(_u,ys[_u],g):Y=_tail(o,Y,g,a[_ay],_u)
   else:a[_ay].append('yahoo-europe:TOO_SMALL')
  if Y[_c]:a[_af][_u]=_eu_merge(a[_af].get(_u)or{_at:SCHEMA,_au:_u,_aa:n(),_ab:[],_c:{}},Y[_ab],Y[_c])
 K=_try(lambda:{y.rsplit('.',1)[0]if symbol_market_currency(y)[0]!='US'else y for y in[*_a7(ROOT),*(v for k,o in load_adr_map().items()for v in(k,*o.get(_bM,())))]},set())
 for m,o in a[_af].items():
  if l:=_try(lambda:lagging(m,o,g)):r=(q.get(m)or{}).get('retry')or[0];n=r[0]==l;o['retry']=r if n and _age(r,g,2)<_H2 else[l,min(3,r[1]+1)if n else 0,g.strftime(_cp)]
  _cap(o,K)
 if(b:=max(len(_jd(o).encode())for o in a[_af].values()))>1900000:print(json.dumps({_ao:'FAILED','error':f'PRICE_SHARD_TOO_LARGE {b}'}));return 1
 write_cache_atomic(c.output,a);print(json.dumps({_ao:'OK','markets':{m:len(s[_c])for m,s in a[_af].items()},_ay:a[_ay],_ba:a[_ba],'largest_shard_bytes':b}));return 0 if not a[_ay]else 2
_e5=ROOT/_br/_cj;KINDS='SPINOFF','RESUMPTION','IPO','NEW_EQUITY';_d4=_aw,_aS,_K18,_K35;_U=_aw,_aS,_K18;_r=60;_x=7;_L=365;_D=730;_b9=4;_e2=re.compile('^[A-Z0-9][A-Z0-9.\\-]{0,11}$');_g=_hm;_l=cp.finite_float;_e4=lambda v,b,a:v if _7(v,str)and b<=len(v.strip())<=a else None
def _b4(d):
 if not _7(d,dict)or d.get(_aw)not in KINDS or(l:=_g(d.get(_aS)))is None or(h:=_g(d.get(_K18)))is None or not timedelta(0)<=h-l<=timedelta(_r)or(g:=d.get(_K35),g is not None if d[_aw]=='IPO'else not _7(g,dict)or not _e4(g.get(_aZ),1,80)or(i:=g.get(_am))is not None and not(_7(i,str)and _e2.match(i)))[-1]:return
 f=None if d[_aw]=='IPO'else{_aZ:g[_aZ].strip(),_am:i}
 if not _7(a:=d.get(_ab),list)or not 1<=len(a)<=_b9 or any(not _7(s,dict)or not(_7(j:=s.get(_aN),str)and j.startswith('https://')and len(j)<=400)or _g(s.get(_bL))is None or not _e4(s.get(_bT),10,400)or not _7(k:=s.get(_bs),list)or not k or any(c not in _d4 for c in k)for s in a):return
 b=[{_aN:s[_aN],_bL:s[_bL],_bs:sorted(set(s[_bs]),key=_d4.index),_bT:s[_bT].strip()}for s in a];e={c for s in a for c in s[_bs]};return None if not set(_U)<=e or f is not None and _K35 not in e else{_aw:d[_aw],_aS:d[_aS],_K18:d[_K18],_K35:f,_ab:b}
def load(path=None):return(lambda a:(_req(a.get('schema_version')==1 and _7(a.get(_bV),dict),'LISTING_LINEAGE_SCHEMA'),{b:d if(d:=_b4(c))is not None else(_ for _ in()).throw(ValueError(f'LISTING_LINEAGE_RECORD {b}'))for b,c in a[_bV].items()})[1])(_rj(path or _e5))
request_start=lambda asof,years=3:_hn(lambda:asof.replace(year=asof.year-years),lambda:asof.replace(year=asof.year-years,day=28),ValueError);_d1=lambda a,b,days:_try(lambda:_l((b/a)**(365.25/days)-1),exc=ArithmeticError)if _fc(a)and _fc(b)and a>0 and b>0 and days>=_L else None;_d2=lambda a,requested_from:(lambda f,w:f is not None and w is not None and(f-w).days>_x)(_g(a),_g(requested_from))
def long_term_returns(bars,lineage,requested_from):
 f=sorted((d,float(c))for d,c in bars if _7(c,(int,float))and _fc(float(c))and float(c)>0);h=_g(lineage[_K18])if lineage else None;a=[(d,c)for d,c in f if h is None or d>=h];g={_bg:str(f[0][0])if f else None,_bB:str(requested_from),'lineage':lineage or{_aw:'UNKNOWN'},_al:None,_aI:None,_ah:None,'cagr_listed':None,'cagr_listed_start':None,'cagr_listed_span_days':None,_aP:_cO,'history_truncated':_d2(str(f[0][0])if f else None,str(requested_from))}
 if not a:return g
 b=a[0][0];e=a[-1][0];i=a[-1][1];g.update(asof=str(e),price=i)
 for n,j in(_al,182),(_aI,365),(_az,_D):g[n]=_try(lambda:_l(i/l-1),exc=ArithmeticError)if(l:=next((c for d,c in reversed(a)if d<=e-timedelta(j)),None))and(e-b).days>=j-5 else None
 k=g.pop(_az);g[_ah]=_try(lambda:_l((1+k)**.5-1),exc=ArithmeticError)if k is not None and k>-1 else None
 if g[_ah]is not None:g[_aP]='TWO_YEAR'
 else:h is not None and b==h and(o:=_d1(a[0][1],i,m:=(e-b).days))is not None and g.update(cagr_listed=o,cagr_listed_start=str(b),cagr_listed_span_days=m,long_term_basis='SINCE_REGULAR_WAY')
 return g
BASES_Q=tuple('TotalRevenue OperatingRevenue CostOfRevenue GrossProfit NetIncome OperatingIncome PretaxIncome FreeCashFlow OperatingCashFlow CapitalExpenditure EBITDA TotalDebt CashAndCashEquivalents CashCashEquivalentsAndShortTermInvestments StockholdersEquity AccountsReceivable OrdinarySharesNumber Inventory CurrentDeferredRevenue DeferredRevenue TotalAssets CurrentDebt LongTermDebt InterestExpense InterestIncomeNonOperating InterestIncome StockBasedCompensation RepurchaseOfCapitalStock CashDividendsPaid Goodwill OtherIntangibleAssets RepaymentOfCapitalLeaseObligations FinanceLeasePrincipalPayments'.split());BASES_A=BASES_Q;TYPES=tuple(_bS+b for b in BASES_Q)+tuple('annual'+b for b in BASES_A)+tuple(p+b for b in('NonCurrentDeferredRevenue','NetIncomeContinuousOperations','NetIncomeDiscontinuousOperations','CashFlowFromContinuingOperatingActivities','IssuanceOfCapitalStock')for p in(_bS,'annual'))+tuple('trailing'+b for b in('TotalRevenue','OperatingRevenue','GrossProfit','OperatingIncome','NetIncome','OperatingCashFlow','FreeCashFlow'));URL=_bx+'ws/fundamentals-timeseries/v1/finance/timeseries/{symbol}?symbol={symbol}&type={types}&period1={p1}&period2={p2}&merge=false';NON_SEC_SUFFIXES=tuple(s for s,m in cp.markets_registry().items()if m['non_sec']);url_for,url_windows_for=lambda symbol,p1,p2:URL.format(symbol=_qt(symbol),types=','.join(TYPES),p1=p1,p2=p2),lambda symbol,now_ts:(url_for(symbol,now_ts-8*365*86400,now_ts-487*86400),url_for(symbol,now_ts-4*365*86400,now_ts))
def parse(raw):
 a={}
 for e in D0(raw.decode())['timeseries'][_cb]or[]:
  for b in TYPES:
   if c:=[{_aU:i[_aU],_cN:i.get(_cN),_aQ:{'raw':float(i[_aQ]['raw'])}}for i in e.get(b)or[]if i and _7((i.get(_aQ)or{}).get('raw'),(int,float))and not _7(i[_aQ]['raw'],bool)]:a[b]=sorted(c,key=lambda r:r[_aU])
 for d,s in(_cm,'quarterlyOperatingRevenue'),(_cq,'annualOperatingRevenue'):
  if not a.get(d)and a.get(s):a[d]=a[s]
 _req(any(r[_aQ]['raw']>0 for k in(_cm,_cq,'trailingOperatingRevenue','trailingTotalRevenue')for r in a.get(k,[])),'NO_REVENUE_ROWS');return a
def merge_series(old,new,max_quarters=20,max_annuals=8):return{b:[a[d]for d in sorted(a)[-(max_quarters if b.startswith(_bS)else max_annuals):]]for b in sorted(set((old or{}).keys())|set(new.keys()))if(a:={str(r[_aU]):r for g in((old or{}).get(b)or(),new.get(b)or())for r in g if _7(r,dict)and r.get(_aU)})}
_a8=ROOT/_br/_ck;_O=ROOT/_aq/_aJ/'v21'/_cf;_a3=ROOT/_aq/_aJ/'v3'/_cJ;_w='v346-prices-fx-v1';SHARD_SCHEMA=_co;PROVIDER_ID='yahoo_finance_daily_prices';_q='Yahoo Finance adjusted daily close (unofficial)';T05_USER_AGENT='InvestorIntelligence/12.0.0 (+public-research)';YAHOO_USER_AGENT='Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36';_ua_for_url=lambda url:YAHOO_USER_AGENT if(urllib.parse.urlsplit(str(url)).hostname or'').lower().endswith('.yahoo.com')else T05_USER_AGENT;BENCHMARKS='QQQ','SOXX';TARGET_CURRENCIES=tuple('TWD KRW JPY EUR SEK CAD GBP HKD AUD CHF INR SGD DKK NOK ISK CNY BRL NZD MXN ZAR ILS MYR IDR THB PLN SAR'.split());_h='https://www.ecb.europa.eu/stats/eurofxref/eurofxref-daily.xml';_b0='http://www.ecb.int/vocabulary/2002-08-01/eurofxref';_z=_bx+'v8/finance/chart/{symbol}?period1={period1}&period2={period2}&interval=1d&events=div%2Csplits';_b1=_bx+'v8/finance/chart/{pair}?range=5d&interval=1d';_n=.55;_b8=3;_j=1.,2.;_i=.6;_B=100000;MAX_CACHE_AGE=timedelta(4);COMPATIBLE_PRICE_MARKETS=tuple('US TAIWAN SWEDEN EUROPE JAPAN KOREA UK HK CANADA'.split());SUFFIX_MARKET_CURRENCY={s:(m.get('price_market',m[_au]),m.get('quote_ccy')or m['ccy'])for s,m in cp.markets_registry().items()};SHARES_TAGS=('dei','EntityCommonStockSharesOutstanding',_bh),('us-gaap','CommonStockSharesOutstanding',_bh),('ifrs-full','NumberOfSharesIssued',_bh),('us-gaap','WeightedAverageNumberOfDilutedSharesOutstanding','diluted_weighted_average');_a4=2,3,4,5,10;_e0=lambda:cp.utc_now(floor_sec=True);_iso=cp.utc_iso;_K=_jo;_a1=lambda e,d,n:None if len(f:=[c for c in e[-(n+1):]])<n+1 or any(not(_7(c,(int,float))and not _7(c,bool)and c>0)for c in f)else round(statistics.stdev([math.log(b/a)for a,b in zip(f,f[1:])])*math.sqrt(d)*1e2,1);SUBUNIT_CCY={'GBX':'GBP','ZAC':'ZAR','ILA':'ILS'}
def normalize_quote_currency(raw,fallback=_ap):return'GBX'if(s:=str(raw if raw is not None and str(raw).strip()else fallback).strip())in('GBp','GBx','GBX')else s.upper()
def symbol_market_currency(symbol):return SUFFIX_MARKET_CURRENCY.get('.'+a.rsplit('.',1)[1],('US',_ap))if'.'in(a:=symbol.strip().upper())else('US',_ap)
def _a7(b):a=__import__('core_primitives');return a.price_target_symbols(b)
def load_adr_map(path=_a8):
 c={}
 for a,b in sorted((_rj(path).get(_bV)or{}).items()):
  if(e:=str(b['adr']).strip().upper())and(d:=_5(b['ratio']))is not None:c[e]={'listing':a,'ratio':d,_bY:b.get(_bY),_bM:[*c.get(e,{}).get(_bM,[]),a]}
 return c
class RateLimiter:
 _lock=threading.Lock()
 def __init__(self,min_interval=_n,*,monotonic_fn=time.monotonic,sleep_fn=time.sleep):self.min_interval,self._monotonic,self._sleep,self._last=max(0.,float(min_interval)),monotonic_fn,sleep_fn,None
 def wait(self):
  with self._lock:
   a=self._monotonic()
   if self._last is not None and(b:=self.min_interval-(a-self._last))>0:self._sleep(b);a=self._monotonic()
   self._last=a
_ctx=functools.cache(lambda:(b:=ssl.create_default_context(),_try(lambda:b.load_verify_locations(cafile=__import__('certifi').where()),None,ImportError))[0])
def default_http_fetch(url,*,timeout=30.):
 with urllib.request.urlopen(urllib.request.Request(url,headers={_cW:_ua_for_url(url),'Accept':'application/json, application/xml, text/xml, */*'}),timeout=timeout,context=_ctx())as a:return a.read(),a.headers.get('Content-Type','application/octet-stream')
_yahoo_failover_url=lambda url,attempt:url if attempt<=0 or attempt%2==0 else url.replace(_bx,_by,1)if url.startswith(_bx)else url.replace(_by,_bx,1)if url.startswith(_by)else url
def _m(i,d,h,*,c=_b8,e=time.sleep):
 b=None
 for f in(a for a in range(max(1,c))if(a and e(_j[min(a-1,len(_j)-1)]),h.wait())):
  try:return d(_yahoo_failover_url(i,f))
  except urllib.error.HTTPError as g:b=g;g.code in(400,401,403,404,410)and(_ for _ in()).throw(g)
  except(http.client.HTTPException,OSError)as g:b=g
 assert b is not None;raise b
def _I(f):_req('<!DOCTYPE'not in(d:=f.decode()).upper()and'<!ENTITY'not in d.upper(),'ECB_XML_DTD_FORBIDDEN');_req((a:=next((i for i in ET.fromstring(d).iter(f'{{{_b0}}}Cube')if i.attrib.get('time')),None))is not None,'ECB_XML_DATE_MISSING');b=str(a.attrib['time']).strip();_DI(b);c={'EUR':1.,**{e:g for h in a if _fl('[A-Z]{3}',e:=h.attrib.get(_as,'').strip().upper())and(g:=_5(h.attrib.get('rate','').strip(),allow_str=True))}};_req(_ap in c,'ECB_XML_USD_MISSING');return b,c
def sync_fx_to_pit_store(fx_doc,*,pit_conn=None,db_path=None):
 if not _7(d:=((fx_doc.get('fx')if _7(fx_doc.get('fx'),Mapping)else fx_doc)or{}).get(_bw)if _7(fx_doc,Mapping)else None,Mapping)or pit_conn is None and db_path is None or not(e:=[{'ccy':str(c).upper(),'rate_date':a[_aK],_aj:a[_aj],'source_id':str(a.get(_an)or't05_fx')}for c,a in d.items()if _7(a,Mapping)and cp.canonical_day(a.get(_aK))and _5(a.get(_aj))is not None]):return 0
 import global_universe as gps;b=pit_conn if pit_conn is not None else gps.connect(db_path)
 try:return gps.upsert_fx_daily(b,e)
 finally:pit_conn is None and gps.close_safely(b)
def _W(*,t,j,n,g=TARGET_CURRENCIES,l=time.sleep,k=None):
 i=_iso(t);d={_ap:{_aj:1.,_aK:t.date().isoformat(),_an:'identity',_aG:None}};h={};e=None;f=None;b={};a=None
 try:
  a,b=_I(_m(_h,j,n,e=l)[0])
  if e is None and _ap in b:e=b[_ap];f=a;d['EUR']={_aj:round(e,8),_aK:a,_an:'eu_ecb_eurofxref_daily',_aG:_h}
 except Exception as r:h['ecb_daily_xml']=type(r).__name__
 _5(e)and b and(o:=_5(b.get(_ap,e)))and[d.__setitem__(m,{_aj:o/u,_aK:a or f,_an:'eu_ecb_fx_reference_cross',_aG:_h})for m in sorted(set(g)|set(b))if m not in d and(u:=_5(b.get(m)))]
 for m in(c for c in g if c not in d):
  try:
   q=f'{m}USD=X'
   if p:=_s(_m(_b1.format(pair=_qt(q)),j,n,e=l)[0])[_aD]:d[m]={_aj:round(p[-1][1],10),_aK:p[-1][0].isoformat(),_an:'yahoo_fx_fallback_unofficial',_aG:f'{_d0}quote/{q}'}
   else:h[m]='YAHOO_FX_EMPTY'
  except Exception as r:h[m]=type(r).__name__
 s={'base':_ap,_aa:i,'ecb_as_of':f or a,_bw:d,'errors':h}
 if k is not None:sync_fx_to_pit_store(s,pit_conn=k)
 return s
def _sess(r,now):
 # (bar day fn, unfinished day to drop, finished day whose null close regularMarketPrice may fill)
 m=r.get(_aL)or{};o=int(_l(m.get('gmtoffset'))or 0);D=lambda t:datetime.fromtimestamp(t+(o if t%86400 else 0),_ac).date();e=_b3(r);t=m.get('regularMarketTime')
 if now and not e:d=D(now);return D,None if bar_final(symbol_market_currency(str(m.get(_am)or''))[0],str(d),datetime.fromtimestamp(now,_ac))else d,None
 if not now:return D,None,None
 l=now<e+1200;return D,D(e)if l else None,D(t)if type(t)is int and _5(m.get('regularMarketPrice'))and(D(t)<D(e)or not l)else None
def _s(m,now=None):
 e=(D0(m.decode()).get('chart')or{}).get(_cb)or[];_req(e and _7(e[0],dict),_bD);h=e[0];f=h.get('timestamp')or[];l=h.get(_cS)or{};b=(l.get(_bo)or[{}])[0].get(_bo);a=(l.get('quote')or[{}])[0].get('close');_req(b is not None,'ADJUSTED_HISTORY_UNAVAILABLE');_req(len(f)==len(b)and len(f)<=4096,_cn);g={};c=0;D,x,y=_sess(h,now);q=(h.get('events')or{}).get(_K14)
 for i,n in enumerate(f):
  d=D(n)if type(n)is int else None
  if d and d==x:continue
  j=d and _5(b[i]);v=_5(a[i])if _7(a,list)and i<len(a)else None
  if d and d==y and j is None:j=v=_5(h[_aL]['regularMarketPrice'])
  if j is None:c+=1
  else:g[d]=j,v
 return{_aL:h.get(_aL)or{},_aD:[(d,*g[d])for d in sorted(g)],_K14:{D(k[_k]):{_k:D(k[_k]).isoformat(),_bn:k.get(_bn),_bl:k.get(_bl),_cT:k.get(_cT)}for k in(q.values()if _7(q,dict)else())if _7(k,dict)and type(k.get(_k))is int},_bk:c}
_td=lambda a,b:sum(1 for i in range(1,abs((b-a).days)+1)if(min(a,b)+timedelta(i)).weekday()<5);_d9=lambda r,a,w=0.,e=True:bool((n:=_5(a.get(_bn)))and(d:=_5(a.get(_bl)))and abs(r*n/d-1.)<=(.05 if(m:=max(n/d,d/n))>=1.2 else.015 if m>=1.05 and e and abs(r-w)<1e-6 else-1));_S=lambda r:any(abs(r/k-1.)<=.03 or abs(r*k-1.)<=.03 for k in _a4)
def _E(g,j,b,d=False):
 f=[];a=[];m=lambda l,h,v,w,k:{_aA:l,_k:h.isoformat(),'adj_move_pct':round(v*1e2,2),'raw_move_pct':round(w*1e2,2),'split_event':k}
 for i in range(1,len(g)):
  (_,o,q),(h,n,p)=g[i-1],g[i];c=abs(n/o-1.);e=abs(p/q-1.)if q and p else abs(n/o-1.);k=next((s for u,s in j.items()if _td(h,u)<=2),None);r=_S(n/o);u=lambda:{_k:h.isoformat(),'move_pct':round((p/q-1. if e>=c and q and p else n/o-1.)*1e2,2)}
  if(c>b or k and(_S(n/o)or _d9(n/o,k,q and p and p/q or 0.,k.get(_k)==str(h))))and(k or not d):return m('SPLIT_UNADJUSTED_OUTLIER'if k else _bz,h,c,e,k),f,a
  if d and r and not k:f.append({**u(),_bi:True});continue
  if max(c,e)<=b:continue
  if e>b and c<=b and k:a.append(k);continue
  if not d:return m(_bz,h,c,e,None),f,a
  f.append(u())
 if g:t={s[_k]for s in a};a+=[k for u,k in sorted(j.items())if g[0][0]<=u<=g[-1][0]and k[_k]not in t]
 return None,f,a
_P=lambda c,b,a=_i:(lambda q,_,v:(q,v))(*_E(c,b,a));assess_outliers=lambda bars,splits,threshold=_i:_E(bars,splits,threshold,True)
def _jump_sy(info,jumps):
 if not _7(info,Mapping):return None
 sy0=_l(info.get(_bO));ok0=info.get(_cs)is True or sy0 is not None and-.25<=sy0<=.35
 if not jumps:return(sy0 if sy0 is not None else 0.)if ok0 else None
 ss=info.get(_cG);sr=sorted((d,v)for r in(ss if _7(ss,list)else())if _7(r,(list,tuple))and len(r)==2 and(d:=_hm(r[0]))is not None and(v:=_5(r[1])))
 if not sr and ok0 and(d0:=_hm(info.get(_cu)))is not None and(d1:=_hm(info.get(_ad)))is not None and d0<d1:sr=[(d0,1.),(d1,1.+(0. if sy0 is None else sy0))]
 if not sr:return None
 ws=0.
 for j in jumps:
  if not _7(j,Mapping)or(jd:=_hm(j.get(_k)))is None:return None
  b0,a0=max(((d,v)for d,v in sr if d<jd and(jd-d).days<=460),default=None),min(((d,v)for d,v in sr if d>=jd and(d-jd).days<=460),default=None)
  if b0 is None or a0 is None or(a0[0]-b0[0]).days>460 or not-.25<=(r0:=a0[1]/b0[1]-1.)<=.35:return None
  if abs(r0)>abs(ws):ws=r0
 return ws
def adjudicate_price_jumps(root,symbol,bars,splits,jumps,shares_info=None):
 if not jumps:return False,[],'NO_JUMPS'
 if(sy:=_jump_sy(shares_info,jumps))is None:return False,list(jumps),'SUSPECT_SPLIT_OR_DISCONTINUOUS_SHARES'
 cj=[{k:v for k,v in j.items()if k!=_bi}for j in jumps]
 if abs(sy)<=.2 or not any(j.get(_bi)for j in jumps):return True,cj,_ch
 c=max(jumps,key=lambda j:str(j[_k]));r=cp.system_one_decide({_am:str(symbol or'').upper(),_aD:len(bars or()),_K14:len(splits or{}),_bO:round(sy,6),'jump':c},{'v':{'type':_bt,'question':'Genuine fundamental repricing or 3:2 split with buyback?','criteria':{_bZ:'Genuine price move with continuous shares.',_bQ:'Unrecorded split or distribution.'}}},root=root,cross_check=True,fallback={'v':{'type':_bt,_bt:_bZ,'probabilities':{_bZ:1.,_bQ:0.},_cU:1.}});a=(r.get('answers')or{}).get('v')or{};ok=r.get(_ao)=='FALLBACK'or r.get(_ao)=='OK'and not(a.get(_bt)==_bQ and(_l(a.get(_cU))or 0.)>=.75);return ok,cj if ok else list(jumps),_ch if ok else'QUARANTINED_WINDOW'
def mask_jump_windows(metrics,jumps,*,shares_continuous=False):
 a=dict(metrics)
 if not jumps:return a
 c=max(jumps,key=lambda j:str(j[_k]))
 n=f"含 {c['date']} 單日 {c['move_pct']:+.0f}%{(f' 等 {len(jumps)} 次跳動'if len(jumps)>1 else'')}"
 if shares_continuous:a[_ag]=n+'，股數連續已查核';return a
 b=[str(j[_k])for j in jumps];had_c2=a.get(_ah)is not None;r2_0=_l(a.get(_az))
 for k in _al,_aI,_az:
  if(e:=a.get(k+'_start'))is not None and any(e<=d for d in b):a.update({k:None})
 a[_ah]=None if a.get(_az)is None else a.get(_ah);a[_aO]=None if a.get(_bf)is not None and any(a[_bf]<=d for d in b)else a.get(_aO)
 if a.get(_ah)is None and(had_c2 or(d1:=_hm(a.get(_ad)))is not None and(d0:=_hm(a.get(_bg)))is not None and(d1-d0).days>=725 and(r2_0 is None or r2_0>-1.)):rr=dict(a.get(_cF)or{});rr[_ah]='DISTRIBUTION_IN_WINDOW';a[_cF]=rr
 a[_ag]=n+'，已查核'+('（疑似未還原分割，無分割事件佐證）'if c.get(_bi)else'');return a
def _a(n,*,h=None,g=None):
 b=[(d,a)for d,a,_ in n];r={_ad:None,_aB:None,_cE:None,_bN:None,_al:None,_cK:None,_aI:None,_cL:None,_az:None,_cM:None,_ah:None,_aO:None,_bf:None,_aP:_cO}
 if not b:return r
 e,f=b[-1];u=long_term_returns(b,h,g or request_start(e,years=3));E=_g(h[_K18])if h else None
 if not(q:=[(d,c)for d,c in b if E is None or d>=E]):return r
 def j(days):return w[-1]if(w:=[(d,c)for d,c in q if d<=e-timedelta(days)])and(e-q[0][0]).days>=days-5 else None
 z=j(182);m=j(365);t=j(730);D,y,s=(_l(f/a[1]-1.)if a else None for a in(z,m,t));p=_l((1.+s)**.5-1.)if s is not None and s>-1. else None;o=None;i=None
 if m and 360<=(e-m[0]).days<=370:
  i=m[0].isoformat();l=0.;k=0.
  for d,c in(x for x in q if x[0]>=m[0]):l=max(l,c);k=min(k,(c-l)/l)if l>0 else k
  o=round(k,6)
 A=n[-1][2];C=n[-2][2]if len(n)>=2 else None;B=A if A is not None else f;v=C if A is not None and C is not None else b[-2][1]if len(b)>=2 else None;return{_ad:e.isoformat(),_aB:round(B,6),'adjusted_close':round(f,6),_cE:round(v,6)if v is not None else None,_bN:round((B/v-1.)*1e2,3)if v and v>0 else None,_al:round(D,6)if D is not None else None,_cK:z[0].isoformat()if z else None,_aI:round(y,6)if y is not None else None,_cL:m[0].isoformat()if m else None,_az:round(s,6)if s is not None else None,_cM:t[0].isoformat()if t else None,_ah:round(p,6)if p is not None else None,_aO:o,_bf:i,_aP:u[_aP],_bg:u[_bg],_bB:u[_bB]}
def extract_sec_dei_shares(facts,today=None):
 if not _7(b:=facts.get(_aY),Mapping):return None
 t=today or _e0().date();C=[]
 for f,e,c in SHARES_TAGS:
  pts={}
  for r in((b.get(f)or{}).get(e)or{}).get('units',{}).get(_aX)or[]:
   if _7(r,Mapping)and(h:=_5(r.get('val')))and cp.canonical_day(g:=str(r.get('end')or''))and cp.canonical_day(d:=str(r.get('filed')or''))and max(g,d)<=str(t):
    if g not in pts or(d,h)>pts[g]:pts[g]=d,h
  if pts:C.append((max(pts),f,e,c,pts))
 m=max(C)[0]if C else''
 if not C or(t-_DI(m)).days>400:return None
 for g0,f,e,c,pts in C:
  if(_DI(m)-_DI(g0)).days<=200:d0,h0=pts[g0];dt0=_DI(g0);pri=min(((abs((dt0-_DI(gp)).days-365),gp,vp)for gp,(_,vp)in pts.items()if 270<=(dt0-_DI(gp)).days<=460 and vp>0),default=None);sy=round(h0/pri[2]-1.,6)if pri else None;ss=[[g,vp]for g,(_,vp)in sorted(pts.items())[-24:]];return{_aX:h0,_ad:g0,'filed':d0,'tag':f'{f}:{e}','basis':c,_an:'SEC_EDGAR_DEI',_cG:ss,**({_cu:pri[1],'shares_prior':pri[2],_bO:sy,_cs:-.25<=sy<=.35}if pri and sy is not None else{})}
def _C(e,*,a=_O,b=_a3,root=None,today=None):
 rt=Path(root)if root is not None else a.parents[3]if len(a.parents)>=4 else ROOT;ca=rt.resolve().parent/'Cache';d={}
 for tp in a,ca/'sec_companyfacts/company_tickers_exchange.json',ca/'sec_companyfacts/company_tickers.json':
  if tp.is_file():
   for c0,t0,_,_ in _try(lambda p=tp:cp.iter_sec_tickers(_rj(p)),(),(OSError,ValueError,KeyError,TypeError)):d.setdefault(t0.upper(),c0)
 su=cp.safe_read_json(rt/'data/cache/sec_universe/latest.json',{})
 for k,v in(((su.get('payload')if _7(su,Mapping)and _7(su.get('payload'),Mapping)else su).get('records')if _7(su,Mapping)else None)or{}).items():
  if _7(v,Mapping)and v.get('t')and str(k).isdigit():d.setdefault(str(v['t']).upper(),int(k))
 if not d:return{}
 out,pd={},ca/'sec_pit'
 for sym in e:
  if(c:=d.get(u:=str(sym or'').upper()))is None:continue
  doc=next((x for fp in(b/f'CIK{c:010d}.json',ca/'sec_companyfacts/ciks'/f'CIK{c:010d}.json')if fp.is_file()and _7(x:=cp.safe_read_json(fp),Mapping)),None)
  if doc is None and pd.is_dir()and _7(rc:=_try(lambda c=c:pit_store.read(pd,c),None,Exception),Mapping)and _7(rc.get(_aY),Mapping):doc={_ai:c,_aY:rc[_aY]}
  if _7(doc,Mapping)and(g:=_try(lambda d0=doc:extract_sec_dei_shares(d0,today),None,Exception)):out[u]=g
 return out
def compute_market_cap(price_local,fx_usd_per_unit,shares_info,*,adr_ratio=None,splits=None,asof=None):
 if price_local is None or(a:=_5(shares_info.get(_aX))if shares_info else None)is None:return{_cv:None,_be:None,_aX:None,_cw:None,_cH:None,'adr_ratio':adr_ratio}
 # an ADR split is not a split of its ordinary share
 if adr_ratio is None and(f:=_hm(shares_info.get('filed')or shares_info.get(_ad)))and(q:=_hm(str(asof))):
  for k,s in(splits or{}).items():
   if f<k<=q and(n:=_5(s.get(_bn)))and(m:=_5(s.get(_bl))):a=a*n/m
 c=str(shares_info.get('basis')or _bh);d=a/adr_ratio if adr_ratio is not None and adr_ratio>0 and adr_ratio!=1. and c!='ads'else a;b=round(price_local*d,2);return{_cv:b,_be:round(b*fx_usd_per_unit,2)if _5(fx_usd_per_unit)else None,_aX:a,_cw:d,'shares_asof':shares_info.get(_ad),'shares_basis':c,_cH:shares_info.get(_an)or shares_info.get('tag'),'adr_ratio':adr_ratio}
def _tw_alt(l,Y,f,G,e,t):a,_,b=l.rpartition('.');n=f'{a}.{"TW"if b=="TWO"else"TWO"}';return _try(lambda:r if(r:=(lambda W:(W,_s(W,t)))(_m(Y.replace(_qt(l),_qt(n),1),f,G,e=e)[0]))[1][_aD]else None)
def _pit_fb(root,l,ccy,asof_iso):
 db=Path(root)/'data/cache/global_pit.sqlite'
 if not db.is_file():return None
 def _go():
  con=pit_store.connect(db,readonly=True);Q='SELECT trade_date,adj_close,close,ccy FROM prices_daily WHERE symbol=? AND trade_date<=? ORDER BY trade_date'
  try:
   rows=con.execute(Q,(l,asof_iso)).fetchall()
   if not rows and l.endswith(('.TW','.TWO')):a,_,b=l.rpartition('.');rows=con.execute(Q,(f'{a}.{"TWO"if b=="TW"else"TW"}',asof_iso)).fetchall()
   bs=[(_DI(d),float(ac if ac is not None else cl),float(cl if cl is not None else ac))for d,ac,cl,_ in rows if(ac or cl)and(ac or cl)>0];return(b'PIT_FALLBACK',{_aD:bs,_K14:{},_aL:{_as:rows[-1][3]or ccy},_bk:0})if bs and(_DI(asof_iso)-max(bs)[0]).days<=10 else None
  finally:con.close()
 return _try(_go)
def collect_prices_fx(*,now=None,symbols=None,fetch_fn=default_http_fetch,shares_map=None,lineage_map=None,adr_map=None,min_interval=_n,monotonic_fn=time.monotonic,sleep_fn=time.sleep,root=ROOT,pit_conn=None,deadline=None):
 i=(now or _e0()).astimezone(_ac).replace(microsecond=0);_req(price_gate.price_provider_admitted(PROVIDER_ID,root,today=i.date()),'YAHOO_PRICES_PROVIDER_NOT_ADMITTED',price_gate.PublicPricesProviderError);G=RateLimiter(min_interval,monotonic_fn=monotonic_fn,sleep_fn=sleep_fn);y=list(symbols)if symbols is not None else _a7(root);T=dict(adr_map)if adr_map is not None else load_adr_map(root/_br/_ck);lineage_map=_try(lambda:load(root/_br/_cj),{})if lineage_map is None else lineage_map;u=_C(y,a=root/_aq/_aJ/'v21'/_cf,b=root/_aq/_aJ/'v3'/_cJ,root=root,today=i.date())
 if shares_map:u.update({k.upper():dict(v)for k,v in shares_map.items()})
 C=_W(t=i,j=fetch_fn,n=G,l=sleep_fn,k=pit_conn)
 if pit_conn is None and Path(root).resolve()!=ROOT.resolve()and(O:=Path(root)/_aq/_aJ/'global_pit.sqlite').is_file():sync_fx_to_pit_store(C,db_path=O)
 z=C[_bw];h=request_start(i.date(),years=3);p2=int(i.timestamp());p1=int(datetime(h.year,h.month,h.day,tzinfo=_ac).timestamp());q=lambda l,K,B,st,Z,**Q:{_am:l,_au:K,_as:B,_ak:_bU,_ao:st,_aA:Z,_an:_q,_aG:f'{_d0}quote/{l}',**Q};yp=Path(root)/'data/cache/yahoo_rate_state.json';yl=fetch_fn is default_http_fetch;ad=i.date().isoformat()
 def x(l):
  K,F=symbol_market_currency(l);Y=_z.format(symbol=_qt(l),period1=p1,period2=p2);cd=yl and yahoo_cooldown(path=yp)>0;alt=lambda:(_tw_alt(l,Y,fetch_fn,G,sleep_fn,p2)if K==_bp and not cd else None)or(_pit_fb(root,l,F,ad)if yl else None)
  try:_req(not cd,'YAHOO_COOLDOWN');W,_=_m(Y,fetch_fn,G,e=sleep_fn);w=_s(W,p2);yl and yahoo_mark(False,path=yp)
  except Exception as X:
   yl and getattr(X,'code',0)==429 and yahoo_mark(True,path=yp)
   if not(V:=alt()):return q(l,K,F,_aR,type(X).__name__)
   W,w=V
  if not w[_aD]and(V:=alt()):W,w=V
  p=w[_aD];B=normalize_quote_currency(w[_aL].get(_as),F)
  if not p:return q(l,K,B,'EMPTY_HISTORY','NO_BARS')
  g,A=_P(p,w[_K14]);m=[];e=None
  if g is None or g[_aA]==_bz:
   g,m,A=assess_outliers(p,w[_K14])
   if g is None and m and m[-1][_k]==p[-1][0].isoformat():e=m.pop();p=p[:-1]
  if g is not None:return q(l,K,B,_cR,g[_aA],quarantine=g)
  sc_ok,m,_=adjudicate_price_jumps(root,l,p,w[_K14],m,u.get(l))if m else(False,[],'NO_JUMPS');f=mask_jump_windows(_a(p,h=lineage_map.get(l),g=h),m,shares_continuous=sc_ok)if m else _a(p,h=lineage_map.get(l),g=h);f[_ag]=(f.get(_ag,'')+'；'if m else'')+f"最新報價跳動未確認（{e['date']} 單日 {e['move_pct']:+.0f}%，沿用前一日收盤）"if e else f.get(_ag);not e and _ag in f and f[_ag]is None and f.pop(_ag,None)
  if f[_ad]is None or f[_aB]is None:return q(l,K,B,_cy,_cy)
  L=z.get(SUBUNIT_CCY.get(B,B));D=L[_aj]if L else None;M=(round(D*.01,10)if B in SUBUNIT_CCY else D)if D is not None else None;o=T.get(l);V=compute_market_cap(f[_aB],M,u.get(l),adr_ratio=o['ratio']if o else None,splits=w[_K14],asof=f[_ad]);P=W==b'PIT_FALLBACK';return{_am:l,_au:K,_as:B,_ak:_av,_ao:'OK',_an:'PIT prices_daily'if P else _q,_aG:None if P else f'{_d0}quote/{l}','source_sha256':_K(W),_aF:_iso(i),'bar_count':len(p),_bk:w[_bk],_K14:A,**({'outlier_jumps':m+([e]if e else[])}if m or e else{}),**({'hv30':hv}if not any(j[_k]>=p[max(0,len(p)-22)][0].isoformat()for j in m)and(hv:=_a1([a for _,a,_ in p],252,21))is not None else{}),**f,_cB:M,'closes_w':[[d.isoformat(),round(a,4)]for d,a,_ in p[::-1][:5*156:5][::-1]],'fx_source':L[_an]if L else None,'price_usd':round(f[_aB]*M,6)if M is not None else None,**V,**({'adr_underlying':o['listing'],'adr_name_zh':o.get(_bY)}if o else{})}
 t={P:x(P)for P in BENCHMARKS if deadline is None or monotonic_fn()<deadline};I=tuple('source source_url asof ret_6m ret_6m_start ret_1y ret_2y cagr_2y max_drawdown_12m drawdown_start'.split());c={};s=[]
 for l in y:
  if deadline is not None and monotonic_fn()>=deadline:R,J=symbol_market_currency(l);c[l]=q(l,R,J,_cz,'DEADLINE_EXCEEDED')
  else:
   E=x(l)
   if E[_ak]==_av:
    E[_bm]={n:{k:P[k]for k in I}for n in BENCHMARKS if(P:=t.get(n)or{}).get(_ak)==_av}
    for S,U in('relative_qqq_6m','QQQ'),('relative_soxx_6m','SOXX'):P=E[_bm].get(U);E[S]=round(E[_al]-P[_al],6)if E.get(_al)is not None and P and P.get(_al)is not None else None
   else:E.get(_ao)==_cR and s.append({_am:l,**E['quarantine']})
   c[l]=E
 N=sum(1 for r in c.values()if r[_ak]==_av);H=sum(1 for r in c.values()if r.get(_ao)==_cz);return{_at:_w,_aa:_iso(i),'age_stamp_epoch':int(i.timestamp()),'provider_id':PROVIDER_ID,_cI:price_gate.OPERATOR_ACCEPTED_STATUS,'audience':_cQ,'fx':C,_bm:t,'symbols':c,_cP:s,'summary':{'total_symbols':len(c),'quoted':N,'no_quote':len(c)-N,_cP:len(s),'skipped_deadline':H,'benchmarks_quoted':sum(1 for b in t.values()if b[_ak]==_av),'fx_currencies':sorted(z),'market_cap_populated':sum(1 for r in c.values()if r.get(_be)is not None)}}
_a6=tuple('price_usd market_cap_usd ret_6m ret_6m_start ret_1y ret_2y cagr_2y max_drawdown_12m drawdown_start relative_qqq_6m relative_soxx_6m adr_ratio'.split());_b2='price_usd',_be,_al,_aI,_ah,_aO;_V=lambda a,minimal=False:{_ak:_bU,_aA:a.get(_aA)or a.get(_ao)or _bU}if a.get(_ak)!=_av else{_ak:_av,**{k:a.get(k)for k in(_b2 if minimal else _a6)},**({_ag:a[_ag]}if a.get(_ag)else{})}
def build_sealed_price_shards(cache_doc,now,*,max_bytes=_B,include_extended_markets=False):
 if cache_doc.get(_at)!=_w or(s:=_ho(str(cache_doc.get(_aa)or''),strict_z=True))is None or not timedelta(minutes=-5)<=now.astimezone(_ac)-s<=MAX_CACHE_AGE:return{},{_aA:'SCHEMA_INVALID'if cache_doc.get(_at)!=_w else'TIMESTAMP_INVALID'if _ho(str(cache_doc.get(_aa)or''),strict_z=True)is None else'CACHE_STALE'}
 a={}
 for t,j in sorted((cache_doc.get('symbols')or{}).items()):a.setdefault(str(j.get(_au)or symbol_market_currency(t)[0]).upper(),[]).append(j)
 for _,j in sorted((cache_doc.get(_bm)or{}).items()):a.setdefault('US',[]).append(j)
 e=set(COMPATIBLE_PRICE_MARKETS);b={};d=[];n=[];p={c:f.get(_aj)for c,f in sorted(((cache_doc.get('fx')or{}).get(_bw)or{}).items())if _7(f,Mapping)and f.get(_aj)is not None}
 for g,o in sorted(a.items()):
  if not include_extended_markets and g not in e:d.append(g);continue
  h={str(r[_am]).upper():[r[_aB],r.get(_bN),r.get(_ad),r.get(_as),0]for r in o if r.get(_ak)==_av and r.get(_aB)is not None};l={_at:SHARD_SCHEMA,_au:g,_aa:str(cache_doc[_aa]),_cI:price_gate.OPERATOR_ACCEPTED_STATUS,'audience':_cQ,_ab:[{'id':_bc,_aN:_bx+'v8/finance/chart/',_aF:str(cache_doc[_aa]),_cd:_K(_jd(h).encode()),_c:len(h)}],_c:h}
  if(i:=next((q for m in('full','minimal','rows_only')if len((q:=_jd(dict(l)if m=='rows_only'else{**l,_cB:p,'metrics':{str(r[_am]).upper():_V(r,minimal=m=='minimal')for r in o}})).encode())<=max_bytes),None))is None:n.append(g)
  else:b[f'v213:prices:v1:{g}']=i
 return b,{'shard_count':len(b),'shard_bytes':{k:len(v.encode())for k,v in b.items()},'incompatible_markets':d,'oversized_markets':n}
_G=1.;_b=5e5;_d8=60;_e=20;_c4=10;HISTORY_YEARS=3;REBUILD_MAX_SECONDS=9e2;TOP_N=200;_d7={'0.3M':3e5,'0.5M':_b,'1M':1e6};_c3=frozenset(('DEFM14A','PREM14A','DEFM14C','SC TO-T','SC 14D9'));_a9=frozenset('25 25-NSE 15-12B 15F-12B 15F-12G 15F-15D'.split());_b7=re.compile('merger agreement|agreement and plan of merger|(?:scheme|plan) of arrangement|recommended (?:cash )?(?:offer|acquisition)|tender offer|to be acquired|business combination agreement',re.I);_b6=frozenset(('15-12G','15-15D'));_A=frozenset(('25','25-NSE','15-12B','15F-12B'));LIVE_OTC='LIVE_OTC';_N=3;_v=7200;_TICKER_OK=frozenset('ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789.-');_Z=lambda d:d.year*10000+d.month*100+d.day;_b5=lambda n:date(n//10000,n//100%100,n%100);_c6=lambda a,today:{'v':pit_store.VERSION,_ai:a,'at':today.isoformat(),'m':None,'i':[],'r':{},'c':None,_aY:{}}
def _e3(c,D):
 f={}
 for e in((c.get('events')or{}).get(_K14)or{}).values():
  b,a=(_l(e.get(k))if _7(e,dict)else None for k in(_bn,_bl))
  if b and a and b>0 and a>0 and b!=a and type(e.get(_k))is int:f[_Z(D(e[_k]))]=[b,a]
 return[[d,*f[d]]for d in sorted(f)]
def _b3(a):b=(((a.get(_aL)or{}).get('currentTradingPeriod')or{}).get('regular')or{}).get('end');return b if type(b)is int and b>0 else None
def _c1(c,a):k=c.get('k');b=c.get('re');return a is not None and type(k)is int and type(b)is int and k<b+1200<=a and a-k>=_v
def parse_bars_with_meta(raw,now=None):
 b=((D0(raw.decode()).get('chart')or{}).get(_cb)or[None])[0];_req(_7(b,dict),_bD);f=b.get('timestamp')or[];n=b.get(_cS)or{};q=(n.get('quote')or[{}])[0];g=q.get('close')or[];p=q.get('volume')or[];j=(n.get(_bo)or[{}])[0].get(_bo)or[];t=q.get('open')or[];m=q.get('high')or[];s=q.get('low')or[];_req(len(f)<=4096 and len(g)==len(f),_cn);e={};D,x,y=_sess(b,now);z=b.get(_aL)or{}
 for i,u in enumerate(f):
  if type(u)is not int or(q:=D(u))==x:continue
  w=q==y and _l(g[i])is None;c=_l(z['regularMarketPrice']if w else g[i])
  if c and c>0:d=_Z(q);a=_l(j[i])if i<len(j)else None;v=_l(z.get('regularMarketVolume')if w else p[i]if i<len(p)else None);o,h,r=(_l(l[i])if i<len(l)else None for l in(t,m,s));e[d]=[d,c,a if a and a>0 else c,int(v)if v and v>0 else 0,*([o,h,r]if o is not None and h is not None and r is not None and 0<r<=min(o,c)and max(o,c)<=h else())]
 s=_e3(b,D);return _sane([e[k]for k in sorted(e)],s),normalize_quote_currency(z.get(_as),'')or None,s,_b3(b)
_c7=lambda e,d,today:(lambda c,a:[a[k]for k in sorted(a)if k>=c])(_Z(request_start(today,HISTORY_YEARS)-timedelta(10)),{b[0]:b for b in e}|{b[0]:b for b in d})
def bars_file(bars_dir,ticker):_req(ticker and len(ticker)<=15 and set(ticker)<=_TICKER_OK and not ticker.startswith('.'),'UNIVERSE_TICKER_INVALID');return bars_dir/cp.bar_cache_name(ticker)
def prune_bars(bars_dir,live,now_ts,days=30.):return[]if(a:=_try(lambda:list(os.scandir(bars_dir)),exc=OSError))is None else sorted([cp.bar_cache_sym(e.name)for e in a if e.is_file()and e.name.endswith('.json')and cp.bar_cache_sym(e.name)not in live and now_ts-e.stat().st_mtime>days*864e2 and not Path(e.path).unlink(missing_ok=True)])
class SortedBars(list):
 __slots__='_sorted_ok',
 def __init__(self,it=(),*,sorted_ok=True):super().__init__(it);self._sorted_ok=sorted_ok
 def __setitem__(self,k,v):self._sorted_ok=False;return super().__setitem__(k,v)
 def append(self,v):self._sorted_ok=False;return super().append(v)
 def extend(self,it):self._sorted_ok=False;return super().extend(it)
 def insert(self,i,v):self._sorted_ok=False;return super().insert(i,v)
 sort=list.sort
def load_bars(bars_dir,ticker):return _hn(lambda:[]if not _7(a:=D0(bars_file(bars_dir,ticker).read_text('utf-8')),list)else SortedBars(a,sorted_ok=True)if(c:=0,bool(a)and all(type(b)is list and len(b)>=2 and type(b[0])is int and 19000101<=b[0]<=99991231 and b[0]>=c and[c:=b[0]]for b in a))[-1]else a,list,(OSError,ValueError))
_fetch_bars_with_meta=lambda ticker,fetch_fn,limiter,start,end,sleep_fn,now=None:(lambda a:parse_bars_with_meta(_m(_z.format(symbol=_qt(ticker),period1=a(start),period2=a(end)+86400),fetch_fn,limiter,e=sleep_fn)[0],now))(lambda d:int(datetime(d.year,d.month,d.day,tzinfo=_ac).timestamp()));fetch_bars=lambda ticker,fetch_fn,limiter,start,end,sleep_fn:_fetch_bars_with_meta(ticker,fetch_fn,limiter,start,end,sleep_fn)[0];_H=fetch_bars
def liquidity(bars,asof):return None if not(a:=[b for b in bars if b[0]<=_Z(asof)])else(lambda c,vs:(lambda d:{'last':_b5(a[-1][0]).isoformat(),'px':a[-1][1],_aE:round(d,2),'n60':len(c),'price_ok':a[-1][1]>=_G,'dv_ok':len(c)>=_e and d>=_b,'tiers':{k:len(c)>=_e and d>=v for k,v in _d7.items()}})(statistics.median(vs)if vs else 0.))(a[-_d8:],[b[1]*b[3]for b in a[-_d8:]if b[3]is not None])
def terminal_reason(recent,last_bar,today,sic=None):
 m=pit_store;p=(last_bar or request_start(today,HISTORY_YEARS))-timedelta(365);o=(last_bar or today)+timedelta(120);c=[];h=set();a=set();n=len(recent.get(_aM,[]))
 for b,j,i,l in zip(recent.get(_aM,[]),recent.get(_bP,[]),recent.get('items',[])or['']*n,recent.get('primaryDocDescription',[])or['']*n):
  b=='8-K'and a.update(str(i).split(','))
  if(k:=_hm(j))and p<=k<=o:c.append(('6-K DEAL'if b=='6-K'and _b7.search(str(l or''))else b,k));b=='8-K'and h.update(str(i).split(','))
 return'BANKRUPTCY'if'1.03'in h else'SPAC_SHELL'if sic in m.SPAC_SIC and'2.01'not in a else('MERGER'if any(f in _c3|{'6-K DEAL'}and g-timedelta(365)<=d<=g for f,d in c)else'DELISTED')if(e:=[d for f,d in c if f in _a9])and(g:=min(e))else'DEREGISTERED'if any(f in _b6 for f,_ in c)else _bd
def item_day(recent,item):return min(a)if(a:=[d for f,d,i in zip(recent.get(_aM,[]),recent.get(_bP,[]),recent.get('items',[])or['']*len(recent.get(_aM,[])))if f=='8-K'and item in str(i).split(',')and _7(d,str)and pit_store._DAY.fullmatch(d)])else None
def delisting_day(recent):return max(a)if(a:=[d for f,d in zip(recent.get(_aM,[]),recent.get(_bP,[]))if f in _A and _7(d,str)and pit_store._DAY.fullmatch(d)])else None
# true: terminal
_c5=lambda b,c,a:(t:=_7(c,urllib.error.HTTPError)and c.code in(400,404,410)or _7(c,ValueError)and str(c)in a,b.__setitem__('f',_N if t else b.get('f',0)+1))[0];_hold=lambda s,t:bool(t and s.get('f')and 0<=t-s.get('ak',0)<_v)
def _c2(a):c=[b[1]for b in a if len(b)>=4 and b[1]>0];return any(min(r)>=1.85 or max(r)<=.55 for t in range(1,len(c)-4)for r in[(c[t]/c[t-1],sum(c[t:t+5])/5/c[t-1])])
def _rebase(old,new,splits,prev):
 if not new or any(len(b)<4 for b in(*old,*new)):return False
 e={b[0]:b for b in new}
 for s,c,a in splits:
  if not(_5(c)and _5(a)):continue
  d=[b for b in old if b[0]<s];f=[b[1]/e[b[0]][1]for b in d if b[0]in e and e[b[0]][1]>0]
  if[s,c,a]not in prev and d and(f and abs(statistics.median(f)*a/c-1)<=.2 or new[0][0]>=s and new[0][1]>0 and abs(d[-1][1]/new[0][1]*a/c-1)<=.35):
   for b in d:b[1:3],b[3],b[4:]=[x*a/c for x in b[1:3]],int(round(b[3]*c/a)),[x*a/c for x in b[4:]]
 f=[(b,e[b[0]])for b in old if b[0]in e and min(b[1],b[2],e[b[0]][1],e[b[0]][2])>0]
 if not f:return bool(old)and old[-1][1]>0 and abs(new[0][1]/old[-1][1]-1)>.25
 k=statistics.median(n[2]/b[2]for b,n in f)
 for b in old:
  if b[0]<new[0][0]and abs(k-1)>.02:b[2]*=k
 return abs(statistics.median(b[1]/n[1]for b,n in f)-1)>.05
_PL=threading.Lock()
def refresh(ticker,state,bars_dir,fetch_fn,limiter,today,sleep_fn,repair=None,now_ts=None):
 f=dict(state or{})
 if _hold(f,now_ts):return f
 i=load_bars(bars_dir,ticker);h=None;j=request_start(today,HISTORY_YEARS);l=bool(i)and not f.get('sp_ok')and _c2(i)
 with _PL:
  if m:=l and bool(repair)and repair[0]>0:repair[0]-=1
 # Sunday bars are pre-v19 UTC-dated Sydney/Auckland sessions: rebuild once
 d=[]if m or ticker.endswith(('.AX','.NZ'))and any(_b5(b[0]).weekday()==6 for b in i)else[list(b)for b in i];n=lambda s:_fetch_bars_with_meta(ticker,fetch_fn,limiter,s,today,sleep_fn,*[now_ts]if now_ts else())if fetch_bars is _H else(fetch_bars(ticker,fetch_fn,limiter,s,today,sleep_fn),None,[]);e,q0,x=None,False,False
 try:
  a,h,o,*g=n(_b5(d[-1][0])-timedelta(7)if d else j)
  if d and _rebase(d,a,o,f.get('sp')or[]):a,h,o,*g=n(j);d=[]
  e=g[0]if g else None;c=_c7(d,a,today);f['f']=0;q0=True
  if o:={s[0]:s for s in[*(f.get('sp')or[]),*o]}:f['sp']=sorted(o.values())[-8:]
  if a and(m or not l):f['sp_ok']=1
 except(ValueError,OSError)as p:
  c=i;x=not _c5(f,p,(_bD,))
  if x and now_ts:f['ak']=int(now_ts)
 if c:write_cache_atomic(bars_file(bars_dir,ticker),c);f.update(s='OK',first=_b5(c[0][0]).isoformat(),n=len(c),**{k:v for k,v in(liquidity(c,today)or{}).items()if k in('last','px',_aE,'n60')},**{'c':h}if h else{});f.setdefault('u',f.get('last'))
 else:f['s']=_bK if f.get('f',0)>=_N else _aR
 # u: last success, a: last attempt
 f['a'if f['s']==_aR or c and x else'u']=today.isoformat()
 if now_ts is not None and q0:f.update(k=int(now_ts),**{'re':int(e)}if e else{})
 return f
def _c8(f,a,h,*,b,d=time.monotonic):
 j=pit_store;g=d();k=pit_store.listing(a);c=0;i=[(int(e.name[3:13]),e)for e in sorted((e for e in os.scandir(f)if e.is_file()and j.CIK_FILE.fullmatch(e.name)),key=lambda e:e.name)if int(e.name[3:13])not in k or k[int(e.name[3:13])]<e.stat().st_mtime]
 for l,e in i:
  if b is not None and d()-g>=b:break
  j.write(a,_hn(lambda:j.record(_rj(e.path),l,h,e.stat().st_mtime_ns),lambda:_c6(l,h),(OSError,ValueError,UnicodeError,AttributeError)));c+=1
 return{'scan':j.scan_all(a),_aV:c,_bR:len(i)-c,_aT:c==len(i)}
_Y=lambda h,n,d,g,i:(lambda e,a:([a.setdefault(c,o)for o,j in(('cohort',sorted(set(d))),('top200',list(g)))for c in j if c in e],[a.__setitem__(c,_cV)for _,_,c in sorted((-f.count('PASS'),-(l.get('c')or 0.),c)for c in sorted(e-set(a))for l in(n.get(f'{c:010d}')or{},)for f in([(l.get('r')or{}).get(r)for r in pit_store.SCAN_RULES],)if'FAIL'not in f and'PASS'in f)],(lambda b:(b,{**{k:sum(1 for c in b if a[c]==k)for k in('cohort','top200',_cV)},'cap':i,'dropped_by_cap':len(a)-len(b)}))(list(a)[:i]))[-1])({m[_ai]for m in h if not m.get('bt')},{})
def rebuild(lines_raw,ciks_dir,store_dir,today,*,historical,sic,last_tickers,names,cohort_tickers,top_ciks,cap,max_seconds,clock_fn=time.monotonic,listing=None):
 q=pit_store;f=clock_fn();j=_c8(ciks_dir,store_dir,today,b=max_seconds,d=clock_fn)
 if not j[_aT]:return{_aT:False,_aV:j[_aV],_bR:j[_bR],'seconds':round(clock_fn()-f,1)}
 a=j['scan'];g=q.parse_exchange_lines(lines_raw);d={x[_ai]for x in g};h=sorted(({int(k)for k in a}|set(historical))-d);e={c:[tuple(x)for x in a[f'{c:010d}']['i']]if f'{c:010d}'in a else None for c in d};e.update({c:[tuple(x)for x in a[f'{c:010d}']['i']]if f'{c:010d}'in a else[(historical[c]['lf'],historical[c][_aM])]for c in h});b=q.build(today,g,e,sic,[{_ai:c,_cc:last_tickers.get(c),_aZ:names.get(c)or(historical.get(c)or{}).get(_aZ,'')}for c in h],listing);o={x[_cc]:x[_ai]for x in g};l,n=_Y(b[_aW],a,[o[t]for t in cohort_tickers if t in o],top_ciks,cap);p=set(l);i=[{**{k:m[k]for k in(_ai,'filer',_aC)},**({'bt':True,'lf':(historical.get(m[_ai])or{}).get('lf'),**({'own':True}if m.get('own')else{}),**({'xd':m['xd']}if m.get('xd')else{})}if m.get('bt')else{}),**({'cand':True}if m[_ai]in p else{})}for m in b[_aW]];return{_aT:True,_ad:b[_ad],'receipt':{**b['receipt'],'candidates':n},_aW:i,_aV:j[_aV],'seconds':round(clock_fn()-f,1)}
_d3,plan,is_live,_a2=lambda ticker:int(_jo(ticker),16)%7,lambda members,names,today,now_ts=None:[t for*_,t in sorted({(_hold(names.get(t)or{},now_ts),u,not m.get('cand'),t)for m in members for t in m[_aC]for u in((names.get(t)or{}).get('u')or'',)if not u or u<today.isoformat()and(m.get('cand')or _d3(t)==today.weekday()or u<=(today-timedelta(8)).isoformat())or u==today.isoformat()and _c1(names[t],now_ts)})],lambda s:s.get('s')=='OK'and(_DI(s['u'])-_DI(s['last'])).days<=_c4,lambda entry,today:bool(entry and entry.get(_ar)and(entry[_ar]!=_bd or entry.get('tu','')>=(today-timedelta(30)).isoformat()))
def needs_terminal(m,names,today,terms=None):
 b=[names[t]for t in m[_aC]if t in names]
 if m.get('bt'):a=(terms or{}).get(f"{m['cik']:010d}");return False if m.get('own')and(m[_aC]and not b or any(s.get('s')==_aR for s in b))else True if a and'x301d'not in a else not any(is_live(s)for s in b)if a and a.get(_ar)==LIVE_OTC else not _a2(a,today)
 return bool(b)and not any(_a2(s,today)for s in b)and all(s.get('s')in('OK',_bK)for s in b)and not any(is_live(s)for s in b)
def _F(b,d,g=None):
 f=Counter();a=Counter()
 for m in b:
  for c in[d[t]for t in m[_aC]if t in d],:f[_aH if m[_aC]and not c or any(s.get('s')==_aR for s in c)else'REUSED_TICKER_REJECTED'if any(is_live(s)for s in c)and not m.get('own')else'PRICED'if any(s.get('s')=='OK'for s in c)else'PRICE_MISSING']+=1;a[next((e[_ar]for e in[(g or{}).get(f"{m['cik']:010d}"),*c]if e and e.get(_ar)),_aH)]+=1
 return{_aW:len(b),'outcome':dict(sorted(f.items())),'terminal':dict(sorted(a.items()))}
def settle(members,names,asof,terms=None):
 b=list(members);c=_F([m for m in b if m.get('bt')],names,terms);b=[m for m in b if not m.get('bt')];i=Counter();j=Counter();d=[];a=Counter();g=0;o=(asof-timedelta(_D)).isoformat()
 for m in b:
  n=[(t,names[t])for t in sorted(m[_aC])if t in names]
  if l:=[(t,s)for t,s in n if is_live(s)]:
   t,s=min(l,key=lambda x:(-x[1][_aE],x[0]));g+=len(l)-1
   if s['px']>=_G:j.update(k for k,v in _d7.items()if s['n60']>=_e and s[_aE]>=v)
   f='FLOOR_PRICE'if s['px']<_G else'FLOOR_LIQUIDITY'if s['n60']<_e or s[_aE]<_b else'ELIGIBLE'
   if f=='ELIGIBLE':d.append({_ai:m[_ai],_cc:t,'px':s['px'],_aE:s[_aE],'first':s['first']})
   i[f]+=1;a['HISTORY_2Y'if s['first']<=o else'RECENT_LISTING']+=1
  else:
   e=next((s[_ar]for _,s in n if s.get(_ar)and s[_ar]!=_bd),None);h=[s for _,s in n if s.get('s')in('OK',_bK)];i[f'TERMINAL_{e}'if e else(_bd if all(s.get(_ar)for s in h)else _cA)if h else _aH]+=1
   if e:a[f'TERMINAL_{e}']=a[f'TERMINAL_{e}']+1
 return{_ad:asof.isoformat(),_aW:len(b),'buckets':dict(sorted(i.items())),'duplicate_lines_dropped':g,'eligible':len(d),'tier_counts_price_ok':{k:j[k]for k in _d7},'history':dict(sorted(a.items())),'with_2y_or_reason_pct':round(100*sum(a.values())/len(b),2)if b else 0.,_aT:not(i[_aH]or i[_cA]or c['outcome'].get(_aH)or c['terminal'].get(_aH)),'floors':{'min_price':_G,'min_dollar_volume_60d':_b},'backtest_only':c,'eligible_rows':d}
import global_universe as pit_store
if __name__=="__main__":raise SystemExit(main())
