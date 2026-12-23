"""Guards for rules that could be switched off without any test failing (mutation audit of 2026-12-23)."""
def test_check_missing_middle_quarters():
 import dynamic_pool as dp,global_universe as gu
 from datetime import date
 E="2024-12-31 2025-03-31 2025-06-30 2025-09-30 2025-12-31 2026-03-31 2026-06-30 2026-09-30".split();B="2024-10 2025-01 2025-04 2025-07 2025-10 2026-01 2026-04 2026-07".split();f=lambda x:{"units":{"USD":[{"start":B[i]+"-01","end":E[j],"val":x*sum(1.1**k for k in range(i,j+1)),"filed":E[j],"form":"10-Q"}for i,j in((0,0),(1,1),(2,2),(3,3),(6,6),(7,7),(2,5),(2,3),(6,7))]}}
 a={"cik":5,"facts":{"us-gaap":{"Revenues":f(1e8),"OperatingIncomeLoss":f(1e7)}}};D=date(2026,12,11);m,s=gu.facts_metrics_bundle(a,5,D);assert dp.check(a,m,None,D,dp.load_config(),rev_series=s)[0]is None


def test_rotation_guards():
 import dynamic_pool as dp,build_market_quotes_options as mq
 from datetime import date
 from types import SimpleNamespace as N
 b=dp.load_config();c=lambda s,v,**k:{"symbol":s,"score":v,"eligible":True,"ready":True,"wait_reason":None,"market":"US",**k}
 o=[f"C{i}"for i in range(4)]+[f"N{i:02}"for i in range(20)];y={s:c(s,50.,archetype="ENERGY_COMMODITY_CYCLICAL"if s<"D"else None)for s in o};assert"C3"not in dp._diversify(o,y,b)[:20]
 o=[f"X{i:02}"for i in range(13)]+[f"Y{i:02}"for i in range(9)];y={s:c(s,50. if s<"Y"else 45.,archetype="Q"if s<"Y"else None)for s in o};assert dp._diversify(o,y,b)==o
 o=[f"P{i:02}"for i in range(30)];p={"order":o,"streak":{"Z":9}};f=lambda v,n=0:"Z"in dp.advance(p,"2026-12-22",{**{s:c(s,50.)for s in o},"Z":c("Z",v)},n,b)["order"];assert[f(53.),f(52.9),f(53.,6)]==[True,False,False]
 D=date(2026,12,22);assert dp.check_filing_killers([],{"atm":{"tx":["2026-12-01","x",["VRT"]]}},D,b)[0]=="TOXIC_FINANCING"
 assert dp._c4({"shares_eff":1e6},10.,1.,{"revenue_ttm":1e10},"ZZZZ",is_fpi=True)["flags"]==["ADR_RATIO_UNVERIFIED"]
 assert not dp._ac(N(filings={"A":{"atm":{"p":["2027-01-01","x",1,1e6]}}}),"A",None,1.,D)["has_atm"]
 r=lambda s,k:c(s,50.,cik=k,name="Acme Corp",revenue_ttm_usd=1e9,quarter="2026-09-30",yoy=.31,gross_margin=.42,liquidity={"dv":1e7});assert all(x["eligible"]for x in dp.dedupe_listings({"AA":r("AA",1),"AB":r("AB",2)}).values())and not all(x["eligible"]for x in dp.dedupe_listings({"AA":r("AA",1),"AB":r("AB",1)}).values())
 assert mq.covered_call_tiers([],100.,30,prepared=[dict(strike=110.,bid=1.,ask=1.1,delta=.3,delta_exact=.3,delta_basis="QUOTE_IMPLIED",oi=500)])==([],None)


def test_gate_table():
 import json,dynamic_pool as dp,global_universe as gu
 from datetime import date,timedelta
 b,D=dp.load_config(),date(2026,12,22);f=json.loads(dp.POLICY.read_text("utf-8"))["thresholds"];E=lambda s=None,a=None,h=False,q=None,n=0,g=None:"".join(x[0]for x in(lambda r:[r[0],*r[1]])(dp.equity_capture_severity({"shares_yoy":s,"gross_margin_change":g},a,h,f,b,atm_q_sales_pct=q,b5_12m=n)))
 assert[E(.2),E(.199),E(a=50),E(a=49.9),E(q=25),E(q=24.9),E(a=25,g=-.1),E(.15,15),E(.15,14.9),E(.049,4.9),E(q=2.9),E(h=1,n=2),E(h=1,n=1),E(.02,n=2),E(n=2)]=="D ME D ME DA MEA S S ME N N MES N MES N".split()
 for w in list,gu._LiteBars:
  L=lambda p,v,n=20,s=0,x=1.:tuple(dp.liquidity(w([[int((D-timedelta(s+n-1-i)).strftime("%Y%m%d")),p,p,v+i%2]for i in range(n)]),D,b,x)[k]for k in("price_ok","dv_ok"))
  assert[L(5,1e6),L(1,1e5),L(.99,1e8),L(5,2e6,19),L(9,1e6,20,10),L(9,1e6,20,11),L(10,1e6,x=.4),L(9,1e6,x=0)]==[(1,1),(1,0),(0,1),(None,)*2,(1,1),(None,0),(1,0),(None,)*2]


