#!/usr/bin/env python3
from __future__ import annotations
_n,_u,_v,_x,_y,_z,_A,_B,_E,_G,_I,_J,_K,_L,_M,_N,_O,_P,_R,_S,_T,_V,_W,_aa,_ab,_ac,_ad,_af,_ag,_ah,_ai,_aj,_ak,_al,_am,_an,_ao,_ap,_aq,_ar,_as,_at,_au,_av,_aw,_ay,_az,_aA,_aB,_aC,_aD,_aE,_aF,_aG,_aH,_aI,_aJ,_aK,_aL,_aM,_aN,_aO,_aP,_aQ,_aR,_aS,_aT,_aU,_aV,_aW,_aX,_aY,_aZ,_a0,_a2,_a3,_a4,_a5,_a6,_a7,_a8,_a9,_ba,_bb,_bc,_bd,_be,_bf,_bg,_bh,_bi,_bj,_bk,_bl,_bm,_bn,_bo,_bp,_br,_bs,_bt,_bu,_bv,_bw,_bx,_by,_bz,_bB,_bC,_bD,_bE,_bF,_bG,_bH,_bI,_bK,_K14,_K18,_K35='>=','archetype','revenue_yoy','fcf_margin','downstream','upstream','symbol','basis','gross_margin','weight','FINANCIAL_EXCHANGE_INFRA','revenue_ttm','lead_days','rpo_yoy','inventory_yoy','archetypes','evidence','fcf_ttm','MEDIUM','flags','LOW','ENERGY_COMMODITY_CYCLICAL','sloan_accrual','shares_yoy','_gm_pct','DEFAULT','passed','HIGH','SLOAN_ACCRUAL_HIGH','lead_confidence','revenue','metrics','cfo_ttm','phase','cash','SOFTWARE_CLOUD_NETWORK','operating_leverage','capex_to_revenue','prepayment_yoy','precision_v5','_runway','missing','enabled','UNKNOWN','choice','failed','NONE','BIOTECH_PHARMA_MEDTECH','BASE_EFFECT_2Y_STACK','gross_margin_change','ARCHETYPE_ECONOMICS','contract_liability','disclosure_regime','sbc_to_revenue','serenity_audit','revenue_prior','owner_fcf_ttm','total_assets','gross_profit','deep_report','net_income','thresholds','gm_history','SUPPORTED','coverage','forensic','ebit_ttm','ni_basis','sbc_ttm','ar_yoy','ACTIVE','US_SEC','ni_ttm','oi_ttm','INCREMENTAL_MARGIN_INFLECTION','incremental_operating_margin','CYCLICAL_INFLECTION_BOTTOM','ACQUISITION_UNQUANTIFIED','CONSUMER_BRAND_PLATFORM','working_capital_gap_max','toxic_dilution_yoy_max','short_term_investments','LEAD_BULLWHIP_BLOCKED','TOXIC_DILUTION_BLOCK','INVENTORY_DIVERGENCE','min_runway_quarters','NONUS_IFRS_OR_LOCAL','SERIAL_ATM_OVERHANG','CYCLICAL_PEAK_TRAP','peak_gm_percentile','ATM_SALES_OVERHANG','net_buyback_yield','default_archetype','revenue_ttm_prior','gross_margin_min','revenue_qoq_step','RUNWAY_BELOW_MIN','total_assets_avg','invested_capital','short_term_debt','operating_phase','goodwill_delta','PHASE_EVIDENCE','long_term_debt','next_review_at','MARGIN_ANOMALY','equity_capture','AR_DIVERGENCE','missing_prior','METRIC_SHAPE','UNSUPPORTED','rpo_yoy_min','source_view','assets_yoy','dimensions','confidence','blocks','HARDWARE_SUPPLY_BOTTLENECK','revenue_yoy_prev'
import sys as _sys_p,pathlib as _pl_p;_sd_p=str(_pl_p.Path(__file__).resolve().parent);_sd_p in _sys_p.path or _sys_p.path.insert(0,_sd_p);import json,math,re
from datetime import date
from functools import lru_cache
from pathlib import Path
from typing import Any,Mapping
import core_primitives as cp
_FF=cp.finite_float
CONFIG=Path(__file__).resolve().parent.parent/"config"/"serenity-industry-archetypes-v1.json"
ARCHETYPES=_K18,_an,_aA,_V,_I,_a6
RULES:dict[str,tuple[tuple[str,Any,str,str|None],...]]={_K18:(("GM_EXPANDING",_aC,_n,"gm_expand_min"),("RPO_PREPAYMENT_RISING",(_L,_aq),_n,_bF),("INVENTORY_ALIGNED","_inv_gap","<=",_a7),("RECEIVABLES_ALIGNED","_ar_gap","<=",_a7),("CAPEX_EXPANSION",_ap,_n,"capex_to_revenue_min")),_an:(("RULE_OF_40","_rule40",_n,"rule_of_40_min"),("GM_SOFTWARE_GRADE",_E,_n,_bm),("RPO_GROWTH",(_L,"crpo_yoy"),_n,_bF),("SBC_CONTROLLED",_aG,"<=","sbc_to_revenue_max")),_aA:(("CASH_RUNWAY_OK",_as,_n,_bd),("COMMERCIAL_RAMP",(_bn,_v),_n,"commercial_step_change_min"),("REGULATORY_CATALYST","catalyst","true",None),("DILUTION_CONTROLLED",_aa,"<",_a8)),_V:(("SUPPLY_CAPEX_DISCIPLINE","capex_yoy","<=","capex_growth_max"),("GM_BELOW_PEAK_PERCENTILE",_ab,"<",_bh)),_I:(("ROE_ROTCE_STRONG","_roe",_n,"roe_min"),("NET_REVENUE_GROWTH",("net_revenue_yoy",_v),_n,"net_revenue_yoy_min"),("OPERATING_LEVERAGE",_ao,_n,"operating_leverage_min"),("CAPITAL_RATIO_OK","capital_ratio",_n,"capital_ratio_min")),_a6:(("GM_PRICING_POWER",_E,_n,"gm_pricing_min"),("INVENTORY_TURNS_OK","inventory_turns",_n,"inventory_turns_min"),("CASH_CONVERSION","_cfo_ni",_n,"cfo_to_ni_min"),("ROIC_STRONG","roic",_n,"roic_min"),("NET_BUYBACK",_bj,_n,"net_buyback_yield_min"))}
_OPS,_RISK_RELS,_PV5_CACHE,_MA_TOKENS,_FQ_KEYS={_n:lambda v,t:v>=t,"<=":lambda v,t:v<=t,"<":lambda v,t:v<t},("depend on","reliance on","sole source"),{},frozenset({_a5,"S4","S-4","8K_201","2.01"}),(_aN,"cfo",_aK,_v,_aW,_M,_aC,"ebit","ebit_prior",_ai,_aI)
_MAT={_aW:"accounts_receivable",_M:"inventory"}
_b=lambda x,lo,hi:min(1.,max(0.,(x-lo)/(hi-lo)))
@lru_cache(maxsize=4)
def load_config(path=CONFIG):a=cp.read_json(Path(path),max_bytes=1000000,strict_dup=True);cp.req(set(a.get(_N)or{})==set(ARCHETYPES)and a.get(_bk)in ARCHETYPES,"ARCHETYPE_CONFIG_INVALID");return a
_f=lambda m,key:(v if math.isfinite(v)else None)if(tv:=type(v:=m.get(key)))is float else float(v)if tv is int else None if v is None else _FF(v)
@lru_cache(maxsize=64)
def _compiled_kw_pairs(keywords):return tuple((k,re.compile(rf"(?<![a-z]){re.escape(k)}(?![a-z])")if k.isascii()else None)for k in keywords)
_e=lru_cache(maxsize=1<<16)(lambda text,kws:(lambda t:tuple(k for k,a in _compiled_kw_pairs(kws)if(a.search(t)is not None if a is not None else k in t)))(text.lower()))
_kw_hits=lambda text,keywords:list(_e(text,tuple(keywords)))
_i=lambda sic:""if isinstance(sic,bool)or not isinstance(sic,(int,str))else(f"{sic:04d}"if sic>0 else"")if isinstance(sic,int)else s if(s:=sic.strip()).isascii()and s.isdigit()else""
def _fin_shape(m,cfg):
 """CE-V14-34: no gross-profit/cost line plus a valid pre-tax or operating margin, on a financial sector tag or a zero inventory/COGS chart."""
 if _f(m,_E)is not None or m.get("has_cost")is True:return False
 r=_f(m,_J)or _f(m,_ai);g=next((v for k in("pretax_margin","operating_margin")if(v:=_f(m,k))is not None),None)
 if g is None and r and r>0:g=next((v/r for k in("pretax_ttm",_a0,_aT)if(v:=_f(m,k))is not None),None)
 if g is None or not-1.<=g<=1.:return False
 return bool(_kw_hits(" ".join(str(m.get(k)or"")for k in("sector","industry","sic_description")),cfg[_N][_I]["keywords"]))or not _f(m,"inventory")and m.get(_M)is None and not _f(m,"cost_of_revenue")
