#!/usr/bin/env python3
from __future__ import annotations
import sys as _sys_p,pathlib as _pl_p;_sd_p=str(_pl_p.Path(__file__).resolve().parent);_sd_p in _sys_p.path or _sys_p.path.insert(0,_sd_p);import json,math,re;from datetime import date;from functools import lru_cache;from pathlib import Path;from typing import Any,Mapping;import core_primitives as cp;_PC=cp.py_cat();_I0=isinstance;Z_=_PC['sm_sa_z'].split('\n');_u,_v,_x,_y,_z,_A,_B,_E,_G,_I,_J,_K,_L,_M,_N,_O,_P,_R,_S,_T,_V,_W,_aa,_ab,_ac,_af,_ag,_ah,_ai,_aj,_ak,_am,_ao,_ap,_aq,_ar,_au,_av,_az,_aB,_aE,_aF,_aG,_aH,_aI,_aJ,_aK,_aL,_aN,_aO,_aP,_aQ,_aR,_aS,_aT,_aU,_aV,_aW,_aX,_aY,_aZ,_a0,_a3,_a4,_a5,_a6,_a9,_ba,_bc,_be,_bf,_bi,_bk,_bl,_bp,_br,_bs,_bw,_bx,_bz,_bB,_bC,_bE,_bG,_K18,_K35=Z_[172],Z_[133],Z_[153],Z_[154],Z_[218],'symbol','basis',Z_[122],'weight',Z_[17],Z_[134],Z_[173],Z_[233],Z_[102],Z_[155],Z_[219],Z_[234],'MEDIUM','flags','LOW',Z_[15],Z_[103],Z_[156],Z_[235],Z_[236],'HIGH','SLOAN_ACCRUAL_HIGH',Z_[66],Z_[237],Z_[238],Z_[239],'cash',Z_[38],Z_[56],Z_[81],Z_[123],Z_[240],Z_[241],'NONE','BASE_EFFECT_2Y_STACK',Z_[39],Z_[46],Z_[82],Z_[83],Z_[104],Z_[105],Z_[124],Z_[125],Z_[157],Z_[158],Z_[159],Z_[174],Z_[220],Z_[221],Z_[222],Z_[223],Z_[242],'ar_yoy','ACTIVE','US_SEC','ni_ttm','oi_ttm',Z_[10],Z_[13],Z_[18],Z_[20],Z_[22],Z_[26],Z_[29],Z_[32],Z_[33],Z_[40],Z_[47],Z_[48],Z_[57],Z_[58],Z_[67],Z_[84],Z_[85],Z_[86],Z_[106],Z_[107],Z_[135],Z_[136],Z_[14],Z_[59];_FF=cp.finite_float;CONFIG=Path(__file__).resolve().parent.parent/"config"/Z_[2];ARCHETYPES=_K18,Z_[23],Z_[24],_V,_I,_a6;_RISK_RELS,_PV5_CACHE,_MA_TOKENS,_FQ_KEYS=(Z_[176],Z_[140],Z_[141]),{},frozenset({_a5,"S4","S-4","8K_201","2.01"}),(_aN,"cfo",_aK,_v,_aW,_M,Z_[197],"ebit",Z_[161],_ai,_aI);_MAT={_aW:Z_[189],_M:Z_[175]};_b=lambda x,lo,hi:(0. if x<=lo else 1.)if hi<=lo else min(1.,max(0.,(x-lo)/(hi-lo)))
@lru_cache(maxsize=4)
def load_config(path=CONFIG):a=cp.read_json(Path(path),max_bytes=1000000,strict_dup=True);cp.req(set(a.get(_N)or{})==set(ARCHETYPES)and a.get(_bk)in ARCHETYPES,Z_[19]);return a
_f=lambda m,key:(v if math.isfinite(v)else None)if(tv:=type(v:=m.get(key)))is float else float(v)if tv is int else None if v is None else _FF(v)
@lru_cache(maxsize=64)
def _compiled_kw_pairs(a):return tuple((k,re.compile(rf"(?<![a-z]){re.escape(k)}(?![a-z])")if k.isascii()else None)for k in a)
_e=lru_cache(maxsize=1<<16)(lambda text,b:(lambda t:tuple(k for k,a in _compiled_kw_pairs(b)if(a.search(t)is not None if a is not None else k in t)))(text.lower()));_kw_hits=lambda text,a:list(_e(text,tuple(a)));_i=lambda sic:""if _I0(sic,bool)or not _I0(sic,(int,str))else(f"{sic:04d}"if sic>0 else"")if _I0(sic,int)else s if(s:=sic.strip()).isascii()and s.isdigit()else""
def _fin_shape(m,cfg):
 if _f(m,_E)is not None or m.get(Z_[228])is True:return False
 r=_f(m,_J)or _f(m,_ai);g=next((v for k in(Z_[114],Z_[62])if(v:=_f(m,k))is not None),None)
 if g is None and r and r>0:g=next((v/r for k in(Z_[169],_a0,_aT)if(v:=_f(m,k))is not None),None)
 if g is None or not-1.<=g<=1.:return False
 return bool(_kw_hits(" ".join(str(m.get(k)or"")for k in("sector",Z_[108],Z_[217])),cfg[_N][_I][Z_[112]]))
