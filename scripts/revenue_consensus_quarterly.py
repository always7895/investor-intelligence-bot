#!/usr/bin/env python3
from __future__ import annotations;_l,_u,_A,_B,_E,_G,_I,_J,_K,_L,_M,_N,_O,_P,_R,_S,_T,_V,_W,_ad,_af,_ag,_ah,_ai,_aj,_ak,_al,_am,_an,_ao,_ap,_aq,_ar,_as,_at,_au,_av,_ay,_az,_aB,_aD,_aE,_aF,_aG,_aH,_aI,_aJ,_aK,_aL,_aM,_aN,_aO,_aP,_aQ,_aR,_aT,_aV,_aW,_aX,_aY,_aZ,_a2,_a4,_a5,_a6,_a7,_a8,_a9,_ba,_bb,_bc,_bd,_be,_bf,_bg,_bh,_bi,_bj,_bk,_bl,_bm,_bn,_bo,_bp,_br,_bt,_bu,_bw,_bx,_by,_bB,_bC,_bD,_bE,_bF,_bK,_K14,_K18='end','as_of','revenue','val','quarters','rev','amount','start','lv','cfo','filed','USD','ccy','rev_ccy','why_no_data','symbol','annual','layer','an','currency','reason','fcf','pct','capex','facts','cor','h12','us-gaap','FILING','status','_base','scope','band','m12','payload','QUOTED','shares','_hold','prior','captured_at','closes','period','roic','last','NO_REVENUE_TTM','quarters_kind','deposits','default','is_ads','ticker','tried','data','NO_REVENUE_BASE','shares_common','usd_per_unit','period_end','debt_cur','debt_tot','NO_QUOTE','closes_w','analysts','debt_lt','assets','eq_nci','config','CAPPED','growth','StockholdersEquityIncludingPortionAttributableToNoncontrollingInterest','ContractWithCustomerLiabilityNoncurrent','ContractWithCustomerLiabilityCurrent','TW_MONTHLY_HISTORY_INSUFFICIENT','company_tickers_exchange.json','ContractWithCustomerLiability','CustomerDepositsNoncurrent','DeferredRevenueNoncurrent','revenue-guidance-v1.json','CustomerDepositsCurrent','PRICE_HISTORY_UNDER_2Y','DeferredRevenueCurrent','yahoo_rate_state.json','KR_DART_KEY_MISSING','NO_GROSS_PROFIT_TTM','revenue_trend_basis','ContractLiabilities','contract_liability','NO_US_GAAP_FACTS','revenue_quarters','DeferredRevenue','diluted_latest','NO_FACTS_FILE','CONSOLIDATED','quoteSummary','GrossProfit','Liabilities','price_state','ProfitLoss','price','ifrs-full';import sys as _sys_p,pathlib as _pl_p;_sd_p=str(_pl_p.Path(__file__).resolve().parent);_sd_p in _sys_p.path or _sys_p.path.insert(0,_sd_p);import argparse,functools,json,math,re,statistics,sys,urllib.parse,urllib.request;from dataclasses import dataclass;from datetime import date,datetime,timedelta;from pathlib import Path;from typing import Any,Callable,Mapping;import core_primitives as cp;ROOT=Path(__file__).resolve().parents[1];DEFAULT_CACHE_PATH=ROOT/_aO/"cache"/"revenue_consensus_quarterly.json";YAHOO_ENDPOINT="https://query2.finance.yahoo.com/v10/finance/quoteSummary/{symbol}?modules=earningsTrend,financialData";MIN_ANALYSTS,HISTORY_KEEP,MAX_AGE_HOURS,MAX_RESPONSE_BYTES=3,8,24,5*1024*1024;CURRENCIES,_DAY_RE,_UTC_RE=tuple(dict.fromkeys([_N,"KRW","TWD","SEK","JPY","EUR","GBP","HKD","CNY",*(m[_O]for m in cp.markets_registry().values())])),re.compile(r"^[0-9]{4}-[0-9]{2}-[0-9]{2}$"),re.compile(r"^[0-9]{4}-[0-9]{2}-[0-9]{2}T[0-9]{2}:[0-9]{2}:[0-9]{2}Z$");ConsensusCollectorError=type("ConsensusCollectorError",(Exception,),{});is_finite_number,_raw_val,_valid_start,_try=lambda val:cp.finite_float(val)is not None,lambda val:val.get("raw")if isinstance(val,dict)else val,lambda value,end:value is None or isinstance(value,str)and bool(_DAY_RE.match(value))and value<end,cp.try_call
_C=isinstance
def _g(fn,excs,make,keep=()):
 try:return fn()
 except keep:raise
 except excs as exc:raise make(exc)from exc
load_cache=lambda cache_path=None:{}if not(a:=cache_path or DEFAULT_CACHE_PATH).exists()or not(c:=cp.read_shared(a)).strip()else(b:=_g(lambda:json.loads(c.decode()),Exception,lambda exc:ConsensusCollectorError(f"MALFORMED_CACHE_FILE: {a} ({exc})")),cp.req(_C(b,dict),f"INVALID_CACHE_ROOT_TYPE: {a}",ConsensusCollectorError),b)[-1];save_cache=lambda data,cache_path=None:cp.atomic_write_bytes(cache_path or DEFAULT_CACHE_PATH,json.dumps(dict(data),ensure_ascii=False,indent=2).encode());_j=lambda trend,period,min_analysts,currency:(lambda end,est:(lambda avg,analysts:{_aE:period,_l:end,_A:float(avg),_aZ:int(analysts),_ad:currency,_aq:_bB,**({_J:a}if _C(a:=trend.get("startDate"),str)and _DAY_RE.match(a)else{})}if(est.get("revenueCurrency")or currency)==currency and _C(end,str)and _DAY_RE.match(end)and is_finite_number(avg)and avg>=0 and not _C(analysts,bool)and _C(analysts,(int,float))and float(analysts).is_integer()and int(analysts)>=min_analysts else None)(_raw_val(est.get("avg")),_raw_val(est.get("numberOfAnalysts"))))(trend.get("endDate"),trend.get("revenueEstimate")or{});extract_quarterly_consensus=lambda symbol,raw_quote_summary,now:None if not _C(result:=(raw_quote_summary.get(_bC)or{}).get("result"),list)or not result else(first:=result[0]if _C(result[0],dict)else{},[(trends:=_u0,fin:=_u1)for _u0,_u1 in[((first.get("earningsTrend")or{}).get("trend"),first.get("financialData")or{})]],[(currency:=_u0,by_p:=_u1)for _u0,_u1 in[(fin.get("financialCurrency")or fin.get(_ad),{})]],None if not _C(trends,list)or not _C(currency,str)or currency not in CURRENCIES or not all(p not in by_p and[by_p.__setitem__(p,t)]if(p:=t.get(_aE))in("0q","+1q","0y","+1y")else not(_C(p,str)and p.endswith("q"))for t in(x for x in trends if _C(x,dict)))or"0q"not in by_p or(q0:=_j(by_p["0q"],"0q",MIN_ANALYSTS,currency))is None or(q1:=_j(by_p.get('+1q')or{},'+1q',MIN_ANALYSTS,currency))and q1[_l]<=q0[_l]else{_S:symbol,_aB:cp.utc_iso(now),_ad:currency,_aq:_bB,'source_url':YAHOO_ENDPOINT.format(symbol=symbol),_E:[q0,*([q1]if q1 else[])],"years":[y for p in("0y","+1y")if(y:=_j(by_p.get(p)or{},p,MIN_ANALYSTS,currency))]})[-1];validate_consensus_entry=lambda entry,symbol=None:False if not _C(entry,dict)or symbol and entry.get(_S)!=symbol or not _C(b:=entry.get(_aB),str)or not _UTC_RE.match(b)or entry.get(_ad)not in CURRENCIES or not _C(a:=entry.get(_E),list)or not 1<=len(a)<=2 or not _C(entry.get("years",[]),list)else all(_C(q,dict)and _C(q.get(_l),str)and is_finite_number(q.get(_A))and q[_A]>=0 and type(q.get(_aZ))is int and q[_aZ]>=(MIN_ANALYSTS if i==0 else 0)and _valid_start(q.get(_J),q[_l])for i,q in[*enumerate(a),*((0,y)for y in entry.get("years",[]))]);_k=lambda data:(cp.req(_C(data,dict),"RESPONSE_ROOT_NOT_OBJECT",ConsensusCollectorError),a:=(data.get(_bC)or{}).get("result"),cp.req(a is None or _C(a,list)and len(a)<=8,"RESPONSE_RESULT_UNBOUNDED",ConsensusCollectorError),data)[-1]
_is429=lambda e:type(e).__name__=="YFRateLimitError"or"429"in str(e)or"Too Many Requests"in str(e);_yb=lambda:__import__("build_price_shards");_last=[0.]
def _o(symbol):
 import random,time;yf=__import__("yfinance")
 for i,h in enumerate(("query2","query1")):
  time.sleep(max(0.,_last[0]+1.5+random.random()*.5-time.monotonic()));_last[0]=time.monotonic()
  try:return _k(yf.Ticker(symbol)._data.get_raw_json(f"https://{h}.finance.yahoo.com/v10/finance/quoteSummary/{symbol}",params={"modules":"earningsTrend,financialData","formatted":"false"}))
  except Exception as e:
   if i or not _is429(e):raise
   time.sleep(_yb()._YB[0])
