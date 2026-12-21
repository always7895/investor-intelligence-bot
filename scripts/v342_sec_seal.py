#!/usr/bin/env python3
_K0,_K1,_K2,_K3,_K4,_K5,_K6,_K7,_K8,_K9,_K10,_K11,_K12,_K13,_K14,_K15,_K16,_K17,_K18,_K19,_K20,_K21,_K22,_K23,_K24,_K25,_K26,_K27,_K28,_K29,_K30,_K31,_K32,_K33,_K34,_K35,_K36,_K37,_K38,_K39,_K40,_K41,_K42,_K43,_K44,_K45,_K46,_K47,_K48,_K49,_K50,_K51,_K52,_K53,_K54,_K55,_K56,_K57,_K58,_K59,_K60,_K61,_K62,_K63,_K64,_K65,_K66,_K67,_K68,_K69,_K70,_K71='symbol','ticker','utf-8','generated_at','universe','status','rows','payload','filed','currency','orders','global_top20','schema','period_end','gross_margin','equity_capture','metrics','events','records','revenue_trend_basis','industry_id','serenity_audit','archetype','amount','members','discovery_radar','symbols','lead_confidence','revenue_yoy','contract_liability','thesis_type','unavailable','price_state','fx_usd_per_unit','industry','runway_quarters','bottleneck_watchlist','%Y-%m-%dT%H:%M:%SZ','quarterly_coverage','retrieved_at','outlier_jumps','source_url','data/cache/active_pool.json','original_layer','target_symbol','shares_yoy','config/option-adr-map-v1.json','quarter_end','NOT_DISCLOSED','summary_zh','config/serenity-ticker-map-v1.json','v213:options:v2','nonsec_fundamentals','data/cache/sec_universe/latest.json','SEC_10K_TWO_YEAR_BOUND','top20-sec-core.json','net_income_margin','source_acquired_at','both_revenue_operands_sec_bound','data/cache/identity_shards_latest.json','MATERIAL_DISCLOSURE','BOTTLENECK_THESIS','data/cache/prices/latest.json','v342-sec-growth-report.json','config/industry-rotation-v1.json','data/cache/leopold_13f_t10_latest.json','HARDWARE_SUPPLY_BOTTLENECK','INCREMENTAL_MARGIN_INFLECTION','供應鏈領先訊號正向','供應鏈上游轉弱須留意','PRE_COMMERCIAL_NO_FUNDAMENTAL_ANCHOR','COLD_START_FILINGS_UNSCREENED'
import sys as _sys_p,pathlib as _pl_p;_sd_p=str(_pl_p.Path(__file__).resolve().parent);_sd_p in _sys_p.path or _sys_p.path.insert(0,_sd_p);import functools,json,math,re,sys;from datetime import date,datetime,timedelta,timezone;from pathlib import Path;from core_primitives import finite_float,markets_registry,parse_utc_iso,pos_float,sha256_hex as sha
import build_price_shards as yts,core_primitives as cp,publish_sealed_snapshot as pub,v342_cadence as cadence,v345_collect as offslot;vm_builder,_req=(pub,cp.req);_REPO=Path(__file__).resolve().parents[1];SCRATCH=_REPO;OUT=SCRATCH/'data/v342-sec-core/output'
OPTIONS_FILE,OPTIONS_FILTERED=(SCRATCH/'data/v342-options/market_quotes_options.json',OUT/'v342-options-filtered.json');PRICE_CACHE_FILE,PRICE_SHARDS_FILE,PRICE_BLOB_MAX_BYTES,MACRO_BODY_MAX_BYTES=(SCRATCH/_K62,SCRATCH/'data/cache/price_shards_latest.json',250000,100000)
OPTION_BLOB_MAX_BYTES,OPTION_COVERAGE_MAX_BYTES,OPTION_SHARD_KEYS=(300000,100000,(_K51,'v213:options:v2:s1'));TAIFEX_KEY,TAIFEX_MAX_AGE_DAYS,TAIFEX_BLOB_MAX_BYTES,TAIFEX_EXPIRIES,TAIFEX_STRIKES=('v213:taifex-eod:v1',7,60000,2,3);jd,_rj,_try=(cp.compact_json,cp.rjson,cp.try_do)
_CAT=_rj(_REPO/'config/bottleneck-search-catalog-v1.json');_SU=_CAT['seal_ui'];_safe=lambda default=None:lambda fn:functools.wraps(fn)(lambda*a,**kw:_try(lambda:fn(*a,**kw),default));_ev_day=lambda report:date.fromisoformat(str(report[_K3])[:10])if report.get(_K3)else date.today()
def _interleave_by_suffix(symbols):
 e,d=({},_SU['suf_map'])
 for raw in symbols:
  s=str(raw or '').strip().upper()
  if '.'in s:
   f='.'+s.rsplit('.',1)[1];e.setdefault(d.get(f,f),[]).append(s)
 return[b[i]for i in range(max((len(v)for v in e.values()),default=0))for b in e.values()if i<len(b)]
radar_symbols=lambda:_try(lambda:[str(r[_K0]).upper()for r in(cp.load(SCRATCH)or{}).get(_K25)or()if isinstance(r,dict)and r.get(_K0)],list,(OSError,ValueError,KeyError,TypeError,AttributeError))
global_top20_symbols=lambda:_try(lambda:[str(r[_K0]).upper()for r in(cp.load(SCRATCH)or{}).get(_K11)or()if isinstance(r,dict)and r.get(_K0)],list,(OSError,ValueError,KeyError,TypeError,AttributeError))
def option_priority(report,keys):
 f={r[_K1].upper():i for i,r in enumerate(report['ranks'])};d={r[_K1].upper()for r in report[_K4]}|_try(lambda:{str(c[_K0]).upper()for l in _rj(SCRATCH/'config/bottleneck-layers-v3.json').get('layers')or()for c in l.get('capturers')or()if isinstance(c,dict)and c.get(_K0)},set,(OSError,ValueError,KeyError,TypeError,AttributeError));b=_try(lambda:{str(k).upper():str(v['adr']).upper()for k,v in _rj(SCRATCH/_K46)['listings'].items()},dict,(OSError,ValueError,KeyError,TypeError,AttributeError));gt={}
 for i,sym in enumerate(global_top20_symbols()):
  for s in(sym,b.get(sym)):
   if s:
    gt.setdefault(s,len(f)+i)
 e=set(b.values())|_try(lambda:{str((it or{}).get(_K0)or '').upper()for sec in('cashtags','names')for it in(_rj(SCRATCH/_K50).get(sec)or{}).values()},set,(OSError,ValueError,TypeError,AttributeError))|set(radar_symbols());g=lambda u:(0,f[u])if u in f else(0,gt[u])if u in gt else(1,0)if u in e else(2,0)if u.endswith('.ST')else(3,0)if u in d else(4,0);return sorted(keys,key=lambda k:(g(str(k).upper()),str(k)))
@_safe(dict)
def option_lazy(report,now):
 doc=_rj(OPTIONS_FILE)
 if not pub.fresh_observations(doc,now)or not(f:={k:jd({k:v})[1:-1]for k,v in pub.market_options(doc,now).items()}):
  return{}
 o,h,lazy=(jd({_K12:'v213-options-v2',_K3:doc[_K3]})[:-1]+',','}',{});u=option_priority(report,f)
 for sk in OPTION_SHARD_KEYS:
  j,e=(0,len((o+'"options":{}'+h).encode(_K2))-1)
  while j<len(u)and e+len(f[u[j]].encode(_K2))+1<=OPTION_BLOB_MAX_BYTES:
   e+=len(f[u[j]].encode(_K2))+1;j+=1
  if not j:
   break
  lazy[sk],u=(o+'"options":{'+','.join(f[k]for k in u[:j])+'}'+h,u[j:])
 if _K51 not in lazy:
  return{}
 lazy.update(pub.lazy_options_coverage_body(lazy[_K51],now,tuple(lazy[k]for k in OPTION_SHARD_KEYS[1:]if k in lazy),prevalidated=True));w=lazy.get('v213:options-coverage:v1');return{}if w is None or len(w.encode(_K2))>OPTION_COVERAGE_MAX_BYTES or any(len(b.encode(_K2))>OPTION_BLOB_MAX_BYTES for b in lazy.values())else lazy
@_safe(dict)
def hv_blocks(report,prices,bars_cache=None,tickers=None):
 return pub.hv_blocks(SCRATCH,prices,list(dict.fromkeys([*(str(r[_K1])for r in report[_K4]),*(str(t).upper()for t in tickers or())])),bars_cache=bars_cache)
@_safe()
def price_doc(now,path=None):
 import public_options_provider_gate as pg
 td,b=now.astimezone(timezone.utc).date(),Path(path)if path is not None else(PRICE_CACHE_FILE if SCRATCH==_REPO else SCRATCH/_K62)
 if not(pg.price_provider_admitted(yts.PROVIDER_ID,SCRATCH if(SCRATCH/'config/public-prices-provider-candidates.json').is_file()else _REPO,today=td)and b.is_file()):return None
 doc=_rj(b)
 if not isinstance(doc,dict)or not isinstance(syms:=doc.get(_K26),dict):return doc
 bd,lin=SCRATCH/'data/cache/universe_prices/bars',_try(lambda:yts.load(SCRATCH/'config/listing-lineage-v1.json'),dict)
 qset={str((x.get(_K0)if isinstance(x,dict)else x)or '').upper()for x in(doc.get('quarantined')or())}
 n_sh=[s for s,r in syms.items()if isinstance(r,dict)and r.get(_K32)=='QUOTED'and r.get(_K40)and r.get('cagr_2y')is None]
 miss=[s for s in(cp.price_target_symbols(SCRATCH)if path is None else())if s not in syms and s.upper()not in qset]
 shm=_try(lambda:yts._C(list(dict.fromkeys([*n_sh,*miss])),a=SCRATCH/'data/cache/v21/company_tickers_exchange.json',b=SCRATCH/'data/cache/v3/companyfacts',root=SCRATCH),dict)if(n_sh or miss)else{}
 def _bt(sym):
  if bd.is_dir()and(rb:=yts.load_bars(bd,sym)):return[(yts._b5(r[0]),float(r[2]if len(r)>2 and r[2]else r[1]),float(r[1]))for r in rb if isinstance(r,list)and len(r)>=2 and r[1]>0]
  if not(SCRATCH/'data/cache/global_pit.sqlite').is_file():return[]
  import global_universe as gp;c=gp.open_runtime_store(SCRATCH)
  if c is None:return[]
  try:return[(d,float(r[2]or r[1]),float(r[1]))for r in gp.prices_asof(c,sym,td.isoformat(),limit=800)if(d:=cp.parse_iso_day(r[0]))is not None and pos_float(r[1])]
  finally:gp.close_safely(c)
 bm=doc.get('benchmarks')if isinstance(doc.get('benchmarks'),dict)else{}
 for s in n_sh:
  r,pb=syms[s],_bt(s);ok,cj,_=yts.adjudicate_price_jumps(SCRATCH,s,pb,{},r.get(_K40)or(),shm.get(s.upper()))if pb else(False,[],'NO_BARS')
  if ok and pb:
   rr={k:v for k,v in(r.get('return_reasons')or{}).items()if k!='cagr_2y'};r={**{k:v for k,v in r.items()if k!='return_reasons'},**yts.mask_jump_windows(yts._a(pb,h=lin.get(s)),cj,shares_continuous=True),_K40:cj,**({'return_reasons':rr}if rr else{})}
   for rk,bk in(('relative_qqq_6m','QQQ'),('relative_soxx_6m','SOXX')):
    br=bm.get(bk)if isinstance(bm.get(bk),dict)else{};r[rk]=round(r['ret_6m']-br['ret_6m'],6)if r.get('ret_6m')is not None and br.get('ret_6m')is not None else r.get(rk)
   syms[s]=r
  elif(d1:=cp.parse_iso_day(r.get('asof')))and(d0:=cp.parse_iso_day(r.get('history_start')))and(d1-d0).days>=725:
   rr=dict(r.get('return_reasons')or{});rr.setdefault('cagr_2y','DISTRIBUTION_IN_WINDOW');syms[s]={**r,'return_reasons':rr}
 if miss:
  fxr=((doc.get('fx')or{}).get('rates')or{})if isinstance(doc.get('fx'),dict)else{};adrs=_try(lambda:yts.load_adr_map(SCRATCH/_K46),dict)
  for s in miss:
   pb=_bt(s)
   if not pb or(td-pb[len(pb)-1][0]).days>7:continue
   mk,cc=yts.symbol_market_currency(s);cc=yts.normalize_quote_currency(cc);_,jm,_=yts.assess_outliers(pb,{});ok,jm,_=yts.adjudicate_price_jumps(SCRATCH,s,pb,{},jm,shm.get(s))if jm else(False,[],'NO_JUMPS')
   fm=yts.mask_jump_windows(yts._a(pb,h=lin.get(s)),jm,shares_continuous=ok)if jm else yts._a(pb,h=lin.get(s))
   if fm.get('asof')is None or fm.get('price')is None:continue
   fe=fxr.get(yts.SUBUNIT_CCY.get(cc,cc));fu=(round(fe['usd_per_unit']*0.01,10)if cc in yts.SUBUNIT_CCY else fe['usd_per_unit'])if isinstance(fe,dict)and pos_float(fe.get('usd_per_unit'))else(1.0 if cc=='USD'else None);ao=adrs.get(s);hv=yts._a1([a for _,a,_ in pb],252,21)
   syms[s]={_K0:s,'market':mk,_K9:cc,_K32:'QUOTED',_K5:'OK','source':yts._q,_K41:f'https://finance.yahoo.com/quote/{s}',_K39:str(doc.get(_K3)or cp.utc_iso(now)),'bar_count':len(pb),'missing_bars':0,'splits':[],**({_K40:jm}if jm else{}),**({'hv30':hv}if hv is not None else{}),**fm,_K33:fu,'closes_w':[[d.isoformat(),round(a,4)]for d,a,_ in pb[::-1][:5*156:5][::-1]],'fx_source':fe.get('source')if isinstance(fe,dict)else None,'price_usd':round(fm['price']*fu,6)if fu is not None else None,**yts.compute_market_cap(fm['price'],fu,shm.get(s),adr_ratio=ao['ratio']if ao else None),**({'adr_underlying':ao['listing'],'adr_name_zh':ao.get('name_zh')}if ao else{})}
 return doc
