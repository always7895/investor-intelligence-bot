#!/usr/bin/env python3
"""Bottleneck Top20 v3: SEC-only layer ranker and corporate actions (v16.0.0)."""
from __future__ import annotations
import json,math,statistics,sys,urllib.parse
from datetime import date,datetime,timedelta,timezone
from pathlib import Path
from urllib.parse import urlparse,urlsplit
import re
ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT/"scripts"))
import core_primitives as cp
LAYERS=ROOT/"config/bottleneck-layers-v3.json"
SERENITY,LEOPOLD,TICKERS=ROOT/"data/cache/serenity_signals_latest.json",ROOT/"data/cache/leopold_positions_latest.json",ROOT/"data/cache/v21/company_tickers_exchange.json"
COMPANYFACTS="https://data.sec.gov/api/xbrl/companyfacts/CIK{cik:010d}.json"
REVENUE_TAGS=cp.REVENUE_TAGS

GROSS_TAGS,COST_TAGS,RPO_TAGS,SHARES_TAGS,DILUTED_SHARES_TAG=cp.GROSS_TAGS,cp.COST_TAGS,cp.RPO_TAGS,cp.SHARES_TAGS,cp.DILUTED_SHARES_TAG
DEI_COVER_MAX_LAG_DAYS,TOP_N,MAX_PER_LAYER=105,20,5
DEFAULT_CHAIN_WEIGHTS,CHAIN_WEIGHT_FALLBACK,FUND_WEIGHT_CAP,FUND_LEAD_MAX,STALE_13F_DAYS,TRIM_FACTOR,HEDGE_FACTOR,TRIM_CUT,HEDGE_RATIO={1:1.0,2:1.0,3:0.85,4:0.9,5:0.8,6:0.6,7:0.5},0.6,0.30,0.3,200,0.5,0.75,0.5,0.5
utc_now,iso,load_json=(lambda:cp.utc_now(floor_sec=True)),cp.utc_iso,(lambda path:json.loads(path.read_bytes().decode("utf-8")))
clip=lambda value,low,high:0.0 if value is None or not math.isfinite(value)else max(0.0,min(1.0,(value-low)/(high-low)))
_fact_revision_key,_fact_operand,_latest_facts,_canonical_day,_near=cp.fact_revision_key,cp.fact_operand,cp.latest_facts,cp.canonical_day,cp.near_period
_iso_end,_finite,_req,_try=(lambda row:_canonical_day(row.get("end"))),(lambda value:cp.finite_float(value,allow_str=True)),cp.req,cp.try_do
cik_index=lambda:{a:b for b,a,_,_ in cp.iter_sec_tickers(load_json(TICKERS))}
def _quarter_series(facts,tags):
 g,q,h=[],[],{};(lo,hi),i,aa=cp.Q4_NEIGHBOUR_BOUNDS,cp._day_ord,facts.get("facts",{})
 for c,x in tags:
  for f,ad in aa.get(c,{}).get(x,{}).get("units",{}).items():
   b=cp.scan_unit_quarter_buckets(ad,f);q.append((c,x,f,*b));h.setdefault((c,f),[]).extend(b[3])
 for c,x,f,a,l,j,n,d in q:
  a.update(cp.derive_q4_candidates(a,n,j,d,f))
  if len(h[(c,f)])>len(n):
   for e,q4 in cp.derive_q4_candidates(a,h[(c,f)],j,d,f).items():
    if e not in a and q4["val"]>0:
     w=[r["val"]for k,r in a.items()if 65<=abs(i(k)-i(e))<=125 and r["val"]>0]
     if not w or all(lo*nb<=q4["val"]<=hi*nb for nb in w):a[e]=q4
  a.update(cp.derive_q2_q3_candidates(a,l,j,d,f))
  if l:
   o={r["start"]:r for r in a.values()if not r.get("derived")and r.get("start")}
   for m,p in cp.derive_q1_candidates(a,l,d,f).items():
    ac=p["val"]
    if ac>0:
     z,q2=_near(a,m,91),o.get(date.fromordinal(i(m)+1).isoformat());w=[v for v in(z["val"]if z else None,q2["val"]if q2 else None)if v is not None and v>0]
     if not w or any(lo*nb<=ac<=hi*nb for nb in w):a[m]=p
  a.update(cp.derive_ytd_gap_candidates(a,l,j,n,d,f))
  if len(a)>=5:g.append((f"{c}:{x}",f,a))
 if len(g)<=1:return(g[0][0],g[0][2])if g else(None,{})
 ab=date.fromordinal(max(i(max(s))for _,_,s in g)-100).isoformat();t=[(nm,u,s)for nm,u,s in g if max(s)>=ab];y=lambda s,u:bool(cp.quarters_of({e:r["val"]for e,r in s.items()if r.get("unit")==u},max(s)));nm,_,ae=t[0]if len(t)==1 else max(t,key=lambda it:(it[1]=="USD",y(it[2],it[1]),cp.ttm_sum(it[2])or 0.0,-g.index(it)));return nm,ae
