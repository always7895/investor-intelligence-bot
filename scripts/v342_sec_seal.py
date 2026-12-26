#!/usr/bin/env python3
_Q=isinstance
_c,_i,_j,_k,_l,_n,_u,_v,_x,_y,_z,_A,_B,_E,_G,_I,_J,_K,_L,_M,_N,_O,_P,_R,_S,_T,_V,_W,_aa,_ab,_ac,_ad,_af,_ag,_ah,_ai,_aj,_ak,_al,_am,_an,_ao,_aq,_ar,_as,_at,_av,_aw,_ay,_az,_aA,_aB,_aC,_aD,_aE,_aG,_aH,_aI,_aK,_aL,_aM,_aO,_aP,_aQ,_aR,_aS,_aU,_aV,_aW,_aX,_aY,_a0,_a2,_a3,_a4,_a5,_a6,_a7,_a8,_a9,_bb,_bc,_bd,_be,_bf,_bg,_bh,_bi,_bj,_bk,_bl,_bm,_bn,_bo,_bp,_br,_bs,_bu,_bv,_bw,_by,_bz,_bB,_bC,_bD,_bE,_bF,_bG,_bI,_bK,_bL,_bN,_bO,_bP,_bQ,_bR,_bS,_bT,_bU,_bV,_bW,_bX,_bY,_bZ,_b0,_b1,_b2,_b3,_b4,_b6,_b7,_b8,_b9,_ca,_cb,_cc,_cd,_ce,_cf,_cg,_ch,_cj,_ck,_cl,_cn,_cp,_cq,_cr,_cv,_cw,_cz,_cA,_cB,_cC,_cD,_cE,_K14,_K18='symbol','ticker','utf-8','generated_at','universe','status','payload','filed','rows','period_end','currency','asof','yoy','orders','schema','atm','src','cik','equity_capture','global_top20','metrics','names','ranks','score','kind','revenue_trend_basis','serenity_audit','industry_id','archetype','events','amount','USD','val','contract_liability','lead_confidence','revenue_yoy','thesis_type','symbols','market','end','fx_usd_per_unit','discovery_radar','return_reasons','unavailable','quarter_end','industry','members','items','since','flags','name','NONE','config/option-adr-map-v1.json','data/cache/active_pool.json','%Y-%m-%dT%H:%M:%SZ','original_layer','outlier_jumps','target_symbol','retrieved_at','price_state','source_url','positions','period','filing','action','ret_6m','label','price','capex','facts','mode','data/cache/identity_shards_latest.json','data/cache/sec_universe/latest.json','config/serenity-ticker-map-v1.json','both_revenue_operands_sec_bound','open_interest_contracts','SEC_10K_TWO_YEAR_BOUND','bottleneck_watchlist','nonsec_fundamentals','top20-sec-core.json','source_acquired_at','net_income_margin','BOTTLENECK_THESIS','volume_contracts','v213:options:v2','STALE_QUARTER','source_sha256','usd_per_unit','attribution','suggestions','trade_date','industries','risk_flags','capturers','FLAG_OFF','NO_QUOTE','exchange','UNIVERSE','listings','monthly','cagr_2y','run_id','layers','ind_en','weekly','strike','EUROPE','data/cache/leopold_13f_t10_latest.json','config/industry-rotation-v1.json','config/corporate-actions-v1.json','data/cache/prices/latest.json','COLD_START_FILINGS_UNSCREENED','v342-sec-growth-report.json','HARDWARE_SUPPLY_BOTTLENECK','data/v342-sec-core/output','GROSS_MARGIN_CONTRACTING','[A-Z0-9][A-Z0-9.-]{0,14}','config/denylist-v1.json','accession_crosschecked','v213:activation-claim','FUNDAMENTAL_SCREENED','company_tickers.json','single_stock_options','no_quote_branch_v1','SUBINDUSTRY_MAPPED','fundamentals.json','disclosure_regime','shares_change_pct','REVIEWED+ID_SHARD','EXPANSION_THESIS','value_before_usd','global_coverage','call_before_usd','value_after_usd','transaction_id','lead_telemetry','layer_evidence','refresh_status','call_after_usd','CACHE_MISSING','config_sha256','v213:options','numbers_asof','published_on','option_type','buyback_ttm','wait_reason','benchmarks','last_price','quote_date','shares_yoy','供應鏈上游轉弱須留意',' 、；;｜|：:,','供應鏈領先訊號正向','毛利與應收須檢視','供給瓶頸','gross_margin','records'
_D,_F,_H='PRICE_HISTORY_UNDER_2Y','history_start','TAIEX_ELEC'
import sys as _sys_p,pathlib as _pl_p,math;_sd_p=str(_pl_p.Path(__file__).resolve().parent);_sd_p in _sys_p.path or _sys_p.path.insert(0,_sd_p);import functools,json,re,sys,time;from datetime import date,datetime,timedelta,timezone;from pathlib import Path;from core_primitives import finite_float,markets_registry,parse_utc_iso,pos_float,sha256_hex as sha
import build_price_shards as yts,card_extras,company_news,core_primitives as cp,publish_sealed_snapshot as pub,v342_cadence as cadence,v345_collect as offslot;vm_builder,_req=pub,cp.req;_REPO=Path(__file__).resolve().parents[1];SCRATCH=_REPO;OUT=SCRATCH/_bQ
D0,D1=date.fromisoformat,cp.parse_iso_day
OPTIONS_FILE=SCRATCH/'data/v342-options/market_quotes_options.json';PRICE_CACHE_FILE,MACRO_BODY_MAX_BYTES=SCRATCH/_bL,180000
OPTION_BLOB_MAX_BYTES,OPTION_COVERAGE_MAX_BYTES,OPTION_SHARD_KEYS=300000,100000,(_bf,'v213:options:v2:s1');TAIFEX_KEY,TAIFEX_MAX_AGE_DAYS,TAIFEX_BLOB_MAX_BYTES,TAIFEX_EXPIRIES,TAIFEX_STRIKES='v213:taifex-eod:v1',12,60000,2,3;jd,_rj,_try=cp.compact_json,cp.rjson,cp.try_do
_JC={};_ORIG_CP_LOAD=cp.load
def _rjc(p):
 q=Path(p);s=q.stat()
 if s.st_size<65536 or s.st_mtime_ns>=time.time_ns()-2_000_000_000:return cp.rjson(q)
 k=(str(q.resolve()),s.st_mtime_ns,s.st_size)
 if k not in _JC:
  if len(_JC)>128:_JC.clear()
  _JC[k]=cp.rjson(q)
 return _JC[k]
def _pool(root=None):
 r=Path(root or SCRATCH)
 return cp.load(r)if cp.load is not _ORIG_CP_LOAD else _try(lambda:_rjc(p)if(p:=r/_aD).is_file()else None)
_CAT=_rj(_REPO/'config/bottleneck-search-catalog-v1.json');_SU=_CAT['seal_ui'];_safe=lambda default=None:lambda fn:functools.wraps(fn)(lambda*a,**kw:_try(lambda:fn(*a,**kw),default));_ev_day=lambda report:D0(str(report[_k])[:10])if report.get(_k)else date.today()
def _interleave_by_suffix(symbols):
 e,d={},_SU['suf_map']
 for raw in symbols:
  s=str(raw or'').strip().upper()
  if'.'in s:f='.'+s.rsplit('.',1)[1];e.setdefault(d.get(f,f),[]).append(s)
 return[b[i]for i in range(max((len(v)for v in e.values()),default=0))for b in e.values()if i<len(b)]
radar_symbols=lambda:_try(lambda:[str(r[_c]).upper()for r in(_pool()or{}).get(_ao)or()if _Q(r,dict)and r.get(_c)],list,(OSError,ValueError,KeyError,TypeError,AttributeError))
global_top20_symbols=lambda:_try(lambda:[str(r[_c]).upper()for r in(_pool()or{}).get(_M)or()if _Q(r,dict)and r.get(_c)],list,(OSError,ValueError,KeyError,TypeError,AttributeError))
def option_priority(report,keys):
 # both Top20 lists (with the US ADR of a foreign member) first; `keys` already come curated names first, then the largest US companies
 f={r[_i].upper():i for i,r in enumerate(report[_P])};b=_try(lambda:{str(k).upper():str(v['adr']).upper()for k,v in _rjc(SCRATCH/_aC)[_bv].items()},dict,(OSError,ValueError,KeyError,TypeError,AttributeError))
 for sym in global_top20_symbols():
  for s in sym,b.get(sym):
   if s:f.setdefault(s,len(f))
 return sorted(keys,key=lambda k:f.get(str(k).upper(),len(f)))
@_safe(dict)
def option_lazy(report,now):
 doc=_rj(OPTIONS_FILE)
 if not pub.fresh_observations(doc,now)or not(m:=pub.market_options(doc,now)):return{}
 f={k:jd({k:v})[1:-1]for k,v in m.items()}
 o,h,lazy=jd({_G:'v213-options-v2',_k:doc[_k]})[:-1]+',','}',{};u=sorted(option_priority(report,f),key=lambda k:all(not _Q(m[k].get(p),dict)or _ar in m[k].get(p)for p in(_bD,_bw)))
 for sk in OPTION_SHARD_KEYS:
  j,e=0,len((o+'"options":{}'+h).encode())-1
  while j<len(u)and e+len(f[u[j]].encode())+1<=OPTION_BLOB_MAX_BYTES:e+=len(f[u[j]].encode())+1;j+=1
  if not j:break
  lazy[sk],u=o+'"options":{'+','.join(f[k]for k in u[:j])+'}'+h,u[j:]
 if _bf not in lazy:return{}
 lazy.update(pub.lazy_options_coverage_body(lazy[_bf],now,tuple(lazy[k]for k in OPTION_SHARD_KEYS[1:]if k in lazy),prevalidated=True));w=lazy.get('v213:options-coverage:v1');return{}if w is None or len(w.encode())>OPTION_COVERAGE_MAX_BYTES or any(len(b.encode())>OPTION_BLOB_MAX_BYTES for b in lazy.values())else lazy
@_safe(dict)
def hv_blocks(report,prices,bars_cache=None,tickers=None):
 own=[str(r[_i]).upper()for r in report[_l]];o=pub.hv_blocks(SCRATCH,prices,list(dict.fromkeys([*own,*(str(t).upper()for t in tickers or())])),bars_cache=bars_cache)
 for s,p in newest_closes([s for s in o if s not in own],bars_cache or{},_ev_day(report)).items():o[s].update(p=p[0],c=p[1])
 return o
@_safe(dict)
def newest_closes(syms,bars,day):
 # {symbol:[close,currency,day]} where the daily closes are newer than the bar file: those files take turns, foreign ones are up to weeks old
 import global_universe as gu;c=gu.open_runtime_store(SCRATCH)
 if c is None:return{}
 try:return{s:[float(f'{v*f[1]:.6g}'),f[0],r[0][0]]for s in syms if(r:=gu.prices_asof(c,s,str(day),limit=1))and r[0][0].replace('-','')>str((bars.get(s)or[[0]])[-1][0]).replace('-','')and(v:=pos_float(r[0][1]))and(f:=pub.quote_currency(s,r[0][4]))}
 finally:gu.close_safely(c)
