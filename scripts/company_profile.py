import argparse,html,json,os,re,sys,time,urllib.error;from datetime import date,datetime,timezone;from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
import core_primitives as cp,ranking_write_policy as policy
_PC=cp.py_cat();_K=_PC['os_cp'].split('\t');_P2=_K[37].split('\n');_SK=_K[21].split(',');ROOT=Path(__file__).resolve().parents[1]
SCHEMA,PARSER,OUTPUT,STORE,REPORT=_PC['s58'],2,_K[0],_PC['s59'],_K[1];DAILY_SEC_REQUESTS,RECHECK_DAYS,RETRY_DAYS,MAX_TEXT,SUM_TOLERANCE,ANNUAL_FORMS,STALE_DAYS=60,7,1,60,.02,('10-K','20-F','40-F'),550
_CATALOG_DOC=cp.safe_read_json(ROOT/_K[2])or{};_PR,_PRX,_RL=_CATALOG_DOC.get('profile_reasons')or{},_CATALOG_DOC.get('profile_regex')or{},_CATALOG_DOC.get('profile_rules')or{}
R_NO_FILING,R_PENDING,R_FETCH,R_OLD,R_NO_TOTAL,R_NO_SPLIT,R_LONG,R_REGION,R_NO_CUSTOMER,R_NO_CAPEX,R_SMALL_CAPEX,R_RIGHTS=(_PR[k]for k in _K[3].split(','))
REVENUE,CAPEX,AXES,CONSOLIDATION,OTHER=tuple(dict.fromkeys(t for _,t in cp.REVENUE_TAGS)),(*(t for _,t in cp.CAPEX_TAGS),*(_PRX.get('capex_extra')or())),tuple(_PRX.get('axes')or()),tuple(_PRX.get('consolidation')or()),'其他'
ZH,GLOBAL_PROFILE_TTL_DAYS,GLOBAL_PROFILE_BUDGET=dict(_CATALOG_DOC.get('profile_zh')or{}),30,40
_ECR,_BKW=tuple(map(tuple,_RL.get('end_customer')or())),tuple(map(tuple,_RL.get('biz_keywords')or()))
REGION,OTHER_NAME,NOT_A_NAME,GENERIC=re.compile(_PRX['region'],re.I),re.compile(_PRX['other_name'],re.I),set(_PRX['not_a_name'].split()),set(_PRX['generic'])
NUMBER_WORDS={w:i for i,w in enumerate(_PC['s6e'].split())}|{'fifteen':15,'twenty':20,'a single':1,'single':1};ZH_COUNT={int(k):v for k,v in _PRX['zh_count'].items()}
COUNT_WORD,VERB,OF_REVENUE,PERCENT=_PRX['count_word'],_PRX['verb'],_PRX['of_rev'],_PRX['percent']
NO_CUSTOMER,GROUP,SINGLE,CUSTOMER_COUNT,COMBINED,NOT_REVENUE=re.compile(_PC['s60']+PERCENT+_PC['s5p']+OF_REVENUE,re.I),re.compile(_PC['s6a']+COUNT_WORD+r')|(?P<b>'+COUNT_WORD+_PC['s5c'],re.I),re.compile(_PC['s5a'],re.I),re.compile(_PC['s5b'],re.I),re.compile(_PRX['combined'],re.I),re.compile(_PRX['not_rev'],re.I)
_utd=lambda:datetime.now(timezone.utc).date();_tail=lambda s:s.rpartition(':')[2]
def words(m):
 n=re.sub(r'(?:Member)+$','',_tail(m));sh=re.sub(_PC['s5d'],'',n);return re.sub(_PC['s61'],' and',re.sub(_PC['s5e'],' ',n if sh.endswith('Of')else sh)).strip()
def row_label(doc,pos):
 st=doc.rfind('<tr',max(0,pos-20000),pos)
 if st<0 or'</tr'in doc[st:pos]:return''
 cs=(re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]*>','',c))).strip()for c in re.split(r'</t[dh]\s*>',doc[st:pos],flags=re.I)[:-1])
 t=re.sub(_PC['s5g'],'',re.sub(_PC['s5f'],'',next((c for c in cs if c),'')),flags=re.I)
 return''if not set(re.findall(r'[a-z]+',t.lower()))-NOT_A_NAME or len(t)>70 or re.search(_PC['s62'],t,re.I)else t[:1].upper()+t[1:]
def label(nm):
 if OTHER_NAME.fullmatch(nm):return OTHER
 p=re.sub(r'[^\w ]+',' ',nm.lower().replace('&',' and ')).replace('  ',' ').strip();return ZH.get(p)or ZH.get(re.sub(_PC['s5h'],'',p))or nm
is_region=lambda nm:REGION.fullmatch(nm)is not None
def _num(body,at):
 t=re.sub(r'<[^>]+>','',body).replace(',','').strip()
 if t in('—','–','-','')or'zero'in at.get('format',''):return 0.
 v,sc=cp.finite_float(t,allow_str=True),at.get('scale')or'0'
 return v*10.**int(sc)*(-1 if at.get('sign')=='-'else 1)if v is not None and re.fullmatch(r'-?\d{1,2}',sc)else None