def _instant_series(facts,tags):
 for h,i in tags:
  for f,d in facts.get("facts",{}).get(h,{}).get(i,{}).get("units",{}).items():
   a=set();b={r["end"]:r for r in _latest_facts(d,duration=False,conflicted_ends=a,sort_output=False)}
   for r in d:
    if not isinstance(r,dict)or not _iso_end(r)or r.get("filed")is not None or r["end"]in a or(v:=cp.finite_float(r.get("val")))is None:continue
    c=b.get(r["end"])
    if c is not None and c["filed"]is not None:continue
    g={**r,"filed":None}
    if c is not None and c["val"]!=v:b.pop(r["end"]);a.add(r["end"])
    else:b[r["end"]]=max(c,g,key=_fact_revision_key)if c else g
   if b:return f"{h}:{i}",[{**b[e],"unit":f}for e in sorted(b)]
 return None,[]
def _d(x):
 a,k=min((abs(x*q/p-1),p/q)for p in range(1,21)for q in range(1,21)if p!=q)if x and x>0 else(1,1);return k if a<=0.02 and abs(math.log(k))>=math.log(1.15)else None
def _by_end(facts,tag,dur=None):
 a,od={},cp._day_ord
 for r in sorted((r for b in facts.get("facts",{}).get(tag[0],{}).get(tag[1],{}).get("units",{}).values()for r in b if isinstance(r,dict)),key=lambda r:str(r.get("filed",""))):
  if(cp.finite_float(r.get("val"))or 0)>0 and _canonical_day(r.get("end"))and(not dur or _canonical_day(r.get("start"))and dur[0]<=od(r["end"])-od(r["start"])<=dur[1]):
   a.setdefault(r["end"],[]).append(r)
 return a
_l=lambda rows:rows[-1]["val"]/rows[0]["val"]if rows and str(rows[-1].get("filed"))>str(rows[0].get("filed"))else None
def split_adjusted_shares(facts,latest,events=()):
 od,k,g,a,f,o=cp._day_ord,1.0,"","",False,lambda n:f"{n // 10000:04d}-{n // 100 % 100:02d}-{n % 100:02d}";i,c,s,t,q=map(_by_end,[facts]*5,(SHARES_TAGS[0],DILUTED_SHARES_TAG,*cp.SPLIT_TAGS),(0,(80,100),(80,100),0,0));m=lambda ser,end,lo,hi:min((e for e in ser if lo<=od(end)-od(e)<=hi),key=lambda e:abs(od(end)-od(e)-365),default=None);d1=min((e for e in i if 0<=od(e)-od(latest)<=DEI_COVER_MAX_LAG_DAYS),default=None);d0,w0=d1 and m(i,d1,300,430),latest in c and m(c,latest,345,385);dr=i[d1][-1]["val"]/i[d0][-1]["val"]if d0 else None;wr=c[latest][-1]["val"]/c[w0][0]["val"]if w0 else None;lo,hi=(d0,d1)if d0 else(w0,latest);h=[e for e in events if lo and lo<o(e[0])<=hi];r=math.prod(e[1]/e[2]for e in h)
 if w0 and(kd:=_d(_l(c[w0]))):
  p=[_l(s.get(w0)),_l(t.get(w0)),*(x[-1]["val"]for x in q.values()),h and r]
  if kd<1 or any(x and abs(x/kd-1)<=0.025 for x in p)or(not s and dr and abs(dr/kd-1)<=0.08):
   k,g,a,f=kd,c[w0][-1]["filed"],c[w0][0]["filed"],True
 for x in q.values()if k==1 and lo else():
  kt=_d(x[-1]["val"])
  if kt and lo<x[-1]["end"]<=hi and any(y and abs(y/kt-1)<=0.12 for y in(dr,wr)):
   k,g,a=kt,x[-1]["end"],x[-1]["end"]
 if k==1 and h and r!=1 and(dr or wr)and(r<1 or max(dr or 0,wr or 0)>=0.75*r):
  k,g=_d(r)or r,o(min(e[0]for e in h));a=g
 l=dr/(k if(d0<=a if f else d0<a)else 1)-1 if dr else None;j=c[latest][-1]["val"]/(c[w0][-1]["val"]*(k if str(c[w0][-1].get("filed"))<g else 1))-1 if w0 else None
 if k!=1:
  sy,d=max((v,b)for v,b in((l,"OUTSTANDING"),(j,"DILUTED_WEIGHTED_AVERAGE"))if v is not None);return sy,d,["STOCK_SPLIT_ADJUSTED"if k>1 else "REVERSE_SPLIT_ADJUSTED"]
 sy,d=(l,"OUTSTANDING")if dr else(j,"DILUTED_WEIGHTED_AVERAGE"if w0 else None);return(None,None,["SHARE_COUNT_DISCONTINUITY"])if sy is not None and sy<=-0.40 else(sy,d,[])