@_safe()
def price_doc(now,path=None):
 import public_options_provider_gate as pg;td,b=now.astimezone(timezone.utc).date(),Path(path)if path is not None else PRICE_CACHE_FILE if SCRATCH==_REPO else SCRATCH/_bL
 if not(pg.price_provider_admitted(yts.PROVIDER_ID,SCRATCH if(SCRATCH/'config/public-prices-provider-candidates.json').is_file()else _REPO,today=td)and b.is_file()):return None
 doc=_rj(b)
 if not _Q(doc,dict)or not _Q(syms:=doc.get(_ak),dict):return doc
 bd,lin=SCRATCH/'data/cache/universe_prices/bars',_try(lambda:yts.load(SCRATCH/'config/listing-lineage-v1.json'),dict);qset={str((x.get(_c)if _Q(x,dict)else x)or'').upper()for x in doc.get('quarantined')or()};n_sh=[s for s,r in syms.items()if _Q(r,dict)and r.get(_aL)=='QUOTED'and r.get(_aH)and r.get(_by)is None];miss=[s for s in(cp.price_target_symbols(SCRATCH)if path is None else())if s not in syms and s.upper()not in qset];shm=_try(lambda:yts._C(list(dict.fromkeys([*n_sh,*miss])),a=SCRATCH/'data/cache/v21/company_tickers_exchange.json',root=SCRATCH,today=td),dict)if n_sh or miss else{}
 def _bt(sym):
  if bd.is_dir()and(rb:=yts.load_bars(bd,sym)):return[(yts._b5(r[0]),float(r[2]if len(r)>2 and r[2]else r[1]),float(r[1]))for r in rb if _Q(r,list)and len(r)>=2 and r[1]>0]
  if not(SCRATCH/'data/cache/global_pit.sqlite').is_file():return[]
  import global_universe as gp;c=gp.open_runtime_store(SCRATCH)
  if c is None:return[]
  try:return[(d,float(r[2]or r[1]),float(r[1]))for r in gp.prices_asof(c,sym,td.isoformat(),limit=800)if(d:=D1(r[0]))is not None and pos_float(r[1])]
  finally:gp.close_safely(c)
 bm=doc.get(_cr)if _Q(doc.get(_cr),dict)else{}
 for s in n_sh:
  r,pb=syms[s],_bt(s);ok,cj,_=yts.adjudicate_price_jumps(SCRATCH,s,pb,{},r.get(_aH)or(),shm.get(s.upper()))if pb else(False,[],'NO_BARS')
  if ok and pb:
   rr={k:v for k,v in(r.get(_aq)or{}).items()if k!=_by};r={**{k:v for k,v in r.items()if k!=_aq},**yts.mask_jump_windows(yts._a(pb,h=lin.get(s)),cj,shares_continuous=True),_aH:cj,**({_aq:rr}if rr else{})}
   for rk,bk in('relative_qqq_6m','QQQ'),('relative_soxx_6m','SOXX'):br=bm.get(bk)if _Q(bm.get(bk),dict)else{};r[rk]=round(r[_aS]-br[_aS],6)if r.get(_aS)is not None and br.get(_aS)is not None else r.get(rk)
   syms[s]=r
  elif(d1:=D1(r.get(_A)))and(d0:=D1(r.get(_F)))and(d1-d0).days>=725:rr=dict(r.get(_aq)or{});rr.setdefault(_by,'DISTRIBUTION_IN_WINDOW');syms[s]={**r,_aq:rr}
 if miss:
  import global_universe as gu
  fxr=(doc.get('fx')or{}).get('rates')or{}if _Q(doc.get('fx'),dict)else{};adrs=_try(lambda:yts.load_adr_map(SCRATCH/_aC),dict);nm=gu.cache_doc(SCRATCH,'cache/universe_prices/latest.json').get(_O)or{}
  for s in miss:
   pb=_bt(s)
   if not pb or(td-pb[len(pb)-1][0]).days>7:continue
   mk,cc=yts.symbol_market_currency(s);cc=yts.normalize_quote_currency(cc);_,jm,_=yts.assess_outliers(pb,{});ok,jm,_=yts.adjudicate_price_jumps(SCRATCH,s,pb,{},jm,shm.get(s.upper()))if jm else(False,[],'NO_JUMPS');fm=yts.mask_jump_windows(yts._a(pb,h=lin.get(s)),jm,shares_continuous=ok)if jm else yts._a(pb,h=lin.get(s))
   if fm.get(_A)is None or fm.get(_aV)is None:continue
   fe=fxr.get(yts.SUBUNIT_CCY.get(cc,cc));fu=(round(fe[_bi]*.01,10)if cc in yts.SUBUNIT_CCY else fe[_bi])if _Q(fe,dict)and pos_float(fe.get(_bi))else 1. if cc==_ad else None;ao=adrs.get(s);hv=yts._a1([a for _,a,_ in pb],252,21);syms[s]={_c:s,_al:mk,_z:cc,_aL:'QUOTED',_n:'OK','source':yts._q,_aM:f'https://finance.yahoo.com/quote/{s}',_aK:str(doc.get(_k)or cp.utc_iso(now)),'bar_count':len(pb),'missing_bars':0,'splits':[],**({_aH:jm}if jm else{}),**({'hv30':hv}if hv is not None else{}),**fm,_an:fu,'closes_w':[[d.isoformat(),round(a,4)]for d,a,_ in pb[::-1][:5*156:5][::-1]],'fx_source':fe.get('source')if _Q(fe,dict)else None,'price_usd':round(fm[_aV]*fu,6)if fu is not None else None,**yts.compute_market_cap(fm[_aV],fu,shm.get(s.upper()),adr_ratio=ao['ratio']if ao else None,splits=_try(lambda:{yts._b5(d):{'numerator':n,'denominator':m}for d,n,m in nm[s.upper()]['sp']},dict),asof=fm[_A]),**({'adr_underlying':ao['listing'],'adr_name_zh':ao.get('name_zh')}if ao else{})}
 return doc
without_options=lambda lazy:{k:v for k,v in lazy.items()if not k.startswith(_cj)}
def worker_lazy_key_ok(key,root=SCRATCH):m=_try(lambda:re.search('SNAPSHOT_LAZY_KEY_RE = /(.+?)/;',(Path(root)/'cloud/src/v213/snapshot-seal.ts').read_text(_j)),None,(OSError,UnicodeError));return bool(m and _try(lambda:re.fullmatch(m.group(1),key),None,re.error))
# nth Wed (W) or Fri (F); bare month = W3
def _wk(x):x+='W3';d=date(int(x[:4]),int(x[4:6]),1);return d+timedelta((2+2*(x[6]=='F')-d.weekday())%7+7*int(x[7])-7)
def _tx_exp(e,day=date.min):
 # nearest weekly and monthly expiring after `day` (last day whose 13:30 Taipei = 05:30Z expiry has passed); else the nearest two
 a=sorted((x for x in e if re.fullmatch('\\d{4}(0[1-9]|1[0-2])([WF][1-5])?',x)and _wk(x)>day),key=_wk);w,m=[x for x in a if x[6:]],[x for x in a if not x[6:]];return sorted([w[0],m[0]],key=_wk)if w and m else(a or sorted(e))[:TAIFEX_EXPIRIES]
def _tx_flow(root,doc,t):
 o={};ss=[doc if _Q(doc,dict)else{}]
 for p in(root/'data/cache/taifex-pcr-inst-latest.json',root/'data/cache/taifex_pcr_inst_latest.json',root.parent/'local-observations/taifex/taifex-pcr-inst-latest.json'):
  if p.is_file()and _Q(x:=_try(lambda p=p:_rjc(p)),dict):ss.append(x)
 for s in ss:
  if'pcr'not in o and(v:=finite_float(s.get('pcr')if s.get('pcr')is not None else s.get('put_call_ratio')))is not None and 0<v<100 and((sd:=D1(str(s.get(_bl)or s.get('date')or'')))is None or 0<=(t-sd).days<=TAIFEX_MAX_AGE_DAYS):o['pcr']=round(v,4)
  if'inst'not in o and _Q(ins:=s.get('inst'),dict)and(sd:=D1(d0:=str(ins.get('d')or s.get(_bl)or'')))is not None and 0<=(t-sd).days<=TAIFEX_MAX_AGE_DAYS:
   vs=[finite_float(ins.get(k))for k in('f_net','f_call','f_put')]
   if all(v is not None for v in vs):o['inst']={'d':d0,'f_net':int(vs[0]),'f_call':int(vs[1]),'f_put':int(vs[2])}
 return o
@_safe(dict)
def taifex_eod_lazy(root,now):
 if not cadence.v346_flag('V600_SEAL_TAIFEX_EOD'):return{}
 root=Path(root);g=sorted((p for p in(root.parent/'local-observations/taifex/taifex-options-eod-latest.json',root/'data/cache/taifex-options-eod-latest.json')if p.is_file()),key=lambda p:-p.stat().st_mtime)
 if not worker_lazy_key_ok(TAIFEX_KEY,root):return{}
 t=now.date();raw_doc=None
 for p in g:
  raw_doc=_try(lambda p=p:_rjc(p))
  d=[r for r in(raw_doc.get(_aw)if _Q(raw_doc,dict)else None)or()if _Q(r,dict)and str(r.get(_bl)or'')<=str(t)and r.get('trading_session')=='REGULAR'and r.get(_cn)in('call','put')and finite_float(r.get(_bE))is not None];i=max((str(r.get(_bl)or'')for r in d),default='')
  if(y:=D1(i))and(t-y).days<=TAIFEX_MAX_AGE_DAYS:break
 else:return{}
 m={str(c):k if str(k).upper().endswith(('.TW','.TWO'))else f'{k}.TW'for k,c in{**(_rjc(root/'config/taifex-stock-option-underlyings-v1.json').get(_bY)or{}),**(_try(lambda:_rjc(root/'data/cache/taifex_underlyings_latest.json').get(_bY),None)or{})}.items()};b={'TXO':'TAIEX','TEO':_H,'TFO':'TAIEX_FIN','TGO':'GOLD',**m};pf={c[:2]:y for c,y in m.items()if len(c)==3 and c[2]=='O'};by,G={},{}
 for r in d:
  sym=b.get(cc:=str(r.get('contract_code')))or len(cc)==3 and pf.get(cc[:2])
  if r.get(_bl)==i and sym:G.setdefault(sym,{}).setdefault(cc,[]).append(r)
 # adjusted contracts (e.g. CDA) carry a different multiplier: use them only when the standard contract is absent, never mixed
 ct={s:min(x,key=lambda c:(c not in b,c))for s,x in G.items()}
 for s,c in ct.items():
  for r in G[s][c]:by.setdefault(s,{}).setdefault(str(r.get('contract_month_week')),[]).append(r)
 import earnings_dates;ed=_try(lambda:earnings_dates.fields(root,now),dict);flow=_tx_flow(root,raw_doc,t)
 n=lambda v:int(finite_float(v,allow_str=True)or 0);f=lambda r:[r[_bE],r.get('settlement_price'),n(r.get(_a5)),n(r.get(_be))];j=lambda rows,side:[f(r)for r in sorted((r for r in[r for r in rows if n(r.get(_a5))]or rows if r[_cn]==side),key=lambda r:(-n(r.get(_a5)),-n(r.get(_be)),r[_bE]))[:TAIFEX_STRIKES]];h=next((r[_bj]for r in d if _Q(r.get(_bj),dict)),{});E=lambda ks:jd({_G:'v213-taifex-eod-v1',_bl:i,_k:i+'T08:00:00Z','feed_type':'END_OF_DAY','session':'REGULAR','executable_quote':False,_bj:{k:h.get(k)for k in('provider','dataset','dataset_url','license','license_url','notice')},**flow,_ak:{sym:{'contract':ct[sym],**({'ed':[*ed[sym].values()]}if sym in ed else{}),'expiries':[{'e':mw,'oi':[sum(n(r.get(_a5))for r in exp[mw]if r[_cn]==s)for s in('call','put')],'c':j(exp[mw],'call'),'p':j(exp[mw],'put')}for mw in _tx_exp([k for k,v in exp.items()if any(n(r.get(_a5))for r in v)]or exp,max(y,(now.astimezone(timezone.utc)-timedelta(hours=5.5)).date()))]}for sym,exp in sorted(by.items())if sym in ks}});k=sorted(by,key=lambda s:(s not in('TAIEX',_H,'TAIEX_FIN','GOLD'),-sum(n(r.get(_a5))+n(r.get(_be))for x in by[s].values()for r in x),s))
 while k and len((e:=E(k)).encode())>TAIFEX_BLOB_MAX_BYTES:k.pop()
 return{TAIFEX_KEY:e}if k else{}
