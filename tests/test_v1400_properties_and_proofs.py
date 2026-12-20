"""v15.0.0 SymPy proofs (Theorems 49..75), counterexample regressions (CE-V14-01..43) and property families PF-1..24."""
from __future__ import annotations
import itertools,json,math,random,sys
from datetime import date,datetime,timedelta,timezone
from pathlib import Path
from types import SimpleNamespace
import pytest,sympy as sp
from tests.conftest import ENDS8,mk_facts,mk_pool,mk_q8
import bottleneck_top20_v3 as top20,build_market_quotes_options as bmq,core_primitives as cp,dynamic_pool as dp,global_universe as gu,industry_rotation as ir,public_options_provider_gate as popg,revenue_consensus_quarterly as rcq,serenity_archetypes as sa,v342_cadence as cadence,v342_put_ledger as ledger,v342_sec_seal as seal,v345_collect as vc
ROOT=Path(__file__).resolve().parents[1];RNG=random.Random(20261216);AS_OF=date(2026,12,11);NOW=datetime(2026,12,11,9,5,tzinfo=timezone.utc)
PROPERTY_FAMILIES={"PF-1":"pr:test_t57_8 pr:test_t70_pit_causality si:test_ce133_83 si:test_ce142_93 si:test_ce108_59 si:test_ce1_2 si:test_ce136_87 si:test_ce144_94","PF-2":"pr:test_ce_v14_07_6 si:test_ce73_34 ts:PF-2 pr:test_ce_v14_09_7 si:test_p_1 si:test_ce116_74","PF-3":"pr:test_ce_v14_06_0 pr:test_ce_v14_01_1 pr:test_ce_v14_02_2 pr:test_ce_v14_03_3 ts:PF-3 si:test_t29_69 si:test_t30_70 si:test_t35_85 si:test_ce128_78 si:test_ce129_79 si:test_ce140_91","PF-4":"pr:test_ce_v14_05_5 pr:test_pf19_t68_dedupe_listings si:test_ce139_90 si:test_ce145_95 si:test_p_0 si:test_ce132_82 si:test_ce138_89","PF-5":"pr:test_pf15_t63_sticky_rank pr:test_ce_v14_04_4 si:test_ce121_75","PF-6":"pr:test_pf18_t65_split_dilution pr:test_ce_v14_08_11 si:test_ce125_76","PF-7":"pr:test_pf14_t62_backed_inventory pr:test_pf17_t69_synthetic_gm si:test_p_99 ts:PF-7 pr:test_ce_v14_08_11 pr:test_ce_v14_16_23_14 si:test_t15_23 si:test_ce135_86 si:test_ce148_97","PF-8":"pr:test_pf21_t71_options pr:test_ce_v14_11_13 si:test_t32_72 si:test_ce64_29 ts:PF-8 pr:test_ce_v14_08_11 pr:test_ce_v14_16_23_14 si:test_t1_60","PF-9":"pr:test_pf23_t74_put_ledger pr:test_pf22_t72_t74_cadence si:test_ce39_16 ts:PF-9 pr:test_ce_v14_08_10 pr:test_ce_v14_08_11 pr:test_ce_v14_11_13 pr:test_ce_v14_24_27_15 si:test_ce58_22 si:test_ce115_73 si:test_ce139_90","PF-10":"pr:test_t58_9 pr:test_p_12 si:test_ce135_86 pr:test_ce_v14_24_27_15 si:test_ce134_84 si:test_ce141_92 si:test_p_98","PF-11":"pr:test_pf16_t67_pending_targets pr:test_v1500_r1_adversarial_regressions pr:test_ce_v14_24_27_15 si:test_ce101_68 ts:PF-11 pr:test_ce_v14_09_7 pr:test_ce_v14_08_11 pr:test_ce_v14_11_13 pr:test_ce_v14_16_23_14 si:test_ce39_16 si:test_ce45_17 si:test_ce146_96","PF-12":"pr:test_p_12 si:test_ce142_93 ts:PF-12 pr:test_ce_v14_16_23_14 pr:test_ce_v14_24_27_15 si:test_ce32_15","PF-13":"pr:test_pf13_t61_windfall_psc pr:test_t64_mirage_clamp pr:test_ce_v14_01_1 pr:test_ce_v14_02_2 ts:PF-13","PF-14":"pr:test_pf14_t62_backed_inventory","PF-15":"pr:test_pf15_t63_sticky_rank pr:test_ce_v14_04_4","PF-16":"pr:test_pf16_t67_pending_targets pr:test_ce_v14_24_27_15 ts:PF-16","PF-17":"pr:test_pf17_t69_synthetic_gm pr:test_ce_v14_03_3 ts:PF-17","PF-18":"pr:test_pf18_t65_split_dilution pr:test_v1500_r1_adversarial_regressions","PF-19":"pr:test_pf19_t68_dedupe_listings pr:test_ce_v14_05_5","PF-20":"pr:test_pf20_t66_ttm_daily","PF-21":"pr:test_pf21_t71_options ts:PF-21","PF-22":"pr:test_pf22_t72_t74_cadence pr:test_v1452_stale_pool_runs_before_collectors pr:test_t73_preclaim_gate pr:test_a15_v1450 pr:test_ce_v14_29_33_16","PF-23":"pr:test_pf23_t74_put_ledger ts:PF-23 pr:test_ce_v14_08_10","PF-24":"pr:test_pf24_t75_retired_residue"}
def test_ce_v14_06_0():
 O,C,L,R,k,q=sp.symbols("O C L R k q",positive=True);c=O-(C+sp.Piecewise((0,q<=sp.Rational(1,20)),((q-sp.Rational(1,20))*R,True)));assert sp.simplify(sp.limit(c,q,sp.Rational(1,20),"-")-sp.limit(c,q,sp.Rational(1,20),"+"))==0;assert sp.simplify(sp.diff(O-C,L))==0 and sp.simplify(sp.diff(O-(C+L-sp.Rational(1,20)*R),L))==-1;assert sp.simplify(sp.diff(O-(C+L-sp.Rational(1,20)*R),R))==sp.Rational(1,20);e=c.subs({O:k*O,C:k*C,R:k*R});assert sp.simplify(e-k*c)==0
 for _ in range(80):
  a=RNG.uniform(20e6,500e6);f=RNG.uniform(-0.1,0.35)*a;g=RNG.uniform(0.01,0.15)*a;b=0.05*a;mk=lambda fl_q,scale=1.0:dp._v5_extra_metrics({'cik':1,'facts':{'us-gaap':{'Revenues':mk_q8([scale*a]*8),"NetCashProvidedByUsedInOperatingActivities":mk_q8([scale*f]*8),"PaymentsToAcquirePropertyPlantAndEquipment":mk_q8([scale*g]*8),"FinanceLeasePrincipalPayments":mk_q8([scale*fl_q]*8),}}},{"quarter_end":'2026-09-30','revenue_ttm':4.0*scale*a},'2026-12-11',{'2026-09-30':{"unit":'USD','val':scale*a}},);lo,hi=mk(b*0.9999),mk(b*1.0001);assert abs(lo['fcf_ttm']-hi['fcf_ttm'])<=4.0*b*0.0003+1.0;d=RNG.uniform(0.0,0.25)*a;sc=RNG.uniform(0.5,5.0);assert mk(d,sc)['fcf_ttm']==pytest.approx(sc*mk(d,1.0)['fcf_ttm'],rel=1e-9)
def test_ce_v14_01_1():
 cr,er,iw=sp.symbols("cr er iw",real=True);e=sp.Piecewise((0,cr<=sp.Rational(1,2)),((cr-sp.Rational(1,2))*2,cr<1),(1,True));f=sp.Piecewise((1,er<=sp.Rational(6,100)),(1-(er-sp.Rational(6,100))/sp.Rational(6,100),er<sp.Rational(12,100)),(0,True))
 for g,j,d in((cr,(sp.Rational(1,2),sp.Integer(1)),e),(er,(sp.Rational(6,100),sp.Rational(12,100)),f)):
  for pt in j:
   assert sp.simplify(sp.limit(d,g,pt,"-")-sp.limit(d,g,pt,"+"))==0
 assert sp.simplify(sp.diff(1-(er-sp.Rational(6,100))/sp.Rational(6,100),er))<0;a={'revenue_yoy':0.45,'revenue_yoy_prev':0.35,'revenue_ttm':100.0,"ebit_ttm":5.0,"ni_ttm":35.0,"net_income":35.0,"cfo":30.0,"cfo_ttm":30.0,"total_assets":200.0,'fcf_ttm':28.0,"fcf_margin":0.28,"sbc_to_revenue":0.08};h=sa.precision_score_v5("T",'3674',"",{**a,"cash":99.99})['score'];i=sa.precision_score_v5("T",'3674',"",{**a,"cash":100.01})['score'];assert abs(h-i)<0.05;b=sa.precision_score_v5("T",'3674',"",{**a,"cash":400.0});assert 'NON_OPERATING_INTEREST_WINDFALL' in b['flags']and "SBC_MASKED_FCF"in b['flags'];c=sa.precision_score_v5("T",'3674',"",{**a,"cash":400.0,'fcf_ttm':-1.0,"fcf_margin":-0.01});assert 'NON_OPERATING_INTEREST_WINDFALL' in c['flags']
 for _ in range(60):
  eb=RNG.uniform(-10.0,20.0);s1=sa.precision_score_v5("T",'3674',"",{**a,"cash":300.0,"ebit_ttm":eb})['score'];s2=sa.precision_score_v5("T",'3674',"",{**a,"cash":300.0,"ebit_ttm":eb+1.5})['score'];assert s2+1e-9>=s1
def test_ce_v14_02_2():
 u,g,w,fl=sp.symbols("u g w fl",positive=True);d=sp.Piecewise((1,u<=sp.Rational(5,4)),((sp.Rational(8,5)-u)/sp.Rational(7,20),u<sp.Rational(8,5)),(0,True));gt=d*(sp.sqrt(u)-1)+(1-d)*g
 for pt in(sp.Rational(5,4),sp.Rational(8,5)):
  assert sp.simplify(sp.limit(gt,u,pt,"-")-sp.limit(gt,u,pt,"+"))==0
 b=1-(1-fl)*sp.Piecewise((0,w<=0),(w,w<1),(1,True));assert sp.simplify(sp.limit(b,w,1,"-")-sp.limit(b,w,1,"+"))==0
 for e in(125.0,160.0):
  k,_,_=sa.organic_growth_haircut({'revenue_yoy':e/60.0-1.0,'revenue_ttm':e-1e-3,'revenue_ttm_prior':60.0,'revenue_ttm_2y_ago':100.0});j,_,_=sa.organic_growth_haircut({'revenue_yoy':e/60.0-1.0,'revenue_ttm':e+1e-3,'revenue_ttm_prior':60.0,'revenue_ttm_2y_ago':100.0});assert abs(k-j)<2e-3
 _,h,_=sa.organic_growth_haircut({'revenue_yoy':0.40,'assets_yoy':0.5399,"ma_flag":'ACQUISITION_UNQUANTIFIED'});_,f,_=sa.organic_growth_haircut({'revenue_yoy':0.40,'assets_yoy':0.5401,"ma_flag":'ACQUISITION_UNQUANTIFIED'});assert abs(h-f)<2e-3;a=1.0
 for ay in[0.45+0.01*i for i in range(25)]:
  _,c,_=sa.organic_growth_haircut({'revenue_yoy':0.40,'assets_yoy':ay,"ma_flag":'ACQUISITION_UNQUANTIFIED'});assert c<=a+1e-12;a=c
def test_ce_v14_03_3():
 for o in('3674',"7372","2836","1311","6211","5961"):
  a=[100e6*(1.0+0.12*i)for i in range(8)];k={'cik':9,'facts':{'us-gaap':{'Revenues':mk_q8(a),'GrossProfit':mk_q8(a)}}};g={'cik':9,'facts':{'us-gaap':{'Revenues':mk_q8(a)}}};f={'cik':9,'facts':{'us-gaap':{'Revenues':mk_q8(a),'GrossProfit':mk_q8([0.99*v for v in a]),"CostOfRevenue":mk_q8([0.01*v for v in a])}}};c,n=gu.facts_metrics_bundle(k,9,AS_OF);e,j=gu.facts_metrics_bundle(g,9,AS_OF);d,h=gu.facts_metrics_bundle(f,9,AS_OF);b=dp._v5_extra_metrics(k,c,AS_OF.isoformat(),n);m=dp._v5_extra_metrics(g,e,AS_OF.isoformat(),j);l=dp._v5_extra_metrics(f,d,AS_OF.isoformat(),h);assert c['gross_margin']is None and b["gross_profit"]is None and b["gm_history"]==[];assert sa.precision_score_v5("T",o,"",{**c,**b})['score']==sa.precision_score_v5("T",o,"",{**e,**m})['score'];assert d['gross_margin']==pytest.approx(0.99,abs=1e-4)and l["gross_profit"]is not None
