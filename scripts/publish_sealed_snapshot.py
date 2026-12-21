_c,_k,_u,_aa,_ab,_ac,_ad,_af,_ag,_ah,_ai,_aj,_ak,_al,_am,_an,_ao,_ap,_aq,_ar,_as,_at,_au,_av,_aw,_ay,_az,_aA,_aB,_aC,_aD,_aE,_aF,_aG,_aH,_aI,_aJ,_aK,_aL,_aM,_aN,_aO,_aP,_aQ,_aR,_aS,_aT,_aU,_aV,_aW,_aX,_aY,_aZ,_a3,_a8,_a9,_ba,_bb,_bc,_bd,_be,_bf,_bg,_bh,_bi,_bj,_bl,_bm,_bn,_bo,_bp,_br,_bs,_bt,_bu,_bv,_bw,_bx,_by,_bz,_bB,_bC,_bD,_bE,_bF,_bG,_bH,_bI,_bK,_bL,_bM,_bN,_bO,_K14,_K18='end','generated_at','val','industry_id','ticker','rows','as_of','historical_volatility','options','schema','net_income_margin','unavailable','rank','rev','price_state','filed','utf-8','timestamp','NO_QUOTE','phase','prior_annual_revenue_usd','annual_revenue_usd','schema_version','jurisdictions','data_strength','revenue_yoy','period_end','coverage','quarter','symbols','monthly','run_id','weekly','cycles','state','score','cards','start','phase_knowledge_withheld','sec_annual_retrieved_at','2026-09-15T12:00:00Z','affected_industries','opportunity_score','emerging_clusters','admission_status','v213:options:v2','v213-options-v2','outlier_note','provider_id','utf8_bytes','ADMITTED','exchange','closes_w','signals','us-gaap','tickers','sha256','method','status','reason','growth','INVALID_PHASE_KNOWLEDGE_WITHHELD','config/option-adr-map-v1.json','COMPANY_SHARD_SIZE_EXCEEDED','owner_watchlist_inherited','disqualification_reason','catalog_provider_count','SEC_10K_TWO_YEAR_BOUND','v213:vm:company:v1','%Y-%m-%dT%H:%M:%SZ','public_data_as_of','evidence_families','publication_scope','estimate_ladders','strategy_reasons','has_option_card','company_ranking','discovery_track','instrument_kind','provider_scope','deep_analyses','report_sha256','industry_name','option_shard','jurisdiction','usd_per_unit','public_only','shard_index','shard_count','delta_model','quote_basis','data_roles','top1_share','original_layer','transaction_id'
import hashlib,json,math,os,re,statistics,sys;from datetime import date,datetime,timedelta,timezone;from pathlib import Path;ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT/'scripts'));import build_identity_shards as build_zh_names,core_primitives as cp;from v342_cadence import PRICE_MARKETS;_bk,_dv,_gj,_gu,_gv,_hp=(timezone.utc,cp.try_call,cp.finite_float,cp.throw,hashlib.sha256,cp.sha256_hex);MACRO_KEY='v213:macro-industry:latest';_P='v213-stored-snapshot-v1';GENERATED_AT=_aN;CLAIMED_AT=_aN;PUBLISHED_DATA_AS_OF=_aN;PROMOTED_AT='2026-09-15T13:00:00Z';SEAL_KEY='v213:snapshot-seal:v1';COVERAGE_KEY='v213:options-coverage:v1';_b='@';_h=timedelta(hours=12);PRICE_SHARD_MAX_AGE=timedelta(days=3);_e=1900000;OBJECT_KEYS='v21:top20:latest scores:latest source_views:latest source_plan:latest reports:latest reports:morning:latest reports:evening:latest last_successful_pipeline_timestamp v212:top20-report:latest v213:top20-report:latest v213:source-federation:latest v213:source-independence:latest v213:activation-claim'.split();PAYLOAD_NAMES='top20_json source_plan_json report_text v212_top20_report_json v213_top20_report_json source_federation_json source_independence_json'.split();PAYLOAD_OBJECT=dict(zip(PAYLOAD_NAMES,'v21:top20:latest source_plan:latest reports:latest v212:top20-report:latest v213:top20-report:latest v213:source-federation:latest v213:source-independence:latest'.split()));_a=tuple('ticker currency hv20 hv60 observations start_date_20 start_date_60 asof_date source_url source_sha256 price_basis'.split());_x='CATALOG_COUNT_IS_NOT_INDEPENDENT_CONFIRMATION DECLARED_IS_NOT_COLLECTED_OR_LIVE EOD_INDEX_AND_DELTA_NOT_ADMITTED_BY_THIS_VIEW NO_RAW_QUOTES_IN_THIS_OBJECT ORIGIN_LINEAGE_UNKNOWN_NO_CORROBORATION_METRIC UNCATALOGUED_JURISDICTIONS_ARE_NOT_COVERAGE'.split();_req=cp.req;_sha=_hp;_sha256=_hp;_try=_dv;_w=_dv;_T=lambda b,a=True:json.dumps(b,ensure_ascii=False,separators=(',',':'),allow_nan=a);_jd=lambda a:_T(a,False);_a7=lambda s:datetime.strptime(s,_bo).replace(tzinfo=_bk);_V=lambda v:_gj(v)is not None;_d=date.fromisoformat;_n=cp.pos_float;_j=lambda v:isinstance(v,(int,float))and(not isinstance(v,bool))
def _z(b,a=None):
 if not isinstance(b,dict)or((d:=b.get(_af))!=_b and(not isinstance(d,list))):return b
 c=a if d==_b else d;return{**b,_af:dict(zip(_a,c))}if isinstance(c,list)and len(c)==len(_a)else b
def _s(g):
 for a in(c for c in g.values()if isinstance(c,dict)):
  b=None;d=False
  for e in(e for e in(_aF,_aD)if not(not isinstance((c:=a.get(e)),dict)or(f:=c.get(_af))is None)):
   if isinstance(f,dict)and set(f)==set(_a):f=c[_af]=[f[k]for k in _a]
   cp.req(not(not isinstance(f,list)or len(f)!=len(_a)),'STAGE1F_HISTORY_TRANSPORT_INVALID',RuntimeError)
   if b is None:b=f
   elif b!=f:d=True
  if d:a.pop('_hv',None)
  elif b is not None:
   a['_hv']=b
   for p in(_aF,_aD):
    if isinstance(a.get(p),dict)and isinstance(a[p].get(_af),list):a[p][_af]=_b
