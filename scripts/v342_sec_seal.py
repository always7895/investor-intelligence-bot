#!/usr/bin/env python3
_Q=isinstance
_c,_i,_j,_k,_l,_n,_u,_v,_x,_y,_z,_A,_B,_E,_G,_I,_J,_K,_L,_M,_N,_O,_P,_R,_S,_T,_V,_W,_aa,_ab,_ac,_ad,_af,_ag,_ah,_ai,_aj,_ak,_al,_am,_an,_ao,_aq,_ar,_as,_at,_au,_av,_aw,_ay,_az,_aA,_aB,_aC,_aD,_aE,_aF,_aG,_aH,_aI,_aJ,_aK,_aL,_aM,_aN,_aO,_aP,_aQ,_aR,_aS,_aT,_aU,_aV,_aW,_aX,_aY,_aZ,_a0,_a2,_a3,_a4,_a5,_a6,_a7,_a8,_a9,_ba,_bb,_bc,_bd,_be,_bf,_bg,_bh,_bi,_bj,_bk,_bl,_bm,_bn,_bo,_bp,_br,_bs,_bu,_bv,_bw,_bx,_by,_bz,_bB,_bC,_bD,_bE,_bF,_bG,_bH,_bI,_bK,_bL,_bM,_bN,_bO,_bP,_bQ,_bR,_bS,_bT,_bU,_bV,_bW,_bX,_bY,_bZ,_b0,_b1,_b2,_b3,_b4,_b6,_b7,_b8,_b9,_ca,_cb,_cc,_cd,_ce,_cf,_cg,_ch,_cj,_ck,_cl,_cm,_cn,_co,_cp,_cq,_cr,_cs,_cu,_cv,_cw,_cx,_cy,_cz,_cA,_cB,_cC,_cD,_cE,_K14,_K18,_K35='symbol','ticker','utf-8','generated_at','universe','status','payload','filed','rows','period_end','currency','asof','yoy','orders','schema','atm','src','cik','equity_capture','global_top20','metrics','names','ranks','score','kind','revenue_trend_basis','serenity_audit','industry_id','archetype','events','amount','USD','val','contract_liability','lead_confidence','revenue_yoy','thesis_type','symbols','market','end','fx_usd_per_unit','discovery_radar','return_reasons','unavailable','quarter_end','industry','sources','members','items','since','flags','name','NONE','config/option-adr-map-v1.json','data/cache/active_pool.json','%Y-%m-%dT%H:%M:%SZ','quarterly_coverage','original_layer','outlier_jumps','target_symbol','NOT_DISCLOSED','retrieved_at','price_state','source_url','summary_zh','positions','period','filing','action','ret_6m','choice','label','price','capex','facts','mode','type','data/cache/identity_shards_latest.json','data/cache/sec_universe/latest.json','config/serenity-ticker-map-v1.json','both_revenue_operands_sec_bound','open_interest_contracts','SEC_10K_TWO_YEAR_BOUND','bottleneck_watchlist','nonsec_fundamentals','top20-sec-core.json','MATERIAL_DISCLOSURE','source_acquired_at','net_income_margin','BOTTLENECK_THESIS','volume_contracts','v213:options:v2','STALE_QUARTER','source_sha256','usd_per_unit','attribution','suggestions','trade_date','industries','risk_flags','capturers','FLAG_OFF','NO_QUOTE','exchange','UNIVERSE','listings','monthly','history','cagr_2y','run_id','layers','ind_en','weekly','strike','EUROPE','data/cache/leopold_13f_t10_latest.json','PRE_COMMERCIAL_NO_FUNDAMENTAL_ANCHOR','config/industry-rotation-v1.json','config/corporate-actions-v1.json','data/cache/prices/latest.json','INCREMENTAL_MARGIN_INFLECTION','COLD_START_FILINGS_UNSCREENED','v342-sec-growth-report.json','HARDWARE_SUPPLY_BOTTLENECK','data/v342-sec-core/output','GROSS_MARGIN_CONTRACTING','[A-Z0-9][A-Z0-9.-]{0,14}','config/denylist-v1.json','accession_crosschecked','v213:activation-claim','FUNDAMENTAL_SCREENED','company_tickers.json','single_stock_options','no_quote_branch_v1','SUBINDUSTRY_MAPPED','fundamentals.json','disclosure_regime','shares_change_pct','REVIEWED+ID_SHARD','EXPANSION_THESIS','value_before_usd','global_coverage','call_before_usd','value_after_usd','transaction_id','lead_telemetry','layer_evidence','refresh_status','call_after_usd','CACHE_MISSING','config_sha256','v213:options','numbers_asof','published_on','mean_spread','option_type','supply_lead','buyback_ttm','wait_reason','benchmarks','next_check','consistent','last_price','quote_date','filing_lag','confidence','shares_yoy','供應鏈上游轉弱須留意',' 、；;｜|：:,','供應鏈領先訊號正向','毛利與應收須檢視','供給瓶頸','gross_margin','records','runway_quarters'
_D,_F,_H='PRICE_HISTORY_UNDER_2Y','history_start','TAIEX_ELEC'
import sys as _sys_p,pathlib as _pl_p;_sd_p=str(_pl_p.Path(__file__).resolve().parent);_sd_p in _sys_p.path or _sys_p.path.insert(0,_sd_p);import functools,json,math,re,sys;from datetime import date,datetime,timedelta,timezone;from pathlib import Path;from core_primitives import finite_float,markets_registry,parse_utc_iso,pos_float,sha256_hex as sha
import build_price_shards as yts,core_primitives as cp,publish_sealed_snapshot as pub,v342_cadence as cadence,v345_collect as offslot;vm_builder,_req=(pub,cp.req);_REPO=Path(__file__).resolve().parents[1];SCRATCH=_REPO;OUT=SCRATCH/_bQ
OPTIONS_FILE,OPTIONS_FILTERED=(SCRATCH/'data/v342-options/market_quotes_options.json',OUT/'v342-options-filtered.json');PRICE_CACHE_FILE,PRICE_SHARDS_FILE,PRICE_BLOB_MAX_BYTES,MACRO_BODY_MAX_BYTES=(SCRATCH/_bL,SCRATCH/'data/cache/price_shards_latest.json',250000,100000)
OPTION_BLOB_MAX_BYTES,OPTION_COVERAGE_MAX_BYTES,OPTION_SHARD_KEYS=(300000,100000,(_bf,'v213:options:v2:s1'));TAIFEX_KEY,TAIFEX_MAX_AGE_DAYS,TAIFEX_BLOB_MAX_BYTES,TAIFEX_EXPIRIES,TAIFEX_STRIKES=('v213:taifex-eod:v1',7,60000,2,3);jd,_rj,_try=(cp.compact_json,cp.rjson,cp.try_do)
_CAT=_rj(_REPO/'config/bottleneck-search-catalog-v1.json');_SU=_CAT['seal_ui'];_safe=lambda default=None:lambda fn:functools.wraps(fn)(lambda*a,**kw:_try(lambda:fn(*a,**kw),default));_ev_day=lambda report:date.fromisoformat(str(report[_k])[:10])if report.get(_k)else date.today()
def _interleave_by_suffix(symbols):
 e,d=({},_SU['suf_map'])
 for raw in symbols:
  s=str(raw or '').strip().upper()
  if '.'in s:
   f='.'+s.rsplit('.',1)[1];e.setdefault(d.get(f,f),[]).append(s)
 return[b[i]for i in range(max((len(v)for v in e.values()),default=0))for b in e.values()if i<len(b)]
radar_symbols=lambda:_try(lambda:[str(r[_c]).upper()for r in(cp.load(SCRATCH)or{}).get(_ao)or()if _Q(r,dict)and r.get(_c)],list,(OSError,ValueError,KeyError,TypeError,AttributeError))
global_top20_symbols=lambda:_try(lambda:[str(r[_c]).upper()for r in(cp.load(SCRATCH)or{}).get(_M)or()if _Q(r,dict)and r.get(_c)],list,(OSError,ValueError,KeyError,TypeError,AttributeError))
def option_priority(report,keys):
 f={r[_i].upper():i for i,r in enumerate(report[_P])};d={r[_i].upper()for r in report[_l]}|_try(lambda:{str(c[_c]).upper()for l in _rj(SCRATCH/'config/bottleneck-layers-v3.json').get(_bB)or()for c in l.get(_bo)or()if _Q(c,dict)and c.get(_c)},set,(OSError,ValueError,KeyError,TypeError,AttributeError));b=_try(lambda:{str(k).upper():str(v['adr']).upper()for k,v in _rj(SCRATCH/_aC)[_bv].items()},dict,(OSError,ValueError,KeyError,TypeError,AttributeError));gt={}
 for i,sym in enumerate(global_top20_symbols()):
  for s in(sym,b.get(sym)):
   if s:
    gt.setdefault(s,len(f)+i)
 e=set(b.values())|_try(lambda:{str((it or{}).get(_c)or '').upper()for sec in('cashtags',_O)for it in(_rj(SCRATCH/_a3).get(sec)or{}).values()},set,(OSError,ValueError,TypeError,AttributeError))|set(radar_symbols());g=lambda u:(0,f[u])if u in f else(0,gt[u])if u in gt else(1,0)if u in e else(2,0)if u.endswith('.ST')else(3,0)if u in d else(4,0);return sorted(keys,key=lambda k:(g(str(k).upper()),str(k)))
@_safe(dict)
def option_lazy(report,now):
 doc=_rj(OPTIONS_FILE)
 if not pub.fresh_observations(doc,now)or not(f:={k:jd({k:v})[1:-1]for k,v in pub.market_options(doc,now).items()}):
  return{}
 o,h,lazy=(jd({_G:'v213-options-v2',_k:doc[_k]})[:-1]+',','}',{});u=option_priority(report,f)
 for sk in OPTION_SHARD_KEYS:
  j,e=(0,len((o+'"options":{}'+h).encode(_j))-1)
  while j<len(u)and e+len(f[u[j]].encode(_j))+1<=OPTION_BLOB_MAX_BYTES:
   e+=len(f[u[j]].encode(_j))+1;j+=1
  if not j:
   break
  lazy[sk],u=(o+'"options":{'+','.join(f[k]for k in u[:j])+'}'+h,u[j:])
 if _bf not in lazy:
  return{}
 lazy.update(pub.lazy_options_coverage_body(lazy[_bf],now,tuple(lazy[k]for k in OPTION_SHARD_KEYS[1:]if k in lazy),prevalidated=True));w=lazy.get('v213:options-coverage:v1');return{}if w is None or len(w.encode(_j))>OPTION_COVERAGE_MAX_BYTES or any(len(b.encode(_j))>OPTION_BLOB_MAX_BYTES for b in lazy.values())else lazy
@_safe(dict)
def hv_blocks(report,prices,bars_cache=None,tickers=None):
 return pub.hv_blocks(SCRATCH,prices,list(dict.fromkeys([*(str(r[_i])for r in report[_l]),*(str(t).upper()for t in tickers or())])),bars_cache=bars_cache)
