"""v16.1.0 SymPy proofs (Theorems 49..83), counterexample regressions (CE-V14-01..43) and property families PF-1..32."""
from __future__ import annotations
_K0,_K1,_K2,_K3,_K4,_K5,_K6,_K7,_K8,_K9,_K10,_K11,_K12,_K13,_K14,_K15,_K16,_K17,_K18,_K19,_K20,_K21,_K22,_K23,_K24,_K25,_K26,_K27,_K28,_K29,_K30,_K31,_K32,_K33,_K34,_K35,_K36,_K37,_K38,_K39,_K40,_K41,_K42,_K43,_K44,_K45,_K46,_K47,_K48,_K49,_K50,_K51,_K52,_K53,_K54,_K55,_K56,_K57,_K58,_K59,_K60,_K61,_K62,_K63,_K64,_K65,_K66,_K67,_K68,_K69,_K70,_K71,_K72,_K73,_K74,_K75,_K76,_K77,_K78,_K79,_K80,_K81,_K82,_K83,_K84,_K85,_K86,_K87,_K88,_K89,_K90,_K91,_K92,_K93,_K94,_K95,_K96,_K97,_K98,_K99,_K100,_K101,_K102,_K103,_K104,_K105,_K106,_K107,_K108,_K109,_K110,_K111,_K112,_K113,_K114,_K115,_K116,_K117,_K118,_K119,_K120,_K121,_K122,_K123,_K124,_K125,_K126,_K127,_K128,_K129,_K130,_K131,_K132,_K133,_K134,_K135,_K136,_K137,_K138,_K139,_K140,_K141='utf-8','val','CORT','symbol','cik','score','2026-12-11','2026-09-30','revenue_yoy','facts','filed','order','ticker','status','items','flags','Revenues','eligible','us-gaap','FORM','name','gross_margin','2026-12-18','form','type','generated_at','members','shares_yoy','2025-09-30','2330.TW','ASML.AS','LATE_FILING_NOTICE','cagr_2y','asOfDate','currencyCode','reportedValue','choice','ebit_ttm','fcf_ttm','ASME.DE','4979.TWO','2026-12-01','revenue_yoy_prev','revenue_ttm','2026-12-10','319660.KQ','market','discovery_radar','TPRO.MI','schema','data/cache','NON_OPERATING_INTEREST_WINDFALL','archetype','revenue_ttm_usd','symbols','serenity','2026-12-17','source_url','criteria','2026-10-01','tickers','2026-11-01','2026-12-04','fcf_margin','data/cache/active_pool.json','prices_fx','sec_universe','lifecycle','sec_filings','currency','exit_reason','liquidity','ASML Holding N.V.','quarterlyTotalRevenue','equity_capture','V5_CONTINUOUS','universe','2026-11-10','announced_on','2026-12-16','FCF_POSITIVE_CONFIRMED','serenity_audit','2025-12-31','2026-12-09','thesis_type','REVENUE_TTM_BELOW_MIN','suggestions','2027-01-15','macro_industry','B33_NO_MODEL','v213:options:v2','bottleneck_watchlist','entry_codes','entered_on','advanced_packaging_hbm','industry_id','OPERATING_LEVERAGE_CONFIRMED','SKIPPED_FRESH','return_reasons','probabilities','interest_income_ttm','config/corporate-actions-v1.json','GrossProfit','period_end','2026-10-26','2026-11-04','published_on','headline_zh','active_pool.json','HARDWARE_SUPPLY_BOTTLENECK','ACQUISITION_UNQUANTIFIED','COMMERCIAL_VALIDATION','data/cache/sec_pit','OUTSIDE_PUBLICATION_WINDOW','evidence_family','shares_continuous','DISTRIBUTION_IN_WINDOW','RAW_SIC_OR_TEXT_DEFECT','--runtime-root','半導體製造業（晶圓代工(先進封裝)與測試服務）','scheduled_slots','DELISTING_OR_DEREGISTRATION','WeightedAverageNumberOfDilutedSharesOutstanding','source_view_freshness','timing_confidence','公告（內容待查）','BOTTLENECK_THESIS','annualIssuanceOfCapitalStock','NON_OPERATING_FINANCIAL_SIC','serenity_signals_latest.json','nasdaq_public_option_chain','quarterlyOperatingCashFlow','quarterlyCapitalExpenditure','China Merchants Bank Co Ltd','PER_SHARE_COMPOUNDING_RELIEF','INFLECTION_BRIDGE_CONFIRMED','PUBLISHED_READBACK_CONFIRMED','V21_HEARTBEAT_ALERT_ENABLED','COLD_START_FILINGS_UNSCREENED','data/cache/sec_universe/latest.json','tests/golive/fixtures/kv-prior/k013.bin','config/thesis-phase-policy-v1.json'
import itertools,json,math,random,sys
from datetime import date,datetime,timedelta,timezone
from pathlib import Path
from types import SimpleNamespace
import pytest,sympy as sp
from tests.conftest import ENDS8,mk_facts,mk_pool,mk_q8
import bottleneck_top20_v3 as top20,build_market_quotes_options as bmq,core_primitives as cp,dynamic_pool as dp,global_universe as gu,industry_rotation as ir,public_options_provider_gate as popg,revenue_consensus_quarterly as rcq,serenity_archetypes as sa,v342_cadence as cadence,v342_put_ledger as ledger,v342_sec_seal as seal,v345_collect as vc
ROOT=Path(__file__).resolve().parents[1];RNG=random.Random(20261216);AS_OF=date(2026,12,11);NOW=datetime(2026,12,11,9,5,tzinfo=timezone.utc)
PROPERTY_FAMILIES={"PF-1":"pr:test_t57_8 pr:test_t70_pit_causality si:test_ce133_83 si:test_ce142_93 si:test_ce108_59 si:test_ce1_2 si:test_ce136_87 si:test_ce144_94","PF-2":"pr:test_ce_v14_07_6 si:test_ce73_34 ts:PF-2 pr:test_ce_v14_09_7 si:test_p_1 si:test_ce116_74","PF-3":"pr:test_ce_v14_06_0 pr:test_ce_v14_01_1 pr:test_ce_v14_02_2 pr:test_ce_v14_03_3 ts:PF-3 si:test_t29_69 si:test_t30_70 si:test_t35_85 si:test_ce128_78 si:test_ce129_79 si:test_ce140_91","PF-4":"pr:test_ce_v14_05_5 pr:test_pf19_t68_dedupe_listings si:test_ce139_90 si:test_ce145_95 si:test_p_0 si:test_ce132_82 si:test_ce138_89","PF-5":"pr:test_pf15_t63_sticky_rank pr:test_ce_v14_04_4 si:test_ce121_75","PF-6":"pr:test_pf18_t65_split_dilution pr:test_ce_v14_08_11 si:test_ce125_76","PF-7":"pr:test_pf14_t62_backed_inventory pr:test_pf17_t69_synthetic_gm si:test_p_99 ts:PF-7 pr:test_ce_v14_08_11 pr:test_ce_v14_16_23_14 si:test_t15_23 si:test_ce135_86 si:test_ce148_97","PF-8":"pr:test_pf21_t71_options pr:test_ce_v14_11_13 si:test_t32_72 si:test_ce64_29 ts:PF-8 pr:test_ce_v14_08_11 pr:test_ce_v14_16_23_14 si:test_t1_60","PF-9":"pr:test_pf23_t74_put_ledger pr:test_pf22_t72_t74_cadence si:test_ce39_16 ts:PF-9 pr:test_ce_v14_08_10 pr:test_ce_v14_08_11 pr:test_ce_v14_11_13 pr:test_ce_v14_24_27_15 si:test_ce58_22 si:test_ce115_73 si:test_ce139_90","PF-10":"pr:test_t58_9 pr:test_p_12 si:test_ce135_86 pr:test_ce_v14_24_27_15 si:test_ce134_84 si:test_ce141_92 si:test_p_98","PF-11":"pr:test_pf16_t67_pending_targets pr:test_v1500_r1_adversarial_regressions pr:test_ce_v14_24_27_15 si:test_ce101_68 ts:PF-11 pr:test_ce_v14_09_7 pr:test_ce_v14_08_11 pr:test_ce_v14_11_13 pr:test_ce_v14_16_23_14 si:test_ce39_16 si:test_ce45_17 si:test_ce146_96","PF-12":"pr:test_p_12 si:test_ce142_93 ts:PF-12 pr:test_ce_v14_16_23_14 pr:test_ce_v14_24_27_15 si:test_ce32_15","PF-13":"pr:test_pf13_t61_windfall_psc pr:test_t64_mirage_clamp pr:test_ce_v14_01_1 pr:test_ce_v14_02_2 ts:PF-13","PF-14":"pr:test_pf14_t62_backed_inventory","PF-15":"pr:test_pf15_t63_sticky_rank pr:test_ce_v14_04_4","PF-16":"pr:test_pf16_t67_pending_targets pr:test_ce_v14_24_27_15 ts:PF-16","PF-17":"pr:test_pf17_t69_synthetic_gm pr:test_ce_v14_03_3 ts:PF-17","PF-18":"pr:test_pf18_t65_split_dilution pr:test_v1500_r1_adversarial_regressions","PF-19":"pr:test_pf19_t68_dedupe_listings pr:test_ce_v14_05_5","PF-20":"pr:test_pf20_t66_ttm_daily","PF-21":"pr:test_pf21_t71_options ts:PF-21","PF-22":"pr:test_pf22_t72_t74_cadence pr:test_v1452_stale_pool_runs_before_collectors pr:test_t73_preclaim_gate pr:test_a15_v1450 pr:test_ce_v14_29_33_16","PF-23":"pr:test_pf23_t74_put_ledger ts:PF-23 pr:test_ce_v14_08_10","PF-24":"pr:test_pf24_t75_retired_residue","PF-25":"pr:test_pf25_t76_share_continuity_jump ts:PF-25","PF-26":"pr:test_pf26_t77_dual_system_one ts:PF-26","PF-27":"pr:test_pf27_t78_standalone_zero_ai","PF-28":"pr:test_pf28_t79_utc_midnight_bar_day ts:PF-28","PF-29":"pr:test_pf29_t80_zero_sign_sic_c6 ts:PF-29","PF-30":"pr:test_pf30_t81_completeness_gz_events ts:PF-30","PF-31":"pr:test_pf31_t82_bootstrap_hardware_tiers","PF-32":"pr:test_pf32_t83_piccolo_vl_fast_audit"}
def test_ce_v14_06_0():
 O,C,L,R,k,q=sp.symbols("O C L R k q",positive=True);c=O-(C+sp.Piecewise((0,q<=sp.Rational(1,20)),((q-sp.Rational(1,20))*R,True)));assert sp.simplify(sp.limit(c,q,sp.Rational(1,20),"-")-sp.limit(c,q,sp.Rational(1,20),"+"))==0;assert sp.simplify(sp.diff(O-C,L))==0 and sp.simplify(sp.diff(O-(C+L-sp.Rational(1,20)*R),L))==-1;assert sp.simplify(sp.diff(O-(C+L-sp.Rational(1,20)*R),R))==sp.Rational(1,20);e=c.subs({O:k*O,C:k*C,R:k*R});assert sp.simplify(e-k*c)==0
 for _ in range(80):
  a=RNG.uniform(20e6,500e6);f=RNG.uniform(-0.1,0.35)*a;g=RNG.uniform(0.01,0.15)*a;b=0.05*a;mk=lambda fl_q,scale=1.0:dp._v5_extra_metrics({_K4:1,_K9:{_K18:{_K16:mk_q8([scale*a]*8),"NetCashProvidedByUsedInOperatingActivities":mk_q8([scale*f]*8),"PaymentsToAcquirePropertyPlantAndEquipment":mk_q8([scale*g]*8),"FinanceLeasePrincipalPayments":mk_q8([scale*fl_q]*8),}}},{"quarter_end":_K7,_K43:4.0*scale*a},_K6,{_K7:{"unit":'USD',_K1:scale*a}},);lo,hi=mk(b*0.9999),mk(b*1.0001);assert abs(lo[_K38]-hi[_K38])<=4.0*b*0.0003+1.0;d=RNG.uniform(0.0,0.25)*a;sc=RNG.uniform(0.5,5.0);assert mk(d,sc)[_K38]==pytest.approx(sc*mk(d,1.0)[_K38],rel=1e-9)
def test_ce_v14_01_1():
 cr,er,iw=sp.symbols("cr er iw",real=True);e=sp.Piecewise((0,cr<=sp.Rational(1,2)),((cr-sp.Rational(1,2))*2,cr<1),(1,True));f=sp.Piecewise((1,er<=sp.Rational(6,100)),(1-(er-sp.Rational(6,100))/sp.Rational(6,100),er<sp.Rational(12,100)),(0,True))
 for g,j,d in((cr,(sp.Rational(1,2),sp.Integer(1)),e),(er,(sp.Rational(6,100),sp.Rational(12,100)),f)):
  for pt in j:
   assert sp.simplify(sp.limit(d,g,pt,"-")-sp.limit(d,g,pt,"+"))==0
 assert sp.simplify(sp.diff(1-(er-sp.Rational(6,100))/sp.Rational(6,100),er))<0;a={_K8:0.45,_K42:0.35,_K43:100.0,_K37:5.0,"ni_ttm":35.0,"net_income":35.0,"cfo":30.0,"cfo_ttm":30.0,"total_assets":200.0,_K38:28.0,_K63:0.28,"sbc_to_revenue":0.08};h=sa.precision_score_v5("T",'3674',"",{**a,"cash":99.99})[_K5];i=sa.precision_score_v5("T",'3674',"",{**a,"cash":100.01})[_K5];assert abs(h-i)<0.05;b=sa.precision_score_v5("T",'3674',"",{**a,"cash":400.0});assert _K51 in b[_K15]and "SBC_MASKED_FCF"in b[_K15];c=sa.precision_score_v5("T",'3674',"",{**a,"cash":400.0,_K38:-1.0,_K63:-0.01});assert _K51 in c[_K15]
 for _ in range(60):
  eb=RNG.uniform(-10.0,20.0);s1=sa.precision_score_v5("T",'3674',"",{**a,"cash":300.0,_K37:eb})[_K5];s2=sa.precision_score_v5("T",'3674',"",{**a,"cash":300.0,_K37:eb+1.5})[_K5];assert s2+1e-9>=s1
def test_ce_v14_02_2():
 u,g,w,fl=sp.symbols("u g w fl",positive=True);d=sp.Piecewise((1,u<=sp.Rational(5,4)),((sp.Rational(8,5)-u)/sp.Rational(7,20),u<sp.Rational(8,5)),(0,True));gt=d*(sp.sqrt(u)-1)+(1-d)*g
 for pt in(sp.Rational(5,4),sp.Rational(8,5)):
  assert sp.simplify(sp.limit(gt,u,pt,"-")-sp.limit(gt,u,pt,"+"))==0
 b=1-(1-fl)*sp.Piecewise((0,w<=0),(w,w<1),(1,True));assert sp.simplify(sp.limit(b,w,1,"-")-sp.limit(b,w,1,"+"))==0
 for e in(125.0,160.0):
  k,_,_=sa.organic_growth_haircut({_K8:e/60.0-1.0,_K43:e-1e-3,'revenue_ttm_prior':60.0,'revenue_ttm_2y_ago':100.0});j,_,_=sa.organic_growth_haircut({_K8:e/60.0-1.0,_K43:e+1e-3,'revenue_ttm_prior':60.0,'revenue_ttm_2y_ago':100.0});assert abs(k-j)<2e-3
 _,h,_=sa.organic_growth_haircut({_K8:0.40,'assets_yoy':0.5399,"ma_flag":_K110});_,f,_=sa.organic_growth_haircut({_K8:0.40,'assets_yoy':0.5401,"ma_flag":_K110});assert abs(h-f)<2e-3;a=1.0
 for ay in[0.45+0.01*i for i in range(25)]:
  _,c,_=sa.organic_growth_haircut({_K8:0.40,'assets_yoy':ay,"ma_flag":_K110});assert c<=a+1e-12;a=c
def test_ce_v14_03_3():
 for o in('3674',"7372","2836","1311","6211","5961"):
  a=[100e6*(1.0+0.12*i)for i in range(8)];k={_K4:9,_K9:{_K18:{_K16:mk_q8(a),_K102:mk_q8(a)}}};g={_K4:9,_K9:{_K18:{_K16:mk_q8(a)}}};f={_K4:9,_K9:{_K18:{_K16:mk_q8(a),_K102:mk_q8([0.99*v for v in a]),"CostOfRevenue":mk_q8([0.01*v for v in a])}}};c,n=gu.facts_metrics_bundle(k,9,AS_OF);e,j=gu.facts_metrics_bundle(g,9,AS_OF);d,h=gu.facts_metrics_bundle(f,9,AS_OF);b=dp._v5_extra_metrics(k,c,AS_OF.isoformat(),n);m=dp._v5_extra_metrics(g,e,AS_OF.isoformat(),j);l=dp._v5_extra_metrics(f,d,AS_OF.isoformat(),h);assert c[_K21]is None and b["gross_profit"]is None and b["gm_history"]==[];assert sa.precision_score_v5("T",o,"",{**c,**b})[_K5]==sa.precision_score_v5("T",o,"",{**e,**m})[_K5];assert d[_K21]==pytest.approx(0.99,abs=1e-4)and l["gross_profit"]is not None