history_of=lambda cache,symbol:[v]if _C(v:=cache.get(symbol),dict)else[e for e in v if _C(e,dict)]if _C(v,list)else[];refresh_symbol=lambda symbol,now,max_age_hours=MAX_AGE_HOURS,fetch_json=None,cache_path=None:(e:=load_cache(cache_path),a:=history_of(e,symbol),d:=a[-1]if a else None,d if _C(d,dict)and validate_consensus_entry(d,symbol)and(g:=cp.parse_utc_iso(d[_aB],strict_z=True))is not None and 0<=(now-g).total_seconds()<=max_age_hours*3600 else(c:=fetch_json(YAHOO_ENDPOINT.format(symbol=symbol))if fetch_json else(_o(symbol),_yb().yahoo_mark(False,path=(cache_path or DEFAULT_CACHE_PATH).parent/_bl))[0],cp.req((f:=len(json.dumps(c).encode()))<=MAX_RESPONSE_BYTES,f"RESPONSE_TOO_LARGE: {f} bytes exceeds {MAX_RESPONSE_BYTES}",ConsensusCollectorError),(e.__setitem__(symbol,(a+[b])[-HISTORY_KEEP:]),save_cache(e,cache_path),b)[2]if(b:=extract_quarterly_consensus(symbol,c,now))else None)[-1])[-1];_c=lambda registry_path=None:cp.safe_read_json(registry_path or ROOT/_a6/_bh);registry_consensus_enabled=lambda registry_path=None:_C(a:=_c(registry_path),dict)and a.get("consensus_enabled")is True
def registry_symbols(registry_path=None):
 b=_c(registry_path);c=[s.strip().upper()for s in(b.get("symbols")or[]if _C(b,dict)else[])if _C(s,str)and s.strip()];a=cp.safe_read_json(Path(registry_path or ROOT/_a6/"x").resolve().parent.parent/_aO/"cache"/"active_pool.json")
 if _C(a,dict):c+=[u for k,n in(("members",None),("global_top20",None),("discovery_radar",None),("bottleneck_watchlist",25))for r in(a.get(k)or())[:n]if _C(r,dict)and _C(r.get(_S),str)and(u:=r[_S].strip().upper())]
 return list(dict.fromkeys(c))
def main():
 ap=argparse.ArgumentParser(description="Refresh quarterly revenue consensus cache");[ap.add_argument(k,**kw)for k,kw in(("--symbols",{"nargs":"*",_aK:None}),("--if-older-than-hours",{"type":float,_aK:MAX_AGE_HOURS}),("--cache-path",{"type":Path,_aK:DEFAULT_CACHE_PATH}),("--registry-path",{"type":Path,_aK:None}))];a=ap.parse_args();g=cp.utc_now(floor_sec=True)
 if a.if_older_than_hours<0 or not math.isfinite(a.if_older_than_hours):return 2
 if a.symbols is None and not registry_consensus_enabled(a.registry_path):print("CONSENSUS_COLLECTION_SKIPPED: consensus_enabled is not true in the registry");return 0
 k=cf=0;yp=a.cache_path.parent/_bl;e=registry_symbols(a.registry_path)if a.symbols is None else a.symbols;ok=b=c=0
 for d in e:
  if k>=3 or _yb().yahoo_cooldown(path=yp)>0:print(f"CARRY_FORWARD {d}: Yahoo 429 breaker open, cached rows kept");cf+=1;continue
  try:(print(f"Refreshed {d}: {len(f.get('quarters',[]))} quarters"),ok:=ok+1)if(f:=refresh_symbol(d,g,max_age_hours=a.if_older_than_hours,cache_path=a.cache_path))else(print(f"No usable consensus for {d} (fewer than {MIN_ANALYSTS} analysts or an unsupported response); no capture kept"),b:=b+1)
  except Exception as exc:
   if _is429(exc):k+=1;cf+=1;_yb().yahoo_mark(True,path=yp);print(f"CARRY_FORWARD {d}: HTTP 429, cached rows kept");continue
   print(f"Error refreshing {d}: {exc}");c+=1
  k=0
 print(f"CONSENSUS_REFRESH symbols={len(e)} refreshed={ok} unusable={b} failed={c} carry_forward={cf}");return 0 if c==0 else 1
FORMS=frozenset({"10-K","10-K/A","10-Q","10-Q/A","20-F","40-F","6-K","6-K/A","20-F/A","40-F/A"});_XT=(cp.safe_read_json(ROOT/_a6/"bottleneck-search-catalog-v1.json")or{}).get("xbrl_tags")or{};TAGS={**{k:tuple(v)for k,v in(_XT.get("gaap")or{}).items()},"debt_part":tuple(t for a,t in cp.LTD_TAGS[1:]if a==_am),"ie":tuple(t for a,t in cp.IE_TAGS if a==_am),"fl":tuple(t for a,t in cp.FL_TAGS if a==_am),"sbc":tuple(t for a,t in cp.SBC_TAGS if a==_am)};IFRS_TAGS={**{k:tuple(v)for k,v in(_XT.get("ifrs")or{}).items()},"ie":tuple(t for a,t in cp.IE_TAGS if a==_K18),"fl":tuple(t for a,t in cp.FL_TAGS if a==_K18),"sbc":tuple(t for a,t in cp.SBC_TAGS if a==_K18)};KEYS,MERGE_KEYS,TAX_CAP,TAX_DEFAULT,STALE_DAYS,PREPAY_TTL_DAYS,TTM_SAME_PERIOD_DAYS,TTM_ALIGN_DAYS=(_aF,"roe","dr","nde",_ag,"fm","rc","r2","pc","gm"),frozenset({_ai}),.4,.21,800,400,7,100;_a=functools.lru_cache(maxsize=4096)(date.fromisoformat);_near,_fy,_same,_all=lambda a,b,days:abs((a-b).days)<=days,lambda r:350<=(_a(r[_l])-_a(r[_J])).days<=380,lambda*ends:(max(ds:=[_a(e)for e in ends])-min(ds)).days<=TTM_SAME_PERIOD_DAYS,lambda reason,r2:{k:r2 if k=="r2"else reason for k in KEYS}
def unit_of(facts):
 a={}
 for i,f in(_am,TAGS[_G]),(_K18,IFRS_TAGS[_G]):
  for j in f:
   for c,g in((((facts.get(_aj)or{}).get(i)or{}).get(j)or{}).get("units")or{}).items():
    if d:=[r[_l]for r in g if _C(r,dict)and r.get("form")in FORMS and r.get(_l)and _J in r]:h,n=a.get(c,("",0));a[c]=max(h,max(d)),n+len(d)
 if not a:return _N
 b=max(v[0]for v in a.values());e=f"{int(b[:4])-1}{b[4:]}"if b[:4].isdigit()else"";return max(a,key=lambda u:(a[u][0]>=e,a[u][1],a[u][0],u==_N))
def _true_years(units,unit):
 """The rows of a unit without full years that a quarterly report tagged by mistake (core_primitives.latest_facts applies the same rule)."""
 groups={}
 for r in units.get(unit)or():
  if _C(r,dict):groups.setdefault((r.get(_J),r.get(_l)),[]).append(r)
 return[r for g in groups.values()for r in(cp._drop_mistagged_years(g)if len(g)>1 and g[0].get(_J)else g)]
