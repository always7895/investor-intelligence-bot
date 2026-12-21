#!/usr/bin/env python3
from __future__ import annotations
_n,_u,_v,_x,_y,_z,_A,_B,_E,_G,_I,_J,_K,_L,_M,_N,_O,_P,_R,_S,_T,_V,_W,_aa,_ab,_ac,_ad,_af,_ag,_ah,_ai,_aj,_ak,_al,_am,_an,_ao,_ap,_aq,_ar,_as,_at,_au,_av,_aw,_ay,_az,_aA,_aB,_aC,_aD,_aE,_aF,_aG,_aH,_aI,_aJ,_aK,_aL,_aM,_aN,_aO,_aP,_aQ,_aR,_aS,_aT,_aU,_aV,_aW,_aX,_aY,_aZ,_a0,_a2,_a3,_a4,_a5,_a6,_a7,_a8,_a9,_ba,_bb,_bc,_bd,_be,_bf,_bg,_bh,_bi,_bj,_bk,_bl,_bm,_bn,_bo,_bp,_br,_bs,_bt,_bu,_bv,_bw,_bx,_by,_bz,_bB,_bC,_bD,_bE,_bF,_bG,_bH,_bI,_bK,_K14,_K18,_K35='>=','archetype','revenue_yoy','fcf_margin','downstream','upstream','symbol','basis','gross_margin','weight','FINANCIAL_EXCHANGE_INFRA','revenue_ttm','lead_days','rpo_yoy','inventory_yoy','archetypes','evidence','fcf_ttm','MEDIUM','flags','LOW','ENERGY_COMMODITY_CYCLICAL','sloan_accrual','shares_yoy','_gm_pct','DEFAULT','passed','HIGH','SLOAN_ACCRUAL_HIGH','lead_confidence','revenue','metrics','cfo_ttm','phase','cash','SOFTWARE_CLOUD_NETWORK','operating_leverage','capex_to_revenue','prepayment_yoy','precision_v5','_runway','missing','enabled','UNKNOWN','choice','failed','NONE','BIOTECH_PHARMA_MEDTECH','BASE_EFFECT_2Y_STACK','gross_margin_change','ARCHETYPE_ECONOMICS','contract_liability','disclosure_regime','sbc_to_revenue','serenity_audit','revenue_prior','owner_fcf_ttm','total_assets','gross_profit','deep_report','net_income','thresholds','gm_history','SUPPORTED','coverage','forensic','ebit_ttm','ni_basis','sbc_ttm','ar_yoy','ACTIVE','US_SEC','ni_ttm','oi_ttm','INCREMENTAL_MARGIN_INFLECTION','incremental_operating_margin','CYCLICAL_INFLECTION_BOTTOM','ACQUISITION_UNQUANTIFIED','CONSUMER_BRAND_PLATFORM','working_capital_gap_max','toxic_dilution_yoy_max','short_term_investments','LEAD_BULLWHIP_BLOCKED','TOXIC_DILUTION_BLOCK','INVENTORY_DIVERGENCE','min_runway_quarters','NONUS_IFRS_OR_LOCAL','SERIAL_ATM_OVERHANG','CYCLICAL_PEAK_TRAP','peak_gm_percentile','ATM_SALES_OVERHANG','net_buyback_yield','default_archetype','revenue_ttm_prior','gross_margin_min','revenue_qoq_step','RUNWAY_BELOW_MIN','total_assets_avg','invested_capital','short_term_debt','operating_phase','goodwill_delta','PHASE_EVIDENCE','long_term_debt','next_review_at','MARGIN_ANOMALY','equity_capture','AR_DIVERGENCE','missing_prior','METRIC_SHAPE','UNSUPPORTED','rpo_yoy_min','source_view','assets_yoy','dimensions','confidence','blocks','HARDWARE_SUPPLY_BOTTLENECK','revenue_yoy_prev'
import sys as _sys_p,pathlib as _pl_p;_sd_p=str(_pl_p.Path(__file__).resolve().parent);_sd_p in _sys_p.path or _sys_p.path.insert(0,_sd_p);import json,math,re
from datetime import date
from functools import lru_cache
from pathlib import Path
from typing import Any,Mapping
import core_primitives as cp
CONFIG=Path(__file__).resolve().parent.parent/"config"/"serenity-industry-archetypes-v1.json"
ARCHETYPES=(_K18,_an,_aA,_V,_I,_a6)
RULES:dict[str,tuple[tuple[str,Any,str,str|None],...]]={_K18:(("GM_EXPANDING",_aC,_n,"gm_expand_min"),("RPO_PREPAYMENT_RISING",(_L,_aq),_n,_bF),("INVENTORY_ALIGNED","_inv_gap","<=",_a7),("RECEIVABLES_ALIGNED","_ar_gap","<=",_a7),("CAPEX_EXPANSION",_ap,_n,"capex_to_revenue_min")),_an:(("RULE_OF_40","_rule40",_n,"rule_of_40_min"),("GM_SOFTWARE_GRADE",_E,_n,_bm),("RPO_GROWTH",(_L,"crpo_yoy"),_n,_bF),("SBC_CONTROLLED",_aG,"<=","sbc_to_revenue_max")),_aA:(("CASH_RUNWAY_OK",_as,_n,_bd),("COMMERCIAL_RAMP",(_bn,_v),_n,"commercial_step_change_min"),("REGULATORY_CATALYST","catalyst","true",None),("DILUTION_CONTROLLED",_aa,"<",_a8)),_V:(("SUPPLY_CAPEX_DISCIPLINE","capex_yoy","<=","capex_growth_max"),("GM_BELOW_PEAK_PERCENTILE",_ab,"<",_bh)),_I:(("ROE_ROTCE_STRONG","_roe",_n,"roe_min"),("NET_REVENUE_GROWTH",("net_revenue_yoy",_v),_n,"net_revenue_yoy_min"),("OPERATING_LEVERAGE",_ao,_n,"operating_leverage_min"),("CAPITAL_RATIO_OK","capital_ratio",_n,"capital_ratio_min")),_a6:(("GM_PRICING_POWER",_E,_n,"gm_pricing_min"),("INVENTORY_TURNS_OK","inventory_turns",_n,"inventory_turns_min"),("CASH_CONVERSION","_cfo_ni",_n,"cfo_to_ni_min"),("ROIC_STRONG","roic",_n,"roic_min"),("NET_BUYBACK",_bj,_n,"net_buyback_yield_min"))}
_OPS,_RISK_RELS,_PV5_CACHE,_MA_TOKENS,_FQ_KEYS={_n:lambda v,t:v>=t,"<=":lambda v,t:v<=t,"<":lambda v,t:v<t},("depend on","reliance on","sole source"),{},frozenset({_a5,"S4","S-4","8K_201","2.01"}),(_aN,"cfo",_aK,_v,_aW,_M,_aC,"ebit","ebit_prior",_ai,_aI)
_MAT={_aW:"accounts_receivable",_M:"inventory"}
_b=lambda x,lo,hi:min(1.0,max(0.0,(x-lo)/(hi-lo)))
@lru_cache(maxsize=4)
def load_config(path=CONFIG):
 a=cp.read_json(Path(path),max_bytes=1_000_000,strict_dup=True);cp.req(set(a.get(_N)or{})==set(ARCHETYPES)and a.get(_bk)in ARCHETYPES,"ARCHETYPE_CONFIG_INVALID");return a