def market_options(g,now,i=None):
 import public_options_provider_gate as option_rights;from public_options_provider_gate import MarketProductValidationError,degrade_bad_strategy_blocks,validate_covered_call_cycle;i=i or option_rights.load_public_option_policy(ROOT,today=now.astimezone(_bk).date());a={}
 for d,h in((t,m)for t,m in g[_ag].items()if isinstance(m,dict)):
  a[d]={}
  for e,c in h.items():
   try:
    if isinstance(c,dict)and _aj in c:a[d][e]={_aj:str(c[_aj])[:200],**({_bu:{k:r[k]for k in('cc','csp','collar')}}if isinstance(r:=c.get(_bu),dict)and set(r)=={'cc','csp','collar'}and all(isinstance(r[k],str)and 0<len(r[k])<=180 for k in r)else{})};continue
    if isinstance(c,dict)and option_rights.public_option_cycle_admission(c,i)is not None:a[d][e]={_aj:option_rights.OPTION_RIGHTS_UNAVAILABLE_ZH};continue
    c=degrade_bad_strategy_blocks(c);validate_covered_call_cycle(c,evaluated_at=now,document_at=g[_k],period=e,allow_previous_session=True,max_age_seconds=43200)
    if isinstance(c,dict)and isinstance(c.get(_bL),str)and c[_bL].startswith('E1|')and isinstance(c.get(_af),dict):c={**c,_af:[c[_af][k]for k in _a]}
    a[d][e]=c
   except MarketProductValidationError as j:a[d][e]={_aj:f'報價未通過驗證（{str(j)[:60]}）'}
 _s(a);return a
fresh_observations=lambda g,now:isinstance(g,dict)and g.get(_ah)=='v213-market-observations-v2'and timedelta(0)<=now-_a7(g[_k])<=_h
def lazy_market_bodies(path,now,doc=None):
 try:
  g=doc if doc is not None else json.loads(path.read_bytes().decode())
  if not fresh_observations(g,now):return{}
  f={k:_jd(v)for k,v in(('v213:quotes:v1',{_ah:'v213-quotes-v1',_k:g[_k],'quotes':g['quotes']}),(_aS,{_ah:_aT,_k:g[_k],_ag:market_options(g,now)}))}
 except(OSError,ValueError,KeyError,TypeError,AttributeError):return{}
 for k,b in f.items():_req((l:=len(b.encode()))<=_e,f'STAGE1F_LAZY_BODY_CAP_EXCEEDED: {k}:{l}',RuntimeError)
 return f
def _B(a,n,r,f=(),v=False):
 import public_options_provider_gate as option_rights;from public_options_provider_gate import MarketProductValidationError,coverage_instant,validate_covered_call_cycle
 if a is None:return([],None)
 q={'key':_aS,_ba:_sha(a),_aW:len(a.encode())};e=json.loads(a)
 if not isinstance(e,dict)or e.get(_ah)!=_aT or(not isinstance(e.get(_ag),dict))or(not coverage_instant(e.get(_k))):return([],None)
 for s in f:
  p=json.loads(s)
  if not isinstance(p,dict)or p.get(_ah)!=_aT or(not isinstance(p.get(_ag),dict))or(p.get(_k)!=e[_k]):return([],None)
  e[_ag]={**p[_ag],**e[_ag]}
 j=r.astimezone(_bk)
 if not-300<=(j-_a7(e[_k][:19]+'Z')).total_seconds()<=43200:return([],None)
 m={}
 for i,d in e[_ag].items():
  if not isinstance(d,dict):return([],None)
  if re.fullmatch('[A-Z0-9.\\- ]{1,16}',i)is None:continue
  for b in(b for b in(_aF,_aD)if not(b not in d or(isinstance((c:=d[b]),dict)and isinstance(c.get(_aj),str)))):
   try:
    h=_z(c,d.get('_hv'));v or validate_covered_call_cycle(h,evaluated_at=j,document_at=e[_k],period=b,allow_previous_session=True,max_age_seconds=43200)
    if h.get(_ab)!=i:continue
   except(MarketProductValidationError,TypeError,ValueError,KeyError,AttributeError,OverflowError):continue
   if not(not coverage_instant(h[_ap])or option_rights.public_option_cycle_admission(h,n)is not None):
    o=tuple((h[k]for k in(_aV,_bF,'venue',_by,_bM,_bs)));l=datetime.strptime(h[_ap][:-1],'%Y-%m-%dT%H:%M:%S'+('.%f'if len(h[_ap])==24 else ''));g=m.setdefault(o,{_aG:0,_a9:set(),_ad:h[_ap],'stamp':l});g[_aG]=g[_aG]+1;g[_a9].add(i)
    if l>g['stamp']:g['stamp'],g[_ad]=(l,h[_ap])
 return([{**dict(zip((_aV,_bF,'venue',_by,_bM,_bs),k)),'cycle_count':g[_aG],'ticker_key_count':len(g[_a9]),'quote_as_of_max':g[_ad]}for k,g in sorted(m.items(),key=lambda t:'|'.join(t[0]))],q)
def lazy_options_coverage_body(options_body,now,extra_bodies=(),prevalidated=False):
 import public_options_provider_gate as option_rights;from public_options_provider_gate import MAX_COVERAGE_BODY_BYTES,MarketProductValidationError,validate_options_coverage_document
 try:
  o=now.astimezone(_bk).date()
  if option_rights.audit_public_options_providers(ROOT,today=o)[0]:return{}
  g=ROOT/'config/public-options-provider-candidates.json';e=option_rights.load_public_option_policy(ROOT,today=o);l=option_rights._object(g);b=set(e.provider_ids());a=[];d={}
  for p in l['providers']:
   j=str(p['id']);a.append({**{k:p[k]for k in tuple('name authority rights_status rights_reviewed_at adapter_status runtime_enabled line_quote_eligible'.split())},_aV:j,_av:list(p[_av]),_bN:list(p[_bN]),'public_admission':_aX if j in b else 'NOT_ADMITTED','declared':'CATALOG_DECLARED_UNVERIFIED'})
   for n in p[_av]:d.setdefault(str(n),[]).append(j)
  h,(f,s)=(json.loads((ROOT/_bg).read_text(_ao)),_B(options_body,e,now,tuple(extra_bodies),prevalidated));q={_ah:'v213-options-coverage-v2','catalog_version':'sha256:'+_gv(g.read_bytes()).hexdigest(),_k:now.astimezone(_bk).strftime(_bo),'purpose':'SOURCE_COVERAGE_METADATA_ONLY','options_link':s,'catalog_summary':{_bl:len(a),'public_admitted_provider_count':len(b),'production_provider_selected':l['production_quote_provider_selected']},'providers':a,_av:[{'code':c,'provider_ids':r,_bl:len(r)}for c,r in sorted(d.items())],'local_capabilities':[{'market':m,'capability':'COVERED_CALL_DELAYED_LOCAL_CANDIDATE',_bc:'LOCAL_UNADMITTED_NO_CATALOG_IDENTITY'}for m in sorted(h['covered_markets'])],'observed':f,'data_completeness':'NOT_REAUDITED','notes':list(_x)};validate_options_coverage_document(q);i=_jd(q)
 except(OSError,ValueError,KeyError,TypeError,AttributeError,MarketProductValidationError):return{}
 return{COVERAGE_KEY:i}if len(i.encode())<=MAX_COVERAGE_BODY_BYTES else{}
