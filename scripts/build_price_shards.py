#!/usr/bin/env python3
_7=isinstance;import sys as _sys_p,pathlib as _pl_p;ec=str(_pl_p.Path(__file__).resolve().parent);ec in _sys_p.path or _sys_p.path.insert(0,ec);import argparse,csv,functools,http.client,io,json,math,os,re,sqlite3,ssl,statistics,threading,time,urllib.error,urllib.parse,urllib.request,xml.etree.ElementTree as ET;from collections import Counter;from concurrent.futures import ThreadPoolExecutor;from datetime import date,datetime,timedelta,timezone;from pathlib import Path;from typing import Mapping;import core_primitives as cp;_PC=cp.py_cat();ac,a0,bs,ca=timedelta,enumerate,frozenset,sorted
if 1:_c,_k,_u,dY,dP,dS,dV,ed,eh,dZ,ee,_ak,ei,d7,d6,ef,d2,ej,d8,ek,_at,_au,_av,el,d9,ex,eK,ep,em,eq,en,eo,er,es,e1,eL,et,d_,_aM,ey,eM,fu,dT,_aR,ez,eA,dQ,eB,eC,eD,eE,eF,eN,e3,e4,eO,_be,eP,_bg,eQ,e7,eu,eR,eG,e8,eH,eS,e9,_br,eT,eU,eV,e_,_bx,fa,fb,gd,fc,fd,fv,fw,_bK,fe,fy,fz,fA,ff,fg,ev,fh,fi,fB,fj,fk,eW,eX,fl,fC,fD,fE,fF,fm,fG,fH,eY,fn,fI,fJ,fK,fL,fM,fN,fO,fP,fQ,fR,fS,fT,fU,fV,fW,fX,fY,fZ,f0,fo,f1,f2,f3,dO,dW,ea,aa,ab,ae,af,ag,ah,ai,aj,al,am,an,ao,ap,aq,ar,au,av,aw,ax,ay,az,aA,aB,aC,aD,aE,aF,aG,aH,aI,aJ,aK,aL,aM,aN,aO,aP,aQ,aR,aS,aT,aU,aV,aW,aX,aY,aZ,a1,a2,a3,a4,a5,a6,a7,a8,a9,a_,ba,bb,bc,bd,be,bf,bg,bh,bi,bj,bk,bl,bm,bn,bo,bp,bq,br,bu,bv,bw,bx,by,bz,bA,bB,bC,bD,bE,bF,bG,bH,bI,bJ,bK,bL,bM,bN,bO,bP,bQ,bR,bS,bT,bU,bV,bW,bX,bY,bZ,b1,b2,b3,b4,b5,b6,b7,b8,b9,b_,cb,cc,ce,cf,cg,ch,ci,ck,cm,cn,co,cq,cr,cs,ct,cu,cv,cw,cx,cy,cz,cA,cB,cC,cD,cE,cF,cG,cH,cI,cJ,cK,cL,cM,cN,cO,cP,cQ,cR,cS,cT,cU,cV,cW,cX,cY,cZ,c1,c2,c3,c4,c5,c6,c7,c8,c9,c_,da,dc,dd,de,df,dg,dh,di,dj,dk,dl,dm,dn,do,dp,dq,dr,ds,dt,du,dv,dw,dx,dy,dz,dA,dB,dC,dD,dE,dF,dG,dH,dI,dJ,dK,dL,dM=_PC['ch_bp']
import public_options_provider_gate as price_gate;from core_primitives import LSE_API,_us_holidays,atomic_write_bytes,finite_float,opener_for,parse_utc_iso,sha256_hex;ROOT=Path(__file__).resolve().parents[1];_5,_ac,fp,eZ,dX,fq,ge,f4=cp.pos_float,timezone.utc,math.isfinite,re.fullmatch,cp.parse_iso_day,cp.try_do,cp.parse_utc_iso,cp.sha256_hex;d3=date.fromisoformat;ew=lambda s:urllib.parse.quote(s,safe='');OUTPUT=ROOT/ao;_d5=ROOT/aj;e0=aB;fr=(cp.safe_read_json(ROOT/ai)or{}).get(cU)or{};_J=dict(fr.get(cz)or{});gf={x:m for m,v in _J.items()for x in v};_a5={eU:2000,eV:1200,'UK':300,'HK':1500,eW:1000,_u:800};_R=20;gg={eU:'JPY',eV:'KRW','UK':aG,'HK':'HKD',eW:'CAD'};_M=ac(7);fs=ac(hours=2);SCHEMA=fH;f5=aa;FEEDS={k:tuple(v)for k,v in(fr.get('feeds')or{}).items()};_c0=ae;OPTIONAL_FEEDS={fw,fB};MINIMUM_ROWS={e3:3000,eu:800,fv:600,aO:250,aw:150,fc:800,fw:800,fB:400};_y=dict(fr.get(b_)or{});f6={m:i for i,m in a0(ag.split(),1)};bt=type(bv,(RuntimeError,),{});_try=cp.try_call;_req=cp.req;_rj=cp.rjson;_jd=cp.compact_json;write_cache_atomic=lambda path,a:cp.atomic_write_bytes(path,_jd(a).encode(),fsync_dir=False);lse_post=lambda a:cp.lse_post(a,f5);D0=json.loads
def http_get(c):
 if c.startswith(LSE_API):return lse_post(c)
 import gzip as _gz
 for a in range(3):
  try:
   with opener_for(c)(urllib.request.Request(c,headers={f3:f5,bK:_PC['s4i'],bA:'gzip'}),timeout=60)as r:d=r.read();return _gz.decompress(d)if d[:2]==b'\x1f\x8b'else d
  except(http.client.IncompleteRead,http.client.HTTPException,TimeoutError,urllib.error.URLError)as b:
   if a!=2:time.sleep(1.5*(a+1))
   else:raise b
number=lambda a:finite_float(str(a if a is not None else'').replace('$','').replace(',','').replace('%','').strip(),allow_str=True);_e1=lambda v:d if(m:=eZ(_PC['s3x'],str(v or'').strip()))and dX(d:=f'{int(m[1])+1911*(len(m[1])<4)}-{m[3]}-{m[4]}')else None;_X=lambda b,a:None if b is None or a is None or b-a<=0 else round(a/(b-a)*100,3);_T=lambda a:f'{m.group(3)}-{f6[m.group(1)]:02d}-{int(m.group(2)):02d}'if(m:=re.search(_PC['s3y'],str(a or'')))and m.group(1)in f6 else None;TWSE_CSV=_PC['s2r']
def tw_rows(a):
 t=a if _7(a,str)else a.decode(au)
 if t.lstrip()[:1]in('[','{'):return D0(t)
 h,*r=csv.reader(io.StringIO(t));_req(h[3:9:5]==['成交股數','收盤價'],bw);return[dict(zip(_PC['s47'].split(),x))for x in r]
twse_csv=lambda f:_try(lambda:r if len([*filter(lambda v:v[2],parse_feed(eu,r:=f(TWSE_CSV),'').values())])>=MINIMUM_ROWS[eu]else None);eI=lambda v:dX('-'.join(v.strip()[:10].split('/')[::-1]))
def parse_feed(p,q,e,o=None):
 if p==e3:b=D0(q.decode())[ej];g=_T(b.get('asOf')or b.get(dS)or'')or o;return{f:[d,number(r.get(c8)),g,d2]for r in b[_c]if(f:=str(r.get(d7)or'').strip().upper().replace('/','.').replace('^','-'))and(d:=number(r.get(dt)))and d>0}
 if p in(eu,fv):l,j=('Code',cf)if p==eu else(_PC['s3r'],'Close');return{str(r[l]).strip():[a,_X(a,number(r.get('Change'))),_e1(r.get('Date')),'TWD']for r in tw_rows(q)if r.get(l)and(a:=number(r.get(j)))and a>0}
 if p.startswith((fM,'lse-')):k,n,j,h,m,c,i=(D0(q.decode())[ej][_PC['s20']][_c],d7,bX,bl,cM,'SHARES','SEK')if p.startswith(fM)else(D0(q),'tidm',ep,bm,dk,'EQUITY',aG);return{f:[d,number(r.get(h)),t and str(t),str(r.get(ek)or i)]for r in k if(f:=str(r.get(n)or'').strip().upper())and(d:=number(r.get(j)))and d>0 and str(r.get(m)or c).upper()==c for t in[dX(str(r.get(bC)or'')[:10])]}
 if p==fc:_req([*map(next(csv.reader(io.StringIO(q.decode(au,br)),delimiter=';')).__getitem__,(2,3,4,8,9,13,14))]==['Symbol','Market',do,cP,_PC['s3z'],b4,_PC['s40']],aX)
 return{f'{_y[x]}|{r[2].strip().upper()}':[d,None,str(t if(t:=eI(r[9]))and(c-t).days>10 else c)if(c:=eI(r[14]))else None,r[4].strip()or bQ]for r in csv.reader(io.StringIO(q.decode(au,br)),delimiter=';')if len(r)>=15 and(x:=r[3].split(',')[0].strip().replace(dM,''))in _y and r[2].strip()and(d:=number(r[13])or number(r[8]))and d>0}if p==fc else{}
YAHOO_STATE=ROOT/ej/eL/aP;gh=re.compile(_PC['s2y']);_YB=15,45,120;f7=lambda p:_try(lambda:D0(p.read_text('utf-8')),{})or{}
def yahoo_cooldown(now=None,path=None):return max(0.,float(f7(path or YAHOO_STATE).get(aY)or 0)-(time.time()if now is None else now))
def yahoo_mark(a,now=None,path=None):
 p=path or YAHOO_STATE;t=time.time()if now is None else now;o=f7(p);n=int(o.get(fj)or 0)+1 if a else 0
 if not(a or o.get(fj)or o.get(aY)):return 0
 _try(lambda:(p.parent.mkdir(parents=True,exist_ok=True),atomic_write_bytes(p,json.dumps({aY:t+_YB[min(n,3)-1]if n else 0,fj:n}).encode(),fsync_dir=False)));return n