def classify_archetype(symbol,sic=None,industry_text="",metrics=None,cfg=None):
 cfg,e,b=cfg or load_config(),str(symbol or"").upper(),_i(sic)
 for n in 4,3,2:
  if len(b)>=n and(f:=cfg["sic_prefix"].get(b[:n])):return{_A:e,_u:f,_B:"SIC",_O:[f"SIC_{b[:n]}"]}
 if str(industry_text or"").strip():
  c={a:_kw_hits(str(industry_text),cfg[_N][a]["keywords"])for a in ARCHETYPES};d=max(ARCHETYPES,key=lambda a:(len(c[a]),-ARCHETYPES.index(a)))
  if c[d]:return{_A:e,_u:d,_B:"KEYWORD",_O:c[d][:3]}
 m=metrics or{}
 if(gm:=_f(m,_E))is not None and cfg[_N][_an][_aO][_bm]<=gm<.985 and(_f(m,_ap)or 0.)<.08 and m.get(_M)is None:return{_A:e,_u:_an,_B:_bD,_O:["GROSS_MARGIN_SOFTWARE_GRADE"]}
 if _fin_shape(m,cfg):return{_A:e,_u:_I,_B:_bD,_O:["NO_COST_LINE_FINANCIAL_SHAPE"]}
 return{_A:e,_u:cfg[_bk],_B:_ac,_O:["ARCHETYPE_DEFAULT_NO_EVIDENCE"]}
def disambiguate_archetype(symbol,sic=None,industry_text="",metrics=None,*,root=None,cfg=None):
 cfg=cfg or load_config();cls=classify_archetype(symbol,sic,industry_text,metrics,cfg)
 if cls[_B]!=_ac or not str(industry_text or"").strip()and not metrics:return cls
 m=metrics or{};st={_A:cls[_A],"sic":sic,"industry_text":str(industry_text or"")[:160],_aj:{k:_f(m,k)for k in(_E,_ap,_v,_x,_M,_L)if _f(m,k)is not None}};cr={a:str((cfg[_N].get(a)or{}).get("label_zh")or a)for a in ARCHETYPES};r=cp.system_one_decide(st,{_u:{"type":_aw,"question":"Select the most accurate Serenity economic archetype for this issuer.","criteria":cr}},root=root,fallback={_u:{"type":_aw,_aw:cls[_u],"probabilities":{a:1. if a==cls[_u]else 0. for a in ARCHETYPES},_bK:0.}});ans=(r.get("answers")or{}).get(_u)or{};ch=ans.get(_aw)
 if r.get("status")=="OK"and ch in ARCHETYPES and(_FF(ans.get(_bK))or 0.)>=.6:return{_A:cls[_A],_u:ch,_B:"SYSTEM_ONE",_O:[f"S1_{r.get('engine','LOCAL')}"]}
 return cls
_wcr=lambda x,r:None if x is None or r is None else(1.+x)/(1.+r)-1. if r>0 else x-r
def g_backed(m,g):
 """Theorem 62: demand growth backed by contract liabilities, prepayments or RPO (5-7% of TTM revenue or aligned RPO, times CFO 0-2% of revenue); equals g when unbacked.""";r,cl=_f(m,_J),next((v for k in("contract_liabilities","customer_prepayments",_aE,"prepayments")if(v:=_f(m,k))is not None),None)
 if g is None or(k:=(1. if _f(m,_L)is not None else _b(cl/r,.05,.07)if cl is not None and r and r>0 else 0.)*(_b((_f(m,_ak)or 0.)/r,0.,.02)if r and r>0 else(_f(m,_ak)or 0.)>0.))<=0.:return g
 return max(g,g+k*(min(g+.6,.5*g+.5*max(v if v is not None else-math.inf for v in(_f(m,_L),_f(m,_aq))))-g))
