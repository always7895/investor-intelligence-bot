#!/usr/bin/env python3
"Bottleneck Top20 v3: SEC-only layer ranker and corporate actions (v19.0.0)."
from __future__ import annotations;_A,_B,_C,_D,_E,_F,_G,_H,_I,_J,_K,_L,_M,_N,_O,_P,_Q,_R,_S,_T,_U,_V,_W,_X,_Y,_Z,_a,_b,_c,_e,_f,_g,_h,_i,_j,_k,_m,_n,_p,_q,_r,_t,_v,_w,_x,_y,_z,_aa,_ac,_ae,_af,_ag,_ah,_ai,_aj,_ak,_al='currency','expected_close','fundamentals','id','leopold','corporate_action','exchange_ratio','facts','revenue_yoy_prev','schema_version','shares_per_share','target_market','ALL_STOCK','CASH','CLOSED','announced_on','cash_per_share','chain_rank','filing','flags','form','gross_margin_change','rank','role','rpo_yoy','units','val','end','symbol','filed','kind','target_symbol','status','layer','source_url','entries','revenue_yoy','review_by','unit','distribution_date','related_symbol','score','source_date','start','MIXED','PENDING','acquirer_symbol','CORPORATE_ACTION_ENTRY_FIELDS','DISTRIBUTION','chain_weights','config/bottleneck-layers-v3.json','explosiveness','leopold_constraint','leopold_constraint_zh','long_weight','related_market','shares_yoy'
import json,math,statistics,sys,urllib.parse
from datetime import date,datetime,timedelta,timezone
from pathlib import Path
from urllib.parse import urlparse,urlsplit
import re
ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT/"scripts"))
import core_primitives as cp
LAYERS=ROOT/_af
_leopold_path=lambda:ROOT/"data/cache/leopold_13f_t10_latest.json"
SERENITY,TICKERS=ROOT/"data/cache/serenity_signals_latest.json",ROOT/"data/cache/v21/company_tickers_exchange.json"
COMPANYFACTS="https://data.sec.gov/api/xbrl/companyfacts/CIK{cik:010d}.json"
REVENUE_TAGS=cp.REVENUE_TAGS
GROSS_TAGS,COST_TAGS,RPO_TAGS,SHARES_TAGS,DILUTED_SHARES_TAG=cp.GROSS_TAGS,cp.COST_TAGS,cp.RPO_TAGS,cp.SHARES_TAGS,cp.DILUTED_SHARES_TAG
DEI_COVER_MAX_LAG_DAYS,TOP_N,MAX_PER_LAYER=105,20,5
DEFAULT_CHAIN_WEIGHTS,CHAIN_WEIGHT_FALLBACK,FUND_WEIGHT_CAP,FUND_LEAD_MAX,STALE_13F_DAYS,TRIM_FACTOR,HEDGE_FACTOR,TRIM_CUT,HEDGE_RATIO={1:1.,2:1.,3:.85,4:.9,5:.8,6:.6,7:.5},.6,.3,.3,200,.5,.75,.5,.5
utc_now,iso,load_json=lambda:cp.utc_now(floor_sec=True),cp.utc_iso,lambda path:json.loads(path.read_bytes().decode())
clip=lambda value,low,high:0. if value is None or not math.isfinite(value)else max(0.,min(1.,(value-low)/(high-low)))
_fact_revision_key,_fact_operand,_latest_facts,_canonical_day,_near=cp.fact_revision_key,cp.fact_operand,cp.latest_facts,cp.canonical_day,cp.near_period
_iso_end,_finite,_req,_try=lambda row:_canonical_day(row.get(_b)),lambda value:cp.finite_float(value,allow_str=True),cp.req,cp.try_do
cik_index=lambda:{a:b for b,a,_,_ in cp.iter_sec_tickers(load_json(TICKERS))}
def _quarter_series(facts,tags):
 g,q,h=[],[],{};(lo,hi),i,aa=cp.Q4_NEIGHBOUR_BOUNDS,cp._day_ord,facts.get(_H,{})
 for c,x in tags:
  for f,ad in aa.get(c,{}).get(x,{}).get(_Z,{}).items():b=cp.scan_unit_quarter_buckets(ad,f);q.append((c,x,f,*b));h.setdefault((c,f),[]).extend(b[3])
 for c,x,f,a,l,j,n,d in q:
  a.update(cp.derive_q4_candidates(a,n,j,d,f))
  if len(h[c,f])>len(n):
   for e,q4 in cp.derive_q4_candidates(a,h[c,f],j,d,f).items():
    if e not in a and q4[_a]>0:
     w=[r[_a]for k,r in a.items()if 65<=abs(i(k)-i(e))<=125 and r[_a]>0]
     if not w or all(lo*nb<=q4[_a]<=hi*nb for nb in w):a[e]=q4
  a.update(cp.derive_q2_q3_candidates(a,l,j,d,f))
  if l:
   o={r[_w]:r for r in a.values()if not r.get("derived")and r.get(_w)}
   for m,p in cp.derive_q1_candidates(a,l,d,f).items():
    ac=p[_a]
    if ac>0:
     z,q2=_near(a,m,91),o.get(date.fromordinal(i(m)+1).isoformat());w=[v for v in(z[_a]if z else None,q2[_a]if q2 else None)if v is not None and v>0]
     if not w or any(lo*nb<=ac<=hi*nb for nb in w):a[m]=p
  a.update(cp.derive_ytd_gap_candidates(a,l,j,n,d,f))
  # five quarters prove a growth rate; a margin needs only the newest quarter and the one a year ago (a young company's first 10-Q holds both)
  if len(a)>=(2 if tags in(GROSS_TAGS,COST_TAGS)else 5):g.append((f"{c}:{x}",f,a))
 if len(g)<=1:return(g[0][0],g[0][2])if g else(None,{})
 ab=date.fromordinal(max(i(max(s))for _,_,s in g)-100).isoformat();t=[(nm,u,s)for nm,u,s in g if max(s)>=ab];y=lambda s,u:bool(cp.quarters_of({e:r[_a]for e,r in s.items()if r.get(_p)==u},max(s)));newest=max((max(s)for n,_,s in t if"Including"not in n),default="");nm,_,ae=t[0]if len(t)==1 else max(t,key=lambda it:(it[1]=="USD",y(it[2],it[1]),(cp.ttm_sum(it[2])or 0.)*(.5 if"Including"in it[0]and newest>=max(it[2])else 1.),-g.index(it)));return nm,ae