def build_seal(bodies,meta,lazy=None):c={**{k:{_ba:_sha(bodies[k]),_aW:len(bodies[k].encode())}for k in[*OBJECT_KEYS,MACRO_KEY]},**{k:{_ba:_sha(b),_aW:len(b.encode())}for k,b in sorted((lazy or{}).items())}};a=_T({_au:1,'contract_id':_P,_aE:meta[_aE],_K18:meta[_K18],_k:GENERATED_AT,_bp:PUBLISHED_DATA_AS_OF,_bz:_bH,_bi:False,'objects':c});return(a,_sha(a))
pointer_text=lambda meta,seal_sha:_T({_au:2,_aE:meta[_aE],_K18:meta[_K18],'seal_sha256':seal_sha,_bp:PUBLISHED_DATA_AS_OF,'promoted_at':PROMOTED_AT,_bz:_bH,_bi:False});_D=lambda c:(False,'GROWTH_RATE_MISSING_UNAVAILABLE')if not(g:=c.get(_be))else(False,'COMPANY_COUNT_PERCENTAGE_CANNOT_BE_MARKET_GROWTH')if any((t in str(g.get('units','')).lower()or t in str(g.get('raw_passage','')).lower()for t in('company','companies',_ab,'家數','候選家數','candidates percentage')))else(False,'INVALID_NUMERIC_GROWTH_RATE')if not isinstance(g.get('rate_pct'),(int,float))else(False,'INCOMPLETE_GROWTH_METADATA')if not all((g.get(k)for k in('units','period','publisher','date')))else(True,'QUALIFIED')if g.get('source_id')else(False,'UNADMITTED_GROWTH_SOURCE');_i=lambda c:sum((min(a,max(0,int(c.get('scores',{}).get(k,0))))for k,a in(('demand',25),('chokepoint',25),('pricing',20),('value_chain',15),('catalysts',15))))
def evaluate_candidates(candidates):
 a=[];e=[]
 for d in candidates:
  g,b=_D(d);c=json.loads(json.dumps(d));c[_aP]=int(c[_aw])if _aw in c else _i(c)
  if g:c[_aR]=_aX;a.append(c)
  else:c.update({_aR:'NOT_PUBLICATION_QUALIFIED',_bj:b,_ak:None,_be:None});e.append(c)
 a.sort(key=lambda c:(-c[_aP],c.get('rotation_rank',0)));[c.__setitem__(_ak,f)for f,c in enumerate(a,1)];return(a,e)
def load_rotation_candidates(path=None,doc=None):
 import industry_rotation
 f=industry_rotation.load_rotation(path or industry_rotation.OUTPUT_PATH)if doc is None else doc if _try(lambda:doc[_au]==1 and date.today()-date.fromisoformat(doc[_ad])<=timedelta(days=int(industry_rotation.load_config()['thresholds']['rotation_max_age_days'])),False)else None
 if not f:return([],{},None)
 b=list(f.get('macro_candidates',[]));d=dict(f.get(_bB,{}));g={c.get(_aa)for c in b if isinstance(c,dict)};e=None
 for a in f.get(_aQ)or():
  if not(not isinstance(a,dict)or not a.get(_aa)or a[_aa]in g):
   e=e or industry_rotation.load_config();h=a if _be in a and _aP in a else industry_rotation.to_macro_card(a,None,e);b.append({**h,'emerging':True});g.add(a[_aa])
   if a[_aa]not in d and 'revenue'in a:d[a[_aa]]=industry_rotation.to_deep_analysis(a,e)
 return(b,d,f)
def potential_ranking(rotation):
 if not rotation or not rotation.get(_bw):return
 import revenue_consensus_quarterly as company_deep_report;c=tuple('rank ticker name industry_name phase strength revenue_yoy_pct rpo_yoy_pct gross_margin_change_pp operating_margin_change_pp dilution_yoy_pct next_review_at'.split());a=[{k:f.get(k)for k in c}for f in rotation[_bw]];b=company_deep_report.load_reports(tickers=[r[_ab]for r in a])
 for e in a:
  if(d:=(b.get(e[_ab])or{}).get('orders')):e['orders']=d
 return{_ad:rotation.get(_ad),_aB:rotation.get(_aB),'records':a,_bb:'members of admitted industries; phase gate, confirmed tier first, published strength, at most five per industry','reports':b}
def _g(b):
 if not isinstance(b,dict)or _aL not in b:return
 v=b[_aL];_req(isinstance(v,dict)and set(v)=={_aO,_a3},_bf);a=v[_aO];s=v[_a3];_req(not any((type(n)is not int or not 0<=n<=9007199254740991 for n in(a,s)))and(a==0)==(s==0)and(a<=s),_bf);return{_aO:a,_a3:s}
def _r(a):
 b=set()
 for d in a:_req(isinstance((c:=(d.get(_aa)if isinstance(d,dict)else None)),str)and c.strip(),'OVERVIEW_INDUSTRY_ID_INVALID');_req((k:=c.strip())not in b,'OVERVIEW_INDUSTRY_ID_DUPLICATE');b.add(k)
 return
def build_macro_overview_output(qualified,disqualified,is_synthetic=False,deep_analyses=None,rotation=None,*,generated_at=None,rotation_history=None):
 h=generated_at if generated_at is not None else cp.utc_iso();_r(qualified);d=qualified[:5];b=qualified[5:20]
 for k,i in enumerate(d+b,1):_req(i.get(_aR)==_aX and(not isinstance((l:=i.get(_ak)),bool))and isinstance(l,int)and(l==k),'OVERVIEW_VISIBLE_RANK_INVALID')
 j=len(d);a=max(0,5-j);g=a==0 and j>=5;f=((rotation or{}).get(_aQ)if isinstance(rotation,dict)else None)or[c for c in qualified if c.get('emerging')or str(c.get(_aa)or '').startswith('emerging_sic_')];return{_au:1,'title':'TOP5產業總覽',_k:h,'horizon':'12-36M','qualified_count':j,'shortfall':a,_bc:'ADMITTED_TOP5'if g else 'SHORTFALL_NOT_QUALIFIED','publication_qualified':g and(not is_synthetic),'synthetic_contract_fixture':is_synthetic,'candidate_pool_size':len(qualified)+len(disqualified),'industries':d,**({'overflow_industries':b}if b else{}),_bB:{c[_aa]:(deep_analyses or{})[c[_aa]]for c in d+b if c.get(_aa)in(deep_analyses or{})},'data_basis':{_bb:rotation.get(_bb),_ad:rotation.get(_ad),_aB:rotation.get(_aB),'receipt_count':len(rotation.get('receipts',[]))}if rotation else None,'potential_ranking':potential_ranking(rotation),'excluded_candidates':[{_aa:c.get(_aa),_bD:c.get(_bD),_bd:c.get(_bj)}for c in disqualified],**({'shortfall_report':f'短缺通報：符合完整可查證成長率、供給瓶頸與價值鏈證據之合格產業僅 {j} 個，距 TOP5 門檻尚缺 {a} 個。依規範拒絕湊數假裝滿額。'}if a>0 else{}),**({_aQ:[{_aa:e.get(_aa),'sic':e.get('sic'),_bx:e.get(_bx),_ar:e[_ar][_ar]if isinstance(e.get(_ar),dict)else e.get(_ar),'z_score':e.get('z_score'),'breadth':e.get('breadth'),_bO:e.get(_bO),_br:e.get(_br),_aw:e.get('strength',e.get(_aw))}for e in f[:5]if isinstance(e,dict)]}if f else{}),**({_aL:m}if(m:=_g(rotation))is not None else{}),**({'rotation_history':rotation_history}if rotation_history is not None else{})}