without_options=lambda lazy:{k:v for k,v in lazy.items()if not k.startswith('v213:options')}
@_safe(dict)
def global_price_lazy(now,path=None):
 doc=_rj(path or PRICE_SHARDS_FILE);d=parse_utc_iso(str(doc.get(_K3)or ''))
 if doc.get(_K12)!=yts.SHARD_SCHEMA or d is None or(not timedelta(minutes=-5)<=now-d<=pub.PRICE_SHARD_MAX_AGE):return{}
 return{f'v213:prices:v1:{m}':b for m,s in sorted((doc.get('shards')or{}).items())if m in yts.COMPATIBLE_PRICE_MARKETS and isinstance(s,dict)and(s.get(_K12)==yts.SHARD_SCHEMA)and(s.get('market')==m)and isinstance(s.get(_K6),dict)and((sg:=parse_utc_iso(str(s.get(_K3)or doc[_K3])))is not None)and(timedelta(minutes=-5)<=now-sg<=pub.PRICE_SHARD_MAX_AGE)and(len((b:=jd(s)).encode(_K2))<=PRICE_BLOB_MAX_BYTES)}
@_safe(dict)
def price_lazy(now,path=None,doc=None,shards_path=None):
 d=global_price_lazy(now,shards_path);doc=doc if doc is not None else price_doc(now,path)
 if doc is not None:
  for k,v in yts.build_sealed_price_shards(doc,now,max_bytes=PRICE_BLOB_MAX_BYTES)[0].items():
   if k not in d:d[k]=v;continue
   bs,os_=json.loads(d[k]),json.loads(v);sr=list(bs.get('sources')or());yi=next((i for i,s in enumerate(sr)if isinstance(s,dict)and s.get('id')=='yahoo-daily-close'),None)
   if yi is None and os_.get('sources'):yi=len(sr);sr.append(os_['sources'][0])
   rw,mk=dict(bs.get(_K6)or{}),bs.get('market')
   for s,rv in(os_.get(_K6)or{}).items():
    bk=s if mk=='US'or '.'not in s else s.rsplit('.',1)[0];eks=[ek for ek in rw if ek.endswith('|'+bk)]if mk=='EUROPE'else[]
    if mk=='EUROPE'and len(eks)>1:continue
    tk=eks[0]if eks else(s if mk=='EUROPE'else bk)
    if tk not in rw or str(rv[2]or '')>str(rw[tk][2]or ''):rw[tk]=[*rv[:4],yi or 0]
   cd={**bs,_K3:max(str(bs.get(_K3)or ''),str(os_.get(_K3)or '')),'sources':sr,_K6:rw,**({_K33:os_[_K33]}if os_.get(_K33)else{}),**({_K16:{**(bs.get(_K16)or{}),**os_[_K16]}}if os_.get(_K16)else{})}
   for o in(cd,{k0:v0 for k0,v0 in cd.items()if k0!=_K33}):
    if len((se:=jd(o)).encode(_K2))<=PRICE_BLOB_MAX_BYTES:d[k]=se;break
 return{}if any((len(b.encode(_K2))>PRICE_BLOB_MAX_BYTES for b in d.values()))else d
def worker_lazy_key_ok(key,root=SCRATCH):
 m=_try(lambda:re.search('SNAPSHOT_LAZY_KEY_RE = /(.+?)/;',(Path(root)/'cloud/src/v213/snapshot-seal.ts').read_text(encoding=_K2)),None,(OSError,UnicodeError));return bool(m and _try(lambda:re.fullmatch(m.group(1),key),None,re.error))
def _month_week(mw):
 s=str(mw);m=re.fullmatch('(\\d{6})([WF])(\\d)',s);return(m[1],int(m[3]),m[2]=='F')if m else(s[:6],3,False)
@_safe(dict)
def taifex_eod_lazy(root,now):
 if not cadence.v346_flag('V600_SEAL_TAIFEX_EOD'):
  return{}
 root=Path(root);g=max((p for p in(root.parent/'local-observations/taifex/taifex-options-eod-latest.json',root/'data/cache/taifex-options-eod-latest.json')if p.is_file()),key=lambda p:p.stat().st_mtime,default=None)
 if g is None or not worker_lazy_key_ok(TAIFEX_KEY,root):
  return{}
 d=[r for r in _rj(g).get('items')or()if isinstance(r,dict)and r.get('trading_session')=='REGULAR'and(r.get('option_type')in('call','put'))and(finite_float(r.get('strike'))is not None)];i=max((str(r.get('trade_date')or '')for r in d),default='')
 if not i or not 0<=(now.date()-date.fromisoformat(i)).days<=TAIFEX_MAX_AGE_DAYS:
  return{}
 b={'TXO':'TAIEX',**{str(c):k if str(k).upper().endswith(('.TW','.TWO'))else f'{k}.TW' for k,c in(_rj(root/'config/taifex-stock-option-underlyings-v1.json').get('single_stock_options')or{}).items()}};by={}
 for r in d:
  sym=b.get(r.get('contract_code'))
  if r.get('trade_date')==i and sym:
   by.setdefault(sym,{}).setdefault(str(r.get('contract_month_week')),[]).append(r)
 f=lambda r:[r['strike'],r.get('settlement_price'),int(r.get('open_interest_contracts')or 0),int(r.get('volume_contracts')or 0)];j=lambda rows,side:[f(r)for r in sorted((r for r in rows if r['option_type']==side),key=lambda r:(-(r.get('open_interest_contracts')or 0),-(r.get('volume_contracts')or 0),r['strike']))[:TAIFEX_STRIKES]];h=next((r['attribution']for r in d if isinstance(r.get('attribution'),dict)),{});e=jd({_K12:'v213-taifex-eod-v1','trade_date':i,_K3:now.strftime(_K37),'feed_type':'END_OF_DAY','session':'REGULAR','executable_quote':False,'attribution':{k:h.get(k)for k in('provider','dataset','dataset_url','license','license_url','notice')},_K26:{sym:{'contract':next((c for c,s in b.items()if s==sym)),'expiries':[{'e':mw,'c':j(exp[mw],'call'),'p':j(exp[mw],'put')}for mw in sorted(exp,key=_month_week)[:TAIFEX_EXPIRIES]]}for sym,exp in sorted(by.items())}});return{TAIFEX_KEY:e}if by and len(e.encode(_K2))<=TAIFEX_BLOB_MAX_BYTES else{}
macro_file=lambda:SCRATCH/'data/v342-macro/industry_rotation_latest.json';_MACRO_ARCH_ZH=_CAT['macro_arch_zh'];_CAPEX_UNMEASURED=_SU['capex_unmeasured'];_CAPEX_SIGN_ZH={1:'擴張',-1:'收縮',0:'持平'}
def macro_serenity(industries,deep):
 if not(i:=cp.load(SCRATCH)):
  return(None,deep)
 A=[r for r in i.get(_K11)or()if isinstance(r,dict)and r.get(_K0)];z=i.get('lead_telemetry')if isinstance(i.get('lead_telemetry'),dict)else{};o={str(k).upper():v for k,v in(z.get('capex')or{}).items()if v in(-1,0,1)};lc=[finite_float(r.get(_K27))for r in A];g=sorted(((sum((1 for r in A if r.get(_K22)==a)),_MACRO_ARCH_ZH[a])for a in _MACRO_ARCH_ZH),key=lambda t:-t[0]);b=lambda r,*codes:any((c in(r.get('reasons')or())for c in codes));bb=lambda rs:sum((1 for r in rs if(finite_float(r.get('buyback_ttm'))or 0.0)>0));e=['Serenity 100x 檢核摘要（本輪 Top20，時點資料）',*([f"供應鏈領先圖：已驗證邊 {int(z['edges'])} 條｜資本支出需求節點 {len(o)} 個（擴張 {sum((v>0 for v in o.values()))}／收縮 {sum((v<0 for v in o.values()))}）"]if z.get('edges')else[]),f'Top20 供應鏈領先：正向 {sum((1 for x in lc if x is not None and x>0))} 檔｜轉弱 {sum((1 for x in lc if x is not None and x<0))} 檔｜無訊號 {sum((1 for x in lc if not x))} 檔','Top20 財務形態：'+'｜'.join((f'{zh} {n}' for n,zh in g[:3]if n)),f"資本紀律：回購 {bb(A)} 檔｜股數淨減 {sum((1 for r in A if (finite_float(r.get('shares_yoy')) or 0.0)<0))} 檔｜ATM／稀釋觀察 {sum((1 for r in A if str(r.get('equity_capture') or 'NONE')!='NONE' or b(r,'ATM_SALES_OVERHANG','ATM_CAPACITY_UNKNOWN','EQUITY_CAPTURE_OVERHANG')))} 檔"];d={int(c):r for r in A if isinstance((c:=r.get('cik')),int)or str(c or '').isdigit()};f=[ln for ln in _try(lambda:_rj(SCRATCH/'config/supply-chain-lead-graph-v1.json').get('links'),None,Exception)or()if isinstance(ln,dict)and ln.get('metric_driver')=='capex'and(str(ln.get('verified_asof')or '9')<=str(z.get('asof')or ''))];h=_try(lambda:cp.safe_read_json(SCRATCH/_K53)[_K7][_K18],{},Exception)or{}if f and o else{};B,deep=({},dict(deep or{}))
 for D in industries or():
  y=str(D.get(_K20)or '');j=[int(x['cik'])for x in D.get('leaders')or()if isinstance(x,dict)and str(x.get('cik')or '').isdigit()];q=[d[c]for c in j if c in d]
  if q:
   B[y]=f"Serenity Top20 成分：{'、'.join((str(r['symbol']) for r in q[:4]))}｜回購 {bb(q)} 檔｜領先正向 {sum((1 for r in q if (finite_float(r.get('lead_confidence')) or 0.0)>0))} 檔"[:90]
  w={str((h.get(f'{c:010d}')or{}).get('t')or(d.get(c)or{}).get(_K0)or '').upper()for c in j}-{''};E=sorted({str(ln.get('upstream')or '').upper()for ln in f if str(ln.get('downstream')or '').upper()in w}&set(o));da=deep.get(y)
  if E and isinstance(da,dict)and(da.get('capex')==_CAPEX_UNMEASURED):
   deep[y]={**da,'capex':f"下游需求節點資本支出（時點申報）：{'、'.join((u+' '+_CAPEX_SIGN_ZH[o[u]] for u in E[:4]))}；其餘買方資本支出本資料集未量測"}
 return({'v':1,'lines':[x[:90]for x in e if x],**({'ind':B}if B else{})},deep)
@_safe()
def macro_body(now_stamp):
 import industry_rotation as ir;d,i=(pub.macro_builder,parse_utc_iso(now_stamp));f=offslot.load_fresh_cache(SCRATCH,'macro_industry',i);b=f is not None and isinstance(f.get(_K7),dict)
 if b and macro_file().is_file()and(n:=(SCRATCH/_K64)).is_file():
  e=ir.config_sha256(ir.load_config(n));h=cp.safe_read_json(macro_file())
  if f[_K7].get('config_sha256')!=e and isinstance(h,dict)and(h.get('config_sha256')==e):
   b=False
 if b:
  j,u,A=d.load_rotation_candidates(doc=f[_K7])
 else:
  j,u,A=d.load_rotation_candidates(macro_file())
 if A is None:
  return None
 g,(x,y)=({k:v for k,v in A.items()if k!='company_ranking'},d.evaluate_candidates(j));o,u=_try(lambda:macro_serenity(g.get('industries')or[],u),(None,u));z=update(SCRATCH/'data/v342-macro/top5_history.json',[{'id':c[_K20],'name':c['industry_name']}for c in x[:5]],g.get('industries')or[],(i+timedelta(hours=8)).strftime('%Y-%m-%d'),{c[_K20]for c in x});ty=g.get('treasury_yields');ty={'ty':{'d':str(ty.get('date')or '')[:10],**dict(zip(('y2','y10','y30','sp'),q))}}if isinstance(ty,dict)and None not in(q:=[finite_float(ty.get(k))for k in('y2','y10','y30','spread_10y_2y_bps')])else{};return next((w for rows,analyses in((x,u),(x,{c[_K20]:u[c[_K20]]for c in x[:5]if c[_K20]in u}),(x,{}),(x[:5],{}))if len((w:=jd({**d.build_macro_overview_output(rows,y,deep_analyses=analyses,rotation=g,generated_at=now_stamp,rotation_history=z),**({'serenity_context':o}if o else{}),**ty})).encode(_K2))<=MACRO_BODY_MAX_BYTES),None)