@_safe()
def price_doc(now,path=None):
 import public_options_provider_gate as pg
 td,b=now.astimezone(timezone.utc).date(),Path(path)if path is not None else(PRICE_CACHE_FILE if SCRATCH==_REPO else SCRATCH/_bL)
 if not(pg.price_provider_admitted(yts.PROVIDER_ID,SCRATCH if(SCRATCH/'config/public-prices-provider-candidates.json').is_file()else _REPO,today=td)and b.is_file()):return None
 doc=_rj(b)
 if not _Q(doc,dict)or not _Q(syms:=doc.get(_ak),dict):return doc
 bd,lin=SCRATCH/'data/cache/universe_prices/bars',_try(lambda:yts.load(SCRATCH/'config/listing-lineage-v1.json'),dict)
 qset={str((x.get(_c)if _Q(x,dict)else x)or '').upper()for x in(doc.get('quarantined')or())}
 n_sh=[s for s,r in syms.items()if _Q(r,dict)and r.get(_aL)=='QUOTED'and r.get(_aH)and r.get(_by)is None]
 miss=[s for s in(cp.price_target_symbols(SCRATCH)if path is None else())if s not in syms and s.upper()not in qset]
 shm=_try(lambda:yts._C(list(dict.fromkeys([*n_sh,*miss])),a=SCRATCH/'data/cache/v21/company_tickers_exchange.json',b=SCRATCH/'data/cache/v3/companyfacts',root=SCRATCH),dict)if(n_sh or miss)else{}
 def _bt(sym):
  if bd.is_dir()and(rb:=yts.load_bars(bd,sym)):return[(yts._b5(r[0]),float(r[2]if len(r)>2 and r[2]else r[1]),float(r[1]))for r in rb if _Q(r,list)and len(r)>=2 and r[1]>0]
  if not(SCRATCH/'data/cache/global_pit.sqlite').is_file():return[]
  import global_universe as gp;c=gp.open_runtime_store(SCRATCH)
  if c is None:return[]
  try:return[(d,float(r[2]or r[1]),float(r[1]))for r in gp.prices_asof(c,sym,td.isoformat(),limit=800)if(d:=cp.parse_iso_day(r[0]))is not None and pos_float(r[1])]
  finally:gp.close_safely(c)
 bm=doc.get(_cr)if _Q(doc.get(_cr),dict)else{}
 for s in n_sh:
  r,pb=syms[s],_bt(s);ok,cj,_=yts.adjudicate_price_jumps(SCRATCH,s,pb,{},r.get(_aH)or(),shm.get(s.upper()))if pb else(False,[],'NO_BARS')
  if ok and pb:
   rr={k:v for k,v in(r.get(_aq)or{}).items()if k!=_by};r={**{k:v for k,v in r.items()if k!=_aq},**yts.mask_jump_windows(yts._a(pb,h=lin.get(s)),cj,shares_continuous=True),_aH:cj,**({_aq:rr}if rr else{})}
   for rk,bk in(('relative_qqq_6m','QQQ'),('relative_soxx_6m','SOXX')):
    br=bm.get(bk)if _Q(bm.get(bk),dict)else{};r[rk]=round(r[_aS]-br[_aS],6)if r.get(_aS)is not None and br.get(_aS)is not None else r.get(rk)
   syms[s]=r
  elif(d1:=cp.parse_iso_day(r.get(_A)))and(d0:=cp.parse_iso_day(r.get(_F)))and(d1-d0).days>=725:
   rr=dict(r.get(_aq)or{});rr.setdefault(_by,'DISTRIBUTION_IN_WINDOW');syms[s]={**r,_aq:rr}
 if miss:
  fxr=((doc.get('fx')or{}).get('rates')or{})if _Q(doc.get('fx'),dict)else{};adrs=_try(lambda:yts.load_adr_map(SCRATCH/_aC),dict)
  for s in miss:
   pb=_bt(s)
   if not pb or(td-pb[len(pb)-1][0]).days>7:continue
   mk,cc=yts.symbol_market_currency(s);cc=yts.normalize_quote_currency(cc);_,jm,_=yts.assess_outliers(pb,{});ok,jm,_=yts.adjudicate_price_jumps(SCRATCH,s,pb,{},jm,shm.get(s))if jm else(False,[],'NO_JUMPS')
   fm=yts.mask_jump_windows(yts._a(pb,h=lin.get(s)),jm,shares_continuous=ok)if jm else yts._a(pb,h=lin.get(s))
   if fm.get(_A)is None or fm.get(_aV)is None:continue
   fe=fxr.get(yts.SUBUNIT_CCY.get(cc,cc));fu=(round(fe[_bi]*0.01,10)if cc in yts.SUBUNIT_CCY else fe[_bi])if _Q(fe,dict)and pos_float(fe.get(_bi))else(1.0 if cc==_ad else None);ao=adrs.get(s);hv=yts._a1([a for _,a,_ in pb],252,21)
   syms[s]={_c:s,_al:mk,_z:cc,_aL:'QUOTED',_n:'OK','source':yts._q,_aM:f'https://finance.yahoo.com/quote/{s}',_aK:str(doc.get(_k)or cp.utc_iso(now)),'bar_count':len(pb),'missing_bars':0,'splits':[],**({_aH:jm}if jm else{}),**({'hv30':hv}if hv is not None else{}),**fm,_an:fu,'closes_w':[[d.isoformat(),round(a,4)]for d,a,_ in pb[::-1][:5*156:5][::-1]],'fx_source':fe.get('source')if _Q(fe,dict)else None,'price_usd':round(fm[_aV]*fu,6)if fu is not None else None,**yts.compute_market_cap(fm[_aV],fu,shm.get(s),adr_ratio=ao['ratio']if ao else None),**({'adr_underlying':ao['listing'],'adr_name_zh':ao.get('name_zh')}if ao else{})}
 return doc
without_options=lambda lazy:{k:v for k,v in lazy.items()if not k.startswith(_cj)}
@_safe(dict)
def global_price_lazy(now,path=None):
 doc=_rj(path or PRICE_SHARDS_FILE);d=parse_utc_iso(str(doc.get(_k)or ''))
 if doc.get(_G)!=yts.SHARD_SCHEMA or d is None or(not timedelta(minutes=-5)<=now-d<=pub.PRICE_SHARD_MAX_AGE):return{}
 return{f'v213:prices:v1:{m}':b for m,s in sorted((doc.get('shards')or{}).items())if m in yts.COMPATIBLE_PRICE_MARKETS and _Q(s,dict)and(s.get(_G)==yts.SHARD_SCHEMA)and(s.get(_al)==m)and _Q(s.get(_x),dict)and((sg:=parse_utc_iso(str(s.get(_k)or doc[_k])))is not None)and(timedelta(minutes=-5)<=now-sg<=pub.PRICE_SHARD_MAX_AGE)and(len((b:=jd(s)).encode(_j))<=PRICE_BLOB_MAX_BYTES)}
@_safe(dict)
def price_lazy(now,path=None,doc=None,shards_path=None):
 d=global_price_lazy(now,shards_path);doc=doc if doc is not None else price_doc(now,path)
 if doc is not None:
  for k,v in yts.build_sealed_price_shards(doc,now,max_bytes=PRICE_BLOB_MAX_BYTES)[0].items():
   if k not in d:d[k]=v;continue
   bs,os_=json.loads(d[k]),json.loads(v);sr=list(bs.get(_au)or());yi=next((i for i,s in enumerate(sr)if _Q(s,dict)and s.get('id')=='yahoo-daily-close'),None)
   if yi is None and os_.get(_au):yi=len(sr);sr.append(os_[_au][0])
   rw,mk=dict(bs.get(_x)or{}),bs.get(_al)
   for s,rv in(os_.get(_x)or{}).items():
    bk=s if mk=='US'or '.'not in s else s.rsplit('.',1)[0];eks=[ek for ek in rw if ek.endswith('|'+bk)]if mk==_bF else[]
    if mk==_bF and len(eks)>1:continue
    tk=eks[0]if eks else(s if mk==_bF else bk)
    if tk not in rw or str(rv[2]or '')>str(rw[tk][2]or ''):rw[tk]=[*rv[:4],yi or 0]
   cd={**bs,_k:max(str(bs.get(_k)or ''),str(os_.get(_k)or '')),_au:sr,_x:rw,**({_an:os_[_an]}if os_.get(_an)else{}),**({_N:{**(bs.get(_N)or{}),**os_[_N]}}if os_.get(_N)else{})}
   for o in(cd,{k0:v0 for k0,v0 in cd.items()if k0!=_an}):
    if len((se:=jd(o)).encode(_j))<=PRICE_BLOB_MAX_BYTES:d[k]=se;break
 return{}if any((len(b.encode(_j))>PRICE_BLOB_MAX_BYTES for b in d.values()))else d
def worker_lazy_key_ok(key,root=SCRATCH):
 m=_try(lambda:re.search('SNAPSHOT_LAZY_KEY_RE = /(.+?)/;',(Path(root)/'cloud/src/v213/snapshot-seal.ts').read_text(encoding=_j)),None,(OSError,UnicodeError));return bool(m and _try(lambda:re.fullmatch(m.group(1),key),None,re.error))
def _month_week(mw):
 s=str(mw);m=re.fullmatch('(\\d{6})([WF])(\\d)',s);return(m[1],int(m[3]),m[2]=='F')if m else(s[:6],3,False)
@_safe(dict)
def taifex_eod_lazy(root,now):
 if not cadence.v346_flag('V600_SEAL_TAIFEX_EOD'):
  return{}
 root=Path(root);g=max((p for p in(root.parent/'local-observations/taifex/taifex-options-eod-latest.json',root/'data/cache/taifex-options-eod-latest.json')if p.is_file()),key=lambda p:p.stat().st_mtime,default=None)
 if g is None or not worker_lazy_key_ok(TAIFEX_KEY,root):
  return{}
 d=[r for r in _rj(g).get(_aw)or()if _Q(r,dict)and r.get('trading_session')=='REGULAR'and(r.get(_cn)in('call','put'))and(finite_float(r.get(_bE))is not None)];i=max((str(r.get(_bl)or '')for r in d),default='')
 if not i or not 0<=(now.date()-date.fromisoformat(i)).days<=TAIFEX_MAX_AGE_DAYS:
  return{}
 m={str(c):k if str(k).upper().endswith(('.TW','.TWO'))else f'{k}.TW' for k,c in{**(_rj(root/'config/taifex-stock-option-underlyings-v1.json').get(_bY)or{}),**(_try(lambda:_rj(root/'data/cache/taifex_underlyings_latest.json').get(_bY),None)or{})}.items()};b={'TXO':'TAIEX','TEO':_H,'TFO':'TAIEX_FIN','TGO':'GOLD',**m};pf={c[:2]:y for c,y in m.items()if len(c)==3 and c[2]=='O'};by,G={},{}
 for r in d:
  sym=b.get(cc:=str(r.get('contract_code')))or(len(cc)==3 and pf.get(cc[:2]))
  if r.get(_bl)==i and sym:
   G.setdefault(sym,{}).setdefault(cc,[]).append(r)
 # adjusted contracts (e.g. CDA) carry a different multiplier: use them only when the standard contract is absent, never mixed
 ct={s:min(x,key=lambda c:(c not in b,c))for s,x in G.items()}
 for s,c in ct.items():
  for r in G[s][c]:by.setdefault(s,{}).setdefault(str(r.get('contract_month_week')),[]).append(r)
 n=lambda v:int(finite_float(v,allow_str=True)or 0);f=lambda r:[r[_bE],r.get('settlement_price'),n(r.get(_a5)),n(r.get(_be))];j=lambda rows,side:[f(r)for r in sorted((r for r in rows if r[_cn]==side),key=lambda r:(-n(r.get(_a5)),-n(r.get(_be)),r[_bE]))[:TAIFEX_STRIKES]];h=next((r[_bj]for r in d if _Q(r.get(_bj),dict)),{});E=lambda ks:jd({_G:'v213-taifex-eod-v1',_bl:i,_k:now.strftime(_aE),'feed_type':'END_OF_DAY','session':'REGULAR','executable_quote':False,_bj:{k:h.get(k)for k in('provider','dataset','dataset_url','license','license_url','notice')},_ak:{sym:{'contract':ct[sym],'expiries':[{'e':mw,'c':j(exp[mw],'call'),'p':j(exp[mw],'put')}for mw in sorted(exp,key=_month_week)[:TAIFEX_EXPIRIES]]}for sym,exp in sorted(by.items())if sym in ks}});k=sorted(by,key=lambda s:(s not in('TAIEX',_H,'TAIEX_FIN','GOLD'),-sum(n(r.get(_a5))+n(r.get(_be))for x in by[s].values()for r in x),s))
 while k and len((e:=E(k)).encode(_j))>TAIFEX_BLOB_MAX_BYTES:k.pop()
 return{TAIFEX_KEY:e}if k else{}
macro_file=lambda:SCRATCH/'data/v342-macro/industry_rotation_latest.json';_MACRO_ARCH_ZH=_CAT['macro_arch_zh'];_CAPEX_UNMEASURED=_SU['capex_unmeasured'];_CAPEX_SIGN_ZH={1:'擴張',-1:'收縮',0:'持平'}
def macro_serenity(industries,deep):
 if not(i:=cp.load(SCRATCH)):
  return(None,deep)
 A=[r for r in i.get(_M)or()if _Q(r,dict)and r.get(_c)];z=i.get(_cc)if _Q(i.get(_cc),dict)else{};o={str(k).upper():v for k,v in(z.get(_aW)or{}).items()if v in(-1,0,1)};lc=[finite_float(r.get(_ah))for r in A];g=sorted(((sum((1 for r in A if r.get(_aa)==a)),_MACRO_ARCH_ZH[a])for a in _MACRO_ARCH_ZH),key=lambda t:-t[0]);b=lambda r,*codes:any((c in(r.get('reasons')or())for c in codes));bb=lambda rs:sum((1 for r in rs if(finite_float(r.get(_cp))or 0.0)>0));e=['Serenity 100x 檢核摘要（本輪 Top20，時點資料）',*([f"供應鏈領先圖：已驗證邊 {int(z['edges'])} 條｜資本支出需求節點 {len(o)} 個（擴張 {sum((v>0 for v in o.values()))}／收縮 {sum((v<0 for v in o.values()))}）"]if z.get('edges')else[]),f'Top20 供應鏈領先：正向 {sum((1 for x in lc if x is not None and x>0))} 檔｜轉弱 {sum((1 for x in lc if x is not None and x<0))} 檔｜無訊號 {sum((1 for x in lc if not x))} 檔','Top20 財務形態：'+'｜'.join((f'{zh} {n}' for n,zh in g[:3]if n)),f"資本紀律：回購 {bb(A)} 檔｜股數淨減 {sum((1 for r in A if (finite_float(r.get('shares_yoy')) or 0.0)<0))} 檔｜ATM／稀釋觀察 {sum((1 for r in A if str(r.get('equity_capture') or 'NONE')!='NONE' or b(r,'ATM_SALES_OVERHANG','ATM_CAPACITY_UNKNOWN','EQUITY_CAPTURE_OVERHANG')))} 檔"];d={int(c):r for r in A if _Q((c:=r.get(_K)),int)or str(c or '').isdigit()};f=[ln for ln in _try(lambda:_rj(SCRATCH/'config/supply-chain-lead-graph-v1.json').get('links'),None,Exception)or()if _Q(ln,dict)and ln.get('metric_driver')==_aW and(str(ln.get('verified_asof')or '9')<=str(z.get(_A)or ''))];h=_try(lambda:cp.safe_read_json(SCRATCH/_a2)[_u][_K18],{},Exception)or{}if f and o else{};B,deep=({},dict(deep or{}))
 for D in industries or():
  y=str(D.get(_W)or '');j=[int(x[_K])for x in D.get('leaders')or()if _Q(x,dict)and str(x.get(_K)or '').isdigit()];q=[d[c]for c in j if c in d]
  if q:
   B[y]=f"Serenity Top20 成分：{'、'.join((str(r['symbol']) for r in q[:4]))}｜回購 {bb(q)} 檔｜領先正向 {sum((1 for r in q if (finite_float(r.get('lead_confidence')) or 0.0)>0))} 檔"[:90]
  w={str((h.get(f'{c:010d}')or{}).get('t')or(d.get(c)or{}).get(_c)or '').upper()for c in j}-{''};E=sorted({str(ln.get('upstream')or '').upper()for ln in f if str(ln.get('downstream')or '').upper()in w}&set(o));da=deep.get(y)
  if E and _Q(da,dict)and(da.get(_aW)==_CAPEX_UNMEASURED):
   deep[y]={**da,_aW:f"下游需求節點資本支出（時點申報）：{'、'.join((u+' '+_CAPEX_SIGN_ZH[o[u]] for u in E[:4]))}；其餘買方資本支出本資料集未量測"}
 return({'v':1,'lines':[x[:90]for x in e if x],**({'ind':B}if B else{})},deep)