def _instant_series(facts,tags):
 for h,i in tags:
  for f,d in facts.get(_H,{}).get(h,{}).get(i,{}).get(_Z,{}).items():
   a=set();b={r[_b]:r for r in _latest_facts(d,duration=False,conflicted_ends=a,sort_output=False)}
   for r in d:
    if not isinstance(r,dict)or not _iso_end(r)or r.get(_e)is not None or r[_b]in a or(v:=cp.finite_float(r.get(_a)))is None:continue
    c=b.get(r[_b])
    if c is not None and c[_e]is not None:continue
    g={**r,_e:None}
    if c is not None and c[_a]!=v:b.pop(r[_b]);a.add(r[_b])
    else:b[r[_b]]=max(c,g,key=_fact_revision_key)if c else g
   if b:return f"{h}:{i}",[{**b[e],_p:f}for e in sorted(b)]
 return None,[]
def _d(x):a,k=min((abs(x*q/p-1),p/q)for p in range(1,21)for q in range(1,21)if p!=q)if x and x>0 else(1,1);return k if a<=.02 and abs(math.log(k))>=math.log(1.15)else None
def _by_end(facts,tag,dur=None):
 a,od={},cp._day_ord
 for r in sorted((r for b in facts.get(_H,{}).get(tag[0],{}).get(tag[1],{}).get(_Z,{}).values()for r in b if isinstance(r,dict)),key=lambda r:str(r.get(_e,""))):
  if(cp.finite_float(r.get(_a))or 0)>0 and _canonical_day(r.get(_b))and(not dur or _canonical_day(r.get(_w))and dur[0]<=od(r[_b])-od(r[_w])<=dur[1]):a.setdefault(r[_b],[]).append(r)
 return a
