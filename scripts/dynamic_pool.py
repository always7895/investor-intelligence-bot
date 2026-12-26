#!/usr/bin/env python3
"v3.5.9 dynamic pool (owner D5, 2026-12-01): Top20 + 10 buffer names under Serenity logic (Windows side only).";from __future__ import annotations;
_Af=isinstance
_A,_B,_E,_G,_I,_J,_K,_L,_M,_N,_O,_P,_R,_S,_T,_V,_W,_Y,_av,_aw,_ay,_az,_aA,_aB,_aC,_aD,_aE,_aF,_aG,_aH,_aI,_aJ,_aK,_aL,_aM,_aN,_aO,_aP,_aQ,_aR,_aS,_aT,_aU,_aV,_aW,_aX,_aY,_a0,_a2,_a3,_a4,_a5,_a6,_a7,_a8,_a9,_ba,_bb,_bc,_bd,_be,_bf,_bg,_bh,_bi,_bj,_bk,_bl,_bm,_bn,_bo,_bp,_bq,_br,_bs,_bt,_bu,_bv,_bw,_bx,_by,_bz,_bA,_bB,_bC,_bD,_bE,_bF,_bG,_bH,_bI,_bJ,_bK,_bL,_bM,_bN,_bO,_bP,_bQ,_bR,_bS,_bT,_bU,_bV,_bW,_bX,_bY,_bZ,_b0,_b1,_b2,_b3,_b4,_b6,_b7,_b8,_b9,_ca,_cb,_cc,_cd,_ce,_cf,_cg,_ch,_cj,_ck,_cl,_cm,_cn,_co,_cp,_cq,_cr,_cs,_cu,_cv,_cw,_cx,_cy,_cz,_cA,_cB,_cC,_cD,_cE,_cF,_cG,_cH,_cI,_cJ,_cK,_cL,_cM,_cN,_cO,_cP,_cQ,_cR,_cS,_cT,_cU,_cV,_cW,_cX,_cY,_cZ,_c0,_c1,_c2,_c3,_c5,_c6,_c7,_c8,_c9,_da,_db,_dc,_dd,_de,_df,_dh,_di,_dj,_dk,_dl,_dm,_dn,_do,_dp,_dq,_dr,_ds,_K14,_K18,_K35,_K45,_U17,_U36,_U38,_U5,_U6,_U9,_q0,_q1,_q3,_a1='symbol','val','score','end','days','archetype','yoy','quarter_end','order','exit_reason','shares_yoy','flags','eligible','market','gross_margin','phase','name','revenue_ttm','facts','unit','industry','layer','gates','sic','serenity_audit','cache','ready','revenue_ttm_usd','revenue_yoy','config','gross_margin_change','currency','basis','revenue_yoy_prev','top_n','stale','rpo_yoy','exited','asof','size','nonsec_symbols','model_version','static_layers','wait_reason','entered_on','rotation','members','units','cash','nonsec_fetched','liquidity','sbc_ttm','us-gaap','records','ubd','dilution_pct_policy_key','rotation_subindustries','lead_confidence','global_top20','basis_period','entry_codes','pit_version','ifrs-full','sic_group','price_ok','fcf_ttm','quarter','name_zh','cap_s','pit_u','names','_bst','_pcx','__CORPORATE_ACTIONS_CORRUPT__','evicted_keep_days','us_prefilter_top','halt_max_days_5d','discovery_radar','layer_evidence','dividends_ttm','buyback_ttm','_sorted_ok','upstream','has_atm','symbols','ytd_yoy','gp_run','phases','dv_ok','pq_gw','start','meta','rank','form','_nsl','min_median_dollar_volume_usd','quarterlyTotalRevenue','revenue_acceleration','lead_confidence_for','revenue_ttm_min_usd','filings_unscreened','atm_pct_policy_key','disclosure_regime','tw_monthly_feeds','lead_confidences','late_notices_12m','short_term_debt','global_coverage','global_identity','long_term_debt','phase_excluded','offerings_12m','duplicate_of','shares_flags','q_sales_pct','_lead_links','shares_eff','candidates','net_income','evicted_on','fresh_days','cold_start','halted_5d','_ns_meta','fx_rates','cap_pct','cfo_ttm','changes','evicted','_us_bst','filings','payload','ytd_twd','loaded','streak','schema','buffer','_ns_fa','%Y%m%d','sector','SELECT sig, payload FROM run_memo WHERE k = ?','data/cache/nonsec_fundamentals/latest.json','EntityCommonStockSharesOutstanding','supply-chain-lead-graph-v1.json','atm_quarterly_sales_block_pct','corporate-actions-v1.json','intangibles_ex_gw_delta','acquisition_window_days','distress_net_debt_to_oi','short_term_investments','option-adr-map-v1.json','borderless_global_mode','bottleneck_watchlist','killer_window_days','annualTotalRevenue','interest_expense','nonus_bases_full','yoy_confirm_min','archetype_basis','period_days_min','period_days_max','sic_specific_zh','waiting_global','sloan_cont_ops','lead_telemetry','fallback_names','tw_min_yoy_pct','owner_fcf_ttm','inventory_yoy','capture_score','metric_driver','verified_asof','reportedValue','split_events','total_assets','global-top20','usd_per_unit','collected_at','shares_basis','generated_at','has_q_sales','thesis_type','gate_reason','industry_id','atm_cap_pct','nonus_bases','min_adv_usd','last_scores','_cache_lock','ebitda_ttm','fcf_margin','fetched_at','last_ranks','thresholds','filed','equity_capture','quality','global_pit','cash_i','INSERT OR REPLACE INTO run_memo VALUES (?,?,?)','liquidity_window','data','cik','rows','YOY_NOT_CONFIRMED_2Q','ILLIQUID','NO_PRICE_DATA','goodwill_impairment_loss'
_C,_D,_F,_H,_Q,_U,_X,_Z,_0,_1,_2,_3,_4,_5,_6,_7,_8,_9,_AA,_AB,_AC,_AD,_AE,_AF,_AG,_AH,_AI,_AJ,_AK,_AL,_AM,_AN,_AO,_AP,_AQ,_AR,_AS,_AT,_AU,_AV,_AW,_AX,_AY,_AZ,_Aa,_Ab,_Ac,_Ad,_Ae='EQUITY_CAPTURE_OVERHANG','REVENUE_TTM_BELOW_MIN','STRUCTURAL_DISQUALIFIER','OPERATING_LEVERAGE_CONFIRMED','FCF_POSITIVE_CONFIRMED','ENERGY_COMMODITY_CYCLICAL','RECEIVABLES_OUTPACING_REVENUE','COLD_START_FILINGS_UNSCREENED','CASH_CONVERSION_WEAK','INVENTORY_OUTPACING_REVENUE','NON_OPERATING_FINANCIAL_SIC','INFLECTION_BRIDGE_CONFIRMED','DELISTING_OR_DEREGISTRATION','GROSS_MARGIN_CONTRACTING','GROSS_PROFIT_NONPOSITIVE','FX_DEVALUATION_DEFLATED','AUDITOR_CHANGE_8K_401','NON_OPERATING_INTEREST_WINDFALL','SERIAL_ATM_OVERHANG','INSUFFICIENT_QUARTER_HISTORY','ATM_SALES_OVERHANG','CYCLICAL_PEAK_TRAP','US','ACQUISITION_DRIVEN','PER_SHARE_COMPOUNDING_RELIEF','IMPAIRMENT_8K_206','NO_REVENUE_BASIS','PREPAYMENT_RPO_CONFIRMED','SEVERE_FCF_BURN_UNFUNDED','ENTER_OUTSCORED','USD','REVENUE_CONCEPT_PARTIAL','WORKING_CAPITAL_STRESS','INTEREST_COVERAGE_WEAK','GOODWILL_ROLLUP_STRESS','LOW_MARGIN_GROWTH_DRAG','FPI_ANNUAL','FPI_QUARTERLY_OVERLAY','INITIAL','ATM_CAPACITY_UNKNOWN','DESTROYED','ORDER_PREPAY_LEADING','COLD_START_NO_BARS','LATE_FILING_NOTICE','MATERIAL_OVERHANG','SHELL_OR_SPAC_SIC','V5_CONTINUOUS','ENTER_VACANT','NONE'
import argparse,copy,hashlib,itertools,json,marshal,math,os,re,sys,threading;from contextlib import nullcontext;from functools import cached_property;from datetime import date,datetime,timedelta,timezone;from pathlib import Path;from statistics import median;from typing import Any;SCRIPT_DIR=Path(__file__).resolve().parent;sys.path.insert(0,str(SCRIPT_DIR))if str(SCRIPT_DIR)not in sys.path else None;import core_primitives as cp;_DO,_FF,_PF,_TC=cp._day_ord,cp.finite_float,cp.pos_float,cp.try_call;_utd=lambda:datetime.now(timezone.utc).date();ROOT=SCRIPT_DIR.parent;CONFIG,POLICY,ACTIONS,POOL_FILE,LEDGER_FILE,SCHEMA,ENTRY_CODES=ROOT/_aH/"dynamic-pool-v1.json",ROOT/_aH/"thesis-phase-policy-v1.json",ROOT/_aH/_cE,"active_pool.json","active_pool_ledger.json","active-pool-v1",(_AU,_AL,_Ad);_k=frozenset((_8,_AH,_1,_X,_0,_AV,_AC,_AA,"SBC_MASKED_FCF","CAPEX_BLOAT_LOW_IROIC"));_CAP_TAGS=(_by,((_a6,"PaymentsForRepurchaseOfCommonStock"),(_bg,"PaymentsToAcquireOrRedeemEntitysShares"))),(_bx,((_a6,"PaymentsOfDividends"),(_a6,"PaymentsOfDividendsCommonStock"),(_bg,"DividendsPaidClassifiedAsFinancingActivities")));_pos_finite,canon,atomic_write,_STAT_CACHE=lambda v:_PF(v)is not None,lambda value:cp.canon_bytes(value,newline=True),cp.atomic_write_bytes,{}
load_config=lambda p=CONFIG:copy.deepcopy(v)if(v:=cp.stat_memo(Path(p),_STAT_CACHE,16,cp.rjson))is not None else cp.rjson(Path(p))
def _buffett_fields(m,fx,ru,fb=None):
 o,fb={},fx if fb is None else fb;g=lambda k:_FF(m.get(k));sd,ld=g(_bY),g(_b1)
 rv=g("roic");rv=m["ebit_ttm"]*.79/ic if rv is None and m.get("ebit_ttm")is not None and(ic:=g("invested_capital"))and ic>0 else rv
 if rv is not None:o["roic"]=round(rv,4)
 if(v:=g(_c0))is not None and fx:
  o[_c0]=u=v*fx
  if _PF(ru):o["owner_fcf_margin"]=round(u/ru,4)
 if(v:=g(_a2))is not None and fb and(sd is not None or ld is not None or not(g(_cO)or 0)):o["net_cash_usd"]=round((v+(g(_cI)or 0)-(sd or 0)-(ld or 0))*fb,2)
 if _PF(e:=m.get("ev_usd"))and _PF(p:=m.get("gp_run_usd")):o["ev_to_gp"]=round(e/p,2)
 if(v:=g("interest_coverage"))is not None:o["interest_coverage"]=round(v,2)
 return o
_dattr=lambda o,a,d=None:v if _Af(v:=getattr(o,a,None),dict)else{}if d is None else d;_ah=lambda blob,tags:{t:json.JSONDecoder().raw_decode(a,m.end()-1)[0]for t in tags if(m:=re.compile(rf'"{re.escape(t)}"\s*:\s*\{{').search(a,g.end()))}if(g:=re.search(r'"us-gaap"\s*:\s*\{',a:=blob.decode()))else{}
def pending_released(fls,s,v,d_iso):
 """CE-V14-35 dual-PIT release of a pending M&A target: delisted or deregistered by d_iso AND a completion notice after the
 announcement (US: 8-K item 2.01/3.01/5.01; non-US listings: a verified closing notice row [date, True]).""";ok,a=lambda r:_Af(r,(list,tuple))and len(r)>=2,str(v.get("announced_on")or"")
 if not _Af(fr:=(fls or{}).get(str(s or"").upper()),dict)or not any(ok(r)and str(r[0])==_4 and str(r[1])<=d_iso for r in fr.get("kl")or()):return False
 if v.get("target_market",_AE)==_AE and"."not in str(s):return any(ok(r)and a<str(r[0])<=d_iso and{"2.01","3.01","5.01"}&{i.strip()for i in str(r[1]).split(",")}for r in fr.get("k8")or())
 return any(ok(r)and a<str(r[0])<=d_iso and r[1]is True for r in fr.get("closing")or())
def filed_targets(filings,doc,day):
 """Pending merger targets by their own filings after the last end of a deal (me): the signing, a letter (ml) or the proxy the collector read
 (mt), or an unread proxy row without an S-4 beside it.
 A registry entry of any status decides for its target."""
 known={str(e["target_symbol"]).upper()for e in doc["entries"]if e.get("kind")!="DISTRIBUTION"};out={}
 for s,r in filings.items():
  if not _Af(r,dict)or s in known:continue
  me=r.get("me")or();end=max((x[0]for x in me if x[1]in("CLOSED","TERMINATED")and x[0]<=day),default="")
  rows=[x for x in(r.get("mt"),r.get("ml"))if x]+[["8-K",x[0],x[2],1]for x in me if x[1]=="SIGNED"and not((ml:=r.get("ml"))and not ml[-1]and ml[1]>=x[0])and(r.get("mt")or ml or _DO(day)-_DO(x[0])<=150)] # its own letter names another company: it is the buyer
  rows=[x for x in rows or[[*x[:3],1]for x in r.get("ma")or()if x[0]in("DEFM14A","PREM14A","SC 14D9")and not any(y[0]=="S-4"for y in r["ma"])]if str(x[1])>end]
  if any(x[3]and str(x[1])<=day for x in rows):out[s]={"announced_on":min(str(x[1])for x in rows)}
 return out
def _joined(old,new,cik):
 """The facts a company filed under its former and its present SEC number."""
 if not old:return new
 out={**old,**(new or{}),_U6:cik,_av:{}}
 for doc in(old,new or{}):
  for tax,tags in(doc.get(_av)or{}).items():
   for tag,body in tags.items():
    for unit,rows in(body.get("units")or{}).items():out[_av].setdefault(tax,{}).setdefault(tag,{"units":{}})["units"].setdefault(unit,[]).extend(rows)
 return out
