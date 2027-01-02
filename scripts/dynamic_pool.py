#!/usr/bin/env python3
from __future__ import annotations;
_Af,_GA=isinstance,getattr;import argparse,copy,functools,hashlib,itertools,json,marshal,math,os,re,sys,threading;from contextlib import nullcontext;from functools import cached_property;from datetime import date,datetime,timedelta,timezone;from pathlib import Path;from statistics import median;SCRIPT_DIR=Path(__file__).resolve().parent;sys.path.insert(0,str(SCRIPT_DIR))if str(SCRIPT_DIR)not in sys.path else None;import core_primitives as cp;_DO,_FF,_PF,_TC=cp._day_ord,cp.finite_float,cp.pos_float,cp.try_call;_utd=lambda:datetime.now(timezone.utc).date();_PC=cp.py_cat();Z_=_PC['sm_dp_z'].split('\n');_A,_B,_E,_G,_I,_J,_K,_L,_M,_N,_O,_P,_R,_S,_T,_V,_W,_Y,_av,_aw,_ay,_az,_aA,_aB,_aC,_aD,_aE,_aF,_aG,_aH,_aI,_aJ,_aK,_aL,_aM,_aN,_aO,_aP,_aQ,_aR,_aS,_aT,_aU,_aV,_aW,_aX,_aY,_a0,_a2,_a3,_a4,_a5,_a6,_a7,_a8,_a9,_ba,_bb,_bc,_bd,_be,_bf,_bg,_bh,_bi,_bj,_bk,_bl,_bm,_bn,_bo,_bp,_bq,_br,_bs,_bt,_bu,_bv,_bw,_bx,_by,_bz,_bA,_bB,_bC,_bD,_bE,_bF,_bG,_bH,_bI,_bJ,_bK,_bL,_bM,_bN,_bO,_bP,_bQ,_bR,_bS,_bT,_bU,_bV,_bW,_bX,_bY,_bZ,_b0,_b1,_b2,_b3,_b4,_b6,_b7,_b8,_b9,_ca,_cb,_cc,_cd,_ce,_cf,_cg,_ch,_cj,_ck,_cl,_cm,_cn,_co,_cp,_cq,_cr,_cs,_cu,_cv,_cw,_cx,_cy,_cz,_cA,_cB,_cC,_cD,_cE,_cF,_cG,_cH,_cI,_cJ,_cK,_cL,_cM,_cN,_cO,_cP,_cQ,_cR,_cS,_cT,_cV,_cW,_cX,_cY,_cZ,_c0,_c1,_c2,_c3,_c5,_c6,_c7,_c8,_c9,_da,_db,_dc,_de,_df,_dh,_di,_dj,_dk,_dl,_dm,_dn,_do,_dp,_dq,_dr,_ds,_K14,_K18,_K35,_K45,_U17,_U36,_U38,_U5,_U6,_U9,_q0,_q1,_q3,_a1=Z_[321],'val','score','end','days',Z_[322],'yoy',Z_[258],'order',Z_[259],Z_[296],'flags',Z_[441],'market','gross_margin','phase','name',Z_[260],'facts','unit',Z_[442],'layer','gates','sic',Z_[170],'cache','ready',Z_[148],Z_[261],'config',Z_[98],Z_[443],'basis',Z_[126],'top_n','stale',Z_[461],'exited','asof','size',Z_[171],Z_[208],Z_[209],Z_[262],Z_[297],Z_[444],Z_[263],'units','cash',Z_[172],Z_[323],Z_[462],Z_[463],Z_[464],'ubd',Z_[61],Z_[69],Z_[149],Z_[80],Z_[229],Z_[264],Z_[265],Z_[324],Z_[325],Z_[445],Z_[465],Z_[466],Z_[467],'cap_s','pit_u','names','_bst','_pcx',Z_[35],Z_[117],Z_[127],Z_[128],Z_[90],Z_[173],Z_[210],Z_[266],Z_[298],Z_[446],Z_[468],Z_[267],Z_[469],'gp_run','phases','dv_ok','pq_gw','start','meta','rank','form','_nsl',Z_[38],Z_[81],Z_[91],Z_[99],Z_[100],Z_[107],Z_[108],Z_[118],Z_[129],Z_[130],Z_[131],Z_[150],Z_[151],Z_[152],Z_[174],Z_[175],Z_[211],Z_[230],Z_[231],Z_[268],Z_[269],Z_[299],Z_[300],Z_[301],Z_[302],Z_[303],Z_[304],Z_[326],Z_[447],Z_[448],Z_[470],Z_[471],Z_[472],Z_[473],Z_[474],Z_[475],Z_[476],Z_[477],'loaded','streak','schema','buffer','_ns_fa','%Y%m%d','sector',Z_[12],Z_[1],Z_[22],Z_[30],Z_[36],Z_[4],Z_[62],Z_[63],Z_[64],Z_[70],Z_[71],Z_[72],Z_[48],Z_[109],Z_[110],Z_[132],Z_[133],Z_[153],Z_[47],Z_[154],Z_[155],Z_[176],Z_[177],Z_[178],Z_[179],Z_[180],Z_[212],Z_[213],Z_[214],Z_[215],Z_[216],Z_[217],Z_[232],Z_[233],Z_[234],Z_[235],Z_[236],Z_[237],Z_[270],Z_[271],Z_[272],Z_[273],Z_[274],Z_[275],Z_[276],Z_[277],Z_[278],Z_[305],'fcf_margin',Z_[306],Z_[307],Z_[308],'filed',Z_[181],Z_[478],Z_[309],'cash_i',Z_[11],Z_[134],'data','cik','rows',Z_[92],Z_[449],Z_[218],Z_[55]
if 1:_C,_D,_F,_H,_Q,_U,_X,_Z,_0,_1,_2,_3,_4,_5,_6,_7,_8,_AA,_AB,_AC,_AE,_AF,_AG,_AH,_AI,_AJ,_AK,_AL,_AM,_AN,_AS,_AT,_AU,_AV,_AW,_AX,_AY,_AZ,_Aa,_Ab,_Ac,_Ad,_Ae=_PC['sm_dp_t0'].split('\n')
ROOT=SCRIPT_DIR.parent;CONFIG,POLICY,ACTIONS,POOL_FILE,LEDGER_FILE,SCHEMA,ENTRY_CODES=ROOT/_aH/Z_[93],ROOT/_aH/Z_[41],ROOT/_aH/_cE,Z_[135],Z_[65],Z_[182],(_AU,_AL,_Ad);_k=frozenset((_8,_AH,_1,_X,_0,_AV,_AC,_AA,Z_[183],Z_[82]));_CAP_TAGS=(_by,((_a6,Z_[24]),(_bg,Z_[17]))),(_bx,((_a6,Z_[101]),(_a6,Z_[34]),(_bg,Z_[15])));_pos_finite,canon,atomic_write,_STAT_CACHE=lambda v:_PF(v)is not None,lambda value:cp.canon_bytes(value,newline=True),cp.atomic_write_bytes,{};_BF_NUM=("roic","iroic",_c0,Z_[59],Z_[33],Z_[219],Z_[60],Z_[6],Z_[2],Z_[3]);load_config=lambda p=CONFIG:copy.deepcopy(v)if(v:=cp.stat_memo(Path(p),_STAT_CACHE,16,cp.rjson))is not None else cp.rjson(Path(p))
def _buffett_fields(m,fx,ru,fb=None):
 o={};fx,fb=_PF(fx),_PF(fx if fb is None else fb);g=lambda k:_FF(m.get(k));sd,ld,td,ie,eq,ta=g(_bY),g(_b1),g(Z_[314]),g(_cO),g(Z_[328]),g(_c8);c=g(Z_[220]);ic=g(Z_[197]);b=(v+(g(_cI)or 0.))if(v:=g(_a2))is not None else None;q=set(m.get(_P)or());a=bool(m.get(Z_[332])or m.get(_J)==Z_[13]or str(m.get(_aB)or m.get(_aA)or"")[:2]in("60","61","62","63","64","65","67"));d=cp.resolve_total_debt(td,sd,ld,ie,eq,ta,g(Z_[106]),a);rv=g("roic")
 if rv is None and c is not None and ic is not None:rv=_FF(c*.79/ic)if ic>0 else cp.operating_roic_fallback(ic,d,eq,b,c,g(_Y)or g(Z_[42]))
 if rv is not None:o["roic"]=round(rv,4)
 f=None if a else g("iroic")
 if f is None and not a:
  if Z_[19]in m:f=cp.calc_iroic(c,g(Z_[19]),g("ic_op")if"ic_op"in m else(cp.op_ic(d,eq,b,g(_Y)or g(Z_[42]))if b is not None and d is not None else ic),g(Z_[5]),g(_Y)or g(Z_[42]),g(Z_[198]),eq,g(Z_[83]),a)[0]
  elif ic is not None and(l:=g(Z_[5]))is not None and l>0 and(s:=ic-l)>.05*l and c is not None and(ep:=g(Z_[120]))is not None:f=_FF(.79*(c-ep)/s)
 if f is not None:o["iroic"]=round(f,4)
 if(v:=g(_c0))is not None and fx and(u:=_FF(v*fx))is not None:
  o[_c0]=u
  if _PF(ru)and(om:=_FF(u/ru))is not None:o[Z_[59]]=round(om,4)
 if b is not None and fb and d is not None and(nc:=_FF((b-d)*fb))is not None:o[Z_[33]]=round(nc,2)
 if _PF(e:=m.get(Z_[329]))and _PF(p:=m.get(Z_[121]))and(eg:=_FF(e/p))is not None:o[Z_[219]]=round(eg,2)
 if(v:=g(Z_[60]))is not None:o[Z_[60]]=round(v,2)
 n=Z_[9]in q;h=None if a or n else g(Z_[6])
 if h is None and not(a or n):h=cp.calc_gpa(r if(r:=g(Z_[239]))is not None else g(Z_[143]),ta,g(_Y)or g(Z_[42]),a,n)
 if h is not None:o[Z_[6]]=round(h,4)
 qr=Z_[10]in q;i,j=(None,None)if qr else(g(Z_[2]),g(Z_[3]))
 if not qr and i is None and j is None and(mc:=_PF(m.get(Z_[39])or m.get(Z_[192])))and fx:i,j=cp.calc_yields(g(_by),g(_bx),g(_a5),mc,fx,False,g(_O))
 if i is not None:o[Z_[2]]=round(i,4)
 if j is not None:o[Z_[3]]=round(j,4)
 return o
_UG_RE,_JD_RAW=re.compile(Z_[361]),json.JSONDecoder().raw_decode
@functools.lru_cache(maxsize=64)
def _tag_re(t):return re.compile(rf'"{re.escape(t)}"\s*:\s*\{{')
_dattr=lambda o,a,d=None:v if _Af(v:=_GA(o,a,None),dict)else{}if d is None else d;_ah=lambda b,tags:{t:_JD_RAW(a,m.end()-1)[0]for t in tags if(m:=_tag_re(t).search(a,g.end()))}if(g:=_UG_RE.search(a:=b.decode()))else{}
def _f4_cluster(ax,c,a):
 b=(ax or{}).get("f4")if _Af(ax,dict)else None
 if not b:return False
 bu,su,ps,sn=0.,0.,set(),set()
 for r in b:
  if not(_Af(r,(list,tuple))and len(r)>=6):continue
  td,cd,sh,d,e=str(r[0])[:10],str(r[1]),_FF(r[2]),_FF(r[3])or 0.,bool(r[4])
  if e or d<=0. or not a<=td<=c:continue
  ok=str(r[6]).strip().upper()if len(r)>6 and r[6]else""
  if not ok:continue
  dk=ok,td,cd,round(sh or 0.,4)
  if dk in sn:continue
  sn.add(dk)
  if cd=="P":bu+=d;ps.add(ok)
  elif cd=="S":su+=d
 return len(ps)>=2 and bu>su
def pending_released(c,s,v,b):
 ok,a=lambda r:_Af(r,(list,tuple))and len(r)>=2,str(v.get(Z_[86])or"")
 if not _Af(fr:=(c or{}).get(str(s or"").upper()),dict)or not any(ok(r)and str(r[0])==_4 and str(r[1])<=b for r in fr.get("kl")or()):return False
 if v.get(Z_[223],_AE)==_AE and"."not in str(s):return any(ok(r)and a<str(r[0])<=b and{"2.01","3.01","5.01"}&{i.strip()for i in str(r[1]).split(",")}for r in fr.get("k8")or())
 return any(ok(r)and a<str(r[0])<=b and r[1]is True for r in fr.get(Z_[489])or())
def filed_targets(filings,doc,day):
 b={str(e[Z_[26]]).upper()for e in doc[Z_[160]]if e.get("kind")!=Z_[244]};c={}
 for s,r in filings.items():
  if not _Af(r,dict)or s in b:continue
  me=r.get("me")or();d=max((x[0]for x in me if x[1]in(Z_[353],Z_[123])and x[0]<=day),default="");a=[x for x in(r.get("mt"),r.get("ml"))if x]+[["8-K",x[0],x[2],1]for x in me if x[1]=="SIGNED"and not((ml:=r.get("ml"))and not ml[-1]and ml[1]>=x[0])and(r.get("mt")or ml or _DO(day)-_DO(x[0])<=150)];a=[x for x in a or[[*x[:3],1]for x in r.get("ma")or()if x[0]in(Z_[497],Z_[498],Z_[499])and not any(y[0]=="S-4"for y in r["ma"])]if str(x[1])>d]
  if any(x[3]and str(x[1])<=day for x in a):c[s]={Z_[86]:min(str(x[1])for x in a)}
 return c
def _joined(a,b,cik):
 if not a:return b
 c={**a,**(b or{}),_U6:cik,_av:{}}
 for h in(a,b or{}):
  for i,d in(h.get(_av)or{}).items():
   for j,e in d.items():
    for f,g in(e.get("units")or{}).items():c[_av].setdefault(i,{}).setdefault(j,{"units":{}})["units"].setdefault(f,[]).extend(g)
 return c