def test_ce_v14_05_5():
 mk=lambda sym,mkt,cik,name,dv,rev=2.8e10,yoy=0.35,gm=0.52,ccy='USD':{'symbol':sym,'market':mkt,'cik':cik,'name':name,'currency':ccy,'eligible':True,'ready':True,'exit_reason':None,"quarter":'2026-09-30','revenue_ttm_usd':rev,'yoy':yoy,'gross_margin':gm,'liquidity':{"dv":dv},'score':80.0,};c={"AMAT":mk("AMAT","US",6951,"Applied Materials Inc",9e8,2.7e10,0.25,0.48),"AAOI":mk("AAOI","US",1158114,"Applied Optoelectronics Inc",8e7,2.7e10,0.25,0.48)};b=dp.dedupe_listings(dict(c));assert b["AMAT"]['eligible']and b["AAOI"]['eligible'];d={"ASML":mk("ASML","US",937966,'ASML Holding N.V.',1.5e9),'ASML.AS':mk('ASML.AS',"NL",None,'ASML Holding N.V.',5e8,ccy="EUR"),'ASME.DE':mk('ASME.DE',"DE",None,'ASML Holding N.V.',2e7,ccy="EUR"),};h=dp.dedupe_listings({'ASML.AS':dict(d['ASML.AS']),'ASME.DE':dict(d['ASME.DE'])});assert sum(1 for r in h.values()if r['eligible'])==1;f=list(d);a=set()
 for _ in range(30):
  RNG.shuffle(f);g=dp.dedupe_listings({k:dict(d[k])for k in f});e=[k for k,r in g.items()if r['eligible']];assert len(e)==1;a.add(e[0])
 assert len(a)==1
def test_ce_v14_07_6():
 L=sp.Symbol("L",positive=True);c=(L-sp.Rational(1,5))/sp.Rational(1,5);w=sp.Piecewise((0,L<=sp.Rational(1,5)),(c,L<sp.Rational(2,5)),(1,True));b=lambda wb:(1+(sp.exp(L)-1))*sp.exp(-L*wb)-1;assert sp.simplify(b(w).subs(L,sp.Rational(1,2)))==0;assert(w.subs(L,sp.Rational(1,10)),w.subs(L,sp.Rational(3,10)),w.subs(L,sp.Rational(1,2)))==(0,sp.Rational(1,2),1);assert sp.simplify(sp.limit(b(0),L,sp.Rational(1,5),"-")-sp.limit(b(c),L,sp.Rational(1,5),"+"))==0;assert sp.simplify(sp.limit(b(c),L,sp.Rational(2,5),"-")-sp.limit(b(1),L,sp.Rational(2,5),"+"))==0;f=gu.connect(":memory:")
 try:
  d0=date(2023,1,1);a=[]
  for i in range(1500):
   k=d0+timedelta(days=i);m=0.01*math.exp(-0.60*max(0,(k-date(2024,1,1)).days)/365.0)if k<=date(2025,9,30)else 0.01*math.exp(-0.60*(date(2025,9,30)-date(2024,1,1)).days/365.0);a.append({"ccy":"TRY","rate_date":k.isoformat(),'usd_per_unit':m,"source_id":"test"})
  gu.upsert_fx_daily(f,a);l=[100e6*(1.0/(0.01*math.exp(-0.60*max(0,(date.fromisoformat(e)-date(2024,1,1)).days)/365.0)))for e in ENDS8];h={'cik':88,'facts':{"ifrs-full":{"Revenue":mk_q8(l,unit="TRY")}}};n,g=gu.facts_metrics_bundle(h,88,AS_OF);j,d=dp._deflate_sec_fx(n,g,"TRY",AS_OF,f,{'USD':1.0,"TRY":a[-1]['usd_per_unit']});assert d is True and j['revenue_yoy_prev']<n['revenue_yoy_prev']
 finally:
  f.close()
def test_t57_8():
 for _ in range(30):
  b=[]
  for e in ENDS8:
   ed=date.fromisoformat(e);v0=round(RNG.uniform(50e6,400e6),2);f1=(ed+timedelta(days=RNG.randint(25,40))).isoformat();b.append({"start":(ed-timedelta(days=90)).isoformat(),"end":e,'val':v0,'filed':f1,"form":'10-Q'})
   if RNG.random()<0.45:
    f2=(ed+timedelta(days=RNG.randint(60,120))).isoformat();b.append({"start":(ed-timedelta(days=90)).isoformat(),"end":e,'val':round(v0*RNG.uniform(0.9,1.15),2),'filed':f2,"form":"10-Q/A"})
   if RNG.random()<0.25:
    b.append({"start":(ed-timedelta(days=90)).isoformat(),"end":e,'val':999e9,'filed':(ed-timedelta(days=5)).isoformat(),"form":'10-Q'})
  f={'cik':77,'facts':{'us-gaap':{'Revenues':{"units":{'USD':b}}}}};c1=gu.compact_facts(f,AS_OF);c2=gu.compact_facts(c1,AS_OF);assert c1==c2
  for a in(date(2025,11,20),date(2026,6,1),AS_OF):
   c=gu.facts_metrics_bundle(f,77,a)[0];d=gu.facts_metrics_bundle(c1,77,a)[0];assert c==d;g={'cik':77,'facts':{'us-gaap':{'Revenues':{"units":{'USD':[*b,{"start":"2026-10-01","end":"2026-12-31",'val':9e11,'filed':(a+timedelta(days=5)).isoformat(),"form":'10-Q'}]}}}}};assert gu.facts_metrics_bundle(g,77,a)[0]==c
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
  src=p.read_text(encoding='utf-8');a4=ast.parse(src,str(p));ai=any(isinstance(n,ast.ImportFrom)and any(a.name=="*" for a in n.names)for n in ast.walk(a4))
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
 assert set(PROPERTY_FAMILIES)=={f"PF-{k}"for k in range(1,25)};fn=lambda q:{n.name for n in ast.parse(q.read_text("utf-8")).body if isinstance(n,ast.FunctionDef)};a1={"pr":fn(Path(__file__)),"si":fn(ROOT/"tests/test_security_and_invariants.py")};ts=(ROOT/"cloud/test/v1400-properties-and-bottleneck.test.ts").read_text("utf-8")
 for k,v in PROPERTY_FAMILIES.items():assert v and all(w=="ts?"or(n in ts if w=="ts"else n in a1[w])for w,n in(x.split(":")for x in v.split())),(k,v)
 calls=[]
 def a7(u):
  calls.append(u)
  if len(calls)==1:
   raise urllib.error.HTTPError(u,503,"Service Unavailable",None,None)
  return b"ok"
 assert cp.https_fetch_retry(a7,"https://example.org/x",pauses=(0.0,),sleep_fn=lambda _:None)==b"ok";assert len(calls)==2;assert ledger.main(['status',"--runtime-root",str(tmp_path)])==1;av=re.compile(r"[a-zA-Z]",re.I);a8=[cp0 for cp0 in range(0x80,0x110000)if av.fullmatch(chr(cp0))];assert a8==[0x0130,0x0131,0x017F,0x212A];ak=['to\u212aen = "abcdefghijklmnopqrst"','\u017fecret = "abcdefghijklmnopqrst"','pa\u017f\u017fword: "abcdefghijklmnopqrst"','ap\u0131_key = "abcdefghijklmnopqrst"','path = "'+"C:\\\\U\u017fers\\\\alice\\\\secret"+'"','url = "https://my-app.realacct99.'+'wor\u212aers.dev/x"',];from unittest.mock import patch as _mp;ah=tmp_path/"_sc_unicode_probe";ah.mkdir(parents=True,exist_ok=True);ak=[*ak,"pass"+"word =      hunter2pw","tok"+"en=\t\t\t\t\t\tabcdef012345","api_"+"key =   0123456789ab",'"sec'+'ret" = "0123456789abcdef"']
 with _mp.object(sc,"ROOT",tmp_path):
  for idx,s in enumerate(ak):
   fp=ah/f"u{idx}.txt";fp.write_text(s+"\n",encoding='utf-8');rel=fp.relative_to(tmp_path);ao=sc.scan_text(rel,s+"\n");aw=sc.scan_repository([fp]);assert len(ao)>=1 and aw==ao,(idx,s,ao,aw)
  kws=("to"+"ken","sec"+"ret","pass"+"word","api_"+"key","api-"+"key","api"+"key","client_"+"secret","access_"+"token","Bea"+"rer","AK"+"IA","gh"+"p_","C:\\"+"Users\\alice\\x","a.b.work"+"ers.dev");seps=("="," = "," =      ",": '",': "',"=\t\t\t\t\t","' = '",'" : "');vals=("hunter2pw012","0123456789ab","abcdef012345","ABCDEFGHIJKLMNOPQRSTUVWX1234567890");an="\n".join(f"{RNG.choice(kws)}{RNG.choice(seps)}{RNG.choice(vals)}" for _ in range(400))+"\n";fpz=ah/"fuzz.ini";fpz.write_text(an,encoding='utf-8');assert list(sc.scan_repository([fpz]))==sc.scan_text(fpz.relative_to(tmp_path),an)
def test_ce_v14_11_13(tmp_path):
 import publish_sealed_snapshot as pss
 assert pss._h==timedelta(hours=12);iv0=round(popg.implied_vol(1.25,178.0,190.0,2/365),4);dl0=popg.bs_call_delta(178.0,190.0,2/365,popg.implied_vol(1.25,178.0,190.0,2/365));a0=tmp_path/"opt.json";t0=datetime(2026,12,16,1,9,25,tzinfo=timezone.utc);a0.write_text(json.dumps({'schema':"v213-market-observations-v2",'generated_at':'2026-12-16T01:09:25Z',"quotes":{},"options":{'PLTR':{'weekly':{'ticker':'PLTR',"strategy":"COVERED_CALL",'expiry':'2026-12-18',"dte":2,"spot":178.0,'currency':'USD',"multiplier":100,"quote_basis":"delayed","timestamp":'2026-12-16T01:09:25Z',"source":"Nasdaq US option chain (public quote page API, delayed; Yahoo fallback)","provenance":"https://www.nasdaq.com/market-activity/stocks/pltr/option-chain","rights_status":"operator_accepted_unlicensed","provider_id":'nasdaq_public_option_chain',"jurisdiction":"US","venue":"US_LISTED_OPTIONS","instrument_kind":"equity_option","publication_scope":"public_line_quote","delta_model":"E1|Q,0,-|Q,0,-",'suggestions':[{"role":"HIGH_STRIKE",'strike':190.0,"bid":1.2,"ask":1.3,"mid":1.25,"limit_price":1.25,"premium_per_contract":125.0,"period_yield":round(1.25/178.0,6),"annualized_yield":round(1.25/178.0*365/2,6),"upside_to_strike":round(190.0/178.0-1,6),"iv":iv0,"delta":dl0,"delta_basis":"QUOTE_IMPLIED"}],"strategies":{"csp":{'unavailable':"無"},"collar":{'unavailable':"無"}}}}}}),encoding='utf-8')
 lz7=pss.lazy_market_bodies(a0,t0+timedelta(hours=7));ba=pss.lazy_options_coverage_body(lz7.get('v213:options:v2'),t0+timedelta(hours=7));assert 'v213:options:v2' in lz7 and pss.COVERAGE_KEY in ba and json.loads(ba[pss.COVERAGE_KEY])["observed"][0]["provider_id"]=='nasdaq_public_option_chain'
 assert 'v213:options:v2' not in pss.lazy_market_bodies(a0,t0+timedelta(hours=12,minutes=5))and json.loads(pss.lazy_options_coverage_body(lz7['v213:options:v2'],t0+timedelta(hours=12,minutes=5))[pss.COVERAGE_KEY])["observed"]==[]
def test_v1452_stale_pool_runs_before_collectors(tmp_path):
 from unittest.mock import patch as _mp;import v345_collect as vc;calls=[]
 (tmp_path/'scripts').mkdir();(tmp_path/'scripts/v345_collect.py').write_text('#')
 with _mp.object(vc.cp,'pool_stale',lambda doc,now:'2026-12-18T10:40'),_mp.object(vc,'refresh_dynamic_pool',lambda *a,**k:(calls.append('pool'),'OK')[1]),_mp.object(vc,'run_all',lambda *a,**k:(calls.append('collect'),{'results':[],'failed':0})[1]),_mp.object(vc,'heal_stale_caches',lambda *a,**k:'OK'),_mp.object(vc,'refresh_revenue_consensus',lambda *a,**k:'OK'),_mp.object(vc,'stale_lines',lambda *a:[]),_mp.dict(sys.modules,{'revenue_consensus_quarterly':type('M',(),{'run':staticmethod(lambda *a:'OK')})}):
  assert vc.main(['--runtime-root',str(tmp_path),'--collectors','prices_fx'])==0
 assert calls==['pool','collect']