def inv_gap(m,x,g):"""Inventory-vs-demand gap: _wcr evaluated at g_backed(m, g), C0-continuous at 0 and non-increasing in demand backing.""";return None if x is None or g is None else _wcr(x,g_backed(m,g))
bullwhip_blocked=lambda m,arch=None,acc=None,sloan=None:(g:=inv_gap(m,_mat_f(m,_M),_f(m,_v)))is not None and g>.2 and not(arch==_K18 and acc is not None and acc>0 and sloan is not None and sloan<=-.02)
_c=lambda m,a,b:v if(v:=_f(m,a))is not None else _f(m,b)
_liq=lambda m,p="":None if(c:=_f(m,_am+p))is None else c+(_f(m,_a9+p)or 0.)
_k=lambda m,a,b,sg:None if(x:=_f(m,a))is None or(y:=_f(m,b))is None else x+sg*y
_l=lambda m,th=None:v if(v:=_f(m,_aG))is not None else next((s/r for a,b in((_aV,_J),("sbc",_ai))if(s:=_f(m,a))is not None and(r:=_f(m,b))and r>0),None)
_shares_yoy=lambda m:sy if(sy:=_f(m,_aa))is not None else None if(a:=_f(m,"net_share_change_yoy_pct"))is None else a/1e2
_h=lambda m:{str(x).upper()for x in fl}if(fl:=m.get(_S))and isinstance(fl,(list,tuple,set,frozenset))else set()
_DERIVED:dict[str,Any]={"_inv_gap":lambda m,th:inv_gap(m,_mat_f(m,_M),_f(m,_v)),"_ar_gap":lambda m,th:_wcr(_mat_f(m,_aW),_f(m,_v)),"_rule40":lambda m,th:_k(m,_v,_x,1.),_as:lambda m,th:None if(q:=r if(r:=_f(m,"runway_quarters"))is not None or(a:=_f(m,_ak))is None else 99. if a>=0 else (c+(_f(m,_a9)or 0.))/(abs(a)/4.)if(c:=_f(m,_am))is not None and c>=0 else None)is None else min(99.,q),_ab:lambda m,th:(.5 if max(*a,gm)-min(*a,gm)<.03-1e-9 else sum((h<gm)+.5*(h==gm)for h in a)/len(a))if(gm:=_f(m,_E))is not None and len(a:=[x for x in(_FF(v)for v in(m.get(_aP)if isinstance(m.get(_aP),(list,tuple))else()))if x is not None])>=int(th.get("min_gm_history",3))else None,"_roe":lambda m,th:v if(v:=_c(m,"roe","rotce"))is not None else None if(n:=v if(v:=_f(m,_aZ))is not None else None if(v:=_f(m,_aN))is None else v*(4. if m.get(_aU)=="1Q"else 1.))is None else n/e if(ic:=_f(m,_br))is not None and(e:=ic+(_liq(m)or 0.)-(_f(m,_bs)or 0.)-(_f(m,_bw)or 0.))>0 else 2.5*n/ta if(ta:=_f(m,_aK))else None,"_cfo_ni":lambda m,th:v if(v:=_f(m,"cfo_to_ni"))is not None else next((c/n for a,b in((_ak,_aZ),("cfo",_aN))if(c:=_f(m,a))is not None and(n:=_f(m,b))is not None and n>0),None)}
_V5_GET:dict[str,Any]={**_DERIVED,"rpo_or_prepayment_yoy":lambda m,th:_c(m,_L,_aq),"rpo_or_crpo_yoy":lambda m,th:v if(v:=_c(m,_L,"crpo_yoy"))is not None else _f(m,_aq),"ramp_growth":lambda m,th:_c(m,_bn,_v),_aa:lambda m,th:_shares_yoy(m),_aG:_l,"_net_buyback_spread":lambda m,th:(lambda by,sy:None if by is None and sy is None else(by or 0.)-(sy or 0.))(_f(m,_bj),_shares_yoy(m)),"_rule40_sbc":lambda m,th:None if(a:=_k(m,_v,_x,1.))is None else a-(s if(s:=_l(m))is not None else float(th.get("sbc_prior",.15)))}
_mat_f=lambda m,k:v if(v:=_f(m,k))is None or(b:=_MAT.get(k))is None or(a:=_f(m,b))is None or(r:=_f(m,_J)or 0.)<=0 else None if a<.02*r else(w:=_b(a/r,.02,.05))*v+(1.-w)*(_f(m,_v)or 0.)
_fqv=lambda m:tuple(_mat_f(m,k)for k in _FQ_KEYS)
_j=lambda m,th:{k:g(m,th)for k,g in _DERIVED.items()}
def archetype_checks(archetype,metrics,cfg=None):
 cfg=cfg or load_config();m=dict(metrics or{});th=cfg[_N][archetype][_aO];d=_j(m,th);a:dict[str,list[str]]={_ad:[],_ay:[],_at:[],_K14:[],"bypassed":[]}
 for c,e,op,g in RULES[archetype]:
  b=e if isinstance(e,tuple)else(e,)
  if op=="true":
   if m.get(b[0])is None:a[_at].append(f"MISSING_{b[0].upper()}")
   else:ok=m.get(b[0])is True;a[_ad if ok else _ay].append(c if ok else f"NOT_{c}")
  else:
   f=next((v for k in b if(v:=d[k]if k.startswith("_")else _f(m,k))is not None),None)
   if f is None:a[_at].append(f"MISSING_{b[0].strip('_').upper()}")
   else:ok=_OPS[op](f,float(th[g]));a[_ad if ok else _ay].append(c if ok else f"NOT_{c}")
 if archetype==_aA:
  if d[_as]is not None and d[_as]<float(th[_bd]):a[_K14].append(_bo)
  if m.get("toxic_financing")is True or(sy:=_f(m,_aa))is not None and sy>=float(th[_a8]):a[_K14].append(_bb)
 elif archetype==_V and d[_ab]is not None:
  if d[_ab]>float(th[_bh]):a[_K14].append(_bg)
  elif d[_ab]<=float(th["trough_gm_percentile"])and(_f(m,_aC)or 0.)>0:a[_ad].append(_a4)
 elif archetype==_I:a["bypassed"].append("GROSS_MARGIN_NOT_APPLICABLE")
 return a
class ForensicQualityEngine:
 def __init__(self,cfg=None):self.th=(cfg or load_config())[_aS];self._t=tuple(float(self.th[k])for k in("sloan_accrual_max","divergence_gap","margin_anomaly_gm_jump","incremental_margin_lift"))
 def evaluate(self,m,fv=None):
  n,w,q,p=self._t;a,b=[],[];ni,s,l,f,ar,t,u,d,h,r1,r0=fv or _fqv(m);c=(ni-s)*(4. if m.get(_aU)=="1Q"else 1.)/i if ni is not None and s is not None and(i:=_f(m,_bp)or l)and i>0 else None
  if c is None:b.append("MISSING_SLOAN_INPUTS")
  elif c>n:a.append(_ag)
  for v,r,o,gp in(ar,_bB,"MISSING_AR_YOY",_wcr),(t,_bc,"MISSING_INVENTORY_YOY",lambda x,y:inv_gap(m,x,y)):
   if v is None or f is None:b.append(o)
   elif gp(v,f)>w:a.append(r)
  if(_bB in a or _bc in a)and(u or 0.)>=q:a.append(_by)
  e=d is not None and(gp:=_f(m,_aL))is not None and gp>0 and d>gp*float(self.th.get("ebit_above_gp_max",1.02));g=(d-h)/(r1-r0)if not e and None not in(d,h,r1,r0)and r1-r0>0 else None
  if e:a.append("ONE_OFF_OPERATING_GAIN_SUSPECT")
  elif g is None:b.append("MISSING_INCREMENTAL_MARGIN_INPUTS")
  elif r1>0 and g>0 and g>=d/r1+p:a.append(_a2)
  j=_ag in a and f is not None and f>=.4 and(ar is None or _wcr(ar,f)<=.05);return{_W:None if c is None else round(c,6),_a3:None if g is None else round(g,6),_S:a,_at:b,**({"notes":["WC_GROWTH_ABSORPTION"]}if j else{})}