@_safe(lambda:(None,{}))
def _nonsec_payload(now):
 doc=offslot.load_fresh_cache(SCRATCH,_K52,now,max_age_hours=96.0);p=doc[_K7]if doc else{};return({str(s).upper():v for s,v in(p.get(_K26)or{}).items()}if doc else None,{str(s).upper():v for s,v in(p.get('tw')or{}).items()})
@_safe(lambda:(None,{},{}))
def _nonsec_subset(now,syms,*,ignore_age=False):
 import global_universe as gu;doc=offslot.load_fresh_cache(SCRATCH,_K52,now,max_age_hours=96.0,ignore_age=ignore_age,merge_shards=False)
 if not doc:return(None,{},{})
 p,want=(doc[_K7],{s for x in syms if(s:=str(x or '').strip().upper())});tw={str(s).upper():v for s,v in(p.get('tw')or{}).items()}
 if not want:return({},tw,{})
 pm=gu.merge_nonsec_shards(offslot.cache_path(SCRATCH,_K52),p,only_markets={gu.market_code_of(s)for s in want})if p.get('sharded')is True else p
 return({u:v for s,v in(pm.get(_K26)or{}).items()if isinstance(v,dict)and(u:=str(s).upper())in want},tw,{u:str(v)[:10]for k,v in(p.get('fetched_at')or{}).items()if(u:=str(k).upper())in want})
fundamentals_cache=lambda now:_nonsec_payload(now)[0]
@_safe(dict)
def ladder_blocks(report,now,prices=None,fund=None,index=None,tw=None,load=None,bars_cache=None):
 if not cadence.v346_flag('V346_SEAL_LADDERS'):
  return{}
 import revenue_consensus_quarterly as ladders;return ladders.attach(ladders.build_all(ladders.build_inputs(report,SCRATCH,now,prices,fund if fund is not None else fundamentals_cache(now),index=index,tw=tw,load=load,bars_cache=bars_cache),now.date())['blocks'],SCRATCH,now)
@_safe()
def u4_blocks(report,now,metrics,prices=None,index=None,fund=None,tw=None,load=None):
 import revenue_consensus_quarterly as li
 if fund is None and tw is None:
  fund,tw=_nonsec_payload(now)
 return pub.build(report[_K4],index if index is not None else li.facts_index(SCRATCH,now),metrics,fund or{},tw or{},now.date(),load,pub.adr_parents(SCRATCH),((prices or{}).get('fx')or{}).get('rates'))or None
@_safe()
def metric_blocks(report,now,prices,index=None,fund=None,load=None):
 if not cadence.v346_flag('V351_SEAL_METRICS'):
  return None
 import revenue_consensus_quarterly as mx;return mx.build([str(r[_K1])for r in report[_K4]],index if index is not None else mx.facts_index(SCRATCH,now),prices if vm_builder.quote_map(prices,[],now)is not None else None,now.date(),load=load,fund=fund if fund is not None else fundamentals_cache(now),root=SCRATCH)or None
@_safe()
def nonus_lookup(report):
 f=_try(lambda:_rj(SCRATCH/_K59),exc=(OSError,ValueError))
 def _ap():
  g=cp.load(SCRATCH);e=[*(s for r in(g or{}).get(_K11)or()if isinstance(r,dict)and '.'in(s:=str(r.get(_K0)or '').upper())),*(s for s in radar_symbols()if '.'in s),*_try(lambda:[str(k).upper()for k in _rj(SCRATCH/_K46)['listings']],list,(OSError,ValueError,KeyError,TypeError,AttributeError))]
  if g is None:
   return(e,False)
  i=[str(m[_K0]).upper()for m in g.get(_K24)or()if isinstance(m,dict)and '.'in str(m.get(_K0)or '')];h=[s for s in sorted(cp.evicted(SCRATCH,_ev_day(report)))if '.'in s];sn=set(e)|set(i)|set(h);return([*e,*i,*h,*_interleave_by_suffix((s for s in cp.global_symbols(SCRATCH)if s not in sn))],True)
 d,b=_try(_ap,([],False));return build([str(r[_K1])for r in report[_K4]],f,_rj(SCRATCH/_K50),extra_symbols=d or None,numeric_aliases=b)
@_safe(dict)
def evicted_rows(report):
 b={str(x[_K1]).upper()for x in report[_K4]};d={}
 for s,r in cp.evicted(SCRATCH,date.fromisoformat(str(report[_K3])[:10])).items():
  if s in b:
   continue
  gr=r.get('gate_reason')or r.get('reason');d[s]={'ev':r['evicted_on'],'rk':r.get('last_rank'),'v':r.get('last_score'),'n':str(r.get('name')or '')[:40],**({'rsn':('PHASE_GATE_EXITED'if gr=='PHASE_BROKEN'else str(gr))[:40]}if gr else{}),**{dk:str(v)[:lim]for dk,sk,lim in(('ec',_K15,32),('ar',_K22,40),('fl','falsifier',80))if(v:=r.get(sk))},**{dk:round(fv,4)for dk,sk in(('yoy','yoy'),('sy',_K45),('gm',_K14))if(fv:=cp.finite_float(r.get(sk)))is not None and-100<fv<10000}}
 return d
