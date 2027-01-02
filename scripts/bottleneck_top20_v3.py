import json,math,re,statistics,sys;from datetime import date,datetime,timedelta,timezone;from pathlib import Path;from urllib.parse import urlparse
ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT/'scripts'))
import core_primitives as cp;_PC=cp.py_cat();_Q=_PC['os_bt3'].split('\t');_S7,_S8,_S9,_E0,_E1,_S12=(_Q[i].split(',')for i in range(7,13))
_AM,_L,_g,_z,_r,_ak,_q,_K,_G,_Q0,_P,_B,_F,_J,_ah,_ai,_ag,_ae=_S12[3:21]
_A,_C,_D,_E,_H,_I,_M,_N,_O,_R,_S,_T,_U,_V,_W,_X,_Y,_Z,_a,_b,_c,_e,_f,_h,_i,_j,_k,_m,_n,_p,_t,_v,_w,_x,_y,_aj,_al='currency','fundamentals','id','leopold','facts','revenue_yoy_prev','ALL_STOCK','CASH','CLOSED','chain_rank','filing','flags','form','gross_margin_change','rank','role','rpo_yoy','units','val','end','symbol','filed','kind','status','layer','source_url','entries','revenue_yoy','review_by','unit','score','source_date','start','MIXED','PENDING','long_weight','shares_yoy'
LAYERS,_leopold_path,SERENITY,TICKERS,COMPANYFACTS=ROOT/_Q[0],lambda:ROOT/_Q[1],ROOT/_Q[2],ROOT/_Q[3],_Q[4]
REVENUE_TAGS,GROSS_TAGS,COST_TAGS,RPO_TAGS,SHARES_TAGS,DILUTED_SHARES_TAG=cp.REVENUE_TAGS,cp.GROSS_TAGS,cp.COST_TAGS,cp.RPO_TAGS,cp.SHARES_TAGS,cp.DILUTED_SHARES_TAG
DEI_COVER_MAX_LAG_DAYS,TOP_N,MAX_PER_LAYER,DEFAULT_CHAIN_WEIGHTS,CHAIN_WEIGHT_FALLBACK,FUND_WEIGHT_CAP,FUND_LEAD_MAX,STALE_13F_DAYS,TRIM_FACTOR,HEDGE_FACTOR,TRIM_CUT,HEDGE_RATIO=105,20,5,{1:1.,2:1.,3:.85,4:.9,5:.8,6:.6,7:.5},.6,.3,.3,200,.5,.75,.5,.5
utc_now,iso,load_json=lambda:cp.utc_now(floor_sec=True),cp.utc_iso,lambda p:json.loads(p.read_bytes().decode());_utd=lambda:datetime.now(timezone.utc).date()
clip=lambda v,lo,hi:0. if v is None or not math.isfinite(v)else max(0.,min(1.,(v-lo)/(hi-lo)))
_fact_revision_key,_fact_operand,_latest_facts,_canonical_day,_near=cp.fact_revision_key,cp.fact_operand,cp.latest_facts,cp.canonical_day,cp.near_period
_iso_end,_finite,_req,_try=lambda r:_canonical_day(r.get(_b)),lambda v:cp.finite_float(v,allow_str=True),cp.req,cp.try_do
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
   o={r[_w]:r for r in a.values()if not r.get('derived')and r.get(_w)}
   for m,p in cp.derive_q1_candidates(a,l,d,f).items():
    if(ac:=p[_a])>0:
     z,q2=_near(a,m,91),o.get(date.fromordinal(i(m)+1).isoformat());w=[v for v in(z[_a]if z else None,q2[_a]if q2 else None)if v is not None and v>0]
     if not w or any(lo*nb<=ac<=hi*nb for nb in w):a[m]=p
  a.update(cp.derive_ytd_gap_candidates(a,l,j,n,d,f))
  if len(a)>=(2 if tags in(GROSS_TAGS,COST_TAGS)else 5):g.append((f'{c}:{x}',f,a))
 if len(g)<=1:return(g[0][0],g[0][2])if g else(None,{})
 ab=date.fromordinal(max(i(max(s))for _,_,s in g)-100).isoformat();t=[(nm,u,s)for nm,u,s in g if max(s)>=ab]
 y=lambda s,u:bool(cp.quarters_of({e:r[_a]for e,r in s.items()if r.get(_p)==u},max(s)));nw=max((max(s)for n,_,s in t if'Including'not in n),default='')
 nm,_,ae=t[0]if len(t)==1 else max(t,key=lambda it:(it[1]=='USD',y(it[2],it[1]),(cp.ttm_sum(it[2])or 0.)*(.5 if'Including'in it[0]and nw>=max(it[2])else 1.),-g.index(it)));return nm,ae
