#!/usr/bin/env python3
import json,re,sys;from datetime import date,timedelta;from pathlib import Path;sys.path.insert(0,str(Path(__file__).resolve().parent));import core_primitives as cp;_PC=cp.py_cat();_I=isinstance;_FF,_PF,_PD,_RJ=cp.finite_float,cp.pos_float,cp.parse_iso_day,cp.safe_read_json;_DF=date.fromisoformat;Z_=_PC['sm_ce_z'].split('\n');import earnings_dates,global_universe as gu,nonus_events,publish_sealed_snapshot as pub,revenue_consensus_quarterly as li;FIELDS=('p12','r12','o12','oA','pe','dy','cx','pr','cu','ed','yB','ev');PROFIT_MAX_DAYS,DIVIDEND_MAX_DAYS=280,400;PROFILE_MAX_DAYS,EVENT_MAX_DAYS=45,45;ORDER_SHARE_MIN=.2;PE_MAX,TEXT_MAX,URL_MAX,EVENTS_SHOWN=1000,60,160,2;BODY_MARGIN=2000;PROFILE_FILE=Z_[7];_CE_CFG=(_RJ(Path(__file__).resolve().parents[1]/Z_[2])or{}).get(Z_[10])or{};RPO_TAG=Z_[33];RPO_TAGS=tuple(tuple(r)for r in _CE_CFG.get(Z_[47])or());PROFIT_TAGS=tuple(tuple(r)for r in _CE_CFG.get(Z_[26])or());DIVIDEND_TAGS=tuple(tuple(r)for r in _CE_CFG.get(Z_[17])or());REASONS=dict(_CE_CFG.get(Z_[50])or{});GROWTH_LABELS=dict(_CE_CFG.get(Z_[15])or{});NO_DIVIDEND,DIVIDEND_UNKNOWN=Z_[35],Z_[36];UNREAD_FILING=Z_[34];HAN=re.compile(Z_[28])
def _num(value,digits=1):value=_FF(value);return None if value is None else round(value,digits)+0.
def _reason(code):code=str(code or'');return REASONS.get(code)or(code[:40]if HAN.search(code)else Z_[37])
def _whole(a):return int(a)if float(a).is_integer()else a
def _usd(currency,fx):v=(fx or{}).get(str(currency or'').upper())if currency else None;return 1. if currency=='USD'else _PF(v.get(Z_[21])if _I(v,dict)else v)
def _rpo_rows(facts,today=None):
 if not _I(facts,dict):return[],'USD'
 c=li.unit_of(facts);a=[]
 for e,f in RPO_TAGS:
  b=[r for r in li._instants(facts,f,unit=c,taxonomy=e)if today is None or(d:=_PD(r.get('end')))is not None and d<=today]
  if len(b)>len(a)or(b and len(b)==len(a)and b[-1]['end']>a[-1]['end']):a=b
 return a,c
def rpo_yoy(facts,today=None,rows=None):
 rows=_rpo_rows(facts,today=today)[0]if rows is None else rows
 if len(rows)<2 or _PF(rows[-1]['val'])is None:return None
 b=_DF(rows[-1]['end']);a=[r for r in rows[:-1]if abs((b-_DF(r['end'])).days-365)<=45 and _PF(r['val'])is not None]
 if not a:return None
 c=min(a,key=lambda r:abs((b-_DF(r['end'])).days-365));return _FF((rows[-1]['val']/c['val']-1)*100)