VM_TOP20_KEY='v213:vm:top20:v1';VM_COMPANY_KEY=_bn;VM_COMPANY_DEEP_KEY='v213:vm:company-deep:v1';VM_TOP20_SCHEMA='V345_TOP20_VIEW_MODEL_V1';VM_COMPANY_SCHEMA='V345_COMPANY_VIEW_MODEL_V1';VM_COMPANY_DEEP_SCHEMA='V351_COMPANY_DEEP_VIEW_MODEL_V1';VM_COMPANY_SHARD_KEYS=(_bn,'v213:vm:company:v1:s1','v213:vm:company:v1:s2','v213:vm:company:v1:s3','v213:vm:company:v1:s4');_R=('roic','dr','fm','r2','pc');VM_BLOB_MAX_BYTES=100000;_l=3;_J='fnv1a32';COMPANY_SHARD_SAFE_PREFLIGHT_BYTES=58500;COMPANY_SHARD_HARD_LIMIT_BYTES=59500;COMPANY_SHARDS_MAX=3;OPTION_SHARD_KEYS=(_aS,'v213:options:v2:s1','v213:options:v2:s2','v213:options:v2:s3','v213:options:v2:s4');PX_WITHDRAWN='模型試算暫停：未通過橫斷面校準';_K=timedelta(days=4);_E=timedelta(days=7)
def company_shard_of(symbol,shard_count):
 h=2166136261
 for a in symbol.upper().encode():h=(h^a)*16777619&4294967295
 return(h>>16)%shard_count
def _C(a):
 c={}
 for g in OPTION_SHARD_KEYS if isinstance(a,dict)else():
  if isinstance((d:=a.get(g)),str)and d and isinstance((f:=_try(lambda:json.loads(d))),dict)and isinstance((e:=f.get(_ag)),dict):
   for t,b in e.items():
    if(h:=str(t).upper())not in c and isinstance(b,dict)and any((isinstance(b.get(p),dict)and _aj not in b[p]for p in(_aF,_aD))):c[h]=g
 return c
_L=lambda e:[e[0],e[1]]if isinstance(e,(list,tuple))and len(e)==2 and all((isinstance(x,str)for x in e))and(0<len(e[0])<=40)and(0<len(e[1])<=24)else None
_st=lambda n:re.sub('\\s*/[A-Za-z]{2,3}/?\\s*$','',n.strip())
def english_name_fallback(zh,tickers,identity,key_of,lookup=None,sec_titles=None):
 a=dict(zh);c={x.upper()for x in tickers};g=lambda n:isinstance(n,str)and 0<len(n.strip())<=40
 try:
  f={key_of(t):t.upper()for t in tickers if t.upper()not in a}
  for e in identity['symbol_shards'].values():
   for b in e[_ac]:
    if(t:=f.get(f'{b[2]}:{b[0]}'))and t not in a and g(b[4]):a[t]=[_st(b[4]),'EN']
 except(KeyError,TypeError,AttributeError,IndexError):pass
 try:
  for b in lookup[_ac]:
   if(t:=str(b['s']).upper())in c and t not in a and g(b.get('n')):a[t]=[_st(b['n']),'EN']
 except(KeyError,TypeError,AttributeError):pass
 for t in(x.upper()for x in tickers):
  if t not in a and g((d:=(sec_titles or{}).get(t))):a[t]=[n.title()if(n:=_st(d)).isupper()else n,'EN']
 return a
_a4=lambda a:a if not isinstance(a,dict)else{k:int(v)if k in('m12','m6')and isinstance(v,float)and v.is_integer()and(abs(v)<1000000000000000.0)else v for k,v in a.items()if k!='tried'and(not(k=='m6_note'and v is None))};_H=lambda b:b if not isinstance(b,dict)or not isinstance(b.get('px'),dict)else{**b,_al:_a4(b.get(_al)),'ord':_a4(b.get('ord')),'px':{'v':None,_bd:PX_WITHDRAWN},**({'cov':{**a,'px':[0,a['px'][1]]}}if isinstance((a:=b.get('cov')),dict)and isinstance(a.get('px'),list)and(len(a['px'])==2)else{})};_Y=lambda a:isinstance(a,list)and len(a)in(4,5)and(a[0]in('A','B'))and _V(a[1])and(-100<a[1]<100000)and(len(a)==4 or a[4]=='V')and all((x is None or(_V(x)and-100<x<100000)for x in a[2:4]))and((a[2]is None)==(a[3]is None))and(a[2]is None or a[2]<=a[1]<=a[3])
def compact_estimate(block):block=_H(block);b=block.get(_al)or{};a=block.get('ord')or{};e=b.get('fy');c=block.get('pp');g=block.get('pg');d=block.get('pot');f=block.get('ph');return _dv(lambda:{_al:[b['lv'],b['ccy'],b['m12']]if b.get('lv')else None,'ord':[a['lv'],a['ccy'],a['m12']]if a.get('lv')else None,'px':None,**({'rg':b['g12']}if b.get('lv')and _V(b.get('g12'))and(abs(b['g12'])<100000)else{}),**({'fy':[e[0],e[1],e[2]]}if not b.get('lv')and isinstance(e,list)and(len(e)==3)and _V(e[0])and(abs(e[0])<100000)and(e[1]in('T','Q','Y','X','M','C'))and(e[2]in('CAP','INV','MEM','STALE'))else{}),**({'pp':c[0]}if isinstance(c,list)and len(c)==2 and _V(c[0])and(0<=c[0]<=100)else{}),**({'pk':1}if block.get('pk')==1 and isinstance(c,list)and(len(c)==2)else{}),**({'pw':c[1]}if isinstance(c,list)and len(c)==2 and(type(c[1])is int)and(1<=c[1]<100)else{}),**({'pg':list(g)}if _Y(g)else{}),**({'ph':[f[0],f[1]]}if isinstance(f,list)and len(f)==2 and(f[0]in('CAP','INV','MEM'))and _V(f[1])and(-100<f[1]<100000)and _Y(g)else{}),**({'pt':[d[0],d[1]]}if isinstance(d,list)and len(d)==2 and all((isinstance(x,str)for x in d))else{}),**({'oc':{'CAP':1,'INV':2,'MEM':3}[a['hd']]}if a.get('cap')is True and a.get('lv')and(a.get('hd')in('CAP','INV','MEM'))else{})},None,(KeyError,IndexError,TypeError))
def compact_quote(row):return _try(lambda:None if row.get(_am)!='QUOTED'or not float(row['price'])>0 else{'p':float(f"{float(row['price']):.6g}"),'c':str(row['currency']),'d':str(row['asof']),**{k:round(v)if k=='mc'else round(v*100,1)for k,f in(('mc','market_cap_usd'),('r6','ret_6m'),('r1','ret_1y'))if(v:=_gj(row.get(f)))is not None},**({'on':row[_aU]}if isinstance(row.get(_aU),str)and 0<len(row[_aU])<=60 else{})})
def quote_map(price_doc,tickers,now):
 if not isinstance(price_doc,dict)or not isinstance(price_doc.get(_aC),dict)or(c:=cp.parse_utc_iso(str(price_doc.get(_k)or ''),strict_z=True))is None or(not timedelta(minutes=-5)<=now-c<=_K):return
 b={}
 for t in tickers:e=t.upper();a=price_doc[_aC].get(e);q=compact_quote(a);d=cp.parse_iso_day(q['d'])if q else None;q=q if d else None;b[e]={'nq':'QUOTE_STALE'}if q and now-datetime.combine(d,datetime.min.time(),tzinfo=c.tzinfo)>_E else{'q':q}if q else{'nq':(str(a.get(_bd)or a.get(_bc)or _aq)if isinstance(a,dict)else 'NOT_IN_PRICE_CACHE')[:40]}
 return b