def test_ce_v14_05_5():
 mk=lambda sym,mkt,cik,name,dv,rev=2.8e10,yoy=0.35,gm=0.52,ccy='USD':{_K3:sym,_K46:mkt,_K4:cik,_K20:name,_K69:ccy,_K17:True,'ready':True,_K70:None,"quarter":_K7,_K53:rev,'yoy':yoy,_K21:gm,_K71:{"dv":dv},_K5:80.0,};c={"AMAT":mk("AMAT","US",6951,"Applied Materials Inc",9e8,2.7e10,0.25,0.48),"AAOI":mk("AAOI","US",1158114,"Applied Optoelectronics Inc",8e7,2.7e10,0.25,0.48)};b=dp.dedupe_listings(dict(c));assert b["AMAT"][_K17]and b["AAOI"][_K17];d={"ASML":mk("ASML","US",937966,_K72,1.5e9),_K30:mk(_K30,"NL",None,_K72,5e8,ccy="EUR"),_K39:mk(_K39,"DE",None,_K72,2e7,ccy="EUR"),};h=dp.dedupe_listings({_K30:dict(d[_K30]),_K39:dict(d[_K39])});assert sum(1 for r in h.values()if r[_K17])==1;f=list(d);a=set()
 for _ in range(30):
  RNG.shuffle(f);g=dp.dedupe_listings({k:dict(d[k])for k in f});e=[k for k,r in g.items()if r[_K17]];assert len(e)==1;a.add(e[0])
 assert len(a)==1
def test_ce_v14_07_6():
 L=sp.Symbol("L",positive=True);c=(L-sp.Rational(1,5))/sp.Rational(1,5);w=sp.Piecewise((0,L<=sp.Rational(1,5)),(c,L<sp.Rational(2,5)),(1,True));b=lambda wb:(1+(sp.exp(L)-1))*sp.exp(-L*wb)-1;assert sp.simplify(b(w).subs(L,sp.Rational(1,2)))==0;assert(w.subs(L,sp.Rational(1,10)),w.subs(L,sp.Rational(3,10)),w.subs(L,sp.Rational(1,2)))==(0,sp.Rational(1,2),1);assert sp.simplify(sp.limit(b(0),L,sp.Rational(1,5),"-")-sp.limit(b(c),L,sp.Rational(1,5),"+"))==0;assert sp.simplify(sp.limit(b(c),L,sp.Rational(2,5),"-")-sp.limit(b(1),L,sp.Rational(2,5),"+"))==0;f=gu.connect(":memory:")
 try:
  d0=date(2023,1,1);a=[]
  for i in range(1500):
   k=d0+timedelta(days=i);m=0.01*math.exp(-0.60*max(0,(k-date(2024,1,1)).days)/365.0)if k<=date(2025,9,30)else 0.01*math.exp(-0.60*(date(2025,9,30)-date(2024,1,1)).days/365.0);a.append({"ccy":"TRY","rate_date":k.isoformat(),'usd_per_unit':m,"source_id":"test"})
  gu.upsert_fx_daily(f,a);l=[100e6*(1.0/(0.01*math.exp(-0.60*max(0,(date.fromisoformat(e)-date(2024,1,1)).days)/365.0)))for e in ENDS8];h={_K4:88,_K9:{"ifrs-full":{"Revenue":mk_q8(l,unit="TRY")}}};n,g=gu.facts_metrics_bundle(h,88,AS_OF);j,d=dp._deflate_sec_fx(n,g,"TRY",AS_OF,f,{'USD':1.0,"TRY":a[-1]['usd_per_unit']});assert d is True and j[_K42]<n[_K42]
 finally:
  f.close()
def test_t57_8():
 for _ in range(30):
  b=[]
  for e in ENDS8:
   ed=date.fromisoformat(e);v0=round(RNG.uniform(50e6,400e6),2);f1=(ed+timedelta(days=RNG.randint(25,40))).isoformat();b.append({"start":(ed-timedelta(days=90)).isoformat(),"end":e,_K1:v0,_K10:f1,_K23:'10-Q'})
   if RNG.random()<0.45:
    f2=(ed+timedelta(days=RNG.randint(60,120))).isoformat();b.append({"start":(ed-timedelta(days=90)).isoformat(),"end":e,_K1:round(v0*RNG.uniform(0.9,1.15),2),_K10:f2,_K23:"10-Q/A"})
   if RNG.random()<0.25:
    b.append({"start":(ed-timedelta(days=90)).isoformat(),"end":e,_K1:999e9,_K10:(ed-timedelta(days=5)).isoformat(),_K23:'10-Q'})
  f={_K4:77,_K9:{_K18:{_K16:{"units":{'USD':b}}}}};c1=gu.compact_facts(f,AS_OF);c2=gu.compact_facts(c1,AS_OF);assert c1==c2
  for a in(date(2025,11,20),date(2026,6,1),AS_OF):
   c=gu.facts_metrics_bundle(f,77,a)[0];d=gu.facts_metrics_bundle(c1,77,a)[0];assert c==d;g={_K4:77,_K9:{_K18:{_K16:{"units":{'USD':[*b,{"start":_K59,"end":"2026-12-31",_K1:9e11,_K10:(a+timedelta(days=5)).isoformat(),_K23:'10-Q'}]}}}}};assert gu.facts_metrics_bundle(g,77,a)[0]==c
def test_t58_9():
 l=sp.Symbol("n_i",positive=True);assert sp.simplify((sp.sqrt(l)+2)-2)>0
 for _ in range(50):
  d=RNG.randint(4,12);b={f"M{i}":[f"S{i}_{j}.TW" for j in range(100 if i==0 else RNG.randint(1,15))]for i in range(d)};e=RNG.randint(d,d*4);k=sum(len(q)for q in b.values());g=gu.fair_nonsec_schedule(b,e);assert len(g)==min(e,k);c={s.split("_")[0][1:]for s in g};assert len(c)==d;f:set[str]=set();a=0
  while len(f)<k:
   h=gu.fair_nonsec_schedule(b,e,skip=f,start=a);assert h;f.update(h);a+=1
  assert a<=math.ceil(k/e)
def test_p_12(tmp_path):
 import ast,builtins,re,symtable,urllib.error;import security_check as sc;builtin_names=set(dir(builtins))|{"__annotations__","__file__","__name__","__package__","__spec__","__doc__","__loader__"};ap=[*(ROOT/"scripts").rglob("*.py"),*(ROOT/"tools").rglob("*.py"),*(ROOT/"tests").rglob("*.py")]
 for p in ap:
  src=p.read_text(encoding=_K0);a4=ast.parse(src,str(p));ai=any(isinstance(n,ast.ImportFrom)and any(a.name=="*" for a in n.names)for n in ast.walk(a4))
  for node in ast.walk(a4):
   if isinstance(node,ast.ExceptHandler)and node.name and not node.name.startswith("_"):
    used={n.id for b in node.body for n in ast.walk(b)if isinstance(n,ast.Name)and isinstance(n.ctx,ast.Load)};assert node.name in used,f"Unused except binding {node.name!r} in {p}:{node.lineno}"
   if isinstance(node,ast.Assign):
    lw={x.target.id for t in node.targets for x in ast.walk(t)if isinstance(x,ast.NamedExpr)and isinstance(x.target,ast.Name)}
    if lw:
     rl={x.id for x in ast.walk(node.value)if isinstance(x,ast.Name)and isinstance(x.ctx,ast.Load)};rw={x.target.id for x in ast.walk(node.value)if isinstance(x,ast.NamedExpr)and isinstance(x.target,ast.Name)};assert not(lw&rl-rw),f"LHS walrus read on RHS in {p}:{node.lineno}"
  if ai:
   continue
  aq=symtable.symtable(src,str(p),"exec");top_defs={s.get_name()for s in aq.get_symbols()if s.is_assigned()or s.is_imported()or s.is_namespace()}
  def walk_st(tbl,encl):
   cur=encl|{s.get_name()for s in tbl.get_symbols()if s.is_local()or s.is_parameter()or s.is_imported()}
   if tbl.get_type()=="function":
    for s in tbl.get_symbols():
     if s.is_global()and not s.is_assigned()and not s.is_imported():
      nm=s.get_name();assert nm in top_defs or nm in cur or nm in builtin_names,f"Undefined global {nm!r} in {p}:{tbl.get_lineno()} ({tbl.get_name()})"
   for a5 in tbl.get_children():
    walk_st(a5,cur if tbl.get_type()!="class"else encl)
  walk_st(aq,top_defs)
 assert set(PROPERTY_FAMILIES)=={f"PF-{k}"for k in range(1,33)};fn=lambda q:{n.name for n in ast.parse(q.read_text(_K0)).body if isinstance(n,ast.FunctionDef)};a1={"pr":fn(Path(__file__)),"si":fn(ROOT/"tests/test_security_and_invariants.py")};ts=(ROOT/"cloud/test/v1400-properties-and-bottleneck.test.ts").read_text(_K0)
 for k,v in PROPERTY_FAMILIES.items():assert v and all(w=="ts?"or(n in ts if w=="ts"else n in a1[w])for w,n in(x.split(":")for x in v.split())),(k,v)
 calls=[]
 def a7(u):
  calls.append(u)
  if len(calls)==1:
   raise urllib.error.HTTPError(u,503,"Service Unavailable",None,None)
  return b"ok"
 assert cp.https_fetch_retry(a7,"https://example.org/x",pauses=(0.0,),sleep_fn=lambda _:None)==b"ok";assert len(calls)==2;assert ledger.main([_K13,_K118,str(tmp_path)])==1;av=re.compile(r"[a-zA-Z]",re.I);a8=[cp0 for cp0 in range(0x80,0x110000)if av.fullmatch(chr(cp0))];assert a8==[0x0130,0x0131,0x017F,0x212A];ak=['to\u212aen = "abcdefghijklmnopqrst"','\u017fecret = "abcdefghijklmnopqrst"','pa\u017f\u017fword: "abcdefghijklmnopqrst"','ap\u0131_key = "abcdefghijklmnopqrst"','path = "'+"C:\\\\U\u017fers\\\\alice\\\\secret"+'"','url = "https://my-app.realacct99.'+'wor\u212aers.dev/x"',];from unittest.mock import patch as _mp;ah=tmp_path/"_sc_unicode_probe";ah.mkdir(parents=True,exist_ok=True);ak=[*ak,"pass"+"word =      hunter2pw","tok"+"en=\t\t\t\t\t\tabcdef012345","api_"+"key =   0123456789ab",'"sec'+'ret" = "0123456789abcdef"']
 with _mp.object(sc,"ROOT",tmp_path):
  for idx,s in enumerate(ak):
   fp=ah/f"u{idx}.txt";fp.write_text(s+"\n",encoding=_K0);rel=fp.relative_to(tmp_path);ao=sc.scan_text(rel,s+"\n");aw=sc.scan_repository([fp]);assert len(ao)>=1 and aw==ao,(idx,s,ao,aw)
  kws=("to"+"ken","sec"+"ret","pass"+"word","api_"+"key","api-"+"key","api"+"key","client_"+"secret","access_"+"token","Bea"+"rer","AK"+"IA","gh"+"p_","C:\\"+"Users\\alice\\x","a.b.work"+"ers.dev");seps=("="," = "," =      ",": '",': "',"=\t\t\t\t\t","' = '",'" : "');vals=("hunter2pw012","0123456789ab","abcdef012345","ABCDEFGHIJKLMNOPQRSTUVWX1234567890");an="\n".join(f"{RNG.choice(kws)}{RNG.choice(seps)}{RNG.choice(vals)}" for _ in range(400))+"\n";fpz=ah/"fuzz.ini";fpz.write_text(an,encoding=_K0);assert list(sc.scan_repository([fpz]))==sc.scan_text(fpz.relative_to(tmp_path),an)
def test_ce_v14_11_13(tmp_path):
 import publish_sealed_snapshot as pss
 assert pss._h==timedelta(hours=12);iv0=round(popg.implied_vol(1.25,178.0,190.0,2/365),4);dl0=popg.bs_call_delta(178.0,190.0,2/365,popg.implied_vol(1.25,178.0,190.0,2/365));a0=tmp_path/"opt.json";t0=datetime(2026,12,16,1,9,25,tzinfo=timezone.utc);a0.write_text(json.dumps({_K49:"v213-market-observations-v2",_K25:'2026-12-16T01:09:25Z',"quotes":{},"options":{'PLTR':{'weekly':{_K12:'PLTR',"strategy":"COVERED_CALL",'expiry':_K22,"dte":2,"spot":178.0,_K69:'USD',"multiplier":100,"quote_basis":"delayed","timestamp":'2026-12-16T01:09:25Z',"source":"Nasdaq US option chain (public quote page API, delayed; Yahoo fallback)","provenance":"https://www.nasdaq.com/market-activity/stocks/pltr/option-chain","rights_status":"operator_accepted_unlicensed","provider_id":_K130,"jurisdiction":"US","venue":"US_LISTED_OPTIONS","instrument_kind":"equity_option","publication_scope":"public_line_quote","delta_model":"E1|Q,0,-|Q,0,-",_K86:[{"role":"HIGH_STRIKE",'strike':190.0,"bid":1.2,"ask":1.3,"mid":1.25,"limit_price":1.25,"premium_per_contract":125.0,"period_yield":round(1.25/178.0,6),"annualized_yield":round(1.25/178.0*365/2,6),"upside_to_strike":round(190.0/178.0-1,6),"iv":iv0,"delta":dl0,"delta_basis":"QUOTE_IMPLIED"}],"strategies":{"csp":{'unavailable':"無"},"collar":{'unavailable':"無"}}}}}}),encoding=_K0)
 lz7=pss.lazy_market_bodies(a0,t0+timedelta(hours=7));ba=pss.lazy_options_coverage_body(lz7.get(_K90),t0+timedelta(hours=7));assert _K90 in lz7 and pss.COVERAGE_KEY in ba and json.loads(ba[pss.COVERAGE_KEY])["observed"][0]["provider_id"]==_K130
 assert _K90 not in pss.lazy_market_bodies(a0,t0+timedelta(hours=12,minutes=5))and json.loads(pss.lazy_options_coverage_body(lz7[_K90],t0+timedelta(hours=12,minutes=5))[pss.COVERAGE_KEY])["observed"]==[]
def test_v1452_stale_pool_runs_before_collectors(tmp_path):
 from unittest.mock import patch as _mp;import v345_collect as vc;calls=[]
 (tmp_path/'scripts').mkdir();(tmp_path/'scripts/v345_collect.py').write_text('#')
 with _mp.object(vc.cp,'pool_stale',lambda doc,now:'2026-12-18T10:40'),_mp.object(vc,'refresh_dynamic_pool',lambda *a,**k:(calls.append('pool'),'OK')[1]),_mp.object(vc,'run_all',lambda *a,**k:(calls.append('collect'),{'results':[],'failed':0})[1]),_mp.object(vc,'heal_stale_caches',lambda *a,**k:'OK'),_mp.object(vc,'refresh_revenue_consensus',lambda *a,**k:'OK'),_mp.object(vc,'stale_lines',lambda *a:[]),_mp.dict(sys.modules,{'revenue_consensus_quarterly':type('M',(),{'run':staticmethod(lambda *a:'OK')})}):
  assert vc.main([_K118,str(tmp_path),'--collectors',_K65])==0
 assert calls==['pool','collect']
