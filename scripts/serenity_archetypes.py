#!/usr/bin/env python3
from __future__ import annotations
_K0,_K1,_K2,_K3,_K4,_K5,_K6,_K7,_K8,_K9,_K10,_K11,_K12,_K13,_K14,_K15,_K16,_K17,_K18,_K19,_K20,_K21,_K22,_K23,_K24,_K25,_K26,_K27,_K28,_K29,_K30,_K31,_K32,_K33,_K34,_K35,_K36,_K37,_K38,_K39,_K40,_K41,_K42,_K43,_K44,_K45='archetype','revenue_yoy','fcf_margin','symbol','basis','upstream','downstream','gross_margin','weight','FINANCIAL_EXCHANGE_INFRA','rpo_yoy','lead_days','inventory_yoy','evidence','blocks','revenue_ttm','archetypes','fcf_ttm','HARDWARE_SUPPLY_BOTTLENECK','ENERGY_COMMODITY_CYCLICAL','_gm_pct','shares_yoy','revenue','DEFAULT','sloan_accrual','SLOAN_ACCRUAL_HIGH','lead_confidence','SOFTWARE_CLOUD_NETWORK','net_income','total_assets','gross_margin_change','revenue_prior','capex_to_revenue','operating_leverage','prepayment_yoy','revenue_yoy_prev','precision_v5','BIOTECH_PHARMA_MEDTECH','sbc_to_revenue','ARCHETYPE_ECONOMICS','BASE_EFFECT_2Y_STACK','contract_liability','disclosure_regime','incremental_operating_margin','INCREMENTAL_MARGIN_INFLECTION','CYCLICAL_INFLECTION_BOTTOM'
import sys as _sys_p,pathlib as _pl_p;_sd_p=str(_pl_p.Path(__file__).resolve().parent);_sd_p in _sys_p.path or _sys_p.path.insert(0,_sd_p);import json,math,re
from datetime import date
from functools import lru_cache
from pathlib import Path
from typing import Any,Mapping
import core_primitives as cp
CONFIG=Path(__file__).resolve().parent.parent/"config"/"serenity-industry-archetypes-v1.json"
ARCHETYPES=(_K18,_K27,_K37,_K19,_K9,"CONSUMER_BRAND_PLATFORM")
RULES:dict[str,tuple[tuple[str,Any,str,str|None],...]]={_K18:(("GM_EXPANDING",_K30,">=","gm_expand_min"),("RPO_PREPAYMENT_RISING",(_K10,_K34),">=","rpo_yoy_min"),("INVENTORY_ALIGNED","_inv_gap","<=","working_capital_gap_max"),("RECEIVABLES_ALIGNED","_ar_gap","<=","working_capital_gap_max"),("CAPEX_EXPANSION",_K32,">=","capex_to_revenue_min")),_K27:(("RULE_OF_40","_rule40",">=","rule_of_40_min"),("GM_SOFTWARE_GRADE",_K7,">=","gross_margin_min"),("RPO_GROWTH",(_K10,"crpo_yoy"),">=","rpo_yoy_min"),("SBC_CONTROLLED",_K38,"<=","sbc_to_revenue_max")),_K37:(("CASH_RUNWAY_OK","_runway",">=","min_runway_quarters"),("COMMERCIAL_RAMP",("revenue_qoq_step",_K1),">=","commercial_step_change_min"),("REGULATORY_CATALYST","catalyst","true",None),("DILUTION_CONTROLLED",_K21,"<","toxic_dilution_yoy_max")),_K19:(("SUPPLY_CAPEX_DISCIPLINE","capex_yoy","<=","capex_growth_max"),("GM_BELOW_PEAK_PERCENTILE",_K20,"<","peak_gm_percentile")),_K9:(("ROE_ROTCE_STRONG","_roe",">=","roe_min"),("NET_REVENUE_GROWTH",("net_revenue_yoy",_K1),">=","net_revenue_yoy_min"),("OPERATING_LEVERAGE",_K33,">=","operating_leverage_min"),("CAPITAL_RATIO_OK","capital_ratio",">=","capital_ratio_min")),"CONSUMER_BRAND_PLATFORM":(("GM_PRICING_POWER",_K7,">=","gm_pricing_min"),("INVENTORY_TURNS_OK","inventory_turns",">=","inventory_turns_min"),("CASH_CONVERSION","_cfo_ni",">=","cfo_to_ni_min"),("ROIC_STRONG","roic",">=","roic_min"),("NET_BUYBACK","net_buyback_yield",">=","net_buyback_yield_min"))}
_OPS,_RISK_RELS,_PV5_CACHE,_MA_TOKENS,_FQ_KEYS={">=":lambda v,t:v>=t,"<=":lambda v,t:v<=t,"<":lambda v,t:v<t},("depend on","reliance on","sole source"),{},frozenset({"ACQUISITION_UNQUANTIFIED","S4","S-4","8K_201","2.01"}),(_K28,"cfo",_K29,_K1,"ar_yoy",_K12,_K30,"ebit","ebit_prior",_K22,_K31)
_MAT={"ar_yoy":"accounts_receivable",_K12:"inventory"}
_b=lambda x,lo,hi:min(1.0,max(0.0,(x-lo)/(hi-lo)))
@lru_cache(maxsize=4)
def load_config(path=CONFIG):
 a=cp.read_json(Path(path),max_bytes=1_000_000,strict_dup=True);cp.req(set(a.get(_K16)or{})==set(ARCHETYPES)and a.get("default_archetype")in ARCHETYPES,"ARCHETYPE_CONFIG_INVALID");return a
_f=lambda m,key:(v if math.isfinite(v)else None)if(tv:=type(v:=m.get(key)))is float else float(v)if tv is int else None if v is None else cp.finite_float(v)
@lru_cache(maxsize=64)
def _compiled_kw_pairs(keywords):
 return tuple((k,re.compile(rf"(?<![a-z]){re.escape(k)}(?![a-z])")if k.isascii()else None)for k in keywords)
_e=lru_cache(maxsize=1<<16)(lambda text,kws:(lambda t:tuple(k for k,a in _compiled_kw_pairs(kws)if(a.search(t)is not None if a is not None else k in t)))(text.lower()))
_kw_hits=lambda text,keywords:list(_e(text,tuple(keywords)))
_i=lambda sic:""if isinstance(sic,bool)or not isinstance(sic,(int,str))else(f"{sic:04d}"if sic>0 else "")if isinstance(sic,int)else(s if(s:=sic.strip()).isascii()and s.isdigit()else "")
def _fin_shape(m,cfg):
 """CE-V14-34: no gross-profit/cost line plus a valid pre-tax or operating margin, on a financial sector tag or a zero inventory/COGS chart."""
 if _f(m,_K7)is not None or m.get("has_cost")is True:return False
 r=_f(m,_K15)or _f(m,_K22);g=next((v for k in("pretax_margin","operating_margin")if(v:=_f(m,k))is not None),None)
 if g is None and r and r>0:g=next((v/r for k in("pretax_ttm","oi_ttm","ebit_ttm")if(v:=_f(m,k))is not None),None)
 if g is None or not-1.0<=g<=1.0:return False
 return bool(_kw_hits(" ".join(str(m.get(k)or "")for k in("sector","industry","sic_description")),cfg[_K16][_K9]["keywords"]))or(not _f(m,"inventory")and m.get(_K12)is None and not _f(m,"cost_of_revenue"))
