#!/usr/bin/env python3
from __future__ import annotations;_A,_B,_C,_D,_E,_F,_G,_H,_I,_J,_K,_L,_M,_N,_O,_P,_Q,_R,_S,_T,_U,_V,_W,_X,_Y,_Z,_x,_y,_z,_a0,_a1,_a2,_a4,_a5,_a6,_a7,_a8,_a9,_aA,_aB,_aC,_aD,_aE,_aF,_aG,_aH,_aI,_aJ,_aK,_aL,_aM,_aN,_aO,_aP,_aQ,_aR,_aS,_aT,_aU,_aV,_aW,_aX,_aY,_aZ,_aa,_ab,_ac,_ad,_ae,_af,_ag,_ah,_ai,_aj,_ak,_al,_am,_an,_ao,_ap,_aq,_ar,_as,_at,_au,_av,_aw,_ax,_ay,_b0,_b1,_b2,_b3,_b4,_b5,_b6,_b7,_b8,_bA,_bB,_bC,_bD,_bE,_bF,_bG,_bH,_bI,_bJ,_bK,_bL,_bM,_bN,_bO,_bP,_bQ,_bR,_bS,_bT,_bU,_bV,_bW,_bX,_bY,_bZ,_ba,_bb,_bc,_bd,_be,_bf,_bg,_bh,_bi,_bj,_bk,_bl,_bm,_bn,_bo,_bp,_bq,_bs,_bt,_bu,_bv,_bw,_bx,_by,_bz,_c0,_c1,_c2,_c3,_c4,_c5,_c6,_c7,_c8,_c9,_cA,_cB,_cC,_cD,_cE,_cF,_cG,_cH,_cI,_cJ,_cL,_cM,_cN,_cO,_cP,_cQ,_cR,_cS,_cT,_cU,_cV,_cW,_cX,_cY,_cZ,_cb,_cc,_cd,_ce,_cf,_cg,_ch,_cj,_ck,_cl,_cm,_cn,_co,_cp,_cq,_cr,_cs,_ct,_cu,_cv,_cw,_cx,_cz,_da,_db,_dc,_dd,_de,_df,_dg,_dh,_di,_dj,_dk,_dl,_dm='phase','source_url','symbol','as_of','kind','revenue','industry_id','value','market','signal_id','strength','direction',"now","sic",'utf-8','bls_ppi','matched','prior','published_on','BROKEN','month',"name",'sources',"data",'endpoint','evidence_family','val','yoy_pct','cik',"PRICE",'SUPPLIER_REVENUE','UNAVAILABLE','bottleneck','constraint_families',"demand","diluted_shares",'freshness_status','grace_quarters',"DOWN",'RELIEVING','company',"config",'min_matched_issuers','retrieved_on',"source",'taiwan_monthly_revenue','ATM_CAPACITY',"BACKLOG",'DILUTION','DISCOVERY','PUBLIC_RESEARCH_ONLY','User-Agent',r"\d{4}",'headline_zh',"leaders",'next_review_at',"pricing",'q_rev_usd','refresh_status','reviewed',"signals",'source_status',"z_score",'INVENTORY_BUILD','status','thresholds','backlog','quarter',"type",'concepts','inventory','preference_rank',"cache","count","end","group",'revenue_now','sec_xbrl_frames','series',"ticker","yoy",'EARLY_VALIDATION','categories','default',"industries",'industry','rev_now','revenue_yoy','rights','sec_xbrl_issuers',"supply",'taiwan_or_global_peers',"yoy_weighted_pct","value_chain","www.sec.gov","yoy_prev","--if-older-than-hours","BELOW_OVERHANG_OBSERVED","by_code","company_ranking",'cost_of_revenue_now','cost_of_revenue_prior',"current_state","data.sec.gov",'dilution_broken_pct','dilution_median_pct','discovered_candidates','early_erosion_flags',"emerging","endpoints","events","gm_breadth","gm_change_pp","gross_profit","industry_name",'inventory_minus_revenue_pp',"killers","members","min_issuers","name_zh","observed_on","operating_income","pass_through",'ppi_up_yoy_pct',"lens","member_ciks",'oligopoly_min_sec',"period",'relief_families','retrieved_at',"rev_pri",'revenue_prior',"risks","schema_version",'sec_issuer','sec_xbrl_revenue',"split_factors",'COMMERCIAL_VALIDATION','COMPANY_MARGIN','ENTRY_BLOCK_OBSERVED','EXCHANGE_NOTICES_INVALID','INSUFFICIENT_EVIDENCE','OVERHANG_OBSERVED','RETRIEVED_METADATA',"admission","archetype",'atm_block_pct_of_market_cap',"atm_caps","broken","oligopoly_min_global",'oligopoly_min_median_qrev_usd',"phase_preference",'primary_body',"quarter_end","revenue_points_per_pct","revenue_prev_now","revenue_prev_prior","revenue_yoy_cap_pct","sec_sic_members","data_completeness_pct","diluted_shares_now","diluted_shares_prior","dilution_overhang_pct","dilution_penalty_cap","dilution_penalty_per_pct","discovery_track","emerging_clusters","emerging_discovery","evidence_families","gm_change_breadth","gm_expand_points_per_pp","inventory_build_gap_pp","inventory_gap_penalty_cap","inventory_now","inventory_prior","macro_candidates","margin_change_cap_pp","margin_points_per_pp","max_clusters","max_top1_share","min_admission_strength","min_breadth","min_member_qrev_usd","multi_segment_mega_caps",'InvestorIntelligence-Research/1.0 (public statistics)',"NOT_FULLY_VERIFIED","PRIMARY_METADATA_ONLY","REVIEWED_PRIMARY",'SEC 申報剩餘履約義務','SEC_DAILY_INDEX_ROW_INVALID',"SEC_SUBMISSIONS","accel_breadth","affected_industries","application/json",'atm_overhang_pct_of_market_cap',"authorship","backlog_down_yoy_pct","backlog_now","backlog_points_per_pct","backlog_prior","backlog_up_yoy_pct","backlog_yoy_cap_pct","capture_families","claim_class","config_sha256","constraint_or_relief","coverage_zh","sec_xbrl_backlog","sec_xbrl_inventory","series_page","source_date","store_true","strength_formula","top1_share","top5_revenue_share_pct","unresolved_notices","winsorized_yoy_pct","withheld_signal_ids",'交易所公告（內容待查）','無已公告的兩年期催化劑（不捏造）';import argparse,copy,json,math,re,statistics,sys,time;from collections.abc import Mapping;from datetime import date,datetime,timedelta,timezone;from pathlib import Path;from typing import Sequence;SCRIPT_DIR=Path(__file__).resolve().parent;ROOT=SCRIPT_DIR.parent;sys.path.insert(0,str(SCRIPT_DIR))if str(SCRIPT_DIR)not in sys.path else None;import core_primitives as cp;_RZ=(cp.safe_read_json(ROOT/_aD/'bottleneck-search-catalog-v1.json')or{}).get('rot_zh')or{};CONFIG_PATH,OUTPUT_PATH,POLICY_PATH=ROOT/_aD/"industry-rotation-v1.json",ROOT/_X/_ai/"industry_rotation_latest.json",ROOT/_aD/"thesis-phase-policy-v1.json";MEMBER_CACHE_DIR,BLS_CACHE=ROOT/_X/_ai/"v21"/"sic_members",ROOT/_X/_ai/"v21"/"bls_ppi_series.json";MEMBER_CACHE_DAYS,MAX_BLS_BYTES,RETRY_PAUSES=30,10000000,(3.,8.,15.);PHASES=_bs,_aL,_ar,_bn,_aB,_T;DIRECTIONS,HYSTERESIS_BAND,BAND_SUFFIXES=("UP",_aA,"FLAT"),.05,("_pct","_market_cap");PHASE_ZH={_bs:_RZ['w0'],_aL:_RZ['w1'],_ar:_RZ['w2'],_aB:"緩解中",_T:"已失效",_bn:_RZ['w3']};ADMITTED_PHASES=_ar,_aL;FAMILY_ZH={_P:_RZ['w4'],_b0:_cf,_bl:_RZ['w5'],_da:_cf,_db:_RZ['w6'],_aH:_RZ['w7'],_b2:_RZ['w8']};utc_now,_req,_try=cp.utc_iso,cp.req,cp.try_call;RotationError=type("RotationError",(RuntimeError,),{});ThesisPhaseError=type("ThesisPhaseError",(ValueError,),{});_ThresholdUnavailable=type("_ThresholdUnavailable",(Exception,),{});load_policy,_tp_day=lambda path=POLICY_PATH:(lambda p:(_req(p.get(_bj)==1 and set(p.get(_c2,[]))==set(PHASES),"THESIS_PHASE_POLICY_INVALID",ThesisPhaseError),p)[1])(json.loads(path.read_text(_O))),lambda v:(v.date()if isinstance(v,datetime)else v)if isinstance(v,date)else(_req(isinstance(v,str)and re.fullmatch(r"\d{4}-\d{2}-\d{2}(?:T.*)?",v),"THESIS_SIGNAL_DATE_INVALID",ThesisPhaseError),date.fromisoformat(v[:10]))[1];validate_signal=lambda signal,policy:(_req(isinstance(signal,Mapping),"THESIS_SIGNAL_INVALID",ThesisPhaseError),[(f:=p,d:=o,h:=n,b:=m,a:=l,e:=k,i:=j)for p,o,n,m,l,k,j in[(policy["signal_kinds"],signal.get(_E),signal.get(_B),signal.get(_Z),signal.get(_L),signal.get(_H),signal.get(_ba,"SERENITY"))]],_req(isinstance(d,str)and d in f,"THESIS_SIGNAL_KIND_INVALID",ThesisPhaseError),_req(isinstance(h,str)and h.startswith("https://")and not any(c.isspace()for c in h),"THESIS_SIGNAL_SOURCE_INVALID",ThesisPhaseError),_req(isinstance(b,str)and re.fullmatch(r"[a-z0-9][a-z0-9_.-]{0,63}",b),"THESIS_SIGNAL_FAMILY_INVALID",ThesisPhaseError),_req(a is None or a in DIRECTIONS,"THESIS_SIGNAL_DIRECTION_INVALID",ThesisPhaseError),_req(e is None or not isinstance(e,bool)and isinstance(e,(int,float)),"THESIS_SIGNAL_VALUE_INVALID",ThesisPhaseError),_req(isinstance(i,str),"THESIS_SIGNAL_LENS_INVALID",ThesisPhaseError),g:=_tp_day(signal.get(_D)),{_J:str(signal.get(_J)or f"{d}:{b}:{signal.get('as_of')}"),_E:d,_D:g,_B:h,_Z:b,_L:a,_H:e,_ba:i,_cv:f[d]["class"],_al:f[d][_al]})[-1];_p=lambda sig,policy:sig[_D]+timedelta(days=int(policy["signal_windows_days"][sig[_cv]]));_b=lambda limits,name:(_req(name in limits and cp.finite_float(v:=limits[name])is not None,name,_ThresholdUnavailable),v)[-1]
_PC=cp.py_cat()
_2=isinstance
_0,_1=_RZ['w9'],_RZ['wa']
def _k(counted,limits,scope):
 if scope==_av:return"NA",["FINANCING_NOT_APPLICABLE"],set(),None
 a=[];b=set();c={}
 for d,k,i in(_aK,_bG,_cD),(_aI,_bx,_cm):
  if not(h:=[s for s in counted if s[_E]==d]):a.append(f"{d}_NO_APPLICABLE_OBSERVATION");continue
  g=max(s[_D]for s in h);f=[s for s in h if s[_D]==g];e=[s[_H]for s in f]
  if any(cp.finite_float(v)is None or d==_aI and v<0 for v in e):a.append(f"{d}_LATEST_VALUE_INVALID");continue
  if len(set(e))!=1:a.append(f"{d}_LATEST_VALUE_CONFLICT");continue
  try:j=_bp if e[0]>=_b(limits,k)else _bt if e[0]>=_b(limits,i)else _b8
  except _ThresholdUnavailable:a.append(f"{d}_POLICY_THRESHOLD_UNAVAILABLE");continue
  c[d]=j;a.append(f"{d}_{j}");b.update(s[_J]for s in f)
 return(_bp,a,b,True)if _bp in c.values()else(_bt,a,b,False if len(c)==2 else None)if _bt in c.values()else(_b8,a,b,False)if len(c)==2 else("UNKNOWN",a,b,None)
def assess_phase(signals,as_of,*,policy=None,scope=_aC,prior_phase=None):
 policy=policy or load_policy();_req(scope in(_aC,_av),"THESIS_SCOPE_INVALID",ThesisPhaseError);_req(prior_phase is None or prior_phase in PHASES,"THESIS_PRIOR_PHASE_INVALID",ThesisPhaseError);q,h,u=_tp_day(as_of),policy[_ab],set(policy.get(_PC['sen'],[]));af=[validate_signal(s,policy)for s in signals];ai=[s for s in af if s[_D]<=q];ag,al=[s for s in ai if _p(s,policy)>=q],[s for s in ai if _p(s,policy)<q];an,e=[s for s in ag if s[_ba]in u],[s for s in ag if s[_ba]not in u and(scope!=_av or s[_al]not in("capture","falsifier"))];c=lambda rows:sorted({r[_Z]for r in rows});a=[s for s in e if s[_al]==_cx and s[_L]=="UP"];m=[s for s in e if s[_al]=="relief"or s[_al]==_cx and s[_L]==_aA];l=[s for s in e if s[_al]=="capture"and s[_L]=="UP"];w={k:max((s for s in e if s[_E]==k),key=lambda s:(s[_D],s[_H]or 0.),default=None)for k in(_aK,_aI)};o,aq=w[_aK],w[_aI];j=lambda thr:(_aB,[f"relief confirmed by {len(c(m))} families and newer than the latest tightening signal"],m)if len(c(m))>=thr(_be)and m and(not a or max(s[_D]for s in m)>=max(s[_D]for s in a))else(_bs,[_PC['sfh']],[])if not a else(_aL,[_PC['sfw']],a)if len(c(a))<thr(_PC['sfv'])else(_ar,[f"constraint confirmed by {len(c(a))} independent families"if scope==_av else _RZ['w1s']],a)if scope==_av or not l else(_bn,[_RZ['w1m']],a+l)
 def decide(lim):
  f={s[_E]for s,r in((o,_bG),(aq,_bx))if s and(s[_H]or 0)>=lim[r]}
  if not f:op=j(lambda n:lim[n]);return(op[0],list(op[1]),op[2]),op
  try:op=j(lambda n:_b(lim,n))
  except _ThresholdUnavailable:op=None,["OPERATING_POLICY_THRESHOLD_UNAVAILABLE"],[]
  return(_T,[_PC['sfi']+", ".join(sorted(f))],[s for s in(o,aq)if s and s[_E]in f]),op
 (b,p,g),(y,t,ab)=decide(h);aj=next((d for f in(1-HYSTERESIS_BAND,1+HYSTERESIS_BAND)if(d:=decide({k:v*f if k.endswith(BAND_SUFFIXES)else v for k,v in h.items()}))[0][0]==prior_phase),None)if prior_phase not in(None,b)and b!=_T else None;([(b:=a0,p:=az,g:=ay,y:=ax,t:=aw,ab:=av)for(a0,az,ay),(ax,aw,av)in[aj]],p.append(f"hysteresis: {prior_phase} held within {HYSTERESIS_BAND:.0%} of policy thresholds"))if aj else None;aa=None if prior_phase is None else"HYSTERESIS_HOLD"if aj else"UNCHANGED"if b==prior_phase else"ACUTE_VETO"if b==_T else"VETO_CLEARED"if prior_phase==_T else"ADVANCE"if PHASES.index(b)>PHASES.index(prior_phase)else"REGRESS";x=bool(o and h[_cD]<=(o[_H]or 0)<h[_bG]or aq and h[_cm]<=(aq[_H]or 0)<h[_bx]);p.append(_PC['see'])if x else None;ar=lambda k:sorted((s for s in e if s[_E]==k),key=lambda s:(s[_D],s[_J]));mg,bl=ar(_bo),ar(_aJ);ac=[s for s in bl if s[_D]<bl[-1][_D]and s[_H]is not None];am=[at for at,au in(("BACKLOG_SLOWING",bool(bl)and(bl[-1][_L]==_aA or bool(ac)and bl[-1][_H]is not None and bl[-1][_H]<ac[-1][_H])),(_aZ,any(s[_E]==_aZ for s in e)),("MARGIN_CONTRACTION",bool(mg)and mg[-1][_L]==_aA))if au];ah,ak,ap,ad=_k(e,h,scope);z=min((_p(s,policy)for s in g),default=None);return{_D:q.isoformat(),"scope":scope,_A:b,"shortage_relieved":b==_aB,"dilution_overhang":x,_ah:list(policy[_c2]).index(b)+1,_a5:c(a),_be:c(m),_cu:c(l),"reasons":p,_PC['sdt']:sorted({s[_J]for s in g}),_PC['sdu']:sorted(s[_J]for s in an),_PC['sdv']:sorted(s[_J]for s in al),_dk:sorted({s[_J]for s in af if s[_D]>q}),_aR:z.isoformat()if z else None,_cn:policy[_cn],_PC['sdw']:y,"operating_reasons":t,_PC['sdx']:sorted({s[_J]for s in ab}),"financing_status":ah,_PC['sdy']:ak,_PC['sdz']:sorted(ap),_PC['se0']:ad,"transition_reason":aa,"acute_vetoes":sorted({s[_E]for s in g})if b==_T else[],_bJ:am}