def _wk_yoy(cur,ago):
 d=[cp._day_ord(r["end"])-cp._day_ord(r["start"])+1 if cp.canonical_day(r.get("start"))and cp.canonical_day(r.get("end"))else 0 for r in(cur,ago)];return cur["val"]/ago["val"]*(d[1]/d[0]if all(80<=x<=105 for x in d)and abs(d[0]-d[1])>=5 else 1.0)-1
def sec_fundamentals(ticker,cik,facts,*,revenue_series=None,split_events=()):
 af,a=revenue_series if revenue_series is not None else _quarter_series(facts,REVENUE_TAGS)
 if not a or not(w:=_near(a,c:=max(a),364))or not w["val"]:return None
 p,h,o=cp._day_ord,a[c],_near(a,c,91);n=_near(a,o["end"],364)if o else None;ae,v=_wk_yoy(h,w),(_wk_yoy(o,n)if o and n and n["val"]else None);l,u,f=_quarter_series(facts,GROSS_TAGS)[1],_quarter_series(facts,COST_TAGS)[1],_instant_series(facts,RPO_TAGS)[1];s=lambda end:None if(not end or end not in a or(end in l and cp.is_synthetic_full_gm(l[end]["val"],a[end]["val"],end in u and cp.pos_float(u[end]["val"])is not None)))else cp.gross_margin_from(a[end]["val"],l[end]["val"]if end in l else None,u[end]["val"]if end in u else None);gm,k=s(c),s(w.get("end"));x,b=(f[-1]["val"]/ad[-1]["val"]-1,ad[-1])if len(f)>=2 and(ad:=[r for r in f if abs((p(f[-1]["end"])-p(r["end"]))-365)<=45])and ad[-1]["val"]else(None,None);m,j,i=split_adjusted_shares(facts,c,split_events);ac=cp.quarters_of({e:r["val"]for e,r in a.items()if r.get("unit")==h["unit"]},c);y,d=facts.get("facts")or{},{}
 if any(q in y and tg in y[q]for q,tg in cp.FL_TAGS):
  g=sum(q["revenue"]for q in ac)if ac else cp.ttm_sum(a,c,125);aa,ab,z=(cp.ttm_sum(_quarter_series(facts,tg)[1],c,125)for tg in(cp.CFO_TAGS,cp.CAPEX_TAGS,cp.FL_TAGS));t=max(0.0,abs(z)-0.05*g)if(z is not None and g and g>0)else 0.0
  if aa is not None and(ab is not None or z is not None):d["fcf_ttm"]=aa-abs(ab or 0.0)-t
  if t>0:d["flags"]=["FINANCE_LEASE_CAPEX_DEDUCTED"]
 return{"source":"SEC EDGAR XBRL companyfacts","source_url":COMPANYFACTS.format(cik=cik),"revenue_tag":af,"quarter":h.get("fp"),"quarter_end":h.get("end"),"filed":h.get("filed"),"form":h.get("form"),"revenue":h["val"],"revenue_unit":h["unit"],"revenue_yoy":ae,"revenue_yoy_prev":v,"revenue_operands":h.get("operands",[_fact_operand(h,h["unit"])]),"gross_margin":gm,"gross_margin_change":(gm-k)if gm is not None and k is not None else None,"rpo_yoy":x,"shares_yoy":m,"shares_basis":j,"shares_flags":i,"rpo":f[-1]["val"]if f else None,"rpo_unit":f[-1]["unit"]if f else None,"rpo_end":f[-1]["end"]if f else None,"rpo_filed":f[-1]["filed"]if f else None,"rpo_prior_filed":b["filed"]if b else None,"rpo_prior":b["val"]if b else None,"rpo_prior_end":b["end"]if b else None,**({"revenue_quarters":ac}if ac else{}),**d}