class SupplyChainLeadGraph:
 def __init__(self,links,cfg=None):
  g=(cfg or load_config())["lead_graph"];self.max_boost,self.knee,self.links,self.rejected=float(g["max_confidence_boost"]),float(g["saturation_knee"]),[],[];c,e,i={},{},{}
  for ln in links:d,w=_FF(ln.get(_K)),_FF(ln.get(_G,1.));f=str(ln.get("source_section")or"").upper()in{"ITEM_1A","RISK_FACTORS"}or any(m in" ".join(str(ln.get(k)or"")for k in("relation","text",_O,"notes","reason")).lower()for m in _RISK_RELS);ok=not f and d is not None and g["lead_days_min"]<=d<=g["lead_days_max"]and w is not None and 0<w<=1 and ln.get(_z)and ln.get(_y)and str(ln[_z]).upper()!=str(ln[_y]).upper();(self.links if ok else self.rejected).append({_z:str(ln.get(_z)).upper(),_y:str(ln.get(_y)).upper(),_K:d,_G:w})
  for ln in self.links:up=ln[_z];c[up]=c.get(up,0)+1;e.setdefault(up,[]).append(ln)
  for ln in self.links:ln[_G]/=max(1.,c[ln[_z]]/3.)
  j=lambda x:(x[_y],x[_z],x[_K]);self.links.sort(key=j);h={(x[_z],x[_y])for x in self.links};l=float(g["hop_attenuation"])
  for a in self.links:
   for b in e.get(a[_y],()):
    k=a[_z],b[_y]
    if k not in h and k[0]!=k[1]and(w:=l*a[_G]*b[_G])>i.get(k,{_G:0.})[_G]:i[k]={_z:k[0],_y:k[1],_K:a[_K]+b[_K],_G:w,"via":a[_y]}
  self.links=sorted(self.links+list(i.values()),key=j)
 def propagate(self,signals,asof,downstream_metrics=None):
  h,g=date.fromisoformat(asof),{}
  for ln in self.links:
   for e,c in signals.get(ln[_z],()):
    s,d=_FF(c),cp.parse_iso_day(e)
    if s is None or d is None or d>h or(b:=1.-abs((h-d).days-ln[_K])/ln[_K])<=0:continue
    a=g.setdefault(ln[_y],{_ah:0.,"sources":[]});a[_ah]+=ln[_G]*max(-1.,min(1.,s))*b;a["sources"].append(f"{ln['upstream']}{'>'+ln['via']if'via'in ln else''}@{e}")
  f={str(k).upper():v for k,v in downstream_metrics.items()if isinstance(v,Mapping)}if isinstance(downstream_metrics,Mapping)else{};kn=self.knee
  for ds,a in g.items():
   x=a[_ah];lc=x if abs(x)<=kn else math.copysign(kn+(1.-kn)*math.tanh((abs(x)-kn)/(1.-kn)),x)
   if(dm:=f.get(ds))is not None and bullwhip_blocked(dm,dm.get(_u),_f(dm,"acc"),_f(dm,_W)):
    if lc>0:lc=0.
    a["bullwhip_blocked"]=True;a.setdefault(_S,[]).append(_ba)
   a[_ah]=round(lc,6)
  return g
def evidence_scorecard(metrics,checks,forensic,lead_confidence=None):
 m,c,a=dict(metrics or{}),{},[];h,g=_f(m,_v),_f(m,_K35);c["GROWTH"]=None if h is None else round(max(0.,min(1.,h/.5))*14+(6 if g is not None and h>g else 0),3)
 if h is None:a.append("DIM_GROWTH_MISSING_REVENUE_YOY")
 elif g is None:a.append("DIM_GROWTH_PARTIAL_NO_PRIOR_YOY")
 e=len(checks.get(_ad,()))+len(checks.get(_ay,()))
 if checks.get(_K14):c[_aD]=0.;a.extend(f"DIM_ECONOMICS_BLOCK_{b}"for b in checks[_K14])
 elif e==0:c[_aD]=None;a.append("DIM_ECONOMICS_NO_INPUTS")
 else:c[_aD]=round(20.*len(checks[_ad])/e,3)
 i=[f for f in forensic.get(_S,())if f!=_a2];c["CASH_QUALITY"]=None if forensic.get(_W)is None else float(max(0,20-6*len(i)-(2 if _ag in i else 0)))
 if forensic.get(_W)is None:a.append("DIM_CASH_QUALITY_MISSING_SLOAN")
 sy=_f(m,_aa);c["CAPITAL_DISCIPLINE"]=None if sy is None else 20. if sy<=.02 else 12. if sy<=.05 else 4. if sy<.2 else 0.
 if sy is None:a.append("DIM_CAPITAL_MISSING_SHARES_YOY")
 lc=_FF(lead_confidence);c["LEAD_EVIDENCE"]=None if lc is None else round(max(0.,min(1.,lc))*20,3)
 if lc is None:a.append("DIM_LEAD_NO_SIGNAL")
 elif lc<0:a.append("DIM_LEAD_NEGATIVE_WARNING")
 d=[v for v in c.values()if v is not None];return{_bI:c,"points":round(sum(d),3),"max_available":20*len(d),"pct":round(sum(d)/(20*len(d)),6)if d else None,_aR:len(d)/5,"reasons":a}
def map_phase(card,checks,cfg=None):
 p=(cfg or load_config())[_al];a=set(checks.get(_K14,()))
 if a&{_bo,_bb}:return"BROKEN","PHASE_HARD_BLOCK"
 if _bg in a:return"CONSENSUS","PHASE_CYCLICAL_PEAK"
 if card[_aR]<float(p["min_coverage"])or card["pct"]is None:return None,"PHASE_INSUFFICIENT_EVIDENCE"
 if card["pct"]>=float(p["commercial_pct"])and(card[_bI].get("GROWTH")or 0)>=float(p["growth_dim_commercial_min"]):return"COMMERCIAL_VALIDATION",_bv
 return"EARLY_VALIDATION"if card["pct"]>=float(p["early_pct"])else"DISCOVERY",_bv