CLOSE_UTC={e9:390,eU:420,eV:420,'HK':520,'UK':1035,_u:1035,'SWEDEN':1035,'US':1290,eW:1290}
def bar_final(m,d,at):
 n=CLOSE_UTC.get(m,1440);return at>=datetime.fromisoformat(d).replace(tzinfo=_ac)+ac(minutes=n)if d is not None else at.weekday()>4 or not 420*(n>600)<=at.hour*60+at.minute<n
def row_final(m,r,s,g=None):a=s.get(dP)or();return _try(lambda:bar_final(m,r[2],ge(((a[r[-1]]if type(r[-1])is int and-1<r[-1]<len(a)else None)or{}).get(eo)or s.get(dY)or g)),False)
def last_session(a,at,m=None):
 d=(at-ac(minutes=a)).date()
 while d.weekday()>4 or m=='US'and d in _us_holidays(d.year):d-=ac(1)
 return d
dR=lambda s,t,k=dY:_try(lambda:t-parse_utc_iso(s[k]),ac(99));_mode=lambda R:max(set(v),key=v.count)if(v:=[r[2]for r in R])else None
def dU(m,s,now):
 l=str(last_session(CLOSE_UTC.get(m,1440),now,m));r=(s or{}).get(_c)or{};g={}
 for k,v in r.items():g.setdefault((v[-1],k.rpartition('|')[0]),[]).append(v)
 return l if any(len(v)*50>=len(r)and(_mode(v)or l)<l for v in g.values())else None
def close_due(m,at,now,s=None):n=CLOSE_UTC.get(m,1440);return bool((s or{}).get(az))or at>now+ac(minutes=5)or last_session(n,at,m)<last_session(n,now,m)or now-at>=fs and bool(l:=dU(m,s,now))and(r:=s.get(a3)or[])[:2]!=[l,3]and dR(r,now,2)>=fs
def _carry(s,p,now=None,i=None):
 f=p.get(dP)or[];m={};o=[j for j,x in a0(f)if i in(None,x.get('id'))and(now is None or dR({eo:p.get(dY),**x},now,eo)<=_M)]
 for k,v in(p.get(_c)or{}).items():
  if k not in s[_c]and _7(v,list)and v and v[-1]in o:
   if v[-1]not in m:m[v[-1]]=len(s[dP]);s[dP].append({**f[v[-1]],b7:True})
   s[_c][k]=[*v[:-1],m[v[-1]]]
 return s
d4=lambda p,now,i=None:_carry({**p,dP:[],_c:{}},p,now,i)
def _tail(o,p,now,F,m):
 n=sum(k not in o[_c]for k in p.get(_c)or())
 if n and(yahoo_cooldown()>0 or n*20>len(p[_c])):F.append(f'yahoo-{m.lower()}:PARTIAL');_carry(o,p,now)
 return o
def _misdated(d,p):
 o=[(r,p[k])for k,r in d.items()if k in p];a=_mode(d.values());b=_mode(v for _,v in o);s=[abs(r[0]/v[0]-1)>5e-4 for r,v in o if r[2]==a and v[2]==b and v[0]];return a and b and(a<b or len(s)>=50 and(sum(s)*2>len(s)if a==b else sum(s)*5<len(s)))
def build(fetch=http_get,now=None,prev=None):
 now=now or datetime.now(_ac);f=now.strftime(eY);e={};c=[];b=[];D={};J=set();q=prev or{}
 for a,(i,m)in FEEDS.items():
  h=b if a in OPTIONAL_FEEDS else c
  try:
   if l:=a==eu and twse_csv(fetch):m=TWSE_CSV
   l=l or fetch(m);j=_try(lambda:_T(D0(fetch(_c0).decode())[ej].get(dS)or''))if a==e3 else None;d=parse_feed(a,l,f,j)
  except Exception as n:h.append(f'{a}:{type(n).__name__}');continue
  if len(d)<max(MINIMUM_ROWS[a],(i!=e9)*.8*next((x.get(_c,0)for x in(q.get(i)or{}).get(dP)or()if x.get('id')==a),0)):h.append(f'{a}:TOO_SMALL:{len(d)}')
  elif i=='US'and(_mode(d.values())or'')<str(last_session(CLOSE_UTC[i],now,i))or _misdated(d,(q.get(i)or{}).get(_c)or{}):h.append(f'{a}:STALE_ASOF');J.add(i)
  else:
   g=e.setdefault(i,{_at:SCHEMA,_au:i,dY:f,dP:[],_c:{}});o=len(g[dP]);g[dP].append({'id':a,ey:m,eo:f,fC:sha256_hex(l),_c:len(d)})
   for k,r in d.items():
    if row_final(i,r:=[*r,o],g):g[_c].setdefault(k,r)
    else:D.setdefault(i,set()).add(k)
 for i,k in D.items():
  if dR(p:=q.get(i),now)<=_M:_carry(e[i],{**p,_c:{x:v for x,v in p[_c].items()if x in k and row_final(i,v,p)}},now)
 for i in J:
  if dR(p:=q.get(i),now)<=_M and(r:=_carry(e[i],p,now)if i in e else d4(p,now))[_c]:e[i]=r
 _req(e,_PC['s3g']+','.join([*c,*b]),bt);return{_at:SCHEMA,dY:f,d9:c,eN:b,dV:e}
def _sane(b,a):
 i=max(0,len(b)-7);w=b[i:]
 if len(w)<2:return b
 m=statistics.median_low([r[1]for r in w][:len(w)-1]);P=math.prod(n/d for t,n,d in a if t>=w[0][0]);return b[:i]+[r for r in w if any(.05<=r[1]/m*f<=20 for f in(1,P,1/P)if.004<=f<=250)]
def yahoo_symbols(identity=_d5):
 d={m:{}for m in _J};a={}
 for g in _rj(identity)[bY].values():
  for r in g[_c]:a.setdefault((r[1],r[0]),[]).append(r)
 for(c,e),f in a.items():
  if(m:=gf.get(c))and len({r[2]for r in f})==1 and all(r[6]==cv or r[6]==bB and c in('HKEX','TSX','TSXV')for r in f):d[m][(e.zfill(4)if m=='HK'and e.isdigit()and len(e)<4 else e if m in(eU,eV)else e.rstrip('.').replace('.','-').replace(' ','-'))+'.'+_J[m][c]]=f'{c}|{e}'if m==_u else e,f[0][7]if m in('HK','UK',_u)else d2 if m==eW and e.endswith('.U')else gg[m]
 return d
def wanted(market,symbols,c,at,now,hours):
 c=c or{};at=_try(lambda:parse_utc_iso(at));n=CLOSE_UTC.get(market,1440)
 if at is None or close_due(market,at,now,c)or ac(hours=hours)<=now-at<ac(hours=4*hours):
  a=str(last_session(n,now,market));b=c.get(_c)or{};return{y:s for y,s in symbols.items()if((b.get(s[0])or(0,0,None))[2]or'')<a}
 return symbols if now-at>=ac(hours=4*hours)else{}
def _spark(c,n=0,*,now_ts=None):
 d={}
 try:b=default_http_fetch(_yahoo_failover_url(_bx+_PC['s4h']+urllib.parse.quote(','.join(c)),n))[0]
 except urllib.error.HTTPError as z:
  if z.code!=404:raise
  return d
 a=time.time()if now_ts is None else now_ts
 for x in(x for x in D0(b)['spark'][eX]or()if x.get(a7)):
  r=x[a7][0];m=r[d_];e=lambda t:str(datetime.fromtimestamp(t+(m.get(aT)or 0),_ac).date());v=((r.get(fo)or{}).get(a2)or[{}])[0].get(aW)or();s={e(t):float(p)for t,p in zip(r.get(av)or(),v)if p and p>0};t,p=m.get(_PC['s27']),m.get(_PC['s21'])
  if s and t and p and p>0 and e(t)>=min(s):s[e(t)]=float(p)
  if t and a-t<1800:s.pop(e(t),0)
  d[x[d7]]=ca(s.items()),m.get(_PC['s41'])if s and t and e(t)==max(s)else None
 return d
_spark._accepts_now=True
def yahoo_shard(market,symbols,now,fetch=None,stop=lambda:False):
 fetch=fetch or _spark;g=now.strftime(eY);a={};e=ca(symbols,key=lambda y:(y.endswith('.DE'),y));B=[(e[i:i+_R],0)for i in range(0,len(e),_R)];d=l=0
 def m(b):
  try:return fetch(*b,now_ts=now.timestamp())if getattr(fetch,cm,False)else fetch(*b)
  except Exception as z:return z
 with ThreadPoolExecutor(4)as x:
  while B and l<3 and not(stop()or yahoo_cooldown()>0):
   w,B=B[:4],B[4:];R=[*x.map(m,w)];o=[b for b,r in zip(w,R)if _7(r,Exception)];l=l+1 if len(o)==len(w)else 0;yahoo_mark(any(gh.search(repr(r))for r in R if _7(r,Exception)));B=[(c,n+1)for c,n in o if n<2]+B;d+=sum(n>1 for _,n in o)
   for y,(b,u)in((y,s)for r in R if _7(r,dict)for y,s in r.items()if y in symbols):
    if s:=_sane([(n,v)for n,v in b if bar_final(market,n,now)],()):*s,(n,h)=s;f=s.pop()[1]if s else None;k,j=symbols[y];a[k]=[round(h,4),round(u,3)if u is not None and n==b[-1][0]else round((h/f-1)*100,3)if f else None,n,j,0]
 return{_at:SCHEMA,_au:market,dY:g,dP:[{'id':e4,ey:e0,eo:g,fC:sha256_hex(json.dumps(a,sort_keys=True)),_c:len(a)}],_c:a,**({az:True}if B or d else{})}