def test_golden_score():
 import random,hashlib,json,serenity_archetypes as sa
 R=random.Random(7);r=R.random;o=[];U="revenue_yoy revenue_yoy_prev gross_margin gross_margin_change shares_yoy fcf_margin inventory_yoy ar_yoy assets_yoy capex_to_revenue rpo_yoy".split();V="revenue revenue_prior revenue_ttm_prior revenue_ttm_2y_ago gross_profit gross_profit_prior ebit ebit_prior net_income cfo ni_ttm cfo_ttm oi_ttm ebitda_ttm total_assets total_debt short_term_debt long_term_debt cash cash_prior interest_expense goodwill_delta intangibles_ex_gw_delta sbc_ttm fcf_ttm buyback_ttm invested_capital ev_usd gp_run_usd".split()
 for _ in range(400):
  m={k:R.choice((-.2,.02,.1,.3,.6,1.6))*r()*1.5 for k in U if r()<.8}|{k:R.choice((-.2,.1,.3,1.,3.))*r()*1e8 for k in V if r()<.7}|{"revenue_ttm":3e8*r()+1e6,"dso_days":90*r(),"has_atm":r()<.2,"equity_capture":R.choice(("NONE","MATERIAL_OVERHANG")),"gm_history":[r()for _ in range(9)],"flags":R.sample(["ATM_SALES_OVERHANG","ACQUISITION_UNQUANTIFIED"],R.randrange(2))}
  x=sa.precision_score_v5("X",R.choice(("3674","7372","6211","1311","2836","9999")),"",m,lead_confidence=R.choice((None,.4,.9)),freshness=R.choice((1.,.6)));o+=[round(x["score"],4),sorted(x["flags"])]
 assert hashlib.md5(json.dumps(o).encode()).hexdigest()[:8]=="57f19012"


def test_carry_forward(tmp_path):
 import copy,build_market_quotes_options as m,public_options_provider_gate as p
 from datetime import datetime,timedelta,timezone
 T=datetime(2026,12,16,16,tzinfo=timezone.utc);v=p.implied_vol(1.25,178.,190.,2/365);x={"unavailable":"x"};c=dict(ticker="PLTR",strategy="COVERED_CALL",expiry="2026-12-18",dte=2,asof_date="2026-12-16",spot=178.,currency="USD",multiplier=100,quote_basis="delayed",timestamp="2026-12-16T16:00:00Z",source="Yahoo Finance option chain (unofficial, delayed)",provenance="https://finance.yahoo.com/quote/PLTR/options",rights_status="operator_accepted_unlicensed",provider_id="yahoo_finance_option_chain",jurisdiction="US",venue="US_LISTED_OPTIONS",instrument_kind="equity_option",publication_scope="public_line_quote",delta_model="E1|Q,0,-|Q,0,-",suggestions=[dict(role="HIGH_STRIKE",strike=190.,bid=1.2,ask=1.3,mid=1.25,limit_price=1.25,premium_per_contract=125.,period_yield=1.25/178,annualized_yield=1.25/178*365/2,upside_to_strike=190/178-1,iv=v,delta=p.bs_call_delta(178.,190.,2/365,v),delta_basis="QUOTE_IMPLIED",oi=9,volume=9,spread_pct=.08)],strategies=dict(csp=x,collar=x))
 q=tmp_path/"c.json";f=m.CarryForward(q);f.update({"PLTR":{"weekly":copy.deepcopy(c)}},[],T);f.save(T);r=[]
 for h,e in(16,"2026-12-18"),(16,"2026-12-24"),(80,"2026-12-18"):
  o={"PLTR":{"weekly":{"unavailable":"所選到期無有效雙邊報價"}}};m.CarryForward(q).update(o,[dict(venue="US",underlying="PLTR",cycle="weekly",status="READ",read=True,two_sided=False,expiry=e)],T+timedelta(hours=h));r.append(o["PLTR"]["weekly"].get("quote_basis"))
 assert r==["previous_session_last",None,None]


def test_cycle_guards():
 import public_options_provider_gate as p
 T="2026-12-16T01:09:25Z";v=p.implied_vol(1.25,178.,190.,2/365);s=dict(role="HIGH_STRIKE",strike=190.,bid=1.2,ask=1.3,mid=1.25,limit_price=1.25,premium_per_contract=125.,period_yield=1.25/178,annualized_yield=1.25/178*365/2,upside_to_strike=190/178-1,iv=v,delta=p.bs_call_delta(178.,190.,2/365,v),delta_basis="QUOTE_IMPLIED");x=dict(csp={"unavailable":"x"},collar={"unavailable":"x"})
 c=dict(ticker="PLTR",strategy="COVERED_CALL",expiry="2026-12-18",dte=2,spot=178.,currency="USD",multiplier=100,quote_basis="delayed",timestamp=T,source="N",provenance="https://x",delta_model="E1|Q,0,-|Q,0,-",suggestions=[s],strategies=x);V=lambda u={},ev=T,**k:p.validate_covered_call_cycle({**c,"suggestions":[{**s,**u}],**k},ev,T,"weekly");V()
 for a in[dict(multiplier=10),dict(currency="EUR"),dict(quote_basis="live"),dict(source=""),dict(provenance="http://x"),dict(timestamp="2026-12-16"),dict(ev="2026-12-16T01:00:00Z"),dict(ev="2026-12-16T07:09:26Z"),dict(dte=61),dict(dte=7),dict(expiry="2026-12-11"),dict(asof_date="2026-12-15"),dict(source_quote_date="2026-12-17"),dict(source_quote_date="2026-12-10"),dict(weekly_week="X"),dict(suggestions=[s,s]),dict(spot=191.),dict(u={"mid":1.4}),dict(u={"premium_per_contract":12.5}),dict(u={"delta":.25}),dict(u={"oi":-1}),dict(historical_volatility={}),dict(delta_model="x"),dict(middle_suggestion=s)]:
  try:V(**a)
  except p.MarketProductValidationError:continue
  assert 0,a