_l=lambda rows:rows[-1][_a]/rows[0][_a]if rows and str(rows[-1].get(_e))>str(rows[0].get(_e))else None
def split_adjusted_shares(facts,latest,events=()):
 od,k,g,a,f,o=cp._day_ord,1.,"","",False,lambda n:f"{n//10000:04d}-{n//100%100:02d}-{n%100:02d}";i,c,s,t,q=map(_by_end,[facts]*5,(SHARES_TAGS[0],DILUTED_SHARES_TAG,*cp.SPLIT_TAGS),(0,(80,100),(80,100),0,0));m=lambda ser,end,lo,hi:min((e for e in ser if lo<=od(end)-od(e)<=hi),key=lambda e:abs(od(end)-od(e)-365),default=None);d1=min((e for e in i if 0<=od(e)-od(latest)<=DEI_COVER_MAX_LAG_DAYS),default=None);d0,w0=d1 and m(i,d1,300,430),latest in c and m(c,latest,345,385);dr=i[d1][-1][_a]/i[d0][-1][_a]if d0 else None;wr=c[latest][-1][_a]/c[w0][0][_a]if w0 else None;lo,hi=(d0,d1)if d0 else(w0,latest);h=[e for e in events if lo and lo<o(e[0])<=hi];r=math.prod(e[1]/e[2]for e in h)
 if w0 and(kd:=_d(_l(c[w0]))):
  p=[_l(s.get(w0)),_l(t.get(w0)),*(x[-1][_a]for x in q.values()),h and r]
  if kd<1 or any(x and abs(x/kd-1)<=.025 for x in p)or not s and dr and abs(dr/kd-1)<=.08:k,g,a,f=kd,c[w0][-1][_e],c[w0][0][_e],True
 for x in q.values()if k==1 and lo else():
  kt=_d(x[-1][_a])
  if kt and lo<x[-1][_b]<=hi and any(y and abs(y/kt-1)<=.12 for y in(dr,wr)):k,g,a=kt,x[-1][_b],x[-1][_b]
 if k==1 and h and r!=1 and(dr or wr)and(r<1 or max(dr or 0,wr or 0)>=.75*r):k,g=_d(r)or r,o(min(e[0]for e in h));a=g
 n=[(ser[e1][-1][_a],ser[e0][-1][_a]*q,b)for ser,e1,e0,q,b in((i,d1,d0,k if d0 and(d0<=a if f else d0<a)else 1,"OUTSTANDING"),(c,latest,w0,k if w0 and str(c[w0][-1].get(_e))<g else 1,"DILUTED_WEIGHTED_AVERAGE"))if e0];(o1,d),o0=max((x[0],x[2])for x in n)if n else(0,None),n[0][1]if len(n)>1 and(n[1][0]<n[0][0]or n[1][0]==n[0][0]<.95*n[1][1])else max((x[1]for x in n),default=1);sy=o1/o0-1 if n else None # convertibles already in the diluted count do not dilute twice; a loss year's anti-dilution must not hide an ATM
 if k!=1:return sy,d,["STOCK_SPLIT_ADJUSTED"if k>1 else"REVERSE_SPLIT_ADJUSTED"]
 return(None,None,["SHARE_COUNT_DISCONTINUITY"])if sy is not None and sy<=-.4 else(sy,d,[])