def _eu_merge(t,y,a):
 f=[i for i,s in a0(t[dP])if s.get('id')!=e4];r={k:[*v[:-1],f.index(v[-1])]for k,v in t[_c].items()if v[-1]in f}
 for k,(*v,n)in a.items():
  if k not in r or(v[2]or'')>=(r[k][2]or''):r[k]=[*v,len(f)+n]
 return{**t,dP:[*(t[dP][i]for i in f),*(y if _7(y,list)else[y])],_c:r}
def main(y=None):
 p=argparse.ArgumentParser()
 for k,t,d in(df,Path,OUTPUT),(_PC['s22'],float,0.),(_PC['s3h'],float,20.),(cX,float,math.inf):p.add_argument(k,type=t,default=d)
 c=p.parse_args(y);B=time.monotonic()+c.seconds;z=lambda:B-time.monotonic();g=datetime.now(_ac);h=lambda d:(g-parse_utc_iso(d[dY])).total_seconds()/3600;e=_try(lambda:_rj(c.output));i=_try(lambda:h(e))if e is not None else None
 if i is not None and-.1<i<c.if_older_than_hours:print(json.dumps({ef:b5,c5:round(i,1)}));return 0
 q=(e or{}).get(dV)or{}
 try:a=build(now=g,prev=q)
 except bt as n:print(json.dumps({ef:bJ,cs:str(n)}));return 1
 E=_try(yahoo_symbols)or{_u:{}};u=set(a[dV])-{_u};v={m for m in q if(q[m]or{}).get(az)}-u
 for x in[*a[d9],*a[eN]]:
  if(m:=FEEDS.get(x.split(':',1)[0],(None,))[0])in a[dV]and dR(q.get(m),g)<=_M:_carry(a[dV][m],q[m],g)
 for m,s in q.items():
  if m not in a[dV]and dR(s,g)<=_M and(r:=d4(s,g))[_c]:a[dV][m]=r
 def C():
  while 0<(w:=yahoo_cooldown())<z()-30:time.sleep(w+1)
  return z()<15 or yahoo_cooldown()>0
 def D(m,I,at):
  H=wanted(m,E[m],q.get(m),at,g,c.yahoo_every_hours);v.discard(m)
  if not H and E[m]:return
  o=yahoo_shard(m,H,g,stop=C)
  if o.pop(az,0):v.add(m)
  if(G:=len(H)==len(E[m])and m not in v)and len(o[_c])<_a5[m]:a[d9].append(f'yahoo-{m.lower()}:TOO_SMALL');return
  if m=='UK':
   for k,r in o[_c].items():
    if(p:=(I.get(_c)or{}).get(k))and p[3]==r[3]and p[0]:
     if.007<r[0]/p[0]<.014:r[0]=round(r[0]*100,4)
     elif 70<r[0]/p[0]<140:r[0]=round(r[0]/100,4)
  if o[_c]:return _tail(o,I,g,a[d9],m)if G else _carry(o,I,g)
 def A():
  for m,o in a[dV].items():
   if l:=_try(lambda:dU(m,o,g)):r=(q.get(m)or{}).get(a3)or[0];n=r[0]==l;o[a3]=r if n and dR(r,g,2)<fs else[l,min(3,r[1]+1)if n else 0,g.strftime(eY)]
   o.pop(az,None);m in v and o.update(more=True)
  if(b:=max(len(_jd(o).encode())for o in a[dV].values()))>1900000:raise bt(f'PRICE_SHARD_TOO_LARGE {b}')
  write_cache_atomic(c.output,{**a,d9:a[d9]+[f'yahoo-{m.lower()}:LATER'for m in ca(v)]});return b
 try:
  T=[]
  for m in E.keys()-u:p=q.get(m)or{};Y=d4(p,g,e4)if m==_u else p;T.append((max((x.get(eo)or''for x in Y[dP]),default='')if m==_u else p.get(dY)or'',m,Y))
  f=a[dV].get(_u);j=lambda Y,G:{**_eu_merge(f or{_at:SCHEMA,_au:_u,dP:[],_c:{}},Y[dP],Y[_c]),dY:max(G,(f or{}).get(dY)or'')};a[dV].update({m:j(Y,G)for G,m,Y in T if m==_u and Y[_c]});v.update(m for G,m,_ in T if wanted(m,E[m],q.get(m),G,g,c.yahoo_every_hours))
  for F,m,Y in ca(T,key=lambda x:x[:2]):
   o=D(m,Y,F)
   if m in v and yahoo_cooldown()>60:B=time.monotonic()
   if o:a[dV][m]=j(o,g.strftime(eY))if m==_u else o;A()
  b=A()
 except bt as n:print(json.dumps({ef:bJ,cs:str(n)}));return 1
 print(json.dumps({ef:aD,dH:{m:len(s[_c])for m,s in a[dV].items()},d9:a[d9],eN:a[eN],'later':ca(v),_PC['s13']:b}));return 0 if not a[d9]and not v else 2
gi=ROOT/_br/fE;eJ=dv,cD,bP,cE;f8=el,ez,dW,ea;_U=el,ez,dW;_r=60;_x=7;_L=365;_D=730;gj=4;_e2=re.compile(_PC['s2z']);_g=dX;_l=cp.finite_float;f9=lambda v,b,a:v if _7(v,str)and b<=len(v.strip())<=a else None
def _b4(d):
 if not _7(d,dict)or d.get(el)not in eJ or(l:=_g(d.get(ez)))is None or(h:=_g(d.get(dW)))is None or not ac(0)<=h-l<=ac(_r)or(g:=d.get(ea),g is not None if d[el]==bP else not _7(g,dict)or not f9(g.get(eF),1,80)or(i:=g.get(d7))is not None and not(_7(i,str)and _e2.match(i)))[-1]:return
 f=None if d[el]==bP else{eF:g[eF].strip(),d7:i}
 if not _7(a:=d.get(dP),list)or not 1<=len(a)<=gj or any(not _7(s,dict)or not(_7(j:=s.get(ey),str)and j.startswith(du)and len(j)<=400)or _g(s.get(fe))is None or not f9(s.get(fh),10,400)or not _7(k:=s.get(eT),list)or not k or any(c not in f8 for c in k)for s in a):return
 b=[{ey:s[ey],fe:s[fe],eT:ca(set(s[eT]),key=f8.index),fh:s[fh].strip()}for s in a];e={c for s in a for c in s[eT]};return None if not set(_U)<=e or f is not None and ea not in e else{el:d[el],ez:d[ez],dW:d[dW],ea:f,dP:b}
def load(path=None):return(lambda a:(_req(a.get(bL)==1 and _7(a.get(fi),dict),aM),{b:d if(d:=_b4(c))is not None else(_ for _ in()).throw(ValueError(f'LISTING_LINEAGE_RECORD {b}'))for b,c in a[fi].items()})[1])(_rj(path or gi))
request_start=lambda asof,years=3:fq(lambda:asof.replace(year=asof.year-years),lambda:asof.replace(year=asof.year-years,day=28),ValueError);_d1=lambda a,b,c:_try(lambda:_l((b/a)**(365.25/c)-1),exc=ArithmeticError)if fp(a)and fp(b)and a>0 and b>0 and c>=_L else None;BASES_Q=tuple(_PC['s3i'].split());BASES_A=BASES_Q;TYPES=tuple(ev+b for b in BASES_Q)+tuple(al+b for b in BASES_A)+tuple(p+b for b in(_PC['s48'],_PC['s49'],_PC['s4a'],_PC['s4b'],_PC['s4c'],_PC['s3s'])for p in(ev,al))+tuple(dl+b for b in(cn,_PC['s42'],af,_PC['s43'],c6,_PC['s44'],co));URL=_bx+_PC['s30'];NON_SEC_SUFFIXES=tuple(s for s,m in cp.markets_registry().items()if m[dI]);url_for,url_windows_for=lambda symbol,p1,p2:URL.format(symbol=ew(symbol),types=','.join(TYPES),p1=p1,p2=p2),lambda symbol,now_ts:(url_for(symbol,now_ts-8*365*86400,now_ts-487*86400),url_for(symbol,now_ts-4*365*86400,now_ts))
def parse(s):
 a={}
 for e in D0(s.decode())[cN][eX]or[]:
  for b in TYPES:
   if c:=[{dQ:i[dQ],fX:i.get(fX),dT:{ab:float(i[dT][ab])}}for i in e.get(b)or[]if i and _7((i.get(dT)or{}).get(ab),(int,float))and not _7(i[dT][ab],bool)]:a[b]=ca(c,key=lambda r:r[dQ])
 for g in(ev,al):
  d,m,h=({r[dQ]:r[dT][ab]for r in a.get(g+k)or()}for k in(_PC['s3s'],af,cq));a.pop(g+_PC['s3s'],None)
  for r in a.get(g+_PC['s43'])or():
   t,j=r[dQ],r[dT][ab];f,l=d.get(t),h.get(t)
   if f is not None and l is not None and(0<m.get(t,0)*.99<=j or j<0<l)and abs(f-l)<abs(j-l):r[dT][ab]=f
 for g,n in(ev,fm),(al,fn):
  if not a.get(n)and(o:=a.get(g+_PC['s42'])):
   l,p=({r[dQ]:r[dT][ab]for r in a.get(g+k)or()}for k in(af,aA));q=[l.get(r[dQ],math.nan)+p.get(r[dQ],math.nan)for r in o];a[n]=[{**r,dT:{ab:v}}for r,v in zip(o,q)]if all(v>0 for v in q)else o
 _req(any(r[dT][ab]>0 for k in(fm,fn,aE,aU)for r in a.get(k,[])),bx);return a