def estimates(q,l,facts,today=None,ttm_ccy=None,fx=None):
 i,e,j,h=(q.get(k)or{}for k in('rev','ord','pg','pe'));c={}
 if j and _num(j[1])is not None:c.update(p12=_num(j[1]),pB=j[0])
 else:c.update(p12=None,p12R=_reason(i.get(Z_[31])))
 if i.get('lv')and _num(i.get('g12'))is not None:c.update(r12=_num(i['g12']),rB=i['lv'])
 elif h and _num(h.get('g'))is not None:c.update(r12=_num(h['g']),rB=h['sc'])
 else:c.update(r12=None,r12R=_reason(i.get(Z_[31])))
 f=ttm_ccy or i.get('ccy')or e.get('ccy');l=_PF(l)
 def _share(a,ccy):
  if not(a and l):return 0.
  if not f or not ccy or ccy==f:return _FF(a/l)or 0.
  u1,u0=_usd(ccy,fx),_usd(f,fx);return(_FF((a*u1)/(l*u0))or 0.)if u1 and u0 else 0.
 o,d=e.get('lv'),_PF(e.get('m12'));b,m=_rpo_rows(facts,today=today)if o in(4,5)and l else([],'USD');n=_PF(b[-1]['val'])if b else None;p=bool(b)and(today is None or 0<=(today-_DF(b[-1]['end'])).days<=li.ANCHOR_MAX_DAYS)
 if o in(1,3)and _share(d,e.get('ccy'))>=ORDER_SHARE_MIN:
  g=_num(rpo_yoy(facts,today=today));c.update(o12=g,oB='R',oA=[_whole(d),e['ccy']])
  if g is None:c['o12R']=Z_[38]
 elif p and _share(n,m)>=ORDER_SHARE_MIN and(g:=_num(rpo_yoy(facts,today=today,rows=b)))is not None:c.update(o12=g,oB='R',oA=[_whole(n),m])
 elif o==5 and d and l:r=_num(li.sig((d/l-1)*100))if c['r12']is None else c['r12'];c.update(o12=r,oB='V',oA=[_whole(d),e['ccy']])
 elif c['r12']is not None:
  c.update(o12=c['r12'],oB='V')
  if d:=_PF(i.get('m12')or h.get('m12')):c['oA']=[_whole(d),i.get('ccy')or h.get('ccy')]
 elif s:=q.get('ph'):c.update(o12=_num(s[1]),oB='V')
 else:c.update(o12=None,o12R=c['r12R'])
 return c
def _sec_flow(facts,tags,unit):
 b=None
 for c,f in tags:
  a=((facts.get(Z_[25])or{}).get(c)or{}).get(f);e=li._cands({Z_[25]:{Z_[54]:{Z_[18]:a}}},'ni',True,unit=unit)if a else[];d=li._ttm(e[0])if e else None
  if d and(b is None or d[1]>b[1]):b=float(d[0]),d[1]
 return b
def _series_flow(series,name,asof):
 a=gu._pit_rows(series,Z_[30]+name,asof)[-4:];b=[]
 if len(a)==4 and gu._quarter_gap_ok([d for d,_ in a]):b.append((sum(v for _,v in a),a[-1][0]))
 for c in(Z_[46],Z_[56]):
  if e:=gu._pit_rows(series,c+name,asof):b.append((e[-1][1],e[-1][0]))
 return max(b,key=lambda f:f[1])if b else None
def valuation(facts,series,e,fx,today):
 l=today.isoformat();a=[]
 if facts:f=li.unit_of(facts);m=facts.get(Z_[25])or{};h=any((m.get(t)or{}).get(c)for t,c in DIVIDEND_TAGS);a.append((f,_sec_flow(facts,PROFIT_TAGS,f),_sec_flow(facts,DIVIDEND_TAGS,f),h))
 if series:series,f,_=gu._ccy_guard(series,l);a.append((f,*(_series_flow(series,n,l)for n in(Z_[32],Z_[45])),True))
 a=[s for s in a if s[1]]
 if not a:return{'pe':None,'peR':Z_[39],'dy':None,'dyR':DIVIDEND_UNKNOWN}
 f,d,b,h=max(a,key=lambda s:s[1][1]);o=lambda a:(today-_DF(a[1])).days;j=_usd(f,fx);g=Z_[11]if not e else Z_[29]if not j else Z_[42]if o(d)>PROFIT_MAX_DAYS else None
 if g:return{'pe':None,'peR':g,'dy':None,'dyR':g}
 i={'pe':None,'peP':d[1][:7]}
 if d[0]<=0:i['peR']=Z_[12]
 elif(pe:=e/(d[0]*j))>PE_MAX:i['peR']=Z_[40]
 else:i['pe']=_num(pe)
 k=_num(abs(b[0])*j/e*100,2)if b and o(b)<=DIVIDEND_MAX_DAYS else None
 if k:i.update(dy=k,dyP=b[1][:7])
 else:i.update(dy=None,dyR=DIVIDEND_UNKNOWN if k is None and h else NO_DIVIDEND)
 return i