def _ctx(doc):
 out={}
 for m in re.finditer(_PC['s5i'],doc,re.S):
  ds,dm=dict(re.findall(_PC['s6b'],m[2])),{_tail(a):mb for a,mb in re.findall(_PC['s6c'],m[2])}
  out[m[1]]=(ds.get(_K[4]),ds.get(_K[5])or ds.get(_K[6]),dm,_K[7]in m[2])
 return out
_fy=lambda s,e:(ds:=cp.parse_iso_day(s))is not None and(de:=cp.parse_iso_day(e))is not None and 350<=(de-ds).days<=380
def sentences(doc):
 for rx,rp in((_PC['s5j'],' '),(r'</t[dh]\s*>',' | '),(r'</tr\s*>','\x03\n'),(_PC['s5k'],'\n')):doc=re.sub(rx,rp,doc,flags=re.S|re.I)
 ls,bf=[],''
 for ln in html.unescape(re.sub(r'<[^>]+>','',doc)).split('\n'):
  ln=re.sub(r'[\s\u200b]+',' ',ln).strip(' |')
  if not ln.strip('\x03 '):continue
  if bf and not re.search(_PC['s6d'],bf)and re.match(r'[a-z\d%(,\x01]',ln):bf+=' '+ln
  else:ls.append(bf);bf=ln
 ls.append(bf);return[s for ln in ls for s in re.split(_PC['s5q'],ln.replace('\x03','').strip())if s]
def _scf(dm):return set(dm)=={_PC['s5t'],_PC['s5u'],_PC['s5v']}and dm[_PC['s5u']].endswith(_PC['s5w'])and bool(re.search('Revenue|Sales',dm[_PC['s5t']]))and not re.search(_PC['s64'],m:=words(dm[_PC['s5v']]))and not is_region(m)
def parse_filing(raw):
 doc=raw.decode('utf-8','replace');cx,fs,mk=_ctx(doc),[],[]
 def mrk(m):
  at=dict(re.findall(_PC['s63'],m[1]));c,ct=_tail(at.get('name','')),cx.get(at.get(_K[8],''))
  if ct is None:return m[0]
  v=_num(m[2],at)
  if c.startswith(_PC['s5r']):mk.append((v,ct));return f"\x01{len(mk)-1}\x02{m[2]}"
  if v is not None and(c in REVENUE or c in CAPEX)and _fy(*ct[:2])and not ct[3]:fs.append((c,ct[1],ct[2],v,at.get(_K[9]),m.start()))
  return m[2]
 src,doc=doc,re.sub(_PC['s5s'],mrk,doc,flags=re.S);us=[u for c,_,_,_,u,_ in fs if c in REVENUE];un=max(us,key=us.count,default=None)
 pl,fs=[f[5]for f in fs if f[4]==un],[f[:4]for f in fs if f[4]==un];end=max((e for c,e,dm,_ in fs if c in REVENUE and not dm),default=None)
 fc=re.search(_PC['s5l'],doc);yr=int(fc[1])if fc else None
 if end and yr not in(int(end[:4]),int(end[:4])-1):yr=None
 nms={}
 for(c,e,dm,_),p in zip(fs,pl):
  ms=[m for a,m in dm.items()if a in AXES]
  if c in REVENUE and e==end and len(ms)==1 and set(dm)<={*AXES,*CONSOLIDATION}and ms[0]not in nms and(tx:=row_label(src,p)):nms[ms[0]]=tx
 kp=[]
 for s in dict.fromkeys(sentences(doc)):
  if'\x01'not in s and'customer'not in s.lower():continue
  tg=[[round(v*100,2),ct[2].get(_PC['s5v'])]for v,ct in(mk[int(i)]for i in re.findall('\x01(\\d+)\x02',s))if v is not None and ct[1]==end and _fy(*ct[:2])and _scf(ct[2])]
  pn=re.sub(r'\x01\d+\x02','',s)
  if tg or len(pn)<=1200 and re.search('customer',pn,re.I)and re.search(PERCENT+'|ten percent|'+CUSTOMER_COUNT.pattern,pn,re.I):kp.append({'s':pn[:1200],**({'t':tg}if tg else{})})
 return{'v':PARSER,'end':end,'fy':yr,'years':sorted({str(y)for y in(yr,end and int(end[:4]))if y}),'revenue':[[c,dm,v]for c,e,dm,v in fs if c in REVENUE and e==end][:400],'names':nms,'capex':sorted({(c,e,v)for c,e,dm,v in fs if c in CAPEX and not dm}),'customers':kp[:80]}