@_safe()
def macro_body(now_stamp):
 import industry_rotation as ir;d,i=(pub.macro_builder,parse_utc_iso(now_stamp));f=offslot.load_fresh_cache(SCRATCH,'macro_industry',i);b=f is not None and _Q(f.get(_u),dict)
 if b and macro_file().is_file()and(n:=(SCRATCH/_bI)).is_file():
  e=ir.config_sha256(ir.load_config(n));h=cp.safe_read_json(macro_file())
  if f[_u].get(_ch)!=e and _Q(h,dict)and(h.get(_ch)==e):
   b=False
 if b:
  j,u,A=d.load_rotation_candidates(doc=f[_u])
 else:
  j,u,A=d.load_rotation_candidates(macro_file())
 if A is None:
  return None
 g,(x,y)=({k:v for k,v in A.items()if k!='company_ranking'},d.evaluate_candidates(j));o,u=_try(lambda:macro_serenity(g.get(_bm)or[],u),(None,u));z=update(SCRATCH/'data/v342-macro/top5_history.json',[{'id':c[_W],_aA:c['industry_name']}for c in x[:5]],g.get(_bm)or[],(i+timedelta(hours=8)).strftime('%Y-%m-%d'),{c[_W]for c in x});ty=g.get('treasury_yields');ty={'ty':{'d':str(ty.get('date')or '')[:10],**dict(zip(('y2','y10','y30','sp'),q))}}if _Q(ty,dict)and None not in(q:=[finite_float(ty.get(k))for k in('y2','y10','y30','spread_10y_2y_bps')])else{};return next((w for rows,analyses in((x,u),(x,{c[_W]:u[c[_W]]for c in x[:5]if c[_W]in u}),(x,{}),(x[:5],{}))if len((w:=jd({**d.build_macro_overview_output(rows,y,deep_analyses=analyses,rotation=g,generated_at=now_stamp,rotation_history=z),**({'serenity_context':o}if o else{}),**ty})).encode(_j))<=MACRO_BODY_MAX_BYTES),None)
@_safe(lambda:(None,{}))
def _nonsec_payload(now):
 doc=offslot.load_fresh_cache(SCRATCH,_a8,now,max_age_hours=96.0);p=doc[_u]if doc else{};return({str(s).upper():v for s,v in(p.get(_ak)or{}).items()}if doc else None,{str(s).upper():v for s,v in(p.get('tw')or{}).items()})
@_safe(lambda:(None,{},{}))
def _nonsec_subset(now,syms,*,ignore_age=False):
 import global_universe as gu;doc=offslot.load_fresh_cache(SCRATCH,_a8,now,max_age_hours=96.0,ignore_age=ignore_age,merge_shards=False)
 if not doc:return(None,{},{})
 p,want=(doc[_u],{s for x in syms if(s:=str(x or '').strip().upper())});tw={str(s).upper():v for s,v in(p.get('tw')or{}).items()}
 if not want:return({},tw,{})
 pm=gu.merge_nonsec_shards(offslot.cache_path(SCRATCH,_a8),p,only_markets={gu.market_code_of(s)for s in want})if p.get('sharded')is True else p
 return({u:v for s,v in(pm.get(_ak)or{}).items()if _Q(v,dict)and(u:=str(s).upper())in want},tw,{u:str(v)[:10]for k,v in(p.get('fetched_at')or{}).items()if(u:=str(k).upper())in want})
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
 return pub.build(report[_l],index if index is not None else li.facts_index(SCRATCH,now),metrics,fund or{},tw or{},now.date(),load,pub.adr_parents(SCRATCH),((prices or{}).get('fx')or{}).get('rates'))or None
@_safe()
def metric_blocks(report,now,prices,index=None,fund=None,load=None):
 if not cadence.v346_flag('V351_SEAL_METRICS'):
  return None
 import revenue_consensus_quarterly as mx;return mx.build([str(r[_i])for r in report[_l]],index if index is not None else mx.facts_index(SCRATCH,now),prices if vm_builder.quote_map(prices,[],now)is not None else None,now.date(),load=load,fund=fund if fund is not None else fundamentals_cache(now),root=SCRATCH)or None
@_safe()
def nonus_lookup(report):
 f=_try(lambda:_rj(SCRATCH/_a0),exc=(OSError,ValueError))
 def _ap():
  g=cp.load(SCRATCH);e=[*(s for r in(g or{}).get(_M)or()if _Q(r,dict)and '.'in(s:=str(r.get(_c)or '').upper())),*(s for s in radar_symbols()if '.'in s),*_try(lambda:[str(k).upper()for k in _rj(SCRATCH/_aC)[_bv]],list,(OSError,ValueError,KeyError,TypeError,AttributeError))]
  if g is None:
   return(e,False)
  i=[str(m[_c]).upper()for m in g.get(_av)or()if _Q(m,dict)and '.'in str(m.get(_c)or '')];h=[s for s in sorted(cp.evicted(SCRATCH,_ev_day(report)))if '.'in s];sn=set(e)|set(i)|set(h);return([*e,*i,*h,*_interleave_by_suffix((s for s in cp.global_symbols(SCRATCH)if s not in sn))],True)
 d,b=_try(_ap,([],False));return build([str(r[_i])for r in report[_l]],f,_rj(SCRATCH/_a3),extra_symbols=d or None,numeric_aliases=b)
@_safe(dict)
def evicted_rows(report):
 b={str(x[_i]).upper()for x in report[_l]};d={}
 for s,r in cp.evicted(SCRATCH,date.fromisoformat(str(report[_k])[:10])).items():
  if s in b:
   continue
  gr=r.get('gate_reason')or r.get('reason');d[s]={'ev':r['evicted_on'],'rk':r.get('last_rank'),'v':r.get('last_score'),'n':str(r.get(_aA)or '')[:40],**({'rsn':('PHASE_GATE_EXITED'if gr=='PHASE_BROKEN'else str(gr))[:40]}if gr else{}),**{dk:str(v)[:lim]for dk,sk,lim in(('ec',_L,32),('ar',_aa,40),('fl','falsifier',80))if(v:=r.get(sk))},**{dk:round(fv,4)for dk,sk in((_B,_B),('sy',_cz),('gm',_K14))if(fv:=cp.finite_float(r.get(sk)))is not None and-100<fv<10000}}
 return d