class _FrozenDict(dict):
 def _ro(self,*a,**k):raise TypeError("read-only")
 def __deepcopy__(self,m):return{k:copy.deepcopy(v,m)for k,v in self.items()}
 __setitem__=__delitem__=pop=popitem=clear=update=setdefault=__ior__=_ro
class _FrozenList(list):
 def _ro(self,*a,**k):raise TypeError("read-only")
 def __deepcopy__(self,m):return[copy.deepcopy(x,m)for x in self]
 __setitem__=__delitem__=append=extend=insert=pop=remove=clear=sort=reverse=__iadd__=__imul__=_ro
def _fl(v):return _FrozenList(_fl(x)if type(x)is list else x for x in v)
def _fhook(d):return _FrozenDict((k,_fl(v)if type(v)is list else v)for k,v in d.items())
_CFG_C={}
def load_config(path=CONFIG_PATH):
 p=Path(path);st=p.stat();k=str(p),st.st_mtime_ns,st.st_size
 if k in _CFG_C:return _CFG_C[k]
 c=json.loads(p.read_text(_O),object_hook=_fhook);ids=[r[_G]for r in c.get(_au,[])];_req(c.get(_bj)==1 and ids and len(ids)==len(set(ids))and not any(not all(re.fullmatch(_aO,s)for s in r[_N])or not all(re.fullmatch(_PC['sge'],x)for x in r["ppi"])for r in c[_au]),"ROTATION_CONFIG_INVALID",RotationError);_CFG_C.clear();_CFG_C[k]=c;return c
def screen(candidates,as_of,*,policy=None,scope=_aC):
 _req(_2(candidates,Mapping)and all(_2(v,Sequence)and not _2(v,(str,bytes))for v in candidates.values()),"THESIS_CANDIDATES_INVALID",ThesisPhaseError);pol=policy or load_policy();return sorted([{"subject":s,**assess_phase(a,as_of,policy=pol,scope=scope)}for s,a in candidates.items()],key=lambda r:(r[_ah],-len(r[_a5]),-len(r[_cu]),r["subject"]))
def _l(allowed_prefixes,url_err,size_err,*,json_post=False):
 a=cp.make_https_getter(timeout=60.,max_bytes=MAX_BLS_BYTES,allow_redirects=False,use_certifi=True,err="ROTATION_REDIRECT_REJECTED",exc_cls=ValueError)
 def call(url,body=None):
  _req(url.startswith(allowed_prefixes),url_err,ValueError)
  try:return a(url,extra_headers={_aN:_cb,**({"Content-Type":_cl}if json_post else{})},data=body)
  except ValueError as exc:raise ValueError(size_err if str(exc)=="PAYLOAD_TOO_LARGE"else str(exc))from None
 return call
bls_post=lambda:(a:=_l((_PC['sf1'],),"ROTATION_BLS_URL_UNADMITTED","ROTATION_BLS_TOO_LARGE",json_post=True))and(lambda url,body:a(url,body));twse_get,_receipt=lambda:(a:=_l((_PC['sfj'],_PC['sfk']),"ROTATION_TWSE_URL_UNADMITTED","ROTATION_TWSE_TOO_LARGE"))and(lambda url:a(url)),lambda source,url,raw,**extra:{_aG:source,"url":url,"sha256":cp.sha256_hex(raw),"bytes":len(raw),_bf:utc_now(),**extra}
def twse_monthly_revenue(fetch,config,receipts):
 a=[];k=0
 for g in config[_W][_aH][_bL]:
  q=len(a)
  if _2(h:=_try(lambda u=g:(i:=fetch(u),h:=json.loads(i),receipts.append(_receipt(_aH,u,i)),h)[3]),list):
   for r in h:
    try:(y,m),n,p=divmod(int(r[_RZ['w1t']]),100),float(r[_RZ['w1n']]),float(r[_RZ['w1o']]);a+=[(date(y+1911,m,1),r,n,p)]if 0<y<=200 and p>0 and math.isfinite(n)and math.isfinite(p)else[]
    except(KeyError,TypeError,ValueError,AttributeError):continue
  k+=len(a)==q
 _req(a,"ROTATION_TAIWAN_REVENUE_UNAVAILABLE",RotationError);cnt={}
 for t,*_ in a:cnt[t]=cnt.get(t,0)+1
 d=max((t for t,v in cnt.items()if v>=.05*len(a)),default=max(cnt))if len(a)>=20 else max(cnt);e,c={},{}
 for t,r,n,p in a:
  if t!=d:continue
  b=e.setdefault(str(r.get("產業別","")),{_M:0.,_R:0.,_aj:0});b[_M]+=n;b[_R]+=p;b[_aj]+=1;c[str(r.get(_1,"")).strip()]={_M:n,_R:p,_aj:1}
 return{_U:d,_as:{}if k else e,_bA:c}
def bls_series(series_ids,post,config,*,start_year,end_year,receipts,cache=None,today=None):
 try:b=_u(series_ids,post,config,start_year=start_year,end_year=end_year,receipts=receipts)
 except Exception:
  if cache is None:raise
  st,c=_try(lambda:(d:=json.loads(cache.read_text(_O)),date.fromisoformat(d[_aF])),None,(OSError,ValueError,KeyError))or(_req(False,"ROTATION_BLS_UNAVAILABLE_NO_CACHE",RotationError),None);_req((today or date.today())-c<=timedelta(days=35),"ROTATION_BLS_UNAVAILABLE_CACHE_STALE",RotationError);receipts.append({_aG:"bls_ppi_cache","url":str(config[_W][_P][_Y]),_aF:st[_aF],_bf:utc_now()});return{a:[(date.fromisoformat(d),v)for d,v in r]for a,r in st[_ao].items()}
 if cache is not None and b:cp.atomic_write_bytes(cache,json.dumps({_aF:(today or date.today()).isoformat(),_ao:{a:[[d.isoformat(),v]for d,v in r]for a,r in b.items()}}).encode())
 return b
_u=lambda series_ids,post,config,*,start_year,end_year,receipts:(c:=config[_W][_P],[(d:=l,e:=k,h:=j)for l,k,j in[(int(c[_PC['sga']]),{},sorted(set(series_ids)))]],[(f:=post(c[_Y],json.dumps({"seriesid":b,"startyear":str(start_year),"endyear":str(end_year)}).encode()),a:=json.loads(f),_req(a.get(_aa)=="REQUEST_SUCCEEDED","ROTATION_BLS_REQUEST_FAILED",RotationError),receipts.append(_receipt(_P,c[_Y],f,series=b)),[e.__setitem__(str(s.get("seriesID")),sorted(g))for s in a.get("Results",{}).get(_ao,[])if(g:=[pt for r in s.get(_X,[])if re.fullmatch(r"M(0[1-9]|1[0-2])",p:=str(r.get(_bd,"")))and(pt:=_try(lambda r=r,p=p:(date(int(r["year"]),int(p[1:]),1),float(r[_H])),None,(KeyError,ValueError)))is not None])],None)[-1]for b in(h[i:i+d]for i in range(0,len(h),d))],e)[-1];_month_end,yoy_latest=lambda day:date(day.year+(day.month==12),day.month%12+1,1)-timedelta(days=1),lambda points:None if not points else(lambda by_m,lat_val:(lambda prior:{_U:lat_val[0].strftime("%Y-%m"),_D:_month_end(lat_val[0]).isoformat(),"latest":lat_val[1],_R:prior,_y:round((lat_val[1]/prior-1)*100,2)}if prior else None)(by_m.get(date(lat_val[0].year-1,lat_val[0].month,1))))(dict(points),max(points))
def sic_members(sic,fetch,config,*,today,cache_dir,receipts,sleep=time.sleep):
 if(a:=cache_dir/f"SIC{sic}.json"if cache_dir else None)and a.exists()and(k:=_try(lambda:c[_bT]if date.fromisoformat((c:=json.loads(a.read_text(_O)))[_aF])>=today-timedelta(days=MEMBER_CACHE_DAYS)else None,None,(OSError,ValueError,KeyError)))is not None:return k
 g=config[_W][_c9];b=set()
 for j in range(int(g["max_pages"])):
  h=g[_Y].format(sic=sic,start=j*int(g["page_size"]));i=cp.https_fetch_retry(fetch,h,pauses=RETRY_PAUSES[:-1],retry_codes=(503,),retry_exc=(),sleep_fn=sleep);receipts.append(_receipt(_c9,h,i,sic=sic));d=re.findall(_PC['sef'],i.decode(_O,"ignore"));b|={int(m.group(1))for e in d if(m:=re.search(r"<cik>(\d+)</cik>",e))}
  if len(d)<int(g["page_size"]):break
 f=[{_z:c,_V:""}for c in sorted(b)];a and f and cp.atomic_write_bytes(a,json.dumps({_N:sic,_aF:today.isoformat(),_bT:f},ensure_ascii=False).encode());return f
frame=lambda concepts,period,fetch,config,receipts,cache,unit="USD":(b:={},[((d:=config[_W][_an][_Y if unit=="USD"else"endpoint_shares"].format(concept=a,period=period),c:=_try(lambda u=d:fetch(u)),cache.__setitem__(k,{}if c is None else(receipts.append(_receipt(_an,d,c,concept=a,period=period)),{int(r[_z]):{_x:float(r[_x]),_ak:r.get(_ak),"accn":r.get("accn"),_V:r.get("entityName","")}for r in json.loads(c).get(_X,[])if _z in r and _x in r})[1]))if(k:=(a,period))not in cache else None,b.update({e:{**r,"concept":a}for e,r in cache[k].items()if e not in b or r[_x]>b[e][_x]}),None)[-1]for a in concepts],b)[-1]
def _frames(concepts,P,Q,*z):
 n,o=frame(concepts,P,*z),frame(concepts,Q,*z);h=z[3]
 for c in n.keys()&o.keys():
  if n[c]["concept"]!=o[c]["concept"]and(a:=max((a for a in concepts if c in h[a,P]and c in h[a,Q]),key=lambda a:h[a,P][c][_x],default=None)):n[c],o[c]={**h[a,P][c],"concept":a},{**h[a,Q][c],"concept":a}
 return n,o
_pit_dir=lambda root:next((d for d in(Path(root)/_X/_ai/"sec_pit",Path(root).parent/"Cache"/"sec_pit")if d.is_dir()),None)
def _pit_quarter(cik,y,q,today,root=None):
 import bottleneck_top20_v3 as top,global_universe as gu
 if(l:=_pit_dir(root or ROOT))is None or not(u:=gu.read(l,cik)):return{}
 u=gu.pit_facts_for(u,today.isoformat(),(*cp.REVENUE_TAGS,*cp.GROSS_TAGS,*cp.OI_TAGS,*cp.SHARES_TAGS,cp.DILUTED_SHARES_TAG,*cp.SPLIT_TAGS));s=top._quarter_series(u,cp.REVENUE_TAGS)[1]
 if not((n:=cp.near_period(s,_month_end(date(y,q*3,1)).isoformat(),0,45))and(p:=cp.near_period(s,n[_ak],364))and p[_x]>0):return{}
 e=n[_ak],p[_ak];o={}
 for k,s in(_F,s),(_bP,top._quarter_series(u,cp.GROSS_TAGS)[1]),(_bX,top._quarter_series(u,cp.OI_TAGS)[1]):
  if all((r:=s.get(d))and r["unit"]=="USD"and(not r.get("derived")or cp.quarters_of({t:v[_x]for t,v in s.items()},d))for d in e):o[k]=s[e[0]],s[e[1]]
 if(g:=top.split_adjusted_shares(u,e[0])[0])is not None:o[_a7]={_x:1.+g,_ak:e[0],"sa":1},{_x:1.,_ak:e[1]}
 return o if _F in o else{}
def _fill_pure(b,names,periods,today,root=None):
 b={k:dict(v)for k,v in b.items()}
 for t,ks,y,q in periods:
  for c,m in names.items():
   if c in b[f"{_F}{t}_now"]and c in b[f"{_F}{t}_prior"]or not(o:=_pit_quarter(c,y,q,today,root)):continue
   for k in ks:
    for z,r in zip((_M,_R),o.get(k,(None,None))):
     f=b[f"{k}{t}_{z}"];f.pop(c,None)
     if r:f[c]={_V:m,**r}
 return b
def latest_quarter(fetch,config,today,receipts,cache,pure=(),root=None):
 y,q,b=today.year,(today.month-1)//3+1,None
 for _ in range(6):
  y,q=(y-1,4)if q==1 else(y,q-1);f=frame(config[_af][_F],f"CY{y}Q{q}",fetch,config,receipts,cache)
  if len(f)<int(config[_ab]["min_frame_rows"]):continue
  n=sum(c in f or _F in _pit_quarter(c,y,q,today,root)for c in pure)
  if n>=.7*len(pure):return y,q
  if b is None or n>b[0]:b=n,y,q
 _req(b,"ROTATION_NO_POPULATED_QUARTER",RotationError);return b[1:]
_r=1.5,2.,3.,4.,5.,10.,20.,.5,.25,.2,.1,1.05,1.1,1.15,1.2,1.25,1.3,2.5,.125,.05
def _split_adj_ratio(sn,sp,*_,split_factor=None):
 a=sn/sp
 if split_factor is not None and split_factor>0 and abs(a/split_factor-1.)<=.05:return a/split_factor-1.
 return a-1.
def load_split_factors(root,as_of,ds_now=None,ds_prior=None,cik_sym=None,memo=None):
 memo={}if memo is None else memo;i={};m=as_of.isoformat()if hasattr(as_of,"isoformat")else str(as_of)[:10];g={str(s).upper():int(c)for c,s in(cik_sym or{}).items()if s};ca=cp.safe_read_json(Path(root)/_aD/"corporate-actions-v1.json")or{}
 for e in(ca.get("entries")if _2(ca,Mapping)else())or():
  if not _2(e,Mapping):continue
  sf=cp.pos_float(e.get("split_factor"));ed=str(e.get("effective_date")or e.get(_PC['sfl'])or e.get("status_on")or"")[:10];t=str(e.get("target_symbol")or e.get(_C)or"").upper();j=e.get(_z)or g.get(t)
  if sf and(not ed or ed<=m)and j is not None:
   c_i=int(j);pe=str((_fget(ds_prior,c_i)or{}).get(_ak)or"")[:10]if _2(ds_prior,Mapping)else"";ne=str((_fget(ds_now,c_i)or{}).get(_ak)or"")[:10]if _2(ds_now,Mapping)else""
   if(not pe or not ed or ed>pe)and(not ne or not ed or ed<=max(ne,m)):i[c_i]=sf
 if _2(ds_now,Mapping)and _2(ds_prior,Mapping):
  import global_universe as gu_pit;l=_pit_dir(root)
  if l is not None:
   for j,rn in ds_now.items():
    a=int(j)
    if a in i or not _2(rn,Mapping):continue
    rp=_fget(ds_prior,a);sn,sp=cp.pos_float(rn.get(_x)),cp.pos_float((rp or{}).get(_x));h=str((rp or{}).get(_ak)or"")[:10]
    if not(sn and sp and h):continue
    o=sn/sp;k=min(_r,key=lambda s:abs(o/s-1.))
    if abs(o/k-1.)>.05:continue
    p=memo.get(a)
    if p is None:g=((gu_pit.read(l,a)or{}).get("facts")or{}).get("us-gaap")or{};p=memo[a]={q:g.get(q)for q in(_PC['s3a'],_PC['s38'])}
    for q in _PC['s3a'],_PC['s38']:
     n=((p.get(q)or{}).get("units")or{}).get("shares")or();b=[(str(r.get("filed")or""),cp.pos_float(r.get(_x)))for r in n if _2(r,Mapping)and str(r.get(_ak)or"")==h and str(r.get("filed")or"9999")[:10]<=m and(q!=_PC['s3a'] or not r.get("start")or(cp.parse_iso_day(r.get("start"))and 75<=(date.fromisoformat(h)-date.fromisoformat(r["start"])).days<=110))];b=[v for _,v in sorted(b)if v]
     if b and abs(b[-1]/(sp*k)-1.)<=.02:i[a]=k;break
 return i