def _a5(b):
 d={k:v[0]if isinstance(v,list)else v for k in _R if isinstance((v:=(b or{}).get(k)),(list,str))}
 if isinstance((a:=(b or{}).get('r2s')),list)and len(a)==3 and((c:=_try(lambda:(_d(a[1])-_d(a[2])).days))is not None):d['r2s']=[a[0],c]
 return d
_q=lambda a,*,b,c,f=None,d=None,h=None,e=None,g=None:{_ah:VM_TOP20_SCHEMA,_k:str(a[_k]),_bC:b,_am:_aq,_aA:{**{k:int(a[_aA][k])for k in('frozen_industry_layer_count','screened_symbol_count','sec_listing_identity_count','annual_two_period_sec_bound_count')},**{k:str(a[_aA][k])for k in('latest_annual_filed_at','latest_annual_period_end','sec_identity_retrieved_at',_aM)}},_ac:[{_ak:int(r[_ak]),_ab:(t:=str(r[_ab]).upper()),_aI:float(r[_aI]),_K14:str(r[_K14]),_ay:float(r[_ay]),_ai:None if r.get(_ai)is None else float(r[_ai]),_at:float(r[_at]),_as:float(r[_as]),_an:str(r[_an]),_az:str(r[_az]),_am:_aq,_bv:(l:=c.get(t))is not None,_bE:l,'name_zh':_L((f or{}).get(t)),**(h or{}).get(t,{}),**({'bd':(e or{})[t]}if(e or{}).get(t)else{}),**({'mx':j}if(j:=_a5((g or{}).get(t)))else{}),**({'est':i}if isinstance((d or{}).get(t),dict)and(i:=compact_estimate(d[t]))is not None else{})}for r in a['ranks']]}
def _y(b,c,a,f,d=None):t=str(b[_ab]).upper();e=a.get(t);return{_ab:t,_aH:str(b[_aH]),_am:_aq,_bv:e is not None,_bE:e,'name_zh':_L(f.get(t)),_ak:int(c[_ak])if c else None,_aI:float(c[_aI])if c else None,_K14:str(c[_K14])if c else None,_at:float(c[_at])if c else None,_as:float(c[_as])if c else None,**(d or{}).get(t,{}),**({_aY:str(b[_aY])}if b.get(_aY)else{}),**({_ay:float(b[_ay]),_ai:None if b.get(_ai)is None else float(b[_ai]),_an:str(b[_an]),_az:str(b[_az])}if b[_aH]==_bm else{})}
def _N(b,c):
 if not isinstance(b,dict)or not isinstance(b.get(_ac),list)or len(b[_ac])<=c:return b
 g=[r for r in b[_ac]if isinstance(r,dict)];a={};d=lambda r:r.get('cv')or str(r.get('src')or '').startswith(('REVIEWED','UNIVERSE','ID_SHARD'));e=[r for r in g if d(r)][:c]
 for r in g:
  if not d(r):a.setdefault(str(r.get('k')or ''),[]).append(r)
 while len(e)<c and any(a.values()):
  for f in list(a):
   if a[f]and len(e)<c:e.append(a[f].pop(0))
   if not a[f]:a.pop(f,None)
 return{**b,_ac:sorted(e,key=lambda r:str(r.get('s')or ''))}
_W=lambda a,b:[(c.__setitem__('sr',{k:v for k,v in d.items()if k not in b}),None if c['sr']else c.pop('sr',None))for c in a.values()if isinstance((d:=c.get('sr')),dict)]
def _A(c,b,a=_l):
 for d,k in enumerate(VM_COMPANY_SHARD_KEYS[:a]):
  c[k].pop('lk',None)
  if d==0 and b:c[k]['lk']=b
  elif d and(e:=[r for r in(b or{}).get(_ac,[])if company_shard_of(str(r.get('s','')),a)==d]):c[k]['lk']={**b,_ac:e}
def _M(d,b,g,f,a=_l):
 e=[{}for _ in range(a)]
 for t,c in b.items():e[company_shard_of(t,a)][t]={**c,**({'sr':dict(c['sr'])}if isinstance(c.get('sr'),dict)else{})}
 j={VM_COMPANY_SHARD_KEYS[i]:{**d,'route':_J,_bI:i,_bK:a,_aJ:h,'evicted':{s:r for s,r in(f or{}).items()if company_shard_of(s,a)==i}}for i,h in enumerate(e)};_A(j,g,a);return j