_SR_SIG_ZH,_SR_FQ_ZH=(_CAT['sr_sig_zh'],_CAT['sr_fq_zh']);_SR_DENY_PAT='成長分|機會分|評分|分數|爆發力|(?<!非)目標價|EPS\\s*情境|[Mm]onopoly|2Y CAGR|(?<![A-Za-z_])[Ss]core(?![A-Za-z_])|target price|price target'
_SR_TIER3_RE=re.compile('tier[-\\s_]?3|public_social_web|reddit|substack|hn_algolia|hacker\\s*news|google_news|serenity_archive',re.I);_SR_T3_TAGS=frozenset(('3','tier3','tier_3','public_social_web'))
_sr_is_t3=lambda obj,txt='':isinstance(obj,dict)and(str(obj.get('tier')or '').lower()in _SR_T3_TAGS or str(obj.get('source_tier')or '').lower()in _SR_T3_TAGS)or bool(txt and _SR_TIER3_RE.search(txt))
_sr_usd=lambda v:f'${v/1000000000.0:.1f}B'if v>=999500000.0 else f'${v/1000000.0:.0f}M'if v>=999500.0 else f'${v/1000.0:.0f}K'if v>=999.5 else f'${v:.0f}'
_sr_cr=lambda m:'｜'.join([*(f'{lbl} {_sr_usd(v)}' for lbl,k in(('回購','buyback_ttm'),('股利','dividends_ttm'),('SBC','sbc_ttm'))if(v:=finite_float(m.get(k)))is not None and v>=0),*((f"股數 {'0.0%'if(sr0:=round(sy*100,1))==0 else f'{sr0:+.1f}%'}",)if(sy:=finite_float(m.get(_K45)))is not None else())])or None
@_safe()
def serenity_blocks(report,nonsec=None):
 if not(ad:=cp.load(SCRATCH)):
  return None
 j,q,an=(re.compile('\\b[A-Z][A-Z0-9]*(?:_[A-Z0-9]+)+\\b'),re.compile(_SR_DENY_PAT),{})
 def clean(raw):
  if not isinstance(raw,str):
   return None
  s=re.sub('\\s{2,}',' ',j.sub('',re.sub('[\\r\\n\\t]+',' ',raw))).strip(' 、；;｜|：:,');return None if not s or j.search(s)or q.search(s)else s[:64].rstrip(' 、；;｜|：:,')or None
 aa=lambda rw:('現金流為正｜歷史實績'if rw>=90 else f'現金跑道 {rw:.1f}季｜歷史實績')if rw is not None and rw>=0 else None;R=list((ad.get(_K24)or())[:30]);ag={str(m.get(_K0)or '').upper()for m in R if isinstance(m,dict)}
 for m in[*R,*(r for r in ad.get(_K11)or()if isinstance(r,dict)and str(r.get(_K0)or '').upper()not in ag)]:
  if not isinstance(m,dict)or not m.get(_K0):
   continue
  sym,au,ar=(str(m[_K0]).upper(),m.get(_K21)or{},str(m.get(_K22)or '')[:40]);th,ec=(str(au.get(_K30)or '')[:24],str(m.get(_K15)or au.get(_K15)or 'NONE')[:32])
  if not(ar and th):
   continue
  op=[_SR_SIG_ZH.get(x,str(x))[:40]for x in(au.get('operating_signals')or())[:4]if x];rf=[_SR_SIG_ZH.get(x,str(x))[:40]for x in(au.get('risk_flags')or())[:4]if x];fl=[(f"{x.get('date','')} {x.get('test','')}".strip()if isinstance(x,dict)else str(x))[:80]for x in(au.get('falsifiers')or())[:2]if x];A=au.get('ue')or m.get('ue')
  if not A and(ud:=(au.get('unit_econ')or m.get('unit_econ'))):
   A=ud if isinstance(ud,str)else ud.get(_K49)or '、'.join((f'{lbl} {v:.1f}%' for k,lbl in(('gross_margin_pct','毛利率'),('operating_margin_pct','營益率'),('incremental_margin_pct','增量率'))if(v:=finite_float(ud.get(k)))is not None))if isinstance(ud,dict)else None
  A=A or('、'.join(op[:3])if op else None);M=au.get('fq')or m.get('fq')
  if not M and(fd:=(au.get('forensic')or m.get('forensic'))):
   if isinstance(fd,str):
    M=fd
   elif isinstance(fd,dict):
    ff=[str(x)for x in fd.get('flags')or()if x];ai,at=([x for x in ff if x!=_K67],_K67 in ff);M='毛利與應收須檢視'if 'MARGIN_ANOMALY'in ai or('AR_DIVERGENCE'in ai and 'GROSS_MARGIN_CONTRACTING'in(au.get('risk_flags')or()))else '、'.join((_SR_FQ_ZH.get(x,_SR_SIG_ZH.get(x,x))for x in ai[:2]))if ai else('應計品質穩健、增量利益率改善'if at else '應計品質穩健')if fd.get('sloan_accrual')is not None else '增量利益率改善'if at else None
  if not M and(al:=[str(x)for x in au.get('risk_flags')or()if str(x)in _SR_FQ_ZH]):
   M='毛利與應收須檢視'if{'GROSS_MARGIN_CONTRACTING','RECEIVABLES_OUTPACING_REVENUE'}<=set(al)else '、'.join((_SR_FQ_ZH[x]for x in al[:2]))
  P=None
  if isinstance((ak:=(au.get('lc')or m.get('lc'))),str)and(not(_sr_is_t3(au,ak)or _sr_is_t3(m))):
   P=ak
  elif isinstance((ld:=(au.get('lead')or m.get('lead')or au.get('supply_lead')or m.get('supply_lead')or au.get('lead_graph'))),str)and(not(_sr_is_t3(au,ld)or _sr_is_t3(m))):
   P=ld
  elif isinstance(ld,dict)and(not _sr_is_t3(ld)):
   h=[s for s in ld.get('sources')or()if isinstance(s,str)and s.strip()];af=[s.split('@',1)[0].strip()for s in h if not _SR_TIER3_RE.search(s)]
   if not(h and(not af)):
    cf=finite_float(ld.get(_K27));P='下游庫存增速偏高，領先訊號阻斷'if ld.get('bullwhip_blocked')or 'LEAD_BULLWHIP_BLOCKED'in(ld.get('flags')or())else ld[_K49]if isinstance(ld.get(_K49),str)and(not _SR_TIER3_RE.search(ld[_K49]))else((f"供應鏈領先正向（{'、'.join(af[:2])}）"if af else _K68)if cf>0 else f"供應鏈上游轉弱（{'、'.join(af[:2])}）"if af else _K69)if cf is not None and(not isinstance(ld.get(_K27),bool))and(cf!=0)else None
  elif(cf:=finite_float(au.get(_K27)if au.get(_K27)is not None else m.get(_K27)))is not None and(not(_sr_is_t3(au)or _sr_is_t3(m)))and(cf!=0):
   P=_K68 if cf>0 else _K69
  E,B=(au.get('vg')or m.get('vg'),au.get(_K35)if au.get(_K35)is not None else m.get(_K35))
  if not E and isinstance((vd:=(au.get('valuation')or m.get('valuation')or au.get('multiples')or m.get('multiples'))),dict):
   aC,X,F=(str(vd.get('valuation_regime')or vd.get('mode')or ''),pos_float(vd.get('ev_ttm_gross_profit')or vd.get('ev_gp')),pos_float(vd.get('ev_ttm_revenue')or vd.get('ev_rev')));rw=finite_float(vd.get(_K35)if vd.get(_K35)is not None else B);E=f'EV/毛利 {X:.1f}倍｜歷史實績'if X else(f'EV/營收 {F:.1f}倍｜無內在錨點（歷史實績）'if aC==_K70 else f'EV/營收 {F:.1f}倍｜歷史實績')if F else 'EV/營收｜無內在錨點（歷史實績）'if aC==_K70 else '僅隱含預期反推｜歷史實績'if aC=='IMPLIED_EXPECTATION_ONLY'else aa(rw)
  elif not E:
   E=aa(finite_float(B))
  L=au.get('rt')or m.get('rt')or au.get('next_check')or m.get('next_check')or(fl[0]if fl else None);an[sym]={'ar':ar,'th':th,'ec':ec,**({'op':op}if op else{}),**({'rf':rf}if rf else{}),**({'fl':fl}if fl else{}),**{k:cv for k,raw in(('ue',A),('fq',M),('cr',_sr_cr(m)),('lc',P),('vg',E),('rt',L))if(cv:=clean(raw))}}
 import bottleneck_top20_v3 as bt,global_universe as gu,serenity_archetypes as sa;z={}
 for m in[*R,*(ad.get(_K11)or())]:
  if isinstance(m,dict)and m.get(_K0):
   z.setdefault(str(m[_K0]).upper(),m)
 rep_u={str(r.get(_K1)or '').upper():r for r in(report.get(_K4)or())if isinstance(r,dict)and r.get(_K1)};rep_q=report.get(_K19)if isinstance(report.get(_K19),dict)else{}
 su_p=SCRATCH/_K53;su_recs=((cp.safe_read_json(su_p)or{}).get(_K7)or{}).get(_K18)if su_p.is_file()else None;su_by_t={str(v['t']).upper():(int(k),v)for k,v in(su_recs.items()if isinstance(su_recs,dict)else())if isinstance(v,dict)and v.get('t')and str(k).isdigit()}
 if su_p.is_file()and len(an)<45:
  bw_m={str(r.get(_K0)or '').upper():r for k in(_K36,'sec_core_reserve',_K25)for r in(ad.get(k)or())if isinstance(r,dict)and r.get(_K0)}
  for r in[*(report.get('ranks')or()),*(u0 for u0 in(report.get(_K4)or())if isinstance(u0,dict)and u0.get('state')==_K54)]:
   sym=str((r or{}).get(_K1)or '').upper()
   if not sym or sym in an or len(an)>=45:continue
   bw=bw_m.get(sym)or{};ci,sr_u=su_by_t.get(sym,(bw.get('cik'),None));sic=str(bw.get('sic')or(sr_u or{}).get('s')or '');gmv=finite_float(bw.get(_K14)if bw.get(_K14)is not None else(sr_u or{}).get('gm'))
   ar=str(bw.get(_K22)or sa.classify_archetype(sym,sic,str(r.get(_K43)or ''),{_K14:gmv})[_K22])[:40];th=str(bw.get(_K30)or(_K61 if ar==_K66 else'EXPANSION_THESIS'))[:24];ec=str(bw.get(_K15)or'NONE')[:32]
   z[sym]={**bw,_K0:sym,**({'cik':ci}if isinstance(ci,int)and ci>0 else{}),'basis':'FULL',_K8:str(r.get(_K8)or '')[:10],_K13:str(r.get(_K13)or(sr_u or{}).get('q')or '')[:10],_K15:ec,'layer_evidence':'SUBINDUSTRY_MAPPED'if not str(r.get(_K43)or '').startswith('sic-')else'FUNDAMENTAL_SCREENED',_K16:{'disclosure_regime':'US_SEC',_K28:r.get(_K28),**({_K14:gmv}if gmv is not None else{})}}
   an[sym]={'ar':ar,'th':th,'ec':ec,**({'cr':crs}if bw and(crs:=clean(_sr_cr(bw)))else{})}
 rd=lambda rel:(d[_K7]if isinstance(d.get(_K7),dict)else d)if isinstance((d:=cp.safe_read_json(SCRATCH/'data/cache'/rel)),dict)else{};b=cp.deep_reports(rd('company_deep_reports_latest.json'));H=(p['notices']if isinstance(p.get('notices'),dict)else p)if isinstance((I:=offslot.load_fresh_cache(SCRATCH,'tw_regulatory',datetime.now(timezone.utc))),dict)and isinstance((p:=I.get(_K7)),dict)else{};f=max((x for x in(str(ad.get('asof')or '')[:10],str(report.get(_K3)or '')[:10])if cp.parse_iso_day(x)),default='');G=cp.parse_iso_day(f);u,_,e=(nonsec[0],None,nonsec[1])if nonsec is not None else(_nonsec_subset(datetime.now(timezone.utc),[s for s in an if '.'in s],ignore_age=True)if any(('.'in s for s in an))else({},{},{}));u=u or{};i=gu.open_runtime_store(SCRATCH)if any(('.'in s for s in an))else None
 try:
  ps=gu.pit_series(i,f,[s for s in an if'.'in s])if i is not None else{}
  for sym,blk in an.items():
   K=dict(z.get(sym,{}));K.pop('lifecycle',None);K.pop('source_view',None);K.setdefault('layer_evidence','SUBINDUSTRY_MAPPED'if K.get('layer')and not str(K.get('layer')).startswith('sic-')else'FUNDAMENTAL_SCREENED')
   if f:
    K['as_of']=f
   if not((K.get(_K16)if isinstance(K.get(_K16),dict)else{}).get('stale')is True or K.get('stale')is True):
    if isinstance(rq:=rep_q.get(sym),dict)and rq.get(_K47):K.setdefault(_K47,str(rq[_K47])[:10])
    if isinstance(ru:=rep_u.get(sym),dict):
     if ru.get(_K13):K.setdefault(_K13,str(ru[_K13])[:10])
     if ru.get(_K8):K.setdefault(_K8,str(ru[_K8])[:10])
    if sym in su_by_t and isinstance(su_r:=su_by_t[sym][1],dict)and su_r.get('q'):K.setdefault(_K47,str(su_r['q'])[:10])
    if '.'in sym:
     K.setdefault('disclosure_regime','NONUS_IFRS_OR_LOCAL')
     if not(K.get(_K47)or K.get(_K13)or K.get(_K8))and(aM:=gu._pit_merge(ps.get(sym),u.get(sym),f,min(f,es)if(es:=e.get(sym))and f else es)):
      if(pe:=max((d0 for k0 in('quarterlyTotalRevenue','quarterlyOperatingRevenue','annualTotalRevenue','annualOperatingRevenue')for d0,_ in gu._pit_rows(gu._ccy_guard(aM,f)[0],k0,f)),default='')):K[_K13]=pe
   if isinstance((ax:=b.get(sym)),dict):
    K.setdefault('deep_report',ax);K.setdefault('as_of',ax.get('as_of'))
    if _K10 not in K and isinstance((co:=ax.get(_K10)),dict):
     st,aq=(str(co.get(_K5)or '').upper(),str(co.get(_K9)or 'USD'))
     if st==_K48:
      K[_K10]={'kind':_K48}
     elif st=='DISCLOSED':
      if(av:=pos_float(co.get('rpo'))):
       K[_K10]={'kind':'RPO',_K23:av,_K9:aq,**({'yoy':co['rpo_yoy']}if co.get('rpo_yoy')is not None else{})}
      elif(bk:=pos_float(co.get('backlog'))):
       K[_K10]={'kind':'BACKLOG',_K23:bk,_K9:aq}
      elif(cl:=pos_float(co.get(_K29))):
       K[_K29]={_K23:cl,_K9:aq}
   if G is not None and _K10 not in K and(_K29 not in K):
    if '.'not in sym and isinstance((aw:=K.get('cik')),int)and(not isinstance(aw,bool))and(aw>0):
     U=SCRATCH.parent/'Cache';aB=gu.read(U/'sec_pit',aw)if(U/'sec_pit').is_dir()else None
     if isinstance(aB,dict)and isinstance(aB.get('i'),list)and aB['i']and not K.get(_K8):K.setdefault(_K8,str(aB['i'][len(aB['i'])-1][0])[:10])
     ac=({'cik':aw,'facts':aB['facts']}if isinstance(aB,dict)and isinstance(aB.get('facts'),dict)else None)or cp.safe_read_json(U/'sec_companyfacts/ciks'/f'CIK{aw:010d}.json')
     if isinstance(ac,dict)and ac.get('facts'):
      ao=gu.pit_facts_for(ac,f,(*cp.RPO_TAGS,*cp.DR_TAGS,*sum(cp.DR_SPLIT,[])));w=bt._instant_series(ao,cp.RPO_TAGS)[1];av=[r for r in w if(ed:=cp.parse_iso_day(r.get('end')))is not None and 0<=(G-ed).days<=180 and pos_float(r.get('val'))]
      if av:
       az=av[-1];ap=[r for r in w if(ed:=cp.parse_iso_day(r.get('end')))is not None and abs((date.fromisoformat(az['end'])-ed).days-365)<=45 and pos_float(r.get('val'))];K[_K10]={'kind':'RPO',_K23:float(az['val']),_K9:str(az.get('unit')or 'USD'),**({'yoy':float(az['val'])/float(ap[-1]['val'])-1.0}if ap else{})}
      else:
       n=None
       for Z in(*([[t]]for t in cp.DR_TAGS),cp.DR_SPLIT):
        ay,Y,ah=(0.0,None,None)
        for am in Z:
         O=[r for r in bt._instant_series(ao,am)[1]if(ed:=cp.parse_iso_day(r.get('end')))is not None and 0<=(G-ed).days<=180 and pos_float(r.get('val'))and(ah is None or r.get('end')==ah)]
         if O and(Y is None or str(O[-1].get('unit')or 'USD')==Y):
          ah=ah or str(O[-1].get('end')or '');Y=str(O[-1].get('unit')or 'USD');ay+=float(O[-1]['val'])
        if ay>=1000000.0 and(n is None or(str(ah or ''),ay)>(n[0],n[1])):
         n=(str(ah or ''),ay,Y or 'USD')
       if n:
        K[_K29]={_K23:n[1],_K9:n[2]}
    elif '.'in sym:
     if sym.endswith(('.KS','.KQ'))and isinstance((ko:=_try(lambda s=sym:bt.korea_orders(s,as_of=G))),dict):
      if ko.get('kind')=='BACKLOG'and pos_float(ko.get(_K23)):
       K[_K10]=ko
      elif ko.get('kind')==_K48:
       K[_K10]={'kind':_K48}
     if _K10 not in K and _K29 not in K and(aA:=gu._pit_merge(ps.get(sym),u.get(sym),f,min(f,es)if(es:=e.get(sym))and f else es)):
      Q,V,_=gu._ccy_guard(aA,f);D=dict(gu._pit_rows(Q,'quarterlyCurrentDeferredRevenue',f)or gu._pit_rows(Q,'quarterlyDeferredRevenue',f)or gu._pit_rows(Q,'annualCurrentDeferredRevenue',f)or gu._pit_rows(Q,'annualDeferredRevenue',f))
      if D and(ed:=cp.parse_iso_day((ek:=max(D))))is not None and(0<=(G-ed).days<=220):
       W=dict(gu._pit_rows(Q,'quarterlyNonCurrentDeferredRevenue',f)or gu._pit_rows(Q,'annualNonCurrentDeferredRevenue',f))
       if(aj:=(D[ek]+max(0.0,W.get(ek,0.0))))>=1000000.0:
        K[_K29]={_K23:float(aj),_K9:str(V or K.get(_K9)or 'USD')}
   blk.update(sa.serenity_evidence(K))
   if isinstance((ae:=H.get(sym)),dict)and(T:=[zh for k,zh in(('disposition','處置股分盤交易'),('attention','證交所注意股'))if ae.get(k)is True]):
    blk['rf']=list(dict.fromkeys([*T,*(blk.get('rf')or())]))[:4]
 finally:
  if i is not None:
   i.close()
 return an or None
@_safe(dict)
def view_model_lazy(report,option_bodies,ladders=None,extras=None,quotes=None,lookup=None,deep=None,badges=None,metrics=None,split=False,u4=None,serenity=None,deep_extra=None):
 def _zh():
  b=[str(r[_K1]).upper()for r in report.get(_K4,[])];d=pub.build_zh_names.names_for(b,identity_path=SCRATCH/_K59,names_path=SCRATCH/'data/cache/zh_names_latest.json',official_path=SCRATCH/'config/company-zh-names-v1.json');zh=_try(lambda:vm_builder.english_name_fallback(d,b,_rj(SCRATCH/_K59),pub.build_zh_names.listing_key,lookup),d,(OSError,ValueError));return dict(_try(lambda:vm_builder.english_name_fallback(zh,b,None,pub.build_zh_names.listing_key,None,{str(v[_K1]).upper():str(v['title'])for v in _rj(offslot.companyfacts_cache_dir(SCRATCH)/'company_tickers.json').values()}),zh,(OSError,ValueError,KeyError,TypeError,AttributeError)))
 return vm_builder.build_view_model_lazy(report,report_body=jd(report),option_lazy=option_bodies,zh_names=_try(_zh,dict),ladders=ladders,extras=extras,quotes=quotes,lookup=lookup,deep=deep,badges=badges,metrics=metrics,split=split,u4=u4,evicted=evicted_rows(report),serenity=serenity,deep_extra=deep_extra)