def classify_archetype(symbol,sic=None,g="",metrics=None,cfg=None):
 cfg,e,b=cfg or load_config(),str(symbol or"").upper(),_i(sic)
 for n in 4,3,2:
  if len(b)>=n and(f:=cfg[Z_[171]].get(b[:n])):return{_A:e,_u:f,_B:"SIC",_O:[f"SIC_{b[:n]}"]}
 if str(g or"").strip():
  c={a:_kw_hits(str(g),cfg[_N][a][Z_[112]])for a in ARCHETYPES};d=max(ARCHETYPES,key=lambda a:(len(c[a]),-ARCHETYPES.index(a)))
  if c[d]:return{_A:e,_u:d,_B:Z_[146],_O:c[d][:3]}
 m=metrics or{}
 if _fin_shape(m,cfg):return{_A:e,_u:_I,_B:Z_[127],_O:[Z_[11]]}
 return{_A:e,_u:cfg[_bk],_B:_ac,_O:[Z_[8]]}
def disambiguate_archetype(symbol,sic=None,a="",metrics=None,*,name=None,root=None,cfg=None):
 cfg=cfg or load_config();c=classify_archetype(symbol,sic,a,metrics,cfg)
 if c[_B]!=_ac or not name:return c
 b=cp.s1_ask(_u,{Z_[247]:str(name),Z_[108]:str(a or"")[:160]},priority=1,root=root);return{**c,_u:b,_B:Z_[162],_O:["S1"]}if b in ARCHETYPES else c
_wcr=lambda x,r:None if x is None or r is None else(1.+x)/(1.+r)-1. if r>0 else x-r
def g_backed(m,g):
 r,cl=_f(m,_J),next((v for k in(Z_[211],Z_[212],_aE,Z_[148])if(v:=_f(m,k))is not None),None)
 if g is None or(k:=(1. if _f(m,_L)is not None else _b(cl/r,.05,.07)if cl is not None and r and r>0 else 0.)*(_b((_f(m,_ak)or 0.)/r,0.,.02)if r and r>0 else(_f(m,_ak)or 0.)>0.))<=0.:return g
 return max(g,g+k*(min(g+.6,.5*g+.5*max(v if v is not None else-math.inf for v in(_f(m,_L),_f(m,_aq))))-g))
def inv_gap(m,x,g):return None if x is None or g is None else _wcr(x,g_backed(m,g))
bullwhip_blocked=lambda m,b=None,c=None,a=None:(g:=inv_gap(m,_mat_f(m,_M),_f(m,_v)))is not None and g>.2 and not(b==_K18 and c is not None and c>0 and a is not None and a<=-.02);_c=lambda m,a,b:v if(v:=_f(m,a))is not None else _f(m,b);_liq=lambda m,p="":None if(c:=_f(m,_am+p))is None else c+(_f(m,_a9+p)or 0.);_k=lambda m,a,b,sg:None if(x:=_f(m,a))is None or(y:=_f(m,b))is None else x+sg*y;_l=lambda m,th=None:v if(v:=_f(m,_aG))is not None else next((s/r for a,b in((_aV,_J),("sbc",_ai))if(s:=_f(m,a))is not None and(r:=_f(m,b))and r>0),None);_shares_yoy=lambda m:sy if(sy:=_f(m,_aa))is not None else None if(a:=_f(m,Z_[213]))is None else a/1e2;_h=lambda m:{str(x).upper()for x in fl}if(fl:=m.get(_S))and _I0(fl,(list,tuple,set,frozenset))else set();_DERIVED:dict[str,Any]={Z_[224]:lambda m,th:inv_gap(m,_mat_f(m,_M),_f(m,_v)),Z_[243]:lambda m,th:None if(q:=r if(r:=_f(m,Z_[80]))is not None or(a:=_f(m,_ak))is None else 99. if a>=0 else(c+(_f(m,_a9)or 0.))/(abs(a)/4.)if(c:=_f(m,_am))is not None and c>=0 else None)is None else min(99.,q),_ab:lambda m,th:.5+(sum(_b(gm-h,-.005,.005)for h in a)/len(a)-.5)*_b(max(*a,gm)-min(*a,gm),.02,.04)if(gm:=_f(m,_E))is not None and len(a:=[x for x in(_FF(v)for v in(m.get(_aP)if _I0(m.get(_aP),(list,tuple))else()))if x is not None])>=int(th.get(Z_[96],3))else None,"_roe":lambda m,th:v if(v:=_c(m,"roe","rotce"))is not None else None if(n:=v if(v:=_f(m,_aZ))is not None else None if(v:=_f(m,_aN))is None else v*(4. if m.get(_aU)=="1Q"else 1.))is None else n/e if(ic:=_f(m,_br))is not None and(e:=ic+(_liq(m)or 0.)-(_f(m,_bs)or 0.)-(_f(m,_bw)or 0.))>0 else 2.5*n/ta if(ta:=_f(m,_aK))else None,Z_[137]:lambda m,th:v if(v:=_f(m,Z_[185]))is not None else next((c/n for a,b in((_ak,_aZ),("cfo",_aN))if(c:=_f(m,a))is not None and(n:=_f(m,b))is not None and n>0),None)};_V5_GET:dict[str,Any]={**_DERIVED,Z_[190]:lambda m,th:_c(m,_L,_aq),Z_[68]:lambda m,th:v if(v:=_c(m,_L,Z_[231]))is not None else _f(m,_aq),Z_[138]:lambda m,th:_c(m,Z_[61],_v),_aa:lambda m,th:_shares_yoy(m),_aG:_l,Z_[191]:lambda m,th:(lambda by,sy:None if by is None and sy is None else(by or 0.)-(sy or 0.))(_f(m,Z_[51]),_shares_yoy(m)),Z_[139]:lambda m,th:None if(a:=_k(m,_v,_x,1.))is None else a-(s if(s:=_l(m))is not None else float(th.get(Z_[187],.15)))};_mat_f=lambda m,k:v if(v:=_f(m,k))is None or(b:=_MAT.get(k))is None or(a:=_f(m,b))is None or(r:=_f(m,_J)or 0.)<=0 else None if a<.02*r else(w:=_b(a/r,.02,.05))*v+(1.-w)*(_f(m,_v)or 0.);_fqv=lambda m:tuple(_mat_f(m,k)for k in _FQ_KEYS)
def cyclical_peak_trap(metrics,cfg=None):th=(cfg or load_config())[_N][_V][_aO];a=_DERIVED[_ab](metrics,th);return a is not None and a>float(th[Z_[205]])
class ForensicQualityEngine:
 def __init__(self,cfg=None):self.th=(cfg or load_config())[_aS];self._t=tuple(float(self.th[k])for k in(Z_[53],Z_[95],Z_[214],Z_[215]))
 def evaluate(k,m,fv=None):
  n,w,q,p=k._t;a,b=[],[];ni,s,l,f,ar,t,u,d,h,r1,r0=fv or _fqv(m);c=(ni-s)*(4. if m.get(_aU)=="1Q"else 1.)/i if ni is not None and s is not None and(i:=_f(m,_bp)or l)and i>0 else None
  if c is None:b.append(Z_[30])
  elif c>n:a.append(_ag)
  for v,r,o,gp in(ar,_bB,Z_[90],_wcr),(t,_bc,Z_[27],lambda x,y:inv_gap(m,x,y)):
   if v is None or f is None:b.append(o)
   elif gp(v,f)>w:a.append(r)
  if(_bB in a or _bc in a)and(u or 0.)>=q:a.append(Z_[91])
  e=d is not None and(gp:=_f(m,_aL))is not None and gp>0 and d>gp*float(k.th.get(Z_[54],1.02));g=(d-h)/(r1-r0)if not e and None not in(d,h,r1,r0)and r1-r0>0 else None
  if e:a.append(Z_[7])
  elif g is None:b.append(Z_[4])
  elif r1>0 and g>0 and g>=d/r1+p:a.append(Z_[9])
  j=_ag in a and f is not None and f>=.4 and(ar is None or _wcr(ar,f)<=.05);return{_W:None if c is None else round(c,6),_a3:None if g is None else round(g,6),_S:a,Z_[248]:b,**({"notes":[Z_[31]]}if j else{})}