def _runs(items,total):
 vs=[v for _,v in items];bl=[(a,b,sum(vs[a:b]))for a in range(len(items))for b in range(a+2,len(items)+1)]
 sb={i for i,v in enumerate(vs)for a,b,bk in bl if not a<=i<b and abs(bk-v)<=.001*v};best,rk=[],(False,0)
 for rs in items,[x for i,x in enumerate(items)if i not in sb]:
  for i in range(len(rs)):
   for j in range(i+2,len(rs)+1):
    rn=rs[i:j];gp=abs(sum(v for _,v in rn)-total)
    if gp<=SUM_TOLERANCE*total and(gp<=.001*total,len(rn))>rk:best,rk=rn,(gp<=.001*total,len(rn))
 return best
def revenue_parts(fl):
 ts={c:v for c,dm,v in reversed(fl['revenue'])if not dm};cn=next((c for c in REVENUE if ts.get(c,0)>0),None)
 if cn is None:return[],R_NO_TOTAL
 tot,ch,rg,nm=ts[cn],[],False,lambda m:fl['names'].get(m)or words(m)
 for rk,ax in enumerate(AXES):
  for so in False,True:
   it={}
   for c,dm,v in sorted(fl['revenue'],key=lambda f:f[0]!=cn):
    lv,ks=next((dm[a]for a in CONSOLIDATION if a in dm),None),set(dm)-set(CONSOLIDATION)
    if so and lv is not None and ks<={ax}and(not ks)!=lv.endswith(_PC['s6h'])or not so and lv is None and ks=={ax}:it.setdefault(dm.get(ax,lv),v)
   od={dm.get(ax)or next((dm[a]for a in CONSOLIDATION if a in dm),None):i for i,(_,dm,_)in reversed(list(enumerate(fl['revenue'])))}
   rn=_runs([(m,v)for m,v in sorted(it.items(),key=lambda x:od[x[0]])if v>0],tot)
   if not rn:continue
   if all(is_region(words(m))or is_region(nm(m))or label(nm(m))==OTHER for m,_ in rn):rg=True;continue
   ch.append((all(words(m).lower()in GENERIC or label(nm(m))==OTHER for m,_ in rn),rk,abs(sum(v for _,v in rn)-tot)>.001*tot,so,rn))
 if not ch:return[],R_REGION if rg else R_NO_SPLIT
 sh={}
 for m,v in min(ch,key=lambda x:x[:4])[4]:k=label(nm(m));sh[k]=sh.get(k,0.)+v/tot
 return sorted(sh.items(),key=lambda x:(x[0]==OTHER,-x[1])),None
def split_text(parts,src):
 nm,ot=[p for p in parts if p[0]!=OTHER],sum(v for n,v in parts if n==OTHER)
 for kp in 4,3,2:
  sh=[p for p in(*nm[:kp],(OTHER,ot+sum(v for _,v in nm[kp:])))if p[1]>=.005]
  for w in 99,12:
   tx='、'.join(f"{n if len(n)<=w else n[:w].rstrip()+'…'} {v*100:.0f}%"for n,v in sh)+src
   if len(sh)<=4 and len(tx)<=MAX_TEXT and len(set(re.findall(_PC['s6i'],tx)))==len(sh):return tx
def _fp(tx,yrs):
 fd=[(m.start(),m.end(),m[0])for m in re.finditer(r'\b20\d\d\b',tx)]
 if not any(y in yrs for _,_,y in fd):return
 if all(y in yrs for _,_,y in fd):return tx
 sh,ls=[m.start()for m in re.finditer(PERCENT,tx)],[y for _,_,y in fd]
 if ls[0]not in yrs or not sh:return
 if len(sh)==len(ls)and(sh[0]>fd[len(fd)-1][0]or sh[len(sh)-1]<fd[0][0]):
  rs=re.search(OF_REVENUE,tx,re.I);return tx[:sh[0]+re.match(PERCENT,tx[sh[0]:]).end()]+' '+(rs[0]if rs else'')
 ct=next(i for i,y in enumerate(ls)if y not in yrs);ld=[p for p in sh if p<fd[0][0]]
 if len(ld)==1 or ld and[p for p in sh if fd[ct-1][1]<p<fd[ct][0]]:return tx[:fd[ct-1][1]]
def _ss(pt):
 sh,nm=[float(x)for x in re.findall(PERCENT,pt)if 0<float(x)<=100],list(SINGLE.finditer(pt))
 if not nm or not sh or COMBINED.search(pt):return[]
 n,vb=sum(1 if m['top']else NUMBER_WORDS.get(m['n'].lower(),1)for m in nm),re.search(VERB,pt[nm[0].end():],re.I);ea=n>1 and len(sh)==1 and re.search(r'\beach\b',pt)
 if len(sh)!=n and not ea or not vb or vb.start()>60:return[]
 ab=re.search(_PC['s6f']+PERCENT+'|'+PERCENT+_PC['s65'],pt,re.I)is not None;return[(x,ab)for x in(sh*n if ea else sh)]