def classify_archetype(symbol,sic=None,industry_text="",metrics=None,cfg=None):
 cfg,e,b=cfg or load_config(),str(symbol or "").upper(),_i(sic)
 for n in(4,3,2):
  if len(b)>=n and(f:=cfg["sic_prefix"].get(b[:n])):
   return{_K3:e,_K0:f,_K4:"SIC",_K13:[f"SIC_{b[:n]}"]}
 if str(industry_text or "").strip():
  c={a:_kw_hits(str(industry_text),cfg[_K16][a]["keywords"])for a in ARCHETYPES};d=max(ARCHETYPES,key=lambda a:(len(c[a]),-ARCHETYPES.index(a)))
  if c[d]:
   return{_K3:e,_K0:d,_K4:"KEYWORD",_K13:c[d][:3]}
 m=metrics or{}
 if(gm:=_f(m,_K7))is not None and cfg[_K16][_K27]["thresholds"]["gross_margin_min"]<=gm<0.985 and(_f(m,_K32)or 0.0)<0.08 and m.get(_K12)is None:
  return{_K3:e,_K0:_K27,_K4:"METRIC_SHAPE",_K13:["GROSS_MARGIN_SOFTWARE_GRADE"]}
 if _fin_shape(m,cfg):
  return{_K3:e,_K0:_K9,_K4:"METRIC_SHAPE",_K13:["NO_COST_LINE_FINANCIAL_SHAPE"]}
 return{_K3:e,_K0:cfg["default_archetype"],_K4:_K23,_K13:["ARCHETYPE_DEFAULT_NO_EVIDENCE"]}
def disambiguate_archetype(symbol,sic=None,industry_text="",metrics=None,*,root=None,cfg=None):
 cfg=cfg or load_config();cls=classify_archetype(symbol,sic,industry_text,metrics,cfg)
 if cls[_K4]!=_K23 or(not str(industry_text or"").strip()and not metrics):return cls
 m=metrics or{};st={_K3:cls[_K3],"sic":sic,"industry_text":str(industry_text or"")[:160],"metrics":{k:_f(m,k)for k in(_K7,_K32,_K1,_K2,_K12,_K10)if _f(m,k)is not None}}
 cr={a:str((cfg[_K16].get(a)or{}).get("label_zh")or a)for a in ARCHETYPES}
 r=cp.system_one_decide(st,{_K0:{"type":"choice","question":"Select the most accurate Serenity economic archetype for this issuer.","criteria":cr}},root=root,fallback={_K0:{"type":"choice","choice":cls[_K0],"probabilities":{a:1.0 if a==cls[_K0]else 0.0 for a in ARCHETYPES},"confidence":0.0}})
 ans=(r.get("answers")or{}).get(_K0)or{};ch=ans.get("choice")
 if r.get("status")=="OK"and ch in ARCHETYPES and(cp.finite_float(ans.get("confidence"))or 0.0)>=0.60:
  return{_K3:cls[_K3],_K0:ch,_K4:"SYSTEM_ONE",_K13:[f"S1_{r.get('engine','LOCAL')}"]}
 return cls
_wcr=lambda x,r:None if x is None or r is None else((1.0+x)/(1.0+r)-1.0 if r>0 else x-r)
def g_backed(m,g):
 """Theorem 62: demand growth backed by contract liabilities, prepayments or RPO (>=5% of TTM revenue or aligned RPO, with positive CFO); equals g when unbacked."""
 r,cl=_f(m,_K15),next((v for k in("contract_liabilities","customer_prepayments",_K41,"prepayments")if(v:=_f(m,k))is not None),None)
 if g is None or(_f(m,"cfo_ttm")or 0.0)<=0.0 or not((cl is not None and r and r>0 and cl/r>=0.05)or _f(m,_K10)is not None):return g
 return max(g,min(g+0.60,0.5*g+0.5*max(v if v is not None else-math.inf for v in(_f(m,_K10),_f(m,_K34)))))
def inv_gap(m,x,g):
 """Inventory-vs-demand gap: _wcr evaluated at g_backed(m, g), C0-continuous at 0 and non-increasing in demand backing."""
 return None if x is None or g is None else _wcr(x,g_backed(m,g))
bullwhip_blocked=lambda m,arch=None,acc=None,sloan=None:(g:=inv_gap(m,_f(m,_K12),_f(m,_K1)))is not None and g>0.20 and not(arch==_K18 and acc is not None and acc>0 and sloan is not None and sloan<=-0.02)
_c=lambda m,a,b:v if(v:=_f(m,a))is not None else _f(m,b)
_k=lambda m,a,b,sg:None if(x:=_f(m,a))is None or(y:=_f(m,b))is None else x+sg*y
_l=lambda m,th=None:v if(v:=_f(m,_K38))is not None else next((s/r for a,b in(("sbc_ttm",_K15),("sbc",_K22))if(s:=_f(m,a))is not None and(r:=_f(m,b))and r>0),None)
_shares_yoy=lambda m:sy if(sy:=_f(m,_K21))is not None else(None if(a:=_f(m,"net_share_change_yoy_pct"))is None else a/100.0)
_h=lambda m:{str(x).upper()for x in fl}if(fl:=m.get("flags"))and isinstance(fl,(list,tuple,set,frozenset))else set()
_DERIVED:dict[str,Any]={"_inv_gap":lambda m,th:inv_gap(m,_f(m,_K12),_f(m,_K1)),"_ar_gap":lambda m,th:_wcr(_f(m,"ar_yoy"),_f(m,_K1)),"_rule40":lambda m,th:_k(m,_K1,_K2,1.0),"_runway":lambda m,th:r if(r:=_f(m,"runway_quarters"))is not None or(a:=_f(m,"cfo_ttm"))is None else 99.0 if a>=0 else(c/(abs(a)/4.0)if(c:=_f(m,"cash"))is not None and c>=0 else None),_K20:lambda m,th:sum(h<=gm for h in a)/len(a)if(gm:=_f(m,_K7))is not None and len(a:=[x for x in(cp.finite_float(v)for v in(m.get("gm_history")if isinstance(m.get("gm_history"),(list,tuple))else()))if x is not None])>=int(th.get("min_gm_history",3))else None,"_roe":lambda m,th:v if(v:=_c(m,"roe","rotce"))is not None else None if(n:=v if(v:=_f(m,"ni_ttm"))is not None else(_f(m,_K28)or 0.0)*(4.0 if m.get("ni_basis")=="1Q"else 1.0)or None)is None else n/e if(ic:=_f(m,"invested_capital"))is not None and(e:=ic+(_f(m,"cash")or 0.0)-(_f(m,"short_term_debt")or 0.0)-(_f(m,"long_term_debt")or 0.0))>0 else 2.5*n/ta if(ta:=_f(m,_K29))else None,"_cfo_ni":lambda m,th:v if(v:=_f(m,"cfo_to_ni"))is not None else next((c/n for a,b in(("cfo_ttm","ni_ttm"),("cfo",_K28))if(c:=_f(m,a))is not None and(n:=_f(m,b))is not None and n>0),None)}
_V5_GET:dict[str,Any]={**_DERIVED,"rpo_or_prepayment_yoy":lambda m,th:_c(m,_K10,_K34),"rpo_or_crpo_yoy":lambda m,th:v if(v:=_c(m,_K10,"crpo_yoy"))is not None else _f(m,_K34),"ramp_growth":lambda m,th:_c(m,"revenue_qoq_step",_K1),_K21:lambda m,th:_shares_yoy(m),_K38:_l,"_net_buyback_spread":lambda m,th:(lambda by,sy:None if by is None and sy is None else(by or 0.0)-(sy or 0.0))(_f(m,"net_buyback_yield"),_shares_yoy(m)),"_rule40_sbc":lambda m,th:None if(a:=_k(m,_K1,_K2,1.0))is None else a-(s if(s:=_l(m))is not None else float(th.get("sbc_prior",0.15)))}
_fqv=lambda m:tuple(None if(y:=_f(m,k))is None or(b:=_MAT.get(k))and(v:=_f(m,b))is not None and(r:=_f(m,_K15))and r>0 and v<0.03*r else y for k in _FQ_KEYS)
_j=lambda m,th:{k:g(m,th)for k,g in _DERIVED.items()}
def archetype_checks(archetype,metrics,cfg=None):
 cfg=cfg or load_config();m=dict(metrics or{});th=cfg[_K16][archetype]["thresholds"];d=_j(m,th);a:dict[str,list[str]]={"passed":[],"failed":[],"missing":[],_K14:[],"bypassed":[]}
 for c,e,op,g in RULES[archetype]:
  b=e if isinstance(e,tuple)else(e,)
  if op=="true":
   if m.get(b[0])is None:a["missing"].append(f"MISSING_{b[0].upper()}")
   else:
    ok=m.get(b[0])is True;a["passed"if ok else "failed"].append(c if ok else f"NOT_{c}")
  else:
   f=next((v for k in b if(v:=d[k]if k.startswith("_")else _f(m,k))is not None),None)
   if f is None:a["missing"].append(f"MISSING_{b[0].strip('_').upper()}")
   else:
    ok=_OPS[op](f,float(th[g]));a["passed"if ok else "failed"].append(c if ok else f"NOT_{c}")
 if archetype==_K37:
  if d["_runway"]is not None and d["_runway"]<float(th["min_runway_quarters"]):a[_K14].append("RUNWAY_BELOW_MIN")
  if m.get("toxic_financing")is True or((sy:=_f(m,_K21))is not None and sy>=float(th["toxic_dilution_yoy_max"])):a[_K14].append("TOXIC_DILUTION_BLOCK")
 elif archetype==_K19 and d[_K20]is not None:
  if d[_K20]>=float(th["peak_gm_percentile"]):a[_K14].append("CYCLICAL_PEAK_TRAP")
  elif d[_K20]<=float(th["trough_gm_percentile"])and(_f(m,_K30)or 0.0)>0:a["passed"].append(_K45)
 elif archetype==_K9:
  a["bypassed"].append("GROSS_MARGIN_NOT_APPLICABLE")
 return a