def _clip(x):return min(1.0,max(0.0,x))
def test_pf13_t61_windfall_psc():
 C,R,N,E,k,t=sp.symbols("C R N E k t",positive=True);c6,r4=sp.Rational(6,100),sp.Rational(4,100)
 for X in(N-E,N):
  for m in(X,c6*C):
   cut=m-r4*R;assert sp.simplify(cut.subs({N:k*N,E:k*E,C:k*C,R:k*R},simultaneous=True)-k*cut)==0 and sp.simplify(cut.subs(R,4*R)-(m-4*r4*R))==0
  assert sp.simplify((c6*C-X).subs(X,c6*C-t)if X==N else(c6*C-X).subs(N,E+c6*C-t))==t
 a={'revenue_yoy':0.45,'revenue_yoy_prev':0.35,'revenue_ttm':100.0,'ebit_ttm':5.0,'ni_ttm':35.0,'net_income':35.0,'cfo':30.0,'cfo_ttm':30.0,'total_assets':200.0,'fcf_ttm':28.0,'fcf_margin':0.28}
 for _ in range(60):
  ii=RNG.choice((None,RNG.uniform(0,30)));m={**a,'cash':RNG.uniform(0,600),'ebit_ttm':RNG.uniform(-5,15),'ni_ttm':RNG.uniform(0,60),**({'interest_income_ttm':ii}if ii is not None else{})};liq=m['cash'];cut=_clip((liq/100-0.5)/0.5)*_clip((0.12-m['ebit_ttm']/100)/0.06)*max(0.0,min(max(ii or 0.0,m['ni_ttm']-max(m['ebit_ttm'],0.0),0.0),0.06*liq)-0.04*100)
  r=sa.precision_score_v5("T","3674","",m);s=RNG.uniform(0.2,50.0);q=sa.precision_score_v5("T","3674","",{x:(v*s if x not in('revenue_yoy','revenue_yoy_prev','fcf_margin')else v)for x,v in m.items()})
  assert('NON_OPERATING_INTEREST_WINDFALL'in r['flags'])==(cut>=1.0)and q['score']==pytest.approx(r['score'],abs=1e-6)and 'NON_OPERATING_INTEREST_WINDFALL'not in sa.precision_score_v5("T","3674","",{**m,'cash':None})['flags']
 mw={**a,'cash':300.0,'ebit_ttm':0.0,'ni_ttm':5.0,'fcf_ttm':20.0,'fcf_margin':0.20};assert 'NON_OPERATING_INTEREST_WINDFALL'in sa.precision_score_v5("T","7372","",{**mw,'interest_income_ttm':15.0})['flags']and sa.precision_score_v5("T","7372","",{**mw,'interest_income_ttm':15.0})['score']<sa.precision_score_v5("T","7372","",mw)['score']
 for _ in range(300):
  sy,ry=RNG.uniform(-0.1,0.6),RNG.uniform(-0.2,1.5);assert dp._psc_ok({'shares_yoy':sy,'revenue_yoy':ry},("FCF_POSITIVE_CONFIRMED",))==(sy<0.45 and(1+ry)/(1+max(0.0,sy))-1>=0.35)
def test_t64_mirage_clamp():
 c,e=sp.symbols("c e",real=True);al=sp.Piecewise((0,c<=2),((c-2)/sp.Rational(3,2),c<sp.Rational(7,2)),(1,True))*sp.Piecewise((1,e<=-sp.Rational(1,10)),((sp.Rational(1,20)-e)/sp.Rational(3,20),e<sp.Rational(1,20)),(0,True))
 for v,pts in((c,(sp.Integer(2),sp.Rational(7,2))),(e,(-sp.Rational(1,10),sp.Rational(1,20)))):
  for pt in pts:assert sp.simplify(sp.limit(al,v,pt,"-")-sp.limit(al,v,pt,"+"))==0
 g0,_,f0=sa.organic_growth_haircut({'revenue_yoy':5.0,'revenue_yoy_prev':0.0});gn,_,fn=sa.organic_growth_haircut({'revenue_yoy':5.0,'revenue_yoy_prev':-1.2})
 assert "MILESTONE_MIRAGE_CLAMP"in f0 and g0<5.0 and "MILESTONE_MIRAGE_CLAMP"in fn and gn>-0.5
def test_pf14_t62_backed_inventory():
 gi,g,go,r=sp.symbols("g_inv g g_ord r",real=True);gb=g/2+go/2;d=(1+gi)/(1+gb)-1;w=sp.Piecewise(((1+gi)/(1+r)-1,r>0),(gi-r,True))
 assert sp.simplify(sp.diff(d,go)+(1+gi)/(2*(1+gb)**2))==0 and sp.simplify(d.subs(go,g)-((1+gi)/(1+g)-1))==0 and sp.simplify(d.subs(gi,gb))==0 and sp.simplify(sp.limit(w,r,0,"-")-sp.limit(w,r,0,"+"))==0
 ce={'revenue_yoy':-0.15,'inventory_yoy':0.05,'rpo_yoy':-0.13,'cfo_ttm':1e8,'revenue_ttm':1e9};assert sa.inv_gap(ce,0.05,-0.15)==pytest.approx(0.19,abs=1e-9)and sa.inv_gap(ce,0.05,-0.15)<sa._wcr(0.05,-0.15)and not sa.bullwhip_blocked(ce)
 for _ in range(500):
  g0,x=RNG.uniform(-0.3,1.5),RNG.uniform(-0.3,3.0);ro,pp,cl=(RNG.choice((None,RNG.uniform(-0.5,3.0)))for _ in"abc");cfo=RNG.uniform(-1e8,1e8)
  m={'revenue_yoy':g0,'inventory_yoy':x,'rpo_yoy':ro,'prepayment_yoy':pp,'cfo_ttm':cfo,'revenue_ttm':1e9,'contract_liabilities':None if cl is None else abs(cl)*5e7}
  b,gp,w=sa.g_backed(m,g0),sa.inv_gap(m,x,g0),sa._wcr(x,g0)
  if b==g0:assert gp==w and sa.bullwhip_blocked(m)==(w>0.20)
  else:assert cfo>0 and g0<b<=g0+0.6 and gp<=w+1e-12 and(x>b or gp<=1e-12)and(x>b or not sa.bullwhip_blocked(m))
def _ok_inv(o,s,d):return all(round(s[o[j]]-s[o[i]],6)<d for i in range(len(o))for j in range(i+1,len(o)))
def test_pf15_t63_sticky_rank():
 for n in range(1,5):
  ks=[chr(65+i)for i in range(n)]
  for perm in itertools.permutations(ks):
   for grid in itertools.product((0.0,1.5,3.0,4.5),repeat=n):
    s=dict(zip(ks,grid));r=gu.sticky_rank(list(perm),s,top_n=n,buffer=0,min_delta=3.0)['order'];assert _ok_inv(r,s,3.0)and gu.sticky_rank(r,s,top_n=n,buffer=0,min_delta=3.0)['order']==r and(r==list(perm))==_ok_inv(list(perm),s,3.0)
 L=[f"S{i:02d}"for i in range(18)]
 for _ in range(500):
  e=RNG.sample(L,RNG.randint(0,14));a={s:round(RNG.uniform(30.0,96.0),2)for s in RNG.sample(L,RNG.randint(8,18))}
  if RNG.random()<0.3:a.update({s:50.0+2.9*i for i,s in enumerate(e)if s in a})
  r=gu.sticky_rank(e,a,top_n=10,buffer=5,min_delta=3.0)['order'];assert _ok_inv(r,a,3.0)and gu.sticky_rank(r,a,top_n=10,buffer=5,min_delta=3.0)['order']==r
 o=dp.load_config();j={f"P{i:02d}":mk_pool(f"P{i:02d}",82.0-i*0.4,i)for i in range(1,31)};h=dp.advance(None,'2026-12-10',j,0,o)
 for _ in range(o["rotation"]["confirm_days"]):h=dp.advance(h,'2026-12-11',{**j,"SUPER":mk_pool("SUPER",95.0,99)},0,o)
 assert h['order'][0]=="SUPER"
def test_pf16_t67_pending_targets(tmp_path):
 ca=json.loads((ROOT/"config/corporate-actions-v1.json").read_text("utf-8"));tpl=next(e for e in ca['entries']if e['status']=="PENDING");(tmp_path/"config").mkdir()
 for _ in range(6):
  pend={RNG.choice(("NVDA","FORM","MU","AMAT","AMD"))for _ in range(RNG.randint(1,3))};ok={"NVDA","FORM","MU","AMAT","AMD"}-pend
  (tmp_path/"config/corporate-actions-v1.json").write_text(json.dumps({**ca,'entries':[{**tpl,'target_symbol':s}for s in pend]}),"utf-8")
  doc={'asof':'2026-12-11','bottleneck_watchlist':[mk_pool(s,80.0,i)for i,s in enumerate(sorted(pend|ok))],'discovery_radar':[mk_pool(s,70.0,9)for s in pend],'members':[mk_pool(s,75.0,8)for s in pend]};pf=tmp_path/"pool.json";pf.write_text(json.dumps(doc),"utf-8")
  b=seal.bottleneck_search_block(tmp_path,NOW,path=pf);assert not pend&set(b['items'])and ok<=set(b['items'])
 fl={"X":{"kl":[["DELISTING_OR_DEREGISTRATION","2026-11-20"]],"k8":[["2026-11-10","2.01"]]},"X.T":{"kl":[["DELISTING_OR_DEREGISTRATION","2026-11-20"]],"closing":[["2026-11-15",True]]}}
 for s,v in(("X",{"announced_on":"2026-10-01"}),("X.T",{"announced_on":"2026-10-01","target_market":"JP"})):
  assert[dp.pending_released(fl,s,v,d)for d in("2026-11-12","2026-11-20","2026-12-01")]==[False,True,True]and not dp.pending_released(fl,s,{**v,"announced_on":"2026-11-25"},"2026-12-01")and not dp.pending_released({},s,v,"2026-12-01")
def test_pf17_t69_synthetic_gm():
 for _ in range(300):
  q,hc=RNG.uniform(0.95,1.0),RNG.random()<0.5;r=RNG.uniform(1e6,1e10);assert cp.is_synthetic_full_gm(q*r,r,hc)==(not hc and q>=0.985)
 for q in(0.95,0.984,0.985,0.99,1.0):
  for hc in(False,True):
   a=[100e6*(1.0+0.12*i)for i in range(8)];f=mk_facts({'Revenues':a,'GrossProfit':[q*v for v in a],**({'CostOfRevenue':[(1-q)*v for v in a]}if hc else{})});c,n=gu.facts_metrics_bundle(f,9,AS_OF);x=dp._v5_extra_metrics(f,c,AS_OF.isoformat(),n)
   assert(c['gross_margin']is None)==(x["gross_profit"]is None)==(not(hc and q<1.0)and q>=0.985)
def test_pf18_t65_split_dilution():
 S0,d,k,P0,P1=sp.symbols("S0 delta kappa P0 P1",positive=True);x=(k*(1+d)*S0/S0)*((P1/k/P0)/(P1/P0))-1;assert sp.simplify(x-d)==0 and sp.simplify(sp.diff(x,k))==0
 for _ in range(200):
  kp=RNG.choice((RNG.uniform(0.05,0.80),RNG.uniform(1.25,20.0)));dl=RNG.uniform(-0.03,0.03);sh=[("2025-09-30",1e8),("2026-09-30",1e8*kp*(1+dl))];dv=[1.0-RNG.uniform(0.005,0.035)for _ in range(4)]
  bars=[[20250930,100.0,100.0*dv[0]*dv[1]*dv[2]*dv[3]],[20251215,104.0,104.0*dv[1]*dv[2]*dv[3]],[20260315,108.0,108.0*dv[2]*dv[3]],[20260520,112.0/kp,112.0*dv[2]*dv[3]],[20260615,115.0/kp,115.0*dv[3]],[20260930,120.0/kp,120.0]];inp=SimpleNamespace(bars=lambda s:bars,split_events=None)
  v,f=gu._split_relief("Z.T",AS_OF,inp,{},"2026-12-01",None,sh,kp*(1+dl)-1)
  assert v==pytest.approx(dl,abs=1e-9)and f in("STOCK_SPLIT_ADJUSTED","REVERSE_SPLIT_ADJUSTED")
 sh_dil=[("2025-09-30",1e8),("2026-09-30",1.22e8)]
 for db in([[20250930,100.0,94.0],[20260930,100.0,100.0]],[[20250930+100*i,100.0,100.0*(0.955**(5-i))]for i in range(6)]):
  assert gu._split_relief("DIL.T",AS_OF,SimpleNamespace(bars=lambda s,b=db:b,split_events=None),{},"2026-12-01",None,sh_dil,0.22)==(0.22,None)
 s_iss={"annualIssuanceOfCapitalStock":[{"asOfDate":"2026-09-30","currencyCode":"JPY","reportedValue":{"raw":250.0}}],"annualStockholdersEquity":[{"asOfDate":"2025-09-30","currencyCode":"JPY","reportedValue":{"raw":1000.0}},{"asOfDate":"2026-09-30","currencyCode":"JPY","reportedValue":{"raw":1250.0}}]}
 assert gu._split_relief("MEGA.T",AS_OF,SimpleNamespace(bars=lambda s:[[20250930,100.0,75.0],[20260930,100.0,100.0]],split_events=None),s_iss,"2026-12-01",None,[("2025-09-30",1e8),("2026-09-30",1.25e8)],0.25)==(0.25,None)