class SupplyChainLeadGraph:
 def __init__(self,links,cfg=None):
  g=(cfg or load_config())[Z_[163]];self.max_boost,self.knee,self.links,self.rejected=float(g[Z_[206]]),float(g[Z_[75]]),[],[];c,e,i={},{},{}
  for ln in links:d,w=_FF(ln.get(_K)),_FF(ln.get(_G,1.));f=str(ln.get(Z_[100])or"").upper()in{Z_[252],Z_[132]}or any(m in" ".join(str(ln.get(k)or"")for k in(Z_[232],"text",_O,"notes","reason")).lower()for m in _RISK_RELS);ok=not f and d is not None and g[Z_[117]]<=d<=g[Z_[21]]and w is not None and 0<w<=1 and ln.get(_z)and ln.get(_y)and str(ln[_z]).upper()!=str(ln[_y]).upper();(self.links if ok else self.rejected).append({_z:str(ln.get(_z)).upper(),_y:str(ln.get(_y)).upper(),_K:d,_G:w,"live":ln.get("live",1.)})
  for ln in self.links:c[ln[_z]]=c.get(ln[_z],0)+1
  h={(x[_z],x[_y])for x in self.links};self.links=[ln for ln in self.links if ln["live"]>0]
  for ln in self.links:ln[_G]*=ln.pop("live")/max(1.,c[ln[_z]]/3.);e.setdefault(ln[_z],[]).append(ln)
  j=lambda x:(x[_y],x[_z],x[_K]);self.links.sort(key=j);l=float(g[Z_[73]])
  for a in self.links:
   for b in e.get(a[_y],()):
    k=a[_z],b[_y]
    if k not in h and k[0]!=k[1]and(w:=l*a[_G]*b[_G])>i.get(k,{_G:0.})[_G]:i[k]={_z:k[0],_y:k[1],_K:min(a[_K]+b[_K],float(g[Z_[21]])),_G:w,"via":a[_y]}
  self.links=sorted(self.links+list(i.values()),key=j);self._edges=[(ln[_z],ln[_y],ln[_K],ln[_G],f"{ln['upstream']}{'>'+ln['via']if'via'in ln else''}@")for ln in self.links]
 def propagate(l,signals,asof,downstream_metrics=None):
  h,g=date.fromisoformat(asof),{};ho=h.toordinal();ps={}
  for u,j in signals.items():
   ku=str(u).upper();i=[(e,ho-d.toordinal(),max(-1.,min(1.,s)))for e,c in j if(s:=_FF(c))is not None and(d:=cp.parse_iso_day(e))is not None and d<=h]
   if i:ps.setdefault(ku,[]).extend(i)
  for up,ds,ld,wt,m in l._edges:
   if not(j:=ps.get(up)):continue
   for e,n,sc in j:
    if(b:=1.-abs(n-ld)/ld)>0:a=g.setdefault(ds,{_ah:0.,Z_[152]:[]});a[_ah]+=wt*sc*b;a[Z_[152]].append(m+e)
  f={str(k).upper():v for k,v in downstream_metrics.items()if _I0(v,Mapping)}if _I0(downstream_metrics,Mapping)else{};kn=l.knee
  for ds,a in g.items():
   x=a[_ah];lc=x if abs(x)<=kn else math.copysign(kn+(1.-kn)*math.tanh((abs(x)-kn)/(1.-kn)),x)
   if(dm:=f.get(ds))is not None and bullwhip_blocked(dm,dm.get(_u),_f(dm,"acc"),_f(dm,_W)):
    if lc>0:lc=0.
    a[Z_[63]]=True;a.setdefault(_S,[]).append(_ba)
   a[_ah]=round(lc,6)
  return g