_nc=lambda s,m,yrs:set(re.findall(r'\b20\d\d\b',s))<=yrs or bool(yrs&set(re.findall(r'\b20\d\d\b',s[m.start():])or re.findall(r'\b20\d\d\b',s[:m.start()])))and re.search(_PC['s66'],s,re.I)is None
def customer_text(fl):
 yrs,sg,nn,gp,cnt,fd=set(fl['years']),{},None,None,None,[]
 for it in fl['customers']:
  s=it['s']
  if NOT_REVENUE.search(s)and not re.search(OF_REVENUE,s,re.I):continue
  for sh,mb in it.get('t',()):
   if 0<sh<=100 and sh>sg.get(mb,(0,))[0]and re.search(rf'(?<![\d.]){sh:g}(?:\.0)?(?!\d)',s):sg[mb]=(sh,False,s)
 for it in fl['customers']:
  s=it['s']
  if NOT_REVENUE.search(s)and not re.search(OF_REVENUE,s,re.I):continue
  mn=re.findall(r'\b20\d\d\b',s)
  if(m:=NO_CUSTOMER.search(s))and(not mn or yrs&set(mn))and not NOT_REVENUE.search(m[0]):
   if nn is None and(not mn or _nc(s,m,yrs)):nn=(float(m[1]or 10),s)
   continue
  if(c:=CUSTOMER_COUNT.search(s))and cnt is None and(not mn or set(mn)<=yrs):cnt=(c[1]or c[2],s)
  for pc in s.split(';'):
   pt=_fp(pc,yrs)if re.search(r'\b20\d\d\b',pc)or not mn else pc if set(mn)<=yrs else None
   if pt is None or NOT_REVENUE.search(pt)or not re.search(OF_REVENUE,pt,re.I):continue
   if g:=GROUP.search(pt):
    af,sz=re.search(VERB+r'[^.;%]{0,60}?'+PERCENT,pt[g.end():],re.I),(g['a']or g['b']).lower();sz=NUMBER_WORDS.get(sz)or cp.finite_float(sz,allow_str=True)
    if af and sz and sz>=2 and(gp is None or sz>gp[0]):gp=(int(sz),float(af[1]),s)
   elif rs:=_ss(pt):fd.append([(sh,ab,s)for sh,ab in rs])
 bs,tg=max(fd,key=lambda r:(r[0][0],len(r)),default=[]),sorted(sg.values(),key=lambda r:-r[0])
 rs=sorted(bs if not tg or bs and bs[0][0]>tg[0][0]else tg,key=lambda r:-r[0])[:3]
 if rs:
  if len(rs)==1:return _K[10].format('超過'if rs[0][1]else'',rs[0][0]),rs[0][2]
  if len({r[0]for r in rs})==1 and rs[0][1]:return _K[11].format(len(rs),rs[0][0]),rs[0][2]
  return _K[12].format(ZH_COUNT[len(rs)],'、'.join(f'{r[0]:g}%'for r in rs)),' / '.join(dict.fromkeys(r[2]for r in rs))
 al,sz=_K[13].format(cnt[0])if cnt else'',gp and(ZH_COUNT.get(gp[0])or f' {gp[0]} ')
 if nn and gp:return _K[14].format(nn[0],sz,gp[1]),f'{nn[1]} / {gp[2]}'
 if nn:return _K[15].format(nn[0],al),' / '.join([nn[1],*([cnt[1]]if cnt else[])])
 if gp:return _K[16].format(sz,gp[1],al),' / '.join([gp[2],*([cnt[1]]if cnt else[])])
 return(_K[17].format(cnt[0]),cnt[1])if cnt else(None,None)
def _chg(nw,bf,rev,pd):
 nw,bf=abs(nw),abs(bf)
 return{'cx':None,'cxP':None,'cxR':R_NO_CAPEX if bf<=0 else R_SMALL_CAPEX}if bf<=0 or rev and max(nw,bf)<.005*rev else{'cx':round((nw/bf-1)*100,1),'cxP':pd,'cxR':None}
_rec=lambda e,td,d:0<=(td-date.fromisoformat(e)).days<=d
def _ac(rs,rev,td):
 e=max((x for x in rs if _rec(x,td,STALE_DAYS)),default=None);bf=e and next((x for x in rs if 350<=(date.fromisoformat(e)-date.fromisoformat(x)).days<=380),None)
 return _chg(rs[e],rs[bf],rev.get(e),_K[18].format(e[:7]))if bf else None
def sec_capex(facts,fl,td):
 import bottleneck_top20_v3 as top,dynamic_pool as pool
 if facts:
  qs=top._quarter_series(pool._capex_pit(facts),cp.CAPEX_TAGS)[1];e=max(qs,default=None);bf=top._near(qs,e,364)if e and _rec(e,td,200)else None;nw,pr=cp.ttm_daily(qs,e,bf['end'])if bf else(None,None)
  if nw is not None and pr is not None:return _chg(nw,pr,cp.ttm_sum(top._quarter_series(facts,cp.REVENUE_TAGS)[1],e,125),_K[19].format(e[:7]))
  ar={}
  for tx,tg in cp.REVENUE_TAGS:
   for r in sorted(pool._j(facts,tx,tg),key=lambda r:str(r.get('filed'))):
    if _fy(r.get('start'),r.get('end'))and cp.pos_float(r.get('val')):ar.setdefault(r['end'],float(r['val']))
  for tx,tg in(*cp.CAPEX_TAGS,('us-gaap',_PC['s67'])):
   if fd:=_ac({r['end']:r['val']for r in sorted(pool._j(facts,tx,tg),key=lambda r:str(r.get('filed')))if _fy(r.get('start'),r.get('end'))},ar,td):return fd
 if fl:
  rv={fl['end']:max((v for _,dm,v in fl['revenue']if not dm),default=None)}
  for tg in CAPEX:
   if fd:=_ac({e:v for c,e,v in fl['capex']if c==tg},rv,td):return fd
 return{'cx':None,'cxP':None,'cxR':R_NO_CAPEX}