def test_v1500_r1_adversarial_regressions(tmp_path,monkeypatch):
 import base64,build_identity_shards as bis,sec_core_b33 as b33
 # Carbon MAJOR-1: _nonsec_subset retains dotless US FPIs from shards/US.json and handles empty syms consistently
 rt=tmp_path/"rt";sd=rt/"data/cache/nonsec_fundamentals/shards";sd.mkdir(parents=True)
 (sd/"US.json").write_text(json.dumps({"symbols":{"TSM":{"quarterlyTotalRevenue":[{"asOfDate":"2026-09-30","currencyCode":"TWD","reportedValue":{"raw":7e11}}]}}}),"utf-8")
 (sd/"TW.json").write_text(json.dumps({"symbols":{"2330.TW":{"quarterlyTotalRevenue":[{"asOfDate":"2026-09-30","currencyCode":"TWD","reportedValue":{"raw":7e11}}]}}}),"utf-8")
 vc.write_stamped_cache(rt,"nonsec_fundamentals",{"sharded":True,"shards":{"US":"shards/US.json","TW":"shards/TW.json"},"tw":{"2330.TW":{"yoy":0.39}},"fetched_at":{"TSM":"2026-12-10","2330.TW":"2026-12-10","7203.T":"2026-12-10"}},now=NOW,max_age_hours=96.0)
 monkeypatch.setattr(seal,"SCRATCH",rt)
 u,tw,fa=seal._nonsec_subset(NOW,["TSM","2330.TW"]);assert set(u)=={"TSM","2330.TW"}and tw=={"2330.TW":{"yoy":0.39}}and set(fa)=={"TSM","2330.TW"}
 assert seal._nonsec_subset(NOW,[])==({},tw,{})
 vc.write_stamped_cache(rt,"nonsec_fundamentals",{"symbols":{"TSM":{"x":1}},"tw":tw,"fetched_at":{"TSM":"2026-12-10"}},now=NOW,max_age_hours=96.0)
 assert seal._nonsec_subset(NOW,[])==({},tw,{})and set(seal._nonsec_subset(NOW,["TSM"])[0])=={"TSM"}
 # Carbon MAJOR-2: B3 IBRA multi-page pagination executes inside build()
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
 # Carbon MINOR-1: _last_bars guards n <= 0
 conn=gu.connect(":memory:")
 try:
  gu.upsert_prices(conn,[{"symbol":"2330.TW","trade_date":"2026-12-10","close":1050.0,"adj_close":1050.0,"volume":2e7,"ccy":"TWD","source_id":"t"}])
  assert gu._last_bars(conn,"2026-12-11","2026-11-01",0)=={}and gu._last_bars(conn,"2026-12-11","2026-11-01",-2,["2330.TW"])=={}and len(gu._last_bars(conn,"2026-12-11","2026-11-01",1)["2330.TW"])==1
 finally:conn.close()
 # Opus MINOR-2: exact ISIN dedupes same security without colliding Taiwan TW0002* 6-char prefix
 L=lambda s,m,nm,isin,rev,dv:mk_pool(s,80.0,0,cik=None,name=nm,market=m,isin=isin,revenue_ttm_usd=rev,liquidity={"dv":dv},gross_margin=0.50,yoy=0.35)
 tw2=dp.dedupe_listings({"2308.TW":L("2308.TW","TW","Delta Electronics","TW0002308004",2.50e10,5e8),"2382.TW":L("2382.TW","TW","Quanta Computer","TW0002382009",2.53e10,4e8),"ASML.AS":L("ASML.AS","NL","Alpha Litho","NL0010273215",3.10e10,6e8),"ASME.DE":L("ASME.DE","DE","Beta Secondary","NL0010273215",3.40e10,1e7)})
 assert tw2["2308.TW"]["eligible"]and tw2["2382.TW"]["eligible"]and not tw2["ASME.DE"]["eligible"]and tw2["ASME.DE"]["duplicate_of"]=="ASML.AS"
 # Opus MINOR-5: step_company_reports rejects mid-run companyfacts sha256 mismatch
 r=b33.Run();r.mem["fundamentals"]={"items":[{"cik":1,"ticker":"AAA","exchange":"NASDAQ","source_sha256":"a"*64,"source_acquired_at":"2026-12-11T00:00:00Z","revenue_variants":{"Revenues":[{"accession":"0000000001-26-000001","form":"10-K","period_start":"2025-01-01","period_end":"2025-12-31","filed":"2026-02-15","revenue":2e8,"concept":"Revenues"},{"accession":"0000000001-25-000001","form":"10-K","period_start":"2024-01-01","period_end":"2024-12-31","filed":"2025-02-15","revenue":1e8,"concept":"Revenues"}]}}]}
 r.mem["filings"]={"AAA":{"cik":1,"ticker":"AAA","source_sha256":"b"*64,"recent":[{"accession":"0000000001-26-000001","form":"10-K","filed":"2026-02-15","reportDate":"2025-12-31"},{"accession":"0000000001-25-000001","form":"10-K","filed":"2025-02-15","reportDate":"2024-12-31"}],"history":[]}}
 r.mem["facts"]={1:({"cik":1,"facts":{}},{"sha256":"c"*64})}
 with pytest.raises(b33.SourceFailure,match="SEC_COMPANYFACTS_CHANGED_MID_RUN"):b33.step_company_reports(r)
 # Carbon MAJOR-R2-2 & Opus MINOR-R2-2: Yahoo fundamentals-timeseries whitelist covers all global_universe fields + sub-10% dilution never masked
 import build_price_shards as bps,re as _re,urllib.parse as _up
 gu_src=(ROOT/"scripts/global_universe.py").read_text("utf-8");gu_keys=set(_re.findall(r"(?:quarterly|annual|trailing)[A-Z][A-Za-z0-9]+",gu_src))|{"quarterly"+m for m in _re.findall(r'q_ttm\("([A-Za-z0-9]+)"\)',gu_src)}|{"annual"+m for m in _re.findall(r'ap\("([A-Za-z0-9]+)"\)',gu_src)}|{"trailing"+m for m in _re.findall(r'tr\("([A-Za-z0-9]+)"',gu_src)}
 assert gu_keys-{"quarterlyActualShares"}<=set(bps.TYPES)and set(_up.parse_qs(_up.urlsplit(bps.url_for("2330.TW",1,2)).query)["type"][0].split(","))==set(bps.TYPES)
 mk_ts=lambda mp:bps.parse(json.dumps({"timeseries":{"result":[{k:[{"asOfDate":d,"currencyCode":"USD","reportedValue":{"raw":v}}for d,v in vs]}for k,vs in mp.items()]}}).encode())
 q_r=[(e,100.0 if i<4 else 160.0)for i,e in enumerate(ENDS8)];b_ok=[[int((AS_OF-timedelta(days=260-i)).strftime("%Y%m%d")),25.0,25.0,2e6]for i in range(260)];inp_ns=SimpleNamespace(cfg=dp.load_config(),limits=gu.load_thresholds(),fx_rates={"USD":1.0},global_identity={"WINDF.TO":{"name":"Windfall SaaS","sector":"Software","sic":"7372"}},rotation_subindustries={},static_layers={},fallback_names={},phases={},price_currencies={"WINDF.TO":"USD"},bars=lambda s:b_ok)
 s99=mk_ts({"quarterlyTotalRevenue":q_r,"quarterlyGrossProfit":[(d,0.99*v)for d,v in q_r],"quarterlyCostOfRevenue":[(d,0.01*v)for d,v in q_r],"quarterlyOperatingIncome":[(d,0.35*v)for d,v in q_r],"quarterlyNetIncome":[(d,0.30*v)for d,v in q_r],"quarterlyOperatingCashFlow":[(d,0.32*v)for d,v in q_r],"quarterlyCapitalExpenditure":[(d,-0.02*v)for d,v in q_r]})
 r99=gu.evaluate_global_symbol("WINDF.TO",s99,AS_OF,inp_ns);assert r99["gross_margin"]==pytest.approx(0.99,abs=1e-4)and "GROSS_MARGIN_COGS_MISSING"not in r99["flags"]
 swf=mk_ts({"quarterlyTotalRevenue":q_r,"quarterlyGrossProfit":[(d,0.75*v)for d,v in q_r],"quarterlyCostOfRevenue":[(d,0.25*v)for d,v in q_r],"quarterlyOperatingIncome":[(d,0.0*v)for d,v in q_r],"quarterlyNetIncome":[(d,0.08*v)for d,v in q_r],"quarterlyOperatingCashFlow":[(d,0.24*v)for d,v in q_r],"quarterlyCapitalExpenditure":[(d,-0.04*v)for d,v in q_r],"quarterlyInterestIncomeNonOperating":[(d,0.15*v)for d,v in q_r],"quarterlyCashAndCashEquivalents":[(ENDS8[-1],200.0)],"quarterlyCashCashEquivalentsAndShortTermInvestments":[(ENDS8[-1],2400.0)]})
 m_wf={};rwf=gu.evaluate_global_symbol("WINDF.TO",swf,AS_OF,inp_ns,m_out=m_wf);assert m_wf["interest_income_ttm"]==pytest.approx(96.0)and m_wf["short_term_investments"]==pytest.approx(2200.0)and "NON_OPERATING_INTEREST_WINDFALL"in rwf["flags"]and rwf["score"]<r99["score"]
 s_eq={"annualIssuanceOfCapitalStock":[{"asOfDate":"2026-09-30","currencyCode":"JPY","reportedValue":{"raw":0.0}}],"annualStockholdersEquity":[{"asOfDate":"2025-09-30","currencyCode":"JPY","reportedValue":{"raw":1000.0}},{"asOfDate":"2026-09-30","currencyCode":"JPY","reportedValue":{"raw":1050.0}}]}
 for sy0 in(0.03,0.05,0.06,0.08,0.095):
  assert gu._split_relief("RSU.T",AS_OF,SimpleNamespace(bars=lambda s:[],split_events=None),s_eq,"2026-12-01",None,[("2025-09-30",1e8),("2026-09-30",1e8*(1+sy0))],sy0)==(sy0,None)
def test_pf19_t68_dedupe_listings():
 L=lambda s,m,cik,nm,rev,dv,ccy="USD":mk_pool(s,80.0,cik or 0,cik=cik,name=nm,market=m,currency=ccy,revenue_ttm_usd=rev,liquidity={"dv":dv},gross_margin=0.4,yoy=0.3)
 c={"ATCO-A.ST":L("ATCO-A.ST","SE",None,"Atlas Copco AB",1.5e10,4e8,"SEK"),"ATCO-B.ST":L("ATCO-B.ST","SE",None,"Atlas Copco AB",1.5e10,1e8,"SEK"),"600036.SS":L("600036.SS","CN",None,"China Merchants Bank Co Ltd",4.6e10,6e8,"CNY"),"3968.HK":L("3968.HK","HK",None,"China Merchants Bank Co Ltd",4.6e10*1.017,3e8,"HKD"),"ASML":L("ASML","US",937966,"ASML Holding N.V.",2.8e10,1.5e9),"ASML.AS":L("ASML.AS","NL",None,"ASML Holding N.V.",2.8e10,5e8,"EUR")}
 g=lambda ks:frozenset(k for k,r in dp.dedupe_listings({k:dict(c[k])for k in ks}).items()if r['eligible'])
 ks=list(c);w=g(ks);assert len(w)==3 and all(len(w&p)==1 for p in({"ATCO-A.ST","ATCO-B.ST"},{"600036.SS","3968.HK"},{"ASML","ASML.AS"}))
 for _ in range(40):RNG.shuffle(ks);assert g(ks)==w
 assert len({g(p)for p in itertools.permutations(["ATCO-A.ST","ATCO-B.ST","600036.SS","3968.HK","ASML"])})==1