def write_run(report,source_bytes,now_dt,lazy,salt='',macro=False):
 now=now_dt.strftime(_K37);pub.GENERATED_AT=pub.PUBLISHED_DATA_AS_OF=pub.PROMOTED_AT=pub.CLAIMED_AT=now;y=sha(source_bytes+salt.encode());j,tx,u,q=(f'{now_dt:%Y%m%dT%H%M%SZ}-{y[:12]}',y[:32],_SU['hold_doc'],macro_body(now)if macro is False else macro);o={**{k:'[]' for k in _SU['eager_empty']},'scores:latest':'{}',**{k:jd(u)for k in _SU['eager_hold']},'last_successful_pipeline_timestamp':now,'v212:top20-report:latest':jd({**u,_K18:[]}),'v213:top20-report:latest':jd(report),pub.MACRO_KEY:q if q is not None else jd(u)};assert all((k in o for k in pub.OBJECT_KEYS if k!='v213:activation-claim'));o['v213:activation-claim']=jd({'schema_version':1,'transaction_id':tx,'run_id':j,'payload_digests':{n:pub._sha(o[pub.PAYLOAD_OBJECT[n]])for n in pub.PAYLOAD_NAMES},'claimed_at':now});x={'run_id':j,'transaction_id':tx};w,d=pub.build_seal(o,x,lazy or None);g=pub.pointer_text(x,d);i=f'snapshot:{j}:';f={'blob:v1:'+pub._sha(b):b for b in(lazy or{}).values()};f.update({i+k:o[k]for k in[*pub.OBJECT_KEYS,pub.MACRO_KEY]});f[i+pub.SEAL_KEY]=w;e=SCRATCH/'data/v342-snapshots'/j;_req(not e.exists(),'RUN_DIRECTORY_COLLISION',RuntimeError);e.mkdir(parents=True);(e/'objects.json').write_text(jd(f),encoding=_K2);(e/'pointer.raw.json').write_text(g,encoding=_K2);h={_K12:'V342_SEC_INSTALLED_SEAL_V1','run_id':j,'object_count':len(f),'eager_object_count':len(pub.OBJECT_KEYS)+1,'option_blob_count':sum((1 for k in lazy or{}if k.startswith('v213:options'))),'view_model_blob_count':sum((1 for k in lazy or{}if k.startswith('v213:vm:'))),'seal_sha256':d,'macro_body_sealed':q is not None,'macro_body_bytes':len(q.encode(_K2))if q is not None else 0,'report_sha256':sha(source_bytes),'real_kv_puts':0,'real_cloudflare_calls':0,'publish_authorized':False,'required_runtime_checks':'CADENCE_AND_ORIGINAL_SIGNED_ALLOWANCE'};(e/'summary.json').write_text(jd(h)+'\n',encoding=_K2);return(e,len(f))
def global_deep(report,deep,syms,extras,sr,bars,tickers,prices=None):
 e,f=({},dict(deep or{}));ps=prices.get(_K26)if isinstance(prices,dict)and isinstance(prices.get(_K26),dict)else{}
 for k,y in(('rdr',4),('gt20',3)):
  b=extras.get(k)or{}
  for r in b.get(_K6)or():
   e[r[1]]={'mkt':r[2],'yoy':r[y],'ind':r[7],'nm':b.get('names',{}).get(r[1]),'ind_en':b.get('ind_en',{}).get(r[1])}
 for s in syms:
  b=[r for r in bars.get(s)or()if isinstance(r,list)and len(r)>=2];d=str(b[-1][0])if b else '';qc=(ps.get(s)or{}).get(_K9)if isinstance(ps.get(s),dict)else None;px=[float(f'{v*cf[1]:.6g}'),cf[0],f'{d[:4]}-{d[4:6]}-{d[6:8]}'if d.isdigit()else d[:10]]if b and(v:=pos_float(b[-1][1]))and(cf:=pub.quote_currency(s,qc))else None
  if(g:={k:v for k,v in{**e.get(s,{}),'sr':(sr or{}).get(s),'px':px}.items()if v not in(None,'')}):
   f[s]={**f.get(s,{}),**g}
 return f if pub.build_company_deep(report,f,tickers)else deep
def main():
 H=OUT/_K63;report=_rj(H);_req(report[_K12]=='V342_SEC_GROWTH_TOP20_V2'and report.get('published')is True and(len(report['ranks'])==20)and(report.get(_K18)==report['ranks']),'SEC_REPORT_INVALID');W,T=(datetime.now(timezone.utc).replace(microsecond=0),H.read_bytes());opt_lazy,I=(option_lazy(report,W),price_doc(W));K,Q=(cadence.v346_flag('V347_SEAL_EXTRAS'),cadence.v346_flag('V346_SEAL_PRICES'));F,e=blocks347.l13f(SCRATCH,W)if K else(None,'FLAG_OFF');N,i=blocks347.rotation(SCRATCH,W)if K else(None,'FLAG_OFF')
 try:
  import revenue_consensus_quarterly as estimate_scorecard;sc,o=(estimate_scorecard.summary(SCRATCH,W),'OK')
 except Exception as error:
  sc,o=(None,'SC_'+type(error).__name__)
 r5=display(SCRATCH)if K else None;V,_=blocks347.global_top20(SCRATCH,W)if K else(None,'FLAG_OFF');Y=bottleneck_search_block(SCRATCH,W,report)if K else None;w={k:v for k,v in(('l13f',F),('rot',N),('sc',sc),('r5',r5),('gt20',V),('rdr',discovery_radar_block(SCRATCH,W)if K else None),('bnk',Y),('pst',cp.pool_stale(cp.safe_read_json(SCRATCH/_K42),W)))if v is not None};E=vm_builder.quote_map(I,[str(r[_K1])for r in report[_K4]],W)if Q else None;L,q,j=(nonus_lookup(report)if K else None,{},{});import revenue_consensus_quarterly as _li;h=lambda p:q.setdefault(str(p),_li._read_facts_file(p));n=_li.facts_index(SCRATCH,W);_ap=cp.load(SCRATCH)or{};u,G,_nft=_nonsec_subset(W,{*pub.adr_parents(SCRATCH).values(),*(str(r[_K1]).upper()for r in report[_K4]),*(str(m.get(_K0)or '').upper()for m in(_ap.get(_K24)or())[:30]if isinstance(m,dict)),*global_top20_symbols(),*radar_symbols()})
 try:
  E=pub.add_yahoo_caps(E,I,u)
 except Exception:
  pass
 U={t:v['q']['mc']for t,v in(E or{}).items()if 'mc'in v.get('q',{})};J=evicted_rows(report);y=[r for r in(L or{}).get(_K6,[])if str(r.get('s','')).upper().endswith(yts.NON_SEC_SUFFIXES)];g=[str(r[1]).upper()for r in V.get(_K6)or()if isinstance(r,list)and len(r)>=2 and('.'in str(r[1]))]if isinstance(V,dict)else[];f=g+[s for s in radar_symbols()if '.'in s]+[s for s in sorted(J or{})if '.'in s]+[str(r['s']).upper()for r in y if r.get('src')in('REVIEWED','REVIEWED+ID_SHARD','UNIVERSE','ID_SHARD')];x=list(dict.fromkeys([*f,*_interleave_by_suffix((str(r['s']).upper()for r in y))]))[:40];d=list(dict.fromkeys([str(r[_K1]).upper()for r in report[_K4]]+x));R=blocks349.deep_cards(SCRATCH,W,d,U,opt_lazy,hv_blocks(report,I,bars_cache=j,tickers=d))if K else None;D=serenity_blocks(report,nonsec=(u,_nft)if u is not None else None)if K else None;R=_try(lambda:global_deep(report,R,x,w,D,j,d,I),R)if K else None;X={t:b for t,dc in(R or{}).items()if(b:=blocks349.badges(dc))};B,P=(metric_blocks(report,W,I,index=n,fund=u,load=h),cadence.v346_flag('V351_SPLIT_COMPANY'));ca=_try(lambda:audit_sealed_cards(SCRATCH,report,E,B,D,W),None);A=view_model_lazy(report,opt_lazy,ladder_blocks(report,W,I,fund=u,index=n,tw=G,load=h,bars_cache=j),w,E,L,R,X,B,P,u4_blocks(report,W,B,I,index=n,fund=u,tw=G,load=h),serenity=D,deep_extra=set(d));lazy={**opt_lazy,**A,**(price_lazy(W,doc=I)if Q else{}),**taifex_eod_lazy(SCRATCH,W)};mb=macro_body(W.strftime(_K37));z,O=write_run(report,T,W,lazy,macro=mb);M={'local_seal_relative':str(z.relative_to(SCRATCH)),'local_object_count':O,'real_puts':0,**({'card_audit':ca}if isinstance(ca,dict)else{})}
 if lazy:
  M['fallback_seal_relative']=str(write_run(report,T,W,without_options(lazy) if opt_lazy else{},salt='V343-NO-OPTIONS',macro=mb)[0].relative_to(SCRATCH))
 OUT.mkdir(parents=True,exist_ok=True);(OUT/'v342-seal-latest.json').write_text(jd(M)+'\n',encoding=_K2);print(json.dumps({_K5:'SEALED_OFFLINE_HOLD','eager':len(pub.OBJECT_KEYS)+1,'local_objects':O,'option_keys':len(opt_lazy),'view_model_keys':len(A),'l13f':e,'rot':i,'sc':o,'r5':r5 is not None,_K16:0 if B is None else len(B),'split':P,'real_puts':0}))
MOVES_SHOWN,ROTATION_MAX_AGE=(8,timedelta(days=21))
def l13f(root,now,path=None):
 try:
  j=path or root/_K65
  if not j.is_file():
   return(None,'CACHE_MISSING')
  doc=_rj(j)
  if doc.get('refresh_status')!='COMPLETE'or 'history'not in doc:
   return(None,'CACHE_NOT_COMPLETE')
  b=doc['filing']['period']
  if offslot.stale_quarter(b,now)[_K5]=='STALE_QUARTER':
   return(None,'STALE_QUARTER')
  h=lambda r:abs(r.get('value_after_usd',0)+r.get('call_after_usd',0)-r.get('value_before_usd',0)-r.get('call_before_usd',0));g={r['key']:r for r in doc['exits']+[p['qoq']for p in doc['positions']if p.get('qoq')]if r[_K1]};e=sorted(g.values(),key=lambda r:-h(r))[:MOVES_SHOWN];f,d=({},doc.get('panel')or{})
  for i in doc.get('ownership_reconciliation',[]):
   f[i[_K5]]=f.get(i[_K5],0)+1
  return({'v':1,'period':b,_K8:doc['filing'][_K8],'lag_days':doc['filing_lag']['days'],'late_days':doc['filing_lag']['late_days'],'book_usd':doc['long_book_usd'],'positions':len(doc['positions']),'qoq':doc['qoq_counts'],'periods_held':len(doc['history']['periods']),'cusip_map_complete':doc['history']['cusip_coverage']['map_complete'],'moves':[[m[_K1],m['action'],m['shares_change_pct']]for m in e],'panel':{'ok':d.get('filers_ok'),'total':d.get('filers_total')},'recon':f,'regime_review':(doc.get('regime')or{}).get('review_overdue')},'OK')
 except Exception as err:
  return(None,f'CACHE_INVALID:{type(err).__name__}')
def rotation(root,now,path=None):
 try:
  g=path or root/_K53
  if not g.is_file():
   return(None,'CACHE_MISSING')
  doc=_rj(g)
  if not timedelta(minutes=-5)<=now-datetime.strptime(doc['collected_at'],_K37).replace(tzinfo=timezone.utc)<=ROTATION_MAX_AGE:
   return(None,'STALE_UNIVERSE_CACHE')
  f=doc[_K7].get('rotation');b=(f or{}).get('companies')or{}
  if not b.get(_K6):
   return(None,'NO_COMPLETE_ROTATION')
  import global_universe as t11;d=t11.gate({},(doc[_K7].get('receipt')or{}).get('anchor_audit')or{})['label'];e=lambda r:[r['rank'],r['move'],r['reason_zh']];return({'v':1,'q':b['quarter'],'label':d,'co':[[str(r['label']).upper(),*e(r)]for r in b[_K6][:20]],'ind':[[r['id'],str(r['label'])[:40],*e(r)]for r in((f.get('industries')or{}).get(_K6)or[])[:10]]},'OK')
 except Exception as err:
  return(None,f'CACHE_INVALID:{type(err).__name__}')
_deny=lambda:re.compile('|'.join(_rj(p if(p:=(SCRATCH/'config/denylist-v1.json')).is_file()else _REPO/'config/denylist-v1.json')['words']),re.I)
def _clean_ind(raw,deny):
 s=re.sub('\\s*[（(]SIC\\s*\\d+[）)]','',''.join((ch for ch in re.sub('[\\x00-\\x1f\\x7f\\s]+',' ',str(raw or ''))if(cp0:=ord(ch))<=65535 and not(127<=cp0<=159 or 55296<=cp0<=57343 or 8203<=cp0<=8207 or 8234<=cp0<=8238 or 8288<=cp0<=8303 or 65279==cp0 or 64976<=cp0<=65007 or cp0>=65534))))
 for b in(None,24):
  s=s.strip()[:b]
  while deny.search(s):
   s=re.sub(' {2,}',' ',deny.sub('',s))
 d,st=([],[])
 for ch in s:
  if ch in '（(':
   st.append(('）'if ch=='（'else ')',len(d)));d.append(ch)
  elif ch in '）)':
   if st:
    d.append(st.pop()[0])
  else:
   d.append(ch)
 if st:
  d=d[:st[0][1]]
 s=''.join(d).strip()
 while deny.search(s):
  s=re.sub(' {2,}',' ',deny.sub('',s)).strip()
 return s[:24].strip()