def on_one_basis(h,i):
 for a,b in(ev,fm),(al,fn):
  e=lambda m:(lambda p,c:{d:p[d]+c[d]for d in p.keys()&c.keys()})(*({r[dQ]:r[dT][ab]for r in(m or{}).get(a+k)or()}for k in(af,aA)));f,j,l=i.get(b)or[],e(i),e(h);g={r[dQ]for r in f}
  if f and all(d in j and abs(j[d]-r[dT][ab])<=.001*abs(j[d])for r in f for d in(r[dQ],)):i[b]=ca([{**r,dT:{ab:v}}for r in(h or{}).get(b)or()if r[dQ]not in g and(v:=l.get(r[dQ],0))>0 and abs(r[dT][ab]-v)>.005*v]+f,key=lambda r:r[dQ])
 return i
def merge_series(f,h,c=20,e=8):return{b:[a[d]for d in ca(a)[-(c if b.startswith(ev)else e):]]for b in ca(set((f or{}).keys())|set(h.keys()))if(a:={str(r[dQ]):r for g in((f or{}).get(b)or(),h.get(b)or())for r in g if _7(r,dict)and r.get(dQ)})}
gk=ROOT/_br/fF;_O=ROOT/ej/eL/'v21'/fD;_w=bb;SHARD_SCHEMA=fH;PROVIDER_ID=_PC['s2s'];_q=_PC['s2t'];T05_USER_AGENT=_PC['s2u'];YAHOO_USER_AGENT=_PC['s2v'];_ua_for_url=lambda a:YAHOO_USER_AGENT if(urllib.parse.urlsplit(str(a)).hostname or'').lower().endswith(cJ)else T05_USER_AGENT;dN='QQQ',cF;TARGET_CURRENCIES=tuple(_PC['s3j'].split());_h=_PC['s2w'];_b0=_PC['s2x'];_z=_bx+_PC['s31'];gl=_bx+_PC['s32'];_n=.55;gm=3;_j=1.,2.;_i=.6;_B=100000;MAX_CACHE_AGE=ac(4);COMPATIBLE_PRICE_MARKETS=tuple(_PC['s3k'].split());SUFFIX_MARKET_CURRENCY={s:(m.get(cb,m[_au]),m.get(c3)or m['ccy'])for s,m in cp.markets_registry().items()};SHARES_TAGS=('dei',_PC['s37'],eQ),(bg,_PC['s38'],eQ),(cV,_PC['s39'],eQ),(bg,_PC['s3a'],_PC['s3b']);_a4=2,3,4,5,10;f_=lambda:cp.utc_now(floor_sec=True);_iso=cp.utc_iso;_K=f4;_a1=lambda e,d,n:None if len(f:=[c for c in e[-(n+1):]])<n+1 or any(not(_7(c,(int,float))and not _7(c,bool)and c>0)for c in f)else round(statistics.stdev([math.log(b/a)for a,b in zip(f,f[1:])])*math.sqrt(d)*1e2,1);SUBUNIT_CCY={aG:'GBP','ZAC':'ZAR','ILA':'ILS'}
def normalize_quote_currency(a,fallback=d2):return aG if(s:=str(a if a is not None and str(a).strip()else fallback).strip())in('GBp','GBx',aG)else s.upper()
def symbol_market_currency(symbol):return SUFFIX_MARKET_CURRENCY.get('.'+a.rsplit('.',1)[1],('US',d2))if'.'in(a:=symbol.strip().upper())else('US',d2)
def gn(b):a=__import__('core_primitives');return a.price_target_symbols(b)
def load_adr_map(path=gk):
 c={}
 for a,b in ca((_rj(path).get(fi)or{}).items()):
  if(e:=str(b['adr']).strip().upper())and(d:=_5(b[aZ]))is not None:c[e]={bn:a,aZ:d,fk:b.get(fk),fy:[*c.get(e,{}).get(fy,[]),a]}
 return c
class RateLimiter:
 _lock=threading.Lock()
 def __init__(self,min_interval=_n,*,monotonic_fn=time.monotonic,sleep_fn=time.sleep):self.min_interval,self._monotonic,self._sleep,self._last=max(0.,float(min_interval)),monotonic_fn,sleep_fn,None
 def wait(self):
  with self._lock:
   a=self._monotonic()
   if self._last is not None and(b:=self.min_interval-(a-self._last))>0:self._sleep(b);a=self._monotonic()
   self._last=a
_ctx=functools.cache(lambda:(b:=ssl.create_default_context(),_try(lambda:b.load_verify_locations(cafile=__import__('certifi').where()),None,ImportError))[0])
def default_http_fetch(b,*,timeout=30.):
 with urllib.request.urlopen(urllib.request.Request(b,headers={f3:_ua_for_url(b),bK:_PC['s4d']}),timeout=timeout,context=_ctx())as a:return a.read(),a.headers.get(cg,_PC['s3t'])
_yahoo_failover_url=lambda b,a:b if a<=0 or a%2==0 else b.replace(_bx,fa,1)if b.startswith(_bx)else b.replace(fa,_bx,1)if b.startswith(fa)else b
def _m(i,d,h,*,c=gm,e=time.sleep):
 b=None
 for f in(a for a in range(max(1,c))if(a and e(_j[min(a-1,len(_j)-1)]),h.wait())):
  try:return d(_yahoo_failover_url(i,f))
  except urllib.error.HTTPError as g:b=g;g.code in(400,401,403,404,410)and(_ for _ in()).throw(g)
  except(http.client.HTTPException,OSError)as g:b=g
 assert b is not None;raise b
def _I(f):_req(c4 not in(d:=f.decode()).upper()and dm not in d.upper(),aQ);_req((a:=next((i for i in ET.fromstring(d).iter(f'{{{_b0}}}Cube')if i.attrib.get(cQ)),None))is not None,aR);b=str(a.attrib[cQ]).strip();d3(b);c={bQ:1.,**{e:g for h in a if eZ(dr,e:=h.attrib.get(ek,'').strip().upper())and(g:=_5(h.attrib.get('rate','').strip(),allow_str=True))}};_req(d2 in c,aV);return b,c
def sync_fx_to_pit_store(f,*,pit_conn=None,db_path=None):
 if not _7(d:=((f.get('fx')if _7(f.get('fx'),Mapping)else f)or{}).get(e_)if _7(f,Mapping)else None,Mapping)or pit_conn is None and db_path is None or not(e:=[{'ccy':str(c).upper(),c9:a[et],ee:a[ee],c_:str(a.get(d6)or't05_fx')}for c,a in d.items()if _7(a,Mapping)and cp.canonical_day(a.get(et))and _5(a.get(ee))is not None]):return 0
 import global_universe as gps;b=pit_conn if pit_conn is not None else gps.connect(db_path)
 try:return gps.upsert_fx_daily(b,e)
 finally:pit_conn is None and gps.close_safely(b)
def _W(*,t,j,n,g=TARGET_CURRENCIES,l=time.sleep,k=None):
 i=_iso(t);d={d2:{ee:1.,et:t.date().isoformat(),d6:dg,er:None}};h={};e=None;f=None;b={};a=None
 try:
  a,b=_I(_m(_h,j,n,e=l)[0])
  if e is None and d2 in b:e=b[d2];f=a;d[bQ]={ee:round(e,8),et:a,d6:_PC['s3u'],er:_h}
 except Exception as r:h[bZ]=type(r).__name__
 _5(e)and b and(o:=_5(b.get(d2,e)))and[d.__setitem__(m,{ee:o/u,et:a or f,d6:_PC['s45'],er:_h})for m in ca(set(g)|set(b))if m not in d and(u:=_5(b.get(m)))]
 for m in(c for c in g if c not in d):
  try:
   q=f'{m}USD=X'
   if p:=_s(_m(gl.format(pair=ew(q)),j,n,e=l)[0])[eq]:d[m]={ee:round(p[-1][1],10),et:p[-1][0].isoformat(),d6:_PC['s46'],er:f'{e0}quote/{q}'}
   else:h[m]=bE
  except Exception as r:h[m]=type(r).__name__
 s={'base':d2,dY:i,cW:f or a,e_:d,'errors':h}
 if k is not None:sync_fx_to_pit_store(s,pit_conn=k)
 return s
def eg(r,now):
 m=r.get(d_)or{};o=int(_l(m.get(aT))or 0);D=lambda t:datetime.fromtimestamp(t+(o if t%86400 else 0),_ac).date();e=gb(r);t=m.get(_PC['s27'])
 if now and not e:d=D(now);return D,None if bar_final(symbol_market_currency(str(m.get(d7)or''))[0],str(d),datetime.fromtimestamp(now,_ac))else d,None
 if not now:return D,None,None
 l=now<e+1200;return D,D(e)if l else None,D(t)if type(t)is int and _5(m.get(_PC['s21']))and(D(t)<D(e)or not l)else None