def market_yield(b,a):
 if a==0.0 and b is None:return 0.0
 return a if a and not(b and not.25<=a/b<=4)else None
def cached_rows(root,name,now,a):
 b=_RJ(Path(root)/Z_[27]/name);c=cp.parse_utc_iso(str(b.get(Z_[23])or''),strict_z=True)if _I(b,dict)else None
 if c is None or not timedelta(minutes=-5)<=now-c<=timedelta(days=a):return{}
 return b['rows']if _I(b.get('rows'),dict)else{}
def _text(value,limit=TEXT_MAX):value=re.sub(r'\s+',' ',value).strip()if _I(value,str)else'';return value if len(value)<=limit else value[:limit-1].rstrip()+'…'
def profile(c):
 if not _I(c,dict):return{}
 d={k:v for k in('pr','cu')if(v:=_text(c.get(k)))};a,b=_num(c.get('cx')),_text(c.get('cxP'),16)
 if a is not None and abs(a)<100000 and b:d.update(cx=a,cxP=b)
 d.update({k+'R':v for k in('pr','cu','cx')if k not in d and(v:=_text(c.get(k+'R'),40))});return d
def sec_events(f,d,b):
 g=lambda path:f'https://www.sec.gov/Archives/edgar/data/{path}'if path else'';c=[(n[0],n[1],n[2])for n in d or()if n[1]in b]
 for e,h,path,*_ in f or():
  a=re.search(Z_[41],str(h))
  if any(e==k[0]for k in c):continue
  if a and a[1]in b:c.append((e,a[1],path))
  elif path:c.append((e,None,path))
 return[[e,'-'if a and b[a]['tag']==Z_[59]else'0',f"{b[a]['zh']}（8-K）"if a else UNREAD_FILING,'SEC',g(d)]for e,a,d in c]
def events(m,h,today):
 c=[]
 for b,j in(('news',h),('sec',m)):
  for a in j or():
   if not _I(a,(list,tuple))or len(a)!=5 or a[1]not in('+','-','0'):continue
   l,i,e=_PD(a[0]),_text(a[2]),str(a[4]or'')
   if l is None or not i or not 0<=(today-l).days<=EVENT_MAX_DAYS:continue
   e=e if e.startswith(Z_[48])and len(e)<=URL_MAX else'';c.append((b,[l.isoformat(),a[1],i,_text(a[3],16),e]))
 if any(r[2]!=UNREAD_FILING for _,r in c):c=[(s,r)for s,r in c if r[2]!=UNREAD_FILING]
 f=[]
 for b,d in c:
  g=next((k for s,k in f if k[0]==d[0]and(k[2]==d[2]or s!=b or k[4]==d[4]!='')),None)
  if g is None:f.append((b,d))
  elif d[1]=='-'!=g[1]:g[:]=d
 return sorted((r for _,r in f),key=lambda r:(r[0],r[1]!='0'),reverse=True)[:EVENTS_SHOWN]
def listed_symbols(a,d,deep=(),evicted=()):b=lambda b:[r[1]for r in(a.get(b)or{}).get('rows')or()];c=(b('gt20'),[r[Z_[20]]for r in a.get('rows')or()],d,(a.get('bnk')or{}).get(Z_[16])or(),b('rdr'),deep,evicted);return list(dict.fromkeys(str(s).upper()for g in c for s in g))
def fit(a,extras,limit):
 h=set(listed_symbols({**a,'bnk':None},()));d=[s for s in extras if s not in h];l=[(d,('prR','cuR','cxR')),(d,('ev',)),(d,('pr','cu')),(d,tuple(FIELDS)),(h,('prR','cuR','cxR'))];i='x'not in a;b=(pub._jd(a)[:-1]+(Z_[58]if a else'"x":{'))if i else'';g=len((b+'}}').encode())if i else len(pub._jd({**a,'x':{}}).encode());c={s:pub._jd({s:v})[1:-1]for s,v in extras.items()};e={s:len(f.encode())for s,f in c.items()};m=g+sum(e.values())+max(0,len(e)-1)
 for j,n in l:
  if m<=limit:break
  for s in j:
   if s in extras and sum(extras[s].pop(k,None)is not None for k in n):nf=pub._jd({s:extras[s]})[1:-1];nl=len(nf.encode());m+=nl-e[s];c[s],e[s]=nf,nl
 if m>limit:return None
 return(b+','.join(c[s]for s in extras)+'}}')if i else pub._jd({**a,'x':extras})