def _instant_series(facts,tags):
 for h,i in tags:
  for f,d in facts.get(_H,{}).get(h,{}).get(i,{}).get(_Z,{}).items():
   a=set();b={r[_b]:r for r in _latest_facts(d,duration=False,conflicted_ends=a,sort_output=False)}
   for r in d:
    if not isinstance(r,dict)or not _iso_end(r)or r.get(_e)is not None or r[_b]in a or(v:=cp.finite_float(r.get(_a)))is None:continue
    if(c:=b.get(r[_b]))is not None and c[_e]is not None:continue
    g={**r,_e:None}
    if c is not None and c[_a]!=v:b.pop(r[_b]);a.add(r[_b])
    else:b[r[_b]]=max(c,g,key=_fact_revision_key)if c else g
   if b:return f'{h}:{i}',[{**b[e],_p:f}for e in sorted(b)]
 return None,[]
def _d(x):a,k=min((abs(x*q/p-1),p/q)for p in range(1,21)for q in range(1,21)if p!=q)if x and x>0 else(1,1);return k if a<=.02 and abs(math.log(k))>=math.log(1.15)else None
def _by_end(facts,tag,dur=None):
 a,od={},cp._day_ord
 for r in sorted((r for b in facts.get(_H,{}).get(tag[0],{}).get(tag[1],{}).get(_Z,{}).values()for r in b if isinstance(r,dict)),key=lambda r:str(r.get(_e,''))):
  if(cp.finite_float(r.get(_a))or 0)>0 and _canonical_day(r.get(_b))and(not dur or _canonical_day(r.get(_w))and dur[0]<=od(r[_b])-od(r[_w])<=dur[1]):a.setdefault(r[_b],[]).append(r)
 return a
_l=lambda rs:rs[len(rs)-1][_a]/rs[0][_a]if rs and str(rs[len(rs)-1].get(_e))>str(rs[0].get(_e))else None
def split_adjusted_shares(facts,latest,events=()):
 od,k,g,a,f,o=cp._day_ord,1.,'','',False,lambda n:f'{n//10000:04d}-{n//100%100:02d}-{n%100:02d}';i,c,s,t,q=map(_by_end,[facts]*5,(SHARES_TAGS[0],DILUTED_SHARES_TAG,*cp.SPLIT_TAGS),(0,(80,100),(80,100),0,0))
 m=lambda sr,en,lo,hi:min((e for e in sr if lo<=od(en)-od(e)<=hi),key=lambda e:abs(od(en)-od(e)-365),default=None);d1=min((e for e in i if 0<=od(e)-od(latest)<=DEI_COVER_MAX_LAG_DAYS),default=None)
 d0,w0=d1 and m(i,d1,300,430),latest in c and m(c,latest,345,385);dr,wr=i[d1][-1][_a]/i[d0][-1][_a]if d0 else None,c[latest][-1][_a]/c[w0][0][_a]if w0 else None
 lo,hi=(d0,d1)if d0 else(w0,latest);h=[e for e in events if lo and lo<o(e[0])<=hi];r=math.prod(e[1]/e[2]for e in h)
 if w0 and(kd:=_d(_l(c[w0]))):
  p=[_l(s.get(w0)),_l(t.get(w0)),*(x[-1][_a]for x in q.values()),h and r]
  if kd<1 or any(x and abs(x/kd-1)<=.025 for x in p)or not s and dr and abs(dr/kd-1)<=.08:k,g,a,f=kd,c[w0][-1][_e],c[w0][0][_e],True
 for x in q.values()if k==1 and lo else():
  if(kt:=_d(x[-1][_a]))and lo<x[-1][_b]<=hi and any(y and abs(y/kt-1)<=.12 for y in(dr,wr)):k,g,a=kt,x[-1][_b],x[-1][_b]
 if k==1 and h and r!=1 and(dr or wr)and(r<1 or max(dr or 0,wr or 0)>=.75*r):k,g=_d(r)or r,o(min(e[0]for e in h));a=g
 n=[(sr[e1][-1][_a],sr[e0][-1][_a]*qv,b)for sr,e1,e0,qv,b in((i,d1,d0,k if d0 and(d0<=a if f else d0<a)else 1,_S7[0]),(c,latest,w0,k if w0 and str(c[w0][-1].get(_e))<g else 1,_S7[1]))if e0]
 (o1,d),o0=max((x[0],x[2])for x in n)if n else(0,None),n[0][1]if len(n)>1 and(n[1][0]<n[0][0]or n[1][0]==n[0][0]<.95*n[1][1])else max((x[1]for x in n),default=1);sy=o1/o0-1 if n else None
 if k!=1:return sy,d,[_S7[2]if k>1 else _S7[3]]
 return(None,None,[_S7[4]])if sy is not None and sy<=-.4 else(sy,d,[])