class Inputs:
 def __init__(self,root,tw_dir=None,cfg=None,bars_overlay=None,fast_cache_dir=None):import global_universe as gps;self.root,self.cfg=Path(root),cfg or load_config();d=self.root/_U5/_aD;a=lambda name:gu.cache_doc(self.root,f"cache/{name}");self.records,self.filings=a("sec_universe/latest.json").get(_a7,{}),a("sec_filings/latest.json").get(_a7,{});self.bars_dir,self.facts_dir,self.pit_dir,self.bars_overlay=d/"universe_prices"/"bars",self.root.parent/"Cache"/"sec_companyfacts"/"ciks",self.root.parent/"Cache"/"sec_pit",Path(bars_overlay)if bars_overlay else None;self.fast_dir,self._fast_explicit,self._pec,self._tails=gu.pec_dir(self.root,fast_cache_dir),bool(fast_cache_dir or os.environ.get("II_FAST_CACHE_DIR")),None,{};e=a("nonus_revenue/latest.json");self.nonus_bases_full={str(k).upper():v for k,v in(e.get("bases")or{}).items()if _Af(v,dict)};self.tw_months={str(k).upper():v for k,v in(e.get("tw_months")or{}).items()if _Af(v,dict)};self.nonus_bases=set(self.nonus_bases_full);g=a("prices/latest.json");self.fx_rates={_AM:1.}|{str(c).upper():float(i[_da])for c,i in((g.get("fx")or{}).get("rates")or{}).items()if _Af(i,dict)and _pos_finite(i.get(_da))};self.price_currencies={str(s).upper():str(i[_aJ]).strip()for s,i in(g.get(_bC)or{}).items()if _Af(i,dict)and _Af(i.get(_aJ),str)and str(i.get(_aJ)).strip()};self.global_identity,self.global_identity_counts=gu.load_global_identity_roster_file(d/"identity_shards_latest.json");self.news_radar_ciks={int(r[_U6])for r in a("news_radar/latest.json").get("heat")or[]if _Af(r,dict)and r.get("gate_ok")is True and("sec_8k"in(s:={*(r.get("sources")or())}-{"serenity"})or len(s)>=2)and _Af(r.get(_U6),int)};cf=a("sec_companyfacts/latest.json").get("ciks")or{};self.companyfacts_collected={str(k):str(v.get(_db)or"")[:10]for k,v in(cf.items()if _Af(cf,dict)else())if _Af(v,dict)and v.get(_db)};self.phases=_macro_phases(self.root);self._init_lead_graph();self.static_layers,self.rotation_subindustries,self._pending_cache=self._static_layers(),self._rotation_subindustries(),{};self.pending,self.limits,self.tw_rows=self.pending_for(_utd()),dict(cp.stat_memo(POLICY,_STAT_CACHE,8,lambda p:cp.rjson(p)[_ds],None)or cp.rjson(POLICY)[_ds]),self._tw_rows(tw_dir)if tw_dir else[];self.fallback_names,self._cache_lock,self._facts,self._bars,self._bulk_acq,self._filed_cache,self.global_pit=_l(self),threading.RLock(),{},{},{},{},gps.open_runtime_store(self.root)
 def close(self):
  a=getattr(self,_K45,None);self.global_pit=None
  if a is not None:a.close()
  if pc:=self.__dict__.get("_pec"):pc["c"].close()
  self._pec=False
 __enter__,__exit__=lambda self:self,lambda self,*_exc:self.close();_nonsec_doc=lambda self:t11.cache_doc(self.root,"cache/nonsec_fundamentals/latest.json")
 def _nonsec_meta(self):
  if _cg not in self.__dict__:a=cp.safe_read_json(self.root/_cA,{},encoding="utf-8-sig");self.__dict__[_cg]=a[_cp]if _Af(a,dict)and _Af(a.get(_cp),dict)else a if _Af(a,dict)else{}
  return self.__dict__[_cg]
 def nonsec_for_market(self,mkt):
  if _aS in self.__dict__:return{str(k).upper():v for k,v in(self.__dict__[_aS]or{}).items()if _Af(v,dict)}
  m=str(mkt or _AE).upper();a=self.__dict__.setdefault("_ns_mkt",{})
  if m not in a:
   c=self._nonsec_meta()
   if c.get("sharded")is True:d={k:v for k,v in gu.merge_nonsec_shards(self.root/"data/cache/nonsec_fundamentals/latest.json",c,{m})["symbols"].items()if gu.market_code_of(k)==m}
   else:d=c.get(_bC)
   a[m]={str(k).upper():v for k,v in(d.items()if _Af(d,dict)else())if _Af(v,dict)}
  return a[m]
 def nonsec_fetched_at(self,sym):
  if _a3 in self.__dict__:return(self.__dict__[_a3]or{}).get(sym)
  if _cw not in self.__dict__:fa=self._nonsec_meta().get(_dq);self.__dict__[_cw]={str(k).upper():str(v)[:10]for k,v in(fa.items()if _Af(fa,dict)else())}
  return self.__dict__[_cw].get(sym)
 nonsec_symbols=cached_property(lambda self:self.__dict__.setdefault(_bM,{}).setdefault(_aS,(lambda ns:{str(k).upper():v for k,v in(ns.items()if _Af(ns,dict)else())if _Af(v,dict)})(self._nonsec_doc().get(_bC,{}))));nonsec_fetched=cached_property(lambda self:self.__dict__.setdefault(_bM,{}).setdefault(_a3,(lambda fa:{str(k).upper():str(v)[:10]for k,v in(fa.items()if _Af(fa,dict)else())})(self._nonsec_doc().get(_dq))));tw_u4_ready=cached_property(lambda self:(lambda pos_cnt:self.nonus_bases|{s for s,a in self.nonsec_for_market("TW").items()if s.endswith((".TW",".TWO"))and(pos_cnt(a,_bO)>=4 or pos_cnt(a,_cN)>=2)})(lambda s,k:sum(1 for r in s.get(k)or[]if _Af(r,dict)and _Af((r.get(_c6)or{}).get("raw"),(int,float))and r[_c6]["raw"]>0)));pec=lambda self:cp.within(self._cache_lock,lambda _:self._pec if self._pec is not None else[setattr(self,"_pec",_TC(lambda:gu.pec_open(self.fast_dir,self.root,gu.engine_sig(self.cfg,self.limits,self.root))if self.fast_dir is not None and not self.bars_overlay and(self._fast_explicit or(self.fast_dir/gu.PEC_DB).is_file()or len(os.listdir(self.pit_dir))>50)else None,None)or False),self._pec][-1])or None;bar_stats=lambda self:self.__dict__[_bp]if _bp in self.__dict__ else self.__dict__.setdefault(_bp,_TC(lambda:{e.name.upper():[(s:=e.stat()).st_mtime_ns,s.st_size,e.path]for e in os.scandir(self.bars_dir)if e.name.endswith(".json")},{},OSError));us_cache=lambda self:self.__dict__[_bq]if _bq in self.__dict__ else self.__dict__.setdefault(_bq,_TC(self._us_cache_open)if self.pec()else None)
 def _us_cache_open(self):
  from concurrent.futures import ThreadPoolExecutor;pc=self.pec();c=pc["c"];a=lambda:_TC(lambda:{int(e.name[3:13]):((s:=e.stat()).st_mtime_ns,s.st_size)for e in os.scandir(self.pit_dir)if gu.RECORD_FILE.fullmatch(e.name)},{},OSError);d=lambda:_TC(lambda:{int(e.name[3:13]):[(s:=e.stat()).st_mtime_ns,s.st_size]for e in os.scandir(self.facts_dir)if len(e.name)==18 and e.name.startswith("CIK")and e.name.endswith(".json")and e.name[3:13].isdigit()},{},OSError)
  with ThreadPoolExecutor(max_workers=3)as ex:fb,fp,ff=ex.submit(self.bar_stats),ex.submit(a),ex.submit(d);i,st,cf=fb.result(),fp.result(),ff.result()
  us={n[:-5]:v for n,v in i.items()if"."not in n[:-5]};f={k:(m,z)for k,m,z in c.execute("SELECT symbol, mtime_ns, fsize FROM us_bars_tail")};b,g=[k for k,v in us.items()if f.get(k)!=(v[0],v[1])],[(k,)for k in f if k not in us];h=cp.within(ThreadPoolExecutor(max_workers=8),lambda ex:list(ex.map(lambda k:(lambda rows:(k,us[k][0],us[k][1],rows[-1][0]if rows else 0,len(rows or()),gu._pz(rows)))(_TC(lambda:_x(Path(us[k][2]),30),None,(OSError,ValueError))),b)))if b else[]
  if h or g:gu._pec_w(c,lambda cc:(cc.executemany("DELETE FROM us_bars_tail WHERE symbol = ?",g),cc.executemany("INSERT OR REPLACE INTO us_bars_tail VALUES (?,?,?,?,?,?)",h)))
  self._tails.update({k:t for k,m,z,t in c.execute("SELECT symbol, mtime_ns, fsize, tail_json FROM us_bars_tail")if us.get(k,(None,None))[:2]==[m,z]});self._tails.update({r[0]:r[5]for r in h});return{"st":st,_bJ:{},_U9:{},_cr:False,"new":[],"e":pc["e"],"c":c,"ub":{},_a8:set(),"cf":cf}
 us_flush=lambda self:_TC(lambda:(x:=self.__dict__.get(_bq))and(x[_a8]and t11._pec_w(x["c"],lambda c:(c.executemany(_U36,[(f"ub|{d}",x["e"],t11._pz(x["ub"][d]))for d in sorted(x[_a8])]),c.execute("DELETE FROM run_memo WHERE k LIKE 'ub|%' AND k NOT IN (SELECT k FROM run_memo WHERE k LIKE 'ub|%' ORDER BY k DESC LIMIT 3)"),x[_a8].clear())),True)and x["new"]and(a:=x["new"],e:={k for k,_s,f,_w,_b in a if f is not None},x.__setitem__("new",[]),t11._pec_w(x["c"],lambda c:(c.executemany("INSERT OR REPLACE INTO us_cik_meta VALUES (?,?,?,?)",[(k,s[0],s[1],json.dumps(f))for k,s,f,_w,_b in a if f is not None]),c.executemany("DELETE FROM us_pit_eval WHERE cik = ? AND (mtime_ns != ? OR fsize != ?)",sorted({(k,s[0],s[1])for k,s,_f,_w,_b in a})),c.executemany("DELETE FROM us_pit_eval WHERE cik = ?",[(k,)for k in sorted(e)]),[x[_U9].pop(r)for r in[r for r in x[_U9]if r[0]in e]],c.executemany("INSERT OR REPLACE INTO us_pit_eval VALUES (?,?,?,?,?,?)",[(k,w,x["e"],s[0],s[1],b)for k,s,_f,w,b in a]),c.executemany("DELETE FROM us_pit_eval WHERE cik = ? AND engine_sig = ? AND filed_wm NOT IN (SELECT filed_wm FROM us_pit_eval WHERE cik = ? AND engine_sig = ? ORDER BY filed_wm DESC LIMIT 4)",[(k,x["e"],k,x["e"])for k in sorted({r[0]for r in a})]),c.execute(t11._PEC_PRUNE.format("us_pit_eval")))),x[_bJ].update({k:(s[0],s[1],json.dumps(f))for k,s,f,_w,_b in a if f is not None}),x[_U9].update({(k,w):b for k,s,_f,w,b in a})),None);by_ticker=lambda self:self.__dict__.get("_by_t")or self.__dict__.setdefault("_by_t",{t:int(k)for k,r in _dattr(self,_a7).items()if _Af(r,dict)and r.get("t")and str(k).isdigit()for t in(("GOOG","GOOGL")if r["t"]in("GOOG","GOOGL")else(str(r["t"]).upper(),))});_fund_signals=lambda self,day_iso:(lambda pc:self._fund_signals_raw(day_iso)if not pc or(sg:=_TC(lambda:self._fs_sig(pc,day_iso)))is None else t11.pec_memo(pc,f"fs|{day_iso}",sg,lambda:self._fund_signals_raw(day_iso),lambda v:{k:[tuple(r)for r in a]for k,a in v.items()}))(self.pec());_fs_sig=lambda self,pc,day_iso:(a:=self._graph_for(day_iso).links,g:=sorted({ln[_bA]for ln in a}),j:=self.by_ticker(),b:=getattr(self,_K45,None),f:=gu._asof_cutoffs(day_iso),nu:=[u for u in g if"."in u],ph:=",".join("?"*len(nu)),i:={r[0]:list(r[1:])for r in b.execute(f"SELECT symbol, COUNT(*), MAX(filed_date), MAX(observed_at_utc), TOTAL(value), TOTAL(COALESCE(tier, 99)), group_concat(DISTINCT ccy) FROM fundamentals_pit WHERE symbol IN ({ph}) AND +filed_date <= ? AND period_end <= ? AND observed_at_utc <= ? GROUP BY symbol",(*nu,f[0],f[0],f[1]))}if nu and b is not None else{},dd:=self.__dict__,e:=any(n in dd and dd[n]is not dd.get(_bM,{}).get(n)for n in(_aS,_a3)),d:=(["OVR",{u:[self.nonsec_for_market(gu.market_code_of(u)).get(u),self.nonsec_fetched_at(u)]for u in nu}]if e else["ST",_TC(lambda:gu.nonsec_store_stat(self.root),None,OSError)])if nu else None,h:=lambda x:_TC(lambda:[(s:=x.stat()).st_mtime_ns,s.st_size],None,OSError),hashlib.sha256(json.dumps([pc["e"],day_iso,a,self._lead_links,d,[[u,c:=j.get(u),None if c is None else h(gu.path(self.pit_dir,c)),None if c is None else h(self.facts_dir/f"CIK{c:010d}.json"),i.get(u)]for u in g]],default=str).encode()).hexdigest())[-1]
 def _init_lead_graph(self):
  import serenity_archetypes as sa;f=cp.safe_read_json(self.root/_aH/_cC)or cp.safe_read_json(ROOT/_aH/_cC);e=(f.get("links")if _Af(f,dict)else f if _Af(f,list)else None)or self.cfg.get("lead_graph_links")or[];self._lead_links=[ln for ln in(e if _Af(e,list)else())if _Af(ln,dict)];self._lead_graph,self._lead_signals,self._lead_graphs=sa.SupplyChainLeadGraph(self._lead_links),{},{};b=cp.safe_read_json(self.root/_U5/_aD/"fundamental_lead_signals_latest.json");a=b.get(_cp,b)if _Af(b,dict)else{}
  for d in a.get("lead_signals")if _Af(a,dict)else None,a.get("fundamental_lead_signals")if _Af(a,dict)else None:
   for k,g in d.items()if _Af(d,dict)else():
    for r in g if _Af(g,list)else():
     if _Af(r,(list,tuple))and len(r)>=2 and cp.canonical_day(i:=str(r[0])[:10])and(j:=_FF(r[1]))is not None:self._lead_signals.setdefault(str(k).upper(),[]).append((i,float(j)))
  c=_utd().isoformat();h=self._graph_for(c).propagate(self._lead_signals,c)if self._lead_graph.links and self._lead_signals else{};self._lead_prop_cache,self.lead_confidences={},{k:float(v[_bb])for k,v in h.items()if _FF(v.get(_bb))is not None}
 def _graph_for(self,day_iso):import serenity_archetypes as sa;return self._lead_graphs[day_iso]if day_iso in self._lead_graphs else self._lead_graphs.setdefault(day_iso,sa.SupplyChainLeadGraph([{**ln,"live":cp.link_life(ln,day_iso)}for ln in self._lead_links if str(ln.get(_c5)or"")<=day_iso]))
 def lead_confidence_for(self,sym,asof=None,downstream_metrics=None):
  s=str(sym or"").upper();a=(asof.isoformat()if _Af(asof,date)else str(asof or _utd().isoformat()))[:10]
  if not s or not cp.canonical_day(a):return None
  if a not in self._lead_prop_cache:g=self._graph_for(a);b={**self._lead_signals,**({k:[*self._lead_signals.get(k,()),*v]for k,v in self._fund_signals(a).items()}if g.links else{})};self._lead_prop_cache[a]=g.propagate(b,a)if g.links and b else{}
  c=self._lead_prop_cache[a].get(s)
  if c is None:
   ad=cp.stat_memo(ROOT/_aH/_cJ,_STAT_CACHE,8,__import__("build_price_shards").load_adr_map,{})
   for alt in(ad.get(s)or{}).get("all_listings")or():
    if(c:=self._lead_prop_cache[a].get(alt))is not None:break
  return _FF(c.get(_bb))if c is not None else None
 def lead_telemetry(self,day_iso):a=[ln for ln in getattr(self,_b8,None)or()if str(ln.get(_c5)or"9")<=day_iso and cp.link_life(ln,day_iso)];c=sorted({str(ln.get(_bA)or"").upper()for ln in a if ln.get(_c3)=="capex"});d=self._fund_signals(day_iso)if a else{};b={k:max(v)[1]for k,v in d.items()if v};return{_aQ:day_iso,"edges":len(a),"checked":min(str(ln.get("checked")or ln[_c5])for ln in a),"capex":{k:1 if b[k]>0 else-1 if b[k]<0 else 0 for k in c if k in b},"capex_nodes":len(c)}if a else{}
 def _fund_signals_raw(self,day_iso):
  t,x={},self.by_ticker();o=lambda y,p,g:max(-1.,min(1.,.5*math.tanh(y/.5)+(0. if p is None else.3*math.tanh((y-p)/.15))+(0. if g is None else.2*math.tanh(g/.05))));b={str(ln.get(_bA)or"").upper()for ln in self._lead_links if ln.get(_c3)=="capex"};n=getattr(self,_K45,None);ups=sorted({ln[_bA]for ln in self._graph_for(day_iso).links});ps=gu.pit_series(n,day_iso,[u for u in ups if"."in u])if n is not None and any("."in u for u in ups)else{}
  for up in ups:
   c,d,h=[],date.fromisoformat(day_iso),[]
   if"."not in up and(w:=x.get(up))is not None and(k:=self.facts(w)):
    for _ in range(3 if up in b else 2):
     m=gu.facts_metrics_bundle(k,w,d)[0]
     if not m or m.get(_aG)is None or not cp.canonical_day(f:=str(m.get(_K14)or"")[:10])or f>day_iso:break
     h.append((f,m));d=date.fromisoformat(f)-timedelta(days=1)
    cy=[(f,_ai(k,f,m.get(_L)))for f,m in h]if up in b else[];c=[(f,o(y,cy[i+1][1]if i+1<len(cy)else None,None))for i,(f,y)in enumerate(cy[:2])if y is not None]if up in b else[(f,o(m[_aG],m.get(_aL),m.get(_aI)))for f,m in h]
   elif"."in up:
    p0=ps.get(up)if n else None;u,l=(None,None)if p0 and _aS not in self.__dict__ and len(gu._pit_rows(p0,_bO,day_iso))>=5 and gu._pit_rows(p0,gu._aR,day_iso)else(self.nonsec_for_market(gu.market_code_of(up)).get(up),self.nonsec_fetched_at(up))
    if s:=gu._pit_merge(p0,u,day_iso,l):q=[(e,v)for e,v in gu._pit_rows(s,_bO,day_iso)if v>0];gp,fd=gu._pit_rows(s,"quarterlyGrossProfit",day_iso),l or"9999";yo=lambda j:q[j][1]/a-1. if j>=0 and(a:=gu._year_ago_val(q,q[j][0]))else None;r=[(j,f)for j in range(len(q))if(f:=min((date.fromisoformat(q[j][0])+timedelta(days=gu.NONSEC_LAG_DAYS["quarterly"])).isoformat(),fd))<=day_iso];c=[(f,o(y,yo(j-1),None if(g1:=dict(gp).get(q[j][0]))is None or(g0:=gu._year_ago_val(gp,q[j][0]))is None else g1/q[j][1]-g0/gu._year_ago_val(q,q[j][0])))for j,f in r[-2:]if(y:=yo(j))is not None]
   if c:t[up]=c
  return t
 _static_layers=lambda self:dict(cp.stat_memo(self.root/_aH/"bottleneck-layers-v3.json",_STAT_CACHE,8,lambda p:{str(c[_A]).upper():(a["id"],a[_bl])for a in b.get("layers",[])for c in a.get("capturers",[])}if _Af(b:=cp.safe_read_json(p),dict)else{},{}));_rotation_subindustries=lambda self:dict(cp.stat_memo(self.root/_aH/"industry-rotation-v1.json",_STAT_CACHE,8,_g,{}))
 def pending_for(self,day):
  if day not in self._pending_cache:
   import bottleneck_top20_v3 as ca;a,b,c=self.root/_aH/_cE,day.isoformat(),_dattr(self,_co)
   try:doc=ca.load_actions(a if a.is_file()else ACTIONS,today=day);self._pending_cache[day]={s:v for k,v in{**filed_targets(c,doc,b),**ca.pending_targets(doc)}.items()if not pending_released(c,s:=str(k).upper(),v,b)}
   except(ValueError,OSError,KeyError,TypeError):self._pending_cache[day]={_br:True}
  return self._pending_cache[day]
 @staticmethod
 def _tw_rows(tw_dir):
  for c,a in(b:=[],(("twse.json",".TW"),("tpex.json",".TWO")))[-1]:
   for r in d if _Af(d:=cp.safe_read_json(Path(tw_dir)/c,encoding="utf-8-sig"),list)else():b.append(e)if(e:=cp.try_do(lambda r=r:(lambda v:{_A:str(r["公司代號"]).strip()+a,_W:str(r["公司名稱"]).strip(),_cy:str(r.get("產業別","")),"ym":str(r["資料年月"]),_K:v[0],_bD:v[1],_cq:v[2]*1e3}if all(math.isfinite(x)for x in v)else None)(tuple(float(str(r[k]).replace(",",""))for k in("營業收入-去年同月增減(%)","累計營業收入-前期比較增減(%)","累計營業收入-當月累計營收"))),None,(KeyError,ValueError,TypeError)))else None
  return b
 def _memo(self,cache,key,loader):
  with(b:=getattr(self,_dn,None)or nullcontext()):
   if key in cache:return cache[key]
  a=loader()
  with b:return cache.setdefault(key,a)
 def split_events(self,sym,asof=None):
  if"_sp"not in self.__dict__:a=t11.cache_doc(self.root,"cache/universe_prices/latest.json").get(_bo);self._sp=a if _Af(a,dict)else{}
  st,b=self._sp.get(str(sym).upper()),int(str(asof)[:10].replace("-",""))if asof else 1e9;return[[int(e[0]),float(e[1]),float(e[2])]for e in(st.get("sp")or()if _Af(st,dict)else())if _Af(e,list)and len(e)==3 and all(_PF(v)for v in e)and e[0]<=b]
 _before=cached_property(lambda self:{r["to"]:int(k)for k,r in _dattr(self,_a7).items()if _Af(r,dict)and r.get("to")and(n:=_issuer_root(r.get("n")))and n==_issuer_root((_dattr(self,_a7).get(f'{r["to"]:010d}')or{}).get("n"))})
 facts=lambda self,cik:self._own_facts(cik)if not(o:=self._before.get(cik))else self._memo(self._facts,f"{o}>{cik}",lambda:_joined(self._own_facts(o),self._own_facts(cik),cik))
 _own_facts=lambda self,cik:(b:=f"{cik:010d}",a:=lambda:(c:=t11,{_U6:cik,_bf:d.get("v"),_av:d[_av]}if(d:=c.read(self.pit_dir,cik))and d.get(_av)else e if _Af(e:=cp.safe_read_json(self.facts_dir/f"CIK{b}.json"),dict)else None)[-1],self._memo(self._facts,b,a))[-1]
 def bulk_acq_facts(self,cik):
  a=f"{cik:010d}"
  def _load():
   c,e=[t for _,t in(ACQUIREE_TAG,*ACQ_SPEND_TAGS)],self.facts_dir/f"CIK{a}.json"
   with getattr(self,_dn,None)or nullcontext():b=self._facts.get(a)
   return None if b and((b.get(_av)or{}).get(_a6)or{}).get(c[0])else(d:=cp.try_do(lambda:(lambda blob:_ah(blob,c)if any(t.encode()in blob for t in c)else{})(e.read_bytes()),None,(OSError,ValueError,UnicodeError)),{_U6:cik,_av:{_a6:d}}if d else None)[-1]
  return self._memo(self._bulk_acq,a,_load)
 def bars(self,ticker):import build_price_shards as up;return self._memo(self._bars,str(ticker).upper(),lambda:(lambda o,b:up.SortedBars(sorted(({r[0]:r for r in o}|{r[0]:r for r in b}).values()))if getattr(o,_bz,False)and getattr(b,_bz,False)else max(b,o,key=len))(up.load_bars(self.bars_overlay,ticker)if self.bars_overlay else[],up.load_bars(self.bars_dir,ticker)))
 def bars_tail(self,ticker,n=30):import build_price_shards as up;return None if self.bars_overlay else r[0]if(t:=self._tails.get(a:=cp.bar_cache_name(ticker)[:-5].upper()if _Af(ticker,str)and ticker and len(ticker)<=15 and set(ticker)<=up._TICKER_OK and not ticker.startswith(".")else""))is not None and n==30 and(r:=_TC(lambda:[t11._pu(t)],None,t11._PEC_ERR))else None if self.__dict__.get(_bq)and f"{a}.JSON"not in self.bar_stats()else _TC(lambda:_x(up.bars_file(self.bars_dir,ticker),n),None,(OSError,ValueError))
 trading_days=lambda self:[f"{d//10000:04d}-{d//100%100:02d}-{d%100:02d}"for d in sorted({b[0]for a in("NVDA","MSFT","AAPL","AVGO","MU","PLTR")for b in self.bars(a)or()if _Af(b,(list,tuple))and b and _Af(b[0],int)})]
def _macro_phases(root,ref_day=None):
 e,a=ref_day or datetime.now(timezone.utc).date(),None
 for d in"cache/macro_industry/latest.json","v342-macro/industry_rotation_latest.json","cache/industry_rotation_latest.json":
  c=gu.cache_doc(root,d);b=cp.parse_iso_day(str(c.get("as_of")or c.get(_dd)or"")[:10])
  if b and 0<=(e-b).days<=30 and(a is None or b>a[0]):a=b,c
 if not a:return{}
 ph={str(t).upper():str(p)for t,p in(a[1].get("non_eligible_phases")or{}).items()if p};ph.update({str(r["ticker"]).upper():str(r[_V])for r in a[1].get("company_ranking")or()if _Af(r,dict)and r.get("ticker")and r.get(_V)});return ph