_f=lambda m,key:(v if math.isfinite(v)else None)if(tv:=type(v:=m.get(key)))is float else float(v)if tv is int else None if v is None else cp.finite_float(v)
@lru_cache(maxsize=64)
def _compiled_kw_pairs(keywords):
 return tuple((k,re.compile(rf"(?<![a-z]){re.escape(k)}(?![a-z])")if k.isascii()else None)for k in keywords)
_e=lru_cache(maxsize=1<<16)(lambda text,kws:(lambda t:tuple(k for k,a in _compiled_kw_pairs(kws)if(a.search(t)is not None if a is not None else k in t)))(text.lower()))
_kw_hits=lambda text,keywords:list(_e(text,tuple(keywords)))
_i=lambda sic:""if isinstance(sic,bool)or not isinstance(sic,(int,str))else(f"{sic:04d}"if sic>0 else "")if isinstance(sic,int)else(s if(s:=sic.strip()).isascii()and s.isdigit()else "")
def _fin_shape(m,cfg):
 """CE-V14-34: no gross-profit/cost line plus a valid pre-tax or operating margin, on a financial sector tag or a zero inventory/COGS chart."""
 if _f(m,_E)is not None or m.get("has_cost")is True:return False
 r=_f(m,_J)or _f(m,_ai);g=next((v for k in("pretax_margin","operating_margin")if(v:=_f(m,k))is not None),None)
 if g is None and r and r>0:g=next((v/r for k in("pretax_ttm",_a0,_aT)if(v:=_f(m,k))is not None),None)
 if g is None or not-1.0<=g<=1.0:return False
 return bool(_kw_hits(" ".join(str(m.get(k)or "")for k in("sector","industry","sic_description")),cfg[_N][_I]["keywords"]))or(not _f(m,"inventory")and m.get(_M)is None and not _f(m,"cost_of_revenue"))
def classify_archetype(symbol,sic=None,industry_text="",metrics=None,cfg=None):
 cfg,e,b=cfg or load_config(),str(symbol or "").upper(),_i(sic)
 for n in(4,3,2):
  if len(b)>=n and(f:=cfg["sic_prefix"].get(b[:n])):
   return{_A:e,_u:f,_B:"SIC",_O:[f"SIC_{b[:n]}"]}
 if str(industry_text or "").strip():
  c={a:_kw_hits(str(industry_text),cfg[_N][a]["keywords"])for a in ARCHETYPES};d=max(ARCHETYPES,key=lambda a:(len(c[a]),-ARCHETYPES.index(a)))
  if c[d]:
   return{_A:e,_u:d,_B:"KEYWORD",_O:c[d][:3]}
 m=metrics or{}
 if(gm:=_f(m,_E))is not None and cfg[_N][_an][_aO][_bm]<=gm<0.985 and(_f(m,_ap)or 0.0)<0.08 and m.get(_M)is None:
  return{_A:e,_u:_an,_B:_bD,_O:["GROSS_MARGIN_SOFTWARE_GRADE"]}
 if _fin_shape(m,cfg):
  return{_A:e,_u:_I,_B:_bD,_O:["NO_COST_LINE_FINANCIAL_SHAPE"]}
 return{_A:e,_u:cfg[_bk],_B:_ac,_O:["ARCHETYPE_DEFAULT_NO_EVIDENCE"]}
def disambiguate_archetype(symbol,sic=None,industry_text="",metrics=None,*,root=None,cfg=None):
 cfg=cfg or load_config();cls=classify_archetype(symbol,sic,industry_text,metrics,cfg)
 if cls[_B]!=_ac or(not str(industry_text or"").strip()and not metrics):return cls
 m=metrics or{};st={_A:cls[_A],"sic":sic,"industry_text":str(industry_text or"")[:160],_aj:{k:_f(m,k)for k in(_E,_ap,_v,_x,_M,_L)if _f(m,k)is not None}}
 cr={a:str((cfg[_N].get(a)or{}).get("label_zh")or a)for a in ARCHETYPES}
 r=cp.system_one_decide(st,{_u:{"type":_aw,"question":"Select the most accurate Serenity economic archetype for this issuer.","criteria":cr}},root=root,fallback={_u:{"type":_aw,_aw:cls[_u],"probabilities":{a:1.0 if a==cls[_u]else 0.0 for a in ARCHETYPES},_bK:0.0}})
 ans=(r.get("answers")or{}).get(_u)or{};ch=ans.get(_aw)
 if r.get("status")=="OK"and ch in ARCHETYPES and(cp.finite_float(ans.get(_bK))or 0.0)>=0.60:
  return{_A:cls[_A],_u:ch,_B:"SYSTEM_ONE",_O:[f"S1_{r.get('engine','LOCAL')}"]}
 return cls
_wcr=lambda x,r:None if x is None or r is None else((1.0+x)/(1.0+r)-1.0 if r>0 else x-r)
def g_backed(m,g):
 """Theorem 62: demand growth backed by contract liabilities, prepayments or RPO (>=5% of TTM revenue or aligned RPO, with positive CFO); equals g when unbacked."""
 r,cl=_f(m,_J),next((v for k in("contract_liabilities","customer_prepayments",_aE,"prepayments")if(v:=_f(m,k))is not None),None)
 if g is None or(_f(m,_ak)or 0.0)<=0.0 or not((cl is not None and r and r>0 and cl/r>=0.05)or _f(m,_L)is not None):return g
 return max(g,min(g+0.60,0.5*g+0.5*max(v if v is not None else-math.inf for v in(_f(m,_L),_f(m,_aq)))))
def inv_gap(m,x,g):
 """Inventory-vs-demand gap: _wcr evaluated at g_backed(m, g), C0-continuous at 0 and non-increasing in demand backing."""
 return None if x is None or g is None else _wcr(x,g_backed(m,g))