# shortcut: v15 retired the Korea IR order scraper and its config; v342_sec_seal still probes it, so it answers "no disclosure"
korea_orders=lambda symbol=None,*a,**k:None
capture_score=lambda fund:((0.0,{})if(not fund)else(((c:=fund.get("revenue_yoy")),(e:=fund.get("revenue_yoy_prev"))),(a:={"revenue_yoy":(12,clip(c,0.0,1.0)if c is not None else None),"acceleration":(6,clip(c-e,-0.20,0.30)if c is not None and e is not None else None),"margin_expansion":(6,clip(fund.get("gross_margin_change"),-0.05,0.10)if fund.get("gross_margin_change")is not None else None),"backlog_growth":(6,clip(fund.get("rpo_yoy"),0.0,0.5)if fund.get("rpo_yoy")is not None else None)}),((b:=sum(w for w,v in a.values()if v is not None)),(d:=sum(w*v for w,v in a.values()if v is not None))),((30*d/b if b else 0.0),{k:round(w*v,2)for k,(w,v)in a.items()if v is not None}))[-1])
chain_weights=lambda layers_doc:((b:=dict(DEFAULT_CHAIN_WEIGHTS)),[b.__setitem__(a[0],a[1])for k,v in(layers_doc.get("chain_weights")if isinstance(layers_doc,dict)and isinstance(layers_doc.get("chain_weights"),dict)else{}).items()if(a:=_try(lambda k=k,v=v:(int(k),_finite(v)),None,(TypeError,ValueError)))and a[0]in b and a[1]is not None and 0.0<=a[1]<=1.0],b)[-1]
_u=lambda value:_try(lambda:date.fromisoformat(str(value)[:10]),None,(TypeError,ValueError))
direction_factor=lambda pos:((p:=(pos or{})),((a:=_finite(p.get("prior_shares"))),(e:=_finite(p.get("shares_change"))),(d:=_finite(p.get("put_notional_usd"))),(lv:=_finite(p.get("long_value_usd")))),(c:=(a is not None and e is not None and a>0 and e/a<=-TRIM_CUT)),(b:=(d is not None and lv is not None and lv>0 and d>=HEDGE_RATIO*lv)),((TRIM_FACTOR if c else 1.0)*(HEDGE_FACTOR if b else 1.0),[*("TRIM" for _ in(1,)if c),*("HEDGED" for _ in(1,)if b)]))[-1]
effective_13f_weight=lambda pos,filing,now:(0.0,None)if not pos else((0.0,"STALE_13F")if(a:=_u((filing or{}).get("period")))is not None and(now.date()-a).days>STALE_13F_DAYS else(max(0.0,_finite(pos.get("long_weight"))or 0.0)*min(1.0,(1.0 if(f:=_finite(pos.get("currency_factor")))is None else clip(f,0.0,1.0))*direction_factor(pos)[0]),None))
fund_lead_part=lambda w_eff:FUND_LEAD_MAX*math.sqrt(clip(w_eff,0.0,FUND_WEIGHT_CAP))
layer_fund_weight=lambda rows,filing,now:((ps:=[a for r in rows if(a:=r.get("leopold"))]),(sum(_finite(p.get("long_weight"))or 0.0 for p in ps),sum(effective_13f_weight(p,filing,now)[0]for p in ps)))[-1]
# Serenity post leads were retired in v14.5.1, so the company lead is the 13F part alone
company_lead=lambda pos,filing,now:fund_lead_part(effective_13f_weight(pos,filing,now)[0])*20 if pos else 0.0
NO_QUOTE={"price_state":"NO_QUOTE","no_quote_branch_v1":True,"source_rights":"SEC_ONLY_NO_APPROVED_PRICE"}
def build(fetch,now,with_news=False,*,ciks=None,fundamentals=None,leopold=None):
 # Price, size and news scrapers are retired, so every SEC-bound row takes the B34 NO_QUOTE branch
 o=load_actions(today=now.date());ad,af=pending_targets(o),public_notes(o,asof=now.date())
 a=cp.apply_pool(ROOT,load_json(LAYERS));ak,by=a["layers"],chain_weights(a)
 q={m["symbol"].upper():m["rank"]for m in(cp.load(ROOT)or{"members":[]})["members"]}
 aq=leopold if leopold is not None else(load_json(LEOPOLD)if LEOPOLD.exists()else{"positions":[],"filing":None})
 bd={r["ticker"]:r for r in aq["positions"]if r.get("ticker")}if aq.get("refresh_status")!="PARTIAL"else{}
 bm=cik_index()if ciks is None else ciks
 fundamentals=fundamentals or(lambda s,c:sec_fundamentals(s,c,f)if(f:=_try(lambda:json.loads(fetch(COMPANYFACTS.format(cik=c))),None))else None)
 b,au,g,t,aa={},aq.get("filing"),[],[],[]
 for l in ak:
  for c in l["capturers"]:
   h=c["symbol"]
   if h in b:continue
   bp=bm.get(h)if "."not in h else None
   b[h]={"symbol":h,"name":c.get("role"),"layer":l["id"],"role":c["role"],"role_zh":c.get("role_zh"),"role_source":{"url":c["source_url"],"date":c["source_date"]},"fundamentals":fundamentals(h,bp)if bp else None,"market":dict(NO_QUOTE)if bp else None,"leopold":bd.get(h),**({"corporate_action":af[h]}if h in af else{})}
 for l in ak:
  ag=[c for c in b.values()if c["layer"]==l["id"]];fs=[c["fundamentals"]for c in ag if c["fundamentals"]]
  bg=[f["revenue_yoy"]for f in fs if f.get("revenue_yoy")is not None]
  aw=[f["revenue_yoy"]-f["revenue_yoy_prev"]for f in fs if f.get("revenue_yoy")is not None and f.get("revenue_yoy_prev")is not None]
  be,fw=layer_fund_weight(ag,au,now);bk=statistics.median(bg)if bg else None;a4=statistics.median(aw)if aw else None
  g.append({"id":l["id"],"name_zh":l["name_zh"],"chain":l["chain"],"chain_rank":l["chain_rank"],"leopold_constraint":l["leopold_constraint"],"leopold_constraint_zh":l.get("leopold_constraint_zh"),"heat":round(10*clip(bk,0.0,0.8)+5*clip(a4,-0.15,0.25)+5*clip(fw,0.0,0.3),2),"explosiveness":round(35*by.get(l["chain_rank"],CHAIN_WEIGHT_FALLBACK)+25*clip(fw,0.0,0.4)+20*clip(a4,-0.15,0.25),1),"companies":len(ag),"median_revenue_yoy":bk,"median_acceleration":a4,"fund_13f_weight":round(be,4),"fund_13f_weight_effective":round(fw,4)})
 a5={r["id"]:r["heat"]for r in g};g.sort(key=lambda r:-r["explosiveness"])
 for rk,r in enumerate(g,1):r["rank"]=rk
 for c in b.values():
  ca={"corporate_action":c["corporate_action"]}if "corporate_action"in c else{}
  if(ao:=ad.get(c["symbol"]))is not None:
   aa.append({"symbol":c["symbol"],"reasons":["DEAL_PENDING_TARGET"],"reason_zh":"併購待完成，暫不納入排行","acquirer":ao["acquirer_symbol"],"kind":ao["kind"],"ratio":ao["exchange_ratio"],"expected_close":ao["expected_close"],"source_url":ao["source_url"],**ca});continue
  n=c["fundamentals"]or{};a1=n.get("shares_yoy");y=[]if c["market"]else["HISTORY_OR_LINEAGE_UNVERIFIED"]
  if a1 is not None and a1>=0.20:y.append("DILUTION_BLOCK")
  if y:aa.append({"symbol":c["symbol"],"reasons":y,**ca});continue
  ac,bn=capture_score(c["fundamentals"]);at=company_lead(c["leopold"],au,now);lh=a5.get(c["layer"],0)
  bc=0 if a1 is None else 4 if a1>0.15 else 2 if a1>0.05 else 0;a7=100.0-15-10.0
  c.update(long_term_return=None,archetype="SEC_NO_QUOTE_UNKNOWN_CAP",direction_reason=direction_factor(c["leopold"])[1],score=round(max(0.0,(lh+ac+at-bc)*100.0/a7),1),score_parts={"layer_heat":lh,"capture":round(ac,2),"capture_detail":bn,"lead":round(at,2),"confirmation":None,"size":None,"penalty":bc,"no_quote_method":"B34_SEC_ONLY_EXPLICIT_NO_QUOTE_V1","renorm_denominator":a7});t.append(c)
 t.sort(key=(lambda c:(q.get(c["symbol"].upper(),10**6),-c["score"],c["symbol"]))if q else(lambda c:(-c["score"],c["symbol"])));ba,s,ah=[],{},[]
 for c in t:
  if len(ba)<TOP_N and(q or s.get(c["layer"],0)<MAX_PER_LAYER):ba.append(c);s[c["layer"]]=s.get(c["layer"],0)+1
  else:ah.append(c)
 for rk,c in enumerate(ba,1):c["rank"]=rk
 return{"schema":"v213-bottleneck-top20-v3","generated_at":iso(now),"method":"bottleneck-explosion-v3-sec-no-quote","leads":{"leopold":{"filing":au,"caveat":aq.get("caveat")}},"layers_source":"config/bottleneck-layers-v3.json","top":ba,"industries":g,"watch":[{"symbol":c["symbol"],"score":c["score"],"layer":c["layer"]}for c in ah[:10]],"all_scores":[{"symbol":c["symbol"],"score":c["score"],"layer":c["layer"],"archetype":c["archetype"],"parts":c["score_parts"]}for c in t],"excluded":aa}