def assess(symbol,sic=None,industry_text="",metrics=None,*,lead_confidence=None,cfg=None):c=cfg or load_config();a=classify_archetype(symbol,sic,industry_text,metrics,c);ck=archetype_checks(a[_u],metrics,c);fq=ForensicQualityEngine(c).evaluate(metrics or{});cd=evidence_scorecard(metrics,ck,fq,lead_confidence);ph,wh=map_phase(cd,ck,c);return{**a,"checks":ck,_aS:fq,"scorecard":cd,_al:ph,"phase_reason":wh}
def organic_growth_haircut(metrics,pre=None,floor=.65):
 m=metrics or{};c,e,n,q=pre or(_f(m,_v),_f(m,_K35),_f(m,_aI),_shares_yoy(m))
 if c is None:return None,1.,[]
 d,a,l,h=_f(m,_bH),_f(m,_bu),_f(m,_J),_f(m,_aK)
 if a is None and(gw:=_f(m,"goodwill"))is not None and(ar:=_f(m,"goodwill_prior"))is not None:a=gw-ar
 if(gi:=_f(m,"goodwill_impairment_loss"))and a is not None:a+=max(0.,gi) # gross additions
 g=_f(m,_bl)or(l/(1.+c)if l is not None and c>-.9 else None if n is None else 4.*n);ao=_f(m,"intangibles_ex_gw_delta");a=None if a is None and ao is None else max(0.,a or 0.)+max(0.,ao or 0.);w=a/g if a is not None and g is not None and g>0 else None;ai=v if(v:=_f(m,"ocf"))is not None else _c(m,"cfo",_ak);mf=m.get("ma_flag");k=bool((_h(m)|({mf.upper()if isinstance(mf,str)else _a5}if mf is True or isinstance(mf,str)and mf.strip()else set()))&_MA_TOKENS);x=(h-c1)/aq-1. if h is not None and d is not None and d>-.9 and(c1:=_liq(m))is not None and c1>=0 and(c0:=_liq(m,"_prior"))is not None and c0>=0 and(aq:=h/(1.+d)-c0)>.05*h/(1.+d)else None;ag=q or 0.;y=_b(ag,.05,.09);s=max((l or 0.)*.005,(h or 0.)*.005)or 1e-9;z=_b(-ai,0.,s)if ai is not None and ai<0 else 0.;am=_b(-(_f(m,_x)or 0.),0.,.05);al=_b(w,.03,.08)if w is not None else(_b(a/h,.01,.05)if h and h>0 else _b(a,0.,s))if a is not None and a>0 else 0.;p=max(.35,1.35*c);c5=_b(c,0.,.05);q8=_b(aq*(1.+d)/h,.05,.1)if x is not None else 0.;af=q8*c5*_b(x,p,p+.08)*max(y,_b(x,max(.5,1.5*c)-.05,max(.5,1.5*c)+.05)if a is None else 0.)if q8 else 0.;ap=c5*_b(d,p,p+.08)if d is not None else 0.;an=max(1. if k else 0.,al,y,z,am);rd=g*c if g is not None else v if(v:=_c(m,"rev_delta","revenue_delta"))is not None else _k(m,_ai,_aI,-1.);aa=_b(c,1.25,1.5)*_b(a/rd,1.,1.5)if a is not None and a>0 and rd is not None and rd>0 else 0.;o=_b(c,1.75,2.)*z;r=_b(c,.35,.5)*y if k else 0.;ah=_b(w,.15,.3)if w is not None else 0.;sw=_b(ag,.08,.12)*_b(d,th:=max(.25,max(e or 0.,0.)+.2),th+.1)if a is None and not k and d is not None and q is not None else 0.;i=max(af,ap*an,aa,o,r,ah,sw);f,ab,j=c,1.,[]
 if not k and w is not None and not(gi is None and"IMPAIRMENT_8K_206"in _h(m)):i*=al # known goodwill+intangibles delta <=3% of prior revenue and no deal filing: not M&A
 if i>0. and not(m.get("verified_organic_split")or m.get("organic_split_verified")):
  t=_b(af,0.,.1);ev=1. if k else max(t,_b(a or 0.,0.,s));wi=ev*i+(1.-ev)*sw;ak=max(0.,(d or 0.)-.2)
  if not k and h and h>0 and d is not None and d>-.9 and a is not None:ak=min(ak,max(0.,a)/(h/(1.+d)))
  ak=t*max(0.,(x or 0.)-.2)+(1.-t)*ak;ac=min(c,(1.+c)/(1.+.75*max(0.,ak,max(0.,ag)))-1.);f=ac if wi>=1. else wi*ac+(1.-wi)*c;ab=floor if i>=1. else 1.-(1.-floor)*i
  if max(af*(q8>=.5),ap*an)*(c5>=.5)+max(aa,o,r,ah,sw)>0.:j.append("MA_INORGANIC_DISCOUNT")
 if e is not None and e<0. and f>e:b=min(1.,-e/.2)/2.;f=min(f,(1.+max(-.9,f))**(1.-b)*(1.+max(-.9,e))**b-1.);j.append(_aB)
 if(r1:=_f(m,_J))and(r0:=_f(m,_bl))and(r2:=_f(m,"revenue_ttm_2y_ago"))and min(r1,r0,r2)>0 and r0<.85*r2:
  u=min(1.,max(0.,(1.6-r1/r2)/.35))*(k2:=_b(.85-r0/r2,0.,.05))
  if u>0.:
   ad,aj=(r1/r2)**.5-1.,f;f=u*min(f,ad)+(1.-u)*f
   if ad<aj and k2>=.5 and _aB not in j:j.append(_aB)
 if e is not None and(al:=min(1.,max(0.,(c-2.)/1.5))*min(1.,max(0.,(.05-e)/.15)))>0. and(t:=math.sqrt(max(0.,(1.+c)*(1.+max(-.9,e))))-1.)<f-1e-12:f=(1.-al)*f+al*t;j.append("MILESTONE_MIRAGE_CLAMP")
 return f,ab,j
_PRIOR_KEYS=_bH,_bu,_aa,"ma_flag"
def _prior_organic(m,rev_prev,floor):
 """Prior-period growth through the same organic haircut when prior M&A fields exist (keys suffixed _prior), else the reported prior growth."""
 if rev_prev is None or not any(m.get(k+"_prior")is not None for k in _PRIOR_KEYS):return rev_prev
 return organic_growth_haircut({_v:rev_prev,**{k:m.get(k+"_prior")for k in _PRIOR_KEYS}},None,floor)[0]
def _g(cfg):
 if(i:=_PV5_CACHE.get(id(cfg)))is not None and i[0]is cfg:return i
 a=cfg.get(_ar)or load_config()[_ar];cw,gk,e,eb,ue,cy=a["core_weights"],a["growth_kernel"],a["dampers"],a["evidence_eb"],a["unit_econ"],a["cyclical_guard"];j=tuple((float(gk[k]["w"]),float(gk[k]["mu"]),float(gk[k]["tau"]))for k in("rev_yoy","rev_accel","margin_lift"));fl=lambda d,ks:tuple(float(d[k])for k in ks.split());b={f:(tuple((d,_V5_GET.get(d),float(mu),float(g),float(w),float(k))for d,mu,g,w,k in c),sum(float(r[3])for r in c),cfg[_N][f][_aO])for f,c in a["kernels"].items()};h=cfg,float(a[_bC]),fl(cw,"growth unit_econ lead"),j,sum(g[0]for g in j)or 1.,(float(e.get("organic_haircut_mult",.65)),*fl(e,"dil_missing atm_slope dil_slope dil_tau sloan_missing sloan_slope sloan_tau wc_slope wc_tau margin_anomaly_slope_mult")),(float(eb["prior_strength"]),float(eb.get("full_tag_cap",a[_bC])),float(eb["structural_cap"]),frozenset(str(x).upper()for x in eb["full_tag_regimes"])),fl(ue,"passthrough_gm_max passthrough_tol passthrough_igm_ratio passthrough_slope coverage_min coverage_slope coverage_floor capex_heavy iroic_hurdle bloat_slope"),fl(cy,"peak_pct trough_pct inv_ref slope inv_gap_min"),b,ForensicQualityEngine(cfg),{}
 if len(_PV5_CACHE)<16:_PV5_CACHE[id(cfg)]=h
 return h