_cands=lambda facts,key,duration,unit=None:((b:=[],unit:=unit if unit is not None else unit_of(facts)),[(c:={},[c.__setitem__(k,r)for r in _true_years((((facts.get(_aj)or{}).get(d)or{}).get(e)or{}).get("units")or{},unit)if r.get("form")in FORMS and r.get(_l)and _C(r.get(_B),(int,float))and(_J in r)==duration and((k:=(r.get(_J,""),r[_l]))not in c or str(r.get(_M))>=str(c[k].get(_M)))],b.append(list(c.values()))if c else None)for d,e in[(_am,t)for t in TAGS[key]]+[(_K18,t)for t in IFRS_TAGS.get(key,())]],(a:={},[a.__setitem__(k,r)for rs in b for r in rs if(k:=(r.get(_J,""),r[_l]))not in a or str(r.get(_M))>str(a[k].get(_M))],b.append(list(a.values())))if key in MERGE_KEYS and len(b)>1 else None,sorted(b,key=lambda rs:(max(r[_l]for r in rs),key not in("ni","eq")and len(rs)),reverse=True))[-1];_ttm=lambda rows,upto=None:None if not(rows:=[r for r in rows if upto is None or r[_l]<=upto])else(d:=max(rows,key=lambda r:(r[_l],(_a(r[_l])-_a(r[_J])).days)),(d[_B],d[_l],str(d.get(_M)))if _fy(d)else([(s:=i,e:=h)for i,h in[(_a(d[_J]),_a(d[_l]))]],g:=(e-s).days,fy:=next((r for r in rows if _fy(r)and _near(_a(r[_l]),s-timedelta(days=1),7)),None),f:=next((r for r in rows if _near(_a(r[_J]),s-timedelta(days=365),10)and _near(_a(r[_l]),e-timedelta(days=365),10)and abs((_a(r[_l])-_a(r[_J])).days-g)<=12),None),(fy[_B]+d[_B]-f[_B],d[_l],str(d.get(_M)))if fy and f else(c:={},[c.__setitem__(r[_l],r)for r in rows if 80<=(_a(r[_l])-_a(r[_J])).days<=100 and(r[_l]not in c or str(r.get(_M))>=str(c[r[_l]].get(_M)))],q4:=[c[k]for k in sorted(c)[-4:]],(sum(r[_B]for r in q4),q4[-1][_l],max(str(r.get(_M))for r in q4))if len(q4)==4 and all(75<=(_a(b[_l])-_a(a[_l])).days<=110 and _a(a[_l])<_a(b[_J])for a,b in zip(q4,q4[1:]))else None)[-1])[-1])[-1];_fy_pair,_r2_reason=lambda rows:(a[-1],b)if(a:=sorted((r for r in rows if _fy(r)),key=lambda r:r[_l]))and(b:=next((r for r in a if _near(_a(r[_l]),_a(a[-1][_l])-timedelta(days=730),25)),None))else None,lambda px:a if _C(a:=(px.get("return_reasons")or{}).get("cagr_2y"),str)and re.fullmatch(r"[A-Z][A-Z0-9_]{2,39}",a)else"TWO_YEAR_RETURN_BELOW_MINUS_100"if _C(b:=px.get("ret_2y"),(int,float))and b<=-1. else _bj;since_first_close=lambda px:cp.try_call(lambda:(lambda jumps:(lambda closes:(lambda d0,c0,d1,c1:(lambda days:None if days<7 or c0<=0 or c1<=0 else[round(((c1/c0)**(365.25/days)-1 if days>=365 else c1/c0-1)*100,1)+0.,d1,d0])((_a(d1)-_a(d0)).days))(*[x for d,c in(closes[0],closes[-1])for x in(d,c)]))([c for c in px[_aY]if not jumps or c[0]>max(jumps)]))([str(j["date"])for j in px.get("outlier_jumps")or[]]),None,(TypeError,KeyError,ValueError,IndexError));compute=lambda facts,price_row,today,prepay=None,fx=None,*,unit=None:(unit:=unit if unit is not None else unit_of(facts)if facts else _N,b:=_y(facts,price_row,today,prepay,unit=unit),(a:=((fx or{}).get(unit)or{}).get(_aR),b.__setitem__(_ag,[round(b[_ag][0]*a),*b[_ag][1:]]if _C(a,(int,float))and not _C(a,bool)and a>0 else"NO_FX_RATE"))if unit!=_N and _C(b.get(_ag),list)else None,c:=since_first_close(price_row)if b.get("r2")==_bj and _C(price_row,dict)else None,{**b,**({"r2s":c}if c else{})})[-1]
INTEREST_MATERIAL,MAX_INTEREST_RATE=.02,.2
def _debt(rows,day):
 """Interest-bearing debt at the balance-sheet date, or None without a debt tag."""
 top=lambda k:max((r[_B]for rs in rows(k,False)for r in rs if r[_l]==day),default=None)
 add=lambda*x:None if all(v is None for v in x)else sum(v or 0. for v in x)
 short=top("debt_st");cur=top("debt_now")
 if cur is None:cur=add(top(_aV),short)
 if(lt:=top(_a2))is not None:return add(cur,lt)
 # a filer that tags total debt only in its annual report keeps that total for a year
 total=max(((r[_l],r[_B])for rs in rows(_aW,False)for r in rs if 0<=(_a(day)-_a(r[_l])).days<=400),default=(None,None))[1]
 return max((v for v in(add(cur,top("debt_part")),None if total is None else add(total,short))if v is not None),default=None)
def _y(facts,price_row,today,prepay=None,*,unit=None):
 c={};px=price_row if _C(price_row,dict)else None;ag=None if px is None else px.get("cagr_2y");c["r2"]="NO_PRICE_ROW"if px is None else _aX if px.get(_bF)!=_au else _r2_reason(px)if not _C(ag,(int,float))else[round(ag*100,1)+0.,str(px.get("asof")),str(px.get("asof"))]
 if not facts:return _all(_by,c["r2"])
 if not((facts.get(_aj)or{}).get(_am)or(facts.get(_aj)or{}).get(_K18)):return _all(_bt,c["r2"])
 u,aj=unit if unit is not None else unit_of(facts),{};n=lambda k,dur:aj.setdefault((k,dur),_cands(facts,k,dur,unit=u));at=lambda k,d:next((r[_B]for rs in n(k,False)for r in rs if r[_l]==d),None);w=lambda k,d,upto=None:next((t for rs in n(k,True)if(t:=_ttm(rs,upto))is not None and abs((_a(t[1])-_a(d)).days)<=TTM_ALIGN_DAYS),None)
 if not(ac:=next(iter(n(_a4,False)),None)):return _all("NO_BALANCE_SHEET",c["r2"])
 y=max(ac,key=lambda r:r[_l]);h,ai=y[_l],str(y.get(_M))
 if(today-_a(h)).days>STALE_DAYS:return _all("FACTS_STALE",c["r2"])
 a={k:w(k,h)for k in(_G,"oi","gp",_ak,"pre","tax","ni","da",_L,_ai,"fl","sbc")};b=lambda k:None if a[k]is None else a[k][0];eq,af=at("eq",h),at("cash",h)or 0.;ae=_debt(n,h)or 0.;s=lambda v,d=h,f=ai:[v,d,f];oi,e,mm=b("oi"),b(_G),"TTM_PERIOD_MISMATCH";ie=w("ie",h)
 # interest that no tagged debt can explain means the debt is untagged, not zero
 no_debt=bool(ie and oi and ie[0]>max(INTEREST_MATERIAL*abs(oi),MAX_INTEREST_RATE*ae))
 if oi is None:c[_aF]=c["nde"]="NO_OPERATING_INCOME_TTM"
 else:ah,ak=b("pre"),b("tax");al=min(max(ak/ah,0.),TAX_CAP)if ah and ah>0 and ak is not None and _same(a["oi"][1],a["pre"][1],a["tax"][1])else TAX_DEFAULT;ic,m=None if eq is None else ae+(eq if(q:=at(_a5,h))is None else q)-af,None if b("da")is None else oi+b("da");c[_aF]="NO_LIABILITIES"if no_debt else"NO_EQUITY"if ic is None else mm if not _same(a["oi"][1],h)else"INVESTED_CAPITAL_NONPOSITIVE"if ic<=0 else s(round(oi*(1-al)/ic*100,1));c["nde"]="NO_LIABILITIES"if no_debt else"NO_DA_TTM"if m is None else mm if not _same(a["oi"][1],a["da"][1],h)else"EBITDA_NONPOSITIVE"if m<=0 else s(round((ae-af)/m,2))
 c["roe"]="NO_NET_INCOME_TTM"if b("ni")is None else"NO_EQUITY"if eq is None else mm if not _same(a["ni"][1],h)else"EQUITY_NONPOSITIVE"if eq<=0 else s(round(b("ni")/eq*100,1));o,x=at("liab",h),at(_a5,h);o=o if o is not None else None if eq is None else y[_B]-(x if x is not None else eq);c["dr"]="NO_LIABILITIES"if o is None else"ASSETS_NONPOSITIVE"if y[_B]<=0 else s(round(o/y[_B]*100,1))
 if b(_L)is None or b(_ai)is None or not _same(a[_L][1],a[_ai][1]):c[_ag]=c["fm"]="NO_CFO_TTM"if b(_L)is None else"NO_CAPEX_TAG"if b(_ai)is None else mm
 else:
  ad=b("fl")if a["fl"]is not None and _same(a[_L][1],a["fl"][1])else None;sb=abs(b("sbc"))if a["sbc"]is not None and _same(a[_L][1],a["sbc"][1])else 0.;j=bool(e and e>0 and _same(a[_L][1],a[_G][1]));ab=max(0.,abs(ad)-.05*e)if ad is not None and e and e>0 else 0.;f=b(_L)-b(_ai)-ab-sb
  if j and f>e:c[_ag]=c["fm"]="FCF_EXCEEDS_REVENUE"
  else:c[_ag]=s(round(f),a[_L][1],a[_L][2]);c["fm"]=_aH if not e or e<=0 else mm if not _same(a[_L][1],a[_G][1])else s(round(f/e*100,1),a[_L][1],a[_L][2])
 z=[p for rs in n(_G,True)if(p:=_fy_pair(rs))is not None];i=next((p for p in z if(today-_a(p[0][_l])).days<=STALE_DAYS),None);c["rc"]=("REVENUE_FY_STALE"if z else"REVENUE_HISTORY_UNDER_2Y")if i is None else"REVENUE_NONPOSITIVE"if i[0][_B]<=0 or i[1][_B]<=0 else[round(((i[0][_B]/i[1][_B])**.5-1)*100,1),i[0][_l],str(i[0].get(_M))];g=None if not prepay else w(_G,prepay[_u],prepay[_u]);c["pc"]="NO_PREPAYMENTS"if not prepay else"PREPAY_STALE"if(today-_a(prepay[_u])).days>PREPAY_TTL_DAYS else _aH if not e or e<=0 else mm if g is None or not _same(prepay[_u],g[1])else _aH if g[0]<=0 else"PREPAY_NEGLIGIBLE"if round(prepay[_I]/g[0]*100,1)==0 else[round(prepay[_I]/g[0]*100,1),prepay[_u],g[2]];q="gp"if b("gp")is not None else _ak;l=b("gp")if q=="gp"else None if b(_ak)is None else(e or 0)-b(_ak);aa=b(_ak)is not None and b(_ak)>0;c["gm"]=_bn if l is None else _aH if not e or e<=0 else mm if not _same(a[q][1],a[_G][1])else"GM_OUT_OF_RANGE"if abs(l/e*100)>1000 else _bn if q=="gp"and cp.is_synthetic_full_gm(l,e,aa)else s(round(l/e*100,1),a[q][1],a[q][2]);return{k:c[k]for k in KEYS}