def _s(m,now=None):
 e=(D0(m.decode()).get(ct)or{}).get(eX)or[];_req(e and _7(e[0],dict),fd);h=e[0];f=h.get(av)or[];l=h.get(fo)or{};b=(l.get(eS)or[{}])[0].get(eS);a=(l.get(a2)or[{}])[0].get(aW);_req(b is not None,ax);_req(len(f)==len(b)and len(f)<=4096,fG);g={};c=0;D,x,y=eg(h,now);q=(h.get(bG)or{}).get(dO)
 for i,n in a0(f):
  d=D(n)if type(n)is int else None
  if d and d==x:continue
  j=d and _5(b[i]);v=_5(a[i])if _7(a,list)and i<len(a)else None
  if d and d==y and j is None:j=v=_5(h[d_][_PC['s21']])
  if j is None:c+=1
  else:g[d]=j,v
 return{d_:h.get(d_)or{},eq:[(d,*g[d])for d in ca(g)],dO:{D(k[_k]):{_k:D(k[_k]).isoformat(),eH:k.get(eH),eG:k.get(eG),f1:k.get(f1)}for k in(q.values()if _7(q,dict)else())if _7(k,dict)and type(k.get(_k))is int},eR:c}
go=lambda a,b:sum(1 for i in range(1,abs((b-a).days)+1)if(min(a,b)+ac(i)).weekday()<5);_d9=lambda r,a,w=0.,e=True:bool((n:=_5(a.get(eH)))and(d:=_5(a.get(eG)))and abs(r*n/d-1.)<=(.05 if(m:=max(n/d,d/n))>=1.2 else.015 if m>=1.05 and e and abs(r-w)<1e-6 else-1));_S=lambda r:any(abs(r/k-1.)<=.03 or abs(r*k-1.)<=.03 for k in _a4)
def _E(g,j,b,d=False):
 f=[];a=[];m=lambda l,h,v,w,k:{eK:l,_k:h.isoformat(),cc:round(v*1e2,2),ce:round(w*1e2,2),cA:k}
 for i in range(1,len(g)):
  (_,o,q),(h,n,p)=g[i-1],g[i];c=abs(n/o-1.);e=abs(p/q-1.)if q and p else abs(n/o-1.);k=next((s for u,s in j.items()if go(h,u)<=2),None);r=c>.48 and _S(n/o);u=lambda:{_k:h.isoformat(),dn:round((p/q-1. if e>=c and q and p else n/o-1.)*1e2,2)}
  if(c>b or k and(_S(n/o)or _d9(n/o,k,q and p and p/q or 0.,k.get(_k)==str(h))))and(k or not d):return m(aF if k else fb,h,c,e,k),f,a
  if d and r and not k:f.append({**u(),e7:True});continue
  if max(c,e)<=b:continue
  if e>b and c<=b and k:a.append(k);continue
  if not d:return m(fb,h,c,e,None),f,a
  f.append(u())
 if g:t={s[_k]for s in a};a+=[k for u,k in ca(j.items())if g[0][0]<=u<=g[-1][0]and k[_k]not in t]
 return None,f,a
_P=lambda c,b,a=_i:(lambda q,_,v:(q,v))(*_E(c,b,a));assess_outliers=lambda b,splits,a=_i:_E(b,splits,a,True)
def d5(b,a):
 if not _7(b,Mapping):return None
 c=_l(b.get(fA));e=b.get(fI)is True or c is not None and-.25<=c<=.35
 if not a:return(c if c is not None else 0.)if e else None
 f=b.get(fS);g=ca((d,v)for r in(f if _7(f,list)else())if _7(r,(list,tuple))and len(r)==2 and(d:=dX(r[0]))is not None and(v:=_5(r[1])))
 if not g and e and(h:=dX(b.get(fJ)))is not None and(i:=dX(b.get(dS)))is not None and h<i:g=[(h,1.),(i,1.+(0. if c is None else c))]
 if not g:return None
 k=0.
 for j in a:
  if not _7(j,Mapping)or(l:=dX(j.get(_k)))is None:return None
  m,n=max(((d,v)for d,v in g if d<l and(l-d).days<=460),default=None),min(((d,v)for d,v in g if d>=l and(d-l).days<=460),default=None)
  if m is None or n is None or(n[0]-m[0]).days>460 or not-.25<=(o:=n[1]/m[1]-1.)<=.35:return None
  if abs(o)>abs(k):k=o
 return k
def adjudicate_price_jumps(root,symbol,bars,splits,b,a=None):
 if not b:return False,[],a6
 if d5(a,b)is None:return False,list(b),am
 c=[{k:v for k,v in j.items()if k!=e7}for j in b];return True,c,aC
def mask_jump_windows(metrics,g,*,shares_continuous=False):
 a=dict(metrics)
 if not g:return a
 c=max(g,key=lambda j:str(j[_k]));n=f"含 {c['date']} 單日 {c['move_pct']:+.0f}%{(f' 等 {len(g)} 次跳動'if len(g)>1 else'')}"
 if shares_continuous:a[ed]=n+_PC['s3l'];return a
 b=[str(j[_k])for j in g];f=a.get(eh)is not None;h=_l(a.get(ex))
 for k in ei,e1,ex:
  if(e:=a.get(k+'_start'))is not None and any(e<=d for d in b):a.update({k:None})
 a[eh]=None if a.get(ex)is None else a.get(eh);a[eM]=None if a.get(eP)is not None and any(a[eP]<=d for d in b)else a.get(eM)
 if a.get(eh)is None and(f or(i:=dX(a.get(dS)))is not None and(l:=dX(a.get(_bg)))is not None and(i-l).days>=725 and(h is None or h>-1.)):m=dict(a.get(fR)or{});m[eh]=aI;a[fR]=m
 a[ed]=n+'，已查核'+(_PC['s3m']if c.get(e7)else'');return a
def _a(n,*,h=None,g=None):
 b=[(d,a)for d,a,_ in n];r={dS:None,ep:None,fQ:None,fz:None,ei:None,fU:None,e1:None,fV:None,ex:None,fW:None,eh:None,eM:None,eP:None,fu:fY}
 if not b:return r
 e,f=b[-1];u=str(g or request_start(e,years=3));F=str(min(d for d,c in b if _7(c,(int,float))and fp(float(c))and float(c)>0));E=_g(h[dW])if h else None
 if not(q:=[(d,c)for d,c in b if E is None or d>=E]):return r
 def j(days):return w[-1]if(w:=[(d,c)for d,c in q if d<=e-ac(days)])and(e-q[0][0]).days>=days-5 else None
 z=j(182);m=j(365);t=j(730);D,y,s=(_l(f/a[1]-1.)if a else None for a in(z,m,t));p=_l((1.+s)**.5-1.)if s is not None and s>-1. else None;o=None;i=None;G=dc if p is not None else(bc if E is not None and q[0][0]==E and _d1(q[0][1],f,(e-E).days)is not None else fY)
 if m and 360<=(e-m[0]).days<=370:
  i=m[0].isoformat();l=0.;k=0.
  for d,c in(x for x in q if x[0]>=m[0]):l=max(l,c);k=min(k,(c-l)/l)if l>0 else k
  o=round(k,6)
 A=n[-1][2];C=n[-2][2]if len(n)>=2 else None;B=A if A is not None else f;v=C if A is not None and C is not None else b[-2][1]if len(b)>=2 else None;return{dS:e.isoformat(),ep:round(B,6),bD:round(f,6),fQ:round(v,6)if v is not None else None,fz:round((B/v-1.)*1e2,3)if v and v>0 else None,ei:round(D,6)if D is not None else None,fU:z[0].isoformat()if z else None,e1:round(y,6)if y is not None else None,fV:m[0].isoformat()if m else None,ex:round(s,6)if s is not None else None,fW:t[0].isoformat()if t else None,eh:round(p,6)if p is not None else None,eM:o,eP:i,fu:G,_bg:F,gd:u}
def extract_sec_dei_shares(facts,today=None):
 if not _7(b:=facts.get(eE),Mapping):return None
 t=today or f_().date();C=[]
 for f,e,c in SHARES_TAGS:
  a={}
  for r in((b.get(f)or{}).get(e)or{}).get('units',{}).get(eD)or[]:
   if _7(r,Mapping)and(h:=_5(r.get('val')))and cp.canonical_day(g:=str(r.get('end')or''))and cp.canonical_day(d:=str(r.get(a1)or''))and max(g,d)<=str(t):
    if g not in a or(d,h)>a[g]:a[g]=d,h
  if a:C.append((max(a),f,e,c,a))
 m=max(C)[0]if C else''
 if not C or(t-d3(m)).days>400:return None
 for k,f,e,c,a in C:
  if(d3(m)-d3(k)).days<=200:l,n=a[k];i=d3(k);j=min(((abs((i-d3(s)).days-365),s,u)for s,(_,u)in a.items()if 270<=(i-d3(s)).days<=460 and u>0),default=None);o=round(n/j[2]-1.,6)if j else None;p=[[g,s]for g,(_,s)in ca(a.items())[-24:]];return{eD:n,dS:k,a1:l,'tag':f'{f}:{e}',ch:c,d6:b1,fS:p,**({fJ:j[1],cu:j[2],fA:o,fI:-.25<=o<=.35}if j and o is not None else{})}
def _C(e,*,a=_O,root=None,today=None):
 i=Path(root)if root is not None else a.parents[3]if len(a.parents)>=4 else ROOT;j=i.resolve().parent/'Cache';d={}
 for l in a,j/ah,j/an:
  if l.is_file():
   for m,n,_,_ in _try(lambda p=l:cp.iter_sec_tickers(_rj(p)),(),(OSError,ValueError,KeyError,TypeError)):d.setdefault(n.upper(),m)
 o=cp.safe_read_json(i/ap,{})
 for k,v in(((o.get(bu)if _7(o,Mapping)and _7(o.get(bu),Mapping)else o).get(dL)if _7(o,Mapping)else None)or{}).items():
  if _7(v,Mapping)and v.get('t')and str(k).isdigit():d.setdefault(str(v['t']).upper(),int(k))
 if not d:return{}
 b,q={},j/dG
 for f in e:
  if(c:=d.get(u:=str(f or'').upper()))is None:continue
  h=x if _7(x:=cp.safe_read_json(j/_PC['s4j']/f'CIK{c:010d}.json'),Mapping)else None
  if h is None and q.is_dir()and _7(r:=_try(lambda c=c:pit_store.read(q,c),None,Exception),Mapping)and _7(r.get(eE),Mapping):h={dZ:c,eE:r[eE]}
  if _7(h,Mapping)and(g:=_try(lambda s=h:extract_sec_dei_shares(s,today),None,Exception)):b[u]=g
 return b