def _wk_yoy(cur,ago):d=[cp._day_ord(r[_b])-cp._day_ord(r[_w])+1 if cp.canonical_day(r.get(_w))and cp.canonical_day(r.get(_b))else 0 for r in(cur,ago)];return cur[_a]/ago[_a]*(d[1]/d[0]if all(80<=x<=105 for x in d)and abs(d[0]-d[1])>=5 else 1.)-1
def sec_fundamentals(ticker,cik,facts,*,revenue_series=None,split_events=()):
 af,a=revenue_series if revenue_series is not None else _quarter_series(facts,REVENUE_TAGS)
 if not a or not(w:=_near(a,c:=max(a),364))or not(w[_a]>0):return None
 # A total-revenue tag too new to form a series, but larger for this quarter, proves the chosen tag is one revenue line (APLD).
 total=cp.scan_unit_quarter_buckets(facts.get("facts",{}).get("us-gaap",{}).get("Revenues",{}).get("units",{}).get(a[c].get("unit"),[]),"")[0]
 if len(total)<5 and c in total and total[c]["val"]>1.02*a[c]["val"]:return None
 p,h,o=cp._day_ord,a[c],_near(a,c,91);n=_near(a,o[_b],364)if o else None;ae,v=_wk_yoy(h,w),_wk_yoy(o,n)if o and n and n[_a]>0 else None;l,u,f=_quarter_series(facts,GROSS_TAGS)[1],_quarter_series(facts,COST_TAGS)[1],_instant_series(facts,RPO_TAGS)[1];same=lambda s,e:e in s and not((i:=s[e].get(_w))and(j:=a[e].get(_w))and abs(p(i)-p(j))>10);s=lambda end:None if not end or end not in a or same(l,end)and cp.is_synthetic_full_gm(l[end][_a],a[end][_a],same(u,end)and cp.pos_float(u[end][_a])is not None)else cp.gross_margin_from(a[end][_a],l[end][_a]if same(l,end)else None,u[end][_a]if same(u,end)else None);gm,k=s(c),s(w.get(_b));x,b=(f[-1][_a]/ad[-1][_a]-1,ad[-1])if len(f)>=2 and(ad:=[r for r in f if abs(p(f[-1][_b])-p(r[_b])-365)<=45])and ad[-1][_a]>0 else(None,None);x=x if x is None or f[-1][_a]>=.03*(cp.ttm_sum(a,c,125)or 4*h[_a])else None;m,j,i=split_adjusted_shares(facts,c,split_events);ac=cp.quarters_of({e:r[_a]for e,r in a.items()if r.get(_p)==h[_p]},c);y,d=facts.get(_H)or{},{}
 if any(q in y and tg in y[q]for q,tg in cp.FL_TAGS):
  g=sum(q["revenue"]for q in ac)if ac else cp.ttm_sum(a,c,125);aa,ab,z=(cp.ttm_sum(_quarter_series(facts,tg)[1],c,125)for tg in(cp.CFO_TAGS,cp.CAPEX_TAGS,cp.FL_TAGS));t=max(0.,abs(z)-.05*g)if z is not None and g and g>0 else 0.
  if aa is not None and(ab is not None or z is not None):d["fcf_ttm"]=aa-abs(ab or 0.)-t
  if t>0:d[_T]=["FINANCE_LEASE_CAPEX_DEDUCTED"]
 return{"source":"SEC EDGAR XBRL companyfacts",_j:COMPANYFACTS.format(cik=cik),"revenue_tag":af,"quarter":h.get("fp"),"quarter_end":h.get(_b),_e:h.get(_e),_U:h.get(_U),"revenue":h[_a],"revenue_unit":h[_p],_m:ae,_I:v,"revenue_operands":h.get("operands",[_fact_operand(h,h[_p])]),"gross_margin":gm,_V:gm-k if gm is not None and k is not None else None,_Y:x,_al:m,"shares_basis":j,"shares_flags":i,"rpo":f[-1][_a]if f else None,"rpo_unit":f[-1][_p]if f else None,"rpo_end":f[-1][_b]if f else None,"rpo_filed":f[-1][_e]if f else None,"rpo_prior_filed":b[_e]if b else None,"rpo_prior":b[_a]if b else None,"rpo_prior_end":b[_b]if b else None,**({"revenue_quarters":ac}if ac else{}),**d}