macro_file=lambda:SCRATCH/'data/v342-macro/industry_rotation_latest.json';_MACRO_ARCH_ZH=_CAT['macro_arch_zh'];_CAPEX_UNMEASURED=_SU['capex_unmeasured'];_CAPEX_SIGN_ZH={1:'擴張',-1:'收縮',0:'持平'}
def macro_serenity(industries,deep):
 if not(i:=_pool()):return None,deep
 A=[r for r in i.get(_M)or()if _Q(r,dict)and r.get(_c)];z=i.get(_cc)if _Q(i.get(_cc),dict)else{};o={str(k).upper():v for k,v in(z.get(_aW)or{}).items()if v in(-1,0,1)};lc=[finite_float(r.get(_ah))for r in A];g=sorted(((sum(1 for r in A if r.get(_aa)==a),_MACRO_ARCH_ZH[a])for a in _MACRO_ARCH_ZH),key=lambda t:-t[0]);b=lambda r,*codes:any(c in(r.get('reasons')or())for c in codes);bb=lambda rs:sum(1 for r in rs if(finite_float(r.get(_cp))or 0.)>0);e=[_SU['w3'],*([_SU['ff'].format(int(z['edges']),z.get('checked')or'未記錄',len(o),sum((v>0 for v in o.values())),sum((v<0 for v in o.values())))]if z.get('edges')else[]),_SU['f4'].format(sum((1 for x in lc if x is not None and x>0)),sum((1 for x in lc if x is not None and x<0)),sum((1 for x in lc if not x))),_SU['w6']+'｜'.join(f'{zh} {n}'for n,zh in g[:3]if n),_SU['f5'].format(bb(A),sum((1 for r in A if(finite_float(r.get('shares_yoy'))or 0.)<0)),sum((1 for r in A if str(r.get('equity_capture')or'NONE')!='NONE'or b(r,'ATM_SALES_OVERHANG','ATM_CAPACITY_UNKNOWN','EQUITY_CAPTURE_OVERHANG'))))]
 if any(finite_float(r.get(k))is not None for r in A for k in('roic','net_cash_usd','owner_fcf_margin')):
  e.append(f"巴菲特護城河：淨現金 {sum(1 for r in A if(finite_float(r.get('net_cash_usd'))or 0.)>0)} 檔｜實質FCF正 {sum(1 for r in A if(finite_float(r.get('owner_fcf_margin'))or 0.)>0 or(finite_float(r.get('owner_fcf_ttm'))or 0.)>0)} 檔｜高ROIC {sum(1 for r in A if(finite_float(r.get('roic'))or 0.)>=.2)} 檔")
 d={int(c):r for r in A if _Q(c:=r.get(_K),int)or str(c or'').isdigit()};rl=[ln for ln in _try(lambda:_rjc(SCRATCH/'config/supply-chain-lead-graph-v1.json').get('links'),None,Exception)or()if _Q(ln,dict)and ln.get('status')in('CONFIRMED',None)and str(ln.get('verified_asof')or'9')<=str(z.get(_A)or'')and cp.link_life(ln,str(z.get(_A)))];f=[ln for ln in rl if ln.get('metric_driver')==_aW];h=_try(lambda:_rjc(SCRATCH/_a2)[_u][_K18],{},Exception)or{}if rl and o else{};icfg={str(r.get(_W)):r for r in(_try(lambda:_rjc(SCRATCH/_bI).get(_bm),None,Exception)or())if _Q(r,dict)and r.get(_W)};twm={}
 for lk0,lv0 in(_try(lambda:_rjc(SCRATCH/_aC)[_bv],dict,Exception)or{}).items():
  if _Q(lv0,dict)and lv0.get('adr'):lu0,au0=str(lk0).upper(),str(lv0['adr']).upper();twm[lu0]=au0;twm[au0]=lu0
 hub_u={hb:{str(ln.get('upstream')or'').upper()for ln in f if str(ln.get('downstream')or'').upper()in(hb,twm.get(hb))}&set(o)for hb in('NVDA','AMD','AVGO','2330.TW')}
 for ln in rl:
  if str(ln.get('downstream')or'').upper()in('2330.TW',twm.get('2330.TW'))and(up0:=str(ln.get('upstream')or'').upper())in('NVDA','AMD','AVGO'):hub_u['2330.TW']|=hub_u[up0]
 B,deep={},dict(deep or{})
 for D in industries or():
  y=str(D.get(_W)or'');j=[int(x[_K])for x in D.get('leaders')or()if _Q(x,dict)and str(x.get(_K)or'').isdigit()];q=[d[c]for c in j if c in d]
  if q:B[y]=_SU['fa'].format('、'.join((str(r['symbol'])for r in q[:4])),bb(q),sum((1 for r in q if(finite_float(r.get('lead_confidence'))or 0.)>0)))[:90]
  ic=icfg.get(y)or{};w={str((h.get(f'{c:010d}')or{}).get('t')or(d.get(c)or{}).get(_c)or'').upper()for c in j}|{str(t).upper()for t in ic.get('tickers')or()}|{str(s).upper()for s in ic.get('global_peers')or()}|{f'{str(tc).upper()}{sf}'for tc in ic.get('tw_tickers')or()for sf in('.TW','.TWO')};w|={twm[s]for s in list(w)if s in twm};w-={''};E=sorted({str(ln.get('upstream')or'').upper()for ln in f if str(ln.get('downstream')or'').upper()in w}&set(o));E2=sorted({u for hb,us in hub_u.items()if us and any(str(ln.get('downstream')or'').upper()in w and str(ln.get('upstream')or'').upper()in(hb,twm.get(hb))for ln in rl)for u in us}-set(E));da=deep.get(y)
  if(E or E2)and _Q(da,dict):
   pre=f"{'下游需求節點資本支出（時點申報）：'if E else'間接需求鏈資本支出（經核心樞紐傳導，時點申報）：'}{'、'.join((u+' '+_CAPEX_SIGN_ZH[o[u]]for u in(E or E2)[:4]))}";cur=str(da.get(_aW)or'')
   if cur==_CAPEX_UNMEASURED:deep[y]={**da,_aW:pre+_SU['wk']}
   elif cur and not cur.startswith((_SU['wt'],_SU['wu'])):deep[y]={**da,_aW:f"{pre}；{cur}"}
 return{'v':1,'lines':[x[:90]for x in e if x],**({'ind':B}if B else{})},deep
@_safe()
def macro_body(now_stamp):
 import industry_rotation as ir;d,i=pub.macro_builder,parse_utc_iso(now_stamp);f=offslot.load_fresh_cache(SCRATCH,'macro_industry',i);b=f is not None and _Q(f.get(_u),dict)
 if b and macro_file().is_file()and(n:=SCRATCH/_bI).is_file():
  e=ir.config_sha256(ir.load_config(n));h=cp.safe_read_json(macro_file())
  if f[_u].get(_ch)!=e and _Q(h,dict)and h.get(_ch)==e:b=False
 if b:j,u,A=d.load_rotation_candidates(doc=f[_u])
 else:j,u,A=d.load_rotation_candidates(macro_file())
 if A is None:return None
 g,(x,y)={k:v for k,v in A.items()if k!='company_ranking'},d.evaluate_candidates(j);o,u=_try(lambda:macro_serenity(g.get(_bm)or[],u),(None,u));z=update(SCRATCH/'data/v342-macro/top5_history.json',[{'id':c[_W],_aA:c['industry_name']}for c in x[:5]],g.get(_bm)or[],(i+timedelta(hours=8)).strftime('%Y-%m-%d'),{c[_W]for c in x});ty=g.get('treasury_yields');ty={'ty':{'d':str(ty.get('date')or'')[:10],**dict(zip(('y2','y10','y30','sp'),q))}}if _Q(ty,dict)and None not in(q:=[finite_float(ty.get(k))for k in('y2','y10','y30','spread_10y_2y_bps')])else{};fm=g.get('fred_macro');fr={'fr':{k:fm[k]for k in('hy_date','hy_oas','semi_ip_date','semi_ip_yoy')if k in fm}}if _Q(fm,dict)and(fm.get('hy_oas')is not None or fm.get('semi_ip_yoy')is not None)else{};k=[c for c in x[:27]if c[_W]in u];p=lambda k,t,*a:(print(t,*(f"#{c['rank']} {c['industry_name']}"for c in a),file=sys.stderr),cadence.append_run_log(SCRATCH,'seal',f'MACRO_{k}:{len(a)}',a[0][_W]))
 if x[27:]:p('TRUNCATED',_SU['w7'],*x[27:])
 while len((w:=jd({**d.build_macro_overview_output(x,y,deep_analyses=u,rotation=g,generated_at=now_stamp,rotation_history=z),**({'serenity_context':o}if o else{}),**ty,**fr})).encode())>MACRO_BODY_MAX_BYTES:
  if k:c=k.pop();del u[c[_W]];p('TRIMMED',_SU['wb'],c)
  elif x[5:]:*x,c=x[:27];p('TRIMMED',_SU['wg'],c)
  else:return
 return w
@_safe(lambda:(None,{}))
def _nonsec_payload(now):doc=offslot.load_fresh_cache(SCRATCH,_a8,now,max_age_hours=336.);p=doc[_u]if doc else{};return{str(s).upper():v for s,v in(p.get(_ak)or{}).items()}if doc else None,{str(s).upper():v for s,v in(p.get('tw')or{}).items()}
@_safe(lambda:(None,{},{}))
def _nonsec_subset(now,syms,*,ignore_age=False):
 import global_universe as gu;doc=offslot.load_fresh_cache(SCRATCH,_a8,now,max_age_hours=336.,ignore_age=ignore_age,merge_shards=False)
 if not doc:return None,{},{}
 p,want=doc[_u],{s for x in syms if(s:=str(x or'').strip().upper())};tw={str(s).upper():v for s,v in(p.get('tw')or{}).items()};ft={u:str(v)[:10]for k,v in(p.get('fetched_at')or{}).items()if(u:=str(k).upper())in want}
 if not want:return{},tw,{}
 out={}
 if p.get('sharded')is True and(c:=gu.open_runtime_store(SCRATCH))is not None:
  try:out={u:v for u,v in gu.pit_series(c,now.date().isoformat(),sorted(want)).items()if _Q(v,dict)and v}
  finally:gu.close_safely(c)
 miss=want-set(out)
 if miss:
  pm=gu.merge_nonsec_shards(offslot.cache_path(SCRATCH,_a8),p,only_markets={gu.market_code_of(s)for s in miss})if p.get('sharded')is True else p
  for s,v in(pm.get(_ak)or{}).items():
   if _Q(v,dict)and(u:=str(s).upper())in miss:out[u]=v
 return out,tw,ft
fundamentals_cache=lambda now:_nonsec_payload(now)[0]
@_safe(dict)
def ladder_blocks(report,now,prices=None,fund=None,index=None,tw=None,load=None,bars_cache=None):
 if not cadence.v346_flag('V346_SEAL_LADDERS'):return{}
 import revenue_consensus_quarterly as ladders;return ladders.build_all(ladders.build_inputs(report,SCRATCH,now,prices,fund if fund is not None else fundamentals_cache(now),index=index,tw=tw,load=load,bars_cache=bars_cache),now.date())['blocks']
@_safe()
def u4_blocks(report,now,metrics,prices=None,index=None,fund=None,tw=None,load=None):
 import revenue_consensus_quarterly as li
 if fund is None and tw is None:fund,tw=_nonsec_payload(now)
 return pub.build(report[_l],index if index is not None else li.facts_index(SCRATCH,now),metrics,fund or{},tw or{},now.date(),load,pub.adr_parents(SCRATCH),((prices or{}).get('fx')or{}).get('rates'))or None
@_safe()
def metric_blocks(report,now,prices,index=None,fund=None,load=None):
 if not cadence.v346_flag('V351_SEAL_METRICS'):return None
 import revenue_consensus_quarterly as mx;return mx.build([str(r[_i])for r in report[_l]],index if index is not None else mx.facts_index(SCRATCH,now),prices if vm_builder.quote_map(prices,[],now)is not None else None,now.date(),load=load,fund=fund if fund is not None else fundamentals_cache(now),root=SCRATCH)or None
@_safe()
def nonus_lookup(report):
 f=_try(lambda:_rjc(SCRATCH/_a0),exc=(OSError,ValueError))
 def _ap():
  g=_pool();e=[*(s for r in(g or{}).get(_M)or()if _Q(r,dict)and'.'in(s:=str(r.get(_c)or'').upper())),*(s for s in radar_symbols()if'.'in s),*_try(lambda:[str(k).upper()for k in _rjc(SCRATCH/_aC)[_bv]],list,(OSError,ValueError,KeyError,TypeError,AttributeError))]
  if g is None:return e,False
  i=[str(m[_c]).upper()for m in g.get(_av)or()if _Q(m,dict)and'.'in str(m.get(_c)or'')];h=[s for s in sorted(cp.evicted(SCRATCH,_ev_day(report)))if'.'in s];sn=set(e)|set(i)|set(h);return[*e,*i,*h,*_interleave_by_suffix(s for s in cp.global_symbols(SCRATCH)if s not in sn)],True
 d,b=_try(_ap,([],False));return build([str(r[_i])for r in report[_l]],f,_rjc(SCRATCH/_a3),extra_symbols=d or None,numeric_aliases=b)
@_safe(dict)
def evicted_rows(report):
 b={str(x[_i]).upper()for x in report[_l]};d={}
 for s,r in cp.evicted(SCRATCH,D0(str(report[_k])[:10])).items():
  if s in b:continue
  gr=r.get('gate_reason')or r.get('reason');d[s]={'ev':r['evicted_on'],'rk':r.get('last_rank'),'v':r.get('last_score'),'n':str(r.get(_aA)or'')[:40],**({'rsn':('PHASE_GATE_EXITED'if gr=='PHASE_BROKEN'else str(gr))[:40]}if gr else{}),**{dk:str(v)[:lim]for dk,sk,lim in(('ec',_L,32),('ar',_aa,40),('fl','falsifier',80))if(v:=r.get(sk))},**{dk:round(fv,4)for dk,sk in((_B,_B),('sy',_cz),('gm',_K14))if(fv:=cp.finite_float(r.get(sk)))is not None and-100<fv<10000}}
 return d
_SR_SIG_ZH,_SR_FQ_ZH=_CAT['sr_sig_zh'],_CAT['sr_fq_zh'];_SR_DENY_PAT=_SU['w0']
_sr_usd=lambda v:f'${v/1e9:.1f}B'if v>=9995e5 else f'${v/1e6:.0f}M'if v>=9995e2 else f'${v/1e3:.0f}K'if v>=999.5 else f'${v:.0f}'
_sr_cr=lambda m:'｜'.join([*(f'{lbl} {_sr_usd(v)}'for lbl,k in(('回購',_cp),('股利','dividends_ttm'),('SBC','sbc_ttm'))if(v:=finite_float(m.get(k)))is not None and v>=0),*((f"股數 {'0.0%'if(sr0:=round(sy*100,1))==0 else f'{sr0:+.1f}%'}",)if(sy:=finite_float(m.get(_cz)))is not None else())])or None
def _sr_vg(m,mc=None):
 fcf,sbc,mc,gm=finite_float(m.get('fcf_ttm')),abs(finite_float(m.get('sbc_ttm'))or 0.),pos_float(mc if mc is not None else m.get('market_cap_usd')),finite_float(m.get(_K14));ow=None if fcf is None else fcf-sbc;yd=finite_float(ow/mc*100)if ow is not None and mc else None
 b='｜'.join([*([f"實質FCF {'-'if ow<-.5 else''}{_sr_usd(abs(ow))}"]if ow is not None else()),*([f"FCF殖利率 {'0.0%'if(y0:=round(yd,1))==0 else f'{y0:+.1f}%'}"]if yd is not None and abs(yd)<1e4 else()),*([f'毛利 {gm*100:.1f}%']if gm is not None and 0<gm<1 else())])
 for p in(*([f"ROIC {0 if round(ro*100)==0 else round(ro*100)}%"]if(ro:=finite_float(m.get('roic')))is not None and-5<ro<50 else()),*([f"{'淨負債'if nc<-.5 else'淨現金'} {_sr_usd(abs(nc))}"]if(nc:=finite_float(m.get('net_cash_usd')))is not None and abs(nc)<1e14 else()),*([f'EV/毛利 {eg:.1f}x']if(eg:=pos_float(m.get('ev_to_gp')))is not None and eg<500 else())):
  c=f'{b}｜{p}'if b else p
  if len(c)<=64:b=c
 return b or None