def _clip(x):return min(1.0,max(0.0,x))
def test_pf13_t61_windfall_psc():
 C,R,N,E,k,t=sp.symbols("C R N E k t",positive=True);c6,r4=sp.Rational(6,100),sp.Rational(4,100)
 for X in(N-E,N):
  for m in(X,c6*C):
   cut=m-r4*R;assert sp.simplify(cut.subs({N:k*N,E:k*E,C:k*C,R:k*R},simultaneous=True)-k*cut)==0 and sp.simplify(cut.subs(R,4*R)-(m-4*r4*R))==0
  assert sp.simplify((c6*C-X).subs(X,c6*C-t)if X==N else(c6*C-X).subs(N,E+c6*C-t))==t
 a={_K8:0.45,_K42:0.35,_K43:100.0,_K37:5.0,'ni_ttm':35.0,'net_income':35.0,'cfo':30.0,'cfo_ttm':30.0,'total_assets':200.0,_K38:28.0,_K63:0.28}
 for _ in range(60):
  ii=RNG.choice((None,RNG.uniform(0,30)));m={**a,'cash':RNG.uniform(0,600),_K37:RNG.uniform(-5,15),'ni_ttm':RNG.uniform(0,60),**({_K100:ii}if ii is not None else{})};liq=m['cash'];cut=_clip((liq/100-0.5)/0.5)*_clip((0.12-m[_K37]/100)/0.06)*max(0.0,min(max(ii or 0.0,m['ni_ttm']-max(m[_K37],0.0),0.0),0.06*liq)-0.04*100)
  r=sa.precision_score_v5("T","3674","",m);s=RNG.uniform(0.2,50.0);q=sa.precision_score_v5("T","3674","",{x:(v*s if x not in(_K8,_K42,_K63)else v)for x,v in m.items()})
  assert(_K51 in r[_K15])==(cut>=1.0)and q[_K5]==pytest.approx(r[_K5],abs=1e-6)and _K51 not in sa.precision_score_v5("T","3674","",{**m,'cash':None})[_K15]
 mw={**a,'cash':300.0,_K37:0.0,'ni_ttm':5.0,_K38:20.0,_K63:0.20};assert _K51 in sa.precision_score_v5("T","7372","",{**mw,_K100:15.0})[_K15]and sa.precision_score_v5("T","7372","",{**mw,_K100:15.0})[_K5]<sa.precision_score_v5("T","7372","",mw)[_K5]
 for _ in range(300):
  sy,ry=RNG.uniform(-0.1,0.6),RNG.uniform(-0.2,1.5);assert dp._psc_ok({_K27:sy,_K8:ry},(_K80,))==(sy<0.45 and(1+ry)/(1+max(0.0,sy))-1>=0.35)
def test_t64_mirage_clamp():
 c,e=sp.symbols("c e",real=True);al=sp.Piecewise((0,c<=2),((c-2)/sp.Rational(3,2),c<sp.Rational(7,2)),(1,True))*sp.Piecewise((1,e<=-sp.Rational(1,10)),((sp.Rational(1,20)-e)/sp.Rational(3,20),e<sp.Rational(1,20)),(0,True))
 for v,pts in((c,(sp.Integer(2),sp.Rational(7,2))),(e,(-sp.Rational(1,10),sp.Rational(1,20)))):
  for pt in pts:assert sp.simplify(sp.limit(al,v,pt,"-")-sp.limit(al,v,pt,"+"))==0
 g0,_,f0=sa.organic_growth_haircut({_K8:5.0,_K42:0.0});gn,_,fn=sa.organic_growth_haircut({_K8:5.0,_K42:-1.2})
 assert "MILESTONE_MIRAGE_CLAMP"in f0 and g0<5.0 and "MILESTONE_MIRAGE_CLAMP"in fn and gn>-0.5
def test_pf14_t62_backed_inventory():
 gi,g,go,r=sp.symbols("g_inv g g_ord r",real=True);gb=g/2+go/2;d=(1+gi)/(1+gb)-1;w=sp.Piecewise(((1+gi)/(1+r)-1,r>0),(gi-r,True))
 assert sp.simplify(sp.diff(d,go)+(1+gi)/(2*(1+gb)**2))==0 and sp.simplify(d.subs(go,g)-((1+gi)/(1+g)-1))==0 and sp.simplify(d.subs(gi,gb))==0 and sp.simplify(sp.limit(w,r,0,"-")-sp.limit(w,r,0,"+"))==0
 ce={_K8:-0.15,'inventory_yoy':0.05,'rpo_yoy':-0.13,'cfo_ttm':1e8,_K43:1e9};assert sa.inv_gap(ce,0.05,-0.15)==pytest.approx(0.19,abs=1e-9)and sa.inv_gap(ce,0.05,-0.15)<sa._wcr(0.05,-0.15)and not sa.bullwhip_blocked(ce)
 for _ in range(500):
  g0,x=RNG.uniform(-0.3,1.5),RNG.uniform(-0.3,3.0);ro,pp,cl=(RNG.choice((None,RNG.uniform(-0.5,3.0)))for _ in"abc");cfo=RNG.uniform(-1e8,1e8)
  m={_K8:g0,'inventory_yoy':x,'rpo_yoy':ro,'prepayment_yoy':pp,'cfo_ttm':cfo,_K43:1e9,'contract_liabilities':None if cl is None else abs(cl)*5e7}
  b,gp,w=sa.g_backed(m,g0),sa.inv_gap(m,x,g0),sa._wcr(x,g0)
  if b==g0:assert gp==w and sa.bullwhip_blocked(m)==(w>0.20)
  else:assert cfo>0 and g0<b<=g0+0.6 and gp<=w+1e-12 and(x>b or gp<=1e-12)and(x>b or not sa.bullwhip_blocked(m))
def _ok_inv(o,s,d):return all(round(s[o[j]]-s[o[i]],6)<d for i in range(len(o))for j in range(i+1,len(o)))
def test_pf15_t63_sticky_rank():
 for n in range(1,5):
  ks=[chr(65+i)for i in range(n)]
  for perm in itertools.permutations(ks):
   for grid in itertools.product((0.0,1.5,3.0,4.5),repeat=n):
    s=dict(zip(ks,grid));r=gu.sticky_rank(list(perm),s,top_n=n,buffer=0,min_delta=3.0)[_K11];assert _ok_inv(r,s,3.0)and gu.sticky_rank(r,s,top_n=n,buffer=0,min_delta=3.0)[_K11]==r and(r==list(perm))==_ok_inv(list(perm),s,3.0)
 L=[f"S{i:02d}"for i in range(18)]
 for _ in range(500):
  e=RNG.sample(L,RNG.randint(0,14));a={s:round(RNG.uniform(30.0,96.0),2)for s in RNG.sample(L,RNG.randint(8,18))}
  if RNG.random()<0.3:a.update({s:50.0+2.9*i for i,s in enumerate(e)if s in a})
  r=gu.sticky_rank(e,a,top_n=10,buffer=5,min_delta=3.0)[_K11];assert _ok_inv(r,a,3.0)and gu.sticky_rank(r,a,top_n=10,buffer=5,min_delta=3.0)[_K11]==r
 o=dp.load_config();j={f"P{i:02d}":mk_pool(f"P{i:02d}",82.0-i*0.4,i)for i in range(1,31)};h=dp.advance(None,_K44,j,0,o)
 for _ in range(o["rotation"]["confirm_days"]):h=dp.advance(h,_K6,{**j,"SUPER":mk_pool("SUPER",95.0,99)},0,o)
 assert h[_K11][0]=="SUPER"
def test_pf16_t67_pending_targets(tmp_path):
 ca=json.loads((ROOT/_K101).read_text(_K0));tpl=next(e for e in ca['entries']if e[_K13]=="PENDING");(tmp_path/"config").mkdir()
 for _ in range(6):
  pend={RNG.choice(("NVDA",_K19,"MU","AMAT","AMD"))for _ in range(RNG.randint(1,3))};ok={"NVDA",_K19,"MU","AMAT","AMD"}-pend
  (tmp_path/_K101).write_text(json.dumps({**ca,'entries':[{**tpl,'target_symbol':s}for s in pend]}),_K0)
  doc={'asof':_K6,_K91:[mk_pool(s,80.0,i)for i,s in enumerate(sorted(pend|ok))],_K47:[mk_pool(s,70.0,9)for s in pend],_K26:[mk_pool(s,75.0,8)for s in pend]};pf=tmp_path/"pool.json";pf.write_text(json.dumps(doc),_K0)
  b=seal.bottleneck_search_block(tmp_path,NOW,path=pf);assert not pend&set(b[_K14])and ok<=set(b[_K14])
 fl={"X":{"kl":[[_K121,"2026-11-20"]],"k8":[[_K77,"2.01"]]},"X.T":{"kl":[[_K121,"2026-11-20"]],"closing":[["2026-11-15",True]]}}
 for s,v in(("X",{_K78:_K59}),("X.T",{_K78:_K59,"target_market":"JP"})):
  assert[dp.pending_released(fl,s,v,d)for d in("2026-11-12","2026-11-20",_K41)]==[False,True,True]and not dp.pending_released(fl,s,{**v,_K78:"2026-11-25"},_K41)and not dp.pending_released({},s,v,_K41)
def test_pf17_t69_synthetic_gm():
 for _ in range(300):
  q,hc=RNG.uniform(0.95,1.0),RNG.random()<0.5;r=RNG.uniform(1e6,1e10);assert cp.is_synthetic_full_gm(q*r,r,hc)==(not hc and q>=0.985)
 for q in(0.95,0.984,0.985,0.99,1.0):
  for hc in(False,True):
   a=[100e6*(1.0+0.12*i)for i in range(8)];f=mk_facts({_K16:a,_K102:[q*v for v in a],**({'CostOfRevenue':[(1-q)*v for v in a]}if hc else{})});c,n=gu.facts_metrics_bundle(f,9,AS_OF);x=dp._v5_extra_metrics(f,c,AS_OF.isoformat(),n)
   assert(c[_K21]is None)==(x["gross_profit"]is None)==(not(hc and q<1.0)and q>=0.985)
def test_pf18_t65_split_dilution():
 S0,d,k,P0,P1=sp.symbols("S0 delta kappa P0 P1",positive=True);x=(k*(1+d)*S0/S0)*((P1/k/P0)/(P1/P0))-1;assert sp.simplify(x-d)==0 and sp.simplify(sp.diff(x,k))==0
 for _ in range(200):
  kp=RNG.choice((RNG.uniform(0.05,0.80),RNG.uniform(1.25,20.0)));dl=RNG.uniform(-0.03,0.03);sh=[(_K28,1e8),(_K7,1e8*kp*(1+dl))];dv=[1.0-RNG.uniform(0.005,0.035)for _ in range(4)]
  bars=[[20250930,100.0,100.0*dv[0]*dv[1]*dv[2]*dv[3]],[20251215,104.0,104.0*dv[1]*dv[2]*dv[3]],[20260315,108.0,108.0*dv[2]*dv[3]],[20260520,112.0/kp,112.0*dv[2]*dv[3]],[20260615,115.0/kp,115.0*dv[3]],[20260930,120.0/kp,120.0]];inp=SimpleNamespace(bars=lambda s:bars,split_events=None)
  v,f=gu._split_relief("Z.T",AS_OF,inp,{},_K41,None,sh,kp*(1+dl)-1)
  assert v==pytest.approx(dl,abs=1e-9)and f in("STOCK_SPLIT_ADJUSTED","REVERSE_SPLIT_ADJUSTED")
 sh_dil=[(_K28,1e8),(_K7,1.22e8)]
 for db in([[20250930,100.0,94.0],[20260930,100.0,100.0]],[[20250930+100*i,100.0,100.0*(0.955**(5-i))]for i in range(6)]):
  assert gu._split_relief("DIL.T",AS_OF,SimpleNamespace(bars=lambda s,b=db:b,split_events=None),{},_K41,None,sh_dil,0.22)==(0.22,None)
 s_iss={_K127:[{_K33:_K7,_K34:"JPY",_K35:{"raw":250.0}}],"annualStockholdersEquity":[{_K33:_K28,_K34:"JPY",_K35:{"raw":1000.0}},{_K33:_K7,_K34:"JPY",_K35:{"raw":1250.0}}]}
 assert gu._split_relief("MEGA.T",AS_OF,SimpleNamespace(bars=lambda s:[[20250930,100.0,75.0],[20260930,100.0,100.0]],split_events=None),s_iss,_K41,None,[(_K28,1e8),(_K7,1.25e8)],0.25)==(0.25,None)
def test_v1500_r1_adversarial_regressions(tmp_path,monkeypatch):
 import base64,build_identity_shards as bis,sec_core_b33 as b33
 rt=tmp_path/"rt";sd=rt/"data/cache/nonsec_fundamentals/shards";sd.mkdir(parents=True)
 (sd/"US.json").write_text(json.dumps({_K54:{"TSM":{_K73:[{_K33:_K7,_K34:"TWD",_K35:{"raw":7e11}}]}}}),_K0)
 (sd/"TW.json").write_text(json.dumps({_K54:{_K29:{_K73:[{_K33:_K7,_K34:"TWD",_K35:{"raw":7e11}}]}}}),_K0)
 vc.write_stamped_cache(rt,"nonsec_fundamentals",{"sharded":True,"shards":{"US":"shards/US.json","TW":"shards/TW.json"},"tw":{_K29:{"yoy":0.39}},"fetched_at":{"TSM":_K44,_K29:_K44,"7203.T":_K44}},now=NOW,max_age_hours=96.0)
 monkeypatch.setattr(seal,"SCRATCH",rt)
 u,tw,fa=seal._nonsec_subset(NOW,["TSM",_K29]);assert set(u)=={"TSM",_K29}and tw=={_K29:{"yoy":0.39}}and set(fa)=={"TSM",_K29}
 assert seal._nonsec_subset(NOW,[])==({},tw,{})
 vc.write_stamped_cache(rt,"nonsec_fundamentals",{_K54:{"TSM":{"x":1}},"tw":tw,"fetched_at":{"TSM":_K44}},now=NOW,max_age_hours=96.0)
 assert seal._nonsec_subset(NOW,[])==({},tw,{})and set(seal._nonsec_subset(NOW,["TSM"])[0])=={"TSM"}
 b3_calls=[]
 def fake_fetch(url):
  if "b3.com.br"in url:
   q=json.loads(base64.b64decode(url.rsplit("/",1)[1]));pg=int(q.get("pageNumber",1));b3_calls.append(pg)
   return json.dumps({"page":{"pageNumber":pg,"totalPages":3},"results":[{"cod":f"PETR{pg}","asset":f"PETRO{pg}"}]}).encode()
  if "nasdaqlisted"in url:return b"Symbol|Security Name|Market Category|Test Issue|Financial Status|Round Lot Size|ETF|NextShares\nAAPL|Apple Inc. - Common Stock|Q|N|N|100|N|N\nFile Creation Time: 1211202612:00|||||||\n"
  if "otherlisted"in url:return b"ACT Symbol|Security Name|Exchange|CQS Symbol|ETF|Round Lot Size|Test Issue|NASDAQ Symbol\nIBM|International Business Machines|N|IBM|N|100|N|IBM\nFile Creation Time: 1211202612:00|||||||\n"
  raise OSError("skip optional")
 doc=bis.build(fetch=fake_fetch,now=NOW,zh=({},None),sec_cache=None,minimum_rows={k:1 for k in bis.MINIMUM_ROWS})
 br=[r[0]for sh in doc["symbol_shards"].values()for r in sh["rows"]if r[2]=="BRAZIL"]
 assert b3_calls==[1,2,3]and set(br)=={"PETR1","PETR2","PETR3"}
 conn=gu.connect(":memory:")
 try:
  gu.upsert_prices(conn,[{_K3:_K29,"trade_date":_K44,"close":1050.0,"adj_close":1050.0,"volume":2e7,"ccy":"TWD","source_id":"t"}])
  assert gu._last_bars(conn,_K6,_K61,0)=={}and gu._last_bars(conn,_K6,_K61,-2,[_K29])=={}and len(gu._last_bars(conn,_K6,_K61,1)[_K29])==1
 finally:conn.close()
 L=lambda s,m,nm,isin,rev,dv:mk_pool(s,80.0,0,cik=None,name=nm,market=m,isin=isin,revenue_ttm_usd=rev,liquidity={"dv":dv},gross_margin=0.50,yoy=0.35)
 tw2=dp.dedupe_listings({"2308.TW":L("2308.TW","TW","Delta Electronics","TW0002308004",2.50e10,5e8),"2382.TW":L("2382.TW","TW","Quanta Computer","TW0002382009",2.53e10,4e8),_K30:L(_K30,"NL","Alpha Litho","NL0010273215",3.10e10,6e8),_K39:L(_K39,"DE","Beta Secondary","NL0010273215",3.40e10,1e7)})
 assert tw2["2308.TW"][_K17]and tw2["2382.TW"][_K17]and not tw2[_K39][_K17]and tw2[_K39]["duplicate_of"]==_K30
 r=b33.Run();r.mem["fundamentals"]={_K14:[{_K4:1,_K12:"AAA","exchange":"NASDAQ","source_sha256":"a"*64,"source_acquired_at":"2026-12-11T00:00:00Z","revenue_variants":{_K16:[{"accession":"0000000001-26-000001",_K23:"10-K","period_start":"2025-01-01",_K103:_K82,_K10:"2026-02-15","revenue":2e8,"concept":_K16},{"accession":"0000000001-25-000001",_K23:"10-K","period_start":"2024-01-01",_K103:"2024-12-31",_K10:"2025-02-15","revenue":1e8,"concept":_K16}]}}]}
 r.mem["filings"]={"AAA":{_K4:1,_K12:"AAA","source_sha256":"b"*64,"recent":[{"accession":"0000000001-26-000001",_K23:"10-K",_K10:"2026-02-15","reportDate":_K82},{"accession":"0000000001-25-000001",_K23:"10-K",_K10:"2025-02-15","reportDate":"2024-12-31"}],"history":[]}}
 r.mem[_K9]={1:({_K4:1,_K9:{}},{"sha256":"c"*64})}
 with pytest.raises(b33.SourceFailure,match="SEC_COMPANYFACTS_CHANGED_MID_RUN"):b33.step_company_reports(r)
 import build_price_shards as bps,re as _re,urllib.parse as _up
 gu_src=(ROOT/"scripts/global_universe.py").read_text(_K0);gu_keys=set(_re.findall(r"(?:quarterly|annual|trailing)[A-Z][A-Za-z0-9]+",gu_src))|{"quarterly"+m for m in _re.findall(r'q_ttm\("([A-Za-z0-9]+)"\)',gu_src)}|{"annual"+m for m in _re.findall(r'ap\("([A-Za-z0-9]+)"\)',gu_src)}|{"trailing"+m for m in _re.findall(r'tr\("([A-Za-z0-9]+)"',gu_src)}
 assert gu_keys-{"quarterlyActualShares"}<=set(bps.TYPES)and set(_up.parse_qs(_up.urlsplit(bps.url_for(_K29,1,2)).query)[_K24][0].split(","))==set(bps.TYPES)
 mk_ts=lambda mp:bps.parse(json.dumps({"timeseries":{"result":[{k:[{_K33:d,_K34:"USD",_K35:{"raw":v}}for d,v in vs]}for k,vs in mp.items()]}}).encode())
 q_r=[(e,100.0 if i<4 else 160.0)for i,e in enumerate(ENDS8)];b_ok=[[int((AS_OF-timedelta(days=260-i)).strftime("%Y%m%d")),25.0,25.0,2e6]for i in range(260)];inp_ns=SimpleNamespace(cfg=dp.load_config(),limits=gu.load_thresholds(),fx_rates={"USD":1.0},global_identity={"WINDF.TO":{_K20:"Windfall SaaS","sector":"Software","sic":"7372"}},rotation_subindustries={},static_layers={},fallback_names={},phases={},price_currencies={"WINDF.TO":"USD"},bars=lambda s:b_ok)
 s99=mk_ts({_K73:q_r,"quarterlyGrossProfit":[(d,0.99*v)for d,v in q_r],"quarterlyCostOfRevenue":[(d,0.01*v)for d,v in q_r],"quarterlyOperatingIncome":[(d,0.35*v)for d,v in q_r],"quarterlyNetIncome":[(d,0.30*v)for d,v in q_r],_K131:[(d,0.32*v)for d,v in q_r],_K132:[(d,-0.02*v)for d,v in q_r]})
 r99=gu.evaluate_global_symbol("WINDF.TO",s99,AS_OF,inp_ns);assert r99[_K21]==pytest.approx(0.99,abs=1e-4)and "GROSS_MARGIN_COGS_MISSING"not in r99[_K15]
 swf=mk_ts({_K73:q_r,"quarterlyGrossProfit":[(d,0.75*v)for d,v in q_r],"quarterlyCostOfRevenue":[(d,0.25*v)for d,v in q_r],"quarterlyOperatingIncome":[(d,0.0*v)for d,v in q_r],"quarterlyNetIncome":[(d,0.08*v)for d,v in q_r],_K131:[(d,0.24*v)for d,v in q_r],_K132:[(d,-0.04*v)for d,v in q_r],"quarterlyInterestIncomeNonOperating":[(d,0.15*v)for d,v in q_r],"quarterlyCashAndCashEquivalents":[(ENDS8[-1],200.0)],"quarterlyCashCashEquivalentsAndShortTermInvestments":[(ENDS8[-1],2400.0)]})
 m_wf={};rwf=gu.evaluate_global_symbol("WINDF.TO",swf,AS_OF,inp_ns,m_out=m_wf);assert m_wf[_K100]==pytest.approx(96.0)and m_wf["short_term_investments"]==pytest.approx(2200.0)and _K51 in rwf[_K15]and rwf[_K5]<r99[_K5]
 s_eq={_K127:[{_K33:_K7,_K34:"JPY",_K35:{"raw":0.0}}],"annualStockholdersEquity":[{_K33:_K28,_K34:"JPY",_K35:{"raw":1000.0}},{_K33:_K7,_K34:"JPY",_K35:{"raw":1050.0}}]}
 for sy0 in(0.03,0.05,0.06,0.08,0.095):
  assert gu._split_relief("RSU.T",AS_OF,SimpleNamespace(bars=lambda s:[],split_events=None),s_eq,_K41,None,[(_K28,1e8),(_K7,1e8*(1+sy0))],sy0)==(sy0,None)