DEFAULT_CONFIG,REGISTRY_FIELDS=ROOT/"config"/"corporate-actions-v1.json",frozenset({"schema_version","entries"})
ENTRY_FIELDS=frozenset({"target_market","target_symbol","acquirer_market","acquirer_symbol","kind","exchange_ratio","cash_per_share","currency","announced_on","expected_close","status","status_on","source_url","source_date","review_by"})
DISTRIBUTION_FIELDS=frozenset({"target_market","target_symbol","kind","status","distribution_date","related_market","related_symbol","shares_per_share","source_url","source_date","review_by"})
SYMBOL,CLOSE,MAX_FILE=re.compile(r"[A-Z0-9][A-Z0-9.-]{0,14}\Z"),re.compile(r"(?:20\d{2}-(?:H[12]|Q[1-4])|(?:first|second) half of calendar year 20\d{2})\Z"),256*1024
_pairs=lambda items:((a:={}),[(_req(k not in a,"CORPORATE_ACTION_DUPLICATE_JSON_KEY"),a.__setitem__(k,v))for k,v in items],a)[-1]
_json,_ca_day,_finite_positive=(lambda raw,bound:(_req(len(raw)<=bound,"CORPORATE_ACTION_INPUT_TOO_LARGE"),json.loads(raw.decode("utf-8"),object_pairs_hook=_pairs,parse_constant=lambda _:(_ for _ in()).throw(ValueError("NONFINITE_JSON"))))[-1]),(lambda value:d if(d:=cp.parse_iso_day(value))is not None else(_ for _ in()).throw(ValueError("CORPORATE_ACTION_BAD_DATE"))),(lambda v:cp.pos_float(v)is not None)
_filing_url,load_actions=(lambda value:isinstance(value,str)and len(value)<=400 and all(ord(c)>=33 for c in value)and bool((p:=_try(lambda:urlparse(value)))and p.scheme=="https"and p.hostname=="www.sec.gov"and not p.username and not p.password and p.port is None and not p.query and not p.fragment and re.fullmatch(r"/Archives/edgar/data/\d{1,10}/\d{18}/[A-Za-z0-9_.-]+\.html?",p.path))),(lambda path=None,*,today=None:load_actions_bytes(Path(DEFAULT_CONFIG if path is None else path).read_bytes(),today=today))
# CE-V14-35: pending targets may list on any registered market, not only US
_action_markets=lambda:{"US",*(m["code"]for m in cp.markets_registry().values())}
_o=lambda raw,second,c_sym,c_mkt,c_self:[(_req(isinstance(raw[k],str)and bool(SYMBOL.fullmatch(raw[k])),c_sym))for k in("target_symbol",second)]and _req(raw["target_symbol"]!=raw[second],c_self)or _req(raw["target_market"]in(m:=_action_markets())and raw[second.replace("_symbol","_market")]in m,c_mkt)
def load_actions_bytes(raw,*,today=None):
 for r in(_req(type(raw)is bytes,"CORPORATE_ACTION_BYTES_REQUIRED"),(e:=_json(raw,MAX_FILE)),_req(isinstance(e,dict)and set(e)==REGISTRY_FIELDS and type(e["schema_version"])is int and e["schema_version"]==1 and isinstance(e["entries"],list),"CORPORATE_ACTION_SCHEMA"),_req(len(e["entries"])<=200,"CORPORATE_ACTION_LIMIT"),(today:=(date.today()if today is None else today)),_req(isinstance(today,date),"CORPORATE_ACTION_CLOCK"),((b:=[]),(d:=set()),(c:=set())),e["entries"])[-1]:
  if(_req(isinstance(r,dict),"CORPORATE_ACTION_ENTRY_FIELDS"),(r.get("kind")=="DISTRIBUTION"))[-1]or(_req(set(r)==ENTRY_FIELDS,"CORPORATE_ACTION_ENTRY_FIELDS"),_o(r,"acquirer_symbol","CORPORATE_ACTION_SYMBOL","CORPORATE_ACTION_MARKET_UNSUPPORTED","CORPORATE_ACTION_SELF_DEAL"),_req(r["kind"]in("ALL_STOCK","CASH","MIXED"),"CORPORATE_ACTION_KIND"),_req(r["status"]in("PENDING","CLOSED","TERMINATED"),"CORPORATE_ACTION_STATUS"),_req(_filing_url(r["source_url"]),"CORPORATE_ACTION_SOURCE"),((l:=_ca_day(r["announced_on"])),(h:=_ca_day(r["status_on"])),(g:=_ca_day(r["source_date"])),(a:=(_ca_day(r["review_by"])if r["review_by"]is not None else None))),_req(h>=l and g>=h and(a is None or a>=l),"CORPORATE_ACTION_CHRONOLOGY"),((f:=r["expected_close"]),(i:=r["exchange_ratio"]),(j:=r["cash_per_share"])),_req(isinstance(f,str)and(bool(CLOSE.fullmatch(f))or cp.canonical_day(f)),"CORPORATE_ACTION_CLOSE_WINDOW"),_req(_finite_positive(i)if r["kind"]in("ALL_STOCK","MIXED")else i is None,"CORPORATE_ACTION_RATIO"if r["kind"]in("ALL_STOCK","MIXED")else "CORPORATE_ACTION_CASH_RATIO"),_req(_finite_positive(j)and isinstance(r["currency"],str)and bool(re.fullmatch("[A-Z]{3}",r["currency"]))if r["kind"]in("CASH","MIXED")else j is None and r["currency"]is None,"CORPORATE_ACTION_CASH"if r["kind"]in("CASH","MIXED")else "CORPORATE_ACTION_ALL_STOCK_CASH"),((((_req(r["target_symbol"]not in d,"CORPORATE_ACTION_DUPLICATE_PENDING_TARGET"),d.add(r["target_symbol"]))if(r["status"]=="PENDING")else None),b.append({**r,"flags":(["REVIEW_DATE_UNSET"]if a is None else["REVIEW_OVERDUE"]if a<today else[])if r["status"]=="PENDING"else[]}))if(not(g>today))else None),False)[-1]:
   if(_req(set(r)==DISTRIBUTION_FIELDS,"CORPORATE_ACTION_DISTRIBUTION_FIELDS"),_req(r["status"]=="CLOSED","CORPORATE_ACTION_DISTRIBUTION_NOT_CLOSED"),_o(r,"related_symbol","CORPORATE_ACTION_DISTRIBUTION_SYMBOL","CORPORATE_ACTION_DISTRIBUTION_MARKET","CORPORATE_ACTION_DISTRIBUTION_SELF"),_req(_finite_positive(r["shares_per_share"])and r["shares_per_share"]<=10000,"CORPORATE_ACTION_DISTRIBUTION_RATIO"),_req(_filing_url(r["source_url"]),"CORPORATE_ACTION_DISTRIBUTION_SOURCE"),((dd:=_ca_day(r["distribution_date"])),(sd:=_ca_day(r["source_date"])),(rv:=_ca_day(r["review_by"])if r["review_by"]is not None else None)),_req(sd>=dd and(rv is None or rv>=dd),"CORPORATE_ACTION_DISTRIBUTION_CHRONOLOGY"),sd>today)[-1]or((k:=((r["target_symbol"],r["distribution_date"],r["related_symbol"]))),_req(k not in c,"CORPORATE_ACTION_DUPLICATE_DISTRIBUTION"),c.add(k),b.append({**r,"flags":[]}),False)[-1]:continue
   continue
 return{"schema_version":1,"entries":b}