def _wk_yoy(cur,ago):
 d=[cp._day_ord(r[_b])-cp._day_ord(r[_w])+1 if cp.canonical_day(r.get(_w))and cp.canonical_day(r.get(_b))else 0 for r in(cur,ago)]
 return cur[_a]/ago[_a]*(d[1]/d[0]if all(80<=x<=105 for x in d)and abs(d[0]-d[1])>=5 else 1.)-1
def sec_fundamentals(ticker,cik,facts,*,revenue_series=None,split_events=()):
 af,a=revenue_series if revenue_series is not None else _quarter_series(facts,REVENUE_TAGS)
 if not a or not(w:=_near(a,c:=max(a),364))or not(w[_a]>0):return
 tot=cp.scan_unit_quarter_buckets(facts.get(_H,{}).get('us-gaap',{}).get('Revenues',{}).get(_Z,{}).get(a[c].get(_p),[]),'')[0]
 if len(tot)<5 and c in tot and tot[c][_a]>1.02*a[c][_a]:return
 p,h,o=cp._day_ord,a[c],_near(a,c,91);n=_near(a,o[_b],364)if o else None;ae,v=_wk_yoy(h,w),_wk_yoy(o,n)if o and n and n[_a]>0 else None
 l,u,f=_quarter_series(facts,GROSS_TAGS)[1],_quarter_series(facts,COST_TAGS)[1],_instant_series(facts,RPO_TAGS)[1]
 sm=lambda s,e:e in s and not((i:=s[e].get(_w))and(j:=a[e].get(_w))and abs(p(i)-p(j))>10)
 gs=lambda en:None if not en or en not in a or sm(l,en)and cp.is_synthetic_full_gm(l[en][_a],a[en][_a],sm(u,en)and cp.pos_float(u[en][_a])is not None)else cp.gross_margin_from(a[en][_a],l[en][_a]if sm(l,en)else None,u[en][_a]if sm(u,en)else None)
 gm,k=gs(c),gs(w.get(_b));fn=len(f);fl0=f[fn-1]if fn else None
 x,b=(fl0[_a]/ad[len(ad)-1][_a]-1,ad[len(ad)-1])if fn>=2 and(ad:=[r for r in f if abs(p(fl0[_b])-p(r[_b])-365)<=45])and ad[len(ad)-1][_a]>0 else(None,None)
 x=x if x is None or fl0[_a]>=.03*(cp.ttm_sum(a,c,125)or 4*h[_a])else None;m,j,i=split_adjusted_shares(facts,c,split_events);ac=cp.quarters_of({e:r[_a]for e,r in a.items()if r.get(_p)==h[_p]},c);y,d=facts.get(_H)or{},{}
 if any(q in y and tg in y[q]for q,tg in cp.FL_TAGS):
  g=sum(q['revenue']for q in ac)if ac else cp.ttm_sum(a,c,125);aa,ab,z=(cp.ttm_sum(_quarter_series(facts,tg)[1],c,125)for tg in(cp.CFO_TAGS,cp.CAPEX_TAGS,cp.FL_TAGS));t=max(0.,abs(z)-.05*g)if z is not None and g and g>0 else 0.
  if aa is not None and(ab is not None or z is not None):d['fcf_ttm']=aa-abs(ab or 0.)-t
  if t>0:d[_T]=[_S7[5]]
 return{'source':_PC['s1'],_j:COMPANYFACTS.format(cik=cik),'revenue_tag':af,'quarter':h.get('fp'),'quarter_end':h.get(_b),_e:h.get(_e),_U:h.get(_U),'revenue':h[_a],'revenue_unit':h[_p],_m:ae,_I:v,'revenue_operands':h.get('operands',[_fact_operand(h,h[_p])]),'gross_margin':gm,_V:gm-k if gm is not None and k is not None else None,_Y:x,_al:m,'shares_basis':j,'shares_flags':i,'rpo':fl0[_a]if fl0 else None,'rpo_unit':fl0[_p]if fl0 else None,'rpo_end':fl0[_b]if fl0 else None,'rpo_filed':fl0[_e]if fl0 else None,'rpo_prior_filed':b[_e]if b else None,'rpo_prior':b[_a]if b else None,'rpo_prior_end':b[_b]if b else None,**({_PC['s6']:ac}if ac else{}),**d}