def statement_capex(ser,td):
 import global_universe as gu;af=td.isoformat();rw=lambda k:dict(gu._pit_rows(ser or{},k,af));cx,rv,ac,ar=(rw(k)for k in _SK);es=sorted(cx);n=len(es)
 if n>=8 and _rec(es[n-1],td,200)and all(75<=(date.fromisoformat(b)-date.fromisoformat(a)).days<=115 for a,b in zip(es[n-8:],es[n-7:])):
  return _chg(sum(cx[e]for e in es[n-4:]),sum(cx[e]for e in es[n-8:n-4]),sum(rv[e]for e in es[n-4:])if all(e in rv for e in es[n-4:])else None,_K[19].format(es[n-1][:7]))
 if n>=5 and _rec(lt:=es[n-1],td,200):
  pv,ae=next((e for e in reversed(es[:n-1])if abs((date.fromisoformat(lt)-date.fromisoformat(e)).days-365)<=25),None),max((e for e in ac if _rec(e,td,STALE_DAYS)),default=None)
  if pv and(ae is None or(date.fromisoformat(lt)-date.fromisoformat(ae)).days>180):return _chg(cx[lt],cx[pv],rv.get(lt),_K[20].format(lt[:7]))
 return _ac(ac,ar,td)or{'cx':None,'cxP':None,'cxR':R_NO_CAPEX}
card_symbols=lambda root:cp.card_universe_symbols(root,bnk_limit=20,include_options=False)
def latest_annual(sub):
 rc=(sub.get('filings')or{}).get('recent')or{};b=max((r for r in zip(*(rc.get(k)or[]for k in('form',_PC['se'],_PC['sf'],'filingDate','reportDate')))if r[0]in ANNUAL_FORMS and r[2]),key=lambda r:r[3],default=None)
 return dict(zip(('form','accn','doc','filed','period'),b))if b else None
def read_filing(cik,fl,fetch):
 bs=f"{_K[22]}{cik}/{fl['accn'].replace('-','')}/";mn=fetch(bs+fl['doc']);pr=parse_filing(mn)
 if pr['end']is None:
  nms=sorted(((int(i.get('size')or 0),i['name'])for i in json.loads(fetch(bs+'index.json'))['directory']['item']if str(i.get('name','')).lower().endswith(('.htm','.html'))and i['name']!=fl['doc']),reverse=True)
  for _,nm in nms[:3]:
   cp.req(re.fullmatch(r'[A-Za-z0-9._-]+',nm)is not None,_K[25])
   if(ex:=parse_filing(mn+fetch(bs+nm)))['end']:return ex
  cp.req(re.search(rb'<(?:\w+:)?context\b',mn),_K[24])
 return pr
def stored(root,acc):
 fl=cp.safe_read_json(root/STORE/f'{acc}.json');return fl if isinstance(fl,dict)and fl.get('v')==PARSER else None
def refresh_filings(root,symbols,now,fetch,budget,stop=lambda:False):
 st_dir=root/STORE;st=cp.safe_read_json(st_dir/'state.json')or{};day,td=now.date().isoformat(),now.date()
 if st.get('day')!=day:st={**st,'day':day,'requests':0}
 rs=st.setdefault('rows',{})
 def sp(u):
  if st['requests']>=budget or stop():raise TimeoutError('SEC_BUDGET')
  st['requests']+=1;b=fetch(u);cp.req(b.strip(),_K[26]);return b
 for sym,cik in sorted(symbols.items(),key=lambda x:(rs.get(x[0])or{}).get('checked')or''):
  r=rs.get(sym)or{};r={'cik':cik}if r.get('cik')!=cik else r
  if not(not r.get('checked')or(td-date.fromisoformat(r['checked'])).days>=(RETRY_DAYS if r.get('error')else RECHECK_DAYS)or bool(r.get('accn'))and not r.get('error')and stored(root,r['accn'])is None):continue
  try:
   ans=json.loads(sp(f'{_K[23]}{cik:010d}.json'));cp.req(int(ans.get('cik',-1))==cik and'recent'in ans.get('filings',{}),_K[27]);fl=latest_annual(ans)
   if fl and stored(root,fl['accn'])is None:cp.atomic_write_json(st_dir/f"{fl['accn']}.json",read_filing(cik,fl,sp))
   rs[sym]={'cik':cik,'checked':day,**(fl or{})}
  except TimeoutError as e:
   if str(e)=='SEC_BUDGET':break
   rs[sym]={**r,'checked':day,'error':'TimeoutError'}
  except policy.SecLockBusy:break
  except(OSError,ValueError,KeyError,TypeError,AttributeError)as e:
   rs[sym]={**r,'checked':day,'error':type(e).__name__}
   if isinstance(e,urllib.error.HTTPError)and e.code in(403,429):break
  finally:st_dir.mkdir(parents=True,exist_ok=True);cp.atomic_write_json(st_dir/'state.json',st)
 return rs