capture_score=lambda fund:(0.,{})if not fund else((c:=fund.get(_m),e:=fund.get(_I)),a:={_m:(12,clip(c,0.,1.)if c is not None else None),"acceleration":(6,clip(c-e,-.2,.3)if c is not None and e is not None else None),"margin_expansion":(6,clip(fund.get(_V),-.05,.1)if fund.get(_V)is not None else None),"backlog_growth":(6,clip(fund.get(_Y),0.,.5)if fund.get(_Y)is not None else None)},(b:=sum(w for w,v in a.values()if v is not None),d:=sum(w*v for w,v in a.values()if v is not None)),(30*d/b if b else 0.,{k:round(w*v,2)for k,(w,v)in a.items()if v is not None}))[-1]
chain_weights=lambda layers_doc:(b:=dict(DEFAULT_CHAIN_WEIGHTS),[b.__setitem__(a[0],a[1])for k,v in(layers_doc.get(_ae)if isinstance(layers_doc,dict)and isinstance(layers_doc.get(_ae),dict)else{}).items()if(a:=_try(lambda k=k,v=v:(int(k),_finite(v)),None,(TypeError,ValueError)))and a[0]in b and a[1]is not None and 0.<=a[1]<=1.],b)[-1]
_u=lambda value:_try(lambda:date.fromisoformat(str(value)[:10]),None,(TypeError,ValueError))
direction_factor=lambda pos:(p:=pos or{},(a:=_finite(p.get("prior_shares")),e:=_finite(p.get("shares_change")),d:=_finite(p.get("put_notional_usd")),lv:=_finite(p.get("long_value_usd"))),c:=a is not None and e is not None and a>0 and e/a<=-TRIM_CUT,b:=d is not None and lv is not None and lv>0 and d>=HEDGE_RATIO*lv,((TRIM_FACTOR if c else 1.)*(HEDGE_FACTOR if b else 1.),[*("TRIM"for _ in(1,)if c),*("HEDGED"for _ in(1,)if b)]))[-1]
effective_13f_weight=lambda pos,filing,now:(0.,None)if not pos else(0.,"STALE_13F")if(a:=_u((filing or{}).get("period")))is not None and(now.date()-a).days>STALE_13F_DAYS else(max(0.,_finite(pos.get(_aj))or 0.)*min(1.,(1. if(f:=_finite(pos.get("currency_factor")))is None else clip(f,0.,1.))*direction_factor(pos)[0]),None)
fund_lead_part=lambda w_eff:FUND_LEAD_MAX*math.sqrt(clip(w_eff,0.,FUND_WEIGHT_CAP))
layer_fund_weight=lambda rows,filing,now:(ps:=[a for r in rows if(a:=r.get(_E))],(sum(_finite(p.get(_aj))or 0. for p in ps),sum(effective_13f_weight(p,filing,now)[0]for p in ps)))[-1]
# Serenity post leads were retired in v14.5.1, so the company lead is the 13F part alone
company_lead=lambda pos,filing,now:fund_lead_part(effective_13f_weight(pos,filing,now)[0])*20 if pos else 0.
NO_QUOTE={"price_state":"NO_QUOTE","no_quote_branch_v1":True,"source_rights":"SEC_ONLY_NO_APPROVED_PRICE"}
def build(fetch,now,with_news=False,*,ciks=None,fundamentals=None,leopold=None):
 # Price, size and news scrapers are retired, so every SEC-bound row takes the B34 NO_QUOTE branch
 o=load_actions(today=now.date());ad,af=pending_targets(o),public_notes(o,asof=now.date());a=cp.apply_pool(ROOT,load_json(LAYERS));ak,by=a["layers"],chain_weights(a);q={m[_c].upper():m[_W]for m in(cp.load(ROOT)or{"members":[]})["members"]};aq=leopold if leopold is not None else(cp.safe_read_json(L)if(L:=_leopold_path()).exists()else None)or{"positions":[],_S:None};bd={r["ticker"]:r for r in aq["positions"]if r.get("ticker")}if aq.get("refresh_status")!="PARTIAL"else{};bm=cik_index()if ciks is None else ciks;fundamentals=fundamentals or(lambda s,c:sec_fundamentals(s,c,f)if(f:=_try(lambda:json.loads(fetch(COMPANYFACTS.format(cik=c))),None))else None);b,au,g,t,aa={},aq.get(_S),[],[],[]
 for l in ak:
  for c in l["capturers"]:
   h=c[_c]
   if h in b:continue
   bp=bm.get(h)if"."not in h else None;b[h]={_c:h,"name":c.get(_X),_i:l[_D],_X:c[_X],"role_zh":c.get("role_zh"),"role_source":{"url":c[_j],"date":c[_v]},_C:fundamentals(h,bp)if bp else None,"market":dict(NO_QUOTE)if bp else None,_E:bd.get(h),**({_F:af[h]}if h in af else{})}
 for l in ak:ag=[c for c in b.values()if c[_i]==l[_D]];fs=[c[_C]for c in ag if c[_C]];bg=[f[_m]for f in fs if f.get(_m)is not None];aw=[f[_m]-f[_I]for f in fs if f.get(_m)is not None and f.get(_I)is not None];be,fw=layer_fund_weight(ag,au,now);bk=statistics.median(bg)if bg else None;a4=statistics.median(aw)if aw else None;g.append({_D:l[_D],"name_zh":l["name_zh"],"chain":l["chain"],_R:l[_R],_ah:l[_ah],_ai:l.get(_ai),"heat":round(10*clip(bk,0.,.8)+5*clip(a4,-.15,.25)+5*clip(fw,0.,.3),2),_ag:round(35*by.get(l[_R],CHAIN_WEIGHT_FALLBACK)+25*clip(fw,0.,.4)+20*clip(a4,-.15,.25),1),"companies":len(ag),"median_revenue_yoy":bk,"median_acceleration":a4,"fund_13f_weight":round(be,4),"fund_13f_weight_effective":round(fw,4)})
 a5={r[_D]:r["heat"]for r in g};g.sort(key=lambda r:-r[_ag])
 for rk,r in enumerate(g,1):r[_W]=rk
 for c in b.values():
  ca={_F:c[_F]}if _F in c else{}
  if(ao:=ad.get(c[_c]))is not None:aa.append({_c:c[_c],"reasons":["DEAL_PENDING_TARGET"],"reason_zh":"併購待完成，暫不納入排行","acquirer":ao[_z],_f:ao[_f],"ratio":ao[_G],_B:ao[_B],_j:ao[_j],**ca});continue
  n=c[_C]or{};a1=n.get(_al);y=[]if c["market"]else["HISTORY_OR_LINEAGE_UNVERIFIED"]
  if a1 is not None and a1>=.2:y.append("DILUTION_BLOCK")
  if y:aa.append({_c:c[_c],"reasons":y,**ca});continue
  ac,bn=capture_score(c[_C]);at=company_lead(c[_E],au,now);lh=a5.get(c[_i],0);bc=0 if a1 is None else 4 if a1>.15 else 2 if a1>.05 else 0;a7=1e2-15-10.;c.update(long_term_return=None,archetype="SEC_NO_QUOTE_UNKNOWN_CAP",direction_reason=direction_factor(c[_E])[1],score=round(max(0.,(lh+ac+at-bc)*1e2/a7),1),score_parts={"layer_heat":lh,"capture":round(ac,2),"capture_detail":bn,"lead":round(at,2),"confirmation":None,"size":None,"penalty":bc,"no_quote_method":"B34_SEC_ONLY_EXPLICIT_NO_QUOTE_V1","renorm_denominator":a7});t.append(c)
 t.sort(key=(lambda c:(q.get(c[_c].upper(),10**6),-c[_t],c[_c]))if q else lambda c:(-c[_t],c[_c]));ba,s,ah=[],{},[]
 for c in t:
  if len(ba)<TOP_N and(q or s.get(c[_i],0)<MAX_PER_LAYER):ba.append(c);s[c[_i]]=s.get(c[_i],0)+1
  else:ah.append(c)
 for rk,c in enumerate(ba,1):c[_W]=rk
 return{"schema":"v213-bottleneck-top20-v3","generated_at":iso(now),"method":"bottleneck-explosion-v3-sec-no-quote","leads":{_E:{_S:au,"caveat":aq.get("caveat")}},"layers_source":_af,"top":ba,"industries":g,"watch":[{_c:c[_c],_t:c[_t],_i:c[_i]}for c in ah[:10]],"all_scores":[{_c:c[_c],_t:c[_t],_i:c[_i],"archetype":c["archetype"],"parts":c["score_parts"]}for c in t],"excluded":aa}