def capture_score(fund):
 if not fund:return 0.,{}
 c,e=fund.get(_m),fund.get(_I);a={_m:(12,clip(c,0.,1.)if c is not None else None),_S9[4]:(6,clip(c-e,-.2,.3)if c is not None and e is not None else None),_S9[5]:(6,clip(fund.get(_V),-.05,.1)if fund.get(_V)is not None else None),_S9[6]:(6,clip(fund.get(_Y),0.,.5)if fund.get(_Y)is not None else None)}
 b=sum(w for w,v in a.values()if v is not None);return(30*sum(w*v for w,v in a.values()if v is not None)/b if b else 0.),{k:round(w*v,2)for k,(w,v)in a.items()if v is not None}
def chain_weights(ld):
 b=dict(DEFAULT_CHAIN_WEIGHTS)
 for k,v in(ld.get(_ae)if isinstance(ld,dict)and isinstance(ld.get(_ae),dict)else{}).items():
  if(a:=_try(lambda k=k,v=v:(int(k),_finite(v)),None,(TypeError,ValueError)))and a[0]in b and a[1]is not None and 0.<=a[1]<=1.:b[a[0]]=a[1]
 return b
_u=lambda v:_try(lambda:date.fromisoformat(str(v)[:10]),None,(TypeError,ValueError))
def direction_factor(pos):
 p=pos or{};a,e,d,lv=(_finite(p.get(k))for k in _S9[:4]);c,b=a is not None and e is not None and a>0 and e/a<=-TRIM_CUT,d is not None and lv is not None and lv>0 and d>=HEDGE_RATIO*lv
 return(TRIM_FACTOR if c else 1.)*(HEDGE_FACTOR if b else 1.),([*(['TRIM']if c else[]),*(['HEDGED']if b else[])])