def valuation_payback_multiplier(metrics,g_org,vcfg=None):
 ev,gp,a=_f(metrics,"ev_usd"),_f(metrics,"gp_run_usd"),_f(metrics,_K35)
 if ev is None or gp is None or ev<=0 or gp<=0 or g_org is None:return 1.,None
 v=vcfg or{**load_config()[_ar]["valuation"],_au:False};g=g_org if a is None else math.sqrt(max(0.,1.+g_org)*max(0.,1.+a))-1.;g,c,n0,on=min(v["g_max"],max(v["g_min"],g)),ev/gp,v["n0_years"],bool(v[_au]);n=math.log1p(g*c)/math.log1p(g);b=1. if n<=n0 else max(v["p_floor"],math.exp(-v["kappa"]*(n-n0)/n0));p=b if on else 1.;return p,{"ev_to_gp_run":round(c,3),"payback_years":round(n,3),"g_anchored":round(g,4),"p_val_raw":round(b,4),"p_val":round(p,4),_au:on}
def _tiny_base(m):
 """TTM growth when the year-ago quarter is under 25% of its year's average quarter and quarterly growth exceeds it, fading to quarterly growth at 50%, else None.""";y,t,p=_f(m,_v),_f(m,_J),_f(m,_bl)
 if y is None or t is None or not p or p<0:return None
 b=_f(m,"yoy_base_ratio")if"yoy_base_ratio"in m else r0*4./p if(r0:=_f(m,_aI))is not None else None;return(w:=_b(.5-b,0.,.25))*(t/p-1.)+(1.-w)*y if b is not None and b<.5 and t/p-1.<y else None