_bar_mcap_usd=cp.bar_mcap_usd
def compose(top20,cards,deep,report,root,now,prices,fund,*,index,tw=None,load=None,bars_cache=None,more_fund=None,classify=None,news=None,filed=None,evicted=(),held_out=None):
 b,fx=now.date(),((prices or{}).get('fx')or{}).get('rates')or{};k=cp.flat_fx(fx)
 if not k and(Path(root)/Z_[5]).is_file():
  c0=gu.open_runtime_store(Path(root))
  if c0 is not None:
   try:k={str(c).upper():float(r)for c,_,r in c0.execute(Z_[44])if _PF(r)}
   finally:gu.close_safely(c0)
 if bars_cache is None:bars_cache={}
 t=(_RJ(Path(root)/Z_[3])or{}).get('names')or{};a=listed_symbols(top20,cards,deep,evicted);j=[s for s in a if s not in cards];fund={**((more_fund(j)if more_fund and j else None)or{}),**(fund or{})};D={str(r[Z_[20]]).upper()for r in report[Z_[9]]};I={**report,Z_[9]:[*report[Z_[9]],*({Z_[20]:s}for s in a if s not in D)]};d=li.build_inputs(I,root,now,prices,fund,index=index,tw=tw,load=load,bars_cache=bars_cache);h={s:d[s]for s in a if not(cards.get(s)or{}).get(Z_[14])};u=li.build_all(h,b)[Z_[57]]if h else{};n=_RJ(Path(root)/Z_[4])or{};o={str(v['adr']).upper():_PF(v.get(Z_[13]))for v in(n.get(Z_[49])or{}).values()if _I(v,dict)and v.get('adr')and _PF(v.get(Z_[13]))};w=pub.add_yahoo_caps(pub.quote_map(prices,a,now)or{},prices,fund,o);x=(_RJ(Path(__file__).resolve().parents[1]/Z_[6])or{}).get(Z_[16])or{};m=cached_rows(root,PROFILE_FILE,now,PROFILE_MAX_DAYS);E=cp.try_do(lambda:earnings_dates.fields(root,now),{},(OSError,ValueError,TypeError,KeyError));y=cp.try_do(lambda:earnings_dates.dividend_yields(root,now),{},(OSError,ValueError,TypeError,KeyError));i=nonus_events.load(root);f={s:list((deep.get(s)or{}).get('ev')or())for s in a}
 if classify and(p:={s for s in j if'.'not in s and not f[s]}):
  O=_RJ(Path(root)/Z_[1])or{};P=[e for e in O.get(Z_[60])or()if _I(e,dict)and str(e.get(Z_[24])or'').upper()in p]
  for z,*J in classify(root,P,now):f[z].append(J)
 F=(_RJ(Path(root)/Z_[0])or{}).get(Z_[19])or{};l=fx or k;K={}
 for s in a:
  q=d[s].get(Z_[25])or cp.try_call(lambda fp=(index.get(s)or(None,None))[1]:li._load_facts_with(fp,load),None,(OSError,ValueError,TypeError));C=li._base(d[s],b)[0];L=(cards.get(s)or{}).get(Z_[14])or u[s]
  if held_out is not None and _I(ph:=L.get('ph'),list)and ph and ph[0]in('INV','MEM'):held_out.add(s)
  g=estimates(L,sum(C)if C else None,q,b,d[s].get(Z_[51]),l);M=((w.get(s)or{}).get('q')or{}).get('mc')or(_bar_mcap_usd(s,fund.get(s),root,b,k,o,bars_cache,t)if s in fund else None);g.update(valuation(q,fund.get(s),M,l,b))
  if(A:=market_yield(g.get('dy'),y.get(s)))is not None:g.update(dy=A,dyP=b.isoformat()[:7]);g.pop('dyR',None)
  g.update(profile(m.get(s)))
  if G:=GROWTH_LABELS.get(F.get(s)):g['yB']=G
  g.update(E.get(s)or{});B=[*nonus_events.card_events(i,s,now),*([news[s]]if news and news.get(s)else())]
  if H:=events(sec_events(f[s],(deep.get(s)or{}).get('k8')or((filed or{}).get(s)or{}).get('k8'),x),B,b):g['ev']=H
  elif N:=nonus_events.card_note(i,s,now):g['evN']=N
  elif filed is not None and'.'not in s and s not in filed:g['evN']=Z_[43]
  K[s]=g
 return K