def _read_facts_file(path):
 if not path or not(p:=Path(path)).is_file():return None
 if p.name.endswith(".gz"):d=cp.safe_read_gzip_json(p);return{"cik":d.get("cik"),_aj:d[_aj]}if _C(d,Mapping)and _C(d.get(_aj),Mapping)else None
 return cp.rjson(p)
def _load_facts_with(p,load=None):
 if not p or not p.is_file():return None
 return _read_facts_file(p)if str(p).endswith(".gz")else load(p)if load is not None else cp.rjson(p)
def build(universe,index,prices,today,load=None,fund=None,*,root=None):
 import global_universe as nsf;syms=[str(s).upper()for s in universe];pit={}
 if fund is not None and root is not None:
  miss=[s for s in syms if"."in s and not fund.get(s)]
  if miss and(conn:=nsf.open_runtime_store(Path(root)))is not None:
   try:pit=nsf.pit_series(conn,today.isoformat(),miss)
   except Exception:pit={}
   finally:nsf.close_safely(conn)
 c={}
 for b in syms:
  p=index.get(b,(None,None))[1];a=cp.try_call(lambda fp=p:_load_facts_with(fp,load),None,(OSError,ValueError))
  def _comp(doc=a,sym=b):u=unit_of(doc)if doc else _N;return compute(doc,((prices or{}).get("symbols")or{}).get(sym),today,prepayments(doc,u)if doc else None,((prices or{}).get("fx")or{}).get("rates"),unit=u)
  row=cp.try_do(_comp,lambda:{k:"METRIC_ERROR"for k in KEYS});fd=(fund.get(b)if fund is not None else None)or pit.get(b)
  if fund is not None and fd and row.get(_aF)in(_by,_bt):e=nsf.metrics(fd,today);row={**row,"xs":[v[0]if _C(v,list)else v for v in(e[k]for k in(_aF,"nde",_ag,"fm","gm","yoy","nim"))],**{k:e[k]for k in("yb","tb")if k in e}}
  c[b]=row
 return c
NO_SOURCE={".KS":_bm,".KQ":_bm,".T":"JP_EDINET_KEY_MISSING",".TW":_bc,".TWO":_bc}
_FI_CACHE={}
def _fi_sig(paths):return tuple((s.st_mtime_ns,s.st_size)if(s:=cp.try_call(p.stat,None,OSError))else None for p in paths)
def facts_index(root,now):
 import os,v345_collect as a;rt=Path(root);cf=a.companyfacts_cache_dir(rt);f=cf/"ciks";pd=cf.parent/"sec_pit"
 tpaths=(rt/"data/cache/v21/company_tickers_exchange.json",cf/_bd,cf/"company_tickers.json")
 su_p=rt/"data/cache/sec_universe/latest.json";cf_p=a.cache_path(rt,"sec_companyfacts")
 key=(str(rt.resolve()),now.date().isoformat(),_fi_sig((cf_p,su_p,f,pd,*tpaths)))
 if(hit:=_FI_CACHE.get(key))is not None:return dict(hit)
 b=a.load_fresh_cache(rt,"sec_companyfacts",now,max_age_hours=30*24.);c={}
 df={*cp.try_call(lambda:os.listdir(f),(),OSError)};dp={*cp.try_call(lambda:os.listdir(pd),(),OSError)}
 for e,d in((b or{}).get(_at)or{}).get("ciks",{}).items():
  n1,n2=f"CIK{e}.json",f"CIK{e}.json.gz";fp=pd/n2 if n2 in dp else f/n1
  for t in d.get("tickers")or[]:c.setdefault(str(t).upper(),(e,fp))
 t2c={}
 for tp in tpaths:
  if tp.is_file():
   for c0,t0,_,_ in cp.try_call(lambda p=tp:cp.iter_sec_tickers(cp.rjson(p)),(),(OSError,ValueError,KeyError,TypeError)):t2c.setdefault(t0.upper(),c0)
 su=cp.safe_read_json(su_p,{});recs=(su.get(_at)if _C(su,Mapping)and _C(su.get(_at),Mapping)else su).get("records")if _C(su,Mapping)else None
 for k,v in recs.items()if _C(recs,Mapping)else():
  if _C(v,Mapping)and v.get("t")and str(k).isdigit():t2c.setdefault(str(v["t"]).upper(),int(k))
 for tk,ci in t2c.items():
  if tk in c and((p0:=c[tk][1]).parent==pd and p0.name in dp or p0.parent==f and p0.name in df):continue
  n1,n2=f"CIK{ci:010d}.json",f"CIK{ci:010d}.json.gz"
  if n2 in dp:c[tk]=f"{ci:010d}",pd/n2
  elif n1 in df:c[tk]=f"{ci:010d}",f/n1
 if len(_FI_CACHE)>=8:_FI_CACHE.clear()
 _FI_CACHE[key]=c;return dict(c)
collector_cache=lambda root,now:(a:=__import__("v345_collect"),b:=a.load_fresh_cache(root,"nonus_revenue",now,max_age_hours=96.),b[_at]if b and _C(b.get(_at),dict)else{})[-1];_instants,_li_stock=lambda facts,tag,unit=_N,instant=True,taxonomy=_am:(lambda best:([best.__setitem__(r[_l],r)for r in((((facts.get(_aj)or{}).get(taxonomy)or{}).get(tag)or{}).get("units")or{}).get(unit)or[]if _C(r,dict)and r.get(_l)and(_J not in r)==instant and cp.pos_float(r.get(_B))is not None and(r[_l]not in best or str(r.get(_M))>=str(best[r[_l]].get(_M)))],[best[k]for k in sorted(best)])[1])({}),lambda facts,tag,unit=_N,taxonomy=_am:None if not(a:=_instants(facts,tag,unit,taxonomy=taxonomy))else{_I:a[-1][_B],_u:a[-1][_l],**({_az:a[-2][_B]}if len(a)>1 else{})};inventory_yoy=lambda facts,as_of,anchor=None:None if not(a:=_instants(facts,"InventoryNet"))or(as_of-(b:=date.fromisoformat(a[-1][_l]))).days>200 or anchor and abs((b-date.fromisoformat(anchor)).days)>15 else None if(c:=next((r for r in a if abs((b-date.fromisoformat(r[_l])).days-365)<=15),None))is None else a[-1][_B]/c[_B]-1;prepayments=lambda facts,unit:None if not(c:={d:h for g,e in((_am,(_be,_bb,_ba,_bi,_bf,_bw,_bk,_bg)),(_K18,(_bp,)))for d in e if(h:=_li_stock(facts,d,unit,g))})else(f:=max(r[_u]for r in c.values()),at:={d:r[_I]for d,r in c.items()if r[_u]==f},b:=at.get(_be)or at.get(_bp)or at.get(_bw)or(at.get(_bb,0)+at.get(_ba,0)or at.get(_bk,0)+at.get(_bg,0)),a:=at.get(_bi,0)+at.get(_bf,0),{_I:b+a,_u:f,_aJ:a}if b+a>0 else None)[-1]
_filed=lambda b:[{**q,_M:max(o[_M]for o in p)}for q,p in zip(b[_bu],b["operands"])]
def _z(facts,sha,as_of):import sec_core_b33 as b33,v345_collect as offslot;_,d,a,_=b33._extract_quarter_series_guarded(facts);no=object();return{_E:[{_l:e,_A:r[_B],_M:r.get(_M)}for e,r in sorted(a.items())if r.get("unit")==d],_P:d,_aI:_an}if a else{_R:"NO_SERIES_GAAP"}if(c:=cp.try_call(lambda:offslot.extract_ifrs_companyfacts(facts,sha,report_day=as_of),no))is no else{_E:_filed(q[_bo]),_P:q["revenue_unit"],_aI:_an}if(q:=c["direct_quarterly"]).get(_ao)=="OK"else(g:=c.get("primary_currency"),b:=[r for r in c["annual_rows"]if r["unit"]==g],{_T:{_l:b[0][_l],_A:b[0][_B],_az:f[_B]},_P:g}if(f:=next((r for r in b if(date.fromisoformat(b[0][_l])-date.fromisoformat(r[_l])).days>=330),None))else{_R:q.get(_af)or'NO_SERIES_IFRS'})[-1]
_price,_contiguous_quarters=lambda row,fx:{_aG:row[_K14],_O:row[_ad],_aD:row[_aY],_aQ:row.get(_av),_aL:bool(row.get("adr_ratio")),"fx":fx}if row and row.get(_bF)==_au and row.get(_aY)else None,lambda quarters:_run(quarters)
def _aa(root, sym, fx, bars_cache):
 a = bars_cache.get(sym) if bars_cache is not None else None
 if a is None:
  a = cp.safe_read_json(root / "data/cache/universe_prices/bars" / cp.bar_cache_name(sym), [])
  if bars_cache is not None and _C(a, list):
   bars_cache[sym] = a
 if not (_C(a, list) and len(a) >= 130):
  return None
 b = [[f"{r[0]//10000:04d}-{r[0]//100%100:02d}-{r[0]%100:02d}", round(r[1], 4)] for r in a[::-1][:5 * 156:5][::-1] if _C(r, list) and len(r) >= 2]
 if len(b) < 26:
  return None
 mr = cp.market_record(sym) or {}
 ccy = str(mr.get("quote_ccy") or mr.get("currency") or mr.get("ccy") or _N)
 return {_aG: a[len(a) - 1][1], _O: ccy, _aD: b, _aQ: None, _aL: False, "fx": fx}