class ForensicQualityEngine:
 def __init__(self,cfg=None):
  self.th=(cfg or load_config())["forensic"];self._t=tuple(float(self.th[k])for k in("sloan_accrual_max","divergence_gap","margin_anomaly_gm_jump","incremental_margin_lift"))
 def evaluate(self,m,fv=None):
  n,w,q,p=self._t;a,b=[],[];ni,s,l,f,ar,t,u,d,h,r1,r0=fv or _fqv(m);c=(ni-s)*(4.0 if m.get("ni_basis")=="1Q"else 1.0)/i if ni is not None and s is not None and(i:=_f(m,"total_assets_avg")or l)and i>0 else None
  if c is None:b.append("MISSING_SLOAN_INPUTS")
  elif c>n:a.append(_K25)
  for v,r,o,gp in((ar,"AR_DIVERGENCE","MISSING_AR_YOY",_wcr),(t,"INVENTORY_DIVERGENCE","MISSING_INVENTORY_YOY",lambda x,y:inv_gap(m,x,y))):
   if v is None or f is None:b.append(o)
   elif gp(v,f)>w:a.append(r)
  if("AR_DIVERGENCE"in a or "INVENTORY_DIVERGENCE"in a)and(u or 0.0)>=q:
   a.append("MARGIN_ANOMALY")
  e=d is not None and(gp:=_f(m,"gross_profit"))is not None and gp>0 and d>gp*float(self.th.get("ebit_above_gp_max",1.02));g=(d-h)/(r1-r0)if not e and None not in(d,h,r1,r0)and r1-r0>0 else None
  if e:a.append("ONE_OFF_OPERATING_GAIN_SUSPECT")
  elif g is None:b.append("MISSING_INCREMENTAL_MARGIN_INPUTS")
  elif r1>0 and g>0 and g>=d/r1+p:a.append(_K44)
  j=_K25 in a and f is not None and f>=0.40 and(ar is None or _wcr(ar,f)<=0.05);return{_K24:None if c is None else round(c,6),_K43:None if g is None else round(g,6),"flags":a,"missing":b,**({"notes":["WC_GROWTH_ABSORPTION"]}if j else{})}
class SupplyChainLeadGraph:
 def __init__(self,links,cfg=None):
  g=(cfg or load_config())["lead_graph"];self.max_boost,self.knee,self.links,self.rejected=float(g["max_confidence_boost"]),float(g["saturation_knee"]),[],[];c,e,i={},{},{}
  for ln in links:
   d,w=cp.finite_float(ln.get(_K11)),cp.finite_float(ln.get(_K8,1.0));f=str(ln.get("source_section")or "").upper()in{"ITEM_1A","RISK_FACTORS"}or any(m in " ".join(str(ln.get(k)or "")for k in("relation","text",_K13,"notes","reason")).lower()for m in _RISK_RELS);ok=not f and d is not None and g["lead_days_min"]<=d<=g["lead_days_max"]and w is not None and 0<w<=1 and ln.get(_K5)and ln.get(_K6)and str(ln[_K5]).upper()!=str(ln[_K6]).upper();(self.links if ok else self.rejected).append({_K5:str(ln.get(_K5)).upper(),_K6:str(ln.get(_K6)).upper(),_K11:d,_K8:w})
  for ln in self.links:
   up=ln[_K5];c[up]=c.get(up,0)+1;e.setdefault(up,[]).append(ln)
  for ln in self.links:
   ln[_K8]/=max(1.0,c[ln[_K5]]/3.0)
  j=lambda x:(x[_K6],x[_K5],x[_K11]);self.links.sort(key=j);h={(x[_K5],x[_K6])for x in self.links};l=float(g["hop_attenuation"])
  for a in self.links:
   for b in e.get(a[_K6],()):
    k=(a[_K5],b[_K6])
    if k not in h and k[0]!=k[1]and(w:=l*a[_K8]*b[_K8])>i.get(k,{_K8:0.0})[_K8]:
     i[k]={_K5:k[0],_K6:k[1],_K11:a[_K11]+b[_K11],_K8:w,"via":a[_K6]}
  self.links=sorted(self.links+list(i.values()),key=j)
 def propagate(self,signals,asof,downstream_metrics=None):
  h,g=date.fromisoformat(asof),{}
  for ln in self.links:
   for e,c in signals.get(ln[_K5],()):
    s,d=cp.finite_float(c),cp.parse_iso_day(e)
    if s is None or d is None or d>h or(b:=1.0-abs((h-d).days-ln[_K11])/ln[_K11])<=0:
     continue
    a=g.setdefault(ln[_K6],{_K26:0.0,"sources":[]});a[_K26]+=ln[_K8]*max(-1.0,min(1.0,s))*b;a["sources"].append(f"{ln['upstream']}{'>' + ln['via'] if 'via' in ln else ''}@{e}")
  f={str(k).upper():v for k,v in downstream_metrics.items()if isinstance(v,Mapping)}if isinstance(downstream_metrics,Mapping)else{};kn=self.knee
  for ds,a in g.items():
   x=a[_K26];lc=x if abs(x)<=kn else math.copysign(kn+(1.0-kn)*math.tanh((abs(x)-kn)/(1.0-kn)),x)
   if(dm:=f.get(ds))is not None and bullwhip_blocked(dm,dm.get(_K0),_f(dm,"acc"),_f(dm,_K24)):
    if lc>0:lc=0.0
    a["bullwhip_blocked"]=True;a.setdefault("flags",[]).append("LEAD_BULLWHIP_BLOCKED")
   a[_K26]=round(lc,6)
  return g
 def adjust_confidence(self,base,lead_confidence,tier1_passed):
  if not tier1_passed:return base,"TIER1_GATE_FAILED_LEAD_IGNORED"
  if lead_confidence is None:return base,"NO_LEAD_SIGNAL"
  return round(max(0.0,min(1.0,base+self.max_boost*lead_confidence)),6),"LEAD_ADJUSTED"
