#!/usr/bin/env python3
_K0,_K1,_K2,_K3,_K4,_K5,_K6,_K7,_K8,_K9,_K10,_K11,_K12,_K13,_K14,_K15,_K16,_K17,_K18,_K19='schema','results','retrieved_at','generated_at','replace','feeds','status','%Y-%m-%dT%H:%M:%SZ','utf-8-sig','symbol','sha256','symbol_shards','body_sha256','token_shards','fallback_for','degraded_feeds','name_shards','NASDAQ STOCKHOLM','United Kingdom','canonical_suffix'
_U0,_U1,_U2,_U3,_U4,_U5,_U6,_U7,_U8,_U9,_U10,_U11,_U12,_U13,_U14,_U15,_U16,_U17,_U18,_U19,_U20,_U21,_U22,_U23,_U24,_U25,_U26,_U27,_U28,_U29,_U30,_U31,_U32,_U33,_U34,_U35,_U36,_U37,_U38,_U39,_U40,_U41,_U42,_U43,_U44,_U45,_U46,_U47,_U48,_U49,_U50,_U51,_U52,_U53,_U54,_U55,_U56,_U57,_U58,_U59,_U60,_U61,_U62,_U63,_U64,_U65,_U66,_U67,_U68,_U69,_U70,_U71,_U72,_U73,_U74,_U75,_U76,_U77,_U78,_U79,_U80='name','rows','market','suffix','pad','Name','mic','country','ccy','sym','Symbol','twse-listed','Code','tpex-emerging','hkex-zh','route','nasdaq-listed','tmx-tsx','b3-ibra','utf-8','User-Agent','Accept','tpex-listed','jpx-listed','krx-listed','euronext-equities','asx-listed','sse-listed','szse-listed','origin_url','acquired_at','Hong Kong','Stock Code','Referer','other-us-listed','lse-main-market','hkex-listed','xetra-listed','nse-listed','tmx-tsxv','sgx-listed','nasdaq-hel','nasdaq-cph','nasdaq-ice','six-listed','nzx-nzsx','utf-16-le','records','default','SecuritiesCompanyCode','Name (English)','Name of Securities','Euronext Paris','Euronext Amsterdam','Euronext Brussels','Euronext Lisbon','Euronext Milan','Euronext Dublin','Euronext Oslo','Nasdaq Nordic','NAME OF COMPANY','application/json','nasdaq-stockholm-main','nasdaq-stockholm-first-north','EURONEXT PARIS','EURONEXT BRUSSELS','BORSA ITALIANA','EURONEXT OSLO','NASDAQ HELSINKI','NASDAQ COPENHAGEN','NASDAQ ICELAND','xl/sharedStrings.xml','\\b(GDR|ADR|DEPOSITARY)\\b','instrumentListing','United States','v213-zh-names-v1','fallback_reason','--if-older-than-hours','retrieval_basis','config/company-zh-names-v1.json','?format=json&query='
import argparse,base64,csv,gzip,html,http.client,io,json,os,re,sys,time,unicodedata,urllib.request,zipfile,xml.etree.ElementTree as ET;from datetime import date,datetime,timedelta,timezone;from pathlib import Path;from stat import S_ISREG;ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT/'scripts'));import core_primitives as cp;_9,_an,_ao,_aw,_be,_ca,_ci,_du,_eh,_ep,_gr,_gz,_jk,_kk,_kr=(re.compile,timezone.utc,re.fullmatch,cp.sha256_hex,io.StringIO,cp.try_call,cp.parse_utc_iso,cp.req,cp.safe_read_json,re.search,cp.read_bounded_stream,cp.atomic_write_bytes,cp.try_do,cp.compact_json,re.sub);ORIGIN='https://www.sec.gov/files/company_tickers_exchange.json';_M='sec-ticker-acquisition-v1';MAX_BYTES=32*1024*1024;_e=4096;_d2=lambda a:(lambda b:[(_du(k not in b,'SEC_CACHE_DUPLICATE_KEY'),b.__setitem__(k,v))for k,v in a]and None or b)({});_c0=lambda _:_du(False,'SEC_CACHE_NONFINITE');sidecar_path=lambda cache:cache.with_suffix('.acquisition.json');_c8=lambda a:json.loads(a.decode(),object_pairs_hook=_d2,parse_constant=_c0)
def _y(b):_du(len(b)<=MAX_BYTES,'SEC_CACHE_TOO_LARGE');a=_c8(b);_du(isinstance(a,dict)and _K0 not in a and isinstance(a.get('fields'),list)and isinstance(a.get('data'),list),'SEC_CACHE_BODY_SCHEMA');return
def acquisition_bytes(body,acquired):_y(body);_du(acquired.tzinfo is not None and acquired.utcoffset()is not None,'SEC_CACHE_ACQUISITION');return _kk({_K0:_M,_U29:ORIGIN,_U30:acquired.astimezone(_an).strftime(_K7),_K12:_aw(body)}).encode()
def acquired_at(body,cache):
 _y(body)
 try:
  with sidecar_path(cache).open('rb')as d:
   if len((c:=d.read(_e+1)))>_e:return
   a=_c8(c);return None if not isinstance(a,dict)or set(a)!={_K0,_U29,_U30,_K12}or a[_K0]!=_M or(a[_U29]!=ORIGIN)or(not isinstance(a[_K12],str))or(_ao('[0-9a-f]{64}',a[_K12])is None)or(_aw(body)!=a[_K12])or(not isinstance((b:=a[_U30]),str))or(_ao('\\d{4}-\\d{2}-\\d{2}T\\d{2}:\\d{2}:\\d{2}Z',b)is None)else datetime.strptime(b,_K7).replace(tzinfo=_an)
 except(OSError,ValueError,UnicodeError,RecursionError):return
_a9=((_9('(?:\\bpreferred\\b|\\bpfd\\b|%\\s*pr\\b|\\bseries\\s+[a-z0-9]+\\s+pref|\\bpr[a-z]?\\b|\\b特別股\\b)',re.I),'PREFERRED_STOCK'),(_9('(?:\\bwarrant\\b|\\bwarrants\\b|\\bwt\\b|\\bwts\\b|\\b認購權證\\b|\\b認售權證\\b)',re.I),'WARRANT'),(_9('(?:\\bunits?\\b|\\bunt\\b)',re.I),'UNIT'),(_9('(?:\\brights?\\b|\\brts?\\b)',re.I),'RIGHTS'),(_9('(?:\\bamerican\\s+depositary\\s+shares?\\b|\\bads\\b|\\badr\\b|\\bdepositary\\s+shares?\\b)',re.I),'ADR'),(_9('\\b(?:common stock|ordinary shares?|common shares?)\\b',re.I),'COMMON_STOCK'));_g=lambda b,a:'ETF'if a else next((c for d,c in _a9 if d.search(b)),'REVIEW_REQUIRED')
def _eq_cls(n):return 'COMMON_STOCK'if(c:=_g(n,False))=='REVIEW_REQUIRED'else c
_h={'TPEx':{_U6:'ROCO',_U2:'TAIWAN',_U7:'Taiwan',_U8:'TWD',_U3:'.TWO',_U4:0,_U9:(_U49,'公司代號',_U12),_U0:('CompanyName','公司名稱',_U5)},'JPX':{_U6:'XTKS',_U2:'JAPAN',_U7:'Japan',_U8:'JPY',_U3:'.T',_U4:4,_U9:('Local Code','コード',_U12),_U0:(_U50,'銘柄名',_U5)},'KRX':{_U6:'XKRX',_U2:'KOREA',_U7:'Korea',_U8:'KRW',_U3:'.KS',_U4:6,_U9:('종목코드',_U12,_U10),_U0:('회사명',_U5),_U15:('시장구분',{'코스닥':'.KQ','KOSDAQ':'.KQ'})},'HKEX':{_U6:'XHKG',_U2:'HONG_KONG',_U7:_U31,_U8:'HKD',_U3:'.HK',_U4:4,_U9:(_U32,_U12),_U0:(_U51,_U5)},'LSE':{_U6:'XLON',_U2:'UK',_U7:'United Kingdom',_U8:'GBX',_U3:'.L',_U4:0,_U9:('tidm','TIDM',_U12),_U0:('issuername','Issuer Name',_U5)},'Xetra':{_U6:'XETR',_U2:'GERMANY',_U7:'Germany',_U8:'EUR',_U3:'.DE',_U4:0,_U9:('Mnemonic',_U10),_U0:('Instrument',_U5)},'Euronext':{_U6:'XPAR',_U2:'EUROPE',_U7:'Europe',_U8:'EUR',_U3:'.PA',_U4:0,_U9:(_U10,),_U0:(_U5,),_U15:('Market',{_U52:'.PA',_U53:'.AS',_U54:'.BR',_U55:'.LS',_U56:'.MI','Oslo Børs':'.OL',_U57:'.IR',_U58:'.OL'})},_U59:{_U6:'XSTO',_U2:'NORDIC',_U7:'Nordic',_U8:'SEK',_U3:'.ST',_U4:0,_U9:('symbol',_U10),_U0:('fullName',_U5),_U15:(_U2,{'Stockholm':'.ST','Helsinki':'.HE','Copenhagen':'.CO','Iceland':'.IC'})},'TSX':{_U6:'XTSE',_U2:'CANADA',_U7:'Canada',_U8:'CAD',_U3:'.TO',_U4:0,_U9:(_U10,'Root Ticker'),_U0:(_U5,'Company')},'ASX':{_U6:'XASX',_U2:'AUSTRALIA',_U7:'Australia',_U8:'AUD',_U3:'.AX',_U4:0,_U9:('ASX code',_U12),_U0:('Company name',_U5)},'SIX':{_U6:'XSWX',_U2:'SWITZERLAND',_U7:'Switzerland',_U8:'CHF',_U3:'.SW',_U4:0,_U9:(_U10,'ShortName'),_U0:('Company',_U5)},'NSE':{_U6:'XNSE',_U2:'INDIA',_U7:'India',_U8:'INR',_U3:'.NS',_U4:0,_U9:('SYMBOL',_U10),_U0:(_U60,_U5)}};_P=_9('^[A-Z0-9][A-Z0-9\\-&]{0,14}$')
def canonical_yahoo_ticker(venue,native_symbol,route_value=''):
 a=_h.get(venue);b=str(native_symbol or '').strip().upper()
 if a is None or not b:return
 b=_kr('[\\s./]+','-',b.rstrip('.'));b=b.zfill(a[_U4])if a[_U4]and b.isdigit()else b;c=next((s for k,s in a[_U15][1].items()if k.upper()==str(route_value or '').strip().upper()),None if venue in('Euronext',_U59)and route_value else a[_U3])if _U15 in a else a[_U3];return f'{b}{c}'if c and _P.fullmatch(b)else None