def build_company_view_models(report,*,report_sha256,option_index,zh_names=None,ladders=None,quotes=None,lookup=None,deep=None,metrics=None,u4=None,evicted=None,serenity=None):g=dict(report_sha256=report_sha256,option_index=option_index,zh_names=zh_names,evicted=evicted);_req((b:=_company_blobs(report,**g)),_bh);a=((ladders,quotes,lookup,deep,metrics,serenity),(ladders,quotes,lookup,None,metrics,serenity),(ladders,quotes,lookup,None,metrics,None),(ladders,quotes,None,None,metrics,serenity),(ladders,quotes,None,None,metrics,None),(ladders,quotes,lookup,None,None,None),(ladders,quotes,None,None,None,None),(ladders,None,None,None,None,None),(None,quotes,None,None,None,None));return next((d for i,j,e,h,c,f in a if(i or j or e or h or c or f)and(d:=_company_blobs(report,**g,ladders=i,quotes=j,lookup=e,deep=h,metrics=c,u4=u4 if c else None,serenity=f))),b)
def build_company_deep(report,deep,extra_tickers=None):c={str(r[_ab]).upper()for r in report['universe']}|{t.upper()for t in extra_tickers or()};b={t.upper():d for t,d in sorted((deep or{}).items())if t.upper()in c and isinstance(d,dict)and d};a=_jd({_ah:VM_COMPANY_DEEP_SCHEMA,_ad:str(report[_k])[:10],_aJ:b})if b else '';return a if a and len(a.encode())<=VM_BLOB_MAX_BYTES else ''
def _company_blobs(report,*,report_sha256,option_index,zh_names=None,ladders=None,quotes=None,lookup=None,deep=None,metrics=None,u4=None,evicted=None,serenity=None,raise_on_exceed=False):
 u=zh_names or{};j={str(r[_ab]).upper():r for r in report['ranks']};a={str(r[_ab]).upper():_y(r,j.get(str(r[_ab]).upper()),option_index,u,quotes)for r in sorted(report['universe'],key=lambda s:str(s[_ab]).upper())}
 for i,p,q in((_bt,ladders,_H),('dc',deep,None),('mx',metrics,None),('u4',u4,None),('sr',serenity,None)):
  for t,v in(p or{}).items():
   if t.upper()in a and isinstance(v,dict)and(i==_bt or v):a[t.upper()][i]=q(v)if q else v
 e={_ah:VM_COMPANY_SCHEMA,_k:str(report[_k]),_bC:report_sha256,_am:_aq,_aM:str(report[_aA][_aM])};h=_jd({**e,**({'lk':lookup}if lookup else{}),_bI:0,_bK:1,_aJ:a,**({'evicted':evicted}if evicted else{})})
 if len(h.encode())<=COMPANY_SHARD_SAFE_PREFLIGHT_BYTES:return{VM_COMPANY_KEY:h}
 g=lambda b,o=COMPANY_SHARD_SAFE_PREFLIGHT_BYTES:[k for k,v in b.items()if len(v.encode())>o]
 for f in dict.fromkeys((_l,COMPANY_SHARDS_MAX)):
  d=_M(e,a,lookup,evicted,f);c={k:_jd(m)for k,m in d.items()}
  for l in(('c6','sv','rt','vg','lc'),('fq','ue')):
   for k in g(c):_W(d[k][_aJ],l);c[k]=_jd(d[k])
  if g(c)and isinstance(lookup,dict)and isinstance(lookup.get(_ac),list):
   for n in(120,80,50):
    if len(lookup[_ac])>n:
     _A(d,_N(lookup,n),f);c={k:_jd(m)for k,m in d.items()}
     if not g(c):break
  if not g(c,COMPANY_SHARD_HARD_LIMIT_BYTES):return c
 cp.req(not raise_on_exceed,_bh);return{}
def build_view_model_lazy(report,*,report_body,option_lazy=None,zh_names=None,ladders=None,extras=None,quotes=None,lookup=None,deep=None,badges=None,metrics=None,split=False,u4=None,evicted=None,serenity=None,deep_extra=None):
 try:
  e=_sha256(report_body);c=_C(option_lazy);u8=lambda v:_try(lambda:(_jd(v).encode(_ao),True)[1],False,Exception);cm=lambda m:(m if m and u8(m)else{mk:mv for mk,mv in m.items()if u8({mk:mv})}or None)if isinstance(m,dict)else(m if m is None or u8(m)else None);extras,ladders,quotes,badges,metrics,zh_names,u4,evicted,serenity,deep=(cm(x)for x in(extras,ladders,quotes,badges,metrics,zh_names,u4,evicted,serenity,deep));ps={'pst':extras['pst']}if isinstance(extras,dict)and 'pst'in extras else None
  if not(a:=build_company_view_models(report,report_sha256=e,option_index=c,zh_names=zh_names,ladders=ladders,quotes=quotes,lookup=lookup,deep=None if split else deep,metrics=metrics,u4=u4,evicted=evicted,serenity=serenity)):return{}
  if split and(d:=build_company_deep(report,deep,extra_tickers=deep_extra)):a[VM_COMPANY_DEEP_KEY]=d
  f=None if deep and(not split or not a.get(VM_COMPANY_DEEP_KEY))and(not any(('"dc":'in b for b in a.values())))else badges;return next(({VM_TOP20_KEY:i,**a}for k,g,l,j,h in((ladders,extras,quotes,f,metrics),(ladders,{k:extras[k]for k in('gt20','pst')if k in extras}if isinstance(extras,dict)and 'gt20'in extras else None,quotes,f,metrics),(ladders,ps,quotes,f,metrics),(ladders,ps,quotes,None,metrics),(None,ps,quotes,None,metrics),(None,ps,quotes,None,None),(None,ps,None,None,None))if len((i:=_jd({**_q(report,b=e,c=c,f=zh_names,d=k,h=l,e=j,g=h),**(g or{})})).encode(_ao))<=VM_BLOB_MAX_BYTES),{})
 except Exception:return{}
_a0=21;_X=26;WEEKLY_HORIZON=7;MONTHLY_HORIZON=30;_m=900;_F=((_a8,('AccountsReceivableNetCurrent','ReceivablesNetCurrent','AccountsReceivableNet')),('ifrs-full',('CurrentTradeReceivables','TradeAndOtherCurrentReceivables')));_G='CostOfGoodsAndServiceExcludingDepreciationDepletionAndAmortization';_v=lambda e,d,n:None if len((f:=[_n(c)for c in e[-(n+1):]]))<n+1 or any((x is None for x in f))else round(statistics.stdev([math.log(b/a)for a,b in zip(f,f[1:])])*math.sqrt(d)*100,1)
def _O(d,c,*,a=None):
 e=c.upper();b=a[e]if a is not None and e in a else _w(lambda:json.loads((Path(d)/'data/cache/universe_prices/bars'/cp.bar_cache_name(e)).read_text(_ao)),())
 if a is not None and e not in a and isinstance(b,list):a[e]=b
 return[r[1]for r in b if isinstance(r,list)and len(r)>=2]if isinstance(b,list)else[]