def test_pf20_t66_ttm_daily():
 D,V,g=sp.symbols("D1:9",positive=True),sp.Symbol("r",positive=True),sp.Symbol("g",positive=True)
 assert sp.simplify((sum(V*(1+g)*D[k]for k in range(4,8))/sum(D[4:]))/(sum(V*D[k]for k in range(4))/sum(D[:4]))-1-g)==0
 for _ in range(150):
  ds=[RNG.randint(89,95)for _ in range(8)];e=date(2024,12,31);s={};rt=RNG.uniform(1e5,1e7);gr=RNG.uniform(-0.3,1.0)
  for i,n in enumerate(ds):st=e+timedelta(days=1);e=st+timedelta(days=n-1);s[e.isoformat()]={"start":st.isoformat(),"end":e.isoformat(),"val":rt*n*((1+gr)if i>=4 else 1.0)}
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
     d,st=c.evaluate(json.loads(js),at(h,m),'scheduled',snapshot_age_hours=age);assert len(st['scheduled_slots'])<=3 and st['reserved_tries']<=c.PUT_DAILY_LIMIT and(d in c.ADMITTED)==(st!=json.loads(js));nx.add(json.dumps(st,sort_keys=True))
  fr=nx
 assert max(len(json.loads(x)['scheduled_slots'])for x in fr)==3
 st=json.loads(max(fr,key=len))
 for i in range(3):d,st=c.evaluate(st,at(23,30),'recovery',signed_allowance=True);assert d==('ADMITTED_RESERVED','ADMITTED_RESERVED','RECOVERY_DAILY_LIMIT')[i]
 for hrs in(0,4,8,9,30,168):assert(cp.pool_stale({'generated_at':(at(12,0)-timedelta(hours=hrs)).strftime('%Y-%m-%dT%H:%M:%SZ')},at(12,0))is None)==(hrs<=8)
 lg=tmp_path/'data/v342-publication/run.log';lg.parent.mkdir(parents=True)
 for pad in(0,60000,70000):lg.write_text(f"2026-11-23T12:00:00Z\tcycle\tOK\n"+"x"*pad+"\n","utf-8");assert vc._cycle_done_since(tmp_path,at(11,0).timestamp())==(pad<65000)
def test_t73_preclaim_gate():
 gate=lambda fv,pd,lim:fv is True and pd is True and type(lim)is int and 1<=lim<=200
 for fv,pd,lim,used in itertools.product((True,False,None),(True,False),(0,1,200,201,"5"),(0,1,199,200)):
  pre=gate(fv,pd,lim)and used<lim;claimed=[]
  if pre:claimed.append(1)
  assert bool(claimed)==pre and(not pre or 1<=lim<=200)
 ts=(ROOT/"cloud/src/v213/v342-line.ts").read_text("utf-8")
 assert "free_message_limit"not in ts or "free_message_limit,1,200"in ts
def test_pf23_t74_put_ledger(tmp_path):
 lp=tmp_path/"put-ledger.json"
 for _ in range(40):
  cap=RNG.choice((240,600));u=RNG.randint(0,cap);d0=date(2026,12,RNG.randint(1,10));lp.write_text(json.dumps({'schema':ledger.LEDGER_SCHEMA,'utc_day':d0.isoformat(),"used":u,"cap":cap}),"ascii");b=datetime(d0.year,d0.month,d0.day,12,tzinfo=timezone.utc);a=d0+timedelta(days=RNG.randint(1,5));c=datetime(a.year,a.month,a.day,1,5,tzinfo=timezone.utc);raw=lp.read_bytes()
  assert ledger.peek(lp,b)=={'schema':ledger.LEDGER_SCHEMA,'utc_day':d0.isoformat(),"used":u,"cap":cap}and ledger.peek(lp,c)['used']==0 and lp.read_bytes()==raw and ledger.read(lp,b)["cap"]==600 and ledger.peek(lp,c)==ledger.read(lp,c)=={'schema':ledger.LEDGER_SCHEMA,'utc_day':a.isoformat(),"used":0,"cap":600}
  with pytest.raises(ledger.LedgerDenied):ledger.peek(lp,datetime(2026,11,20,1,tzinfo=timezone.utc))
  assert ledger.reserve(lp,c)is True
  with pytest.raises(ledger.LedgerDenied):ledger.read(lp,b)
def test_pf24_t75_retired_residue(tmp_path):
 from unittest.mock import patch;cfg=dp.load_config();dc={s:mk_pool(s,80.0-i,i)for i,s in enumerate(("AAA","BBB","CCC"))};now=datetime(2026,12,11,12,tzinfo=timezone.utc)
 pd=dp.pool_doc({'order':list(dc),"moves":{},'entry_codes':{s:'INITIAL'for s in dc},'entered_on':{s:'2026-12-11'for s in dc}},dc,{"days":{}},cfg,'2026-12-11');(tmp_path/'data/cache').mkdir(parents=True);pf=tmp_path/'data/cache/active_pool.json'
 with patch.object(dp,"_eval_1d",lambda gu,inp,ids,dt,ps:{**dc,'NEWSM.TW':mk_pool('NEWSM.TW',88.0,0,cik=None,market="TW",revenue_ttm_usd=9e7,exit_reason='REVENUE_TTM_BELOW_MIN',eligible=False,flags=['FCF_POSITIVE_CONFIRMED'])}):
  for _ in range(4):
   pf.write_text(json.dumps({**pd,"members":[{**m,**{k:v for k,v in(("lifecycle",{"state":"NEW"}),("source_view","serenity"))if RNG.random()<0.7}}for m in pd['members']]}),"utf-8")
   r1=dp.refresh_numbers(SimpleNamespace(cfg=cfg,records={}),'2026-12-11',tmp_path);pf.write_text(json.dumps(r1),"utf-8");r2=dp.refresh_numbers(SimpleNamespace(cfg=cfg,records={}),'2026-12-11',tmp_path)
   assert r1==r2 and not any('lifecycle'in m for m in r1['members'])and 'NEWSM.TW'in{r['symbol']for r in r1['discovery_radar']}and cp.pool_stale(r1,now)==cp.pool_stale({**r1,'members':[{**m,'lifecycle':1}for m in r1['members']]},now)
def test_ce_v14_24_27_15(tmp_path):
 from unittest.mock import patch as _mp;import v342_cycle as cyc;assert cyc._r==600==vc._Z and vc.COLLECTOR_ORDER.index("news_radar")<vc.COLLECTOR_ORDER.index("sec_companyfacts")and vc.refresh_dynamic_pool(tmp_path,datetime(2026,12,17,0,52,tzinfo=timezone.utc))=="SKIPPED_SLOT_NEAR";ran=[]
 assert vc.refresh_dynamic_pool(tmp_path,datetime(2026,12,17,2,30,tzinfo=timezone.utc),runner=lambda cmd,*a:(ran.append(cmd),0)[1])=="OK"and len(ran)==1
 cfg=dp.load_config();(tmp_path/'data/cache').mkdir(parents=True,exist_ok=True);(tmp_path/'data/cache'/dp.LEDGER_FILE).write_text(json.dumps({'schema':"x","days":{'2026-12-11':{"model_version":cfg["rotation"]["model_version"],'order':[]}}}),encoding='utf-8');steps=[]
 class _FakeInp:
  def __init__(self,*a,**k):self.cfg=cfg
  __enter__=lambda s:s;__exit__=lambda s,*a:None;trading_days=lambda s:['2026-12-11',"2026-12-15",'2026-12-16']
 with _mp.object(dp,"Inputs",_FakeInp),_mp.object(dp,"run_days",lambda inp,ds,out:(steps.append(list(ds)),[{"asof":ds[0]}])[1]):res=dp.seal_job(tmp_path,datetime(2026,12,17,2,0,tzinfo=timezone.utc))
 assert steps==[["2026-12-15"],['2026-12-16']]and res=={"asof":'2026-12-16'};B,X='BIOTECH_PHARMA_MEDTECH','REVENUE_TTM_BELOW_MIN'
 dc={'4979.TWO':mk_pool('4979.TWO',83.4,0,cik=None,sic=None,sic_group=None,market="TW",currency="TWD",gross_margin=0.31,industry="台灣・光通訊模組",revenue_ttm_usd=1.4e8),"FORM":mk_pool("FORM",79.1,1039399),'319660.KQ':mk_pool('319660.KQ',77.0,0,cik=None,sic="3559",layer='advanced_packaging_hbm',market="KR",revenue_ttm_usd=1.1e8,exit_reason=X,eligible=False),"CRON":mk_pool("CRON",74.0,0,sic="2834",archetype=B,exit_reason=X,eligible=False),"IMAX":mk_pool("IMAX",76.0,921582,sic="3861"),"CORT":mk_pool("CORT",82.0,1088856,sic="2834",archetype=B,gross_margin=0.98)}
 pd2=dp.pool_doc({'order':['4979.TWO',"CORT"],"moves":{},'entry_codes':{'4979.TWO':'INITIAL',"CORT":'INITIAL'},'entered_on':{'4979.TWO':'2026-12-11',"CORT":'2026-12-11'}},dc,{"days":{}},cfg,'2026-12-11');bw={r['symbol']for r in pd2['bottleneck_watchlist']}
 assert{'4979.TWO',"FORM",'319660.KQ'}<=bw and{"CORT","CRON","IMAX"}.isdisjoint(bw)and next(r for r in pd2['discovery_radar']if r['symbol']=='319660.KQ')['layer']=='advanced_packaging_hbm'
 pf2=tmp_path/'data/cache/active_pool.json';pf2.write_text(json.dumps(pd2,ensure_ascii=False),encoding='utf-8');assert[p['symbol']for p in ir._d(tmp_path,AS_OF).get("3559",[])]==['319660.KQ']
 rpt={'generated_at':'2026-12-11T09:00:00Z',"ranks":[{'ticker':"ELF","rank":13,'score':80.0,'revenue_yoy':0.7},{'ticker':'NVDA',"rank":1,'score':88.0,'revenue_yoy':1.22}]};b2=seal.bottleneck_search_block(ROOT,NOW,report=rpt,path=pf2)
 assert{'4979.TWO','319660.KQ',"FORM",'NVDA'}<=set(b2['items'])and{"CORT","CRON","IMAX","ELF"}.isdisjoint(b2['items'])and b2['items']['4979.TWO'][0]=="T"and b2['items']['319660.KQ'][0]=="R"and b2['items']["FORM"][0]=="P"
 pt=set(top20.pending_targets(top20.load_actions(ROOT/'config/corporate-actions-v1.json',today=NOW.date())));full={**{s:mk_pool(s,75.0,0,cik=None,layer='advanced_packaging_hbm')for s in seal._BNK_SYMS},**{f"DYN{i:02d}":mk_pool(f"DYN{i:02d}",95.0-i*0.2,0,cik=None)for i in range(35)}}
 pff=tmp_path/"apf.json";pff.write_text(json.dumps(dp.pool_doc({'order':[],"moves":{},'entry_codes':{},'entered_on':{}},full,{"days":{}},cfg,'2026-12-11'),ensure_ascii=False),encoding='utf-8');bf=seal.bottleneck_search_block(ROOT,NOW,report=rpt,path=pff)
 assert 'LITE'in pt and seal._BNK_SYMS-pt<=set(bf['items'])and not pt&set(bf['items'])and len(json.dumps(bf,ensure_ascii=False,separators=(",",":")).encode('utf-8'))<=4400
def test_t70_pit_causality():
 f=mk_facts({'Revenues':[100e6*(1+0.1*i)for i in range(8)]},cik=77);r=f['facts']['us-gaap']['Revenues']['units']['USD']
 for a in(date(2025,11,20),date(2026,6,1),AS_OF):assert gu.facts_metrics_bundle({'cik':77,'facts':{'us-gaap':{'Revenues':{'units':{'USD':[*r,{"start":"2026-10-01","end":"2026-12-31","val":9e11,"filed":str(a+timedelta(days=1)),"form":"10-Q"}]}}}}},77,a)[0]==gu.facts_metrics_bundle(f,77,a)[0]
 e0=date(2026,6,30).toordinal()
 for _ in range(60):y=RNG.uniform(-0.5,2.0);b={e0:RNG.uniform(0.3,2.0),e0-365:RNG.uniform(0.3,2.0)};assert gu.deflate_fx_growth(y,e0,365,lambda o:b.get(o,RNG.uniform(0.1,9.0)))==gu.deflate_fx_growth(y,e0,365,b.__getitem__)
 fl={"X":{"kl":[["DELISTING_OR_DEREGISTRATION","2026-12-05"]],"k8":[["2026-12-04","2.01"]]}};assert not dp.pending_released(fl,"X",{"announced_on":"2026-10-01"},"2026-12-01")and dp.pending_released(fl,"X",{"announced_on":"2026-10-01"},"2026-12-05")