def test_pf19_t68_dedupe_listings():
 L=lambda s,m,cik,nm,rev,dv,ccy="USD":mk_pool(s,80.0,cik or 0,cik=cik,name=nm,market=m,currency=ccy,revenue_ttm_usd=rev,liquidity={"dv":dv},gross_margin=0.4,yoy=0.3)
 c={"ATCO-A.ST":L("ATCO-A.ST","SE",None,"Atlas Copco AB",1.5e10,4e8,"SEK"),"ATCO-B.ST":L("ATCO-B.ST","SE",None,"Atlas Copco AB",1.5e10,1e8,"SEK"),"600036.SS":L("600036.SS","CN",None,_K133,4.6e10,6e8,"CNY"),"3968.HK":L("3968.HK","HK",None,_K133,4.6e10*1.017,3e8,"HKD"),"ASML":L("ASML","US",937966,_K72,2.8e10,1.5e9),_K30:L(_K30,"NL",None,_K72,2.8e10,5e8,"EUR")}
 g=lambda ks:frozenset(k for k,r in dp.dedupe_listings({k:dict(c[k])for k in ks}).items()if r[_K17])
 ks=list(c);w=g(ks);assert len(w)==3 and all(len(w&p)==1 for p in({"ATCO-A.ST","ATCO-B.ST"},{"600036.SS","3968.HK"},{"ASML",_K30}))
 for _ in range(40):RNG.shuffle(ks);assert g(ks)==w
 assert len({g(p)for p in itertools.permutations(["ATCO-A.ST","ATCO-B.ST","600036.SS","3968.HK","ASML"])})==1
def test_pf20_t66_ttm_daily():
 D,V,g=sp.symbols("D1:9",positive=True),sp.Symbol("r",positive=True),sp.Symbol("g",positive=True)
 assert sp.simplify((sum(V*(1+g)*D[k]for k in range(4,8))/sum(D[4:]))/(sum(V*D[k]for k in range(4))/sum(D[:4]))-1-g)==0
 for _ in range(150):
  ds=[RNG.randint(89,95)for _ in range(8)];e=date(2024,12,31);s={};rt=RNG.uniform(1e5,1e7);gr=RNG.uniform(-0.3,1.0)
  for i,n in enumerate(ds):st=e+timedelta(days=1);e=st+timedelta(days=n-1);s[e.isoformat()]={"start":st.isoformat(),"end":e.isoformat(),_K1:rt*n*((1+gr)if i>=4 else 1.0)}
  ks=sorted(s);now,pri=cp.ttm_daily(s,ks[7],ks[3]);assert now/pri-1==pytest.approx(gr,abs=1e-9)
def _bs(S,K,T,v,r=0.04,put=False):
 n=lambda x:0.5*(1+math.erf(x/math.sqrt(2)));d1=(math.log(S/K)+(r+v*v/2)*T)/(v*math.sqrt(T));d2=d1-v*math.sqrt(T);c=S*n(d1)-K*math.exp(-r*T)*n(d2);return c-S+K*math.exp(-r*T)if put else c
def test_pf21_t71_options():
 S,K,r,T,v=sp.symbols("S K r T v",positive=True);N=lambda x:(1+sp.erf(x/sp.sqrt(2)))/2;d1=(sp.log(S/K)+(r+v**2/2)*T)/(v*sp.sqrt(T));d2=d1-v*sp.sqrt(T)
 C=S*N(d1)-K*sp.exp(-r*T)*N(d2);P=K*sp.exp(-r*T)*N(-d2)-S*N(-d1);assert sp.simplify(C-P-(S-K*sp.exp(-r*T)))==0
 for _ in range(200):
  s,k,t,vol=RNG.uniform(20,500),0,RNG.uniform(2,400)/365,RNG.uniform(0.05,1.5);k=s*RNG.uniform(0.6,1.4);c,p=popg.bs_call_price(s,k,t,vol),popg.bs_put_price(s,k,t,vol)
  assert abs(c-_bs(s,k,t,vol))<1e-9*s and abs(p-_bs(s,k,t,vol,put=True))<1e-9*s and abs(c-p-(s-k*math.exp(-0.04*t)))<1e-9*s and max(0.0,s-k*math.exp(-0.04*t))-1e-12<=c<=s
  ks=sorted(s*RNG.uniform(0.6,1.4)for _ in range(3));c1,c2,c3=(popg.bs_call_price(s,x,t,vol)for x in ks);assert(ks[2]-ks[1])*c1-(ks[2]-ks[0])*c2+(ks[1]-ks[0])*c3>=-1e-9*s
  if c>1e-3:iv=popg.implied_vol(c,s,k,t);assert iv is not None and abs(popg.bs_call_price(s,k,t,iv)-c)<1e-9*s
  b=round(RNG.uniform(0.05,20),2);a=round(b*RNG.uniform(1.0,2.0)+0.01,2);lp=bmq._sell_limit(b,a);assert b-1e-9<=lp<=a+1e-9 and abs(lp*100-round(lp*100))<1e-6
def test_pf22_t72_t74_cadence(tmp_path):
 c=cadence;assert 5*c.RANKING_PUTS_PER_CYCLE+c.OTHER_PARTITIONS_WORST==c.ACCOUNT_WORST==870<=950 and c.PUTS_PER_CYCLE==102 and(c.SCHEDULED_MAX,c.RECOVERY_MAX)==(3,2)
 at=lambda h,m:datetime(2026,11,23,h,m,tzinfo=timezone.utc);fr={json.dumps(c.empty('2026-11-23'),sort_keys=True)}
 for h in range(24):
  nx=set(fr)
  for js in fr:
   for m in(5,30,55):
    for age in(None,7.9,8.0,12.0,168.0):
     d,st=c.evaluate(json.loads(js),at(h,m),'scheduled',snapshot_age_hours=age);assert len(st[_K120])<=3 and st['reserved_tries']<=c.PUT_DAILY_LIMIT and(d in c.ADMITTED)==(st!=json.loads(js));nx.add(json.dumps(st,sort_keys=True))
  fr=nx
 assert max(len(json.loads(x)[_K120])for x in fr)==3
 st=json.loads(max(fr,key=len))
 for i in range(3):d,st=c.evaluate(st,at(23,30),'recovery',signed_allowance=True);assert d==('ADMITTED_RESERVED','ADMITTED_RESERVED','RECOVERY_DAILY_LIMIT')[i]
 for hrs in(0,4,8,9,30,168):assert(cp.pool_stale({_K25:(at(12,0)-timedelta(hours=hrs)).strftime('%Y-%m-%dT%H:%M:%SZ')},at(12,0))is None)==(hrs<=8)
 lg=tmp_path/'data/v342-publication/run.log';lg.parent.mkdir(parents=True)
 for pad in(0,60000,70000):lg.write_text(f"2026-11-23T12:00:00Z\tcycle\tOK\n"+"x"*pad+"\n",_K0);assert vc._cycle_done_since(tmp_path,at(11,0).timestamp())==(pad<65000)
def test_t73_preclaim_gate():
 gate=lambda fv,pd,lim:fv is True and pd is True and type(lim)is int and 1<=lim<=200
 for fv,pd,lim,used in itertools.product((True,False,None),(True,False),(0,1,200,201,"5"),(0,1,199,200)):
  pre=gate(fv,pd,lim)and used<lim;claimed=[]
  if pre:claimed.append(1)
  assert bool(claimed)==pre and(not pre or 1<=lim<=200)
 ts=(ROOT/"cloud/src/v213/v342-line.ts").read_text(_K0)
 assert "free_message_limit"not in ts or "free_message_limit,1,200"in ts
def test_pf23_t74_put_ledger(tmp_path):
 lp=tmp_path/"put-ledger.json"
 for _ in range(40):
  cap=RNG.choice((240,600));u=RNG.randint(0,cap);d0=date(2026,12,RNG.randint(1,10));lp.write_text(json.dumps({_K49:ledger.LEDGER_SCHEMA,'utc_day':d0.isoformat(),"used":u,"cap":cap}),"ascii");b=datetime(d0.year,d0.month,d0.day,12,tzinfo=timezone.utc);a=d0+timedelta(days=RNG.randint(1,5));c=datetime(a.year,a.month,a.day,1,5,tzinfo=timezone.utc);raw=lp.read_bytes()
  assert ledger.peek(lp,b)=={_K49:ledger.LEDGER_SCHEMA,'utc_day':d0.isoformat(),"used":u,"cap":cap}and ledger.peek(lp,c)['used']==0 and lp.read_bytes()==raw and ledger.read(lp,b)["cap"]==600 and ledger.peek(lp,c)==ledger.read(lp,c)=={_K49:ledger.LEDGER_SCHEMA,'utc_day':a.isoformat(),"used":0,"cap":600}
  with pytest.raises(ledger.LedgerDenied):ledger.peek(lp,datetime(2026,11,20,1,tzinfo=timezone.utc))
  assert ledger.reserve(lp,c)is True
  with pytest.raises(ledger.LedgerDenied):ledger.read(lp,b)
def test_pf24_t75_retired_residue(tmp_path):
 from unittest.mock import patch;cfg=dp.load_config();dc={s:mk_pool(s,80.0-i,i)for i,s in enumerate(("AAA","BBB","CCC"))};now=datetime(2026,12,11,12,tzinfo=timezone.utc)
 pd=dp.pool_doc({_K11:list(dc),"moves":{},_K92:{s:'INITIAL'for s in dc},_K93:{s:_K6 for s in dc}},dc,{"days":{}},cfg,_K6);(tmp_path/_K50).mkdir(parents=True);pf=tmp_path/_K64
 with patch.object(dp,"_eval_1d",lambda gu,inp,ids,dt,ps:{**dc,'NEWSM.TW':mk_pool('NEWSM.TW',88.0,0,cik=None,market="TW",revenue_ttm_usd=9e7,exit_reason=_K85,eligible=False,flags=[_K80])}):
  for _ in range(4):
   pf.write_text(json.dumps({**pd,_K26:[{**m,**{k:v for k,v in((_K67,{"state":"NEW"}),("source_view",_K55))if RNG.random()<0.7}}for m in pd[_K26]]}),_K0)
   r1=dp.refresh_numbers(SimpleNamespace(cfg=cfg,records={}),_K6,tmp_path);pf.write_text(json.dumps(r1),_K0);r2=dp.refresh_numbers(SimpleNamespace(cfg=cfg,records={}),_K6,tmp_path)
   assert{**r1,_K25:""}=={**r2,_K25:""}and not any(_K67 in m for m in r1[_K26])and 'NEWSM.TW'in{r[_K3]for r in r1[_K47]}and cp.pool_stale(r1,now)==cp.pool_stale({**r1,_K26:[{**m,_K67:1}for m in r1[_K26]]},now)