def _h(members,now,prior,weights=None):
 m=[c for c in members if c in now and c in prior and prior[c][_x]>0];t=lambda w:[sum(w.get(c,1.)*f[c][_x]for c in m)for f in(now,prior)];y=lambda n,p:round((n/p-1)*100,2)if p>0 else None;n,p=t({});return{_Q:len(m),_M:n,_R:p,_y:y(n,p),"ciks":m,**({_b3:y(*t(weights))}if weights else{})}
_fmt_pct,_money,_dir,_capped=lambda v:"N/A"if v is None else f"{v:+.1f}%",lambda v:f"US${v/1e9:,.2f}B"if v>=1e9 else f"US${v/1e6:,.1f}M",lambda v,up,dn:None if v is None else"UP"if v>=up else _aA if v<=dn else"FLAT",lambda v,cap,per:min(max(v or 0.,0.),cap)*per
def _f(*,cid,name_zh,name_en,sics,ppi_series,member_count,q_lbl,q_end,pyoy,prows,rev_obj,bl_obj,inv_obj,gap,leaders,tw_obj,signals,phase,win_yoy,gm_b,gm_med,fml,fifth_yoy,extra_pts=0.):a=rev_obj.get(_b3,rev_obj.get(_y));d=_capped(pyoy,fml["price_yoy_cap_pct"],fml[_PC['sg4']])+_capped(bl_obj.get(_y),fml[_ct],fml[_cq])+_capped(a if win_yoy is None or a is None else min(a,win_yoy),fml[_c8],fml[_c5])+_capped(fifth_yoy,fml[_PC['sfm']],fml[_PC['sfn']])-min(max(gap or 0,0),fml[_cO])+extra_pts;b,c=round(min(1e2,max(0.,sum(l[_F]for l in leaders)/rev_obj[_M]*100)),1)if rev_obj[_M]>0 and leaders else None,sum(v is not None for v in(pyoy,a,bl_obj.get(_y),inv_obj.get(_y),fifth_yoy));return{_G:cid,_bV:name_zh,"name_en":name_en,_N:list(sics),"ppi_series":list(ppi_series),"member_count":member_count,_ad:q_lbl,_c4:q_end,"price":{_y:pyoy,_ao:prows},_F:rev_obj,_ac:bl_obj,_ag:inv_obj,_bR:gap,_aQ:leaders,_dh:b,_cA:c*20,"taiwan":tw_obj,_aW:signals,_A:phase,_K:int(round(min(max(d,0),100))),_dj:win_yoy,_bN:gm_b,_bO:gm_med}
def _load_serenity_macro_context(root,today,config=None,tickers=None):
 py,t20,cx={},set(),{}
 if root is None:return py,t20,{}
 r,asof=Path(root),today.isoformat()
 if(p:=r/"data/cache/active_pool.json").is_file():
  t20=_try(lambda:{str(x.get("symbol")or"").upper()for x in(cp.safe_read_json(p)or{}).get("global_top20")or()if _2(x,dict)and x.get("symbol")},set())
 try:
  import global_universe as gu
  asy,fm={},{}
  if(idx:=r/gu.NONSEC_STORE_REL/"latest.json").is_file():
   pl=(cp.safe_read_json(idx)or{}).get("payload")or{};fm={str(k).upper():str(v)[:10]for k,v in(pl.get("fetched_at")or{}).items()};asy=dict(gu.merge_nonsec_shards(idx,pl,None).get("symbols")or{})
  if(conn:=gu.open_runtime_store(r))is not None:
   try:
    wn=[s for ind in(config or{}).get(_au,())for s in[*(ind.get("global_peers")or()),*(f"{t}.TW"for t in ind.get("tw_tickers")or()),*(f"{t}.TWO"for t in ind.get("tw_tickers")or())]]
    for s,ser in gu.pit_series(conn,asof,list(dict.fromkeys(wn))).items():asy[s]=gu._pit_merge(ser,asy.get(s),asof,fm.get(s))
   except Exception:pass
   finally:gu.close_safely(conn)
  for sym,ser in asy.items():
   u=str(sym).upper();rs=gu._pit_rows(ser,"quarterlyTotalRevenue",asof)
   if len(rs)>=5:
    ed,nv=rs[-1];pv=[v for d,v in rs[:-1]if abs((date.fromisoformat(ed)-date.fromisoformat(d)).days-365)<=45 and v>0]
    if pv and nv>0 and(today-date.fromisoformat(ed)).days<=220 and(yy:=cp.finite_float((nv/pv[-1]-1.)*100.))is not None:py[u]=round(yy,2)
   for ck,ma in(("quarterlyCapitalExpenditure",220),("annualCapitalExpenditure",550)):
    cr=gu._pit_rows(ser,ck,asof)
    if len(cr)<2:continue
    if ck.startswith("q")and len(cr)>=8 and(today-date.fromisoformat(cr[-1][0])).days<=ma and gu._quarter_gap_ok([d for d,_ in cr[-4:]])and gu._quarter_gap_ok([d for d,_ in cr[-8:-4]]):
     cn,cp0=abs(sum(v for _,v in cr[-4:])),abs(sum(v for _,v in cr[-8:-4]))
     if cp0>0 and(cy:=cp.finite_float((cn/cp0-1.)*100.))is not None and-90.<=cy<=1000.:cx[u]=round(cy,1);break
    ed,nv=cr[-1]
    if(today-date.fromisoformat(ed)).days<=ma and(pv:=next((v for d,v in reversed(cr[:-1])if 335<=(date.fromisoformat(ed)-date.fromisoformat(d)).days<=395 and abs(v)>0),None))is not None and(cy:=cp.finite_float((abs(nv)/abs(pv)-1.)*100.))is not None and-90.<=cy<=1000.:cx[u]=round(cy,1);break
 except Exception:pass
 if(pd:=_pit_dir(r))is not None and config and tickers:
  try:
   import bottleneck_top20_v3 as top,dynamic_pool as dp,global_universe as gu
   t2c={str(s).upper():int(c)for c,s in tickers.items()}
   for sym in sorted({str(t).upper()for ind in config.get(_au,())for t in ind.get("tickers")or()if str(t).upper()in t2c}):
    if(u:=gu.read(pd,t2c[sym]))is None:continue
    qs=top._quarter_series(dp._capex_pit(gu.pit_facts_for(u,asof,(*cp.CAPEX_TAGS,("us-gaap",_PC['s67'])))),cp.CAPEX_TAGS)[1]
    if(end:=max(qs,default=None))and 0<=(today-date.fromisoformat(end)).days<=220 and(bf:=top._near(qs,end,364)):
     cn,cp0=cp.ttm_daily(qs,end,bf["end"])
     if cn is not None and cp0 is not None and abs(cp0)>0 and(cy:=cp.finite_float((abs(cn)/abs(cp0)-1.)*100.))is not None and-90.<=cy<=1000.:cx[sym]=round(cy,1)
  except Exception:pass
 cbi={}
 for ind in(config or{}).get(_au,()):
  mm={str(t).upper()for t in ind.get("tickers")or()}|{str(s).upper()for s in ind.get("global_peers")or()}|{f"{str(tc).strip().upper()}.{sf}"for tc in ind.get("tw_tickers")or()for sf in("TW","TWO")}
  if len(vs:=[cx[s]for s in sorted(mm)if s in cx])>=2:cbi[ind[_G]]={"count":len(vs),"yoy_pct":round(statistics.median(vs),1),_PC['seo']:round(sum(v>0 for v in vs)/len(vs),2)}
 return py,t20,cbi
def _serenity_overlay(industry,frames,ciks,fml,gm_med,om_med,dil_med,peer_yoy=None,top20_set=None,supply_capex=None,rev_yoy=None,gm_breadth=None):
 oi=(frames or{}).get(f"{_bX}_now")or{};ov=[v for c in(ciks or())if(v:=cp.finite_float(((_fget(oi,int(c))if str(c).isdigit()else oi.get(c))or{}).get(_x)))is not None];pr=round(sum(v>0 for v in ov)/len(ov),4)if len(ov)>=3 else None
 gs=[str(s).upper()for s in industry.get("global_peers")or()];gv=[v for s in gs if peer_yoy and s in peer_yoy and(v:=cp.finite_float(peer_yoy[s]))is not None];gy=round(statistics.median(gv),2)if len(gv)>=2 else None
 am={str(s).upper()for s in industry.get("tickers")or()}|set(gs)|{x for tc in industry.get("tw_tickers")or()for s in(str(tc).strip().upper(),)for x in(s,f"{s}.TW",f"{s}.TWO")}
 th=sorted(am&{str(s).upper()for s in top20_set})if top20_set else[];gm,om=cp.finite_float(gm_med),cp.finite_float(om_med);dl=0.
 if om is not None:dl+=_capped(om,fml.get("om_expand_cap_pp",0.),fml.get(_PC['sf2'],0.))if om>0 else-min(-om*fml.get(_PC['sf2'],0.),fml.get(_PC['sfx'],0.))if om<-2. else 0.
 if gy is not None and gy>0:dl+=_capped(gy,fml.get(_PC['sep'],0.),fml.get(_PC['seq'],0.))
 if th:dl+=min(len(th)*fml.get(_PC['sf3'],0.),fml.get(_PC['ser'],0.))
 cr=[]
 if industry.get(_PC['se1']):dl-=fml.get(_PC['seg'],0.);cr.append(_RZ['we'])
 if pr is not None and pr<.5:dl-=fml.get(_PC['seh'],0.);cr.append(_RZ['ff'].format(int(round(pr*100))))
 if gm is not None and gm<=-5.:dl-=fml.get(_PC['sei'],0.);cr.append(_RZ['fg'].format(gm))
 if _2(supply_capex,dict)and(supply_capex.get("count")or 0)>=3 and(sy:=cp.finite_float(supply_capex.get("yoy_pct")))is not None and(ry:=cp.finite_float(rev_yoy))is not None and(gb:=cp.finite_float(gm_breadth))is not None and gb<.5:
  my,mg=float(fml.get(_PC['sf4'],30.)),float(fml.get(_PC['sf5'],25.))
  w_y=min(1.,max(0.,(sy-(my-10.))/10.));w_g=min(1.,max(0.,(sy-ry-(mg-10.))/10.));w_b=min(1.,max(0.,(.5-gb)/.15))
  if(pen:=round(float(fml.get(_PC['ses'],8.))*w_y*w_g*w_b,2))>0.:dl-=pen;cr.append(_PC['sej'])
 mt={k:v for k,v in(("profitable_ratio",pr),(_PC['sf6'],{"count":len(gv),"yoy_pct":gy}if gy is not None else None),(_PC['sf7'],th or None),(_PC['sf8'],"；".join(cr)if cr else None))if v is not None}
 return dl,mt


def _lead_xbrl_extras(f,m,rv,mn):
 o={}
 if f.get(_PC['sek'])and f.get(_PC['sel'])and(h:=_h(m,f[_PC['sek']],f[_PC['sel']]))[_Q]>=mn and h[_y]is not None:o["contract_liab_yoy"]=h[_y]
 if _2(rn:=f.get("rd_expense_now"),dict)and len(rds:=[vn/vr*100 for c in rv if _2(rn.get(c),dict)and(vn:=cp.finite_float(rn[c].get(_x)))is not None and vn>=0 and(vr:=cp.finite_float(rv[c][0]))is not None and vr>0])>=mn:o["rd_intensity_pct"]=round(statistics.median(rds),1)
 if all(f.get(k)for k in("inv_raw_now","inv_raw_prior","inv_fg_now","inv_fg_prior")):
  hr,hf=_h(m,f["inv_raw_now"],f["inv_raw_prior"]),_h(m,f["inv_fg_now"],f["inv_fg_prior"])
  if hr[_Q]>=mn and hf[_Q]>=mn and hr[_y]is not None and hf[_y]is not None:o["inv_raw_vs_fg_pp"]=round(hr[_y]-hf[_y],1)
 return o