bullwhip_blocked=lambda m,arch=None,acc=None,sloan=None:(g:=inv_gap(m,_f(m,_M),_f(m,_v)))is not None and g>0.20 and not(arch==_K18 and acc is not None and acc>0 and sloan is not None and sloan<=-0.02)
_c=lambda m,a,b:v if(v:=_f(m,a))is not None else _f(m,b)
_k=lambda m,a,b,sg:None if(x:=_f(m,a))is None or(y:=_f(m,b))is None else x+sg*y
_l=lambda m,th=None:v if(v:=_f(m,_aG))is not None else next((s/r for a,b in((_aV,_J),("sbc",_ai))if(s:=_f(m,a))is not None and(r:=_f(m,b))and r>0),None)
_shares_yoy=lambda m:sy if(sy:=_f(m,_aa))is not None else(None if(a:=_f(m,"net_share_change_yoy_pct"))is None else a/100.0)
_h=lambda m:{str(x).upper()for x in fl}if(fl:=m.get(_S))and isinstance(fl,(list,tuple,set,frozenset))else set()
_DERIVED:dict[str,Any]={"_inv_gap":lambda m,th:inv_gap(m,_f(m,_M),_f(m,_v)),"_ar_gap":lambda m,th:_wcr(_f(m,_aW),_f(m,_v)),"_rule40":lambda m,th:_k(m,_v,_x,1.0),_as:lambda m,th:r if(r:=_f(m,"runway_quarters"))is not None or(a:=_f(m,_ak))is None else 99.0 if a>=0 else(c/(abs(a)/4.0)if(c:=_f(m,_am))is not None and c>=0 else None),_ab:lambda m,th:sum(h<=gm for h in a)/len(a)if(gm:=_f(m,_E))is not None and len(a:=[x for x in(cp.finite_float(v)for v in(m.get(_aP)if isinstance(m.get(_aP),(list,tuple))else()))if x is not None])>=int(th.get("min_gm_history",3))else None,"_roe":lambda m,th:v if(v:=_c(m,"roe","rotce"))is not None else None if(n:=v if(v:=_f(m,_aZ))is not None else(_f(m,_aN)or 0.0)*(4.0 if m.get(_aU)=="1Q"else 1.0)or None)is None else n/e if(ic:=_f(m,_br))is not None and(e:=ic+(_f(m,_am)or 0.0)-(_f(m,_bs)or 0.0)-(_f(m,_bw)or 0.0))>0 else 2.5*n/ta if(ta:=_f(m,_aK))else None,"_cfo_ni":lambda m,th:v if(v:=_f(m,"cfo_to_ni"))is not None else next((c/n for a,b in((_ak,_aZ),("cfo",_aN))if(c:=_f(m,a))is not None and(n:=_f(m,b))is not None and n>0),None)}
_V5_GET:dict[str,Any]={**_DERIVED,"rpo_or_prepayment_yoy":lambda m,th:_c(m,_L,_aq),"rpo_or_crpo_yoy":lambda m,th:v if(v:=_c(m,_L,"crpo_yoy"))is not None else _f(m,_aq),"ramp_growth":lambda m,th:_c(m,_bn,_v),_aa:lambda m,th:_shares_yoy(m),_aG:_l,"_net_buyback_spread":lambda m,th:(lambda by,sy:None if by is None and sy is None else(by or 0.0)-(sy or 0.0))(_f(m,_bj),_shares_yoy(m)),"_rule40_sbc":lambda m,th:None if(a:=_k(m,_v,_x,1.0))is None else a-(s if(s:=_l(m))is not None else float(th.get("sbc_prior",0.15)))}
_fqv=lambda m:tuple(None if(y:=_f(m,k))is None or(b:=_MAT.get(k))and(v:=_f(m,b))is not None and(r:=_f(m,_J))and r>0 and v<0.03*r else y for k in _FQ_KEYS)
_j=lambda m,th:{k:g(m,th)for k,g in _DERIVED.items()}
def archetype_checks(archetype,metrics,cfg=None):
 cfg=cfg or load_config();m=dict(metrics or{});th=cfg[_N][archetype][_aO];d=_j(m,th);a:dict[str,list[str]]={_ad:[],_ay:[],_at:[],_K14:[],"bypassed":[]}
 for c,e,op,g in RULES[archetype]:
  b=e if isinstance(e,tuple)else(e,)
  if op=="true":
   if m.get(b[0])is None:a[_at].append(f"MISSING_{b[0].upper()}")
   else:
    ok=m.get(b[0])is True;a[_ad if ok else _ay].append(c if ok else f"NOT_{c}")
  else:
   f=next((v for k in b if(v:=d[k]if k.startswith("_")else _f(m,k))is not None),None)
   if f is None:a[_at].append(f"MISSING_{b[0].strip('_').upper()}")
   else:
    ok=_OPS[op](f,float(th[g]));a[_ad if ok else _ay].append(c if ok else f"NOT_{c}")
 if archetype==_aA:
  if d[_as]is not None and d[_as]<float(th[_bd]):a[_K14].append(_bo)
  if m.get("toxic_financing")is True or((sy:=_f(m,_aa))is not None and sy>=float(th[_a8])):a[_K14].append(_bb)
 elif archetype==_V and d[_ab]is not None:
  if d[_ab]>=float(th[_bh]):a[_K14].append(_bg)
  elif d[_ab]<=float(th["trough_gm_percentile"])and(_f(m,_aC)or 0.0)>0:a[_ad].append(_a4)
 elif archetype==_I:
  a["bypassed"].append("GROSS_MARGIN_NOT_APPLICABLE")
 return a
class ForensicQualityEngine:
 def __init__(self,cfg=None):
  self.th=(cfg or load_config())[_aS];self._t=tuple(float(self.th[k])for k in("sloan_accrual_max","divergence_gap","margin_anomaly_gm_jump","incremental_margin_lift"))
 def evaluate(self,m,fv=None):
  n,w,q,p=self._t;a,b=[],[];ni,s,l,f,ar,t,u,d,h,r1,r0=fv or _fqv(m);c=(ni-s)*(4.0 if m.get(_aU)=="1Q"else 1.0)/i if ni is not None and s is not None and(i:=_f(m,_bp)or l)and i>0 else None
  if c is None:b.append("MISSING_SLOAN_INPUTS")
  elif c>n:a.append(_ag)
  for v,r,o,gp in((ar,_bB,"MISSING_AR_YOY",_wcr),(t,_bc,"MISSING_INVENTORY_YOY",lambda x,y:inv_gap(m,x,y))):
   if v is None or f is None:b.append(o)
   elif gp(v,f)>w:a.append(r)
  if(_bB in a or _bc in a)and(u or 0.0)>=q:
   a.append(_by)
  e=d is not None and(gp:=_f(m,_aL))is not None and gp>0 and d>gp*float(self.th.get("ebit_above_gp_max",1.02));g=(d-h)/(r1-r0)if not e and None not in(d,h,r1,r0)and r1-r0>0 else None
  if e:a.append("ONE_OFF_OPERATING_GAIN_SUSPECT")
  elif g is None:b.append("MISSING_INCREMENTAL_MARGIN_INPUTS")
  elif r1>0 and g>0 and g>=d/r1+p:a.append(_a2)
  j=_ag in a and f is not None and f>=0.40 and(ar is None or _wcr(ar,f)<=0.05);return{_W:None if c is None else round(c,6),_a3:None if g is None else round(g,6),_S:a,_at:b,**({"notes":["WC_GROWTH_ABSORPTION"]}if j else{})}