def _enrich(m,sym,deny,ex):
 zh,az=(_clean_ind(m.get(_K34),deny),_MACRO_ARCH_ZH.get((ar:=str(m.get(_K22)or '')),''))
 for k,v in(('names',_clean_ind(m.get('name'),deny)),('ind_en',az and ar.replace('_',' ').title())):
  if v:
   ex.setdefault(k,{})[sym]=v
 return az if az and(not zh or zh.endswith('市場標的'))else zh
_ymd=lambda s:bool(re.fullmatch('[0-9]{4}-[0-9]{2}-[0-9]{2}',s))
_pool_asof=lambda doc:max(x for x in(str(doc.get('asof')or ''),str(doc.get('numbers_asof')or ''))if _ymd(x))if any(_ymd(str(doc.get(k)or ''))for k in('asof','numbers_asof'))else ''
def global_top20(root,now,path=None):
 try:
  n=path or root/_K42
  if not n.is_file():
   return(None,'POOL_MISSING')
  doc=_rj(n);i=_pool_asof(doc)
  if not _ymd(i):
   return(None,'POOL_ASOF_INVALID')
  if not 0<=(now.date()-date.fromisoformat(i)).days<=14:
   return(None,'POOL_STALE')
  if not isinstance((b:=doc.get(_K11)),list)or not b:
   return(None,'NO_GLOBAL_TOP20')
  q=doc.get('global_coverage')if isinstance(doc.get('global_coverage'),dict)else{};g,h,f,ex=(_deny(),{},[],{})
  for m in b[:20]:
   if not(isinstance(m,dict)and m.get(_K0)):
    continue
   sym,o=(str(m[_K0]).upper()[:15],str(m.get('market')or 'US').upper()[:8]);h[o]=h.get(o,0)+1;e=m.get(_K21)if isinstance(m.get(_K21),dict)else{};d=m.get('yoy');j=round(float(d),4)if isinstance(d,(int,float))and(not isinstance(d,bool))else None;f.append([len(f)+1,sym,o,j if j is not None and abs(j)<10000 else None,str(e.get(_K30)or 'EXPANSION_THESIS')[:24],str(m.get(_K15)or e.get(_K15)or 'NONE')[:24],str(m['phase'])[:32]if m.get('phase')else None,_enrich(m,sym,g,ex)])
  if not f:
   return(None,'EMPTY_GLOBAL_ROWS')
  return({'v':1,'asof':i,'cov':[int(q.get(k)or 0)for k in('global_identity_total','evaluated_us','evaluated_nonus','eligible_us','eligible_nonus')],'mkts':dict(sorted(h.items())),_K6:f,**ex},'OK')
 except Exception as err:
  return(None,f'POOL_INVALID:{type(err).__name__}')
def discovery_radar_block(root,now,path=None):
 try:
  doc=_rj(path or root/_K42);j=_pool_asof(doc)
  if not _ymd(j)or not 0<=(now.date()-date.fromisoformat(j)).days<=14 or(not isinstance((b:=doc.get(_K25)),list)):
   return None
  i,n,ex=(_deny(),[],{})
  for m in b:
   m=m if isinstance(m,dict)else{};z,d,u,w=(pos_float(m.get('revenue_ttm_usd')),finite_float(m.get('score')),finite_float(m.get('adv_usd')),finite_float(m.get('yoy')));sym,y=(str(m.get(_K0)or '').strip().upper(),str(m.get('market')or '').strip().upper()or 'US')
   if len(n)==15 or z is None or d is None or(not re.fullmatch('[A-Z0-9][A-Z0-9.-]{0,14}',sym))or(not re.fullmatch('[A-Z]{2,8}',y))or(not 0.0<(g:=round(z/1000000.0,1))<=10000000.0)or(not 0.0<=(h:=round(d,1))<=100.0):
    continue
   q={x for x in(m.get('risk_tags')if isinstance(m.get('risk_tags'),list)else())if isinstance(x,str)};f={x for x in(m.get('flags')if isinstance(m.get('flags'),list)else())if isinstance(x,str)};o=('SMALL_CAP_DISCOVERY'in q or z<200000000.0,'LIQUIDITY_TIER_B'in q or(u is not None and u<5000000.0),m.get(_K15)not in(None,'','NONE')or 'EQUITY_CAPTURE_OVERHANG'in f,'REVENUE_STEP_CHANGE'in f,'FCF_POSITIVE_CONFIRMED'in f);w=None if w is None or abs((e:=round(w,4)))>=10000 else e;n.append([len(n)+1,sym,y,g,w,h,''.join((t for t,hit in zip('SLEJF',o)if hit)),_enrich(m,sym,i,ex)])
  return{'v':1,'asof':j,_K6:n,**ex}if n else None
 except Exception:
  return None
_BNK_SYMS=frozenset((str(it[0]).upper()for t in _CAT.get('topics')or()for it in t.get('leaders')or()if isinstance(it,list)and it));_TH_SHORT=_SU['th_short'];_bnk_key=lambda s:(f'{u}.AS'if'.'not in(u:=str(s or '').strip().upper())and u not in _BNK_SYMS and f'{u}.AS'in _BNK_SYMS else u)
UNSCREENED_ZH='增資狀態未篩'
def bottleneck_search_block(root,now,report=None,path=None):
 try:
  o=Path(path)if path is not None else Path(root)/_K42;doc=_rj(o)if o.is_file()else{};h=_pool_asof(doc);e=_ymd(h)and 0<=(now.date()-date.fromisoformat(h)).days<=14
  if not e:
   h=str((report or{}).get(_K3)or '')[:10]
   if not _ymd(h):
    return None
  US={_bnk_key(m.get(_K0))for k in(_K36,_K25,_K11,_K24)for m in(doc.get(k)or())if isinstance(m,dict)and(m.get('filings_unscreened')or m.get('wait_reason')==_K71)}if e else set()
  pt=_try(lambda:{str(x).upper()for x in __import__('bottleneck_top20_v3').pending_targets(__import__('bottleneck_top20_v3').load_actions(Path(root)/'config/corporate-actions-v1.json',today=now.date()))},set)
  b,d,dn=({},[],_deny());dok=lambda m:m.get(_K22)==_K66 and str(m.get('sic')or '').strip()!='3861'
  def put(sym,st,rk,sc,yoy,gm,th,ind='',un=False):
   u=_bnk_key(sym)
   if u in b or u in pt or str(sym or '').strip().upper()in pt or len(b)>=200 or not re.fullmatch('[A-Z0-9][A-Z0-9.-]{0,14}',u)or'_'in u:
    return
   ci=_clean_ind(str(ind or '').rpartition('・')[2][:16],dn);lb='C'if u in _BNK_SYMS else((ci if ci and re.search('[\u4e00-\u9fff]',ci)and not re.search('[A-Z0-9]+_[A-Z0-9]',ci)else _TH_SHORT.get(str(th or ''),'供給瓶頸'))[:16]or'供給瓶頸');lb=UNSCREENED_ZH if un or u in US else lb;rv=round(float(f),1)if(f:=finite_float(sc))is not None and 0.0<=f<=100.0 else None;yv=round(float(j),4)if(j:=finite_float(yoy))is not None and abs(j)<10000 else None;gv=round(float(n),4)if(n:=finite_float(gm))is not None and-5.0<n<5.0 else None;g=int(rk)if isinstance(rk,int)and(not isinstance(rk,bool))and(1<=rk<=500)else None;b[u]=[st,g,rv,yv,gv,lb];d.append(u)
  for cat_pass in(True,False):
   chk=lambda u,m:(lambda cu:(cu in _BNK_SYMS)if cat_pass else(cu not in _BNK_SYMS and dok(m)))(_bnk_key(u))
   if e:
    for i,m in enumerate((doc.get(_K11)or())[:20],1):
     if isinstance(m,dict)and chk(str(m.get(_K0)or '').strip().upper(),m):
      au=m.get(_K21)if isinstance(m.get(_K21),dict)else{};put(m.get(_K0),'T',i,m.get('score'),m.get('yoy'),m.get(_K14),au.get(_K30),m.get(_K34))
    for i,m in enumerate((doc.get(_K25)or())[:15],1):
     if isinstance(m,dict)and chk(str(m.get(_K0)or '').strip().upper(),m):
      put(m.get(_K0),'R',i,m.get('score'),m.get('yoy'),m.get(_K14),_K61,m.get(_K34))
    for i,m in enumerate((doc.get(_K24)or())[:150],1):
     if isinstance(m,dict)and chk(str(m.get(_K0)or '').strip().upper(),m):
      au=m.get(_K21)if isinstance(m.get(_K21),dict)else{};put(m.get(_K0),'P',i,m.get('score'),m.get('yoy'),m.get(_K14),au.get(_K30),m.get(_K34))
   if e:
    for m in doc.get(_K36)or():
     if isinstance(m,dict)and chk(str(m.get(_K0)or '').strip().upper(),m):
      put(m.get(_K0),'P',None,m.get('score'),m.get('yoy'),m.get(_K14),m.get(_K30),m.get(_K34),m.get('wait_reason')==_K71)
   if cat_pass:
    for r in((report or{}).get('ranks')or())[:20]:
     if isinstance(r,dict)and str(r.get(_K1)or '').strip().upper()in _BNK_SYMS:
      put(r.get(_K1),'P',None,r.get('score'),r.get(_K28),None,_K61)
  while d and len(jd({'v':1,'asof':h,'items':b}).encode(_K2))>4400:
   b.pop(d.pop(),None)
  return{'v':1,'asof':h,'items':b}if b else None
 except Exception:
  return None
l13f_block=lambda root,now,path=None:l13f(root,now,path)[0];extras=lambda root,now:{'l13f':blk}if(blk:=l13f_block(root,now))is not None else{};EVENTS_MAX_AGE,EVENTS_PER_NAME,RECORD_MAX_AGE_DAYS,HEAT_MAX_AGE=(timedelta(days=7),2,4,timedelta(days=7))
_EDGAR,NO_ROW_REASON=(re.compile('^https://www\\.sec\\.gov/Archives/edgar/data/0*(\\d{1,10})/(\\d{18})/([A-Za-z0-9_.-]+)$'),_SU['no_row_reason']);SUFFIX_JURISDICTION={s:markets_registry()['.'+s]['code']for s in _SU['suf_jur']}
edgar_path=lambda url:f'{m[1]}/{m[2]}/{m[3]}'if isinstance(url,str)and(m:=_EDGAR.match(url))else None;_load=_rj;layers=lambda root,now=None:{str(c[_K0]).upper():[str(lay['id']),str(lay['name_zh'])[:24]]for lay in cp.layers_doc(root)['layers']for c in lay['capturers']}
def f13(root,now,path=None):
 doc,b=(_rj(path or root/_K65),{})
 if doc.get('refresh_status')!='COMPLETE'or offslot.stale_quarter(doc['filing']['period'],now)[_K5]=='STALE_QUARTER':
  return{}
 for d in[p['qoq']for p in doc['positions']if p.get('qoq')]+list(doc['exits']):
  try:
   if d.get(_K1)and d.get('action'):
    f=d.get('shares_change_pct');e=d['value_after_usd']+d.get('call_after_usd',0)if d['action']!='EXIT'else d['value_before_usd']+d.get('call_before_usd',0);b[str(d[_K1]).upper()]=[doc['filing']['period'],str(d['action']),None if f is None else round(float(f),4),round(float(e))]
  except(KeyError,TypeError,ValueError):
   pass
 return b
_K8_ITEMS=(_rj(_REPO/'config/v352-8k-items-v1.json').get('items')or{})
def classify_filing_events(root,raw_events,now,f_recs=None):
 frs=f_recs if isinstance(f_recs,dict)else _try(lambda:filing_records(root,now),dict);mm,out={},[]
 for e in raw_events or():
  if not isinstance(e,dict):continue
  sym,pub,hl=str(e.get(_K0)or '').upper(),str(e.get('published_on')or ''),str(e.get('headline_zh')or '').strip();pd=cp.parse_iso_day(pub)
  if not sym or pd is None or not 0<=(now.date()-pd).days<=180:continue
  ep=edgar_path(e.get(_K41));ac=ep.split('/')[1]if ep and '/'in ep else'';fr=frs.get(sym)if isinstance(frs,dict)else None
  if not hl or'內容待查'in hl or'未自動摘錄'in hl:
   mt=None
   if isinstance(fr,dict):
    mt=next((f"8-K 項目 {it}｜{_K8_ITEMS[it]['zh']}"for fd,it,kp in(fr.get('k8')or())if it in _K8_ITEMS and((ac and kp and ac in str(kp))or fd==pub)),None)or next(('SEC 8-K 重大訂單或供應合約揭露'for fd,*_,op in(fr.get('on')or())if(ac and op and ac in str(op))or fd==pub),None)or next((f'{fm} 申報（申報不等於交易成立）'for fm,fd,mp in(fr.get('ma')or())if(ac and mp and ac in str(mp))or fd==pub),None)
    if not mt and isinstance(at:=fr.get('atm'),dict):
     mt='424B5 公開說明書補充申報'if isinstance(ap:=at.get('p'),list)and len(ap)>=3 and ap[0]==pub else f'{sh[0]} 貨架註冊申報'if isinstance(sh:=at.get('sh'),list)and len(sh)>=2 and sh[1]==pub else None
   if mt:hl=mt
   else:
    fm,ul=str(e.get('form')or '').strip().upper(),str(e.get(_K41)or '');sl=ul.rsplit('/',1)[len(ul.rsplit('/',1))-1].lower()[:48]
    dt=f'SEC {fm} 併購交易公開申報'if fm in('425','S-4','S-4/A','DEFM14A','PREM14A')else f"SEC {fm or '8-K'} 營運或財報附件申報"if any(t in sl for t in('ex99','press','earn','release','q1','q2','q3','q4'))else'公開資訊觀測站重大訊息公告'if fm=='MOPS_NOTICE'or sym.endswith(('.TW','.TWO'))else'韓國交易所公開揭露公告'if sym.endswith(('.KS','.KQ'))else f'SEC {fm} 重大事項公開申報'if fm else'官方監管機構重大訊息申報'
    ck=(fm,sl)
    if fm in('8-K','8-K/A','')and sl and len(mm)<8 and ck not in mm:
     op={'EARNINGS_OR_OPERATIONS':f"SEC {fm or '8-K'} 營運或財報公開申報",'MERGER_OR_TRANSACTION':f"SEC {fm or '8-K'} 交易或協議公開申報",'CAPITAL_OR_GOVERNANCE':f"SEC {fm or '8-K'} 治理或資本公開申報",_K60:dt}
     r=cp.system_one_decide({_K0:sym,'form':fm or'8-K','doc':sl,'on':pub},{'cat':{'type':'choice','question':'Classify this SEC filing slug.','criteria':op}},root=root,fallback={'cat':{'type':'choice','choice':_K60,'probabilities':{k:1.0 if k==_K60 else 0.0 for k in op},'confidence':1.0}})
     mm[ck]=op.get(((r.get('answers')or{}).get('cat')or{}).get('choice'),dt)if r.get(_K5)=='OK'else dt
    hl=mm.get(ck,dt)
  out.append((sym,pub,hl[:40],ep,1 if e.get(_K5)=='PRIMARY_REVIEWED'else 0))
 return out