DEFAULT_CONFIG,REGISTRY_FIELDS=ROOT/"config"/"corporate-actions-v1.json",frozenset({_J,_k})
ENTRY_FIELDS=frozenset({_L,_g,"acquirer_market",_z,_f,_G,_Q,_A,_P,_B,_h,"status_on",_j,_v,_n})
DISTRIBUTION_FIELDS=frozenset({_L,_g,_f,_h,_q,_ak,_r,_K,_j,_v,_n})
SYMBOL,CLOSE,MAX_FILE=re.compile(r"[A-Z0-9][A-Z0-9.-]{0,14}\Z"),re.compile(r"(?:20\d{2}-(?:H[12]|Q[1-4])|(?:(?:first|second) half of|mid) calendar year 20\d{2})\Z"),256*1024
_pairs=lambda items:(a:={},[(_req(k not in a,"CORPORATE_ACTION_DUPLICATE_JSON_KEY"),a.__setitem__(k,v))for k,v in items],a)[-1]
_json,_ca_day,_finite_positive=lambda raw,bound:(_req(len(raw)<=bound,"CORPORATE_ACTION_INPUT_TOO_LARGE"),json.loads(raw.decode(),object_pairs_hook=_pairs,parse_constant=lambda _:(_ for _ in()).throw(ValueError("NONFINITE_JSON"))))[-1],lambda value:d if(d:=cp.parse_iso_day(value))is not None else(_ for _ in()).throw(ValueError("CORPORATE_ACTION_BAD_DATE")),lambda v:cp.pos_float(v)is not None
_filing_url,load_actions=lambda value:isinstance(value,str)and len(value)<=400 and all(ord(c)>=33 for c in value)and bool((p:=_try(lambda:urlparse(value)))and p.scheme=="https"and p.hostname=="www.sec.gov"and not p.username and not p.password and p.port is None and not p.query and not p.fragment and re.fullmatch(r"/Archives/edgar/data/\d{1,10}/\d{18}/[A-Za-z0-9_.-]+\.html?",p.path)),lambda path=None,*,today=None:_settle(load_actions_bytes((p:=Path(DEFAULT_CONFIG if path is None else path)).read_bytes(),today=today),p.resolve().parents[1],today or date.today())
_ENDS={}
def _settle(doc,root,today):
 """A pending deal is over for every reader once the target's own filings say so (merger_end), before anybody edits the registry."""
 ends=cp.stat_memo(root/"data/cache/sec_filings/latest.json",_ENDS,4,lambda f:{s:[x for x in r["me"]if x[1]in("CLOSED","TERMINATED")]for s,r in(((cp.safe_read_json(f)or{}).get("payload")or{}).get("records")or{}).items()if isinstance(r,dict)and r.get("me")},{})
 for e in doc["entries"]:
  if e["status"]=="PENDING"and(x:=next((x for x in ends.get(e["target_symbol"],())if e["announced_on"]<x[0]<=today.isoformat()),None)):e.update(status=x[1],status_on=x[0],flags=[])
 return doc