def quote_currency(symbol,row_ccy=None,shards=None):import build_price_shards as yts;i=symbol.upper();d='.'+i.rsplit('.',1)[1]if '.'in i else '';f,g=yts.SUFFIX_MARKET_CURRENCY.get(d,(None,None))if d else('US','USD');a=i.rsplit('.',1)[0];c=((shards or{}).get(f)or{}).get(_ac)or{}if d else{};e=next((r[3]for k in(a,a.replace('-',' '))if isinstance((r:=c.get(k)),list)and len(r)>3 and r[3]),None)or next((r[3]for k,r in c.items()if f=='EUROPE'and k.endswith('|'+a)and isinstance(r,list)and(len(r)>3)and r[3]),None);b=str(row_ccy or e or g or '').strip();return(h,0.01)if(h:={'GBp':'GBP','GBX':'GBP','GBx':'GBP','ZAc':'ZAR','ZAC':'ZAR','ILA':'ILS'}.get(b))else(b.upper(),1.0)if len(b)==3 and b.isalpha()else None
def hv_blocks(root,prices,tickers,*,bars_cache=None):
 i={};g=(prices or{}).get(_aC)or{};f=_w(lambda:json.loads((Path(root)/'data/cache/price_shards_latest.json').read_text(_ao))['shards'],{})
 for t in(x.upper()for x in tickers):
  try:
   a=g.get(t)if isinstance(g.get(t),dict)else{};d=_O(root,t,a=bars_cache);h=_v(d,252,_a0);e='D';b=_n(d[-1])if d else None
   if h is None and _n(a.get('hv30')):h=round(float(a['hv30']),1)
   if h is None:h=_v([c for _,c in a.get(_aZ)or[]],52,_X);e='W'
   if h is None:continue
   if a.get(_am)=='QUOTED'and _n(a.get('price')):b=_n(a['price'])
   elif b is None and a.get(_aZ):b=_n(a[_aZ][-1][1])
   if b is not None and(j:=quote_currency(t,a.get('currency'),f)):i[t]={'hv':h,'b':e,'p':float(f'{b*j[1]:.6g}'),'c':j[0]}
  except Exception:pass
 return i
def hv_cycle(block,days):return None if not block else['hv',days,block['hv'],block['p'],block['c'],float(f"{block['p']*math.exp(-(m:=(block['hv']/100*math.sqrt(days/365)))):.5g}"),float(f"{block['p']*math.exp(m):.5g}"),block['b']]
def _I(f,q,i):
 f=sorted({(e,v)for e,v in f if v>0});q=sorted({(e,v)for e,v in q if v>0});c=[]
 if q and(h:=next((v for e,v in q if 350<=(_d(q[-1][0])-_d(e)).days<=380),None)):c.append([round((q[-1][1]/h-1)*100,1),'Q',q[-1][0]])
 if len(f)>=2 and 350<=(_d(f[-1][0])-_d(f[-2][0])).days<=380:c.append([round((f[-1][1]/f[-2][1]-1)*100,1),'A',f[-1][0]])
 if f and len((d:=q[-4:]))==4 and all((75<=(_d(b[0])-_d(a[0])).days<=110 for a,b in zip(d,d[1:])))and(_d(d[-1][0])>_d(f[-1][0])):c.append([round((sum((v for _,v in d))/f[-1][1]-1)*100,1),'T',d[-1][0]])
 return max(c,key=lambda g:(g[2],'TAQ'.index(g[1])))if c else None
_Z=lambda a:_w(lambda:next(([round(float(a[k])*100,1),b,str(a['latest_month'])]for k,b in(('monthly_yoy','M'),('ytd_yoy','C'))if _j(a.get(k))and abs(a[k])<100000),None));_a1=lambda r:_w(lambda:(str(r['asOfDate']),float(r['reportedValue']['raw'])))
def _rows(series,key):return sorted((x for r in(series or{}).get(key)or[]if(x:=_a1(r))is not None))
def _S(b,k):
 d={};q=_rows(b,'quarterlyTotalRevenue');a=_rows(b,'annualTotalRevenue')
 if(o:=_I(a,q,k)):d['y']=o
 m=_rows(b,'quarterlyAccountsReceivable');l=_rows(b,'annualAccountsReceivable')
 if m and q and((dict(q).get(m[-1][0])or 0)>0):d['d']=[round(m[-1][1]/(dict(q)[m[-1][0]]*4)*365,1),'Q',m[-1][0]]
 elif l and a and((dict(a).get(l[-1][0])or 0)>0):d['d']=[round(l[-1][1]/dict(a)[l[-1][0]]*365,1),'A',l[-1][0]]
 n=dict(_rows(b,'quarterlyOperatingCashFlow'));h=dict(_rows(b,'quarterlyCapitalExpenditure'));g=[e for e,_ in q[-4:]]
 if len(g)==4 and all((e in n and e in h for e in g))and(sum((v for _,v in q[-4:]))>0):d['f']=[round(sum((n[e]+h[e]for e in g))/sum((v for _,v in q[-4:]))*100,1),'Q',g[-1]]
 elif a and a[-1][0]in(j:=dict(_rows(b,'annualFreeCashFlow')))and(a[-1][1]>0):d['f']=[round(j[a[-1][0]]/a[-1][1]*100,1),'Y',a[-1][0]]
 r=_rows(b,'quarterlyOperatingIncome');p=dict(_rows(b,'quarterlyStockholdersEquity'));i=dict(_rows(b,'quarterlyCashAndCashEquivalents'));f=_rows(b,'quarterlyTotalDebt')
 if len((c:=[e for e,_ in r[-4:]]))==4 and c[-1]in p and(c[-1]in i)and f and(f[-1][0]<c[-1])and((_d(c[-1])-_d(f[-1][0])).days<=400)and((s:=(f[-1][1]+p[c[-1]]-i[c[-1]]))>0):d['r']=[round(sum((v for _,v in r[-4:]))*0.79/s*100,1),'D',c[-1]]
 return d
def _U(c,f,g,a):
 import revenue_consensus_quarterly as m;e=[]
 for i,d in f:
  for h in d:
   b={}
   for r in((((c.get('facts')or{}).get(i)or{}).get(h)or{}).get('units')or{}).get(g)or[]:
    if isinstance(r,dict)and r.get('form')in m.FORMS and r.get(_c)and isinstance(r.get(_u),(int,float))and((_aK in r)==a)and((k:=(r.get(_aK,''),r[_c]))not in b or str(r.get(_an))>=str(b[k].get(_an))):b[k]=r
   if b:e.append(list(b.values()))
 return sorted(e,key=lambda j:max((r[_c]for r in j)),reverse=True)