class SupplyChainLeadGraph:
 def __init__(self,links,cfg=None):
  g=(cfg or load_config())["lead_graph"];self.max_boost,self.knee,self.links,self.rejected=float(g["max_confidence_boost"]),float(g["saturation_knee"]),[],[];c,e,i={},{},{}
  for ln in links:
   d,w=cp.finite_float(ln.get(_K)),cp.finite_float(ln.get(_G,1.0));f=str(ln.get("source_section")or "").upper()in{"ITEM_1A","RISK_FACTORS"}or any(m in " ".join(str(ln.get(k)or "")for k in("relation","text",_O,"notes","reason")).lower()for m in _RISK_RELS);ok=not f and d is not None and g["lead_days_min"]<=d<=g["lead_days_max"]and w is not None and 0<w<=1 and ln.get(_z)and ln.get(_y)and str(ln[_z]).upper()!=str(ln[_y]).upper();(self.links if ok else self.rejected).append({_z:str(ln.get(_z)).upper(),_y:str(ln.get(_y)).upper(),_K:d,_G:w})
  for ln in self.links:
   up=ln[_z];c[up]=c.get(up,0)+1;e.setdefault(up,[]).append(ln)
  for ln in self.links:
   ln[_G]/=max(1.0,c[ln[_z]]/3.0)
  j=lambda x:(x[_y],x[_z],x[_K]);self.links.sort(key=j);h={(x[_z],x[_y])for x in self.links};l=float(g["hop_attenuation"])
  for a in self.links:
   for b in e.get(a[_y],()):
    k=(a[_z],b[_y])
    if k not in h and k[0]!=k[1]and(w:=l*a[_G]*b[_G])>i.get(k,{_G:0.0})[_G]:
     i[k]={_z:k[0],_y:k[1],_K:a[_K]+b[_K],_G:w,"via":a[_y]}
  self.links=sorted(self.links+list(i.values()),key=j)
 def propagate(self,signals,asof,downstream_metrics=None):
  h,g=date.fromisoformat(asof),{}
  for ln in self.links:
   for e,c in signals.get(ln[_z],()):
    s,d=cp.finite_float(c),cp.parse_iso_day(e)
    if s is None or d is None or d>h or(b:=1.0-abs((h-d).days-ln[_K])/ln[_K])<=0:
     continue
    a=g.setdefault(ln[_y],{_ah:0.0,"sources":[]});a[_ah]+=ln[_G]*max(-1.0,min(1.0,s))*b;a["sources"].append(f"{ln['upstream']}{'>' + ln['via'] if 'via' in ln else ''}@{e}")
  f={str(k).upper():v for k,v in downstream_metrics.items()if isinstance(v,Mapping)}if isinstance(downstream_metrics,Mapping)else{};kn=self.knee
  for ds,a in g.items():
   x=a[_ah];lc=x if abs(x)<=kn else math.copysign(kn+(1.0-kn)*math.tanh((abs(x)-kn)/(1.0-kn)),x)
   if(dm:=f.get(ds))is not None and bullwhip_blocked(dm,dm.get(_u),_f(dm,"acc"),_f(dm,_W)):
    if lc>0:lc=0.0
    a["bullwhip_blocked"]=True;a.setdefault(_S,[]).append(_ba)
   a[_ah]=round(lc,6)
  return g
 def adjust_confidence(self,base,lead_confidence,tier1_passed):
  if not tier1_passed:return base,"TIER1_GATE_FAILED_LEAD_IGNORED"
  if lead_confidence is None:return base,"NO_LEAD_SIGNAL"
  return round(max(0.0,min(1.0,base+self.max_boost*lead_confidence)),6),"LEAD_ADJUSTED"
def evidence_scorecard(metrics,checks,forensic,lead_confidence=None):
 m,c,a=dict(metrics or{}),{},[];h,g=_f(m,_v),_f(m,_K35);c["GROWTH"]=None if h is None else round(max(0.0,min(1.0,h/0.5))*14+(6 if g is not None and h>g else 0),3)
 if h is None:a.append("DIM_GROWTH_MISSING_REVENUE_YOY")
 elif g is None:a.append("DIM_GROWTH_PARTIAL_NO_PRIOR_YOY")
 e=len(checks.get(_ad,()))+len(checks.get(_ay,()))
 if checks.get(_K14):
  c[_aD]=0.0;a.extend(f"DIM_ECONOMICS_BLOCK_{b}" for b in checks[_K14])
 elif e==0:
  c[_aD]=None;a.append("DIM_ECONOMICS_NO_INPUTS")
 else:
  c[_aD]=round(20.0*len(checks[_ad])/e,3)
 i=[f for f in forensic.get(_S,())if f!=_a2];c["CASH_QUALITY"]=None if forensic.get(_W)is None else float(max(0,20-6*len(i)-(2 if _ag in i else 0)))
 if forensic.get(_W)is None:a.append("DIM_CASH_QUALITY_MISSING_SLOAN")
 sy=_f(m,_aa);c["CAPITAL_DISCIPLINE"]=None if sy is None else(20.0 if sy<=0.02 else 12.0 if sy<=0.05 else 4.0 if sy<0.20 else 0.0)
 if sy is None:a.append("DIM_CAPITAL_MISSING_SHARES_YOY")
 lc=cp.finite_float(lead_confidence);c["LEAD_EVIDENCE"]=None if lc is None else round(max(0.0,min(1.0,lc))*20,3)
 if lc is None:a.append("DIM_LEAD_NO_SIGNAL")
 elif lc<0:a.append("DIM_LEAD_NEGATIVE_WARNING")
 d=[v for v in c.values()if v is not None];return{_bI:c,"points":round(sum(d),3),"max_available":20*len(d),"pct":round(sum(d)/(20*len(d)),6)if d else None,_aR:len(d)/5,"reasons":a}
def map_phase(card,checks,cfg=None):
 p=(cfg or load_config())[_al];a=set(checks.get(_K14,()))
 if a&{_bo,_bb}:return "BROKEN","PHASE_HARD_BLOCK"
 if _bg in a:return "CONSENSUS","PHASE_CYCLICAL_PEAK"
 if card[_aR]<float(p["min_coverage"])or card["pct"]is None:return None,"PHASE_INSUFFICIENT_EVIDENCE"
 if card["pct"]>=float(p["commercial_pct"])and(card[_bI].get("GROWTH")or 0)>=float(p["growth_dim_commercial_min"]):
  return "COMMERCIAL_VALIDATION",_bv
 return("EARLY_VALIDATION"if card["pct"]>=float(p["early_pct"])else "DISCOVERY"),_bv
def assess(symbol,sic=None,industry_text="",metrics=None,*,lead_confidence=None,cfg=None):
 c=cfg or load_config();a=classify_archetype(symbol,sic,industry_text,metrics,c);ck=archetype_checks(a[_u],metrics,c);fq=ForensicQualityEngine(c).evaluate(metrics or{});cd=evidence_scorecard(metrics,ck,fq,lead_confidence);ph,wh=map_phase(cd,ck,c);return{**a,"checks":ck,_aS:fq,"scorecard":cd,_al:ph,"phase_reason":wh}