_SR_SIG_ZH,_SR_FQ_ZH=(_CAT['sr_sig_zh'],_CAT['sr_fq_zh']);_SR_DENY_PAT='成長分|機會分|評分|分數|爆發力|(?<!非)目標價|EPS\\s*情境|[Mm]onopoly|2Y CAGR|(?<![A-Za-z_])[Ss]core(?![A-Za-z_])|target price|price target'
_SR_TIER3_RE=re.compile('tier[-\\s_]?3|public_social_web|reddit|substack|hn_algolia|hacker\\s*news|google_news|serenity_archive',re.I);_SR_T3_TAGS=frozenset(('3','tier3','tier_3','public_social_web'))
_sr_is_t3=lambda obj,txt='':_Q(obj,dict)and(str(obj.get('tier')or '').lower()in _SR_T3_TAGS or str(obj.get('source_tier')or '').lower()in _SR_T3_TAGS)or bool(txt and _SR_TIER3_RE.search(txt))
_sr_usd=lambda v:f'${v/1000000000.0:.1f}B'if v>=999500000.0 else f'${v/1000000.0:.0f}M'if v>=999500.0 else f'${v/1000.0:.0f}K'if v>=999.5 else f'${v:.0f}'
_sr_cr=lambda m:'｜'.join([*(f'{lbl} {_sr_usd(v)}' for lbl,k in(('回購',_cp),('股利','dividends_ttm'),('SBC','sbc_ttm'))if(v:=finite_float(m.get(k)))is not None and v>=0),*((f"股數 {'0.0%'if(sr0:=round(sy*100,1))==0 else f'{sr0:+.1f}%'}",)if(sy:=finite_float(m.get(_cz)))is not None else())])or None
@_safe()
def serenity_blocks(report,nonsec=None):
 if not(ad:=cp.load(SCRATCH)):
  return None
 j,q,an=(re.compile('\\b[A-Z][A-Z0-9]*(?:_[A-Z0-9]+)+\\b'),re.compile(_SR_DENY_PAT),{})
 def clean(raw):
  if not _Q(raw,str):
   return None
  s=re.sub('\\s{2,}',' ',j.sub('',re.sub('[\\r\\n\\t]+',' ',raw))).strip(_cB);return None if not s or j.search(s)or q.search(s)else s[:64].rstrip(_cB)or None
 aa=lambda rw:('現金流為正｜歷史實績'if rw>=90 else f'現金跑道 {rw:.1f}季｜歷史實績')if rw is not None and rw>=0 else None;R=list((ad.get(_av)or())[:30]);ag={str(m.get(_c)or '').upper()for m in R if _Q(m,dict)}
 for m in[*R,*(r for r in ad.get(_M)or()if _Q(r,dict)and str(r.get(_c)or '').upper()not in ag)]:
  if not _Q(m,dict)or not m.get(_c):
   continue
  sym,au,ar=(str(m[_c]).upper(),m.get(_V)or{},str(m.get(_aa)or '')[:40]);th,ec=(str(au.get(_aj)or '')[:24],str(m.get(_L)or au.get(_L)or _aB)[:32])
  if not(ar and th):
   continue
  op=[_SR_SIG_ZH.get(x,str(x))[:40]for x in(au.get('operating_signals')or())[:4]if x];rf=[_SR_SIG_ZH.get(x,str(x))[:40]for x in(au.get(_bn)or())[:4]if x];fl=[(f"{x.get('date','')} {x.get('test','')}".strip()if _Q(x,dict)else str(x))[:80]for x in(au.get('falsifiers')or())[:2]if x];A=au.get('ue')or m.get('ue')
  if not A and(ud:=(au.get('unit_econ')or m.get('unit_econ'))):
   A=ud if _Q(ud,str)else ud.get(_aN)or '、'.join((f'{lbl} {v:.1f}%' for k,lbl in(('gross_margin_pct','毛利率'),('operating_margin_pct','營益率'),('incremental_margin_pct','增量率'))if(v:=finite_float(ud.get(k)))is not None))if _Q(ud,dict)else None
  A=A or('、'.join(op[:3])if op else None);M=au.get('fq')or m.get('fq')
  if not M and(fd:=(au.get('forensic')or m.get('forensic'))):
   if _Q(fd,str):
    M=fd
   elif _Q(fd,dict):
    ff=[str(x)for x in fd.get(_az)or()if x];ai,at=([x for x in ff if x!=_bM],_bM in ff);M=_cD if 'MARGIN_ANOMALY'in ai or('AR_DIVERGENCE'in ai and _bR in(au.get(_bn)or()))else '、'.join((_SR_FQ_ZH.get(x,_SR_SIG_ZH.get(x,x))for x in ai[:2]))if ai else('應計品質穩健、增量利益率改善'if at else '應計品質穩健')if fd.get('sloan_accrual')is not None else '增量利益率改善'if at else None
  if not M and(al:=[str(x)for x in au.get(_bn)or()if str(x)in _SR_FQ_ZH]):
   M=_cD if{_bR,'RECEIVABLES_OUTPACING_REVENUE'}<=set(al)else '、'.join((_SR_FQ_ZH[x]for x in al[:2]))
  P=None
  if _Q((ak:=(au.get('lc')or m.get('lc'))),str)and(not(_sr_is_t3(au,ak)or _sr_is_t3(m))):
   P=ak
  elif _Q((ld:=(au.get('lead')or m.get('lead')or au.get(_co)or m.get(_co)or au.get('lead_graph'))),str)and(not(_sr_is_t3(au,ld)or _sr_is_t3(m))):
   P=ld
  elif _Q(ld,dict)and(not _sr_is_t3(ld)):
   h=[s for s in ld.get(_au)or()if _Q(s,str)and s.strip()];af=[s.split('@',1)[0].strip()for s in h if not _SR_TIER3_RE.search(s)]
   if not(h and(not af)):
    cf=finite_float(ld.get(_ah));P='下游庫存增速偏高，領先訊號阻斷'if ld.get('bullwhip_blocked')or 'LEAD_BULLWHIP_BLOCKED'in(ld.get(_az)or())else ld[_aN]if _Q(ld.get(_aN),str)and(not _SR_TIER3_RE.search(ld[_aN]))else((f"供應鏈領先正向（{'、'.join(af[:2])}）"if af else _cC)if cf>0 else f"供應鏈上游轉弱（{'、'.join(af[:2])}）"if af else _cA)if cf is not None and(not _Q(ld.get(_ah),bool))and(cf!=0)else None
  elif(cf:=finite_float(au.get(_ah)if au.get(_ah)is not None else m.get(_ah)))is not None and(not(_sr_is_t3(au)or _sr_is_t3(m)))and(cf!=0):
   P=_cC if cf>0 else _cA
  E,B=(au.get('vg')or m.get('vg'),au.get(_K35)if au.get(_K35)is not None else m.get(_K35))
  if not E and _Q((vd:=(au.get('valuation')or m.get('valuation')or au.get('multiples')or m.get('multiples'))),dict):
   aC,X,F=(str(vd.get('valuation_regime')or vd.get(_aY)or ''),pos_float(vd.get('ev_ttm_gross_profit')or vd.get('ev_gp')),pos_float(vd.get('ev_ttm_revenue')or vd.get('ev_rev')));rw=finite_float(vd.get(_K35)if vd.get(_K35)is not None else B);E=f'EV/毛利 {X:.1f}倍｜歷史實績'if X else(f'EV/營收 {F:.1f}倍｜無內在錨點（歷史實績）'if aC==_bH else f'EV/營收 {F:.1f}倍｜歷史實績')if F else 'EV/營收｜無內在錨點（歷史實績）'if aC==_bH else '僅隱含預期反推｜歷史實績'if aC=='IMPLIED_EXPECTATION_ONLY'else aa(rw)
  elif not E:
   E=aa(finite_float(B))
  L=au.get('rt')or m.get('rt')or au.get(_cs)or m.get(_cs)or(fl[0]if fl else None);an[sym]={'ar':ar,'th':th,'ec':ec,**({'op':op}if op else{}),**({'rf':rf}if rf else{}),**({'fl':fl}if fl else{}),**{k:cv for k,raw in(('ue',A),('fq',M),('cr',_sr_cr(m)),('lc',P),('vg',E),('rt',L))if(cv:=clean(raw))}}
 import bottleneck_top20_v3 as bt,global_universe as gu,serenity_archetypes as sa;z={}
 for m in[*R,*(ad.get(_M)or())]:
  if _Q(m,dict)and m.get(_c):
   z.setdefault(str(m[_c]).upper(),m)
 rep_u={str(r.get(_i)or '').upper():r for r in(report.get(_l)or())if _Q(r,dict)and r.get(_i)};rep_q=report.get(_T)if _Q(report.get(_T),dict)else{}
 su_p=SCRATCH/_a2;su_recs=((cp.safe_read_json(su_p)or{}).get(_u)or{}).get(_K18)if su_p.is_file()else None;su_by_t={str(v['t']).upper():(int(k),v)for k,v in(su_recs.items()if _Q(su_recs,dict)else())if _Q(v,dict)and v.get('t')and str(k).isdigit()}
 if su_p.is_file()and len(an)<45:
  bw_m={str(r.get(_c)or '').upper():r for k in(_a7,'sec_core_reserve',_ao)for r in(ad.get(k)or())if _Q(r,dict)and r.get(_c)}
  for r in[*(report.get(_P)or()),*(u0 for u0 in(report.get(_l)or())if _Q(u0,dict)and u0.get('state')==_a6)]:
   sym=str((r or{}).get(_i)or '').upper()
   if not sym or sym in an or len(an)>=45:continue
   bw=bw_m.get(sym)or{};ci,sr_u=su_by_t.get(sym,(bw.get(_K),None));sic=str(bw.get('sic')or(sr_u or{}).get('s')or '');gmv=finite_float(bw.get(_K14)if bw.get(_K14)is not None else(sr_u or{}).get('gm'))
   ar=str(bw.get(_aa)or sa.classify_archetype(sym,sic,str(r.get(_aG)or ''),{_K14:gmv})[_aa])[:40];th=str(bw.get(_aj)or(_bd if ar==_bP else _b6))[:24];ec=str(bw.get(_L)or _aB)[:32]
   z[sym]={**bw,_c:sym,**({_K:ci}if _Q(ci,int)and ci>0 else{}),'basis':'FULL',_v:str(r.get(_v)or '')[:10],_y:str(r.get(_y)or(sr_u or{}).get('q')or '')[:10],_L:ec,_cd:_b0 if not str(r.get(_aG)or '').startswith('sic-')else _bW,_N:{_b2:'US_SEC',_ai:r.get(_ai),**({_K14:gmv}if gmv is not None else{})}}
   an[sym]={'ar':ar,'th':th,'ec':ec,**({'cr':crs}if bw and(crs:=clean(_sr_cr(bw)))else{})}
 rd=lambda rel:(d[_u]if _Q(d.get(_u),dict)else d)if _Q((d:=cp.safe_read_json(SCRATCH/'data/cache'/rel)),dict)else{};b=cp.deep_reports(rd('company_deep_reports_latest.json'));H=(p['notices']if _Q(p.get('notices'),dict)else p)if _Q((I:=offslot.load_fresh_cache(SCRATCH,'tw_regulatory',datetime.now(timezone.utc))),dict)and _Q((p:=I.get(_u)),dict)else{};f=max((x for x in(str(ad.get(_A)or '')[:10],str(report.get(_k)or '')[:10])if cp.parse_iso_day(x)),default='');G=cp.parse_iso_day(f);u,_,e=(nonsec[0],None,nonsec[1])if nonsec is not None else(_nonsec_subset(datetime.now(timezone.utc),[s for s in an if '.'in s],ignore_age=True)if any(('.'in s for s in an))else({},{},{}));u=u or{};i=gu.open_runtime_store(SCRATCH)if any(('.'in s for s in an))else None
 try:
  ps=gu.pit_series(i,f,[s for s in an if'.'in s])if i is not None else{}
  for sym,blk in an.items():
   K=dict(z.get(sym,{}));K.pop('lifecycle',None);K.pop('source_view',None);K.setdefault(_cd,_b0 if K.get('layer')and not str(K.get('layer')).startswith('sic-')else _bW)
   if f:
    K['as_of']=f
   if not((K.get(_N)if _Q(K.get(_N),dict)else{}).get('stale')is True or K.get('stale')is True):
    if _Q(rq:=rep_q.get(sym),dict)and rq.get(_as):K.setdefault(_as,str(rq[_as])[:10])
    if _Q(ru:=rep_u.get(sym),dict):
     if ru.get(_y):K.setdefault(_y,str(ru[_y])[:10])
     if ru.get(_v):K.setdefault(_v,str(ru[_v])[:10])
    if sym in su_by_t and _Q(su_r:=su_by_t[sym][1],dict)and su_r.get('q'):K.setdefault(_as,str(su_r['q'])[:10])
    if '.'in sym:
     K.setdefault(_b2,'NONUS_IFRS_OR_LOCAL')
     if not(K.get(_as)or K.get(_y)or K.get(_v))and(aM:=gu._pit_merge(ps.get(sym),u.get(sym),f,min(f,es)if(es:=e.get(sym))and f else es)):
      if(pe:=max((d0 for k0 in('quarterlyTotalRevenue','quarterlyOperatingRevenue','annualTotalRevenue','annualOperatingRevenue')for d0,_ in gu._pit_rows(gu._ccy_guard(aM,f)[0],k0,f)),default='')):K[_y]=pe
   if _Q((ax:=b.get(sym)),dict):
    K.setdefault('deep_report',ax);K.setdefault('as_of',ax.get('as_of'))
    if _E not in K and _Q((co:=ax.get(_E)),dict):
     st,aq=(str(co.get(_n)or '').upper(),str(co.get(_z)or _ad))
     if st==_aJ:
      K[_E]={_S:_aJ}
     elif st=='DISCLOSED':
      if(av:=pos_float(co.get('rpo'))):
       K[_E]={_S:'RPO',_ac:av,_z:aq,**({_B:co['rpo_yoy']}if co.get('rpo_yoy')is not None else{})}
      elif(bk:=pos_float(co.get('backlog'))):
       K[_E]={_S:'BACKLOG',_ac:bk,_z:aq}
      elif(cl:=pos_float(co.get(_ag))):
       K[_ag]={_ac:cl,_z:aq}
   if G is not None and _E not in K and(_ag not in K):
    if '.'not in sym and _Q((aw:=K.get(_K)),int)and(not _Q(aw,bool))and(aw>0):
     U=SCRATCH.parent/'Cache';aB=gu.read(U/'sec_pit',aw)if(U/'sec_pit').is_dir()else None
     if _Q(aB,dict)and _Q(aB.get('i'),list)and aB['i']and not K.get(_v):K.setdefault(_v,str(aB['i'][len(aB['i'])-1][0])[:10])
     ac=({_K:aw,_aX:aB[_aX]}if _Q(aB,dict)and _Q(aB.get(_aX),dict)else None)or cp.safe_read_json(U/'sec_companyfacts/ciks'/f'CIK{aw:010d}.json')
     if _Q(ac,dict)and ac.get(_aX):
      ao=gu.pit_facts_for(ac,f,(*cp.RPO_TAGS,*cp.DR_TAGS,*sum(cp.DR_SPLIT,[])));w=bt._instant_series(ao,cp.RPO_TAGS)[1];av=[r for r in w if(ed:=cp.parse_iso_day(r.get(_am)))is not None and 0<=(G-ed).days<=180 and pos_float(r.get(_af))]
      if av:
       az=av[-1];ap=[r for r in w if(ed:=cp.parse_iso_day(r.get(_am)))is not None and abs((date.fromisoformat(az[_am])-ed).days-365)<=45 and pos_float(r.get(_af))];K[_E]={_S:'RPO',_ac:float(az[_af]),_z:str(az.get('unit')or _ad),**({_B:float(az[_af])/float(ap[-1][_af])-1.0}if ap else{})}
      else:
       n=None
       for Z in(*([[t]]for t in cp.DR_TAGS),cp.DR_SPLIT):
        ay,Y,ah=(0.0,None,None)
        for am in Z:
         O=[r for r in bt._instant_series(ao,am)[1]if(ed:=cp.parse_iso_day(r.get(_am)))is not None and 0<=(G-ed).days<=180 and pos_float(r.get(_af))and(ah is None or r.get(_am)==ah)]
         if O and(Y is None or str(O[-1].get('unit')or _ad)==Y):
          ah=ah or str(O[-1].get(_am)or '');Y=str(O[-1].get('unit')or _ad);ay+=float(O[-1][_af])
        if ay>=1000000.0 and(n is None or(str(ah or ''),ay)>(n[0],n[1])):
         n=(str(ah or ''),ay,Y or _ad)
       if n:
        K[_ag]={_ac:n[1],_z:n[2]}
    elif '.'in sym:
     if sym.endswith(('.KS','.KQ'))and _Q((ko:=_try(lambda s=sym:bt.korea_orders(s,as_of=G))),dict):
      if ko.get(_S)=='BACKLOG'and pos_float(ko.get(_ac)):
       K[_E]=ko
      elif ko.get(_S)==_aJ:
       K[_E]={_S:_aJ}
     if _E not in K and _ag not in K and(aA:=gu._pit_merge(ps.get(sym),u.get(sym),f,min(f,es)if(es:=e.get(sym))and f else es)):
      Q,V,_=gu._ccy_guard(aA,f);D=dict(gu._pit_rows(Q,'quarterlyCurrentDeferredRevenue',f)or gu._pit_rows(Q,'quarterlyDeferredRevenue',f)or gu._pit_rows(Q,'annualCurrentDeferredRevenue',f)or gu._pit_rows(Q,'annualDeferredRevenue',f))
      if D and(ed:=cp.parse_iso_day((ek:=max(D))))is not None and(0<=(G-ed).days<=220):
       W=dict(gu._pit_rows(Q,'quarterlyNonCurrentDeferredRevenue',f)or gu._pit_rows(Q,'annualNonCurrentDeferredRevenue',f))
       if(aj:=(D[ek]+max(0.0,W.get(ek,0.0))))>=1000000.0:
        K[_ag]={_ac:float(aj),_z:str(V or K.get(_z)or _ad)}
   blk.update(sa.serenity_evidence(K))
   if _Q((ae:=H.get(sym)),dict)and(T:=[zh for k,zh in(('disposition','處置股分盤交易'),('attention','證交所注意股'))if ae.get(k)is True]):
    blk['rf']=list(dict.fromkeys([*T,*(blk.get('rf')or())]))[:4]
 finally:
  if i is not None:
   i.close()
 return an or None
@_safe(dict)
def view_model_lazy(report,option_bodies,ladders=None,extras=None,quotes=None,lookup=None,deep=None,badges=None,metrics=None,split=False,u4=None,serenity=None,deep_extra=None):
 def _zh():
  b=[str(r[_i]).upper()for r in report.get(_l,[])];d=pub.build_zh_names.names_for(b,identity_path=SCRATCH/_a0,names_path=SCRATCH/'data/cache/zh_names_latest.json',official_path=SCRATCH/'config/company-zh-names-v1.json');zh=_try(lambda:vm_builder.english_name_fallback(d,b,_rj(SCRATCH/_a0),pub.build_zh_names.listing_key,lookup),d,(OSError,ValueError));return dict(_try(lambda:vm_builder.english_name_fallback(zh,b,None,pub.build_zh_names.listing_key,None,{str(v[_i]).upper():str(v['title'])for v in _rj(offslot.companyfacts_cache_dir(SCRATCH)/_bX).values()}),zh,(OSError,ValueError,KeyError,TypeError,AttributeError)))
 return vm_builder.build_view_model_lazy(report,report_body=jd(report),option_lazy=option_bodies,zh_names=_try(_zh,dict),ladders=ladders,extras=extras,quotes=quotes,lookup=lookup,deep=deep,badges=badges,metrics=metrics,split=split,u4=u4,evicted=evicted_rows(report),serenity=serenity,deep_extra=deep_extra)