def assess_industry(industry,*,ppi,members,frames,quarter,config,today,taiwan=None,peer_yoy=None,top20_set=None,supply_capex=None):ai,aj,a0,(y,q)=config[_ab],config[_df],config[_W],quarter;ah=frozenset(str(x).upper()for x in industry.get(_PC['sfo'])or config.get(_cZ)or());mw={int(m[_z]):.5 if str(m.get(_ap)or"").upper()in ah else 1. for m in members};ay,j=[int(m[_z])for m in members],int(ai[_aE]);i=[dict(series=s,**st)for s in industry["ppi"]if(st:=yoy_latest(ppi.get(s,[])))];aq,l=round(sum(r[_y]for r in i)/len(i),2)if i else None,{k:_h(ay,frames[f"{k}_now"],frames[f"{k}_prior"],mw if k==_F and len(set(mw.values()))>1 else None)for k in(_F,_ac,_ag)};[a.update({_y:None,_b3:None})for a in l.values()if a[_Q]<j];ap,az,ad,ar,e=l[_F][_y],l[_ac][_y],_month_end(date(y,q*3,1)).isoformat(),a0[_an][_Y],[];rv={c:(frames[_am][c][_x],frames[_bh][c][_x])for c in l[_F]["ciks"]if frames[_am][c][_x]>0};ab=lambda k,c:(a[_x],b[_x])if(a:=(frames.get(f"{k}_now")or{}).get(c))and(b:=(frames.get(f"{k}_prior")or{}).get(c))and b[_x]>0 else None;ac=lambda k,c:(av,bv)if(a:=(frames.get(f"{k}_now")or{}).get(c))and(b:=(frames.get(f"{k}_prior")or{}).get(c))and(av:=cp.finite_float(a.get(_x)))is not None and(bv:=cp.finite_float(b.get(_x)))is not None else None;ok=lambda xs:len(xs)>=j;a2=lambda xs:round(statistics.median(xs)*100,2)if ok(xs)else None;u,a5,af,bb,a7=[(c,n/p-1)for c,(n,p)in rv.items()],[rv[c][0]/rv[c][1]>v[0]/v[1]for c in rv if(v:=ab("revenue_prev",c))],[(c,g[0]/rv[c][0]-g[1]/rv[c][1])for c in rv if(g:=ac(_bP,c))and not cp.is_synthetic_full_gm(g[0],rv[c][0],bool((cn:=(frames.get(_bC)or{}).get(c))and cp.pos_float(cn.get(_x))))and not cp.is_synthetic_full_gm(g[1],rv[c][1],bool((be:=(frames.get(_bD)or{}).get(c))and cp.pos_float(be.get(_x))))],[o[0]/rv[c][0]-o[1]/rv[c][1]for c in rv if(o:=ac(_bX,c))],[_split_adj_ratio(d[0],d[1],split_factor=_fget(frames.get(_bm),c))for c in rv if(d:=ab(_a7,c))];bc=[g for _,g in af];au=_winsorized_mean([a8 for _,a8 in u])if ok(u)and len({mw.get(c,1.)for c,_ in u})<=1 else sum(mw.get(c,1.)*min(max(b,sorted(ys:=[yy for _,yy in u])[int(.2*len(ys))]),sorted(ys)[-1-int(.2*len(ys))])for c,b in u)/sum(mw.get(c,1.)for c,_ in u)if ok(u)else None;ao,ak,am,h,ae,z=round(au*100,2)if au is not None else None,round(sum(a5)/len(a5),4)if ok(a5)else None,round(sum(mw.get(c,1.)for c,g in af if g>0)/sum(mw.get(c,1.)for c,_ in af),4)if ok(af)else None,a2(bc),a2(bb),a2(a7);ag,aa=am is not None and am>=.5 and h>0,(ap or 0)>0 and h is not None and h<-1. and am<.5 and(ae is None or ae<=0.);e.append({_J:f"{industry['industry_id']}:PRICE",_E:_a0,_D:max(r[_D]for r in i),_L:pd,_H:aq,_Z:_P,_B:a0[_P][_dc].format(series=i[0][_ao])})if(pd:=_dir(aq,ai[_bZ],ai[_PC['sfp']]))and i else None;e.append({_J:f"{industry['industry_id']}:BACKLOG",_E:_aJ,_D:ad,_L:bd,_H:az,_Z:_b0,_B:ar.format(concept=config[_af][_ac][0],period=f"CY{y}Q{q}I")})if(bd:=_dir(az,ai[_cs],ai[_co]))else None;at,tw=round(_h(gs,frames[f"{_ag}_now"],frames[f"{_ag}_prior"],mw)[_b3]-_h(gs,frames[_am],frames[_bh],mw)[_b3],2)if ok(gs:=[c for c in rv if ab(_ag,c)])else None,{_as:list(industry.get("tw_industry",[])),_aj:0,_y:None,_U:None};al=[c for c in industry.get("tw_tickers",())if c in((taiwan or{}).get(_bA)or{})];aw=len(al)>=j;tw.update({_as:al,"tickers":al})if aw else None;(a4:=[m[c]for m in[taiwan[_bA]if aw else taiwan[_as]]for c in tw[_as]if c in m],[(a9:=bj,a6:=bi,tw.__setitem__(_aj,bh),tw.__setitem__(_U,bg))for bj,bi,bh,bg in[(sum(b[_M]for b in a4),sum(b[_R]for b in a4),sum(b[_aj]for b in a4),taiwan[_U].strftime("%Y-%m"))]],(tw.__setitem__(_y,round((a9/a6-1)*100,2)),e.append({_J:f"{industry['industry_id']}:TW_REVENUE",_E:_a1,_D:_month_end(taiwan[_U]).isoformat(),_L:_dir(tw[_y],ai[_PC['sgb']],ai[_PC['sgc']]),_H:tw[_y],_Z:_aH,_B:a0[_aH][_bL][0]}))if tw[_aj]>=j and a6>0 else None)if taiwan and taiwan.get(_U)and tw[_as]else None;e.append({_J:f"{industry['industry_id']}:INVENTORY",_E:_aZ,_D:ad,_H:at,_Z:_db,_B:ar.format(concept=config[_af][_ag][0],period=f"CY{y}Q{q}I")})if at is not None and at>=ai[_cN]else None;e.extend([{_J:f"{industry['industry_id']}:MARGIN",_E:_bo,_D:ad,_L:"UP",_H:h,_Z:_b0,_B:ar.format(concept="GrossProfit",period=f"CY{y}Q{q}")}]if ag else[]);a1=assess_phase(e,today,scope=_av);s_delta,s_meta=_serenity_overlay(industry,frames,l[_F]["ciks"],aj,h,ae,z,peer_yoy,top20_set,supply_capex=supply_capex,rev_yoy=l[_F].get(_b3,l[_F].get(_y)),gm_breadth=am);s_meta.update(_lead_xbrl_extras(frames,ay,rv,j));rev_a=l[_F].get(_b3,l[_F].get(_y));rev_eff=rev_a if ao is None or rev_a is None else min(rev_a,ao);s_tb=round(len(s_meta.get(_PC['sf7'])or())*8.+min(max(az or 0.,0.),100.)*.15+6.*math.log1p(max((rev_eff or 0.)-60.,0.)/60.)+max(ae or 0.,0.)*.5-max((z or 0.)-5.,0.)*1.,4);a3=(_capped(h,aj["gm_expand_cap_pp"],aj[_cM])if ag else 0)+(ak or 0)*aj[_PC['sfy']]-(min(-h*aj[_cM],aj[_PC['sfz']])if aa else 0)-(min(z*aj[_cF],aj[_cE])if(z or 0)>5 else 0)+s_delta;ba=sorted(l[_F]["ciks"],key=lambda c:frames[_am][c][_x],reverse=True)[:5];return{**_f(cid=industry[_G],name_zh=industry[_bV],name_en=industry["name_en"],sics=industry[_N],ppi_series=industry["ppi"],member_count=len(ay),q_lbl=f"{y} Q{q}",q_end=ad,pyoy=aq,prows=i,rev_obj={f:l[_F][f]for f in(_Q,_M,_R,_y,_b3)if f in l[_F]},bl_obj={f:l[_ac][f]for f in(_Q,_M,_R,_y)},inv_obj={f:l[_ag][f]for f in(_Q,_M,_R,_y)},gap=at,leaders=[{_z:c,_V:frames[_am][c][_V],_F:frames[_am][c][_x]}for c in ba],tw_obj=tw,signals=e,phase=a1,win_yoy=ao,gm_b=am,gm_med=h,fml=aj,fifth_yoy=tw[_y],extra_pts=a3),_bw:industry.get(_bw),_cj:ak,"om_change_pp":ae,_bH:z,_bY:aa,_PC['se2']:s_tb,**({"supply_capex":supply_capex}if supply_capex else{}),**s_meta}
def _alt_bottleneck(row,pr,bl,tw,gm,gb):
 sc=row.get("supply_capex");ps=[]
 if _2(sc,dict)and(sc.get("count")or 0)>=2 and(sy:=cp.finite_float(sc.get("yoy_pct")))is not None:ps.append(f"供給端資本支出年增 {sy:+.1f}%（擴產占比 {int(round(float(sc.get(_PC['seo'])or 0)*100))}%，{int(sc['count'])} 家）")
 if pr.get(_y)is not None:ps.append(f"BLS 生產者物價年增 {_fmt_pct(pr[_y])}")
 if gm is not None:ps.append(f"成分股毛利率變動 {gm:+.1f} 個百分點"+(f"（擴張占比 {gb*100:.0f}%）"if gb is not None else""))
 if _2(tw,dict)and tw.get(_y)is not None:ps.append(f"台股供應鏈月營收年增 {_fmt_pct(tw[_y])}")
 return f"{'；'.join(ps)}（短交期採購，RPO 申報 {bl['matched']} 家）"if ps else _RZ['fo'].format(bl['matched'])
def _alt_supply(row,bl):
 sc=row.get("supply_capex");ps=[]
 if _2(sc,dict)and(sc.get("count")or 0)>=2 and(sy:=cp.finite_float(sc.get("yoy_pct")))is not None:ps.append(f"供給端資本支出年增 {sy:+.1f}%（擴產占比 {int(round(float(sc.get(_PC['seo'])or 0)*100))}%，{int(sc['count'])} 家）")
 if bl.get(_y)is not None and bl.get(_Q,0)>=2:ps.append(f"{bl['matched']} 家 RPO 年增 {_fmt_pct(bl[_y])}")
 return f"輕資產／服務模式無實體存貨，供給端以資本與履約能力衡量：{'；'.join(ps)}"if ps else _RZ['wq']
_v=lambda row,config:([(pr:=p,a:=o,bl:=n,i:=m,ph:=k,th:=j)for p,o,n,m,k,j in[(row["price"],row[_F],row[_ac],row[_ag],row[_A],config[_ab])]],pt:=_RZ['fk'].format(_fmt_pct(pr['yoy_pct']),', '.join(r['series']for r in pr['series']),sorted({r['month']for r in pr['series']})[-1]) if pr[_y]is not None and pr.get(_ao)else _RZ['f16'].format(_fmt_pct(pr['yoy_pct'])) if pr[_y]is not None else _RZ['w17'],rt:=_RZ['fl'].format(a['matched'],_fmt_pct(a['yoy_pct']),_money(a['prior']),_money(a['now']),row['quarter']) if a[_y]is not None and a[_Q]>=2 else _RZ['fm'].format(a['matched']),tw:=row.get("taiwan")or{},(gm:=row.get(_bO),gb:=row.get(_bN,row.get(_cL)),e:=row.get(_bH)),bt:=_RZ['fn'].format(bl['matched'],_fmt_pct(bl['yoy_pct']),_money(bl['prior']),_money(bl['now']),row['quarter']) if bl[_y]is not None and bl[_Q]>=2 else _alt_bottleneck(row,pr,bl,tw,gm,gb),c:=(_RZ['f18'].format('純度供應鏈'if tw.get('tickers')else'同業','、'.join(tw['categories']),tw['count'],tw['month'],_fmt_pct(tw['yoy_pct'])) if tw.get(_U)else _RZ['f19'].format(tw['count'],_fmt_pct(tw['yoy_pct'])))if tw.get(_y)is not None else"",b:=row[_bR],g:=_RZ['fp'].format(_fmt_pct(i['yoy_pct']),'高'if b>0 else'低',abs(b)) if b is not None else _alt_supply(row,bl),(nr:=ph.get(_aR)or _RZ['w1a'],d:="、".join(dict.fromkeys(FAMILY_ZH.get(f,_0)for f in ph[_a5]))or"無",h:="、".join(dict.fromkeys(FAMILY_ZH.get(f,_0)for f in ph[_be]))or"無"),mt:=(_RZ['f1p'].format(gm)+(_RZ['f1u'].format(gb*100) if gb is not None else"")+(_RZ['w1q'] if row.get(_bY)else"")if gm is not None else"")+(_RZ['f1b'].format(e) if e is not None else""),gp_obj:=row.get(_PC['sf6']),gp_t:=_RZ['fr'].format(gp_obj['count'],_fmt_pct(gp_obj['yoy_pct'])) if isinstance(gp_obj,dict)and gp_obj.get("yoy_pct")is not None else"",{_bE:f"{pt}；{rt}；{bt}"+(f"；{c}"if c else"")+(f"；{gp_t}"if gp_t else"")+(f"；{mt.lstrip('；')}"if mt else"")+"。","outlook":_RZ['fi'].format(PHASE_ZH.get(ph['phase'],ph['phase']),d,h,nr),_a6:[rt]+([c]if c else[])+([gp_t]if gp_t else[]),_b1:g,_a4:bt,_aS:pt+(f"；{mt.lstrip('；')}"if mt else""),_b4:(f"純度成分股 {'、'.join(row['pure_play'])}"if row.get("pure_play")else _RZ['f1l'].format('、'.join(row['sic'])))+f" {row['member_count']} 家"+(_RZ['f1d'].format(row[_PC['sg5']]) if row[_dh]is not None and row['member_count']>5 else""),_aQ:[l[_V]for l in row[_aQ]if l[_V]]or[_RZ['w1e']],_bS:[_RZ['fs'].format(th[_PC['sfp']]),_RZ['ft'].format(th[_PC['sg0']]),_RZ['fu'].format(th[_PC['sg1']]),_RZ['wv'],_RZ['ww']],"next_review":nr,_bi:([f"Serenity 警訊：{row[_PC['sf8']]}"]if row.get(_PC['sf8'])else[])+([f"緩解訊號：{g}"]if b is not None and b>=th[_PC['sg1']]else[])+([f"{_PC['sgg'] if row.get('pass_through')else _PC['sgh']}：{mt.lstrip('；')}"]if row.get(_bY)or(e or 0)>5 else[])+([f"價格轉弱：{pt}"]if(pr[_y]or 0)<0 else[])or[_RZ['w1f']]})[-1];to_macro_card=lambda row,rank,config:([(tx:=g,a:=f,y:=e,q:=d)for g,f,(e,d)in[(_v(row,config),row[_F],row[_ad].split(" Q"))]],b:={"rate_pct":a[_y],"units":"% YoY",_bd:row[_ad],_ae:"actual","publisher":config[_W][_an]["publisher"],"date":row[_c4],"source_id":_PC['sfq'],"url":config[_W][_an][_Y].format(concept=config[_af][_F][0],period=f"CY{y}Q{q}"),"raw_passage":f"Summed quarterly revenue of {a['matched']} SIC {'/'.join(row['sic'])} issuers: {a['prior']:.0f} -> {a['now']:.0f} USD"}if a[_y]is not None and a[_Q]>=config[_ab][_aE]else None,c:={k:row[k]for k in(_bK,_cG,_aY,"breadth",_dg,_cJ,_N)if k in row and row.get(_bK)},{"rank":rank,_G:row[_G],_bQ:f"{row['name_zh']} ({row['name_en']})",_bE:tx[_bE],"outlook_12_36m":tx["outlook"],"growth":b,"demand_drivers":tx[_a6],_PC['set']:tx[_a4],_aS:tx[_aS],_PC['seu']:tx[_b4],_PC['sev']:tx[_aQ],"catalysts":{"m6":_RZ['fx'].format(tx['next_review']),"y1":_RZ['wy'],"y2":_dm},"risks_lifecycle":"；".join(tx[_bi]),"opportunity_score":row[_K],"data_strength":row[_K],"confidence":{"data_completeness":row[_cA],_PC['sf9']:100 if len(row[_A][_a5])>1 else 50,_PC['sfa']:"OFFICIAL_DATA_COMPUTED"},_A:row[_A][_A],**{k:row[k]for k in(_bw,_bO,_bN,_cj,_bH,_dj)if row.get(k)is not None},**c})[-1];to_deep_analysis=lambda row,config:([(tx:=g,y:=f,q:=e,c:=d)for g,(f,e),d in[(_v(row,config),row[_ad].split(" Q"),config[_W][_an][_Y])]],b:=[{_aG:f"BLS PPI {r['series']}","url":config[_W][_P][_dc].format(series=r[_ao]),_bd:r[_U],"passage":f"{r['prior']} -> {r['latest']} ({r['yoy_pct']:+.2f}% YoY)"}for r in row["price"][_ao]]+[{_aG:f"SEC XBRL frames {config['concepts'][a][0]}","url":c.format(concept=config[_af][a][0],period=f"CY{y}Q{q}{''if a=='revenue'else'I'}"),_bd:row[_ad],"passage":f"{row[a]['matched']} matched issuers"}for a in(_F,_ac,_ag)],{_G:row[_G],_bQ:f"{row['name_zh']} ({row['name_en']})",_a6:"；".join(tx[_a6]),_b1:tx[_b1],_a4:tx[_a4],_aS:tx[_aS],"capex":(_RZ['fz'].format(sc['count'],sc['yoy_pct'],int(round(sc[_PC['seo']]*100))) if _2(sc:=row.get("supply_capex"),dict)and sc.get("count",0)>=2 else _RZ['w10']),"competition":tx[_b4],"beneficiaries":tx[_aQ],"catalysts":{"m6":f"訊號有效至 {tx['next_review']}","y1":_RZ['w12'],"y2":_dm},_bi:tx[_bi],_bS:tx[_bS],"source_references":b})[-1]
_has_cost=lambda frames,key,cik:bool((a:=_fget(frames.get(key)or{},cik))and cp.pos_float(a.get(_x))is not None)
_pending=lambda day:cp.try_call(lambda:set((bt:=__import__("bottleneck_top20_v3")).pending_targets(bt.load_actions(today=cp.parse_iso_day(str(day)[:10])or date.today()))),set(),(OSError,ValueError,KeyError,TypeError))
def rank_companies(rows,frames,config,today,tickers,quarter_end,ne=None):
 atc=frames[_by]if _by in frames else(cp.safe_read_json(ROOT/"data/cache/active_pool.json")or{}).get(_by)or{};c,ab,ah,m=config[_bB],config[_ab],config[_W][_an][_Y],{};l=lambda key,cik:bool((a:=_fget(frames.get(key)or{},cik))and cp.pos_float(a.get(_x))is not None);pt=_pending(today)
 for n in rows:
  if n[_A][_A]not in ADMITTED_PHASES or n[_K]<int(ab[_cW]):continue
  v=[s for s in n[_aW]if s[_E]in(_a0,_a1)];ak=ah.format(concept=config[_af][_F][0],period=f"CY{n['quarter'].replace(' Q','Q')}")
  for f in n.get(_bb,[]):
   p,e,g=frames[_am].get(f),frames[_bh].get(f),tickers.get(f)
   if not(p and e and 0<e[_x]<math.inf and g and math.inf>p[_x]>=c["min_quarter_revenue_usd"])or str(g).upper()in pt:continue
   w=round((p[_x]/e[_x]-1.)*1e2,2);q=lambda k:(av,bv)if(a:=_fget(frames.get(f"{k}_now")or{},f))and(b:=_fget(frames.get(f"{k}_prior")or{},f))and(av:=cp.finite_float(a.get(_x)))is not None and(bv:=cp.finite_float(b.get(_x)))is not None else(None,None);rn,rp=q(_ac);i=round((rn/rp-1.)*1e2,2)if rn is not None and rp is not None and rp>0 else None;gn,gp=q(_bP);aa=gn is not None and cp.is_synthetic_full_gm(gn,p[_x],l(_bC,f))or gp is not None and cp.is_synthetic_full_gm(gp,e[_x],l(_bD,f));u=round((gn/p[_x]-gp/e[_x])*1e2,2)if gn is not None and gp is not None and not aa else None;on,op=q(_bX);ad=round((on/p[_x]-op/e[_x])*1e2,2)if on is not None and op is not None else None;sn,sp=q(_a7);sf=_fget(frames.get(_bm),f);z=round(_split_adj_ratio(sn,sp,split_factor=sf)*1e2,2)if sn is not None and sp is not None and sn>0 and sp>0 else None;af,y=q(_ag);ae=(af/y-1.)*1e2 if af is not None and y is not None and y>0 else None;t=round(ae-w,2)if ae is not None else None;ac=[dict(s,signal_id=f"{g}:{s['signal_id']}")for s in v];dz=z
   for ai,al,ag,aj,d,an in(i is not None,"RPO",_aJ,i,_dir(i,ab[_cs],ab[_co]),_bk),(u is not None,"MARGIN",_bo,u,_dir(u,1.,-1.),_bk),(dz is not None and dz>0,_aK,_aK,dz,None,_bk),(g in atc,"ATM",_aI,atc.get(g),None,_bk),(t is not None and t>=ab[_cN],"INVENTORY",_aZ,t,None,"sec_issuer_inventory"):
    if ai:ac.append({_J:f"{g}:{al}",_E:ag,_D:quarter_end,_H:aj,**({_L:d}if d is not None else{}),_Z:an,_B:ak})
   ph=assess_phase(ac,today,scope=_aC);am=_capped(w,c[_c8],c[_c5])+_capped(i,c[_ct],c[_cq])+_capped(u,c[_cS],c[_cT])+_capped(ad,c[_cS],c[_cT])-min(max(z or 0,0)*c[_cF],c[_cE])-min(max(t or 0,0),c[_cO]);o={_ap:g,_z:f"{f:010d}",_V:p.get(_V,""),_G:n[_G],_bQ:n[_bV],"industry_phase":n[_A][_A],_ad:n[_ad],_F:p[_x],"revenue_yoy_pct":w,"rpo_yoy_pct":i,"gross_margin_change_pp":u,"operating_margin_change_pp":ad,"dilution_yoy_pct":z,_bR:t,_A:ph[_A],"phase_reasons":ph["reasons"],_bJ:ph[_bJ],_aR:ph[_aR],_ah:ph[_ah],_K:int(round(min(max(am,0),100)))}
   if f not in m or(-o[_K],o[_ah])<(-m[f][_K],m[f][_ah]):m[f]=o
 x=sorted((r for r in m.values()if r[_A]in c["eligible_phases"]and r[_K]>=c["min_company_strength"]),key=lambda r:(r[_A]not in c["confirmed_phases"],-r[_K],r[_ap]));h,j=[],{}
 for o in x:
  if j.get(o[_G],0)<int(c["max_per_industry"]):
   j[o[_G]]=j.get(o[_G],0)+1;o["rank"]=len(h)+1;h.append(o)
   if len(h)==int(c["size"]):break
 if ne is not None:ne.update({r[_ap]:r[_A]for r in m.values()if r[_A]in(_T,_aB)})
 return h