def refused(root):
 st=cp.safe_read_json(root/STORE/'state.json')or{};td=[r for r in(st.get('rows')or{}).values()if r.get('checked')==st.get('day')];return bool(td)and all(r.get('error')for r in td)
def filing_fields(root,row,td):
 emp=lambda rs:({'pr':None,'prR':rs,'cu':None,'cuR':rs,'src':None},None,{})
 if not row:return emp(R_PENDING)
 if not row.get('accn'):return emp(R_FETCH if row.get('error')else R_NO_FILING)
 if not(fl:=stored(root,row['accn'])):return emp(R_FETCH if row.get('error')else R_PENDING)
 if not fl['end']:return emp(R_NO_TOTAL)
 if not _rec(fl['end'],td,STALE_DAYS):return emp(R_OLD)
 src=f"（{row['form']} {'FY'+str(fl['fy'])if fl['fy']else _K[18].format(fl['end'][:7])}）";ps,rs=revenue_parts(fl);sp=split_text(ps,src)if ps else None;cu,sn=customer_text(fl)
 return{'pr':sp,'prR':None if sp else rs or R_LONG,'cu':cu+src if cu and len(cu+src)<=MAX_TEXT else cu,'cuR':None if cu else R_NO_CUSTOMER,'src':row['accn']},fl,{'cu':sn,'pr':[[n,round(v*100,2)]for n,v in ps],'url':f"{_K[22]}{row['cik']}/{row['accn'].replace('-','')}/{row['doc']}"}
def load_statements(root,symbols,asof=None):
 import global_universe as gu;idx=root/gu.NONSEC_STORE_REL/'latest.json';pl=(cp.safe_read_json(idx)or{}).get('payload')or{};mk,out={},{}
 for s in symbols:mk.setdefault((cp.market_record(s)or{}).get('code'),[]).append(s)
 for m,ws in mk.items():rs=gu.merge_nonsec_shards(idx,pl,{m}).get('symbols')or{};out.update({s:rs[s]for s in ws if s in rs})
 fm,dy,cn={str(k).upper():str(v)[:10]for k,v in(pl.get('fetched_at')or{}).items()},asof or _utd().isoformat(),gu.open_runtime_store(root)
 if cn is not None:
  try:
   for s,p in gu.pit_series(cn,dy,symbols).items():out[s]=gu._pit_merge(p,out.get(s),dy,fm.get(s))
  except Exception:pass
  finally:gu.close_safely(cn)
 return out
_f60=lambda t:s if len(s:=re.sub(r'\s+',' ',str(t or'')).strip())<=MAX_TEXT else s[:MAX_TEXT-1].rstrip()+'…'
def _tw_biz(root):
 cd=root/_PC['s5m']
 if not cd.is_dir():return{}
 try:
  import hashlib,global_free_sources as g;out={}
  for s,zh in('twse','證交所資料'),('tpex','櫃買資料'):
   fp=cd/(hashlib.sha256(g.SRC[s]['urls']['profile'].encode()).hexdigest()[:32]+'.bin')
   if not fp.is_file():continue
   for r in g._rows(fp.read_bytes()):
    c,b=next((str(r[k]).strip()for k in g.CFG[_PC['s6j']]if r.get(k)),''),str(r.get(_PC['s6k'])or r.get('MainBusiness')or'').strip()
    if c and b:out[c+g.SRC[s]['suffix']]=(b,zh)
  return out
 except Exception:return{}
def _yap(sym):
 import yfinance as yf;inf=yf.Ticker(sym).info or{};s,i,sc=(str(inf.get(k)or'').strip()for k in(_PC['s6g'],'industry','sector'))
 return{'ind':i[:80],'sec':sc[:40],'sum':s[:420]}if s or i else None
def refresh_global_profiles(root,symbols,now,fetch_info=_yap,budget=GLOBAL_PROFILE_BUDGET):
 from concurrent.futures import ThreadPoolExecutor;p=root/STORE/'global_profiles.json';rs=dict(((cp.safe_read_json(p)if p.is_file()else{})or{}).get('rows')or{});td,dy=now.date(),now.date().isoformat()
 td_l=[s for s in symbols if not((c:=cp.parse_iso_day((rs.get(s)or{}).get('d')))and(td-c).days<(RETRY_DAYS if(rs.get(s)or{}).get('err')else GLOBAL_PROFILE_TTL_DAYS))][:budget]
 def one(s):
  try:return s,fetch_info(s),None
  except Exception as e:return s,None,type(e).__name__
 with ThreadPoolExecutor(max(1,min(6,len(td_l))))as ex:res=list(ex.map(one,td_l))if len(td_l)>1 else[one(s)for s in td_l]
 for s,g,er in res:rs[s]={**(rs.get(s)or{}),'d':dy,'err':er}if er else{'d':dy,**(g or{'err':'empty'})}
 if td_l:p.parent.mkdir(parents=True,exist_ok=True);cp.atomic_write_json(p,{'schema':_PC['s68'],'updated_at':dy,'rows':rs})
 return rs