def organic_growth_haircut(metrics,pre=None,A=.65):
 m=metrics or{};c,e,n,q=pre or(_f(m,_v),_f(m,_K35),_f(m,_aI),_shares_yoy(m))
 if c is None:return None,1.,[]
 d,a,l,h=_f(m,Z_[164]),_f(m,Z_[87]),_f(m,_J),_f(m,_aK)
 if a is None and(gw:=_f(m,Z_[230]))is not None and(ar:=_f(m,Z_[92]))is not None:a=gw-ar
 if(gi:=_f(m,Z_[204]))and a is not None:a+=max(0.,gi)
 g=_f(m,_bl)or(l/(1.+c)if l is not None and c>-.9 else None if n is None else(2. if m.get(Z_[6])==Z_[0]else 4.)*n);ao=_f(m,Z_[198]);a=None if a is None and ao is None else max(0.,a or 0.)+max(0.,ao or 0.);w=a/g if a is not None and g is not None and g>0 else None;ai=v if(v:=_f(m,"ocf"))is not None else _c(m,"cfo",_ak);mf=m.get(Z_[244]);k=bool((_h(m)|({mf.upper()if _I0(mf,str)else _a5}if mf is True or _I0(mf,str)and mf.strip()else set()))&_MA_TOKENS);x=(h-c1)/aq-1. if h is not None and d is not None and d>-.9 and(c1:=_liq(m))is not None and c1>=0 and(c0:=_liq(m,"_prior"))is not None and c0>=0 and(aq:=h/(1.+d)-c0)>.05*h/(1.+d)else None;ag=q or 0.;y=_b(ag,.05,.09);s=max((l or 0.)*.005,(h or 0.)*.005)or 1e-9;z=_b(-ai,0.,s)if ai is not None and ai<0 else 0.;am=_b(-(_f(m,_x)or 0.),0.,.05);al=_b(w,.03,.08)if w is not None else(_b(a/h,.01,.05)if h and h>0 else _b(a,0.,s))if a is not None and a>0 else 0.;p=max(.35,1.35*c);c5=_b(c,0.,.05);q8=_b(aq*(1.+d)/h,.05,.1)if x is not None else 0.;af=q8*c5*_b(x,p,p+.08)*max(y,_b(x,max(.5,1.5*c)-.05,max(.5,1.5*c)+.05)if a is None else 0.)if q8 else 0.;ap=c5*_b(d,p,p+.08)if d is not None else 0.;an=max(1. if k else 0.,al,y,z,am);rd=g*c if g is not None else v if(v:=_c(m,Z_[186],Z_[118]))is not None else _k(m,_ai,_aI,-1.);aa=_b(c,1.25,1.5)*_b(a/rd,1.,1.5)if a is not None and a>0 and rd is not None and rd>0 else 0.;o=_b(c,1.75,2.)*z;r=_b(c,.35,.5)*y if k else 0.;ah=_b(w,.15,.3)if w is not None else 0.;sw=_b(ag,.08,.12)*_b(d,th:=max(.25,max(e or 0.,0.)+.2),th+.1)if a is None and not k and d is not None and q is not None else 0.;i=max(af,ap*an,aa,o,r,ah,sw);f,ab,j=c,1.,[]
 if not k and w is not None and not(gi is None and Z_[52]in _h(m)):i*=al
 if i>0. and not(m.get(Z_[207])or m.get(Z_[208])):
  t=_b(af,0.,.1);ev=1. if k else max(t,_b(a or 0.,0.,s));wi=ev*i+(1.-ev)*sw;ak=max(0.,(d or 0.)-.2)
  if not k and h and h>0 and d is not None and d>-.9 and a is not None:ak=min(ak,max(0.,a)/(h/(1.+d)))
  ak=t*max(0.,(x or 0.)-.2)+(1.-t)*ak;ac=min(c,(1.+c)/(1.+.75*max(0.,ak,max(0.,ag)))-1.);f=ac if wi>=1. else wi*ac+(1.-wi)*c;ab=A if i>=1. else 1.-(1.-A)*i
  if max(af*(q8>=.5),ap*an)*(c5>=.5)+max(aa,o,r,ah,sw)>0.:j.append("MA_INORGANIC_DISCOUNT")
 if e is not None and e<0. and f>e:b=min(1.,-e/.2)/2.;f=min(f,(1.+max(-.9,f))**(1.-b)*(1.+max(-.9,e))**b-1.);j.append(_aB)
 if(r1:=_f(m,_J))and(r0:=_f(m,_bl))and(r2:=_f(m,Z_[101]))and min(r1,r0,r2)>0 and r0<.85*r2:
  u=min(1.,max(0.,(1.6-r1/r2)/.35))*(k2:=_b(.85-r0/r2,0.,.05))
  if u>0.:
   ad,aj=(r1/r2)**.5-1.,f;f=u*min(f,ad)+(1.-u)*f
   if ad<aj and k2>=.5 and _aB not in j:j.append(_aB)
 if e is not None and(al:=min(1.,max(0.,(c-2.)/1.5))*min(1.,max(0.,(.05-e)/.15)))>0. and(t:=math.sqrt(max(0.,(1.+c)*(1.+max(-.9,e))))-1.)<f-1e-12:f=(1.-al)*f+al*t;j.append(Z_[25])
 return f,ab,j
def _prior_organic(m,a,prev,revenue_prior,shares):
 if a<=-1.:return prev
 b=organic_growth_haircut({**m,Z_[101]:None},(a,max(prev,.05),revenue_prior,shares))[0];return(1.+prev)*(1.+b)/(1.+a)-1.