@_safe()
def serenity_blocks(report,nonsec=None,mcaps=None):
 if not(ad:=_pool()):return None
 j,q,an=re.compile('\\b[A-Z][A-Z0-9]*(?:_[A-Z0-9]+)+\\b'),re.compile(_SR_DENY_PAT),{}
 def clean(raw):
  if not _Q(raw,str):return None
  s=re.sub('\\s{2,}',' ',j.sub('',re.sub('[\\r\\n\\t]+',' ',raw))).strip(_cB);return None if not s or j.search(s)or q.search(s)else s[:64].rstrip(_cB)or None
 R=list((ad.get(_av)or())[:30]);ag={str(m.get(_c)or'').upper()for m in R if _Q(m,dict)}
 for m in[*R,*(r for r in ad.get(_M)or()if _Q(r,dict)and str(r.get(_c)or'').upper()not in ag)]:
  if not _Q(m,dict)or not m.get(_c):continue
  sym,au,ar=str(m[_c]).upper(),m.get(_V)or{},str(m.get(_aa)or'')[:40];th,ec=str(au.get(_aj)or'')[:24],str(m.get(_L)or au.get(_L)or _aB)[:32]
  if not(ar and th):continue
  op=[_SR_SIG_ZH.get(x,str(x))[:40]for x in(au.get('operating_signals')or())[:4]if x];rf=[_SR_SIG_ZH.get(x,str(x))[:40]for x in(au.get(_bn)or())[:4]if x];fl=[(f"{x.get('date','')} {x.get('test','')}".strip()if _Q(x,dict)else str(x))[:80]for x in(au.get('falsifiers')or())[:2]if x];al=[str(x)for x in au.get(_bn)or()if str(x)in _SR_FQ_ZH];cf=finite_float(m.get(_ah))
  an[sym]={'ar':ar,'th':th,'ec':ec,**({'op':op}if op else{}),**({'rf':rf}if rf else{}),**({'fl':fl}if fl else{}),**{k:cv for k,raw in(('ue','、'.join(op[:3])),('fq',_cD if{_bR,'RECEIVABLES_OUTPACING_REVENUE'}<=set(al)else'、'.join(_SR_FQ_ZH[x]for x in al[:2])),('cr',_sr_cr(m)),('vg',_sr_vg(m,(mcaps or{}).get(sym))),('lc',cf and(_cC if cf>0 else _cA)),('rt',next(iter(fl),None)))if(cv:=clean(raw))}}
 import bottleneck_top20_v3 as bt,global_universe as gu,serenity_archetypes as sa;z={}
 for m in[*R,*(ad.get(_M)or())]:
  if _Q(m,dict)and m.get(_c):z.setdefault(str(m[_c]).upper(),m)
 aH={str(r.get(_i)or'').upper():r for r in report.get(_l)or()if _Q(r,dict)and r.get(_i)};aI=report.get(_T)if _Q(report.get(_T),dict)else{};aE=SCRATCH/_a2;aD=((_try(lambda:_rjc(aE))or{}).get(_u)or{}).get(_K18)if aE.is_file()else None;ab={str(v['t']).upper():(int(k),v)for k,v in(aD.items()if _Q(aD,dict)else())if _Q(v,dict)and v.get('t')and str(k).isdigit()}
 if aE.is_file()and len(an)<45:
  bw_m={str(r.get(_c)or'').upper():r for k in(_a7,'sec_core_reserve',_ao)for r in ad.get(k)or()if _Q(r,dict)and r.get(_c)}
  for r in[*(report.get(_P)or()),*(u0 for u0 in report.get(_l)or()if _Q(u0,dict)and u0.get('state')==_a6)]:
   sym=str((r or{}).get(_i)or'').upper()
   if not sym or sym in an or len(an)>=45:continue
   bw=bw_m.get(sym)or{};ci,aF=ab.get(sym,(bw.get(_K),None));sic=str(bw.get('sic')or(aF or{}).get('s')or'');gmv=finite_float(bw.get(_K14)if bw.get(_K14)is not None else(aF or{}).get('gm'));ar=str(bw.get(_aa)or sa.classify_archetype(sym,sic,str(r.get(_aG)or''),{_K14:gmv})[_aa])[:40];th=str(bw.get(_aj)or(_bd if ar==_bP else _b6))[:24];ec=str(bw.get(_L)or _aB)[:32];z[sym]={**bw,_c:sym,**({_K:ci}if _Q(ci,int)and ci>0 else{}),'basis':'FULL',_v:str(r.get(_v)or'')[:10],_y:str(r.get(_y)or(aF or{}).get('q')or'')[:10],_L:ec,_cd:_b0 if not str(r.get(_aG)or'').startswith('sic-')else _bW,_N:{_b2:'US_SEC',_ai:r.get(_ai),**({_K14:gmv}if gmv is not None else{})}};vg_in={**bw,**({_K14:gmv}if gmv is not None else{})};an[sym]={'ar':ar,'th':th,'ec':ec,**{k:cv for k,raw in(('cr',_sr_cr(bw)if bw else None),('vg',_sr_vg(vg_in,(mcaps or{}).get(sym))))if(cv:=clean(raw))}}
 H=(p['notices']if _Q(p.get('notices'),dict)else p)if _Q(I:=offslot.load_fresh_cache(SCRATCH,'tw_regulatory',datetime.now(timezone.utc)),dict)and _Q(p:=I.get(_u),dict)else{};f=max((x for x in(str(ad.get(_A)or'')[:10],str(report.get(_k)or'')[:10])if D1(x)),default='');G=D1(f);nu=[s for s in an if'.'in s];i=gu.open_runtime_store(SCRATCH)if nu else None
 try:
  ps=gu.pit_series(i,f,nu)if i is not None else{}
  if nonsec is not None:u,e=nonsec[0]or{},nonsec[1]or{}
  elif miss:=[s for s in nu if not ps.get(s)]:u,_,e=_nonsec_subset(datetime.now(timezone.utc),miss,ignore_age=True);u=u or{}
  else:u,e={},{}
  for sym,blk in an.items():
   K=dict(z.get(sym,{}));K.pop('lifecycle',None);K.pop('source_view',None);K.setdefault(_cd,_b0 if K.get('layer')and not str(K.get('layer')).startswith('sic-')else _bW)
   if f:K['as_of']=f
   if not((K.get(_N)if _Q(K.get(_N),dict)else{}).get('stale')is True or K.get('stale')is True):
    if _Q(rq:=aI.get(sym),dict)and rq.get(_as):K.setdefault(_as,str(rq[_as])[:10])
    if _Q(ru:=aH.get(sym),dict):
     if ru.get(_y):K.setdefault(_y,str(ru[_y])[:10])
     if ru.get(_v):K.setdefault(_v,str(ru[_v])[:10])
    if sym in ab and _Q(aG:=ab[sym][1],dict)and aG.get('q'):K.setdefault(_as,str(aG['q'])[:10])
    if'.'in sym:
     K.setdefault(_b2,'NONUS_IFRS_OR_LOCAL')
     if not(K.get(_as)or K.get(_y)or K.get(_v))and(aM:=gu._pit_merge(ps.get(sym),u.get(sym),f,min(f,es)if(es:=e.get(sym))and f else es)):
      if pe:=max((d0 for k0 in('quarterlyTotalRevenue','quarterlyOperatingRevenue','annualTotalRevenue','annualOperatingRevenue')for d0,_ in gu._pit_rows(gu._ccy_guard(aM,f)[0],k0,f)),default=''):K[_y]=pe
   if G is not None and _E not in K and _ag not in K:
    if'.'not in sym and _Q(aw:=K.get(_K),int)and not _Q(aw,bool)and aw>0:
     U=SCRATCH.parent/'Cache';aB=gu.read(U/'sec_pit',aw)if(U/'sec_pit').is_dir()else None
     if _Q(aB,dict)and _Q(aB.get('i'),list)and aB['i']and not K.get(_v):K.setdefault(_v,str(aB['i'][len(aB['i'])-1][0])[:10])
     ac=({_K:aw,_aX:aB[_aX]}if _Q(aB,dict)and _Q(aB.get(_aX),dict)else None)or cp.safe_read_json(U/'sec_companyfacts/ciks'/f'CIK{aw:010d}.json')
     if _Q(ac,dict)and ac.get(_aX):
      ao=gu.pit_facts_for(ac,f,(*cp.RPO_TAGS,*cp.DR_TAGS,*sum(cp.DR_SPLIT,[])));w=bt._instant_series(ao,cp.RPO_TAGS)[1];av=[r for r in w if(ed:=D1(r.get(_am)))is not None and 0<=(G-ed).days<=180 and pos_float(r.get(_af))]
      if av:az=av[-1];ap=[r for r in w if(ed:=D1(r.get(_am)))is not None and abs((D0(az[_am])-ed).days-365)<=45 and pos_float(r.get(_af))];K[_E]={_S:'RPO',_ac:float(az[_af]),_z:str(az.get('unit')or _ad),**({_B:float(az[_af])/float(ap[-1][_af])-1.}if ap else{})}
      else:
       n=None
       for Z in*([[t]]for t in cp.DR_TAGS),cp.DR_SPLIT:
        ay,Y,ah=0.,None,None
        for am in Z:
         O=[r for r in bt._instant_series(ao,am)[1]if(ed:=D1(r.get(_am)))is not None and 0<=(G-ed).days<=180 and pos_float(r.get(_af))and(ah is None or r.get(_am)==ah)]
         if O and(Y is None or str(O[-1].get('unit')or _ad)==Y):ah=ah or str(O[-1].get(_am)or'');Y=str(O[-1].get('unit')or _ad);ay+=float(O[-1][_af])
        if ay>=1e6 and(n is None or(str(ah or''),ay)>(n[0],n[1])):n=str(ah or''),ay,Y or _ad
       if n:K[_ag]={_ac:n[1],_z:n[2]}
    elif'.'in sym:
     if _E not in K and _ag not in K and(aA:=gu._pit_merge(ps.get(sym),u.get(sym),f,min(f,es)if(es:=e.get(sym))and f else es)):
      Q,V,_=gu._ccy_guard(aA,f);D=dict(gu._pit_rows(Q,'quarterlyCurrentDeferredRevenue',f)or gu._pit_rows(Q,'quarterlyDeferredRevenue',f)or gu._pit_rows(Q,'annualCurrentDeferredRevenue',f)or gu._pit_rows(Q,'annualDeferredRevenue',f))
      if D and(ed:=D1(ek:=max(D)))is not None and 0<=(G-ed).days<=220:
       W=dict(gu._pit_rows(Q,'quarterlyNonCurrentDeferredRevenue',f)or gu._pit_rows(Q,'annualNonCurrentDeferredRevenue',f))
       if(aj:=D[ek]+max(0.,W.get(ek,0.)))>=1e6:K[_ag]={_ac:float(aj),_z:str(V or K.get(_z)or _ad)}
   blk.update(sa.serenity_evidence(K))
   if _Q(ae:=H.get(sym),dict)and(T:=[zh for k,zh in(('disposition',_SU['ww']),('attention',_SU['wx']))if ae.get(k)is True]):blk['rf']=list(dict.fromkeys([*T,*(blk.get('rf')or())]))[:4]
 finally:
  if i is not None:i.close()
 return an or None
_nf=lambda b:pub.build_zh_names.names_for(b,SCRATCH/_a0,SCRATCH/'data/cache/zh_names_latest.json',SCRATCH/'config/company-zh-names-v1.json')
_en=lambda b,l=None:(d:=_nf(b),{k:v for k,v in _try(lambda:vm_builder.english_name_fallback(d,b,_rjc(SCRATCH/_a0),pub.build_zh_names.listing_key,l),d).items()if not re.search('[가-힣]',str(v))})[1]
@_safe()
def zh_blocks(w):
 g,r=(w.get(k)or{}for k in('gt20','rdr'));q=[(b,x[1])for b in(r,g)for x in b.get(_x,())];z,d=_nf([s for _,s in q]),_deny()
 for b,s in q:
  if not re.search('[가-힣]',n:=_clean_ind((z.get(s)or('',))[0],d))and(re.search('[一-鿿]',n)or n and s.endswith(('.KS','.KQ'))):
   m=b.setdefault(_O,{});o=m.get(s,n);m[s]=n
   # symByName reads rdr too
   if o and o!=n:r.setdefault(_O,{}).setdefault(s,o)
 k=[s for s in(w.get('bnk')or{}).get(_aw,())if s not in _BNK_SYMS and not any(s in(b.get(_O)or{})for b in(g,r))];e=_en(k)
 for s in k:
  if s in e:r.setdefault(_O,{})[s]=_clean_ind(re.sub('[ -]+Common Stock.*','',e[s][0]),d)