_TM,_JM={},{};_mj=lambda p:cp.stat_memo(Path(os.path.abspath(p)),_JM,12,cp.safe_read_json)or{}
def _load_macro_industries(root):
 p=root/_K[28];out={}
 for ind in _mj(p if p.is_file()else ROOT/_K[28]).get('industries')or():
  if not(nm:=str(ind.get('name_zh')or'').strip()if isinstance(ind,dict)else''):continue
  for s in ind.get('global_peers')or():out.setdefault(str(s).upper(),nm)
  for t in ind.get('tw_tickers')or():
   for sf in'.TW','.TWO':out.setdefault(f'{str(t).upper()}{sf}',nm)
 return out
def _nonus_catalog_tiers(root,today=None):
 ds,ap=(today or _utd()).isoformat(),root/_K[29];ap=ap if ap.is_file()else ROOT/_K[29];lp,zp=ROOT/_K[30],ROOT/_K[31]
 sk=(ds,os.path.abspath(ap),*(cp.try_call(lambda q=q:(q.stat().st_mtime_ns,q.stat().st_size))for q in(ap,lp,zp)))
 if hit:=_TM.get(sk):return hit
 zn={**(_RL.get('zh_aliases')or{}),**{str(r.get('symbol')or'').upper():str(r.get('name_zh')or'').strip()for r in(_mj(zp).get('names')or())if isinstance(r,dict)and r.get('symbol')}}
 tw,rl,cf,pt={},{},{},{}
 for lc,inf in(_mj(ap).get('listings')or{}).items():
  if isinstance(inf,dict)and inf.get('adr'):lu,au=str(lc).upper(),str(inf['adr']).upper();tw[lu],tw[au]=au,lu
 for tp in _CATALOG_DOC.get('topics')or():
  for e in tp.get('leaders')or():
   if isinstance(e,list)and len(e)>=3 and e[0]and e[2]:
    s,v=str(e[0]).upper(),str(e[2]).strip();rl.setdefault(s,v)
    if s in tw:rl.setdefault(tw[s],v)
 for lk in _mj(lp).get('links')or():
  if not isinstance(lk,dict)or lk.get('status')not in('CONFIRMED','CHANGED')or not cp.link_life(lk,ds):continue
  dn,up=str(lk.get('downstream')or'').upper(),str(lk.get('upstream')or'').upper()
  if not(dn and up):continue
  uz=zn.get(up)or up;lu,bk=f'{uz}({up})'if uz!=up and len(uz)<=6 else up,cf if lk.get('status')=='CONFIRMED'else pt
  for k in dn,tw.get(dn):
   if k and lu not in bk.setdefault(k,[]):bk[k].append(lu)
 if len(_TM)>=16:_TM.clear()
 _TM[sk]=rl,cf,pt;return rl,cf,pt
_nonus_catalog_and_customers=lambda root,today=None:_nonus_catalog_tiers(root,today)[:2]
def nonus_profile_fields(sym,gr,tw,rz,vc,pc=None,id_ind=None):
 pr=cu=None;sm,ind=str((gr or{}).get('sum')or''),str((gr or{}).get('ind')or'')
 if tw:pr=_f60(f'{tw[0]}（{tw[1]}）')
 elif rz:pr=_f60(f'{rz}（{_K[32]}）')
 elif sm:m=next((z for p,z in _BKW if re.search(p,sm,re.I)),None);pr=_f60(f'{m}（{_K[33]}）')if m else(_f60(f'{label(ind)}（{_K[34]}）')if ind else None)
 elif ind:pr=_f60(f'{label(ind)}（{_K[34]}）')
 elif id_ind:pr=_f60(f'{id_ind}（{_K[35]}）')
 if vc:cu=_f60(_K[36].format('、'.join(vc[:3])))
 elif pc:cu=_f60(_P2[0].format('、'.join(pc[:3])))
 elif sm and(h:=[z for p,z in _ECR if re.search(p,sm,re.I)]):cu=_f60(_P2[1].format(h[0]))
 return{'pr':pr,'prR':None if pr else R_NO_FILING,'cu':cu,'cuR':None if cu else _PC['s69'],'src':None}if pr or cu else None