effective_13f_weight=lambda pos,fl,now:(0.,None)if not pos else(0.,'STALE_13F')if(a:=_u((fl or{}).get('period')))is not None and(now.date()-a).days>STALE_13F_DAYS else(max(0.,_finite(pos.get(_aj))or 0.)*min(1.,(1. if(f:=_finite(pos.get(_PC['sg'])))is None else clip(f,0.,1.))*direction_factor(pos)[0]),None)
fund_lead_part=lambda w:FUND_LEAD_MAX*math.sqrt(clip(w,0.,FUND_WEIGHT_CAP))
def layer_fund_weight(rows,fl,now):ps=[a for r in rows if(a:=r.get(_E))];return sum(_finite(p.get(_aj))or 0. for p in ps),sum(effective_13f_weight(p,fl,now)[0]for p in ps)
company_lead=lambda pos,fl,now:fund_lead_part(effective_13f_weight(pos,fl,now)[0])*20 if pos else 0.
NO_QUOTE={'price_state':'NO_QUOTE',_PC['s0']:True,'source_rights':_S8[0]}
def build(fetch,now,with_news=False,*,ciks=None,fundamentals=None,leopold=None):
 o=load_actions(today=now.date());ad,af=pending_targets(o),public_notes(o,asof=now.date());a=cp.apply_pool(ROOT,load_json(LAYERS));ak,by=a['layers'],chain_weights(a)
 q={m[_c].upper():m[_W]for m in(cp.load(ROOT)or{'members':[]})['members']};aq=leopold if leopold is not None else(cp.safe_read_json(L)if(L:=_leopold_path()).exists()else None)or{'positions':[],_S:None}
 bd={r['ticker']:r for r in aq['positions']if r.get('ticker')}if aq.get('refresh_status')!='PARTIAL'else{};bm=cik_index()if ciks is None else ciks
 fundamentals=fundamentals or(lambda s,c:sec_fundamentals(s,c,f)if(f:=_try(lambda:json.loads(fetch(COMPANYFACTS.format(cik=c))),None))else None);b,au,g,t,aa={},aq.get(_S),[],[],[]
 for l in ak:
  for c in l['capturers']:
   if(h:=c[_c])in b:continue
   bp=bm.get(h)if'.'not in h else None;b[h]={_c:h,'name':c.get(_X),_i:l[_D],_X:c[_X],'role_zh':c.get('role_zh'),'role_source':{'url':c[_j],'date':c[_v]},_C:fundamentals(h,bp)if bp else None,'market':dict(NO_QUOTE)if bp else None,_E:bd.get(h),**({_F:af[h]}if h in af else{})}
 for l in ak:
  ag=[c for c in b.values()if c[_i]==l[_D]];fs=[c[_C]for c in ag if c[_C]];bg,aw=[f[_m]for f in fs if f.get(_m)is not None],[f[_m]-f[_I]for f in fs if f.get(_m)is not None and f.get(_I)is not None]
  be,fw=layer_fund_weight(ag,au,now);bk,a4=statistics.median(bg)if bg else None,statistics.median(aw)if aw else None
  g.append({_D:l[_D],'name_zh':l['name_zh'],'chain':l['chain'],_R:l[_R],_ah:l[_ah],_ai:l.get(_ai),'heat':round(10*clip(bk,0.,.8)+5*clip(a4,-.15,.25)+5*clip(fw,0.,.3),2),_ag:round(35*by.get(l[_R],CHAIN_WEIGHT_FALLBACK)+25*clip(fw,0.,.4)+20*clip(a4,-.15,.25),1),'companies':len(ag),_PC['s7']:bk,_PC['s8']:a4,'fund_13f_weight':round(be,4),_PC['s9']:round(fw,4)})
 a5={r[_D]:r['heat']for r in g};g.sort(key=lambda r:-r[_ag])
 for rk,r in enumerate(g,1):r[_W]=rk
 for c in b.values():
  ca={_F:c[_F]}if _F in c else{}
  if(ao:=ad.get(c[_c]))is not None:aa.append({_c:c[_c],'reasons':[_S8[1]],'reason_zh':_PC['sa'],'acquirer':ao[_z],_f:ao[_f],'ratio':ao[_G],_B:ao[_B],_j:ao[_j],**ca});continue
  n=c[_C]or{};a1,y=n.get(_al),[]if c['market']else[_S8[2]]
  if a1 is not None and a1>=.2:y.append(_S8[3])
  if y:aa.append({_c:c[_c],'reasons':y,**ca});continue
  ac,bn=capture_score(c[_C]);at,lh=company_lead(c[_E],au,now),a5.get(c[_i],0);bc=0 if a1 is None else 4 if a1>.15 else 2 if a1>.05 else 0
  c.update(long_term_return=None,archetype=_S8[4],direction_reason=direction_factor(c[_E])[1],score=round(max(0.,(lh+ac+at-bc)*100/75.),1),score_parts={'layer_heat':lh,'capture':round(ac,2),_S9[7]:bn,'lead':round(at,2),_S9[8]:None,'size':None,'penalty':bc,_PC['sb']:_S8[5],_PC['sc']:75.});t.append(c)
 t.sort(key=(lambda c:(q.get(c[_c].upper(),10**6),-c[_t],c[_c]))if q else lambda c:(-c[_t],c[_c]));ba,s,ah=[],{},[]
 for c in t:
  if len(ba)<TOP_N and(q or s.get(c[_i],0)<MAX_PER_LAYER):ba.append(c);s[c[_i]]=s.get(c[_i],0)+1
  else:ah.append(c)
 for rk,c in enumerate(ba,1):c[_W]=rk
 return{'schema':_PC['s2'],'generated_at':iso(now),'method':_PC['s3'],'leads':{_E:{_S:au,'caveat':aq.get('caveat')}},'layers_source':_Q[0],'top':ba,'industries':g,'watch':[{_c:c[_c],_t:c[_t],_i:c[_i]}for c in ah[:10]],'all_scores':[{_c:c[_c],_t:c[_t],_i:c[_i],'archetype':c['archetype'],'parts':c['score_parts']}for c in t],'excluded':aa}