@_safe(dict)
def view_model_lazy(report,option_bodies,ladders=None,extras=None,quotes=None,lookup=None,deep=None,badges=None,metrics=None,split=False,u4=None,serenity=None,deep_extra=None):
 def _zh():b=[str(r[_i]).upper()for r in report.get(_l,[])];zh=_en(b,lookup);return dict(_try(lambda:vm_builder.english_name_fallback(zh,b,None,pub.build_zh_names.listing_key,None,{str(v[_i]).upper():str(v['title'])for v in _rj(offslot.companyfacts_cache_dir(SCRATCH)/_bX).values()}),zh,(OSError,ValueError,KeyError,TypeError,AttributeError)))
 return vm_builder.build_view_model_lazy(report,report_body=jd(report),option_lazy=option_bodies,zh_names=_try(_zh,dict),ladders=ladders,extras=extras,quotes=quotes,lookup=lookup,deep=deep,badges=badges,metrics=metrics,split=split,u4=u4,evicted=evicted_rows(report),serenity=serenity,deep_extra=deep_extra)
_wr=lambda p,t:cp.atomic_write_bytes(p,t.encode())
def write_run(report,source_bytes,now_dt,lazy,salt='',macro=False):now=now_dt.strftime(_aE);pub.GENERATED_AT=pub.PUBLISHED_DATA_AS_OF=pub.PROMOTED_AT=pub.CLAIMED_AT=now;y=sha(source_bytes+salt.encode());j,tx,u,q=f'{now_dt:%Y%m%dT%H%M%SZ}-{y[:12]}',y[:32],_SU['hold_doc'],macro_body(now)if macro is False else macro;o={**{k:'[]'for k in _SU['eager_empty']},'scores:latest':'{}',**{k:jd(u)for k in _SU['eager_hold']},'last_successful_pipeline_timestamp':now,'v212:top20-report:latest':jd({**u,_K18:[]}),'v213:top20-report:latest':jd(report),pub.MACRO_KEY:q if q is not None else jd(u)};assert all(k in o for k in pub.OBJECT_KEYS if k!=_bV);o[_bV]=jd({'schema_version':1,_cb:tx,_bz:j,'payload_digests':{n:pub._sha(o[pub.PAYLOAD_OBJECT[n]])for n in pub.PAYLOAD_NAMES},'claimed_at':now});x={_bz:j,_cb:tx};w,d=pub.build_seal(o,x,lazy or None);g=pub.pointer_text(x,d);i=f'snapshot:{j}:';f={'blob:v1:'+pub._sha(b):b for b in(lazy or{}).values()};f.update({i+k:o[k]for k in[*pub.OBJECT_KEYS,pub.MACRO_KEY]});f[i+pub.SEAL_KEY]=w;e=SCRATCH/'data/v342-snapshots'/j;_req(not e.exists(),'RUN_DIRECTORY_COLLISION',RuntimeError);e.mkdir(parents=True);_wr(e/'objects.json',jd(f));_wr(e/'pointer.raw.json',g);h={_G:'V342_SEC_INSTALLED_SEAL_V1',_bz:j,'object_count':len(f),'eager_object_count':len(pub.OBJECT_KEYS)+1,'option_blob_count':sum(1 for k in lazy or{}if k.startswith(_cj)),'view_model_blob_count':sum(1 for k in lazy or{}if k.startswith('v213:vm:')),'seal_sha256':d,'macro_body_sealed':q is not None,'macro_body_bytes':len(q.encode())if q is not None else 0,'report_sha256':sha(source_bytes),'real_kv_puts':0,'real_cloudflare_calls':0,'publish_authorized':False,'required_runtime_checks':'CADENCE_AND_ORIGINAL_SIGNED_ALLOWANCE'};_wr(e/'summary.json',jd(h)+'\n');return e,len(f)
def _r2_copy(mx,prices):
 # v18: after the audit, PRICE_HISTORY_UNDER_2Y becomes listing-month copy (<=32 chars, shown verbatim by v352-ux)
 for s,m in(mx or{}).items():
  r=((prices or{}).get(_ak)or{}).get(s)or{};h=r.get('cagr_listed_start')or(r.get('lineage')or{}).get('regular_way_start')or r.get(_F)
  if _Q(m,dict)and m.get('r2')==_D and _ymd(hs:=str(h or'')[:10])and _ymd(a:=str(r.get(_A))[:10])and 0<=(ds:=(D0(a)-D0(hs)).days)<730:m['r2']=_SU['f8'].format(hs[:7],max(1,min(23,round(ds/30.4375))))
 return mx
def _ma(prices):
 # v18: mainstream non-US close day per region
 c={}
 for s,r in((prices or{}).get(_ak)or{}).items():
  g={'TAIWAN':'亞','JAPAN':'亞','KOREA':'亞','HK':'亞',_bF:'歐','UK':'歐','SWEDEN':'歐'}.get(yts.symbol_market_currency(s)[0])
  if g and _Q(r,dict)and _ymd(d:=str(r.get(_A))[:10]):c.setdefault(g,[]).append(d)
 return{g:max(set(v),key=lambda d:(v.count(d),d))for g,v in c.items()}
def _ma_txt(mr,a):p=[(g,d)for g,d in sorted(mr.items())if d>a];return p and(''.join(g for g,_ in p)+' '+p[0][1][5:].replace('-','/')if len({d for _,d in p})==1 else' '.join(g+' '+d[5:].replace('-','/')for g,d in p))
def global_deep(report,deep,syms,extras,sr,bars,tickers,prices=None):
 e,f={},dict(deep or{});ps=prices.get(_ak)if _Q(prices,dict)and _Q(prices.get(_ak),dict)else{}
 for k,y in('rdr',4),('gt20',3):
  b=extras.get(k)or{}
  for r in b.get(_x)or():e[r[1]]={'mkt':r[2],_B:r[y],'ind':r[7],'nm':b.get(_O,{}).get(r[1]),_bC:b.get(_bC,{}).get(r[1])}
 z,D=_en(syms),_deny();ad=_pool()or{};nw=newest_closes(syms,bars,_ev_day(report))
 # latest quarter against the same quarter last year: SEC facts, then the newer pool rows
 qy={**{t:v.get(_B)for t,v in(report.get(_T)or{}).items()if _Q(v,dict)},**{str(m.get(_c)).upper():m.get(_B)for k in(_a7,_av)for m in ad.get(k)or()if _Q(m,dict)and m.get(_B)is not None}}
 for s in syms:
  b=[r for r in bars.get(s)or()if _Q(r,list)and len(r)>=2];d=str(b[-1][0])if b else'';pr=ps.get(s)if _Q(ps.get(s),dict)else{};qc=pr.get(_z);px=[float(f'{v*cf[1]:.6g}'),cf[0],f'{d[:4]}-{d[4:6]}-{d[6:8]}'if d.isdigit()else d[:10]]if b and(v:=pos_float(b[-1][1]))and(cf:=pub.quote_currency(s,qc))else None;px=nw.get(s)or px or([float(f'{v*cf[1]:.6g}'),cf[0],str(pr.get(_A))[:10]]if pr.get(_aL)=='QUOTED'and(v:=pos_float(pr.get(_aV)))and _ymd(str(pr.get(_A)or'')[:10])and(cf:=pub.quote_currency(s,qc))else None)
  if g:={k:v for k,v in{**({'mkt':'US'}if'.'not in s else{}),**e.get(s,{}),'nm':e.get(s,{}).get('nm')or _clean_ind((z.get(s)or[0])[0],D),'sr':(sr or{}).get(s),'px':px}.items()if v not in(None,'')}:f[s]={**f.get(s,{}),**g}
 for s in tickers:
  if(v:=finite_float(qy.get(s)))is not None and abs(v)<10000:f[s]={_B:round(v,4),**f.get(s,{})}
 return f if pub.build_company_deep(report,f,tickers)else deep
def main():
 H=OUT/_bO;report=_rj(H);_req(report[_G]=='V342_SEC_GROWTH_TOP20_V2'and report.get('published')is True and len(report[_P])==20 and report.get(_K18)==report[_P],'SEC_REPORT_INVALID');W,T=datetime.now(timezone.utc).replace(microsecond=0),H.read_bytes();opt_lazy,I=option_lazy(report,W),price_doc(W);K,Q=cadence.v346_flag('V347_SEAL_EXTRAS'),cadence.v346_flag('V346_SEAL_PRICES');N,i=blocks347.rotation(SCRATCH,W)if K else(None,_bp)
 r5=display(SCRATCH)if K else None;V,_=blocks347.global_top20(SCRATCH,W)if K else(None,_bp);Y=bottleneck_search_block(SCRATCH,W,report)if K else None;w={k:v for k,v in(('rot',N),('r5',r5),('gt20',V),('rdr',discovery_radar_block(SCRATCH,W)if K else None),('bnk',Y),('tr',__import__('track_record').sealed(SCRATCH,W)if K else None),('pst',cp.pool_stale(cp.safe_read_json(SCRATCH/_aD),W)),('hs',_try(lambda:__import__('source_health').hs(SCRATCH,W))))if v is not None};zh_blocks(w);E=vm_builder.quote_map(I,[str(r[_i])for r in report[_l]],W)if Q else None;L,q,j=nonus_lookup(report)if K else None,{},{};import revenue_consensus_quarterly as _li;h=lambda p:q[str(p)]if str(p)in q else q.setdefault(str(p),_li._read_facts_file(p));n=_li.facts_index(SCRATCH,W);_ap=_pool()or{};u,G,_nft=_nonsec_subset(W,{*pub.adr_parents(SCRATCH).values(),*(str(r[_i]).upper()for r in report[_l]),*(str(m.get(_c)or'').upper()for m in(_ap.get(_av)or())[:30]if _Q(m,dict)),*global_top20_symbols(),*radar_symbols()})
 try:E=pub.add_yahoo_caps(E,I,u)
 except Exception:pass
 E=E and{t:{**v,'q':{k:x+0. if type(x)is float else x for k,x in v['q'].items()}}if _Q(v.get('q'),dict)else v for t,v in E.items()};mr=_try(lambda:_ma(I),dict)
 for b in(w.get(k)for k in('gt20','rdr','bnk')):
  if _Q(b,dict)and(x:=_ma_txt(mr,str(b.get(_A)))):b['ma']=x
 U={t:v['q']['mc']for t,v in(E or{}).items()if'mc'in v.get('q',{})};mc_all={**{str(k).upper():v.get('market_cap_usd')for k,v in((I or{}).get(_ak)or{}).items()if _Q(v,dict)and pos_float(v.get('market_cap_usd'))},**U};J=evicted_rows(report);own_u={str(r[_i]).upper()for r in report[_l]};y=[r for r in(L or{}).get(_x,[])if str(r.get('s','')).upper().endswith(yts.NON_SEC_SUFFIXES)];g=[str(r[1]).upper()for r in V.get(_x)or()if _Q(r,list)and len(r)>=2 and str(r[1]).upper()not in own_u]if _Q(V,dict)else[];f=g+[s for s in radar_symbols()if s not in own_u]+[s for s in sorted(J or{})if s not in own_u]+[str(r['s']).upper()for r in y if r.get(_J)in('REVIEWED',_b4,_bu,'ID_SHARD')];x=list(dict.fromkeys([*f,*_interleave_by_suffix(str(r['s']).upper()for r in y)]))[:40];d=list(dict.fromkeys([str(r[_i]).upper()for r in report[_l]]+x));R=blocks349.deep_cards(SCRATCH,W,d,mc_all,opt_lazy,hv_blocks(report,I,bars_cache=j,tickers=d))if K else None;D=serenity_blocks(report,nonsec=(u,_nft)if u is not None else None,mcaps=mc_all)if K else None;R=_try(lambda:global_deep(report,R,x,w,D,j,d,I),R)if K else None;X={t:b for t,dc in(R or{}).items()if(b:=blocks349.badges(dc))};B,P=metric_blocks(report,W,I,index=n,fund=u,load=h),cadence.v346_flag('V351_SPLIT_COMPANY');ca=_try(lambda:audit_sealed_cards(SCRATCH,report,E,B,D,W),None);_try(lambda:_r2_copy(B,I),None);A=view_model_lazy(report,opt_lazy,ladder_blocks(report,W,I,fund=u,index=n,tw=G,load=h,bars_cache=j),w,E,L,R,X,B,P,u4_blocks(report,W,B,I,index=n,fund=u,tw=G,load=h),serenity=D,deep_extra=set(d));A=card_extras.attach(A,report,SCRATCH,W,I,u,index=n,tw=G,load=h,bars_cache=j,more_fund=lambda s:_nonsec_subset(W,s)[0],classify=classify_filing_events,filed=_try(lambda:filing_records(SCRATCH,W),dict),news=_try(lambda:company_news.event_rows((offslot.load_fresh_cache(SCRATCH,'news_radar',W)or{}).get('payload')or{},offslot.parse_sec_universe((offslot.companyfacts_cache_dir(SCRATCH)/'company_tickers_exchange.json').read_bytes())),dict))if K else A;lazy={**opt_lazy,**A,**taifex_eod_lazy(SCRATCH,W)};mb=macro_body(W.strftime(_aE));z,O=write_run(report,T,W,lazy,macro=mb);M={'local_seal_relative':str(z.relative_to(SCRATCH)),'local_object_count':O,'real_puts':0,**({'card_audit':ca}if _Q(ca,dict)else{})}
 # the fallback only ever drops the options: without cards or radar the last good snapshot is better
 if opt_lazy:M['fallback_seal_relative']=str(write_run(report,T,W,without_options(lazy),salt='V343-NO-OPTIONS',macro=mb)[0].relative_to(SCRATCH))
 _wr(OUT/'v342-seal-latest.json',jd(M)+'\n');print(json.dumps({_n:'SEALED_OFFLINE_HOLD','eager':len(pub.OBJECT_KEYS)+1,'local_objects':O,'option_keys':len(opt_lazy),'view_model_keys':len(A),'rot':i,_N:0 if B is None else len(B),'split':P,'real_puts':0}))