def phase_knowledge_withheld(rows):
 if not rows:return None
 a,c={},False
 for f in rows:
  d=f.get(_G)if _2(f,Mapping)else None;wh=(f.get(_A)or{}).get(_dk)if _2(f,Mapping)and _2(f.get(_A),Mapping)else None
  if not _2(d,str)or not d or d!=d.strip()or not _2(wh,list)or any(not _2(x,str)or not x.strip()for x in wh):c=True
  else:a.setdefault(d,set()).update(wh)
 g,e=sum(bool(b)for b in a.values()),sum(len(b)for b in a.values())
 if g>9007199254740991 or e>9007199254740991:return None
 return(None if c else{_ck:0,_aW:0})if e==0 else{_ck:g,_aW:e}
_winsorized_mean,_fget,_is_broken_issuer=lambda vals,frac=.2:(lambda s:(lambda n,k:sum([s[k]]*k+s[k:n-k]+[s[n-1-k]]*k if k>0 and 2*k<n else s)/n)(len(s),int(frac*len(s))))(sorted(vals)),lambda fmap,cik:fmap.get(cik)or fmap.get(str(cik))or fmap.get(f"{cik:010d}")if _2(fmap,Mapping)else None,lambda cik,row,frames:(lambda sn,sp:row.get(_bz)is True or str(row.get(_A)or"").upper()==_T or row.get("eligible")is False or bool(sn and sp and(sp.get(_x)or 0)>0 and(sn.get(_x)or 0)>0 and _split_adj_ratio(sn[_x],sp[_x],split_factor=_fget(frames.get(_bm),cik))>=.2))(_fget(frames.get(_cB),cik),_fget(frames.get(_cC),cik));_n=lambda sic_map:(lambda by_sic:([[by_sic.setdefault(s4,set()).add(int(m[_z]if _2(m,Mapping)else m))for m in v]if _2(v,(list,tuple,set,frozenset))and re.fullmatch(_aO,s4:=str(k).strip().zfill(4)if str(k).strip().isdigit()else"")else by_sic.setdefault(s4,set()).add(int(k))if not _2(v,(list,tuple,set,frozenset))and re.fullmatch(_aO,s4:=str((v.get(_N)if _2(v,Mapping)else v)or"").strip().zfill(4)if str((v.get(_N)if _2(v,Mapping)else v)or"").strip().isdigit()else"")else None for k,v in(sic_map or{}).items()],{s:sorted(a)for s,a in by_sic.items()})[1])({});_s=lambda global_peers,min_rev:(lambda out:([out.setdefault(s4,[]).append(pm)for s4,p in([(str(s).strip().zfill(4),p)for s,ps in global_peers.items()for p in ps or()]if _2(global_peers,Mapping)else[(str(p.get(_N)or p.get("s")or"").strip().zfill(4),p)for p in global_peers or()if _2(p,Mapping)])if re.fullmatch(_aO,s4)and not((pm:=p if _2(p,Mapping)else{_C:str(p)}).get(_bz)is True or str(pm.get(_A)or"").upper()==_T or(qr:=cp.finite_float(pm.get(_aT)))is not None and qr<min_rev)],out)[1])({});_o=lambda sic,frames,cfg:(a:=b.get(sic)if _2(b:=frames.get(_P)or frames.get("ppi")or cfg.get(_P)or{},Mapping)else None,round(float(a),2)if _2(a,(int,float))and not _2(a,bool)else cp.finite_float(a.get(_y))if _2(a,Mapping)else st[_y]if _2(a,(list,tuple))and a and(st:=yoy_latest(a))else None)[-1]
def _is_broad_sic(sic,em):
 s=str(sic).zfill(4);a={str(x).zfill(4)for x in em.get(_PC['sfb'])or()}
 if s in a:return True
 try:n=int(s)
 except ValueError:return False
 return any(len(rg)==2 and int(rg[0])<=n<=int(rg[1])for rg in em.get(_PC['sfr'])or())
config_sha256=lambda cfg:cp.sha256_hex(json.dumps(cfg,sort_keys=True,ensure_ascii=False,separators=(",",":")).encode()+Path(__file__).read_bytes())
def discover_emerging_clusters(frames,sic_map,global_peers=None,prior_state=None,config=None,today=None,tickers=None):
 if(au:=config or load_config(),em:=au.get(_cI)or{_cY:25000000,_bU:8,_bc:6,_c1:150000000,_c0:8,_cX:.625,_cV:.5,"kappa_0":10,"min_z":2.2,_cU:5},(z:=frames.get(_am)or{},ax:=frames.get(_bh)or{}),[(bb:=cy,ba:=cx)for cy,cx in[(frames.get(_c6),frames.get(_c7))]],not z or not ax or not sic_map or not bb or not ba)[-1]:return[]
 if([(ay:=cb,i:=ca,at:=b9,ae:=b8,ck:=cn)for cb,ca,b9,b8,cn in[(float(em[_cY]),float(em["kappa_0"]),float(em["min_z"]),float(em.get("grace_z",1.6)),frozenset(str(x).upper()for x in au.get(_cZ)or()))]],(an:={str(s).zfill(4)for cu in au.get(_au)or()for s in cu.get(_N)or()},bw:=_n(sic_map),a3:=_s(global_peers,ay)),[(ah:=cb,aa:=ca,aw:=b9,u:=b8)for cb,ca,b9,b8 in[({},{},[],[])]],af:=lambda m_now,m_pri,cik:(rv/pv-1.,rv,pv,str(rn.get(_V)or""))if(rn:=_fget(m_now,cik))and(rp:=_fget(m_pri,cik))and(rv:=cp.finite_float(rn.get(_x)))is not None and rv>=ay and(pv:=cp.pos_float(rp.get(_x)))is not None and not _is_broken_issuer(cik,rn,frames)else None,[(l:=c0,al:=cz,(((qm:=[],ap:=[]),[(bj:=af(bb,ba,b6),(qm.append({_z:b6,_V:a7[3],_aw:a7[1],_bg:a7[2],"rev_delta":a7[1]-a7[2],_aq:a7[0],_b6:bj[0]if bj else None}),aw.append(a7[0]))if(a7:=af(z,ax,b6))else None,(ap.append(bj[0]),u.append(bj[0]))if bj else None)for b6 in al],ah.__setitem__(l,qm)if qm else None,aa.__setitem__(l,ap)if ap else None)if not(6000<=int(l)<=6799 or 9900<=int(l)<=9999)else None,None)[-1])[-1]for c0,cz in bw.items()],not aw or not u)[-1]:return[]
 for l,d in([(a5:=bs,ar:=br)for bs,br in[(statistics.median(aw),statistics.median(u))]],(b2:=max(1.4826*statistics.median(abs(y-a5)for y in aw),.05),bt:=max(1.4826*statistics.median(abs(y-ar)for y in u),.05)),ab:={str(k):v for k,v in prior_state.items()}if _2(prior_state,Mapping)else{str(k):{}for k in prior_state}if _2(prior_state,(list,tuple,set,frozenset))else{},bz:=[str(r.get(_ak))for r in z.values()if _2(r,Mapping)and cp.parse_iso_day(r.get(_ak))],o:=date.fromisoformat(max(bz))if bz else _month_end(today or date.today()),(bi:=o.isoformat(),bh:=f"{o.year} Q{(o.month-1)//3+1}"),[(bu:=bs,cv:=br,b1:=cm,ch:=cl)for bs,br,cm,cl in[(au[_ab],au[_df],au[_W],[])]],by:=b1[_an][_Y],sorted(ah.items()))[-1]:((e:=len(d),aq:=a3.get(l,[])),(am:=e>=int(em[_bU]),bd:=int(em[_bc])<=e<int(em[_bU])and statistics.median(m[_aw]for m in d)>=float(em[_c1])and e+len(aq)>=int(em[_c0])),mw:={m[_z]:.5 if str(_fget(tickers,m[_z])or"").upper()in ck else 1. for m in d},w:=mw.get if(co:=len(set(mw.values()))>1)else lambda c:1.,(bv:=[(m[_z],gn[_x]/m[_aw]-gp[_x]/m[_bg])for m in d if(gn:=_fget(frames.get("gross_profit_now"),m[_z]))and(gp:=_fget(frames.get(_PC['s6q']),m[_z]))and None not in(cp.finite_float(gn.get(_x)),cp.finite_float(gp.get(_x)))and not any(cp.is_synthetic_full_gm(x[_x],r,_has_cost(frames,k,m[_z]))for x,r,k in((gn,m[_aw],_bC),(gp,m[_bg],_bD)))],[(bc:=cd,bo:=cc)for cd,cc in[(sum(w(c)for c,g in bv if g>0)/sum(w(c)for c,_ in bv),_winsorized_mean([g for _,g in bv],.2))if len(bv)>=min(e,int(em[_bc]))else(None,None)]],((b0:=(lambda ys,k:sum(w(m[_z])*min(max(m[_aq],ys[k]),ys[-1-k])for m in d)/sum(w(m[_z])for m in d))(sorted(m[_aq]for m in d),int(.2*e))if co else _winsorized_mean([m[_aq]for m in d],.2),ce:=_winsorized_mean(ap,.2)),(bx:=e/(e+i)*b0+i/(e+i)*a5,b4:=len(ap)/(len(ap)+i)*ce+i/(len(ap)+i)*ar),(bf:=(bx-a5)/(b2/math.sqrt(e)),a8:=(b4-ar)/(bt/math.sqrt(len(ap))),b7:=f"emerging_sic_{l}"),a4:=ab.get(b7,ab.get(l)),bk:=int(a4.get(_a9,0))if _2(a4,Mapping)else 0,(a0:=0 if bf>=at else 1,[(al:=cd,j:=cc)for cd,cc in[([m[_z]for m in d],[_bl])]],t:=_h(al,frames.get(_cp)or{},frames.get(_cr)or{}),a1:=sum(1 for c in al if(bn:=_fget(frames.get(_cp),c))and(bp:=_fget(frames.get(_cr),c))and bp.get(_x,0)>0 and bn[_x]/bp[_x]-1.>=.15),ai:=_o(l,frames,au),n:=[y for p in aq if(y:=cp.finite_float(p.get(_ax)if p.get(_ax)is not None else p[_y]/1e2 if p.get(_y)is not None else None))is not None],ac:=sum(1 for y in n if y>=.2),j.extend(f for a,f in((a1>=3 and t[_Q]>=int(bu[_aE]),_da),(ai is not None and ai>=float(bu[_bZ]),_P),(ac>=3,_b2))if a),az:=_h(al,frames.get(_cP)or{},frames.get(_cQ)or{}),aj:=[(b5[_x]/bm[_x]-1.-m[_aq])*1e2 for m in d if(b5:=_fget(frames.get(_cP),m[_z]))and(bm:=_fget(frames.get(_cQ),m[_z]))and bm.get(_x,0)>0],ad:=round(statistics.median(aj),2)if len(aj)>=3 else None,q:=_ar if len({"sec_xbrl"if f.startswith("sec_xbrl")else f for f in j})>=2 and(ad is None or ad<10.)else _aL,(a9:=sum(m[_aw]for m in d),ao:=sum(m[_bg]for m in d)),ag:=round((a9/ao-1.)*100,2)if ao>0 else round(b0*100,2),(av:=t[_y]if t[_Q]>=int(bu[_aE])else None,h:=round(statistics.median(n)*100,2)if len(n)>=3 else None),cf:=sorted(d,key=lambda m:m[_aw],reverse=True)[:5],bl:=f"CY{bh.replace(' Q','Q')}",cg:=[{_J:f"{b7}:{cs}",_E:ci,_D:bi,_L:"UP",_H:cq,_Z:cw,_B:cr}for cj,cs,ci,cq,cw,cr in((True,"REVENUE",_a1,ag,_bl,by.format(concept=au[_af][_F][0],period=bl)),(ai is not None and ai>=float(bu[_bZ]),_a0,_a0,ai,_P,b1[_P][_Y]),(a1>=3 and av is not None,_aJ,_aJ,av,_bl,by.format(concept=au[_af][_ac][0],period=f"{bl}I")),(ac>=3 and h is not None,"GLOBAL_PEERS",_a1,h,_b2,b1[_aH][_bL][0]))if cj],(a2:=round(b0*100,2),ak:=None if bc is None else round(bc,4),a6:=None if bo is None else round(bo*100,2)),ct:=_f(cid=b7,name_zh=f"{(em.get('sic_names_zh')or{}).get(l,_PC['sgk'])}（SIC {l}）",name_en=f"Emerging Bottleneck Cluster (SIC {l})",sics=[l],ppi_series=[],member_count=e,q_lbl=bh,q_end=bi,pyoy=ai,prows=[],rev_obj={_Q:e,_M:a9,_R:ao,_y:ag,**({_b3:round((sum(w(m[_z])*m[_aw]for m in d)/sum(w(m[_z])*m[_bg]for m in d)-1.)*100,2)}if co else{})},bl_obj={**{k:t[k]for k in(_Q,_M,_R)},_y:av},inv_obj={**{k:az[k]for k in(_Q,_M,_R)},_y:az[_y]},gap=ad,leaders=[{_z:m[_z],_V:m[_V],_F:m[_aw]}for m in cf],tw_obj={_as:[],_aj:len(aq),_y:h,_U:None},signals=cg,phase={_A:q,_ah:2 if q==_ar else 4,_a5:sorted(j),_be:[],_aR:(o+timedelta(days=135)).isoformat(),_dk:[]},win_yoy=a2,gm_b=ak,gm_med=a6,fml=cv,fifth_yoy=h),ch.append({**ct,_bb:al,_bK:True,_cG:"SEC_BROAD"if am else"OLIGOPOLY_GLOBAL",_aY:round(bf,4),"z_score_prev":round(a8,4),"shrunk_yoy_pct":round(bx*100,2),"breadth":round(bq,4),_cL:ak,_dg:round(be,4),_cJ:sorted(j),"global_peer_count":len(aq),_a9:a0}))if not not(bf>=at and a8>=at or a4 is not None and(bk<1 and bf>=ae and a8>=ae or bf>=at and a8>=ae))else None)if not(bc is not None and(bc<float(em.get("min_gm_breadth",.5))or bo<=0))else None)if not(not(am or bd)or(bq:=sum(1 for m in d if m[_aq]>0 and m[_b6]is not None and m[_aq]>m[_b6])/e)<float(em[_cX])or(bg:=sum(b3:=[w(m[_z])*max(0.,m["rev_delta"])for m in d]))<=0 or(be:=max(b3)/bg)>min(float(em[_cV]),.5)or len(ap:=aa.get(l,[]))<min(e,int(em[_bc])))else None)if not(l in an or _is_broad_sic(l,em))else None
 return sorted(ch,key=lambda r:(r[_A][_A]!=_ar,-r[_aY],-r[_K],r[_N][0]))[:int(em[_cU])]