def test_ce_v14_04_4():
 f=gu.sticky_rank(["A","B","C"],{"A":77.5,"B":80.0,"C":80.5},top_n=3,buffer=0,min_delta=3.0);assert f['order']==["C","A","B"]and _ok_inv(f['order'],{"A":77.5,"B":80.0,"C":80.5},3.0);d=gu.sticky_rank(["A","B"],{"A":80.0,"B":float("nan"),"C":90.0},top_n=2,buffer=0,min_delta=3.0);assert d['order']==["C","A"]and d["exits"]["B"]=="UNAVAILABLE";l=[f"S{i:02d}" for i in range(18)]
 for _ in range(150):
  e=RNG.sample(l,RNG.randint(0,14));a={s:round(RNG.uniform(30.0,96.0),2)for s in RNG.sample(l,RNG.randint(8,18))};r1=gu.sticky_rank(e,a,top_n=10,buffer=5,min_delta=3.0);r2=gu.sticky_rank(r1['order'],a,top_n=10,buffer=5,min_delta=3.0);assert r1['order']==r2['order'];b=r1['order'];assert _ok_inv(b,a,3.0),(e,a,b)
  g=[s for s in b if s not in e]
  if g:
   c=min(a,key=lambda s:(-a[s],s))
   if c in g:
    assert b[0]==c
 o=dp.load_config();m=lambda s,sc,idx:{'symbol':s,'cik':idx,'name':f"Co{idx}",'market':"US","sic":f"{3500 + idx % 40}",'sic_group':f"{35 + idx % 9}",'layer':None,'industry':"Semi",'score':sc,'basis':'V5_CONTINUOUS','eligible':True,'exit_reason':None,'flags':[],'equity_capture':"NONE","phase":'COMMERCIAL_VALIDATION','yoy':0.5,"quarter":'2026-09-30','ready':True,"wait_reason":None,'why_zh':"",'archetype':sa.ARCHETYPES[idx%5]};j={f"P{i:02d}":m(f"P{i:02d}",82.0-i*0.4,i)for i in range(1,31)};h=dp.advance(None,'2026-12-10',j,0,o);k={**j,"SUPER":m("SUPER",95.0,99)}
 for _ in range(o["rotation"]["confirm_days"]):
  h=dp.advance(h,'2026-12-11',k,0,o)
 assert h['order'][0]=="SUPER"
def test_ce_v14_09_7():
 assert gu.identity_to_yahoo_symbol("RR.","LSE","UK")=="RR.L";assert gu.identity_to_yahoo_symbol("BA.","LSE","UK")=="BA.L";assert gu.identity_to_yahoo_symbol("BBD.B","TSX",'CANADA')=="BBD-B.TO";assert gu.identity_to_yahoo_symbol("XYZ.","TSX",'CANADA')=="XYZ.TO";assert gu.identity_to_yahoo_symbol("A  B","TSX",'CANADA')=="A-B.TO";assert gu.identity_to_yahoo_symbol("ABC/D","TSX",'CANADA')=="ABC-D.TO";assert gu.identity_to_yahoo_symbol("700","HKEX","HK")=="0700.HK";assert gu.identity_to_yahoo_symbol("NOVO B","NASDAQ COPENHAGEN","DENMARK")=="NOVO-B.CO";import build_identity_shards as bis;assert bis.canonical_yahoo_ticker("TSX","XYZ.")=="XYZ.TO";assert bis.canonical_yahoo_ticker("TSX","A  B")=="A-B.TO";assert bis.canonical_yahoo_ticker("TSX","ABC/D")=="ABC-D.TO";assert bis.canonical_yahoo_ticker("HKEX","700")=="0700.HK";assert bis.canonical_yahoo_ticker("LSE","RR.")=="RR.L"
 for a,b in cp.markets_registry().items():
  if a and a==b["canonical_suffix"]:
   for c in b["venues"]:
    assert gu.identity_to_yahoo_symbol("ACME.",c,b['market'])==f"ACME{a}";assert gu.identity_to_yahoo_symbol("ACME.B",c,b['market'])==f"ACME-B{a}"
 for e,d in(("GBp","GBP"),("GBX","GBP"),("GBx","GBP"),("ZAc","ZAR"),("ZAC","ZAR"),("ILA","ILS")):
  assert gu.fx_usd(e,{d:2.0})==pytest.approx(0.02,rel=1e-12)
def test_ce_v14_08_10(tmp_path):
 assert cadence.PUTS_PER_CYCLE==102 and cadence.PUT_LEDGER_CAP==600;lp=tmp_path/"V342State"/"put-ledger.json";lp.parent.mkdir(parents=True,exist_ok=True)
 for _ in range(40):
  e=RNG.choice((240,600));d=RNG.randint(0,e);d0=date(2026,12,RNG.randint(1,10));lp.write_text(json.dumps({'schema':ledger.LEDGER_SCHEMA,'utc_day':d0.isoformat(),"used":d,"cap":e}),encoding="ascii");b=datetime(d0.year,d0.month,d0.day,12,0,tzinfo=timezone.utc);a=d0+timedelta(days=RNG.randint(1,5));c=datetime(a.year,a.month,a.day,1,5,tzinfo=timezone.utc);assert ledger.peek(lp,b)=={'schema':ledger.LEDGER_SCHEMA,'utc_day':d0.isoformat(),"used":d,"cap":e};assert ledger.read(lp,b)=={'schema':ledger.LEDGER_SCHEMA,'utc_day':d0.isoformat(),"used":d,"cap":600};h=ledger.peek(lp,c);f=ledger.read(lp,c);assert h==f=={'schema':ledger.LEDGER_SCHEMA,'utc_day':a.isoformat(),"used":0,"cap":600};g=datetime(2026,11,20,1,0,tzinfo=timezone.utc)
  with pytest.raises(ledger.LedgerDenied):
   ledger.peek(lp,g)
  assert ledger.reserve(lp,c)is True
  with pytest.raises(ledger.LedgerDenied):
   ledger.read(lp,b)
def test_ce_v14_08_11(tmp_path):
 f=seal._deny();assert "("not in seal._clean_ind('半導體製造業（晶圓代工(先進封裝)與測試服務）',f)or seal._clean_ind('半導體製造業（晶圓代工(先進封裝)與測試服務）',f).count("(")==seal._clean_ind('半導體製造業（晶圓代工(先進封裝)與測試服務）',f).count(")")
 for z in("x\ud83d","\ud800半導體\udfff","AI\u202e晶片\u2066\u200b\ufeff","光通訊\x85模組"):
  cu=seal._clean_ind(z,f);assert cu.encode('utf-8')and not any(0xD800<=ord(c)<=0xDFFF or ord(c)in(0x202E,0x2066,0x200B,0xFEFF,0x85)for c in cu)
 y=json.loads((ROOT/"config/denylist-v1.json").read_text(encoding='utf-8'))["words"];aa=["半導體","先進封裝","光通訊","（晶圓(CoWoS",")測試）","(EUV（微影","）設備)","\x07\n","🚀","\ud83d","\udc00","\u202e","\u2066","\u200b",*y[:8]]
 for _ in range(250):
  ae="".join(RNG.choice(aa)for _ in range(RNG.randint(2,10)));b=seal._clean_ind(ae,f);assert isinstance(b.encode('utf-8'),bytes);assert len(b)<=24 and not f.search(b);h=[]
  for ch in b:
   assert ord(ch)>=32 and not(0xD800<=ord(ch)<=0xDFFF)and not(0x7F<=ord(ch)<=0x9F);assert ord(ch)not in(0x200B,0x200E,0x200F,0x202A,0x202E,0x2066,0x2069,0xFEFF)
   if ch in "（(":
    h.append("）"if ch=="（"else ")")
   elif ch in "）)":
    assert h and h.pop()==ch
  assert not h
 l=tmp_path/"active_pool.json";l.write_text(json.dumps({"asof":'2026-12-11',"global_top20":[{'symbol':"MU",'score':91.2,'yoy':3.79,'gross_margin':0.48,'serenity_audit':{'thesis_type':'BOTTLENECK_THESIS'}},{'symbol':"6857.T",'score':84.5,'yoy':0.817,'gross_margin':0.56,'serenity_audit':{'thesis_type':'BOTTLENECK_THESIS'}}],'discovery_radar':[{'symbol':"3363.TWO",'score':78.4,'yoy':0.66,'gross_margin':0.42}],"members":[{'symbol':"SNDK",'score':86.0,'yoy':1.12,'gross_margin':0.846,'serenity_audit':{'thesis_type':'BOTTLENECK_THESIS'}}],}),encoding='utf-8');i=seal.bottleneck_search_block(ROOT,NOW,report={'generated_at':'2026-12-11T09:00:00Z',"ranks":[{'ticker':'NVDA',"rank":1,'score':88.0,'revenue_yoy':1.22}]},path=l);assert i and i["v"]==1 and len(json.dumps(i,ensure_ascii=False).encode('utf-8'))<=4400;assert i['items']["MU"][0]=="T"and i['items']["3363.TWO"][0]=="R"and i['items']["SNDK"][0]=="P";assert not f.search(json.dumps(i,ensure_ascii=False));assert abs(ir._split_adj_ratio(10e8,1e8,14e8,10e8,split_factor=10.0))<1e-9;assert ir._split_adj_ratio(2e8,1e8,10e8,10e8,2e10,1e10)==pytest.approx(1.0,abs=1e-6);assert ir._split_adj_ratio(2e8,1e8,10e8,10e8,1e10,1e10)==pytest.approx(1.0,abs=1e-6);assert ir._split_adj_ratio(2e8,1e8,10e8,10e8)==pytest.approx(1.0,abs=1e-6);assert ir._split_adj_ratio(1.30e8,1e8,14e8,10e8,1.3e10,1.0e10)==pytest.approx(0.30,abs=1e-6);a=tmp_path/"split_rt";(a/"config").mkdir(parents=True,exist_ok=True);(a/'data/cache/sec_pit').mkdir(parents=True,exist_ok=True);(a/"config/corporate-actions-v1.json").write_text('{"schema_version":1,"entries":[]}',encoding='utf-8');gu.write(a/'data/cache/sec_pit',{"v":2,'cik':701,'facts':{'us-gaap':{'WeightedAverageNumberOfDilutedSharesOutstanding':{"units":{"shares":[{"end":'2025-09-30','val':1e8,'filed':"2025-11-01"},{"end":'2025-09-30','val':10e8,'filed':'2026-11-01'},{"end":'2026-09-30','val':10e8,'filed':'2026-11-01'}]}}}}});gu.write(a/'data/cache/sec_pit',{"v":2,'cik':702,'facts':{'us-gaap':{'WeightedAverageNumberOfDilutedSharesOutstanding':{"units":{"shares":[{"end":'2025-09-30','val':1e8,'filed':"2025-11-01"},{"end":'2026-09-30','val':2e8,'filed':'2026-11-01'}]}}}}});x={701:{'val':10e8,"end":'2026-09-30'},702:{'val':2e8,"end":'2026-09-30'}};w={701:{'val':1e8,"end":'2025-09-30'},702:{'val':1e8,"end":'2025-09-30'}};ab=ir.load_split_factors(a,date(2026,12,1),x,w,{701:"SPLT",702:"DILU"});assert ab=={701:10.0};u=ir.load_config();s=[{"industry_id":"semis","name_zh":"半導體","phase":{"phase":'EARLY_VALIDATION'},"strength":80,"quarter":"2026 Q3","signals":[{"signal_id":"P","kind":"PRICE","as_of":'2026-09-30',"direction":"UP","value":12.0,"evidence_family":"bls_ppi","source_url":"https://example.gov/p"}],"member_ciks":[701,702]}];k={"revenue_now":{701:{'val':14e8,'name':"SplitCo"},702:{'val':10e8,'name':"DiluteCo"}},"revenue_prior":{701:{'val':10e8},702:{'val':8e8}},"gross_profit_now":{701:{'val':8e8},702:{'val':5e8}},"gross_profit_prior":{701:{'val':5e8},702:{'val':3e8}},"cost_of_revenue_now":{701:{'val':6e8},702:{'val':5e8}},"cost_of_revenue_prior":{701:{'val':5e8},702:{'val':5e8}},"backlog_now":{701:{'val':9e8},702:{'val':7e8}},"backlog_prior":{701:{'val':6e8},702:{'val':5e8}},"diluted_shares_now":x,"diluted_shares_prior":w,"split_factors":ab};t={};e=ir.rank_companies(s,k,u,date(2026,11,10),{701:"SPLT",702:"DILU"},'2026-09-30',t);assert[r['ticker']for r in e]==["SPLT"]and e[0]["dilution_yoy_pct"]==0.0 and t.get("DILU")=="BROKEN";import publish_sealed_snapshot as pss;j=json.loads((ROOT/"tests/golive/fixtures/kv-prior/k013.bin").read_bytes());p=json.dumps(j,ensure_ascii=False);g=pss.build_view_model_lazy(j,report_body=p,extras={"gt20":{"v":1,"bad":"x\ud83d"},"bnk":i});assert pss.VM_TOP20_KEY in g and pss.VM_COMPANY_KEY in g;d=json.loads(g[pss.VM_TOP20_KEY]);assert "gt20"not in d and d.get("bnk")==i;ad=dp.load_config();n=json.loads((ROOT/'config/thesis-phase-policy-v1.json').read_text(encoding='utf-8'))["thresholds"];m={"price_ok":True,"dv_ok":True};v={"stale":False,'revenue_yoy':0.5,'shares_yoy':0.01};assert dp.gate_reason(v,False,'COMMERCIAL_VALIDATION',m,1.0,n,ad,None)is None
 for o in("THESIS_KILLER_8K_4_02",'LATE_FILING_NOTICE',"TOXIC_FINANCING",'NON_OPERATING_FINANCIAL_SIC'):
  assert dp.gate_reason(v,False,'COMMERCIAL_VALIDATION',m,1.0,n,ad,o)==o