class Inputs:
 def __init__(self,root,tw_dir=None,cfg=None,bars_overlay=None,fast_cache_dir=None):import global_universe as gps;self.root,self.cfg=Path(root),cfg or load_config();d=self.root/_U5/_aD;a=lambda name:gu.cache_doc(self.root,f"cache/{name}");self.records,self.filings=a(Z_[56]).get(_a7,{}),a(Z_[67]).get(_a7,{});self.bars_dir,self.facts_dir,self.pit_dir,self.bars_overlay=d/Z_[162]/"bars",self.root.parent/"Cache"/Z_[401]/"ciks",self.root.parent/"Cache"/Z_[485],Path(bars_overlay)if bars_overlay else None;self.fast_dir,self._fast_explicit,self._pec,self._tails=gu.pec_dir(self.root,fast_cache_dir),bool(fast_cache_dir or os.environ.get("II_FAST_CACHE_DIR")),None,{};e=a(Z_[50]);self.nonus_bases_full={str(k).upper():v for k,v in(e.get("bases")or{}).items()if _Af(v,dict)};self.tw_months={str(k).upper():v for k,v in(e.get(Z_[354])or{}).items()if _Af(v,dict)};self.nonus_bases=set(self.nonus_bases_full);g=a(Z_[113]);self.fx_rates={_AM:1.}|{str(c).upper():float(i[_da])for c,i in((g.get("fx")or{}).get("rates")or{}).items()if _Af(i,dict)and _pos_finite(i.get(_da))};self.price_currencies={str(s).upper():str(i[_aJ]).strip()for s,i in(g.get(_bC)or{}).items()if _Af(i,dict)and _Af(i.get(_aJ),str)and str(i.get(_aJ)).strip()};self.global_identity,self.global_identity_counts=gu.load_global_identity_roster_file(d/Z_[43]);self.news_radar_ciks={int(r[_U6])for r in a(Z_[77]).get("heat")or[]if _Af(r,dict)and r.get(Z_[492])is True and("sec_8k"in(s:={*(r.get(Z_[500])or())}-{Z_[459]})or len(s)>=2)and _Af(r.get(_U6),int)};cf=a(Z_[40]).get("ciks")or{};self.companyfacts_collected={str(k):str(v.get(_db)or"")[:10]for k,v in(cf.items()if _Af(cf,dict)else())if _Af(v,dict)and v.get(_db)};self.phases=_macro_phases(self.root);self._init_lead_graph();self.static_layers,self.rotation_subindustries,self._pending_cache=self._static_layers(),self._rotation_subindustries(),{};self.pending,self.limits,self.tw_rows=self.pending_for(_utd()),dict(cp.stat_memo(POLICY,_STAT_CACHE,8,lambda p:cp.rjson(p)[_ds],None)or cp.rjson(POLICY)[_ds]),self._tw_rows(tw_dir)if tw_dir else[];self.fallback_names,self._cache_lock,self._facts,self._bars,self._bulk_acq,self._filed_cache,self.global_pit=_l(self),threading.RLock(),{},{},{},{},gps.open_runtime_store(self.root)
 def close(b):
  a=_GA(b,_K45,None);b.global_pit=None
  if a is not None:a.close()
  if pc:=b.__dict__.get("_pec"):pc["c"].close()
  b._pec=False
 __enter__,__exit__=lambda b:b,lambda a,*_exc:a.close();_nonsec_doc=lambda c:t11.cache_doc(c.root,Z_[18])
 def _nonsec_meta(b):
  if _cg not in b.__dict__:a=cp.safe_read_json(b.root/_cA,{},encoding=Z_[163]);b.__dict__[_cg]=a[_cp]if _Af(a,dict)and _Af(a.get(_cp),dict)else a if _Af(a,dict)else{}
  return b.__dict__[_cg]
 def nonsec_for_market(b,e):
  if _aS in b.__dict__:return{str(k).upper():v for k,v in(b.__dict__[_aS]or{}).items()if _Af(v,dict)}
  m=str(e or _AE).upper();a=b.__dict__.setdefault(Z_[481],{})
  if m not in a:
   c=b._nonsec_meta()
   if c.get(Z_[488])is True:d={k:v for k,v in gu.merge_nonsec_shards(b.root/Z_[1],c,{m})[Z_[267]].items()if gu.market_code_of(k)==m}
   else:d=c.get(_bC)
   a[m]={str(k).upper():v for k,v in(d.items()if _Af(d,dict)else())if _Af(v,dict)}
  return a[m]
 def nonsec_fetched_at(a,b):
  if _a3 in a.__dict__:return(a.__dict__[_a3]or{}).get(b)
  if _cw not in a.__dict__:fa=a._nonsec_meta().get(_dq);a.__dict__[_cw]={str(k).upper():str(v)[:10]for k,v in(fa.items()if _Af(fa,dict)else())}
  return a.__dict__[_cw].get(b)
 nonsec_symbols=cached_property(lambda d:d.__dict__.setdefault(_bM,{}).setdefault(_aS,(lambda ns:{str(k).upper():v for k,v in(ns.items()if _Af(ns,dict)else())if _Af(v,dict)})(d._nonsec_doc().get(_bC,{}))));nonsec_fetched=cached_property(lambda a:a.__dict__.setdefault(_bM,{}).setdefault(_a3,(lambda fa:{str(k).upper():str(v)[:10]for k,v in(fa.items()if _Af(fa,dict)else())})(a._nonsec_doc().get(_dq))));tw_u4_ready=cached_property(lambda c:(lambda b:c.nonus_bases|{s for s,a in c.nonsec_for_market("TW").items()if s.endswith((".TW",".TWO"))and(b(a,_bO)>=4 or b(a,_cN)>=2)})(lambda s,k:sum(1 for r in s.get(k)or[]if _Af(r,dict)and _Af((r.get(_c6)or{}).get("raw"),(int,float))and r[_c6]["raw"]>0)));pec=lambda g:cp.within(g._cache_lock,lambda _:g._pec if g._pec is not None else[setattr(g,"_pec",_TC(lambda:gu.pec_open(g.fast_dir,g.root,gu.engine_sig(g.cfg,g.limits,g.root))if g.fast_dir is not None and not g.bars_overlay and(g._fast_explicit or(g.fast_dir/gu.PEC_DB).is_file()or len(os.listdir(g.pit_dir))>50)else None,None)or False),g._pec][-1])or None;bar_stats=lambda f:f.__dict__[_bp]if _bp in f.__dict__ else f.__dict__.setdefault(_bp,_TC(lambda:{e.name.upper():[(s:=e.stat()).st_mtime_ns,s.st_size,e.path]for e in os.scandir(f.bars_dir)if e.name.endswith(".json")},{},OSError));us_cache=lambda e:e.__dict__[_bq]if _bq in e.__dict__ else e.__dict__.setdefault(_bq,_TC(e._us_cache_open)if e.pec()else None)
 def _us_cache_open(j):
  from concurrent.futures import ThreadPoolExecutor;pc=j.pec();c=pc["c"];a=lambda:_TC(lambda:{int(e.name[3:13]):((s:=e.stat()).st_mtime_ns,s.st_size)for e in os.scandir(j.pit_dir)if gu.RECORD_FILE.fullmatch(e.name)},{},OSError);d=lambda:_TC(lambda:{int(e.name[3:13]):[(s:=e.stat()).st_mtime_ns,s.st_size]for e in os.scandir(j.facts_dir)if len(e.name)==18 and e.name.startswith("CIK")and e.name.endswith(".json")and e.name[3:13].isdigit()},{},OSError)
  with ThreadPoolExecutor(max_workers=3)as ex:fb,fp,ff=ex.submit(j.bar_stats),ex.submit(a),ex.submit(d);i,st,cf=fb.result(),fp.result(),ff.result()
  us={n[:-5]:v for n,v in i.items()if"."not in n[:-5]};f={k:(m,z)for k,m,z in c.execute(Z_[402])};b,g=[k for k,v in us.items()if f.get(k)!=(v[0],v[1])],[(k,)for k in f if k not in us];h=cp.within(ThreadPoolExecutor(max_workers=8),lambda ex:list(ex.map(lambda k:(lambda rows:(k,us[k][0],us[k][1],rows[-1][0]if rows else 0,len(rows or()),gu._pz(rows)))(_TC(lambda:_x(Path(us[k][2]),30),None,(OSError,ValueError))),b)))if b else[]
  if h or g:gu._pec_w(c,lambda cc:(cc.executemany(Z_[418],g),cc.executemany(Z_[419],h)))
  j._tails.update({k:t for k,m,z,t in c.execute(Z_[411])if us.get(k,(None,None))[:2]==[m,z]});j._tails.update({r[0]:r[5]for r in h});return{"st":st,_bJ:{},_U9:{},_cr:False,"new":[],"e":pc["e"],"c":c,"ub":{},_a8:set(),"cf":cf}
 us_flush=lambda g:_TC(lambda:(x:=g.__dict__.get(_bq))and(x[_a8]and t11._pec_w(x["c"],lambda c:(c.executemany(_U36,[(f"ub|{d}",x["e"],t11._pz(x["ub"][d]))for d in sorted(x[_a8])]),c.execute(Z_[437]),x[_a8].clear())),True)and x["new"]and(a:=x["new"],e:={k for k,_s,f,_w,_b in a if f is not None},x.__setitem__("new",[]),t11._pec_w(x["c"],lambda c:(c.executemany(Z_[432],[(k,s[0],s[1],json.dumps(f))for k,s,f,_w,_b in a if f is not None]),c.executemany(Z_[433],sorted({(k,s[0],s[1])for k,s,_f,_w,_b in a})),c.executemany(Z_[434],[(k,)for k in sorted(e)]),[x[_U9].pop(r)for r in[r for r in x[_U9]if r[0]in e]],c.executemany(Z_[435],[(k,w,x["e"],s[0],s[1],b)for k,s,_f,w,b in a]),c.executemany(Z_[436],[(k,x["e"],k,x["e"])for k in sorted({r[0]for r in a})]),c.execute(t11._PEC_PRUNE.format(Z_[295])))),x[_bJ].update({k:(s[0],s[1],json.dumps(f))for k,s,f,_w,_b in a if f is not None}),x[_U9].update({(k,w):b for k,s,_f,w,b in a})),None);by_ticker=lambda a:a.__dict__.get("_by_t")or a.__dict__.setdefault("_by_t",{t:int(k)for k,r in _dattr(a,_a7).items()if _Af(r,dict)and r.get("t")and str(k).isdigit()for t in(("GOOG","GOOGL")if r["t"]in("GOOG","GOOGL")else(str(r["t"]).upper(),))});_fund_signals=lambda c,b:(lambda pc:c._fund_signals_raw(b)if not pc or(sg:=_TC(lambda:c._fs_sig(pc,b)))is None else t11.pec_memo(pc,f"fs|{b}",sg,lambda:c._fund_signals_raw(b),lambda v:{k:[tuple(r)for r in a]for k,a in v.items()}))(c.pec());_fs_sig=lambda k,pc,l:(a:=k._graph_for(l).links,g:=sorted({ln[_bA]for ln in a}),j:=k.by_ticker(),b:=_GA(k,_K45,None),f:=gu._asof_cutoffs(l),nu:=[u for u in g if"."in u],ph:=",".join("?"*len(nu)),i:={r[0]:list(r[1:])for r in b.execute(f"SELECT symbol, COUNT(*), MAX(filed_date), MAX(observed_at_utc), TOTAL(value), TOTAL(COALESCE(tier, 99)), group_concat(DISTINCT ccy) FROM fundamentals_pit WHERE symbol IN ({ph}) AND +filed_date <= ? AND period_end <= ? AND observed_at_utc <= ? GROUP BY symbol",(*nu,f[0],f[0],f[1]))}if nu and b is not None else{},dd:=k.__dict__,e:=any(n in dd and dd[n]is not dd.get(_bM,{}).get(n)for n in(_aS,_a3)),d:=(["OVR",{u:[k.nonsec_for_market(gu.market_code_of(u)).get(u),k.nonsec_fetched_at(u)]for u in nu}]if e else["ST",_TC(lambda:gu.nonsec_store_stat(k.root),None,OSError)])if nu else None,h:=lambda x:_TC(lambda:[(s:=x.stat()).st_mtime_ns,s.st_size],None,OSError),hashlib.sha256(json.dumps([pc["e"],l,a,k._lead_links,d,[[u,c:=j.get(u),None if c is None else h(gu.path(k.pit_dir,c)),None if c is None else h(k.facts_dir/f"CIK{c:010d}.json"),i.get(u)]for u in g]],default=str).encode()).hexdigest())[-1]
 def _init_lead_graph(l):
  import serenity_archetypes as sa;f=cp.safe_read_json(l.root/_aH/_cC)or cp.safe_read_json(ROOT/_aH/_cC);e=(f.get("links")if _Af(f,dict)else f if _Af(f,list)else None)or l.cfg.get(Z_[140])or[];l._lead_links=[ln for ln in(e if _Af(e,list)else())if _Af(ln,dict)];l._lead_graph,l._lead_signals,l._lead_graphs=sa.SupplyChainLeadGraph(l._lead_links),{},{};b=cp.safe_read_json(l.root/_U5/_aD/Z_[20]);a=b.get(_cp,b)if _Af(b,dict)else{}
  for d in a.get(Z_[250])if _Af(a,dict)else None,a.get(Z_[403])if _Af(a,dict)else None:
   for k,g in d.items()if _Af(d,dict)else():
    for r in g if _Af(g,list)else():
     if _Af(r,(list,tuple))and len(r)>=2 and cp.canonical_day(i:=str(r[0])[:10])and(j:=_FF(r[1]))is not None:l._lead_signals.setdefault(str(k).upper(),[]).append((i,float(j)))
  c=_utd().isoformat();h=l._graph_for(c).propagate(l._lead_signals,c)if l._lead_graph.links and l._lead_signals else{};l._lead_prop_cache,l.lead_confidences={},{k:float(v[_bb])for k,v in h.items()if _FF(v.get(_bb))is not None}
 def _graph_for(b,a):import serenity_archetypes as sa;return b._lead_graphs[a]if a in b._lead_graphs else b._lead_graphs.setdefault(a,sa.SupplyChainLeadGraph([{**ln,"live":cp.link_life(ln,a)}for ln in b._lead_links if str(ln.get(_c5)or"")<=a]))
 def lead_confidence_for(d,e,asof=None,downstream_metrics=None):
  s=str(e or"").upper();a=(asof.isoformat()if _Af(asof,date)else str(asof or _utd().isoformat()))[:10]
  if not s or not cp.canonical_day(a):return None
  if a not in d._lead_prop_cache:g=d._graph_for(a);b={**d._lead_signals,**({k:[*d._lead_signals.get(k,()),*v]for k,v in d._fund_signals(a).items()}if g.links else{})};d._lead_prop_cache[a]=g.propagate(b,a)if g.links and b else{}
  c=d._lead_prop_cache[a].get(s)
  if c is None:
   ad=cp.stat_memo(ROOT/_aH/_cJ,_STAT_CACHE,8,__import__("build_price_shards").load_adr_map,{})
   for f in(ad.get(s)or{}).get(Z_[88])or():
    if(c:=d._lead_prop_cache[a].get(f))is not None:break
  return _FF(c.get(_bb))if c is not None else None
 def lead_telemetry(f,e):a=[ln for ln in _GA(f,_b8,None)or()if str(ln.get(_c5)or"9")<=e and cp.link_life(ln,e)];c=sorted({str(ln.get(_bA)or"").upper()for ln in a if ln.get(_c3)=="capex"});d=f._fund_signals(e)if a else{};b={k:max(v)[1]for k,v in d.items()if v};return{_aQ:e,"edges":len(a),Z_[285]:min(str(ln.get(Z_[285])or ln[_c5])for ln in a),"capex":{k:1 if b[k]>0 else-1 if b[k]<0 else 0 for k in c if k in b},Z_[286]:len(c)}if a else{}
 def _fund_signals_raw(A,z):
  t,x={},A.by_ticker();o=lambda y,p,g:max(-1.,min(1.,.5*math.tanh(y/.5)+(0. if p is None else.3*math.tanh((y-p)/.15))+(0. if g is None else.2*math.tanh(g/.05))));b={str(ln.get(_bA)or"").upper()for ln in A._lead_links if ln.get(_c3)=="capex"};n=_GA(A,_K45,None);B=sorted({ln[_bA]for ln in A._graph_for(z).links});ps=gu.pit_series(n,z,[u for u in B if"."in u])if n is not None and any("."in u for u in B)else{}
  for up in B:
   c,d,h=[],date.fromisoformat(z),[]
   if"."not in up and(w:=x.get(up))is not None and(k:=A.facts(w)):
    for _ in range(3 if up in b else 2):
     m=gu.facts_metrics_bundle(k,w,d)[0]
     if not m or m.get(_aG)is None or not cp.canonical_day(f:=str(m.get(_K14)or"")[:10])or f>z:break
     h.append((f,m));d=date.fromisoformat(f)-timedelta(days=1)
    cy=[(f,_ai(k,f,m.get(_L)))for f,m in h]if up in b else[];c=[(f,o(y,cy[i+1][1]if i+1<len(cy)else None,None))for i,(f,y)in enumerate(cy[:2])if y is not None]if up in b else[(f,o(m[_aG],m.get(_aL),m.get(_aI)))for f,m in h]
   elif"."in up:
    p0=ps.get(up)if n else None;u,l=(None,None)if p0 and _aS not in A.__dict__ and len(gu._pit_rows(p0,_bO,z))>=5 and gu._pit_rows(p0,gu._aR,z)else(A.nonsec_for_market(gu.market_code_of(up)).get(up),A.nonsec_fetched_at(up))
    if s:=gu._pit_merge(p0,u,z,l):q=[(e,v)for e,v in gu._pit_rows(s,_bO,z)if v>0];gp,fd=gu._pit_rows(s,Z_[97],z),l or"9999";yo=lambda j:q[j][1]/a-1. if j>=0 and(a:=gu._year_ago_val(q,q[j][0]))else None;r=[(j,f)for j in range(len(q))if(f:=min((date.fromisoformat(q[j][0])+timedelta(days=gu.NONSEC_LAG_DAYS[Z_[358]])).isoformat(),fd))<=z];c=[(f,o(y,yo(j-1),None if(g1:=dict(gp).get(q[j][0]))is None or(g0:=gu._year_ago_val(gp,q[j][0]))is None else g1/q[j][1]-g0/gu._year_ago_val(q,q[j][0])))for j,f in r[-2:]if(y:=yo(j))is not None]
   if c:t[up]=c
  return t
 _static_layers=lambda d:dict(cp.stat_memo(d.root/_aH/Z_[52],_STAT_CACHE,8,lambda p:{str(c[_A]).upper():(a["id"],a[_bl])for a in b.get("layers",[])for c in a.get(Z_[355],[])}if _Af(b:=cp.safe_read_json(p),dict)else{},{}));_rotation_subindustries=lambda a:dict(cp.stat_memo(a.root/_aH/Z_[53],_STAT_CACHE,8,_g,{}))
 def pending_for(d,day):
  if day not in d._pending_cache:
   import bottleneck_top20_v3 as ca;a,b,c=d.root/_aH/_cE,day.isoformat(),_dattr(d,_co)
   try:e=ca.load_actions(a if a.is_file()else ACTIONS,today=day);d._pending_cache[day]={s:v for k,v in{**filed_targets(c,e,b),**ca.pending_targets(e)}.items()if not pending_released(c,s:=str(k).upper(),v,b)}
   except(ValueError,OSError,KeyError,TypeError):d._pending_cache[day]={_br:True}
  return d._pending_cache[day]
 @staticmethod
 def _tw_rows(f):
  for c,a in(b:=[],((Z_[345],".TW"),(Z_[346],".TWO")))[-1]:
   for r in d if _Af(d:=cp.safe_read_json(Path(f)/c,encoding=Z_[163]),list)else():b.append(e)if(e:=cp.try_do(lambda r=r:(lambda v:{_A:str(r[Z_[257]]).strip()+a,_W:str(r[Z_[256]]).strip(),_cy:str(r.get(Z_[357],"")),"ym":str(r[Z_[255]]),_K:v[0],_bD:v[1],_cq:v[2]*1e3}if all(math.isfinite(x)for x in v)else None)(tuple(float(str(r[k]).replace(",",""))for k in(Z_[438],Z_[439],Z_[440]))),None,(KeyError,ValueError,TypeError)))else None
  return b
 def _memo(d,cache,key,c):
  with(b:=_GA(d,_dn,None)or nullcontext()):
   if key in cache:return cache[key]
  a=c()
  with b:return cache.setdefault(key,a)
 def split_events(c,d,asof=None):
  if"_sp"not in c.__dict__:a=t11.cache_doc(c.root,Z_[27]).get(_bo);c._sp=a if _Af(a,dict)else{}
  st,b=c._sp.get(str(d).upper()),int(str(asof)[:10].replace("-",""))if asof else 1e9;return[[int(e[0]),float(e[1]),float(e[2])]for e in(st.get("sp")or()if _Af(st,dict)else())if _Af(e,list)and len(e)==3 and all(_PF(v)for v in e)and e[0]<=b]
 _before=cached_property(lambda a:{r["to"]:int(k)for k,r in _dattr(a,_a7).items()if _Af(r,dict)and r.get("to")and(n:=_issuer_root(r.get("n")))and n==_issuer_root((_dattr(a,_a7).get(f'{r["to"]:010d}')or{}).get("n"))});facts=lambda a,cik:a._own_facts(cik)if not(o:=a._before.get(cik))else a._memo(a._facts,f"{o}>{cik}",lambda:_joined(a._own_facts(o),a._own_facts(cik),cik));_own_facts=lambda f,cik:(b:=f"{cik:010d}",a:=lambda:(c:=t11,{_U6:cik,_bf:d.get("v"),_av:d[_av]}if(d:=c.read(f.pit_dir,cik))and d.get(_av)else e if _Af(e:=cp.safe_read_json(f.facts_dir/f"CIK{b}.json"),dict)else None)[-1],f._memo(f._facts,b,a))[-1]
 def bulk_acq_facts(f,cik):
  a=f"{cik:010d}"
  def _load():
   c,e=[t for _,t in(ACQUIREE_TAG,*ACQ_SPEND_TAGS)],f.facts_dir/f"CIK{a}.json"
   with _GA(f,_dn,None)or nullcontext():b=f._facts.get(a)
   return None if b and((b.get(_bf)or 0)>=3 or((b.get(_av)or{}).get(_a6)or{}).get(c[0]))else(d:=cp.try_do(lambda:(lambda a:_ah(a,c)if any(t.encode()in a for t in c)else{})(e.read_bytes()),None,(OSError,ValueError,UnicodeError)),{_U6:cik,_av:{_a6:d}}if d else None)[-1]
  return f._memo(f._bulk_acq,a,_load)
 def bars(a,ticker):import build_price_shards as up;return a._memo(a._bars,str(ticker).upper(),lambda:(lambda o,b:up.SortedBars(sorted(({r[0]:r for r in o}|{r[0]:r for r in b}).values()))if _GA(o,_bz,False)and _GA(b,_bz,False)else max(b,o,key=len))(up.load_bars(a.bars_overlay,ticker)if a.bars_overlay else[],up.load_bars(a.bars_dir,ticker)))
 def bars_tail(b,ticker,n=30):import build_price_shards as up;return None if b.bars_overlay else r[0]if(t:=b._tails.get(a:=cp.bar_cache_name(ticker)[:-5].upper()if _Af(ticker,str)and ticker and len(ticker)<=15 and set(ticker)<=up._TICKER_OK and not ticker.startswith(".")else""))is not None and n==30 and(r:=_TC(lambda:[t11._pu(t)],None,t11._PEC_ERR))else None if b.__dict__.get(_bq)and f"{a}.JSON"not in b.bar_stats()else _TC(lambda:_x(up.bars_file(b.bars_dir,ticker),n),None,(OSError,ValueError))
 trading_days=lambda c:[f"{d//10000:04d}-{d//100%100:02d}-{d%100:02d}"for d in sorted({b[0]for a in("NVDA","MSFT","AAPL","AVGO","MU","PLTR")for b in c.bars(a)or()if _Af(b,(list,tuple))and b and _Af(b[0],int)})]
def _macro_phases(root,ref_day=None):
 e,a=ref_day or datetime.now(timezone.utc).date(),None
 for d in Z_[28],Z_[16],Z_[21]:
  c=gu.cache_doc(root,d);b=cp.parse_iso_day(str(c.get("as_of")or c.get(Z_[253])or"")[:10])
  if b and 0<=(e-b).days<=30 and(a is None or b>a[0]):a=b,c
 if not a:return{}
 ph={str(t).upper():str(p)for t,p in(a[1].get(Z_[420])or{}).items()if p};ph.update({str(r[Z_[347]]).upper():str(r[_V])for r in a[1].get(Z_[412])or()if _Af(r,dict)and r.get(Z_[347])and r.get(_V)});return ph