def organic_growth_haircut(metrics,pre=None,floor=0.65):
 m=metrics or{};c,e,n,q=pre or(_f(m,_v),_f(m,_K35),_f(m,_aI),_shares_yoy(m))
 if c is None:return None,1.0,[]
 d,a,l,h=_f(m,_bH),_f(m,_bu),_f(m,_J),_f(m,_aK)
 if a is None and(gw:=_f(m,"goodwill"))is not None and(ar:=_f(m,"goodwill_prior"))is not None:
  a=gw-ar
 g=_f(m,_bl)or(l/(1.0+c)if l is not None and c>-0.9 else None if n is None else 4.0*n);ao=_f(m,"intangibles_ex_gw_delta");a=None if a is None and ao is None else max(0.0,a or 0.0)+max(0.0,ao or 0.0);w=a/g if a is not None and g is not None and g>0 else None;ai=v if(v:=_f(m,"ocf"))is not None else _c(m,"cfo",_ak);mf=m.get("ma_flag");k=bool((_h(m)|({mf.upper()if isinstance(mf,str)else _a5}if mf is True or(isinstance(mf,str)and mf.strip())else set()))&_MA_TOKENS);x=((h-c1)/aq-1.0)if h is not None and d is not None and d>-0.9 and(c1:=_f(m,_am))is not None and c1>=0 and(c0:=_f(m,"cash_prior"))is not None and c0>=0 and(aq:=h/(1.0+d)-c0)>0.1*h/(1.0+d)else None;ag=q or 0.0;y=_b(ag,0.05,0.09);s=max((l or 0.0)*0.005,(h or 0.0)*0.005)or 1e-9;z=_b(-ai,0.0,s)if ai is not None and ai<0 else 0.0;am=_b(-(_f(m,_x)or 0.0),0.0,0.05);al=_b(w,0.03,0.08)if w is not None else((_b(a/h,0.01,0.05)if h and h>0 else _b(a,0.0,s))if a is not None and a>0 else 0.0);p=max(0.35,1.35*c);af=_b(x,p,p+0.08)*max(y,_b(x,max(0.50,1.5*c)-0.05,max(0.50,1.5*c)+0.05)if a is None else 0.0)if(x is not None and c>0)else 0.0;ap=_b(d,p,p+0.08)if(d is not None and c>0)else 0.0;an=max(1.0 if k else 0.0,al,y,z,am);rd=g*c if g is not None else(v if(v:=_c(m,"rev_delta","revenue_delta"))is not None else _k(m,_ai,_aI,-1.0));aa=_b(c,1.25,1.50)*_b(a/rd,1.0,1.5)if(a is not None and a>0 and rd is not None and rd>0)else 0.0;o=_b(c,1.75,2.0)*z;r=(_b(c,0.35,0.50)*y)if k else 0.0;ah=_b(w,0.15,0.30)if w is not None else 0.0;sw=_b(ag,0.08,0.12)*_b(d,(th:=max(0.25,max(e or 0.0,0.0)+0.20)),th+0.10)if a is None and not k and d is not None and q is not None else 0.0;i=max(af,ap*an,aa,o,r,ah,sw);f,ab,j=c,1.0,[]
 if i>0.0 and not(m.get("verified_organic_split")or m.get("organic_split_verified")):
  t=_b(af,0.0,0.1);ev=1.0 if k else max(t,_b(a or 0.0,0.0,s));wi=ev*i+(1.0-ev)*sw;ak=max(0.0,(d or 0.0)-0.20)
  if not k and h and h>0 and d is not None and d>-0.9 and a is not None:
   ak=min(ak,max(0.0,a)/(h/(1.0+d)))
  ak=t*max(0.0,(x or 0.0)-0.20)+(1.0-t)*ak;ac=min(c,(1.0+c)/(1.0+0.75*max(0.0,ak,max(0.0,ag)))-1.0);f=ac if wi>=1.0 else wi*ac+(1.0-wi)*c
  ab=floor if i>=1.0 else 1.0-(1.0-floor)*i;j.append("MA_INORGANIC_DISCOUNT")
 if e is not None and e<0.0 and f>e:
  b=min(1.0,-e/0.20)/2.0;f=min(f,(1.0+max(-0.9,f))**(1.0-b)*(1.0+max(-0.9,e))**b-1.0);j.append(_aB)
 if(r1:=_f(m,_J))and(r0:=_f(m,_bl))and(r2:=_f(m,"revenue_ttm_2y_ago"))and min(r1,r0,r2)>0 and r0<0.85*r2:
  u=min(1.0,max(0.0,(1.60-r1/r2)/0.35))
  if u>0.0:
   ad,aj=(r1/r2)**0.5-1.0,f;f=u*min(f,ad)+(1.0-u)*f
   if ad<aj and _aB not in j:
    j.append(_aB)
 if e is not None and(al:=min(1.0,max(0.0,(c-2.0)/1.5))*min(1.0,max(0.0,(0.05-e)/0.15)))>0.0 and(t:=math.sqrt(max(0.0,(1.0+c)*(1.0+max(-0.9,e))))-1.0)<f-1e-12:
  f=(1.0-al)*f+al*t;j.append("MILESTONE_MIRAGE_CLAMP")
 return f,ab,j
_PRIOR_KEYS=(_bH,_bu,_aa,"ma_flag")
def _prior_organic(m,rev_prev,floor):
 """Prior-period growth through the same organic haircut when prior M&A fields exist (keys suffixed _prior), else the reported prior growth."""
 if rev_prev is None or not any(m.get(k+"_prior")is not None for k in _PRIOR_KEYS):return rev_prev
 return organic_growth_haircut({_v:rev_prev,**{k:m.get(k+"_prior")for k in _PRIOR_KEYS}},None,floor)[0]
def _g(cfg):
 if(i:=_PV5_CACHE.get(id(cfg)))is not None and i[0]is cfg:return i
 a=cfg.get(_ar)or load_config()[_ar];cw,gk,e,eb,ue,cy=a["core_weights"],a["growth_kernel"],a["dampers"],a["evidence_eb"],a["unit_econ"],a["cyclical_guard"];j=tuple((float(gk[k]["w"]),float(gk[k]["mu"]),float(gk[k]["tau"]))for k in("rev_yoy","rev_accel","margin_lift"));fl=lambda d,ks:tuple(float(d[k])for k in ks.split());b={f:(tuple((d,_V5_GET.get(d),float(mu),float(g),float(w),float(k))for d,mu,g,w,k in c),sum(float(r[3])for r in c),cfg[_N][f][_aO])for f,c in a["kernels"].items()};h=(cfg,float(a[_bC]),fl(cw,"growth unit_econ lead"),j,sum(g[0]for g in j)or 1.0,(float(e.get("organic_haircut_mult",0.65)),*fl(e,"dil_missing atm_slope dil_slope dil_tau sloan_missing sloan_slope sloan_tau wc_slope wc_tau margin_anomaly_slope_mult")),(float(eb["prior_strength"]),float(eb.get("full_tag_cap",a[_bC])),float(eb["structural_cap"]),frozenset(str(x).upper()for x in eb["full_tag_regimes"])),fl(ue,"passthrough_gm_max passthrough_tol passthrough_igm_ratio passthrough_slope coverage_min coverage_slope coverage_floor capex_heavy iroic_hurdle bloat_slope"),fl(cy,"peak_pct trough_pct inv_ref slope inv_gap_min"),b,ForensicQualityEngine(cfg),{})
 if len(_PV5_CACHE)<16:_PV5_CACHE[id(cfg)]=h
 return h
def valuation_payback_multiplier(metrics,g_org,vcfg=None):
 ev,gp,a=_f(metrics,"ev_usd"),_f(metrics,"gp_run_usd"),_f(metrics,_K35)
 if ev is None or gp is None or ev<=0 or gp<=0 or g_org is None:return 1.0,None
 v=vcfg or{**load_config()[_ar]["valuation"],_au:False};g=g_org if a is None else math.sqrt(max(0.0,1.0+g_org)*max(0.0,1.0+a))-1.0;g,c,n0,on=min(v["g_max"],max(v["g_min"],g)),ev/gp,v["n0_years"],bool(v[_au]);n=math.log1p(g*c)/math.log1p(g);b=1.0 if n<=n0 else max(v["p_floor"],math.exp(-v["kappa"]*(n-n0)/n0));p=b if on else 1.0;return p,{"ev_to_gp_run":round(c,3),"payback_years":round(n,3),"g_anchored":round(g,4),"p_val_raw":round(b,4),"p_val":round(p,4),_au:on}