def _g(cfg):
 if(i:=_PV5_CACHE.get(id(cfg)))is not None and i[0]is cfg:return i
 a=cfg.get(_ar)or load_config()[_ar];cw,gk,e,eb,ue,cy=a[Z_[128]],a[Z_[109]],a[Z_[143]],a[Z_[144]],a[Z_[70]],a[Z_[88]];j=tuple((float(gk[k]["w"]),float(gk[k]["mu"]),float(gk[k]["tau"]))for k in(Z_[251],Z_[183],Z_[147]));fl=lambda d,ks:tuple(float(d[k])for k in ks.split());b={f:(tuple((d,_V5_GET.get(d),float(mu),float(g),float(w),float(k))for d,mu,g,w,k in c),sum(float(r[3])for r in c),cfg[_N][f][_aO])for f,c in a[Z_[142]].items()};h=cfg,float(a[_bC]),fl(cw,Z_[201]),j,sum(g[0]for g in j)or 1.,(float(e.get(Z_[209],.65)),*fl(e,Z_[210])),(float(eb[Z_[93]]),float(eb.get(Z_[131],a[_bC])),float(eb[Z_[94]]),frozenset(str(x).upper()for x in eb[Z_[65]])),fl(ue,Z_[202]),fl(cy,Z_[203]),b,ForensicQualityEngine(cfg),{}
 if len(_PV5_CACHE)<16:_PV5_CACHE[id(cfg)]=h
 return h
def valuation_payback_multiplier(metrics,d,e=None):
 ev,gp,a=_f(metrics,"ev_usd"),_f(metrics,Z_[165]),_f(metrics,_K35)
 if ev is None or gp is None or ev<=0 or gp<=0 or d is None:return 1.,None
 v=e or{**load_config()[_ar][Z_[71]],_au:False};g=d if a is None else math.sqrt(max(0.,1.+d)*max(0.,1.+a))-1.;g,c,n0,on=min(v["g_max"],max(v["g_min"],g)),ev/gp,v[Z_[226]],bool(v[_au]);n=math.log1p(g*c)/math.log1p(g);b=1. if n<=n0 else max(v[Z_[250]],math.exp(-v["kappa"]*(n-n0)/n0));p=b if on else 1.;return p,{Z_[129]:round(c,3),Z_[110]:round(n,3),Z_[166]:round(g,4),Z_[177]:round(b,4),"p_val":round(p,4),_au:on}
def _tiny_base(m):
 y,t,p=_f(m,_v),_f(m,_J),_f(m,_bl)
 if y is None or t is None or not p or p<0:return None
 b=_f(m,Z_[16])if Z_[16]in m else(2. if m.get(Z_[6])==Z_[0]else 4.)*r0/p if(r0:=_f(m,_aI))is not None else None;return(w:=_b(.5-b,0.,.25))*(t/p-1.)+(1.-w)*y if b is not None and b<.5 and t/p-1.<y else None