def _d(root,as_of):
 g={};e=cp.safe_read_json(Path(root)/_X/_ai/"active_pool.json")or{}
 if not _2(e,Mapping):return g
 if(a:={str(m[_C]).upper():{_C:str(m[_C]).upper(),_N:f,_A:m.get(_A),_bz:str(m.get(_A)or"").upper()==_T,_ax:cp.finite_float(m.get(_aq)),_aT:cp.finite_float(m.get(_aT))}for k in(_bT,"global_top20",_PC['s2g'])for m in e.get(k)or()if _2(m,Mapping)and m.get(_C)and"."in str(m[_C]).upper()and re.fullmatch(_aO,f:=str(m.get(_N)or"").strip().zfill(4))},a)[-1]:
  import global_universe as gps
  if(c:=gps.open_runtime_store(Path(root)))is not None:
   try:[(a[d].__setitem__(_ax,b[_ax])if a[d][_ax]is None and b.get(_ax)is not None else None,a[d].__setitem__(_aT,i/4.*fx)if a[d][_aT]is None and(i:=cp.pos_float(b.get("revenue_ttm")))is not None and(fx:=gps.spot_fx_usd(c,b.get("currency"),as_of.isoformat())[0])is not None else None)for d,j in gps.pit_series(c,as_of.isoformat(),list(a)).items()for b in(gps._feature(j),)]
   except Exception:pass
   finally:gps.close_safely(c)
 [g.setdefault(h[_N],[]).append(h)for h in a.values()];return g
_e=lambda path:(lambda doc:{str(r[_G]):{_a9:int(r.get(_a9)or 0),_aY:cp.finite_float(r.get(_aY))}for r in(doc.get(_cH)if _2(doc,Mapping)else())or()if _2(r,Mapping)and r.get(_G)})(cp.safe_read_json(path)or{})
def build_rotation(config,*,fetch_sec,post_bls,today,member_cache=MEMBER_CACHE_DIR,fetch_twse=None,tickers=None,bls_cache=BLS_CACHE,sic_map=None,global_peers=None,prior_state=None,runtime_root=None):
 a,p,f,h,ne=[],{},[],[],{};j=_try(lambda:twse_monthly_revenue(fetch_twse,config,a))if fetch_twse is not None else None;i=(config.get(_cI)or{}).get("sic_ppi_map")or{};am=bls_series(list(dict.fromkeys([*(s for m in config[_au]for s in m["ppi"]),*(s for v in i.values()for s in(v if _2(v,(list,tuple))else[v])if _2(s,str))])),post_bls,config,start_year=today.year-2,end_year=today.year,receipts=a,cache=bls_cache,today=today);d={s:int(c)for c,s in(tickers or{}).items()};l={c:s for s,c in d.items()};pure={d[t]:t for m in config[_au]for t in m.get("tickers",())if t in d}
 y,q=latest_quarter(fetch_sec,config,today,a,p,pure,runtime_root);e,b,qe=config[_af],{},_month_end(date(y,q*3,1)).isoformat();py,ae=(y-1,4)if q==1 else(y,q-1);z=fetch_sec,config,a,p
 from concurrent.futures import ThreadPoolExecutor as _TPE
 fkeys=[_F,_ac,_ag,*(k for k in(_bP,_bX,_a7,"cost_of_revenue",_PC['sfs'],"rd_expense","inv_raw","inv_wip","inv_fg","buyback")if k in e)]
 def _one_fk(k):return k,_frames(e[k],*(f"CY{v}Q{q}{'I'if k in(_ac,_ag,_PC['sfs'],'inv_raw','inv_wip','inv_fg')else''}"for v in(y,y-1)),*z,"shares"if k==_a7 else"USD")
 with _TPE(max_workers=min(6,max(1,len(fkeys))))as _fx:
  for k,(fn,fp) in _fx.map(_one_fk,fkeys):b[f"{k}_now"],b[f"{k}_prior"]=fn,fp
 b[_c6],b[_c7]=_frames(e[_F],f"CY{py}Q{ae}",f"CY{py-1}Q{ae}",*z);B=_fill_pure(b,pure,(("",[k for k in(_F,_bP,_bX,_a7)if k in e],y,q),("_prev",(_F,),py,ae)),today,runtime_root);pm={};b[_bm]=load_split_factors(ROOT,today,b.get(_cB),b.get(_cC),l,pm);B[_bm]={k:v for k,v in load_split_factors(ROOT,today,B.get(_cB),B.get(_cC),l,pm).items()if not(B.get(_cB)or{}).get(k,{}).get("sa")};b[_P]={str(af).zfill(4):round(sum(ys)/len(ys),2)for af,ab in i.items()if(ys:=[st[_y]for ap in(ab if _2(ab,(list,tuple))else[ab])if(st:=yoy_latest(am.get(ap,[])))])}
 _py_map,_t20_set,_capex_map=_load_serenity_macro_context(runtime_root,today,config,tickers)
 for ah in config[_au]:
  g={d[t]:{_z:d[t],_ap:t}for t in ah.get("tickers",())if t in d};pp=[m[_ap]for m in g.values()]
  if len(pp)<int(config[_ab][_aE]):
   g,pp={},[]
   for s in ah[_N]:
    if _try(lambda:g.update({int(m[_z]):{_ap:l.get(int(m[_z])),**m}for m in sic_members(s,fetch_sec,config,today=today,cache_dir=member_cache,receipts=a)})or True)is None:f.append(s)
  h.append({**assess_industry(ah,ppi=am,members=list(g.values()),frames=B,quarter=(y,q),config=config,today=today,taiwan=j,peer_yoy=_py_map,top20_set=_t20_set,supply_capex=_capex_map.get(ah[_G])),_bb:sorted(g),"pure_play":pp})
 if(u:=sic_map)is None:w=cp.safe_read_json(ROOT/_X/_ai/"sec_universe"/"latest.json")or{};ad=(w.get("payload")or w).get("records")if _2(w,dict)else{};u={int(k):str(r["s"])for k,r in(ad.items()if _2(ad,dict)else())if _2(r,dict)and r.get("s")}
 n=discover_emerging_clusters(b,u or{},global_peers=global_peers,prior_state=prior_state,config=config,today=today,tickers=l);h.extend(n);h.sort(key=lambda r:(r[_A][_ah],-r[_K],-r.get(_PC['se2'],0.),r[_G]));o=sorted([r for r in h if r[_A][_A]in ADMITTED_PHASES and r[_F][_y]is not None and r[_K]>=int(config[_ab][_cW])],key=lambda r:(-r[_K],-r.get(_PC['se2'],0.),r[_A][_ah],r[_G]));ai,an=[{**to_macro_card(r,rk,config),"rotation_rank":rk}for rk,r in enumerate(o,1)],{r[_G]:to_deep_analysis(r,config)for r in o};x=rank_companies(h,B,config,today,tickers,qe,ne)if _bB in config and tickers is not None else[];[r.pop(_bb,None)for r in h];return{_bj:1,"policy_id":config["policy_id"],_cw:config_sha256(config),"generated_at":utc_now(),_D:today.isoformat(),_bB:x,_PC['s8o']:ne,_ad:f"{y} Q{q}",_aa:"COMPUTED",_PC['se3']:False,"method":_RZ['wc'],_au:h,_cH:n,_cR:ai,"deep_analyses":an,"receipts":a,"unavailable_sic":sorted(set(f)),_PC['se4']:["TW_REVENUE_UNAVAILABLE"]if j is None else[]if j[_as]else["TW_REVENUE_PARTIAL"],**({_PC['sew']:kw}if(kw:=phase_knowledge_withheld(h))is not None else{})}
atomic_write,load_rotation=lambda path,value:cp.atomic_write_bytes(path,json.dumps(value,ensure_ascii=False,indent=2).encode(),fsync_dir=False),lambda path=OUTPUT_PATH,*,max_age_days=None,today=None:None if(a:=_try(lambda:(b:=json.loads(path.read_text(_O)),date.fromisoformat(b[_D])),None,(OSError,ValueError,KeyError,TypeError)))is None or a[0].get(_bj)!=1 or(today or date.today())-a[1]>timedelta(days=max_age_days if max_age_days is not None else int(load_config()[_ab][_PC['sgd']]))else a[0]
import csv,io,urllib.request
TREASURY_CSV_URL="https://home.treasury.gov/resource-center/data-chart-center/interest-rates/daily-treasury-rates.csv/{year}/all?type=daily_treasury_yield_curve&field_tdr_date_value={year}&page&_format=csv"
def parse_treasury_yield_curve_csv(raw,as_of=None):
 b,as_of=csv.DictReader(io.StringIO(raw.decode("utf-8-sig"))),as_of or date.today();_req({"Date","2 Yr","10 Yr","30 Yr"}<=set(b.fieldnames or()),"TREASURY_CSV_SCHEMA",ValueError);a:tuple[date,float,float,float]|None=None
 for f in b:
  try:c,d=datetime.strptime(str(f["Date"]).strip(),"%m/%d/%Y").date(),tuple(float(f[k])for k in("2 Yr","10 Yr","30 Yr"))
  except(TypeError,ValueError):continue
  if all(math.isfinite(v)and-5<v<30 for v in d)and c<=as_of and(a is None or c>a[0]):a=c,*d
 _req(a is not None,"TREASURY_CSV_NO_ROW",ValueError);c,y2,e,g=a;return{"date":c.isoformat(),"y2":y2,"y10":e,"y30":g,_PC['se5']:round((e-y2)*100,1),_aG:"home.treasury.gov daily par yield curve"}
def fetch_treasury_yields(as_of=None):
 as_of=as_of or date.today()
 for a in(as_of.year,as_of.year-1)if as_of.month==1 and as_of.day<=10 else(as_of.year,):
  b=TREASURY_CSV_URL.format(year=a)
  try:
   with cp.opener_for(b)(urllib.request.Request(b,headers={_aN:_cb,"Accept":"text/csv"}),timeout=60)as c:d=parse_treasury_yield_curve_csv(cp.read_bounded_stream(c,2000000),as_of)
  except Exception:continue
  return d if(as_of-date.fromisoformat(d["date"])).days<=10 else None
 return None
FRED_CSV_URL=_PC['sdo']
_DFR=[{"id":"BAMLH0A0HYM2","key":"hy_oas","date_key":"hy_date","mode":"level","max_age":14,"lo":0,"hi":50,"digits":2},{"id":"IPG3344S","key":"semi_ip_yoy","date_key":"semi_ip_date","mode":"yoy","max_age":75,"lo":0,"hi":1000,"digits":1}]
def parse_fred_csv(raw,as_of=None):
 as_of=as_of or date.today();rows={}
 for r in csv.reader(io.StringIO(raw.decode("utf-8-sig"))):
  if len(r)<2 or not(d:=cp.parse_iso_day(r[0].strip()))or d>as_of:continue
  if(v:=cp.finite_float(r[1].strip(),allow_str=True))is not None:rows[d]=v
 return sorted(rows.items())
_KA_TL=None
def _ka_get(u,acc,*,timeout=20,max_bytes=2000000,headers=None):
 global _KA_TL
 try:
  import requests,threading
  from requests.adapters import HTTPAdapter
  if _KA_TL is None:_KA_TL=threading.local()
  s=getattr(_KA_TL,"s",None)
  if s is None:s=requests.Session();a=HTTPAdapter(pool_connections=8,pool_maxsize=8,max_retries=0);s.mount("https://",a);s.mount("http://",a);_KA_TL.s=s
  hdrs={_aN:_cb,"Accept":acc,**(headers or{})}
  with s.get(u,headers=hdrs,timeout=timeout,allow_redirects=False,stream=True)as r:
   if r.status_code>=300:raise urllib.error.HTTPError(u,r.status_code,"HTTP error",None,None)
   out=bytearray()
   for ch in r.iter_content(65536):
    out+=ch
    if len(out)>max_bytes:raise ValueError("PAYLOAD_TOO_LARGE")
   return bytes(out)
 except ImportError:
  with cp.opener_for(u)(urllib.request.Request(u,headers={_aN:_cb,"Accept":acc,**(headers or{})}),timeout=timeout)as r:return cp.read_bounded_stream(r,max_bytes)
def _get_url(u,acc,fetch_fn=None):
 if fetch_fn is not None:return fetch_fn(u)
 return _ka_get(u,acc)