# CE-V14-35: pending targets may list on any registered market, not only US
_action_markets=lambda:{"US",*(m["code"]for m in cp.markets_registry().values())}
_o=lambda raw,second,c_sym,c_mkt,c_self:[_req(isinstance(raw[k],str)and bool(SYMBOL.fullmatch(raw[k])),c_sym)for k in(_g,second)]and _req(raw[_g]!=raw[second],c_self)or _req(raw[_L]in(m:=_action_markets())and raw[second.replace("_symbol","_market")]in m,c_mkt)
def load_actions_bytes(raw,*,today=None):
 for r in(_req(type(raw)is bytes,"CORPORATE_ACTION_BYTES_REQUIRED"),e:=_json(raw,MAX_FILE),_req(isinstance(e,dict)and set(e)==REGISTRY_FIELDS and type(e[_J])is int and e[_J]==1 and isinstance(e[_k],list),"CORPORATE_ACTION_SCHEMA"),_req(len(e[_k])<=200,"CORPORATE_ACTION_LIMIT"),today:=date.today()if today is None else today,_req(isinstance(today,date),"CORPORATE_ACTION_CLOCK"),(b:=[],d:=set(),c:=set()),e[_k])[-1]:
  if(_req(isinstance(r,dict),_aa),r.get(_f)==_ac)[-1]or(_req(set(r)==ENTRY_FIELDS,_aa),_o(r,_z,"CORPORATE_ACTION_SYMBOL","CORPORATE_ACTION_MARKET_UNSUPPORTED","CORPORATE_ACTION_SELF_DEAL"),_req(r[_f]in(_M,_N,_x),"CORPORATE_ACTION_KIND"),_req(r[_h]in(_y,_O,"TERMINATED"),"CORPORATE_ACTION_STATUS"),_req(_filing_url(r[_j]),"CORPORATE_ACTION_SOURCE"),(l:=_ca_day(r[_P]),h:=_ca_day(r["status_on"]),g:=_ca_day(r[_v]),a:=_ca_day(r[_n])if r[_n]is not None else None),_req(h>=l and g>=h and(a is None or a>=l),"CORPORATE_ACTION_CHRONOLOGY"),(f:=r[_B],i:=r[_G],j:=r[_Q]),_req(isinstance(f,str)and(bool(CLOSE.fullmatch(f))or cp.canonical_day(f)),"CORPORATE_ACTION_CLOSE_WINDOW"),_req(_finite_positive(i)if r[_f]in(_M,_x)else i is None,"CORPORATE_ACTION_RATIO"if r[_f]in(_M,_x)else"CORPORATE_ACTION_CASH_RATIO"),_req(_finite_positive(j)and isinstance(r[_A],str)and bool(re.fullmatch("[A-Z]{3}",r[_A]))if r[_f]in(_N,_x)else j is None and r[_A]is None,"CORPORATE_ACTION_CASH"if r[_f]in(_N,_x)else"CORPORATE_ACTION_ALL_STOCK_CASH"),((_req(r[_g]not in d,"CORPORATE_ACTION_DUPLICATE_PENDING_TARGET"),d.add(r[_g]))if r[_h]==_y else None,b.append({**r,_T:(["REVIEW_DATE_UNSET"]if a is None else["REVIEW_OVERDUE"]if a<today else[])if r[_h]==_y else[]}))if(not g>today)else None,False)[-1]:
   if(_req(set(r)==DISTRIBUTION_FIELDS,"CORPORATE_ACTION_DISTRIBUTION_FIELDS"),_req(r[_h]==_O,"CORPORATE_ACTION_DISTRIBUTION_NOT_CLOSED"),_o(r,_r,"CORPORATE_ACTION_DISTRIBUTION_SYMBOL","CORPORATE_ACTION_DISTRIBUTION_MARKET","CORPORATE_ACTION_DISTRIBUTION_SELF"),_req(_finite_positive(r[_K])and r[_K]<=10000,"CORPORATE_ACTION_DISTRIBUTION_RATIO"),_req(_filing_url(r[_j]),"CORPORATE_ACTION_DISTRIBUTION_SOURCE"),(dd:=_ca_day(r[_q]),sd:=_ca_day(r[_v]),rv:=_ca_day(r[_n])if r[_n]is not None else None),_req(sd>=dd and(rv is None or rv>=dd),"CORPORATE_ACTION_DISTRIBUTION_CHRONOLOGY"),sd>today)[-1]or(k:=(r[_g],r[_q],r[_r]),_req(k not in c,"CORPORATE_ACTION_DUPLICATE_DISTRIBUTION"),c.add(k),b.append({**r,_T:[]}),False)[-1]:continue
   continue
 return{_J:1,_k:b}