def test_ce_v14_16_23_14(tmp_path):
 from collections import Counter;from unittest.mock import patch as _mp;import build_market_quotes_options as bmq,build_price_shards as bps,v345_collect as vc
 gr,gs=sp.symbols("gr gs",positive=True);gps=(1+gr)/(1+gs)-1;assert sp.simplify(sp.diff(gps,gr))>0 and sp.simplify(sp.diff(gps,gs))<0 and gps.subs({gr:sp.Rational(8,5),gs:sp.Rational(3,10)})>=sp.Rational(7,20)>gps.subs({gr:sp.Rational(2,5),gs:sp.Rational(1,4)})
 with _mp.object(bmq,"universe",lambda:[]),_mp.object(bmq,"_h9",lambda _q:{"us":["MU"],"sweden":{}}),_mp.object(bmq,"_g9",lambda *a:({"price_state":"QUOTED"},"MU",{'weekly':{'unavailable':"x"}},[bmq._4("US","MU",'weekly','READ',expiry='2026-12-18',read=True,two_sided=False),bmq._4("US","MU",'weekly','READ',expiry='2026-12-18',read=True,two_sided=True)])):
  ch_us=bmq.build(NOW,10.0)["collection"]["chain_health"]["US"];assert ch_us["read"]==1 and ch_us["healthy"]==1
 assert bps._F([{'cik':1,"lines":["A"],"bt":True,"own":True}],{"A":{"s":"OK","u":'2026-12-11',"last":'2026-12-11',"term":"LIVE"}})["outcome"]=={"PRICED":1}
 l_cfg=vc.load_config(ROOT);mt=vc.Matcher([{'cik':1,'tickers':['AXTI'],'name':"AXT Inc"},{'cik':9,'tickers':['NVDA'],'name':"NVIDIA Corp"},{'cik':2,'tickers':["DUP"],'name':"Dup A"},{'cik':3,'tickers':["DUP"],'name':"Dup B"}],l_cfg);assert mt._tag('AXTI')==1 and mt._tag("DUP")is None and mt._tag("ZZZZ")is None and mt.drops["AMBIGUOUS"]==1 and mt.drops["UNMAPPED"]==1
 cnt=Counter();vc._o9("<rss><channel><item><title>$AXTI</title></item><item><title>$AXTI</title><pubDate>Wed, 01 Jan 2020 00:00:00 GMT</pubDate></item></channel></rss>","g",mt,NOW,7,cnt,False);assert cnt["NO_TIME"]==1 and cnt["OLD_ITEM"]==1
 m_no2={'ticker':"MU",'expiry':'2027-01-15','suggestions':[],"quote_observation":{"kind":"NO_TWO_SIDED"}};assert bmq._i3(m_no2)
 with _mp.object(bmq,"_j4",lambda *a,**k:bmq.CyclesResult({'weekly':dict(m_no2),'monthly':dict(m_no2)},health=[bmq._4("US","MU",'monthly','READ',expiry='2027-01-15',read=True,two_sided=False)])),_mp.object(bmq,'nasdaq_us_options',lambda *a,**k:bmq.CyclesResult({'weekly':dict(m_no2),'monthly':{'ticker':"MU",'expiry':'2027-01-15','suggestions':[{'strike':130.0}]}},health=[bmq._4("US","MU",'monthly','READ',expiry='2027-01-15',read=True,two_sided=True)])):
  assert bmq._j8("MU",110.0,date(2026,12,16),'2026-12-16T09:05:00Z')['monthly']['suggestions']==[{'strike':130.0}]
 (tmp_path/'data/cache').mkdir(parents=True,exist_ok=True)
 cfg,lim=dp.load_config(),json.loads((ROOT/'config/thesis-phase-policy-v1.json').read_text('utf-8'))["thresholds"];lq={"price_ok":True,"dv_ok":True}
 m_ok={"stale":False,"quarter_end":'2026-09-30','shares_yoy':0.31,'revenue_yoy':1.62,'flags':['OPERATING_LEVERAGE_CONFIRMED']};sev,ef=dp.equity_capture_severity(m_ok,None,False,lim,cfg);assert sev=='MATERIAL_OVERHANG' and 'PER_SHARE_COMPOUNDING_RELIEF' in ef and dp.gate_reason(m_ok,False,None,lq,None,lim,cfg,None,eq_severity=sev)is None
 mk_df=lambda r:({'cik':7,'facts':{'us-gaap':{'WeightedAverageNumberOfDilutedSharesOutstanding':mk_q8([1e7 if i<4 else 1e7*(1+r)for i in range(8)],unit="shares")}}})
 assert dp._dil_psc_ok(mk_df(0.31),'2026-12-11',m_ok,SimpleNamespace(), 'AXTI')is True and dp._dil_psc_ok(mk_df(0.50),'2026-12-11',m_ok,SimpleNamespace(),'AXTI')is False
 for m_bad in({"stale":False,'shares_yoy':0.46,'revenue_yoy':3.0,'flags':['OPERATING_LEVERAGE_CONFIRMED']},{"stale":False,'shares_yoy':0.25,'revenue_yoy':0.40,'flags':['OPERATING_LEVERAGE_CONFIRMED']}):
  assert dp.equity_capture_severity(m_bad,None,False,lim,cfg)[0]=="DESTROYED"and dp.gate_reason(m_bad,False,None,lq,None,lim,cfg,None)=="DILUTION_BLOCK"
 assert dp.check_filing_killers(None,{"kl":[['LATE_FILING_NOTICE','2026-12-04','NT 10-Q']]},AS_OF,cfg,periodic_filed='2026-12-09',quarter_end='2026-10-26',periodic_form='10-Q')[0]is None
 assert dp.check_filing_killers(None,{"kl":[['LATE_FILING_NOTICE','2026-12-04',"NT 10-K"]]},AS_OF,cfg,periodic_filed='2026-12-09',quarter_end='2026-10-26',periodic_form='10-Q')[0]=='LATE_FILING_NOTICE'
 assert dp.check_filing_killers(None,{"kl":[['LATE_FILING_NOTICE','2026-12-04',"NT 10-K"]]},AS_OF,cfg,periodic_filed='2026-12-09',quarter_end='2026-10-26',periodic_form="10-K")[0]is None
 assert dp.check_filing_killers(None,{"kl":[['LATE_FILING_NOTICE','2026-12-04','NT 10-Q']]},AS_OF,cfg,periodic_filed='2026-12-09',quarter_end=None,periodic_form='10-Q')[0]=='LATE_FILING_NOTICE'
 assert dp.check_filing_killers(None,{"kl":[['LATE_FILING_NOTICE',"2026-06-04",'NT 10-Q'],['LATE_FILING_NOTICE','2026-12-04','NT 10-Q']]},AS_OF,cfg,periodic_filed='2026-12-09',quarter_end='2026-10-26',periodic_form='10-Q')[0]=='LATE_FILING_NOTICE'
 qv=[100e6,105e6,110e6,115e6,102e6,108e6,118e6,156e6];inf_f={'cik':5,'facts':{'us-gaap':{'Revenues':mk_q8(qv),'GrossProfit':mk_q8([0.30*v if i<4 else 0.36*v for i,v in enumerate(qv)]),"OperatingIncomeLoss":mk_q8([0.12*v for v in qv])}}};im,irs=gu.facts_metrics_bundle(inf_f,5,AS_OF)
 assert dp.check(inf_f,im,None,AS_OF,cfg,rev_series=irs,sic="6199",has_verified_layer=False)[0]=='NON_OPERATING_FINANCIAL_SIC'
 q_res,q_fl=dp.check(inf_f,im,None,AS_OF,cfg,rev_series=irs,sic="6199",has_verified_layer=True,text="power data center");assert q_res is None and 'INFLECTION_BRIDGE_CONFIRMED' in q_fl
 rd_c={'AXTI':{'symbol':'AXTI','market':"US",'name':"AXT",'currency':'USD','score':12.65,'yoy':1.626,'gross_margin':0.32,'shares_yoy':0.31,'archetype':'HARDWARE_SUPPLY_BOTTLENECK','industry':"矽光子",'equity_capture':'MATERIAL_OVERHANG','revenue_ttm_usd':1.71e8,'liquidity':{"dv":1e7},"lead":True,'layer':"silicon_photonics_compound_semi",'flags':['OPERATING_LEVERAGE_CONFIRMED','PER_SHARE_COMPOUNDING_RELIEF'],'exit_reason':'REVENUE_TTM_BELOW_MIN','basis':'V5_CONTINUOUS','ready':True,'eligible':False},"SOFT":{'symbol':"SOFT",'cik':2,'why_zh':"","sic":"7372",'sic_group':"73",'market':"US",'name':"SoftCo",'currency':'USD','score':55.0,'yoy':0.55,'gross_margin':0.78,'shares_yoy':0.02,'archetype':"ENTERPRISE_RECURRING_MOAT",'industry':"企業軟體",'equity_capture':"NONE",'revenue_ttm_usd':1.8e8,'liquidity':{"dv":2e7},"lead":False,'layer':None,'flags':['FCF_POSITIVE_CONFIRMED'],'exit_reason':'REVENUE_TTM_BELOW_MIN','basis':'V5_CONTINUOUS','ready':True,'eligible':False},"POWL":{'symbol':"POWL",'cik':1,'why_zh':"","sic":"3612",'sic_group':"36",'market':"US",'name':"Powell",'currency':'USD','score':56.5,'yoy':0.331,'gross_margin':0.35,'shares_yoy':0.01,'archetype':'HARDWARE_SUPPLY_BOTTLENECK','industry':"電網",'equity_capture':"NONE",'revenue_ttm_usd':1.25e9,'liquidity':{"dv":3e7},"lead":False,'layer':"grid_transformers_switchgear",'flags':['INFLECTION_BRIDGE_CONFIRMED',"ORDER_PREPAY_LEADING",'FCF_POSITIVE_CONFIRMED'],'exit_reason':None,'basis':'V5_CONTINUOUS','ready':True,'eligible':True}};rdr=dp.discovery_radar(rd_c,set(),cfg);assert{r['symbol']for r in rdr}=={'AXTI',"POWL","SOFT"}and{r['symbol']:r['score']for r in rdr}['AXTI']==12.65
 pdoc=dp.pool_doc({'order':["POWL","SOFT"],"moves":{},'entry_codes':{"POWL":'INITIAL',"SOFT":'INITIAL'},'entered_on':{"POWL":'2026-12-11',"SOFT":'2026-12-11'}},rd_c,{"days":{}},cfg,'2026-12-11');assert{r['symbol']for r in pdoc['discovery_radar']}=={'AXTI'};p_f=tmp_path/"ap.json";p_f.write_text(json.dumps(pdoc),encoding='utf-8');bnk=seal.bottleneck_search_block(ROOT,NOW,path=p_f);assert bnk and 'AXTI' in bnk['items']and "POWL"in bnk['items']