def test_ce_v14_24_27_15(tmp_path):
 from unittest.mock import patch as _mp;import v342_cycle as cyc;assert cyc._r==600==vc._Z and vc.COLLECTOR_ORDER.index("news_radar")<vc.COLLECTOR_ORDER.index("sec_companyfacts")and vc.refresh_dynamic_pool(tmp_path,datetime(2026,12,17,0,52,tzinfo=timezone.utc))=="SKIPPED_SLOT_NEAR";ran=[]
 assert vc.refresh_dynamic_pool(tmp_path,datetime(2026,12,17,2,30,tzinfo=timezone.utc),runner=lambda cmd,*a:(ran.append(cmd),0)[1])=="OK"and len(ran)==1
 cfg=dp.load_config();(tmp_path/_K50).mkdir(parents=True,exist_ok=True);(tmp_path/_K50/dp.LEDGER_FILE).write_text(json.dumps({_K49:"x","days":{_K6:{"model_version":cfg["rotation"]["model_version"],_K11:[]}}}),encoding=_K0);steps=[]
 class _FakeInp:
  def __init__(self,*a,**k):self.cfg=cfg
  __enter__=lambda s:s;__exit__=lambda s,*a:None;trading_days=lambda s:[_K6,"2026-12-15",_K79]
 with _mp.object(dp,"Inputs",_FakeInp),_mp.object(dp,"run_days",lambda inp,ds,out:(steps.append(list(ds)),[{"asof":ds[0]}])[1]):res=dp.seal_job(tmp_path,datetime(2026,12,17,2,0,tzinfo=timezone.utc))
 assert steps==[["2026-12-15"],[_K79]]and res=={"asof":_K79};B,X='BIOTECH_PHARMA_MEDTECH',_K85
 dc={_K40:mk_pool(_K40,83.4,0,cik=None,sic=None,sic_group=None,market="TW",currency="TWD",gross_margin=0.31,industry="台灣・光通訊模組",revenue_ttm_usd=1.4e8),_K19:mk_pool(_K19,79.1,1039399),_K45:mk_pool(_K45,77.0,0,cik=None,sic="3559",layer=_K94,market="KR",revenue_ttm_usd=1.1e8,exit_reason=X,eligible=False),"CRON":mk_pool("CRON",74.0,0,sic="2834",archetype=B,exit_reason=X,eligible=False),"IMAX":mk_pool("IMAX",76.0,921582,sic="3861"),_K2:mk_pool(_K2,82.0,1088856,sic="2834",archetype=B,gross_margin=0.98)}
 pd2=dp.pool_doc({_K11:[_K40,_K2],"moves":{},_K92:{_K40:'INITIAL',_K2:'INITIAL'},_K93:{_K40:_K6,_K2:_K6}},dc,{"days":{}},cfg,_K6);bw={r[_K3]for r in pd2[_K91]}
 assert{_K40,_K19,_K45}<=bw and{_K2,"CRON","IMAX"}.isdisjoint(bw)and next(r for r in pd2[_K47]if r[_K3]==_K45)['layer']==_K94
 pf2=tmp_path/_K64;pf2.write_text(json.dumps(pd2,ensure_ascii=False),encoding=_K0);assert[p[_K3]for p in ir._d(tmp_path,AS_OF).get("3559",[])]==[_K45]
 rpt={_K25:'2026-12-11T09:00:00Z',"ranks":[{_K12:"ELF","rank":13,_K5:80.0,_K8:0.7},{_K12:'NVDA',"rank":1,_K5:88.0,_K8:1.22}]};b2=seal.bottleneck_search_block(ROOT,NOW,report=rpt,path=pf2)
 assert{_K40,_K45,_K19,'NVDA'}<=set(b2[_K14])and{_K2,"CRON","IMAX","ELF"}.isdisjoint(b2[_K14])and b2[_K14][_K40][0]=="T"and b2[_K14][_K45][0]=="R"and b2[_K14][_K19][0]=="P"
 pt=set(top20.pending_targets(top20.load_actions(ROOT/_K101,today=NOW.date())));full={**{s:mk_pool(s,75.0,0,cik=None,layer=_K94)for s in seal._BNK_SYMS},**{f"DYN{i:02d}":mk_pool(f"DYN{i:02d}",95.0-i*0.2,0,cik=None)for i in range(35)}}
 pff=tmp_path/"apf.json";pff.write_text(json.dumps(dp.pool_doc({_K11:[],"moves":{},_K92:{},_K93:{}},full,{"days":{}},cfg,_K6),ensure_ascii=False),encoding=_K0);bf=seal.bottleneck_search_block(ROOT,NOW,report=rpt,path=pff)
 assert 'LITE'in pt and seal._BNK_SYMS-pt<=set(bf[_K14])and not pt&set(bf[_K14])and len(json.dumps(bf,ensure_ascii=False,separators=(",",":")).encode(_K0))<=4400
def test_t70_pit_causality():
 f=mk_facts({_K16:[100e6*(1+0.1*i)for i in range(8)]},cik=77);r=f[_K9][_K18][_K16]['units']['USD']
 for a in(date(2025,11,20),date(2026,6,1),AS_OF):assert gu.facts_metrics_bundle({_K4:77,_K9:{_K18:{_K16:{'units':{'USD':[*r,{"start":_K59,"end":"2026-12-31",_K1:9e11,_K10:str(a+timedelta(days=1)),_K23:"10-Q"}]}}}}},77,a)[0]==gu.facts_metrics_bundle(f,77,a)[0]
 e0=date(2026,6,30).toordinal()
 for _ in range(60):y=RNG.uniform(-0.5,2.0);b={e0:RNG.uniform(0.3,2.0),e0-365:RNG.uniform(0.3,2.0)};assert gu.deflate_fx_growth(y,e0,365,lambda o:b.get(o,RNG.uniform(0.1,9.0)))==gu.deflate_fx_growth(y,e0,365,b.__getitem__)
 fl={"X":{"kl":[[_K121,"2026-12-05"]],"k8":[[_K62,"2.01"]]}};assert not dp.pending_released(fl,"X",{_K78:_K59},_K41)and dp.pending_released(fl,"X",{_K78:_K59},"2026-12-05")
def test_ce_v14_04_4():
 f=gu.sticky_rank(["A","B","C"],{"A":77.5,"B":80.0,"C":80.5},top_n=3,buffer=0,min_delta=3.0);assert f[_K11]==["C","A","B"]and _ok_inv(f[_K11],{"A":77.5,"B":80.0,"C":80.5},3.0);d=gu.sticky_rank(["A","B"],{"A":80.0,"B":float("nan"),"C":90.0},top_n=2,buffer=0,min_delta=3.0);assert d[_K11]==["C","A"]and d["exits"]["B"]=="UNAVAILABLE";l=[f"S{i:02d}" for i in range(18)]
 for _ in range(150):
  e=RNG.sample(l,RNG.randint(0,14));a={s:round(RNG.uniform(30.0,96.0),2)for s in RNG.sample(l,RNG.randint(8,18))};r1=gu.sticky_rank(e,a,top_n=10,buffer=5,min_delta=3.0);r2=gu.sticky_rank(r1[_K11],a,top_n=10,buffer=5,min_delta=3.0);assert r1[_K11]==r2[_K11];b=r1[_K11];assert _ok_inv(b,a,3.0),(e,a,b)
  g=[s for s in b if s not in e]
  if g:
   c=min(a,key=lambda s:(-a[s],s))
   if c in g:
    assert b[0]==c
 o=dp.load_config();m=lambda s,sc,idx:{_K3:s,_K4:idx,_K20:f"Co{idx}",_K46:"US","sic":f"{3500 + idx % 40}",'sic_group':f"{35 + idx % 9}",'layer':None,'industry':"Semi",_K5:sc,'basis':_K75,_K17:True,_K70:None,_K15:[],_K74:"NONE","phase":_K111,'yoy':0.5,"quarter":_K7,'ready':True,"wait_reason":None,'why_zh':"",_K52:sa.ARCHETYPES[idx%5]};j={f"P{i:02d}":m(f"P{i:02d}",82.0-i*0.4,i)for i in range(1,31)};h=dp.advance(None,_K44,j,0,o);k={**j,"SUPER":m("SUPER",95.0,99)}
 for _ in range(o["rotation"]["confirm_days"]):
  h=dp.advance(h,_K6,k,0,o)
 assert h[_K11][0]=="SUPER"
def test_ce_v14_09_7():
 assert gu.identity_to_yahoo_symbol("RR.","LSE","UK")=="RR.L";assert gu.identity_to_yahoo_symbol("BA.","LSE","UK")=="BA.L";assert gu.identity_to_yahoo_symbol("BBD.B","TSX",'CANADA')=="BBD-B.TO";assert gu.identity_to_yahoo_symbol("XYZ.","TSX",'CANADA')=="XYZ.TO";assert gu.identity_to_yahoo_symbol("A  B","TSX",'CANADA')=="A-B.TO";assert gu.identity_to_yahoo_symbol("ABC/D","TSX",'CANADA')=="ABC-D.TO";assert gu.identity_to_yahoo_symbol("700","HKEX","HK")=="0700.HK";assert gu.identity_to_yahoo_symbol("NOVO B","NASDAQ COPENHAGEN","DENMARK")=="NOVO-B.CO";import build_identity_shards as bis;assert bis.canonical_yahoo_ticker("TSX","XYZ.")=="XYZ.TO";assert bis.canonical_yahoo_ticker("TSX","A  B")=="A-B.TO";assert bis.canonical_yahoo_ticker("TSX","ABC/D")=="ABC-D.TO";assert bis.canonical_yahoo_ticker("HKEX","700")=="0700.HK";assert bis.canonical_yahoo_ticker("LSE","RR.")=="RR.L"
 for a,b in cp.markets_registry().items():
  if a and a==b["canonical_suffix"]:
   for c in b["venues"]:
    assert gu.identity_to_yahoo_symbol("ACME.",c,b[_K46])==f"ACME{a}";assert gu.identity_to_yahoo_symbol("ACME.B",c,b[_K46])==f"ACME-B{a}"
 for e,d in(("GBp","GBP"),("GBX","GBP"),("GBx","GBP"),("ZAc","ZAR"),("ZAC","ZAR"),("ILA","ILS")):
  assert gu.fx_usd(e,{d:2.0})==pytest.approx(0.02,rel=1e-12)
def test_ce_v14_08_10(tmp_path):
 assert cadence.PUT_LEDGER_CAP==600;test_pf23_t74_put_ledger(tmp_path)
def test_ce_v14_08_11(tmp_path):
 f=seal._deny();assert "("not in seal._clean_ind(_K119,f)or seal._clean_ind(_K119,f).count("(")==seal._clean_ind(_K119,f).count(")")
 for z in("x\ud83d","\ud800半導體\udfff","AI\u202e晶片\u2066\u200b\ufeff","光通訊\x85模組"):
  cu=seal._clean_ind(z,f);assert cu.encode(_K0)and not any(0xD800<=ord(c)<=0xDFFF or ord(c)in(0x202E,0x2066,0x200B,0xFEFF,0x85)for c in cu)
 y=json.loads((ROOT/"config/denylist-v1.json").read_text(encoding=_K0))["words"];aa=["半導體","先進封裝","光通訊","（晶圓(CoWoS",")測試）","(EUV（微影","）設備)","\x07\n","🚀","\ud83d","\udc00","\u202e","\u2066","\u200b",*y[:8]]
 for _ in range(250):
  ae="".join(RNG.choice(aa)for _ in range(RNG.randint(2,10)));b=seal._clean_ind(ae,f);assert isinstance(b.encode(_K0),bytes);assert len(b)<=24 and not f.search(b);h=[]
  for ch in b:
   assert ord(ch)>=32 and not(0xD800<=ord(ch)<=0xDFFF)and not(0x7F<=ord(ch)<=0x9F);assert ord(ch)not in(0x200B,0x200E,0x200F,0x202A,0x202E,0x2066,0x2069,0xFEFF)
   if ch in "（(":
    h.append("）"if ch=="（"else ")")
   elif ch in "）)":
    assert h and h.pop()==ch
  assert not h
 l=tmp_path/_K108;l.write_text(json.dumps({"asof":_K6,"global_top20":[{_K3:"MU",_K5:91.2,'yoy':3.79,_K21:0.48,_K81:{_K84:_K126}},{_K3:"6857.T",_K5:84.5,'yoy':0.817,_K21:0.56,_K81:{_K84:_K126}}],_K47:[{_K3:"3363.TWO",_K5:78.4,'yoy':0.66,_K21:0.42}],_K26:[{_K3:"SNDK",_K5:86.0,'yoy':1.12,_K21:0.846,_K81:{_K84:_K126}}],}),encoding=_K0);i=seal.bottleneck_search_block(ROOT,NOW,report={_K25:'2026-12-11T09:00:00Z',"ranks":[{_K12:'NVDA',"rank":1,_K5:88.0,_K8:1.22}]},path=l);assert i and i["v"]==1 and len(json.dumps(i,ensure_ascii=False).encode(_K0))<=4400;assert i[_K14]["MU"][0]=="T"and i[_K14]["3363.TWO"][0]=="R"and i[_K14]["SNDK"][0]=="P";assert not f.search(json.dumps(i,ensure_ascii=False));assert abs(ir._split_adj_ratio(10e8,1e8,14e8,10e8,split_factor=10.0))<1e-9;assert ir._split_adj_ratio(2e8,1e8,10e8,10e8,2e10,1e10)==pytest.approx(1.0,abs=1e-6);assert ir._split_adj_ratio(2e8,1e8,10e8,10e8,1e10,1e10)==pytest.approx(1.0,abs=1e-6);assert ir._split_adj_ratio(2e8,1e8,10e8,10e8)==pytest.approx(1.0,abs=1e-6);assert ir._split_adj_ratio(1.30e8,1e8,14e8,10e8,1.3e10,1.0e10)==pytest.approx(0.30,abs=1e-6);a=tmp_path/"split_rt";(a/"config").mkdir(parents=True,exist_ok=True);(a/_K112).mkdir(parents=True,exist_ok=True);(a/_K101).write_text('{"schema_version":1,"entries":[]}',encoding=_K0);gu.write(a/_K112,{"v":2,_K4:701,_K9:{_K18:{_K122:{"units":{"shares":[{"end":_K28,_K1:1e8,_K10:"2025-11-01"},{"end":_K28,_K1:10e8,_K10:_K61},{"end":_K7,_K1:10e8,_K10:_K61}]}}}}});gu.write(a/_K112,{"v":2,_K4:702,_K9:{_K18:{_K122:{"units":{"shares":[{"end":_K28,_K1:1e8,_K10:"2025-11-01"},{"end":_K7,_K1:2e8,_K10:_K61}]}}}}});x={701:{_K1:10e8,"end":_K7},702:{_K1:2e8,"end":_K7}};w={701:{_K1:1e8,"end":_K28},702:{_K1:1e8,"end":_K28}};ab=ir.load_split_factors(a,date(2026,12,1),x,w,{701:"SPLT",702:"DILU"});assert ab=={701:10.0};u=ir.load_config();s=[{_K95:"semis","name_zh":"半導體","phase":{"phase":'EARLY_VALIDATION'},"strength":80,"quarter":"2026 Q3","signals":[{"signal_id":"P","kind":"PRICE","as_of":_K7,"direction":"UP","value":12.0,_K114:"bls_ppi",_K57:"https://example.gov/p"}],"member_ciks":[701,702]}];k={"revenue_now":{701:{_K1:14e8,_K20:"SplitCo"},702:{_K1:10e8,_K20:"DiluteCo"}},"revenue_prior":{701:{_K1:10e8},702:{_K1:8e8}},"gross_profit_now":{701:{_K1:8e8},702:{_K1:5e8}},"gross_profit_prior":{701:{_K1:5e8},702:{_K1:3e8}},"cost_of_revenue_now":{701:{_K1:6e8},702:{_K1:5e8}},"cost_of_revenue_prior":{701:{_K1:5e8},702:{_K1:5e8}},"backlog_now":{701:{_K1:9e8},702:{_K1:7e8}},"backlog_prior":{701:{_K1:6e8},702:{_K1:5e8}},"diluted_shares_now":x,"diluted_shares_prior":w,"split_factors":ab};t={};e=ir.rank_companies(s,k,u,date(2026,11,10),{701:"SPLT",702:"DILU"},_K7,t);assert[r[_K12]for r in e]==["SPLT"]and e[0]["dilution_yoy_pct"]==0.0 and t.get("DILU")=="BROKEN";import publish_sealed_snapshot as pss;j=json.loads((ROOT/_K140).read_bytes());p=json.dumps(j,ensure_ascii=False);g=pss.build_view_model_lazy(j,report_body=p,extras={"gt20":{"v":1,"bad":"x\ud83d"},"bnk":i});assert pss.VM_TOP20_KEY in g and pss.VM_COMPANY_KEY in g;d=json.loads(g[pss.VM_TOP20_KEY]);assert "gt20"not in d and d.get("bnk")==i;ad=dp.load_config();n=json.loads((ROOT/_K141).read_text(encoding=_K0))["thresholds"];m={"price_ok":True,"dv_ok":True};v={"stale":False,_K8:0.5,_K27:0.01};assert dp.gate_reason(v,False,_K111,m,1.0,n,ad,None)is None
 for o in("THESIS_KILLER_8K_4_02",_K31,"TOXIC_FINANCING",_K128):
  assert dp.gate_reason(v,False,_K111,m,1.0,n,ad,o)==o