def evidence_scorecard(metrics,checks,forensic,lead_confidence=None):
 m,c,a=dict(metrics or{}),{},[];h,g=_f(m,_K1),_f(m,_K35);c["GROWTH"]=None if h is None else round(max(0.0,min(1.0,h/0.5))*14+(6 if g is not None and h>g else 0),3)
 if h is None:a.append("DIM_GROWTH_MISSING_REVENUE_YOY")
 elif g is None:a.append("DIM_GROWTH_PARTIAL_NO_PRIOR_YOY")
 e=len(checks.get("passed",()))+len(checks.get("failed",()))
 if checks.get(_K14):
  c[_K39]=0.0;a.extend(f"DIM_ECONOMICS_BLOCK_{b}" for b in checks[_K14])
 elif e==0:
  c[_K39]=None;a.append("DIM_ECONOMICS_NO_INPUTS")
 else:
  c[_K39]=round(20.0*len(checks["passed"])/e,3)
 i=[f for f in forensic.get("flags",())if f!=_K44];c["CASH_QUALITY"]=None if forensic.get(_K24)is None else float(max(0,20-6*len(i)-(2 if _K25 in i else 0)))
 if forensic.get(_K24)is None:a.append("DIM_CASH_QUALITY_MISSING_SLOAN")
 sy=_f(m,_K21);c["CAPITAL_DISCIPLINE"]=None if sy is None else(20.0 if sy<=0.02 else 12.0 if sy<=0.05 else 4.0 if sy<0.20 else 0.0)
 if sy is None:a.append("DIM_CAPITAL_MISSING_SHARES_YOY")
 lc=cp.finite_float(lead_confidence);c["LEAD_EVIDENCE"]=None if lc is None else round(max(0.0,min(1.0,lc))*20,3)
 if lc is None:a.append("DIM_LEAD_NO_SIGNAL")
 elif lc<0:a.append("DIM_LEAD_NEGATIVE_WARNING")
 d=[v for v in c.values()if v is not None];return{"dimensions":c,"points":round(sum(d),3),"max_available":20*len(d),"pct":round(sum(d)/(20*len(d)),6)if d else None,"coverage":len(d)/5,"reasons":a}
def map_phase(card,checks,cfg=None):
 p=(cfg or load_config())["phase"];a=set(checks.get(_K14,()))
 if a&{"RUNWAY_BELOW_MIN","TOXIC_DILUTION_BLOCK"}:return "BROKEN","PHASE_HARD_BLOCK"
 if "CYCLICAL_PEAK_TRAP"in a:return "CONSENSUS","PHASE_CYCLICAL_PEAK"
 if card["coverage"]<float(p["min_coverage"])or card["pct"]is None:return None,"PHASE_INSUFFICIENT_EVIDENCE"
 if card["pct"]>=float(p["commercial_pct"])and(card["dimensions"].get("GROWTH")or 0)>=float(p["growth_dim_commercial_min"]):
  return "COMMERCIAL_VALIDATION","PHASE_EVIDENCE"
 return("EARLY_VALIDATION"if card["pct"]>=float(p["early_pct"])else "DISCOVERY"),"PHASE_EVIDENCE"
def assess(symbol,sic=None,industry_text="",metrics=None,*,lead_confidence=None,cfg=None):
 c=cfg or load_config();a=classify_archetype(symbol,sic,industry_text,metrics,c);ck=archetype_checks(a[_K0],metrics,c);fq=ForensicQualityEngine(c).evaluate(metrics or{});cd=evidence_scorecard(metrics,ck,fq,lead_confidence);ph,wh=map_phase(cd,ck,c);return{**a,"checks":ck,"forensic":fq,"scorecard":cd,"phase":ph,"phase_reason":wh}