DEFAULT_CONFIG,REGISTRY_FIELDS=ROOT/_Q[5],frozenset({_J,_k});_CA=lambda i:'CORPORATE_ACTION_'+(_E0[i]if i<21 else _E1[i-21])
ENTRY_FIELDS,DISTRIBUTION_FIELDS=frozenset({_L,_g,_AM,_z,_f,_G,_Q0,_A,_P,_B,_h,'status_on',_j,_v,_n}),frozenset({_L,_g,_f,_h,_q,_ak,_r,_K,_j,_v,_n})
SYMBOL,CLOSE,MAX_FILE,FORMS=re.compile(_PC['s4']),re.compile(_PC['s5']),256*1024,frozenset({'425','DEFM14A','PREM14A','S-4','SC TO-T','SC 14D9'})
def _pairs(items):
 a={}
 for k,v in items:_req(k not in a,_CA(1));a[k]=v
 return a
def _json(raw,bound):
 _req(len(raw)<=bound,_CA(2))
 def _nc(_):raise ValueError(_S12[2])
 return json.loads(raw.decode(),object_pairs_hook=_pairs,parse_constant=_nc)
def _ca_day(v):
 if(d:=cp.parse_iso_day(v))is not None:return d
 raise ValueError(_CA(3))
_fp=lambda v:cp.pos_float(v)is not None
_filing_url=lambda v:isinstance(v,str)and len(v)<=400 and all(ord(c)>=33 for c in v)and bool((p:=_try(lambda:urlparse(v)))and p.scheme=='https'and p.hostname=='www.sec.gov'and not p.username and not p.password and p.port is None and not p.query and not p.fragment and re.fullmatch(_PC['sd'],p.path))
_ENDS={}
def _settle(doc,root,today):
 ends=cp.stat_memo(root/_Q[6],_ENDS,4,lambda f:{s:[x for x in r['me']if x[1]in(_O,'TERMINATED')]for s,r in(((cp.safe_read_json(f)or{}).get('payload')or{}).get('records')or{}).items()if isinstance(r,dict)and r.get('me')},{})
 for e in doc[_k]:
  if e[_h]==_y and(x:=next((x for x in ends.get(e[_g],())if e[_P]<x[0]<=today.isoformat()),None)):e.update(status=x[1],status_on=x[0],flags=[])
 return doc
load_actions=lambda path=None,*,today=None:_settle(load_actions_bytes((p:=Path(DEFAULT_CONFIG if path is None else path)).read_bytes(),today=today),p.resolve().parents[1],today or _utd())
def _o(raw,sec,cs,cm,cf):
 for k in _g,sec:_req(isinstance(raw[k],str)and bool(SYMBOL.fullmatch(raw[k])),_CA(cs))
 _req(raw[_g]!=raw[sec],_CA(cf));m={'US',*(x['code']for x in cp.markets_registry().values())};_req(raw[_L]in m and raw[sec.replace('_symbol','_market')]in m,_CA(cm))