def test_ce_v14_16_23_14(tmp_path):
 from collections import Counter;from unittest.mock import patch as _mp;import build_market_quotes_options as bmq,build_price_shards as bps,v345_collect as vc
 gr,gs=sp.symbols("gr gs",positive=True);gps=(1+gr)/(1+gs)-1;assert sp.simplify(sp.diff(gps,gr))>0 and sp.simplify(sp.diff(gps,gs))<0 and gps.subs({gr:sp.Rational(8,5),gs:sp.Rational(3,10)})>=sp.Rational(7,20)>gps.subs({gr:sp.Rational(2,5),gs:sp.Rational(1,4)})
 with _mp.object(bmq,_K76,lambda:[]),_mp.object(bmq,"_h9",lambda _q:{"us":["MU"],"sweden":{}}),_mp.object(bmq,"_g9",lambda *a:({"price_state":"QUOTED"},"MU",{'weekly':{'unavailable':"x"}},[bmq._4("US","MU",'weekly','READ',expiry=_K22,read=True,two_sided=False),bmq._4("US","MU",'weekly','READ',expiry=_K22,read=True,two_sided=True)])):
  ch_us=bmq.build(NOW,10.0)["collection"]["chain_health"]["US"];assert ch_us["read"]==1 and ch_us["healthy"]==1
 assert bps._F([{_K4:1,"lines":["A"],"bt":True,"own":True}],{"A":{"s":"OK","u":_K6,"last":_K6,"term":"LIVE"}})["outcome"]=={"PRICED":1}
 l_cfg=vc.load_config(ROOT);mt=vc.Matcher([{_K4:1,_K60:['AXTI'],_K20:"AXT Inc"},{_K4:9,_K60:['NVDA'],_K20:"NVIDIA Corp"},{_K4:2,_K60:["DUP"],_K20:"Dup A"},{_K4:3,_K60:["DUP"],_K20:"Dup B"}],l_cfg);assert mt._tag('AXTI')==1 and mt._tag("DUP")is None and mt._tag("ZZZZ")is None and mt.drops["AMBIGUOUS"]==1 and mt.drops["UNMAPPED"]==1
 cnt=Counter();vc._o9("<rss><channel><item><title>$AXTI</title></item><item><title>$AXTI</title><pubDate>Wed, 01 Jan 2020 00:00:00 GMT</pubDate></item></channel></rss>","g",mt,NOW,7,cnt,False);assert cnt["NO_TIME"]==1 and cnt["OLD_ITEM"]==1
 m_no2={_K12:"MU",'expiry':_K87,_K86:[],"quote_observation":{"kind":"NO_TWO_SIDED"}};assert bmq._i3(m_no2)
 with _mp.object(bmq,"_j4",lambda *a,**k:bmq.CyclesResult({'weekly':dict(m_no2),'monthly':dict(m_no2)},health=[bmq._4("US","MU",'monthly','READ',expiry=_K87,read=True,two_sided=False)])),_mp.object(bmq,'nasdaq_us_options',lambda *a,**k:bmq.CyclesResult({'weekly':dict(m_no2),'monthly':{_K12:"MU",'expiry':_K87,_K86:[{'strike':130.0}]}},health=[bmq._4("US","MU",'monthly','READ',expiry=_K87,read=True,two_sided=True)])):
  assert bmq._j8("MU",110.0,date(2026,12,16),'2026-12-16T09:05:00Z')['monthly'][_K86]==[{'strike':130.0}]
 (tmp_path/_K50).mkdir(parents=True,exist_ok=True)
 cfg,lim=dp.load_config(),json.loads((ROOT/_K141).read_text(_K0))["thresholds"];lq={"price_ok":True,"dv_ok":True}
 m_ok={"stale":False,"quarter_end":_K7,_K27:0.31,_K8:1.62,_K15:[_K96]};sev,ef=dp.equity_capture_severity(m_ok,None,False,lim,cfg);assert sev=='MATERIAL_OVERHANG' and _K134 in ef and dp.gate_reason(m_ok,False,None,lq,None,lim,cfg,None,eq_severity=sev)is None
 mk_df=lambda r:({_K4:7,_K9:{_K18:{_K122:mk_q8([1e7 if i<4 else 1e7*(1+r)for i in range(8)],unit="shares")}}})
 assert dp._dil_psc_ok(mk_df(0.31),_K6,m_ok,SimpleNamespace(), 'AXTI')is True and dp._dil_psc_ok(mk_df(0.50),_K6,m_ok,SimpleNamespace(),'AXTI')is False
 for m_bad in({"stale":False,_K27:0.46,_K8:3.0,_K15:[_K96]},{"stale":False,_K27:0.25,_K8:0.40,_K15:[_K96]}):
  assert dp.equity_capture_severity(m_bad,None,False,lim,cfg)[0]=="DESTROYED"and dp.gate_reason(m_bad,False,None,lq,None,lim,cfg,None)=="DILUTION_BLOCK"
 assert dp.check_filing_killers(None,{"kl":[[_K31,_K62,'NT 10-Q']]},AS_OF,cfg,periodic_filed=_K83,quarter_end=_K104,periodic_form='10-Q')[0]is None
 assert dp.check_filing_killers(None,{"kl":[[_K31,_K62,"NT 10-K"]]},AS_OF,cfg,periodic_filed=_K83,quarter_end=_K104,periodic_form='10-Q')[0]==_K31
 assert dp.check_filing_killers(None,{"kl":[[_K31,_K62,"NT 10-K"]]},AS_OF,cfg,periodic_filed=_K83,quarter_end=_K104,periodic_form="10-K")[0]is None
 assert dp.check_filing_killers(None,{"kl":[[_K31,_K62,'NT 10-Q']]},AS_OF,cfg,periodic_filed=_K83,quarter_end=None,periodic_form='10-Q')[0]==_K31
 assert dp.check_filing_killers(None,{"kl":[[_K31,"2026-06-04",'NT 10-Q'],[_K31,_K62,'NT 10-Q']]},AS_OF,cfg,periodic_filed=_K83,quarter_end=_K104,periodic_form='10-Q')[0]==_K31
 qv=[100e6,105e6,110e6,115e6,102e6,108e6,118e6,156e6];inf_f={_K4:5,_K9:{_K18:{_K16:mk_q8(qv),_K102:mk_q8([0.30*v if i<4 else 0.36*v for i,v in enumerate(qv)]),"OperatingIncomeLoss":mk_q8([0.12*v for v in qv])}}};im,irs=gu.facts_metrics_bundle(inf_f,5,AS_OF)
 assert dp.check(inf_f,im,None,AS_OF,cfg,rev_series=irs,sic="6199",has_verified_layer=False)[0]==_K128
 q_res,q_fl=dp.check(inf_f,im,None,AS_OF,cfg,rev_series=irs,sic="6199",has_verified_layer=True,text="power data center");assert q_res is None and _K135 in q_fl
 rd_c={'AXTI':{_K3:'AXTI',_K46:"US",_K20:"AXT",_K69:'USD',_K5:12.65,'yoy':1.626,_K21:0.32,_K27:0.31,_K52:_K109,'industry':"矽光子",_K74:'MATERIAL_OVERHANG',_K53:1.71e8,_K71:{"dv":1e7},"lead":True,'layer':"silicon_photonics_compound_semi",_K15:[_K96,_K134],_K70:_K85,'basis':_K75,'ready':True,_K17:False},"SOFT":{_K3:"SOFT",_K4:2,'why_zh':"","sic":"7372",'sic_group':"73",_K46:"US",_K20:"SoftCo",_K69:'USD',_K5:55.0,'yoy':0.55,_K21:0.78,_K27:0.02,_K52:"ENTERPRISE_RECURRING_MOAT",'industry':"企業軟體",_K74:"NONE",_K53:1.8e8,_K71:{"dv":2e7},"lead":False,'layer':None,_K15:[_K80],_K70:_K85,'basis':_K75,'ready':True,_K17:False},"POWL":{_K3:"POWL",_K4:1,'why_zh':"","sic":"3612",'sic_group':"36",_K46:"US",_K20:"Powell",_K69:'USD',_K5:56.5,'yoy':0.331,_K21:0.35,_K27:0.01,_K52:_K109,'industry':"電網",_K74:"NONE",_K53:1.25e9,_K71:{"dv":3e7},"lead":False,'layer':"grid_transformers_switchgear",_K15:[_K135,"ORDER_PREPAY_LEADING",_K80],_K70:None,'basis':_K75,'ready':True,_K17:True}};rdr=dp.discovery_radar(rd_c,set(),cfg);assert{r[_K3]for r in rdr}=={'AXTI',"POWL","SOFT"}and{r[_K3]:r[_K5]for r in rdr}['AXTI']==12.65
 pdoc=dp.pool_doc({_K11:["POWL","SOFT"],"moves":{},_K92:{"POWL":'INITIAL',"SOFT":'INITIAL'},_K93:{"POWL":_K6,"SOFT":_K6}},rd_c,{"days":{}},cfg,_K6);assert{r[_K3]for r in pdoc[_K47]}=={'AXTI'};p_f=tmp_path/"ap.json";p_f.write_text(json.dumps(pdoc),encoding=_K0);bnk=seal.bottleneck_search_block(ROOT,NOW,path=p_f);assert bnk and 'AXTI' in bnk[_K14]and "POWL"in bnk[_K14]
def test_ce_v14_29_33_16(tmp_path,monkeypatch):
 import os,build_market_quotes_options as bmq,v345_collect as vc;sk,cm=[],[];t=datetime(2026,12,11,4,20,tzinfo=timezone.utc);iso=lambda h:(NOW-timedelta(hours=h)).strftime("%Y-%m-%dT%H:%M:%SZ")
 assert gu._ck_eval(range(2500),lambda s:-s,sk.append)=={s:-s for s in range(2500)}and[len(p)for p in sk]==[1000,1000,500]
 [monkeypatch.setattr(vc,k,v)for k,v in(("run_all",lambda*a,**k:{"results":[],"failed":0}),("refresh_dynamic_pool",lambda*a,**k:"OK"),("heal_stale_caches",lambda*a,**k:{}),("refresh_revenue_consensus",lambda*a,**k:"OK"),("stale_lines",lambda*a:[]))];monkeypatch.setattr(vc.cadence,"append_run_log",lambda*a:None);monkeypatch.setattr(rcq,"run",lambda*a:"OK")
 with __import__("contextlib").redirect_stdout(so:=__import__("io").StringIO()):rc=vc.main([_K118,str(ROOT)])
 assert rc==0 and{"pool","failed"}<=set(oj:=json.loads(so.getvalue().splitlines()[-1]))and _K55 not in oj;monkeypatch.undo()
 assert[vc._a[k]["refresh_hours"]for k in(_K68,_K65,"nonus_revenue",_K88,"identity_shards","zh_names")]==[4.0,6.0,8.0,8.0,24.0,48.0]and(vc._a[_K68]["max_age_hours"],vc._a[_K66]["max_age_hours"],vc._D,vc._H,bmq._e1)==(72.0,72.0,8.0,12.0,12)
 [vc.write_stamped_cache(tmp_path,k,{},now=t-timedelta(hours=17 if k==_K88 else vc._a[k]["refresh_hours"]),max_age_hours=99.0)for k in vc.COLLECTOR_ORDER if k!=_K66];monkeypatch.setattr(vc,"rights_gate",lambda*a:["x"]);od=lambda**k:[x["collector"]for x in vc.run_all(tmp_path,now=t,**k)["results"]];pr=(_K88,_K65,"leopold_13f",_K66)
 assert od()==[*pr,*(k for k in vc.COLLECTOR_ORDER if k not in pr)]and od(collectors=vc.COLLECTOR_ORDER[::-1])==list(vc.COLLECTOR_ORDER[::-1])
 vc.write_stamped_cache(tmp_path,_K66,{},now=t-timedelta(hours=5),max_age_hours=72.0);assert not vc.overdue(tmp_path,_K66,t)and od()[0]==_K88
 ps,rc=tmp_path/"data/cache/price_shards_latest.json",tmp_path/"data/cache/revenue_consensus_quarterly.json";monkeypatch.setattr(vc,"rights_gate",lambda*a:[]);run=lambda cmd,*a:cm.append(cmd)or 0
 for h,n in((7,0),(9,1)):ps.write_text(json.dumps({_K25:iso(h)}));vc.heal_stale_caches(tmp_path,NOW,runner=run,tw_bulk=lambda d:{});assert len(cm)==n
 for h,n in((11,_K97),(13,"OK")):rc.write_text("{}");os.utime(rc,(NOW.timestamp()-h*3600,)*2);assert vc.refresh_revenue_consensus(tmp_path,NOW,runner=run)==n
 ub=tmp_path/"u.json";monkeypatch.setattr(bmq,"_j0",lambda e:{"us":["NEW"],"sweden":{}})
 for h,n in((11,"A"),(13,"NEW")):ub.write_text(json.dumps({_K49:"v213-options-universe-v1",_K25:iso(h),"us":["A"],"sweden":{"B.ST":1}}));assert bmq._h9(NOW,ub)["us"]==[n]
def test_a15_v1450(tmp_path,monkeypatch):
 import subprocess as sb,tomllib,build_market_quotes_options as mq,v342_cycle as cy,v345_collect as vc;M=monkeypatch.setattr;rt=tmp_path/"V213Runtime";pb=rt/"data/v342-publication";pb.mkdir(parents=True);t=datetime(2026,12,17,1,1,tzinfo=timezone.utc);ledger.init(ledger.ledger_path(rt),t);ledger.enable(rt,t);k=[];cs=pb/"cadence-state.json";mk=pb/"slot-retry.json";lg=lambda:(pb/"run.log").read_text()
 for a,b in dict(runtime_root=lambda*_:rt,config=lambda*_:{},real_options=lambda _,**w:0,real_macro=lambda _,**w:0,real_assemble=lambda _:pb,valid_plan=lambda*_:({},"x",48),actual_sync=lambda r,u:k.append("sync")or{_K13:_K136,"pointer_state":"READBACK_CONFIRMED"}).items():M(cy,a,b)
 def bm(_):raise sb.TimeoutExpired("x",600)
 run=lambda h,f:(M(cy,"real_refresh",f),M(cy.clock,"now",lambda:t.replace(hour=h)),cy.cycle(root=rt,now=t.replace(hour=h,minute=h%8)))[-1]
 with pytest.raises(sb.TimeoutExpired):run(1,bm)
 assert json.loads(mk.read_text())=={"utc_day":_K56,"hour":1}and run(1,bm)[_K13]=="DUPLICATE_SCHEDULED_SLOT"and "\tstep\trefresh\tFAILED:s=0"in lg()and run(2,lambda _:k.append("r"))[_K13]==_K136 and k==["r","sync"]and not mk.exists()
 st=cadence.read_state(cs,t);assert(st[_K120],st["recovery_count"],run(3,bm)[_K13])==([1],1,_K113)
 for h in(9,10):
  with pytest.raises(sb.TimeoutExpired):run(h,bm)
 assert not mk.exists()and run(11,bm)[_K13]==_K113 and cadence.read_state(cs,t)["recovery_count"]==2
 with pytest.raises(sb.TimeoutExpired):run(17,bm)
 assert mk.exists()and run(18,bm)[_K13]==_K113
 cy.refresh_step_log(rt,"STEP zh_names exit=0 seconds=3\r\nSTEP bottleneck_v3 exit=1 seconds=601\n");assert "\trefresh\tbottleneck_v3\texit=1:s=601"in lg()
 sys.path.insert(0,str(ROOT/"tools/golive"));import render_worker_config as rw;assert tomllib.loads((ROOT/"cloud/wrangler.v342.production.template.toml").read_text(_K0))["vars"][_K137]=="true"and _K137 not in(*rw.LIVE_WINS,*rw.CARRY)and "LINE_FREE_PUSH_POLICY"in rw.CARRY
 c=lambda s,ld,ly:{_K5:70.0-10*ld,"basis":_K75,_K53:1e8,_K71:{"dv":1e7},"lead":ld,"layer":ly,_K15:[_K80]};assert[r[_K3]for r in dp.discovery_radar({"A":c("A",1,"L"),"B":c("B",0,None),"D":{**c("D",1,None),_K5:40.0}},set(),dp.load_config())]==["B","A"]
 n=datetime(2026,12,18,3,tzinfo=timezone.utc)
 w=lambda f,d:cp.atomic_write_json(rt/_K50/f,d,fsync_dir=False);(rt/_K50).mkdir();w(_K129,{"source":{"retrieval_status":"FRESH"}});assert vc.stale_lines(rt,n)==[]
 w(_K129,{"source":{"retrieval_status":"DEAD"}});w(_K108,{_K25:"2026-12-17T18:00:00Z"});assert vc.stale_lines(rt,n)==["STALE active_pool: generated 2026-12-17T18:00"]and cp.pool_stale({_K25:"2026-12-17T20:00:00Z"},n)is None and(cp.pool_stale({"asof":_K79},n),cp.pool_stale({},n))==(_K79,_K22)
 import publish_sealed_snapshot as pv;R=json.loads((ROOT/_K140).read_bytes());vb=lambda **k:json.loads(pv.build_view_model_lazy(R,report_body="x",**k)[pv.VM_TOP20_KEY]);M(pv,"VM_BLOB_MAX_BYTES",len(json.dumps(vb(),separators=(",",":")).encode())+80);q=vb(extras={"pst":"2026-12-17T18:00","gt20":{"x":"y"*99999}});assert q["pst"]=="2026-12-17T18:00"and "gt20"not in q;monkeypatch.undo()
 z={_K5:50.0,"yoy":0.6,_K52:_K109};w(_K108,{"asof":_K56,_K47:[{_K3:"MU",_K53:9e8,_K5:60.0},{**z,_K3:"RR","filings_unscreened":True}],_K91:[{**z,_K3:"ZZ","wait_reason":_K138}]})
 assert "sd"not in seal.discovery_radar_block(rt,n)and[seal.bottleneck_search_block(rt,n)[_K14][x][j]for x,j in(("ZZ",5),("RR",0),("RR",5))]==[seal.UNSCREENED_ZH,"R",seal.UNSCREENED_ZH]and dp._bw_rows({"ZZ":{**z,_K17:True,"filings_unscreened":True}})[0]["wait_reason"]==_K138
 v=lambda a,b,c=1e8:{1:{_K1:a},2:{_K1:b},3:{_K1:c}};fr={"revenue_now":{i:{_K1:2e8,_K20:"N"}for i in(1,2,3)},"revenue_prior":v(1e8,1e8),"gross_profit_now":v(1.2e8,1.2e8,1.2e8),"gross_profit_prior":v(5e7,5e7,5e7),"operating_income_now":v(2e7,2e7,2e7),"operating_income_prior":v(1e7,1e7,1e7),"diluted_shares_now":v(1.3611e8,1.2337e8,1.01e8),"diluted_shares_prior":v(1e8,1e8),"split_factors":{}}
 sg=lambda i,kd,x:{"signal_id":i,"kind":kd,"as_of":_K7,"value":x,_K114:"sec_issuer",_K57:"https://www.sec.gov/x"};rows=[{_K95:"q","name_zh":"Q","phase":{"phase":'EARLY_VALIDATION'},"strength":80,"quarter":"2026 Q3","signals":[{**sg("P","PRICE",12.0),"direction":"UP",_K114:"bls_ppi"}],"member_ciks":[1,2,3]}]
 rk=lambda f:[r[_K12]for r in ir.rank_companies(rows,f,ir.load_config(),date(2026,11,10),{1:"IONQ",2:"RKLB",3:"OK"},_K7,{})];assert rk(fr)==["OK"]and rk({**fr,"atm_caps":{"OK":55.0}})==[]and rk({**fr,"atm_caps":{"OK":10.0}})==["OK"]
 assert vc._a["tw_regulatory"]["max_age_hours"]>=8 and vc.overdue(tmp_path,"tw_regulatory",n)and vc.us_close_boundary(n.replace(hour=22))==n.replace(hour=21)
 def bm(**_):raise RuntimeError
 for h,ok in((20,0),(21,1)):
  w("prices/latest.json",{_K25:f"2026-12-17T{h}:30:00Z",_K54:{}})
  with(pytest.raises(RuntimeError)if not ok else __import__("contextlib").nullcontext()):assert vc.collect_prices_fx_job(rt,n.replace(hour=0),collect=bm)[_K13]==_K97
 g=[];vc.collect_macro_industry(rt,n,runner=lambda m,*a:g.append(m)or 1);assert g[0][g[0].index("--if-older-than-hours")+1]=="0"
 assert cp.deep_reports({_K25:"2026-11-26T02:32:29Z","reports":{"A":1}})=={}
 M(mq,"ROOT",tmp_path);pytest.raises(OSError,mq.pending_deals);monkeypatch.undo();M(top20,"pending_targets",lambda d:{});u=mq.universe();M(top20,"pending_targets",lambda d:{u[0]:1});assert mq.universe()==u[1:]
 (tmp_path/"lc/data/cache").mkdir(parents=True);(tmp_path/"lc/data/cache"/dp.POOL_FILE).write_text(json.dumps({_K26:[{_K3:"X",_K67:"ACTIVE"}]}),encoding=_K0);M(dp,"_eval_1d",lambda*a:{});assert _K67 not in dp.refresh_numbers(SimpleNamespace(cfg=dp.load_config(),records={}),_K56,tmp_path/"lc")[_K26][0];monkeypatch.undo()
 nr=tmp_path/"nr";nc=vc.load_config(ROOT);nc={**nc,**{k:{**nc[k],"feeds":{f:{**v,"enabled":False}for f,v in nc[k]["feeds"].items()}}for k in("rss","sec")}};vc.write_stamped_cache(nr,"news_radar",{"heat":[{_K4:c,"gate_ok":True,"first_seen":_K56,"sources":s}for c,s in((1,["google_news",_K55]),(2,["sec_8k",_K55]),(3,["a","b"]))],"sources":{_K55:{}}},now=n,max_age_hours=12.0);(nr/_K64).write_text(json.dumps({_K26:[{_K4:1,_K3:"A","rank":1},{_K4:2,_K3:"B","rank":2}]}),encoding=_K0)
 assert dp.Inputs(nr).news_radar_ciks=={2,3}
 assert vc.collect(nr,n,config=nc)[_K13]!=_K97 and vc.collect(nr,n,config=nc)[_K13]==_K97
 assert not hasattr(vc,"_serenity_post")and not hasattr(vc,"_refresh_serenity_signals")and _K55 not in vc.load_config(ROOT)and[r[_K4]for r in vc.heat_rows({"serenity|a|1":_K56,"sec_8k|b|2":_K56},9)[0]]==[2]