def precision_score_v5(symbol,sic=None,industry_text="",metrics=None,*,lead_confidence=None,freshness=1.,tier1_eligible=True,cfg=None):
 cfg=cfg or load_config();_,N,(cw_g,cw_u,cw_l),((w1,mu1,t1),(w2,mu2,t2),(w3,mu3,t3)),bv,(ae,aT,bh,be,aV,aA,aS,R,br,bz,bn),(aY,bJ,bI,aH),ue,(H,bk,bG,aJ,aK),bu,az,aL=_g(cfg);m:Mapping[str,Any]=metrics if type(metrics)is dict or isinstance(metrics,Mapping)else{};tb=_tiny_base(m);m=m if tb is None else{**m,_v:tb};aD=_f(m,_x);m,ffl=({**m,_x:None,_P:None},["CASHFLOW_FLOAT_ANOMALY"])if aD is not None and aD>1. or aD is None and(ft0:=_f(m,_P))is not None and(rt0:=_f(m,_J))is not None and 0<rt0<ft0 else(m,[]);C=m;O,aX=_f(m,_J),_f(m,_P);bD=aX if(fq:=fm_x*O if(fm_x:=_f(m,_x))is not None and O is not None else aX)is None or aX is not None and abs(aX-fq)<=.01*abs(fq)else fq
 if not ffl and O is not None and O>0 and bD is not None and(ni_t:=_f(m,_aZ))is not None and(bA:=_c(m,_aT,_a0))is not None and(bs:=_liq(m))is not None:
  ii_t=max(0.,_c(m,"interest_income_ttm","interest_income")or 0.);bK=min(1.,max(0.,(bs/O-.5)/.5));w_eb=min(1.,max(0.,(.12-bA/O)/.06));bN=max(0.,min(max(ii_t,ni_t-max(bA,0.),0.),bs*.06)-.04*O);cut=bK*w_eb*bN
  if cut>0.:
   bl,bF=bD-cut,_f(m,_aJ);C={**m,_x:bl/O,_P:bl,**({_aJ:bF-cut}if bF is not None else{})}
   if cut>=.01*O:ffl=[*ffl,"NON_OPERATING_INTEREST_WINDFALL"]
 try:hit=aL.get(ck:=(type(sic),sic,industry_text))
 except TypeError:hit=ck=None
 if not hit:
  cls=classify_archetype(symbol,sic,industry_text,m,cfg);hit=cls[_u],cls[_B]
  if ck is not None and len(aL)<65536:aL[ck]=hit if cls[_B]in("SIC","KEYWORD")else False
 G,D=hit;fv=_,_,_,M,ar_y,aB,gmc,P,e0,r1,r0=_fqv(m);aE,sy,gm,gp1,gp0=_f(m,_K35),_shares_yoy(m),_f(m,_E),_f(m,_aL),_f(m,"gross_profit_prior");F,(K,aC,bg)=az.evaluate(m,fv),organic_growth_haircut(m,(M,aE,r0,sy),ae);aW,bo,igm=(gp1/r1,gp0/r0,(gp1-gp0)/(r1-r0)if r1>r0 else None)if gp1 is not None and gp0 is not None and r1 is not None and r0 is not None and r1>0 and r0>0 else(gm,None if gm is None or gmc is None else gm-gmc,None);iom,acc=F[_a3],None if K is None or(gpo:=_prior_organic(m,aE,ae))is None else K-max(gpo,-.25);bc,aw,aN,exp=iom-P/r1 if iom is not None and P is not None and r1 is not None and r1>0 else igm-aW if igm is not None else gmc,math.asinh,math.sqrt,math.exp
 ow=1.;q4=4. if m.get(_aU)=="1Q"else 1. # .0194: margin_lift kernel equals missing_prior
 if None not in(bc,r1,r0)and r0>0:gz=.0194 if gmc is None else gmc;bc=gz+(bc-gz)*_b(r1/r0,1.,1.05)**2
 if _f(m,_ao)is None and iom is not None and r1>0:ow=_b(r1/r0,1.,1.05)if r0>0 else 1.;m={**m,_ao:bc};C={**C,_ao:bc}
 aF=(w1*(N if K is None else.5*(1.+(z:=aw((K-mu1)/t1))/aN(1.+z*z)))+w2*(N if acc is None else.5*(1.+(z:=aw((acc-mu2)/t2))/aN(1.+z*z)))+w3*(N if bc is None else.5*(1.+(z:=aw((bc-mu3)/t3))/aN(1.+z*z))))/bv;(rows,S,th),num,wp=bu[G],0.,0.
 ew={"_cfo_ni":1. if(n:=_c(m,_aZ,_aN))is None or not O or O<0 else _b(n/O,0.,.02),_ao:ow}
 for key,get,mu,tau,w,sgn in rows:
  v=_f(C,key)if get is None else get(C,th);w*=ew.get(key,1.)
  if v is not None:z=aw((sgn*v-sgn*mu)/tau);num+=w*(.5*(1.+z/aN(1.+z*z)));wp+=w
 u_a=N if D==_ac else(num+(S-wp)*min((num+aY*N)/(wp+aY)if wp+aY>0. else N,bJ if str(m.get(_aF)or"").upper()in aH else bI))/S if wp<S else num/wp if wp>0. else N;F[_S]+=[]if tb is None else["TINY_BASE_YOY_CLAMP"];B,lc=F[_S]+bg+ffl,None if lead_confidence is None else _FF(lead_confidence);T=0. if not tier1_eligible else N if lc is None else.5*(1.+(w0:=aw(lc/.35))/aN(1.+w0*w0))
 kw=_b(inv_gap(m,aB,M)or 0.,.2,.3)if tier1_eligible and lc is not None and lc>0 and not(G==_K18 and acc is not None and acc>0 and F[_W]is not None and F[_W]<=-.02)else 0.;T-=kw*max(0.,T-.5);B+=[_ba]*(kw>=.5)
 b,aQ,av,au=cw_g*aF+cw_u*u_a+cw_l*T,1.,1.,1.;W=aT if sy is None else 1. if sy<=aV else exp(-(bh if m.get("atm_overhang")or m.get("atm_sales_overhang")or bool({_bi,_bf}&_h(m))or m.get("has_atm")and m.get(_bz)=="MATERIAL_OVERHANG"else be)*(sy-aV));J,aI,ba=F[_W],fv[0],fv[1];sig=lambda x:.5*(1.+math.tanh(.5*x));bq=q4*(aI-ba)/((a0:=_f(m,_bp)or fv[2])+sig((M-.35)/.05)*sig((ba/aI-.6)/.05)*max(0.,(2.5+1.5*sig(((_f(C,_x)or 0.)-.25)/.03)if(_f(C,_P)or 0.)>0 else 2.5)*aI*q4-a0))if J is not None and M is not None and aI is not None and ba is not None and aI>0 else J;X=aA if J is None else 1. if bq<=R else exp(-aS*(bq-R));bt=(lambda g,dso:g if g is None or dso is None else(w:=min(1.,max(0.,(75.-dso)/20.)))*min(g,max(0.,(dso-35.)/55.))+(1.-w)*g)(_wcr(ar_y,M),_f(m,"dso_days"))or 0.;bw=(inv_gap(m,aB,M)or 0.)*(1.-min(1.,max(0.,acc or 0.)/.05)*max(min(.65,4.*max(0.,-.02-J)),.65*sig((K-.35)/.05)*sig((.03-J)/.015)if K is not None else 0.)if G==_K18 and D!=_ac and J is not None else 1.);bE=max(0.,bt,bw);bd=exp(-br*(max(0.,bE-bz)+(bn-1.)*_b(gmc or 0.,.08,.12)*max(0.,bE-az._t[1])));V=1. if freshness==1. else max(0.,min(1.,0. if(bL:=_FF(freshness))is None else bL));bi,bC,bp,bm,aU,Q,I,Z,bB,aR=ue
 if bo is not None and aW is not None and(pt:=bo-aW-bC)>0. and(pw:=max(_b(bi-aW,-.02,.02),0. if igm is None else _b(bp*bo-igm,-.02,.02)*_b(r1/r0,1.,1.05)))>0.:aQ=exp(-bm*pt*pw);B+=["LOW_MARGIN_PASSTHROUGH_DRAG"]*(pw>=.5)
 if(bj:=_f(C,_x))is not None and(bj>0. or(_f(m,_x)or 0.)>0.)and(sbc:=_l(C))is not None and sbc>0. and bj<=sbc:B.append("SBC_MASKED_FCF")
 aM,aO,bf=_f(m,"total_debt"),_f(m,_bs),_f(m,_bw);td,A=aM if aM is not None else(aO or 0.)+(bf or 0.),aM is not None or aO is not None or bf is not None;ie,aZ,U,at,liq=abs(_f(m,"interest_expense")or 0.),_f(m,"interest_coverage"),_f(m,_ak),_f(m,"ebitda_ttm"),_liq(m);E=v if(v:=_c(m,_aT,_a0))is not None else None if P is None else 4.*P
 if E is not None and(G!=_I or td>0. and ie>0. and not(A and liq is not None and liq>=td))and(ie>0. or td>0. or aZ is not None):
  L=max(at or 0.,U or 0.,0.);Y=A and liq is not None and liq>=td;bx=(liq is None or not A and liq<2.*ie or A and td-liq>1.5*L)and(U is None or ie<=0. or U<2.*ie);cov=max((x for x in(aZ if aZ is not None else E/ie if ie>0. else None,*(v/ie for v in(at,U)if v is not None and ie>0.))if x is not None),default=None);cg=1. if Y or not bx else max(I,exp(-Q*max(0.,aU-max(0.,cov))))if cov is not None else max(I,exp(-Q*aU))if min(E,E if P is None else P)<=0. and(U or 0.)<=0. and(at or 0.)<=0. and not(liq is not None and liq>(aO or 0.)and liq>=-2.*(U or 0.))else 1.
  if A and not Y and liq is not None and td-liq>3.5*L:cg=min(cg,I if L<=0. else max(I,exp(-Q*((td-liq)/L-3.5))))
  av=cg
  if cg<1.:B.append("INTEREST_COVERAGE_DISTRESS")
 if G!=_I and(cx:=_f(m,_ap))is not None and cx>Z>0:
  ay=(P-e0)/(cx*r1)if P is not None and e0 is not None and r1 is not None and r1>0 else None;aG=None if E is None else E/ic if(ic:=_f(m,_br)or 0.)>0 else E/(cx*O)if O and O>0 else 0. if E<=0 else None;roc=aG if ay is None else ay if aG is None else ay+(min(ay,aG)-ay)*_b(-aG,-.02,0.)
  if roc is not None and(xg:=min(1.,max(0.,1.-roc/bB)))>0.:av*=exp(-aR*xg*min(1.,(cx-Z)/.1));B+=["CAPEX_BLOAT_LOW_IROIC"]*(ay is None or ay<bB or aG<=.01)
 if G!=_I and(fm:=_f(C,_x))is not None and fm<-.15:av*=exp(-1.5*(-.15-fm));B.append("FCF_BURN_DAMPER")
 if m.get(_aP)and(pct:=_V5_GET[_ab](m,th))is not None:
  if G==_V and pct>H:au=exp(-.5*aJ*(pct-H)/(1.-H));B.append("CYCLICAL_PEAK_MARGIN_HIGH")
  if G in(_K18,_V)and pct>H and aB is not None and M is not None and(ig:=aB-M if G==_V else inv_gap(m,aB,M))>aK and(ex:=_b(acc,.05,.1)*_b(-J,0.,.02)if G==_K18 and D!=_ac and acc is not None and J is not None else 0.)<1.:au=min(au,exp(-aJ*(1.-ex)*(pct-H)/(1.-H)*min(1.,(ig-aK)/(bG-aK))));B.append("CYCLICAL_PEAK_INVENTORY_TRAP")
  elif pct<=bk and(gmc or 0.)>0.:B.append(_a4)
 ax=cfg.get(_ar,{}).get("valuation")or{};bM,aP=valuation_payback_multiplier(m,K,ax)
 if ax.get(_au)and W>=1. and not m.get("has_atm")and sy is not None and sy<-ax["buyback_min_shrink"]:
  bH=v if(v:=_f(C,_aJ))is not None else _k(C,_P,_aV,-1.)if _f(C,_aV)is not None or str(C.get(_aF)or"").upper()in("",_aY)else float(ax.get("nonsec_fcf_haircut",.7))*(_f(C,_P)or 0.)
  if(bH or 0)>0 and(bb:=_f(m,"buyback_ttm"))is not None and 0<=bb<=bH:W=1.+min(ax["buyback_max"],ax["buyback_slope"]*-sy)
 if _ag in B and bq<=R:B[B.index(_ag)]="SLOAN_ROA_SPARED"
 if G==_K18 and D!=_ac and S>0. and None not in(gm,acc,fr:=_f(C,_x)):
  # Quality x growth x cash x supply resonance: bonus only, any zero or missing leg gives none. shortcut: lambda .25 is not return-backtested, recalibrate once it is
  b+=.25*(1.-b)*min(1.,wp/S)*(_b(gm,.2,.6)*_b(min(acc,K),0.,.25)*_b(fr,0.,.25)*max(_b(_c(m,_L,_aq)or 0.,0.,.5),_b(lc or 0.,0.,.5)*(1.-kw)if tier1_eligible else 0.))**.25
 sc=min(99.999999,round(1e2*b*V*W*X*bd*aC*aQ*av*au*bM,6));return{_A:str(symbol or"").upper(),_u:G,"score":sc,"base":round(b,6),"archetype_basis":D,_aR:0. if D==_ac else round(wp/S,6)if wp<S else float(S>0.),"kernels":{"growth":round(aF,6),"unit_econ":round(u_a,6),"lead":round(T,6)},"dampers":{"dilution":W if W==1. else round(W,6),"sloan":X if X==1. else round(X,6),"wc":bd if bd==1. else round(bd,6),"organic":aC if aC in(1.,ae)else round(aC,6),"freshness":V if V==1. else round(V,6),"passthrough":aQ if aQ==1. else round(aQ,6),"fragility":av if av==1. else round(av,6),"cycle":au if au==1. else round(au,6)},_aS:F,_S:B,**({"valuation_asymmetry":aP}if aP else{})}