def organic_growth_haircut(metrics,pre=None,floor=0.65):
 m=metrics or{};c,e,n,q=pre or(_f(m,_K1),_f(m,_K35),_f(m,_K31),_shares_yoy(m))
 if c is None:return None,1.0,[]
 d,a,l,h=_f(m,"assets_yoy"),_f(m,"goodwill_delta"),_f(m,_K15),_f(m,_K29)
 if a is None and(gw:=_f(m,"goodwill"))is not None and(ar:=_f(m,"goodwill_prior"))is not None:
  a=gw-ar
 g=_f(m,"revenue_ttm_prior")or(l/(1.0+c)if l is not None and c>-0.9 else None if n is None else 4.0*n);ao=_f(m,"intangibles_ex_gw_delta");a=None if a is None and ao is None else max(0.0,a or 0.0)+max(0.0,ao or 0.0);w=a/g if a is not None and g is not None and g>0 else None;ai=v if(v:=_f(m,"ocf"))is not None else _c(m,"cfo","cfo_ttm");mf=m.get("ma_flag");k=bool((_h(m)|({mf.upper()if isinstance(mf,str)else "ACQUISITION_UNQUANTIFIED"}if mf is True or(isinstance(mf,str)and mf.strip())else set()))&_MA_TOKENS);x=((h-c1)/aq-1.0)if h is not None and d is not None and d>-0.9 and(c1:=_f(m,"cash"))is not None and c1>=0 and(c0:=_f(m,"cash_prior"))is not None and c0>=0 and(aq:=h/(1.0+d)-c0)>0.1*h/(1.0+d)else None;ag=q or 0.0;y=_b(ag,0.05,0.09);s=max((l or 0.0)*0.005,(h or 0.0)*0.005)or 1e-9;z=_b(-ai,0.0,s)if ai is not None and ai<0 else 0.0;am=_b(-(_f(m,_K2)or 0.0),0.0,0.05);al=_b(w,0.03,0.08)if w is not None else((_b(a/h,0.01,0.05)if h and h>0 else _b(a,0.0,s))if a is not None and a>0 else 0.0);p=max(0.35,1.35*c);af=_b(x,p,p+0.08)*max(y,_b(x,max(0.50,1.5*c)-0.05,max(0.50,1.5*c)+0.05)if a is None else 0.0)if(x is not None and c>0)else 0.0;ap=_b(d,p,p+0.08)if(d is not None and c>0)else 0.0;an=max(1.0 if k else 0.0,al,y,z,am);rd=g*c if g is not None else(v if(v:=_c(m,"rev_delta","revenue_delta"))is not None else _k(m,_K22,_K31,-1.0));aa=_b(c,1.25,1.50)*_b(a/rd,1.0,1.5)if(a is not None and a>0 and rd is not None and rd>0)else 0.0;o=_b(c,1.75,2.0)*z;r=(_b(c,0.35,0.50)*y)if k else 0.0;ah=_b(w,0.15,0.30)if w is not None else 0.0;sw=_b(ag,0.08,0.12)*_b(d,(th:=max(0.25,max(e or 0.0,0.0)+0.20)),th+0.10)if a is None and not k and d is not None and q is not None else 0.0;i=max(af,ap*an,aa,o,r,ah,sw);f,ab,j=c,1.0,[]
 if i>0.0 and not(m.get("verified_organic_split")or m.get("organic_split_verified")):
  t=_b(af,0.0,0.1);ev=1.0 if k else max(t,_b(a or 0.0,0.0,s));wi=ev*i+(1.0-ev)*sw;ak=max(0.0,(d or 0.0)-0.20)
  if not k and h and h>0 and d is not None and d>-0.9 and a is not None:
   ak=min(ak,max(0.0,a)/(h/(1.0+d)))
  ak=t*max(0.0,(x or 0.0)-0.20)+(1.0-t)*ak;ac=min(c,(1.0+c)/(1.0+0.75*max(0.0,ak,max(0.0,ag)))-1.0);f=ac if wi>=1.0 else wi*ac+(1.0-wi)*c
  ab=floor if i>=1.0 else 1.0-(1.0-floor)*i;j.append("MA_INORGANIC_DISCOUNT")
 if e is not None and e<0.0 and f>e:
  b=min(1.0,-e/0.20)/2.0;f=min(f,(1.0+max(-0.9,f))**(1.0-b)*(1.0+max(-0.9,e))**b-1.0);j.append(_K40)
 if(r1:=_f(m,_K15))and(r0:=_f(m,"revenue_ttm_prior"))and(r2:=_f(m,"revenue_ttm_2y_ago"))and min(r1,r0,r2)>0 and r0<0.85*r2:
  u=min(1.0,max(0.0,(1.60-r1/r2)/0.35))
  if u>0.0:
   ad,aj=(r1/r2)**0.5-1.0,f;f=u*min(f,ad)+(1.0-u)*f
   if ad<aj and _K40 not in j:
    j.append(_K40)
 if e is not None and(al:=min(1.0,max(0.0,(c-2.0)/1.5))*min(1.0,max(0.0,(0.05-e)/0.15)))>0.0:
  f=(1.0-al)*f+al*min(f,math.sqrt(max(0.0,(1.0+c)*(1.0+max(-0.9,e))))-1.0);j.append("MILESTONE_MIRAGE_CLAMP")
 return f,ab,j
_PRIOR_KEYS=("assets_yoy","goodwill_delta",_K21,"ma_flag")
def _prior_organic(m,rev_prev,floor):
 """Prior-period growth through the same organic haircut when prior M&A fields exist (keys suffixed _prior), else the reported prior growth."""
 if rev_prev is None or not any(m.get(k+"_prior")is not None for k in _PRIOR_KEYS):return rev_prev
 return organic_growth_haircut({_K1:rev_prev,**{k:m.get(k+"_prior")for k in _PRIOR_KEYS}},None,floor)[0]
def _g(cfg):
 if(i:=_PV5_CACHE.get(id(cfg)))is not None and i[0]is cfg:return i
 a=cfg.get(_K36)or load_config()[_K36];cw,gk,e,eb,ue,cy=a["core_weights"],a["growth_kernel"],a["dampers"],a["evidence_eb"],a["unit_econ"],a["cyclical_guard"];j=tuple((float(gk[k]["w"]),float(gk[k]["mu"]),float(gk[k]["tau"]))for k in("rev_yoy","rev_accel","margin_lift"));fl=lambda d,ks:tuple(float(d[k])for k in ks.split());b={f:(tuple((d,_V5_GET.get(d),float(mu),float(g),float(w),float(k))for d,mu,g,w,k in c),sum(float(r[3])for r in c),cfg[_K16][f]["thresholds"])for f,c in a["kernels"].items()};h=(cfg,float(a["missing_prior"]),fl(cw,"growth unit_econ lead"),j,sum(g[0]for g in j)or 1.0,(float(e.get("organic_haircut_mult",0.65)),*fl(e,"dil_missing atm_slope dil_slope dil_tau sloan_missing sloan_slope sloan_tau wc_slope wc_tau margin_anomaly_slope_mult")),(float(eb["prior_strength"]),float(eb.get("full_tag_cap",a["missing_prior"])),float(eb["structural_cap"]),frozenset(str(x).upper()for x in eb["full_tag_regimes"])),fl(ue,"passthrough_gm_max passthrough_tol passthrough_igm_ratio passthrough_slope coverage_min coverage_slope coverage_floor capex_heavy iroic_hurdle bloat_slope"),fl(cy,"peak_pct trough_pct inv_ref slope inv_gap_min"),b,ForensicQualityEngine(cfg),{})
 if len(_PV5_CACHE)<16:_PV5_CACHE[id(cfg)]=h
 return h
def valuation_payback_multiplier(metrics,g_org,vcfg=None):
 ev,gp,a=_f(metrics,"ev_usd"),_f(metrics,"gp_run_usd"),_f(metrics,_K35)
 if ev is None or gp is None or ev<=0 or gp<=0 or g_org is None:return 1.0,None
 v=vcfg or{**load_config()[_K36]["valuation"],"enabled":False};g=g_org if a is None else math.sqrt(max(0.0,1.0+g_org)*max(0.0,1.0+a))-1.0;g,c,n0,on=min(v["g_max"],max(v["g_min"],g)),ev/gp,v["n0_years"],bool(v["enabled"]);n=math.log1p(g*c)/math.log1p(g);b=1.0 if n<=n0 else max(v["p_floor"],math.exp(-v["kappa"]*(n-n0)/n0));p=b if on else 1.0;return p,{"ev_to_gp_run":round(c,3),"payback_years":round(n,3),"g_anchored":round(g,4),"p_val_raw":round(b,4),"p_val":round(p,4),"enabled":on}