ROTATION_MAX_AGE=timedelta(days=21)
def rotation(root,now,path=None):
 try:
  g=path or root/_a2
  if not g.is_file():return None,_cg
  doc=_rj(g)
  if not timedelta(minutes=-5)<=now-datetime.strptime(doc['collected_at'],_aE).replace(tzinfo=timezone.utc)<=ROTATION_MAX_AGE:return None,'STALE_UNIVERSE_CACHE'
  f=doc[_u].get('rotation');b=(f or{}).get(_bm)or{}
  if not b.get(_x):return None,'NO_COMPLETE_ROTATION'
  return{'v':1,'q':b['quarter'],_aU:None,'co':[],'ind':[[r['id'],str(r[_aU])[:40],r['rank'],r['move'],r['reason_zh']]for r in b[_x][:10]]},'OK'
 except Exception as err:return None,f'CACHE_INVALID:{type(err).__name__}'
_deny=lambda:re.compile('|'.join(_rjc(p if(p:=SCRATCH/_bT).is_file()else _REPO/_bT)['words']),re.I)
def _clean_ind(raw,deny):
 s=re.sub('\\s*[（(]SIC\\s*\\d+[）)]','',''.join(ch for ch in re.sub('[\\x00-\\x1f\\x7f\\s]+',' ',str(raw or''))if(cp0:=ord(ch))<=65535 and not(127<=cp0<=159 or 55296<=cp0<=57343 or 8203<=cp0<=8207 or 8234<=cp0<=8238 or 8288<=cp0<=8303 or 65279==cp0 or 64976<=cp0<=65007 or cp0>=65534)))
 for b in None,24:
  s=s.strip()[:b]
  while deny.search(s):s=re.sub(' {2,}',' ',deny.sub('',s))
 d,st=[],[]
 for ch in s:
  if ch in'（(':st.append(('）'if ch=='（'else')',len(d)));d.append(ch)
  elif ch in'）)':
   if st:d.append(st.pop()[0])
  else:d.append(ch)
 if st:d=d[:st[0][1]]
 s=''.join(d).strip()
 while deny.search(s):s=re.sub(' {2,}',' ',deny.sub('',s)).strip()
 return s[:24].strip()
def _enrich(m,sym,deny,ex):
 zh,az=_clean_ind(m.get(_at),deny),_MACRO_ARCH_ZH.get(ar:=str(m.get(_aa)or''),'')
 for k,v in(_O,_clean_ind(m.get(_aA),deny)),(_bC,az and ar.replace('_',' ').title()):
  if v:ex.setdefault(k,{})[sym]=v
 return az if az and(not zh or zh.endswith(_SU['wh']))else zh
_ymd=lambda s:bool(re.fullmatch('[0-9]{4}-[0-9]{2}-[0-9]{2}',s))
_pool_asof=lambda doc:max(x for x in(str(doc.get(_A)or''),str(doc.get(_ck)or''))if _ymd(x))if any(_ymd(str(doc.get(k)or''))for k in(_A,_ck))else''
def global_top20(root,now,path=None):
 try:
  n=path or root/_aD
  if not n.is_file():return None,'POOL_MISSING'
  doc=_rjc(n);i=_pool_asof(doc)
  if not _ymd(i):return None,'POOL_ASOF_INVALID'
  if not 0<=(now.date()-D0(i)).days<=14:return None,'POOL_STALE'
  if not _Q(b:=doc.get(_M),list)or not b:return None,'NO_GLOBAL_TOP20'
  q=doc.get(_b8)if _Q(doc.get(_b8),dict)else{};g,h,f,ex=_deny(),{},[],{}
  for m in b[:20]:
   if not(_Q(m,dict)and m.get(_c)):continue
   sym,o=str(m[_c]).upper()[:15],str(m.get(_al)or'US').upper()[:8];h[o]=h.get(o,0)+1;e=m.get(_V)if _Q(m.get(_V),dict)else{};d=m.get(_B);j=round(float(d),4)if _Q(d,(int,float))and not _Q(d,bool)else None;f.append([len(f)+1,sym,o,j if j is not None and abs(j)<10000 else None,str(e.get(_aj)or _b6)[:24],str(m.get(_L)or e.get(_L)or _aB)[:24],str(m['phase'])[:32]if m.get('phase')else None,_enrich(m,sym,g,ex)])
  if not f:return None,'EMPTY_GLOBAL_ROWS'
  return{'v':1,_A:i,'cov':[int(q.get(k)or 0)for k in('global_identity_total','evaluated_us','evaluated_nonus','eligible_us','eligible_nonus')],'mkts':dict(sorted(h.items())),_x:f,**ex},'OK'
 except Exception as err:return None,f'POOL_INVALID:{type(err).__name__}'
# accounting-quality flags; dilution has its own letter E
_RADAR_WARN={'NON_OPERATING_INTEREST_WINDFALL','INTEREST_COVERAGE_DISTRESS','RECEIVABLES_OUTPACING_REVENUE','INVENTORY_OUTPACING_REVENUE','CASH_CONVERSION_WEAK','GROSS_MARGIN_CONTRACTING','IMPAIRMENT_8K_206','AUDITOR_CHANGE_8K_401','SBC_MASKED_FCF','CAPEX_BLOAT_LOW_IROIC','CYCLICAL_PEAK_TRAP','MA_INORGANIC_DISCOUNT'}
def discovery_radar_block(root,now,path=None):
 try:
  doc=_rjc(path or root/_aD);j=_pool_asof(doc)
  if not _ymd(j)or not 0<=(now.date()-D0(j)).days<=14 or not _Q(b:=doc.get(_ao),list):return None
  i,n,ex=_deny(),[],{}
  for m in b:
   m=m if _Q(m,dict)else{};z,d,u,w=pos_float(m.get('revenue_ttm_usd')),finite_float(m.get(_R)),finite_float(m.get('adv_usd')),finite_float(m.get(_B));sym,y=str(m.get(_c)or'').strip().upper(),str(m.get(_al)or'').strip().upper()or'US'
   if len(n)==15 or z is None or d is None or not re.fullmatch(_bS,sym)or not re.fullmatch('[A-Z]{2,8}',y)or not 0.<(g:=round(z/1e6,1))<=1e7 or not 0.<=(h:=round(d,1))<=1e2:continue
   q={x for x in(m.get('risk_tags')if _Q(m.get('risk_tags'),list)else())if _Q(x,str)};f={x for x in(m.get(_az)if _Q(m.get(_az),list)else())if _Q(x,str)};f&_RADAR_WARN and ex.setdefault('w',{}).__setitem__(sym,1);o='SMALL_CAP_DISCOVERY'in q or z<2e8,'LIQUIDITY_TIER_B'in q or u is not None and u<5e6,m.get(_L)not in(None,'',_aB)or'EQUITY_CAPTURE_OVERHANG'in f,'REVENUE_STEP_CHANGE'in f,'FCF_POSITIVE_CONFIRMED'in f;w=None if w is None or abs(e:=round(w,4))>=10000 else e;n.append([len(n)+1,sym,y,g,w,h,''.join(t for t,hit in zip('SLEJF',o)if hit),_enrich(m,sym,i,ex)])
  return{'v':1,_A:j,_x:n,**ex}if n else None
 except Exception:return None
_BNK_SYMS=frozenset(str(it[0]).upper()for t in _CAT.get('topics')or()for it in t.get('leaders')or()if _Q(it,list)and it);_TH_SHORT=_SU['th_short'];_bnk_key=lambda s:f'{u}.AS'if'.'not in(u:=str(s or'').strip().upper())and u not in _BNK_SYMS and f'{u}.AS'in _BNK_SYMS else u
UNSCREENED_ZH=_SU['w1']
def bottleneck_search_block(root,now,report=None,path=None):
 try:
  o=Path(path)if path is not None else Path(root)/_aD;doc=_rjc(o)if o.is_file()else{};h=_pool_asof(doc);e=_ymd(h)and 0<=(now.date()-D0(h)).days<=14
  if not e:
   h=str((report or{}).get(_k)or'')[:10]
   if not _ymd(h):return None
  US={_bnk_key(m.get(_c))for k in(_a7,_ao,_M,_av)for m in doc.get(k)or()if _Q(m,dict)and(m.get('filings_unscreened')or m.get(_cq)==_bN)}if e else set();pt=_try(lambda:{str(x).upper()for x in __import__('bottleneck_top20_v3').pending_targets(__import__('bottleneck_top20_v3').load_actions(Path(root)/_bK,today=now.date()))},set);b,dn={},_deny();dok=lambda m:(m.get(_aa)==_bP and m.get('archetype_basis')!='SYSTEM_ONE'or m.get('auto'))and str(m.get('sic')or'').strip()!='3861'
  def put(sym,st,rk,sc,yoy,gm,th,ind='',un=False):
   u=_bnk_key(sym)
   if u in b or u in pt or str(sym or'').strip().upper()in pt or len(b)>=200 or not re.fullmatch(_bS,u)or'_'in u:return
   ci=_clean_ind(str(ind or'').rpartition('・')[2][:16],dn);lb='C'if u in _BNK_SYMS else(ci if ci and re.search('[\u4e00-\u9fff]',ci)and not re.search('[A-Z0-9]+_[A-Z0-9]',ci)else _TH_SHORT.get(str(th or''),_cE))[:16]or _cE;lb=UNSCREENED_ZH if un or u in US else lb;rv=round(float(f),1)if(f:=finite_float(sc))is not None and 0.<=f<=1e2 else None;yv=round(float(j),4)if(j:=finite_float(yoy))is not None and abs(j)<10000 else None;gv=round(float(n),4)if(n:=finite_float(gm))is not None and-5.<n<5. else None;g=int(rk)if _Q(rk,int)and not _Q(rk,bool)and 1<=rk<=500 else None;b[u]=[st,g,rv,yv,gv,lb]
  for cat_pass in True,False:
   chk=lambda u,m:(lambda cu:cu in _BNK_SYMS if cat_pass else cu not in _BNK_SYMS and dok(m))(_bnk_key(u))
   if e:
    for i,m in enumerate((doc.get(_M)or())[:20],1):
     if _Q(m,dict)and chk(str(m.get(_c)or'').strip().upper(),m):au=m.get(_V)if _Q(m.get(_V),dict)else{};put(m.get(_c),'T',i,m.get(_R),m.get(_B),m.get(_K14),au.get(_aj),m.get(_at))
    for i,m in enumerate((doc.get(_ao)or())[:15],1):
     if _Q(m,dict)and chk(str(m.get(_c)or'').strip().upper(),m):put(m.get(_c),'R',i,m.get(_R),m.get(_B),m.get(_K14),_bd,m.get(_at))
    for i,m in enumerate((doc.get(_av)or())[:150],1):
     if _Q(m,dict)and chk(str(m.get(_c)or'').strip().upper(),m):au=m.get(_V)if _Q(m.get(_V),dict)else{};put(m.get(_c),'P',i,m.get(_R),m.get(_B),m.get(_K14),au.get(_aj),m.get(_at))
   if e:
    for m in doc.get(_a7)or():
     if _Q(m,dict)and chk(str(m.get(_c)or'').strip().upper(),m):put(m.get(_c),'P',None,m.get(_R),m.get(_B),m.get(_K14),m.get(_aj),m.get(_at),m.get(_cq)==_bN)
   if cat_pass:
    for r in((report or{}).get(_P)or())[:20]:
     if _Q(r,dict)and str(r.get(_i)or'').strip().upper()in _BNK_SYMS:put(r.get(_i),'P',None,None,((report.get(_T)or{}).get(r.get(_i))or{}).get(_B),None,_bd)
  return{'v':1,_A:h,_aw:b}if b else None
 except Exception:return None
EVENTS_MAX_AGE,EVENTS_PER_NAME,RECORD_MAX_AGE_DAYS,HEAT_MAX_AGE=timedelta(days=7),2,4,timedelta(days=7)
_EDGAR,NO_ROW_REASON=re.compile('^https://www\\.sec\\.gov/Archives/edgar/data/0*(\\d{1,10})/(\\d{18})/([A-Za-z0-9_.-]+)$'),_SU['no_row_reason'];SUFFIX_JURISDICTION={s:markets_registry()['.'+s]['code']for s in _SU['suf_jur']}
edgar_path=lambda url:f'{m[1]}/{m[2]}/{m[3]}'if _Q(url,str)and(m:=_EDGAR.match(url))else None;_load=_rj;layers=lambda root,now=None:{str(c[_c]).upper():[str(lay['id']),str(lay['name_zh'])[:24]]for lay in cp.layers_doc(root)[_bB]for c in lay[_bo]}
def f13(root,now,path=None):
 doc,b=_rj(path or root/_bG),{}
 if doc.get(_ce)!='COMPLETE'or offslot.stale_quarter(doc[_aQ][_aP],now)[_n]==_bg:return{}
 for d in[p['qoq']for p in doc[_aO]if p.get('qoq')]+list(doc['exits']):
  try:
   if d.get(_i)and d.get(_aR):f=d.get(_b3);e=d[_ca]+d.get(_cf,0)if d[_aR]!='EXIT'else d[_b7]+d.get(_b9,0);b[str(d[_i]).upper()]=[doc[_aQ][_aP],str(d[_aR]),None if f is None else round(float(f),4),round(float(e))]
  except(KeyError,TypeError,ValueError):pass
 return b