def precision_score_v5(symbol,sic=None,industry_text="",metrics=None,*,lead_confidence=None,freshness=1.,tier1_eligible=True,cfg=None):
 cfg=cfg or load_config();_,N,(y,a1,a2),((w1,ah,t1),(w2,ai,t2),(w3,aj,t3)),bv,(ae,aT,bh,be,aV,aA,aS,R,br,bz,bn),(aY,bJ,bI,aH),ue,(H,bk,bG,aJ,aK),bu,az,aL=_g(cfg);m:Mapping[str,Any]=metrics if type(metrics)is dict or _I0(metrics,Mapping)else{};tb=_tiny_base(m);m=m if tb is None else{**m,_v:tb};aD=_f(m,_x);m,k=({**m,_x:None,_P:None},["CASHFLOW_FLOAT_ANOMALY"])if aD is not None and aD>1. or aD is None and(ak:=_f(m,_P))is not None and(al:=_f(m,_J))is not None and 0<al<ak else(m,[]);C=m;O,aX=_f(m,_J),_f(m,_P);bD=aX if(fq:=a3*O if(a3:=_f(m,_x))is not None and O is not None else aX)is None or aX is not None and abs(aX-fq)<=.01*abs(fq)else fq
 if not k and O is not None and O>0 and bD is not None and(a4:=_f(m,_aZ))is not None and(bA:=_c(m,_aT,_a0))is not None and(bs:=_liq(m))is not None:
  a5=max(0.,_c(m,Z_[37],Z_[76])or 0.);bK=min(1.,max(0.,(bs/O-.5)/.5));a6=min(1.,max(0.,(.12-bA/O)/.06));bN=max(0.,min(max(a5,a4-max(bA,0.),0.),bs*.06)-.04*O);l=bK*a6*bN
  if l>0.:
   bl,bF=bD-l,_f(m,_aJ);C={**m,_x:bl/O,_P:bl,**({_aJ:bF-l}if bF is not None else{})}
   if l>=.01*O:k=[*k,"NON_OPERATING_INTEREST_WINDFALL"]
 try:h=aL.get(ck:=(type(sic),sic,industry_text))
 except TypeError:h=ck=None
 if not h:
  r=classify_archetype(symbol,sic,industry_text,m,cfg);h=r[_u],r[_B]
  if ck is not None and len(aL)<65536:aL[ck]=h if r[_B]in("SIC",Z_[146])else False
 G,D=h;fv=_,_,_,M,a7,aB,o,P,e0,r1,r0=_fqv(m);aE,sy,gm,s,t=_f(m,_K35),_shares_yoy(m),_f(m,_E),_f(m,_aL),_f(m,Z_[41]);F,(K,aC,bg)=az.evaluate(m,fv),organic_growth_haircut(m,(M,aE,r0,sy),ae);aW,bo,p=(s/r1,t/r0,(s-t)/(r1-r0)if r1>r0 else None)if s is not None and t is not None and r1 is not None and r0 is not None and r1>0 and r0>0 else(gm,None if gm is None or o is None else gm-o,None);u,d=F[_a3],None if K is None or aE is None else K-max(aE if aC==1. or M<=-1. else _prior_organic(m,M,aE,r0,sy),-.25);bc,aw,aN,c=u-P/r1 if u is not None and P is not None and r1 is not None and r1>0 else p-aW if p is not None else None,math.asinh,math.sqrt,math.exp;ow=1.;q4=4. if m.get(_aU)=="1Q"else 1.
 if None not in(bc,r1,r0)and r0>0:bc=.0194+(bc-.0194)*_b(r1/r0,1.,1.05)**2
 if _f(m,_ao)is None and u is not None and r1>0:ow=_b(r1/r0,1.,1.05)if r0>0 else 1.;m={**m,_ao:bc};C={**C,_ao:bc}
 aF=(w1*(N if K is None else.5*(1.+(z:=aw((K-ah)/t1))/aN(1.+z*z)))+w2*(N if d is None else.5*(1.+(z:=aw((d-ai)/t2))/aN(1.+z*z)))+w3*(N if bc is None else.5*(1.+(z:=aw((bc-aj)/t3))/aN(1.+z*z))))/bv;(a8,S,th),q,wp=bu[G],0.,0.;ew={Z_[137]:1. if(n:=_c(m,_aZ,_aN))is None or not O or O<0 else _b(n/O,0.,.02),_ao:ow}
 for a9,aa,mu,am,w,ab in a8:
  v=_f(C,a9)if aa is None else aa(C,th);w*=ew.get(a9,1.)
  if v is not None:z=aw((ab*v-ab*mu)/am);q+=w*(.5*(1.+z/aN(1.+z*z)));wp+=w
 ac=N if D==_ac else(q+(S-wp)*min((q+aY*N)/(wp+aY)if wp+aY>0. else N,bJ if str(m.get(_aF)or"").upper()in aH else bI))/S if wp<S else q/wp if wp>0. else N;F[_S]+=[]if tb is None else[Z_[35]];B,lc=F[_S]+bg+k,None if lead_confidence is None else _FF(lead_confidence);T=0. if not tier1_eligible else N if lc is None else.5*(1.+(w0:=aw(lc/.35))/aN(1.+w0*w0));kw=_b(inv_gap(m,aB,M)or 0.,.2,.3)if tier1_eligible and lc is not None and lc>0 and not(G==_K18 and d is not None and d>0 and F[_W]is not None and F[_W]<=-.02)else 0.;T-=kw*max(0.,T-.5);B+=[_ba]*(kw>=.5);b,aQ,av,au=y*aF+a1*ac+a2*T,1.,1.,1.;W=aT if sy is None else 1. if sy<=aV else c(-(bh if m.get(Z_[28])or m.get(Z_[5])or bool({_bi,_bf}&_h(m))or m.get(Z_[74])and m.get(_bz)==Z_[55]else be)*(sy-aV));J,aI,ba=F[_W],fv[0],fv[1];i=lambda x:.5*(1.+math.tanh(.5*x));bq=q4*(aI-ba)/((a0:=_f(m,_bp)or fv[2])+i((M-.35)/.05)*i((ba/aI-.6)/.05)*max(0.,(2.5+1.5*i(((_f(C,_x)or 0.)-.25)/.03)if(_f(C,_P)or 0.)>0 else 2.5)*aI*q4-a0))if J is not None and M is not None and aI is not None and ba is not None and aI>0 else J;X=aA if J is None else 1. if bq<=R else c(-aS*(bq-R));bt=(lambda g,a:g if g is None or a is None else(w:=min(1.,max(0.,(75.-a)/20.)))*min(g,max(0.,(a-35.)/55.))+(1.-w)*g)(_wcr(a7,M),_f(m,Z_[229]))or 0.;bw=(inv_gap(m,aB,M)or 0.)*(1.-min(1.,max(0.,d or 0.)/.05)*max(min(.65,4.*max(0.,-.02-J)),.65*i((K-.35)/.05)*i((.03-J)/.015)if K is not None else 0.)if G==_K18 and D!=_ac and J is not None else 1.);bE=max(0.,bt,bw);bd=c(-br*(max(0.,bE-bz)+(bn-1.)*_b(o or 0.,.08,.12)*max(0.,bE-az._t[1])));V=1. if freshness==1. else max(0.,min(1.,0. if(bL:=_FF(freshness))is None else bL));bi,bC,bp,bm,aU,Q,I,Z,bB,aR=ue
 if bo is not None and aW is not None and(pt:=bo-aW-bC)>0. and(pw:=max(_b(bi-aW,-.02,.02),0. if p is None else _b(bp*bo-p,-.02,.02)*_b(r1/r0,1.,1.05)))>0.:aQ=c(-bm*pt*pw);B+=["LOW_MARGIN_PASSTHROUGH_DRAG"]*(pw>=.5)
 if(bj:=_f(C,_x))is not None and(bj>0. or(_f(m,_x)or 0.)>0.)and(ad:=_l(C))is not None and ad>0. and bj<=ad:B.append("SBC_MASKED_FCF")
 aM,aO,bf=_f(m,Z_[167]),_f(m,_bs),_f(m,_bw);td,A=aM if aM is not None else(aO or 0.)+(bf or 0.),aM is not None or aO is not None or bf is not None;ie,aZ,U,at,a=abs(_f(m,Z_[64])or 0.),_f(m,Z_[50]),_f(m,_ak),_f(m,Z_[168]),_liq(m);E=v if(v:=_c(m,_aT,_a0))is not None else None if P is None else(2. if m.get(Z_[6])==Z_[0]else 4.)*P
 if E is not None and(G!=_I or td>0. and ie>0. and not(A and a is not None and a>=td))and(ie>0. or td>0. or aZ is not None):
  L=max(at or E,U or 0.,0.);Y=A and a is not None and a>=td;bx=(a is None or not A and a<2.*ie or A and td-a>1.5*L)and(U is None or ie<=0. or U<2.*ie);af=max((x for x in(aZ if aZ is not None else E/ie if ie>0. else None,*(v/ie for v in(at,U)if v is not None and ie>0.))if x is not None),default=None);cg=1. if Y or not bx else max(I,c(-Q*max(0.,aU-max(0.,af))))if af is not None else max(I,c(-Q*aU))if min(E,E if P is None else P)<=0. and(U or 0.)<=0. and(at or 0.)<=0. and not(a is not None and a>(aO or 0.)and a>=-2.*(U or 0.))else 1.
  if A and not Y and a is not None and td-a>3.5*L:cg=min(cg,I if L<=0. else max(I,c(-Q*((td-a)/L-3.5))))
  av=cg
  if cg<1.:B.append("INTEREST_COVERAGE_DISTRESS")
 if G!=_I and(cx:=_f(m,_ap))is not None and cx>Z>0:
  ay=(P-e0)/(cx*r1)if P is not None and e0 is not None and r1 is not None and r1>0 else None;aG=None if E is None else E/ic if(ic:=_f(m,_br)or 0.)>0 else E/(cx*O)if O and O>0 else 0. if E<=0 else None;ag=aG if ay is None else ay if aG is None else ay+(min(ay,aG)-ay)*_b(-aG,-.02,0.)
  if ag is not None and(xg:=min(1.,max(0.,1.-ag/bB)))>0.:av*=c(-aR*xg*min(1.,(cx-Z)/.1));B+=["CAPEX_BLOAT_LOW_IROIC"]*(ay is None or ay<bB or aG<=.01)
 if G!=_I and(fm:=_f(C,_x))is not None and fm<-.15:av*=c(-1.5*(-.15-fm));B.append("FCF_BURN_DAMPER")
 if m.get(_aP)and(j:=_V5_GET[_ab](m,th))is not None:
  if G==_V and j>H:au=c(-.5*aJ*(j-H)/(1.-H));B.append("CYCLICAL_PEAK_MARGIN_HIGH")
  if G in(_K18,_V)and j>H and aB is not None and M is not None and(ig:=aB-M if G==_V else inv_gap(m,aB,M))>aK and(ex:=_b(d,.05,.1)*_b(-J,0.,.02)if G==_K18 and D!=_ac and d is not None and J is not None else 0.)<1.:au=min(au,c(-aJ*(1.-ex)*(j-H)/(1.-H)*min(1.,(ig-aK)/(bG-aK))));B.append("CYCLICAL_PEAK_INVENTORY_TRAP")
  elif j<=bk and(o or 0.)>0.:B.append(_a4)
 ax=cfg.get(_ar,{}).get(Z_[71])or{};bM,aP=valuation_payback_multiplier(m,K,ax)
 if ax.get(_au)and W>=1. and not m.get(Z_[74])and sy is not None and sy<-ax[Z_[43]]:
  bH=v if(v:=_f(C,_aJ))is not None else _k(C,_P,_aV,-1.)if _f(C,_aV)is not None or str(C.get(_aF)or"").upper()in("",_aY)else float(ax.get(Z_[44],.7))*(_f(C,_P)or 0.)
  if(bH or 0)>0 and(bb:=_f(m,Z_[149]))is not None and 0<=bb<=bH:W=1.+min(ax[Z_[150]],ax[Z_[119]]*-sy)
 if _ag in B and bq<=R:B[B.index(_ag)]=Z_[60]
 if G==_K18 and D!=_ac and S>0. and None not in(gm,d,fr:=_f(C,_x)):b+=.25*(1.-b)*min(1.,wp/S)*(_b(gm,.2,.6)*_b(min(d,K),0.,.25)*_b(fr,0.,.25)*max(_b(_c(m,_L,_aq)or 0.,0.,.5),_b(lc or 0.,0.,.5)*(1.-kw)if tier1_eligible else 0.))**.25
 sc=1e2*b*V*W*X*bd*aC*aQ*av*au*bM;e=m.get(Z_[34]);fh=_h(m);ib=0.
 if tier1_eligible and(e is True or type(e)in(int,float)and e>0 or Z_[3]in fh)and not(m.get(Z_[115])or sy is not None and sy>aV or m.get(Z_[28])or m.get(Z_[5])or m.get(Z_[74])or str(m.get(_bz)or _az).upper()!=_az or _ag in B or _ag in fh or J is not None and X<1. or au<1. or any(f.startswith((Z_[120],Z_[98]))or f in(Z_[12],Z_[45],Z_[78],Z_[99],Z_[121],Z_[188],Z_[79],_bi,_bf,Z_[1],"INTEREST_COVERAGE_DISTRESS","CASHFLOW_FLOAT_ANOMALY","FCF_BURN_DAMPER")for f in(*B,*fh))):ib=min(1.5,1.5*(1. if e is True or Z_[3]in fh and not e else float(e)));sc+=ib
 sc=min(99.999999,round(sc,6));return{_A:str(symbol or"").upper(),_u:G,"score":sc,"base":round(b,6),Z_[69]:D,_aR:0. if D==_ac else round(wp/S,6)if wp<S else float(S>0.),Z_[142]:{"growth":round(aF,6),Z_[70]:round(ac,6),"lead":round(T,6)},Z_[143]:{Z_[227]:W if W==1. else round(W,6),"sloan":X if X==1. else round(X,6),"wc":bd if bd==1. else round(bd,6),Z_[249]:aC if aC in(1.,ae)else round(aC,6),Z_[178]:V if V==1. else round(V,6),Z_[145]:aQ if aQ==1. else round(aQ,6),Z_[179]:av if av==1. else round(av,6),"cycle":au if au==1. else round(au,6)},_aS:F,_S:B,**({Z_[36]:aP}if aP else{}),**({Z_[113]:round(ib,4)}if ib>0. else{})}