def precision_score_v5(symbol,sic=None,industry_text="",metrics=None,*,lead_confidence=None,freshness=1.0,tier1_eligible=True,cfg=None):
 cfg=cfg or load_config();_,prior,(cw_g,cw_u,cw_l),((w1,mu1,t1),(w2,mu2,t2),(w3,mu3,t3)),gk_wsum,(org_mult,dil_missing,atm_slope,dil_slope,dil_tau,sloan_missing,sloan_slope,sloan_tau,wc_slope,wc_tau,ma_slope),(kappa,rho_f,rho_s,full_regimes),ue,(cy_peak,cy_trough,cy_inv,cy_slope,cy_gap),kernels,fq_engine,acache=_g(cfg);m:Mapping[str,Any]=metrics if type(metrics)is dict or isinstance(metrics,Mapping)else{};fm_raw=_f(m,_K2);m,ffl=({**m,_K2:None,_K17:None},["CASHFLOW_FLOAT_ANOMALY"])if(fm_raw is not None and fm_raw>1.0)or((ft0:=_f(m,_K17))is not None and(rt0:=_f(m,_K15))is not None and 0<rt0<ft0)else(m,[]);m_ue=m;rt_v=_f(m,_K15);ft_v=ft_x if(ft_x:=_f(m,_K17))is not None else(fm_x*rt_v if(fm_x:=_f(m,_K2))is not None and rt_v is not None else None)
 if not ffl and rt_v is not None and rt_v>0 and ft_v is not None and(ni_t:=_f(m,"ni_ttm"))is not None and(eb_t:=_c(m,"ebit_ttm","oi_ttm"))is not None and(c_v:=_f(m,"cash"))is not None:
  liq_c=c_v+(_f(m,"short_term_investments")or 0.0);ii_t=max(0.0,_c(m,"interest_income_ttm","interest_income")or 0.0);w_liq=min(1.0,max(0.0,(liq_c/rt_v-0.50)/0.50));w_eb=min(1.0,max(0.0,(0.12-eb_t/rt_v)/0.06));iw_ex=max(0.0,min(max(ii_t,ni_t-max(eb_t,0.0),0.0),liq_c*0.06)-0.04*rt_v);cut=w_liq*w_eb*iw_ex
  if cut>0.0:
   fcf_op,of_v=ft_v-cut,_f(m,"owner_fcf_ttm");m_ue={**m,_K2:fcf_op/rt_v,_K17:fcf_op,**({"owner_fcf_ttm":of_v-cut}if of_v is not None else{})}
   if cut>=0.01*rt_v:
    ffl=[*ffl,"NON_OPERATING_INTEREST_WINDFALL"]
 try:hit=acache.get(ck:=(type(sic),sic,industry_text))
 except TypeError:hit=ck=None
 if not hit:
  cls=classify_archetype(symbol,sic,industry_text,m,cfg);hit=(cls[_K0],cls[_K4])
  if ck is not None and len(acache)<65536:
   acache[ck]=hit if cls[_K4]in("SIC","KEYWORD")else False
 arch,cls_basis=hit;fv=(_,_,_,rev_y,ar_y,inv_y,gmc,ebit,e0,r1,r0)=_fqv(m);rev_prev,sy,gm,gp1,gp0=_f(m,_K35),_shares_yoy(m),_f(m,_K7),_f(m,"gross_profit"),_f(m,"gross_profit_prior");forensic,(g_org,m_org,org_flags)=fq_engine.evaluate(m,fv),organic_growth_haircut(m,(rev_y,rev_prev,r0,sy),org_mult);gm_c,gm_b,igm=(gp1/r1,gp0/r0,((gp1-gp0)/(r1-r0)if r1>r0 else None))if gp1 is not None and gp0 is not None and r1 is not None and r0 is not None and r1>0 and r0>0 else(gm,(None if gm is None or gmc is None else gm-gmc),None);iom,acc=forensic[_K43],(None if g_org is None or(gpo:=_prior_organic(m,rev_prev,org_mult))is None else g_org-max(gpo,-0.25));lift,asinh,sqrt,exp=(iom-ebit/r1)if iom is not None and ebit is not None and r1 is not None and r1>0 else(igm-gm_c)if igm is not None else gmc,math.asinh,math.sqrt,math.exp
 if _f(m,_K33)is None and iom is not None and ebit is not None and r1 is not None and r1>0:
  m={**m,_K33:lift};m_ue={**m_ue,_K33:lift}
 g_kernel=(w1*(prior if g_org is None else 0.5*(1.0+(z:=asinh((g_org-mu1)/t1))/sqrt(1.0+z*z)))+w2*(prior if acc is None else 0.5*(1.0+(z:=asinh((acc-mu2)/t2))/sqrt(1.0+z*z)))+w3*(prior if lift is None else 0.5*(1.0+(z:=asinh((lift-mu3)/t3))/sqrt(1.0+z*z))))/gk_wsum;(rows,wsum,th),num,wp=kernels[arch],0.0,0.0
 for key,get,mu,tau,w,sgn in rows:
  v=_f(m_ue,key)if get is None else get(m_ue,th)
  if v is not None:
   z=asinh((sgn*v-sgn*mu)/tau);num+=w*(0.5*(1.0+z/sqrt(1.0+z*z)));wp+=w
 u_a=prior if cls_basis==_K23 else((num+(wsum-wp)*min((num+kappa*prior)/(wp+kappa)if wp+kappa>0.0 else prior,rho_f if str(m.get(_K42)or "").upper()in full_regimes else rho_s))/wsum)if wp<wsum else(num/wp if wp>0.0 else prior);flags,lc=forensic["flags"]+org_flags+ffl,None if lead_confidence is None else cp.finite_float(lead_confidence);l_tilde=0.0 if not tier1_eligible else prior if lc is None else(0.5*(1.0+(w0:=asinh(lc/0.35))/sqrt(1.0+w0*w0)))
 if tier1_eligible and lc is not None and lc>0 and bullwhip_blocked(m,arch,acc,forensic[_K24]):
  l_tilde=min(l_tilde,0.5);flags.append("LEAD_BULLWHIP_BLOCKED")
 b,p_pt,p_fr,p_cy=cw_g*g_kernel+cw_u*u_a+cw_l*l_tilde,1.0,1.0,1.0;d_dil=dil_missing if sy is None else 1.0 if sy<=dil_tau else exp(-(atm_slope if(m.get("atm_overhang")or m.get("atm_sales_overhang")or bool({"ATM_SALES_OVERHANG","SERIAL_ATM_OVERHANG"}&_h(m))or(m.get("has_atm")and m.get("equity_capture")=="MATERIAL_OVERHANG"))else dil_slope)*(sy-dil_tau));sloan,ni_v,cfo_v=forensic[_K24],fv[0],fv[1];sig=lambda x:0.5*(1.0+math.tanh(0.5*x));e_sl=(ni_v-cfo_v)/((a0:=_f(m,"total_assets_avg")or fv[2])+sig((rev_y-0.35)/0.05)*sig((cfo_v/ni_v-0.60)/0.05)*max(0.0,(2.5+1.5*sig(((_f(m_ue,_K2)or 0.0)-0.25)/0.03)if(_f(m_ue,_K17)or 0.0)>0 else 2.5)*ni_v*(4.0 if m.get("ni_basis")=="1Q"else 1.0)-a0))if(sloan is not None and rev_y is not None and ni_v is not None and cfo_v is not None and ni_v>0)else sloan;p_sloan=sloan_missing if sloan is None else 1.0 if e_sl<=sloan_tau else exp(-sloan_slope*(e_sl-sloan_tau));dso_adj=(lambda g,dso:g if g is None or dso is None else(w:=min(1.0,max(0.0,(75.0-dso)/20.0)))*min(g,max(0.0,(dso-35.0)/55.0))+(1.0-w)*g)(_wcr(ar_y,rev_y),_f(m,"dso_days"))or 0.0;inv_adj=(inv_gap(m,inv_y,rev_y)or 0.0)*(1.0-min(1.0,max(0.0,acc or 0.0)/0.05)*max(min(0.65,4.0*max(0.0,-0.02-sloan)),0.65*sig((g_org-0.35)/0.05)*sig((0.03-sloan)/0.015)if g_org is not None else 0.0)if arch==_K18 and cls_basis!=_K23 and sloan is not None else 1.0);g_wc=max(0.0,dso_adj,inv_adj);p_wc=exp(-wc_slope*(max(0.0,g_wc-wc_tau)+((ma_slope-1.0)*max(0.0,g_wc-fq_engine._t[1])if "MARGIN_ANOMALY"in forensic["flags"]else 0.0)));f_fresh=1.0 if freshness==1.0 else max(0.0,min(1.0,1.0 if(f_raw:=cp.finite_float(freshness))is None else f_raw));pt_gm_max,pt_tol,pt_ratio,pt_slope,cov_min,cov_slope,cov_floor,capex_heavy,hurdle,bloat_slope=ue
 if gm_b is not None and gm_c is not None and(pt:=gm_b-gm_c-pt_tol)>0.0 and(gm_c<pt_gm_max or(igm is not None and igm<pt_ratio*gm_b)):
  p_pt=exp(-pt_slope*pt);flags.append("LOW_MARGIN_PASSTHROUGH_DRAG")
 if(fcf_ue:=_f(m_ue,_K2))is not None and(fcf_ue>0.0 or(_f(m,_K2)or 0.0)>0.0)and(sbc:=_l(m_ue))is not None and sbc>0.0 and fcf_ue<=sbc:
  flags.append("SBC_MASKED_FCF")
 td_opt,st_opt,lt_opt=_f(m,"total_debt"),_f(m,"short_term_debt"),_f(m,"long_term_debt");td,has_debt_data=(td_opt if td_opt is not None else(st_opt or 0.0)+(lt_opt or 0.0)),(td_opt is not None or st_opt is not None or lt_opt is not None);ie,cov_v,cfo_t,ebitda_t,liq=abs(_f(m,"interest_expense")or 0.0),_f(m,"interest_coverage"),_f(m,"cfo_ttm"),_f(m,"ebitda_ttm"),(None if(c:=_f(m,"cash"))is None else c+(_f(m,"short_term_investments")or 0.0));ebit_a=v if(v:=_c(m,"ebit_ttm","oi_ttm"))is not None else None if ebit is None else 4.0*ebit
 if ebit_a is not None and(arch!=_K9 or(td>0.0 and ie>0.0 and not(has_debt_data and liq is not None and liq>=td)))and(ie>0.0 or td>0.0 or cov_v is not None):
  cash_earn=max(ebitda_t or 0.0,cfo_t or 0.0,0.0);net_cash_ok=has_debt_data and liq is not None and liq>=td;lev_ok=(liq is None or(not has_debt_data and liq<2.0*ie)or(has_debt_data and td-liq>1.5*cash_earn))and(cfo_t is None or ie<=0.0 or cfo_t<2.0*ie);cov=max((x for x in(cov_v if cov_v is not None else ebit_a/ie if ie>0.0 else None,*(v/ie for v in(ebitda_t,cfo_t)if v is not None and ie>0.0))if x is not None),default=None);cg=1.0 if net_cash_ok or not lev_ok else max(cov_floor,exp(-cov_slope*max(0.0,cov_min-max(0.0,cov))))if cov is not None else max(cov_floor,exp(-cov_slope*cov_min))if(min(ebit_a,ebit_a if ebit is None else ebit)<=0.0 and(cfo_t or 0.0)<=0.0 and(ebitda_t or 0.0)<=0.0 and not(liq is not None and liq>(st_opt or 0.0)and liq>=-2.0*(cfo_t or 0.0)))else 1.0
  if has_debt_data and not net_cash_ok and liq is not None and td-liq>3.5*cash_earn:
   cg=min(cg,cov_floor if cash_earn<=0.0 else max(cov_floor,exp(-cov_slope*((td-liq)/cash_earn-3.5))))
  p_fr=cg
  if cg<1.0:flags.append("INTEREST_COVERAGE_DISTRESS")
 if arch!=_K9 and(cx:=_f(m,_K32))is not None and cx>capex_heavy>0:
  inc_roc=((ebit-e0)/(cx*r1))if ebit is not None and e0 is not None and r1 is not None and r1>0 else None;iv_roc=ebit_a/ic if ebit_a is not None and(ic:=_f(m,"invested_capital"))is not None and ic>0 else(0.0 if ebit_a is not None and ebit_a<=0 else None);roc=iv_roc if inc_roc is None else inc_roc if iv_roc is None or ebit_a>0 else min(inc_roc,iv_roc)
  if roc is not None and(xg:=min(1.0,max(0.0,1.0-roc/hurdle)))>0.0:
   p_fr*=exp(-bloat_slope*xg*min(1.0,(cx-capex_heavy)/0.10));flags.append("CAPEX_BLOAT_LOW_IROIC")
 if arch!=_K9 and(fm:=_f(m_ue,_K2))is not None and fm<-0.15:
  p_fr*=exp(-1.5*(-0.15-fm));flags.append("FCF_BURN_DAMPER")
 if m.get("gm_history")and(pct:=_V5_GET[_K20](m,th))is not None:
  if arch in(_K18,_K19)and pct>cy_peak and inv_y is not None and rev_y is not None and(ig:=(inv_y-rev_y)if arch==_K19 else inv_gap(m,inv_y,rev_y))>cy_gap and(ex:=_b(acc,0.05,0.10)*_b(-sloan,0.0,0.02)if arch==_K18 and cls_basis!=_K23 and acc is not None and sloan is not None else 0.0)<1.0:
   p_cy=exp(-cy_slope*(1.0-ex)*(pct-cy_peak)/(1.0-cy_peak)*min(1.0,(ig-cy_gap)/(cy_inv-cy_gap)));flags.append("CYCLICAL_PEAK_INVENTORY_TRAP")
  elif arch==_K19 and pct>cy_peak and(inv_y is None or rev_y is None):
   p_cy=min(p_cy,exp(-0.5*cy_slope*(pct-cy_peak)/(1.0-cy_peak)));flags.append("CYCLICAL_PEAK_MARGIN_HIGH")
  elif pct<=cy_trough and(gmc or 0.0)>0.0:
   flags.append(_K45)
 vcfg=cfg.get(_K36,{}).get("valuation")or{};p_val,val_meta=valuation_payback_multiplier(m,g_org,vcfg)
 if vcfg.get("enabled")and d_dil>=1.0 and not m.get("has_atm")and sy is not None and sy<-vcfg["buyback_min_shrink"]:
  ofcf=v if(v:=_f(m_ue,"owner_fcf_ttm"))is not None else(_k(m_ue,_K17,"sbc_ttm",-1.0)if _f(m_ue,"sbc_ttm")is not None or str(m_ue.get(_K42)or "").upper()in("","US_SEC")else float(vcfg.get("nonsec_fcf_haircut",0.70))*(_f(m_ue,_K17)or 0.0))
  if(ofcf or 0)>0 and(bb:=_f(m,"buyback_ttm"))is not None and 0<=bb<=ofcf:
   d_dil=1.0+min(vcfg["buyback_max"],vcfg["buyback_slope"]*-sy)
 if _K25 in flags and e_sl<=sloan_tau:
  flags[flags.index(_K25)]="SLOAN_ROA_SPARED"
 sc=min(99.999999,round(100.0*b*f_fresh*d_dil*p_sloan*p_wc*m_org*p_pt*p_fr*p_cy*p_val,6));return{_K3:str(symbol or "").upper(),_K0:arch,"score":sc,"base":round(b,6),"archetype_basis":cls_basis,"coverage":0.0 if cls_basis==_K23 else round(wp/wsum,6)if wp<wsum else float(wsum>0.0),"kernels":{"growth":round(g_kernel,6),"unit_econ":round(u_a,6),"lead":round(l_tilde,6)},"dampers":{"dilution":d_dil if d_dil==1.0 else round(d_dil,6),"sloan":p_sloan if p_sloan==1.0 else round(p_sloan,6),"wc":p_wc if p_wc==1.0 else round(p_wc,6),"organic":m_org if m_org in(1.0,org_mult)else round(m_org,6),"freshness":f_fresh if f_fresh==1.0 else round(f_fresh,6),"passthrough":p_pt if p_pt==1.0 else round(p_pt,6),"fragility":p_fr if p_fr==1.0 else round(p_fr,6),"cycle":p_cy if p_cy==1.0 else round(p_cy,6)},"forensic":forensic,"flags":flags,**({"valuation_asymmetry":val_meta}if val_meta else{})}