def sec_annual(facts):import revenue_consensus_quarterly as m;a=max(((''.join(()),b[-1][0],{_c:b[-1][0],'revenue':b[-1][1],'prior':b[-2][1]})for d in(m._cands(facts,_al,True)if facts else())if len((b:=sorted(((r[_c],r[_u])for r in d if m._fy(r)and r[_u]>0))))>=2 and 350<=(_d(b[-1][0])-_d(b[-2][0])).days<=380),key=lambda c:c[1],default=None);return{**a[2],'ccy':m.unit_of(facts)}if a and facts else None
def _a2(a,c):import revenue_consensus_quarterly as m;b=(m._cands(a,_al,True)or[[]])[0]if a else[];y=_I([(r[_c],r[_u])for r in b if m._fy(r)],[(r[_c],r[_u])for r in b if 80<=(_d(r[_c])-_d(r[_aK])).days<=100],c)if b else None;return y if y and(c-_d(y[2])).days<=_m else None
yoy_alt=lambda facts,series,tw_rec,today:_Z(tw_rec)or _a2(facts,today)or(_S(series,today).get('y')if series else None)
def _a6(a,C,l,*,b=None):
 import revenue_consensus_quarterly as m;h={}
 if not a or not((a.get('facts')or{}).get(_a8)or(a.get('facts')or{}).get('ifrs-full')):return h
 C=C or{};b=b if b is not None else m.unit_of(a);f=m._cands(a,_al,True,unit=b);A=f[0]if f else[];K=[(r[_c],r[_u])for r in A if m._fy(r)];O=[(r[_c],r[_u])for r in A if 80<=(_d(r[_c])-_d(r[_aK])).days<=100]
 if(y:=_I(K,O,l))and(l-_d(y[2])).days<=_m:h['y']=y
 if(c:=next((t for i in f if(t:=m._ttm(i))is not None),None))and c[0]>0:
  B=c[1];p=lambda t:t is not None and abs((_d(t[1])-_d(B)).days)<=m.TTM_SAME_PERIOD_DAYS
  if(N:=next((t for i in m._cands(a,'ni',True,unit=b)if p((t:=m._ttm(i)))),None)):h['n']=[round(N[0]/c[0]*100,1),'T',B]
  elif(o:={r[_c]:r[_u]for i in reversed(f)for r in reversed(i)if m._fy(r)and r[_u]>0})and(q:={r[_c]:r[_u]for i in m._cands(a,'ni',True,unit=b)for r in i if m._fy(r)and r[_c]in o}):e=max(q);h['n']=[round(q[e]/o[e]*100,1),'A',e]
  if not isinstance(C.get('gm'),list):
   z=next((t for i in _U(a,((_a8,(_G,)),),b,True)if p((t:=m._ttm(i)))),None);D=next((t for i in m._cands(a,'oi',True,unit=b)if p((t:=m._ttm(i)))),None);s=next((t for i in m._cands(a,'pre',True,unit=b)if p((t:=m._ttm(i)))),None)
   if(g:=next(([round(v/c[0]*100,1),k,B]for v,k in((c[0]-z[0]if z else None,'X'),(D[0]if D else None,'O'),(s[0]if s else None,'P'))if v is not None),None)):h['g']=g
  if not isinstance(C.get('roic'),list)and(w:=next(iter(m._cands(a,'assets',False,unit=b)),None)):
   x=(n:=max(w,key=lambda r:r[_c]))[_c];j=lambda k:next((r[_u]for i in m._cands(a,k,False,unit=b)for r in i if r[_c]==x),None)
   def u(k):return next((t for i in m._cands(a,k,True,unit=b)if(t:=m._ttm(i))is not None and abs((_d(t[1])-_d(x)).days)<=m.TTM_ALIGN_DAYS),None)
   J=j('eq');F=j('cash')or 0.0;L=j('debt_lt');G=(j('debt_cur')or 0.0)+L if L is not None else j('debt_tot')or 0.0;D=u('oi');s=u('pre');H=None if J is None else G+J-F
   if D is None and s is not None and H and(H>0):h['r']=[round(s[0]*(1-m.TAX_DEFAULT)/H*100,1),'E',x]
   elif D is not None and H is not None and(H<=0)and(n[_u]>0):h['r']=[round(D[0]*(1-m.TAX_DEFAULT)/n[_u]*100,1),'S',x]
 if not isinstance(C.get('fm'),list)and(d:=sorted((r for r in next(iter(m._cands(a,'cfo',True,unit=b)),[])if m._fy(r)),key=lambda r:r[_c]))and(I:=next((r for r in next(iter(m._cands(a,'capex',True,unit=b)),[])if m._fy(r)and r[_c]==d[-1][_c]),None))and(E:=next((v for e,v in K if e==d[-1][_c]),None))and(E>0)and((l-_d(d[-1][_c])).days<=_m):h['f']=[round((d[-1][_u]-I[_u])/E*100,1),'Y',d[-1][_c]]
 if not isinstance(C.get('pc'),list)and(M:=_U(a,_F,b,False))and c and(c[0]>0)and(E:=next((t for i in f if(t:=m._ttm(i,(n:=max(M[0],key=lambda r:r[_c]))[_c]))is not None),None))and(E[0]>0)and(n[_u]>=0)and(abs((_d(E[1])-_d(n[_c])).days)<=100):h['d']=[round(n[_u]/E[0]*365,1),'T',n[_c]]
 return h
def add_yahoo_caps(quotes,prices,fund):
 for t,v in(quotes or{}).items():
  q=v.get('q')if isinstance(v,dict)else None;a=(fund or{}).get(t);c=((prices or{}).get(_aC)or{}).get(t)
  if q and 'mc'not in q and a and isinstance(c,dict)and(b:=max(((d[-1][0],d[-1][1])for d in(_rows(a,'quarterlyOrdinarySharesNumber'),_rows(a,'annualOrdinarySharesNumber'))if d and d[-1][1]>0),default=None))and(e:=_n(c.get('price_usd'))):q['mc'],q['ms']=(round(e*b[1]),'Y')
 return quotes
adr_parents=lambda root:_w(lambda:{str(v['adr']).upper():str(k).upper()for k,v in json.loads((Path(root)/_bg).read_text(_ao))['listings'].items()if str(k).upper().endswith(('.TW','.TWO'))},{})
def build(universe,index,mx_all,fund,tw,today,load=None,parents=None,fx=None):
 import revenue_consensus_quarterly as m;j={}
 for g in universe:b=str(g[_ab]).upper();cp.try_do(lambda:((f:=((mx_all or{}).get(b)or{})),(e:=(f.get('xs')if isinstance(f.get('xs'),list)and len(f['xs'])==7 else None)),[((d:=l),(r:=n),(p:=o))for l,(n,o)in((g.get(_aH)==_bm,index.get(b,(None,None))),)],(a:=_w(lambda:m._load_facts_with(p,load))),(u:=(m.unit_of(a)if a else 'USD')),(h:={**(_S(fund[b],today)if(fund or{}).get(b)else{}),**(_a6(a,f,today,b=u)if a else{})}),h.__setitem__('y',t)if(t:=_Z((tw or{}).get(b)or(tw or{}).get((parents or{}).get(b,''))))is not None else None,(i:={'y':d or(e is not None and _j(e[5])),'n':d and g.get(_ai)is not None or(e is not None and _j(e[6])),'g':isinstance(f.get('gm'),list)or(e is not None and _j(e[4])),'r':isinstance(f.get('roic'),list)or(e is not None and _j(e[0])),'f':isinstance(f.get('fm'),list)or(e is not None and _j(e[3])),'d':isinstance(f.get('pc'),list)}),(q:={k:v for k,v in h.items()if not i.get(k)}),q.__setitem__('x',[u,c[_bG],str(c[_ad])[:10],str(c.get('source')or '')[:40]])if a and isinstance(f.get('fcf'),list)and(u!='USD')and isinstance((c:=((fx or{}).get(u)or{})).get(_bG),(int,float))and c.get(_ad)else None,j.__setitem__(b,q)if q else None),lambda:None,Exception)
 return j
macro_builder=sys.modules[__name__]