def _x(path,n):import build_price_shards as y;c=y.load_bars_tail(path,n);return c if len(c)==n and all(len(b)>3 for b in c)and all(a[0]<b[0]for a,b in zip(c,c[1:]))else None
is_halted_5d=lambda bars,day,*,max_bad_days=2:t11.is_halted_5d(bars,day,max_bad_days=max_bad_days);_LQ0={"px":None,"dv":None,"last":None,_bi:None,_bG:None}
def liquidity(bars,day,cfg,fx_rate=1.):
 if not _pos_finite(fx_rate):return{**_LQ0}
 h,n=cfg[_aA],day.year*10000+day.month*100+day.day;w=int(h[_U38])
 if _GA(bars,_bz,False):
  hi=gu._fast_bisect_bars(bars,n)
  if hi<w or w<=0:return{**_LQ0}
  d,a,c=bars[hi-w:hi],bars[hi-1],bars
 else:
  j=[b for b in bars if b[0]<=n];d=j[-w:]
  if len(d)<w or w<=0:return{**_LQ0}
  a,c=j[-1],j
 px=_FF(a[1])
 if px is None:return{**_LQ0}
 f=a[0];l=date(f//10000,f//100%100,f%100);e=gu.is_halted_5d(c,day,max_bad_days=int(h.get(_bu,cfg.get(_bu,2))));fx,m=float(fx_rate),sorted(p*v for b in d if(v:=_FF(b[3]))is not None and(p:=_FF(b[2]if b[2]is not None else b[1]))is not None);nm=len(m);g,i,k=px*fx,((m[nm>>1]if nm&1 else.5*(m[(nm>>1)-1]+m[nm>>1]))if nm else 0.)*fx,day.toordinal()-l.toordinal()<=10;return{"px":px,Z_[327]:round(g,4),"dv":round(i,2),"last":l.isoformat(),_cf:e,_bi:None if not(k or e)else not e and g>=h[Z_[226]],_bG:k and not e and i>=h[_bN]}
def _splits_after(inp,b,filed,asof):a=_GA(inp,_c7,None);filed=int(str(filed or Z_[319])[:10].replace("-",""));return math.prod(n/m for t,n,m in(a(b,asof)if callable(a)else())if t>filed)
def _ac(inp,symbol,facts,px,day):
 import build_price_shards as t05,global_universe as t11;c,g=day.isoformat(),(_dattr(inp,_co).get(symbol)or{}).get("atm")or{};p,q=g.get("p"),g.get("q")or g.get("q0");b=_Af(p,(list,tuple))and len(p)>=4 and p[2]==1 and not g.get("s1")and str(p[0])<=c;a=_Af(q,(list,tuple))and len(q)>=3 and str(q[0])<=c
 if not b and not a:return{_cj:None,_bB:False,_b7:None,_de:False}
 e=float(px)*float(d[Z_[337]])*_splits_after(inp,symbol,d.get(_K14),c)/(r if(r:=_y(symbol))else 1.)if px and px>0 and facts and(d:=t05.extract_sec_dei_shares(t11.pit_facts_for(facts,c,(("dei",_cB),))))and d.get(Z_[337])else None;qv=q[2]if a else None;f=qv is not None and _Af(qv,(int,float))and not _Af(qv,bool)and math.isfinite(qv)and qv>=0;return{_cj:float(p[3])/e*1e2 if b and _pos_finite(p[3])and _pos_finite(e)else None,_bB:b or a,_b7:float(qv)/e*1e2 if f and _pos_finite(e)else None,_de:a}
_PSC_FL=frozenset((_H,_Q,_AJ));_psc_ok=lambda m,fl=():(sy:=_FF(m.get(_O)))is not None and sy<.45 and(ry:=t11.sa.organic_growth_haircut(m if(tb:=t11.sa._tiny_base(m))is None else{**m,_aG:tb})[0])is not None and(1.+ry)/(1.+max(0.,sy))-1.>=.35 and(bool(_PSC_FL&set(fl or m.get(_P)or()))or(gm:=_FF(m.get(_T)))is not None and gm>=.28 and(gmc:=_FF(m.get(_aI)))is not None and gmc>=0.)
def _dil_psc_ok(facts,a,b,inp,d):
 if not facts or not(qe:=b.get(_L)):return False
 sp=_GA(inp,_c7,None);c=top.split_adjusted_shares(t11.pit_facts_for(facts,a,(top.DILUTED_SHARES_TAG,*cp.SPLIT_TAGS)),qe,sp(d,a)if callable(sp)else())[0];return c is not None and.2<=c<.45 and _psc_ok({**b,_O:max(_FF(b.get(_O))or 0.,c)})
def equity_capture_severity(metrics,atm_pct,has_atm,limits,cfg,*,atm_q_sales_pct=None,b5_12m=0):
 c,sy,g=cfg[_aA],metrics.get(_O),metrics.get(_aI);b,f,h=float(c.get(_cD,25.)),float(c.get(Z_[29],3.)),_psc_ok(metrics)
 if sy is not None and sy*100>=limits[c[_a9]]and not h or atm_pct is not None and atm_pct>=limits[c[_bT]]or atm_q_sales_pct is not None and atm_q_sales_pct>=b:return _AW,[Z_[164]]if atm_q_sales_pct is not None and atm_q_sales_pct>=b else[]
 if atm_pct is not None and atm_pct>=25. and(g or 0.)<0 or sy is not None and sy*100>=15. and atm_pct is not None and atm_pct>=15.:return _F,[]
 d,e,a=limits.get(Z_[374],5.),limits.get(Z_[375],5.),[]
 if sy is not None and d<=sy*100<limits[c[_a9]]or sy is not None and sy*100>=limits[c[_a9]]and h or atm_pct is not None and e<=atm_pct<limits[c[_bT]]:
  a.append(_C)
  if sy is not None and sy*100>=limits[c[_a9]]and h:a.append(_AG)
 if atm_q_sales_pct is not None and f<=atm_q_sales_pct<b:
  if _C not in a:a.append(_C)
  a.append(_AC)
 if b5_12m>=2 and(has_atm or sy is not None and sy>=.02):
  if _C not in a:a.append(_C)
  a.append(_AA)
 return(_Aa,a)if a else(_Ae,[])
def cyclical_peak_phase(a,m,flags,phase):
 flags.extend([f for f in a.get("flags")or()if f in gu.ENGINE_RISK_FLAGS and f not in flags])
 if Z_[32]in flags and _Q in flags:flags.remove(_Q)
 import serenity_archetypes as sa
 if a.get(_J)==_U and sa.cyclical_peak_trap(m):flags.append(Z_[114]);return phase or Z_[330]
 return phase
def _g(p):
 if not _Af(d:=cp.safe_read_json(p),dict):return{}
 c={}
 for a in d.get(Z_[315])or():
  if not _Af(a,dict)or not a.get(_di)or not a.get(_bl):continue
  b=str(a[_di]),str(a[_bl])
  for s in*(a.get(Z_[490])or()),*(a.get(Z_[251])or()):
   if u:=str(s or"").strip().upper():c.setdefault(u,b)
  for s in a.get(Z_[316])or():
   if u:=str(s or"").strip().upper():
    if"."in u:c.setdefault(u,b)
    else:c.setdefault(f"{u}.TW",b);c.setdefault(f"{u}.TWO",b)
 return c
_r=lambda a:Z_[111]if a else Z_[94]
def _am(inp,symbol,sic):
 b,a=str(symbol or"").upper(),str(sic).strip()if sic not in(None,"")else"";g=a[:2]if a else None
 if d:=_dattr(inp,_ba).get(b):return d[0],d[1],g
 if a and(c:=(inp.cfg.get(Z_[169])or{}).get(a)):return None,f"{c}（SIC {a}）",g
 if st:=_dattr(inp,_aU).get(b):return st[0],st[1],g
 zh=(inp.cfg.get(Z_[404])or{}).get(g or"",Z_[362]);return None,f"{zh}（SIC {a}）"if a else zh,g
def gate_reason(metrics,pending,phase,g,f,limits,cfg,e=None,*,eq_severity=None,atm_q_sales_pct=None,actions_corrupt=False):a=cfg[_aA];b=(metrics[_aN],"STALE_FACTS"),(pending,"DEAL_PENDING_TARGET"),(actions_corrupt,"CORPORATE_ACTIONS_UNVERIFIED"),(bool(e)and e!=_D,e),(metrics[_O]is not None and metrics[_O]*100>=limits[a[_a9]]and not _psc_ok(metrics),"DILUTION_BLOCK"),(f is not None and f>=limits[a[_bT]],"ATM_BLOCK"),(atm_q_sales_pct is not None and atm_q_sales_pct>=float(a.get(_cD,25.)),"ATM_SALES_BLOCK"),(eq_severity==_F,"STRUCTURAL_EQUITY_DISQUALIFIER"),(phase in a[_b2],"PHASE_BROKEN"),(g[_bi]is None,"NO_PRICE_DATA"),(bool(g.get(_cf)),"HALTED_5D"),(not g[_bi],"PRICE_BELOW_MIN"),(e==_D,e),(not g[_bG],"ILLIQUID");return next((d for c,d in b if c),None)
_e=lambda facts:sorted({r[_K14]for a in((facts or{}).get(_av)or{}).values()for c in(a or{}).values()for b in(c.get(_a0)or{}).values()for r in b or()if _Af(r.get(_K14),str)})
def _v5_pre(facts,metrics,e,rev_series):c=(metrics or{}).get(_L);a=((rev_series or{}).get(c)or{}).get(_aw);b=t11.pit_facts_for(facts,e,(*QUALITY_TAGS,*_PL,*CAPEX_FALLBACK_TAGS,*top.COST_TAGS,*EQ_TAGS,*(t for _,d in _CAP_TAGS for t in d),*top.SHARES_TAGS,top.DILUTED_SHARES_TAG,*_ae,_GI))if facts and c else None;return{}if b is None else{"pit":b,_bn:_m(b,a),_aw:a}
_GI=_a6,Z_[359];_PL=cp._ug(Z_[310]);_ae=(_bg,Z_[363]),(_bg,Z_[364]),(_bg,Z_[365])
def _h(d,b,c):a=lambda e:bool((cr:=(c or{}).get(e))and _PF(cr.get(_B))is not None);gp={e:r for e,r in(d or{}).items()if not cp.is_synthetic_full_gm(r.get(_B),((b or{}).get(e)or{}).get(_B),a(e))};return gp or{e:{**r,_B:b[e][_B]-r[_B]}for e,r in(c or{}).items()if b and e in b and _PF(r.get(_B))is not None}
def _annual_gp(k,end):
 def fy(tags):
  for t,g in tags:
   h={}
   for r in _j(k,t,g):
    if r.get(_bI)and 350<=_days(r)<=385 and 0<=_DO(end)-_DO(r[_G])<=120 and(v:=_FF(r.get(_B)))is not None:h.setdefault(r[_G],[]).append((str(r.get(_K14)or""),float(v)))
   if h and(j:={e:i[0]for e,vs in h.items()if len(i:=list({v for f,v in vs if f==max(x[0]for x in vs)}))==1}):return j
  return{}
 c,d,a=fy(top.GROSS_TAGS),fy(top.REVENUE_TAGS),fy(top.COST_TAGS);gp={e:v for e,v in c.items()if not cp.is_synthetic_full_gm(v,d.get(e),_PF(a.get(e))is not None)}
 if gp:return gp[max(gp)]
 b=[e for e in a if e in d and _PF(a.get(e))is not None];return d[max(b)]-a[max(b)]if b else None
def _returned(quarters,end,c,tags,revenue):a=_fresh_ttm(quarters,end);b={end:revenue[end]}if end in revenue else{};return a if a is not None else next((v for a,d in tags if(v:=cp.ltm_from_ytd(c,f"{a}:{d}",b,signed=True))is not None),None)
def _v5_extra_metrics(facts,metrics,E,rev_series,B=None):
 if not facts or not(a:=metrics.get(_L)):return{}
 rev_series,u=rev_series or{},{}if B is None else B;ru=(rev_series.get(a)or{}).get(_aw)or u.get(_aw)
 if u.get(_bn)is None or u.get(_aw)!=ru:u.clear();u.update(_v5_pre(facts,metrics,E,rev_series or{a:{_aw:ru}}))
 if(q:=u.get(_bn))is None:return{}
 h=lambda pk,tags,b=False,recent=True:_at(u,q,a,pk,tags,b,recent);s=rev_series.get(a)
 def ttm(rows,tags):
  if(v:=_fresh_ttm(rows,a))is not None or not s:return v
  return next((x for b,c in tags if(x:=cp.ltm_from_ytd(q,f"{b}:{c}",{a:s},signed=True))is not None),None)
 def fy_at(tags,a):
  for b,c in tags:
   rf=max((r for r in cp.latest_facts(_j(q,b,c),duration=True)if 350<=_days(r)<=385 and abs(_DO(r[_G])-_DO(a))<=15 and str(r.get(_K14)or"9999")<=E),key=lambda r:(r[_K14],r[_G]),default=None)
   if rf is not None and(v:=_FF(rf.get(_B)))is not None:return float(v)
  return None
 i=top._near(rev_series,a,364);pe=i[_G]if i else None;ak=h("oi_s",OI_TAGS);ab=ak.get(a);ac=top._near(ak,a,364);C=NI_TAGS
 if a not in(an:=h("ni_s",NI_TAGS))and a in(pl:=h("ni_p",_PL)):an,C=pl,_PL
 am=h("cfo_s",CFO_TAGS,recent=False);aa=h(_bm,CAPEX_TAGS,recent=False);d=ttm(am,CFO_TAGS);c=metrics.get(_Y);o=ttm(aa,CAPEX_TAGS)
 if o is None:o=_capx(q,aa,a,rev_series,c)
 g=ttm(ak,OI_TAGS);g0=_ttm(ak,pe)if pe else None
 if g0 is None and pe:g0=next((x for a,b in OI_TAGS if(x:=cp.ltm_from_ytd(q,f"{a}:{b}",{pe:i},signed=True))is not None),None)
 if g0 is None and pe:g0=fy_at(OI_TAGS,pe)
 r0=cp.ttm_daily(rev_series,a,pe)[1]if pe else None
 if r0 is None and pe:r0=next((x for a,b in top.REVENUE_TAGS if(x:=cp.ltm_from_ytd(q,f"{a}:{b}",{pe:i}))is not None),None)or(_PF(i.get(_B))if i.get(_bI)and 350<=_days(i)<=385 else None)
 ag=_fresh_ttm(h("pq_da",DA_TAGS,recent=False),a);l=ttm(h("pq_sbc",SBC_TAGS,recent=False),SBC_TAGS);N=_at(u if"pq_ie"in u else{},q,a,"pq_ie",IE_TAGS,False,True);x=_fresh_ttm(N,a);ah=h(_U17,CASH_TAGS,True);at=h("ar_i",AR_TAGS,True);au=h("inv_i",INV_TAGS,True);j=h("pq_ta",TA_TAGS,True);al=h(_bH,GW_TAGS,True);ad=lambda rows:t-t/(1.+y)if(t:=_a(rows,a))is not None and(y:=_c(rows,a))is not None and y>-1. else None;F=h(Z_[479],top.COST_TAGS,recent=False);r=_h(h("pq_gp",top.GROSS_TAGS,recent=False),rev_series,F);O=h("pq_eq",EQ_TAGS,True);eq=_a(O,a);m=ttm(an,C);ap=_a(ah,a);J,K,G=h("pq_std",STD_TAGS,True),h("pq_ltd",LTD_TAGS,True),h(Z_[482],LTD_TOTAL_TAGS,True);aj=_a(J,a);ao=cp.ltd_resolve(_a(K,a),_a(G,a),aj);aw=(aj or 0.)+(ao or 0.);ay,az=(_a(h("pq_sti",STI_TAGS,True),e)if e and _a(h("pq_c0",CASH_TAGS[:1],True),e)is not None else None for e in(a,pe));n=_a(j,a);ng=n is not None and not any(_j(q,*t)for t in GW_TAGS);ai=top._near(rev_series,pe,364)if pe else None;w=_a(j,pe)if pe else None;ic=None if eq is None else aw+eq-(ap or 0.)-(ay or 0.);aq=_ttm(aa,(top._near(aa,a,364)or{}).get(_G)or"");z=None if g is None or ag is None else g+abs(ag);ae=_fresh_ttm(h("pq_fl",cp.FL_TAGS,recent=False),a);af=max(0.,abs(ae)-.05*c)if ae is not None and c and c>0 else 0.;f=abs(o or 0.)+af if o is not None or af>0 else None;pp=_prepay(q,a,E,c,metrics,True);A=str(metrics.get(_aB)or"")[:2]in("60","61","62","63","64","65","67");d1=cp.resolve_total_debt(None,aj,ao,x,eq,n,pp.get(Z_[106]),A);S=(ap+(ay or 0.))if ap is not None else None;L=cp.op_ic(d1,eq,S,c);M,P,T=(_a(O,pe),_a(ah,pe),_a(J,pe))if pe else(None,None,None);W=cp.ltd_resolve(_a(K,pe),_a(G,pe),T)if pe else None;x0=_fresh_ttm(N,pe)if pe else None;X=_a(h("pq_dr",DR_TAGS,True),pe)if pe else None;d0=cp.resolve_total_debt(None,T,W,x0,M,w,X,A)if pe else None;Y=(P+(az or 0.))if P is not None else None;H=cp.op_ic(d0,M,Y,r0);U,V=cp.calc_iroic(g,g0,L,H,c,r0,eq,M,A);gt=_fresh_ttm(r,a);Q=_annual_gp(q,a)if gt is None else None;D=gt if gt is not None else Q
 if D is None and s:gv=next((v for b,d in top.GROSS_TAGS if(v:=cp.ltm_from_ytd(q,f"{b}:{d}",{a:s},signed=True))is not None and not cp.is_synthetic_full_gm(v,c,bool(F))),None);D=gv if gv is not None else(c-cv if c and(cv:=next((v for b,c in top.COST_TAGS if(v:=cp.ltm_from_ytd(q,f"{b}:{c}",{a:s},signed=True))is not None and v>0),None))is not None else None)
 R=cp.calc_gpa(D,n,c,A);gr=min(4.*gq,2.*gt)if(gq:=(r.get(a)or{}).get(_B))is not None and gt is not None else gt if gt is not None else Q if Q is not None else D;I=max(((b[e][-1][_B],b[e][-1].get(_K14)or"")for t in(*top.SHARES_TAGS,top.DILUTED_SHARES_TAG,*_ae)if(b:=top._by_end(u.get("pit")or{},t))and abs(_DO(e:=max(b))-_DO(a))<=400),default=(None,None));return{Z_[238]:(r.get(a)or{}).get(_B),Z_[366]:(top._near(r,a,364)or{}).get(_B),Z_[119]:[r[e][_B]/rv for e in sorted(r)if e<a and(rv:=(rev_series.get(e)or{}).get(_B)or 0)>0][-20:],_a5:l,_cO:x,Z_[367]:_fresh_ttm(h("pq_ii",cp.II_TAGS,recent=False),a),Z_[60]:None if g is None or not x else max(g,g if z is None else z,g if d is None else d)/abs(x),_do:z,_bY:aj,_b1:ao,_cI:ay,_cI+"_prior":az,Z_[137]:_fresh_ttm(h("pq_am",AMORT_TAGS,recent=False),a),"capex_yoy":abs(o)/abs(aq)-1. if o is not None and aq else None,_bU:"US_SEC",Z_[42]:s[_B]if s else None,Z_[221]:i[_B]if i else None,Z_[198]:r0,Z_[368]:_ttm(rev_series,ai[_G])if ai else None,"ebit":ab[_B]if ab else None,Z_[120]:ac[_B]if ac else None,Z_[220]:g,Z_[19]:g0,Z_[83]:M,"ic_op":L,Z_[5]:H,"iroic":U,Z_[239]:D,Z_[6]:R,**({Z_[0]:True}if V else{}),**_sloan_basis(h,a,m if(p:=m is not None and d is not None)else(an.get(a)or{}).get(_B),d if p else(am.get(a)or{}).get(_B),p),Z_[112]:"TTM"if p else"1Q",Z_[451]:365.*ar/(4.*s[_B])if s and _PF(s.get(_B))and(ar:=_a(at,a))is not None and ar>=0 else None,Z_[84]:m,_ck:d,_a2:ap,Z_[311]:P,_c8:n,Z_[369]:.5*(n+w)if n and w and n>0 and w>0 else n,Z_[312]:_c(j,a),Z_[49]:0. if ng else _a(al,a)if al and i and al[0][_G]>i[_G]else ad(al),_a1:0. if ng else max((v for r in _j(q,*_GI)if r.get(_bI)and _DO(r[_G])<=_DO(a)<=_DO(r[_bI])+380 and(v:=_FF(r.get(_B)))and v>0),default=None),_cF:ad(h("pq_ixg",INTANG_TAGS,True)),Z_[328]:eq,Z_[197]:ic,**{k:abs(cv)if(cv:=_returned(h(f"pq_{k}",av,recent=False),a,q,av,rev_series))is not None else None for k,av in _CAP_TAGS},_bj:None if d is None or f is None else d-f,_c0:None if None in(d,f,l)else d-f-abs(l),_bE:gr,_b9:I[0],Z_[85]:I[1],Z_[156]:_c(at,a),_c1:_c(au,a),Z_[199]:_a(at,a),Z_[157]:_a(au,a),'capex_to_revenue':f/c if f is not None and c and c>0 else None,_dp:(d-f)/c if d is not None and f is not None and c and c>0 else None,Z_[184]:abs(l)/c if l is not None and c and c>0 else None,**pp,**{k:v for k,v in(("roic",(g*.79/ic if ic>0 else cp.operating_roic_fallback(ic,aw,eq,S,g,c))if g is not None and ic is not None else None),(Z_[87],d/m if d is not None and m and m>0 else None))if metrics.get(k)is None}}
_DEI_TAG,_wm_of=(("dei",_cB),),lambda filed,a:filed[i-1]if(i:=__import__("bisect").bisect_right(filed,a))else"";_aa=lambda A,cik:_TC(lambda:(f if _Af(f:=json.loads(mt[2]),list)else f["f"]if f["cf"]==A["cf"].get(cik)else None)if(st:=A["st"].get(cik))is not None and(mt:=A[_bJ].get(cik))is not None and(mt[0],mt[1])==st else None,None,(ValueError,TypeError,KeyError));_an=lambda z,cik,y:(f:=_aa(z,cik))is not None and all((cik,_wm_of(f,d))in z[_U9]for d in y);_au=lambda w,text,layer,unit,fx_rates,k8,v,d,cfg,end,pit_conn=None,p=None,q=None,sp=None,x=False:json.dumps([w.get("s"),text,bool(layer),None if unit is None or unit==_AM else[_PF((fx_rates or{}).get(unit)),*([t11.spot_fx_usd(pit_conn,unit,end,fx_rates,366)[0],t11.spot_fx_usd(pit_conn,unit,date.fromordinal(_DO(end)-365).isoformat(),fx_rates,366)[0]]if pit_conn is not None and end else[])],check_filing_killers(k8,v,d,cfg,periodic_filed=p,quarter_end=end,periodic_form=q),_TC(lambda:has_item_2_01(k8,end,d,cfg[_K35]),"ERR")if end else None,bool(k8),sp,x],default=str);_ap=lambda u,o,n,r,s,t:(p:=gu._pu(u),m:=p["m"],(None,None,None,[],{},None)if m is None else(a:={**m,_aQ:n,_aN:o-_DO(m[_L])>m.get(_cd,gu.FRESH_QUARTER_DAYS)},q:=p["q"],None if(q[0]!=r(p["u"],m[_L],m.get(_K14),m.get(_bL))or q[3]and(q[4]!=n or q[5]!=t())or s(a,q[1])and"v5"not in p)else(a,q[1],q[2],[p["v5"]]if"v5"in p else[],{_aw:p["u"],**({"fp":q[6]}if len(q)>6 else{})},{_U6:p["c"],_bf:p["pv"],_av:p["dei"]}))[-1])[-1];_ad=lambda inp,t:(inp.bar_stats().get(cp.bar_cache_name(t).upper())or[None,None])[:2];_v=lambda m,l:m["ub"][l]if l in m["ub"]else m["ub"].setdefault(l,_TC(lambda:(lambda r:t11._pu(r[1])if r and r[0]==m["e"]else{})(m["c"].execute(_cz,(f"ub|{l}",)).fetchone()),{}));_aq=lambda k,inp,t,j:e if(e:=_v(k,j).get(str(t).upper()))and e[0]==_ad(inp,t)else None;_ar=lambda h,inp,t,b,i,ac,nb:(_v(h,b).__setitem__(str(t).upper(),[_ad(inp,t),i,ac,nb]),h[_a8].add(b));_ak=lambda f,cik,g,c,e,facts,metrics,unit,q,d:None if not(facts is None or _Af(facts,dict))else(mv:=None if c is not None else _e(facts)if facts and _bf in facts else{"cf":f["cf"].get(cik),"f":_e(facts)if facts else[]},a:=c if c is not None else mv if _Af(mv,list)else mv["f"],p:={"m":None}if metrics is None else{"m":metrics,"u":unit,"c":facts.get(_U6),"pv":facts.get(_bf),"dei":gu.pit_facts_for(facts,e,_DEI_TAG)[_av],"q":q,**({"v5":d[0]}if d else{})},(b:=_TC(lambda:gu._pz(p),None,(TypeError,ValueError)))is not None and gu._pu(b)==p and f["new"].append((cik,g,mv,_wm_of(a,e),b)))[-1]
def _deflate_sec_fx(metrics,rev_series,unit,day,pit_conn,fx_rates):
 if not metrics or not unit or str(unit).upper()==_AM or pit_conn is None:return metrics,False
 if not _Af(pit_conn,gu.sqlite3.Connection)or not(h:=metrics.get(_L)):return metrics,False
 f=day.isoformat();fb=gu.spot_fx_usd(pit_conn,unit,f,fallback=fx_rates)[0];b=lambda e:gu._flow_fx(pit_conn,unit,e,day,f,fb,fx_rates);c=_DO(h);a=365 if metrics.get(_bd)==_AS else 91;pr=_near(rev_series or{},h,a);d=_DO(pr[_G])if pr and pr.get(_G)else c-a;y0,g=metrics.get(_aG),metrics.get(_aL);y1=gu.deflate_fx_growth(y0,c,365,b);e=gu.deflate_fx_growth(g,d,365,b)
 if y1==y0 and e==g:return metrics,False
 cs=round(top.capture_score({_aG:y1,_aL:e,_aI:metrics.get(_aI),_aO:metrics.get(_aO)})[0],4)if y1 is not None else 0.;return{**metrics,_aG:y1,_aL:e,_bP:None if y1 is None or e is None else y1-e,_c2:cs},True
def _u(d):
 if not d or d.get(_cr):return
 c,st,a=d["c"],d["st"],d["e"];d[_bJ]={k:(m,z,f)for k,m,z,f in c.execute(Z_[379])};d[_U9]={(k,w):b for k,w,m,z,b in c.execute(Z_[380],(a,))if st.get(k)==(m,z)};d[_cr]=True
def _us_day_base_sig(inp,z,ids,x,keep,u,fx_rates,w,y):
 a=_GA(inp,Z_[452],{});g=any(n in a and a[n]is not a.get(_bM,{}).get(n)for n in(_aS,_a3));j=["OVR",a.get(_aS),a.get(_a3)]if g else[_TC(lambda p=p:[(s:=p.stat()).st_mtime_ns,s.st_size],None,OSError)for p in(inp.root/_cA,inp.root/Z_[14])];t,m=_dattr(inp,_b0),_dattr(inp,Z_[376]);h=next((["F",k]for k,v in gu._ROSTER_FILE_CACHE.items()if v[0]is t),None)or["D",t];f=_TC(lambda:hashlib.blake2b(marshal.dumps(m,4)).hexdigest(),None,(ValueError,TypeError))or m;q=inp.bar_stats();c=a[_cn]if q is a.get(_bp)and _cn in a else hashlib.blake2b(marshal.dumps(sorted((k,int(v[0]),int(v[1]))for k,v in q.items()),4)).hexdigest()
 if q is a.get(_bp):a[_cn]=c
 l,o=z["st"],z["cf"];b=_TC(lambda:hashlib.blake2b(marshal.dumps([(ik:=int(k)if type(k)is int or str(k).isdigit()else str(k),l.get(ik),tuple(n)if(n:=o.get(ik))else None,r)for k,r in x],4)).hexdigest(),None,(ValueError,TypeError));e=_TC(lambda:hashlib.blake2b(marshal.dumps({s:fm for _,r in x if(fm:=u.get(s:=str(r["t"]).upper()))is not None},4)).hexdigest(),None,(ValueError,TypeError))if b is not None else None;i=[b,e]if e is not None else[(int(k)if str(k).isdigit()else k,l.get(int(k))if str(k).isdigit()else None,o.get(int(k))if str(k).isdigit()else None,r,u.get(str(r["t"]).upper()))for k,r in x];d=_TC(lambda:hashlib.blake2b(marshal.dumps([fx_rates,_dattr(inp,_cP),_dattr(inp,_bF),_dattr(inp,_ba),_dattr(inp,_aU),w],4)).hexdigest(),None,(ValueError,TypeError));return hashlib.sha256(json.dumps([z["e"],gu._xs(inp),len(ids),hashlib.blake2b(marshal.dumps(list(ids),4)).hexdigest(),sorted(keep),bool(u),i,c,y,j,h,f,d if d is not None else[fx_rates,_dattr(inp,_cP),_dattr(inp,_bF),_dattr(inp,_ba),_dattr(inp,_aU),w],_GA(inp,_b8,None),_GA(inp,Z_[228],None)],sort_keys=True,default=str).encode()).hexdigest()
def _live_kl(ax,bars,c):
 z,k=lambda r:_Af(r,(list,tuple))and len(r)>1 and r[0]==_4,(ax or{}).get("kl")or()
 if not any(map(z,k)):return ax
 b=[x for x in bars()or()if x[0]<=c and len(x)>3]
 def live(r):a=z(r)and{"25":1e5,"15":5e6}.get(str((*r,"")[2])[:2]);f=a and cp.parse_iso_day(str(r[1]));q=f and[x[1]*x[3]for x in b if x[0]>=int((f+timedelta(15)).strftime(_cx))and _PF(x[1])and _PF(x[3])]or();return len(q)>4 and median(q)>=a and _PF(max(b,key=lambda x:x[0])[1])
 return{**ax,"kl":[r for r in k if not live(r)]}
def evaluate_us(inp,ids,days,pinned=()):
 from bisect import bisect_right;from concurrent.futures import ThreadPoolExecutor;se=_GA(inp,_c7,None);xs=lambda s,i:se(s,i)if callable(se)else None;aj,bv,ak=inp.cfg,{d:{}for d in days},[(k,ag)for k in ids if _Af(ag:=inp.records.get(k),dict)and ag.get("t")];ct=inp.pending_for if callable(_GA(inp,Z_[287],None))else lambda _d:_GA(inp,Z_[486],{});cw=timedelta(days=int(aj[_aA].get(_cM,365)));bg={str(s).upper()for s in pinned};a2=[(d,d.toordinal(),d.isoformat(),int(d.strftime(_cx)),(d-cw).isoformat(),ct(d))for d in days];ad,ac,be,bp,a6=_dattr(inp,_ch,None)or None,_dattr(inp,_co),_dattr(inp,_bW),_GA(inp,_bQ,None),_GA(inp,Z_[242],None);aa,g=inp.us_cache()if callable(_GA(inp,Z_[456],None))else None,_GA(inp,_K45,None);g=g if _Af(g,gu.sqlite3.Connection)else None;b3=None if g is None else gu._db_stat(g);bs=(check,_v5_extra_metrics,gate_reason,equity_capture_severity)==_z and(gu.score_v5,gu.build_serenity_audit,gu.facts_metrics_bundle,gu.fpi_overlay)==gu._ORIG_US_GU_HOOKS;ab,h={},[]
 if aa is not None and not _GA(inp,Z_[245],None)and bs and(g is None or b3 is not None):
  bh=_TC(lambda:_us_day_base_sig(inp,aa,ids,ak,bg,ac,ad,be,b3))
  if bh is not None:
   bx=bool(_GA(inp,_b8,None))
   for x in a2:
    fs=_TC(lambda a=x[2]:inp._fs_sig(inp.pec(),a))if bx and callable(_GA(inp,Z_[494],None))else None;cg=hashlib.sha256(json.dumps([bh,x[2],x[5],fs],sort_keys=True,default=str).encode()).hexdigest();ab[x[0]]=cg;cm=_TC(lambda b=x[2]:aa["c"].execute(_cz,(f"us_day|{b}",)).fetchone(),None,gu.sqlite3.Error)
    if cm and cm[0]==cg and(cn:=_TC(lambda:[gu._day_pu(f"us_day|{x[2]}",cg,cm[1])],None,gu._PEC_ERR)):bv[x[0]]=cn[0]
    else:h.append(x)
   if not h:return bv
  else:h=a2
 else:h=a2
 _u(aa);ap=[x[0]for x in h];p=len(h)>1;bm,az,bt,rc=_GA(inp,Z_[331],None),{},{},aj.get(_bv)or{};b8={str(r["t"]).upper():r["t"]for _,r in ak};au=lambda s,a:tb if len(tb:=gu._LiteBars(b for b in(bt[s]if s in bt else bt.setdefault(s,bm(b8[s])if callable(bm)else None))or()if b[0]<=a))>=int(aj[_aA][_U38])and not setattr(tb,Z_[292],None)else None;ca=.5*min(float(aj[_aA][_bN]),float(rc.get(_dl,1e30))if rc.get(Z_[283])else 1e30);a8={};c1=lambda s,x:a8[s,x[0]]if(s,x[0])in a8 else a8.setdefault((s,x[0]),m[1]if aa and(m:=_v(aa,x[2]).get("~"+s))and m[0]==_ad(inp,b8[s])else(lv:=None if(tb:=au(s,x[3]))is None else liquidity(tb,x[0],aj),aa and(_v(aa,x[2]).__setitem__("~"+s,[_ad(inp,b8[s]),lv]),aa[_a8].add(x[2])),lv)[-1])
 def _pre(it):
  s=str(it[1]["t"]).upper()
  if s not in bg and(lq:={x[0]:lv for x in h if(lv:=c1(s,x))is not None and lv["dv"]is not None and lv["dv"]<ca}):az[s]=lq
 if len(ak)>20 and hasattr(inp,Z_[158]):
  with ThreadPoolExecutor(max_workers=min(8,os.cpu_count()or 4))as ex:[_pre(it)for it in ak]if aa else list(ex.map(_pre,ak));cu=[it for it in ak if len(cv:=az.get(str(it[1]["t"]).upper())or{})<len(ap)and not(aa and _an(aa,int(it[0]),[x[2]for x in h if x[0]not in cv]))];list(ex.map(lambda it:inp.facts(int(it[0])),cu))
 else:[_pre(it)for it in ak]
 for nq,(ch,ag)in enumerate(ak,1):
  if aa and nq%gu._CK==0:inp.us_flush()
  e,t=int(ch),str(ag["t"]).upper();bc,an,co=_am(inp,t,ag.get("s"));H=bool(bc and str(ag.get("s")or"").strip()=="6199");B,C=(None,f"{an} data center")if H else(ag.get("s"),an);b1,lq=gu.archetype_of(t,C,None,B),az.get(t)or{};c0={_A:t,_U6:e,_W:ag.get("n")or"",_S:_AE,_aB:ag.get("s"),_bh:co,_az:bc,_bw:_r(bool(bc)),_ay:an,_E:0.,_aK:_AI,_R:False,_N:None,_P:[],_K18:_Ae,_V:inp.phases.get(t),_K:None,_bk:None,_aE:True,_aV:None,_J:b1}
  if len(lq)==len(ap):
   for d in ap:bv[d][t]={**c0,_P:[],_N:_q1,_a4:lq[d]}
   continue
  cx,b7,ay,al={},{},{},{};a0=lambda c=e,b=cx:b["f"]if"f"in b else b.setdefault("f",(lambda r:r if _Af(r,dict)else None)(inp.facts(c)));ce=aa["st"].get(e)if aa else None;ah=_aa(aa,e)if ce is not None else None;by=lambda r=ag,bb=b7:bb["b"]if"b"in bb else bb.setdefault("b",inp.bars(r["t"]));bq=(ah if ah is not None else((a6[e]if e in a6 else a6.setdefault(e,_e(a0())))if a6 is not None else _e(a0()))if a0()else[])if p else[];ax=I=ac.get(t)if _Af(ac.get(t),dict)else None;am,at=(ax or{}).get("k8"),((ax or{}).get("atm")or{}).get("tx");br=(lambda c=e:inp.bulk_acq_facts(c))if hasattr(inp,Z_[187])else lambda c=e:inp.bulk_facts(c);b9=f"{an} {ag.get('n')or''} {' '.join(ag.get('fk')or())}"
  for d,bk,i,b0,av,ba in h:
   if d in lq:bv[d][t]={**c0,_P:[],_N:_q1,_a4:lq[d]};continue
   ax=_live_kl(I,by,b0);cf=(ax or{}).get("kl");D=_f4_cluster(ax,i,date.fromordinal(bk-90).isoformat());wm=bisect_right(bq,i)if p else-1;ck=_wm_of(ah,i)if ah is not None else None;bw=_TC(lambda:_ap(ci,bk,i,lambda unit,end,pf=None,fm=None:_au(ag,b9,bc,unit,ad,am,ax,d,aj,end,g,pf,fm,xs(t,i),D),lambda m,q:t in bg or not m[_aN]and q in RADAR_EXITS,lambda:aa["cf"].get(e)),None,(ValueError,TypeError,KeyError,IndexError,cp.zlib.error))if ck is not None and(ci:=aa[_U9].get((e,ck)))is not None else None;ai,j,aw=[],None,False
   if bw is not None:a,n,w,ae,o,y=bw
   elif p and wm in ay:y,(ao,ae,j,o,aw)=a0(),ay[wm];a={**ao,_aN:bk-_DO(ao[_L])>ao.get(_cd,t11.FRESH_QUARTER_DAYS)}if ao is not None else None
   else:y=a0();a,j=_as(t11.facts_metrics_bundle(y,e,d),y,i,inp,t)if y else(None,{});o,ae=_v5_pre(y,a,i,j),[];a,aw=_deflate_sec_fx(a,j,o.get(_aw),d,g,ad);ay.update({wm:(a,ae,j,o,aw)}if p else{})
   bv[d][t]=c={**c0,_P:[]}
   if a is None:
    c[_N]=_AI
    if bw is None and ce is not None:_ak(aa,e,ce,ah,i,y,None,None,None,None)
   else:
    cd=(wm,tuple((str(r[0]),str(r[1]))for r in am or[]if av<=str(r[0])<=i),tuple((str(r[0]),str(r[1]))for r in cf or[]if av<=str(r[1])<=i),(str(at[0]),tuple(at[2]))if _Af(at,list)and len(at)>=3 and av<=str(at[0])<=i else())if p else()
    if bw is None and p and cd in al:n,w,ai=al[cd]
    elif bw is None:
     n,w=check(y,a,am,d,aj,lambda:(ai.append(1),br())[-1],rev_series=j,fx_rates=ad,filing_rec=ax,sic=ag.get("s"),has_verified_layer=bool(bc),pre=o,text=b9,pit_conn=g,_fx_deflated=True)
     if aw and _7 not in w:w=[*w,_7]
     al.update({cd:(n,w,ai)}if p else{})
    a3=1. if(u:=o.get(_aw))in(None,_AM)else gu.spot_fx_usd(g,u,i,fallback=ad)[0];a4=bool(o["fp"])if"fp"in o else a.get(_bd)==_AS or bool(y and(cy:=[(f,fm)for f,fm in t11.filing_index(y)if f<=i])and t11._filer(cy)=="FPI");a9,cl=a,(n,w);a,n,w=_fpi_fuse(inp,t,a,d,n,w,am,ax,aj,is_fpi=a4,u_fx=a3,unit=u);a5=_AT in w;a={**a,_aN:bk-_DO(a[_L])>t11.FRESH_QUARTER_DAYS}if a5 else a;bf=(_aq(aa,inp,ag["t"],i)if aa else None)if(z:=t in bg or n in RADAR_EXITS and not a[_aN]or(a8[t,d]if(t,d)in a8 else au(t,b0))is None)else None;bi=(None if bf else by())if z else None;b5=bf[1]if bf else liquidity(bi,d,aj)if z else a8[t,d]if(t,d)in a8 else liquidity(au(t,b0),d,aj);b2=(bf[2],bf[3])if bf else(gu.acute_drawdown_break(bi,b0),_GA(bi,Z_[292],0)is not None and(gu._fast_bisect_bars(bi,b0)if _GA(bi,_bz,False)else sum(1 for b in bi if b[0]<=b0))<aj[_ce][Z_[227]])if z else None;_ar(aa,inp,ag["t"],i,b5,*b2)if z and aa and not bf else None;c[_a4]=b5;a1=_ac(inp,t,y,b5["px"],d);cr,bd,ar=a1[_cj],a1[_bB],a1[_b7];c[_dj]=cr;bn=t in bg or not a[_aN]and n in RADAR_EXITS;ae.append(_v5_extra_metrics(y,a9,i,j,o))if bn and not ae and bw is None else None;af=(ae[0]if ae else _v5_extra_metrics(ff:=a0(),a9,i,t11.facts_metrics_bundle(ff,e,d)[1]if ff else{},dict(o)))if bn else{}
    if af.get(_a1)==0. and has_item_2_01(am,a[_L],d,aj[_K35]):af={**af,Z_[49]:None}
    E={**af,**a,_P:w};a7,b6=equity_capture_severity(E,cr,bd,inp.limits,aj,atm_q_sales_pct=ar,b5_12m=sum(1 for fd in((ax or{}).get("atm")or{}).get("b5")or()if _Af(fd,str)and av<=fd<=i));c[_V]=None if c[_V]=="BROKEN"and a7 not in(_AW,_F)and _dil_psc_ok(a0(),i,E,inp,t)else c[_V];c4=_c4(af,b5["px"],a3,a9 if a4 else a,t,is_fpi=a4,split=_splits_after(inp,t,af.get(Z_[85]),i));x9=a5 and(_cb in a or abs(_DO(a[_L])-_DO(a9[_L]))>10);l=[*w,*b6,*(a.get(_b6)or()),*c4.pop(_P,()),*[Z_[46]]*bool(af.get(_cW)and not x9)]+([_AV]if bd and cr is None and ar is None else[]);A=gate_reason(E,t in ba,c[_V],b5,cr,inp.limits,aj,n,eq_severity=a7,atm_q_sales_pct=ar,actions_corrupt=bool(_Af(ba,dict)and ba.get(_br)));bj=bk-_DO(a[_L]);bz=1. if bj<=180 else max(.25,1.-(bj-180)/365.);b4=not a[_aN]and n in RADAR_EXITS and a7 not in(_AW,_F)and c[_V]not in aj[_aA][_b2]and not b5.get(_cf);bu=_PF(a.get(_aF))or(None if(cz:=_FF(a.get(_Y)))is None or not a3 else cz*a3);cs=({k:v*a3 if type(v)in(int,float)and not re.search(_PC['sm_no_fx'],k)else v for k,v in af.items()if not(x9 and k in(_cb,"cfo",Z_[112],Z_[84],_ck,Z_[87]))}if a3 else{})if a5 else af;bl={**a,**cs,**c4,**({**a,**({_Y:bu}if bu else{})}if a5 else{}),_P:l,_bB:bd,_K18:a7,**({Z_[103]:True}if D else{})};F,G=cp.calc_yields(bl.get(_by)if a5 else af.get(_by),bl.get(_bx)if a5 else af.get(_bx),bl.get(_a5)if a5 else af.get(_a5),bl.get(Z_[39]),1. if a5 else a3,Z_[10]in l,a.get(_O))
    if F is not None:bl[Z_[2]]=F
    if G is not None:bl[Z_[3]]=G
    aq=bp(t,d,bl)if callable(bp)else _FF(be.get(t));cb,cq,cc=t11.score_v5(bl,sic=B,text=C,symbol=t,lead_confidence=aq,freshness=bz,tier1_eligible=b4);c[_V]=cyclical_peak_phase(cc,bl,l,c[_V]);c[_J]=None if cc.get(_cR)==Z_[288]else cc.get(_J)or c.get(_J);l=list(dict.fromkeys([*l,*gu.erosion_flags(bl,l,aj[_K35])]));sy,gm=_FF(a.get(_O)),_FF(a.get(_T));c.update(flags=l,equity_capture=a7,score=cb,basis=cq,yoy=a[_aG],quarter=a[_L],shares_yoy=None if sy is None else round(sy,4),lead_confidence=None if aq is None else round(aq,4),gross_margin=None if gm is None else round(gm,4),eligible=A is None,exit_reason=A,**{k:xv for k in _af if(xv:=bl.get(k))is not None}if a5 else{k:xv*a3 for k in _af if(xv:=af.get(k))is not None}if a3 else{},**_buffett_fields(bl,1. if a5 else a3,bu),**({Z_[0]:True}if bl.get(Z_[0])is True and c.get(_J)!=Z_[13]else{}));gu.finish_row(c,a,l,aj,lambda:b2[0]if z else gu.acute_drawdown_break(au(t,b0),b0),bu);c.update(ready=False,wait_reason=_AY)if(b2[1]if z else False)else c.update(ready=False,wait_reason=Z_[104])if not y else c.update(ready=False,wait_reason=Z_[116])if aj[_ce].get(Z_[254])and not str(ag.get("n")or"").strip()else None;_ak(aa,e,ce,ah,i,y,a9,o.get(_aw),[_au(ag,b9,bc,o.get(_aw),ad,am,ax,d,aj,a9[_L],g,a9.get(_K14),a9.get(_bL),xs(t,i),D),*cl,bool(ai),i if ai else None,aa["cf"].get(e)if ai else None,a4],ae)if bw is None and ce is not None else None
    if ac and ax is None:c[_bS]=True
    if ac and ax is None and t not in bg and c[_R]and c[_aE]:c.update(ready=False,wait_reason=_Z)
 if aa:
  inp.us_flush()
  if ab:
   bo=[(f"us_day|{x[2]}",ab[x[0]],ci)for x in h if x[0]in ab and(ci:=_TC(lambda v=bv[x[0]]:gu._pz(v),None,(TypeError,ValueError)))is not None]
   if bo:cj=max(8,len(days));gu._pec_w(aa["c"],lambda c:(c.executemany(_U36,bo),c.execute(f"DELETE FROM run_memo WHERE k LIKE 'us_day|%' AND k NOT IN (SELECT k FROM run_memo WHERE k LIKE 'us_day|%' ORDER BY k DESC LIMIT {cj})")))
 return bv
def _ab(inp,r):a=str(r[_A]).upper();f=_dattr(inp,_b0).get(a)or{};d,e=_dattr(inp,_ba).get(a),_dattr(inp,_aU).get(a);g,c=r.get(_aB)or f.get(_aB),str(r.get(_cy)or f.get(_cy)or"").strip();b=str(r.get(_W)or f.get(_W)or _dattr(inp,_cY).get(a)or"");h=d[1]if d else c or(e[1]if e else Z_[381]);return g,b,c,h,d,e,gu.non_operating_financial(g,f"{h} {c} {b}",inp.cfg.get(_K35)or{})
def _o(inp,day=None):
 if not(_Af(tw:=_GA(inp,Z_[161],None),list)and tw):return{}
 import bottleneck_top20_v3 as top20,global_universe as gu,global_universe as t11
 for r in(az:=inp.cfg[_ca],a0:=[{**r,_K:al[0],_bD:al[1],_cq:al[2]}for r in tw if _Af(r,dict)and r.get(_A)and None not in(al:=tuple(_FF(r.get(k))for k in(_K,_bD,_cq)))and al[2]>=az[Z_[431]]and al[0]>=az[_cZ]and al[1]>=az[_cZ]and(day is None or gu._tw_ym_pit_ok(r.get("ym"),day))],(aq:=sorted(a0,key=lambda r:(-r[_K],str(r[_A]))),an:={r[_A]for r in aq if _ab(inp,r)[6]},b3:=[r for r in aq if r[_A]not in an][:az[Z_[356]]or None]+[r for r in aq[:az[Z_[356]]or None]if r[_A]in an],ae:=_GA(inp,_ch,None)),(bm:=ae.get("TWD")if _Af(ae,dict)else None,bb:=callable(_GA(inp,"bars",None))and day is not None,am:=_GA(inp,"_conn",None)or(gc if _Af(gc:=_GA(inp,_K45,None),gu.sqlite3.Connection)else None)),(bp:=_dattr(inp,_bF),a5:=_dattr(inp,Z_[348],{Z_[421]:20.,Z_[422]:50.}),bf:=_dattr(inp,_aU),ba:=_dattr(inp,_bW),au:=f("TW")if callable(f:=_GA(inp,Z_[124],None))else _dattr(inp,_aS)),ag:=gu._pend(inp,day),(av:=_GA(inp,_bQ,None),e:=(day or _utd()).isoformat(),g0:=gu.spot_fx_usd(am,"TWD",e,fallback=ae)[0]if am is not None else gu.fx_usd("TWD",ae),b5:={},x:=bool(_Af(ag,dict)and ag.get(_br))),b3)[-1]:
  if((o:=str(r[_A]).upper(),y:=r[_K]/1e2,a4:=None if(gu._norm_ym(r.get("ym"))or"")[5:7]=="01"else r[_bD]/1e2,s:=None,j:=False,bu:={},h:=None,B:=False),m:={_c2:top20.capture_score({_aG:y,_aL:a4})[0],_aG:y,_aL:a4,_bP:None if a4 is None else y-a4,_aI:None,_aO:None,_O:None,_b3:None,_bX:None,_aN:False,_bU:Z_[193]},_Af(ak:=au.get(o),dict)and ak)[-1]:a=[(bl,b2)for bl,b2 in gu._pit_rows(ak,_bO,e)if b2>0];ah=[bl for bl,_ in a[-4:]]if len(a)>=4 else[];by=len(a)>=4 and gu._quarter_gap_ok(ah);p=not by and len(a)>=4 and gu._semi_gap_ok(ah);i=ah[-2:]if p else ah if by else[];h=i[-1]if i else a[-1][0]if a else None;w,a3=a[-1][1]if a else None,a[-3][1]if p and a[-3][1]>0 else gu._year_ago_val(a,h)if h else None;d=(a[-1][1]+a[-2][1]if p else sum(b for _,b in a[-4:]))if i else None;bk,bt,b7,bq,br,ay,s,aj,bd,ar,bv,bj,bu=gu._nonsec_ttm_pack(ak,e,i,ah[:2]if p else p4 if len(p4:=[bl for bl,_ in a[-8:-4]])==4 and gu._quarter_gap_ok(p4)else[],a);E=gu._pit_rows(ak,Z_[7],e)or gu._pit_rows(ak,Z_[8],e);ar,H=gu._split_relief(o,day or _utd(),inp,ak,e,i,E,ar);B=ar is not None and ar<=-.4;ar=None if B else ar;bu[Z_[119]]=bu.pop("_gmh");ax=gu._div(bt,d)if d and d>0 else gu._div(dict(bk).get(h),w)if h and w and w>0 else None;j=ax is not None and cp.is_synthetic_full_gm(ax,1.,bool(gu._pit_rows(ak,Z_[78],e)or gu._pit_rows(ak,Z_[105],e)));ax=None if j else ax;a6,a7=(dict(bk).get(h),gu._year_ago_val(bk,h))if h else(None,None);u=a6/w-a7/a3 if a6 is not None and a7 is not None and w and w>0 and a3 and a3>0 else None;u=None if j else u;m.update({ek:ev for ek,ev in{_T:ax,_aI:u,_O:ar,"ebit":bq,Z_[42]:d,_Y:d,_cb:br,Z_[84]:br,_bj:s,_c0:None if s is None or bu.get(_a5)is None else s-abs(bu[_a5]),"cfo":ay,_ck:ay,_c8:aj,_a2:bd,Z_[156]:bv,_c1:bj,_dp:gu._div(s,d)if d and d>0 else None,**bu}.items()if ev is not None})
  n,be,ac,q,t,aa,bn=_ab(inp,r);m[Z_[332]]=bn
  if j:m.pop(Z_[6],None);m.pop(Z_[239],None)
  if bn:m.pop("iroic",None);m.pop(Z_[6],None);m.pop(Z_[0],None)
  ap,a1=o in _GA(inp,Z_[291],_GA(inp,_dk,set())),bp.get(o);at=m.get(_Y)if m.get(_Y)is not None else b6[-1][1]if _Af(ak,dict)and ak and(b6:=gu._pit_rows(ak,_cN,e))and(ad:=cp.parse_iso_day(b6[-1][0]))is not None and((day or _utd())-ad).days<=gu.MAX_ANNUAL_PROXY_AGE_DAYS else None;g=g0;m[_aF]=bg=at*g if at is not None and g else None;f,bi=None if ap else Z_[74],t[0]if t else aa[0]if aa else None;af,bc=equity_capture_severity(m,None,False,a5,inp.cfg);D=inp.cfg.get(_K35)or{};A=None if m.get(_a2)is None else m[_a2]+(m.get(_cI)or 0.);z=_2 if bn else Z_[66]if m.get(_Y)and(m.get(_T)is not None and m[_T]>float(D.get(Z_[201],1.05))or m.get(Z_[84])is not None and m[Z_[84]]>float(D.get(Z_[200],1.05))*m[_Y])else _6 if m.get(_T)is not None and m[_T]<=0. else Z_[75]if m.get(_aI)is not None and m[_aI]<=float(D.get(Z_[202],-.1))else Z_[68]if(m.get("ebit")or 0)<0 and(m.get("cfo")or 0)<0 and A is not None and A>=0 and 4.*A/abs(m["cfo"])<float(D.get(Z_[203],4.))else _AK if bu.get(_dp,0)is not None and gu.fcf_burn_unfunded(s,m.get(_Y),A,bu.get(_dp))else None;ab=inp.bars(o)if bb and day is not None else None;a8=g if _PF(g)else bm;bh=liquidity(ab,day,inp.cfg,fx_rate=a8)if ab is not None and _PF(a8)else None;bo=h if _Af(ak,dict)and ak and h else e;sh=next((v for k in(Z_[7],Z_[8])if(pr:=gu._pit_rows(ak,k,e))and abs(_DO(bo)-_DO(pr[-1][0]))<=400 and(v:=_PF(pr[-1][1]))),None)if _Af(ak,dict)else None;m.update(_c4({**m,_b9:sh,_bE:gm*m[_Y]if(gm:=m.get(_T))is not None and m.get(_Y)else None},(bh or{}).get(Z_[327]),g,m,o));F,G=cp.calc_yields(m.get(_by),m.get(_bx),m.get(_a5),m.get(Z_[39]),g,False,m.get(_O))
  if F is not None:m[Z_[2]]=F
  if G is not None:m[Z_[3]]=G
  bs=ab is not None and gu.is_halted_5d(ab,day,max_bad_days=int((inp.cfg.get(_aA)or{}).get(_bu,inp.cfg.get(_bu,2))));c=gate_reason(m,o in ag or(ab is not None and day is not None and gu.offer_holds(ab,int(day.strftime(_cx)))),a1,bh if bh is not None else{_bi:True,_bG:True},None,a5,inp.cfg,z,eq_severity=af,actions_corrupt=x);c=Z_[115]if bs and c in(None,_q1,_q3,Z_[349])else c;ap,f=(False,_AY)if ab is not None and day is not None and sum(1 for b in ab if b[0]<=int(day.strftime(_cx)))<inp.cfg[_ce][Z_[227]]else(ap,f);ao=c is None;a9=ao and z is None and af not in(_AW,_F)and a1 not in inp.cfg[_aA][_b2];m[_K18]=af;l=av(o,day,m)if callable(av)else _FF(ba.get(o));aw=f"{q} {ac}"if ac and ac not in q else q;b0,b1,bx=t11.score_v5(m,sic=n,text=aw,symbol=o,lead_confidence=l,freshness=1. if h is None or(bj:=_DO(e)-_DO(h))<=180 else max(.25,1.-(bj-180)/365.),tier1_eligible=a9);C=m.get(_Y)or 0.;ai,bw,bz=[*bc,Z_[141],Z_[224],*((Z_[9],)if j else()),*((Z_[54],)if B else()),*((Z_[58],)if m.get(_aI)is not None and m[_aI]<=float(D.get(Z_[207],-.03))else()),*((Z_[96],)if(m.get("ebit")or 0)>0 and m.get("cfo")is not None and m["cfo"]<0 else()),*((Z_[76],)if s is not None and C>0 and 0<s<=C and s-abs(bu.get(_a5)or 0.)>0 else()),*((Z_[37],)if m.get(Z_[156])is not None and gu._mat(m.get(Z_[199]),C)and gu.sa._wcr(m[Z_[156]],y)>float(D.get(Z_[204],.25))else()),*((Z_[44],)if m.get(_c1)is not None and gu._mat(m.get(Z_[157]),C)and gu.sa.inv_gap(m,m[_c1],y)>float(D.get(Z_[205],.25))else())],_FF(m.get(_O)),_FF(m.get(_T));ai=list(dict.fromkeys([*ai,*gu.erosion_flags(m,ai,D)]));a1=cyclical_peak_phase(bx,m,ai,a1);b4={_A:o,_U6:None,_W:be or o,_S:"TW",_aJ:"TWD",_aB:n,_bh:str(n)[:2]if n else None,_az:bi,_ay:q,_E:b0,_aK:b1,_R:ao,_N:c,_P:ai,_K18:af,_bw:_r(bool(t or ac or bi)),_V:a1,_K:y,_bk:r.get("ym"),_aE:ap,_aV:f,_bb:None if l is None else round(l,4),_O:None if bw is None else round(bw,4),_T:None if bz is None else round(bz,4),**({_a4:bh}if bh is not None else{}),**{k:v*g for k,v in((_bj,s),*((k,m.get(k))for k in(_a5,_by,_bx)))if g and _FF(v)is not None},**_buffett_fields({**m,_P:ai},g,bg),**({Z_[0]:True}if m.get(Z_[0])is True and not bn else{})};b4[_J]=None if bx.get(_cR)==Z_[288]else bx.get(_J)or gu.archetype_of(o,aw,m,sic=n);b5[o]=gu.finish_row(b4,m,ai,inp.cfg,lambda:ab is not None and gu.acute_drawdown_break(ab,int(day.strftime(_cx))),bg)
 return b5
def candidate_ids(inp,q,*,ref_day=None):f=inp.cfg[_ca];j=[f"{r['c']:010d}"for r in t11.ranked(inp.records)[:f[_bt]or None]];b,i=set(j),{str(r["t"]).upper():k for k,r in inp.records.items()if r.get("t")};m=set(q);[b.add(k)or j.append(k)for s in sorted(m)if(k:=i.get(s))and k not in b];[b.add(k)or j.append(k)for s in sorted(_bnk_cat()|set(_dattr(inp,_aU)))if"."not in s and(k:=i.get(s))and k not in b]if not f[_bt]or int(f[_bt])>=50 else None;(h:={e.name[3:13]for d in(_GA(inp,Z_[495],None),_GA(inp,Z_[158],None))if _Af(d,Path)and d.is_dir()for e in os.scandir(d)if e.name.startswith("CIK")and(e.name.endswith(Z_[460])and len(e.name)==21 or e.name.endswith(".json")and len(e.name)==18)and e.name[3:13].isdigit()},[b.add(k)or j.append(k)for k in sorted(h)if k in inp.records and k not in b])if not f[_bt]else None;[b.add(k)or j.append(k)for o in sorted(inp.news_radar_ciks)if(k:=f"{o:010d}")in inp.records and k not in b]if f.get(Z_[382],True)and _Af(_GA(inp,Z_[165],None),set)else None;c,a=_GA(inp,Z_[73],None),int(f.get(Z_[166],0)or 0);(n:=ref_day or _utd(),(g:=(n-timedelta(days=a)).isoformat(),l:=n.isoformat()),[b.add(k)or j.append(k)for _,k in sorted(((p,k)for k,p in c.items()if k in inp.records and k not in b and g<=p<=l and p>str((inp.records[k]or{}).get("u")or"")),reverse=True)[:100]])if a>0 and _Af(c,dict)and c else None;return j
evaluate_tw=lambda inp,day=None:{}if not _GA(inp,Z_[161],None)else _o(inp,day)if not(pc:=inp.pec()if callable(_GA(inp,"pec",None))else None)or(sg:=_TC(lambda:_tw_sig(inp,pc,day)))is None else t11.pec_memo(pc,f"tw|{day}",sg,lambda:_o(inp,day));_tw_sig=lambda inp,pc,day:(g:=inp.tw_rows if _Af(_GA(inp,Z_[161],None),list)else[],d:=gu._pend(inp,day),b:=_GA(inp,_bQ,None),ns:=gu._ns_meta(inp,pc),nb:=_GA(inp,_dk,set()),h:=inp.bar_stats()if callable(_GA(inp,Z_[352],None))else{},c:=_GA(inp,"_conn",None)or _GA(inp,_K45,None),e:=gu._db_stat(c)if _Af(c,gu.sqlite3.Connection)else None,at:=[_dattr(inp,k)for k in(_bF,_aU,_ba,_bW,_b0,_cY)],ds:=(day or _utd()).isoformat(),hashlib.sha256(json.dumps([pc["e"],ds,day is None,g,e,_GA(inp,_ch,None),callable(_GA(inp,"bars",None)),_dattr(inp,Z_[348]),bool(_Af(d,dict)and d.get(_br)),{s:[*(a.get(s)for a in at),s in d,b(s,day,None)if callable(b)else None,ns.get(s),s in nb,h.get(cp.bar_cache_name(s).upper()),_TC(lambda:inp.split_events(s,ds))]for s in sorted({str(r[_A]).upper()for r in g if _Af(r,dict)and r.get(_A)})}],default=str).encode()).hexdigest())[-1];rank_key=lambda c,cfg:((f:=cfg[_aA],b:=c.get(_V),d:=set(c.get(_P)or())),e:=f.get(Z_[194])or(Z_[89],Z_[145],Z_[57],Z_[350]),a:=e.index(b)if b in e else len(e)+1 if b in f[Z_[293]]else len(e),(-c[_E],a,int(c.get(_K18)==_Aa),int(_5 in d),len(d&_k),int(c.get(_aK)not in("FULL",_Ac)),int(_H not in d),int(not all(((v:=_FF(c.get(k)))is not None and v>=t)or(k==Z_[59]and c.get(_S)!=_AE and v is None)for k,t in(("roic",.15),(Z_[59],.1),(Z_[33],0)))),-(c.get(_K)or 0.),c[_A]))[-1]
def _diversify(m,l,cfg):
 pf,n,c,b,a,e=cfg.get(Z_[159])or{},int(cfg[_aR][_aM]),[],[],[],{};h={f:int(pf.get(k,n))for f,k in((_J,Z_[405]),(_bh,Z_[191]))};j,i=float(pf.get(Z_[383],1e2)),(_J,_U)
 for s in m:
  d=[(f,v)for f in h if(v:=(l.get(s)or{}).get(f))];g=i in d and e.get(i,0)>=int(pf.get(Z_[206],3))
  if len(c)<n and not g and all(e.get(k,0)<h[k[0]]for k in d)and(not a or l[s][_E]>=l[a[0]][_E]-j):c.append(s);e.update((k,e.get(k,0)+1)for k in d)
  else:(b if g else a).append(s)
 if len(c)==n:return c+[s for s in m if s not in set(c)]
 for s in a:g=l[s].get(i[0])==i[1];(b if g and e.get(i,0)>=int(pf.get(Z_[206],3))else c).append(s);e[i]=e.get(i,0)+g
 return c+b
def advance(prev,day,g,A,cfg):
 import global_universe as rot;l,q=cfg[_aX],cfg[_aR][_aM]+cfg[_aR][_cv];a,exited,b,f,d=list(prev[_M])if prev else[],{},{},{},0;e=float(l.get(Z_[333],3.))
 for x in list(a):
  if(c:=g.get(x))is None or not c[_R]:exited[x]=(c or{}).get(_N)or"UNAVAILABLE";a.remove(x)
 w=sorted((c for c in g.values()if c[_R]and c[_A]not in a),key=lambda c:rank_key(c,cfg));pf=cfg.get(Z_[159])or{};ab,ad,ac=set(pf.get(Z_[406])or()),int(pf.get(Z_[384],2)),float(pf.get(Z_[385],5.));h,p=[c for c in w if c[_aE]and len(ab&set(c.get(_P)or()))<ad],{c[_A]:c[_aV]for c in w if not c[_aE]}
 if prev is None:
  for s in _diversify([c[_A]for c in h],g,cfg)[:q]:a.append(s);b[s]=_AU
 else:
  j=max(0,min(int(l.get(Z_[413],3)),int(l.get(Z_[414],3)),3,int(l.get(Z_[423],6))-A))
  for c in h:
   if len(a)>=q or d>=j:break
   a.append(c[_A]);b[c[_A]]=_Ad;d+=1
  for c in(c for c in h if ab and c[_A]not in b and not ab&set(c.get(_P)or())):
   z=sorted((s for s in a if len(ab&set(g[s].get(_P)or()))>=ad),key=lambda s:(a.index(s)>=cfg[_aR][_aM],g[s][_E],s));n=next((s for s in z if(c[_E]>g[s][_E]if ac<=0 else c[_E]>=g[s][_E]-ac)),None)
   if d>=j or n is None:break
   a[a.index(n)]=c[_A];exited[n],b[c[_A]]="FORENSIC_EROSION_FAST_EXIT",_AL;d+=1
  if a:
   o=min(g[s][_E]for s in a)
   for c in h:
    if c[_A]not in b:f[c[_A]]=prev.get(_cs,{}).get(c[_A],0)+1 if round(c[_E]-o,6)>=e else 0
  else:f=dict(prev.get(_cs)or{})
  for c in h if len(a)>=q else():
   if d>=j:break
   if f.get(c[_A],0)>=l[Z_[252]]and round(c[_E]-g[n:=min(a,key=lambda s:(g[s][_E],s))][_E],6)>=e:
    a[a.index(n)]=c[_A];b[c[_A]]=_AL
    if b.pop(n,None)is None:exited[n]="OUTSCORED";d+=1
 m={s:g[s][_E]for s in a}
 if prev is None:t,r={_M:sorted(a,key=lambda s:rank_key(g[s],cfg))},{s:_AU for s in a}
 else:u=[s for s in prev.get(Z_[241])or prev[_M]if s in a];t=rot.sticky_rank(u,m,top_n=max(len(a),1),buffer=0,min_delta=e);r=t[Z_[282]]
 i=_diversify(t[_M],g,cfg);y,aa={s:day if s in b else(prev or{}).get(_aW,{}).get(s,day)for s in i},{s:b.get(s,(prev or{}).get(_be,{}).get(s,_AU))for s in i};return{"day":day,_M:i,Z_[240]:m,Z_[480]:b,_aP:exited,_cl:d if prev else 0,_cs:{k:v for k,v in f.items()if v>0},"moves":{s:r[s]for s in i},_aW:y,Z_[279]:dict(list(p.items())[:20]),_be:aa,Z_[241]:t[_M]}
member_rows=lambda entry,e:[{_A:a,_U6:c[_U6],_W:c[_W],_S:c[_S],_bK:d,_E:round(c[_E],6),_aK:c[_aK],Z_[282]:[entry[_be][a]]+([b]if b not in(None,*ENTRY_CODES,Z_[125])else[])+c[_P]+([f"PHASE_{c['phase']}"]if c.get(_V)else[]),_aW:entry[_aW][a],_az:c[_az],_bw:c.get(_bw)or _r(bool(c.get(_az))),_K18:c.get(_K18,_Ae),_ay:c[_ay],_aB:c[_aB],_bh:c[_bh],_V:c.get(_V),**{k:c[k]for k in(_aJ,_J,Z_[318],_L,_K14,_bU)if c.get(k)},**({_K:round(float(c[_K]),4)}if c.get(_K)is not None else{}),**{k:c[k]for k in(_a5,_by,_bx,_bj,_O,_T,_bb,*_BF_NUM)if _FF(c.get(k))is not None},**({Z_[0]:True}if c.get(Z_[0])is True else{}),**({_aC:c[_aC]}if _Af(c.get(_aC),dict)else{})}for d,a in enumerate(entry[_M],1)for c,b in((e[a],entry["moves"].get(a)),)];_p=lambda entry,g,cfg:(a:=cfg.get(_aA)or{},(b:=max(int(a.get(Z_[146],24)),int(a.get(Z_[427],0))),e:=set(entry[_M])),[]if(d:=max(0,b-sum(1 for s in entry[_M]if(g.get(s)or{}).get(_S)==_AE and(g.get(s)or{}).get(_U6)is not None)))==0 else[{_A:c[_A],_U6:c[_U6],_W:c[_W],_S:_AE,_aB:c.get(_aB),_ay:c.get(_ay),_az:c.get(_az)}for c in sorted((c for s,c in g.items()if s not in e and c.get(_S)==_AE and c.get(_U6)is not None and c.get(_R)and c.get(_aE)),key=lambda c:rank_key(c,cfg))[:d]])[-1];_i=lambda f,members,inp=None:((a:=_dattr(inp,Z_[415]),d:={},b:={}),[d.__setitem__(e:=str(m.get(_S)or _AE),d.get(e,0)+1)or(b.__setitem__(m[_J],b.get(m[_J],0)+1)if m.get(_J)else None)for m in members[:20]],{Z_[454]:Z_[390],Z_[386]:sum(a.values()),Z_[387]:dict(sorted(a.items())),Z_[246]:sum(1 for c in f.values()if c.get(_S)==_AE),Z_[388]:sum(1 for c in f.values()if c.get(_S)!=_AE),Z_[289]:sum(1 for c in f.values()if c.get(_S)==_AE and c.get(_R)),Z_[188]:sum(1 for c in f.values()if c.get(_S)!=_AE and c.get(_R)),Z_[142]:dict(sorted(d.items())),Z_[389]:dict(sorted(b.items())),_cK:bool((_dattr(inp,"cfg").get(_ca)or{}).get(_cK))})[-1];_af=_bj,_a5,_by,_bx;RADAR_EXITS=None,_D,_q1;RADAR_KEYS=_A,_S,_W,_aJ,_E,_K,_T,_O,_J,_ay,_K18,_aB,_az,_bS;_WG_EXITS=_q3,_q0,_AB,Z_[136]
def discovery_radar(m,live,cfg):
 rc=cfg.get(_bv)or{}
 if not rc.get(Z_[283]):return[]
 i,b,mb,ms,e=cfg[_K35][_bR],cfg[_aA][_bN],float(rc.get(Z_[391],0.)),float(rc.get(Z_[392],rc.get(Z_[167],50.))),[];bc=_bnk_cat()if mb>0 else frozenset()
 for g,c in m.items():
  d,f,a=_FF(c.get(_aF)),_FF((c.get(_a4)or{}).get("dv")),_FF(c.get(_E));bl=bool(c.get(_az)or g in bc);n=set(c.get(_P)or());qf=bool((_PSC_FL|{_AG,_3})&n)
  if g in live or c.get(_N)not in RADAR_EXITS or c.get(_aK)!=_Ac or c.get(_aE)is False or c.get(_b4)or str(c.get(_ay)or"").endswith(Z_[247])or _Af(c.get(_aC),dict)and not c.get(_J):continue
  if d is None or f is None or a is None or d<rc[Z_[407]]or f<rc[_dl]:continue
  ub=bl and qf and mb>0 and c.get(_N)is None and d<=mb and((_FF(c.get(_K))or 0.)>=.5 or bool({_3,_AX}&n))
  if d>=i and f>=b and not ub or a<(ms if bl and qf and mb>0 and c.get(_N)in(None,_D)else float(rc.get(Z_[167],50.))):continue
  e.append((a,g,d,f))
 e.sort(key=lambda p:(-p[0],p[1]));j=[]
 for l,(a,g,d,f)in enumerate(e[:int(rc.get(_aM,20))],1):c=m[g];h={k:c.get(k)for k in RADAR_KEYS};h.update(symbol=g,rank=l,score=a,revenue_ttm_usd=d,adv_usd=f,**{k:c[k]for k in(_bj,*_BF_NUM)if _FF(c.get(k))is not None});h[_P]=sorted(c.get(_P)or());h[Z_[139]]=c.get(_N);h[Z_[334]]=[Z_[102]]*(d<i)+[Z_[144]]*(f<b);j.append(h)
 return j
_bnk_cat=lambda:cp.stat_memo(ROOT/_aH/Z_[25],_STAT_CACHE,8,lambda p:frozenset(str(it[0]).upper()for t in(cp.safe_read_json(p)or{}).get("topics")or()for it in t.get(Z_[496])or()if _Af(it,list)and it),frozenset())
def _bw_rows(a):
 if not _Af(a,dict):return[]
 bc=_bnk_cat();r=lambda s,c:{_A:s,_E:round(float(c[_E]),2),_K:round(float(c[_K]),4),_T:c.get(_T),**({_O:round(float(sy),4)}if(sy:=_FF(c.get(_O)))is not None else{}),**{k:c[k]for k in(_bj,*_BF_NUM)if _FF(c.get(k))is not None},_J:c.get(_J),_aB:c.get(_aB),_ay:c.get(_ay),_df:(c.get(_aC)or{}).get(_df),**({_aV:_Z}if c.get(_bS)else{})};ok=lambda c:_Af(c,dict)and(c.get(_R)or c.get(_N)in RADAR_EXITS)and _FF(c.get(_K))is not None and _FF(c.get(_E))is not None;return[r(s,a[s])for s in sorted(bc)if ok(a.get(s))]+[{**r(s,c),"auto":True}for s,c in sorted(a.items(),key=lambda kv:(-(_FF(kv[1].get(_E))or 0.),kv[0]))if s not in bc and ok(c)and(c.get(_J)==Z_[45]or c.get(_az)and c.get(_J)!=Z_[79])and str(c.get(_aB)or"")!="3861"][:45]
def _s1_label(rows,inp):
 for r in rows if hasattr(inp,"root")else():
  r.pop(Z_[47],None)
  if not r.get(_J)and(d:=_TC(lambda:t11.sa.disambiguate_archetype(r[_A],r.get(_aB),r.get(_ay),{_T:r.get(_T),_aG:r.get(_K)},name=r.get(_W),root=inp.root),{})).get(_aK)==Z_[122]:r.update({_J:d[_J],Z_[47]:Z_[122]})
 return rows
def pool_doc(entry,p,ledger,cfg,day,*,inp=None):
 m,h,g=timedelta(days=cfg[_aX][_bs]),set(entry[_M]),{}
 for d in sorted(ledger[_I]):
  if d>day:continue
  e=ledger[_I][d]
  for i,k in e[_aP].items():
   b,a=p.get(i)if _Af(p,dict)else None,{}
   if _Af(b,dict):
    gr=b.get(_N)or("OUTSCORED"if b.get(_R)and k!="FORENSIC_EROSION_FAST_EXIT"else k)
    if gr and gr!=k:a[_dh]=gr
    for ek in _K18,_J:
     if b.get(ek):a[ek]=b[ek]
    for fk in _K,_O,_T:
     if(fv:=_FF(b.get(fk)))is not None:a[fk]=round(fv,4)
    if(n:=(b.get(_aC)or{}).get(Z_[320])or[])and _Af(n[0],str):a[Z_[351]]=n[0][:80]
   g[i]={_A:i,_W:e[_bo].get(i,""),_cc:d,"reason":k,Z_[317]:e[_dm].get(i),Z_[338]:e[_dr].get(i),**a}
 l=[r for s,r in g.items()if s not in h and date.fromisoformat(day)-date.fromisoformat(r[_cc])<=m];f,j=_s1_label(member_rows(entry,p),inp),int(cfg[_aR][_aM]);gt=[r for r in f if(p.get(r[_A])or{}).get(_R)][:j];bw=_bw_rows(p);wg=[c[_A]for c in sorted((c for s,c in p.items()if c.get(_S)!=_AE and s not in h and(not c.get(_aE)or c.get(_N)in _WG_EXITS)and not(c.get(_aF)is not None and c[_aF]<cfg[_K35][_bR])),key=lambda c:(-c.get(_E,0.),-(c.get(_K)or 0.),c[_A]))[:40]];return{_cu:SCHEMA,_aQ:day,_aM:j,_cv:cfg[_aR][_cv],_bs:cfg[_aX][_bs],Z_[222]:hashlib.sha256(CONFIG.read_bytes()).hexdigest(),_aY:f,_bc:gt,_bZ:_i(p,f,inp),**({_cX:o}if callable(lt:=_GA(inp,_cX,None))and(o:=cp.try_do(lambda:lt(day),{}))else{}),**({_cL:bw}if bw else{}),Z_[370]:_p(entry,p,cfg),Z_[313]:sorted(s for s,c in p.items()if c[_S]=="TW"and not c[_aE]and s not in h),_cV:wg,Z_[279]:[c[_A]for c in sorted((c for c in p.values()if c.get(_aV)==_Z),key=lambda c:(-c[_E],c[_A]))][:40],_cm:sorted(l,key=lambda r:(r[_cc],r[_A])),_bv:_TC(lambda:discovery_radar(p,h,cfg),[])}
_q=lambda out:a if _Af(a:=cp.safe_read_json(out/_U5/_aD/LEDGER_FILE),dict)and _Af(a.get(_I),dict)else{_cu:SCHEMA+Z_[487],_I:{}}
def _l(inp):
 if not _Af(_GA(inp,"root",None),Path):return{}
 b={str(r["t"]).upper():str(r["n"])for r in _dattr(inp,_a7).values()if r.get("t")and r.get("n")}
 for d in Z_[23],Z_[31]:
  if _Af(e:=cp.safe_read_json(inp.root/d),dict):
   for c in Z_[455],_bo:
    a=e.get(c)
    if _Af(a,dict):
     for it in a.values():
      if _Af(it,dict)and it.get(_A)and it.get(_W):b.setdefault(str(it[_A]).upper(),str(it[_W]))
    elif _Af(a,list):
     for it in a:
      if _Af(it,dict)and it.get(_A)and it.get(_bl):b[str(it[_A]).upper()]=str(it[_bl])
 return b
def _merge_day_candidates(h,e,f):
 b=dict(h);a=lambda g:g is None or g.get(_aK)==_AI or g.get(_N)==_AB
 for c,d in f.items():
  if a(e.get(c)):b[c]=d
 for c,g in e.items():
  if not(c in f and a(g)):b[c]=g
 return dedupe_listings(b)
_eval_global=lambda gu,inp,a,pinned:gu.evaluate_global(inp,a,pinned_symbols=pinned)if Z_[185]in gu.evaluate_global.__code__.co_varnames else gu.evaluate_global(inp,a);_eval_tw=lambda inp,dt:evaluate_tw(inp,dt)if"day"in evaluate_tw.__code__.co_varnames else evaluate_tw(inp);_cand_ids=lambda inp,members,dt:candidate_ids(inp,members,ref_day=dt)if Z_[483]in candidate_ids.__code__.co_varnames else candidate_ids(inp,members);_eval_1d=lambda gu,inp,ids,dt,pinned:_merge_day_candidates(evaluate_us(inp,ids,[dt],pinned)[dt],_eval_global(gu,inp,[dt],pinned)[dt],_eval_tw(inp,dt));_ADR_DESC,_NAME_STOP,_NAME_SUFFIX=re.compile(Z_[371]),frozenset(Z_[393].split()),frozenset(Z_[394].split());_CLASS_RE=re.compile(Z_[360],re.I)
def _issuer_root(name):
 a=[t for t in re.sub(Z_[457]," ",_CLASS_RE.sub(" ",str(name or"")).lower()).split()if t not in _NAME_SUFFIX]
 while a and a[0]in _NAME_STOP:a.pop(0)
 return a[0]if a and len(a[0])>=3 else""
_class_base=lambda a:re.sub(Z_[280],"",str(a).upper().rsplit(".",1)[0])
def _ao(c):
 k=c.get(_U6)
 if not k or _Af(k,bool):return None
 try:return v if(v:=int(k))>0 else None
 except(TypeError,ValueError):return None
def _fp(a,b,c,d=False,gm_tol=None):
 q1,q2=(cp.parse_iso_day(str(x.get(_bk)or"")[:10])for x in(a,b));r1,r2=(_PF(x.get(_aF))for x in(a,b));g,y=(a.get(_T),b.get(_T)),(a.get(_K),b.get(_K))
 if None in(q1,q2,r1,r2)or abs((q1-q2).days)>10 or abs(r1/r2-1.)>c or(None in(*g,*y)if d else None in g and None in y):return False
 return(None in g or abs(g[0]-g[1])<=(c if gm_tol is None else gm_tol))and(None in y or abs(float(y[0])-float(y[1]))<=c)
def dedupe_listings(f):
 import build_price_shards as t05;ad=dict(cp.stat_memo(ROOT/_aH/_cJ,_STAT_CACHE,8,t05.load_adr_map,{}));w={x:a for a,v in ad.items()for x in(a,*v.get(Z_[88],()))};S=sorted(f);e={x:_ao(f[x])for x in S};h={x:_issuer_root(f[x].get(_W))for x in S};t={x:x for x in S};d=lambda u,v:e[u]is not None and e[v]is not None and e[u]!=e[v];mk=lambda x:f[x].get(_S);i=lambda x,k:str(f[x].get(k)or"").strip().upper()
 def strong(u,v):
  if d(u,v):return False
  a,b,c=f[u],f[v],mk(u)==mk(v)
  if e[u]is not None and e[u]==e[v]or w.get(u)and w.get(u)==w.get(v)or any(i(u,k)and i(u,k)==i(v,k)for k in(Z_[225],Z_[168],"isin")):return True
  if h[u]and h[u]==h[v]:return _fp(a,b,.005)if c else _fp(a,b,.02,gm_tol=.03)
  return c and _class_base(u)==_class_base(v)and _fp(a,b,.005)
 l=lambda u,v:not d(u,v)and mk(u)!=mk(v)and _fp(f[u],f[v],.001,True,.005)
 def other_company(u,v):
  if str(f[u].get(_W)).lower()==str(f[v].get(_W)).lower():return False
  a,b=(f"{f[x].get(_W)} ({x}{', New York'if mk(x)=='US'else''})"for x in sorted((u,v)));return cp.s1_ask(Z_[248],{Z_[341]:a,Z_[342]:b},priority=1)==Z_[335]
 def find(x):
  while t[x]!=x:t[x]=t[t[x]];x=t[x]
  return x
 bk,sp,wp={},set(),set()
 for x in S:
  for k in(1,e[x]),(2,w.get(x)),(3,i(x,Z_[225])),(4,i(x,Z_[168])),(5,i(x,"isin")),(6,h[x]),(7,mk(x),_class_base(x)):
   if k[-1]:bk.setdefault(k,[]).append(x)
 for g in bk.values():sp.update(p for p in itertools.combinations(g,2)if strong(*p))
 el=sorted((x for x in S if(f[x].get(_R)or f[x].get(_N)in RADAR_EXITS)and _PF(f[x].get(_aF))),key=lambda x:(f[x][_aF],x))
 for n,u in enumerate(el):wp.update(p for v in itertools.takewhile(lambda v,r=f[u][_aF]:f[v][_aF]<=1.005*r,el[n+1:])if l(*(p:=(u,v)))and(tuple(sorted(p))in sp or not other_company(u,v)))
 for u,v in sorted(sp|wp):
  if find(u)!=find(v):t[find(v)]=find(u)
 m,s={},{}
 for m_,ps in(m,sp),(s,wp):
  for a,b in ps:m_.setdefault(a,set()).add(b);m_.setdefault(b,set()).add(a)
 def grow(seed,g):
  q=set(seed)
  while n:={y for x in q for y in m.get(x,())if y in g and y not in q}:q|=n
  return q
 p={}
 for x in S:p.setdefault(find(x),[]).append(x)
 dv=lambda x:_FF((f[x].get(_a4)or{}).get("dv"))or 0.;ac=lambda x:bool(_ADR_DESC.search(str(f[x].get(_W)or"").upper()))or mk(x)=="DE"and str(f[x].get(_aJ)or"").upper()!="EUR";z=lambda x,g:(e[x]is not None and(ad.get(x)or{}).get("ratio")==1 and not ac(x)and dv(x)>=2.*max((dv(y)for y in g if y!=x),default=0.),w.get(x)!=x,not ac(x),bool(f[x].get(_aE)));Q=[*map(set,p.values())]
 for g in Q:
  if len(g)<=1:continue
  k=max(g,key=lambda x:(bool(f[x].get(_R)and f[x].get(_aE,True)),z(x,g),bool(f[x].get(_R)),f[x].get(_N)in RADAR_EXITS,round(_FF(f[x].get(_E))or 0.,4),dv(x),x))
  if not(f[k].get(_R)or f[k].get(_N)in RADAR_EXITS):continue
  j=grow({k},g);j=grow(j|{y for x in j for y in s.get(x,())if y in g},g)
  for x in sorted(j-{k}):
   if not d(x,k):
    if f[x].get(_R):f[x]={**f[x],_R:False,_N:"CROSS_LISTING_DUPLICATE",_b4:k}
    elif f[x].get(_N)in RADAR_EXITS:f[x]={**f[x],_b4:k}
  Q.append({x for x in g-{k}if x not in j or d(x,k)})
  if"_m"in f[k]and(o:=next((f[x]for x in sorted(j-{k},key=lambda x:(not f[x].get(_aB),x))if not d(x,k)and(f[x].get(_aB)or f[x].get(_J)and not f[k].get(_J))),None)):f[k]=t11.adopt_sic(f[k],o)
 return{x:{k:v for k,v in c.items()if k!="_m"}for x,c in f.items()}
def _ag(entry,a,mv):
 for s in entry[_M]:
  if s in a[_M]:entry[_aW][s]=(a.get(_aW)or{}).get(s,entry[_aW][s]);entry[_be][s]=(a.get(_be)or{}).get(s,_AU)
 entry[_aP]={s:"POOL_CUTOVER"for s in a[_M]if s not in entry[_M]};entry.update(superseded_order=list(a[_M]),rebaseline={"from":a.get(_aT)or"<8.0.0","to":mv},changes=0)
def _same_seat(p,a,out):e={m[_A]:m.get(_U6)for m in(cp.safe_read_json(out/_U5/_aD/POOL_FILE)or{}).get(_aY)or()}if p else{};b={c[_U6]:s for s,c in a.items()if c.get(_U6)and c.get(_S)==_AE};d={s:b[k]for s in(p[_M]if p else())if s not in a and(k:=e.get(s))in b and b[k]not in p[_M]};return p if not d else{**p,**{k:[d.get(s,s)for s in p[k]]for k in(_M,Z_[241])if p.get(k)},**{k:{d.get(s,s):v for s,v in p[k].items()}for k in(Z_[240],_aW,_be,_bo,_cs)if p.get(k)}}
def run_days(inp,days,out,*,write=True):
 ag,a,j=inp.cfg,_q(out),{};mv=ag[_aX].get(_aT)
 if af:=[d for d in days if d not in a[_I]or a[_I][d].get(_aT)!=mv]:
  b0=sorted(x for x in a[_I]if x<min(af));h,g=a[_I][b0[-1]][_M]if b0 else[],[date.fromisoformat(d)for d in af];ah={dt:_cand_ids(inp,h,dt)for dt in g};ae=list(dict.fromkeys(k for x in ah.values()for k in x));aa,v,o=evaluate_us(inp,ae,g,h),_eval_global(gu,inp,g,h),_l(inp)
  for d,dt in zip(af,g):
   w=sorted(x for x in a[_I]if x<d);p=a[_I][w[-1]]if w else None;aj=p[_M]if p else[];am=set(ae).difference(_cand_ids(inp,aj,dt));j[d]=_merge_day_candidates({s:c for s,c in aa[dt].items()if s in aj or str(c.get(_U6)).zfill(10)not in am},v[dt],_eval_tw(inp,dt));p=_same_seat(p,j[d],out);u=p if p is not None else a[_I].get(d);rb=u is not None and u.get(_aT)!=mv;f=advance(None if rb else p,d,j[d],sum(a[_I][x][_cl]for x in w[-4:]),ag);cp.req(rb or len(f[_aP])*2<=len(aj),Z_[189])
   if p is None:f[_aP]={}
   if rb:_ag(f,u,mv)
   f[_aT]=mv;al,y={s:i for i,s in enumerate(u[_M],1)}if u else{},u.get(_bo)or{}if u else{};f[_bo]={s:j[d][s][_W]if s in j[d]else y.get(s)or o.get(s,"")for s in[*f[_M],*f[_aP]]};f[_dm],f[_dr]={s:(u.get(Z_[240])or{}).get(s)if u else None for s in f[_aP]},{s:al.get(s)for s in f[_aP]};a[_I][d]=f
 z=(date.fromisoformat(max(a[_I]))-timedelta(days=ag[_aX][Z_[147]])).isoformat()if a[_I]else"";a[_I],m={d:e for d,e in a[_I].items()if d>=z},days[-1];b,l=date.fromisoformat(m),a[_I][m][_M]
 if m not in j:j[m]=_eval_1d(gu,inp,_cand_ids(inp,l,b),b,l)
 ad,ac=timedelta(days=ag[_aX][_bs]),set(l)
 if n:=sorted({s for dk,e in a[_I].items()if dk<=m and b-date.fromisoformat(dk)<=ad for s in e.get(_aP)or()if s not in ac and s not in j[m]}):
  ak={str(r["t"]).upper():k for k,r in _dattr(inp,_a7).items()if _Af(r,dict)and r.get("t")};ab,t=[ak[s]for s in n if"."not in s and s in ak],[s for s in n if"."in s];q=_merge_day_candidates(evaluate_us(inp,ab,[b],n)[b]if ab else{},_eval_global(gu,inp,[b],t)[b]if t else{},{})
  for s in n:
   if s in q:j[m][s]=q[s]
 ai=pool_doc(a[_I][m],j[m],a,ag,m,inp=inp);ai.update(generated_at=cp.utc_stamp(),atm_caps=_atm_caps(j[m]),growth_basis=growth_basis(ai,j[m]))
 if write:atomic_write(out/_U5/_aD/LEDGER_FILE,canon(a));atomic_write(out/_U5/_aD/POOL_FILE,canon(ai))
 ai[Z_[284]],ai[Z_[484]]=j[m],a;return[ai]
def growth_basis(doc,c):a={str(r.get(Z_[321])).upper()for k in(Z_[263],Z_[80],Z_[90],Z_[48])for r in doc.get(k)or()if isinstance(r,dict)};return{s:b for s in sorted(a)if(b:=(c.get(s)or{}).get(Z_[343]))}
def refresh_numbers(inp,day,out):
 e,dt=out/_U5/_aD/POOL_FILE,date.fromisoformat(day);b=cp.rjson(e);ps=[str(r[_A]).upper()for r in b[_aY]if r.get(_A)];fr=_Af(_GA(inp,_a7,None),dict);h=_cand_ids(inp,ps,dt)if fr else[f"{r['cik']:010d}"for r in b[_aY]if r.get(_U6)];g=_eval_1d(gu,inp,h,dt,ps);d=[]
 for a in b[_aY]:
  a.pop(Z_[336],None);c=g.get(a[_A])
  if not(c and c[_R]):
   if c:a.update(gate_reason=c.get(_N),eligible=False)
   continue
  a.pop(_dh,None);a.update(score=round(c[_E],6),basis=c[_aK],**{k:c[k]for k in(_ay,_W,_aJ,_az,_R,_P,_K18)if k in c})
  for k,v in(_J,c.get(_J)),(_V,c.get(_V)),(_bk,c.get(_bk)),*((f,None if(x:=_FF(c.get(f)))is None else round(x,4))for f in(_K,_T,_O)),*((f,_FF(c.get(f)))for f in(_a5,_by,_bx,_bj,_bb,*_BF_NUM)),(Z_[0],True if c.get(Z_[0])is True else None),(_aC,c.get(_aC)if _Af(c.get(_aC),dict)else a.get(_aC)):
   if v is None:a.pop(k,None)
   else:a[k]=v
  d.append(a)
 if not d and b.get(_bc):return b
 _s1_label(d,inp);by={r[_A]:r for r in d};d=[by[s]for s in _diversify(list(by),g,inp.cfg)];b[_bc]=[{**r,_bK:i}if _bK in r else r for i,r in enumerate(d[:int(b.get(_aM)or inp.cfg[_aR][_aM])],1)];dr,bw=_TC(lambda:discovery_radar(g,set(ps),inp.cfg)),_bw_rows(g)
 if dr is not None and(fr or dr):b[_bv]=dr
 if bw:b[_cL]=bw
 if fr:b[_bZ]=_i(g,b[_aY],inp)
 if not fr or dr is not None:b[Z_[243]]=day
 b.update(generated_at=cp.utc_stamp(),atm_caps=_atm_caps(g),growth_basis=growth_basis(b,g));atomic_write(e,canon(b));return b
_atm_caps=lambda a:{s:round(x,2)for s,c in a.items()if(x:=_FF(c.get(_dj)))is not None}
def global_top20_snapshot(inp,day):
 dt=date.fromisoformat(day);a=_eval_1d(gu,inp,_cand_ids(inp,[],dt),dt,[]);d=[a[s]for s in _diversify([c[_A]for c in sorted((c for c in a.values()if c[_R]and c[_aE]),key=lambda c:rank_key(c,inp.cfg))],a,inp.cfg)];e=[{_bK:i,_A:c[_A],_W:c[_W],_S:c[_S],_aJ:c.get(_aJ,_AM),_E:round(c[_E],6),_aK:c[_aK],_K:None if c.get(_K)is None else round(float(c[_K]),4),_az:c.get(_az),_ay:c.get(_ay),_V:c.get(_V),_K18:c.get(_K18,_Ae),_P:c.get(_P,[]),_J:c.get(_J),_aC:c.get(_aC)}for i,c in enumerate(d[:int(inp.cfg[_aR][_aM])],1)];f={}
 for c in a.values():
  if not c[_R]and(r:=c.get(_N)):f[r]=f.get(r,0)+1
 b=[{_A:c[_A],_S:c[_S],_aV:c.get(_aV)or c.get(_N)}for c in sorted(a.values(),key=lambda x:(-x.get(_E,0.),x[_A]))if c.get(_S)!=_AE and(not c.get(_aE)or not c.get(_R))][:40];return{_cu:Z_[372],_aQ:day,_bc:e,_bZ:_i(a,e,inp),Z_[138]:dict(sorted(f.items(),key=lambda kv:(-kv[1],kv[0]))),_cV:b}
def deal_review(filings,doc):b={str(e.get(k)).upper()for e in doc[Z_[160]]for k in(Z_[26],Z_[395])};a=sorted(s for s,r in filings.items()if _Af(r,dict)and s not in b and"425"in(c:={x[0]for x in r.get("ma")or()})and"S-4"not in c and not r.get("ml")and not(r.get("mt")or[0])[-1]and max((str(x[1])for x in r.get("ma")or()if x[0]=="425"),default="")>max((str(x[0])for x in r.get("me")or()if x[1]in(Z_[353],Z_[123])),default=""));return"~".join([e[Z_[26]]for e in doc[Z_[160]]if Z_[195]in e["flags"]]+a)
def seal_job(root,now,out=None):
 try:return _seal_job(root,now,out)
 except gu.sqlite3.DatabaseError:
  if not gu.pec_damaged(root):raise
 return _seal_job(root,now,out)
def _seal_job(root,now,out):
 root,out=Path(root),out or Path(root);tw=root/_U5/_aD/_bV
 with Inputs(root,tw if tw.is_dir()else None)as c:
  if not(b:=[d for d in c.trading_days()if d<now.date().isoformat()]):return None
  for g,h in(Z_[249],c.records),(Z_[290],c.filings):cp.req(h or not((root/_U5/_aD/g/Z_[294]).is_file()or(out/_U5/_aD/POOL_FILE).is_file()),Z_[408]+g)
  cp.req(not(_Af(p:=c.pending_for(date.fromisoformat(b[-1])),dict)and p.get(_br)),Z_[377]);(out/_U5/_aD).mkdir(parents=True,exist_ok=True)
  with __import__("ranking_write_policy")._locked(out/_U5/_aD/"active_pool.lock"):
   lg=_q(out)[_I];a=max((x for x in lg if x<=b[-1]),default=None);e=a is not None and lg[a].get(_aT)==c.cfg[_aX].get(_aT)
   if e and b[-1]<=a==(cp.safe_read_json(out/_U5/_aD/POOL_FILE)or{}).get(_aQ):return refresh_numbers(c,b[-1],out)
   r=None
   for d in[x for x in b[-5:]if x>a]if e and b[-1]>a else[b[-1]]:r=run_days(c,[d],out)[0]
   if f:=deal_review(_dattr(c,_co),top.load_actions(root/_aH/Z_[4]if(root/_aH/Z_[4]).is_file()else ACTIONS,today=now.date())):__import__("v342_cadence").append_run_log(out,"deals","REVIEW",f[:80])
   return r
def main(g=None):
 if(ap:=argparse.ArgumentParser(description=(__doc__ or"").split("\n")[0]),ap.add_argument("job",choices=("seal",Z_[491],Z_[344],_c9)),ap.add_argument("--root",required=True,type=Path),[ap.add_argument(k,**kw)for k,kw in(("--out",{"type":Path}),("--day",{}),("--days",{}),(Z_[458],{"type":Path}),(Z_[196],{"type":Path}))],a:=ap.parse_args(g),e:=a.out or a.root,c:=a.tw_dir or(a.root/_U5/_aD/_bV if(a.root/_U5/_aD/_bV).is_dir()else None),a.job=="seal")[-1]:
  try:b=seal_job(a.root,datetime.now(timezone.utc),e)
  except Exception as x:
   import v342_cadence as cadence;cadence.append_run_log(a.root,"pool",Z_[339],re.sub(Z_[424],"_",f"{type(x).__name__}:{cadence.sanitize_text(x)}")[:80])
   if type(x)is __import__("sqlite3").DatabaseError:return 3
   raise
  print(json.dumps({_aQ:(b or{}).get(_aQ)}))
  if gu.PIT_DAMAGED:import v342_cadence as cadence;cadence.append_run_log(a.root,"pool",Z_[339],Z_[396]);return 3
  return 0
 with Inputs(a.root,c,bars_overlay=a.bars_overlay)as d:
  if(f:=a.day or(td:=d.trading_days())and td[-1]or datetime.now(timezone.utc).date().isoformat(),a.job!=Z_[344])[-1]:print(json.dumps(global_top20_snapshot(d,f),ensure_ascii=False,indent=2))if a.job==_c9 else refresh_numbers(d,f,e);return 0
  if not(a.days or a.day or td)or(b:=run_days(d,a.days.split(",")if a.days else[f],e)[0],False)[-1]:return 1
 print(json.dumps({_aQ:b[_aQ],_aY:len(b[_aY]),_bc:len(b.get(_bc,[])),_cm:len(b[_cm])}));return 0
import global_universe as t11;gu=t11;import bottleneck_top20_v3 as top;from core_primitives import ACQUIREE_TAG,ACQ_SPEND_TAGS,NI_TAGS,OI_TAGS,CFO_TAGS,CAPEX_TAGS,CASH_TAGS,AR_TAGS,INV_TAGS,QUALITY_TAGS,IE_TAGS,STD_TAGS,LTD_TAGS,LTD_TOTAL_TAGS,STI_TAGS,RCF_TAGS,GW_TAGS,TA_TAGS,SBC_TAGS,DA_TAGS,AMORT_TAGS,DR_TAGS,EQ_TAGS,INTANG_TAGS;CAPEX_FALLBACK_TAGS=[(_a6,Z_[373])];_days,_near,_ttm,_fresh_ttm=lambda b:(date.fromisoformat(b[_G])-date.fromisoformat(b[_bI])).days,lambda series,end,a:top._near(series,end,a),cp.ttm_sum,lambda series,end:cp.ttm_sum(series,end,125);period_consistent=lambda series,end,q:bool((c:=series.get(end))and(d:=_near(series,end,365))and q[_cS]<=(a:=_days(c))<=q[_cT]and q[_cS]<=(b:=_days(d))<=q[_cT]and abs(a-b)<=q[Z_[409]]);revenue_increase=lambda series,end:(lambda now,ago:None if now is None or ago is None else now-ago)(*cp.ttm_daily(series,end,p[_G])if(p:=_near(series,end,365))else(_ttm(series,end),None));_n=lambda facts,tags,end,day,q,unit:(lambda d:max(a)if(a:=[r[_B]for b,c in tags for r in((facts.get(_av)or{}).get(b,{}).get(c,{}).get(_a0)or{}).get(unit)or[]if _Af(r.get(_B),(int,float))and d<=str(r.get(_G,""))<=end and str(r.get(_K14,"9"))<=day.isoformat()])else None)((date.fromisoformat(end)-timedelta(days=q[_cG])).isoformat());acquired_revenue,acquisition_spend,has_item_2_01=lambda facts,end,day,q,unit=_AM:_n(facts,(ACQUIREE_TAG,),end,day,q,unit),lambda facts,end,day,q,unit=_AM:_n(facts,ACQ_SPEND_TAGS,end,day,q,unit),lambda k8,end,day,q:any("2.01"in str(a[1]).split(",")and(date.fromisoformat(end)-timedelta(days=q[_cG])).isoformat()<=str(a[0])<=day.isoformat()for a in k8 or[])
def _t(k,end,l,j):
 for e in cp.DR_SPLIT,*([[t]]for t in DR_TAGS):
  c=a=0.
  for h in e:
   for f,g in h:
    d={r[_G]:r for r in sorted(_j(k,f,g),key=lambda r:str(r.get(_K14)))if r.get(_G)and not r.get(_bI)and str(r.get(_K14)or"9999")<=l and _FF(r.get(_B))is not None};b=cp.near_period(d,end,0,10)
    if i:=cp.near_period(d,b[_G],364)if b else None:c,a=c+float(b[_B]),a+float(i[_B]);break
  if a>=max(1e6,.001*j)and max(c,a)>=.01*j:return c/a-1.,c
 return None
_prepay=lambda b,end,c,a,metrics,d=False:{}if metrics.get(_aO)is not None or not _PF(a)or not(x:=_t(b,end,c,float(a)))else{Z_[186]:x[0],**({Z_[106]:x[1]}if d else{})}
def _order_flags(rpo_yoy,b,end,c,d,rev_yoy,e):
 x,a=(rpo_yoy,e("pq_rpo",cp.RPO_TAGS))if rpo_yoy is not None else(_t(b,end,c,d)if d>0 else None)or(None,None)
 if x is None or x<.2:return[]
 return[_AJ]+[_AX]*(x-rev_yoy>=.1 and(a or 0)>=.02*d)
def _sloan_basis(b,end,ni,cfo,c):
 def val(pk,tags):xs=[r[_B]for e,r in b(pk,tags).items()if(0<=_DO(end)-_DO(e)<340 if c else e==end)];return sum(xs)if xs else None
 nd=val("pq_nid",cp.NI_DISC_TAGS);nc=_fresh_ttm(b(Z_[340],cp.NI_CONT_TAGS),end)if c else(b(Z_[340],cp.NI_CONT_TAGS).get(end)or{}).get(_B)
 if nd is None and ni is not None and nc is not None:nd=ni-nc
 a=max(0,nd or 0)+max(0,val("pq_fvg",cp.FV_GAIN_TAGS)or 0)
 if ni is None or cfo is None or a<=0:return{_cb:ni,"cfo":cfo}
 cd=val("pq_cfd",cp.CFO_DISC_TAGS)if(nd or 0)>0 else None;return{_cb:ni-a,"cfo":cfo-(cd or 0),_cW:True}
def _as(mb,facts,a,inp,b):
 sp=_GA(inp,_c7,None)
 if mb[0]and(r:=top.split_adjusted_shares(t11.pit_facts_for(facts,a,[*top.SHARES_TAGS,top.DILUTED_SHARES_TAG,*cp.SPLIT_TAGS]),mb[0][_L],sp(b,a)if callable(sp)else()))[2]:mb[0].update(shares_yoy=r[0],shares_basis=r[1],shares_flags=r[2])
 return mb
def _y(b):a=cp.stat_memo(ROOT/_aH/_cJ,_STAT_CACHE,8,__import__("build_price_shards").load_adr_map,{});return _PF((a.get(str(b).upper())or{}).get("ratio"))
def _c4(x,px,fx,m,d,*,is_fpi=False,split=1.):
 sh,a=x.get(_b9),None
 if not(px and sh and fx):return{}
 c=is_fpi or m.get(_bd)==_AS
 if c:a=_y(d)
 sh*=split
 if c and not a:
  if not.02<=(m.get(_Y)or 0)*fx/(px*sh)<=25:return{Z_[39]:None,_P:[Z_[95]]}
 b=px*sh/(a or 1);nd=sum(x.get(k)or 0. for k in(_bY,_b1))-sum(x.get(k)or 0. for k in(_a2,_cI));return{Z_[39]:b,Z_[329]:max(b+nd*fx,.5*b),Z_[121]:None if x.get(_bE)is None else x[_bE]*fx}
def _fpi_fuse(inp,j,m,d,g,h,k8,i,cfg,*,is_fpi=False,u_fx=1.,unit=None):
 fn=_GA(t11,Z_[281],None)
 if(not is_fpi and m.get(_bd)!=_AS)or not callable(fn):return m,g,h
 e={**m,_aw:unit,**({_aF:m[_Y]*u_fx}if _PF(m.get(_Y))and u_fx else{})};ov=fn(j,e,d,inp)or{}
 if ov.get(Z_[453]):return m,g,[*h,Z_[51]]
 om={k:v for k,v in(ov.get(Z_[493])or{}).items()if k not in(_Y,_b3,_bX,_dc,_b6)and v is not None}
 if _O in m:om.setdefault(_O,m[_O])
 a=str(ov.get(_L)or om.get(_L)or"")
 if a and _L not in om:om[_L]=a
 if a<=m[_L]and m.get(_bd)!=_AS and(m.get(_aL)is not None or om.get(_aL)is None):return m,g,h
 b=check_filing_killers(k8,i,d,cfg,periodic_filed=m.get(_K14),quarter_end=m.get(_L),periodic_form=m.get(_bL))[0]or g in(_Ab,_2,_AF,Z_[190]);fl=list(dict.fromkeys([*h,*(ov.get(_P)or()),_AT]));c=not a or abs(_DO(a)-_DO(m[_L]))<=10;tb=dict.fromkeys((_cb,"cfo",Z_[112],Z_[84],_ck,Z_[87]))if om.keys()&{_cb,"cfo"}else{};f={k:v for k,v in m.items()if k not in(_bd,_cd)and(c or k in(_U6,_aB,_dc,_b6,_aO,_b3,_bX))};return{**f,**tb,**om},g if b else ov.get(_K35,g),fl
def check_filing_killers(k8,filing_rec,day,cfg,*,periodic_filed=None,quarter_end=None,periodic_form=None):
 e=cfg.get(_aA)or{};c,f=day.isoformat(),(day-timedelta(days=int(e.get(_cM,365)))).isoformat();h,m,a=set(e.get("k8_killer_items")or("1.03","2.04","3.01","4.02")),set(e.get("k8_warning_items")or("4.01","2.06")),[]
 for b in k8 or():
  if not _Af(b,(list,tuple))or len(b)<2 or len(n:=str(b[0]))!=10 or not f<=n<=c:continue
  for g in(i.strip()for i in str(b[1]).split(",")if i.strip()):
   if g in h:return f"THESIS_KILLER_8K_{g.replace('.','_')}",a
   if g in m and(p:={"4.01":_8,"2.06":_AH}.get(g))and p not in a:a.append(p)
 k=filing_rec if _Af(filing_rec,dict)else{}
 for b in k.get("kl")or():
  if not _Af(b,(list,tuple))or len(b)<2 or not f<=str(b[1])<=c:continue
  d=str(b[0])
  if d==_4 and e.get(Z_[397],True):return _4,a
  if d==_AZ and e.get(Z_[398],True):
   j=b[3]if len(b)>3 else None;o=len({t11.nt_key(str(r[2])if len(r)>2 else"",r[4]if len(r)>4 else None,str(r[1]))for r in k.get("kl")or()if _Af(r,(list,tuple))and len(r)>=2 and str(r[0])==d and f<=str(r[1])<=c});nf,pf=str(b[2]if len(b)>2 else"").upper(),str(periodic_form or"").upper()
   if not j and o<2 and periodic_filed and str(b[1])<=str(periodic_filed)<=c and(nd:=cp.parse_iso_day(str(b[1])))is not None and(qd:=cp.parse_iso_day(str(quarter_end or"")))is not None and 0<=(nd-qd).days<=120 and(pf.startswith(("10-K","20-F","40-F"))if"K"in nf or"20-F"in nf or"40-F"in nf else pf.startswith(("10-Q","10-K","20-F","40-F"))):j=str(periodic_filed)
   if o>=2 or not j or str(j)>c:return _AZ,a
  if d in("BANKRUPTCY","DEBT_ACCELERATION","LISTING_DEFICIENCY","NON_RELIANCE_ON_FINANCIALS"):return f"THESIS_KILLER_{d}",a
 return("TOXIC_FINANCING",a)if e.get(Z_[399],True)and _Af(tx:=(k.get("atm")or{}).get("tx")if _Af(k.get("atm"),dict)else None,(list,tuple))and len(tx)>=3 and f<=str(tx[0])<=c and tx[2]else(None,a)
_c=lambda rows,end:e[_B]/c[-1][_B]-1. if len(rows)>=2 and(a:=cp.parse_iso_day(end))is not None and(e:=next((r for r in reversed(rows)if(d:=cp.parse_iso_day(r.get(_G)))is not None and abs((d-a).days)<=15),None))and _PF(e.get(_B))is not None and(b:=date.fromisoformat(e[_G]))and(c:=[r for r in rows if(d:=cp.parse_iso_day(r.get(_G)))is not None and abs((b-d).days-365)<=20 and _PF(r.get(_B))is not None])else None;_a=lambda rows,end:float(b[-1][_B])if rows and(a:=cp.parse_iso_day(end))is not None and(b:=[r for r in rows if(d:=cp.parse_iso_day(r.get(_G)))is not None and-15<=(a-d).days<=120 and _FF(r.get(_B))is not None])else None;_m=lambda f,e:f if not e else{**f,_av:{c:d for c,a in(f.get(_av)or{}).items()if(d:={n:{**b,_a0:{e:u[e]}}for n,b in(a or{}).items()if e in(u:=(b or{}).get(_a0)or{})})}};_j=lambda b,c,tag:[r for a in((((b.get(_av)or{}).get(c)or{}).get(tag)or{}).get(_a0)or{}).values()for r in a];_ai=lambda facts,filed,end:None if not end else(qs:=_at({},t11.pit_facts_for(facts,filed,(*CAPEX_TAGS,*CAPEX_FALLBACK_TAGS)),end,_bm,CAPEX_TAGS),c1:=_fresh_ttm(qs,end),p:=top._near(qs,end,364),c0:=_ttm(qs,p[_G])if p else None,abs(c1)/abs(c0)-1. if c1 is not None and c0 else None)[-1];_recent=lambda h,tags,g:(d:={},[([d.setdefault(a,{}).__setitem__(b,f)for f in[{_a0:{u:[r for r in c if str(r.get(_G,""))>=g]for u,c in(e.get(_a0)or{}).items()}}]]if(e:=((h.get(_av)or{}).get(a)or{}).get(b))else None,None)[-1]for a,b in tags],{_av:d})[-1]
def _capex_pit(a):g=(a.get(_av)or{}).get(_a6)or{};t=CAPEX_TAGS[0][1];p,w=((g.get(n)or{}).get(_a0)or{}for n in(t,CAPEX_FALLBACK_TAGS[0][1]));z=lambda r:(r.get(_bI),r.get(_G));return{**a,_av:{**a[_av],_a6:{**g,t:{_a0:{**p,**{u:[*(h:=p.get(u)or[]),*(r for r in x if z(r)not in{*map(z,h)})]for u,x in w.items()}}}}}}if w else a
def _capx(a,s,end,rs,rev):
 if(v:=_fresh_ttm(s,end))is not None or not rev:return v
 r=max((r for t in(*CAPEX_TAGS,*CAPEX_FALLBACK_TAGS)for r in _j(a,*t)if r.get(_bI)and 350<=_days(r)<=385 and 0<=_DO(end)-_DO(r[_G])<=800 and _FF(r.get(_B))is not None),key=lambda r:(r[_G],str(r.get(_K14))),default=None);return r[_B]if r and abs(r[_B])<.01*min(rev,_ttm(rs or{},r[_G])or rev)else None
def _at(b,a,end,pk,tags,c=False,recent=False):
 if pk not in b:
  d=_recent(a,tags,(date.fromisoformat(end)-timedelta(days=800)).isoformat())if recent else a;s=(top._instant_series if c else top._quarter_series)(d,tags)[1]
  if c and len(tags)>1 and _a(s,end)is None:s=next((s2 for t in tags[1:]if(s2:=top._instant_series(d,(t,))[1])and _a(s2,end)is not None),s)
  if tags is CAPEX_TAGS and _fresh_ttm(s,end)is None:s=top._quarter_series(_capex_pit(a),tags)[1]or s
  b[pk]=s
 return b[pk]
def check(facts,metrics,k8,day,cfg,A=None,*,rev_series=None,fx_rates=None,filing_rec=None,sic=None,has_verified_layer=False,pre=None,text="",pit_conn=None,_fx_deflated=False):
 q,c=cfg[_K35],[]
 if sic:
  ap=str(sic).strip()
  if ap in set(q.get(Z_[416])or()):return _Ab,c
  if gu.non_operating_financial(ap,text,q)or ap=="6199"and not has_verified_layer:return _2,c
 an,af=check_filing_killers(k8,filing_rec,day,cfg,periodic_filed=metrics.get(_K14),quarter_end=metrics.get(_L),periodic_form=metrics.get(_bL))
 if an:return an,c
 bb=(pre or{}).get("pit")or t11.pit_facts_for(facts,day.isoformat(),QUALITY_TAGS);h=rev_series if rev_series is not None else top._quarter_series(bb,top.REVENUE_TAGS)[1];k=metrics[_L];p=(h.get(k)or{}).get(_aw);ab=1.
 if p is not None and p!=_AM:
  ak=_PF((fx_rates or{}).get(p))
  if ak is None and pit_conn is not None:ak=gu.spot_fx_usd(pit_conn,p,day.isoformat(),fallback=fx_rates)[0]
  if ak is None:return"REVENUE_UNIT_NON_USD",c
  ab=ak
 u=metrics.get(_Y)
 if u is None:return _D,c
 a8=u*ab<q[_bR]
 if not _fx_deflated and p is not None and p!=_AM and pit_conn is not None:
  bi,bo=_deflate_sec_fx(metrics,h,p,day,pit_conn,fx_rates)
  if bo:metrics=bi;c.append(_7)
 m,a4=metrics.get(_aG),metrics.get(_aL);G,H,B,D=q.get(Z_[378])or(9.,9.,9.,9.)
 if m is None or a4 is None or m<q[_cQ]:return _q0,c
 a1=_Af(pre,dict)and pre.get(_bn)is not None and pre.get(_aw)==p;n,bh=(pre[_bn],pre)if a1 else(_m(bb,p),{});l=lambda pk,tags,a=False,recent=False:_at(bh,n,k,pk,tags,a,recent)
 if a4<q[_cQ]:
  g0,E=_FF(metrics.get(_T)),_FF(metrics.get(_aI));I,J=_fresh_ttm(l("oi_s",OI_TAGS,recent=True),k),_fresh_ttm(l("cfo_s",CFO_TAGS),k);F=(I or 0.)>0 or(J or 0.)>0 or(_FF(metrics.get(_aO))or 0.)>=.2;K=None if has_verified_layer and str(sic or"").strip()=="6199"else sic
  if not(F and E is not None and E>=D and(m>=G and a4>=H and m-a4>=B or m>=.75 and a4>=-.35 and m-a4>=.6 and g0 is not None and g0>=.35)and t11.sa.classify_archetype("",K,text,{_T:g0})[_J]!=_U):return _q0,c
  c.append(_3)
 if not period_consistent(h,k,q):return"PERIOD_LENGTH_MISMATCH",c
 a0,o=lambda pk,tags:_fresh_ttm(l(pk,tags,recent=True),k),lambda pk,tags,mk=None,recent=True:v if mk and(v:=_FF(metrics.get(mk)))is not None else _a(l(pk,tags,True,recent),k);be=_ttm(h,k)is None
 def fttm(s,tags):
  if(v:=_fresh_ttm(s,k))is not None or not be or not s or not 0<=_DO(k)-_DO(max(s))<=125:return v
  return next((x for t,g in tags if(x:=cp.ltm_from_ytd(n,f"{t}:{g}",s,signed=True))is not None),None)
 aa=l("pq_gp",top.GROSS_TAGS);z=fttm(aa,top.GROSS_TAGS);ar=_h(aa,h,l("pq_cost",top.COST_TAGS));w,al=fttm(ar,top.GROSS_TAGS),fttm(l("ni_s",NI_TAGS,recent=True),NI_TAGS)
 for bg,bc in(al,q[Z_[200]]),(z if z is not None else w,q[Z_[201]]):
  if bg is not None and bg>bc*u:return _AN,c
 if w is not None and w*ab<=float(q.get(Z_[410],0.)):return _6,c
 if w is None and(bl:=_FF(metrics.get(_T)))is not None and bl<=0:return _6,c
 if(ae:=metrics.get(_aI))is not None and ae<=float(q.get(Z_[202],-.1)):return"SEVERE_MARGIN_COLLAPSE",c
 ai,ad=(A()if callable(A)else A)or bb,p or _AM;j,ah=acquired_revenue(ai,k,day,q,ad),revenue_increase(h,k)
 if ah is None and be and j is not None and j>0:
  bn=max((r for t,g in top.REVENUE_TAGS for r in _j(n,t,g)if r.get(_bI)and 350<=_days(r)<=385 and r[_G]<k and _FF(r.get(_B))is not None),key=lambda r:(r[_G],r[_K14]),default=None)
  if bn is None or j>=.5*u:return _AF,c
  ah=u-bn[_B]
 if j is not None and ah is not None and ah>0 and j/ah>q[Z_[400]]:return _AF,c
 a6=sorted(e for e in h if e<=k)[-5:];c.append("REVENUE_STEP_CHANGE")if any(h[a][_B]>0 and h[b][_B]/h[a][_B]-1>=q[Z_[425]]for a,b in zip(a6,a6[1:]))else None;ao=acquisition_spend(ai,k,day,q,ad)if j is None else None;c.append("ACQUISITION_UNQUANTIFIED")if j is None and(has_item_2_01(k8,k,day,q)or ao is not None and u>0 and ao>q.get(Z_[428],.1)*u)else c.append("ACQUISITION_UNKNOWN")if j is None and not k8 else None;c.append(_5)if ae is not None and ae<=float(q.get(Z_[207],-.03))else None;aq,bf=l("oi_s",OI_TAGS,recent=True),l("cfo_s",CFO_TAGS);i,f=fttm(aq,OI_TAGS),fttm(bf,CFO_TAGS)
 if be and w is None and i is None and al is None and f is None:return _AN,c
 C=lambda:(o("pq_sti",STI_TAGS,_cI)if metrics.get(_cI)or o("pq_c0",CASH_TAGS[:1])is not None else 0.)or 0.
 if i is not None and i<0 and f is not None and f<0 and(cv:=o(_U17,CASH_TAGS,_a2))is not None and cv>=0 and 4.*(cv+C())/abs(f)<float(q.get(Z_[203],4.)):return"FUNDING_RUNWAY_CRITICAL",c
 a5=fttm(l("pq_fl",cp.FL_TAGS),cp.FL_TAGS);y=max(0.,abs(a5)-.05*u)if a5 is not None and u and u>0 else 0.
 if y>0:c.append("FINANCE_LEASE_CAPEX_DEDUCTED")
 bq=fttm(l(_bm,CAPEX_TAGS),CAPEX_TAGS);bq=_capx(n,{},k,h,u)if bq is None else bq
 if f is not None and(bq is not None or y>0)and t11.fcf_burn_unfunded(f-abs(bq or 0.)-y,u,None if(cv:=o(_U17,CASH_TAGS,_a2))is None else cv+C()):return _AK,c
 pe=_near(h,k,365);pr=_ttm(h,pe[_G])if pe else None;mg=lambda s,at,rev:v/rev if rev and rev>0 and(v:=_fresh_ttm(s,at))is not None else None;gm,bd,om,a2=mg(ar,k,u),mg(ar,pe and pe[_G],pr),mg(aq,k,u),mg(aq,pe and pe[_G],pr)
 if i is not None:
  c.append(_H)if i>0 and m>=.2 and a2 is not None and(a2<=0 or(om or 0)-a2>=.01)else None;c.append(_0)if i>0 and f is not None and f<0 else None
  if(ie:=abs(v if(v:=_FF(metrics.get(_cO)))is not None else a0("pq_ie",IE_TAGS)or 0.))>0 and i<(wk:=float(q.get(Z_[429],2.)))*ie and(cv:=o(_U17,CASH_TAGS,_a2))is not None and cv>=0:
   st=o("pq_std",STD_TAGS,_bY);lt,bj=cp.ltd_resolve(o("pq_ltd",LTD_TAGS,_b1),o("pq_ltdt",LTD_TOTAL_TAGS),st),cv+C();nd=None if st is None and lt is None else(st or 0.)+(lt or 0.)-bj;da,am,ay=v-i if(v:=_FF(metrics.get(_do)))is not None else abs(_fresh_ttm(l("pq_da",DA_TAGS),k)or 0.),abs(_fresh_ttm(l("pq_am",AMORT_TAGS),k)or 0.),_fresh_ttm(ax:=l(_bm,CAPEX_TAGS),k);ac=da-am if da>=am else da;a7=abs(ay)if ay is not None else max(ac,0.)if ax else 0.;aw=max(i+am,i+da-(0. if ay is None and not ax else min(ac,a7)),-1e30 if f is None else f-a7);c.append("SCHEMA_V1_NO_AMORT")if _Af(facts,dict)and type(pv:=facts.get(_bf))is int and pv<2 and am==0. else None
   if i<=0 and(ag:=bj+(o("pq_rcf",RCF_TAGS)or 0.))>=-1e30 and(st is not None and st>ag+max(f or 0.,0.)or aw<ie and nd is not None and nd>float(q.get(_cH,4.))*max(aw,0.)and ag<2.*ie)or 0<i and aw<ie and nd is not None and nd>float(q.get(_cH,4.))*aw:return"INTEREST_COVERAGE_DISTRESSED",c
   c.append('INTEREST_COVERAGE_WEAK')if aw<wk*ie and nd is not None and nd>0 else None
 c.append(_Q)if f is not None and f>0 and((ay:=_capx(n,l(_bm,CAPEX_TAGS),k,h,u))is not None or y>0)and((a9:=_fresh_ttm(ba:=l("pq_sbc",SBC_TAGS,recent=False),k))is not None or not ba)and(au:=f-abs(ay or 0.)-y)-abs(a9 or 0.)>0 and au<=u else None;c+=_order_flags(metrics.get(_aO),n,k,day.isoformat(),u,m,o);az,aj=(_c(l(pk,a,True,True),k)for pk,a in(("ar_i",AR_TAGS),("inv_i",INV_TAGS)));av=lambda rows:(lambda a:float(a[_B])-float(b[-1][_B])if a and(b:=[r for r in rows if(d:=cp.parse_iso_day(r.get(_G)))is not None and abs((date.fromisoformat(a[_G])-d).days-365)<=20 and _FF(r.get(_B))is not None and float(r[_B])>=0.])else 0.)(next((r for r in reversed(rows)if(d:=cp.parse_iso_day(r.get(_G)))is not None and(a:=cp.parse_iso_day(k))is not None and abs((d-a).days)<=15 and _FF(r.get(_B))is not None),None));c+=[bp for iy,bm,bp,pk,tg in((az,Z_[204],_X,"ar_i",AR_TAGS),(aj,Z_[205],_1,"inv_i",INV_TAGS))if iy is not None and gu._mat(_a(l(pk,tg,True,True),k),u)and(t11.sa.inv_gap({_ck:f,**metrics},iy,m)if bp[0]=="I"else t11.sa._wcr(iy,m))>float(q.get(bm,.25))];c.append('WORKING_CAPITAL_STRESS')if _0 in c and None not in(az,aj)and min(az,aj)>m and((a3:=max(0.,av(l("pq_dr",DR_TAGS,True,True)))*(.5 if(_FF(metrics.get(_cF))or 0.)>0. or av(l("pq_ixg",INTANG_TAGS,True,True))>0. or av(l(_bH,GW_TAGS,True,True))>0. else 1.))<=0 or av(l("ar_i",AR_TAGS,True,True))+av(l("inv_i",INV_TAGS,True,True))>a3)else None;c.append('LOW_MARGIN_GROWTH_DRAG')if gm is not None and bd is not None and gm<float(q.get(Z_[417],.15))and gm<bd*(1.-float(q.get(Z_[430],.1)))else None;((ta:=o("pq_ta",TA_TAGS),gy:=_c(l(_bH,GW_TAGS,True,True),k),bk:=float(q.get(Z_[426],.45))),c.append('GOODWILL_ROLLUP_STRESS')if(ta is not None and ta>0 and gw/ta>bk or gy is not None and ah is not None and ah>0 and(gw-gw/(1.+gy))/ah>bk)else None)if(any(a is not None and b is not None and a<b for a,b in((gm,bd),(om,a2)))and(gw:=o(_bH,GW_TAGS))is not None and gw>0)else None;c.extend(wf for wf in af if wf not in c);return _D if a8 else None,c
_z=check,_v5_extra_metrics,gate_reason,equity_capture_severity
if __name__==Z_[450]:raise SystemExit(main())