_K8_ITEMS=_rj(_REPO/'config/v352-8k-items-v1.json').get(_aw)or{}
def classify_filing_events(root,raw_events,now,f_recs=None):
 frs=f_recs if _Q(f_recs,dict)else _try(lambda:filing_records(root,now),dict);out=[]
 for e in raw_events or():
  if not _Q(e,dict):continue
  sym,pub,hl=str(e.get(_c)or'').upper(),str(e.get(_cl)or''),str(e.get('headline_zh')or'').strip();pd=D1(pub)
  if not sym or pd is None or not 0<=(now.date()-pd).days<=180:continue
  ep=edgar_path(e.get(_aM));ac=ep.split('/')[1]if ep and'/'in ep else'';fr=frs.get(sym)if _Q(frs,dict)else None
  if not hl or _SU['wc'] in hl or _SU['wd'] in hl:
   mt=next((f"8-K 項目 {it}｜{_K8_ITEMS[it]['zh']}"for it in str(e.get('items')or'').split(',')if it in _K8_ITEMS),None)
   if not mt and _Q(fr,dict):
    mt=next((f"8-K 項目 {it}｜{_K8_ITEMS[it]['zh']}"for fd,it,kp in fr.get('k8')or()if it in _K8_ITEMS and(ac in str(kp)if ac and kp else fd==pub)),None)or next((_SU['wp'] for fd,*_,op in fr.get('on')or()if(ac in str(op)if ac and op else fd==pub)),None)or next((_SU['fq'].format(fm) for fm,fd,mp in fr.get('ma')or()if(ac in str(mp)if ac and mp else fd==pub)),None)
    if not mt and _Q(at:=fr.get(_I),dict):mt=_SU['wl'] if _Q(ap:=at.get('p'),list)and len(ap)>=3 and ap[0]==pub else f'{sh[0]} 貨架註冊申報'if _Q(sh:=at.get('sh'),list)and len(sh)>=2 and sh[1]==pub else None
   if mt:hl=mt
   else:
    fm,ul=str(e.get('form')or'').strip().upper(),str(e.get(_aM)or'');sl=ul.rsplit('/',1)[len(ul.rsplit('/',1))-1].lower()[:48];dt=_SU['fj'].format(fm) if fm in('425','S-4','S-4/A','DEFM14A','PREM14A')else _SU['fm'].format(fm or'8-K') if any(t in sl for t in('ex99','press','earn','release','q1','q2','q3','q4'))else _SU['ws'] if fm=='MOPS_NOTICE'or sym.endswith(('.TW','.TWO'))else _SU['wv'] if sym.endswith(('.KS','.KQ'))else _SU['fy'].format(fm) if fm else _SU['wz']
    hl=dt
  out.append((sym,pub,hl[:40],ep,1 if e.get(_n)=='PRIMARY_REVIEWED'else 0))
 return out
def events(root,now,path=None):
 doc,d,sn=_rj(path or root/'data/cache/public_event_research_latest.json'),{},set()
 if not timedelta(minutes=-5)<=now-parse_utc_iso(doc[_aK])<=EVENTS_MAX_AGE:return{}
 for sym,pub,hl,ep,rv in classify_filing_events(root,sorted(doc.get(_ab)or(),key=lambda x:str((x or{}).get(_cl)or''),reverse=True),now):
  if(sym,pub,hl)not in sn and len(b:=d.setdefault(sym,[]))<EVENTS_PER_NAME:sn.add((sym,pub,hl));b.append([pub,hl,ep,rv])
 import nonus_events;d.update(nonus_events.seal_events(root,now,EVENTS_PER_NAME));return d
def audit_sealed_cards(root,report,quotes,metrics,serenity,now):
 fl=[]
 for r in report.get(_l)or():
  if not _Q(r,dict)or not(s:=str(r.get(_i)or'').upper()):continue
  q,mx,sr=((quotes or{}).get(s)or{}).get('q')if _Q(quotes,dict)else None,(metrics or{}).get(s)if _Q(metrics,dict)else None,(serenity or{}).get(s)if _Q(serenity,dict)else None
  if _Q(q,dict)and _Q(mx,dict)and mx.get('r2')==_D and _SU['we'] in str(q.get('on')or''):fl.append({_c:s,'issue':'FALSE_UNDER_2Y_WITH_CONTINUOUS_SHARES'})
  elif _Q(sr,dict)and _Q(c6:=sr.get('c6'),list)and(_aB in c6 or'UNKNOWN'in c6):fl.append({_c:s,'issue':'CONFIDENCE6_GAP','c6':c6})
 return{'checked':len(report.get(_l)or()),'flagged_count':len(fl),'flagged':fl[:5]}
def actions(root,now):
 import bottleneck_top20_v3 as ca,dynamic_pool as dp,global_universe as gu;doc=ca.load_actions(root/_bK,today=now.date());g,d=gu.cache_doc(root,'cache/sec_filings/latest.json').get(_K18)or{},now.date().isoformat();f={str(e[_aI]).upper():e for e in doc['entries']if e.get(_n)=='PENDING'};h={}
 for sym,n in ca.public_notes(doc,asof=now.date()).items():
  i=str(n.get(_aI)or'').upper()
  if n.get(_n)=='PENDING'and dp.pending_released(g,i,f.get(i,n),d):continue
  u=sym.upper();b=str(n.get('acquirer_symbol')or n.get('related_symbol')if sym==n[_aI]else n[_aI]);r=pos_float(n.get('exchange_ratio'));h[u]=[str(n[_S]),str(n[_n]),n.get('expected_close')or n.get('distribution_date'),b,edgar_path(n.get(_aM)),*([float(r)]if u==i and r else())]
 return h
def _cycle(row):
 if not _Q(row,dict)or _ar in row:return['no',str((row or{}).get(_ar)or NO_ROW_REASON)[:40]]
 b=next((x for x in row.get(_bk)or[]if x.get('role')=='BALANCED'),None)or next(iter(row.get(_bk)or[]),None)
 if b is None:return['no',_SU['no_strike_reason']]
 iv,d=b.get('iv'),b.get('delta');return['ok',str(row['expiry']),int(row['dte']),round(float(iv),4)if _Q(iv,(int,float))and not _Q(iv,bool)else None,round(float(d),3)if _Q(d,(int,float))and not _Q(d,bool)else None,b.get('delta_basis')]
def rights_reason(root,jurisdiction,sealed_reason):b=[p for p in _rj(root/'config/public-options-provider-candidates.json')['providers']if jurisdiction in p['jurisdictions']];d=next((p for p in b if p.get('runtime_enabled')),None)or next(iter(b),None);return[jurisdiction,d['id']if d else None,d['rights_status']if d else'NO_PROVIDER',sealed_reason]
def _adr_cycles(root,ticker,rows):
 f=_try(lambda:str(_rj(root/_aC)[_bv][ticker]['adr']).upper(),None,(OSError,ValueError,KeyError,TypeError))
 if f is None:return None
 b=rows.get(f)if _Q(rows.get(f),dict)else{};g={}
 for k,d in('w',_bD),('m',_bw):
  h=b.get(d);e=next((x for x in h.get(_bk)or[]if x.get('role')=='BALANCED'),None)if _Q(h,dict)else None
  if e and _Q(e.get('bid'),(int,float))and e['bid']>0 and _Q(e.get('oi'),(int,float))and e['oi']>=100:g[k]=_cycle(h)
 return{**g,'a':f}if g else None
def options(root,option_bodies,tickers,hv=None):
 g={}
 for key in OPTION_SHARD_KEYS:
  f=(option_bodies or{}).get(key)
  if _Q(f,str)and f:
   for t,b in(json.loads(f).get('options')or{}).items():g.setdefault(str(t).upper(),b)
 h={}
 for raw in tickers:
  t=raw.upper();d=t.rsplit('.',1)[1]if'.'in t else'';b=g.get(t)if _Q(g.get(t),dict)else{};blk=(hv or{}).get(t)
  if d in SUFFIX_JURISDICTION and not(d=='ST'and any(_Q(c,dict)and _ar not in c for c in(b.get(_bD),b.get(_bw)))):
   e=next((c[_ar]for c in b.values()if _Q(c,dict)and _ar in c),None);h[t]={'r':rights_reason(root,SUFFIX_JURISDICTION[d],str(e)[:40]if e else None)}
   if hv is not None:i=_adr_cycles(root,t,g)or{};h[t].update({k:v for k,v in(('w',i.get('w')or pub.hv_cycle(blk,pub.WEEKLY_HORIZON)),('m',i.get('m')or pub.hv_cycle(blk,pub.MONTHLY_HORIZON)),('a',i.get('a')))if v})
  else:
   w,m=_cycle(b.get(_bD)),_cycle(b.get(_bw))
   if hv is not None:
    if w[0]=='no':w=['nm',*m[1:]]if m[0]=='ok'else pub.hv_cycle(blk,pub.WEEKLY_HORIZON)or w
    if m[0]=='no':m=pub.hv_cycle(blk,pub.MONTHLY_HORIZON)or m
   h[t]={'w':w,'m':m,**({'v':hc}if hv is not None and w[0]=='nm'and(hc:=pub.hv_cycle(blk,pub.WEEKLY_HORIZON))else{}),**({'h':blk['hv']}if blk and any(c[0]in('ok','nm')and c[3]is None for c in(w,m))else{})}
 return h
filing_records=lambda root,now:{str(sym).upper():r for sym,r in(((offslot.load_fresh_cache(root,'sec_filings',now)or{}).get(_u)or{}).get(_K18)or{}).items()if _Q(r,dict)and r.get('u')and 0<=(now.date()-D0(r['u'])).days<=RECORD_MAX_AGE_DAYS}
def atm_reason(atm,market_cap):
 import global_universe as t09a;p=atm.get('p')
 if not(p and p[2]or atm.get('q')or atm.get('q0')):return None
 d=t09a.dilution_flags([{_I:True,'capacity_usd':p[3]if p and p[2]else None}],market_cap,None);b=next((f for f in d[_az]if f.startswith('ATM')),None);return[b,d['atm_pct_of_market_cap']]if b else None
_from_records=lambda key:lambda root,now:{sym:r[key]for sym,r in filing_records(root,now).items()if r.get(key)}
def radar_heat(root,now):
 f=((offslot.load_fresh_cache(root,'news_radar',now)or{}).get(_u)or{}).get('heat')or[]
 if not f:return{}
 b={}
 for e in offslot.parse_sec_universe((offslot.companyfacts_cache_dir(root)/_bX).read_bytes()):
  if e.get('tickers'):b.setdefault(int(e[_K]),str(e['tickers'][0]).upper())
 g={}
 for r in f:
  try:
   sym=b.get(int(r.get(_K,-1)));d=str(r.get('last_seen')or'')[:10]
   if sym and r.get('gate_ok')is True and re.fullmatch('\\d{4}-\\d{2}-\\d{2}',d)and 0<=(now.date()-D0(d)).days<=HEAT_MAX_AGE.days:g[sym]=[d,int(r['mentions']),int(r['n_sources']),1 if r.get('eight_k')else 0]
  except(AttributeError,KeyError,TypeError,ValueError):pass
 return g
_filing_sources=lambda:[('ma',_from_records('ma')),(_I,_from_records(_I)),('on',_from_records('on')),('k8',_from_records('k8')),('hm',radar_heat)]
def deep_cards(root,now,tickers,market_caps=None,option_bodies=None,hv=None):
 b=[('ly',layers),('f13',f13),('ev',events),('ca',actions),*_filing_sources(),('op',lambda r,n:options(r,option_bodies,tickers,hv)if option_bodies else{})];f={k:_try(lambda fn=fn:fn(root,now),dict)for k,fn in b};g={}
 for raw in tickers:
  t=raw.upper();dc={k:f[k][t]for k,_ in b if f.get(k,{}).get(t)}
  if not dc:continue
  if dc.get(_I)and(e:=_try(lambda d=dc[_I]:atm_reason(d,(market_caps or{}).get(t)))):dc={**dc,_I:{**dc[_I],'ab':e}}
  g[t]=dc
 return g