def compute_market_cap(g,e,h,*,adr_ratio=None,splits=None,asof=None):
 if g is None or(a:=_5(h.get(eD))if h else None)is None:return{fK:None,_be:None,eD:None,fL:None,fT:None,aS:adr_ratio}
 if adr_ratio is None and(f:=dX(h.get(a1)or h.get(dS)))and(q:=dX(str(asof))):
  for k,s in(splits or{}).items():
   if f<k<=q and(n:=_5(s.get(eH)))and(m:=_5(s.get(eG))):a=a*n/m
 c=str(h.get(ch)or eQ);d=a/adr_ratio if adr_ratio is not None and adr_ratio>0 and adr_ratio!=1. and c!='ads'else a;b=round(g*d,2);return{fK:b,_be:round(b*e,2)if _5(e)else None,eD:a,fL:d,cw:h.get(dS),b9:c,fT:h.get(d6)or h.get('tag'),aS:adr_ratio}
def eb(l,Y,f,G,e,t):a,_,b=l.rpartition('.');n=f'{a}.{"TW"if b=="TWO"else"TWO"}';return _try(lambda:r if(r:=(lambda W:(W,_s(W,t)))(_m(Y.replace(ew(l),ew(n),1),f,G,e=e)[0]))[1][eq]else None)
def _pit_fb(root,l,ccy,c):
 f=Path(root)/ay
 if not f.is_file():return None
 def e():
  h=pit_store.connect(f,readonly=True);Q=_PC['s3c']
  try:
   g=h.execute(Q,(l,c)).fetchall()
   if not g and l.endswith(('.TW','.TWO')):a,_,b=l.rpartition('.');g=h.execute(Q,(f'{a}.{"TWO"if b=="TW"else"TW"}',c)).fetchall()
   i=[(d3(d),float(m if m and m>0 else n),float(n if n and n>0 else m))for d,m,n,_ in g if(m and m>0)or(n and n>0)];return(b'PIT_FALLBACK',{eq:i,dO:{},d_:{ek:g[-1][3]or ccy},eR:0})if i and(d3(c)-max(i)[0]).days<=10 else None
  finally:h.close()
 return _try(e)
def collect_prices_fx(*,now=None,symbols=None,fetch_fn=default_http_fetch,shares_map=None,lineage_map=None,adr_map=None,min_interval=_n,monotonic_fn=time.monotonic,sleep_fn=time.sleep,root=ROOT,pit_conn=None,deadline=None):
 i=(now or f_()).astimezone(_ac).replace(microsecond=0);_req(price_gate.price_provider_admitted(PROVIDER_ID,root,today=i.date()),aq,price_gate.PublicPricesProviderError);G=RateLimiter(min_interval,monotonic_fn=monotonic_fn,sleep_fn=sleep_fn);y=list(symbols)if symbols is not None else gn(root);T=dict(adr_map)if adr_map is not None else load_adr_map(root/_br/fF);lineage_map=_try(lambda:load(root/_br/fE),{})if lineage_map is None else lineage_map;u=_C(y,a=root/ej/eL/'v21'/fD,root=root,today=i.date())
 if shares_map:u.update({k.upper():dict(v)for k,v in shares_map.items()})
 C=_W(t=i,j=fetch_fn,n=G,l=sleep_fn,k=pit_conn)
 if pit_conn is None and Path(root).resolve()!=ROOT.resolve()and(O:=Path(root)/ej/eL/bf).is_file():sync_fx_to_pit_store(C,db_path=O)
 z=C[e_];h=request_start(i.date(),years=3);p2=int(i.timestamp());p1=int(datetime(h.year,h.month,h.day,tzinfo=_ac).timestamp());q=lambda l,K,B,st,Z,**Q:{d7:l,_au:K,ek:B,_ak:dh,ef:st,eK:Z,d6:_q,er:f'{e0}quote/{l}',**Q};yp=Path(root)/ar;yl=fetch_fn is default_http_fetch;ad=i.date().isoformat()
 def x(l):
  K,F=symbol_market_currency(l);Y=_z.format(symbol=ew(l),period1=p1,period2=p2);cd=yl and yahoo_cooldown(path=yp)>0;ab=lambda:(eb(l,Y,fetch_fn,G,sleep_fn,p2)if K==e9 and not cd else None)or(_pit_fb(root,l,F,ad)if yl else None)
  try:_req(not cd,bF);W,_=_m(Y,fetch_fn,G,e=sleep_fn);w=_s(W,p2);yl and yahoo_mark(False,path=yp)
  except Exception as X:
   yl and getattr(X,'code',0)==429 and yahoo_mark(True,path=yp)
   if not(V:=ab()):return q(l,K,F,_aR,type(X).__name__)
   W,w=V
  if not w[eq]and(V:=ab()):W,w=V
  p=w[eq];B=normalize_quote_currency(w[d_].get(ek),F)
  if not p:return q(l,K,B,b2,dJ)
  g,A=_P(p,w[dO]);m=[];e=None
  if g is None or g[eK]==fb:
   g,m,A=assess_outliers(p,w[dO])
   if g is None and m and m[-1][_k]==p[-1][0].isoformat():e=m.pop();p=p[:-1]
  if g is not None:return q(l,K,B,f0,g[eK],quarantine=g)
  aa,m,_=adjudicate_price_jumps(root,l,p,w[dO],m,u.get(l))if m else(False,[],a6);f=mask_jump_windows(_a(p,h=lineage_map.get(l),g=h),m,shares_continuous=aa)if m else _a(p,h=lineage_map.get(l),g=h);f[ed]=(f.get(ed,'')+'；'if m else'')+f"最新報價跳動未確認（{e['date']} 單日 {e['move_pct']:+.0f}%，沿用前一日收盤）"if e else f.get(ed);not e and ed in f and f[ed]is None and f.pop(ed,None)
  if f[dS]is None or f[ep]is None:return q(l,K,B,fN,fN)
  L=z.get(SUBUNIT_CCY.get(B,B));D=L[ee]if L else None;M=(round(D*.01,10)if B in SUBUNIT_CCY else D)if D is not None else None;o=T.get(l);V=compute_market_cap(f[ep],M,u.get(l),adr_ratio=o[aZ]if o else None,splits=w[dO],asof=f[dS]);P=W==b'PIT_FALLBACK';return{d7:l,_au:K,ek:B,_ak:_av,ef:aD,d6:bo if P else _q,er:None if P else f'{e0}quote/{l}',bU:_K(W),eo:_iso(i),cY:len(p),eR:w[eR],dO:A,**({b6:m+([e]if e else[])}if m or e else{}),**({'hv30':hv}if not any(j[_k]>=p[max(0,len(p)-22)][0].isoformat()for j in m)and(hv:=_a1([a for _,a,_ in p],252,21))is not None else{}),**f,_PC['s3n']:M,di:[[d.isoformat(),round(a,4)]for d,a,_ in p[::-1][:5*156:5][::-1]],cZ:L[d6]if L else None,c1:round(f[ep]*M,6)if M is not None else None,**V,**({bH:o[bn],cC:o.get(fk)}if o else{})}
 t={P:x(P)for P in dN if deadline is None or monotonic_fn()<deadline};I=tuple(_PC['s3v'].split());c={};s=[]
 for l in y:
  if deadline is not None and monotonic_fn()>=deadline:R,J=symbol_market_currency(l);c[l]=q(l,R,J,fO,be)
  else:
   E=x(l)
   if E[_ak]==_av:
    E[e8]={n:{k:P[k]for k in I}for n in dN if(P:=t.get(n)or{}).get(_ak)==_av}
    for S,U in(_PC['s4e'],'QQQ'),(_PC['s4f'],cF):P=E[e8].get(U);E[S]=round(E[ei]-P[ei],6)if E.get(ei)is not None and P and P.get(ei)is not None else None
   else:E.get(ef)==f0 and s.append({d7:l,**E[cS]})
   c[l]=E
 N=sum(1 for r in c.values()if r[_ak]==_av);H=sum(1 for r in c.values()if r.get(ef)==fO);return{_at:_w,dY:_iso(i),by:int(i.timestamp()),cx:PROVIDER_ID,bR:price_gate.OPERATOR_ACCEPTED_STATUS,dd:cy,'fx':C,e8:t,dw:c,fZ:s,dx:{bV:len(c),'quoted':N,dj:len(c)-N,fZ:len(s),bk:H,bd:sum(1 for b in t.values()if b[_ak]==_av),bW:ca(z),_PC['s3o']:sum(1 for r in c.values()if r.get(_be)is not None)}}