def test_ce_v14_29_33_16(tmp_path,monkeypatch):
 import os,build_market_quotes_options as bmq,v345_collect as vc;sk,cm=[],[];t=datetime(2026,12,11,4,20,tzinfo=timezone.utc);iso=lambda h:(NOW-timedelta(hours=h)).strftime("%Y-%m-%dT%H:%M:%SZ")
 assert gu._ck_eval(range(2500),lambda s:-s,sk.append)=={s:-s for s in range(2500)}and[len(p)for p in sk]==[1000,1000,500]
 [monkeypatch.setattr(vc,k,v)for k,v in(("run_all",lambda*a,**k:{"results":[],"failed":0}),("refresh_dynamic_pool",lambda*a,**k:"OK"),("heal_stale_caches",lambda*a,**k:{}),("refresh_revenue_consensus",lambda*a,**k:"OK"),("stale_lines",lambda*a:[]))];monkeypatch.setattr(vc.cadence,"append_run_log",lambda*a:None);monkeypatch.setattr(rcq,"run",lambda*a:"OK")
 with __import__("contextlib").redirect_stdout(so:=__import__("io").StringIO()):rc=vc.main(["--runtime-root",str(ROOT)])
 assert rc==0 and{"pool","failed"}<=set(oj:=json.loads(so.getvalue().splitlines()[-1]))and "serenity"not in oj;monkeypatch.undo()
 assert[vc._a[k]["refresh_hours"]for k in("sec_filings","prices_fx","nonus_revenue",'macro_industry',"identity_shards","zh_names")]==[4.0,6.0,8.0,8.0,24.0,48.0]and(vc._a["sec_filings"]["max_age_hours"],vc._a['sec_universe']["max_age_hours"],vc._D,vc._H,bmq._e1)==(72.0,72.0,8.0,12.0,12)
 [vc.write_stamped_cache(tmp_path,k,{},now=t-timedelta(hours=17 if k=='macro_industry' else vc._a[k]["refresh_hours"]),max_age_hours=99.0)for k in vc.COLLECTOR_ORDER if k!='sec_universe'];monkeypatch.setattr(vc,"rights_gate",lambda*a:["x"]);od=lambda**k:[x["collector"]for x in vc.run_all(tmp_path,now=t,**k)["results"]];pr=('macro_industry',"prices_fx","leopold_13f",'sec_universe')
 assert od()==[*pr,*(k for k in vc.COLLECTOR_ORDER if k not in pr)]and od(collectors=vc.COLLECTOR_ORDER[::-1])==list(vc.COLLECTOR_ORDER[::-1])
 vc.write_stamped_cache(tmp_path,'sec_universe',{},now=t-timedelta(hours=5),max_age_hours=72.0);assert not vc.overdue(tmp_path,'sec_universe',t)and od()[0]=='macro_industry'
 ps,rc=tmp_path/"data/cache/price_shards_latest.json",tmp_path/"data/cache/revenue_consensus_quarterly.json";monkeypatch.setattr(vc,"rights_gate",lambda*a:[]);run=lambda cmd,*a:cm.append(cmd)or 0
 for h,n in((7,0),(9,1)):ps.write_text(json.dumps({'generated_at':iso(h)}));vc.heal_stale_caches(tmp_path,NOW,runner=run,tw_bulk=lambda d:{});assert len(cm)==n
 for h,n in((11,"SKIPPED_FRESH"),(13,"OK")):rc.write_text("{}");os.utime(rc,(NOW.timestamp()-h*3600,)*2);assert vc.refresh_revenue_consensus(tmp_path,NOW,runner=run)==n
 ub=tmp_path/"u.json";monkeypatch.setattr(bmq,"_j0",lambda e:{"us":["NEW"],"sweden":{}})
 for h,n in((11,"A"),(13,"NEW")):ub.write_text(json.dumps({'schema':"v213-options-universe-v1",'generated_at':iso(h),"us":["A"],"sweden":{"B.ST":1}}));assert bmq._h9(NOW,ub)["us"]==[n]
def test_a15_v1450(tmp_path,monkeypatch):
 import subprocess as sb,tomllib,build_market_quotes_options as mq,v342_cycle as cy,v345_collect as vc;M=monkeypatch.setattr;rt=tmp_path/"V213Runtime";pb=rt/"data/v342-publication";pb.mkdir(parents=True);t=datetime(2026,12,17,1,1,tzinfo=timezone.utc);ledger.init(ledger.ledger_path(rt),t);ledger.enable(rt,t);k=[];cs=pb/"cadence-state.json";mk=pb/"slot-retry.json";lg=lambda:(pb/"run.log").read_text()
 for a,b in dict(runtime_root=lambda*_:rt,config=lambda*_:{},real_options=lambda _,**w:0,real_macro=lambda _,**w:0,real_assemble=lambda _:pb,valid_plan=lambda*_:({},"x",48),actual_sync=lambda r,u:k.append("sync")or{"status":"PUBLISHED_READBACK_CONFIRMED","pointer_state":"READBACK_CONFIRMED"}).items():M(cy,a,b)
 def bm(_):raise sb.TimeoutExpired("x",600)
 run=lambda h,f:(M(cy,"real_refresh",f),M(cy.clock,"now",lambda:t.replace(hour=h)),cy.cycle(root=rt,now=t.replace(hour=h,minute=h%8)))[-1]
 with pytest.raises(sb.TimeoutExpired):run(1,bm)
 assert json.loads(mk.read_text())=={"utc_day":"2026-12-17","hour":1}and run(1,bm)["status"]=="DUPLICATE_SCHEDULED_SLOT"and "\tstep\trefresh\tFAILED:s=0"in lg()and run(2,lambda _:k.append("r"))["status"]=="PUBLISHED_READBACK_CONFIRMED"and k==["r","sync"]and not mk.exists()
 st=cadence.read_state(cs,t);assert(st["scheduled_slots"],st["recovery_count"],run(3,bm)["status"])==([1],1,"OUTSIDE_PUBLICATION_WINDOW")
 for h in(9,10):
  with pytest.raises(sb.TimeoutExpired):run(h,bm)
 assert not mk.exists()and run(11,bm)["status"]=="OUTSIDE_PUBLICATION_WINDOW"and cadence.read_state(cs,t)["recovery_count"]==2
 with pytest.raises(sb.TimeoutExpired):run(17,bm)
 assert mk.exists()and run(18,bm)["status"]=="OUTSIDE_PUBLICATION_WINDOW"
 cy.refresh_step_log(rt,"STEP zh_names exit=0 seconds=3\r\nSTEP bottleneck_v3 exit=1 seconds=601\n");assert "\trefresh\tbottleneck_v3\texit=1:s=601"in lg()
 sys.path.insert(0,str(ROOT/"tools/golive"));import render_worker_config as rw;assert tomllib.loads((ROOT/"cloud/wrangler.v342.production.template.toml").read_text("utf-8"))["vars"]["V21_HEARTBEAT_ALERT_ENABLED"]=="true"and "V21_HEARTBEAT_ALERT_ENABLED"not in(*rw.LIVE_WINS,*rw.CARRY)and "LINE_FREE_PUSH_POLICY"in rw.CARRY
 c=lambda s,ld,ly:{"score":70.0-10*ld,"basis":"V5_CONTINUOUS","revenue_ttm_usd":1e8,"liquidity":{"dv":1e7},"lead":ld,"layer":ly,"flags":["FCF_POSITIVE_CONFIRMED"]};assert[r["symbol"]for r in dp.discovery_radar({"A":c("A",1,"L"),"B":c("B",0,None),"D":{**c("D",1,None),"score":40.0}},set(),dp.load_config())]==["B","A"]
 n=datetime(2026,12,18,3,tzinfo=timezone.utc)
 w=lambda f,d:cp.atomic_write_json(rt/"data/cache"/f,d,fsync_dir=False);(rt/"data/cache").mkdir();w("serenity_signals_latest.json",{"source":{"retrieval_status":"FRESH"}});assert vc.stale_lines(rt,n)==[]
 w("serenity_signals_latest.json",{"source":{"retrieval_status":"DEAD"}});w("active_pool.json",{"generated_at":"2026-12-17T18:00:00Z"});assert vc.stale_lines(rt,n)==["STALE active_pool: generated 2026-12-17T18:00"]and cp.pool_stale({"generated_at":"2026-12-17T20:00:00Z"},n)is None and(cp.pool_stale({"asof":"2026-12-16"},n),cp.pool_stale({},n))==("2026-12-16","2026-12-18")
 import publish_sealed_snapshot as pv;R=json.loads((ROOT/"tests/golive/fixtures/kv-prior/k013.bin").read_bytes());vb=lambda **k:json.loads(pv.build_view_model_lazy(R,report_body="x",**k)[pv.VM_TOP20_KEY]);M(pv,"VM_BLOB_MAX_BYTES",len(json.dumps(vb(),separators=(",",":")).encode())+80);q=vb(extras={"pst":"2026-12-17T18:00","gt20":{"x":"y"*99999}});assert q["pst"]=="2026-12-17T18:00"and "gt20"not in q;monkeypatch.undo()
 z={"score":50.0,"yoy":0.6,"archetype":"HARDWARE_SUPPLY_BOTTLENECK"};w("active_pool.json",{"asof":"2026-12-17","discovery_radar":[{"symbol":"MU","revenue_ttm_usd":9e8,"score":60.0},{**z,"symbol":"RR","filings_unscreened":True}],"bottleneck_watchlist":[{**z,"symbol":"ZZ","wait_reason":"COLD_START_FILINGS_UNSCREENED"}]})
 assert "sd"not in seal.discovery_radar_block(rt,n)and[seal.bottleneck_search_block(rt,n)["items"][x][j]for x,j in(("ZZ",5),("RR",0),("RR",5))]==[seal.UNSCREENED_ZH,"R",seal.UNSCREENED_ZH]and dp._bw_rows({"ZZ":{**z,"eligible":True,"filings_unscreened":True}})[0]["wait_reason"]=="COLD_START_FILINGS_UNSCREENED"
 v=lambda a,b,c=1e8:{1:{'val':a},2:{'val':b},3:{'val':c}};fr={"revenue_now":{i:{'val':2e8,'name':"N"}for i in(1,2,3)},"revenue_prior":v(1e8,1e8),"gross_profit_now":v(1.2e8,1.2e8,1.2e8),"gross_profit_prior":v(5e7,5e7,5e7),"operating_income_now":v(2e7,2e7,2e7),"operating_income_prior":v(1e7,1e7,1e7),"diluted_shares_now":v(1.3611e8,1.2337e8,1.01e8),"diluted_shares_prior":v(1e8,1e8),"split_factors":{}}
 sg=lambda i,kd,x:{"signal_id":i,"kind":kd,"as_of":"2026-09-30","value":x,"evidence_family":"sec_issuer","source_url":"https://www.sec.gov/x"};rows=[{"industry_id":"q","name_zh":"Q","phase":{"phase":'EARLY_VALIDATION'},"strength":80,"quarter":"2026 Q3","signals":[{**sg("P","PRICE",12.0),"direction":"UP","evidence_family":"bls_ppi"}],"member_ciks":[1,2,3]}]
 rk=lambda f:[r["ticker"]for r in ir.rank_companies(rows,f,ir.load_config(),date(2026,11,10),{1:"IONQ",2:"RKLB",3:"OK"},"2026-09-30",{})];assert rk(fr)==["OK"]and rk({**fr,"atm_caps":{"OK":55.0}})==[]and rk({**fr,"atm_caps":{"OK":10.0}})==["OK"]
 assert vc._a["tw_regulatory"]["max_age_hours"]>=8 and vc.overdue(tmp_path,"tw_regulatory",n)and vc.us_close_boundary(n.replace(hour=22))==n.replace(hour=21)
 def bm(**_):raise RuntimeError
 for h,ok in((20,0),(21,1)):
  w("prices/latest.json",{"generated_at":f"2026-12-17T{h}:30:00Z","symbols":{}})
  with(pytest.raises(RuntimeError)if not ok else __import__("contextlib").nullcontext()):assert vc.collect_prices_fx_job(rt,n.replace(hour=0),collect=bm)["status"]=="SKIPPED_FRESH"
 g=[];vc.collect_macro_industry(rt,n,runner=lambda m,*a:g.append(m)or 1);assert g[0][g[0].index("--if-older-than-hours")+1]=="0"
 assert cp.deep_reports({"generated_at":"2026-11-26T02:32:29Z","reports":{"A":1}})=={}
 M(mq,"ROOT",tmp_path);pytest.raises(OSError,mq.pending_deals);monkeypatch.undo();M(top20,"pending_targets",lambda d:{});u=mq.universe();M(top20,"pending_targets",lambda d:{u[0]:1});assert mq.universe()==u[1:]
 (tmp_path/"lc/data/cache").mkdir(parents=True);(tmp_path/"lc/data/cache"/dp.POOL_FILE).write_text(json.dumps({"members":[{"symbol":"X","lifecycle":"ACTIVE"}]}),encoding="utf-8");M(dp,"_eval_1d",lambda*a:{});assert "lifecycle"not in dp.refresh_numbers(SimpleNamespace(cfg=dp.load_config(),records={}),"2026-12-17",tmp_path/"lc")["members"][0];monkeypatch.undo()
 nr=tmp_path/"nr";nc=vc.load_config(ROOT);nc={**nc,**{k:{**nc[k],"feeds":{f:{**v,"enabled":False}for f,v in nc[k]["feeds"].items()}}for k in("rss","sec")}};vc.write_stamped_cache(nr,"news_radar",{"heat":[{"cik":c,"gate_ok":True,"first_seen":"2026-12-17","sources":s}for c,s in((1,["google_news","serenity"]),(2,["sec_8k","serenity"]),(3,["a","b"]))],"sources":{"serenity":{}}},now=n,max_age_hours=12.0);(nr/"data/cache/active_pool.json").write_text(json.dumps({"members":[{"cik":1,"symbol":"A","rank":1},{"cik":2,"symbol":"B","rank":2}]}),encoding="utf-8")
 assert dp.Inputs(nr).news_radar_ciks=={2,3}
 assert vc.collect(nr,n,config=nc)["status"]!="SKIPPED_FRESH"and vc.collect(nr,n,config=nc)["status"]=="SKIPPED_FRESH"
 assert not hasattr(vc,"_serenity_post")and not hasattr(vc,"_refresh_serenity_signals")and "serenity"not in vc.load_config(ROOT)and[r["cik"]for r in vc.heat_rows({"serenity|a|1":"2026-12-17","sec_8k|b|2":"2026-12-17"},9)[0]]==[2]