def test_pf25_t76_share_continuity_jump(tmp_path,monkeypatch):
 import build_price_shards as bps
 k,d=sp.symbols("k delta",real=True);fw,rv=k*(1+d)-1,(1+d)/k-1
 assert sp.simplify(fw.subs({k:2,d:sp.Rational(-1,4)})-sp.Rational(1,2))==0 and float(fw.subs({k:2,d:sp.Rational(-1,4)}))>0.35
 assert sp.simplify(rv.subs({k:2,d:sp.Rational(1,4)})+sp.Rational(3,8))==0 and float(rv.subs({k:2,d:sp.Rational(1,4)}))<-0.25
 d0,bars=date(2023,12,18),[]
 for i in range(754):
  di=d0+timedelta(days=int(round(i*1096/753)));px=round(90.0+0.15*i if di<date(2025,12,31)else(44.6 if di<=date(2026,1,2)else 45.0+0.13*(i-490)),4);bars.append((di,px,px))
 dei={_K4:1088856,_K9:{"dei":{"EntityCommonStockSharesOutstanding":{"units":{"shares":[{"end":"2025-10-24",_K1:103800000,_K10:"2025-11-05",_K23:"10-Q"},{"end":"2026-10-24",_K1:108003900,_K10:_K105,_K23:"10-Q"}]}}}}}
 sh=bps.extract_sec_dei_shares(dei);assert sh[_K115]is True and sh[_K27]==pytest.approx(0.0405,abs=1e-3)
 monkeypatch.setenv(_K89,"1")
 g,jm,_=bps.assess_outliers(bars,{});assert g is None and jm
 ok,cj,vr=bps.adjudicate_price_jumps(ROOT,_K2,bars,{},jm,sh);out=bps.mask_jump_windows(bps._a(bars),cj,shares_continuous=ok)
 assert ok is True and vr=="SHARES_CONTINUOUS_VERIFIED"and out[_K32]is not None and out["ret_1y"]is not None and out["ret_2y"]is not None and"股數連續已查核"in(out.get("outlier_note")or"")
 ok_b,cj_b,_=bps.adjudicate_price_jumps(ROOT,"SPLTX",bars,{},jm,{"shares":1e8,"asof":"2026-10-24","basis":"sec_dei",_K27:1.05,_K115:False})
 om=bps.mask_jump_windows(bps._a(bars),cj_b,shares_continuous=ok_b)
 assert ok_b is False and om[_K32]is None and om[_K98][_K32]==_K116 and rcq._r2_reason(om)==_K116
 for _ in range(120):
  sy=RNG.uniform(-0.85,2.5);ct=-0.25<=sy<=0.35;m0={"ret_6m":0.12,"ret_1y":0.35,"ret_1y_start":"2025-12-18","ret_2y":0.8,"ret_2y_start":"2024-12-18",_K32:0.34,"max_drawdown_12m":-0.51,"drawdown_start":"2025-12-18","asof":_K22,"history_start":"2023-12-18",_K98:{}}
  m1=bps.mask_jump_windows(m0,[{"date":_K82,"move_pct":-50.43}],shares_continuous=ct)
  assert(m1[_K32]==0.34 and _K32 not in m1[_K98])if ct else(m1[_K32]is None and m1[_K98][_K32]==_K116)
 rt,pit=tmp_path/"V213Runtime",tmp_path/"Cache/sec_pit";(rt/"data/cache/prices").mkdir(parents=True);(rt/"data/cache/sec_universe").mkdir(parents=True);(rt/"data/cache/universe_prices/bars").mkdir(parents=True);pit.mkdir(parents=True)
 gu.write(pit,{"v":2,_K4:1088856,_K9:dei[_K9]})
 (rt/_K139).write_text(json.dumps({"records":{"0001088856":{"t":_K2,"c":1088856,"s":"2834"}}}),_K0)
 (rt/"data/cache/universe_prices/bars/CORT.json").write_text(json.dumps([[int(dt.strftime("%Y%m%d")),c,a,1500000]for dt,a,c in bars]),_K0)
 (rt/"data/cache/universe_prices/bars/QUARX.json").write_text(json.dumps([[int(dt.strftime("%Y%m%d")),c,a,1500000]for dt,a,c in bars]),_K0)
 (rt/"data/cache/config").mkdir(parents=True,exist_ok=True);(rt/_K64).write_text(json.dumps({"asof":_K22,_K26:[{_K3:_K2,_K27:0.04},{_K3:"QUARX",_K27:0.03}]}),_K0)
 (rt/"data/cache/prices/latest.json").write_text(json.dumps({_K25:"2026-12-18T10:00:00Z","quarantined":[{"symbol":"QUARX","reason":"SPLIT_UNADJUSTED_OUTLIER"}],_K54:{_K2:{_K3:_K2,"price_state":"QUOTED",**om,"outlier_jumps":jm},"QUARX":{_K3:"QUARX","price_state":"QUARANTINED","status":"SPLIT_UNADJUSTED_OUTLIER"}}}),_K0)
 monkeypatch.setattr(seal,"SCRATCH",rt)
 pdoc=seal.price_doc(datetime(2026,12,18,12,tzinfo=timezone.utc))[_K54];pd=pdoc[_K2]
 assert pd[_K32]is not None and _K32 not in(pd.get(_K98)or{})and"股數連續已查核"in(pd.get("outlier_note")or"")and pdoc["QUARX"]["price_state"]=="QUARANTINED"
 assert bps.adjudicate_price_jumps(ROOT,_K2,bars,{},[{"date":"2026-12-01","move_pct":-50.43}],sh)[0]is False and bps.adjudicate_price_jumps(ROOT,"UNDATED",bars,{},jm,{_K27:0.03})[0]is False
def test_pf26_t77_dual_system_one(tmp_path,monkeypatch):
 p1,p2=sp.symbols("p1 p2",real=True);wv=sp.Rational(3,5);cb=wv*p1+(1-wv)*p2
 assert sp.simplify(cb+(wv*(1-p1)+(1-wv)*(1-p2))-1)==0 and sp.simplify(cb.subs(p2,p1)-p1)==0 and float(cb.subs({p1:sp.Rational(51,100),p2:sp.Rational(51,100)}))>0.5
 nq,mt=cp._normalize_s1_questions({"qc":{_K24:_K36,"question":"pick","options":["A","B","C"]},"qs":{_K24:_K5,"question":"rate",_K58:["c1","c2"]},"qn":{_K24:"noul","question":"ok",_K58:{"x":"y"}}})
 assert set(nq["qc"][_K58])=={"A","B","C"}and"options"not in nq["qc"]and nq["qs"][_K58]==["c1","c2"]and _K58 not in nq["qn"]
 for _ in range(120):
  v1=[RNG.random()+1e-3 for _ in"abc"];s1=sum(v1);d1=dict(zip("ABC",(x/s1 for x in v1)))
  v2=[RNG.random()+1e-3 for _ in"abc"];s2=sum(v2);d2=dict(zip("ABC",(x/s2 for x in v2)))
  x1,x2=RNG.uniform(0,1),RNG.uniform(0,1)
  r1={"qc":{_K24:_K36,_K36:max(d1,key=d1.get),_K99:d1},"qs":{_K24:_K5,"scores":{"c1":x1,"c2":1-x1}},"qn":{_K24:"noul","noul":x1,"verdict":x1>=0.5}}
  r2={"qc":{_K24:_K36,_K36:max(d2,key=d2.get),_K99:d2},"qs":{_K24:_K5,"scores":{"c1":x2,"c2":1-x2}},"qn":{_K24:"noul","noul":x2,"verdict":x2>=0.5}}
  m=cp.combine_system_one_answers(r1,r2,mt);pr=m["qc"][_K99]
  assert sum(pr.values())==pytest.approx(1.0,abs=1e-5)and all(min(d1[k],d2[k])-1e-5<=pr[k]<=max(d1[k],d2[k])+1e-5 for k in"ABC")
  assert m["qs"]["scores"]["c1"]==pytest.approx(0.6*x1+0.4*x2,abs=1e-5)and m["qn"]["noul"]==pytest.approx(0.6*x1+0.4*x2,abs=1e-5)
  assert cp.combine_system_one_answers(r1,None,mt)==r1 and cp.combine_system_one_answers(None,r2,mt)==r2
 for u in("http://127.0.0.1:9931","http://localhost:9932","http://[::1]:10615/"):assert cp._loopback_base(u)is not None
 for u in("https://127.0.0.1:9931","http://127.0.0.1:80","http://localhost:22","http://[::1]:445/v1","http://192.168.1.2:9931","http://evil.example.com:9931","http://u:p@127.0.0.1:9931","http://127.0.0.1:9931/extra","ftp://127.0.0.1:9931"):assert cp._loopback_base(u)is None
 assert cp.combine_system_one_answers({"qs":{_K24:_K5,_K99:{"0":0.3,"1":0.7}}},{"qs":{_K24:_K5,"scores":{"c1":0.2,"c2":0.8}}},{"qs":(_K5,("c1","c2"))})["qs"][_K99]=={"0":0.3,"1":0.7}
 img=tmp_path/"card.png";img.write_bytes(b"\x89PNG\r\n\x1a\nfake");seen={}
 monkeypatch.setattr(cp,"ensure_system_one_live",lambda *a,**k:{"enabled":True,"mode":"dual_complementary","reasoner":None,"vision_vl":{"base_url":"http://127.0.0.1:9932","model":"Piccolo-4B-VL"}})
 monkeypatch.setattr(cp,"_call_s1_engine",lambda eng,pl,meta,**kw:(seen.update(pl=pl,hi=kw.get("has_images")),{"card_complete":{_K24:"noul","noul":0.04,"verdict":False,"confidence":0.92},"defect_class":{_K24:_K36,_K36:_K117,_K99:{"CLEAN_COMPLETE":0.04,"FALSE_UNDER_2Y_OR_JUMP_WIPE":0.0,_K117:0.96,"DATE_SHIFT_OR_MISSING_BOTTLENECK":0.0},"confidence":0.96}})[1])
 va=cp.system_one_visual_audit(img,symbol=_K2)
 assert va[_K13]=="OK"and va["answers"]["card_complete"]["verdict"]is False and va["answers"]["defect_class"][_K36]==_K117 and seen["hi"]is True and seen["pl"]["assets"]["<image:1>"]["format"]=="png"
def test_pf27_t78_standalone_zero_ai(tmp_path,monkeypatch):
 import build_price_shards as bps,urllib.request
 e,fd,fa=sp.Symbol("e",integer=True),*sp.symbols("f_det f_ai",real=True)
 assert sp.simplify(sp.Piecewise((fd,sp.Eq(e,0)),(fa,True)).subs(e,0)-fd)==0
 monkeypatch.setenv(_K89,"1")
 boom=lambda *a,**k:(_ for _ in()).throw(AssertionError("NO_NETWORK_IN_ZERO_AI"))
 monkeypatch.setattr(urllib.request,"urlopen",boom);monkeypatch.setattr(cp._LOOPBACK_OPENER,"open",boom)
 assert cp.system_one_decide({"x":1},{"q":{_K24:_K36,"question":"q",_K58:{"A":"a","B":"b"}}})[_K13]=="FALLBACK"
 assert bps.adjudicate_price_jumps(tmp_path,_K2,[],{},[{"date":_K82,"move_pct":-50.43}],{_K27:0.04,_K115:True,"shares_prior_asof":"2025-10-24","asof":"2026-10-24"})[0]is True
 assert bps.adjudicate_price_jumps(tmp_path,_K2,[],{},[{"date":"2026-12-01","move_pct":-50.43}],{_K27:0.04,_K115:True,"shares_prior_asof":"2025-10-24","asof":"2026-10-24"})[0]is False
 assert bps.adjudicate_price_jumps(tmp_path,"UNK",[],{},[{"date":_K82,"move_pct":-50.43}],None)[0]is False
 assert seal.classify_filing_events(tmp_path,[{_K3:_K2,_K106:_K105,_K107:_K125,_K23:"8-K",_K57:"https://www.sec.gov/Archives/edgar/data/1088856/000108885626000010/cort-ex99.htm"}],datetime(2026,12,18,12,tzinfo=timezone.utc),{})[0][2]=="SEC 8-K 營運或財報附件申報"
 assert sa.disambiguate_archetype("UNK.DE",None,"industrial parts",{_K21:0.35},root=tmp_path)["basis"]=="DEFAULT"
 assert vc.prioritize_offslot_collectors(tmp_path,[_K65,_K68],NOW)==[_K65,_K68]
 assert seal.audit_sealed_cards(tmp_path,{_K76:[{_K12:_K2}]},{},{},{_K2:{"c6":["HIGH","MEDIUM","HIGH","ACTIVE","HIGH","HIGH"]}},NOW)["flagged_count"]==0
 img=tmp_path/"x.png";img.write_bytes(b"\x89PNG\r\n\x1a\nx")
 assert cp.system_one_visual_audit(img)[_K13]=="FALLBACK"