def badges(dc):d=dc or{};b=d.get(_I)or{};return[c for c,on in(('13F',bool(d.get('f13'))),('ATM',bool((b.get('p')or[0,0,0])[2]or b.get('q'))),('MA',bool(d.get('ma')or d.get('ca'))),('ORD',bool(d.get('on'))))if on]
KEEP,CONFIG=5,SCRATCH/_bI;COMPONENTS=tuple((k,l,tuple(p),ck,pk)for k,l,p,ck,pk in _CAT['rot_components']);_short=lambda name:str(name).split(' (')[0][:40];_hist_num=lambda v:float(v)if _Q(v,(int,float))and not _Q(v,bool)else None
_fmt=lambda key,raw:'無資料'if raw is None else f'{raw:+.1f}pp'if key=='inv'else f'{raw:+.1f}%';_formula=lambda:_try(lambda:_rj(CONFIG).get('strength_formula')or{})
def _entry(row,formula):
 e={}
 for key,_,path,d,b in COMPONENTS:f=_hist_num(functools.reduce(lambda cur,step:cur.get(step)if _Q(cur,dict)else None,path,row));g=formula.get(d);e[key]=[f,None if g is None else min(max(f or 0.,0.),g)*(formula.get(b,1.)if b else-1.)]
 return{'s':_hist_num(row.get('strength')),'c':e,**({'tb':tb}if(tb:=_hist_num(row.get('serenity_tiebreak')))is not None else{})}
def _why(before,after,qualified=True,unpriced=None):
 if not qualified:return _SU['why_unqual']
 if not _Q(after,dict)or not _Q(before,dict):return _SU['why_first']if _Q(after,dict)else _SU['why_nodata']
 d=[(abs(a[1]-b[1]),key,label,b[0],a[0])for key,label,*_ in COMPONENTS if _Q(b:=(before.get('c')or{}).get(key),list)and _Q(a:=(after.get('c')or{}).get(key),list)and len(b)==len(a)==2 and b[1]is not None and a[1]is not None and abs(a[1]-b[1])>1e-09]
 if not d:return _SU['w9'] if(before.get('s')!=after.get('s')or before.get('tb')!=after.get('tb'))else(unpriced or _SU['why_same'])
 _,key,label,rb,ra=max(d,key=lambda m:m[0]);return _SU['f2'].format(label,_fmt(key,rb),_fmt(key,ra))
def advance(prev,top5,industries,day,qualified=None):
 u,n,g=[t['id']for t in top5],{t['id']:_short(t[_aA])for t in top5},_formula();e=None if g else _SU['unpriced_err']if g is None else _SU['unpriced_nof'];q={str(r.get(_W)):_entry(r,g or{})for r in industries if _Q(r,dict)}
 if not(_Q(prev,dict)and prev.get('v')==1 and _Q(prev.get('ids'),list)and _Q(prev.get(_ab),list)):return{'v':1,_ay:day,'ids':u,_O:n,'figs':q,_ab:[]}
 b=list(prev[_ab])
 if u!=prev['ids']:
  j,d,f=prev['ids'],prev.get(_O)or{},prev.get('figs')or{};h,o=[i for i in u if i not in j],[i for i in j if i not in u];ev={'d':day,'in':[[i,n[i],_why(f.get(i),q.get(i),unpriced=e)]for i in h],'out':[[i,str(d.get(i,i)),_why(f.get(i),q.get(i),qualified is None or i in qualified,e)]for i in o]}
  if not h and not o:ev['mv']=[[i,n[i],j.index(i)+1,u.index(i)+1]for i in u if j.index(i)!=u.index(i)]
  b.insert(0,ev)
 return{'v':1,_ay:prev.get(_ay)or day,'ids':u,_O:{**(prev.get(_O)or{}),**n},'figs':q,_ab:b[:KEEP]}
block=lambda state:None if not state else{'v':1,_ay:state[_ay],_ab:state[_ab]}
def update(path,top5,industries,day,qualified=None):
 def _do():
  b=cp.safe_read_json(path)
  if not top5:return block(b)if _Q(b,dict)and b.get('v')==1 else None
  state=advance(b,top5,industries,day,qualified);cp.atomic_write_bytes(path,json.dumps(state,ensure_ascii=False).encode(),fsync_dir=False);return block(state)
 return _try(_do)
TICKER_MAP=SCRATCH/_a3;SUFFIX_MARKET={s[1:]:m[_al]for s,m in markets_registry().items()if s};ALIAS,NUM_ALIAS=re.compile('^[A-Z][A-Z0-9.-]{0,14}$'),re.compile('^(?:\\d{4}|\\d{6})$');_market=lambda symbol:SUFFIX_MARKET.get(symbol.rsplit('.',1)[1])if'.'in symbol else None
def _identity_rows(identity):
 # keyed by Yahoo symbol: exchange tickers differ (NOVO B, NG.) and repeat across venues
 from global_universe import identity_to_yahoo_symbol as yahoo;e={}
 for b in((identity or{}).get('symbol_shards')or{}).values():
  for d in b.get(_x,[]):
   if y:=yahoo(d[0],d[1],d[2]):e.setdefault(y,d)
 return e
def build(universe,identity=None,ticker_map=None,*,extra_symbols=None,numeric_aliases=False):
 d=ticker_map if ticker_map is not None else _try(lambda:_rj(TICKER_MAP),dict,(OSError,ValueError));b,n,e,h=_identity_rows(identity),{str(t).upper()for t in universe},{},{};n|={s for s in b if'.'not in s} # a US ticker is never an alias
 for g in'cashtags',_O:
  for key,w in(d.get(g)or{}).items():
   symbol=str(w[_c]).upper();e.setdefault(symbol,{'n':w.get(_aA),'x':w.get(_bs),'c':w.get(_z),_J:'REVIEWED'});x=str(key).upper().replace(' ','')
   if ALIAS.match(x)and x not in n:h.setdefault(symbol,set()).add(x)
 for symbol in n:
  if _market(symbol)is not None:e.setdefault(symbol,{'n':None,'x':None,'c':None,_J:_bu})
 for f in extra_symbols or():
  symbol=str(f or'').strip().upper()
  if symbol and _market(symbol)is not None and symbol not in e and len(e)<195:e[symbol]={'n':None,'x':None,'c':None,_J:'POOL'}
 # a bare code means the Taiwan company when one has it
 taiwan={str(d[0])for d in b.values()if d[2]=='TAIWAN'}
 y=[]
 for symbol,w in sorted(e.items()):
  i=_market(symbol)
  if i is None:continue
  j=symbol.rsplit('.',1)[0]
  if q:=b.get(symbol):w={'n':q[9][0]if len(q)>9 and q[9]else pub.build_zh_names.tw_zh(q)if q[2]=='TAIWAN'else str(q[4]or'').translate(pub.build_zh_names.S2T)if q[2]in('CHINA_SHANGHAI','CHINA_SHENZHEN')else q[4],'x':q[1],'c':q[7],_J:'ID_SHARD'if w[_J]==_bu else'POOL+ID_SHARD'if w[_J]=='POOL'else _b4}
  u=j.upper();o=h.get(symbol,set())|({u}if ALIAS.match(u)and u not in n else set())|({u}if numeric_aliases and NUM_ALIAS.match(u)and not(len(u)==4 and 1900<=int(u)<=2100)and u not in n and(i=='TAIWAN'or u not in taiwan)else set());y.append({'s':symbol,'a':sorted(o-{symbol}),'n':str(w['n']or symbol)[:40],'x':str(w['x']or'?')[:24],'c':str(w['c']or'?')[:4],'k':i,'i':None,'cv':int(symbol in n),_J:w[_J]})
 return{'v':1,_x:y[:195]}
RECEIPT,SCHEMA,OUTCOME,_R4=Path('config/serenity-r5-receipt-v1.json'),'serenity-r5-receipt-v1','EXC12M','serenity-r4-receipt-v1';_r5_num=lambda v:_Q(v,(int,float))and not _Q(v,bool)and math.isfinite(v)
def oos_from_receipt(receipt):
 if receipt.get(_G)not in(SCHEMA,_R4)or not _Q(receipt.get('kept'),list)or not receipt['kept']:return None
 d=(receipt.get('backtest')or{}).get('rules')or{};e=[]
 for g in receipt['kept']:
  b=d.get(g)
  if not _Q(b,dict)or not(receipt[_G]==_R4 or b.get('verdict')=='KEPT'and b.get('expect')=='higher'):continue
  f=(((b.get('outcomes')or{}).get(OUTCOME)or{}).get('PRIMARY')or{}).get('test')or((b.get('treatments')or{}).get('EXCLUDE_TERMINAL')or{}).get('test')or{};q=f.get('quarters_with_spread')
  if f.get('enough')is True and _r5_num(f.get('mean_spread'))and _Q(q,int)and not _Q(q,bool)and q>=1:e.append((float(f['mean_spread']),q))
 if not e:return None
 h=sum(s for s,_ in e)/len(e)*100;return[round(h,1),min(q for _,q in e)]if abs(h)<10000 else None
display=lambda root,receipt=None:_try(lambda:{'oos':oos,**({'on':doc['run_on']}if D1(doc.get('run_on'))else{})}if _Q(doc:=receipt if receipt is not None else _rj(p if(p:=Path(root)/RECEIPT).is_file()else Path(root)/'config'/f'{_R4}.json'),dict)and(oos:=oos_from_receipt(doc))else None);blocks347=blocks349=sys.modules[__name__];S=_REPO
RUN,U_OUT=S/'data/v342-sec-core/run-data',S/_bQ
def read(path):p=path.resolve();cp.req(p==S or S in p.parents,'INPUT_OUTSIDE_INSTALLED_RUNTIME',RuntimeError);return json.loads(p.read_text(_j))
U_sha,canon=lambda p:cp.sha256_hex(p.read_bytes()),lambda v:cp.canon_bytes(v,ensure_ascii=False,allow_nan=False).decode()
def U_main():
 sys.path.insert(0,str(S/'scripts'));H=cp.layers_doc(S)[_bB];w,u,y=read(RUN/'identity.json'),read(RUN/'eligible.json'),read(RUN/_a9);E=w.get('originals_snapshot');o=sorted(set(E))if _Q(E,list)and E and all(_Q(x,str)for x in E)else sorted({x[_c]for l in H for x in l[_bo]});N,q,A=len(o),{x[_i]:x for x in w['selected']},{x[_i]:x for x in u[_aw]};assert 20<=N<=80 and 20<=len(q)<=N and 20<=len(A)<=len(q)and set(A)<=set(q)<=set(o)and len(y[_P])==20;z=[]
 for t in o:
  st=_a6 if t in A else'SEC_IDENTITY_NO_BOUND_ANNUAL_FACTS'if t in q else'SEC_US_LISTING_IDENTITY_UNVERIFIED';row={_i:t,'state':st,'research_layer_only':True,'quote_state':_br,_aV:None,'sec_us_listing_identity_established':t in q}
  if t in q:row[_bs]=q[t][_bs]
  if t in A:a=A[t];assert a[_a4]is True and a[_bU]is True;row.update({k:a[k]for k in(_ai,_bc,_bh,_bb,_v,_y)},accession_crosschecked=True,both_revenue_operands_sec_bound=True)
  z.append(row)
 j=[]
 for i,r in enumerate(y[_P],1):assert r['rank']==i and r[_i]in A and r[_aL]==_br and r[_cv]is None and r[_cw]is None;assert r[_bZ]is True and r['original_score_parts']['renorm_denominator']==75 and r[_a4]is True and r[_bU]is True;j.append({'rank':i,_i:r[_i],_R:r[_R],_aG:r[_aG],_ai:r[_ai],_bc:r[_bc],'annual_revenue_usd':r['revenue_usd'],'prior_annual_revenue_usd':r['prior_revenue_usd'],_v:r[_v],_y:r[_y],_bh:r[_bh],_bb:r[_bb],_a4:True,_bZ:True,'no_quote_method':'B34_SEC_ONLY_EXPLICIT_NO_QUOTE_V1',_aL:_br,_cv:None,_cw:None,'market_cap':None,'long_term_return':None})
 B={st:sum(x['state']==st for x in z)for st in _SU['u_states']};assert sum(B.values())==N and B[_a6]==len(A)and len({x[_i]for x in j})==20;e,g=max(x[_v]for x in A.values()),max(x[_y]for x in A.values());n,b,d=w[_aK],u[_aK],100000;f={t:row[_T]for t,row in sorted(A.items())if _Q(row.get(_T),dict)}
 if(RUN/_b1).is_file():
  try:
   F=read(RUN/_b1)
   for t,qb in sorted((F.get('sec_only_quarterly')or{}).items()):
    if t not in f and _Q(qb,dict)and qb.get(_n)=='OK'and _Q(qb.get(_T),dict):f[t]=qb[_T]
  except(OSError,ValueError,KeyError,TypeError):pass
 report={**_SU['u_rep'],_k:y['computed_at'],'source_report_sha256':U_sha(RUN/_a9),'coverage':{**_SU['u_cov'],'frozen_industry_layer_count':len(H),'screened_symbol_count':N,'sec_listing_identity_count':len(q),'annual_two_period_sec_bound_count':len(A),'sec_identity_without_bound_annual_count':len(q)-len(A),'unverified_sec_listing_identity_count':N-len(q),'typed_status_count':N,'sec_identity_retrieved_at':n,'sec_annual_retrieved_at':b,'latest_annual_filed_at':e,'latest_annual_period_end':g},_l:z,_P:j,_K18:j}
 for h in[f,{r[_i]:f[r[_i]]for r in j if r[_i]in f}]if f else():
  G={**report,_T:h}
  if len(canon(G).encode())<=d:report=G;break
 path=U_OUT/_bO;_wr(path,canon(report)+'\n');print(json.dumps({_G:'R1_SEC_COHORT','screened':N,'sec_listing':len(q),'annual_bound':len(A),'ranked':len(j),'options':'UNCHANGED_OUT_OF_SCOPE'}))
if __name__=='__main__':U_main();main()