def precision_score_v5(symbol,sic=None,industry_text="",metrics=None,*,lead_confidence=None,freshness=1.0,tier1_eligible=True,cfg=None):
 cfg=cfg or load_config();_,prior,(cw_g,cw_u,cw_l),((w1,mu1,t1),(w2,mu2,t2),(w3,mu3,t3)),gk_wsum,(org_mult,dil_missing,atm_slope,dil_slope,dil_tau,sloan_missing,sloan_slope,sloan_tau,wc_slope,wc_tau,ma_slope),(kappa,rho_f,rho_s,full_regimes),ue,(cy_peak,cy_trough,cy_inv,cy_slope,cy_gap),kernels,fq_engine,acache=_g(cfg);m:Mapping[str,Any]=metrics if type(metrics)is dict or isinstance(metrics,Mapping)else{};fm_raw=_f(m,_x);m,ffl=({**m,_x:None,_P:None},["CASHFLOW_FLOAT_ANOMALY"])if(fm_raw is not None and fm_raw>1.0)or((ft0:=_f(m,_P))is not None and(rt0:=_f(m,_J))is not None and 0<rt0<ft0)else(m,[]);m_ue=m;rt_v=_f(m,_J);ft_v=ft_x if(ft_x:=_f(m,_P))is not None else(fm_x*rt_v if(fm_x:=_f(m,_x))is not None and rt_v is not None else None)
 if not ffl and rt_v is not None and rt_v>0 and ft_v is not None and(ni_t:=_f(m,_aZ))is not None and(eb_t:=_c(m,_aT,_a0))is not None and(c_v:=_f(m,_am))is not None:
  liq_c=c_v+(_f(m,_a9)or 0.0);ii_t=max(0.0,_c(m,"interest_income_ttm","interest_income")or 0.0);w_liq=min(1.0,max(0.0,(liq_c/rt_v-0.50)/0.50));w_eb=min(1.0,max(0.0,(0.12-eb_t/rt_v)/0.06));iw_ex=max(0.0,min(max(ii_t,ni_t-max(eb_t,0.0),0.0),liq_c*0.06)-0.04*rt_v);cut=w_liq*w_eb*iw_ex
  if cut>0.0:
   fcf_op,of_v=ft_v-cut,_f(m,_aJ);m_ue={**m,_x:fcf_op/rt_v,_P:fcf_op,**({_aJ:of_v-cut}if of_v is not None else{})}
   if cut>=0.01*rt_v:
    ffl=[*ffl,"NON_OPERATING_INTEREST_WINDFALL"]
 try:hit=acache.get(ck:=(type(sic),sic,industry_text))
 except TypeError:hit=ck=None
 if not hit:
  cls=classify_archetype(symbol,sic,industry_text,m,cfg);hit=(cls[_u],cls[_B])
  if ck is not None and len(acache)<65536:
   acache[ck]=hit if cls[_B]in("SIC","KEYWORD")else False
 arch,cls_basis=hit;fv=(_,_,_,rev_y,ar_y,inv_y,gmc,ebit,e0,r1,r0)=_fqv(m);rev_prev,sy,gm,gp1,gp0=_f(m,_K35),_shares_yoy(m),_f(m,_E),_f(m,_aL),_f(m,"gross_profit_prior");forensic,(g_org,m_org,org_flags)=fq_engine.evaluate(m,fv),organic_growth_haircut(m,(rev_y,rev_prev,r0,sy),org_mult);gm_c,gm_b,igm=(gp1/r1,gp0/r0,((gp1-gp0)/(r1-r0)if r1>r0 else None))if gp1 is not None and gp0 is not None and r1 is not None and r0 is not None and r1>0 and r0>0 else(gm,(None if gm is None or gmc is None else gm-gmc),None);iom,acc=forensic[_a3],(None if g_org is None or(gpo:=_prior_organic(m,rev_prev,org_mult))is None else g_org-max(gpo,-0.25));lift,asinh,sqrt,exp=(iom-ebit/r1)if iom is not None and ebit is not None and r1 is not None and r1>0 else(igm-gm_c)if igm is not None else gmc,math.asinh,math.sqrt,math.exp
 if _f(m,_ao)is None and iom is not None and ebit is not None and r1 is not None and r1>0:
  m={**m,_ao:lift};m_ue={**m_ue,_ao:lift}
 g_kernel=(w1*(prior if g_org is None else 0.5*(1.0+(z:=asinh((g_org-mu1)/t1))/sqrt(1.0+z*z)))+w2*(prior if acc is None else 0.5*(1.0+(z:=asinh((acc-mu2)/t2))/sqrt(1.0+z*z)))+w3*(prior if lift is None else 0.5*(1.0+(z:=asinh((lift-mu3)/t3))/sqrt(1.0+z*z))))/gk_wsum;(rows,wsum,th),num,wp=kernels[arch],0.0,0.0
 for key,get,mu,tau,w,sgn in rows:
  v=_f(m_ue,key)if get is None else get(m_ue,th)
  if v is not None:
   z=asinh((sgn*v-sgn*mu)/tau);num+=w*(0.5*(1.0+z/sqrt(1.0+z*z)));wp+=w
 u_a=prior if cls_basis==_ac else((num+(wsum-wp)*min((num+kappa*prior)/(wp+kappa)if wp+kappa>0.0 else prior,rho_f if str(m.get(_aF)or "").upper()in full_regimes else rho_s))/wsum)if wp<wsum else(num/wp if wp>0.0 else prior);flags,lc=forensic[_S]+org_flags+ffl,None if lead_confidence is None else cp.finite_float(lead_confidence);l_tilde=0.0 if not tier1_eligible else prior if lc is None else(0.5*(1.0+(w0:=asinh(lc/0.35))/sqrt(1.0+w0*w0)))
 if tier1_eligible and lc is not None and lc>0 and bullwhip_blocked(m,arch,acc,forensic[_W]):
  l_tilde=min(l_tilde,0.5);flags.append(_ba)
 b,p_pt,p_fr,p_cy=cw_g*g_kernel+cw_u*u_a+cw_l*l_tilde,1.0,1.0,1.0;d_dil=dil_missing if sy is None else 1.0 if sy<=dil_tau else exp(-(atm_slope if(m.get("atm_overhang")or m.get("atm_sales_overhang")or bool({_bi,_bf}&_h(m))or(m.get("has_atm")and m.get(_bz)=="MATERIAL_OVERHANG"))else dil_slope)*(sy-dil_tau));sloan,ni_v,cfo_v=forensic[_W],fv[0],fv[1];sig=lambda x:0.5*(1.0+math.tanh(0.5*x));e_sl=(ni_v-cfo_v)/((a0:=_f(m,_bp)or fv[2])+sig((rev_y-0.35)/0.05)*sig((cfo_v/ni_v-0.60)/0.05)*max(0.0,(2.5+1.5*sig(((_f(m_ue,_x)or 0.0)-0.25)/0.03)if(_f(m_ue,_P)or 0.0)>0 else 2.5)*ni_v*(4.0 if m.get(_aU)=="1Q"else 1.0)-a0))if(sloan is not None and rev_y is not None and ni_v is not None and cfo_v is not None and ni_v>0)else sloan;p_sloan=sloan_missing if sloan is None else 1.0 if e_sl<=sloan_tau else exp(-sloan_slope*(e_sl-sloan_tau));dso_adj=(lambda g,dso:g if g is None or dso is None else(w:=min(1.0,max(0.0,(75.0-dso)/20.0)))*min(g,max(0.0,(dso-35.0)/55.0))+(1.0-w)*g)(_wcr(ar_y,rev_y),_f(m,"dso_days"))or 0.0;inv_adj=(inv_gap(m,inv_y,rev_y)or 0.0)*(1.0-min(1.0,max(0.0,acc or 0.0)/0.05)*max(min(0.65,4.0*max(0.0,-0.02-sloan)),0.65*sig((g_org-0.35)/0.05)*sig((0.03-sloan)/0.015)if g_org is not None else 0.0)if arch==_K18 and cls_basis!=_ac and sloan is not None else 1.0);g_wc=max(0.0,dso_adj,inv_adj);p_wc=exp(-wc_slope*(max(0.0,g_wc-wc_tau)+((ma_slope-1.0)*max(0.0,g_wc-fq_engine._t[1])if _by in forensic[_S]else 0.0)));f_fresh=1.0 if freshness==1.0 else max(0.0,min(1.0,1.0 if(f_raw:=cp.finite_float(freshness))is None else f_raw));pt_gm_max,pt_tol,pt_ratio,pt_slope,cov_min,cov_slope,cov_floor,capex_heavy,hurdle,bloat_slope=ue
 if gm_b is not None and gm_c is not None and(pt:=gm_b-gm_c-pt_tol)>0.0 and(gm_c<pt_gm_max or(igm is not None and igm<pt_ratio*gm_b)):
  p_pt=exp(-pt_slope*pt);flags.append("LOW_MARGIN_PASSTHROUGH_DRAG")
 if(fcf_ue:=_f(m_ue,_x))is not None and(fcf_ue>0.0 or(_f(m,_x)or 0.0)>0.0)and(sbc:=_l(m_ue))is not None and sbc>0.0 and fcf_ue<=sbc:
  flags.append("SBC_MASKED_FCF")
 td_opt,st_opt,lt_opt=_f(m,"total_debt"),_f(m,_bs),_f(m,_bw);td,has_debt_data=(td_opt if td_opt is not None else(st_opt or 0.0)+(lt_opt or 0.0)),(td_opt is not None or st_opt is not None or lt_opt is not None);ie,cov_v,cfo_t,ebitda_t,liq=abs(_f(m,"interest_expense")or 0.0),_f(m,"interest_coverage"),_f(m,_ak),_f(m,"ebitda_ttm"),(None if(c:=_f(m,_am))is None else c+(_f(m,_a9)or 0.0));ebit_a=v if(v:=_c(m,_aT,_a0))is not None else None if ebit is None else 4.0*ebit
 if ebit_a is not None and(arch!=_I or(td>0.0 and ie>0.0 and not(has_debt_data and liq is not None and liq>=td)))and(ie>0.0 or td>0.0 or cov_v is not None):
  cash_earn=max(ebitda_t or 0.0,cfo_t or 0.0,0.0);net_cash_ok=has_debt_data and liq is not None and liq>=td;lev_ok=(liq is None or(not has_debt_data and liq<2.0*ie)or(has_debt_data and td-liq>1.5*cash_earn))and(cfo_t is None or ie<=0.0 or cfo_t<2.0*ie);cov=max((x for x in(cov_v if cov_v is not None else ebit_a/ie if ie>0.0 else None,*(v/ie for v in(ebitda_t,cfo_t)if v is not None and ie>0.0))if x is not None),default=None);cg=1.0 if net_cash_ok or not lev_ok else max(cov_floor,exp(-cov_slope*max(0.0,cov_min-max(0.0,cov))))if cov is not None else max(cov_floor,exp(-cov_slope*cov_min))if(min(ebit_a,ebit_a if ebit is None else ebit)<=0.0 and(cfo_t or 0.0)<=0.0 and(ebitda_t or 0.0)<=0.0 and not(liq is not None and liq>(st_opt or 0.0)and liq>=-2.0*(cfo_t or 0.0)))else 1.0
  if has_debt_data and not net_cash_ok and liq is not None and td-liq>3.5*cash_earn:
   cg=min(cg,cov_floor if cash_earn<=0.0 else max(cov_floor,exp(-cov_slope*((td-liq)/cash_earn-3.5))))
  p_fr=cg
  if cg<1.0:flags.append("INTEREST_COVERAGE_DISTRESS")
 if arch!=_I and(cx:=_f(m,_ap))is not None and cx>capex_heavy>0:
  inc_roc=((ebit-e0)/(cx*r1))if ebit is not None and e0 is not None and r1 is not None and r1>0 else None;iv_roc=ebit_a/ic if ebit_a is not None and(ic:=_f(m,_br))is not None and ic>0 else(0.0 if ebit_a is not None and ebit_a<=0 else None);roc=iv_roc if inc_roc is None else inc_roc if iv_roc is None or ebit_a>0 else min(inc_roc,iv_roc)
  if roc is not None and(xg:=min(1.0,max(0.0,1.0-roc/hurdle)))>0.0:
   p_fr*=exp(-bloat_slope*xg*min(1.0,(cx-capex_heavy)/0.10));flags.append("CAPEX_BLOAT_LOW_IROIC")
 if arch!=_I and(fm:=_f(m_ue,_x))is not None and fm<-0.15:
  p_fr*=exp(-1.5*(-0.15-fm));flags.append("FCF_BURN_DAMPER")
 if m.get(_aP)and(pct:=_V5_GET[_ab](m,th))is not None:
  if arch in(_K18,_V)and pct>cy_peak and inv_y is not None and rev_y is not None and(ig:=(inv_y-rev_y)if arch==_V else inv_gap(m,inv_y,rev_y))>cy_gap and(ex:=_b(acc,0.05,0.10)*_b(-sloan,0.0,0.02)if arch==_K18 and cls_basis!=_ac and acc is not None and sloan is not None else 0.0)<1.0:
   p_cy=exp(-cy_slope*(1.0-ex)*(pct-cy_peak)/(1.0-cy_peak)*min(1.0,(ig-cy_gap)/(cy_inv-cy_gap)));flags.append("CYCLICAL_PEAK_INVENTORY_TRAP")
  elif arch==_V and pct>cy_peak and(inv_y is None or rev_y is None):
   p_cy=min(p_cy,exp(-0.5*cy_slope*(pct-cy_peak)/(1.0-cy_peak)));flags.append("CYCLICAL_PEAK_MARGIN_HIGH")
  elif pct<=cy_trough and(gmc or 0.0)>0.0:
   flags.append(_a4)
 vcfg=cfg.get(_ar,{}).get("valuation")or{};p_val,val_meta=valuation_payback_multiplier(m,g_org,vcfg)
 if vcfg.get(_au)and d_dil>=1.0 and not m.get("has_atm")and sy is not None and sy<-vcfg["buyback_min_shrink"]:
  ofcf=v if(v:=_f(m_ue,_aJ))is not None else(_k(m_ue,_P,_aV,-1.0)if _f(m_ue,_aV)is not None or str(m_ue.get(_aF)or "").upper()in("",_aY)else float(vcfg.get("nonsec_fcf_haircut",0.70))*(_f(m_ue,_P)or 0.0))
  if(ofcf or 0)>0 and(bb:=_f(m,"buyback_ttm"))is not None and 0<=bb<=ofcf:
   d_dil=1.0+min(vcfg["buyback_max"],vcfg["buyback_slope"]*-sy)
 if _ag in flags and e_sl<=sloan_tau:
  flags[flags.index(_ag)]="SLOAN_ROA_SPARED"
 sc=min(99.999999,round(100.0*b*f_fresh*d_dil*p_sloan*p_wc*m_org*p_pt*p_fr*p_cy*p_val,6));return{_A:str(symbol or "").upper(),_u:arch,"score":sc,"base":round(b,6),"archetype_basis":cls_basis,_aR:0.0 if cls_basis==_ac else round(wp/wsum,6)if wp<wsum else float(wsum>0.0),"kernels":{"growth":round(g_kernel,6),"unit_econ":round(u_a,6),"lead":round(l_tilde,6)},"dampers":{"dilution":d_dil if d_dil==1.0 else round(d_dil,6),"sloan":p_sloan if p_sloan==1.0 else round(p_sloan,6),"wc":p_wc if p_wc==1.0 else round(p_wc,6),"organic":m_org if m_org in(1.0,org_mult)else round(m_org,6),"freshness":f_fresh if f_fresh==1.0 else round(f_fresh,6),"passthrough":p_pt if p_pt==1.0 else round(p_pt,6),"fragility":p_fr if p_fr==1.0 else round(p_fr,6),"cycle":p_cy if p_cy==1.0 else round(p_cy,6)},_aS:forensic,_S:flags,**({"valuation_asymmetry":val_meta}if val_meta else{})}