def events(root,now,path=None):
 doc,d,sn=(_rj(path or root/'data/cache/public_event_research_latest.json'),{},set())
 if not timedelta(minutes=-5)<=now-parse_utc_iso(doc[_K39])<=EVENTS_MAX_AGE:return{}
 for sym,pub,hl,ep,rv in classify_filing_events(root,sorted(doc.get(_K17)or(),key=lambda x:str((x or{}).get('published_on')or ''),reverse=True),now):
  if(sym,pub,hl)not in sn and len(b:=d.setdefault(sym,[]))<EVENTS_PER_NAME:sn.add((sym,pub,hl));b.append([pub,hl,ep,rv])
 return d
def audit_sealed_cards(root,report,quotes,metrics,serenity,now):
 fl=[]
 for r in report.get(_K4)or():
  if not isinstance(r,dict)or not(s:=str(r.get(_K1)or '').upper()):continue
  q,mx,sr=(((quotes or{}).get(s)or{}).get('q')if isinstance(quotes,dict)else None),((metrics or{}).get(s)if isinstance(metrics,dict)else None),((serenity or{}).get(s)if isinstance(serenity,dict)else None)
  if isinstance(q,dict)and isinstance(mx,dict)and mx.get('r2')=='PRICE_HISTORY_UNDER_2Y'and'股數連續已查核'in str(q.get('on')or ''):fl.append({_K0:s,'issue':'FALSE_UNDER_2Y_WITH_CONTINUOUS_SHARES'})
  elif isinstance(sr,dict)and isinstance(c6:=sr.get('c6'),list)and('NONE'in c6 or'UNKNOWN'in c6):fl.append({_K0:s,'issue':'CONFIDENCE6_GAP','c6':c6})
 sp=fl[:5];rs=cp.system_one_decide({'asof':now.date().isoformat(),'flagged':sp},{'consistent':{'type':'noul','question':'Are these card audit items free of contradictions?'}},root=root,cross_check=True,fallback={'consistent':{'type':'noul','noul':0.0,'verdict':False,'confidence':1.0}})if sp else{_K5:'CLEAN','mode':cp.detect_system_one(root)['mode']}
 return{'checked':len(report.get(_K4)or()),'flagged_count':len(fl),'flagged':sp,'s1_status':rs.get(_K5),'s1_mode':rs.get('mode')}
def actions(root,now):
 import bottleneck_top20_v3 as ca,dynamic_pool as dp,global_universe as gu;doc=ca.load_actions(root/'config/corporate-actions-v1.json',today=now.date());g,d=(gu.cache_doc(root,'cache/sec_filings/latest.json').get(_K18)or{},now.date().isoformat());f={str(e[_K44]).upper():e for e in doc['entries']if e.get(_K5)=='PENDING'};h={}
 for sym,n in ca.public_notes(doc,asof=now.date()).items():
  i=str(n.get(_K44)or '').upper()
  if n.get(_K5)=='PENDING'and dp.pending_released(g,i,f.get(i,n),d):
   continue
  u=sym.upper();b=str(n.get('acquirer_symbol')or n.get('related_symbol')if sym==n[_K44]else n[_K44]);r=pos_float(n.get('exchange_ratio'));h[u]=[str(n['kind']),str(n[_K5]),n.get('expected_close')or n.get('distribution_date'),b,edgar_path(n.get(_K41)),*([float(r)]if u==i and r else())]
 return h
def _cycle(row):
 if not isinstance(row,dict)or _K31 in row:
  return['no',str((row or{}).get(_K31)or NO_ROW_REASON)[:40]]
 b=next((x for x in row.get('suggestions')or[]if x.get('role')=='BALANCED'),None)or next(iter(row.get('suggestions')or[]),None)
 if b is None:
  return['no',_SU['no_strike_reason']]
 iv,d=(b.get('iv'),b.get('delta'));return['ok',str(row['expiry']),int(row['dte']),round(float(iv),4)if isinstance(iv,(int,float))and(not isinstance(iv,bool))else None,round(float(d),3)if isinstance(d,(int,float))and(not isinstance(d,bool))else None,b.get('delta_basis')]
def rights_reason(root,jurisdiction,sealed_reason):
 b=[p for p in _rj(root/'config/public-options-provider-candidates.json')['providers']if jurisdiction in p['jurisdictions']];d=next((p for p in b if p.get('runtime_enabled')),None)or next(iter(b),None);return[jurisdiction,d['id']if d else None,d['rights_status']if d else 'NO_PROVIDER',sealed_reason]
def _adr_cycles(root,ticker,rows):
 f=_try(lambda:str(_rj(root/_K46)['listings'][ticker]['adr']).upper(),None,(OSError,ValueError,KeyError,TypeError))
 if f is None:
  return None
 b=rows.get(f)if isinstance(rows.get(f),dict)else{};g={}
 for k,d in(('w','weekly'),('m','monthly')):
  h=b.get(d);e=next((x for x in h.get('suggestions')or[]if x.get('role')=='BALANCED'),None)if isinstance(h,dict)else None
  if e and isinstance(e.get('bid'),(int,float))and(e['bid']>0)and isinstance(e.get('oi'),(int,float))and(e['oi']>=100):
   g[k]=_cycle(h)
 return{**g,'a':f}if g else None
def options(root,option_bodies,tickers,hv=None):
 g={}
 for key in OPTION_SHARD_KEYS:
  f=(option_bodies or{}).get(key)
  if isinstance(f,str)and f:
   for t,b in(json.loads(f).get('options')or{}).items():
    g.setdefault(str(t).upper(),b)
 h={}
 for raw in tickers:
  t=raw.upper();d=t.rsplit('.',1)[1]if '.'in t else '';b=g.get(t)if isinstance(g.get(t),dict)else{};blk=(hv or{}).get(t)
  if d in SUFFIX_JURISDICTION and(not(d=='ST'and any((isinstance(c,dict)and _K31 not in c for c in(b.get('weekly'),b.get('monthly')))))):
   e=next((c[_K31]for c in b.values()if isinstance(c,dict)and _K31 in c),None);h[t]={'r':rights_reason(root,SUFFIX_JURISDICTION[d],str(e)[:40]if e else None)}
   if hv is not None:
    i=_adr_cycles(root,t,g)or{};h[t].update({k:v for k,v in(('w',i.get('w')or pub.hv_cycle(blk,pub.WEEKLY_HORIZON)),('m',i.get('m')or pub.hv_cycle(blk,pub.MONTHLY_HORIZON)),('a',i.get('a')))if v})
  else:
   w,m=(_cycle(b.get('weekly')),_cycle(b.get('monthly')))
   if hv is not None:
    if w[0]=='no':
     w=['nm',*m[1:]]if m[0]=='ok'else pub.hv_cycle(blk,pub.WEEKLY_HORIZON)or w
    if m[0]=='no':
     m=pub.hv_cycle(blk,pub.MONTHLY_HORIZON)or m
   h[t]={'w':w,'m':m,**({'v':hc}if hv is not None and w[0]=='nm'and(hc:=pub.hv_cycle(blk,pub.WEEKLY_HORIZON))else{}),**({'h':blk['hv']}if blk and any((c[0]in('ok','nm')and c[3]is None for c in(w,m)))else{})}
 return h
filing_records=lambda root,now:{str(sym).upper():r for sym,r in(((offslot.load_fresh_cache(root,'sec_filings',now)or{}).get(_K7)or{}).get(_K18)or{}).items()if isinstance(r,dict)and r.get('u')and(0<=(now.date()-date.fromisoformat(r['u'])).days<=RECORD_MAX_AGE_DAYS)}
def atm_reason(atm,market_cap):
 import global_universe as t09a;p=atm.get('p')
 if not(p and p[2]or atm.get('q')):
  return None
 d=t09a.dilution_flags([{'atm':True,'capacity_usd':p[3]if p and p[2]else None}],market_cap,None);b=next((f for f in d['flags']if f.startswith('ATM')),None);return[b,d['atm_pct_of_market_cap']]if b else None
_from_records=lambda key:lambda root,now:{sym:r[key]for sym,r in filing_records(root,now).items()if r.get(key)}
def radar_heat(root,now):
 f=((offslot.load_fresh_cache(root,'news_radar',now)or{}).get(_K7)or{}).get('heat')or[]
 if not f:
  return{}
 b={}
 for e in offslot.parse_sec_universe((offslot.companyfacts_cache_dir(root)/'company_tickers.json').read_bytes()):
  if e.get('tickers'):
   b.setdefault(int(e['cik']),str(e['tickers'][0]).upper())
 g={}
 for r in f:
  try:
   sym=b.get(int(r.get('cik',-1)));d=str(r.get('last_seen')or '')[:10]
   if sym and r.get('gate_ok')is True and re.fullmatch('\\d{4}-\\d{2}-\\d{2}',d)and(0<=(now.date()-date.fromisoformat(d)).days<=HEAT_MAX_AGE.days):
    g[sym]=[d,int(r['mentions']),int(r['n_sources']),1 if r.get('eight_k')else 0]
  except(AttributeError,KeyError,TypeError,ValueError):
   pass
 return g
_filing_sources=lambda:[('ma',_from_records('ma')),('atm',_from_records('atm')),('on',_from_records('on')),('k8',_from_records('k8')),('hm',radar_heat)]
def deep_cards(root,now,tickers,market_caps=None,option_bodies=None,hv=None):
 b=[('ly',layers),('f13',f13),('ev',events),('ca',actions),*_filing_sources(),('op',lambda r,n:options(r,option_bodies,tickers,hv)if option_bodies else{})];f={k:_try(lambda fn=fn:fn(root,now),dict)for k,fn in b};g={}
 for raw in tickers:
  t=raw.upper();dc={k:f[k][t]for k,_ in b if f.get(k,{}).get(t)}
  if not dc:
   continue
  if dc.get('atm')and(e:=_try(lambda d=dc['atm']:atm_reason(d,(market_caps or{}).get(t)))):
   dc={**dc,'atm':{**dc['atm'],'ab':e}}
  g[t]=dc
 return g
def badges(dc):
 d=dc or{};b=d.get('atm')or{};return[c for c,on in(('13F',bool(d.get('f13'))),('ATM',bool((b.get('p')or[0,0,0])[2]or b.get('q'))),('MA',bool(d.get('ma')or d.get('ca'))),('ORD',bool(d.get('on'))))if on]
KEEP,CONFIG=(5,SCRATCH/_K64);COMPONENTS=tuple(((k,l,tuple(p),ck,pk)for k,l,p,ck,pk in _CAT['rot_components']));_short=lambda name:str(name).split(' (')[0][:40];_hist_num=lambda v:float(v)if isinstance(v,(int,float))and(not isinstance(v,bool))else None
_fmt=lambda key,raw:'無資料'if raw is None else f'{raw:+.1f}pp'if key=='inv'else f'{raw:+.1f}%';_formula=lambda:_try(lambda:_rj(CONFIG).get('strength_formula')or{})
def _entry(row,formula):
 e={}
 for key,_,path,d,b in COMPONENTS:
  f=_hist_num(functools.reduce(lambda cur,step:cur.get(step)if isinstance(cur,dict)else None,path,row));g=formula.get(d);e[key]=[f,None if g is None else min(max(f or 0.0,0.0),g)*(formula.get(b,1.0)if b else-1.0)]
 return{'s':_hist_num(row.get('strength')),'c':e}