FORMS=frozenset('10-K 10-K405 10-KT 10-Q 20-F 40-F'.split());QUARTERS=12;_Y=20.0;URL='https://www.sec.gov/Archives/edgar/full-index/{year}/QTR{q}/form.gz';quarters=lambda today,n=QUARTERS:[(y,a+1)for y,a in(divmod(today.year*4+(today.month-1)//3-i,4)for i in range(n))];quarter_end=lambda year,q:date(year,3*q,1).replace(day=[31,30,30,31][q-1]);_b7=lambda a:(_ci(b.get('fetched'),strict_z=True)if isinstance((b:=_eh(a)),dict)else None)or datetime.min.replace(tzinfo=_an)
def parse(raw):
 c={}
 for e in(gzip.decompress(raw)if raw[:2]==b'\x1f\x8b'else raw).decode('latin-1').splitlines():
  if len((a:=e.rstrip().rsplit(None,3)))==4 and a[3].startswith('edgar/')and(b:=a[0].split(None,1))and(b[0]in FORMS)and a[1].isdigit()and(len(a[2])==10)and(a[2][4]=='-')and((d:=int(a[1]))not in c or(f:=a[2])>c[d][0]):c[d]=[a[2],b[0],b[1].strip()if len(b)>1 else '']
 return c
def load_cached(cache_dir,today,n=QUARTERS):
 b={}
 for c,q in reversed(quarters(today,n)):
  if isinstance((a:=_eh(cache_dir/f'{c}Q{q}.json')),dict)and isinstance(a.get('filers'),dict):_jk(lambda d=a:b.update(((int(e),{'lf':g,'form':f,_U0:h})for e,(g,f,h)in d['filers'].items())),None,(ValueError,TypeError))
 return b
def refresh(cache_dir,today,now,fetch,n=QUARTERS):
 a=b=0;g=object()
 for e,q in quarters(today,n):
  if not((d:=(cache_dir/f'{e}Q{q}.json')).is_file()and((h:=_b7(d)).date()>quarter_end(e,q)+timedelta(days=1)or 0<=(now-h).total_seconds()<_Y*3600)):
   if(f:=_jk(lambda:parse(fetch(URL.format(year=e,q=q))),g,(OSError,ValueError,EOFError,http.client.HTTPException)))is g:b=b+1;a=a
   else:_gz(d,_kk({'fetched':cp.utc_iso(now),'filers':{str(c):v for c,v in sorted(f.items())}}).encode(),fsync_dir=False);b=b;a=a+1
 return{'fetched':a,'failed':b,'cached':sum(((cache_dir/f'{y}Q{q}.json').is_file()for y,q in quarters(today,n)))}
OUTPUT=ROOT/'data'/'cache'/'identity_shards_latest.json';_c6=ROOT/'data'/'cache'/'zh_names_latest.json';ZH_SOURCES={'OFFICIAL','ZHWIKI','WIKIDATA_LABEL'};SCHEMA='v213-identity-shard-v2';_a8=16;_a0=8;_q=168.0;_O='Mozilla/5.0 (InvestorIntelligence public identity directory)';_D={'api.sgx.com':{_U20:'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36',_U21:_U61,'Origin':'https://www.sgx.com',_U33:'https://www.sgx.com/'},'query.sse.com.cn':{_U33:'https://www.sse.com.cn/'},'www.szse.cn':{_U33:'https://www.szse.cn/market/product/stock/list/index.html'}};_b5=dict(zip('01 02 03 04 05 06 08 09 10 11 12 14 15 16 17 18 20 21 22 23 24 25 26 27 28 29 30 31 32 33 35 36 37 38'.split(),'水泥工業 食品工業 塑膠工業 紡織纖維 電機機械 電器電纜 玻璃陶瓷 造紙工業 鋼鐵工業 橡膠工業 汽車工業 建材營造 航運業 觀光餐旅 金融保險業 貿易百貨 其他 化學工業 生技醫療業 油電燃氣業 半導體業 電腦及週邊設備業 光電業 通信網路業 電子零組件業 電子通路業 資訊服務業 其他電子業 文化創意業 農業科技 綠能環保 數位雲端 運動休閒 居家生活'.split()));FEEDS={_U16:'https://www.nasdaqtrader.com/dynamic/SymDir/nasdaqlisted.txt',_U34:'https://www.nasdaqtrader.com/dynamic/SymDir/otherlisted.txt',_U11:'https://openapi.twse.com.tw/v1/opendata/t187ap03_L',_U22:'https://www.tpex.org.tw/openapi/v1/mopsfin_t187ap03_O',_U62:'https://api.nasdaq.com/api/nordic/screener/shares?category=MAIN_MARKET&tableonly=false&market=STO',_U63:'https://api.nasdaq.com/api/nordic/screener/shares?category=FIRST_NORTH&tableonly=false&market=STO',_U23:'https://www.jpx.co.jp/english/markets/statistics-equities/misc/tvdivq0000001vg2-att/data_e.xlsx',_U24:'https://kind.krx.co.kr/corpgeneral/corpList.do?method=download&searchType=13',_U25:'https://live.euronext.com/en/pd_es/data/stocks/download?mics=dm_all_stock&initialLetter=&fe_type=csv&fe_decimal_separator=.&fe_date_format=d%2Fm%2FY',_U35:'https://docs.londonstockexchange.com/reports/instruments/Instrument%20list.xlsx#markets=MAINMARKET','lse-aim':'https://docs.londonstockexchange.com/reports/instruments/Instrument%20list.xlsx#markets=AIM',_U36:'https://www.hkex.com.hk/eng/services/trading/securities/securitieslists/ListOfSecurities.xlsx',_U37:'https://www.cashmarket.deutsche-boerse.com/resource/blob/1528/493c9874435403284b5333f007891663/data/t7-xetr-allTradableInstruments.csv',_U38:'https://archives.nseindia.com/content/equities/EQUITY_L.csv',_U26:'https://www.asx.com.au/asx/research/ASXListedCompanies.csv',_U17:'https://www.tsx.com/json/company-directory/search/tsx/.*',_U39:'https://www.tsx.com/json/company-directory/search/tsxv/.*',_U40:'https://api.sgx.com/securities/v1.1?excludetypes=bonds',_U41:'https://api.nasdaq.com/api/nordic/screener/shares?category=MAIN_MARKET&tableonly=false&market=HEL',_U42:'https://api.nasdaq.com/api/nordic/screener/shares?category=MAIN_MARKET&tableonly=false&market=CPH',_U43:'https://api.nasdaq.com/api/nordic/screener/shares?category=MAIN_MARKET&tableonly=false&market=ICE',_U44:'https://www.six-group.com/sheldon/equity_issuers/v1/equity_issuers.csv',_U27:'https://query.sse.com.cn/sseQuery/commonQuery.do?sqlId=COMMON_SSE_CP_GPJCTPZ_GPLB_GP_L&isPagination=false&stockType=1',_U28:'https://www.szse.cn/api/report/ShowReport?SHOWTYPE=xlsx&CATALOGID=1110&TABKEY=tab1',_U18:'https://sistemaswebb3-listados.b3.com.br/indexProxy/indexCall/GetPortfolioDay/eyJsYW5ndWFnZSI6ImVuLXVzIiwicGFnZU51bWJlciI6MSwicGFnZVNpemUiOjIwMCwiaW5kZXgiOiJJQlJBIiwic2VnbWVudCI6IjEifQ==',_U45:'https://www.nzx.com/markets/NZSX'};OPTIONAL_FEEDS=set('lse-main-market lse-aim hkex-listed xetra-listed nse-listed asx-listed tmx-tsx tmx-tsxv sgx-listed nasdaq-hel nasdaq-cph nasdaq-ice six-listed sse-listed szse-listed b3-ibra nzx-nzsx'.split());_n=(_U16,_U34);_a={_U52:(_U64,'France'),'Euronext Growth Paris':(_U64,'France'),_U53:('EURONEXT AMSTERDAM','Netherlands'),_U54:(_U65,'Belgium'),'Euronext Growth Brussels':(_U65,'Belgium'),_U56:(_U66,'Italy'),'Euronext Growth Milan':(_U66,'Italy'),'Oslo Børs':('OSLO BORS','Norway'),_U58:(_U67,'Norway'),'Euronext Growth Oslo':(_U67,'Norway'),_U55:('EURONEXT LISBON','Portugal'),_U57:('EURONEXT DUBLIN','Ireland')};_l={'유가':('KRX','KOSPI'),'유가증권':('KRX','KOSPI'),'코스닥':('KOSDAQ','KOSDAQ')};_K={'A':'NYSE American','N':'NYSE','P':'NYSE Arca','Z':'Cboe BZX','V':'IEX'};MINIMUM_ROWS={_U16:3000,_U34:3000,_U11:800,_U22:600,_U62:250,_U63:150,_U23:3000,_U24:1500,_U25:800,_U35:800,'lse-aim':400,_U36:500,_U37:300,_U38:500,_U26:500,_U17:300,_U39:300,_U40:200,_U41:50,_U42:50,_U43:10,_U44:150,_U27:1500,_U28:1500,_U18:80,_U45:80};_i={_U41:(_U68,'FINLAND','Finland','EUR'),_U42:(_U69,'DENMARK','Denmark','DKK'),_U43:(_U70,'ICELAND','Iceland','ISK')};_b0=_9('^[A-Z0-9][A-Z0-9 .\\-]{0,14}$');_b3='sec-company-tickers-exchange';_d0=ORIGIN;_c2=ROOT/'data'/'cache'/'v21'/'company_tickers_exchange.json';_j=32*1024*1024;_b4=timedelta(days=7);_z={'Nasdaq':'NASDAQ','NYSE':'NYSE'};_N=('cik',_U0,'ticker','exchange');LSE_API=cp.LSE_API;IdentityShardError=type('IdentityShardError',(RuntimeError,),{});_req=lambda ok,msg,cls=IdentityShardError:_du(ok,msg,cls);_try=_ca;lse_post=lambda url:cp.lse_post(url,_O);lse_rows=cp.lse_rows;_I='https://docs.londonstockexchange.com/reports/instruments/';_LSE_BOOK={}
def http_get(url):
 if url.startswith(LSE_API):return lse_post(url)
 if url.startswith(_I):
  if(k:=date.today())not in _LSE_BOOK:a=_try(lambda:json.loads(_fetch(_I+'latest.json'))['Data'][0]['downloadLink'],'');_LSE_BOOK.clear();_LSE_BOOK[k]=_fetch(a if str(a).startswith(_I)else url.split('#',1)[0])
  return _LSE_BOOK[k]
 try:return _fetch(url)
 except(http.client.HTTPException,urllib.error.URLError,TimeoutError,ConnectionError):time.sleep(1.5);return _fetch(url)
def _fetch(url):
 with cp.opener_for(url)(urllib.request.Request(url,headers={_U20:_O,_U21:'*/*',**_D.get(urllib.parse.urlsplit(url).hostname or '',{})}),timeout=60)as a:return _gr(a,32000000)
_b=lambda a:_kr('\\s+',' ',a.strip().lower())
_nm=lambda a:' '.join(_kr('[\x00-\x1f\x7f-\x9f\u200b\ufeff]',' ',html.unescape(str(a))).split());_cjk=lambda a:_ep('[\u3400-\u9fff\uf900-\ufaff]',a)is not None;_LE=re.compile('\\b(?:Inc|Ltd|Limited|Corp|Corporation|Holding|Holdings|Technology|Technologies|Co\\.)(?!\\w)',re.I);tw_zh=lambda r:r[4]if r[5]and not _cjk(r[5])and _LE.search(r[5])else r[5]or r[4]
def _J(b):
 a=2166136261
 for u in b.encode(_U46).hex(' ',2).split():a=(a^int(u[2:4]+u[0:2],16))*16777619&4294967295
 return a
_b8=lambda a:[w for w in re.split('[\\W_]+',unicodedata.normalize('NFKC',a).lower())if w];_c1=lambda a:all(('LATIN'in unicodedata.name(b,'')for b in a if b.isalpha()));_b1=lambda a:_J(a)%_a0;_x=lambda a:a[:1].upper()if _ao('[A-Z0-9]',a[:1].upper())else '_';_H=lambda a:' '.join(w)if(w:=_b8(a))and _c1(w[0])else ''
def _B(e,g):
 c={};f=set()
 for a in sorted(e,key=lambda x:(x[0],x[1])):
  for d in{_H(a[4]),_H(a[5]or '')}-{''}:
   if(d,a[1],a[0])not in f:f.add((d,a[1],a[0]));b=str(_b1(d.split(' ',1)[0]));c.setdefault(b,{_K0:SCHEMA,'kind':'token','bucket':b,_K3:g,_U1:[]})[_U1].append([d,_x(a[0]),a[0],a[1]])
 for s in c.values():s[_U1].sort()
 return c
def _xl_col(ref,nxt):return _du(nxt<=(i:=(sum(((ord(a)-64)*26**k for k,a in enumerate(reversed(m.group(1)))))-1 if isinstance(ref,str)and(m:=re.match('([A-Z]+)\\d',ref))else nxt))<16384,'XLSX_COLUMN_RANGE')or i
def _d3(b):
 a=[]
 for c,v in b:
  for i in(_xl_col(c,len(a)),):a.extend(['']*(i-len(a)));a.append(v)
 return a
def xlsx_rows(raw):d='{http://schemas.openxmlformats.org/spreadsheetml/2006/main}';b=zipfile.ZipFile(io.BytesIO(raw));e=lambda m:cp.safe_parse_xml(cp.within(b.open(m),lambda h:_gr(h,64000000,err='XLSX_MEMBER_TOO_LARGE')));a=[''.join((n.text or '' for n in i.iter(d+'t')))for i in e(_U71).findall(d+'si')]if _U71 in b.namelist()else[];g=lambda c,t:''.join((n.text or '' for n in c.iter(d+'t')))if c.get('t')=='inlineStr'else a[int(t)]if c.get('t')=='s'and t else t;return[_d3([(c.get('r'),g(c,c.findtext(d+'v')or ''))for c in f.findall(d+'c')])for f in e('xl/worksheets/sheet1.xml').iter(d+'row')]
_T=lambda a:[b for d in re.findall('<tr>(.*?)</tr>',a.decode('euc-kr',_K4),re.S)[1:]if len((b:=[html.unescape(_kr('<[^>]+>','',c)).strip()for c in re.findall('<td[^>]*>(.*?)</td>',d,re.S)]))>=3 and b[1]in _l];_a6=lambda b:[{**r,'A_STOCK_CODE':a}for r in json.loads(b.decode()).get('result')or()if isinstance(r,dict)and r.get('DELIST_DATE')in('-','',None)and _ao('\\d{6}',(a:=str(r.get('A_STOCK_CODE')or '').strip()))];_c4=lambda a:[x for q in json.loads(_ep('<script\\b[^>]*\\bid=[\\"\']__NEXT_DATA__[\\"\'][^>]*>(.*?)</script>',a.decode(),re.S).group(1))['props']['pageProps']['dehydratedState']['queries']for x in((q.get('state')or{}).get('data')if q.get('queryKey')==['activeInstruments']else None)or()if isinstance(x,dict)and x.get('securityClass')=='E'and(x.get('marketType')=='NZSX')];_a4=lambda b:(lambda a:list(csv.DictReader(_be('\n'.join(a[next((i for i,c in enumerate(a)if 'ASX code'in c)):])))))(b.decode(_K8,_K4).splitlines());_Z={'TSE':'.T','KRX':'.KS','KOSDAQ':'.KQ','ASX':'.AX','TWSE':'.TW','TPEX':'.TWO','SSE':'.SS','SZSE':'.SZ','LSE':'.L',_K17:'.ST',_U68:'.HE',_U69:'.CO',_U70:'.IC'};_b2={'','-','NOT APPLIC','CLASS PEND'}
def _a5(c,g):
 b=xlsx_rows(g);h=next((i for i,r in enumerate(b)if 'TIDM'in r));f=[]
 for r in b[h+1:]:
  d={k:v.strip()for k,v in zip(b[h],r)};e=d.get('LSE Market','').upper();a=d.get('Instrument Name','').upper()
  if d.get('TIDM')and d.get('MiFIR Identifier Code')in('SHRS','DPRS')and(e.startswith('MAIN MARKET')if c==_U35 else e=='AIM'):d['cls']='ADR'if d['MiFIR Identifier Code']=='DPRS'or _ep(_U72,a)else 'PREFERRED_STOCK'if _ep('\\bPREF',a)else 'COMMON_STOCK';f.append(d)
 return f
def feed_sectors(feed,raw):
 a=[]
 if feed==_U23:b=xlsx_rows(raw);e=[h.strip().lower()for h in b[0]];f=e.index('local code');i=next((e.index(k)for k in('33 sector(name)','33 sector name','17 sector(name)','17 sector name')if k in e),None);a=[(r[f],'TSE',r[i])for r in b[1:]if i is not None and len(r)>max(f,i)]
 elif feed==_U24:a=[(g[2],_l[g[1]][0],g[3])for g in _T(raw)if len(g)>=4]
 elif feed==_U26:a=[(r.get('ASX code')or '','ASX',next((v or '' for k,v in r.items()if k and k.strip().lower()=='gics industry group'),''))for r in _a4(raw)]
 elif feed in(_U11,_U22,_U13):a=[(str(r.get('公司代號')or r.get('SecuritiesCompanyCode')or ''),'TWSE'if feed==_U11 else 'TPEX',_b5.get(str(r.get('產業別')or r.get('SecuritiesIndustryCode')or '').strip(),''))for r in json.loads(raw.decode())if isinstance(r,dict)]
 elif feed==_U27:a=[(r['A_STOCK_CODE'],'SSE',str(r.get('CSRC_CODE_DESC')or ''))for r in _a6(raw)]
 elif feed==_U28:b=xlsx_rows(raw);f=b[0].index('A股代码');m=b[0].index('所属行业');a=[(r[f],'SZSE',_kr('^[A-Z]\\s+','',r[m]))for r in b[1:]if len(r)>max(f,m)]
 elif feed.startswith('lse-')and raw[:2]==b'PK':a=[(d['TIDM'].rstrip('.').replace('.','-'),'LSE',d.get('ICB Super-Sector Name')or d.get('ICB Industry',''))for d in _a5(feed,raw)]
 elif feed in _i or feed.startswith('nasdaq-stockholm'):a=[(str(r.get(_K9)or '').strip().upper().replace(' ','-'),_i.get(feed,(_K17,))[0],str(r.get('sector')or ''))for r in json.loads(raw.decode())['data'][_U73][_U1]]
 a=a or _S(feed,raw);return{f'{c.strip().upper()}{l}':j[:80]for c,v,s in a if c.strip()and(l:=(_Z.get(v)or _F.get(v)))and((j:=str(s or '').strip()).upper()not in _b2)}
def _S(a,d):
 t=lambda x:str(x or '').rstrip('.').replace('.','-')
 if a.startswith('lse-'):return[(t(r.get('tidm')),'LSE',r.get('sector')or r.get('industry'))for r in _try(lambda:lse_rows(d),[])]
 if a.startswith('tmx-'):return[(t(r.get(_K9)),'TSX'if a==_U17 else 'TSXV',r.get('sector'))for r in json.loads(d).get(_K1)or()if isinstance(r,dict)]
 if a==_U25:e=list(csv.reader(_be(d.decode(_K8,_K4)),delimiter=';'));j=next((i for r in e if r and r[0]==_U5 for i,h in enumerate(r)if h.strip().lower()in('icbsector','sector')),99);return[(r[2],_a[v][0],r[j])for r in e if len(r)>j and(v:=r[3].split(',')[0].strip())in _a]
 if a==WIKIDATA_FEED:f=[{k:v.get('value')for k,v in b.items()if isinstance(v,dict)}for b in json.loads(d)[_K1]['bindings']];return[(t(_wd_ticker(c.get('ticker')or '',g)),g[0],c.get('sectorLabel'))for c in f if(g:=WIKIDATA_VENUES.get(str(c.get('ex')).rpartition('/')[2]))]
 return[]
def parse_feed(feed,raw):
 a=[]
 if feed in _n:a=[[c,'NASDAQ'if feed==_U16 else _K.get((r.get('Exchange')or '').strip().upper(),'OTHER_US'),'US',_U74,b,None,_g(b,(r.get('ETF')or 'N').strip().upper()=='Y'),'USD']for r in csv.DictReader(_be('\n'.join((z for z in raw.decode(_U19,_K4).splitlines()if z and(not z.startswith('File Creation Time'))))),delimiter='|')if(c:=(r.get('Symbol')or r.get('ACT Symbol')or '').strip().upper())and(r.get('Test Issue')or 'N').strip().upper()!='Y' for b in((r.get('Security Name')or '').strip(),)]
 elif feed in(_U11,_U22,_U13):y=('公司代號','公司名稱','公司簡稱')if feed==_U11 else(_U49,'CompanyName','CompanyAbbreviation');a=[[f,'TWSE'if feed==_U11 else 'TPEX','TAIWAN','Taiwan',o,x or(e if e and e!=o else None),_eq_cls(o),'TWD']for r in json.loads(raw.decode())for f,o,e in(tuple((_nm(r.get(k)or '')for k in y)),)if f for o,x in((e,o or None)if _cjk(e)and not _cjk(o)else(o or e,None),)]
 elif feed==_U23:g=xlsx_rows(raw);q,A,G=(g[0].index(k)for k in('Local Code',_U50,'Section/Products'));a=[[r[q].strip().upper(),'TSE','JAPAN','Japan',r[A].strip(),None,'ETF'if 'ETF'in(B:=r[G].upper())else 'REVIEW_REQUIRED'if 'REIT'in B or 'PRO MARKET'in B else 'COMMON_STOCK','JPY']for r in g[1:]if len(r)>max(q,A,G)and r[q]]
 elif feed==_U24:a=[[C[2].upper(),_l[C[1]][0],'KOREA','Korea',C[0],C[0],'COMMON_STOCK','KRW']for C in _T(raw)]
 elif feed==_U25:a=[[r[2].strip().upper(),_a[v][0],'EUROPE',_a[v][1],r[0].strip(),None,'COMMON_STOCK',r[4].strip()or 'EUR']for r in csv.reader(_be(raw.decode(_K8,_K4)),delimiter=';')if len(r)>=5 and(v:=r[3].split(',')[0].strip())in _a and(r[0]!=_U5)]
 elif feed.startswith('lse-'):a=[[d['TIDM'].upper(),'LSE','UK',_K18,d.get('Issuer Name',''),None,d['cls'],d.get('Trading Currency')or 'GBX']for d in _a5(feed,raw)]if raw[:2]==b'PK'else[[c,'LSE','UK',_K18,str(r.get('issuername')or r.get('description')or '').strip(),None,'ADR'if _ep(_U72,n)else 'PREFERRED_STOCK'if _ep('\\bPREF',n)else 'COMMON_STOCK',str(r.get('currency')or 'GBX').strip()or 'GBX']for r in lse_rows(raw)for c,n in((str(r.get('tidm')or '').strip().upper(),str(r.get('description')or '').upper()),)if c and str(r.get('category')or '').upper()=='EQUITY']
 elif feed==_U44:a=[[c,'SIX','SWITZERLAND','Switzerland',b,None,'COMMON_STOCK',(r.get('Traded Currency')or '').strip()or 'CHF']for r in csv.DictReader(_be(raw.decode(_K8,_K4)),delimiter=';')if str(r.get('Primary listing')or '').strip().upper()=='TRUE'and(c:=(r.get('Symbol')or '').strip().upper())and(b:=(r.get('Company')or '').strip())]
 elif feed==_U36:g=xlsx_rows(raw);D=g[(E:=next((i for i,r in enumerate(g)if _U32 in r)))];q,A,l,m=(D.index(k)for k in(_U32,_U51,'Category','Trading Currency'));a=[[f.lstrip('0').zfill(4),'HKEX','HK',_U31,b,None,_eq_cls(b),{'RMB':'CNY'}.get(c,c)]for r in g[E+1:]if len(r)>max(q,A,l,m)and r[l].strip()=='Equity'and(c:=r[m].strip().upper()or'HKD')in('HKD','RMB','CNY','USD')and(f:=r[q].strip()).isdigit()and(not(len(f)==5 and f.startswith('8')))for b in(r[A].strip(),)]
 elif feed==_U37:j=raw.decode(_K8,_K4).splitlines();E=next((i for i,z in enumerate(j)if z.startswith('Product Status;')));a=[[c,'XETRA','EUROPE','Germany',b,None,'COMMON_STOCK',(r.get('Currency')or 'EUR').strip()or 'EUR']for r in csv.DictReader(_be('\n'.join(j[E:])),delimiter=';')if(r.get('Product Status')or '').strip()=='Active'and(r.get('MIC Code')or '').strip()=='XETR'and((r.get('Instrument Type')or '').strip()=='CS')and(c:=(r.get('Mnemonic')or '').strip().upper())and(b:=(r.get('Instrument')or '').strip())]
 elif feed==_U38:a=[[s['SYMBOL'].upper(),'NSE','INDIA','India',s[_U60],None,'COMMON_STOCK','INR']for r in csv.DictReader(_be(raw.decode(_K8,_K4)))for s in({k.strip():(v or '').strip()for k,v in r.items()if k},)if s.get('SERIES')in('EQ','BE')and s.get('SYMBOL')and s.get('NAME OF COMPANY')]
 elif feed==_U26:a=[[c,'ASX','AUSTRALIA','Australia',b,None,'COMMON_STOCK','AUD']for r in _a4(raw)if(c:=(r.get('ASX code')or '').strip().upper())and(b:=(r.get('Company name')or '').strip())]
 elif feed in(_U17,_U39):p='TSX'if feed==_U17 else 'TSXV';a=[[c,p,'CANADA','Canada',b,None,_eq_cls(b),'CAD']for r in json.loads(raw.decode()).get(_K1)or()if isinstance(r,dict)and(c:=str(r.get(_K9)or '').strip().upper())and(b:=str(r.get('name')or '').strip())]
 elif feed==_U40:a=[[c,'SGX','SINGAPORE','Singapore',b,None,_eq_cls(b),str(r.get('cur')or 'SGD').strip()or 'SGD']for r in(json.loads(raw.decode()).get('data')or{}).get('prices')or()if isinstance(r,dict)and str(r.get('type')or '').lower()in('stocks','equity')and(c:=str(r.get('nc')or '').strip().upper())and(b:=str(r.get('n')or '').strip())]
 elif feed==_U27:a=[[r['A_STOCK_CODE'],'SSE','CHINA_SHANGHAI','China',str(r.get('FULL_NAME_IN_ENGLISH')or r.get('FULL_NAME')or r.get('SEC_NAME_CN')or '').strip(),str(r.get('SEC_NAME_CN')or '').strip().translate(S2T)or None,'COMMON_STOCK','CNY']for r in _a6(raw)]
 elif feed==_U28:g=xlsx_rows(raw);t={k:g[0].index(k)for k in('A股代码','英文名称','公司全称','A股简称')};a=[[r[t['A股代码']].strip(),'SZSE','CHINA_SHENZHEN','China',(r[t['英文名称']]or r[t['公司全称']]).strip(),r[t['A股简称']].strip().translate(S2T)or None,'COMMON_STOCK','CNY']for r in g[1:]if len(r)>max(t.values())and _ao('\\d{6}',r[t['A股代码']].strip())]
 elif feed==_U18:w=json.loads(raw.decode());a=[[str(r.get('cod')or '').strip().upper(),'B3','BRAZIL','Brazil',str(r.get('asset')or '').strip(),None,'COMMON_STOCK','BRL']for r in w.get(_K1)or()if isinstance(r,dict)]
 elif feed==_U45:a=[[str(x.get('code')or '').strip().upper(),'NZX','NEW_ZEALAND','New Zealand',str(x.get('name')or '').strip(),None,'ETF'if x.get('subCategory')=='ETF'else 'COMMON_STOCK',str(x.get('currencyCode')or 'NZD').strip()or 'NZD']for x in _c4(raw)]
 else:p,F,u,h=_i.get(feed,(_K17,'SWEDEN','Sweden','SEK'));a=[[c,p,F,u,str(r.get('fullName')or '').strip(),None,'COMMON_STOCK',str(r.get('currency')or h).strip()or h]for r in json.loads(raw.decode())['data'][_U73][_U1]if(c:=str(r.get(_K9)or '').strip().upper())and str(r.get('assetClass')or 'SHARES').upper()=='SHARES']
 return[[r[0],*r[1:4],n[:300],_nm(r[5])[:100]or None if r[5]else None,*r[6:]]for r in a if _b0.fullmatch(r[0])for n in(_nm(r[4]),)if n]
_c9=lambda v:None if isinstance(v,bool)else n if(n:=(v if isinstance(v,int)else int(v)if isinstance(v,str)and _ao('[0-9]{1,10}',v)else None))is not None and 0<n<=9999999999 else None
def _U(i,x,m,*,f=None):
 try:
  d=i.stat();_req(S_ISREG(d.st_mode),'IDENTITY_SEC_CACHE_NOT_A_FILE');_req(d.st_size<=_j,'IDENTITY_SEC_CACHE_TOO_LARGE')
  with i.open('rb')as C:o=C.read(_j+1)
  _req(len(o)<=_j,'IDENTITY_SEC_CACHE_TOO_LARGE');l=i.stat();_req(len(o)==d.st_size and(l.st_size,l.st_mtime_ns)==(d.st_size,d.st_mtime_ns),'IDENTITY_SEC_CACHE_CHANGED');c=acquired_at(o,i);w=c if c is not None else datetime.fromtimestamp(d.st_mtime,_an);_req(x-w>=timedelta(0),'IDENTITY_SEC_CACHE_FUTURE');_req(x-w<=_b4,'IDENTITY_SEC_CACHE_STALE');t=json.loads(o.decode());a,p=(t.get('fields'),t.get('data'))if isinstance(t,dict)else(None,None);_req(isinstance(a,list)and isinstance(p,list)and all((isinstance(n,str)for n in a))and(len(set(a))==len(a))and all((a.count(n)==1 for n in _N)),'IDENTITY_SEC_CACHE_SCHEMA');y={n:a.index(n)for n in _N};b={};g=0
  for h in p:
   _req(isinstance(h,list)and len(h)==len(a),'IDENTITY_SEC_CACHE_SCHEMA');A=h[y['exchange']];k=h[y['ticker']];e=h[y[_U0]];s=_c9(h[y['cik']])
   if not isinstance(A,str)or A not in _z or(not isinstance(k,str))or(not isinstance(e,str))or(s is None)or(_b0.fullmatch((k:=k.strip()))is None)or((q:=_try(lambda n=e.strip():(len(n.encode(_U46,'strict'))//2,len(_b(n).encode(_U46,'strict'))//2),None,UnicodeEncodeError))is None)or(not(0<q[0]<=300 and 0<q[1]<=300)):g=g+1
   else:
    e=e.strip();u=(_z[A],k)
    if u in b:_req(b[u]==(e,s),'IDENTITY_SEC_CACHE_CONFLICT')
    else:b[u]=(e,s)
  j=[[k,v,'US',_U74,e,None,'REVIEW_REQUIRED','USD']for(v,k),(e,_)in sorted(b.items(),key=lambda B:(B[0][1],B[0][0]))];_req(len(j)>=m and{r[1]for r in j}==set(_z.values()),f'IDENTITY_SEC_CACHE_COVERAGE {len(j)}');f is not None and f.update(retrieval_basis='ACQUISITION_SIDECAR'if c is not None else 'LOCAL_CACHE_MTIME_UNVERIFIED',cache_integrity='ORIGIN_BODY_ACQUISITION_BOUND'if c is not None else 'UNVERIFIED');return(o,w.replace(microsecond=0),j,g)
 except IdentityShardError:raise
 except Exception as z:raise IdentityShardError(f'IDENTITY_SEC_CACHE_FAILED {type(z).__name__}')from None
def _w(d=None):
 c=_eh(d or _c6);b=c.get('names')if isinstance(c,dict)and c.get(_K0)==_U75 else None
 if not isinstance(b,dict):return({},None)
 a={k:[v[0],v[1]]for k,v in b.items()if isinstance(v,list)and len(v)==2 and isinstance(v[0],str)and(0<len(v[0])<=40)and(v[1]in ZH_SOURCES)};return(a,{'id':'zh-names','url':'https://www.wikidata.org/',_K2:c.get(_K3),_K10:_aw(json.dumps(a,ensure_ascii=False,sort_keys=True).encode()),_U1:len(a)})
zh_name=lambda row,names:[str(tw_zh(row))[:40],row[1]]if row[2]=='TAIWAN'else[str(row[5]).translate(S2T if row[2]!='HK'else{})[:40],'OFFICIAL']if row[2]in('CHINA_SHANGHAI','CHINA_SHENZHEN','HK')and row[5]else names.get(f'{row[2]}:{row[0]}');dumps=lambda value:json.dumps(value,ensure_ascii=False,separators=(',',':'))
def _b3_pages(fetch,u=None):
 # IBRA spans several 200-row pages: read 1..min(totalPages,25) and merge their results
 u=u or FEEDS[_U18];k=u.rsplit('/',1);w=json.loads(fetch(u).decode());r=list(w.get(_K1)or())
 for n in range(2,min(int((w.get('page')or{}).get('totalPages')or 1),25)+1):q=json.loads(base64.b64decode(k[1]));q['pageNumber']=n;r+=json.loads(fetch(k[0]+'/'+base64.b64encode(json.dumps(q,separators=(',',':')).encode()).decode()).decode()).get(_K1)or[]
 return json.dumps({**w,_K1:r}).encode()
FEEDS.update({_U13:'https://www.tpex.org.tw/openapi/v1/mopsfin_t187ap03_R',_U14:'https://www.hkex.com.hk/chi/services/trading/securities/securitieslists/ListOfSecurities_c.xlsx'});OPTIONAL_FEEDS.update((_U13,_U14));MINIMUM_ROWS.update({_U13:150,_U14:500})
def build(fetch=http_get,now=None,zh=None,*,sec_cache=_c2,minimum_rows=None,prev=None):
 from concurrent.futures import ThreadPoolExecutor as TPE
 with TPE(max_workers=6)as X:P={a:X.submit(lambda a=a,E=E:_b3_pages(fetch,E)if a==_U18 else fetch(E))for a,E in FEEDS.items()}
 now=now or cp.utc_now();q=MINIMUM_ROWS if minimum_rows is None else{**MINIMUM_ROWS,**minimum_rows};A,D=zh if zh is not None else _w();m=now.strftime(_K7);l=[];g=[];L={};o=[];p=[];d=[];s=[];j=None;n={}
 for a in _n:
  try:y=P[a].result();c=parse_feed(a,y);_req(len(c)>=q[a],f'IDENTITY_FEED_TOO_SMALL {a}: {len(c)}');s.append(({'id':a,'url':FEEDS[a],_K2:m,_K10:_aw(y),_U1:len(c)},c))
  except IdentityShardError as u:j=u;break
  except Exception as u:j=IdentityShardError(f'IDENTITY_FEED_FAILED {a}: {type(u).__name__}');break
 if j is None:d.extend(s)
 else:
  if sec_cache is None:cp.throw(j)
  G={}
  try:y,W,c,H=_U(sec_cache,now,q[_U16],f=G)
  except IdentityShardError as se:raise j from se
  d.append(({'id':_b3,'url':_d0,_K2:W.strftime(_K7),_K10:_aw(y),_U1:len(c),**G,_K14:list(_n),_U76:str(j),'rows_skipped':H},c))
 h=[]
 for a,E in((a,E)for N,O in FEEDS.items()if((a:=N),(E:=O),not a in _n)[-1]):
  try:y=P[a].result();c=parse_feed(a,y);_req(len(c)>=q[a],f'IDENTITY_FEED_TOO_SMALL {a}: {len(c)}');d.append(({'id':a,'url':E,_K2:m,_K10:_aw(y),_U1:len(c)},c));n.update(_try(lambda:feed_sectors(a,y),{}))
  except IdentityShardError as u:
   if a in OPTIONAL_FEEDS:o.append(a);h.append(f'{a}:{type(u).__name__}');continue
   raise
  except Exception as u:
   if a in OPTIONAL_FEEDS:o.append(a);h.append(f'{a}:{type(u).__name__}')
   else:p.append(f'{a}:{type(u).__name__}')
 for a,C in((f,next((i for i,U in enumerate(J)if isinstance(U,dict)and U.get('id')==f and(X:=_ci(U.get(_K2),strict_z=True))and(timedelta(0)<=now-X<=timedelta(days=30))),None))for f in o if isinstance((J:=(prev or{}).get(_K5)),list)):
  if C is not None and(K:=[r[:8]for Z in((prev or{}).get(_K11)or{}).values()if isinstance(Z,dict)for r in Z.get('rows')or()if isinstance(r,list)and len(r)>=9 and(r[8]==C)]):
   d.append(({**J[C],'carried_forward':True},K))
   for k,v in((prev or{}).get('sectors')or{}).items():
    if isinstance(v,str):n.setdefault(k,v)
 d=_hk_zh(wikidata_fill_only(d))
 for Q,R in d:
  V=Q;c=R;C=len(l);l.append(V)
  for P in c:
   e=P;I=zh_name(e,A);B=(*e[2:8],tuple(I)if I else None);F=L.setdefault((e[1],e[0]),set())
   if B not in F:F.add(B);g.append([*e,C,I])
 if any((f.get(_K14)for f in l)):m=min((f[_K2]for f in l))
 z={};w={};t=set()
 for S in sorted(g,key=lambda x:(x[0],x[1])):
  e=S;b=_x(e[0]);z.setdefault(b,{_K0:SCHEMA,'kind':_K9,'bucket':b,_K3:m,_K5:l,_U1:[]})[_U1].append(e)
  for M in{_b(e[4]),_b(e[5]or ''),_b(e[9][0]if e[9]else '')}-{''}:
   if(M,b,e[0],e[1])not in t:t.add((M,b,e[0],e[1]));Y=str(_J(M)%_a8);w.setdefault(Y,{_K0:SCHEMA,'kind':_U0,'bucket':Y,_K3:m,_U1:[]})[_U1].append([M,b,e[0],e[1]])
 return{_K0:SCHEMA,_K3:m,_K5:l,_U47:len(g),'zh_names':D,'zh_named_records':sum((1 for r in g if r[9])),'skipped_optional_feeds':o,**({'skipped_optional_feed_errors':h}if h else{}),**({_K15:p}if p else{}),**({'carried_forward_feeds':T}if(T:=[{'id':f['id'],'age_days':(now-X).days}for f in l if f.get('carried_forward')and(X:=_ci(f.get(_K2),strict_z=True))])else{}),_K11:z,_K16:w,_K13:_B(g,m),**({'sectors':dict(sorted(n.items()))}if n else{})}
def main(argv=None):
 j=argparse.ArgumentParser(description=__doc__,formatter_class=argparse.RawDescriptionHelpFormatter);j.add_argument('--output',type=Path,default=OUTPUT);j.add_argument(_U77,type=float,default=0.0);j.add_argument('--weekly',action='store_true');a=j.parse_args(argv);d=max(a.if_older_than_hours,_q)if a.weekly else a.if_older_than_hours
 if d>0 and a.output.exists()and(g:=_try(lambda:((e:=json.loads(a.output.read_bytes().decode())),(m:=_ci(e[_K3],strict_z=True)),(cp.utc_now()-m).total_seconds()/3600 if m else 1000000000.0,(_w()[1]or{}).get(_K10)!=(e.get('zh_names')or{}).get(_K10),e.get(_K5)if isinstance(e.get(_K5),list)else[],e),None,(OSError,ValueError,KeyError)))and(g[2]<d)and(not g[3])and(not any((isinstance(f,dict)and f.get('id')==_b3 and(f.get(_K14)==list(_n))for f in g[4])))and isinstance(g[5].get(_K13),dict)and(not g[5].get(_K15)):print(json.dumps({_K6:'SKIPPED_FRESH','age_hours':round(g[2],1)}));return 0
 try:b=build(prev=_try(lambda:json.loads(a.output.read_bytes().decode()),None,(OSError,ValueError)))
 except IdentityShardError as l:print(json.dumps({_K6:'FAILED','error':str(l)}));return 1
 if(c:=max((len(dumps(s).encode())for s in[*b[_K11].values(),*b[_K16].values(),*b.get(_K13,{}).values()])))>1900000:print(json.dumps({_K6:'FAILED','error':f'IDENTITY_SHARD_TOO_LARGE {c}'}));return 1
 _gz(a.output,dumps(b).encode(),fsync_dir=False);i=[f for f in b[_K5]if f.get(_K14)];k=b.get(_K15)or[];h={_K6:'+'.join((n for n,o in(('DEGRADED_US_FALLBACK',i),('DEGRADED_FEEDS',k))if o))or 'OK',_U47:b[_U47],_K11:len(b[_K11]),_K16:len(b[_K16]),_K13:len(b.get(_K13,{})),'largest_shard_bytes':c,_K5:{f['id']:f[_U1]for f in b[_K5]},**({'fallback':{'feed':i[0]['id'],_K2:i[0][_K2],_U78:i[0][_U78],'reason':i[0][_U76]}}if i else{}),**({_K15:k}if k else{})};print(json.dumps(h));return 2 if i or k else 0
from core_primitives import atomic_write_bytes;import time;_a3=ROOT/'data/cache/zh_names_latest.json';_m=ROOT/'data/cache/zh_names_titles.json';OFFICIAL=ROOT/_U79;_c3=_U75;_r='InvestorIntelligence-research/1.0 (https://github.com/always7895/investor-intelligence)';SPARQL='https://query.wikidata.org/sparql';_b9='https://zh.wikipedia.org/w/api.php';_E=30*86400;_a2={'Q513430':'TAIWAN','Q10912341':'TAIWAN','Q82059':'US','Q13677':'US','Q217475':'JAPAN','Q495372':'KOREA','Q495364':'KOREA','Q491503':'KOREA','Q1019992':'SWEDEN','Q2385849':'EUROPE','Q478720':'EUROPE','Q1146518':'EUROPE','Q936563':'EUROPE','Q171240':'UK','Q496672':'HK','Q517750':'CHINA_SHENZHEN','Q739514':'CHINA_SHANGHAI','Q732670':'AUSTRALIA','Q818723':'CANADA','Q638740':'INDIA','Q661834':'SWITZERLAND','Q1515558':'SINGAPORE','Q796297':'BRAZIL','Q1661737':'INDONESIA','Q1330208':'THAILAND','Q43335':'MALAYSIA','Q1507974':'ISRAEL','Q2006583':'SAUDI','Q151139':'EUROPE','Q909158':'NORWAY','Q1019983':'DENMARK','Q581755':'FINLAND','Q59551':'EUROPE','Q617426':'EUROPE','Q627514':'SOUTH_AFRICA','Q627019':'NEW_ZEALAND'};_d4='SELECT ?item ?ticker ?ex ?title ?tw ?hant ?pub WHERE { VALUES ?ex { %s } ?item p:P414 ?st . ?st ps:P414 ?ex ; pq:P249 ?ticker . FILTER NOT EXISTS { ?st pq:P582 ?ended } OPTIONAL { ?art schema:about ?item ; schema:isPartOf <https://zh.wikipedia.org/> ; schema:name ?title . } OPTIONAL { ?item rdfs:label ?tw FILTER(lang(?tw) = "zh-tw") } OPTIONAL { ?item rdfs:label ?hant FILTER(lang(?hant) = "zh-hant") } OPTIONAL { ?item wdt:P31 wd:Q891723 . BIND("1" AS ?pub) } }';CJK=_9('[㐀-䶿一-鿿豈-\ufaff]');_a7=_9('(股份有限公司|有限责任公司|有限責任公司|有限公司|有限|公司)$');_X=_9('\\s*[（(][^）)]*[）)]\\s*$');TAG=_9('<[^>]+>');_c5=ROOT/'data/cache/identity_shards_latest.json';S2T=_ca(lambda:str.maketrans(*json.loads(OFFICIAL.read_text(_U19))['s2tw']),{});SUFFIX_MARKET={s[1:]:m[_U2]for s,m in cp.markets_registry().items()if s};_b6=lambda a:cp.within(urllib.request.urlopen(urllib.request.Request(a,headers={_U20:_r,_U21:_U61}),timeout=120),lambda r:r.read());_C=lambda d:(c if CJK.search((c:=(a if CJK.search((a:=_a7.sub('',b).strip()))else b)))and len(c)<=40 else None)if d and(b:=_X.sub('',TAG.sub('',d)).strip())is not None else None;_V=lambda a,b:f'{a}:{t}'if _ao('[A-Z0-9][A-Z0-9 .\\-]{0,14}',(t:=(c.lstrip('0').zfill(4)if a=='HK'and(c:=b.strip().upper()).isdigit()else b.strip().upper())))else None
def listings(fetch):a=[{k:v['value']for k,v in b.items()}for b in json.loads(fetch(SPARQL+_U80+urllib.parse.quote(_d4%' '.join(('wd:'+i for i in _a2)))).decode())[_K1]['bindings']];_du(len(a)>=1000,f'ZH_NAMES_LISTINGS_TOO_FEW {len(a)}',RuntimeError);return a
def _a1(f,c,h,j,d,b=None):
 a=0;l=object()
 for e in(t for t in f if not((g:=c.get(t))and j-g.get('at',0)<_E)):
  if a>=d or(([c.__setitem__(e,k)for k in[{'tw':TAG.sub('',i or '').strip()or None,'at':j}]],(a:=(a+1)),b and a%200==0 and b(c),time.sleep(0.05))if(i:=_jk(lambda:json.loads(h(_b9+'?action=parse&prop=displaytitle&format=json&formatversion=2&variant=zh-tw&page='+urllib.parse.quote(e)).decode()).get('parse',{}).get('displaytitle'),l))is not l else None,False)[-1]:break
 return a
def _s(f=OFFICIAL):
 a={}
 for e in json.loads(f.read_text(_U19))['names']:
  for d,b,c,g in[(_V(e[_U2],e[_K9]),_C(e['name_zh']),str(e.get('source')or 'OFFICIAL'),str(e.get('source_url','')))]:_du(not(not d or not b or(not g.startswith('https://'))or(c not in('OFFICIAL','ZHWIKI'))or(c=='ZHWIKI'and(not g.startswith('https://zh.wikipedia.org/')))),f"ZH_OFFICIAL_ENTRY_INVALID {e.get('symbol')}");a[d]=[b,c]
 return a
listing_key=lambda symbol:(lambda d,e,b:(lambda c,a:f"{c}:{(a.replace('-',' ')if c=='SWEDEN'else a.replace('-','.')if c=='US'else a.lstrip('0').zfill(4)if c=='HK'and a.isdigit()else a)}")(*((SUFFIX_MARKET[b],d)if e and b in SUFFIX_MARKET else('US',symbol.upper()))))(*symbol.upper().rpartition('.'))
def names_for(symbols,identity_path=None,names_path=None,official_path=None):i={s:listing_key(s)for s in symbols};e=set(i.values());c={};b=set();_ca(lambda:c.update({k:v for k,v in _s(official_path or OFFICIAL).items()if k in e}),None,(OSError,ValueError,KeyError,TypeError));_ca(lambda:((l:=json.loads((identity_path or _c5).read_bytes().decode())),(d:={}),(a:={}),[(d.__setitem__((str(f[1]),g),d.get((str(f[1]),g),0)+1),a.__setitem__(g,list(f[9]))if g not in a and len(f)>=10 and f[9]else None)for m in l[_K11].values()for f in m[_U1]if(g:=f'{f[2]}:{f[0]}')in e and g not in c],b.update((k for(o,k),j in d.items()if j>1)),c.update({k:n for k,n in a.items()if k not in b})),None,(OSError,ValueError,KeyError,TypeError,AttributeError));_ca(lambda:((h:=json.loads((names_path or _a3).read_bytes().decode())['names']),[c.__setitem__(k,list(h[k]))for k in e-set(c)-b if isinstance(h.get(k),list)]),None,(OSError,ValueError,KeyError,TypeError));return{s:c[k]for s,k in i.items()if k in c}
def _c7(m=_b6,p=None,a=None,i=800,d=None,g=None):
 p=p or datetime.now(_an);a={}if a is None else a;o=listings(m);j=sorted({r['title']for r in o if r.get('title')});q=_a1(j,a,m,p.timestamp(),i,g);l={};f={};e={};u=0
 for w in o:
  r=w
  if(k:=_V(_a2[r['ex'].rsplit('/',1)[1]],r['ticker'])):
   t=r.get('title');c,v=(_C((a.get(t)or{}).get('tw')),'ZHWIKI')if t else(None,'ZHWIKI');c,v=(c,v)if c else(_C(r.get('tw')or r.get('hant')),'WIKIDATA_LABEL')
   if c:
    l.setdefault(k,set()).add((c,v))
    if r.get('pub'):f.setdefault(k,set()).add(c)
 for x,y in l.items():
  k=x;h=y;b={n for n,s in h if s=='ZHWIKI'}or{n for n,_ in h};b=b&f[k]if len(b)>1 and len(b&f.get(k,set()))==1 else b
  if len(b)==1:n=next(iter(b));e[k]=[n,'ZHWIKI'if(n,'ZHWIKI')in h else 'WIKIDATA_LABEL']
  else:u=u+1
 e.update(d if d is not None else _s());z={_K0:_c3,_K3:p.strftime(_K7),'sources':[{'id':'OFFICIAL','url':_U79},{'id':'ZHWIKI','url':'https://zh.wikipedia.org/ (zh-tw display title)'},{'id':'WIKIDATA_LABEL','url':'https://www.wikidata.org/ (zh-tw/zh-hant label)'}],'stats':{'listings':len(o),'titles':len(j),'rendered_this_run':q,'names':len(e),'ambiguous_dropped':u},'names':dict(sorted(e.items()))};return(z,a)
_W=lambda b,a:atomic_write_bytes(b,json.dumps(a,ensure_ascii=False,separators=(',',':')).encode(),fsync_dir=False);WIKIDATA_FEED='wikidata-global-exchanges';WIKIDATA_VENUES={'Q897158':('WBAG','EUROPE','Austria','EUR'),'Q638740':('BSE','INDIA','India','INR'),'Q891654':('BMV','MEXICO','Mexico','MXN'),'Q171240':('LSE','UK',_K18,'GBX'),'Q1661737':('IDX','INDONESIA','Indonesia','IDR'),'Q1330208':('SET','THAILAND','Thailand','THB'),'Q43335':('BURSA','MALAYSIA','Malaysia','MYR'),'Q1507974':('TASE','ISRAEL','Israel','ILS'),'Q2006583':('TADAWUL','SAUDI','Saudi Arabia','SAR'),'Q59551':('GPW','EUROPE','Poland','PLN'),'Q617426':('BME','EUROPE','Spain','EUR'),'Q627514':('JSE','SOUTH_AFRICA','South Africa','ZAR')};WIKIDATA_QUERY='SELECT ?ticker ?ex ?en ?tw ?hant WHERE { VALUES ?ex { %s } ?item p:P414 ?st . ?st ps:P414 ?ex ; pq:P249 ?ticker . FILTER NOT EXISTS { ?st pq:P582 ?ended } FILTER NOT EXISTS { ?item wdt:P576 ?dissolved } ?item rdfs:label ?en FILTER(lang(?en) = "en") OPTIONAL { ?item rdfs:label ?tw FILTER(lang(?tw) = "zh-tw") } OPTIONAL { ?item rdfs:label ?hant FILTER(lang(?hant) = "zh-hant") } }';FEEDS[WIKIDATA_FEED]=SPARQL+_U80+urllib.parse.quote(WIKIDATA_QUERY%' '.join(('wd:'+q for q in WIKIDATA_VENUES)));OPTIONAL_FEEDS.add(WIKIDATA_FEED);MINIMUM_ROWS[WIKIDATA_FEED]=500;_D['query.wikidata.org']={_U20:_r,_U21:'application/sparql-results+json'};_R=_9('\\b(?:ETFs?|exchange[- ]traded|REITs?|Trust|Funds?|Preferred|Warrants?|Bonds?)\\b',re.I);_F={v:m[_K19]for m in cp.markets_registry().values()for v in m['venues']};_L=frozenset((m[_K19]for m in cp.markets_registry().values()if m[_K19]))
def _wd_ticker(raw,venue):a=raw.strip().upper();b,c,d=a.rpartition('.');a=b if c and '.'+d in _L else a;return a.lstrip('0').zfill(4)if venue is not None and venue[1]=='HK'and a.isdigit()else a
_G=lambda a:(_F.get(str(a[1]).upper(),str(a[1]).upper()),str(a[0]).upper())
def parse_wikidata_listings(raw):
 i=json.loads(raw.decode());c=(i.get(_K1)or{}).get('bindings')if isinstance(i,dict)else None;_req(isinstance(c,list)and bool(c),'IDENTITY_WIKIDATA_SCHEMA');f={}
 for b in c:
  e={k:v['value']for k,v in b.items()if isinstance(v,dict)and isinstance(v.get('value'),str)}if isinstance(b,dict)else{};a=WIKIDATA_VENUES.get(e.get('ex','').rpartition('/')[2]);d=_wd_ticker(e.get('ticker',''),a);g=e.get('en','').strip()
  if a is None or not g or(not _b0.fullmatch(d))or _R.search(g):continue
  j=(e.get('tw')or e.get('hant')or '').strip();h=(a[0],d)
  if h not in f or g<f[h][4]:f[h]=[d,a[0],a[1],a[2],g[:300],j[:100]or None,'COMMON_STOCK',a[3]]
 return[f[k]for k in sorted(f)]
_A=parse_feed
def parse_feed(feed,raw):return parse_wikidata_listings(raw)if feed==WIKIDATA_FEED else _hkzh_rows(raw)if feed==_U14 else _A(feed,raw)
_hkzh_rows=lambda raw:[[c.lstrip('0').zfill(4),'HKEX','HK',_U31,n,n,'COMMON_STOCK','HKD']for r in xlsx_rows(raw)if len(r)>1 and(c:=str(r[0]).strip()).isdigit()and len(c)<=5 and _cjk(n:=_nm(r[1])[:100])]
_FILL={WIKIDATA_FEED,_U13}
def _hk_zh(entries):
 m={d[0]:d[4]for h,c in entries if h.get('id')==_U14 for d in c};return[(h,[[*d[:5],d[5]or m.get(d[0])if d[1]=='HKEX'else d[5],*d[6:]]for d in c])for h,c in entries if h.get('id')!=_U14]
def wikidata_fill_only(entries):
 a=[e for e in entries if e[0].get('id')not in _FILL];g={_G(d)for _,c in a for d in c};b=[]
 for h,c in entries:
  if h.get('id')in _FILL:f=[d for d in c if _G(d)not in g];b.append(({**h,_U1:len(f)},f))
 return a+b
def _d1(g=None):
 p=argparse.ArgumentParser(description=__doc__,formatter_class=argparse.RawDescriptionHelpFormatter)
 for k,n in(('--output',{'type':Path,_U48:_a3}),(_U77,{'type':float,_U48:0.0}),('--max-parse',{'type':int,_U48:800})):p.add_argument(k,**n)
 a=p.parse_args(g);j=datetime.now(_an);b=_ca(lambda:c if isinstance((c:=json.loads(_m.read_text(_U19))),dict)else{},{},(OSError,ValueError));f,d=_ca(lambda:((e:=json.loads(a.output.read_text(_U19))),((j-datetime.strptime(e[_K3],_K7).replace(tzinfo=_an)).total_seconds()/3600,e.get('stats',{}).get('rendered_this_run',0)>=a.max_parse))[-1],(None,False),(OSError,ValueError,KeyError,TypeError))
 if f is not None and f<a.if_older_than_hours and(not d):print(json.dumps({_K6:'SKIPPED_FRESH','age_hours':round(f,1)}));return 0
 try:h,b=_c7(p=j,a=b,i=a.max_parse,g=lambda v:_W(_m,v))
 except Exception as i:print(json.dumps({_K6:'FAILED','error':f'{type(i).__name__}: {str(i)[:160]}'}));return 1
 for l,m in((_m,b),(a.output,h)):_W(l,m)
 print(json.dumps({_K6:'OK',**h['stats']}));return 0
__name__=='__main__'and sys.exit(_d1(sys.argv[2:])if sys.argv[1:2]==['--zh-names']else main())