CONFIDENCE6_AXES="factual_evidence_confidence","dependency_confidence","company_capture_confidence","source_view_freshness","timing_confidence","identity_confidence"
SOURCE_VIEW_STATES=_aX,"AGING","STALE","SUPERSEDED","REVERSED","ARCHIVE_ONLY"
ORD_NOW_NONE,ORD_EST_NONE=["未揭露（無可靠公開訂單數字）",_bE],["無可靠公開預估",_bE]
_a=lambda row,key:row.get(key)if row.get(key)is not None or not isinstance(a:=row.get(_aj),Mapping)else a.get(key)
def confidence6(row):
 c=str(_a(row,_aF)or"").upper();l,i=row.get("cik"),str(row.get(_A)or"")
 if not c and isinstance(l,int)and not isinstance(l,bool)and l>0 and"."not in i:c=_aY
 elif not c and"."in i and(row.get("market")or row.get("exchange")or row.get(_aH)or row.get(_u)):c=_be
 s=str(row.get(_B)or"").upper();st=_a(row,"stale")is True;n=_T if st or"PROXY"in s else _af if c==_aY else _R if c or isinstance(row.get(_aH),Mapping)and bool(row.get(_aH))else _T;e,q=str(row.get("layer_evidence")or"").upper(),_FF(row.get(_ah));h=(_af if q is not None and q>0 else _R)if e=="SUBINDUSTRY_MAPPED"else _T if e else _av;o,gm=str(row.get(_bz)or _az).upper(),_f(row,_E)
 if gm is None and isinstance(row.get(_aj),Mapping):gm=_f(row[_aj],_E)
 if gm is None and isinstance(dr:=row.get(_aM),Mapping)and isinstance(r:=dr.get(_aj),Mapping)and(gp:=cp.pos_float(r.get(_aL)))and(rv:=cp.pos_float(r.get(_ai)))and 0<gp/rv<.985:gm=gp/rv
 b=_T if o!=_az else _R if _h(row)&{"EQUITY_CAPTURE_OVERHANG",_bi,_bf}or gm is None or gm<.4 else _af;d=str(row.get(_bG)or row.get("lifecycle")or"").upper();t=cp.parse_iso_day(str(row.get("as_of")or row.get("asof")or"")[:10])or date.today();qd=cp.parse_iso_day(str(_a(row,"quarter")or _a(row,"quarter_end")or _a(row,"period_end")or _a(row,"filed")or"")[:10]);ra=(t-qd).days if qd is not None else None;age=0 if ra is not None and-7<=ra<0 else ra;g=d if d in SOURCE_VIEW_STATES else"STALE"if st else(_aX if 0<=age<=135 else"AGING"if 0<=age<=270 else"STALE"if age>270 else _az)if age is not None else _aX if c and _a(row,"stale")is False else"AGING"if c else _az;j=row[_aM].get(_al)if isinstance(row.get(_aM),Mapping)else None;a=j if isinstance(j,Mapping)else{};m=str(row.get(_al)or row.get(_bt)or a.get(_bt)or a.get(_al)or"").upper();p=row.get(_bx)or a.get(_bx)
 if not m:f=_av if st else(_af if 0<=age<=135 else _R if 0<=age<=270 else _T if age>270 else _av)if age is not None else _R if c else _av
 elif"BROKEN"in m:f=_T
 else:rd=cp.parse_iso_day(str(p or"")[:10]);f=_af if rd is not None and rd>=t else _R
 k=_af if isinstance(l,int)and not isinstance(l,bool)and l>0 else _R if"."in i and(row.get("exchange")or row.get("market")or c==_be)else _T;return dict(zip(CONFIDENCE6_AXES,(n,h,b,g,f,k)))
def _d(amount,currency):b=str(currency or"USD").upper();a="$"if b=="USD"else f"{b} ";return f"{a}{amount/1e9:.1f}B"if amount>=1e9 else f"{a}{amount/1e6:.1f}M"
_zp=lambda x:"0%"if round(x*100)==0 else f"{x*100:+.0f}%"
def order_claims(row):
 a=row.get("orders")if isinstance(row.get("orders"),Mapping)else{};e=_FF(a.get("amount"));i=_FF(a.get("yoy")if a.get("yoy")is not None else _a(row,_L));g=""if i is None else f"（YoY {_zp(i)}）";c=row.get(_aE)if isinstance(row.get(_aE),Mapping)else{};b=_FF(c.get("amount"))
 if str(a.get("kind")or"").upper()=="NOT_DISCLOSED"or _a(row,"stale")is True or"PROXY"in str(row.get(_B)or"").upper():h=list(ORD_NOW_NONE)
 elif e is not None and e>0:j="RPO"if str(a.get("kind")or"RPO").upper()=="RPO"else"在手訂單";h=[f"{j} {_d(e,a.get('currency'))}{g}",_aQ]
 elif b is not None and b>0:h=[f"預收/遞延 {_d(b,c.get('currency'))}",_aQ]
 elif i is not None:h=[f"RPO 年增 {_zp(i)}",_aQ]
 else:h=list(ORD_NOW_NONE)
 f=row.get("consensus")if isinstance(row.get("consensus"),Mapping)else{};d=_FF(f.get("revenue_growth"));k=[f"分析師共識營收 {_zp(d)}（推論，非已簽約訂單）","INFERENCE"]if d is not None and-1.<d<10. else list(ORD_EST_NONE);return{"ord_now":h,"ord_est":k}
def serenity_evidence(row):
 b=confidence6(row);c:dict[str,Any]={**order_claims(row),"c6":[b[a]for a in CONFIDENCE6_AXES]};d=str(row.get(_bG)or row.get("lifecycle")or"").upper()
 if d in SOURCE_VIEW_STATES:c["sv"]=d
 return c