FORMS=frozenset({"425","DEFM14A","PREM14A","S-4","SC TO-T","SC 14D9"})
pending_targets=lambda doc:{e["target_symbol"]:e for e in doc["entries"]if e["status"]=="PENDING"}
_s=lambda notes,syms,note:([(_req(s not in notes or notes[s]==note,"CORPORATE_ACTION_NOTE_CONFLICT"),notes.__setitem__(s,note))for s in syms],None)[-1]
public_notes=lambda doc,*,asof:((a:={}),[_s(a,(e["target_symbol"],e["acquirer_symbol"]),{k:e[k]for k in("target_symbol","acquirer_symbol","kind","status","exchange_ratio","cash_per_share","currency","expected_close","source_url")})for e in doc["entries"]if e["status"]=="PENDING"and _ca_day(e["announced_on"])<=asof],[_s(a,(e["target_symbol"],e["related_symbol"]),distribution_note(e))for b in completed_distributions(doc,asof=asof).values()for e in b],a)[-1]
completed_distributions=lambda doc,*,asof=None:((a:={}),[a.setdefault(e["target_symbol"],[]).append(e)for e in doc["entries"]if e["kind"]=="DISTRIBUTION"and e["status"]=="CLOSED"and(asof is None or _ca_day(e["distribution_date"])<=asof)],{k:sorted(v,key=lambda x:(x["distribution_date"],x["related_symbol"]))for k,v in a.items()})[-1]
distribution_note=lambda entry:{k:entry[k]for k in("target_market","target_symbol","kind","status","distribution_date","related_market","related_symbol","shares_per_share","source_url","source_date","review_by")}
merger_rows=lambda recent,today,days=30:(_req(isinstance(recent,dict),"CORPORATE_ACTION_SEC_RECENT"),(b:=[recent.get(k)for k in("form","filingDate","accessionNumber","primaryDocument")]),_req(not any(not isinstance(x,list)for x in b)and len({len(x)for x in b})==1,"CORPORATE_ACTION_SEC_COLUMNS"),((c:=(today-timedelta(days=days))),(d:=[])),[(_req(all(isinstance(v,str)and len(v)<=120 for v in(g,f)),"CORPORATE_ACTION_SEC_ROW"),d.append((e,a,g,f)))for e,a,g,f in zip(*b)if e in FORMS and c<=_ca_day(a)<=today],d)[-1]