def write_run(report,source_bytes,now_dt,lazy,salt='',macro=False):
 now=now_dt.strftime(_aE);pub.GENERATED_AT=pub.PUBLISHED_DATA_AS_OF=pub.PROMOTED_AT=pub.CLAIMED_AT=now;y=sha(source_bytes+salt.encode());j,tx,u,q=(f'{now_dt:%Y%m%dT%H%M%SZ}-{y[:12]}',y[:32],_SU['hold_doc'],macro_body(now)if macro is False else macro);o={**{k:'[]' for k in _SU['eager_empty']},'scores:latest':'{}',**{k:jd(u)for k in _SU['eager_hold']},'last_successful_pipeline_timestamp':now,'v212:top20-report:latest':jd({**u,_K18:[]}),'v213:top20-report:latest':jd(report),pub.MACRO_KEY:q if q is not None else jd(u)};assert all((k in o for k in pub.OBJECT_KEYS if k!=_bV));o[_bV]=jd({'schema_version':1,_cb:tx,_bz:j,'payload_digests':{n:pub._sha(o[pub.PAYLOAD_OBJECT[n]])for n in pub.PAYLOAD_NAMES},'claimed_at':now});x={_bz:j,_cb:tx};w,d=pub.build_seal(o,x,lazy or None);g=pub.pointer_text(x,d);i=f'snapshot:{j}:';f={'blob:v1:'+pub._sha(b):b for b in(lazy or{}).values()};f.update({i+k:o[k]for k in[*pub.OBJECT_KEYS,pub.MACRO_KEY]});f[i+pub.SEAL_KEY]=w;e=SCRATCH/'data/v342-snapshots'/j;_req(not e.exists(),'RUN_DIRECTORY_COLLISION',RuntimeError);e.mkdir(parents=True);(e/'objects.json').write_text(jd(f),encoding=_j);(e/'pointer.raw.json').write_text(g,encoding=_j);h={_G:'V342_SEC_INSTALLED_SEAL_V1',_bz:j,'object_count':len(f),'eager_object_count':len(pub.OBJECT_KEYS)+1,'option_blob_count':sum((1 for k in lazy or{}if k.startswith(_cj))),'view_model_blob_count':sum((1 for k in lazy or{}if k.startswith('v213:vm:'))),'seal_sha256':d,'macro_body_sealed':q is not None,'macro_body_bytes':len(q.encode(_j))if q is not None else 0,'report_sha256':sha(source_bytes),'real_kv_puts':0,'real_cloudflare_calls':0,'publish_authorized':False,'required_runtime_checks':'CADENCE_AND_ORIGINAL_SIGNED_ALLOWANCE'};(e/'summary.json').write_text(jd(h)+'\n',encoding=_j);return(e,len(f))
def _r2_copy(mx,prices):
 # v18: after the audit, PRICE_HISTORY_UNDER_2Y becomes listing-month copy (<=32 chars, shown verbatim by v352-ux)
 for s,m in(mx or{}).items():
  r=((prices or{}).get(_ak)or{}).get(s)or{};h=r.get('cagr_listed_start')or(r.get('lineage')or{}).get('regular_way_start')or r.get(_F)
  if _Q(m,dict)and m.get('r2')==_D and _ymd(hs:=str(h or'')[:10])and _ymd(a:=str(r.get(_A))[:10])and 0<=(ds:=(date.fromisoformat(a)-date.fromisoformat(hs)).days)<730:m['r2']=f"自 {hs[:7]} 起約 {max(1,min(23,round(ds/30.4375)))} 月（股價歷史不足兩年）"
 return mx
def _ma(prices):
 # v18: mainstream non-US close day per region
 c={}
 for s,r in((prices or{}).get(_ak)or{}).items():
  g={'TAIWAN':'亞','JAPAN':'亞','KOREA':'亞','HK':'亞',_bF:'歐','UK':'歐','SWEDEN':'歐'}.get(yts.symbol_market_currency(s)[0])
  if g and _Q(r,dict)and _ymd(d:=str(r.get(_A))[:10]):c.setdefault(g,[]).append(d)
 return{g:max(set(v),key=lambda d:(v.count(d),d))for g,v in c.items()}
def _ma_txt(mr,a):
 p=[(g,d)for g,d in sorted(mr.items())if d>a]
 return p and(''.join(g for g,_ in p)+' '+p[0][1][5:].replace('-','/')if len({d for _,d in p})==1 else' '.join(g+' '+d[5:].replace('-','/')for g,d in p))
def global_deep(report,deep,syms,extras,sr,bars,tickers,prices=None):
 e,f=({},dict(deep or{}));ps=prices.get(_ak)if _Q(prices,dict)and _Q(prices.get(_ak),dict)else{}
 for k,y in(('rdr',4),('gt20',3)):
  b=extras.get(k)or{}
  for r in b.get(_x)or():
   e[r[1]]={'mkt':r[2],_B:r[y],'ind':r[7],'nm':b.get(_O,{}).get(r[1]),_bC:b.get(_bC,{}).get(r[1])}
 for s in syms:
  b=[r for r in bars.get(s)or()if _Q(r,list)and len(r)>=2];d=str(b[-1][0])if b else '';qc=(ps.get(s)or{}).get(_z)if _Q(ps.get(s),dict)else None;px=[float(f'{v*cf[1]:.6g}'),cf[0],f'{d[:4]}-{d[4:6]}-{d[6:8]}'if d.isdigit()else d[:10]]if b and(v:=pos_float(b[-1][1]))and(cf:=pub.quote_currency(s,qc))else None
  if(g:={k:v for k,v in{**e.get(s,{}),'sr':(sr or{}).get(s),'px':px}.items()if v not in(None,'')}):
   f[s]={**f.get(s,{}),**g}
 return f if pub.build_company_deep(report,f,tickers)else deep
def main():
 H=OUT/_bO;report=_rj(H);_req(report[_G]=='V342_SEC_GROWTH_TOP20_V2'and report.get('published')is True and(len(report[_P])==20)and(report.get(_K18)==report[_P]),'SEC_REPORT_INVALID');W,T=(datetime.now(timezone.utc).replace(microsecond=0),H.read_bytes());opt_lazy,I=(option_lazy(report,W),price_doc(W));K,Q=(cadence.v346_flag('V347_SEAL_EXTRAS'),cadence.v346_flag('V346_SEAL_PRICES'));F,e=blocks347.l13f(SCRATCH,W)if K else(None,_bp);N,i=blocks347.rotation(SCRATCH,W)if K else(None,_bp)
 try:
  import revenue_consensus_quarterly as estimate_scorecard;sc,o=(estimate_scorecard.summary(SCRATCH,W),'OK')
 except Exception as error:
  sc,o=(None,'SC_'+type(error).__name__)
 r5=display(SCRATCH)if K else None;V,_=blocks347.global_top20(SCRATCH,W)if K else(None,_bp);Y=bottleneck_search_block(SCRATCH,W,report)if K else None;w={k:v for k,v in(('l13f',F),('rot',N),('sc',sc),('r5',r5),('gt20',V),('rdr',discovery_radar_block(SCRATCH,W)if K else None),('bnk',Y),('pst',cp.pool_stale(cp.safe_read_json(SCRATCH/_aD),W)))if v is not None};E=vm_builder.quote_map(I,[str(r[_i])for r in report[_l]],W)if Q else None;L,q,j=(nonus_lookup(report)if K else None,{},{});import revenue_consensus_quarterly as _li;h=lambda p:q.setdefault(str(p),_li._read_facts_file(p));n=_li.facts_index(SCRATCH,W);_ap=cp.load(SCRATCH)or{};u,G,_nft=_nonsec_subset(W,{*pub.adr_parents(SCRATCH).values(),*(str(r[_i]).upper()for r in report[_l]),*(str(m.get(_c)or '').upper()for m in(_ap.get(_av)or())[:30]if _Q(m,dict)),*global_top20_symbols(),*radar_symbols()})
 try:
  E=pub.add_yahoo_caps(E,I,u)
 except Exception:
  pass
 E=E and{t:{**v,'q':{k:x+0.0 if type(x)is float else x for k,x in v['q'].items()}}if _Q(v.get('q'),dict)else v for t,v in E.items()};mr=_try(lambda:_ma(I),dict)
 for b in(w.get(k)for k in('gt20','rdr','bnk')):
  if _Q(b,dict)and(x:=_ma_txt(mr,str(b.get(_A)))):b['ma']=x
 U={t:v['q']['mc']for t,v in(E or{}).items()if 'mc'in v.get('q',{})};J=evicted_rows(report);y=[r for r in(L or{}).get(_x,[])if str(r.get('s','')).upper().endswith(yts.NON_SEC_SUFFIXES)];g=[str(r[1]).upper()for r in V.get(_x)or()if _Q(r,list)and len(r)>=2 and('.'in str(r[1]))]if _Q(V,dict)else[];f=g+[s for s in radar_symbols()if '.'in s]+[s for s in sorted(J or{})if '.'in s]+[str(r['s']).upper()for r in y if r.get(_J)in('REVIEWED',_b4,_bu,'ID_SHARD')];x=list(dict.fromkeys([*f,*_interleave_by_suffix((str(r['s']).upper()for r in y))]))[:40];d=list(dict.fromkeys([str(r[_i]).upper()for r in report[_l]]+x));R=blocks349.deep_cards(SCRATCH,W,d,U,opt_lazy,hv_blocks(report,I,bars_cache=j,tickers=d))if K else None;D=serenity_blocks(report,nonsec=(u,_nft)if u is not None else None)if K else None;R=_try(lambda:global_deep(report,R,x,w,D,j,d,I),R)if K else None;X={t:b for t,dc in(R or{}).items()if(b:=blocks349.badges(dc))};B,P=(metric_blocks(report,W,I,index=n,fund=u,load=h),cadence.v346_flag('V351_SPLIT_COMPANY'));ca=_try(lambda:audit_sealed_cards(SCRATCH,report,E,B,D,W),None);_try(lambda:_r2_copy(B,I),None);A=view_model_lazy(report,opt_lazy,ladder_blocks(report,W,I,fund=u,index=n,tw=G,load=h,bars_cache=j),w,E,L,R,X,B,P,u4_blocks(report,W,B,I,index=n,fund=u,tw=G,load=h),serenity=D,deep_extra=set(d));lazy={**opt_lazy,**A,**(price_lazy(W,doc=I)if Q else{}),**taifex_eod_lazy(SCRATCH,W)};mb=macro_body(W.strftime(_aE));z,O=write_run(report,T,W,lazy,macro=mb);M={'local_seal_relative':str(z.relative_to(SCRATCH)),'local_object_count':O,'real_puts':0,**({'card_audit':ca}if _Q(ca,dict)else{})}
 if lazy:
  M['fallback_seal_relative']=str(write_run(report,T,W,without_options(lazy) if opt_lazy else{},salt='V343-NO-OPTIONS',macro=mb)[0].relative_to(SCRATCH))
 OUT.mkdir(parents=True,exist_ok=True);(OUT/'v342-seal-latest.json').write_text(jd(M)+'\n',encoding=_j);print(json.dumps({_n:'SEALED_OFFLINE_HOLD','eager':len(pub.OBJECT_KEYS)+1,'local_objects':O,'option_keys':len(opt_lazy),'view_model_keys':len(A),'l13f':e,'rot':i,'sc':o,'r5':r5 is not None,_N:0 if B is None else len(B),'split':P,'real_puts':0}))
MOVES_SHOWN,ROTATION_MAX_AGE=(8,timedelta(days=21))
def l13f(root,now,path=None):
 try:
  j=path or root/_bG
  if not j.is_file():
   return(None,_cg)
  doc=_rj(j)
  if doc.get(_ce)!='COMPLETE'or _bx not in doc:
   return(None,'CACHE_NOT_COMPLETE')
  b=doc[_aQ][_aP]
  if offslot.stale_quarter(b,now)[_n]==_bg:
   return(None,_bg)
  h=lambda r:abs(r.get(_ca,0)+r.get(_cf,0)-r.get(_b7,0)-r.get(_b9,0));g={r['key']:r for r in doc['exits']+[p['qoq']for p in doc[_aO]if p.get('qoq')]if r[_i]};e=sorted(g.values(),key=lambda r:-h(r))[:MOVES_SHOWN];f,d=({},doc.get('panel')or{})
  for i in doc.get('ownership_reconciliation',[]):
   f[i[_n]]=f.get(i[_n],0)+1
  return({'v':1,_aP:b,_v:doc[_aQ][_v],'lag_days':doc[_cx]['days'],'late_days':doc[_cx]['late_days'],'book_usd':doc['long_book_usd'],_aO:len(doc[_aO]),'qoq':doc['qoq_counts'],'periods_held':len(doc[_bx]['periods']),'cusip_map_complete':doc[_bx]['cusip_coverage']['map_complete'],'moves':[[m[_i],m[_aR],m[_b3]]for m in e],'panel':{'ok':d.get('filers_ok'),'total':d.get('filers_total')},'recon':f,'regime_review':(doc.get('regime')or{}).get('review_overdue')},'OK')
 except Exception as err:
  return(None,f'CACHE_INVALID:{type(err).__name__}')