def collect(root,now,*,fetch=None,cache_dir=None,max_requests=DAILY_SEC_REQUESTS,stop=lambda:False,symbols=None,enable_global=False,global_fetch=None):
 import global_universe as gu,v345_collect as os_c;root=Path(root).resolve();ca=Path(cache_dir)if cache_dir else os_c.companyfacts_cache_dir(root);nms=symbols or card_symbols(root)
 ck={str(r.get('ticker')).upper():int(r['cik_str'])for r in(cp.safe_read_json(ca/'company_tickers.json')or{}).values()if isinstance(r,dict)and r.get('cik_str')}
 ls=(cp.safe_read_json(root/_K[29])or{}).get('listings')or{};fls={s:ck[t]for s in nms if(t:=s if'.'not in s else str((ls.get(s)or{}).get('adr')or''))in ck}
 st=refresh_filings(root,fls,now,fetch or os_c._j(root,os_c.SecRateLimiter(),os_c._r(),os_c.SEC_LOCK_WAIT_SECONDS),max_requests,stop);td=now.date()
 ns=[s for s in nms if'.'in s and(s not in fls or not(st.get(s)or{}).get('accn'))or'.'not in s and s in fls and filing_fields(root,st.get(s),td)[0]['pr']is None]
 gp=root/STORE/'global_profiles.json';ug=enable_global or global_fetch is not None or gp.is_file()or(root/_PC['s5m']).is_dir()
 gr=refresh_global_profiles(root,ns,now,fetch_info=global_fetch or _yap)if enable_global or global_fetch is not None else(dict((cp.safe_read_json(gp)or{}).get('rows')or{})if gp.is_file()else{})
 tb,ii=(_tw_biz(root),_load_macro_industries(root))if ug else({},{});rl,cc,pc=_nonus_catalog_tiers(root,td)if ug else({},{},{})
 gt=os_c.rights_gate(root,_PC['s5n'],now);sm={}if gt else load_statements(root,[s for s in nms if'.'in s],td.isoformat());ab,rs,ev=R_NO_FILING if ck else R_PENDING,{},{}
 for s in nms:
  if s in fls:
   fd,fl,pf=filing_fields(root,st.get(s),td)
   if ug and(fd['pr']is None or fd['cu']is None)and(fb:=nonus_profile_fields(s,gr.get(s),tb.get(s)if'.'in s else None,rl.get(s),cc.get(s),pc.get(s),ii.get(s))):
    if fd['pr']is None and fb['pr']:fd={**fd,'pr':fb['pr'],'prR':None}
    if fd['cu']is None and fb['cu']:fd={**fd,'cu':fb['cu'],'cuR':None}
  else:fd,fl,pf=(nonus_profile_fields(s,gr.get(s),tb.get(s)if'.'in s else None,rl.get(s),cc.get(s),pc.get(s),ii.get(s))if ug and('.'in s or bool(ck))else None)or{'pr':None,'prR':ab,'cu':None,'cuR':ab,'src':None},None,{}
  rs[s]={**fd,**(sec_capex(gu.read(ca.parent/'sec_pit',fls[s])if s in fls else None,fl,td)if'.'not in s else({'cx':None,'cxP':None,'cxR':R_RIGHTS}if gt else statement_capex(sm.get(s),td)))}
  if pf:ev[s]=pf
 old,bk=cp.safe_read_json(root/OUTPUT)or{},refused(root);gn=old['generated_at']if bk and isinstance(old.get('generated_at'),str)else now.astimezone(timezone.utc).strftime(_PC['s5x'])
 res={'schema':SCHEMA,'generated_at':gn,'complete':bool(ck)and not bk and all((st.get(s)or{}).get('checked')for s in fls),'rows':rs,'evidence':ev};cp.atomic_write_json(root/OUTPUT,res);return res
def is_fresh(old,nms,now,hrs):
 md=cp.try_do(lambda:datetime.fromisoformat(old['generated_at'].replace('Z','+00:00')),None,(KeyError,ValueError,AttributeError))
 return md is not None and old.get('schema')==SCHEMA and bool(old.get('complete'))and 0<=(now-md).total_seconds()<hrs*3600 and set(nms)<=set(old.get('rows')or{})
def main(argv=None):
 p=argparse.ArgumentParser();A=p.add_argument;A('--runtime-root',type=Path,default=ROOT);A('--max-requests',type=int,default=DAILY_SEC_REQUESTS,help=_PC['s5y']);A('--max-seconds',type=float,default=600.);A(_PC['s5o'],type=float,default=0.,help=_PC['s5z']);a=p.parse_args(argv)
 if is_fresh(cp.safe_read_json(a.runtime_root/OUTPUT)or{},card_symbols(a.runtime_root),datetime.now(timezone.utc),a.max_age_hours):print('SKIPPED_FRESH');return 0
 end=time.monotonic()+a.max_seconds;rs=collect(a.runtime_root,datetime.now(timezone.utc),max_requests=a.max_requests,stop=lambda:time.monotonic()>=end,enable_global=True)['rows'].values()
 print(json.dumps({'names':len(rs),**{k:sum(r[k]is not None for r in rs)for k in('pr','cu','cx')}}));return 3 if refused(a.runtime_root)else 0
if __name__=='__main__':raise SystemExit(main())