CONFIDENCE6_AXES=Z_[192],Z_[193],Z_[194],Z_[195],Z_[49],Z_[196];SOURCE_VIEW_STATES=_aX,"AGING","STALE",Z_[160],Z_[225],Z_[126];ORD_NOW_NONE,ORD_EST_NONE=[Z_[199],_bE],[Z_[200],_bE];_a=lambda b,key:b.get(key)if b.get(key)is not None or not _I0(a:=b.get(_aj),Mapping)else a.get(key)
def confidence6(a):
 c=str(_a(a,_aF)or"").upper();l,i=a.get("cik"),str(a.get(_A)or"")
 if not c and _I0(l,int)and not _I0(l,bool)and l>0 and"."not in i:c=_aY
 elif not c and"."in i and(a.get(Z_[184])or a.get(Z_[116])or a.get(_aH)or a.get(_u)):c=_be
 s=str(a.get(_B)or"").upper();st=_a(a,"stale")is True;n=_T if st or"PROXY"in s else _af if c==_aY else _R if c or _I0(a.get(_aH),Mapping)and bool(a.get(_aH))else _T;e,q=str(a.get(Z_[97])or"").upper(),_FF(a.get(_ah));h=(_af if q is not None and q>0 else _R)if e==Z_[42]else _T if e else _av;o,gm=str(a.get(_bz)or _az).upper(),_f(a,_E)
 if gm is None and _I0(a.get(_aj),Mapping):gm=_f(a[_aj],_E)
 b=_T if o!=_az else _R if _h(a)&{Z_[1],_bi,_bf}or gm is None or gm<.4 else _af;d=str(a.get(_bG)or a.get(Z_[77])or"").upper();t=cp.parse_iso_day(str(a.get("as_of")or a.get("asof")or"")[:10])or date.today();qd=cp.parse_iso_day(str(_a(a,Z_[253])or _a(a,Z_[151])or _a(a,Z_[170])or _a(a,"filed")or"")[:10]);ra=(t-qd).days if qd is not None else None;j=0 if ra is not None and-7<=ra<0 else ra;g=d if d in SOURCE_VIEW_STATES else"STALE"if st else(_aX if 0<=j<=135 else"AGING"if 0<=j<=270 else"STALE"if j>270 else _az)if j is not None else _aX if c and _a(a,"stale")is False else"AGING"if c else _az;m=str(a.get('phase')or a.get(Z_[216])or"").upper();p=a.get(_bx)
 if not m:f=_av if st else(_af if 0<=j<=135 else _R if 0<=j<=270 else _T if j>270 else _av)if j is not None else _R if c else _av
 elif"BROKEN"in m:f=_T
 else:rd=cp.parse_iso_day(str(p or"")[:10]);f=_af if rd is not None and rd>=t else _R
 k=_af if _I0(l,int)and not _I0(l,bool)and l>0 else _R if"."in i and(a.get(Z_[116])or a.get(Z_[184])or c==_be)else _T;return dict(zip(CONFIDENCE6_AXES,(n,h,b,g,f,k)))