def rotation(root,now,path=None):
 try:
  g=path or root/_a2
  if not g.is_file():
   return(None,_cg)
  doc=_rj(g)
  if not timedelta(minutes=-5)<=now-datetime.strptime(doc['collected_at'],_aE).replace(tzinfo=timezone.utc)<=ROTATION_MAX_AGE:
   return(None,'STALE_UNIVERSE_CACHE')
  f=doc[_u].get('rotation');b=(f or{}).get('companies')or{}
  if not b.get(_x):
   return(None,'NO_COMPLETE_ROTATION')
  import global_universe as t11;d=t11.gate({},(doc[_u].get('receipt')or{}).get('anchor_audit')or{})[_aU];e=lambda r:[r['rank'],r['move'],r['reason_zh']];return({'v':1,'q':b['quarter'],_aU:d,'co':[[str(r[_aU]).upper(),*e(r)]for r in b[_x][:20]],'ind':[[r['id'],str(r[_aU])[:40],*e(r)]for r in((f.get(_bm)or{}).get(_x)or[])[:10]]},'OK')
 except Exception as err:
  return(None,f'CACHE_INVALID:{type(err).__name__}')
_deny=lambda:re.compile('|'.join(_rj(p if(p:=(SCRATCH/_bT)).is_file()else _REPO/_bT)['words']),re.I)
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
 zh,az=(_clean_ind(m.get(_at),deny),_MACRO_ARCH_ZH.get((ar:=str(m.get(_aa)or '')),''))
 for k,v in((_O,_clean_ind(m.get(_aA),deny)),(_bC,az and ar.replace('_',' ').title())):
  if v:
   ex.setdefault(k,{})[sym]=v
 return az if az and(not zh or zh.endswith('市場標的'))else zh
_ymd=lambda s:bool(re.fullmatch('[0-9]{4}-[0-9]{2}-[0-9]{2}',s))
_pool_asof=lambda doc:max(x for x in(str(doc.get(_A)or ''),str(doc.get(_ck)or ''))if _ymd(x))if any(_ymd(str(doc.get(k)or ''))for k in(_A,_ck))else ''
def global_top20(root,now,path=None):
 try:
  n=path or root/_aD
  if not n.is_file():
   return(None,'POOL_MISSING')
  doc=_rj(n);i=_pool_asof(doc)
  if not _ymd(i):
   return(None,'POOL_ASOF_INVALID')
  if not 0<=(now.date()-date.fromisoformat(i)).days<=14:
   return(None,'POOL_STALE')
  if not _Q((b:=doc.get(_M)),list)or not b:
   return(None,'NO_GLOBAL_TOP20')
  q=doc.get(_b8)if _Q(doc.get(_b8),dict)else{};g,h,f,ex=(_deny(),{},[],{})
  for m in b[:20]:
   if not(_Q(m,dict)and m.get(_c)):
    continue
   sym,o=(str(m[_c]).upper()[:15],str(m.get(_al)or 'US').upper()[:8]);h[o]=h.get(o,0)+1;e=m.get(_V)if _Q(m.get(_V),dict)else{};d=m.get(_B);j=round(float(d),4)if _Q(d,(int,float))and(not _Q(d,bool))else None;f.append([len(f)+1,sym,o,j if j is not None and abs(j)<10000 else None,str(e.get(_aj)or _b6)[:24],str(m.get(_L)or e.get(_L)or _aB)[:24],str(m['phase'])[:32]if m.get('phase')else None,_enrich(m,sym,g,ex)])
  if not f:
   return(None,'EMPTY_GLOBAL_ROWS')
  return({'v':1,_A:i,'cov':[int(q.get(k)or 0)for k in('global_identity_total','evaluated_us','evaluated_nonus','eligible_us','eligible_nonus')],'mkts':dict(sorted(h.items())),_x:f,**ex},'OK')
 except Exception as err:
  return(None,f'POOL_INVALID:{type(err).__name__}')
def discovery_radar_block(root,now,path=None):
 try:
  doc=_rj(path or root/_aD);j=_pool_asof(doc)
  if not _ymd(j)or not 0<=(now.date()-date.fromisoformat(j)).days<=14 or(not _Q((b:=doc.get(_ao)),list)):
   return None
  i,n,ex=(_deny(),[],{})
  for m in b:
   m=m if _Q(m,dict)else{};z,d,u,w=(pos_float(m.get('revenue_ttm_usd')),finite_float(m.get(_R)),finite_float(m.get('adv_usd')),finite_float(m.get(_B)));sym,y=(str(m.get(_c)or '').strip().upper(),str(m.get(_al)or '').strip().upper()or 'US')
   if len(n)==15 or z is None or d is None or(not re.fullmatch(_bS,sym))or(not re.fullmatch('[A-Z]{2,8}',y))or(not 0.0<(g:=round(z/1000000.0,1))<=10000000.0)or(not 0.0<=(h:=round(d,1))<=100.0):
    continue
   q={x for x in(m.get('risk_tags')if _Q(m.get('risk_tags'),list)else())if _Q(x,str)};f={x for x in(m.get(_az)if _Q(m.get(_az),list)else())if _Q(x,str)};o=('SMALL_CAP_DISCOVERY'in q or z<200000000.0,'LIQUIDITY_TIER_B'in q or(u is not None and u<5000000.0),m.get(_L)not in(None,'',_aB)or 'EQUITY_CAPTURE_OVERHANG'in f,'REVENUE_STEP_CHANGE'in f,'FCF_POSITIVE_CONFIRMED'in f);w=None if w is None or abs((e:=round(w,4)))>=10000 else e;n.append([len(n)+1,sym,y,g,w,h,''.join((t for t,hit in zip('SLEJF',o)if hit)),_enrich(m,sym,i,ex)])
  return{'v':1,_A:j,_x:n,**ex}if n else None
 except Exception:
  return None
_BNK_SYMS=frozenset((str(it[0]).upper()for t in _CAT.get('topics')or()for it in t.get('leaders')or()if _Q(it,list)and it));_TH_SHORT=_SU['th_short'];_bnk_key=lambda s:(f'{u}.AS'if'.'not in(u:=str(s or '').strip().upper())and u not in _BNK_SYMS and f'{u}.AS'in _BNK_SYMS else u)
UNSCREENED_ZH='增資狀態未篩'
def bottleneck_search_block(root,now,report=None,path=None):
 try:
  o=Path(path)if path is not None else Path(root)/_aD;doc=_rj(o)if o.is_file()else{};h=_pool_asof(doc);e=_ymd(h)and 0<=(now.date()-date.fromisoformat(h)).days<=14
  if not e:
   h=str((report or{}).get(_k)or '')[:10]
   if not _ymd(h):
    return None
  US={_bnk_key(m.get(_c))for k in(_a7,_ao,_M,_av)for m in(doc.get(k)or())if _Q(m,dict)and(m.get('filings_unscreened')or m.get(_cq)==_bN)}if e else set()
  pt=_try(lambda:{str(x).upper()for x in __import__('bottleneck_top20_v3').pending_targets(__import__('bottleneck_top20_v3').load_actions(Path(root)/_bK,today=now.date()))},set)
  b,d,dn=({},[],_deny());dok=lambda m:(m.get(_aa)==_bP or m.get('auto'))and str(m.get('sic')or '').strip()!='3861'
  def put(sym,st,rk,sc,yoy,gm,th,ind='',un=False):
   u=_bnk_key(sym)
   if u in b or u in pt or str(sym or '').strip().upper()in pt or len(b)>=200 or not re.fullmatch(_bS,u)or'_'in u:
    return
   ci=_clean_ind(str(ind or '').rpartition('・')[2][:16],dn);lb='C'if u in _BNK_SYMS else((ci if ci and re.search('[\u4e00-\u9fff]',ci)and not re.search('[A-Z0-9]+_[A-Z0-9]',ci)else _TH_SHORT.get(str(th or ''),_cE))[:16]or _cE);lb=UNSCREENED_ZH if un or u in US else lb;rv=round(float(f),1)if(f:=finite_float(sc))is not None and 0.0<=f<=100.0 else None;yv=round(float(j),4)if(j:=finite_float(yoy))is not None and abs(j)<10000 else None;gv=round(float(n),4)if(n:=finite_float(gm))is not None and-5.0<n<5.0 else None;g=int(rk)if _Q(rk,int)and(not _Q(rk,bool))and(1<=rk<=500)else None;b[u]=[st,g,rv,yv,gv,lb];d.append(u)
  for cat_pass in(True,False):
   chk=lambda u,m:(lambda cu:(cu in _BNK_SYMS)if cat_pass else(cu not in _BNK_SYMS and dok(m)))(_bnk_key(u))
   if e:
    for i,m in enumerate((doc.get(_M)or())[:20],1):
     if _Q(m,dict)and chk(str(m.get(_c)or '').strip().upper(),m):
      au=m.get(_V)if _Q(m.get(_V),dict)else{};put(m.get(_c),'T',i,m.get(_R),m.get(_B),m.get(_K14),au.get(_aj),m.get(_at))
    for i,m in enumerate((doc.get(_ao)or())[:15],1):
     if _Q(m,dict)and chk(str(m.get(_c)or '').strip().upper(),m):
      put(m.get(_c),'R',i,m.get(_R),m.get(_B),m.get(_K14),_bd,m.get(_at))
    for i,m in enumerate((doc.get(_av)or())[:150],1):
     if _Q(m,dict)and chk(str(m.get(_c)or '').strip().upper(),m):
      au=m.get(_V)if _Q(m.get(_V),dict)else{};put(m.get(_c),'P',i,m.get(_R),m.get(_B),m.get(_K14),au.get(_aj),m.get(_at))
   if e:
    for m in doc.get(_a7)or():
     if _Q(m,dict)and chk(str(m.get(_c)or '').strip().upper(),m):
      put(m.get(_c),'P',None,m.get(_R),m.get(_B),m.get(_K14),m.get(_aj),m.get(_at),m.get(_cq)==_bN)
   if cat_pass:
    for r in((report or{}).get(_P)or())[:20]:
     if _Q(r,dict)and str(r.get(_i)or '').strip().upper()in _BNK_SYMS:
      put(r.get(_i),'P',None,r.get(_R),r.get(_ai),None,_bd)
  while d and len(jd({'v':1,_A:h,_aw:b}).encode(_j))>4400:
   b.pop(d.pop(),None)
  return{'v':1,_A:h,_aw:b}if b else None
 except Exception:
  return None
l13f_block=lambda root,now,path=None:l13f(root,now,path)[0];extras=lambda root,now:{'l13f':blk}if(blk:=l13f_block(root,now))is not None else{};EVENTS_MAX_AGE,EVENTS_PER_NAME,RECORD_MAX_AGE_DAYS,HEAT_MAX_AGE=(timedelta(days=7),2,4,timedelta(days=7))
_EDGAR,NO_ROW_REASON=(re.compile('^https://www\\.sec\\.gov/Archives/edgar/data/0*(\\d{1,10})/(\\d{18})/([A-Za-z0-9_.-]+)$'),_SU['no_row_reason']);SUFFIX_JURISDICTION={s:markets_registry()['.'+s]['code']for s in _SU['suf_jur']}
edgar_path=lambda url:f'{m[1]}/{m[2]}/{m[3]}'if _Q(url,str)and(m:=_EDGAR.match(url))else None;_load=_rj;layers=lambda root,now=None:{str(c[_c]).upper():[str(lay['id']),str(lay['name_zh'])[:24]]for lay in cp.layers_doc(root)[_bB]for c in lay[_bo]}
def f13(root,now,path=None):
 doc,b=(_rj(path or root/_bG),{})
 if doc.get(_ce)!='COMPLETE'or offslot.stale_quarter(doc[_aQ][_aP],now)[_n]==_bg:
  return{}
 for d in[p['qoq']for p in doc[_aO]if p.get('qoq')]+list(doc['exits']):
  try:
   if d.get(_i)and d.get(_aR):
    f=d.get(_b3);e=d[_ca]+d.get(_cf,0)if d[_aR]!='EXIT'else d[_b7]+d.get(_b9,0);b[str(d[_i]).upper()]=[doc[_aQ][_aP],str(d[_aR]),None if f is None else round(float(f),4),round(float(e))]
  except(KeyError,TypeError,ValueError):
   pass
 return b