def build_inputs(report,root,now,price_doc=None,fund=None,*,index=None,tw=None,load=None,parents=None,bars_cache=None):
 import core_primitives as active_pool,build_price_shards as t05,global_universe as nsf,publish_sealed_snapshot as v358_u4,v345_collect as offslot;root,m=Path(root),now.date();y={c[_S]:af["id"]for af in active_pool.layers_doc(root)["layers"]for c in af["capturers"]};index=index if index is not None else facts_index(root,now);o=collector_cache(root,now);ab={**{str(s).upper():b for s,b in(o.get("bases")or{}).items()if _C(b,dict)},**(report.get(_bo)or{})};h,t=o.get("reasons")or{},{r[_aM]:r for r in report.get("ranks",[])};ag=_try(lambda:load_cache(root/"data/cache/revenue_consensus_quarterly.json"),{});n=cp.parse_utc_iso((price_doc or{}).get("generated_at"),strict_z=True)if _C(price_doc,dict)else None;price_doc=price_doc if n is not None and timedelta(minutes=-5)<=now-n<=t05.MAX_CACHE_AGE else None;fx={c:v[_aR]for c,v in((price_doc or{}).get("fx")or{}).get("rates",{}).items()if _C(v,dict)and v.get(_aR)};ns_p=_try(lambda:(offslot.load_fresh_cache(root,"nonsec_fundamentals",now,max_age_hours=336.,merge_shards=False)or{}).get(_at)or{},{});fmap={str(k).upper():str(v)[:10]for k,v in(ns_p.get("fetched_at")or{}).items()}if _C(ns_p,dict)else{};tw=tw if tw is not None else({str(s).upper():v for s,v in(ns_p.get("tw")or{}).items()}if _C(ns_p,dict)else{});parents=parents if parents is not None else _try(lambda:v358_u4.adr_parents(root),{});ae,g={},{};i=[s for r in report["universe"]if"."in(s:=str(r[_aM]).upper())]
 if i and(j:=nsf.open_runtime_store(root))is not None:
  try:g=nsf.pit_series(j,m.isoformat(),i)
  except Exception:g={}
  finally:nsf.close_safely(j)
 pool={m["symbol"]:m.get("yoy")for m in(active_pool.load(root)or{}).get("members",[])}
 for aj in report["universe"]:
  f=str(aj[_aM]).upper();a:dict[str,Any]={_S:f,_V:y.get(f)}
  try:
   ah,u=index.get(f,(None,None));d=_load_facts_with(u,load)
   if d:
    a.update(_z(d,str(ah),m))
    if a.get(_P)and(cl:=prepayments(d,a[_P])):a[_br]={_I:cl[_I],_u:cl[_u],**({_aJ:cl[_aJ]}if cl[_aJ]else{})}
    if(am:=t05.extract_sec_dei_shares(d))and(al:=_instants(d,"WeightedAverageNumberOfDilutedSharesOutstanding",_av,instant=False)):a[_av]={"basic_now":am[_av],_bx:al[-1][_B]}
   if l:=ab.get(f):w={q[_l]:q for q in a.get(_E,[])};w.update({q[_l]:q for q in _filed(l)});a.update(quarters=[w[k]for k in sorted(w)],quarters_kind=_an,yoy=l.get("yoy"),yoy_prev=l.get("yoy_prev"),rev_ccy=l["operands"][0][0]["unit"]);a.pop(_R,None)
   if not a.get(_E)and not a.get(_T)and f in t:r=t[f];a.update(annual={_l:r[_aT],_A:r["annual_revenue_usd"],_az:r["prior_annual_revenue_usd"]},rev_ccy=_N);a.pop(_R,None)
   if d and not a.get(_T)and len(_contiguous_quarters(a.get(_E)))<4 and(aa:=v358_u4.sec_annual(d))and re.fullmatch(r"[A-Z]{3}",aa[_O]):a.update(annual={k:aa[k]for k in(_l,_A,_az)},rev_ccy=aa[_O]);a.pop(_R,None)
   e_f,e_g=(fund or{}).get(f),g.get(f)
   e=nsf._pit_merge(e_g,e_f,m.isoformat(),fmap.get(f))if(e_g and e_f)else(e_f or e_g)
   qs,ai=(nsf.quarters(e),nsf.currency(e))if e else([],None)
   # a 20-F filer reports to the SEC once a year: its newer quarters are the base, or "the next 12 months" would be less than the last ones
   if ai and len(_contiguous_quarters(qs))>=4 and len(_contiguous_quarters(a.get(_E)))<4 and(known:=a.get(_T)or(a.get(_E)or[None])[-1])and str(known.get(_l)or"")<qs[-1][_l]:[a.pop(k,None)for k in(_T,_E,"yoy","yoy_prev")];ai!=a.get(_P)and a.pop(_br,None)
   if not a.get(_E)and not a.get(_T)and e:
    ac=nsf.annual(e,False)
    if ai and(len(qs)>=4 or ac):a.update(rev_ccy=ai,**{_E:qs,_aI:_an}if len(qs)>=4 else{},**{_T:ac}if ac else{});a.pop(_R,None)
   if e and ai:
    if qs and not a.get(_E):a["all_quarters"]=qs
    cs_e,ccy_g,_=nsf._ccy_guard(e,m.isoformat());c_use=ccy_g or ai
    ar_e=nsf._pit_rows(cs_e,"annualTotalRevenue",m.isoformat())or nsf._pit_rows(cs_e,"annualOperatingRevenue",m.isoformat())
    if ar_e:a["ann_series"]=[[d0,float(v0)]for d0,v0 in ar_e if cp.pos_float(v0)]
    tr_e=nsf._pit_rows(cs_e,"trailingTotalRevenue",m.isoformat())or nsf._pit_rows(cs_e,"trailingOperatingRevenue",m.isoformat())
    tr_ni_set=False
    if tr_e and not a.get(_E):
     td0,tv0=tr_e[len(tr_e)-1];ae0,av0=ar_e[len(ar_e)-1]if ar_e else(str((a.get(_T)or{}).get(_l)or""),(a.get(_T)or{}).get(_A))
     if cp.pos_float(tv0)and ae0 and 120<=(_a(td0)-_a(ae0)).days<=260:
      a.update(rev_ccy=c_use,annual={_l:td0,_A:float(tv0),**({_az:float(av0)}if cp.pos_float(av0)else{})});a.pop(_R,None)
      tni=nsf._pit_rows(cs_e,"trailingNetIncome",m.isoformat())
      if tni and tni[len(tni)-1][0]==td0:
       tr_ni_set=True
       if tni[len(tni)-1][1]<=0:a["loss_making"]=True
    if not tr_ni_set:
     qni=nsf._pit_rows(cs_e,"quarterlyNetIncome",m.isoformat())
     ani=nsf._pit_rows(cs_e,"annualNetIncome",m.isoformat())
     q4_ok=len(qni)>=4 and all(rt.QUARTER_GAP_DAYS[0]<=(_a(qni[k+1][0])-_a(qni[k][0])).days<=rt.QUARTER_GAP_DAYS[1]for k in range(len(qni)-4,len(qni)-1))and(not ani or qni[len(qni)-1][0]>=ani[len(ani)-1][0])
     ni_v=sum(v0 for _,v0 in qni[-4:])if q4_ok else(ani[len(ani)-1][1]if ani else None)
     if not a.get("loss_making")and ni_v is not None and ni_v<=0:a["loss_making"]=True
   if not a.get("loss_making")and f in t and(nim_v:=_num(t[f].get("net_income_margin")))is not None and nim_v<=0:a["loss_making"]=True
   if not a.get("loss_making")and d:
    ni_t=next((x for rs in _cands(d,"ni",True,unit=a.get(_P)or unit_of(d))if(x:=_ttm(rs,m.isoformat()))is not None and(m-_a(x[1])).days<=STALE_DAYS),None)
    if ni_t is not None and ni_t[0]<=0:a["loss_making"]=True
   if an:=_try(lambda:v358_u4.yoy_alt(d,e,tw.get(f)or tw.get(parents.get(f,"")),m),None):a["yoy_alt"]=an
   if d and(ak:=inventory_yoy(d,m,(a.get(_E)or[{}])[-1].get(_l)or(a.get(_T)or{}).get(_l)))is not None:a["inv_yoy"]=ak
   if not a.get(_E)and not a.get(_T):a[_R]=h.get(f)or a.get(_R)or next((v for k,v in NO_SOURCE.items()if f.endswith(k)),"NO_PERIODIC_REVENUE_SOURCE")
   if _C(z:=ag.get(f),list)and z:a["consensus"]=z[-1]
   if px:=_price(((price_doc or{}).get("symbols")or{}).get(f),fx)or _aa(root,f,fx,bars_cache):a[_K14]=px
  except Exception:a.setdefault(_R,"INPUT_ERROR")
  if f in pool:a["pool_yoy"]=pool[f]
  ae[f]=a
 return ae