CONFIDENCE6_AXES=("factual_evidence_confidence","dependency_confidence","company_capture_confidence","source_view_freshness","timing_confidence","identity_confidence")
SOURCE_VIEW_STATES=(_aX,"AGING","STALE","SUPERSEDED","REVERSED","ARCHIVE_ONLY")
ORD_NOW_NONE,ORD_EST_NONE=["未揭露（無可靠公開訂單數字）",_bE],["無可靠公開預估",_bE]
_a=lambda row,key:row.get(key)if row.get(key)is not None or not isinstance(a:=row.get(_aj),Mapping)else a.get(key)
def confidence6(row):
 c=str(_a(row,_aF)or "").upper();l,i=row.get("cik"),str(row.get(_A)or "")
 if not c and isinstance(l,int)and not isinstance(l,bool)and l>0 and "."not in i:c=_aY
 elif not c and "."in i and(row.get("market")or row.get("exchange")or row.get(_aH)or row.get(_u)):c=_be
 s=str(row.get(_B)or "").upper();st=_a(row,"stale")is True;n=_T if(st or "PROXY"in s)else _af if c==_aY else _R if(c or(isinstance(row.get(_aH),Mapping)and bool(row.get(_aH))))else _T;e,q=str(row.get("layer_evidence")or "").upper(),cp.finite_float(row.get(_ah));h=(_af if q is not None and q>0 else _R)if e=="SUBINDUSTRY_MAPPED"else(_T if e else _av);o,gm=str(row.get(_bz)or _az).upper(),_f(row,_E)
 if gm is None and isinstance(row.get(_aj),Mapping):gm=_f(row[_aj],_E)
 if gm is None and isinstance(dr:=row.get(_aM),Mapping)and isinstance(r:=dr.get(_aj),Mapping)and(gp:=cp.pos_float(r.get(_aL)))and(rv:=cp.pos_float(r.get(_ai)))and 0<gp/rv<0.985:gm=gp/rv
 b=_T if o!=_az else(_R if(_h(row)&{"EQUITY_CAPTURE_OVERHANG",_bi,_bf}or gm is None or gm<0.40)else _af);d=str(row.get(_bG)or row.get("lifecycle")or "").upper();t=cp.parse_iso_day(str(row.get("as_of")or row.get("asof")or "")[:10])or date.today();qd=cp.parse_iso_day(str(_a(row,"quarter")or _a(row,"quarter_end")or _a(row,"period_end")or _a(row,"filed")or "")[:10]);ra=(t-qd).days if qd is not None else None;age=0 if ra is not None and-7<=ra<0 else ra
 g=d if d in SOURCE_VIEW_STATES else("STALE"if st else(_aX if 0<=age<=135 else "AGING"if 0<=age<=270 else "STALE"if age>270 else _az)if age is not None else(_aX if c and _a(row,"stale")is False else("AGING"if c else _az)))
 j=row[_aM].get(_al)if isinstance(row.get(_aM),Mapping)else None;a=j if isinstance(j,Mapping)else{};m=str(row.get(_al)or row.get(_bt)or a.get(_bt)or a.get(_al)or "").upper();p=row.get(_bx)or a.get(_bx)
 if not m:
  f=_av if st else((_af if 0<=age<=135 else _R if 0<=age<=270 else _T if age>270 else _av)if age is not None else(_R if c else _av))
 elif "BROKEN"in m:f=_T
 else:
  rd=cp.parse_iso_day(str(p or "")[:10]);f=_af if rd is not None and rd>=t else _R
 k=_af if isinstance(l,int)and not isinstance(l,bool)and l>0 else(_R if "."in i and(row.get("exchange")or row.get("market")or c==_be)else _T);return dict(zip(CONFIDENCE6_AXES,(n,h,b,g,f,k)))