def _why(before,after,qualified=True,unpriced=None):
 if not qualified:
  return _SU['why_unqual']
 if not isinstance(after,dict)or not isinstance(before,dict):
  return _SU['why_first']if isinstance(after,dict)else _SU['why_nodata']
 d=[(abs(a[1]-b[1]),key,label,b[0],a[0])for key,label,*_ in COMPONENTS if isinstance((b:=(before.get('c')or{}).get(key)),list)and isinstance((a:=(after.get('c')or{}).get(key)),list)and(len(b)==len(a)==2)and(b[1]is not None)and(a[1]is not None)and(abs(a[1]-b[1])>1e-09)]
 if not d:
  return unpriced or _SU['why_same']
 _,key,label,rb,ra=max(d,key=lambda m:m[0]);return f'最大變動：{label} {_fmt(key,rb)}→{_fmt(key,ra)}'
def advance(prev,top5,industries,day,qualified=None):
 u,n,g=([t['id']for t in top5],{t['id']:_short(t['name'])for t in top5},_formula());e=None if g else _SU['unpriced_err']if g is None else _SU['unpriced_nof'];q={str(r.get(_K20)):_entry(r,g or{})for r in industries if isinstance(r,dict)}
 if not(isinstance(prev,dict)and prev.get('v')==1 and isinstance(prev.get('ids'),list)and isinstance(prev.get(_K17),list)):
  return{'v':1,'since':day,'ids':u,'names':n,'figs':q,_K17:[]}
 b=list(prev[_K17])
 if u!=prev['ids']:
  j,d,f=(prev['ids'],prev.get('names')or{},prev.get('figs')or{});h,o=([i for i in u if i not in j],[i for i in j if i not in u]);ev={'d':day,'in':[[i,n[i],_why(f.get(i),q.get(i),unpriced=e)]for i in h],'out':[[i,str(d.get(i,i)),_why(f.get(i),q.get(i),qualified is None or i in qualified,e)]for i in o]}
  if not h and(not o):
   ev['mv']=[[i,n[i],j.index(i)+1,u.index(i)+1]for i in u if j.index(i)!=u.index(i)]
  b.insert(0,ev)
 return{'v':1,'since':prev.get('since')or day,'ids':u,'names':{**(prev.get('names')or{}),**n},'figs':q,_K17:b[:KEEP]}
block=lambda state:None if not state else{'v':1,'since':state['since'],_K17:state[_K17]}
def update(path,top5,industries,day,qualified=None):
 def _do():
  b=cp.safe_read_json(path)
  if not top5:
   return block(b)if isinstance(b,dict)and b.get('v')==1 else None
  state=advance(b,top5,industries,day,qualified);cp.atomic_write_bytes(path,json.dumps(state,ensure_ascii=False).encode(_K2),fsync_dir=False);return block(state)
 return _try(_do)
TICKER_MAP=SCRATCH/_K50;SUFFIX_MARKET={s[1:]:m['market']for s,m in markets_registry().items()if s};ALIAS,NUM_ALIAS=(re.compile('^[A-Z][A-Z0-9.-]{0,14}$'),re.compile('^(?:\\d{4}|\\d{6})$'));_market=lambda symbol:SUFFIX_MARKET.get(symbol.rsplit('.',1)[1])if '.'in symbol else None
def _identity_rows(identity):
 e={}
 for b in((identity or{}).get('symbol_shards')or{}).values():
  for d in b.get(_K6,[]):
   e.setdefault((str(d[0]).upper(),str(d[2])),d)
 return e
def build(universe,identity=None,ticker_map=None,*,extra_symbols=None,numeric_aliases=False):
 d=ticker_map if ticker_map is not None else _try(lambda:_rj(TICKER_MAP),dict,(OSError,ValueError));b,n,e,h=(_identity_rows(identity),{str(t).upper()for t in universe},{},{})
 for g in('cashtags','names'):
  for key,w in(d.get(g)or{}).items():
   symbol=str(w[_K0]).upper();e.setdefault(symbol,{'n':w.get('name'),'x':w.get('exchange'),'c':w.get(_K9),'src':'REVIEWED'});x=str(key).upper().replace(' ','')
   if ALIAS.match(x)and x not in n:
    h.setdefault(symbol,set()).add(x)
 for symbol in n:
  if _market(symbol)is not None:
   e.setdefault(symbol,{'n':None,'x':None,'c':None,'src':'UNIVERSE'})
 for f in extra_symbols or():
  symbol=str(f or '').strip().upper()
  if symbol and _market(symbol)is not None and(symbol not in e)and(len(e)<195):
   e[symbol]={'n':None,'x':None,'c':None,'src':'POOL'}
 y=[]
 for symbol,w in sorted(e.items()):
  i=_market(symbol)
  if i is None:
   continue
  j=symbol.rsplit('.',1)[0]
  if(q:=b.get((j,i))):
   w={'n':(q[9][0]if len(q)>9 and q[9]else pub.build_zh_names.tw_zh(q)if q[2]=='TAIWAN'else str(q[4]or '').translate(pub.build_zh_names.S2T)if q[2]in('CHINA_SHANGHAI','CHINA_SHENZHEN')else q[4]),'x':q[1],'c':q[7],'src':'ID_SHARD'if w['src']=='UNIVERSE'else 'POOL+ID_SHARD'if w['src']=='POOL'else 'REVIEWED+ID_SHARD'}
  u=j.upper();o=h.get(symbol,set())|({u}if ALIAS.match(u)and u not in n else set())|({u}if numeric_aliases and NUM_ALIAS.match(u)and(not(len(u)==4 and 1900<=int(u)<=2100))and(u not in n)else set());y.append({'s':symbol,'a':sorted(o-{symbol}),'n':str(w['n']or symbol)[:40],'x':str(w['x']or '?')[:24],'c':str(w['c']or '?')[:4],'k':i,'i':None,'cv':int(symbol in n),'src':w['src']})
 return{'v':1,_K6:y[:195]}
RECEIPT,SCHEMA,OUTCOME,_R4=(Path('config/serenity-r5-receipt-v1.json'),'serenity-r5-receipt-v1','EXC12M','serenity-r4-receipt-v1');_r5_num=lambda v:isinstance(v,(int,float))and(not isinstance(v,bool))and math.isfinite(v)
def oos_from_receipt(receipt):
 if receipt.get(_K12)not in(SCHEMA,_R4)or not isinstance(receipt.get('kept'),list)or(not receipt['kept']):
  return None
 d=(receipt.get('backtest')or{}).get('rules')or{};e=[]
 for g in receipt['kept']:
  b=d.get(g)
  if not isinstance(b,dict)or not(receipt[_K12]==_R4 or(b.get('verdict')=='KEPT'and b.get('expect')=='higher')):
   continue
  f=(((b.get('outcomes')or{}).get(OUTCOME)or{}).get('PRIMARY')or{}).get('test')or((b.get('treatments')or{}).get('EXCLUDE_TERMINAL')or{}).get('test')or{};q=f.get('quarters_with_spread')
  if f.get('enough')is True and _r5_num(f.get('mean_spread'))and isinstance(q,int)and(not isinstance(q,bool))and(q>=1):
   e.append((float(f['mean_spread']),q))
 if not e:
  return None
 h=sum((s for s,_ in e))/len(e)*100;return[round(h,1),min((q for _,q in e))]if abs(h)<10000 else None
display=lambda root,receipt=None:_try(lambda:{'oos':oos}if isinstance((doc:=(receipt if receipt is not None else _rj(p if(p:=(Path(root)/RECEIPT)).is_file()else Path(root)/'config'/f'{_R4}.json'))),dict)and(oos:=oos_from_receipt(doc))else None);blocks347=blocks349=sys.modules[__name__];S=_REPO
C,RUN,U_OUT=(S,S/'data/v342-sec-core/run-data',S/'data/v342-sec-core/output')
def read(path):
 p=path.resolve();cp.req(p==S or S in p.parents,'INPUT_OUTSIDE_INSTALLED_RUNTIME',RuntimeError);return json.loads(p.read_text(encoding=_K2))
U_sha,canon=(lambda p:cp.sha256_hex(p.read_bytes()),lambda v:cp.canon_bytes(v,ensure_ascii=False,allow_nan=False).decode(_K2))
def U_main():
 sys.path.insert(0,str(S/'scripts'));H=cp.layers_doc(S)['layers'];w,u,y=(read(RUN/'identity.json'),read(RUN/'eligible.json'),read(RUN/_K55));E=w.get('originals_snapshot');o=sorted(set(E))if isinstance(E,list)and E and all((isinstance(x,str)for x in E))else sorted({x[_K0]for l in H for x in l['capturers']});N,q,A=(len(o),{x[_K1]:x for x in w['selected']},{x[_K1]:x for x in u['items']});assert 20<=N<=80 and 20<=len(q)<=N and(20<=len(A)<=len(q))and(set(A)<=set(q)<=set(o))and(len(y['ranks'])==20);z=[]
 for t in o:
  st=_K54 if t in A else 'SEC_IDENTITY_NO_BOUND_ANNUAL_FACTS'if t in q else 'SEC_US_LISTING_IDENTITY_UNVERIFIED';row={_K1:t,'state':st,'research_layer_only':True,'quote_state':'NO_QUOTE','price':None,'sec_us_listing_identity_established':t in q}
  if t in q:
   row['exchange']=q[t]['exchange']
  if t in A:
   a=A[t];assert a[_K58]is True and a['accession_crosschecked']is True;row.update({k:a[k]for k in(_K28,_K56,'source_sha256',_K57,_K8,_K13)},accession_crosschecked=True,both_revenue_operands_sec_bound=True)
  z.append(row)
 j=[]
 for i,r in enumerate(y['ranks'],1):
  assert r['rank']==i and r[_K1]in A and(r[_K32]=='NO_QUOTE')and(r['last_price']is None)and(r['quote_date']is None);assert r['no_quote_branch_v1']is True and r['original_score_parts']['renorm_denominator']==75 and(r[_K58]is True)and(r['accession_crosschecked']is True);j.append({'rank':i,_K1:r[_K1],'score':r['score'],_K43:r[_K43],_K28:r[_K28],_K56:r[_K56],'annual_revenue_usd':r['revenue_usd'],'prior_annual_revenue_usd':r['prior_revenue_usd'],_K8:r[_K8],_K13:r[_K13],'source_sha256':r['source_sha256'],_K57:r[_K57],_K58:True,'no_quote_branch_v1':True,'no_quote_method':'B34_SEC_ONLY_EXPLICIT_NO_QUOTE_V1',_K32:'NO_QUOTE','last_price':None,'quote_date':None,'market_cap':None,'long_term_return':None})
 B={st:sum((x['state']==st for x in z))for st in _SU['u_states']};assert sum(B.values())==N and B[_K54]==len(A)and(len({x[_K1]for x in j})==20);e,g=(max((x[_K8]for x in A.values())),max((x[_K13]for x in A.values())));n,b,d=(w[_K39],u[_K39],100000);f={t:row[_K19]for t,row in sorted(A.items())if isinstance(row.get(_K19),dict)};D=u.get(_K38)
 if(RUN/'fundamentals.json').is_file():
  try:
   F=read(RUN/'fundamentals.json')
   if D is None and isinstance(F.get(_K38),dict):
    D=F[_K38]
   for t,qb in sorted((F.get('sec_only_quarterly')or{}).items()):
    if t not in f and isinstance(qb,dict)and(qb.get(_K5)=='OK')and isinstance(qb.get(_K19),dict):
     f[t]=qb[_K19]
  except(OSError,ValueError,KeyError,TypeError):
   pass
 report={**_SU['u_rep'],_K3:y['computed_at'],'source_report_sha256':U_sha(RUN/_K55),'coverage':{**_SU['u_cov'],'frozen_industry_layer_count':len(H),'screened_symbol_count':N,'sec_listing_identity_count':len(q),'annual_two_period_sec_bound_count':len(A),'sec_identity_without_bound_annual_count':len(q)-len(A),'unverified_sec_listing_identity_count':N-len(q),'typed_status_count':N,'sec_identity_retrieved_at':n,'sec_annual_retrieved_at':b,'latest_annual_filed_at':e,'latest_annual_period_end':g},_K4:z,'ranks':j,_K18:j}
 if isinstance(D,dict):
  report[_K38]=D
 for h in[f,{r[_K1]:f[r[_K1]]for r in j if r[_K1]in f}]if f else():
  G={**report,_K19:h}
  if len(canon(G).encode(_K2))<=d:
   report=G;break
 U_OUT.mkdir(parents=True,exist_ok=True);path=U_OUT/_K63;path.write_text(canon(report)+'\n',encoding=_K2);(U_OUT/'b36-sec-universe.json').write_text(canon({**_SU['b36_head'],'original_layers':len(H),'screened_total':N,'sec_matched':len(q),'sec_annual_bound':len(A),'not_annual_bound':len(q)-len(A),'not_verified_sec_identity':N-len(q),'ranked':20,'SEC_identity_retrieved_at':n,'SEC_annual_retrieved_at':b,'latest_filed':e,'latest_period_end':g,'source_input_digest':U_sha(RUN/_K55),'output_sha256':U_sha(path)})+'\n',encoding=_K2);print(json.dumps({_K12:'R1_SEC_COHORT','screened':N,'sec_listing':len(q),'annual_bound':len(A),'ranked':len(j),'options':'UNCHANGED_OUT_OF_SCOPE'}))
if __name__=='__main__':
 U_main();main()