CONFIDENCE6_AXES=("factual_evidence_confidence","dependency_confidence","company_capture_confidence","source_view_freshness","timing_confidence","identity_confidence")
SOURCE_VIEW_STATES=("ACTIVE","AGING","STALE","SUPERSEDED","REVERSED","ARCHIVE_ONLY")
ORD_NOW_NONE,ORD_EST_NONE=["未揭露（無可靠公開訂單數字）","UNSUPPORTED"],["無可靠公開預估","UNSUPPORTED"]
_a=lambda row,key:row.get(key)if row.get(key)is not None or not isinstance(a:=row.get("metrics"),Mapping)else a.get(key)
def confidence6(row):
 c=str(_a(row,_K42)or "").upper();l,i=row.get("cik"),str(row.get(_K3)or "")
 if not c and isinstance(l,int)and not isinstance(l,bool)and l>0 and "."not in i:c="US_SEC"
 elif not c and "."in i and(row.get("market")or row.get("exchange")or row.get("serenity_audit")or row.get(_K0)):c="NONUS_IFRS_OR_LOCAL"
 s=str(row.get(_K4)or "").upper();st=_a(row,"stale")is True;n="LOW"if(st or "PROXY"in s)else "HIGH"if c=="US_SEC"else "MEDIUM"if(c or(isinstance(row.get("serenity_audit"),Mapping)and bool(row.get("serenity_audit"))))else "LOW";e,q=str(row.get("layer_evidence")or "").upper(),cp.finite_float(row.get(_K26));h=("HIGH"if q is not None and q>0 else "MEDIUM")if e=="SUBINDUSTRY_MAPPED"else("LOW"if e else "UNKNOWN");o,gm=str(row.get("equity_capture")or "NONE").upper(),_f(row,_K7)
 if gm is None and isinstance(row.get("metrics"),Mapping):gm=_f(row["metrics"],_K7)
 if gm is None and isinstance(dr:=row.get("deep_report"),Mapping)and isinstance(r:=dr.get("metrics"),Mapping)and(gp:=cp.pos_float(r.get("gross_profit")))and(rv:=cp.pos_float(r.get(_K22)))and 0<gp/rv<0.985:gm=gp/rv
 b="LOW"if o!="NONE"else("MEDIUM"if(_h(row)&{"EQUITY_CAPTURE_OVERHANG","ATM_SALES_OVERHANG","SERIAL_ATM_OVERHANG"}or gm is None or gm<0.40)else "HIGH");d=str(row.get("source_view")or row.get("lifecycle")or "").upper();t=cp.parse_iso_day(str(row.get("as_of")or row.get("asof")or "")[:10])or date.today();qd=cp.parse_iso_day(str(_a(row,"quarter")or _a(row,"quarter_end")or _a(row,"period_end")or _a(row,"filed")or "")[:10]);ra=(t-qd).days if qd is not None else None;age=0 if ra is not None and-7<=ra<0 else ra
 g=d if d in SOURCE_VIEW_STATES else("STALE"if st else("ACTIVE"if 0<=age<=135 else "AGING"if 0<=age<=270 else "STALE"if age>270 else "NONE")if age is not None else("ACTIVE"if c and _a(row,"stale")is False else("AGING"if c else "NONE")))
 j=row["deep_report"].get("phase")if isinstance(row.get("deep_report"),Mapping)else None;a=j if isinstance(j,Mapping)else{};m=str(row.get("phase")or row.get("operating_phase")or a.get("operating_phase")or a.get("phase")or "").upper();p=row.get("next_review_at")or a.get("next_review_at")
 if not m:
  f="UNKNOWN"if st else(("HIGH"if 0<=age<=135 else "MEDIUM"if 0<=age<=270 else "LOW"if age>270 else "UNKNOWN")if age is not None else("MEDIUM"if c else "UNKNOWN"))
 elif "BROKEN"in m:f="LOW"
 else:
  rd=cp.parse_iso_day(str(p or "")[:10]);f="HIGH"if rd is not None and rd>=t else "MEDIUM"
 k="HIGH"if isinstance(l,int)and not isinstance(l,bool)and l>0 else("MEDIUM"if "."in i and(row.get("exchange")or row.get("market")or c=="NONUS_IFRS_OR_LOCAL")else "LOW");return dict(zip(CONFIDENCE6_AXES,(n,h,b,g,f,k)))