rt=cp;LADDERS_SCHEMA,ANCHOR_MAX_DAYS,LAYER_MIN,PEER_CAP,OWN_LABEL,OWN_CLAMP,PEER_LAYER_MIN,SANITY,LIABILITY_MIN="estimate-ladders-v1",rt.MAX_ANCHOR_DAYS,3,.3,"自身年增延續（±50%）",.5,5,(.3,2.5),.05;PS_MIN_SAMPLES,PS_FACT_MIN,FILING_LAG_DAYS,PS_WEEKS,PX_HORIZON_WEEKS,PX_ORIGIN_STEP,PX_MIN_HISTORY,PX_BACKTEST_MIN,PX_BASE_RANGE,PX_SPREAD_MAX=60,26,45,104,52,4,40,6,(-80.,3e2),3e2;PX_RANGE_REASON,PX_SPREAD_REASON,HALVED="超出模型可信範圍:基準12M超出-80%至+300%","超出模型可信範圍:熊牛價差過大","線性折半推估";REV_LABELS,ORD_LABELS={2:"分析師共識(>=3家)",3:"趨勢法",4:"歷史年增",5:"同層成長中位數"},{4:"預收款/合約負債(不是訂單)",5:"營收推估需求量(非已簽約訂單)"};sig,_num,_pos,_el_day,_clamp,_fwd=lambda x,n=3:float(f"{x:.{n}g}"),cp.finite_float,cp.pos_float,rt._day,lambda g:min(rt.GROWTH_CAP,max(rt.GROWTH_FLOOR,g)),lambda base,g:[b*(1+g)for b in base];_n=lambda rates:(None,"NO_ALIGNED_YOY")if not(b:=[r for r in rates if r is not None])else(None,"YOY_OUT_OF_RANGE")if abs(a:=rt._middle(b))>rt.YOY_FAULT else(g:=_clamp(a),_a7 if g!=a else None);_run=lambda quarters:(f:={(d,v):_el_day(q.get(_M))for q in(quarters if _C(quarters,list)else[])if _C(q,Mapping)and(d:=_el_day(q.get(_l)))and(v:=_pos(q.get(_A)))},a:=sorted(f),b:=a[-1:],all(rt.QUARTER_GAP_DAYS[0]<=(b[0][0]-c[0]).days<=rt.QUARTER_GAP_DAYS[1]and[b.insert(0,c)]for c in reversed(a[:-1])),[{_l:d.isoformat(),_A:v,_M:f[d,v]}for d,v in b])[-1]
def _base(inp,as_of):
 if len(e:=_run(inp.get(_E)))>=4:l4=e[-4:];a,c,b=_el_day(l4[-1][_l]),_an if inp.get(_aI)==_an else"MARKET",[q[_A]for q in l4]
 elif _C(d:=inp.get(_T),Mapping)and(f:=_pos(d.get(_A)))is not None and(g:=_el_day(d.get(_l)))is not None:a,c,b=g,"ANNUAL",[f/4]*4
 else:return None,None,None,_aP
 return(None,None,None,"ANCHOR_STALE")if not 0<=(as_of-a).days<=ANCHOR_MAX_DAYS else(b,a,c,None)
_p=lambda inp:(lambda y,yp,r:[y if y is not None else r[-1]/r[-5]-1 if len(r)>=5 else None,yp if yp is not None else r[-2]/r[-6]-1 if len(r)>=6 else None])(_num(inp.get("yoy")),_num(inp.get("yoy_prev")),[q[_A]for q in _run(inp.get(_E))]);_b=lambda inp:c/a-1 if _C(b:=inp.get(_T),Mapping)and(c:=_pos(b.get(_A)))and(a:=_pos(b.get(_az)))else sum(r[-4:])/sum(r[-8:-4])-1 if len(r:=[q[_A]for q in _run(inp.get(_E))])>=8 else None;fact_yoy=lambda inp:(round(a*100,1),"Y"if _C(inp.get(_T),Mapping)else"T")if(a:=_b(inp))is not None else(round(q*100,1),"Q")if(q:=_p(inp)[0])is not None else(round(float(b[0]),1),{'Q':'Q','M':'M','C':'C','A':'Y','T':'X'}[b[1]])if _C(b:=inp.get("yoy_alt"),list)and len(b)==3 and _num(b[0])is not None and abs(b[0])<100000 and b[1]in('Q','A','T','M','C')else None;own_growth=lambda inp:_clamp(a)if(g:=_n(_p(inp))[0])is None and(a:=_b(inp))is not None and abs(a)<=rt.YOY_FAULT else g;_own_errors=lambda r:{"L3":[abs(r[t-3]*(1+g)-r[t+1])/r[t+1]for t in range(5,len(r)-1)if(g:=_n([r[t]/r[t-4]-1,r[t-1]/r[t-5]-1])[0])is not None],"L4":[abs(r[t-3]*(1+_clamp(g4))-r[t+1])/r[t+1]for t in range(7,len(r)-1)if abs(g4:=sum(r[t-3:t+1])/sum(r[t-7:t-3])-1)<=rt.YOY_FAULT]};_t=lambda name,series,layers:(r:=series[name],b:=p if len(p:=[k for k in series if k!=name and layers.get(k)==layers.get(name)])>=LAYER_MIN else[k for k in series if k!=name],[abs(r[t-3][_A]*(1+_clamp(statistics.median(yo)))-r[t+1][_A])/r[t+1][_A]for a in range(1,len(r)-4)if(t:=len(r)-1-a)>=3 and(f:=r[t][_M])and(yo:=[y[_A]/x[_A]-1 for p in b if len(s:=series[p])>=5+a and(x:=s[len(s)-5-a])[_M]and(y:=s[len(s)-1-a])[_M]and max(x[_M],y[_M])<=f])])[-1];backtests=lambda inputs:(a:={k:r for k,v in inputs.items()if len(r:=_run(v.get(_E)))>=6},b:={k:{**_own_errors([q[_A]for q in r]),"L5":_t(k,a,{x:str(inputs[x].get(_V))for x in a})}for k,r in a.items()},{"own":b,"pool":{m:[e for o in b.values()for e in o[m]]for m in("L3","L4","L5")}})[-1];band=lambda bt,name,method,proxy=False:((d:=bt["own"].get(name,{}).get(method,[]),c:=bt["pool"][method]),[(b:=f,a:=e)for f,e in[(d,"own")if len(d)>=3 else(c,"pool")if len(c)>=3 else([],None)]],{_ah:sig(statistics.median(b)*100)if b else None,"n":len(b),_aq:"proxy_"+method if proxy and a else a,"h":"1Q"})[-1];_d=lambda pairs,layer_val,layers,min_layer:(a,True)if len(a:=[v for k,v in pairs if layers.get(k)==layer_val])>=min_layer else([v for _,v in pairs],False)
def _fill_years(known,base,anchor,years):
 """Next four quarters from the analysts' fiscal-year totals, or None. A quarter without its own estimate takes its fiscal year's remainder, split like the same quarters a year earlier."""
 v=dict(enumerate(base,-4))|dict(enumerate(known))
 for y in years:
  days=(_a(y[_l])-anchor).days;k=round(days/91.3)
  if abs(days-k*91.3)>20 or not 0<=k<=8:return None
  year=range(k-4,k);left=[t for t in year if t not in v]
  if not left:continue
  if any(t-4 not in v for t in left):return None
  rest=y[_A]-sum(v[t]for t in year if t in v);last=sum(v[t-4]for t in left)
  if not SANITY[0]*last<=rest<=SANITY[1]*last:return None
  v|={t:v[t-4]*rest/last for t in left}
 return[v[t]for t in range(4)]if all(t in v for t in range(4))else None
def _l2(inp,base,anchor,ccy,as_of):
 c=inp.get("consensus")
 if not _C(c,Mapping):return"NO_CONSENSUS"
 if not validate_consensus_entry(c):return"CONSENSUS_INVALID"
 if not 0<=(as_of-_a(c[_aB][:10])).days<=2:return"CONSENSUS_STALE"
 if c[_ad]!=ccy:return"CONSENSUS_CCY_MISMATCH"
 qs=c[_E]
 qs_ok=[q for q in qs if q[_aZ]>=MIN_ANALYSTS]
 if not qs_ok:return"CONSENSUS_INVALID"
 prev_d=anchor
 for q in qs_ok:
  qd=_el_day(q[_l])
  if qd is None or not rt.QUARTER_GAP_DAYS[0]<=(qd-prev_d).days<=rt.QUARTER_GAP_DAYS[1]:return"CONSENSUS_MISALIGNED"
  if not SANITY[0]<=q[_A]/(sum(base)/4)<=SANITY[1]:return"CONSENSUS_OUT_OF_RANGE"
  prev_d=qd
 known=[q[_A]for q in qs_ok];n=len(known);r={_u:c[_aB][:10]}
 if f:=_fill_years(known,base,anchor,c.get("years",[])):return{"f":f,**r}
 return{"f":known+_fwd(base[n:],_clamp(known[-1]/base[n-1]-1)),"label":f"分析師共識{n}季＋外推{4-n}季",**r}