def load_actions_bytes(raw,*,today=None):
 _req(type(raw)is bytes,_CA(4));e=_json(raw,MAX_FILE);_req(isinstance(e,dict)and set(e)==REGISTRY_FIELDS and type(e[_J])is int and e[_J]==1 and isinstance(e[_k],list),_CA(5))
 _req(len(e[_k])<=200,_CA(6));today=_utd()if today is None else today;_req(isinstance(today,date),_CA(7));b,d,c=[],set(),set()
 for r in e[_k]:
  _req(isinstance(r,dict),_CA(0))
  if r.get(_f)=='DISTRIBUTION':
   _req(set(r)==DISTRIBUTION_FIELDS,_CA(21));_req(r[_h]==_O,_CA(22));_o(r,_r,23,24,25);_req(_fp(r[_K])and r[_K]<=10000,_CA(26));_req(_filing_url(r[_j]),_CA(27))
   dd,sd,rv=_ca_day(r[_q]),_ca_day(r[_v]),_ca_day(r[_n])if r[_n]is not None else None;_req(sd>=dd and(rv is None or rv>=dd),_CA(28))
   if sd<=today:k=r[_g],r[_q],r[_r];_req(k not in c,_CA(29));c.add(k);b.append({**r,_T:[]})
  else:
   _req(set(r)==ENTRY_FIELDS,_CA(0));_o(r,_z,8,9,10);_req(r[_f]in(_M,_N,_x),_CA(11));_req(r[_h]in(_y,_O,'TERMINATED'),_CA(12));_req(_filing_url(r[_j]),_CA(13))
   l,h,g,a=_ca_day(r[_P]),_ca_day(r['status_on']),_ca_day(r[_v]),_ca_day(r[_n])if r[_n]is not None else None;_req(h>=l and g>=h and(a is None or a>=l),_CA(14))
   f,i,j=r[_B],r[_G],r[_Q0];_req(isinstance(f,str)and(bool(CLOSE.fullmatch(f))or cp.canonical_day(f)),_CA(15))
   _req(_fp(i)if r[_f]in(_M,_x)else i is None,_CA(16 if r[_f]in(_M,_x)else 17))
   _req(_fp(j)and isinstance(r[_A],str)and bool(re.fullmatch('[A-Z]{3}',r[_A]))if r[_f]in(_N,_x)else j is None and r[_A]is None,_CA(18 if r[_f]in(_N,_x)else 19))
   if g<=today:
    if r[_h]==_y:_req(r[_g]not in d,_CA(20));d.add(r[_g])
    b.append({**r,_T:([_S12[0]]if a is None else[_S12[1]]if a<today else[])if r[_h]==_y else[]})
 return{_J:1,_k:b}
pending_targets=lambda doc:{e[_g]:e for e in doc[_k]if e[_h]==_y}
distribution_note=lambda e:{k:e[k]for k in(_L,_g,_f,_h,_q,_ak,_r,_K,_j,_v,_n)}
def completed_distributions(doc,*,asof=None):
 a={}
 for e in doc[_k]:
  if e[_f]=='DISTRIBUTION'and e[_h]==_O and(asof is None or _ca_day(e[_q])<=asof):a.setdefault(e[_g],[]).append(e)
 return{k:sorted(v,key=lambda x:(x[_q],x[_r]))for k,v in a.items()}
def public_notes(doc,*,asof):
 pd=[(e,{k:e[k]for k in(_g,_z,_f,_h,_G,_Q0,_A,_B,_j)})for e in doc[_k]if e[_h]==_y and _ca_day(e[_P])<=asof]
 cl=[(e,distribution_note(e))for b in completed_distributions(doc,asof=asof).values()for e in b];nt={}
 for sd,rs in(_g,pd),(_z,pd),(_g,cl),(_r,cl):
  for e,n in rs:nt.setdefault(e[sd],n)
 return nt
def merger_rows(recent,today,days=30):
 _req(isinstance(recent,dict),_CA(30));b=[recent.get(k)for k in(_U,'filingDate',_PC['se'],_PC['sf'])];_req(all(isinstance(x,list)for x in b)and len({len(x)for x in b})==1,_CA(31))
 c,d=today-timedelta(days=days),[]
 for e,a,g,f in zip(*b):
  if e in FORMS and c<=_ca_day(a)<=today:_req(all(isinstance(v,str)and len(v)<=120 for v in(g,f)),_CA(32));d.append((e,a,g,f))
 return d