def _x(path,n):import build_price_shards as y;c=y.load_bars_tail(path,n);return c if len(c)==n and all(len(b)>3 for b in c)and all(a[0]<b[0]for a,b in zip(c,c[1:]))else None
is_halted_5d=lambda bars,day,*,max_bad_days=2:t11.is_halted_5d(bars,day,max_bad_days=max_bad_days)
_LQ0={"px":None,"dv":None,"last":None,_bi:None,_bG:None}
def liquidity(bars,day,cfg,fx_rate=1.):
 if not _pos_finite(fx_rate):return{**_LQ0}
 h,n=cfg[_aA],day.year*10000+day.month*100+day.day;w=int(h[_U38])
 if getattr(bars,_bz,False):
  hi=gu._fast_bisect_bars(bars,n)
  if hi<w or w<=0:return{**_LQ0}
  d,a,c=bars[hi-w:hi],bars[hi-1],bars
 else:
  j=[b for b in bars if b[0]<=n];d=j[-w:]
  if len(d)<w or w<=0:return{**_LQ0}
  a,c=j[-1],j
 px=_FF(a[1])
 if px is None:return{**_LQ0}
 f=a[0];l=date(f//10000,f//100%100,f%100);e=gu.is_halted_5d(c,day,max_bad_days=int(h.get(_bu,cfg.get(_bu,2))));fx,m=float(fx_rate),sorted(p*v for b in d if(v:=_FF(b[3]))is not None and(p:=_FF(b[2]if b[2]is not None else b[1]))is not None);nm=len(m);g,i,k=px*fx,((m[nm>>1]if nm&1 else.5*(m[(nm>>1)-1]+m[nm>>1]))if nm else 0.)*fx,day.toordinal()-l.toordinal()<=10;return{"px":px,"px_usd":round(g,4),"dv":round(i,2),"last":l.isoformat(),_cf:e,_bi:None if not(k or e)else not e and g>=h["min_price_usd"],_bG:k and not e and i>=h[_bN]}
def _splits_after(inp,sym,filed,asof):
 """Product of the splits after a filing: the price is split-adjusted, the filed share count is not."""
 events=getattr(inp,_c7,None);filed=int(str(filed or"9999-99-99")[:10].replace("-",""))
 return math.prod(n/m for t,n,m in(events(sym,asof)if callable(events)else())if t>filed)
def _ac(inp,symbol,facts,px,day):
 import build_price_shards as t05,global_universe as t11;c,g=day.isoformat(),(_dattr(inp,_co).get(symbol)or{}).get("atm")or{};p,q=g.get("p"),g.get("q")or g.get("q0");b=_Af(p,(list,tuple))and len(p)>=4 and p[2]==1 and not g.get("s1")and str(p[0])<=c;a=_Af(q,(list,tuple))and len(q)>=3 and str(q[0])<=c
 if not b and not a:return{_cj:None,_bB:False,_b7:None,_de:False}
 e=float(px)*float(d["shares"])*_splits_after(inp,symbol,d.get(_K14),c)/(r if(r:=_y(symbol))else 1.)if px and px>0 and facts and(d:=t05.extract_sec_dei_shares(t11.pit_facts_for(facts,c,(("dei",_cB),))))and d.get("shares")else None;qv=q[2]if a else None;f=qv is not None and _Af(qv,(int,float))and not _Af(qv,bool)and math.isfinite(qv)and qv>=0;return{_cj:float(p[3])/e*1e2 if b and _pos_finite(p[3])and _pos_finite(e)else None,_bB:b or a,_b7:float(qv)/e*1e2 if f and _pos_finite(e)else None,_de:a}
_PSC_FL=frozenset((_H,_Q,_AJ));_psc_ok=lambda m,fl=():(sy:=_FF(m.get(_O)))is not None and sy<.45 and(ry:=t11.sa.organic_growth_haircut(m if(tb:=t11.sa._tiny_base(m))is None else{**m,_aG:tb})[0])is not None and(1.+ry)/(1.+max(0.,sy))-1.>=.35 and(bool(_PSC_FL&set(fl or m.get(_P)or()))or(gm:=_FF(m.get(_T)))is not None and gm>=.28 and(gmc:=_FF(m.get(_aI)))is not None and gmc>=0.)
def _dil_psc_ok(facts,d_iso,amx,inp,sym):
 if not facts or not(qe:=amx.get(_L)):return False
 sp=getattr(inp,_c7,None);dsy=top.split_adjusted_shares(t11.pit_facts_for(facts,d_iso,(top.DILUTED_SHARES_TAG,*cp.SPLIT_TAGS)),qe,sp(sym,d_iso)if callable(sp)else())[0];return dsy is not None and.2<=dsy<.45 and _psc_ok({**amx,_O:max(_FF(amx.get(_O))or 0.,dsy)})
def equity_capture_severity(metrics,atm_pct,has_atm,limits,cfg,*,atm_q_sales_pct=None,b5_12m=0):
 c,sy,g=cfg[_aA],metrics.get(_O),metrics.get(_aI);b,f,psc=float(c.get(_cD,25.)),float(c.get("atm_quarterly_sales_overhang_pct",3.)),_psc_ok(metrics)
 if sy is not None and sy*100>=limits[c[_a9]]and not psc or atm_pct is not None and atm_pct>=limits[c[_bT]]or atm_q_sales_pct is not None and atm_q_sales_pct>=b:return _AW,["ATM_SALES_BLOCK"]if atm_q_sales_pct is not None and atm_q_sales_pct>=b else[]
 if atm_pct is not None and atm_pct>=25. and(g or 0.)<0 or sy is not None and sy*100>=15. and atm_pct is not None and atm_pct>=15.:return _F,[]
 d,e,a=limits.get("dilution_overhang_pct",5.),limits.get("atm_overhang_pct_of_market_cap",5.),[]
 if sy is not None and d<=sy*100<limits[c[_a9]]or sy is not None and sy*100>=limits[c[_a9]]and psc or atm_pct is not None and e<=atm_pct<limits[c[_bT]]:
  a.append(_C)
  if sy is not None and sy*100>=limits[c[_a9]]and psc:a.append(_AG)
 if atm_q_sales_pct is not None and f<=atm_q_sales_pct<b:
  if _C not in a:a.append(_C)
  a.append(_AC)
 if b5_12m>=2 and(has_atm or sy is not None and sy>=.02):
  if _C not in a:a.append(_C)
  a.append(_AA)
 return(_Aa,a)if a else(_Ae,[])
def cyclical_peak_phase(res,m,flags,phase):
 flags.extend([f for f in res.get("flags")or()if f in gu.ENGINE_RISK_FLAGS and f not in flags])
 if _9 in flags and _Q in flags:flags.remove(_Q)
 import serenity_archetypes as sa
 if res.get(_J)==_U and sa.cyclical_peak_trap(m):flags.append(_AD);return phase or"CONSENSUS"
 return phase
def _g(p):
 if not _Af(d:=cp.safe_read_json(p),dict):return{}
 c={}
 for a in d.get("industries")or():
  if not _Af(a,dict)or not a.get(_di)or not a.get(_bl):continue
  b=str(a[_di]),str(a[_bl])
  for s in*(a.get("tickers")or()),*(a.get("global_peers")or()):
   if u:=str(s or"").strip().upper():c.setdefault(u,b)
  for s in a.get("tw_tickers")or():
   if u:=str(s or"").strip().upper():
    if"."in u:c.setdefault(u,b)
    else:c.setdefault(f"{u}.TW",b);c.setdefault(f"{u}.TWO",b)
 return c
_r=lambda mapped:"SUBINDUSTRY_MAPPED"if mapped else"FUNDAMENTAL_SCREENED"
def _am(inp,symbol,sic):
 b,a=str(symbol or"").upper(),str(sic).strip()if sic not in(None,"")else"";g=a[:2]if a else None
 if d:=_dattr(inp,_ba).get(b):return d[0],d[1],g
 if a and(c:=(inp.cfg.get(_cU)or{}).get(a)):return None,f"{c}（SIC {a}）",g
 if st:=_dattr(inp,_aU).get(b):return st[0],st[1],g
 zh=(inp.cfg.get("sic_major_group_zh")or{}).get(g or"","其他細分產業");return None,f"{zh}（SIC {a}）"if a else zh,g
def gate_reason(metrics,pending,phase,liq,atm_pct,limits,cfg,quality=None,*,eq_severity=None,atm_q_sales_pct=None,actions_corrupt=False):a=cfg[_aA];b=(metrics[_aN],"STALE_FACTS"),(pending,"DEAL_PENDING_TARGET"),(actions_corrupt,"CORPORATE_ACTIONS_UNVERIFIED"),(bool(quality)and quality!=_D,quality),(metrics[_O]is not None and metrics[_O]*100>=limits[a[_a9]]and not _psc_ok(metrics),"DILUTION_BLOCK"),(atm_pct is not None and atm_pct>=limits[a[_bT]],"ATM_BLOCK"),(atm_q_sales_pct is not None and atm_q_sales_pct>=float(a.get(_cD,25.)),"ATM_SALES_BLOCK"),(eq_severity==_F,"STRUCTURAL_EQUITY_DISQUALIFIER"),(phase in a[_b2],"PHASE_BROKEN"),(liq[_bi]is None,"NO_PRICE_DATA"),(bool(liq.get(_cf)),"HALTED_5D"),(not liq[_bi],"PRICE_BELOW_MIN"),(quality==_D,quality),(not liq[_bG],"ILLIQUID");return next((d for c,d in b if c),None)
_e=lambda facts:sorted({r[_K14]for a in((facts or{}).get(_av)or{}).values()for c in(a or{}).values()for b in(c.get(_a0)or{}).values()for r in b or()if _Af(r.get(_K14),str)})
def _v5_pre(facts,metrics,d_iso,rev_series):c=(metrics or{}).get(_L);a=((rev_series or{}).get(c)or{}).get(_aw);b=t11.pit_facts_for(facts,d_iso,(*QUALITY_TAGS,*_PL,*CAPEX_FALLBACK_TAGS,*top.COST_TAGS,*EQ_TAGS,*(t for _,d in _CAP_TAGS for t in d),*top.SHARES_TAGS,top.DILUTED_SHARES_TAG,*_ae,_GI))if facts and c else None;return{}if b is None else{"pit":b,_bn:_m(b,a),_aw:a}
_GI=_a6,"GoodwillImpairmentLoss";_PL=cp._ug("ProfitLoss")
_ae=(_bg,"WeightedAverageShares"),(_bg,"DilutedWeightedAverageShares"),(_bg,"NumberOfSharesIssued")
def _h(gross_s,rev_s,cost_s):a=lambda e:bool((cr:=(cost_s or{}).get(e))and _PF(cr.get(_B))is not None);gp={e:r for e,r in(gross_s or{}).items()if not cp.is_synthetic_full_gm(r.get(_B),((rev_s or{}).get(e)or{}).get(_B),a(e))};return gp or{e:{**r,_B:rev_s[e][_B]-r[_B]}for e,r in(cost_s or{}).items()if rev_s and e in rev_s and _PF(r.get(_B))is not None}
def _annual_gp(pit_u,end):
 def fy(tags):
  for t,g in tags:
   h={}
   for r in _j(pit_u,t,g):
    if r.get(_bI)and 350<=_days(r)<=385 and 0<=_DO(end)-_DO(r[_G])<=120 and(v:=_FF(r.get(_B)))is not None:h.setdefault(r[_G],[]).append((str(r.get(_K14)or""),float(v)))
   if h and(j:={e:i[0]for e,vs in h.items()if len(i:=list({v for f,v in vs if f==max(x[0]for x in vs)}))==1}):return j
  return{}
 c,d,a=fy(top.GROSS_TAGS),fy(top.REVENUE_TAGS),fy(top.COST_TAGS);gp={e:v for e,v in c.items()if not cp.is_synthetic_full_gm(v,d.get(e),_PF(a.get(e))is not None)}
 if gp:return gp[max(gp)]
 b=[e for e in a if e in d and _PF(a.get(e))is not None];return d[max(b)]-a[max(b)]if b else None
def _returned(quarters,end,pit,tags,revenue):
 """Cash returned over four quarters. A filer with only year-to-date facts (a first buyback) gets last year plus this year to date less the same months a year ago."""
 total=_fresh_ttm(quarters,end);basis={end:revenue[end]}if end in revenue else{}
 return total if total is not None else next((v for tax,tag in tags if(v:=cp.ltm_from_ytd(pit,f"{tax}:{tag}",basis,signed=True))is not None),None)
def _v5_extra_metrics(facts,metrics,d_iso,rev_series,_pre_out=None):
 if not facts or not(a:=metrics.get(_L)):return{}
 rev_series,u=rev_series or{},{}if _pre_out is None else _pre_out;ru=(rev_series.get(a)or{}).get(_aw)or u.get(_aw)
 if u.get(_bn)is None or u.get(_aw)!=ru:u.clear();u.update(_v5_pre(facts,metrics,d_iso,rev_series or{a:{_aw:ru}}))
 if(q:=u.get(_bn))is None:return{}
 h=lambda pk,tags,inst=False,recent=True:_at(u,q,a,pk,tags,inst,recent);s=rev_series.get(a)
 def ttm(rows,tags):
  # SEC companyfacts can omit a whole 10-Q: last year + this year to date - last year to date still holds
  if(v:=_fresh_ttm(rows,a))is not None or not s:return v
  return next((x for tax,tag in tags if tax==_a6 and(x:=cp.ltm_from_ytd(q,f"{tax}:{tag}",{a:s},signed=True))is not None),None)
 i=top._near(rev_series,a,364);ak=h("oi_s",OI_TAGS);ab=ak.get(a);ac=top._near(ak,a,364);ni_tags=NI_TAGS
 if a not in(an:=h("ni_s",NI_TAGS))and a in(pl:=h("ni_p",_PL)):an,ni_tags=pl,_PL
 am=h("cfo_s",CFO_TAGS,recent=False);aa=h(_bm,CAPEX_TAGS,recent=False);d=ttm(am,CFO_TAGS);c=metrics.get(_Y);o=ttm(aa,CAPEX_TAGS)
 if o is None:o=_capx(q,aa,a,rev_series,c)
 g=ttm(ak,OI_TAGS);ag=_fresh_ttm(h("pq_da",DA_TAGS,recent=False),a);l=ttm(h("pq_sbc",SBC_TAGS,recent=False),SBC_TAGS);x=_fresh_ttm(_at(u if"pq_ie"in u else{},q,a,"pq_ie",IE_TAGS,False,True),a);ah=h(_U17,CASH_TAGS,True);at=h("ar_i",AR_TAGS,True);au=h("inv_i",INV_TAGS,True);j=h("pq_ta",TA_TAGS,True);al=h(_bH,GW_TAGS,True);ad=lambda rows:t-t/(1.+y)if(t:=_a(rows,a))is not None and(y:=_c(rows,a))is not None and y>-1. else None;r=_h(h("pq_gp",top.GROSS_TAGS,recent=False),rev_series,h("pq_cost",top.COST_TAGS,recent=False));eq=_a(h("pq_eq",EQ_TAGS,True),a);m=ttm(an,ni_tags);ap=_a(ah,a);aj=_a(h("pq_std",STD_TAGS,True),a);ao=cp.ltd_resolve(_a(h("pq_ltd",LTD_TAGS,True),a),_a(h("pq_ltdt",LTD_TOTAL_TAGS,True),a),aj);aw=(aj or 0.)+(ao or 0.);ay,az=(_a(h("pq_sti",STI_TAGS,True),e)if e and _a(h("pq_c0",CASH_TAGS[:1],True),e)is not None else None for e in(a,i and i[_G]));n=_a(j,a);ng=n is not None and not any(_j(q,*t)for t in GW_TAGS);ai=top._near(rev_series,i[_G],364)if i else None;w=_a(j,i[_G])if i else None;ic=None if eq is None else aw+eq-(ap or 0.)-(ay or 0.);aq=_ttm(aa,(top._near(aa,a,364)or{}).get(_G)or"");z=None if g is None or ag is None else g+abs(ag);ae=_fresh_ttm(h("pq_fl",cp.FL_TAGS,recent=False),a);af=max(0.,abs(ae)-.05*c)if ae is not None and c and c>0 else 0.;f=abs(o or 0.)+af if o is not None or af>0 else None
 shares=max(((b[e][-1][_B],b[e][-1].get(_K14)or"")for t in(*top.SHARES_TAGS,top.DILUTED_SHARES_TAG,*_ae)if(b:=top._by_end(u.get("pit")or{},t))and abs(_DO(e:=max(b))-_DO(a))<=400),default=(None,None))
 return{"gross_profit":(r.get(a)or{}).get(_B),"gross_profit_prior":(top._near(r,a,364)or{}).get(_B),"gm_history":[r[e][_B]/rv for e in sorted(r)if e<a and(rv:=(rev_series.get(e)or{}).get(_B)or 0)>0][-20:],_a5:l,_cO:x,"interest_income_ttm":_fresh_ttm(h("pq_ii",cp.II_TAGS,recent=False),a),"interest_coverage":None if g is None or not x else max(g,g if z is None else z,g if d is None else d)/abs(x),_do:z,_bY:aj,_b1:ao,_cI:ay,_cI+"_prior":az,"amortization_ttm":_fresh_ttm(h("pq_am",AMORT_TAGS,recent=False),a),"capex_yoy":abs(o)/abs(aq)-1. if o is not None and aq else None,_bU:"US_SEC","revenue":s[_B]if s else None,"revenue_prior":i[_B]if i else None,"revenue_ttm_prior":cp.ttm_daily(rev_series,a,i[_G])[1]if i else None,"revenue_ttm_2y_ago":_ttm(rev_series,ai[_G])if ai else None,"ebit":ab[_B]if ab else None,"ebit_prior":ac[_B]if ac else None,"ebit_ttm":g,**_sloan_basis(h,a,m if(p:=m is not None and d is not None)else(an.get(a)or{}).get(_B),d if p else(am.get(a)or{}).get(_B),p),"ni_basis":"TTM"if p else"1Q","dso_days":365.*ar/(4.*s[_B])if s and _PF(s.get(_B))and(ar:=_a(at,a))is not None and ar>=0 else None,"ni_ttm":m,_ck:d,_a2:ap,"cash_prior":_a(ah,i[_G])if i else None,_c8:n,"total_assets_avg":.5*(n+w)if n and w and n>0 and w>0 else n,"assets_yoy":_c(j,a),"goodwill_delta":0. if ng else _a(al,a)if al and i and al[0][_G]>i[_G]else ad(al),_a1:0. if ng else max((v for r in _j(q,*_GI)if r.get(_bI)and _DO(r[_G])<=_DO(a)<=_DO(r[_bI])+380 and(v:=_FF(r.get(_B)))and v>0),default=None),_cF:ad(h("pq_ixg",INTANG_TAGS,True)),"invested_capital":ic,**{k:abs(cv)if(cv:=_returned(h(f"pq_{k}",av,recent=False),a,q,av,rev_series))is not None else None for k,av in _CAP_TAGS},_bj:None if d is None or f is None else d-f,_c0:None if None in(d,f,l)else d-f-abs(l),_bE:gr if(gr:=min(4.*gq,2.*gt)if(gq:=(r.get(a)or{}).get(_B))is not None and(gt:=_fresh_ttm(r,a))is not None else _fresh_ttm(r,a))is not None else _annual_gp(q,a),_b9:shares[0],"shares_filed":shares[1],"ar_yoy":_c(at,a),_c1:_c(au,a),"accounts_receivable":_a(at,a),"inventory":_a(au,a),"capex_to_revenue":f/c if f is not None and c and c>0 else None,_dp:(d-f)/c if d is not None and f is not None and c and c>0 else None,"sbc_to_revenue":abs(l)/c if l is not None and c and c>0 else None,**_prepay(q,a,d_iso,c,metrics,True),**{k:v for k,v in(("roic",g*.79/ic if g is not None and ic is not None and ic>0 else None),("cfo_to_ni",d/m if d is not None and m and m>0 else None))if metrics.get(k)is None}}
_DEI_TAG,_wm_of=(("dei",_cB),),lambda filed,d_iso:filed[i-1]if(i:=__import__("bisect").bisect_right(filed,d_iso))else"";_aa=lambda pcx,cik:_TC(lambda:(f if _Af(f:=json.loads(mt[2]),list)else f["f"]if f["cf"]==pcx["cf"].get(cik)else None)if(st:=pcx["st"].get(cik))is not None and(mt:=pcx[_bJ].get(cik))is not None and(mt[0],mt[1])==st else None,None,(ValueError,TypeError,KeyError));_an=lambda pcx,cik,d_isos:(f:=_aa(pcx,cik))is not None and all((cik,_wm_of(f,d))in pcx[_U9]for d in d_isos);_au=lambda rec,text,layer,unit,fx_rates,k8,frec,d,cfg,end,pit_conn=None,pfiled=None,pform=None,sp=None:json.dumps([rec.get("s"),text,bool(layer),None if unit is None or unit==_AM else[_PF((fx_rates or{}).get(unit)),*([t11.spot_fx_usd(pit_conn,unit,end,fx_rates,366)[0],t11.spot_fx_usd(pit_conn,unit,date.fromordinal(_DO(end)-365).isoformat(),fx_rates,366)[0]]if pit_conn is not None and end else[])],check_filing_killers(k8,frec,d,cfg,periodic_filed=pfiled,quarter_end=end,periodic_form=pform),_TC(lambda:has_item_2_01(k8,end,d,cfg[_K35]),"ERR")if end else None,bool(k8),sp],default=str);_ap=lambda blob,d_ord,d_iso,qs_fn,need5,cf_fn:(p:=gu._pu(blob),m:=p["m"],(None,None,None,[],{},None)if m is None else(a:={**m,_aQ:d_iso,_aN:d_ord-_DO(m[_L])>m.get(_cd,gu.FRESH_QUARTER_DAYS)},q:=p["q"],None if(q[0]!=qs_fn(p["u"],m[_L],m.get(_K14),m.get(_bL))or q[3]and(q[4]!=d_iso or q[5]!=cf_fn())or need5(a,q[1])and"v5"not in p)else(a,q[1],q[2],[p["v5"]]if"v5"in p else[],{_aw:p["u"],**({"fp":q[6]}if len(q)>6 else{})},{_U6:p["c"],_bf:p["pv"],_av:p["dei"]}))[-1])[-1];_ad=lambda inp,t:(inp.bar_stats().get(cp.bar_cache_name(t).upper())or[None,None])[:2];_v=lambda pcx,d_iso:pcx["ub"][d_iso]if d_iso in pcx["ub"]else pcx["ub"].setdefault(d_iso,_TC(lambda:(lambda r:t11._pu(r[1])if r and r[0]==pcx["e"]else{})(pcx["c"].execute(_cz,(f"ub|{d_iso}",)).fetchone()),{}));_aq=lambda pcx,inp,t,d_iso:e if(e:=_v(pcx,d_iso).get(str(t).upper()))and e[0]==_ad(inp,t)else None;_ar=lambda pcx,inp,t,d_iso,liq,ac,nb:(_v(pcx,d_iso).__setitem__(str(t).upper(),[_ad(inp,t),liq,ac,nb]),pcx[_a8].add(d_iso));_ak=lambda pcx,cik,pst,filed_c,d_iso,facts,metrics,unit,q,v5_box:None if not(facts is None or _Af(facts,dict))else(mv:=None if filed_c is not None else _e(facts)if facts and _bf in facts else{"cf":pcx["cf"].get(cik),"f":_e(facts)if facts else[]},a:=filed_c if filed_c is not None else mv if _Af(mv,list)else mv["f"],p:={"m":None}if metrics is None else{"m":metrics,"u":unit,"c":facts.get(_U6),"pv":facts.get(_bf),"dei":gu.pit_facts_for(facts,d_iso,_DEI_TAG)[_av],"q":q,**({"v5":v5_box[0]}if v5_box else{})},(b:=_TC(lambda:gu._pz(p),None,(TypeError,ValueError)))is not None and gu._pu(b)==p and pcx["new"].append((cik,pst,mv,_wm_of(a,d_iso),b)))[-1]
def _deflate_sec_fx(metrics,rev_series,unit,day,pit_conn,fx_rates):
 if not metrics or not unit or str(unit).upper()==_AM or pit_conn is None:return metrics,False
 if not _Af(pit_conn,gu.sqlite3.Connection)or not(h:=metrics.get(_L)):return metrics,False
 f=day.isoformat();fb=gu.spot_fx_usd(pit_conn,unit,f,fallback=fx_rates)[0];b=lambda e:gu._flow_fx(pit_conn,unit,e,day,f,fb,fx_rates);c=_DO(h);a=365 if metrics.get(_bd)==_AS else 91;pr=_near(rev_series or{},h,a);d=_DO(pr[_G])if pr and pr.get(_G)else c-a;y0,g=metrics.get(_aG),metrics.get(_aL);y1=gu.deflate_fx_growth(y0,c,365,b);e=gu.deflate_fx_growth(g,d,365,b)
 if y1==y0 and e==g:return metrics,False
 cs=round(top.capture_score({_aG:y1,_aL:e,_aI:metrics.get(_aI),_aO:metrics.get(_aO)})[0],4)if y1 is not None else 0.;return{**metrics,_aG:y1,_aL:e,_bP:None if y1 is None or e is None else y1-e,_c2:cs},True
def _u(pcx):
 if not pcx or pcx.get(_cr):return
 c,st,a=pcx["c"],pcx["st"],pcx["e"];pcx[_bJ]={k:(m,z,f)for k,m,z,f in c.execute("SELECT cik, mtime_ns, fsize, filed_json FROM us_cik_meta")};pcx[_U9]={(k,w):b for k,w,m,z,b in c.execute("SELECT cik, filed_wm, mtime_ns, fsize, payload FROM us_pit_eval WHERE engine_sig = ?",(a,))if st.get(k)==(m,z)};pcx[_cr]=True
def _us_day_base_sig(inp,pcx,ids,valid,keep,filings_map,fx_rates,lead_map,pit_st):
 a=getattr(inp,"__dict__",{});g=any(n in a and a[n]is not a.get(_bM,{}).get(n)for n in(_aS,_a3));j=["OVR",a.get(_aS),a.get(_a3)]if g else[_TC(lambda p=p:[(s:=p.stat()).st_mtime_ns,s.st_size],None,OSError)for p in(inp.root/_cA,inp.root/"data/cache/nonsec_fundamentals/shards/US.json")];t,m=_dattr(inp,_b0),_dattr(inp,"price_currencies");h=next((["F",k]for k,v in gu._ROSTER_FILE_CACHE.items()if v[0]is t),None)or["D",t];f=_TC(lambda:hashlib.blake2b(marshal.dumps(m,4)).hexdigest(),None,(ValueError,TypeError))or m;q=inp.bar_stats();c=a[_cn]if q is a.get(_bp)and _cn in a else hashlib.blake2b(marshal.dumps(sorted((k,int(v[0]),int(v[1]))for k,v in q.items()),4)).hexdigest()
 if q is a.get(_bp):a[_cn]=c
 l,o=pcx["st"],pcx["cf"];b=_TC(lambda:hashlib.blake2b(marshal.dumps([(ik:=int(k)if type(k)is int or str(k).isdigit()else str(k),l.get(ik),tuple(n)if(n:=o.get(ik))else None,r)for k,r in valid],4)).hexdigest(),None,(ValueError,TypeError));e=_TC(lambda:hashlib.blake2b(marshal.dumps({s:fm for _,r in valid if(fm:=filings_map.get(s:=str(r["t"]).upper()))is not None},4)).hexdigest(),None,(ValueError,TypeError))if b is not None else None;i=[b,e]if e is not None else[(int(k)if str(k).isdigit()else k,l.get(int(k))if str(k).isdigit()else None,o.get(int(k))if str(k).isdigit()else None,r,filings_map.get(str(r["t"]).upper()))for k,r in valid];d=_TC(lambda:hashlib.blake2b(marshal.dumps([fx_rates,_dattr(inp,_cP),_dattr(inp,_bF),_dattr(inp,_ba),_dattr(inp,_aU),lead_map],4)).hexdigest(),None,(ValueError,TypeError));return hashlib.sha256(json.dumps([pcx["e"],gu._xs(inp),len(ids),hashlib.blake2b(marshal.dumps(list(ids),4)).hexdigest(),sorted(keep),bool(filings_map),i,c,pit_st,j,h,f,d if d is not None else[fx_rates,_dattr(inp,_cP),_dattr(inp,_bF),_dattr(inp,_ba),_dattr(inp,_aU),lead_map],getattr(inp,_b8,None),getattr(inp,"_lead_signals",None)],sort_keys=True,default=str).encode()).hexdigest()
def _live_kl(ax,bars,cut):
 """Drop Form 25 and 15 rows once the common still trades at exchange volume 15+ days later: a transfer, or another security of the company. After a Form 15 only the pool's own liquidity floor proves it: a company that left the exchange trades on in small amounts.""";z,k=lambda r:_Af(r,(list,tuple))and len(r)>1 and r[0]==_4,(ax or{}).get("kl")or()
 if not any(map(z,k)):return ax
 b=[x for x in bars()or()if x[0]<=cut and len(x)>3]
 def live(r):floor=z(r)and{"25":1e5,"15":5e6}.get(str((*r,"")[2])[:2]);f=floor and cp.parse_iso_day(str(r[1]));q=f and[x[1]*x[3]for x in b if x[0]>=int((f+timedelta(15)).strftime(_cx))and _PF(x[1])and _PF(x[3])]or();return len(q)>4 and median(q)>=floor and _PF(max(b,key=lambda x:x[0])[1])
 return{**ax,"kl":[r for r in k if not live(r)]}
def evaluate_us(inp,ids,days,pinned=()):
 from bisect import bisect_right;from concurrent.futures import ThreadPoolExecutor;se=getattr(inp,_c7,None);xs=lambda s,i:se(s,i)if callable(se)else None;aj,bv,ak=inp.cfg,{d:{}for d in days},[(k,ag)for k in ids if _Af(ag:=inp.records.get(k),dict)and ag.get("t")];ct=inp.pending_for if callable(getattr(inp,"pending_for",None))else lambda _d:getattr(inp,"pending",{});cw=timedelta(days=int(aj[_aA].get(_cM,365)));bg={str(s).upper()for s in pinned};a2=[(d,d.toordinal(),d.isoformat(),int(d.strftime(_cx)),(d-cw).isoformat(),ct(d))for d in days];ad,ac,be,bp,a6=_dattr(inp,_ch,None)or None,_dattr(inp,_co),_dattr(inp,_bW),getattr(inp,_bQ,None),getattr(inp,"_filed_cache",None);aa,g=inp.us_cache()if callable(getattr(inp,"us_cache",None))else None,getattr(inp,_K45,None);g=g if _Af(g,gu.sqlite3.Connection)else None;b3=None if g is None else gu._db_stat(g);bs=(check,_v5_extra_metrics,gate_reason,equity_capture_severity)==_z and(gu.score_v5,gu.build_serenity_audit,gu.facts_metrics_bundle,gu.fpi_overlay)==gu._ORIG_US_GU_HOOKS;ab,h={},[]
 if aa is not None and not getattr(inp,"bars_overlay",None)and bs and(g is None or b3 is not None):
  bh=_TC(lambda:_us_day_base_sig(inp,aa,ids,ak,bg,ac,ad,be,b3))
  if bh is not None:
   bx=bool(getattr(inp,_b8,None))
   for x in a2:
    fs=_TC(lambda d_i=x[2]:inp._fs_sig(inp.pec(),d_i))if bx and callable(getattr(inp,"_fs_sig",None))else None;cg=hashlib.sha256(json.dumps([bh,x[2],x[5],fs],sort_keys=True,default=str).encode()).hexdigest();ab[x[0]]=cg;cm=_TC(lambda d_i=x[2]:aa["c"].execute(_cz,(f"us_day|{d_i}",)).fetchone(),None,gu.sqlite3.Error)
    if cm and cm[0]==cg and(cn:=_TC(lambda:[gu._day_pu(f"us_day|{x[2]}",cg,cm[1])],None,gu._PEC_ERR)):bv[x[0]]=cn[0]
    else:h.append(x)
   if not h:return bv
  else:h=a2
 else:h=a2
 _u(aa);ap=[x[0]for x in h];p=len(h)>1;bm,az,bt,rc=getattr(inp,"bars_tail",None),{},{},aj.get(_bv)or{};b8={str(r["t"]).upper():r["t"]for _,r in ak};au=lambda s,cut:tb if len(tb:=gu._LiteBars(b for b in(bt[s]if s in bt else bt.setdefault(s,bm(b8[s])if callable(bm)else None))or()if b[0]<=cut))>=int(aj[_aA][_U38])and not setattr(tb,"n_total",None)else None;ca=.5*min(float(aj[_aA][_bN]),float(rc.get(_dl,1e30))if rc.get("enabled")else 1e30);a8={};c1=lambda s,x:a8[s,x[0]]if(s,x[0])in a8 else a8.setdefault((s,x[0]),m[1]if aa and(m:=_v(aa,x[2]).get("~"+s))and m[0]==_ad(inp,b8[s])else(lv:=None if(tb:=au(s,x[3]))is None else liquidity(tb,x[0],aj),aa and(_v(aa,x[2]).__setitem__("~"+s,[_ad(inp,b8[s]),lv]),aa[_a8].add(x[2])),lv)[-1])
 def _pre(it):
  s=str(it[1]["t"]).upper()
  if s not in bg and(lq:={x[0]:lv for x in h if(lv:=c1(s,x))is not None and lv["dv"]is not None and lv["dv"]<ca}):az[s]=lq
 if len(ak)>20 and hasattr(inp,"facts_dir"):
  with ThreadPoolExecutor(max_workers=min(8,os.cpu_count()or 4))as ex:[_pre(it)for it in ak]if aa else list(ex.map(_pre,ak));cu=[it for it in ak if len(cv:=az.get(str(it[1]["t"]).upper())or{})<len(ap)and not(aa and _an(aa,int(it[0]),[x[2]for x in h if x[0]not in cv]))];list(ex.map(lambda it:inp.facts(int(it[0])),cu))
 else:[_pre(it)for it in ak]
 for nq,(ch,ag)in enumerate(ak,1):
  if aa and nq%gu._CK==0:inp.us_flush()
  e,t=int(ch),str(ag["t"]).upper();bc,an,co=_am(inp,t,ag.get("s"));s61=bool(bc and str(ag.get("s")or"").strip()=="6199");esic,atxt=(None,f"{an} data center")if s61 else(ag.get("s"),an);b1,lq=gu.archetype_of(t,atxt,None,esic),az.get(t)or{};c0={_A:t,_U6:e,_W:ag.get("n")or"",_S:_AE,_aB:ag.get("s"),_bh:co,_az:bc,_bw:_r(bool(bc)),_ay:an,_E:0.,_aK:_AI,_R:False,_N:None,_P:[],_K18:_Ae,_V:inp.phases.get(t),_K:None,_bk:None,_aE:True,_aV:None,_J:b1}
  if len(lq)==len(ap):
   for d in ap:bv[d][t]={**c0,_P:[],_N:_q1,_a4:lq[d]}
   continue
  cx,b7,ay,al={},{},{},{};a0=lambda c=e,b=cx:b["f"]if"f"in b else b.setdefault("f",(lambda r:r if _Af(r,dict)else None)(inp.facts(c)));ce=aa["st"].get(e)if aa else None;ah=_aa(aa,e)if ce is not None else None;by=lambda r=ag,bb=b7:bb["b"]if"b"in bb else bb.setdefault("b",inp.bars(r["t"]));bq=(ah if ah is not None else((a6[e]if e in a6 else a6.setdefault(e,_e(a0())))if a6 is not None else _e(a0()))if a0()else[])if p else[];ax=ax0=ac.get(t)if _Af(ac.get(t),dict)else None;am,at=(ax or{}).get("k8"),((ax or{}).get("atm")or{}).get("tx");br=(lambda c=e:inp.bulk_acq_facts(c))if hasattr(inp,"bulk_acq_facts")else lambda c=e:inp.bulk_facts(c);b9=f"{an} {ag.get('n')or''} {' '.join(ag.get('fk')or())}"
  for d,bk,i,b0,av,ba in h:
   if d in lq:bv[d][t]={**c0,_P:[],_N:_q1,_a4:lq[d]};continue
   ax=_live_kl(ax0,by,b0);cf=(ax or{}).get("kl");wm=bisect_right(bq,i)if p else-1;ck=_wm_of(ah,i)if ah is not None else None;bw=_TC(lambda:_ap(ci,bk,i,lambda unit,end,pf=None,fm=None:_au(ag,b9,bc,unit,ad,am,ax,d,aj,end,g,pf,fm,xs(t,i)),lambda m,q:t in bg or not m[_aN]and q in RADAR_EXITS,lambda:aa["cf"].get(e)),None,(ValueError,TypeError,KeyError,IndexError,cp.zlib.error))if ck is not None and(ci:=aa[_U9].get((e,ck)))is not None else None;ai,j,aw=[],None,False
   if bw is not None:a,n,w,ae,o,y=bw
   elif p and wm in ay:y,(ao,ae,j,o,aw)=a0(),ay[wm];a={**ao,_aN:bk-_DO(ao[_L])>ao.get(_cd,t11.FRESH_QUARTER_DAYS)}if ao is not None else None
   else:y=a0();a,j=_as(t11.facts_metrics_bundle(y,e,d),y,i,inp,t)if y else(None,{});o,ae=_v5_pre(y,a,i,j),[];a,aw=_deflate_sec_fx(a,j,o.get(_aw),d,g,ad);ay.update({wm:(a,ae,j,o,aw)}if p else{})
   bv[d][t]=c={**c0,_P:[]}
   if a is None:
    c[_N]=_AI
    if bw is None and ce is not None:_ak(aa,e,ce,ah,i,y,None,None,None,None)
   else:
    cd=(wm,tuple((str(r[0]),str(r[1]))for r in am or[]if av<=str(r[0])<=i),tuple((str(r[0]),str(r[1]))for r in cf or[]if av<=str(r[1])<=i),(str(at[0]),tuple(at[2]))if _Af(at,list)and len(at)>=3 and av<=str(at[0])<=i else())if p else()
    if bw is None and p and cd in al:n,w,ai=al[cd]
    elif bw is None:
     n,w=check(y,a,am,d,aj,lambda:(ai.append(1),br())[-1],rev_series=j,fx_rates=ad,filing_rec=ax,sic=ag.get("s"),has_verified_layer=bool(bc),pre=o,text=b9,pit_conn=g,_fx_deflated=True)
     if aw and _7 not in w:w=[*w,_7]
     al.update({cd:(n,w,ai)}if p else{})
    a3=1. if(u:=o.get(_aw))in(None,_AM)else gu.spot_fx_usd(g,u,i,fallback=ad)[0];a4=bool(o["fp"])if"fp"in o else a.get(_bd)==_AS or bool(y and(cy:=[(f,fm)for f,fm in t11.filing_index(y)if f<=i])and t11._filer(cy)=="FPI");a9,cl=a,(n,w);a,n,w=_fpi_fuse(inp,t,a,d,n,w,am,ax,aj,is_fpi=a4,u_fx=a3,unit=u);a5=_AT in w;a={**a,_aN:bk-_DO(a[_L])>t11.FRESH_QUARTER_DAYS}if a5 else a;bf=(_aq(aa,inp,ag["t"],i)if aa else None)if(z:=t in bg or n in RADAR_EXITS and not a[_aN]or(a8[t,d]if(t,d)in a8 else au(t,b0))is None)else None;bi=(None if bf else by())if z else None;b5=bf[1]if bf else liquidity(bi,d,aj)if z else a8[t,d]if(t,d)in a8 else liquidity(au(t,b0),d,aj);b2=(bf[2],bf[3])if bf else(gu.acute_drawdown_break(bi,b0),getattr(bi,"n_total",0)is not None and(gu._fast_bisect_bars(bi,b0)if getattr(bi,_bz,False)else sum(1 for b in bi if b[0]<=b0))<aj[_ce]["min_bars"])if z else None;_ar(aa,inp,ag["t"],i,b5,*b2)if z and aa and not bf else None;c[_a4]=b5;a1=_ac(inp,t,y,b5["px"],d);cr,bd,ar=a1[_cj],a1[_bB],a1[_b7];c[_dj]=cr;bn=t in bg or not a[_aN]and n in RADAR_EXITS;ae.append(_v5_extra_metrics(y,a9,i,j,o))if bn and not ae and bw is None else None;af=(ae[0]if ae else _v5_extra_metrics(ff:=a0(),a9,i,t11.facts_metrics_bundle(ff,e,d)[1]if ff else{},dict(o)))if bn else{}
    if af.get(_a1)==0. and has_item_2_01(am,a[_L],d,aj[_K35]):af={**af,"goodwill_delta":None}
    amx={**af,**a,_P:w};a7,b6=equity_capture_severity(amx,cr,bd,inp.limits,aj,atm_q_sales_pct=ar,b5_12m=sum(1 for fd in((ax or{}).get("atm")or{}).get("b5")or()if _Af(fd,str)and av<=fd<=i));c[_V]=None if c[_V]=="BROKEN"and a7 not in(_AW,_F)and _dil_psc_ok(a0(),i,amx,inp,t)else c[_V];c4=_c4(af,b5["px"],a3,a9 if a4 else a,t,is_fpi=a4,split=_splits_after(inp,t,af.get("shares_filed"),i));x9=a5 and(_cb in a or abs(_DO(a[_L])-_DO(a9[_L]))>10);l=[*w,*b6,*(a.get(_b6)or()),*c4.pop(_P,()),*["SLOAN_CONTINUING_OPS_BASIS"]*bool(af.get(_cW)and not x9)]+([_AV]if bd and cr is None and ar is None else[]);reason=gate_reason(amx,t in ba,c[_V],b5,cr,inp.limits,aj,n,eq_severity=a7,atm_q_sales_pct=ar,actions_corrupt=bool(_Af(ba,dict)and ba.get(_br)));bj=bk-_DO(a[_L]);bz=1. if bj<=180 else max(.25,1.-(bj-180)/365.);b4=not a[_aN]and n in RADAR_EXITS and a7 not in(_AW,_F)and c[_V]not in aj[_aA][_b2]and not b5.get(_cf);bu=_PF(a.get(_aF))or(None if(cz:=_FF(a.get(_Y)))is None or not a3 else cz*a3);cs=({k:v*a3 if type(v)in(int,float)and not re.search("yoy|margin|coverage|roic|_days|_to_|shares_",k)else v for k,v in af.items()if not(x9 and k in(_cb,"cfo","ni_basis","ni_ttm",_ck,"cfo_to_ni"))}if a3 else{})if a5 else af;bl={**a,**cs,**c4,**({**a,**({_Y:bu}if bu else{})}if a5 else{}),_P:l,_bB:bd,_K18:a7};aq=bp(t,d,bl)if callable(bp)else _FF(be.get(t));cb,cq,cc=t11.score_v5(bl,sic=esic,text=atxt,symbol=t,lead_confidence=aq,freshness=bz,tier1_eligible=b4);c[_V]=cyclical_peak_phase(cc,bl,l,c[_V]);c[_J]=None if cc.get(_cR)=="DEFAULT"else cc.get(_J)or c.get(_J);l=list(dict.fromkeys([*l,*gu.erosion_flags(bl,l,aj[_K35])]));sy,gm=_FF(a.get(_O)),_FF(a.get(_T));c.update(flags=l,equity_capture=a7,score=cb,basis=cq,yoy=a[_aG],quarter=a[_L],shares_yoy=None if sy is None else round(sy,4),lead_confidence=None if aq is None else round(aq,4),gross_margin=None if gm is None else round(gm,4),eligible=reason is None,exit_reason=reason,**{k:xv for k in _af if(xv:=bl.get(k))is not None}if a5 else{k:xv*a3 for k in _af if(xv:=af.get(k))is not None}if a3 else{},**_buffett_fields(bl,1. if a5 else a3,bu));gu.finish_row(c,a,l,aj,lambda:b2[0]if z else gu.acute_drawdown_break(au(t,b0),b0),bu);c.update(ready=False,wait_reason=_AY)if(b2[1]if z else False)else c.update(ready=False,wait_reason="COLD_START_NO_FACTS")if not y else c.update(ready=False,wait_reason="COLD_START_NO_NAME")if aj[_ce].get("require_name")and not str(ag.get("n")or"").strip()else None;_ak(aa,e,ce,ah,i,y,a9,o.get(_aw),[_au(ag,b9,bc,o.get(_aw),ad,am,ax,d,aj,a9[_L],g,a9.get(_K14),a9.get(_bL),xs(t,i)),*cl,bool(ai),i if ai else None,aa["cf"].get(e)if ai else None,a4],ae)if bw is None and ce is not None else None
    if ac and ax is None:c[_bS]=True # A15-06: ATM/424B5 status unknown
    if ac and ax is None and t not in bg and c[_R]and c[_aE]:c.update(ready=False,wait_reason=_Z)
 if aa:
  inp.us_flush()
  if ab:
   bo=[(f"us_day|{x[2]}",ab[x[0]],ci)for x in h if x[0]in ab and(ci:=_TC(lambda v=bv[x[0]]:gu._pz(v),None,(TypeError,ValueError)))is not None]
   if bo:cj=max(8,len(days));gu._pec_w(aa["c"],lambda c:(c.executemany(_U36,bo),c.execute(f"DELETE FROM run_memo WHERE k LIKE 'us_day|%' AND k NOT IN (SELECT k FROM run_memo WHERE k LIKE 'us_day|%' ORDER BY k DESC LIMIT {cj})")))
 return bv
def _ab(inp,r):a=str(r[_A]).upper();f=_dattr(inp,_b0).get(a)or{};d,e=_dattr(inp,_ba).get(a),_dattr(inp,_aU).get(a);g,c=r.get(_aB)or f.get(_aB),str(r.get(_cy)or f.get(_cy)or"").strip();b=str(r.get(_W)or f.get(_W)or _dattr(inp,_cY).get(a)or"");h=d[1]if d else c or(e[1]if e else"台灣細分產業");return g,b,c,h,d,e,gu.non_operating_financial(g,f"{h} {c} {b}",inp.cfg.get(_K35)or{})
def _o(inp,day=None):
 if not(_Af(tw:=getattr(inp,"tw_rows",None),list)and tw):return{}
 import bottleneck_top20_v3 as top20,global_universe as gu,global_universe as t11
 for r in(az:=inp.cfg[_ca],a0:=[{**r,_K:al[0],_bD:al[1],_cq:al[2]}for r in tw if _Af(r,dict)and r.get(_A)and None not in(al:=tuple(_FF(r.get(k))for k in(_K,_bD,_cq)))and al[2]>=az["tw_min_ytd_revenue_twd"]and al[0]>=az[_cZ]and al[1]>=az[_cZ]and(day is None or gu._tw_ym_pit_ok(r.get("ym"),day))],(aq:=sorted(a0,key=lambda r:(-r[_K],str(r[_A]))),an:={r[_A]for r in aq if _ab(inp,r)[6]},b3:=[r for r in aq if r[_A]not in an][:az["tw_top"]or None]+[r for r in aq[:az["tw_top"]or None]if r[_A]in an],ae:=getattr(inp,_ch,None)),(bm:=ae.get("TWD")if _Af(ae,dict)else None,bb:=callable(getattr(inp,"bars",None))and day is not None,am:=getattr(inp,"_conn",None)or(gc if _Af(gc:=getattr(inp,_K45,None),gu.sqlite3.Connection)else None)),(bp:=_dattr(inp,_bF),a5:=_dattr(inp,"limits",{"dilution_broken_pct":20.,"atm_block_pct_of_market_cap":50.}),bf:=_dattr(inp,_aU),ba:=_dattr(inp,_bW),au:=f("TW")if callable(f:=getattr(inp,"nonsec_for_market",None))else _dattr(inp,_aS)),ag:=gu._pend(inp,day),(av:=getattr(inp,_bQ,None),e:=(day or _utd()).isoformat(),g0:=gu.spot_fx_usd(am,"TWD",e,fallback=ae)[0]if am is not None else gu.fx_usd("TWD",ae),b5:={},x:=bool(_Af(ag,dict)and ag.get(_br))),b3)[-1]:
  if((o:=str(r[_A]).upper(),y:=r[_K]/1e2,a4:=None if(gu._norm_ym(r.get("ym"))or"")[5:7]=="01"else r[_bD]/1e2,s:=None,j:=False,bu:={},h:=None,sc_disc:=False),m:={_c2:top20.capture_score({_aG:y,_aL:a4})[0],_aG:y,_aL:a4,_bP:None if a4 is None else y-a4,_aI:None,_aO:None,_O:None,_b3:None,_bX:None,_aN:False,_bU:"TW_MONTHLY_PIT"},_Af(ak:=au.get(o),dict)and ak)[-1]:a=[(bl,b2)for bl,b2 in gu._pit_rows(ak,_bO,e)if b2>0];ah=[bl for bl,_ in a[-4:]]if len(a)>=4 else[];by=len(a)>=4 and gu._quarter_gap_ok(ah);p=not by and len(a)>=4 and gu._semi_gap_ok(ah);i=ah[-2:]if p else ah if by else[];h=i[-1]if i else a[-1][0]if a else None;w,a3=a[-1][1]if a else None,a[-3][1]if p and a[-3][1]>0 else gu._year_ago_val(a,h)if h else None;d=(a[-1][1]+a[-2][1]if p else sum(b for _,b in a[-4:]))if i else None;bk,bt,b7,bq,br,ay,s,aj,bd,ar,bv,bj,bu=gu._nonsec_ttm_pack(ak,e,i,ah[:2]if p else p4 if len(p4:=[bl for bl,_ in a[-8:-4]])==4 and gu._quarter_gap_ok(p4)else[],a);ae_s=gu._pit_rows(ak,"quarterlyOrdinarySharesNumber",e)or gu._pit_rows(ak,"annualOrdinarySharesNumber",e);ar,_sr=gu._split_relief(o,day or _utd(),inp,ak,e,i,ae_s,ar);sc_disc=ar is not None and ar<=-.4;ar=None if sc_disc else ar;bu["gm_history"]=bu.pop("_gmh");ax=gu._div(bt,d)if d and d>0 else gu._div(dict(bk).get(h),w)if h and w and w>0 else None;j=ax is not None and cp.is_synthetic_full_gm(ax,1.,bool(gu._pit_rows(ak,"quarterlyCostOfRevenue",e)or gu._pit_rows(ak,"annualCostOfRevenue",e)));ax=None if j else ax;a6,a7=(dict(bk).get(h),gu._year_ago_val(bk,h))if h else(None,None);u=a6/w-a7/a3 if a6 is not None and a7 is not None and w and w>0 and a3 and a3>0 else None;u=None if j else u;m.update({ek:ev for ek,ev in{_T:ax,_aI:u,_O:ar,"ebit":bq,"revenue":d,_Y:d,_cb:br,"ni_ttm":br,_bj:s,_c0:None if s is None or bu.get(_a5)is None else s-abs(bu[_a5]),"cfo":ay,_ck:ay,_c8:aj,_a2:bd,"ar_yoy":bv,_c1:bj,_dp:gu._div(s,d)if d and d>0 else None,**bu}.items()if ev is not None})
  n,be,ac,q,t,aa,bn=_ab(inp,r);ap,a1=o in getattr(inp,"tw_u4_ready",getattr(inp,_dk,set())),bp.get(o);at=m.get(_Y)if m.get(_Y)is not None else b6[-1][1]if _Af(ak,dict)and ak and(b6:=gu._pit_rows(ak,_cN,e))and(ad:=cp.parse_iso_day(b6[-1][0]))is not None and((day or _utd())-ad).days<=gu.MAX_ANNUAL_PROXY_AGE_DAYS else None;g=g0;m[_aF]=bg=at*g if at is not None and g else None;f,bi=None if ap else"COLD_START_NO_U4_BASIS",t[0]if t else aa[0]if aa else None;af,bc=equity_capture_severity(m,None,False,a5,inp.cfg);qcf=inp.cfg.get(_K35)or{};tw_liq=None if m.get(_a2)is None else m[_a2]+(m.get(_cI)or 0.);z=_2 if bn else"REVENUE_CONCEPT_PARTIAL"if m.get(_Y)and(m.get(_T)is not None and m[_T]>float(qcf.get("gross_profit_to_revenue_max",1.05))or m.get("ni_ttm")is not None and m["ni_ttm"]>float(qcf.get("net_income_to_revenue_max",1.05))*m[_Y])else _6 if m.get(_T)is not None and m[_T]<=0. else"SEVERE_MARGIN_COLLAPSE"if m.get(_aI)is not None and m[_aI]<=float(qcf.get("gross_margin_collapse_max",-.1))else"FUNDING_RUNWAY_CRITICAL"if(m.get("ebit")or 0)<0 and(m.get("cfo")or 0)<0 and tw_liq is not None and tw_liq>=0 and 4.*tw_liq/abs(m["cfo"])<float(qcf.get("funding_runway_min_quarters",4.))else _AK if bu.get(_dp,0)is not None and gu.fcf_burn_unfunded(s,m.get(_Y),tw_liq,bu.get(_dp))else None;ab=inp.bars(o)if bb and day is not None else None;a8=g if _PF(g)else bm;bh=liquidity(ab,day,inp.cfg,fx_rate=a8)if ab is not None and _PF(a8)else None;bo=h if _Af(ak,dict)and ak and h else e;sh=next((v for k in("quarterlyOrdinarySharesNumber","annualOrdinarySharesNumber")if(pr:=gu._pit_rows(ak,k,e))and abs(_DO(bo)-_DO(pr[-1][0]))<=400 and(v:=_PF(pr[-1][1]))),None)if _Af(ak,dict)else None;m.update(_c4({**m,_b9:sh,_bE:gm*m[_Y]if(gm:=m.get(_T))is not None and m.get(_Y)else None},(bh or{}).get("px_usd"),g,m,o));bs=ab is not None and gu.is_halted_5d(ab,day,max_bad_days=int((inp.cfg.get(_aA)or{}).get(_bu,inp.cfg.get(_bu,2))));c=gate_reason(m,o in ag or(ab is not None and day is not None and gu.offer_holds(ab,int(day.strftime(_cx)))),a1,bh if bh is not None else{_bi:True,_bG:True},None,a5,inp.cfg,z,eq_severity=af,actions_corrupt=x);c="HALTED_OR_ILLIQUID"if bs and c in(None,_q1,_q3,"HALTED_5D")else c;ap,f=(False,_AY)if ab is not None and day is not None and sum(1 for b in ab if b[0]<=int(day.strftime(_cx)))<inp.cfg[_ce]["min_bars"]else(ap,f);ao=c is None;a9=ao and z is None and af not in(_AW,_F)and a1 not in inp.cfg[_aA][_b2];m[_K18]=af;l=av(o,day,m)if callable(av)else _FF(ba.get(o));aw=f"{q} {ac}"if ac and ac not in q else q;b0,b1,bx=t11.score_v5(m,sic=n,text=aw,symbol=o,lead_confidence=l,freshness=1. if h is None or(bj:=_DO(e)-_DO(h))<=180 else max(.25,1.-(bj-180)/365.),tier1_eligible=a9);rev_t=m.get(_Y)or 0.;ai,bw,bz=[*bc,"TW_MONTHLY_PROXY","PARTIAL_BASIS",*(("GROSS_MARGIN_COGS_MISSING",)if j else()),*(("SHARE_COUNT_DISCONTINUITY",)if sc_disc else()),*(("GROSS_MARGIN_CONTRACTING",)if m.get(_aI)is not None and m[_aI]<=float(qcf.get("gross_margin_contract_flag",-.03))else()),*(("CASH_CONVERSION_WEAK",)if(m.get("ebit")or 0)>0 and m.get("cfo")is not None and m["cfo"]<0 else()),*(("FCF_POSITIVE_CONFIRMED",)if s is not None and rev_t>0 and 0<s<=rev_t and s-abs(bu.get(_a5)or 0.)>0 else()),*(("RECEIVABLES_OUTPACING_REVENUE",)if m.get("ar_yoy")is not None and gu._mat(m.get("accounts_receivable"),rev_t)and gu.sa._wcr(m["ar_yoy"],y)>float(qcf.get("receivables_outpacing_gap",.25))else()),*(("INVENTORY_OUTPACING_REVENUE",)if m.get(_c1)is not None and gu._mat(m.get("inventory"),rev_t)and gu.sa.inv_gap(m,m[_c1],y)>float(qcf.get("inventory_outpacing_gap",.25))else())],_FF(m.get(_O)),_FF(m.get(_T));ai=list(dict.fromkeys([*ai,*gu.erosion_flags(m,ai,qcf)]));a1=cyclical_peak_phase(bx,m,ai,a1);b4={_A:o,_U6:None,_W:be or o,_S:"TW",_aJ:"TWD",_aB:n,_bh:str(n)[:2]if n else None,_az:bi,_ay:q,_E:b0,_aK:b1,_R:ao,_N:c,_P:ai,_K18:af,_bw:_r(bool(t or ac or bi)),_V:a1,_K:y,_bk:r.get("ym"),_aE:ap,_aV:f,_bb:None if l is None else round(l,4),_O:None if bw is None else round(bw,4),_T:None if bz is None else round(bz,4),**({_a4:bh}if bh is not None else{}),**{k:v*g for k,v in((_bj,s),*((k,m.get(k))for k in(_a5,_by,_bx)))if g and _FF(v)is not None},**_buffett_fields(m,g,bg)};b4[_J]=None if bx.get(_cR)=="DEFAULT"else bx.get(_J)or gu.archetype_of(o,aw,m,sic=n);b5[o]=gu.finish_row(b4,m,ai,inp.cfg,lambda:ab is not None and gu.acute_drawdown_break(ab,int(day.strftime(_cx))),bg)
 return b5
def candidate_ids(inp,prev_members,*,ref_day=None):f=inp.cfg[_ca];j=[f"{r['c']:010d}"for r in t11.ranked(inp.records)[:f[_bt]or None]];b,i=set(j),{str(r["t"]).upper():k for k,r in inp.records.items()if r.get("t")};m=set(prev_members);[b.add(k)or j.append(k)for s in sorted(m)if(k:=i.get(s))and k not in b];[b.add(k)or j.append(k)for s in sorted(_bnk_cat()|set(_dattr(inp,_aU)))if"."not in s and(k:=i.get(s))and k not in b]if not f[_bt]or int(f[_bt])>=50 else None;(h:={e.name[3:13]for d in(getattr(inp,"pit_dir",None),getattr(inp,"facts_dir",None))if _Af(d,Path)and d.is_dir()for e in os.scandir(d)if e.name.startswith("CIK")and(e.name.endswith(".json.gz")and len(e.name)==21 or e.name.endswith(".json")and len(e.name)==18)and e.name[3:13].isdigit()},[b.add(k)or j.append(k)for k in sorted(h)if k in inp.records and k not in b])if not f[_bt]else None;[b.add(k)or j.append(k)for o in sorted(inp.news_radar_ciks)if(k:=f"{o:010d}")in inp.records and k not in b]if f.get("news_radar_admission",True)and _Af(getattr(inp,"news_radar_ciks",None),set)else None;c,a=getattr(inp,"companyfacts_collected",None),int(f.get("recent_pit_days",0)or 0);(n:=ref_day or _utd(),(g:=(n-timedelta(days=a)).isoformat(),l:=n.isoformat()),[b.add(k)or j.append(k)for _,k in sorted(((p,k)for k,p in c.items()if k in inp.records and k not in b and g<=p<=l and p>str((inp.records[k]or{}).get("u")or"")),reverse=True)[:100]])if a>0 and _Af(c,dict)and c else None;return j
evaluate_tw=lambda inp,day=None:{}if not getattr(inp,"tw_rows",None)else _o(inp,day)if not(pc:=inp.pec()if callable(getattr(inp,"pec",None))else None)or(sg:=_TC(lambda:_tw_sig(inp,pc,day)))is None else t11.pec_memo(pc,f"tw|{day}",sg,lambda:_o(inp,day));_tw_sig=lambda inp,pc,day:(g:=inp.tw_rows if _Af(getattr(inp,"tw_rows",None),list)else[],d:=gu._pend(inp,day),b:=getattr(inp,_bQ,None),ns:=gu._ns_meta(inp,pc),nb:=getattr(inp,_dk,set()),h:=inp.bar_stats()if callable(getattr(inp,"bar_stats",None))else{},c:=getattr(inp,"_conn",None)or getattr(inp,_K45,None),e:=gu._db_stat(c)if _Af(c,gu.sqlite3.Connection)else None,at:=[_dattr(inp,k)for k in(_bF,_aU,_ba,_bW,_b0,_cY)],ds:=(day or _utd()).isoformat(),hashlib.sha256(json.dumps([pc["e"],ds,day is None,g,e,getattr(inp,_ch,None),callable(getattr(inp,"bars",None)),_dattr(inp,"limits"),bool(_Af(d,dict)and d.get(_br)),{s:[*(a.get(s)for a in at),s in d,b(s,day,None)if callable(b)else None,ns.get(s),s in nb,h.get(cp.bar_cache_name(s).upper()),_TC(lambda:inp.split_events(s,ds))]for s in sorted({str(r[_A]).upper()for r in g if _Af(r,dict)and r.get(_A)})}],default=str).encode()).hexdigest())[-1]
rank_key=lambda c,cfg:((f:=cfg[_aA],b:=c.get(_V),d:=set(c.get(_P)or())),e:=f.get("phase_priority")or("COMMERCIAL_VALIDATION","EARLY_VALIDATION","INSTITUTIONAL_VALIDATION","DISCOVERY"),a:=e.index(b)if b in e else len(e)+1 if b in f["phase_after"]else len(e),(-c[_E],a,int(c.get(_K18)==_Aa),int(_5 in d),len(d&_k),int(c.get(_aK)not in("FULL",_Ac)),int(_H not in d),int(not all((_FF(c.get(k))or-1)>=t for k,t in(("roic",.15),("owner_fcf_margin",.1),("net_cash_usd",0)))),-(c.get(_K)or 0.),c[_A]))[-1]
def _diversify(order,cand,cfg):
 pf,n,c,b,a,e=cfg.get("portfolio")or{},int(cfg[_aR][_aM]),[],[],[],{};h={f:int(pf.get(k,n))for f,k in((_J,"max_archetype_top20"),(_bh,"max_sic2_top20"))};j,i=float(pf.get("diversify_max_score_gap",1e2)),(_J,_U)
 for s in order:
  d=[(f,v)for f in h if(v:=(cand.get(s)or{}).get(f))];g=i in d and e.get(i,0)>=int(pf.get("max_cyclical_top20",3))
  if len(c)<n and not g and all(e.get(k,0)<h[k[0]]for k in d)and(not a or cand[s][_E]>=cand[a[0]][_E]-j):c.append(s);e.update((k,e.get(k,0)+1)for k in d)
  else:(b if g else a).append(s)
 if len(c)==n:return c+[s for s in order if s not in set(c)]
 # names set aside for another cap still count against the cyclical cap
 for s in a:
  g=cand[s].get(i[0])==i[1];(b if g and e.get(i,0)>=int(pf.get("max_cyclical_top20",3))else c).append(s);e[i]=e.get(i,0)+g
 return c+b
def advance(prev,day,cand,recent_changes,cfg):
 import global_universe as rot;l,q=cfg[_aX],cfg[_aR][_aM]+cfg[_aR][_cv];a,exited,b,f,d=list(prev[_M])if prev else[],{},{},{},0;e=float(l.get("min_delta",3.))
 for x in list(a):
  if(c:=cand.get(x))is None or not c[_R]:exited[x]=(c or{}).get(_N)or"UNAVAILABLE";a.remove(x)
 w=sorted((c for c in cand.values()if c[_R]and c[_A]not in a),key=lambda c:rank_key(c,cfg));pf=cfg.get("portfolio")or{};ab,ad,ac=set(pf.get("early_erosion_fast_exit_flags")or()),int(pf.get("early_erosion_min_flags",2)),float(pf.get("early_erosion_score_tolerance",5.));h,p=[c for c in w if c[_aE]and len(ab&set(c.get(_P)or()))<ad],{c[_A]:c[_aV]for c in w if not c[_aE]}
 if prev is None:
  for s in _diversify([c[_A]for c in h],cand,cfg)[:q]:a.append(s);b[s]=_AU
 else:
  j=max(0,min(int(l.get("max_changes_per_day",3)),int(l.get("max_daily_replacements",3)),3,int(l.get("max_changes_per_week",6))-recent_changes))
  for c in h:
   if len(a)>=q or d>=j:break
   a.append(c[_A]);b[c[_A]]=_Ad;d+=1
  for c in(c for c in h if ab and c[_A]not in b and not ab&set(c.get(_P)or())):
   z=sorted((s for s in a if len(ab&set(cand[s].get(_P)or()))>=ad),key=lambda s:(a.index(s)>=cfg[_aR][_aM],cand[s][_E],s));n=next((s for s in z if(c[_E]>cand[s][_E]if ac<=0 else c[_E]>=cand[s][_E]-ac)),None)
   if d>=j or n is None:break
   a[a.index(n)]=c[_A];exited[n],b[c[_A]]="FORENSIC_EROSION_FAST_EXIT",_AL;d+=1
  if a:
   o=min(cand[s][_E]for s in a)
   for c in h:
    if c[_A]not in b:f[c[_A]]=prev.get(_cs,{}).get(c[_A],0)+1 if round(c[_E]-o,6)>=e else 0
  else:f=dict(prev.get(_cs)or{})
  for c in h if len(a)>=q else():
   if d>=j:break
   if f.get(c[_A],0)>=l["confirm_days"]and round(c[_E]-cand[n:=min(a,key=lambda s:(cand[s][_E],s))][_E],6)>=e:
    a[a.index(n)]=c[_A];b[c[_A]]=_AL
    if b.pop(n,None)is None:exited[n]="OUTSCORED";d+=1
 m={s:cand[s][_E]for s in a}
 if prev is None:t,r={_M:sorted(a,key=lambda s:rank_key(cand[s],cfg))},{s:_AU for s in a}
 else:u=[s for s in prev.get("sticky")or prev[_M]if s in a];t=rot.sticky_rank(u,m,top_n=max(len(a),1),buffer=0,min_delta=e);r=t["reasons"]
 i=_diversify(t[_M],cand,cfg);y,aa={s:day if s in b else(prev or{}).get(_aW,{}).get(s,day)for s in i},{s:b.get(s,(prev or{}).get(_be,{}).get(s,_AU))for s in i};return{"day":day,_M:i,"scores":m,"entered":b,_aP:exited,_cl:d if prev else 0,_cs:{k:v for k,v in f.items()if v>0},"moves":{s:r[s]for s in i},_aW:y,"waiting":dict(list(p.items())[:20]),_be:aa,"sticky":t[_M]}
member_rows=lambda entry,cand:[{_A:a,_U6:c[_U6],_W:c[_W],_S:c[_S],_bK:d,_E:round(c[_E],6),_aK:c[_aK],"reasons":[entry[_be][a]]+([b]if b not in(None,*ENTRY_CODES,"HELD_WITHIN_DELTA")else[])+c[_P]+([f"PHASE_{c['phase']}"]if c.get(_V)else[]),_aW:entry[_aW][a],_az:c[_az],_bw:c.get(_bw)or _r(bool(c.get(_az))),_K18:c.get(_K18,_Ae),_ay:c[_ay],_aB:c[_aB],_bh:c[_bh],_V:c.get(_V),**{k:c[k]for k in(_aJ,_J,"period_end",_L,_K14,_bU)if c.get(k)},**({_K:round(float(c[_K]),4)}if c.get(_K)is not None else{}),**{k:c[k]for k in(_a5,_by,_bx,_bj,_O,_T,_bb,"roic",_c0,"owner_fcf_margin","net_cash_usd","ev_to_gp","interest_coverage")if _FF(c.get(k))is not None},**({_aC:c[_aC]}if _Af(c.get(_aC),dict)else{})}for d,a in enumerate(entry[_M],1)for c,b in((cand[a],entry["moves"].get(a)),)];_p=lambda entry,cand,cfg:(a:=cfg.get(_aA)or{},(b:=max(int(a.get("min_us_sec_floor",24)),int(a.get("sec_collection_reserve",0))),e:=set(entry[_M])),[]if(d:=max(0,b-sum(1 for s in entry[_M]if(cand.get(s)or{}).get(_S)==_AE and(cand.get(s)or{}).get(_U6)is not None)))==0 else[{_A:c[_A],_U6:c[_U6],_W:c[_W],_S:_AE,_aB:c.get(_aB),_ay:c.get(_ay),_az:c.get(_az)}for c in sorted((c for s,c in cand.items()if s not in e and c.get(_S)==_AE and c.get(_U6)is not None and c.get(_R)and c.get(_aE)),key=lambda c:rank_key(c,cfg))[:d]])[-1];_i=lambda cand,members,inp=None:((a:=_dattr(inp,"global_identity_counts"),d:={},b:={}),[d.__setitem__(e:=str(m.get(_S)or _AE),d.get(e,0)+1)or(b.__setitem__(m[_J],b.get(m[_J],0)+1)if m.get(_J)else None)for m in members[:20]],{"standard":"serenity-100x-v1","global_identity_total":sum(a.values()),"global_identity_markets":dict(sorted(a.items())),"evaluated_us":sum(1 for c in cand.values()if c.get(_S)==_AE),"evaluated_nonus":sum(1 for c in cand.values()if c.get(_S)!=_AE),"eligible_us":sum(1 for c in cand.values()if c.get(_S)==_AE and c.get(_R)),"eligible_nonus":sum(1 for c in cand.values()if c.get(_S)!=_AE and c.get(_R)),"markets_in_top20":dict(sorted(d.items())),"archetypes_in_top20":dict(sorted(b.items())),_cK:bool((_dattr(inp,"cfg").get(_ca)or{}).get(_cK))})[-1];_af=_bj,_a5,_by,_bx;RADAR_EXITS=None,_D,_q1;RADAR_KEYS=_A,_S,_W,_aJ,_E,_K,_T,_O,_J,_ay,_K18,_aB,_az,_bS;_WG_EXITS=_q3,_q0,_AB,"QUARTER_FEED_GAP"
def discovery_radar(cand,live,cfg):
 rc=cfg.get(_bv)or{}
 if not rc.get("enabled"):return[]
 i,b,mb,ms,e=cfg[_K35][_bR],cfg[_aA][_bN],float(rc.get("max_bottleneck_rev_usd",0.)),float(rc.get("min_bottleneck_score",rc.get("min_score",50.))),[];bc=_bnk_cat()if mb>0 else frozenset()
 for g,c in cand.items():
  d,f,a=_FF(c.get(_aF)),_FF((c.get(_a4)or{}).get("dv")),_FF(c.get(_E));bl=bool(c.get(_az)or g in bc);fls=set(c.get(_P)or());qf=bool((_PSC_FL|{_AG,_3})&fls)
  if g in live or c.get(_N)not in RADAR_EXITS or c.get(_aK)!=_Ac or c.get(_aE)is False or c.get(_b4)or str(c.get(_ay)or"").endswith("市場標的")or _Af(c.get(_aC),dict)and not c.get(_J):continue
  if d is None or f is None or a is None or d<rc["min_revenue_ttm_usd"]or f<rc[_dl]:continue
  ub=bl and qf and mb>0 and c.get(_N)is None and d<=mb and((_FF(c.get(_K))or 0.)>=.5 or bool({_3,_AX}&fls))
  if d>=i and f>=b and not ub or a<(ms if bl and qf and mb>0 and c.get(_N)in(None,_D)else float(rc.get("min_score",50.))):continue
  # A15-03: no lead bonus or bypass
  e.append((a,g,d,f))
 e.sort(key=lambda p:(-p[0],p[1]));j=[]
 for l,(a,g,d,f)in enumerate(e[:int(rc.get(_aM,20))],1):c=cand[g];h={k:c.get(k)for k in RADAR_KEYS};h.update(symbol=g,rank=l,score=a,revenue_ttm_usd=d,adv_usd=f);h[_P]=sorted(c.get(_P)or());h["pool_exit_reason"]=c.get(_N);h["risk_tags"]=["SMALL_CAP_DISCOVERY"]*(d<i)+["LIQUIDITY_TIER_B"]*(f<b);j.append(h)
 return j
_bnk_cat=lambda:cp.stat_memo(ROOT/_aH/"bottleneck-search-catalog-v1.json",_STAT_CACHE,8,lambda p:frozenset(str(it[0]).upper()for t in(cp.safe_read_json(p)or{}).get("topics")or()for it in t.get("leaders")or()if _Af(it,list)and it),frozenset())
def _bw_rows(cand):
 if not _Af(cand,dict):return[]
 bc=_bnk_cat();r=lambda s,c:{_A:s,_E:round(float(c[_E]),2),_K:round(float(c[_K]),4),_T:c.get(_T),**({_O:round(float(sy),4)}if(sy:=_FF(c.get(_O)))is not None else{}),_J:c.get(_J),_aB:c.get(_aB),_ay:c.get(_ay),_df:(c.get(_aC)or{}).get(_df),**({_aV:_Z}if c.get(_bS)else{})};ok=lambda c:_Af(c,dict)and(c.get(_R)or c.get(_N)in RADAR_EXITS)and _FF(c.get(_K))is not None and _FF(c.get(_E))is not None;return[r(s,cand[s])for s in sorted(bc)if ok(cand.get(s))]+[{**r(s,c),"auto":True}for s,c in sorted(cand.items(),key=lambda kv:(-(_FF(kv[1].get(_E))or 0.),kv[0]))if s not in bc and ok(c)and(c.get(_J)=="HARDWARE_SUPPLY_BOTTLENECK"or c.get(_az)and c.get(_J)!="BIOTECH_PHARMA_MEDTECH")and str(c.get(_aB)or"")!="3861"][:45]
def _s1_label(rows,inp):
 """Label members without archetype evidence through System One. Display only: scores, caps and selection read the candidates, and the seal skips a row with this basis when it fills the bottleneck list."""
 for r in rows if hasattr(inp,"root")else():
  r.pop("archetype_basis",None)
  if not r.get(_J)and(d:=_TC(lambda:t11.sa.disambiguate_archetype(r[_A],r.get(_aB),r.get(_ay),{_T:r.get(_T),_aG:r.get(_K)},name=r.get(_W),root=inp.root),{})).get(_aK)=="SYSTEM_ONE":r.update({_J:d[_J],"archetype_basis":"SYSTEM_ONE"})
 return rows
def pool_doc(entry,cand,ledger,cfg,day,*,inp=None):
 m,h,g=timedelta(days=cfg[_aX][_bs]),set(entry[_M]),{}
 for d in sorted(ledger[_I]):
  if d>day:continue
  e=ledger[_I][d]
  for i,k in e[_aP].items():
   b,a=cand.get(i)if _Af(cand,dict)else None,{}
   if _Af(b,dict):
    gr=b.get(_N)or("OUTSCORED"if b.get(_R)and k!="FORENSIC_EROSION_FAST_EXIT"else k)
    if gr and gr!=k:a[_dh]=gr
    for ek in _K18,_J:
     if b.get(ek):a[ek]=b[ek]
    for fk in _K,_O,_T:
     if(fv:=_FF(b.get(fk)))is not None:a[fk]=round(fv,4)
    if(n:=(b.get(_aC)or{}).get("falsifiers")or[])and _Af(n[0],str):a["falsifier"]=n[0][:80]
   g[i]={_A:i,_W:e[_bo].get(i,""),_cc:d,"reason":k,"last_score":e[_dm].get(i),"last_rank":e[_dr].get(i),**a}
 l=[r for s,r in g.items()if s not in h and date.fromisoformat(day)-date.fromisoformat(r[_cc])<=m];f,j=_s1_label(member_rows(entry,cand),inp),int(cfg[_aR][_aM]);gt=[r for r in f if(cand.get(r[_A])or{}).get(_R)][:j];bw=_bw_rows(cand);wg=[c[_A]for c in sorted((c for s,c in cand.items()if c.get(_S)!=_AE and s not in h and(not c.get(_aE)or c.get(_N)in _WG_EXITS)and not(c.get(_aF)is not None and c[_aF]<cfg[_K35][_bR])),key=lambda c:(-c.get(_E,0.),-(c.get(_K)or 0.),c[_A]))[:40]];return{_cu:SCHEMA,_aQ:day,_aM:j,_cv:cfg[_aR][_cv],_bs:cfg[_aX][_bs],"config_sha256":hashlib.sha256(CONFIG.read_bytes()).hexdigest(),_aY:f,_bc:gt,_bZ:_i(cand,f,inp),**({_cX:o}if callable(lt:=getattr(inp,_cX,None))and(o:=cp.try_do(lambda:lt(day),{}))else{}),**({_cL:bw}if bw else{}),"sec_core_reserve":_p(entry,cand,cfg),"waiting_tw":sorted(s for s,c in cand.items()if c[_S]=="TW"and not c[_aE]and s not in h),_cV:wg,"waiting":[c[_A]for c in sorted((c for c in cand.values()if c.get(_aV)==_Z),key=lambda c:(-c[_E],c[_A]))][:40],_cm:sorted(l,key=lambda r:(r[_cc],r[_A])),_bv:_TC(lambda:discovery_radar(cand,h,cfg),[])}
_q=lambda out:a if _Af(a:=cp.safe_read_json(out/_U5/_aD/LEDGER_FILE),dict)and _Af(a.get(_I),dict)else{_cu:SCHEMA+"-ledger",_I:{}}
def _l(inp):
 if not _Af(getattr(inp,"root",None),Path):return{}
 b={str(r["t"]).upper():str(r["n"])for r in _dattr(inp,_a7).values()if r.get("t")and r.get("n")}
 for d in"config/serenity-ticker-map-v1.json","config/company-zh-names-v1.json":
  if _Af(e:=cp.safe_read_json(inp.root/d),dict):
   for c in"cashtags",_bo:
    a=e.get(c)
    if _Af(a,dict):
     for it in a.values():
      if _Af(it,dict)and it.get(_A)and it.get(_W):b.setdefault(str(it[_A]).upper(),str(it[_W]))
    elif _Af(a,list):
     for it in a:
      if _Af(it,dict)and it.get(_A)and it.get(_bl):b[str(it[_A]).upper()]=str(it[_bl])
 return b
def _merge_day_candidates(us_map,global_map,tw_map):
 b=dict(us_map);a=lambda g:g is None or g.get(_aK)==_AI or g.get(_N)==_AB
 for c,d in tw_map.items():
  if a(global_map.get(c)):b[c]=d
 for c,g in global_map.items():
  if not(c in tw_map and a(g)):b[c]=g
 return dedupe_listings(b)
_eval_global=lambda gu,inp,dates,pinned:gu.evaluate_global(inp,dates,pinned_symbols=pinned)if"pinned_symbols"in gu.evaluate_global.__code__.co_varnames else gu.evaluate_global(inp,dates);_eval_tw=lambda inp,dt:evaluate_tw(inp,dt)if"day"in evaluate_tw.__code__.co_varnames else evaluate_tw(inp);_cand_ids=lambda inp,members,dt:candidate_ids(inp,members,ref_day=dt)if"ref_day"in candidate_ids.__code__.co_varnames else candidate_ids(inp,members);_eval_1d=lambda gu,inp,ids,dt,pinned:_merge_day_candidates(evaluate_us(inp,ids,[dt],pinned)[dt],_eval_global(gu,inp,[dt],pinned)[dt],_eval_tw(inp,dt));_ADR_DESC,_NAME_STOP,_NAME_SUFFIX=re.compile(r"(?:\bDL-|\b(?:ADRS?|ADS|GDRS?)\b)"),frozenset("the first united american global national general new china taiwan japan korea pacific".split()),frozenset("inc corp corporation co ltd limited plc ag nv sa se holdings holding group".split())
_CLASS_RE=re.compile(r"\b(?:class|series|ord(?:inary)?)\s+[a-c]\b|\b[a-c]\s+(?:shares?|stock)\b",re.I)
def _issuer_root(name):
 a=[t for t in re.sub(r"[^\w ]+"," ",_CLASS_RE.sub(" ",str(name or"")).lower()).split()if t not in _NAME_SUFFIX]
 while a and a[0]in _NAME_STOP:a.pop(0)
 return a[0]if a and len(a[0])>=3 else""
_class_base=lambda sym:re.sub(r"[-.][A-C]$","",str(sym).upper().rsplit(".",1)[0])
def _ao(c):
 k=c.get(_U6)
 if not k or _Af(k,bool):return None
 try:return v if(v:=int(k))>0 else None
 except(TypeError,ValueError):return None
def _fp(a,b,tol,need=False,gm_tol=None):
 """Financial fingerprint: same quarter (+-10 d); TTM USD revenue and YoY within tol, gross margin within gm_tol (default tol); at least one of margin/YoY known on both (need: both).""";q1,q2=(cp.parse_iso_day(str(x.get(_bk)or"")[:10])for x in(a,b));r1,r2=(_PF(x.get(_aF))for x in(a,b));g,y=(a.get(_T),b.get(_T)),(a.get(_K),b.get(_K))
 if None in(q1,q2,r1,r2)or abs((q1-q2).days)>10 or abs(r1/r2-1.)>tol or(None in(*g,*y)if need else None in g and None in y):return False
 return(None in g or abs(g[0]-g[1])<=(tol if gm_tol is None else gm_tol))and(None in y or abs(float(y[0])-float(y[1]))<=tol)
def dedupe_listings(cand):
 """Theorem 68: one seat per issuer. Strong equivalence closure (union-find) over CIK, ADR pairs, entity keys, exact ISIN,
 and issuer root or class-stripped ticker plus a financial fingerprint (0.5% same market, 2% cross-market incl. A+H); a bare
 cross-market fingerprint only attaches one hop to the winner's strong set. The winner is the unique maximum of
 (eligible and ready, primary_listing_rank, eligible, score, ADV, symbol), so the result does not depend on input order.""";import build_price_shards as t05;ad=dict(cp.stat_memo(ROOT/_aH/_cJ,_STAT_CACHE,8,t05.load_adr_map,{}));w={x:a for a,v in ad.items()for x in(a,*v.get("all_listings",()))};S=sorted(cand);e={x:_ao(cand[x])for x in S};h={x:_issuer_root(cand[x].get(_W))for x in S};t={x:x for x in S};d=lambda u,v:e[u]is not None and e[v]is not None and e[u]!=e[v];mk=lambda x:cand[x].get(_S);key=lambda x,k:str(cand[x].get(k)or"").strip().upper()
 def strong(u,v):
  if d(u,v):return False
  a,b,same=cand[u],cand[v],mk(u)==mk(v)
  if e[u]is not None and e[u]==e[v]or w.get(u)and w.get(u)==w.get(v)or any(key(u,k)and key(u,k)==key(v,k)for k in("wikidata","entity_id","isin")):return True
  if h[u]and h[u]==h[v]:return _fp(a,b,.005)if same else _fp(a,b,.02,gm_tol=.03)
  return same and _class_base(u)==_class_base(v)and _fp(a,b,.005)
 weak=lambda u,v:not d(u,v)and mk(u)!=mk(v)and _fp(cand[u],cand[v],.001,True,.005)
 def other_company(u,v):
  """The local model knows the two names as different companies; no answer keeps the fingerprint rule."""
  if str(cand[u].get(_W)).lower()==str(cand[v].get(_W)).lower():return False
  one,two=(f"{cand[x].get(_W)} ({x}{', New York'if mk(x)=='US'else''})"for x in sorted((u,v)))
  return cp.s1_ask("listing_pair",{"listing_1":one,"listing_2":two},priority=1)=="DIFFERENT"
 def find(x):
  while t[x]!=x:t[x]=t[t[x]];x=t[x]
  return x
 bk,sp,wp={},set(),set()
 for x in S:
  for k in(1,e[x]),(2,w.get(x)),(3,key(x,"wikidata")),(4,key(x,"entity_id")),(5,key(x,"isin")),(6,h[x]),(7,mk(x),_class_base(x)):
   if k[-1]:bk.setdefault(k,[]).append(x)
 for g in bk.values():sp.update(p for p in itertools.combinations(g,2)if strong(*p))
 el=sorted((x for x in S if(cand[x].get(_R)or cand[x].get(_N)in RADAR_EXITS)and _PF(cand[x].get(_aF))),key=lambda x:(cand[x][_aF],x))
 for n,u in enumerate(el):wp.update(p for v in itertools.takewhile(lambda v,r=cand[u][_aF]:cand[v][_aF]<=1.005*r,el[n+1:])if weak(*(p:=(u,v)))and(tuple(sorted(p))in sp or not other_company(u,v)))
 for u,v in sorted(sp|wp):
  if find(u)!=find(v):t[find(v)]=find(u)
 sa_,wa_={},{}
 for m_,ps in(sa_,sp),(wa_,wp):
  for a,b in ps:m_.setdefault(a,set()).add(b);m_.setdefault(b,set()).add(a)
 def grow(seed,g):
  q=set(seed)
  while n:={y for x in q for y in sa_.get(x,())if y in g and y not in q}:q|=n
  return q
 p={}
 for x in S:p.setdefault(find(x),[]).append(x)
 dv=lambda x:_FF((cand[x].get(_a4)or{}).get("dv"))or 0.;ac=lambda x:bool(_ADR_DESC.search(str(cand[x].get(_W)or"").upper()))or mk(x)=="DE"and str(cand[x].get(_aJ)or"").upper()!="EUR";rank=lambda x,g:(e[x]is not None and(ad.get(x)or{}).get("ratio")==1 and not ac(x)and dv(x)>=2.*max((dv(y)for y in g if y!=x),default=0.),w.get(x)!=x,not ac(x),bool(cand[x].get(_aE)))
 Q=[*map(set,p.values())]
 for g in Q:
  if len(g)<=1:continue
  k=max(g,key=lambda x:(bool(cand[x].get(_R)and cand[x].get(_aE,True)),rank(x,g),bool(cand[x].get(_R)),cand[x].get(_N)in RADAR_EXITS,round(_FF(cand[x].get(_E))or 0.,4),dv(x),x))
  if not(cand[k].get(_R)or cand[k].get(_N)in RADAR_EXITS):continue
  j=grow({k},g);j=grow(j|{y for x in j for y in wa_.get(x,())if y in g},g)
  for x in sorted(j-{k}):
   if not d(x,k):
    if cand[x].get(_R):cand[x]={**cand[x],_R:False,_N:"CROSS_LISTING_DUPLICATE",_b4:k}
    elif cand[x].get(_N)in RADAR_EXITS:cand[x]={**cand[x],_b4:k}
  Q.append({x for x in g-{k}if x not in j or d(x,k)})
  if"_m"in cand[k]and(o:=next((cand[x]for x in sorted(j-{k},key=lambda x:(not cand[x].get(_aB),x))if not d(x,k)and(cand[x].get(_aB)or cand[x].get(_J)and not cand[k].get(_J))),None)):cand[k]=t11.adopt_sic(cand[k],o)
 return{x:{k:v for k,v in c.items()if k!="_m"}for x,c in cand.items()}
def _ag(entry,old,mv):
 for s in entry[_M]:
  if s in old[_M]:entry[_aW][s]=(old.get(_aW)or{}).get(s,entry[_aW][s]);entry[_be][s]=(old.get(_be)or{}).get(s,_AU)
 entry[_aP]={s:"POOL_CUTOVER"for s in old[_M]if s not in entry[_M]};entry.update(superseded_order=list(old[_M]),rebaseline={"from":old.get(_aT)or"<8.0.0","to":mv},changes=0)
def _same_seat(p,cand,out):
 """The day before, with the new ticker of a member whose company trades under another one now: the seat belongs to the company."""
 ciks={m[_A]:m.get(_U6)for m in(cp.safe_read_json(out/_U5/_aD/POOL_FILE)or{}).get(_aY)or()}if p else{};now={c[_U6]:s for s,c in cand.items()if c.get(_U6)and c.get(_S)==_AE}
 new={s:now[k]for s in(p[_M]if p else())if s not in cand and(k:=ciks.get(s))in now and now[k]not in p[_M]}
 return p if not new else{**p,**{k:[new.get(s,s)for s in p[k]]for k in(_M,"sticky")if p.get(k)},**{k:{new.get(s,s):v for s,v in p[k].items()}for k in("scores",_aW,_be,_bo,_cs)if p.get(k)}}
def run_days(inp,days,out,*,write=True):
 ag,a,j=inp.cfg,_q(out),{};mv=ag[_aX].get(_aT)
 if af:=[d for d in days if d not in a[_I]or a[_I][d].get(_aT)!=mv]:
  b0=sorted(x for x in a[_I]if x<min(af));h,g=a[_I][b0[-1]][_M]if b0 else[],[date.fromisoformat(d)for d in af];ah={dt:_cand_ids(inp,h,dt)for dt in g};ae=list(dict.fromkeys(k for x in ah.values()for k in x));aa,v,o=evaluate_us(inp,ae,g,h),_eval_global(gu,inp,g,h),_l(inp)
  for d,dt in zip(af,g):
   w=sorted(x for x in a[_I]if x<d);p=a[_I][w[-1]]if w else None;aj=p[_M]if p else[];am=set(ae).difference(_cand_ids(inp,aj,dt));j[d]=_merge_day_candidates({s:c for s,c in aa[dt].items()if s in aj or str(c.get(_U6)).zfill(10)not in am},v[dt],_eval_tw(inp,dt));p=_same_seat(p,j[d],out);u=p if p is not None else a[_I].get(d);rb=u is not None and u.get(_aT)!=mv;f=advance(None if rb else p,d,j[d],sum(a[_I][x][_cl]for x in w[-4:]),ag)
   # over half the pool gone in one day is a missing or damaged input file, not the market: keep the last good pool
   cp.req(rb or len(f[_aP])*2<=len(aj),"POOL_MASS_EXIT")
   if p is None:f[_aP]={}
   if rb:_ag(f,u,mv)
   f[_aT]=mv;al,y={s:i for i,s in enumerate(u[_M],1)}if u else{},u.get(_bo)or{}if u else{};f[_bo]={s:j[d][s][_W]if s in j[d]else y.get(s)or o.get(s,"")for s in[*f[_M],*f[_aP]]};f[_dm],f[_dr]={s:(u.get("scores")or{}).get(s)if u else None for s in f[_aP]},{s:al.get(s)for s in f[_aP]};a[_I][d]=f
 z=(date.fromisoformat(max(a[_I]))-timedelta(days=ag[_aX]["ledger_keep_days"])).isoformat()if a[_I]else"";a[_I],m={d:e for d,e in a[_I].items()if d>=z},days[-1];b,l=date.fromisoformat(m),a[_I][m][_M]
 if m not in j:j[m]=_eval_1d(gu,inp,_cand_ids(inp,l,b),b,l)
 ad,ac=timedelta(days=ag[_aX][_bs]),set(l)
 if n:=sorted({s for dk,e in a[_I].items()if dk<=m and b-date.fromisoformat(dk)<=ad for s in e.get(_aP)or()if s not in ac and s not in j[m]}):
  ak={str(r["t"]).upper():k for k,r in _dattr(inp,_a7).items()if _Af(r,dict)and r.get("t")};ab,t=[ak[s]for s in n if"."not in s and s in ak],[s for s in n if"."in s];q=_merge_day_candidates(evaluate_us(inp,ab,[b],n)[b]if ab else{},_eval_global(gu,inp,[b],t)[b]if t else{},{})
  for s in n:
   if s in q:j[m][s]=q[s]
 ai=pool_doc(a[_I][m],j[m],a,ag,m,inp=inp);ai.update(generated_at=cp.utc_stamp(),atm_caps=_atm_caps(j[m]),growth_basis=growth_basis(ai,j[m]))
 if write:atomic_write(out/_U5/_aD/LEDGER_FILE,canon(a));atomic_write(out/_U5/_aD/POOL_FILE,canon(ai))
 ai["_candidates"],ai["_ledger"]=j[m],a;return[ai]
def growth_basis(doc,cand):
 """{symbol: basis} for shown names whose revenue growth is not one reported quarter against a year ago; the card must say so."""
 names={str(r.get("symbol")).upper()for k in("members","global_top20","discovery_radar","bottleneck_watchlist")for r in doc.get(k)or()if isinstance(r,dict)}
 return{s:b for s in sorted(names)if(b:=(cand.get(s)or{}).get("yoy_basis"))}
def refresh_numbers(inp,day,out):
 e,dt=out/_U5/_aD/POOL_FILE,date.fromisoformat(day);b=cp.rjson(e);ps=[str(r[_A]).upper()for r in b[_aY]if r.get(_A)];fr=_Af(getattr(inp,_a7,None),dict);ids=_cand_ids(inp,ps,dt)if fr else[f"{r['cik']:010d}"for r in b[_aY]if r.get(_U6)];g=_eval_1d(gu,inp,ids,dt,ps);d=[]
 for a in b[_aY]:
  a.pop("lifecycle",None);c=g.get(a[_A]) # shortcut: strips pre-v14.5.1 Serenity lifecycle from carried rows, removable after one run_days rebuild
  if not(c and c[_R]):
   if c:a.update(gate_reason=c.get(_N),eligible=False)
   continue
  a.pop(_dh,None);a.update(score=round(c[_E],6),basis=c[_aK],**{k:c[k]for k in(_ay,_W,_aJ,_az,_R,_P,_K18)if k in c})
  for k,v in(_J,c.get(_J)),(_V,c.get(_V)),(_bk,c.get(_bk)),*((f,None if(x:=_FF(c.get(f)))is None else round(x,4))for f in(_K,_T,_O)),(_aC,c.get(_aC)if _Af(c.get(_aC),dict)else a.get(_aC)):
   if v is None:a.pop(k,None)
   else:a[k]=v
  d.append(a)
 if not d and b.get(_bc):return b # a cold start keeps the seeded list
 _s1_label(d,inp);by={r[_A]:r for r in d};d=[by[s]for s in _diversify(list(by),g,inp.cfg)];b[_bc]=[{**r,_bK:i}if _bK in r else r for i,r in enumerate(d[:int(b.get(_aM)or inp.cfg[_aR][_aM])],1)];dr,bw=_TC(lambda:discovery_radar(g,set(ps),inp.cfg)),_bw_rows(g)
 if dr is not None and(fr or dr):b[_bv]=dr
 if bw:b[_cL]=bw
 if fr:b[_bZ]=_i(g,b[_aY],inp)
 if not fr or dr is not None:b["numbers_asof"]=day
 b.update(generated_at=cp.utc_stamp(),atm_caps=_atm_caps(g),growth_basis=growth_basis(b,g));atomic_write(e,canon(b));return b
_atm_caps=lambda cand:{s:round(x,2)for s,c in cand.items()if(x:=_FF(c.get(_dj)))is not None}
def global_top20_snapshot(inp,day):
 dt=date.fromisoformat(day);a=_eval_1d(gu,inp,_cand_ids(inp,[],dt),dt,[]);d=[a[s]for s in _diversify([c[_A]for c in sorted((c for c in a.values()if c[_R]and c[_aE]),key=lambda c:rank_key(c,inp.cfg))],a,inp.cfg)];e=[{_bK:i,_A:c[_A],_W:c[_W],_S:c[_S],_aJ:c.get(_aJ,_AM),_E:round(c[_E],6),_aK:c[_aK],_K:None if c.get(_K)is None else round(float(c[_K]),4),_az:c.get(_az),_ay:c.get(_ay),_V:c.get(_V),_K18:c.get(_K18,_Ae),_P:c.get(_P,[]),_J:c.get(_J),_aC:c.get(_aC)}for i,c in enumerate(d[:int(inp.cfg[_aR][_aM])],1)];f={}
 for c in a.values():
  if not c[_R]and(r:=c.get(_N)):f[r]=f.get(r,0)+1
 b=[{_A:c[_A],_S:c[_S],_aV:c.get(_aV)or c.get(_N)}for c in sorted(a.values(),key=lambda x:(-x.get(_E,0.),x[_A]))if c.get(_S)!=_AE and(not c.get(_aE)or not c.get(_R))][:40];return{_cu:"global-top20-serenity-v1",_aQ:day,_bc:e,_bZ:_i(a,e,inp),"rejected_summary":dict(sorted(f.items(),key=lambda kv:(-kv[1],kv[0]))),_cV:b}
def deal_review(filings,doc):
 """Deals only a person can settle: registry entries past their review date and names with merger letters (425) whose role is unknown."""
 known={str(e.get(k)).upper()for e in doc["entries"]for k in("target_symbol","acquirer_symbol")}
 letters=sorted(s for s,r in filings.items()if _Af(r,dict)and s not in known and"425"in(forms:={x[0]for x in r.get("ma")or()})and"S-4"not in forms and not r.get("ml")and not(r.get("mt")or[0])[-1]and max((str(x[1])for x in r.get("ma")or()if x[0]=="425"),default="")>max((str(x[0])for x in r.get("me")or()if x[1]in("CLOSED","TERMINATED")),default=""))
 return"~".join([e["target_symbol"]for e in doc["entries"]if"REVIEW_OVERDUE"in e["flags"]]+letters)
def seal_job(root,now,out=None):
 try:return _seal_job(root,now,out)
 except gu.sqlite3.DatabaseError:
  if not gu.pec_damaged(root):raise
 return _seal_job(root,now,out) # the evaluation cache was damaged; this open deletes it
def _seal_job(root,now,out):
 root,out=Path(root),out or Path(root);tw=root/_U5/_aD/_bV
 with Inputs(root,tw if tw.is_dir()else None)as c:
  if not(b:=[d for d in c.trading_days()if d<now.date().isoformat()]):return None
  # a file destroyed by a power cut must stop the run and keep the last pool: without it every US company, or every filing gate, would drop out unseen
  for name,rows in("sec_universe",c.records),("sec_filings",c.filings):cp.req(rows or not((root/_U5/_aD/name/"latest.json").is_file()or(out/_U5/_aD/POOL_FILE).is_file()),"POOL_INPUT_DAMAGED:"+name)
  cp.req(not(_Af(p:=c.pending_for(date.fromisoformat(b[-1])),dict)and p.get(_br)),"POOL_INPUT_DAMAGED:corporate_actions")
  (out/_U5/_aD).mkdir(parents=True,exist_ok=True)
  with __import__("ranking_write_policy")._locked(out/_U5/_aD/"active_pool.lock"):
   lg=_q(out)[_I];a=max((x for x in lg if x<=b[-1]),default=None);e=a is not None and lg[a].get(_aT)==c.cfg[_aX].get(_aT)
   if e and b[-1]<=a==(cp.safe_read_json(out/_U5/_aD/POOL_FILE)or{}).get(_aQ):return refresh_numbers(c,b[-1],out) # else the pool file is missing, torn or older than the ledger
   r=None # v14.5.2: replay up to 5 missed trading days (about 1 min each) so a long power-off needs no manual replay
   for d in[x for x in b[-5:]if x>a]if e and b[-1]>a else[b[-1]]:r=run_days(c,[d],out)[0]
   if review:=deal_review(_dattr(c,_co),top.load_actions(root/_aH/"corporate-actions-v1.json"if(root/_aH/"corporate-actions-v1.json").is_file()else ACTIONS,today=now.date())):__import__("v342_cadence").append_run_log(out,"deals","REVIEW",review[:80])
   return r
def main(argv=None):
 if(ap:=argparse.ArgumentParser(description=__doc__.split("\n")[0]),ap.add_argument("job",choices=("seal","refresh","replay",_c9)),ap.add_argument("--root",required=True,type=Path),[ap.add_argument(k,**kw)for k,kw in(("--out",{"type":Path}),("--day",{}),("--days",{}),("--tw-dir",{"type":Path}),("--bars-overlay",{"type":Path}))],a:=ap.parse_args(argv),e:=a.out or a.root,c:=a.tw_dir or(a.root/_U5/_aD/_bV if(a.root/_U5/_aD/_bV).is_dir()else None),a.job=="seal")[-1]:
  try:b=seal_job(a.root,datetime.now(timezone.utc),e)
  except Exception as x: # the caller only sees the exit code: run.log needs the reason
   import v342_cadence as cadence;cadence.append_run_log(a.root,"pool","FAILED",re.sub("[^A-Za-z0-9_=.:~-]+","_",f"{type(x).__name__}:{cadence.sanitize_text(x)}")[:80])
   if type(x)is __import__("sqlite3").DatabaseError:return 3 # damaged, not locked: the collector repairs the database and starts the pool again
   raise
  print(json.dumps({_aQ:(b or{}).get(_aQ)}))
  if gu.PIT_DAMAGED:import v342_cadence as cadence;cadence.append_run_log(a.root,"pool","FAILED","DatabaseError:pool_is_good_but_a_page_is_not");return 3
  return 0
 with Inputs(a.root,c,bars_overlay=a.bars_overlay)as d:
  if(f:=a.day or(td:=d.trading_days())and td[-1]or datetime.now(timezone.utc).date().isoformat(),a.job!="replay")[-1]:print(json.dumps(global_top20_snapshot(d,f),ensure_ascii=False,indent=2))if a.job==_c9 else refresh_numbers(d,f,e);return 0
  if not(a.days or a.day or td)or(b:=run_days(d,a.days.split(",")if a.days else[f],e)[0],False)[-1]:return 1
 print(json.dumps({_aQ:b[_aQ],_aY:len(b[_aY]),_bc:len(b.get(_bc,[])),_cm:len(b[_cm])}));return 0
import global_universe as t11;gu=t11;import bottleneck_top20_v3 as top;ACQUIREE_TAG,ACQ_SPEND_TAGS,NI_TAGS,OI_TAGS,CFO_TAGS,CAPEX_TAGS,CASH_TAGS,AR_TAGS,INV_TAGS,QUALITY_TAGS=cp.ACQUIREE_TAG,cp.ACQ_SPEND_TAGS,cp.NI_TAGS,cp.OI_TAGS,cp.CFO_TAGS,cp.CAPEX_TAGS,cp.CASH_TAGS,cp.AR_TAGS,cp.INV_TAGS,cp.QUALITY_TAGS;CAPEX_FALLBACK_TAGS=[(_a6,"PaymentsToAcquireProductiveAssets")];IE_TAGS,STD_TAGS,LTD_TAGS,LTD_TOTAL_TAGS,STI_TAGS,RCF_TAGS,GW_TAGS,TA_TAGS,SBC_TAGS,DA_TAGS,AMORT_TAGS,DR_TAGS,EQ_TAGS,INTANG_TAGS=cp.IE_TAGS,cp.STD_TAGS,cp.LTD_TAGS,cp.LTD_TOTAL_TAGS,cp.STI_TAGS,cp.RCF_TAGS,cp.GW_TAGS,cp.TA_TAGS,cp.SBC_TAGS,cp.DA_TAGS,cp.AMORT_TAGS,cp.DR_TAGS,cp.EQ_TAGS,cp.INTANG_TAGS;_days,_near,_ttm,_fresh_ttm=lambda row:(date.fromisoformat(row[_G])-date.fromisoformat(row[_bI])).days,lambda series,end,back_days:top._near(series,end,back_days),cp.ttm_sum,lambda series,end:cp.ttm_sum(series,end,125);period_consistent=lambda series,end,q:bool((c:=series.get(end))and(d:=_near(series,end,365))and q[_cS]<=(a:=_days(c))<=q[_cT]and q[_cS]<=(b:=_days(d))<=q[_cT]and abs(a-b)<=q["period_days_max_gap"]);revenue_increase=lambda series,end:(lambda now,ago:None if now is None or ago is None else now-ago)(*cp.ttm_daily(series,end,p[_G])if(p:=_near(series,end,365))else(_ttm(series,end),None));_n=lambda facts,tags,end,day,q,unit:(lambda floor:max(a)if(a:=[r[_B]for b,c in tags for r in((facts.get(_av)or{}).get(b,{}).get(c,{}).get(_a0)or{}).get(unit)or[]if _Af(r.get(_B),(int,float))and floor<=str(r.get(_G,""))<=end and str(r.get(_K14,"9"))<=day.isoformat()])else None)((date.fromisoformat(end)-timedelta(days=q[_cG])).isoformat());acquired_revenue,acquisition_spend,has_item_2_01=lambda facts,end,day,q,unit=_AM:_n(facts,(ACQUIREE_TAG,),end,day,q,unit),lambda facts,end,day,q,unit=_AM:_n(facts,ACQ_SPEND_TAGS,end,day,q,unit),lambda k8,end,day,q:any("2.01"in str(a[1]).split(",")and(date.fromisoformat(end)-timedelta(days=q[_cG])).isoformat()<=str(a[0])<=day.isoformat()for a in k8 or[])
def _t(pit_u,end,d_iso,rev_ttm):
 for e in cp.DR_SPLIT,*([[t]]for t in DR_TAGS):
  c=a=0.
  for h in e:
   for f,g in h:
    d={r[_G]:r for r in sorted(_j(pit_u,f,g),key=lambda r:str(r.get(_K14)))if r.get(_G)and not r.get(_bI)and str(r.get(_K14)or"9999")<=d_iso and _FF(r.get(_B))is not None};b=cp.near_period(d,end,0,10)
    if i:=cp.near_period(d,b[_G],364)if b else None:c,a=c+float(b[_B]),a+float(i[_B]);break
  if a>=max(1e6,.001*rev_ttm)and max(c,a)>=.01*rev_ttm:return c/a-1.,c
 return None
_prepay=lambda pit_u,end,d_iso,rev_ttm,metrics,bal=False:{}if metrics.get(_aO)is not None or not _PF(rev_ttm)or not(x:=_t(pit_u,end,d_iso,float(rev_ttm)))else{"prepayment_yoy":x[0],**({"contract_liabilities":x[1]}if bal else{})}
def _order_flags(rpo_yoy,pit_u,end,d_iso,ttm,rev_yoy,near):
 x,a=(rpo_yoy,near("pq_rpo",cp.RPO_TAGS))if rpo_yoy is not None else(_t(pit_u,end,d_iso,ttm)if ttm>0 else None)or(None,None)
 if x is None or x<.2:return[]
 return[_AJ]+[_AX]*(x-rev_yoy>=.1 and(a or 0)>=.02*ttm)
def _sloan_basis(ser,end,ni,cfo,ttm):
 def val(pk,tags):xs=[r[_B]for e,r in ser(pk,tags).items()if(0<=_DO(end)-_DO(e)<340 if ttm else e==end)];return sum(xs)if xs else None
 nd=val("pq_nid",cp.NI_DISC_TAGS);nc=_fresh_ttm(ser("pq_nic",cp.NI_CONT_TAGS),end)if ttm else(ser("pq_nic",cp.NI_CONT_TAGS).get(end)or{}).get(_B)
 if nd is None and ni is not None and nc is not None:nd=ni-nc
 a=max(0,nd or 0)+max(0,val("pq_fvg",cp.FV_GAIN_TAGS)or 0)
 if ni is None or cfo is None or a<=0:return{_cb:ni,"cfo":cfo}
 cd=val("pq_cfd",cp.CFO_DISC_TAGS)if(nd or 0)>0 else None;return{_cb:ni-a,"cfo":cfo-(cd or 0),_cW:True}
def _as(mb,facts,d_iso,inp,sym):
 sp=getattr(inp,_c7,None)
 if mb[0]and(r:=top.split_adjusted_shares(t11.pit_facts_for(facts,d_iso,[*top.SHARES_TAGS,top.DILUTED_SHARES_TAG,*cp.SPLIT_TAGS]),mb[0][_L],sp(sym,d_iso)if callable(sp)else()))[2]:mb[0].update(shares_yoy=r[0],shares_basis=r[1],shares_flags=r[2])
 return mb
def _y(sym):a=cp.stat_memo(ROOT/_aH/_cJ,_STAT_CACHE,8,__import__("build_price_shards").load_adr_map,{});return _PF((a.get(str(sym).upper())or{}).get("ratio"))
def _c4(x,px,fx,m,sym,*,is_fpi=False,split=1.):
 sh,a=x.get(_b9),None
 if not(px and sh and fx):return{}
 fpi=is_fpi or m.get(_bd)==_AS
 if fpi:a=_y(sym)
 sh*=split
 if fpi and not a:
  if not.02<=(m.get(_Y)or 0)*fx/(px*sh)<=25:return{"mcap_usd":None,_P:["ADR_RATIO_UNVERIFIED"]}
 b=px*sh/(a or 1);nd=sum(x.get(k)or 0. for k in(_bY,_b1))-sum(x.get(k)or 0. for k in(_a2,_cI));return{"mcap_usd":b,"ev_usd":max(b+nd*fx,.5*b),"gp_run_usd":None if x.get(_bE)is None else x[_bE]*fx}
def _fpi_fuse(inp,sym,m,d,quality,qflags,k8,frec,cfg,*,is_fpi=False,u_fx=1.,unit=None):
 fn=getattr(t11,"fpi_overlay",None)
 if(not is_fpi and m.get(_bd)!=_AS)or not callable(fn):return m,quality,qflags
 e={**m,_aw:unit,**({_aF:m[_Y]*u_fx}if _PF(m.get(_Y))and u_fx else{})};ov=fn(sym,e,d,inp)or{}
 if ov.get("mismatch"):return m,quality,[*qflags,"FPI_CROSS_SOURCE_MISMATCH"]
 om={k:v for k,v in(ov.get("metrics")or{}).items()if k not in(_Y,_b3,_bX,_dc,_b6)and v is not None}
 if _O in m:om.setdefault(_O,m[_O])
 a=str(ov.get(_L)or om.get(_L)or"")
 if a and _L not in om:om[_L]=a
 if a<=m[_L]and m.get(_bd)!=_AS and(m.get(_aL)is not None or om.get(_aL)is None):return m,quality,qflags
 b=check_filing_killers(k8,frec,d,cfg,periodic_filed=m.get(_K14),quarter_end=m.get(_L),periodic_form=m.get(_bL))[0]or quality in(_Ab,_2,_AF,"DILUTION_BLOCK");fl=list(dict.fromkeys([*qflags,*(ov.get(_P)or()),_AT]));c=not a or abs(_DO(a)-_DO(m[_L]))<=10;tb=dict.fromkeys((_cb,"cfo","ni_basis","ni_ttm",_ck,"cfo_to_ni"))if om.keys()&{_cb,"cfo"}else{};f={k:v for k,v in m.items()if k not in(_bd,_cd)and(c or k in(_U6,_aB,_dc,_b6,_aO,_b3,_bX))};return{**f,**tb,**om},quality if b else ov.get(_K35,quality),fl
def check_filing_killers(k8,filing_rec,day,cfg,*,periodic_filed=None,quarter_end=None,periodic_form=None):
 e=cfg.get(_aA)or{};c,f=day.isoformat(),(day-timedelta(days=int(e.get(_cM,365)))).isoformat();h,m,a=set(e.get("k8_killer_items")or("1.03","2.04","3.01","4.02")),set(e.get("k8_warning_items")or("4.01","2.06")),[]
 for b in k8 or():
  if not _Af(b,(list,tuple))or len(b)<2 or len(n:=str(b[0]))!=10 or not f<=n<=c:continue
  for g in(i.strip()for i in str(b[1]).split(",")if i.strip()):
   if g in h:return f"THESIS_KILLER_8K_{g.replace('.','_')}",a
   if g in m and(p:={"4.01":_8,"2.06":_AH}.get(g))and p not in a:a.append(p)
 k=filing_rec if _Af(filing_rec,dict)else{}
 for b in k.get("kl")or():
  if not _Af(b,(list,tuple))or len(b)<2 or not f<=str(b[1])<=c:continue
  d=str(b[0])
  if d==_4 and e.get("block_delisting_forms",True):return _4,a
  if d==_AZ and e.get("block_late_filings",True):
   j=b[3]if len(b)>3 else None;o=len({t11.nt_key(str(r[2])if len(r)>2 else"",r[4]if len(r)>4 else None,str(r[1]))for r in k.get("kl")or()if _Af(r,(list,tuple))and len(r)>=2 and str(r[0])==d and f<=str(r[1])<=c});nf,pf=str(b[2]if len(b)>2 else"").upper(),str(periodic_form or"").upper()
   if not j and o<2 and periodic_filed and str(b[1])<=str(periodic_filed)<=c and(nd:=cp.parse_iso_day(str(b[1])))is not None and(qd:=cp.parse_iso_day(str(quarter_end or"")))is not None and 0<=(nd-qd).days<=120 and(pf.startswith(("10-K","20-F","40-F"))if"K"in nf or"20-F"in nf or"40-F"in nf else pf.startswith(("10-Q","10-K","20-F","40-F"))):j=str(periodic_filed)
   if o>=2 or not j or str(j)>c:return _AZ,a
  if d in("BANKRUPTCY","DEBT_ACCELERATION","LISTING_DEFICIENCY","NON_RELIANCE_ON_FINANCIALS"):return f"THESIS_KILLER_{d}",a
 return("TOXIC_FINANCING",a)if e.get("block_toxic_financing",True)and _Af(tx:=(k.get("atm")or{}).get("tx")if _Af(k.get("atm"),dict)else None,(list,tuple))and len(tx)>=3 and f<=str(tx[0])<=c and tx[2]else(None,a)
_c=lambda rows,end:e[_B]/c[-1][_B]-1. if len(rows)>=2 and(a:=cp.parse_iso_day(end))is not None and(e:=next((r for r in reversed(rows)if(d:=cp.parse_iso_day(r.get(_G)))is not None and abs((d-a).days)<=15),None))and _PF(e.get(_B))is not None and(b:=date.fromisoformat(e[_G]))and(c:=[r for r in rows if(d:=cp.parse_iso_day(r.get(_G)))is not None and abs((b-d).days-365)<=20 and _PF(r.get(_B))is not None])else None;_a=lambda rows,end:float(b[-1][_B])if rows and(a:=cp.parse_iso_day(end))is not None and(b:=[r for r in rows if(d:=cp.parse_iso_day(r.get(_G)))is not None and-15<=(a-d).days<=120 and _FF(r.get(_B))is not None])else None;_m=lambda pit,target_unit:pit if not target_unit else{**pit,_av:{c:d for c,a in(pit.get(_av)or{}).items()if(d:={n:{**b,_a0:{target_unit:u[target_unit]}}for n,b in(a or{}).items()if target_unit in(u:=(b or{}).get(_a0)or{})})}};_j=lambda pit,tax,tag:[r for a in((((pit.get(_av)or{}).get(tax)or{}).get(tag)or{}).get(_a0)or{}).values()for r in a];_ai=lambda facts,filed,end:None if not end else(qs:=_at({},t11.pit_facts_for(facts,filed,(*CAPEX_TAGS,*CAPEX_FALLBACK_TAGS)),end,_bm,CAPEX_TAGS),c1:=_fresh_ttm(qs,end),p:=top._near(qs,end,364),c0:=_ttm(qs,p[_G])if p else None,abs(c1)/abs(c0)-1. if c1 is not None and c0 else None)[-1];_recent=lambda pit,tags,floor:(d:={},[([d.setdefault(a,{}).__setitem__(b,f)for f in[{_a0:{u:[r for r in c if str(r.get(_G,""))>=floor]for u,c in(e.get(_a0)or{}).items()}}]]if(e:=((pit.get(_av)or{}).get(a)or{}).get(b))else None,None)[-1]for a,b in tags],{_av:d})[-1]
def _capex_pit(pit):"""ANET files PP&E in 10-Qs and productive assets in 10-Ks: periods missing from the first tag come from the second.""";g=(pit.get(_av)or{}).get(_a6)or{};t=CAPEX_TAGS[0][1];p,w=((g.get(n)or{}).get(_a0)or{}for n in(t,CAPEX_FALLBACK_TAGS[0][1]));z=lambda r:(r.get(_bI),r.get(_G));return{**pit,_av:{**pit[_av],_a6:{**g,t:{_a0:{**p,**{u:[*(h:=p.get(u)or[]),*(r for r in x if z(r)not in{*map(z,h)})]for u,x in w.items()}}}}}}if w else pit
def _capx(pit,s,end,rs,rev):
 """TTM CapEx; a filer that stopped tagging it keeps the last annual value (two years at most) when that was under 1% of revenue."""
 if(v:=_fresh_ttm(s,end))is not None or not rev:return v
 r=max((r for t in(*CAPEX_TAGS,*CAPEX_FALLBACK_TAGS)for r in _j(pit,*t)if r.get(_bI)and 350<=_days(r)<=385 and 0<=_DO(end)-_DO(r[_G])<=800 and _FF(r.get(_B))is not None),key=lambda r:(r[_G],str(r.get(_K14))),default=None);return r[_B]if r and abs(r[_B])<.01*min(rev,_ttm(rs or{},r[_G])or rev)else None
def _at(memo,pit_u,end,pk,tags,inst=False,recent=False):
 if pk not in memo:
  s=(top._instant_series if inst else top._quarter_series)(_recent(pit_u,tags,(date.fromisoformat(end)-timedelta(days=800)).isoformat())if recent else pit_u,tags)[1]
  if tags is CAPEX_TAGS and _fresh_ttm(s,end)is None:s=top._quarter_series(_capex_pit(pit_u),tags)[1]or s
  memo[pk]=s
 return memo[pk]
def check(facts,metrics,k8,day,cfg,acq_facts=None,*,rev_series=None,fx_rates=None,filing_rec=None,sic=None,has_verified_layer=False,pre=None,text="",pit_conn=None,_fx_deflated=False):
 q,c=cfg[_K35],[]
 if sic:
  ap=str(sic).strip()
  if ap in set(q.get("excluded_shell_sics")or()):return _Ab,c
  if gu.non_operating_financial(ap,text,q)or ap=="6199"and not has_verified_layer:return _2,c
 an,af=check_filing_killers(k8,filing_rec,day,cfg,periodic_filed=metrics.get(_K14),quarter_end=metrics.get(_L),periodic_form=metrics.get(_bL))
 if an:return an,c
 bb=(pre or{}).get("pit")or t11.pit_facts_for(facts,day.isoformat(),QUALITY_TAGS);h=rev_series if rev_series is not None else top._quarter_series(bb,top.REVENUE_TAGS)[1];k=metrics[_L];p=(h.get(k)or{}).get(_aw);ab=1.
 if p is not None and p!=_AM:
  ak=_PF((fx_rates or{}).get(p))
  if ak is None and pit_conn is not None:ak=gu.spot_fx_usd(pit_conn,p,day.isoformat(),fallback=fx_rates)[0]
  if ak is None:return"REVENUE_UNIT_NON_USD",c
  ab=ak
 u=metrics.get(_Y)
 if u is None:return _D,c
 a8=u*ab<q[_bR]
 if not _fx_deflated and p is not None and p!=_AM and pit_conn is not None:
  bi,bo=_deflate_sec_fx(metrics,h,p,day,pit_conn,fx_rates)
  if bo:metrics=bi;c.append(_7)
 m,a4=metrics.get(_aG),metrics.get(_aL);i_y,i_p,i_acc,i_gm=q.get("inflection_bridge_min")or(9.,9.,9.,9.)
 if m is None or a4 is None or m<q[_cQ]:return _q0,c
 a1=_Af(pre,dict)and pre.get(_bn)is not None and pre.get(_aw)==p;n,bh=(pre[_bn],pre)if a1 else(_m(bb,p),{});l=lambda pk,tags,inst=False,recent=False:_at(bh,n,k,pk,tags,inst,recent)
 if a4<q[_cQ]:
  g0,gc0=_FF(metrics.get(_T)),_FF(metrics.get(_aI));oi0,cf0=_fresh_ttm(l("oi_s",OI_TAGS,recent=True),k),_fresh_ttm(l("cfo_s",CFO_TAGS),k);ok_c=(oi0 or 0.)>0 or(cf0 or 0.)>0 or(_FF(metrics.get(_aO))or 0.)>=.2;es0=None if has_verified_layer and str(sic or"").strip()=="6199"else sic
  if not(ok_c and gc0 is not None and gc0>=i_gm and(m>=i_y and a4>=i_p and m-a4>=i_acc or m>=.75 and a4>=-.35 and m-a4>=.6 and g0 is not None and g0>=.35)and t11.sa.classify_archetype("",es0,text,{_T:g0})[_J]!=_U):return _q0,c
  c.append(_3)
 if not period_consistent(h,k,q):return"PERIOD_LENGTH_MISMATCH",c
 a0,o=lambda pk,tags:_fresh_ttm(l(pk,tags,recent=True),k),lambda pk,tags,mk=None,recent=True:v if mk and(v:=_FF(metrics.get(mk)))is not None else _a(l(pk,tags,True,recent),k);be=_ttm(h,k)is None
 def fttm(s,tags):
  if(v:=_fresh_ttm(s,k))is not None or not be or not s or not 0<=_DO(k)-_DO(max(s))<=125:return v
  return next((x for t,g in tags if(x:=cp.ltm_from_ytd(n,f"{t}:{g}",s,signed=True))is not None),None)
 aa=l("pq_gp",top.GROSS_TAGS);z=fttm(aa,top.GROSS_TAGS);ar=_h(aa,h,l("pq_cost",top.COST_TAGS));w,al=fttm(ar,top.GROSS_TAGS),fttm(l("ni_s",NI_TAGS,recent=True),NI_TAGS)
 for bg,bc in(al,q["net_income_to_revenue_max"]),(z if z is not None else w,q["gross_profit_to_revenue_max"]):
  if bg is not None and bg>bc*u:return _AN,c
 if w is not None and w*ab<=float(q.get("gross_profit_min_usd",0.)):return _6,c
 if w is None and(bl:=_FF(metrics.get(_T)))is not None and bl<=0:return _6,c
 if(ae:=metrics.get(_aI))is not None and ae<=float(q.get("gross_margin_collapse_max",-.1)):return"SEVERE_MARGIN_COLLAPSE",c
 ai,ad=(acq_facts()if callable(acq_facts)else acq_facts)or bb,p or _AM;j,ah=acquired_revenue(ai,k,day,q,ad),revenue_increase(h,k)
 if ah is None and be and j is not None and j>0:
  bn=max((r for t,g in top.REVENUE_TAGS for r in _j(n,t,g)if r.get(_bI)and 350<=_days(r)<=385 and r[_G]<k and _FF(r.get(_B))is not None),key=lambda r:(r[_G],r[_K14]),default=None)
  if bn is None or j>=.5*u:return _AF,c
  ah=u-bn[_B]
 if j is not None and ah is not None and ah>0 and j/ah>q["acquisition_share_max"]:return _AF,c
 a6=sorted(e for e in h if e<=k)[-5:];c.append("REVENUE_STEP_CHANGE")if any(h[a][_B]>0 and h[b][_B]/h[a][_B]-1>=q["step_change_qoq"]for a,b in zip(a6,a6[1:]))else None;ao=acquisition_spend(ai,k,day,q,ad)if j is None else None;c.append("ACQUISITION_UNQUANTIFIED")if j is None and(has_item_2_01(k8,k,day,q)or ao is not None and u>0 and ao>q.get("acquisition_spend_ttm_ratio",.1)*u)else c.append("ACQUISITION_UNKNOWN")if j is None and not k8 else None;c.append(_5)if ae is not None and ae<=float(q.get("gross_margin_contract_flag",-.03))else None;aq,bf=l("oi_s",OI_TAGS,recent=True),l("cfo_s",CFO_TAGS);i,f=fttm(aq,OI_TAGS),fttm(bf,CFO_TAGS)
 if be and w is None and i is None and al is None and f is None:return _AN,c
 sti=lambda:(o("pq_sti",STI_TAGS,_cI)if metrics.get(_cI)or o("pq_c0",CASH_TAGS[:1])is not None else 0.)or 0.
 if i is not None and i<0 and f is not None and f<0 and(cv:=o(_U17,CASH_TAGS,_a2))is not None and cv>=0 and 4.*(cv+sti())/abs(f)<float(q.get("funding_runway_min_quarters",4.)):return"FUNDING_RUNWAY_CRITICAL",c
 a5=fttm(l("pq_fl",cp.FL_TAGS),cp.FL_TAGS);y=max(0.,abs(a5)-.05*u)if a5 is not None and u and u>0 else 0.
 if y>0:c.append("FINANCE_LEASE_CAPEX_DEDUCTED")
 bq=fttm(l(_bm,CAPEX_TAGS),CAPEX_TAGS);bq=_capx(n,{},k,h,u)if bq is None else bq
 if f is not None and(bq is not None or y>0)and t11.fcf_burn_unfunded(f-abs(bq or 0.)-y,u,None if(cv:=o(_U17,CASH_TAGS,_a2))is None else cv+sti()):return _AK,c
 pe=_near(h,k,365);pr=_ttm(h,pe[_G])if pe else None;mg=lambda s,at,rev:v/rev if rev and rev>0 and(v:=_fresh_ttm(s,at))is not None else None;gm,bd,om,a2=mg(ar,k,u),mg(ar,pe and pe[_G],pr),mg(aq,k,u),mg(aq,pe and pe[_G],pr)
 if i is not None:
  c.append(_H)if i>0 and m>=.2 and a2 is not None and(a2<=0 or(om or 0)-a2>=.01)else None;c.append(_0)if i>0 and f is not None and f<0 else None
  if(ie:=abs(v if(v:=_FF(metrics.get(_cO)))is not None else a0("pq_ie",IE_TAGS)or 0.))>0 and i<(wk:=float(q.get("interest_coverage_weak_max",2.)))*ie and(cv:=o(_U17,CASH_TAGS,_a2))is not None and cv>=0:
   st=o("pq_std",STD_TAGS,_bY);lt,bj=cp.ltd_resolve(o("pq_ltd",LTD_TAGS,_b1),o("pq_ltdt",LTD_TOTAL_TAGS),st),cv+sti();nd=None if st is None and lt is None else(st or 0.)+(lt or 0.)-bj;da,am,ay=v-i if(v:=_FF(metrics.get(_do)))is not None else abs(_fresh_ttm(l("pq_da",DA_TAGS),k)or 0.),abs(_fresh_ttm(l("pq_am",AMORT_TAGS),k)or 0.),_fresh_ttm(ax:=l(_bm,CAPEX_TAGS),k);ac=da-am if da>=am else da;a7=abs(ay)if ay is not None else max(ac,0.)if ax else 0.;aw=max(i+am,i+da-(0. if ay is None and not ax else min(ac,a7)),-1e30 if f is None else f-a7);c.append("SCHEMA_V1_NO_AMORT")if _Af(facts,dict)and type(pv:=facts.get(_bf))is int and pv<2 and am==0. else None
   if i<=0 and(ag:=bj+(o("pq_rcf",RCF_TAGS)or 0.))>=-1e30 and(st is not None and st>ag+max(f or 0.,0.)or aw<ie and nd is not None and nd>float(q.get(_cH,4.))*max(aw,0.)and ag<2.*ie)or 0<i and aw<ie and nd is not None and nd>float(q.get(_cH,4.))*aw:return"INTEREST_COVERAGE_DISTRESSED",c
   c.append(_AP)if aw<wk*ie and nd is not None and nd>0 else None
 c.append(_Q)if f is not None and f>0 and((ay:=_capx(n,l(_bm,CAPEX_TAGS),k,h,u))is not None or y>0)and((a9:=_fresh_ttm(ba:=l("pq_sbc",SBC_TAGS,recent=False),k))is not None or not ba)and(au:=f-abs(ay or 0.)-y)-abs(a9 or 0.)>0 and au<=u else None;c+=_order_flags(metrics.get(_aO),n,k,day.isoformat(),u,m,o);az,aj=(_c(l(pk,a,True,True),k)for pk,a in(("ar_i",AR_TAGS),("inv_i",INV_TAGS)));av=lambda rows:(lambda cur:float(cur[_B])-float(b[-1][_B])if cur and(b:=[r for r in rows if(d:=cp.parse_iso_day(r.get(_G)))is not None and abs((date.fromisoformat(cur[_G])-d).days-365)<=20 and _FF(r.get(_B))is not None and float(r[_B])>=0.])else 0.)(next((r for r in reversed(rows)if(d:=cp.parse_iso_day(r.get(_G)))is not None and(a:=cp.parse_iso_day(k))is not None and abs((d-a).days)<=15 and _FF(r.get(_B))is not None),None));c+=[bp for iy,bm,bp,pk,tg in((az,"receivables_outpacing_gap",_X,"ar_i",AR_TAGS),(aj,"inventory_outpacing_gap",_1,"inv_i",INV_TAGS))if iy is not None and gu._mat(_a(l(pk,tg,True,True),k),u)and(t11.sa.inv_gap({_ck:f,**metrics},iy,m)if bp[0]=="I"else t11.sa._wcr(iy,m))>float(q.get(bm,.25))];c.append(_AO)if _0 in c and None not in(az,aj)and min(az,aj)>m and((a3:=max(0.,av(l("pq_dr",DR_TAGS,True,True)))*(.5 if(_FF(metrics.get(_cF))or 0.)>0. or av(l("pq_ixg",INTANG_TAGS,True,True))>0. or av(l(_bH,GW_TAGS,True,True))>0. else 1.))<=0 or av(l("ar_i",AR_TAGS,True,True))+av(l("inv_i",INV_TAGS,True,True))>a3)else None;c.append(_AR)if gm is not None and bd is not None and gm<float(q.get("thin_gross_margin_max",.15))and gm<bd*(1.-float(q.get("gross_margin_shrink_rel",.1)))else None;((ta:=o("pq_ta",TA_TAGS),gy:=_c(l(_bH,GW_TAGS,True,True),k),bk:=float(q.get("goodwill_bloat_ratio",.45))),c.append(_AQ)if(ta is not None and ta>0 and gw/ta>bk or gy is not None and ah is not None and ah>0 and(gw-gw/(1.+gy))/ah>bk)else None)if(any(a is not None and b is not None and a<b for a,b in((gm,bd),(om,a2)))and(gw:=o(_bH,GW_TAGS))is not None and gw>0)else None;c.extend(wf for wf in af if wf not in c);return _D if a8 else None,c
_z=check,_v5_extra_metrics,gate_reason,equity_capture_severity
if __name__=="__main__":raise SystemExit(main())