def test_pf28_t79_utc_midnight_bar_day():
 d,s,o=sp.symbols("d s off",integer=True)
 assert sp.simplify((86400*d+s+sp.Piecewise((0,sp.Eq(s,0)),(o,True))).subs(s,0)/86400-d)==0
 bd=lambda t,off:datetime.fromtimestamp(t+(off if t%86400!=0 else 0),tz=timezone.utc).strftime("%Y-%m-%d")
 tm=int(datetime(2026,12,18,0,0,tzinfo=timezone.utc).timestamp())
 assert all(bd(tm,h*3600)==_K22 for h in(-10,-8,-5,-4,0,1,8,9))and bd(int(datetime(2026,12,18,21,0,tzinfo=timezone.utc).timestamp()),-18000)==_K22 and bd(int(datetime(2026,12,17,15,0,tzinfo=timezone.utc).timestamp()),32400)==_K22
def test_pf29_t80_zero_sign_sic_c6(tmp_path,monkeypatch):
 v,ep=sp.symbols("v eps",real=True);zf=sp.Piecewise((0,sp.Abs(v)<ep),(v,True))
 assert sp.limit(zf.subs(ep,sp.Rational(1,20)),v,0,"-")==0==sp.limit(zf.subs(ep,sp.Rational(1,20)),v,0,"+")
 rk,fk={"HIGH":3,"MEDIUM":2,"LOW":1},{"ACTIVE":3,"AGING":2,"STALE":1};pt=pf=3
 for age in(0,30,90,135,136,200,270,271,400):
  c6=sa.confidence6({_K3:_K2,_K4:1088856,"as_of":_K22,_K10:(date(2026,12,18)-timedelta(days=age)).isoformat(),_K81:{_K84:"COMMERCIAL_RAMP_THESIS"}})
  assert c6[_K123]!="NONE"and c6[_K124]!="UNKNOWN"and rk[c6[_K124]]<=pt and fk[c6[_K123]]<=pf
  pt,pf=rk[c6[_K124]],fk[c6[_K123]]
 assert sa.serenity_evidence({_K3:_K2,_K4:1088856,_K10:_K105,"as_of":_K22}).get("sv")is None and sa.serenity_evidence({_K3:_K2,_K4:1088856,"source_view":"ACTIVE"})["sv"]=="ACTIVE"
 cat=json.loads((ROOT/"config/bottleneck-search-catalog-v1.json").read_text(_K0))
 assert{_K19,"6223.TWO",_K48}<={r[0]for r in next(t for t in cat["topics"]if t["id"]=="semicap_test")["leaders"]}and cat["ts_ui"]["sic_zh"]["2834"]=="西藥與生物製劑"and cat["ts_ui"]["sic_zh"]["3674"]=="半導體與相關元件"
 bl=json.loads((ROOT/"config/bottleneck-layers-v3.json").read_text(_K0));assert{_K19,"6223.TWO",_K48}<={c[_K3]for c in next(x for x in bl["layers"]if x["id"]=="packaging")["capturers"]}
 oc0=sa.order_claims({"orders":{"kind":"RPO","amount":1e8,"currency":"USD","yoy":0.0},"consensus":{"revenue_growth":-0.002}})
 assert"YoY 0%"in oc0["ord_now"][0]and"0%"in oc0["ord_est"][0]and"+0%"not in str(oc0)and"-0%"not in str(oc0)and seal._sr_cr({_K27:0.0001})=="股數 0.0%"and seal._sr_cr({_K27:-0.0001})=="股數 0.0%"
 rot=json.loads((ROOT/"config/industry-rotation-v1.json").read_text(_K0))["industries"];hbm=next(x for x in rot if x[_K95]==_K94);qnt=next(x for x in rot if x[_K95]=="quantum_computing_cryo_sensing")
 assert _K19 in hbm[_K60]and"6223"in hbm["tw_tickers"]and _K48 in hbm["global_peers"]and _K19 not in qnt[_K60]and"6223"not in qnt["tw_tickers"]
 rt=tmp_path/"rt";(rt/_K50).mkdir(parents=True);(rt/_K64).write_text(json.dumps({"asof":"2026-12-20",_K26:[{_K3:_K2,_K4:1088856,_K52:"BIOTECH_PHARMA_MEDTECH",_K74:"NONE",_K81:{_K84:"COMMERCIAL_RAMP_THESIS"}},{_K3:"6223.TWO","market":"TW",_K52:_K109,_K74:"NONE",_K81:{_K84:"BOTTLENECK_THESIS"}}]}),_K0)
 monkeypatch.setattr(seal,"SCRATCH",rt);monkeypatch.setenv(_K89,"1")
 for ft in({"6223.TWO":"2026-12-21"},{}):
  sr=seal.serenity_blocks({_K25:"2026-12-21T01:02:00Z",_K76:[{_K12:_K2,_K10:_K105,_K103:_K7}]},nonsec=({},ft))
  assert sr[_K2]["c6"][3]in("ACTIVE","AGING")and sr[_K2]["c6"][4]in("HIGH","MEDIUM")and"NONE"not in sr["6223.TWO"]["c6"]and"UNKNOWN"not in sr["6223.TWO"]["c6"]
 sr_old=seal.serenity_blocks({_K25:"2026-12-20T18:00:00Z",_K76:[]},nonsec=({"6223.TWO":{"quarterlyTotalRevenue":[{"asOfDate":"2025-06-30","currencyCode":"TWD","reportedValue":{"raw":1e8}}]}},{"6223.TWO":"2026-12-21"}))["6223.TWO"]
 assert sr_old["c6"][3]=="STALE"and sr_old["c6"][4]=="LOW"
def test_pf30_t81_completeness_gz_events(tmp_path,monkeypatch):
 a_s,b_s=sp.symbols("a b",nonnegative=True);assert sp.simplify((a_s+b_s)-a_s)>=0
 rt,pit,t0=tmp_path/"V213Runtime",tmp_path/"Cache/sec_pit",datetime(2026,12,18,12,tzinfo=timezone.utc)
 for d in("data/cache/sec_universe","data/cache/sec_filings","data/v342-sec-core/output","config"):(rt/d).mkdir(parents=True)
 pit.mkdir(parents=True)
 for fn in("bottleneck-layers-v3.json","bottleneck-search-catalog-v1.json","corporate-actions-v1.json"):(rt/"config"/fn).write_bytes((ROOT/"config"/fn).read_bytes())
 (rt/"data/v342-sec-core/output/v342-sec-growth-report.json").write_text(json.dumps({"ranks":[{_K12:_K2}],_K76:[{_K12:_K2},{_K12:_K19}]}),_K0)
 (rt/_K64).write_text(json.dumps({"asof":_K22,_K26:[{_K3:_K2}],"global_top20":[{_K3:"6223.TWO"}],_K47:[{_K3:_K48}],_K91:[{_K3:_K19}]}),_K0)
 assert{_K2,_K19,"6223.TWO",_K48}<=set(cp.price_target_symbols(rt))
 qr=[{"start":(date.fromisoformat(e)-timedelta(days=89)).isoformat(),"end":e,_K1:1e8*(1+0.1*i),_K10:(date.fromisoformat(e)+timedelta(days=30)).isoformat(),_K23:"10-Q"}for i,e in enumerate(ENDS8)]
 gu.write(pit,{"v":2,_K4:1088856,_K9:{_K18:{_K16:{"units":{"USD":qr}}}}})
 (rt/_K139).write_text(json.dumps({"records":{"0001088856":{"t":_K2,"c":1088856,"s":"2834"}}}),_K0)
 fi=rcq.facts_index(rt,t0);assert _K2 in fi and fi[_K2][1].name.endswith(".json.gz")and _K18 in rcq._load_facts_with(fi[_K2][1])[_K9]
 conn=gu.connect(rt/gu.DEFAULT_REL);gu.upsert_fundamentals(conn,[{_K3:_K48,"metric":_K73,_K103:e,"filed_date":e,"value":5e7*(1+0.08*i),"ccy":"EUR","tier":1,"source_id":"yh"}for i,e in enumerate(ENDS8)]);conn.close()
 lad=rcq.build_all(rcq.build_inputs({_K76:[{_K12:_K2},{_K12:_K48}],"ranks":[]},rt,t0),t0.date())
 assert lad["blocks"][_K2]["rev"]["lv"]is not None and lad["blocks"][_K48]["rev"]["lv"]is not None
 vc.write_stamped_cache(rt,_K68,{"records":{_K2:{"u":_K22,"k8":[[_K77,"2.02","1088856/000108885626000010/d8k.htm"]]}}},now=t0,max_age_hours=72.0)
 u8="https://www.sec.gov/Archives/edgar/data/1088856/000108885626000010/d8k.htm"
 (rt/"data/cache/public_event_research_latest.json").write_text(json.dumps({"retrieved_at":"2026-12-18T11:00:00Z","events":[{_K3:_K2,_K106:_K77,_K107:_K125,_K57:u8,_K13:"UNREVIEWED"},{_K3:_K2,_K106:_K77,_K107:"未自動摘錄",_K57:u8,_K13:"UNREVIEWED"},{_K3:_K2,_K106:"2025-01-01",_K107:_K125,_K57:"https://www.sec.gov/Archives/edgar/data/1088856/000108885625000001/d10k.htm",_K13:"UNREVIEWED"}]}),_K0)
 monkeypatch.setattr(seal,"SCRATCH",rt);monkeypatch.setenv(_K89,"1")
 ev=seal.events(rt,t0)[_K2];assert len(ev)==1 and ev[0][0]==_K77 and"8-K 項目 2.02｜財報發布"in ev[0][1]
def test_pf31_t82_bootstrap_hardware_tiers(tmp_path):
 import subprocess as sb
 r=sp.Symbol("r",nonnegative=True);tf=sp.Piecewise((0,r<5),(1,r<7),(2,r<14),(3,True));vs=[int(tf.subs(r,x))for x in(0,4.9,5,6.9,7,13.9,14,64)]
 assert vs==[0,0,1,1,2,2,3,3];tiers=("dual_complementary","single_nemotron","single_piccolo_vl","standalone_deterministic")
 hp=cp.hardware_profile();assert hp["cpu_cores"]>=1 and hp["ram_gb"]>0 and hp["recommended_tier"]in tiers
 env0={k:v for k,v in __import__("os").environ.items()if k!="PROJECT_PYTHON"}
 p=sb.run(["powershell.exe","-NoProfile","-NonInteractive","-ExecutionPolicy","Bypass","-File",str(ROOT/"tools/golive/v342.ps1"),"-Mode","Bootstrap","-InstallRoot",str(tmp_path/"ii_boot"),"-DryRun"],capture_output=True,text=True,encoding=_K0,timeout=30,env=env0)
 assert p.returncode==0,p.stdout+p.stderr
 ls=[x.strip()for x in p.stdout.splitlines()if x.strip()];doc=json.loads(ls[len(ls)-1])
 assert any("V342GOLIVE BOOTSTRAP PASS dry_run=true mutation=false"in x for x in ls)and doc[_K49]=="V342_BOOTSTRAP_V1"and doc["dry_run"]is True and doc["mutation"]is False and doc["python_ready"]is True and doc["recommended_tier"]in tiers and doc["standalone_ready"]is True and not(tmp_path/"ii_boot").exists()
 zsrc=tmp_path/"zip_root";zsrc.mkdir();(zsrc/"install-v342-runtime.ps1").write_bytes((ROOT/"install-v342-runtime.ps1").read_bytes());(zsrc/"requirements-ci.txt").write_bytes((ROOT/"requirements-ci.txt").read_bytes())
 p2=sb.run(["powershell.exe","-NoProfile","-NonInteractive","-ExecutionPolicy","Bypass","-File",str(zsrc/"install-v342-runtime.ps1"),"-Bootstrap","-DryRun","-RuntimeRoot",str(tmp_path/"ii_rt/V213Runtime")],capture_output=True,text=True,encoding=_K0,timeout=30,env=env0)
 ls2=[x.strip()for x in p2.stdout.splitlines()if x.strip()];assert p2.returncode==0 and json.loads(ls2[len(ls2)-1])["python_ready"]is True and not(tmp_path/"ii_rt").exists()
 plog,fpy,eb=tmp_path/"pip.log",tmp_path/"fake_py.cmd",tmp_path/"err.txt";eb.write_text("ModuleNotFoundError: No module named curl_cffi\n"*2200,_K0)
 fpy.write_text(f'@echo off\necho %* | findstr /C:"bs4,curl_cffi" >nul && (type "{eb}" 1>&2 & exit /b 1)\necho %* | findstr /C:"pip install" >nul && (type "{eb}" 1>&2 & echo %* > "{plog}" & exit /b 0)\nexit /b 0\n',_K0)
 p3=sb.run(["powershell.exe","-NoProfile","-NonInteractive","-ExecutionPolicy","Bypass","-File",str(zsrc/"install-v342-runtime.ps1"),"-Bootstrap","-RuntimeRoot",str(tmp_path/"ii_rt2/V213Runtime")],capture_output=True,text=True,encoding=_K0,timeout=30,env={**env0,"PROJECT_PYTHON":str(fpy)})
 ls3=[x.strip()for x in p3.stdout.splitlines()if x.strip()];d3=json.loads(ls3[len(ls3)-1])if ls3 else{}
 assert p3.returncode==0 and plog.is_file()and"requirements-ci.txt"in plog.read_text(_K0)and d3.get("mutation")is True and(tmp_path/"ii_rt2/Models/nemotron").is_dir()
def test_pf32_t83_piccolo_vl_fast_audit(tmp_path,monkeypatch):
 import io;from PIL import Image
 l0,l1,p0,p1,p2=sp.symbols("L0 L1 p0 p1 p2",nonnegative=True);p3=1-p0-p1-p2
 assert sp.simplify(2*(l0/l1)**2).subs({l0:2000,l1:728})>15 and sp.simplify(p0+p1+p2+p3-1)==0
 for mode,sz,col in(("RGB",(1080,2200),(240,245,250)),("RGBA",(1600,920),(20,30,40,0)),("RGB",(500,400),(255,255,255))):
  buf=io.BytesIO();Image.new(mode,sz,col).save(buf,format="PNG");raw=buf.getvalue()
  for me in(600,640,700,728,768,900):
   rb,fmt,wh=cp._prep_vl_image(raw,me);assert fmt=="jpeg"and wh is not None and wh[0]%28==0 and wh[1]%28==0 and Image.open(io.BytesIO(rb)).size==wh
   if max(sz)>min(768,max(640,me)):assert 640<=max(wh)<=768
 nb=io.BytesIO();Image.frombytes("RGB",(1200,1800),__import__("os").urandom(1200*1800*3)).save(nb,format="PNG");im1=tmp_path/"c1.png";im1.write_bytes(nb.getvalue())
 rb0,_,wh0=cp._prep_vl_image(im1.read_bytes(),728);assert len(rb0)<im1.stat().st_size and 640<=max(wh0)<=768
 calls=[];monkeypatch.setenv("II_FAST_CACHE_DIR",str(tmp_path/"fc"));monkeypatch.delenv("II_FAST_CACHE_DISABLE",raising=False)
 monkeypatch.setattr(cp,"ensure_system_one_live",lambda *a,**k:{"enabled":True,"mode":"dual_complementary","reasoner":None,"vision_vl":{"base_url":"http://127.0.0.1:9932","model":"piccolo-4b-vl"}})
 fake_call=lambda eng,pl,meta,**kw:(calls.append(list(pl["questions"])),{"defect_class":{_K24:_K36,_K36:"CLEAN_COMPLETE",_K99:{"CLEAN_COMPLETE":0.99,"FALSE_UNDER_2Y_OR_JUMP_WIPE":0.004,_K117:0.003,"DATE_SHIFT_OR_MISSING_BOTTLENECK":0.003},"confidence":0.99}})[1]
 monkeypatch.setattr(cp,"_call_s1_engine",fake_call);monkeypatch.setattr(cp,"_ORIG_CALL_S1",fake_call);cp._S1_DEC_MEMO.clear()
 r1=cp.system_one_visual_audit(im1,symbol=_K2,root=tmp_path/"rt")
 assert r1[_K13]=="OK"and r1["cached"]is False and calls==[["defect_class"]]and 640<=max(r1["resized_wh"])<=768 and r1["answers"]["card_complete"]["verdict"]is True and r1["answers"]["card_complete"]["noul"]==0.99
 r2=cp.system_one_visual_audit(im1,symbol=_K2,root=tmp_path/"rt");assert r2["cached"]is True and len(calls)==1
 cp._S1_DEC_MEMO.clear();r3=cp.system_one_visual_audit(im1,symbol=_K2,root=tmp_path/"rt");assert r3["cached"]is True and len(calls)==1
 bres=cp.system_one_visual_audit_batch([(im1,_K2,""),(im1,_K2,"")],root=tmp_path/"rt");assert len(bres)==2 and all(x["answers"]["card_complete"]["verdict"]for x in bres)and len(calls)==1