def _d(amount,currency):
 b=str(currency or "USD").upper();a="$"if b=="USD"else f"{b} ";return f"{a}{amount / 1e9:.1f}B"if amount>=1e9 else f"{a}{amount / 1e6:.1f}M"
_zp=lambda x:"0%"if round(x*100)==0 else f"{x * 100:+.0f}%"
def order_claims(row):
 a=row.get("orders")if isinstance(row.get("orders"),Mapping)else{};e=cp.finite_float(a.get("amount"));i=cp.finite_float(a.get("yoy")if a.get("yoy")is not None else _a(row,_K10));g=""if i is None else f"（YoY {_zp(i)}）";c=row.get(_K41)if isinstance(row.get(_K41),Mapping)else{};b=cp.finite_float(c.get("amount"))
 if str(a.get("kind")or "").upper()=="NOT_DISCLOSED"or _a(row,"stale")is True or "PROXY"in str(row.get(_K4)or "").upper():
  h=list(ORD_NOW_NONE)
 elif e is not None and e>0:
  j="RPO"if str(a.get("kind")or "RPO").upper()=="RPO"else "在手訂單";h=[f"{j} {_d(e, a.get('currency'))}{g}","SUPPORTED"]
 elif b is not None and b>0:
  h=[f"預收/遞延 {_d(b, c.get('currency'))}","SUPPORTED"]
 elif i is not None:
  h=[f"RPO 年增 {_zp(i)}","SUPPORTED"]
 else:
  h=list(ORD_NOW_NONE)
 f=row.get("consensus")if isinstance(row.get("consensus"),Mapping)else{};d=cp.finite_float(f.get("revenue_growth"));k=[f"分析師共識營收 {_zp(d)}（推論，非已簽約訂單）","INFERENCE"]if d is not None and-1.0<d<10.0 else list(ORD_EST_NONE);return{"ord_now":h,"ord_est":k}
def serenity_evidence(row):
 b=confidence6(row);c:dict[str,Any]={**order_claims(row),"c6":[b[a]for a in CONFIDENCE6_AXES]};d=str(row.get("source_view")or row.get("lifecycle")or "").upper()
 if d in SOURCE_VIEW_STATES:
  c["sv"]=d
 return c