def _d(amount,currency):
 b=str(currency or "USD").upper();a="$"if b=="USD"else f"{b} ";return f"{a}{amount / 1e9:.1f}B"if amount>=1e9 else f"{a}{amount / 1e6:.1f}M"
_zp=lambda x:"0%"if round(x*100)==0 else f"{x * 100:+.0f}%"
def order_claims(row):
 a=row.get("orders")if isinstance(row.get("orders"),Mapping)else{};e=cp.finite_float(a.get("amount"));i=cp.finite_float(a.get("yoy")if a.get("yoy")is not None else _a(row,_L));g=""if i is None else f"（YoY {_zp(i)}）";c=row.get(_aE)if isinstance(row.get(_aE),Mapping)else{};b=cp.finite_float(c.get("amount"))
 if str(a.get("kind")or "").upper()=="NOT_DISCLOSED"or _a(row,"stale")is True or "PROXY"in str(row.get(_B)or "").upper():
  h=list(ORD_NOW_NONE)
 elif e is not None and e>0:
  j="RPO"if str(a.get("kind")or "RPO").upper()=="RPO"else "在手訂單";h=[f"{j} {_d(e, a.get('currency'))}{g}",_aQ]
 elif b is not None and b>0:
  h=[f"預收/遞延 {_d(b, c.get('currency'))}",_aQ]
 elif i is not None:
  h=[f"RPO 年增 {_zp(i)}",_aQ]
 else:
  h=list(ORD_NOW_NONE)
 f=row.get("consensus")if isinstance(row.get("consensus"),Mapping)else{};d=cp.finite_float(f.get("revenue_growth"));k=[f"分析師共識營收 {_zp(d)}（推論，非已簽約訂單）","INFERENCE"]if d is not None and-1.0<d<10.0 else list(ORD_EST_NONE);return{"ord_now":h,"ord_est":k}
def serenity_evidence(row):
 b=confidence6(row);c:dict[str,Any]={**order_claims(row),"c6":[b[a]for a in CONFIDENCE6_AXES]};d=str(row.get(_bG)or row.get("lifecycle")or "").upper()
 if d in SOURCE_VIEW_STATES:
  c["sv"]=d
 return c