_K8_ITEMS=(_rj(_REPO/'config/v352-8k-items-v1.json').get(_aw)or{})
def classify_filing_events(root,raw_events,now,f_recs=None):
 frs=f_recs if _Q(f_recs,dict)else _try(lambda:filing_records(root,now),dict);mm,out={},[]
 for e in raw_events or():
  if not _Q(e,dict):continue
  sym,pub,hl=str(e.get(_c)or '').upper(),str(e.get(_cl)or ''),str(e.get('headline_zh')or '').strip();pd=cp.parse_iso_day(pub)
  if not sym or pd is None or not 0<=(now.date()-pd).days<=180:continue
  ep=edgar_path(e.get(_aM));ac=ep.split('/')[1]if ep and '/'in ep else'';fr=frs.get(sym)if _Q(frs,dict)else None
  if not hl or'內容待查'in hl or'未自動摘錄'in hl:
   mt=None
   if _Q(fr,dict):
    mt=next((f"8-K 項目 {it}｜{_K8_ITEMS[it]['zh']}"for fd,it,kp in(fr.get('k8')or())if it in _K8_ITEMS and((ac and kp and ac in str(kp))or fd==pub)),None)or next(('SEC 8-K 重大訂單或供應合約揭露'for fd,*_,op in(fr.get('on')or())if(ac and op and ac in str(op))or fd==pub),None)or next((f'{fm} 申報（申報不等於交易成立）'for fm,fd,mp in(fr.get('ma')or())if(ac and mp and ac in str(mp))or fd==pub),None)
    if not mt and _Q(at:=fr.get(_I),dict):
     mt='424B5 公開說明書補充申報'if _Q(ap:=at.get('p'),list)and len(ap)>=3 and ap[0]==pub else f'{sh[0]} 貨架註冊申報'if _Q(sh:=at.get('sh'),list)and len(sh)>=2 and sh[1]==pub else None
   if mt:hl=mt
   else:
    fm,ul=str(e.get('form')or '').strip().upper(),str(e.get(_aM)or '');sl=ul.rsplit('/',1)[len(ul.rsplit('/',1))-1].lower()[:48]
    dt=f'SEC {fm} 併購交易公開申報'if fm in('425','S-4','S-4/A','DEFM14A','PREM14A')else f"SEC {fm or '8-K'} 營運或財報附件申報"if any(t in sl for t in('ex99','press','earn','release','q1','q2','q3','q4'))else'公開資訊觀測站重大訊息公告'if fm=='MOPS_NOTICE'or sym.endswith(('.TW','.TWO'))else'韓國交易所公開揭露公告'if sym.endswith(('.KS','.KQ'))else f'SEC {fm} 重大事項公開申報'if fm else'官方監管機構重大訊息申報'
    ck=(fm,sl)
    if fm in('8-K','8-K/A','')and sl and len(mm)<8 and ck not in mm:
     op={'EARNINGS_OR_OPERATIONS':f"SEC {fm or '8-K'} 營運或財報公開申報",'MERGER_OR_TRANSACTION':f"SEC {fm or '8-K'} 交易或協議公開申報",'CAPITAL_OR_GOVERNANCE':f"SEC {fm or '8-K'} 治理或資本公開申報",_ba:dt}
     r=cp.system_one_decide({_c:sym,'form':fm or'8-K','doc':sl,'on':pub},{'cat':{_aZ:_aT,'question':'Classify this SEC filing slug.','criteria':op}},root=root,fallback={'cat':{_aZ:_aT,_aT:_ba,'probabilities':{k:1.0 if k==_ba else 0.0 for k in op},_cy:1.0}})
     mm[ck]=op.get(((r.get('answers')or{}).get('cat')or{}).get(_aT),dt)if r.get(_n)=='OK'else dt
    hl=mm.get(ck,dt)
  out.append((sym,pub,hl[:40],ep,1 if e.get(_n)=='PRIMARY_REVIEWED'else 0))
 return out
def events(root,now,path=None):
 doc,d,sn=(_rj(path or root/'data/cache/public_event_research_latest.json'),{},set())
 if not timedelta(minutes=-5)<=now-parse_utc_iso(doc[_aK])<=EVENTS_MAX_AGE:return{}
 for sym,pub,hl,ep,rv in classify_filing_events(root,sorted(doc.get(_ab)or(),key=lambda x:str((x or{}).get(_cl)or ''),reverse=True),now):
  if(sym,pub,hl)not in sn and len(b:=d.setdefault(sym,[]))<EVENTS_PER_NAME:sn.add((sym,pub,hl));b.append([pub,hl,ep,rv])
 return d
def audit_sealed_cards(root,report,quotes,metrics,serenity,now):
 fl=[]
 for r in report.get(_l)or():
  if not _Q(r,dict)or not(s:=str(r.get(_i)or '').upper()):continue
  q,mx,sr=(((quotes or{}).get(s)or{}).get('q')if _Q(quotes,dict)else None),((metrics or{}).get(s)if _Q(metrics,dict)else None),((serenity or{}).get(s)if _Q(serenity,dict)else None)
  if _Q(q,dict)and _Q(mx,dict)and mx.get('r2')==_D and'股數連續已查核'in str(q.get('on')or ''):fl.append({_c:s,'issue':'FALSE_UNDER_2Y_WITH_CONTINUOUS_SHARES'})
  elif _Q(sr,dict)and _Q(c6:=sr.get('c6'),list)and(_aB in c6 or'UNKNOWN'in c6):fl.append({_c:s,'issue':'CONFIDENCE6_GAP','c6':c6})
 sp=fl[:5];rs=cp.system_one_decide({_A:now.date().isoformat(),'flagged':sp},{_cu:{_aZ:'noul','question':'Are these card audit items free of contradictions?'}},root=root,cross_check=True,fallback={_cu:{_aZ:'noul','noul':0.0,'verdict':False,_cy:1.0}})if sp else{_n:'CLEAN',_aY:cp.detect_system_one(root)[_aY]}
 return{'checked':len(report.get(_l)or()),'flagged_count':len(fl),'flagged':sp,'s1_status':rs.get(_n),'s1_mode':rs.get(_aY)}
def actions(root,now):
 import bottleneck_top20_v3 as ca,dynamic_pool as dp,global_universe as gu;doc=ca.load_actions(root/_bK,today=now.date());g,d=(gu.cache_doc(root,'cache/sec_filings/latest.json').get(_K18)or{},now.date().isoformat());f={str(e[_aI]).upper():e for e in doc['entries']if e.get(_n)=='PENDING'};h={}
 for sym,n in ca.public_notes(doc,asof=now.date()).items():
  i=str(n.get(_aI)or '').upper()
  if n.get(_n)=='PENDING'and dp.pending_released(g,i,f.get(i,n),d):
   continue
  u=sym.upper();b=str(n.get('acquirer_symbol')or n.get('related_symbol')if sym==n[_aI]else n[_aI]);r=pos_float(n.get('exchange_ratio'));h[u]=[str(n[_S]),str(n[_n]),n.get('expected_close')or n.get('distribution_date'),b,edgar_path(n.get(_aM)),*([float(r)]if u==i and r else())]
 return h
def _cycle(row):
 if not _Q(row,dict)or _ar in row:
  return['no',str((row or{}).get(_ar)or NO_ROW_REASON)[:40]]
 b=next((x for x in row.get(_bk)or[]if x.get('role')=='BALANCED'),None)or next(iter(row.get(_bk)or[]),None)
 if b is None:
  return['no',_SU['no_strike_reason']]
 iv,d=(b.get('iv'),b.get('delta'));return['ok',str(row['expiry']),int(row['dte']),round(float(iv),4)if _Q(iv,(int,float))and(not _Q(iv,bool))else None,round(float(d),3)if _Q(d,(int,float))and(not _Q(d,bool))else None,b.get('delta_basis')]
def rights_reason(root,jurisdiction,sealed_reason):
 b=[p for p in _rj(root/'config/public-options-provider-candidates.json')['providers']if jurisdiction in p['jurisdictions']];d=next((p for p in b if p.get('runtime_enabled')),None)or next(iter(b),None);return[jurisdiction,d['id']if d else None,d['rights_status']if d else 'NO_PROVIDER',sealed_reason]
def _adr_cycles(root,ticker,rows):
 f=_try(lambda:str(_rj(root/_aC)[_bv][ticker]['adr']).upper(),None,(OSError,ValueError,KeyError,TypeError))
 if f is None:
  return None
 b=rows.get(f)if _Q(rows.get(f),dict)else{};g={}
 for k,d in(('w',_bD),('m',_bw)):
  h=b.get(d);e=next((x for x in h.get(_bk)or[]if x.get('role')=='BALANCED'),None)if _Q(h,dict)else None
  if e and _Q(e.get('bid'),(int,float))and(e['bid']>0)and _Q(e.get('oi'),(int,float))and(e['oi']>=100):
   g[k]=_cycle(h)
 return{**g,'a':f}if g else None
def options(root,option_bodies,tickers,hv=None):
 g={}
 for key in OPTION_SHARD_KEYS:
  f=(option_bodies or{}).get(key)
  if _Q(f,str)and f:
   for t,b in(json.loads(f).get('options')or{}).items():
    g.setdefault(str(t).upper(),b)
 h={}
 for raw in tickers:
  t=raw.upper();d=t.rsplit('.',1)[1]if '.'in t else '';b=g.get(t)if _Q(g.get(t),dict)else{};blk=(hv or{}).get(t)
  if d in SUFFIX_JURISDICTION and(not(d=='ST'and any((_Q(c,dict)and _ar not in c for c in(b.get(_bD),b.get(_bw)))))):
   e=next((c[_ar]for c in b.values()if _Q(c,dict)and _ar in c),None);h[t]={'r':rights_reason(root,SUFFIX_JURISDICTION[d],str(e)[:40]if e else None)}
   if hv is not None:
    i=_adr_cycles(root,t,g)or{};h[t].update({k:v for k,v in(('w',i.get('w')or pub.hv_cycle(blk,pub.WEEKLY_HORIZON)),('m',i.get('m')or pub.hv_cycle(blk,pub.MONTHLY_HORIZON)),('a',i.get('a')))if v})
  else:
   w,m=(_cycle(b.get(_bD)),_cycle(b.get(_bw)))
   if hv is not None:
    if w[0]=='no':
     w=['nm',*m[1:]]if m[0]=='ok'else pub.hv_cycle(blk,pub.WEEKLY_HORIZON)or w
    if m[0]=='no':
     m=pub.hv_cycle(blk,pub.MONTHLY_HORIZON)or m
   h[t]={'w':w,'m':m,**({'v':hc}if hv is not None and w[0]=='nm'and(hc:=pub.hv_cycle(blk,pub.WEEKLY_HORIZON))else{}),**({'h':blk['hv']}if blk and any((c[0]in('ok','nm')and c[3]is None for c in(w,m)))else{})}
 return h
filing_records=lambda root,now:{str(sym).upper():r for sym,r in(((offslot.load_fresh_cache(root,'sec_filings',now)or{}).get(_u)or{}).get(_K18)or{}).items()if _Q(r,dict)and r.get('u')and(0<=(now.date()-date.fromisoformat(r['u'])).days<=RECORD_MAX_AGE_DAYS)}
def atm_reason(atm,market_cap):
 import global_universe as t09a;p=atm.get('p')
 if not(p and p[2]or atm.get('q')):
  return None
 d=t09a.dilution_flags([{_I:True,'capacity_usd':p[3]if p and p[2]else None}],market_cap,None);b=next((f for f in d[_az]if f.startswith('ATM')),None);return[b,d['atm_pct_of_market_cap']]if b else None
_from_records=lambda key:lambda root,now:{sym:r[key]for sym,r in filing_records(root,now).items()if r.get(key)}
def radar_heat(root,now):
 f=((offslot.load_fresh_cache(root,'news_radar',now)or{}).get(_u)or{}).get('heat')or[]
 if not f:
  return{}
 b={}
 for e in offslot.parse_sec_universe((offslot.companyfacts_cache_dir(root)/_bX).read_bytes()):
  if e.get('tickers'):
   b.setdefault(int(e[_K]),str(e['tickers'][0]).upper())
 g={}
 for r in f:
  try:
   sym=b.get(int(r.get(_K,-1)));d=str(r.get('last_seen')or '')[:10]
   if sym and r.get('gate_ok')is True and re.fullmatch('\\d{4}-\\d{2}-\\d{2}',d)and(0<=(now.date()-date.fromisoformat(d)).days<=HEAT_MAX_AGE.days):
    g[sym]=[d,int(r['mentions']),int(r['n_sources']),1 if r.get('eight_k')else 0]
  except(AttributeError,KeyError,TypeError,ValueError):
   pass
 return g
_filing_sources=lambda:[('ma',_from_records('ma')),(_I,_from_records(_I)),('on',_from_records('on')),('k8',_from_records('k8')),('hm',radar_heat)]
def deep_cards(root,now,tickers,market_caps=None,option_bodies=None,hv=None):
 b=[('ly',layers),('f13',f13),('ev',events),('ca',actions),*_filing_sources(),('op',lambda r,n:options(r,option_bodies,tickers,hv)if option_bodies else{})];f={k:_try(lambda fn=fn:fn(root,now),dict)for k,fn in b};g={}
 for raw in tickers:
  t=raw.upper();dc={k:f[k][t]for k,_ in b if f.get(k,{}).get(t)}
  if not dc:
   continue
  if dc.get(_I)and(e:=_try(lambda d=dc[_I]:atm_reason(d,(market_caps or{}).get(t)))):
   dc={**dc,_I:{**dc[_I],'ab':e}}
  g[t]=dc
 return g
def badges(dc):
 d=dc or{};b=d.get(_I)or{};return[c for c,on in(('13F',bool(d.get('f13'))),('ATM',bool((b.get('p')or[0,0,0])[2]or b.get('q'))),('MA',bool(d.get('ma')or d.get('ca'))),('ORD',bool(d.get('on'))))if on]
KEEP,CONFIG=(5,SCRATCH/_bI);COMPONENTS=tuple(((k,l,tuple(p),ck,pk)for k,l,p,ck,pk in _CAT['rot_components']));_short=lambda name:str(name).split(' (')[0][:40];_hist_num=lambda v:float(v)if _Q(v,(int,float))and(not _Q(v,bool))else None
_fmt=lambda key,raw:'無資料'if raw is None else f'{raw:+.1f}pp'if key=='inv'else f'{raw:+.1f}%';_formula=lambda:_try(lambda:_rj(CONFIG).get('strength_formula')or{})
def _entry(row,formula):
 e={}
 for key,_,path,d,b in COMPONENTS:
  f=_hist_num(functools.reduce(lambda cur,step:cur.get(step)if _Q(cur,dict)else None,path,row));g=formula.get(d);e[key]=[f,None if g is None else min(max(f or 0.0,0.0),g)*(formula.get(b,1.0)if b else-1.0)]
 return{'s':_hist_num(row.get('strength')),'c':e}