FORMS=frozenset({"425","DEFM14A","PREM14A","S-4","SC TO-T","SC 14D9"})
pending_targets=lambda doc:{e[_g]:e for e in doc[_k]if e[_h]==_y}
def public_notes(doc,*,asof):
 """One note per symbol: its own pending sale, else a pending purchase, else a completed distribution (MOD is both sold and a past parent)."""
 pending=[(e,{k:e[k]for k in(_g,_z,_f,_h,_G,_Q,_A,_B,_j)})for e in doc[_k]if e[_h]==_y and _ca_day(e[_P])<=asof]
 closed=[(e,distribution_note(e))for b in completed_distributions(doc,asof=asof).values()for e in b];notes={}
 for side,rows in(_g,pending),(_z,pending),(_g,closed),(_r,closed):
  for e,note in rows:notes.setdefault(e[side],note)
 return notes
completed_distributions=lambda doc,*,asof=None:(a:={},[a.setdefault(e[_g],[]).append(e)for e in doc[_k]if e[_f]==_ac and e[_h]==_O and(asof is None or _ca_day(e[_q])<=asof)],{k:sorted(v,key=lambda x:(x[_q],x[_r]))for k,v in a.items()})[-1]
distribution_note=lambda entry:{k:entry[k]for k in(_L,_g,_f,_h,_q,_ak,_r,_K,_j,_v,_n)}
merger_rows=lambda recent,today,days=30:(_req(isinstance(recent,dict),"CORPORATE_ACTION_SEC_RECENT"),b:=[recent.get(k)for k in(_U,"filingDate","accessionNumber","primaryDocument")],_req(not any(not isinstance(x,list)for x in b)and len({len(x)for x in b})==1,"CORPORATE_ACTION_SEC_COLUMNS"),(c:=today-timedelta(days=days),d:=[]),[(_req(all(isinstance(v,str)and len(v)<=120 for v in(g,f)),"CORPORATE_ACTION_SEC_ROW"),d.append((e,a,g,f)))for e,a,g,f in zip(*b)if e in FORMS and c<=_ca_day(a)<=today],d)[-1]