def revenue_ladder(name,inp,as_of,cohorts,bt):
 e,c,p,q=_base(inp,as_of)
 if e is None:return{_K:None,_af:str(inp.get(_R)or q),_aN:[f"L{i}:{q}"for i in range(2,6)],**({"fy":[n[0],n[1],"STALE"]}if(n:=fact_yoy(inp))else{})}
 u,h,j,d,m=str(inp.get(_P)or""),[],None,False,REV_LABELS[5]
 f=_l2(inp,e,c,u,as_of)
 if _C(f,dict):j=2,f
 else:h.append(f"L2:{f}")
 if j is None:
  g3,w3=_n(_p(inp))if p==_an else(None,"NO_FILING_QUARTERS")
  if g3 is not None:j,d=(3,{"f":_fwd(e,g3),_u:c.isoformat()}),w3==_a7
  else:
   h.append(f"L3:{w3}");g4,w4=_n(_p(inp))if p=="MARKET"else(None,"NO_HISTORY_BASIS");d=g4 is not None and w4==_a7
   if g4 is None and(a:=_b(inp))is not None and abs(a)<=rt.YOY_FAULT:g4,d=_clamp(a),_clamp(a)!=a
   if g4 is not None:j=4,{"f":_fwd(e,g4),_u:c.isoformat()}
   else:h.append(f"L4:{w4}")
 if j is None:
  if(v:=fact_yoy(inp))is not None:r=v[0]/100;g5=max(-OWN_CLAMP,min(OWN_CLAMP,r));j,d,m=(5,{"f":_fwd(e,g5),_u:c.isoformat()}),g5!=r,OWN_LABEL
  elif s:=_d([(k,g)for k,g in cohorts[_a8].items()if k!=name and rt.GROWTH_FLOOR<g<rt.GROWTH_CAP],inp.get(_V),cohorts[_V],LAYER_MIN)[0]:j=5,{"f":_fwd(e,min(PEER_CAP,statistics.median(s))),_u:c.isoformat()}
  else:return{_K:None,_af:str(inp.get(_R)or"NO_COHORT"),_aN:h+["L5:NO_COHORT"]}
 lv,f=j;l,t=fact_yoy(inp),_num(inp.get("inv_yoy"));r=_p(inp)[0]if inp.get(_E)else None;r=l[0]/100 if r is None and l else r;o="CAP"if d else"INV"if t is not None and r is not None and t>r else"MEM"if inp.get(_V)=="memory"else None;b=band(bt,name,"L5"if lv==5 else"L4"if lv==4 else"L3",proxy=lv==2);return{_K:None,_af:'不外推：年增過高或屬週期性',_aN:h,_ap:e,"_f":f["f"],_ay:o,"_asof":f[_u],"_band":b,**({"fy":[l[0],l[1],o]}if l else{})}if o else{_K:lv,"label":m if lv==5 else f.get("label")or REV_LABELS[lv],_O:u,_as:sig(sum(f["f"])),"m6":sig(f["f"][0]+f["f"][1]),"g12":sig((sum(f["f"])/sum(e)-1)*100),_u:f[_u],_W:c.isoformat(),_ar:b,"_f":f["f"],_ap:e}
def order_ladder(inp,rev,as_of):
 """Demand line for the next 12 months: deposits and contract liabilities when they are material, else the revenue estimate. Levels keep the numbers the card reads."""
 ccy=str(inp.get(_P)or"");held=[];liability=inp.get(_br)if _C(inp.get(_br),Mapping)else{};amount,day=_pos(liability.get(_I)),_el_day(liability.get(_u));revenue=sum(rev[_ap])if rev.get(_ap)else None
 if amount and revenue and amount/revenue>=LIABILITY_MIN and day and 0<=(as_of-day).days<=ANCHOR_MAX_DAYS:return{_K:4,"label":ORD_LABELS[4],_O:ccy,_as:sig(amount),"m6":sig(amount/2),"m6_note":HALVED,_u:liability[_u],_ar:{_ah:None,"n":0,_aq:None,"h":"1Q","why":"FLOOR_NOT_A_FORECAST"}}
 held.append("L4:NO_LIABILITY_FLOOR");out={_K:5,"label":ORD_LABELS[5],_O:ccy,"m6_note":None}
 if rev.get(_K):return{**out,_as:sig(rev[_as]),"m6":sig(rev["m6"]),_u:rev[_u],_ar:rev[_ar]}
 if rev.get(_ay)and rev.get("_f"):f=rev["_f"];return{**out,_as:sig(sum(f)),"m6":sig(f[0]+f[1]),_u:rev["_asof"],_ar:rev["_band"],"cap":True,"hd":rev[_ay]}
 return{_K:None,_af:str(rev.get(_af)or _aP),_aN:held+["L5:NO_REVENUE_BASE"]}
adr_ratio,market_cap_usd=lambda symbol:(lambda row:cp.pos_float(row["ratio"])if row else None)(__import__("build_price_shards").load_adr_map().get(symbol.upper())),lambda inp:None if not _C(p:=inp.get(_K14),Mapping)else __import__("build_price_shards").compute_market_cap(_pos(p.get(_aG)),1. if p.get(_O)==_N else _pos((p.get("fx")or{}).get(p.get(_O))),{_av:p.get(_aQ),"basis":"common_shares"},adr_ratio=adr_ratio(str(inp.get(_S,"")))if p.get(_aL)else None)["market_cap_usd"];ps_now_usd,_closes=lambda inp,ttm_local:None if(a:=market_cap_usd(inp))is None or(fx:=1. if inp.get(_P)==_N else _pos(((inp.get(_K14)or{}).get("fx")or{}).get(inp.get(_P))))is None else a/(ttm_local*fx),lambda inp:sorted((d,c)for a,b in(inp.get(_K14).get(_aD)or[]if _C(inp.get(_K14),Mapping)else[])if(d:=_el_day(a))and(c:=_pos(b)))
def ps_relative(inp, ttm_now, min_samples=PS_MIN_SAMPLES):
 closes = _closes(inp)[-PS_WEEKS:]
 raw_q = inp.get(_E) or inp.get("all_quarters")
 qmap = {d0: v0 for q in (raw_q if _C(raw_q, list) else ()) if _C(q, Mapping) and (d0 := _el_day(q.get(_l))) and (v0 := _pos(q.get(_A)))}
 q_all = sorted(qmap.items())
 anns = [(_el_day(r[0]), _pos(r[1])) for r in (inp.get("ann_series") or ()) if _C(r, (list, tuple)) and len(r) == 2]
 anns = [(d0, v0) for d0, v0 in anns if d0 and v0]
 if not closes or not _pos(ttm_now) or (len(q_all) < 4 and not anns):
  return None
 px_now = closes[len(closes) - 1][1]
 out = []
 for d, c in closes:
  kn = [(e, v) for e, v in q_all if (d - e).days >= FILING_LAG_DAYS][-4:]
  if len(kn) == 4 and all(rt.QUARTER_GAP_DAYS[0] <= (kn[i + 1][0] - kn[i][0]).days <= rt.QUARTER_GAP_DAYS[1] for i in range(3)):
   s4 = sum(v for _, v in kn)
  elif anns:
   ann_hit = [row for row in anns if 75 <= (d - row[0]).days <= 460]
   if not ann_hit:
    continue
   ann_d, ann_v = ann_hit[len(ann_hit) - 1]
   ka = [v for e, v in q_all if 0 < (e - ann_d).days <= 380 and (d - e).days >= FILING_LAG_DAYS][:3]
   s4 = sum(ka) + (4 - len(ka)) * (ann_v / 4.0)
  else:
   continue
  if s4 > 0:
   out.append(c / s4 / (px_now / ttm_now))
 return out if len(out) >= min_samples else None
_pct=lambda xs,q:(lambda s,k:s[math.floor(k)]+(s[math.ceil(k)]-s[math.floor(k)])*(k-math.floor(k)))(sorted(xs),(len(xs)-1)*q/100);ps_percentile=lambda inp,ttm_now:[round(100*sum(r<=1 for r in a)/len(a)),len(a)]if(a:=ps_relative(inp,ttm_now,PS_FACT_MIN))else None;price_percentile=lambda inp:[round(100*sum(c<=a[-1]for c in a)/len(a)),len(a)]if len(a:=[c for _,c in _closes(inp)][-PS_WEEKS:])>=PS_FACT_MIN else None;_ab=lambda inp:(sum(q[_A]for q in a[-4:]),a[-1][_l])if len(a:=_run(inp.get(_E)))>=4 else(c,d.isoformat())if _C(b:=inp.get(_T),Mapping)and(c:=_pos(b.get(_A)))is not None and(d:=_el_day(b.get(_l)))is not None else None
def peer_estimate(name,inp,cohorts):
 d=fact_yoy(inp);newest=_latest_yoy(inp)
 # a year down 74% beside a newest quarter up 54% is a filing error (Comfort Systems, December 2026), not a trend to carry on
 if d is not None and newest is not None and d[0]*newest<0 and abs(d[0]-newest)>50:d=None
 if d is not None:g,b,a=max(-OWN_CLAMP,min(OWN_CLAMP,d[0]/100)),[],"S"
 elif(pr:=_d([(k,g)for k,g in cohorts[_a8].items()if k!=name and rt.GROWTH_FLOOR<g<rt.GROWTH_CAP],inp.get(_V),cohorts[_V],PEER_LAYER_MIN))[0]:b,e=pr;g,a=min(PEER_CAP,statistics.median(b)),"L"if e else"P"
 else:return None
 c,f=_ab(inp),str(inp.get(_P)or"");return{"g":sig(g*100),"n":len(b),"sc":a,**({"o":sig(d[0])}if d is not None and sig(g*100)!=sig(d[0])else{}),**({_as:sig(c[0]*(1+g)),_O:f,_W:c[1]}if c and re.fullmatch(r"[A-Z]{3}",f)else{})}
def _latest_yoy(inp):
 """Growth on one basis for every market: the latest quarter against a year ago, else the pool's figure for it, else whatever longer period is known."""
 quarter=_p(inp)[0];latest=quarter if quarter is not None else _num(inp.get("pool_yoy"));longer=fact_yoy(inp)
 return latest*100 if latest is not None else longer and longer[0]