def _why(before,after,qualified=True,unpriced=None):
 if not qualified:
  return _SU['why_unqual']
 if not _Q(after,dict)or not _Q(before,dict):
  return _SU['why_first']if _Q(after,dict)else _SU['why_nodata']
 d=[(abs(a[1]-b[1]),key,label,b[0],a[0])for key,label,*_ in COMPONENTS if _Q((b:=(before.get('c')or{}).get(key)),list)and _Q((a:=(after.get('c')or{}).get(key)),list)and(len(b)==len(a)==2)and(b[1]is not None)and(a[1]is not None)and(abs(a[1]-b[1])>1e-09)]
 if not d:
  return unpriced or _SU['why_same']
 _,key,label,rb,ra=max(d,key=lambda m:m[0]);return f'最大變動：{label} {_fmt(key,rb)}→{_fmt(key,ra)}'
def advance(prev,top5,industries,day,qualified=None):
 u,n,g=([t['id']for t in top5],{t['id']:_short(t[_aA])for t in top5},_formula());e=None if g else _SU['unpriced_err']if g is None else _SU['unpriced_nof'];q={str(r.get(_W)):_entry(r,g or{})for r in industries if _Q(r,dict)}
 if not(_Q(prev,dict)and prev.get('v')==1 and _Q(prev.get('ids'),list)and _Q(prev.get(_ab),list)):
  return{'v':1,_ay:day,'ids':u,_O:n,'figs':q,_ab:[]}
 b=list(prev[_ab])
 if u!=prev['ids']:
  j,d,f=(prev['ids'],prev.get(_O)or{},prev.get('figs')or{});h,o=([i for i in u if i not in j],[i for i in j if i not in u]);ev={'d':day,'in':[[i,n[i],_why(f.get(i),q.get(i),unpriced=e)]for i in h],'out':[[i,str(d.get(i,i)),_why(f.get(i),q.get(i),qualified is None or i in qualified,e)]for i in o]}
  if not h and(not o):
   ev['mv']=[[i,n[i],j.index(i)+1,u.index(i)+1]for i in u if j.index(i)!=u.index(i)]
  b.insert(0,ev)
 return{'v':1,_ay:prev.get(_ay)or day,'ids':u,_O:{**(prev.get(_O)or{}),**n},'figs':q,_ab:b[:KEEP]}
block=lambda state:None if not state else{'v':1,_ay:state[_ay],_ab:state[_ab]}
def update(path,top5,industries,day,qualified=None):
 def _do():
  b=cp.safe_read_json(path)
  if not top5:
   return block(b)if _Q(b,dict)and b.get('v')==1 else None
  state=advance(b,top5,industries,day,qualified);cp.atomic_write_bytes(path,json.dumps(state,ensure_ascii=False).encode(_j),fsync_dir=False);return block(state)
 return _try(_do)
TICKER_MAP=SCRATCH/_a3;SUFFIX_MARKET={s[1:]:m[_al]for s,m in markets_registry().items()if s};ALIAS,NUM_ALIAS=(re.compile('^[A-Z][A-Z0-9.-]{0,14}$'),re.compile('^(?:\\d{4}|\\d{6})$'));_market=lambda symbol:SUFFIX_MARKET.get(symbol.rsplit('.',1)[1])if '.'in symbol else None
def _identity_rows(identity):
 e={}
 for b in((identity or{}).get('symbol_shards')or{}).values():
  for d in b.get(_x,[]):
   e.setdefault((str(d[0]).upper(),str(d[2])),d)
 return e
def build(universe,identity=None,ticker_map=None,*,extra_symbols=None,numeric_aliases=False):
 d=ticker_map if ticker_map is not None else _try(lambda:_rj(TICKER_MAP),dict,(OSError,ValueError));b,n,e,h=(_identity_rows(identity),{str(t).upper()for t in universe},{},{})
 for g in('cashtags',_O):
  for key,w in(d.get(g)or{}).items():
   symbol=str(w[_c]).upper();e.setdefault(symbol,{'n':w.get(_aA),'x':w.get(_bs),'c':w.get(_z),_J:'REVIEWED'});x=str(key).upper().replace(' ','')
   if ALIAS.match(x)and x not in n:
    h.setdefault(symbol,set()).add(x)
 for symbol in n:
  if _market(symbol)is not None:
   e.setdefault(symbol,{'n':None,'x':None,'c':None,_J:_bu})
 for f in extra_symbols or():
  symbol=str(f or '').strip().upper()
  if symbol and _market(symbol)is not None and(symbol not in e)and(len(e)<195):
   e[symbol]={'n':None,'x':None,'c':None,_J:'POOL'}
 y=[]
 for symbol,w in sorted(e.items()):
  i=_market(symbol)
  if i is None:
   continue
  j=symbol.rsplit('.',1)[0]
  if(q:=b.get((j,i))):
   w={'n':(q[9][0]if len(q)>9 and q[9]else pub.build_zh_names.tw_zh(q)if q[2]=='TAIWAN'else str(q[4]or '').translate(pub.build_zh_names.S2T)if q[2]in('CHINA_SHANGHAI','CHINA_SHENZHEN')else q[4]),'x':q[1],'c':q[7],_J:'ID_SHARD'if w[_J]==_bu else 'POOL+ID_SHARD'if w[_J]=='POOL'else _b4}
  u=j.upper();o=h.get(symbol,set())|({u}if ALIAS.match(u)and u not in n else set())|({u}if numeric_aliases and NUM_ALIAS.match(u)and(not(len(u)==4 and 1900<=int(u)<=2100))and(u not in n)else set());y.append({'s':symbol,'a':sorted(o-{symbol}),'n':str(w['n']or symbol)[:40],'x':str(w['x']or '?')[:24],'c':str(w['c']or '?')[:4],'k':i,'i':None,'cv':int(symbol in n),_J:w[_J]})
 return{'v':1,_x:y[:195]}
RECEIPT,SCHEMA,OUTCOME,_R4=(Path('config/serenity-r5-receipt-v1.json'),'serenity-r5-receipt-v1','EXC12M','serenity-r4-receipt-v1');_r5_num=lambda v:_Q(v,(int,float))and(not _Q(v,bool))and math.isfinite(v)
def oos_from_receipt(receipt):
 if receipt.get(_G)not in(SCHEMA,_R4)or not _Q(receipt.get('kept'),list)or(not receipt['kept']):
  return None
 d=(receipt.get('backtest')or{}).get('rules')or{};e=[]
 for g in receipt['kept']:
  b=d.get(g)
  if not _Q(b,dict)or not(receipt[_G]==_R4 or(b.get('verdict')=='KEPT'and b.get('expect')=='higher')):
   continue
  f=(((b.get('outcomes')or{}).get(OUTCOME)or{}).get('PRIMARY')or{}).get('test')or((b.get('treatments')or{}).get('EXCLUDE_TERMINAL')or{}).get('test')or{};q=f.get('quarters_with_spread')
  if f.get('enough')is True and _r5_num(f.get(_cm))and _Q(q,int)and(not _Q(q,bool))and(q>=1):
   e.append((float(f[_cm]),q))
 if not e:
  return None
 h=sum((s for s,_ in e))/len(e)*100;return[round(h,1),min((q for _,q in e))]if abs(h)<10000 else None
display=lambda root,receipt=None:_try(lambda:{'oos':oos}if _Q((doc:=(receipt if receipt is not None else _rj(p if(p:=(Path(root)/RECEIPT)).is_file()else Path(root)/'config'/f'{_R4}.json'))),dict)and(oos:=oos_from_receipt(doc))else None);blocks347=blocks349=sys.modules[__name__];S=_REPO
C,RUN,U_OUT=(S,S/'data/v342-sec-core/run-data',S/_bQ)
def read(path):
 p=path.resolve();cp.req(p==S or S in p.parents,'INPUT_OUTSIDE_INSTALLED_RUNTIME',RuntimeError);return json.loads(p.read_text(encoding=_j))
U_sha,canon=(lambda p:cp.sha256_hex(p.read_bytes()),lambda v:cp.canon_bytes(v,ensure_ascii=False,allow_nan=False).decode(_j))
def U_main():
 sys.path.insert(0,str(S/'scripts'));H=cp.layers_doc(S)[_bB];w,u,y=(read(RUN/'identity.json'),read(RUN/'eligible.json'),read(RUN/_a9));E=w.get('originals_snapshot');o=sorted(set(E))if _Q(E,list)and E and all((_Q(x,str)for x in E))else sorted({x[_c]for l in H for x in l[_bo]});N,q,A=(len(o),{x[_i]:x for x in w['selected']},{x[_i]:x for x in u[_aw]});assert 20<=N<=80 and 20<=len(q)<=N and(20<=len(A)<=len(q))and(set(A)<=set(q)<=set(o))and(len(y[_P])==20);z=[]
 for t in o:
  st=_a6 if t in A else 'SEC_IDENTITY_NO_BOUND_ANNUAL_FACTS'if t in q else 'SEC_US_LISTING_IDENTITY_UNVERIFIED';row={_i:t,'state':st,'research_layer_only':True,'quote_state':_br,_aV:None,'sec_us_listing_identity_established':t in q}
  if t in q:
   row[_bs]=q[t][_bs]
  if t in A:
   a=A[t];assert a[_a4]is True and a[_bU]is True;row.update({k:a[k]for k in(_ai,_bc,_bh,_bb,_v,_y)},accession_crosschecked=True,both_revenue_operands_sec_bound=True)
  z.append(row)
 j=[]
 for i,r in enumerate(y[_P],1):
  assert r['rank']==i and r[_i]in A and(r[_aL]==_br)and(r[_cv]is None)and(r[_cw]is None);assert r[_bZ]is True and r['original_score_parts']['renorm_denominator']==75 and(r[_a4]is True)and(r[_bU]is True);j.append({'rank':i,_i:r[_i],_R:r[_R],_aG:r[_aG],_ai:r[_ai],_bc:r[_bc],'annual_revenue_usd':r['revenue_usd'],'prior_annual_revenue_usd':r['prior_revenue_usd'],_v:r[_v],_y:r[_y],_bh:r[_bh],_bb:r[_bb],_a4:True,_bZ:True,'no_quote_method':'B34_SEC_ONLY_EXPLICIT_NO_QUOTE_V1',_aL:_br,_cv:None,_cw:None,'market_cap':None,'long_term_return':None})
 B={st:sum((x['state']==st for x in z))for st in _SU['u_states']};assert sum(B.values())==N and B[_a6]==len(A)and(len({x[_i]for x in j})==20);e,g=(max((x[_v]for x in A.values())),max((x[_y]for x in A.values())));n,b,d=(w[_aK],u[_aK],100000);f={t:row[_T]for t,row in sorted(A.items())if _Q(row.get(_T),dict)};D=u.get(_aF)
 if(RUN/_b1).is_file():
  try:
   F=read(RUN/_b1)
   if D is None and _Q(F.get(_aF),dict):
    D=F[_aF]
   for t,qb in sorted((F.get('sec_only_quarterly')or{}).items()):
    if t not in f and _Q(qb,dict)and(qb.get(_n)=='OK')and _Q(qb.get(_T),dict):
     f[t]=qb[_T]
  except(OSError,ValueError,KeyError,TypeError):
   pass
 report={**_SU['u_rep'],_k:y['computed_at'],'source_report_sha256':U_sha(RUN/_a9),'coverage':{**_SU['u_cov'],'frozen_industry_layer_count':len(H),'screened_symbol_count':N,'sec_listing_identity_count':len(q),'annual_two_period_sec_bound_count':len(A),'sec_identity_without_bound_annual_count':len(q)-len(A),'unverified_sec_listing_identity_count':N-len(q),'typed_status_count':N,'sec_identity_retrieved_at':n,'sec_annual_retrieved_at':b,'latest_annual_filed_at':e,'latest_annual_period_end':g},_l:z,_P:j,_K18:j}
 if _Q(D,dict):
  report[_aF]=D
 for h in[f,{r[_i]:f[r[_i]]for r in j if r[_i]in f}]if f else():
  G={**report,_T:h}
  if len(canon(G).encode(_j))<=d:
   report=G;break
 U_OUT.mkdir(parents=True,exist_ok=True);path=U_OUT/_bO;path.write_text(canon(report)+'\n',encoding=_j);(U_OUT/'b36-sec-universe.json').write_text(canon({**_SU['b36_head'],'original_layers':len(H),'screened_total':N,'sec_matched':len(q),'sec_annual_bound':len(A),'not_annual_bound':len(q)-len(A),'not_verified_sec_identity':N-len(q),'ranked':20,'SEC_identity_retrieved_at':n,'SEC_annual_retrieved_at':b,'latest_filed':e,'latest_period_end':g,'source_input_digest':U_sha(RUN/_a9),'output_sha256':U_sha(path)})+'\n',encoding=_j);print(json.dumps({_G:'R1_SEC_COHORT','screened':N,'sec_listing':len(q),'annual_bound':len(A),'ranked':len(j),'options':'UNCHANGED_OUT_OF_SCOPE'}))
if __name__=='__main__':
 U_main();main()