def rank_gt20_by_potential(h,extras,u=None,held=None):
 q=h.get('gt20')if _I(h,dict)else None;j=q.get('rows')if _I(q,dict)else None
 if not _I(j,list)or not j:return h
 ex={str(k).upper():v for k,v in(extras or{}).items()};sc={str(k).upper():v for k,v in(u or{}).items()};hl={str(s).upper()for s in(held or())};p=lambda s:_FF((ex.get(s)or{}).get('p12'))
 if not any(p(str(r[1]).upper())is not None for r in j if _I(r,list)and len(r)>=2):return h
 def key(c):f,r=c;b=str(r[1]).upper()if _I(r,list)and len(r)>=2 else'';d,a=p(b),_FF(sc.get(b));e=_FF(r[3])if _I(r,list)and len(r)>3 else None;return(0 if d is not None else 1,-(d or 0.),1 if b in hl else 0,0 if a is not None else 1,-(a or 0.),0 if e is not None else 1,-(e or 0.),f)
 n=[r for _,r in sorted(enumerate(j),key=key)];t=n==j and all(_I(r,list)and len(r)==2 and r[0]==1 for r in j);l=j if t else[[i,*r[1:]]if _I(r,list)and len(r)>=2 else r for i,r in enumerate(n,1)];w=h.get('bnk');m,g=None,False
 if _I(w,dict)and _I(w.get(Z_[16]),dict):
  o={str(r[1]).upper():r[0]for r in l if _I(r,list)and len(r)>=2};m={}
  for k,v in w[Z_[16]].items():
   uk=str(k).upper();rk=o.get(uk)if uk in o else(o.get(uk[:-3])if uk.endswith('.AS')else None)
   if rk is not None and _I(v,list)and len(v)>=2 and v[0]=='T'and v[1]!=rk:m[k]=[v[0],rk,*v[2:]];g=True
   else:m[k]=v
 if l==j and not g:return h
 x={**h,'gt20':{**q,'rows':l}}
 if g:x['bnk']={**w,Z_[16]:m}
 return x
def attach(bodies,*d,**h):
 try:a=json.loads(bodies[pub.VM_TOP20_KEY]);e=[json.loads(bodies[k])for k in pub.VM_COMPANY_SHARD_KEYS if k in bodies];l={s:c for sh in e for s,c in sh[Z_[52]].items()};f={s for sh in e for s in(sh.get(Z_[55])or{})};n=json.loads(bodies.get(pub.VM_COMPANY_DEEP_KEY)or'{}').get(Z_[52])or{};j=set();b=compose(a,l,n,*d,evicted=f,held_out=j,**h);o=(_RJ(Path(d[1])/Z_[0])or{})if len(d)>=2 and d[1]else{};i={str(m[Z_[24]]).upper():m.get('score')for k in(Z_[53],Z_[22])for m in o.get(k)or()if _I(m,dict)and m.get(Z_[24])};a=rank_gt20_by_potential(a,b,i,j);g=fit(a,b,pub.VM_BLOB_MAX_BYTES-BODY_MARGIN);print(json.dumps({Z_[8]:len(b),'bytes':len((g or'').encode())}));return{**bodies,pub.VM_TOP20_KEY:g}if g else bodies
 except Exception as error:print(json.dumps({Z_[8]:Z_[61],'error':type(error).__name__}));return bodies