_dm=lambda m:m if m<=1. else 1.+.75*(1.-1./m)
def price_estimate(inp,rev,px):
 f,d=rev.get("_f"),rev.get(_ap)
 if not f or not d:return None
 b,sr=sum(f)/sum(d),_v(inp)[2]
 ps_rel=ps_relative(inp,sum(d))
 loss=bool(inp.get("loss_making"))
 dmf=lambda m:_dm(min(m,1.))if loss else _dm(m)
 if px.get("v")==_au and ps_rel:
  g=[sig((b*dmf(_pct(ps_rel,q))*sr-1)*100)for q in(25,50,75)]
  if PX_BASE_RANGE[0]<=g[1]<=PX_BASE_RANGE[1]and g[2]-g[0]<=PX_SPREAD_MAX and g[2]-g[0]<abs(g[1]):return["A",g[1],g[0],g[2]]
 kind,m="B",1.
 if ps_rel and(m50:=_pct(ps_rel,50))<1.:kind,m="A",m50
 bp=sig((b*m*sr-1)*100)
 if not PX_BASE_RANGE[0]<=bp<=PX_BASE_RANGE[1]:return None
 c=(rev.get(_ar)or rev.get("_band")or{}).get(_ah)
 if c is not None:return[kind,bp,sig(max(-99.9,(b*m*max(0.,1.-c/100)*sr-1)*100)),sig((b*m*(1.+c/100)*sr-1)*100)]
 a=_w(inp)
 return[kind,bp,None if a is None else sig(max(-99.9,bp-a)),None if a is None else sig(bp+a)]+(["V"]if a is not None else[])
px_backtest=lambda inp:((a:=_closes(inp),f:=[(_el_day(q[_l]),q[_A])for q in _run(inp.get(_E))]),None if len(a)<PX_MIN_HISTORY+PX_HORIZON_WEEKS+1 or len(f)<8 else(c:=[(sum(kn[-4:])if len(kn:=[v for e,v in f if(d-e).days>=FILING_LAG_DAYS])>=4 else None,sum(kn[-8:-4])if len(kn)>=8 else None)for d,_ in a],b:=[abs(a[i+PX_HORIZON_WEEKS][1]/a[i][1]-1-((1+_clamp(t4/t8-1))*_pct(g,50)-1))*100 for i in range(PX_MIN_HISTORY,len(a)-PX_HORIZON_WEEKS,PX_ORIGIN_STEP)if(t4:=c[i][0])and(t8:=c[i][1])and len(g:=[a[k][1]/c[k][0]/(a[i][1]/t4)for k in range(i)if c[k][0]])>=PX_MIN_HISTORY],{_ah:sig(_pct(b,50)),"n":len(b)}if len(b)>=PX_BACKTEST_MIN else None)[-1])[-1];_v=lambda inp:(b:=_pos(sh.get("basic_now")),d:=_pos(sh.get(_bx)),b/d if b and d and .5<b/d<=1. else 1.)if _C(sh:=inp.get(_av),Mapping)else(None,None,1.);price_growth=lambda inp,rev:{"v":None,_af:str(rev.get(_af)or _aP)}if not rev.get(_K)else((h:=rev[_ap],f:=rev["_f"]),i:=sum(h),[(r6:=l,o:=k,b:=u,d:=t,sr:=s,a:=r)for l,k,(u,t,s),r in[((h[2]+h[3]+f[0]+f[1])/i,sum(f)/i,_v(inp),ps_relative(inp,i))]],n:=None if a else _aX if not _C(inp.get(_K14),Mapping)else"PS_HISTORY_SHORT",e:=(rev[_ar][_ah]or 0)/100,[(j:=l,c:=k)for l,k in[([_pct(a,q)for q in(25,50,75)],_au)if a else([1-e,1.,1+e],"無報價情境")]],(ps:=ps_now_usd(inp,i)if a else None,h6:=[sig((r6*m*sr-1)*100)for m in j],g:=[sig((o*m*sr-1)*100)for m in j]),{"v":None,_af:PX_RANGE_REASON if not PX_BASE_RANGE[0]<=g[1]<=PX_BASE_RANGE[1]else PX_SPREAD_REASON}if not PX_BASE_RANGE[0]<=g[1]<=PX_BASE_RANGE[1]or g[2]-g[0]>PX_SPREAD_MAX else(bt:=px_backtest(inp)if a else None,p:={_ah:bt[_ah],"n":bt["n"],_aq:"股價自身3年回測","h":"12M"}if bt else{_ah:None,"n":0,_aq:None,"h":"12M","why":"股價回測樣本不足"if a else"無報價，無股價回測"if n==_aX else"P/S歷史不足，無股價回測"},{"v":c,"why":n,"sr":sig(sr,4),"sr_ok":bool(b and d),"ps":None if ps is None else sig(ps),"adr":adr_ratio(str(inp.get(_S,"")))if(inp.get(_K14)or{}).get(_aL)else None,"h6":h6,_al:g,"label":"P/S 25/50/75百分位"if a else"固定倍數",_u:inp[_K14][_aD][-1][0]if a else rev[_u],_ar:p})[-1])[-1];_w=lambda inp:(lambda closes:None if len(r:=[math.log(b/a)for a,b in zip(closes,closes[1:])])<26 else float(f"{statistics.stdev(r)*math.sqrt(52)*100:.3g}"))([c for _,c in _closes(inp)][-53:]);potentials=lambda inputs:{}if len(a:={k:g for k,v in inputs.items()if(g:=_latest_yoy(v))is not None})<5 else{k:["高"if(p:=100*sum(x<=y for x in a.values())/len(a))>=67 else"低"if p<33 else"中","單期"if(d:=None if(r:=_p(inputs[k]))[0]is None or r[1]is None else(r[0]-r[1])*100)is None else"加速"if d>=5 else"減速"if d<=-5 else"持平"]for k,y in a.items()};build_all=lambda inputs,as_of:((bt:=backtests(inputs),t:=potentials(inputs),u:={_G:{},"ord":{},"px":{}},i:={}),d:={_a8:{k:g for k,v in inputs.items()if(g:=own_growth(v))is not None and _base(v,as_of)[0]is not None},_V:{k:v.get(_V)for k,v in inputs.items()}},[(c:=revenue_ladder(e,h,as_of,d,bt),(f:=order_ladder(h,c,as_of),px:=price_growth(h,c),n:=_base(h,as_of)[0]),(pp:=ps_percentile(h,sum(n))if n else None,pk:=False),pk:=True if not pp and(pp:=price_percentile(h))else pk,(pg:=price_estimate(h,c,px),pe:=peer_estimate(e,h,d)if not c.get(_K)and not c.get(_ay)else None),pg:=["B",pe["g"]]+([sig(max(-99.9,pe["g"]-q)),sig(pe["g"]+q),"V"]if(q:=_w(h))is not None else[None,None])if pe and not pg and PX_BASE_RANGE[0]<=pe["g"]<=PX_BASE_RANGE[1]else pg,ph:=[c[_ay],sig((sum(c["_f"])/sum(c[_ap])-1)*100)]if pg and c.get(_ay)and c.get("_f")and c.get(_ap)else None,i.__setitem__(e,{"schema":LADDERS_SCHEMA,_u:as_of.isoformat(),_G:c,"ord":f,"px":px,**({"pp":pp}if pp else{}),**({"pk":1}if pk else{}),**({"pe":pe}if pe else{}),**({"pg":pg}if pg else{}),**({"ph":ph}if ph else{}),**({"pot":t[e]}if e in t else{})}),[(b:=u[w].setdefault("by_level"if p else"reasons",{}),r:=str(p)if p else str(l.get(_af)),b.__setitem__(r,b.get(r,0)+1))for w,l,p in((_G,c,c.get(_K)),("ord",f,f.get(_K)),("px",px,px.get("v")))],None)[-1]for e,h in inputs.items()],m:=len(inputs),a:={k:{"N":m,"n":sum(v.get("by_level",{}).values()),**v}for k,v in u.items()},[j.__setitem__("cov",{k:[a[k]["n"],m]for k in a})or[l.pop(k)for l in(j[_G],j["ord"],j["px"])for k in[k for k in l if k.startswith("_")]]for j in i.values()],{"blocks":i,"coverage":a})[-1];from typing import Sequence;import build_identity_shards as sec_ticker_cache;TICKERS_URL,TICKERS_CACHE=sec_ticker_cache.ORIGIN,ROOT/_aO/"cache"/"v21"/_bd
def ticker_ciks(fetch,*,today,cache=TICKERS_CACHE,max_age_days=7):
 b=None
 try:
  with cache.open("rb")as fh:c=fh.read(sec_ticker_cache.MAX_BYTES+1)
  e=sec_ticker_cache.acquired_at(c,cache);(b:=c)if(timedelta(0)<=cp.utc_now()-e<=timedelta(days=max_age_days)if e is not None else today-timedelta(days=max_age_days)<=date.fromtimestamp(cache.stat().st_mtime)<=today)else None
 except(OSError,ValueError,UnicodeError):pass
 (b:=fetch(TICKERS_URL),d:=sec_ticker_cache.acquisition_bytes(b,cp.utc_now()),cache.parent.mkdir(parents=True,exist_ok=True),sec_ticker_cache.sidecar_path(cache).unlink(missing_ok=True),cache.write_bytes(b),sec_ticker_cache.sidecar_path(cache).write_bytes(d))if b is None else None;ex=json.loads(b);a=ex["fields"];return{str(r[a.index(_aM)]).upper():str(r[a.index("cik")]).zfill(10)for r in ex[_aO]}
__name__=="__main__"and sys.exit(main())