_G=1.;_b=5e5;ga=60;_e=20;_c4=10;HISTORY_YEARS=3;REBUILD_MAX_SECONDS=9e2;TOP_N=200;ft={'0.3M':3e5,'0.5M':_b,'1M':1e6};gq=bs((dy,dz,dA,dB,dC));gr=bs(_PC['s3p'].split());gs=re.compile(_PC['s33'],re.I);gt=bs(('15-12G','15-15D'));_A=bs(('25','25-NSE','15-12B',dD));LIVE_OTC=da;_N=3;_v=7200;_TICKER_OK=bs(_PC['s34']);_Z=lambda d:d.year*10000+d.month*100+d.day;_b5=lambda n:date(n//10000,n//100%100,n%100);_c6=lambda a,today:{'v':pit_store.VERSION,dZ:a,'at':today.isoformat(),'m':None,'i':[],'r':{},'c':None,eE:{}}
def gu(c,D):
 f={}
 for e in((c.get(bG)or{}).get(dO)or{}).values():
  b,a=(_l(e.get(k))if _7(e,dict)else None for k in(eH,eG))
  if b and a and b>0 and a>0 and b!=a and type(e.get(_k))is int:f[_Z(D(e[_k]))]=[b,a]
 return[[d,*f[d]]for d in ca(f)]
def gb(a):b=(((a.get(d_)or{}).get(_PC['s4k'])or{}).get(dK)or{}).get('end');return b if type(b)is int and b>0 else None
def _c1(c,a):k=c.get('k');b=c.get('re');return a is not None and type(k)is int and type(b)is int and k<b+1200<=a and a-k>=_v
def parse_bars_with_meta(A,now=None):
 b=((D0(A.decode()).get(ct)or{}).get(eX)or[None])[0];_req(_7(b,dict),fd);f=b.get(av)or[];n=b.get(fo)or{};q=(n.get(a2)or[{}])[0];g=q.get(aW)or[];p=q.get('volume')or[];j=(n.get(eS)or[{}])[0].get(eS)or[];t=q.get('open')or[];m=q.get('high')or[];s=q.get('low')or[];_req(len(f)<=4096 and len(g)==len(f),fG);e={};D,x,y=eg(b,now);z=b.get(d_)or{}
 for i,u in a0(f):
  if type(u)is not int or(q:=D(u))==x:continue
  w=q==y and _l(g[i])is None;c=_l(z[_PC['s21']]if w else g[i])
  if c and c>0:d=_Z(q);a=_l(j[i])if i<len(j)else None;v=_l(z.get(_PC['s4g'])if w else p[i]if i<len(p)else None);o,h,r=(_l(l[i])if i<len(l)else None for l in(t,m,s));e[d]=[d,c,a if a and a>0 else c,int(v)if v and v>0 else 0,*([o,h,r]if o is not None and h is not None and r is not None and 0<r<=min(o,c)and max(o,c)<=h else())]
 s=gu(b,D);return _sane([e[k]for k in ca(e)],s),normalize_quote_currency(z.get(ek),'')or None,s,gb(b),[v for k in(dp,c7)if eZ(bp,v:=str(z.get(k)or'').strip()[:40])]
_c7=lambda e,d,today:(lambda c,a:[a[k]for k in ca(a)if k>=c])(_Z(request_start(today,HISTORY_YEARS)-ac(10)),{b[0]:b for b in e}|{b[0]:b for b in d})
def bars_file(a,ticker):_req(ticker and len(ticker)<=15 and set(ticker)<=_TICKER_OK and not ticker.startswith('.'),aH);return a/cp.bar_cache_name(ticker)
def prune_bars(b,live,now_ts,days=30.):return[]if(a:=_try(lambda:list(os.scandir(b)),exc=OSError))is None else ca([cp.bar_cache_sym(e.name)for e in a if e.is_file()and e.name.endswith('.json')and cp.bar_cache_sym(e.name)not in live and now_ts-e.stat().st_mtime>days*864e2 and not Path(e.path).unlink(missing_ok=True)])
class SortedBars(list):
 __slots__=cG,
 def __init__(self,a=(),*,sorted_ok=True):super().__init__(a);self._sorted_ok=sorted_ok
 def __setitem__(self,k,v):self._sorted_ok=False;return super().__setitem__(k,v)
 def append(self,v):self._sorted_ok=False;return super().append(v)
 def extend(self,a):self._sorted_ok=False;return super().extend(a)
 def insert(self,i,v):self._sorted_ok=False;return super().insert(i,v)
 sort=list.sort
def load_bars(d,ticker):return fq(lambda:[]if not _7(a:=D0(cp.read_shared(bars_file(d,ticker))),list)else SortedBars(a,sorted_ok=True)if(c:=0,bool(a)and all(type(b)is list and len(b)>=2 and type(b[0])is int and 19000101<=b[0]<=99991231 and b[0]>=c and[c:=b[0]]for b in a))[-1]else a,list,(OSError,ValueError))
def load_bars_tail(path,n=30):
 if n<=0:return[]
 try:
  p=Path(path);e=p.stat().st_size;w=max(4096,130*n)
  if e>w:
   try:
    with p.open('rb')as f:f.seek(e-w);d=f.read()
    i=len(d)
    for _ in range(n):
     if(i:=d.rfind(b'[',0,i))<1:break
    if i>0 and _7(c:=D0(b'['+d[i:]),list)and len(c)>=n and all(_7(b,list)and len(b)>1 and type(b[0])is int for b in c)and all(x[0]<=y[0]for x,y in zip(c,c[1:])):return c[-n:]
   except ValueError:pass
  if not e or not _7(a:=D0(cp.read_shared(p)),list):return[]
  if len(a)>1 and all(_7(b,list)and len(b)>1 and type(b[0])is int for b in a)and any(x[0]>y[0]for x,y in zip(a,a[1:])):a=ca(a,key=lambda b:b[0])
  return a[-n:]
 except(OSError,ValueError):return[]
_fetch_bars_with_meta=lambda e,b,c,f,g,sleep_fn,now=None:(lambda a:parse_bars_with_meta(_m(_z.format(symbol=ew(e),period1=a(f),period2=a(g)+86400),b,c,e=sleep_fn)[0],now))(lambda d:int(datetime(d.year,d.month,d.day,tzinfo=_ac).timestamp()));fetch_bars=lambda c,a,b,d,e,sleep_fn:_fetch_bars_with_meta(c,a,b,d,e,sleep_fn)[0];_H=fetch_bars
def liquidity(bars,asof):return None if not(a:=[b for b in bars if b[0]<=_Z(asof)])else(lambda c,e:(lambda d:{aK:_b5(a[-1][0]).isoformat(),aL:a[-1][1],en:round(d,2),ba:len(c),ds:a[-1][1]>=_G,'dv_ok':len(c)>=_e and d>=_b,'tiers':{k:len(c)>=_e and d>=v for k,v in ft.items()}})(statistics.median(e)if e else 0.))(a[-ga:],[b[1]*b[3]for b in a[-ga:]if b[3]is not None])
def terminal_reason(recent,q,today,sic=None):
 m=pit_store;p=(q or request_start(today,HISTORY_YEARS))-ac(365);o=(q or today)+ac(120);c=[];h=set();a=set();n=len(recent.get(_aM,[]))
 for b,j,i,l in zip(recent.get(_aM,[]),recent.get(ff,[]),recent.get(ci,[])or['']*n,recent.get(_PC['s3w'],[])or['']*n):
  b==b3 and a.update(str(i).split(','))
  if(k:=dX(j))and p<=k<=o:c.append((a_ if b=='6-K'and gs.search(str(l or''))else b,k));b==b3 and h.update(str(i).split(','))
 return cH if'1.03'in h else cK if sic in m.SPAC_SIC and'2.01'not in a else('MERGER'if any(f in gq|{a_}and g-ac(365)<=d<=g for f,d in c)else dq)if(e:=[d for f,d in c if f in gr])and(g:=min(e))else cr if any(f in gt for f,_ in c)else eO
def item_day(recent,b):return min(a)if(a:=[d for f,d,i in zip(recent.get(_aM,[]),recent.get(ff,[]),recent.get(ci,[])or['']*len(recent.get(_aM,[])))if f==b3 and b in str(i).split(',')and _7(d,str)and pit_store._DAY.fullmatch(d)])else None
def delisting_day(recent):return max(a)if(a:=[d for f,d in zip(recent.get(_aM,[]),recent.get(ff,[]))if f in _A and _7(d,str)and pit_store._DAY.fullmatch(d)])else None
def gv(b,c,a):t=_7(c,urllib.error.HTTPError)and c.code in(400,404,410)or _7(c,ValueError)and str(c)in a;b['f']=_N if t else b.get('f',0)+1;return t
_hold=lambda s,t:bool(t and s.get('f')and 0<=t-s.get('ak',0)<_v)
def gw(a):c=[b[1]for b in a if len(b)>=4 and b[1]>0];return any(min(r)>=1.85 or max(r)<=.55 for t in range(1,len(c)-4)for r in[(c[t]/c[t-1],sum(c[t:t+5])/5/c[t-1])])
def _rebase(g,h,splits,prev):
 if not h or any(len(b)<4 for b in(*g,*h)):return False
 e={b[0]:b for b in h}
 for s,c,a in splits:
  if not(_5(c)and _5(a)):continue
  d=[b for b in g if b[0]<s];f=[b[1]/e[b[0]][1]for b in d if b[0]in e and e[b[0]][1]>0]
  if[s,c,a]not in prev and d and(f and abs(statistics.median(f)*a/c-1)<=.2 or h[0][0]>=s and h[0][1]>0 and abs(d[-1][1]/h[0][1]*a/c-1)<=.35):
   for b in d:b[1:3],b[3],b[4:]=[x*a/c for x in b[1:3]],int(round(b[3]*c/a)),[x*a/c for x in b[4:]]
 f=[(b,e[b[0]])for b in g if b[0]in e and min(b[1],b[2],e[b[0]][1],e[b[0]][2])>0]
 if not f:return bool(g)and g[-1][1]>0 and abs(h[0][1]/g[-1][1]-1)>.25
 k=statistics.median(n[2]/b[2]for b,n in f)
 for b in g:
  if b[0]<h[0][0]and abs(k-1)>.02:b[2]*=k
 return abs(statistics.median(b[1]/n[1]for b,n in f)-1)>.05
_PL=threading.Lock()
def refresh(ticker,t,q,fetch_fn,limiter,today,sleep_fn,r=None,now_ts=None):
 f=dict(t or{})
 if _hold(f,now_ts):return f
 i=load_bars(q,ticker);h=None;j=request_start(today,HISTORY_YEARS);l=bool(i)and f.get(ck)!=2
 with _PL:
  if m:=l and bool(r)and r[0]>0:r[0]-=1
 d=[]if m and gw(i)or ticker.endswith(('.AX','.NZ'))and any(_b5(b[0]).weekday()==6 for b in i)else[list(b)for b in i];n=lambda s:_fetch_bars_with_meta(ticker,fetch_fn,limiter,s,today,sleep_fn,*[now_ts]if now_ts else())if fetch_bars is _H else(fetch_bars(ticker,fetch_fn,limiter,s,today,sleep_fn),None,[]);e,u,x=None,False,False
 try:
  a,h,o,*g=n(_b5(d[-1][0])-ac(7)if d and not m else j)
  if d and _rebase(d,a,o,f.get('sp')or[]):a,h,o,*g=n(j);d=[]
  e=g[0]if g else None;c=_c7(d,a,today);u=bool(c)
  if c:f['f']=0;f.pop('ak',None)
  else:
   f['f']=int(f.get('f',0))+1;f.pop('re',None)
   if now_ts is not None:f['ak']=int(now_ts)
  if o:={s[0]:s for s in[*(f.get('sp')or[]),*o]}:f['sp']=ca(o.values())[-8:]
  if a and(m or not d):f[ck]=2
  if eZ(cO,ticker)and g[1:]:f.update(zip('n',g[1]))
 except(ValueError,OSError)as p:
  c=i;x=not gv(f,p,(fd,))
  if x and now_ts:f['ak']=int(now_ts)
 if c:write_cache_atomic(bars_file(q,ticker),c);f.update(s=aD,first=_b5(c[0][0]).isoformat(),**{k:v for k,v in(liquidity(c,today)or{}).items()if k in(aK,aL,en,ba)},**{'c':h}if h else{});f.setdefault('u',f.get(aK))
 else:f['s']=_bK if f.get('f',0)>=_N else _aR
 f['a'if f['s']==_aR or c and x else'u']=today.isoformat()
 if now_ts is not None and u:f.update(k=int(now_ts),**({'re':int(e)}if c and e else{}))
 return f
def gx(f,a,h,*,b,d=time.monotonic):
 j=pit_store;g=d();k=pit_store.listing(a);c=0;i=[(int(e.name[3:13]),e)for e in ca((e for e in os.scandir(f)if e.is_file()and j.CIK_FILE.fullmatch(e.name)),key=lambda e:e.name)if int(e.name[3:13])not in k or k[int(e.name[3:13])]<e.stat().st_mtime]
 for l,e in i:
  if b is not None and d()-g>=b:break
  j.write(a,fq(lambda:j.record(_rj(e.path),l,h,e.stat().st_mtime_ns),lambda:_c6(l,h),(OSError,ValueError,UnicodeError,AttributeError)));c+=1
 return{cI:j.scan_all(a),eB:c,fg:len(i)-c,eA:c==len(i)}
_Y=lambda h,n,d,g,i:(lambda e,a:([a.setdefault(c,o)for o,j in((bM,ca(set(d))),(bN,list(g)))for c in j if c in e],[a.__setitem__(c,f2)for _,_,c in ca((-f.count(cT),-(l.get('c')or 0.),c)for c in ca(e-set(a))for l in(n.get(f'{c:010d}')or{},)for f in([(l.get('r')or{}).get(r)for r in pit_store.SCAN_RULES],)if'FAIL'not in f and cT in f)],(lambda b:(b,{**{k:sum(1 for c in b if a[c]==k)for k in(bM,bN,f2)},'cap':i,bO:len(a)-len(b)}))(list(a)[:i]))[-1])({m[dZ]for m in h if not m.get(aJ)},{})
def rebuild(r,u,s,today,*,historical,sic,last_tickers,names,cohort_tickers,top_ciks,cap,max_seconds,clock_fn=time.monotonic,listing=None):
 q=pit_store;f=clock_fn();j=gx(u,s,today,b=max_seconds,d=clock_fn)
 if not j[eA]:return{eA:False,eB:j[eB],fg:j[fg],bi:round(clock_fn()-f,1)}
 a=j[cI];g=q.parse_exchange_lines(r);d={x[dZ]for x in g};h=ca(({int(k)for k in a}|set(historical))-d);e={c:[tuple(x)for x in a[f'{c:010d}']['i']]if f'{c:010d}'in a else None for c in d};e.update({c:[tuple(x)for x in a[f'{c:010d}']['i']]if f'{c:010d}'in a else[(historical[c]['lf'],historical[c][_aM])]for c in h});b=q.build(today,g,e,sic,[{dZ:c,fl:last_tickers.get(c),eF:names.get(c)or(historical.get(c)or{}).get(eF,'')}for c in h],listing);o={x[fl]:x[dZ]for x in g};l,n=_Y(b[eC],a,[o[t]for t in cohort_tickers if t in o],top_ciks,cap);p=set(l);i=[{**{k:m[k]for k in(dZ,'filer',em)},**({aJ:True,'lf':(historical.get(m[dZ])or{}).get('lf'),**({a9:True}if m.get(a9)else{}),**({'xd':m['xd']}if m.get('xd')else{})}if m.get(aJ)else{}),**({bq:True}if m[dZ]in p else{})}for m in b[eC]];return{eA:True,dS:b[dS],bh:{**b[bh],cL:n},eC:i,eB:j[eB],bi:round(clock_fn()-f,1)}
gy,plan,is_live,gc=lambda a:int(f4(a),16)%7,lambda a,b,today,now_ts=None:[t for*_,t in ca({(u,not m.get(bq),t)for m in a for t in m[em]for d in(b.get(t)or{},)if not _hold(d,now_ts)for u in(d.get('u')or'',)if not u or u<today.isoformat()and(m.get(bq)or gy(t)==today.weekday()or u<=(today-ac(8)).isoformat())or u==today.isoformat()and _c1(d,now_ts)})],lambda s:s.get('s')==aD and(d3(s['u'])-d3(s[aK])).days<=_c4,lambda a,today:bool(a and a.get(d8)and(a[d8]!=eO or a.get('tu','')>=(today-ac(30)).isoformat()))
def needs_terminal(m,names,today,c=None):
 b=[names[t]for t in m[em]if t in names]
 if m.get(aJ):a=(c or{}).get(f"{m['cik']:010d}");return False if m.get(a9)and(m[em]and not b or any(s.get('s')==_aR for s in b))else True if a and'x301d'not in a else not any(is_live(s)for s in b)if a and a.get(d8)==LIVE_OTC else not gc(a,today)
 return bool(b)and not any(gc(s,today)for s in b)and all(s.get('s')in(aD,_bK)for s in b)and not any(is_live(s)for s in b)
def _F(b,d,g=None):
 f=Counter();a=Counter()
 for m in b:
  for c in[d[t]for t in m[em]if t in d],:f[es if m[em]and not c or any(s.get('s')==_aR for s in c)else aN if any(is_live(s)for s in c)and not m.get(a9)else'PRICED'if any(s.get('s')==aD for s in c)else b8]+=1;a[next((e[d8]for e in[(g or{}).get(f"{m['cik']:010d}"),*c]if e and e.get(d8)),es)]+=1
 return{eC:len(b),bj:dict(ca(f.items())),a5:dict(ca(a.items()))}
def settle(members,names,asof,p=None):
 b=list(members);c=_F([m for m in b if m.get(aJ)],names,p);b=[m for m in b if not m.get(aJ)];i=Counter();j=Counter();d=[];a=Counter();g=0;o=(asof-ac(_D)).isoformat()
 for m in b:
  n=[(t,names[t])for t in ca(m[em])if t in names]
  if l:=[(t,s)for t,s in n if is_live(s)]:
   t,s=min(l,key=lambda x:(-x[1][en],x[0]));g+=len(l)-1
   if s[aL]>=_G:j.update(k for k,v in ft.items()if s[ba]>=_e and s[en]>=v)
   f=cB if s[aL]<_G else bz if s[ba]<_e or s[en]<_b else a8
   if f==a8:d.append({dZ:m[dZ],fl:t,aL:s[aL],en:s[en],a4:s[a4]})
   i[f]+=1;a[cR if s[a4]<=o else bI]+=1
  else:
   e=next((s[d8]for _,s in n if s.get(d8)and s[d8]!=eO),None);h=[s for _,s in n if s.get('s')in(aD,_bK)];i[f'TERMINAL_{e}'if e else(eO if all(s.get(d8)for s in h)else fP)if h else es]+=1
   if e:a[f'TERMINAL_{e}']=a[f'TERMINAL_{e}']+1
 return{dS:asof.isoformat(),eC:len(b),dE:dict(ca(i.items())),_PC['s3d']:g,de:len(d),_PC['s3e']:{k:j[k]for k in ft},dF:dict(ca(a.items())),_PC['s3f']:round(100*sum(a.values())/len(b),2)if b else 0.,eA:not(i[es]or i[fP]or c[bj].get(es)or c[a5].get(es)),'floors':{c2:_G,_PC['s3q']:_b},bS:c,bT:d}
import global_universe as pit_store
if __name__=="__main__":raise SystemExit(main())