def fetch_fred_macro(as_of=None,*,config=None,fetch_fn=None):
 from concurrent.futures import ThreadPoolExecutor
 as_of=as_of or date.today();sp=(config or _try(load_config)or{}).get("fred_series")or _DFR;cd=(as_of-timedelta(760)).isoformat()
 def _g1(s):
  try:return s,parse_fred_csv(_get_url(FRED_CSV_URL.format(series=s["id"])+f"&cosd={cd}","text/csv",fetch_fn),as_of)
  except Exception:return s,[]
 with ThreadPoolExecutor(min(8,max(1,len(sp))))as ex:got=list(ex.map(_g1,sp))
 o={};dts={};hist={}
 for s,rs in got:
  if not rs:continue
  d1,v1=rs[len(rs)-1];dg=int(s.get("digits",2));v1=cp.finite_float(v1)
  if v1 is None or(as_of-d1).days>int(s.get("max_age",75))or not(float(s.get("lo",-1e9))<=v1<float(s.get("hi",1e12))):continue
  if s.get("mode")=="yoy":
   pv=next((fv for d0,v0 in reversed(rs[:-1])if 335<=(d1-d0).days<=395 and(fv:=cp.finite_float(v0))is not None and fv>0),None)
   if pv is None:continue
   val=cp.finite_float((v1/pv-1.)*100.)
   if val is None:continue
   o[s["key"]]=round(val,dg)
  else:o[s["key"]]=round(v1,dg)if dg else int(round(v1))
  dts[s["key"]]=d1
  if s["key"]in("fed_assets_m","tga_m","on_rrp_b"):hist[s["key"]]=rs
  if s.get("date_key"):o[s["date_key"]]=d1.isoformat()
 if(vx:=cp.finite_float(o.get("vix")))and vx>0 and(v3:=cp.finite_float(o.get("vix3m")))and v3>0 and"vix"in dts and"vix3m"in dts and abs((dts["vix"]-dts["vix3m"]).days)<=5:o["vix_ratio"]=round(vx/v3,3)
 if all(k in o for k in("fed_assets_m","tga_m","on_rrp_b")):
  nl=cp.finite_float((o["fed_assets_m"]-o["tga_m"])/1000.-o["on_rrp_b"])
  if nl is not None:
   o["net_liquidity_b"]=round(nl,1)
   def _at(rs,tgt):return next((v for d,v in reversed(rs)if d<=tgt and(tgt-d).days<=14 and cp.finite_float(v)is not None),None)
   d_nl=max(dts["fed_assets_m"],dts["tga_m"],dts["on_rrp_b"])
   for days,rk in((28,"net_liq_4w_pct"),(91,"net_liq_13w_pct")):
    t0=d_nl-timedelta(days=days);a0,g0,r0=(_at(hist[k],t0)for k in("fed_assets_m","tga_m","on_rrp_b"))
    if None not in(a0,g0,r0)and(nl0:=cp.finite_float((a0-g0)/1000.-r0))and nl0>0 and(chg:=cp.finite_float((nl/nl0-1.)*100.))is not None:o[rk]=round(chg,2)
 return o or None
def _eu_idx_val(vs,idx,time_size):
 if isinstance(idx,bool)or not isinstance(idx,int)or idx<0 or(time_size is not None and idx>=time_size):return None
 if _2(vs,list):return cp.finite_float(vs[idx])if idx<len(vs)else None
 if _2(vs,dict):return cp.finite_float(vs.get(str(idx)))
 return None
def parse_eurostat_json(raw,as_of=None,*,compute_yoy=None):
 if _2(raw,bytes):raw=raw.decode("utf-8-sig")
 if not _2(raw,str)or not raw.strip():return None
 try:j=json.loads(raw)
 except ValueError:return None
 if not _2(j,dict):return None
 time_size=None
 if"id"in j or"size"in j:
  ids,szs=j.get("id"),j.get("size")
  if not(_2(ids,list)and _2(szs,list)and len(ids)==len(szs)and len(set(ids))==len(ids)and"time"in ids):return None
  for dn,ds in zip(ids,szs):
   if isinstance(ds,bool)or not isinstance(ds,int):return None
   if dn=="time":
    if ds<=0:return None
    time_size=ds
   elif ds!=1:return None
 dim=j.get("dimension")
 if not _2(dim,dict):return None
 ix=((dim.get("time")or{}).get("category")or{}).get("index")
 vs=j.get("value")
 if not _2(ix,dict)or not _2(vs,(dict,list)):return None
 if compute_yoy is None:
  u_ix=((dim.get("unit")or{}).get("category")or{}).get("index")
  compute_yoy=not(_2(u_ix,dict)and any(str(k).upper().startswith("PCH_")for k in u_ix))
 cut=(as_of or date.today()).strftime("%Y-%m");pts=[]
 for p,i in ix.items():
  if not _2(p,str)or not p or p>cut:continue
  v=_eu_idx_val(vs,i,time_size)
  if v is not None:pts.append((p,v))
 pts.sort()
 if not pts:return None
 p1,v1=pts[len(pts)-1];rv1=round(v1,2)
 if not math.isfinite(rv1):return None
 res={"period":p1,"value":rv1}
 if compute_yoy and len(p1)==7 and p1[4]=="-"and p1[:4].isascii()and p1[:4].isdigit()and int(p1[:4])>1:
  pv=next((v for p,v in pts if p==f"{int(p1[:4])-1:04d}{p1[4:]}"and v>0),None)
  if pv is not None and(yoy:=cp.finite_float((v1/pv-1.)*100.))is not None and math.isfinite(ry:=round(yoy,2)):res["yoy_pct"]=ry
 return res
def fetch_eurostat_macro(as_of=None,*,config=None,fetch_fn=None):
 from concurrent.futures import ThreadPoolExecutor
 sp=(config or _try(load_config)or{}).get("eurostat_series")or{};o={}
 if not sp:return None
 def _one(kv):
  k,u=kv;cy=False if"unit=PCH_"in str(u)else None
  return k,_try(lambda:parse_eurostat_json(_get_url(u,_PC['s1h'],fetch_fn),as_of,compute_yoy=cy))
 with ThreadPoolExecutor(min(4,len(sp)))as ex:
  for k,v in ex.map(_one,sp.items()):
   if v:o[k]=v
 return o or None
def main():
 ap=argparse.ArgumentParser(description=__doc__);ap.add_argument("--refresh",action=_de);ap.add_argument(_b7,type=float);ap.add_argument("--output",type=Path,default=OUTPUT_PATH);ap.add_argument("--signals",type=Path);ap.add_argument("--as-of");ap.add_argument("--scope",choices=(_aC,_av),default=_aC);a=ap.parse_args()
 if a.signals is not None or a.as_of is not None:
  ap.error(_PC['sex'])if a.signals is None or a.as_of is None else None
  try:print(json.dumps(screen(json.loads(a.signals.read_text(_O)),a.as_of,scope=a.scope),ensure_ascii=False,indent=2));return 0
  except(OSError,ValueError)as err:print(json.dumps({"error":str(err)}));return 1
 a.refresh or ap.error(_RZ['wh']);k=load_config();d=config_sha256(k)
 if a.if_older_than_hours is not None and a.output.exists()and(m:=(datetime.now().timestamp()-a.output.stat().st_mtime)/3600)<a.if_older_than_hours and _2(h:=cp.safe_read_json(a.output),dict)and h.get(_cw)==d:print(json.dumps({_aa:"SKIPPED_FRESH","age_hours":round(m,1)}));return 0
 from core_primitives import sec_identity_headers
 from concurrent.futures import ThreadPoolExecutor
 td_utc=datetime.now(timezone.utc).date()
 with ThreadPoolExecutor(3)as bg:
  f_ty,f_fr,f_eu=bg.submit(fetch_treasury_yields,td_utc),bg.submit(fetch_fred_macro,td_utc,config=k),bg.submit(fetch_eurostat_macro,td_utc,config=k)
  try:
   import revenue_consensus_quarterly as company_deep_report;ua,b=sec_identity_headers()[_aN],{};l=cp.PaceLimiter(max_rps=8.)
   def e(url):
    h=urllib.parse.urlsplit(url).hostname;_req(h in{_bF,_b5},"SEC_HOST_REFUSED",ValueError)
    return _ka_get(url,_cl,timeout=30,max_bytes=20000000,headers={_aN:ua})
   f=lambda url:(l.wait(),e(url))[1];[b.__setitem__(int(j),t)for t,j in company_deep_report.ticker_ciks(f,today=date.today()).items()if re.fullmatch(r"[A-Z]{1,5}",t)and((i:=b.get(int(j)))is None or(len(t),t)<(len(i),i))];g=build_rotation(k,fetch_sec=f,post_bls=bls_post(),today=date.today(),fetch_twse=twse_get(),tickers=b,global_peers=_d(ROOT,date.today()),prior_state=_e(a.output),runtime_root=a.output.resolve().parents[2]if len(a.output.resolve().parents)>=3 else ROOT)
  except Exception as err:print(json.dumps({_aa:"FAILED","error":type(err).__name__}));return 1
  if(c:=_try(f_ty.result)):g["treasury_yields"]=c
  if(fr:=_try(f_fr.result)):g["fred_macro"]=fr
  if(eu:=_try(f_eu.result)):g["eurostat_macro"]=eu
 atomic_write(a.output,g);print(json.dumps({_aa:"OK",_ad:g[_ad],"admitted":len(g[_cR]),_PC['se4']:g[_PC['se4']],"top":[{_G:r[_G],_A:r[_A][_A],_K:r[_K]}for r in g[_au][:8]]},ensure_ascii=False));return 0
import xml.etree.ElementTree as ET,html,urllib.request;from urllib.parse import urlparse;DEFAULT_UNIVERSE,DEFAULT_TICKERS,DEFAULT_CACHE=ROOT/_aD/"bottleneck-layers-v3.json",ROOT/_X/_ai/"v21"/"company_tickers_exchange.json",ROOT/_X/_ai/"public_event_research_latest.json";SCHEMA,SEC_FORMS,EVENT_LIMIT_PER_SYMBOL=_PC['sdq'],frozenset(("8-K","8-K/A","425","S-4","S-4/A")),5;SYMBOL,DATE,SEC_ARCHIVES=re.compile(_PC['se6']),re.compile(_PC['se7']),_PC['sdr'];SUPPORTED_ORIGINS={"US":(_b5,_bF),"TW":("mops.twse.com.tw",_PC['se8'],"www.twse.com.tw",_PC['se9'],_PC['sea']),"KR":("dart.fss.or.kr",_PC['seb'],"kind.krx.co.kr")};TW_NOTICE_URLS,DART_RSS_URL,BODY_LIMIT=(_PC['sec'],_PC['sed']),_PC['sds'],12*1024*1024;METADATA_LABELS={"US":_RZ['wb'],"TW":_dl,"KR":_dl};_a=lambda source,status,reason,**extra:{_aG:source,_aa:status,"reason_zh":reason,**extra};_day=lambda value:cp.parse_iso_day(value)if _2(value,str)and DATE.fullmatch(value)else None;_j=lambda p:json.loads(p.read_text(_O));PE_req=cp.req;_m=lambda sym,mkt,form,day,url,**extra:{_C:sym,_I:mkt,"form":form,_S:day,_B:url,_aP:METADATA_LABELS[mkt],_aa:_cd,_ay:_aM,**extra};_q=lambda fetch,url:(PE_req(type(a:=fetch(url))is bytes and a and len(a)<=BODY_LIMIT,"PUBLIC_EVENT_PAYLOAD_INVALID"),a)[-1];_w=lambda raw,market:_2(raw,str)and len(raw)<=500 and cp.try_do(lambda:(u:=urlparse(raw)).scheme=="https"and u.hostname in SUPPORTED_ORIGINS.get(market,())and u.port in(None,443)and u.username is None and u.password is None and not u.fragment,False,ValueError);sec_daily_index_events=lambda raw,*,cik_map,cutoff:(PE_req(re.search(_PC['sfc'],h:=raw.decode("utf-8-sig")),"SEC_DAILY_INDEX_INVALID"),d:={},c:=[],[d.setdefault(b,[]).append(i)for i,b in cik_map.items()if SYMBOL.fullmatch(i)and type(b)is int and b>0],[((PE_req(len(a)==5,_cg),[(b:=o,_:=n,p:=l,g:=k,f:=j)for o,n,l,k,j in[a]],(e:=_day(re.sub(_PC['sgi'],r"\1-\2-\3",g)),m:=re.fullmatch(_PC['sgf'],f)),PE_req(b.isdigit()and m and int(b)==int(m[1])and e and e<=cutoff,_cg),c.extend(_m(sym,"US",p,e.isoformat(),_PC['sgj']+f)for sym in d.get(int(b),[])))if not(len(a)<3 or a[2]not in SEC_FORMS)else None,None)[-1]for a in(ln.split("|")for ln in h.splitlines())],c)[-1];twse_notice_events=lambda raw,*,source_url,cutoff:(PE_req(source_url in TW_NOTICE_URLS,"TW_NOTICE_SOURCE_INVALID"),PE_req(_2(g:=json.loads(raw),list),"TW_NOTICE_SHAPE"),(b:=[],e:=".TW"if source_url==TW_NOTICE_URLS[0]else".TWO"),[(PE_req(_2(c,dict),"TW_NOTICE_ROW_INVALID"),(d:=c.get(_1)or c.get(_PC['s3r']),a:=str(c.get(_RZ['w1z'],""))),PE_req(_2(d,str)and re.fullmatch(r"\d{4,6}",d)and re.fullmatch(r"\d{7}",a),"TW_NOTICE_IDENTITY_DATE_MISSING"),PE_req((f:=_day(f"{int(a[:3])+1911:04d}-{a[3:5]}-{a[5:]}"))is not None,"TW_NOTICE_DATE_INVALID"),b.append(_m(d+e,"TW","MOPS_NOTICE",f.isoformat(),source_url,source_record_sha256=cp.sha256_hex(json.dumps(c,sort_keys=True,ensure_ascii=False))))if f<=cutoff else None,None)[-1]for c in g],b)[-1];dart_rss_notices=lambda raw,*,cutoff:(b:=ET.fromstring(raw),PE_req(b.tag=="rss"and b.find("channel")is not None,"DART_RSS_INVALID"),a:=[],[(PE_req(re.fullmatch(_PC['sg6'],e:=c.findtext("link","")),"DART_RECEIPT_INVALID"),PE_req((d:=cp.parse_utc_flex(c.findtext("pubDate","")))is not None,"DART_DATE_INVALID"),a.append({_I:"KR",_S:d.date().isoformat(),_B:e,_aa:"ISSUER_IDENTITY_UNVERIFIED",_ay:_aM,"reason_zh":_RZ['w1v']})if d.date()<=cutoff else None,None)[-1]for c in b.findall("./channel/item")],a)[-1]
EFTS_ORDER_URL=_PC['sdp']
def efts_order_events(raw,*,cik_map,cutoff):
 by={};o=[];seen=set()
 for s,c in cik_map.items():
  if SYMBOL.fullmatch(s)and type(c)is int and c>0:by.setdefault(c,[]).append(s)
 doc=json.loads(raw.decode("utf-8-sig"))
 if not _2(doc,dict):return o
 hits=(doc.get("hits")or{}).get("hits")if _2(doc.get("hits"),dict)else None
 if not _2(hits,list):return o
 for h in hits:
  sr=h.get("_source")if _2(h,dict)else None
  if not _2(sr,dict):continue
  fd=_day(str(sr.get("file_date")or""));ad=str(sr.get("adsh")or"");ciks=sr.get("ciks")
  if not(fd and fd<=cutoff and re.fullmatch(_PC['sfd'],ad)and _2(ciks,list)):continue
  fm=str(sr.get("form")or"8-K")
  for cs in ciks:
   ci=cs if type(cs)is int and cs>0 else int(cs)if _2(cs,str)and cs.isascii()and cs.isdigit()and int(cs)>0 else None
   if ci is not None and ci in by:
    u=f"{SEC_ARCHIVES}{ci}/{ad.replace('-','')}/{ad}.txt"
    for s in by[ci]:
     dk=(s,fm,fd.isoformat(),u)
     if dk not in seen:seen.add(dk);o.append(_m(s,"US",fm,fd.isoformat(),u))
 return o