def _d(c,currency):b=str(currency or"USD").upper();a="$"if b=="USD"else f"{b} ";return f"{a}{c/1e9:.1f}B"if c>=1e9 else f"{a}{c/1e6:.1f}M"
_zp=lambda x:"0%"if round(x*100)==0 else f"{x*100:+.0f}%"
def order_claims(l):
 a=l.get(Z_[180])if _I0(l.get(Z_[180]),Mapping)else{};e=_FF(a.get(Z_[181]));i=_FF(a.get("yoy")if a.get("yoy")is not None else _a(l,_L));g=""if i is None else f"（YoY {_zp(i)}）";c=l.get(_aE)if _I0(l.get(_aE),Mapping)else{};b=_FF(c.get(Z_[181]))
 if str(a.get("kind")or"").upper()==Z_[111]or _a(l,"stale")is True or"PROXY"in str(l.get(_B)or"").upper():h=list(ORD_NOW_NONE)
 elif e is not None and e>0:j="RPO"if str(a.get("kind")or"RPO").upper()=="RPO"else Z_[130];h=[f"{j} {_d(e,a.get('currency'))}{g}",_aQ]
 elif b is not None and b>0:h=[f"預收/遞延 {_d(b,c.get('currency'))}",_aQ]
 elif i is not None:h=[f"RPO 年增 {_zp(i)}",_aQ]
 else:h=list(ORD_NOW_NONE)
 f=l.get(Z_[72])if _I0(l.get(Z_[72]),Mapping)else{};d=_FF(f.get(Z_[89]));k=[f"分析師共識營收 {_zp(d)}（推論，非已簽約訂單）",Z_[182]]if d is not None and-1.<d<10. else list(ORD_EST_NONE);return{Z_[245]:h,Z_[246]:k}
def serenity_evidence(e):
 b=confidence6(e);c:dict[str,Any]={**order_claims(e),"c6":[b[a]for a in CONFIDENCE6_AXES]};d=str(e.get(_bG)or e.get(Z_[77])or"").upper()
 if d in SOURCE_VIEW_STATES:c["sv"]=d
 return c