def refresh_public_discovery(*,cutoff,cik_map,fetch,sec_fetch=None,lookback_days=7):
 PE_req(1<=lookback_days<=31,"DISCOVERY_LOOKBACK_BOUND");c=[];a=[];b=[]
 for i in range(lookback_days):
  if(g:=cutoff-timedelta(days=i)).weekday()>=5:continue
  e=f"https://www.sec.gov/Archives/edgar/daily-index/{g.year}/QTR{(g.month-1)//3+1}/master.{g:%Y%m%d}.idx"
  try:f=_q(sec_fetch or fetch,e);d=sec_daily_index_events(f,cik_map=cik_map,cutoff=cutoff);c.extend(d);a.append(_a(e,_bu,_RZ['w13'],source_sha256=cp.sha256_hex(f),count=len(d)))
  except(ValueError,TypeError,KeyError):a.append(_a(e,"INVALID_SOURCE",_RZ['w1g']))
  except OSError:a.append(_a(e,_a2,_RZ['w1h']))
 if sec_fetch is not None:
  eu=EFTS_ORDER_URL.format(start=(cutoff-timedelta(days=lookback_days)).isoformat(),end=cutoff.isoformat())
  try:
   ef=_q(sec_fetch,eu);ed=efts_order_events(ef,cik_map=cik_map,cutoff=cutoff)
   if ed:c.extend(ed)
  except Exception:pass
 for e in TW_NOTICE_URLS:
  try:f=_q(fetch,e);d=twse_notice_events(f,source_url=e,cutoff=cutoff);c.extend(d);a.append(_a(e,_bu,_RZ['w14'],source_sha256=cp.sha256_hex(f),count=len(d)))
  except(OSError,ValueError,TypeError,KeyError):a.append(_a(e,_a2,_RZ['w1i']))
 try:f=_q(fetch,DART_RSS_URL);b=dart_rss_notices(f,cutoff=cutoff);a.append(_a(DART_RSS_URL,"IDENTITY_UNVERIFIED",_RZ['wj'],source_sha256=cp.sha256_hex(f),count=len(b)))
 except(OSError,ValueError,TypeError,KeyError,ET.ParseError):a.append(_a(DART_RSS_URL,_a2,_RZ['w15']))
 h=[{_C:r[_C],_I:r[_I],_bW:r[_S],_B:r[_B]}for r in c];return{_bM:c,_bI:open_discovery(h,cutoff=cutoff),_di:b,_aX:a,_aU:"PARTIAL",_a8:_cc,_cz:_RZ['wd']}
def _g(allow_fn,redir_err,url_err,size_err,headers,pace=0.):
 class NoRedirect(urllib.request.HTTPRedirectHandler):redirect_request=lambda self,req,fp,code,msg,hdrs,newurl:(_ for _ in()).throw(ValueError(redir_err))
 a=urllib.request.build_opener(NoRedirect)
 def fetch(url):
  PE_req(allow_fn(url),url_err);time.sleep(pace)if pace else None
  with a.open(urllib.request.Request(url,headers=headers),timeout=35)as b:c=b.read(BODY_LIMIT+1)
  PE_req(len(c)<=BODY_LIMIT,size_err);return c
 return fetch
public_notice_fetcher=lambda:_g(lambda u:u in(*TW_NOTICE_URLS,DART_RSS_URL),"PUBLIC_NOTICE_REDIRECT_REFUSED","PUBLIC_NOTICE_URL_REFUSED","PUBLIC_NOTICE_PAYLOAD_LIMIT",{_aN:_PC['sem']})
def sec_public_fetcher():from core_primitives import sec_identity_headers;return _g(lambda url:(p:=urlparse(url)).scheme=="https"and(p.hostname==_bF and p.path.startswith("/submissions/")and not p.query or p.hostname==_b5 and p.path.startswith("/Archives/edgar/")and not p.query or p.hostname=="efts.sec.gov"and p.path==_PC['sg2'])and not p.username and not p.password and not p.fragment and p.port in(None,443),"SEC_EVENT_REDIRECT_REFUSED","SEC_EVENT_URL_REFUSED","SEC_EVENT_PAYLOAD_LIMIT",sec_identity_headers(),pace=.15)
_t=lambda v:int(v)if type(v)is int or _2(v,str)and v.isascii()and v.isdigit()else None;_i=lambda event,*,cutoff:False if not _2(a:=event.get(_c3),dict)or not(b:=_day(a.get('reviewed_on')))else bool(b<=cutoff and b>=(_day(event.get(_S))or cutoff)and a.get('claim_reviewed')is True and a.get(_B)==event.get(_B)and all(_2(a.get(k),str)and re.fullmatch('[a-f0-9]{64}',a[k])for k in('sha256','excerpt_sha256')));sec_submission_events=lambda symbol,raw,*,cutoff:(PE_req(SYMBOL.fullmatch(symbol),"EVENT_SYMBOL_INVALID"),[(a:=j,b:=i)for j,i in[(raw.get("filings",{}).get("recent",{}),("form","filingDate",_PC['se'],_PC['sf']))]],PE_req(all(_2(a.get(k),list)for k in b),"SEC_SUBMISSION_SHAPE"),PE_req(len({len(a[k])for k in b})==1,"SEC_SUBMISSION_LENGTH"),PE_req((g:=_t(raw.get(_z)))is not None and g>0,"SEC_ISSUER_INVALID"),h:=[_m(symbol,"US",d,c,f"{SEC_ARCHIVES}{g}/{f.replace('-','')}/{e}",**({"items":x}if x else{}))for d,c,f,e,x in zip(*(a[k]for k in b),a.get("items")or[""]*len(a["form"]))if d in SEC_FORMS and(w:=_day(c))and w<=cutoff and _2(f,str)and re.fullmatch(_PC['sg7'],f)and _2(e,str)and re.fullmatch(_PC['sg8'],e)],sorted(h,key=lambda x:(x[_S],x[_B]),reverse=True)[:EVENT_LIMIT_PER_SYMBOL])[-1];exchange_notice_events=lambda market,symbol,raw,*,cutoff:(PE_req(market in("TW","KR")and SYMBOL.fullmatch(symbol),"EXCHANGE_EVENT_SCOPE"),a:=[_m(symbol,market,"EXCHANGE_NOTICE",d.isoformat(),it.get(_B))for it in raw if _2(it,dict)and it.get(_C)==symbol and(d:=_day(it.get(_S)))and d<=cutoff and _w(it.get(_B),market)],sorted(a,key=lambda x:(x[_S],x[_B]),reverse=True)[:EVENT_LIMIT_PER_SYMBOL])[-1];refresh_sec_events=lambda*,symbols,cik_map,cutoff,fetch:(PE_req(len(symbols)<=100 and len(set(symbols))==len(symbols),"SEC_EVENT_UNIVERSE_BOUND"),b:=[],[((PE_req(type(c:=fetch(f"https://data.sec.gov/submissions/CIK{a:010d}.json"))is bytes and len(c)<=BODY_LIMIT,"SEC_EVENT_BYTES"),PE_req(_t((e:=json.loads(c)).get(_z))==a,"SEC_EVENT_ISSUER_MISMATCH"),b.extend(sec_submission_events(d,{**e,_z:a},cutoff=cutoff)))if type(a)is int and a>0 else None,None)[-1]for d,a in((s,cik_map.get(s))for s in symbols)],b)[-1];official_ticker_map=lambda raw:([(a:=i,f:=h)for(i,h)in[(raw.get("fields"),raw.get(_X))if type(raw)is dict else(None,None)]],PE_req(_2(a,list)and _2(f,list)and _ap in a and _z in a,"SEC_TICKER_MAP_INVALID"),(t:=a.index(_ap),c:=a.index(_z),e:={}),[(PE_req(b not in e or e[b]==g,"SEC_TICKER_MAP_AMBIGUOUS"),e.__setitem__(b,g))for d in f if _2(d,list)and len(d)>max(t,c)and _2(b:=d[t],str)and SYMBOL.fullmatch(b)and type(g:=d[c])is int and g>0],e)[-1];registered_us_symbols,curated_company_event=lambda layers:sorted({r.get(_C)for l in layers.get("layers",[])for r in l.get("capturers",[])if _2(r.get(_C),str)and"."not in r[_C]and SYMBOL.fullmatch(r[_C])}),lambda event,*,cutoff:({_S:a.isoformat(),_B:event[_B],_aP:hl,_aa:'PRIMARY_REVIEWED'}if(a:=_day(event.get(_S)))and a<=cutoff and(b:=event.get(_I))in SUPPORTED_ORIGINS and _w(event.get(_B),b)and _2(hl:=event.get(_aP),str)and(1<=len(hl)<=70)and'\n'not in hl and(event.get(_aV)is True)and(event.get(_ay)==_aM)and _i(event,cutoff=cutoff)else None)if _2(event,dict)else None;open_discovery=lambda candidates,*,cutoff:(a:={(r.get(_I),r.get(_C)):{_I:r[_I],_C:r[_C],_bW:d.isoformat(),_B:r[_B],_bv:"DISCOVERED_UNVERIFIED"}for r in candidates if _2(r,dict)and r.get(_I)in SUPPORTED_ORIGINS and _2(r.get(_C),str)and SYMBOL.fullmatch(r[_C])and(d:=_day(r.get(_bW)))and d<=cutoff and _w(r.get(_B),r[_I])},[a[k]for k in sorted(a)])[-1]
def admitted_candidate_rows(rows,*,cutoff,layer_ids):
 PE_req(_2(rows,list)and len(rows)<=100,"DYNAMIC_ADMISSION_BOUND");b=[];g=set()
 for o in rows:
  if not _2(o,dict):continue
  d=o.get(_C);f=o.get("layer_id");e=o.get("role");a=o.get("role_zh");h=_day(o.get(_dd));ev=o.get("evidence")
  if not(o.get(_aV)is True and o.get(_bv)==_ce and o.get(_I)=="US"and _2(d,str)and SYMBOL.fullmatch(d)and d not in g and f in layer_ids and _2(e,str)and 1<=len(e)<=160 and _2(a,str)and 1<=len(a)<=160 and h and h<=cutoff and _2(ev,list)and len(ev)==2):continue
  c=[]
  for i,p in enumerate(ev):
   if(not _2(p,dict)or p.get(_aV)is not True or p.get(_ay)!=_aM or not _i(p,cutoff=cutoff)or p.get("role")!=("ISSUER"if i==0 else"COUNTERPARTY")or not(fd:=_day(p.get(_S)))or fd>cutoff or not _2(j:=p.get(_B),str)or not(m:=re.fullmatch(_PC['sg9'],j))or p.get("issuer_cik")!=int(m.group(1))or i==0 and p.get(_C)!=d)or(c.append(int(m.group(1))),False)[-1]:break
  (g.add(d),b.append({_C:d,"layer_id":f,"role":e,"role_zh":a,_dd:h.isoformat(),_B:ev[0][_B],_PC['sft']:ev[1][_B],_bv:_ce,_aV:True,_I:"US","evidence":ev}))if len(c)==2 and c[0]!=c[1]else None
 pt=_pending(cutoff);return sorted((x for x in b if x[_C]not in pt),key=lambda x:x[_C])
def _drop_index_twins(rows):
 key=lambda r:(r[_C],m[1].replace("-","")if(m:=re.search(_PC['sfu'],r[_B]))else r[_B])
 linked={key(r)for r in rows if not r[_B].endswith(".txt")}
 return[r for r in rows if not r[_B].endswith(".txt")or key(r)not in linked]
build=lambda event_rows,*,cutoff,universe=None,admissions=None,layer_ids=None:(a:=[],[((a.append({**{k:e[k]for k in(_I,_aV,_ay,_c3)},_C:b,**ch})if(ch:=curated_company_event(e,cutoff=cutoff))is not None else a.append({k:e[k]for k in(_C,_I,_S,_B,_aP,_aa,_ay,"form","items")if k in e})if e.get(_aa)==_cd and e.get(_I)in SUPPORTED_ORIGINS and(d:=_day(e.get(_S)))and d<=cutoff and _w(e.get(_B),e[_I])and e.get(_aP)==METADATA_LABELS[e[_I]]and e.get(_ay)==_aM else None)if not(not _2(e,dict)or not _2(b:=e.get(_C),str)or not SYMBOL.fullmatch(b))else None,None)[-1]for e in event_rows],a:=_drop_index_twins(a),a.sort(key=lambda x:(x[_C],x[_S],x[_B])),{"schema":SCHEMA,"generated_for":cutoff.isoformat(),_bM:a,_aX:[],_aU:"UNVERIFIED_INPUT",_a8:_cc,_bI:open_discovery(universe or[],cutoff=cutoff),_PC['sey']:admitted_candidate_rows(admissions or[],cutoff=cutoff,layer_ids=layer_ids or set()),"score_authority":"NONE",_PC['sez']:True})[-1]
def PE_main(argv=None):
 ap=argparse.ArgumentParser(description=__doc__);o=ap.add_mutually_exclusive_group(required=True);o.add_argument("--events",type=Path);o.add_argument("--refresh-sec",action=_de);[ap.add_argument(fl,**kw)for fl,kw in(("--universe",{_ae:Path}),("--ticker-map",{_ae:Path,_at:DEFAULT_TICKERS}),("--layers",{_ae:Path,_at:DEFAULT_UNIVERSE}),(_PC['sfe'],{_ae:Path}),("--reviewed-events",{_ae:Path,_at:ROOT/_aD/"public-reviewed-events-v1.json"}),("--admissions",{_ae:Path,_at:ROOT/_aD/"reviewed-open-candidates-v1.json"}),("--output",{_ae:Path,_at:DEFAULT_CACHE}),("--as-of",{_ae:str,_at:cp.utc_now().date().isoformat()}),(_b7,{_ae:float,_at:0.}))];a=ap.parse_args(argv);c=_day(a.as_of)
 if c is None:return 2
 try:
  if a.if_older_than_hours>0 and a.output.is_file():
   ex=_j(a.output);h=cp.parse_utc_iso(ex.get(_bf))
   if h and ex.get(_aU)=="COMPLETE"and ex.get(_a8)=="VERIFIED"and 0<=(cp.utc_now()-h).total_seconds()<a.if_older_than_hours*3600:print(_PC['sff']);return 0
  f=None;d=[]
  if a.refresh_sec:
   import core_primitives as active_pool;g=official_ticker_map(_j(a.ticker_map));n=active_pool.layers_doc(ROOT,a.layers)if a.layers==DEFAULT_UNIVERSE else _j(a.layers)
   try:b=sec_public_fetcher()
   except(OSError,ValueError,RuntimeError,TypeError,KeyError):b=lambda url:(_ for _ in()).throw(ValueError("SEC_SOURCE_UNAVAILABLE"))
   try:e=refresh_sec_events(symbols=registered_us_symbols(n),cik_map=g,cutoff=c,fetch=b);d.append(_a(_ch,_bu,_RZ['w1j']))
   except(OSError,ValueError,RuntimeError,TypeError,KeyError):e,d=[],d+[_a(_ch,_a2,_RZ['w1w'])]
   f=refresh_public_discovery(cutoff=c,cik_map=g,fetch=public_notice_fetcher(),sec_fetch=b);e.extend(f[_bM])
  else:e=_j(a.events)
  (i:=_j(a.exchange_notices),PE_req(_2(i,dict)and not set(i)-{"TW","KR"},_bq),[(PE_req(_2(p,dict),_bq),[(PE_req(_2(r,list),_bq),e.extend(exchange_notice_events(u,t,r,cutoff=c)),None)[-1]for t,r in p.items()],None)[-1]for u,p in i.items()])if a.exchange_notices else None;m,q=_j(a.universe)if a.universe else[],_j(a.reviewed_events)if a.reviewed_events.is_file()else[];m.extend(f[_bI])if f is not None else None;return 2 if not _2(e,list)or not _2(m,list)or not _2(q,list)else(s:=_j(a.admissions)if a.admissions.is_file()else[],PE_req(_2(s,list),"DYNAMIC_ADMISSION_SHAPE"),j:=build(e+q,cutoff=c,universe=m,admissions=s,layer_ids={l["id"]for l in _j(a.layers)["layers"]}),([j.__setitem__(k,f[k])for k in(_di,_aX,_aU,_a8,_cz)],j.__setitem__(_aX,d+j[_aX]))if f is not None else None,PE_req(f is None or any(s["status"]!="UNAVAILABLE"for s in j[_aX]),"PUBLIC_EVENT_SOURCES_DEAD"),j.__setitem__(_bf,cp.utc_iso()),cp.atomic_write_bytes(a.output,json.dumps(j,ensure_ascii=False,allow_nan=False).encode(),fsync_dir=False),print(_PC['sg3']+j[_aU]),0)[-1]
 except(OSError,TypeError,ValueError,RuntimeError,ET.ParseError):print(_PC['sf0']);return 1
if __name__=="__main__":raise SystemExit(PE_main(sys.argv[2:])if sys.argv[1:2]==[_PC['sfg']]else main())
