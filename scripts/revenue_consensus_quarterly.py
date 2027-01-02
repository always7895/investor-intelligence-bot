from __future__ import annotations;_G,_av,_br,_bx='rev','shares','contract_liability','diluted_latest';import argparse,functools,json,math,os,re,statistics,sys,urllib.parse,urllib.request;from bisect import bisect_right;from datetime import date,datetime,timedelta;from pathlib import Path;from typing import Any,Mapping;_O=str(Path(__file__).resolve().parent);_O in sys.path or sys.path.insert(0,_O);import build_identity_shards as sec_ticker_cache,core_primitives as cp;_PC=cp.py_cat();_X,Fa,Fb,Fc,Fd,Fe,Ff,Fg,Fh,Fi,Fj,Fk,Fl,Fm,Fn,Fo,Fp,Fq,Fr,Fs=lambda s,i=-1:s[len(s)+i],len,round,str,tuple,Exception,float,sorted,list,ValueError,OSError,enumerate,isinstance,frozenset,bool,date.fromisoformat,cp.pos_float,statistics.median,re.fullmatch,cp.parse_utc_iso;_Y,_Z,_e,_f,_g,_h,_i,_l,_m,_q,_r,_s,_u,_x,A0,A1,A2,A3,A4,A5,A6,A7,A8,A9,AA,AB,AC,AD,AE,AF,AG,AH,AI,AJ,AK,AL,AM,AN,AO,AP,AQ,AR,AS,AT,AU,AV,AW,AX,AY,AZ,Aa,Ab,Ac,Ad,Ae,Af,Ag,Ah,Ai,Aj,Ak,Al,Am,An,Ao,Ap,Aq,Ar,As,At,Au,Av,Aw,Ax,Ay,Az,A_,B0,B1,B2,B3,B4,B5,B6,B7,B8,B9,BA,BB,BC,BD,BE,BF,BG,BH,BI,BJ,BK,BL,BM,BN,BO,BP,BQ,BR,BS,BT,BU,BV,BW,BX,BY,BZ,Ba,Bb,Bc,Bd,Be,Bf,Bg,Bh,Bi,Bj,Bk,Bl,Bm,Bn,Bo,Bp,Bq,Br,Bs,Bt,Bu,Bv,Bw,Bx,By,Bz,B_,C0,C1,C2,C3,C4,C5,C6,C7,C8,C9,CA,CB,CC,CD,CE,CF,CG,CH,CI,CJ,CK,CL,CM,CN,CO,CP,CQ,CR,CS,CT,CU,CV,CW,CX,CY,CZ,Ca,Cb,Cc,Cd,Ce,Cf,Cg,Ch,Ci,Cj,Ck,Cl,Cm,Cn,Co,Cp,Cq,Cr,Cs,Ct,Cu,Cv,Cw,Cx,Cy,Cz,C_,D0,D1,D2,D3,D4,D5,D6,D7,D8,D9,DA,DB,DC,DD,DE,DF,DG,DH,DI,DJ,DK,DL,DM,DN,DO,DP,DQ,DR,DS,DT,DU,DV,DW,DX,DY,DZ,Da,Db,Dc,Dd,De,Df,Dg,Dh,Di,Dj,Dk,Dl,Dm,Dn,Do,Dp,Dq,Dr,Ds,Dt,Du,Dv,Dw,Dx,Dy,Dz,D_,E0,E1,E2,E3,E4,E5,E6,E7,E8,E9,EA,EB,EC,ED,EE,EF,EG,EH,EI,EJ,EK,EL,EM,EN,EO,EP,EQ,ER,ES,ET,EU,EV,EW,EX,EY,EZ,Ea,Eb,Ec,Ed,Ee,Ef,Eg,Eh,Ei,Ej,Ek,El,Em,En,Eo,Ep,Eq,Er,Es,Et,Eu,Ev,Ew,Ex,Ey,Ez,E_,F0,F1,F2,F3,F4,F5,F6,F7,F8,F9,FA,FB,FC,FD,FE,FF,FG,FH,FI,FJ,FK,FL,FM,FN,FO,FP,FQ,FR,FS,FT,FU,FV,FW,FX,FY,FZ=_PC['mc_rc'];ROOT=Path(__file__).resolve().parents[1];DEFAULT_CACHE_PATH=ROOT/Cl/Ae;YAHOO_ENDPOINT=_q;MIN_ANALYSTS,HISTORY_KEEP,MAX_AGE_HOURS,MAX_RESPONSE_BYTES=3,8,24,5*1024*1024;CURRENCIES,_5,_J=Fd(dict.fromkeys([Ah,'KRW','TWD','SEK','JPY','EUR','GBP','HKD','CNY',*(m[Ai]for m in cp.markets_registry().values())])),re.compile(B6),re.compile(A9);ConsensusCollectorError=type(Ba,(Fe,),{});is_finite_number=lambda a:cp.finite_float(a)is not None;_8=lambda a:a.get('raw')if Fl(a,dict)else a;_6=lambda a,b:a is None or Fl(a,Fc)and Fn(_5.match(a))and a<b;_4=cp.try_call;_C=Fl
def load_cache(cache_path=None):
 a=cache_path or DEFAULT_CACHE_PATH
 if not a.exists()or not(c:=cp.read_shared(a)).strip():return{}
 try:b=json.loads(c.decode())
 except Fe as d:raise ConsensusCollectorError(f'{CE}{a} ({d})')from d
 cp.req(_C(b,dict),f'{Bn}{a}',ConsensusCollectorError);return b
save_cache=lambda data,cache_path=None:cp.atomic_write_bytes(cache_path or DEFAULT_CACHE_PATH,json.dumps(dict(data),ensure_ascii=False,indent=2).encode())
def _j(h,g,i,c):
 d,e=h.get(Eh),h.get(D1)or{};b,f=_8(e.get('avg')),_8(e.get(Cn))
 if(e.get(D0)or c)==c and _C(d,Fc)and _5.match(d)and is_finite_number(b)and(b>=0)and not _C(f,Fn)and _C(f,(int,Ff))and Ff(f).is_integer()and int(f)>=i:return{Dg:g,_Z:d,_f:Ff(b),As:int(f),AA:c,B1:BI,**({A0:a}if _C(a:=h.get(EL),Fc)and _5.match(a)else{})}
def extract_quarterly_consensus(b,a,now):
 d=(a.get(BU)or{}).get(Di)if _C(a,dict)else None
 if not _C(d,Fh)or not d:return None
 i=d[0]if _C(d[0],dict)else{};g,f=(i.get(DK)or{}).get(FK),i.get(DL)or{};c=f.get(CW)or f.get(AA)
 if not _C(g,Fh)or not _C(c,Fc)or c not in CURRENCIES:return None
 e={}
 for t in g:
  if not _C(t,dict):continue
  p=t.get(Dg)
  if p in BG:
   if p in e:return None
   e[p]=t
  elif _C(p,Fc)and p.endswith('q'):return None
 if Ep not in e or(j:=_j(e[Ep],Ep,MIN_ANALYSTS,c))is None:return None
 h=_j(e.get(En)or{},En,MIN_ANALYSTS,c)
 if h and h[_Z]<=j[_Z]:return None
 return{AD:b,AB:cp.utc_iso(now),AA:c,B1:BI,E7:YAHOO_ENDPOINT.format(symbol=b),_e:[j,*([h]if h else[])],C3:[y for p in Dq if(y:=_j(e.get(p)or{},p,MIN_ANALYSTS,c))]}
def validate_consensus_entry(c,symbol=None):
 if not _C(c,dict)or(symbol and c.get(AD)!=symbol)or not _C(b:=c.get(AB),Fc)or not _J.match(b)or(c.get(AA)not in CURRENCIES)or not _C(a:=c.get(_e),Fh)or(not 1<=Fa(a)<=2)or not _C(c.get(C3,[]),Fh):return False
 return all(_C(q,dict)and _C(q.get(_Z),Fc)and is_finite_number(q.get(_f))and(q[_f]>=0)and(type(q.get(As))is int)and q[As]>=(MIN_ANALYSTS if i==0 else 0)and _6(q.get(A0),q[_Z])for i,q in[*Fk(a),*((0,y)for y in c.get(C3,[]))])
def _k(data):b=data;cp.req(_C(b,dict),BL,ConsensusCollectorError);a=(b.get(BU)or{}).get(Di);cp.req(a is None or _C(a,Fh)and Fa(a)<=8,BE,ConsensusCollectorError);return b
_I=lambda e:type(e).__name__==Cg or'429'in Fc(e)or CU in Fc(e);_yb=lambda:__import__('build_price_shards');_N=[0.0]
def _o(a):
 import random as c,time as b;d=__import__('yfinance')
 for i,h in Fk((F2,F1)):
  b.sleep(max(0.0,_N[0]+1.5+c.random()*0.5-b.monotonic()));_N[0]=b.monotonic()
  try:return _k(d.Ticker(a)._data.get_raw_json(f'{FX}{h}{AT}{a}',params={Ei:B8,EG:FE}))
  except Fe as e:
   if i or not _I(e):raise
   b.sleep(_yb()._YB[0])
history_of=lambda b,a:[v]if _C(v:=b.get(a),dict)else[e for e in v if _C(e,dict)]if _C(v,Fh)else[]
def refresh_symbol(symbol,now,max_age_hours=MAX_AGE_HOURS,fetch_json=None,cache_path=None,*,save=True,_cache=None):
 h,i,j=symbol,cache_path,fetch_json;e=load_cache(i)if _cache is None else _cache;a=history_of(e,h);d=a[-1]if a else None
 if _C(d,dict)and validate_consensus_entry(d,h)and(g:=Fs(d[AB],strict_z=True))is not None and 0<=(now-g).total_seconds()<=max_age_hours*3600:return d
 c=j(YAHOO_ENDPOINT.format(symbol=h))if j else(_o(h),_yb().yahoo_mark(False,path=(i or DEFAULT_CACHE_PATH).parent/AR))[0];cp.req((f:=Fa(json.dumps(c).encode()))<=MAX_RESPONSE_BYTES,f'{Ce}{f}{Dr}{MAX_RESPONSE_BYTES}',ConsensusCollectorError)
 if b:=extract_quarterly_consensus(h,c,now):
  e[h]=(a+[b])[-HISTORY_KEEP:]
  if save:save_cache(e,i)
  return b
_E=refresh_symbol;_c=lambda registry_path=None:cp.safe_read_json(registry_path or ROOT/CK/BV);registry_consensus_enabled=lambda registry_path=None:_C(a:=_c(registry_path),dict)and a.get(CV)is True
def registry_symbols(registry_path=None):
 d=registry_path;b=_c(d);c=[s.strip().upper()for s in(b.get(Br)or[]if _C(b,dict)else[])if _C(s,Fc)and s.strip()];a=cp.safe_read_json(Path(d or ROOT/CK/'x').resolve().parent.parent/Cl/Bj)
 if _C(a,dict):c+=[u for k,n in((DC,None),(Dc,None),(C_,None),(B_,25))for r in(a.get(k)or())[:n]if _C(r,dict)and _C(r.get(AD),Fc)and(u:=r[AD].strip().upper())]
 return Fh(dict.fromkeys(c))
def main():
 l=argparse.ArgumentParser()
 for k,p in(E9,{FG:'*',B7:None}),(Bm,{Dl:Ff,B7:MAX_AGE_HOURS}),(DO,{Dl:Path,B7:DEFAULT_CACHE_PATH}),(Cu,{Dl:Path,B7:None}):l.add_argument(k,**p)
 a=l.parse_args();g=cp.utc_now(floor_sec=True)
 if a.if_older_than_hours<0 or not math.isfinite(a.if_older_than_hours):return 2
 if a.symbols is None and not registry_consensus_enabled(a.registry_path):print(A1);return 0
 k=j=n=b=c=0;o=a.cache_path.parent/AR;e=registry_symbols(a.registry_path)if a.symbols is None else a.symbols;h,m=None,False
 for d in e:
  if k>=3 or _yb().yahoo_cooldown(path=o)>0:print(f'{Bu}{d}{Ab}');j+=1;continue
  try:
   if refresh_symbol is _E:
    if h is None:h=load_cache(a.cache_path)
    q=_X(history_of(h,d)or[None]);f=refresh_symbol(d,g,max_age_hours=a.if_older_than_hours,cache_path=a.cache_path,save=False,_cache=h)
    if f is not None and f is not q:m=True
   else:f=refresh_symbol(d,g,max_age_hours=a.if_older_than_hours,cache_path=a.cache_path)
   if f:print(f'{Es}{d}: {Fa(f.get(_e,[]))}{FA}');n+=1
   else:print(f'{Bx}{d}{E8}{MIN_ANALYSTS}{AF}');b+=1
  except Fe as i:
   if _I(i):k+=1;j+=1;_yb().yahoo_mark(True,path=o);print(f'{Bu}{d}{BH}');continue
   print(f'{DH}{d}: {i}');c+=1
  k=0
 if m and h is not None:save_cache(h,a.cache_path)
 print(f'{Bg}{Fa(e)}{Ee}{n}{Em}{b}{FM}{c}{Ds}{j}');return 0 if c==0 else 1
FORMS=Fm(Fm(_s));_U=(cp.safe_read_json(ROOT/CK/Aq)or{}).get(EO)or{};TAGS={**{k:Fd(v)for k,v in(_U.get(FV)or{}).items()},CN:Fd(t for a,t in cp.LTD_TAGS[1:]if a==A3),Ex:Fd(t for a,t in cp.IE_TAGS if a==A3),DZ:Fd(t for a,t in cp.FL_TAGS if a==A3),CR:Fd(t for a,t in cp.SBC_TAGS if a==A3)};IFRS_TAGS={**{k:Fd(v)for k,v in(_U.get(FY)or{}).items()},Ex:Fd(t for a,t in cp.IE_TAGS if a==A5),DZ:Fd(t for a,t in cp.FL_TAGS if a==A5),CR:Fd(t for a,t in cp.SBC_TAGS if a==A5)};KEYS,MERGE_KEYS,TAX_CAP,TAX_DEFAULT,STALE_DAYS,PREPAY_TTL_DAYS,TTM_SAME_PERIOD_DAYS,TTM_ALIGN_DAYS=Fd(A4),Fm({A_}),0.4,0.21,800,400,7,100;_a=functools.lru_cache(maxsize=4096)(Fo);_A=lambda a,b,c:abs((a-b).days)<=c;_fy=lambda r:350<=(_a(r[_Z])-_a(r[A0])).days<=380;_2=lambda*a:(max(b:=[_a(e)for e in a])-min(b)).days<=TTM_SAME_PERIOD_DAYS;_L=lambda a,b:{k:b if k==DD else a for k in KEYS}
def unit_of(k):
 a={}
 for i,f in(A3,TAGS[_G]),(A5,IFRS_TAGS[_G]):
  for j in f:
   for c,g in((((k.get(AV)or{}).get(i)or{}).get(j)or{}).get(D2)or{}).items():
    if d:=[r[_Z]for r in g if _C(r,dict)and r.get(Ea)in FORMS and r.get(_Z)and A0 in r]:h,n=a.get(c,('',0));a[c]=max(h,max(d)),n+Fa(d)
 if not a:return Ah
 b=max(v[0]for v in a.values());e=f'{int(b[:4])-1}{b[4:]}'if b[:4].isdigit()else'';return max(a,key=lambda u:(a[u][0]>=e,a[u][1],a[u][0],u==Ah))
def _9(a,b):
 c={}
 for r in a.get(b)or():
  if _C(r,dict):c.setdefault((r.get(A0),r.get(_Z)),[]).append(r)
 return[r for g in c.values()for r in(cp._drop_mistagged_years(g)if Fa(g)>1 and g[0].get(A0)else g)]
def _cands(g,i,f,unit=None):
 h=unit;b,h=[],h if h is not None else unit_of(g)
 for d,e in[(A3,t)for t in TAGS[i]]+[(A5,t)for t in IFRS_TAGS.get(i,())]:
  c={}
  for r in _9((((g.get(AV)or{}).get(d)or{}).get(e)or{}).get(D2)or{},h):
   if r.get(Ea)in FORMS and r.get(_Z)and _C(r.get(A2),(int,Ff))and(A0 in r)==f and((k:=(r.get(A0,''),r[_Z]))not in c or Fc(r.get(_m))>=Fc(c[k].get(_m))):c[k]=r
  if c:b.append(Fh(c.values()))
 if i in MERGE_KEYS and Fa(b)>1:
  a={}
  for j in b:
   for r in j:
    if(k:=(r.get(A0,''),r[_Z]))not in a or Fc(r.get(_m))>Fc(a[k].get(_m)):a[k]=r
  b.append(Fh(a.values()))
 return Fg(b,key=lambda j:(max(r[_Z]for r in j),i not in Dx and Fa(j)),reverse=True)
def _ttm(h,upto=None):
 h=[r for r in h if upto is None or r[_Z]<=upto]
 if not h:return None
 d=max(h,key=lambda r:(r[_Z],(_a(r[_Z])-_a(r[A0])).days))
 if _fy(d):return d[A2],d[_Z],Fc(d.get(_m))
 s,e=_a(d[A0]),_a(d[_Z]);g=(e-s).days;j=next((r for r in h if _fy(r)and _A(_a(r[_Z]),s-timedelta(days=1),7)),None);f=next((r for r in h if _A(_a(r[A0]),s-timedelta(days=365),10)and _A(_a(r[_Z]),e-timedelta(days=365),10)and abs((_a(r[_Z])-_a(r[A0])).days-g)<=12),None)
 if j and f:return j[A2]+d[A2]-f[A2],d[_Z],Fc(d.get(_m))
 c={}
 for r in h:
  if 80<=(_a(r[_Z])-_a(r[A0])).days<=100 and(r[_Z]not in c or Fc(r.get(_m))>=Fc(c[r[_Z]].get(_m))):c[r[_Z]]=r
 i=[c[k]for k in Fg(c)[-4:]];return(sum(r[A2]for r in i),i[-1][_Z],max(Fc(r.get(_m))for r in i))if Fa(i)==4 and all(75<=(_a(b[_Z])-_a(a[_Z])).days<=110 and _a(a[_Z])<_a(b[A0])for a,b in zip(i,i[1:]))else None
_fy_pair=lambda c:(a[-1],b)if(a:=Fg((r for r in c if _fy(r)),key=lambda r:r[_Z]))and(b:=next((r for r in a if _A(_a(r[_Z]),_a(a[-1][_Z])-timedelta(days=730),25)),None))else None;_r2_reason=lambda c:a if _C(a:=(c.get(DF)or{}).get(D8),Fc)and Fr(By,a)else Aw if _C(b:=c.get(F3),(int,Ff))and b<=-1.0 else AL
def since_first_close(i):
 try:h=[Fc(j[FT])for j in i.get(DN)or[]];e=[c for c in i[BP]if not h or c[0]>max(h)];(f,b),(g,d)=e[0],e[-1];a=(_a(g)-_a(f)).days;return None if a<7 or b<=0 or d<=0 else[Fb(((d/b)**(365.25/a)-1 if a>=365 else d/b-1)*100,1)+0.0,g,f]
 except(TypeError,KeyError,Fi,IndexError):return None
def compute(f,d,g,prepay=None,fx=None,*,unit=None):
 e=unit;e=e if e is not None else unit_of(f)if f else Ah;b=_y(f,d,g,prepay,unit=e)
 if e!=Ah and _C(b.get(Bq),Fh):a=((fx or{}).get(e)or{}).get(Aj);b[Bq]=[Fb(b[Bq][0]*a),*b[Bq][1:]]if _C(a,(int,Ff))and not _C(a,Fn)and(a>0)else D_
 c=since_first_close(d)if b.get(DD)==AL and _C(d,dict)else None;return{**b,**({'r2s':c}if c else{})}
INTEREST_MATERIAL,MAX_INTEREST_RATE=0.02,0.2
def _debt(d,e):
 a=lambda k:max((r[A2]for g in d(k,False)for r in g if r[_Z]==e),default=None);b=lambda*x:None if all(v is None for v in x)else sum(v or 0.0 for v in x);h,c=a(Eg),a(EY)
 if c is None:c=b(a(EX),h)
 if(i:=a(Ef))is not None:return b(c,i)
 f=max(((r[_Z],r[A2])for g in d(EZ,False)for r in g if 0<=(_a(e)-_a(r[_Z])).days<=400),default=(None,None))[1];return max((v for v in(b(c,a(CN)),None if f is None else b(f,h))if v is not None),default=None)
def _y(B,C,D,prepay=None,*,unit=None):
 A=prepay;c={};G=C if _C(C,dict)else None;Q=None if G is None else G.get(D8);c[DD]=DV if G is None else BJ if G.get(Bk)!=BK else _r2_reason(G)if not _C(Q,(int,Ff))else[Fb(Q*100,1)+0.0,Fc(G.get(ET)),Fc(G.get(ET))]
 if not B:return _L(DI,c[DD])
 if not((B.get(AV)or{}).get(A3)or(B.get(AV)or{}).get(A5)):return _L(Cc,c[DD])
 u,Y=unit if unit is not None else unit_of(B),{};n=lambda k,I:Y.setdefault((k,I),_cands(B,k,I,unit=u));H=lambda k,d:next((r[A2]for K in n(k,False)for r in K if r[_Z]==d),None);w=lambda k,d,upto=None:next((t for K in n(k,True)if(t:=_ttm(K,upto))is not None and abs((_a(t[1])-_a(d)).days)<=TTM_ALIGN_DAYS),None)
 if not(W:=next(iter(n(Et,False)),None)):return _L(Ca,c[DD])
 y=max(W,key=lambda r:r[_Z]);h,X=y[_Z],Fc(y.get(_m))
 if(D-_a(h)).days>STALE_DAYS:return _L(Dt,c[DD])
 a={k:w(k,h)for k in(_G,E4,Dd,CM,EJ,EM,E3,EW,AY,A_,DZ,CR)};b=lambda k:None if a[k]is None else a[k][0];E,P,L=H('eq',h),H(FS,h)or 0.0,_debt(n,h)or 0.0;s=lambda v,d=h,f=X:[v,d,f];J,e,F,S=b(E4),b(_G),C6,w(Ex,h);T=Fn(S and J and S[0]>max(INTEREST_MATERIAL*abs(J),MAX_INTEREST_RATE*L))
 if J is None:c[Dk]=c[E_]=Bc
 else:M,R=b(EJ),b(EM);Z=min(max(R/M,0.0),TAX_CAP)if M and M>0 and(R is not None)and _2(a[E4][1],a[EJ][1],a[EM][1])else TAX_DEFAULT;N,m=None if E is None else L+(E if(q:=H(DX,h))is None else q)-P,None if b(EW)is None else J+b(EW);c[Dk]=AP if T else CF if N is None else F if not _2(a[E4][1],h)else B5 if N<=0 else s(Fb(J*(1-Z)/N*100,1));c[E_]=AP if T else EB if m is None else F if not _2(a[E4][1],a[EW][1],h)else CB if m<=0 else s(Fb((L-P)/m,2))
 c['roe']=CS if b(E3)is None else CF if E is None else F if not _2(a[E3][1],h)else CC if E<=0 else s(Fb(b(E3)/E*100,1));o,x=H(FZ,h),H(DX,h);o=o if o is not None else None if E is None else y[A2]-(x if x is not None else E);c['dr']=AP if o is None else C9 if y[A2]<=0 else s(Fb(o/y[A2]*100,1))
 if b(AY)is None or b(A_)is None or not _2(a[AY][1],a[A_][1]):c[Bq]=c[Ew]=Dz if b(AY)is None else DT if b(A_)is None else F
 else:
  O=b(DZ)if a[DZ]is not None and _2(a[AY][1],a[DZ][1])else None;sb=abs(b(CR))if a[CR]is not None and _2(a[AY][1],a[CR][1])else 0.0;j=Fn(e and e>0 and _2(a[AY][1],a[_G][1]));V=max(0.0,abs(O)-0.05*e)if O is not None and e and(e>0)else 0.0;f=b(AY)-b(A_)-V-sb
  if j and f>e:c[Bq]=c[Ew]=C4
  else:c[Bq]=s(Fb(f),a[AY][1],a[AY][2]);c[Ew]=A8 if not e or e<=0 else F if not _2(a[AY][1],a[_G][1])else s(Fb(f/e*100,1),a[AY][1],a[AY][2])
 z=[p for K in n(_G,True)if(p:=_fy_pair(K))is not None];i=next((p for p in z if(D-_a(p[0][_Z])).days<=STALE_DAYS),None);c['rc']=(Cf if z else BM)if i is None else C5 if i[0][A2]<=0 or i[1][A2]<=0 else[Fb(((i[0][A2]/i[1][A2])**0.5-1)*100,1),i[0][_Z],Fc(i[0].get(_m))];g=None if not A else w(_G,A[_h],A[_h]);c['pc']=D5 if not A else DW if(D-_a(A[_h])).days>PREPAY_TTL_DAYS else A8 if not e or e<=0 else F if g is None or not _2(A[_h],g[1])else A8 if g[0]<=0 else CT if Fb(A[AG]/g[0]*100,1)==0 else[Fb(A[AG]/g[0]*100,1),A[_h],g[2]];q=Dd if b(Dd)is not None else CM;l=b(Dd)if q==Dd else None if b(CM)is None else(e or 0)-b(CM);U=b(CM)is not None and b(CM)>0;c['gm']=Ad if l is None else A8 if not e or e<=0 else F if not _2(a[q][1],a[_G][1])else Cx if abs(l/e*100)>1000 else Ad if q==Dd and cp.is_synthetic_full_gm(l,e,U)else s(Fb(l/e*100,1),a[q][1],a[q][2]);return{k:c[k]for k in KEYS}
def _read_facts_file(a):
 if not a or not(p:=Path(a)).is_file():return None
 if p.name.endswith(Eo):d=cp.safe_read_gzip_json(p);return{EF:d.get(EF),AV:d[AV]}if _C(d,Mapping)and _C(d.get(AV),Mapping)else None
 return cp.rjson(p)
def _load_facts_with(p,load=None):return None if not p or not p.is_file()else _read_facts_file(p)if Fc(p).endswith(Eo)else load(p)if load is not None else cp.rjson(p)
def build(universe,index,prices,today,load=None,fund=None,*,root=None):
 d,f=fund,today;import global_universe as l;i=[Fc(s).upper()for s in universe];m={}
 if d is not None and root is not None and(n:=[s for s in i if'.'in s and not d.get(s)])and(h:=l.open_runtime_store(Path(root)))is not None:
  try:m=l.pit_series(h,f.isoformat(),n)
  except Fe:m={}
  finally:l.close_safely(h)
 c={}
 for b in i:
  p=index.get(b,(None,None))[1];a=_4(lambda fp=p:_load_facts_with(fp,load),None,(Fj,Fi))
  def j(doc=a,sym=b):u=unit_of(doc)if doc else Ah;return compute(doc,((prices or{}).get(Br)or{}).get(sym),f,prepayments(doc,u)if doc else None,((prices or{}).get(Da)or{}).get(E6),unit=u)
  g=cp.try_do(j,lambda:{k:DS for k in KEYS});o=(d.get(b)if d is not None else None)or m.get(b)
  if d is not None and o and g.get(Dk)in Al:e=l.metrics(o,f);g={**g,'xs':[v[0]if _C(v,Fh)else v for v in(e[k]for k in AI)],**{k:e[k]for k in Dy if k in e}}
  c[b]=g
 return c
NO_SOURCE=_g;_FI_CACHE={};_M=lambda a:Fd((s.st_mtime_ns,s.st_size)if(s:=_4(p.stat,None,Fj))else None for p in a)
def facts_index(root,now):
 import v345_collect as a;rt=Path(root);r=a.companyfacts_cache_dir(rt);f,n=r/EU,r.parent/Ek;q=rt/AM,r/A7,r/C0;h,j=rt/An,a.cache_path(rt,Av);l=Fc(rt.resolve()),now.date().isoformat(),_M((j,h,f,n,*q))
 if(y:=_FI_CACHE.get(l))is not None:return dict(y)
 b=a.load_fresh_cache(rt,Av,now,max_age_hours=30*24.0);c={};A,x={*_4(lambda:os.listdir(f),(),Fj)},{*_4(lambda:os.listdir(n),(),Fj)}
 for e,d in((b or{}).get(AQ)or{}).get(EU,{}).items():
  u,m=f'CIK{e}.json',f'CIK{e}{ER}';D=n/m if m in x else f/u
  for t in d.get(El)or[]:c.setdefault(Fc(t).upper(),(e,D))
 i={}
 for B in q:
  if B.is_file():
   for C,E,_,_ in _4(lambda p=B:cp.iter_sec_tickers(cp.rjson(p)),(),(Fj,Fi,KeyError,TypeError)):i.setdefault(E.upper(),C)
 o=cp.safe_read_json(h,{});g=(o.get(AQ)if _C(o,Mapping)and _C(o.get(AQ),Mapping)else o).get(Ej)if _C(o,Mapping)else None
 for k,v in g.items()if _C(g,Mapping)else():
  if _C(v,Mapping)and v.get('t')and Fc(k).isdigit():i.setdefault(Fc(v['t']).upper(),int(k))
 for w,s in i.items():
  if w in c and((z:=c[w][1]).parent==n and z.name in x or z.parent==f and z.name in A):continue
  u,m=f'CIK{s:010d}.json',f'CIK{s:010d}{ER}'
  if m in x:c[w]=f'{s:010d}',n/m
  elif u in A:c[w]=f'{s:010d}',f/u
 if Fa(_FI_CACHE)>=8:_FI_CACHE.clear()
 _FI_CACHE[l]=c;return dict(c)
def collector_cache(root,now):b=__import__('v345_collect').load_fresh_cache(root,DM,now,max_age_hours=96.0);return b[AQ]if b and _C(b.get(AQ),dict)else{}
def _instants(b,c,unit=Ah,instant=True,taxonomy=A3):
 a={}
 for r in((((b.get(AV)or{}).get(taxonomy)or{}).get(c)or{}).get(D2)or{}).get(unit)or[]:
  if _C(r,dict)and r.get(_Z)and(A0 not in r)==instant and(Fp(r.get(A2))is not None)and(r[_Z]not in a or Fc(r.get(_m))>=Fc(a[r[_Z]].get(_m))):a[r[_Z]]=r
 return[a[k]for k in Fg(a)]
_B=lambda b,c,unit=Ah,taxonomy=A3:None if not(a:=_instants(b,c,unit,taxonomy=taxonomy))else{AG:a[-1][A2],_h:a[-1][_Z],**({BF:a[-2][A2]}if Fa(a)>1 else{})};inventory_yoy=lambda e,d,anchor=None:None if not(a:=_instants(e,DP))or(d-(b:=Fo(a[-1][_Z]))).days>200 or(anchor and abs((b-Fo(anchor)).days)>15)else None if(c:=next((r for r in a if abs((b-Fo(r[_Z])).days-365)<=15),None))is None else a[-1][A2]/c[A2]-1
def prepayments(j,k):
 c={d:h for g,e in((A3,Fd(_Y)),(A5,(Ac,)))for d in e if(h:=_B(j,d,k,g))}
 if not c:return None
 f=max(r[_h]for r in c.values());i={d:r[AG]for d,r in c.items()if r[_h]==f};b=i.get(B2)or i.get(Ac)or i.get(Cw)or(i.get(Ag,0)+i.get(AX,0)or i.get(Bh,0)+i.get(BD,0));a=i.get(Bb,0)+i.get(BA,0);return{AG:b+a,_h:f,Au:a}if b+a>0 else None
_F=lambda b:[{**q,_m:max(o[_m]for o in p)}for q,p in zip(b[Cr],b[Co])]
def _z(h,k,i):
 import sec_core_b33 as m,v345_collect as j;_,d,a,_=m._extract_quarter_series_guarded(h);l=object()
 if a:return{_e:[{_Z:e,_f:r[A2],_m:r.get(_m)}for e,r in Fg(a.items())if r.get(Dm)==d],_x:d,AE:AO}
 if(c:=_4(lambda:j.extract_ifrs_companyfacts(h,k,report_day=i),l))is l:return{_i:D6}
 q=c[Cm]
 if q.get(F5)=='OK':return{_e:_F(q[Af]),_x:q[Dj],AE:AO}
 g=c.get(Cq);b=[r for r in c[Dv]if r[Dm]==g];f=next((r for r in b if(Fo(b[0][_Z])-Fo(r[_Z])).days>=330),None);return{_u:{_Z:b[0][_Z],_f:b[0][A2],BF:f[A2]},_x:g}if f else{_i:q.get(A6)or D7}
_Q=lambda a,b:{De:a[AK],Ai:a[AA],BO:a[BP],AZ:a.get(_av),BQ:Fn(a.get(EC)),Da:b}if a and a.get(Bk)==BK and a.get(BP)else None;_contiguous_quarters=lambda a:_run(a)
def _V(root,d,f,c):
 a=c.get(d)if c is not None else None
 if a is None:
  a=cp.safe_read_json(root/Ax/cp.bar_cache_name(d),[])
  if c is not None and _C(a,Fh):c[d]=a
 if not(_C(a,Fh)and Fa(a)>=130):return None
 b=[[f'{r[0]//10000:04d}-{r[0]//100%100:02d}-{r[0]%100:02d}',Fb(r[1],4)]for r in a[::-1][:5*156:5][::-1]if _C(r,Fh)and Fa(r)>=2]
 if Fa(b)<26:return None
 e=cp.market_record(d)or{};return{De:a[-1][1],Ai:Fc(e.get(EK)or e.get(AA)or e.get(Ai)or Ah),BO:b,AZ:None,BQ:False,Da:f}
def build_inputs(C,root,now,price_doc=None,fund=None,*,index=None,tw=None,load=None,parents=None,bars_cache=None):
 p,A,E,F,K=price_doc,root,parents,index,now;import build_price_shards as ar,core_primitives as ap,global_universe as B,publish_sealed_snapshot as u4,v345_collect as ad;A,m=Path(A),K.date();y={c[AD]:af['id']for af in ap.layers_doc(A)[Ey]for c in af[EE]};F=F if F is not None else facts_index(A,K);o=collector_cache(A,K);ab={**{Fc(s).upper():b for s,b in(o.get(FC)or{}).items()if _C(b,dict)},**(C.get(Af)or{})};h,t=o.get(DE)or{},{r[BW]:r for r in C.get(FH,[])};ag=_4(lambda:load_cache(A/AN),{});n=Fs((p or{}).get(Db),strict_z=True)if _C(p,dict)else None;p=p if n is not None and timedelta(minutes=-5)<=K-n<=ar.MAX_CACHE_AGE else None;fx={c:v[Aj]for c,v in((p or{}).get(Da)or{}).get(E6,{}).items()if _C(v,dict)and v.get(Aj)};I=_4(lambda:(ad.load_fresh_cache(A,C8,K,max_age_hours=336.0,merge_shards=False)or{}).get(AQ)or{},{});Z={Fc(k).upper():Fc(v)[:10]for k,v in(I.get(E1)or{}).items()}if _C(I,dict)else{};tw=tw if tw is not None else{Fc(s).upper():v for s,v in(I.get('tw')or{}).items()}if _C(I,dict)else{};E=E if E is not None else _4(lambda:u4.adr_parents(A),{});ae,g={},{}
 if(i:=[s for r in C[Cs]if'.'in(s:=Fc(r[BW]).upper())])and(j:=B.open_runtime_store(A))is not None:
  try:g=B.pit_series(j,m.isoformat(),i)
  except Fe:g={}
  finally:B.close_safely(j)
 M={x[AD]:x.get(EP)for x in(ap.load(A)or{}).get(DC,[])}
 for aj in C[Cs]:
  f=Fc(aj[BW]).upper();a:dict[Fc,Any]={AD:f,AJ:y.get(f)}
  try:
   ah,u=F.get(f,(None,None));d=_load_facts_with(u,load)
   if d:
    a.update(_z(d,Fc(ah),m))
    if a.get(_x)and(cl:=prepayments(d,a[_x])):a[_br]={AG:cl[AG],_h:cl[_h],**({Au:cl[Au]}if cl[Au]else{})}
    if(am:=ar.extract_sec_dei_shares(d))and(al:=_instants(d,AH,_av,instant=False)):a[_av]={CJ:am[_av],_bx:al[-1][A2]}
   if l:=ab.get(f):w={q[_Z]:q for q in a.get(_e,[])};w.update({q[_Z]:q for q in _F(l)});a.update(quarters=[w[k]for k in Fg(w)],quarters_kind=AO,yoy=l.get(EP),yoy_prev=l.get(Ct),rev_ccy=l[Co][0][0][Dm]);a.pop(_i,None)
   if not a.get(_e)and not a.get(_u)and f in t:r=t[f];a.update(annual={_Z:r[E5],_f:r[CI],BF:r[BT]},rev_ccy=Ah);a.pop(_i,None)
   if d and not a.get(_u)and(Fa(_contiguous_quarters(a.get(_e)))<4)and(aa:=u4.sec_annual(d))and Fr(Ci,aa[Ai]):a.update(annual={k:aa[k]for k in BC},rev_ccy=aa[Ai]);a.pop(_i,None)
   Q,R=(fund or{}).get(f),g.get(f);e=B._pit_merge(R,Q,m.isoformat(),Z.get(f))if R and Q else Q or R;T,W=(B.quarters(e),B.currency(e))if e else([],None)
   if W and Fa(_contiguous_quarters(T))>=4 and(Fa(_contiguous_quarters(a.get(_e)))<4)and(kn:=a.get(_u)or _X(a.get(_e)or[None]))and Fc(kn.get(_Z)or'')<T[-1][_Z]:
    for k in AW:a.pop(k,None)
    if W!=a.get(_x):a.pop(_br,None)
   if not a.get(_e)and not a.get(_u)and e:
    ac=B.annual(e,False)
    if W and(Fa(T)>=4 or ac):a.update(rev_ccy=W,**{_e:T,AE:AO}if Fa(T)>=4 else{},**{_u:ac}if ac else{});a.pop(_i,None)
   if e and W:
    if T and not a.get(_e):a[BN]=T
    D,P,_=B._ccy_guard(e,m.isoformat());O=P or W;H=B._pit_rows(D,CH,m.isoformat())or B._pit_rows(D,Bi,m.isoformat())
    if H:a[Bz]=[[d0,Ff(v0)]for d0,v0 in H if Fp(v0)]
    N=B._pit_rows(D,C1,m.isoformat())or B._pit_rows(D,BX,m.isoformat());ao=False
    if N and not a.get(_e):
     U,aq=N[-1];X,Y=H[-1]if H else(Fc((a.get(_u)or{}).get(_Z)or''),(a.get(_u)or{}).get(_f))
     if Fp(aq)and X and 120<=(_a(U)-_a(X)).days<=260:
      a.update(rev_ccy=O,annual={_Z:U,_f:Ff(aq),**({BF:Ff(Y)}if Fp(Y)else{})});a.pop(_i,None);V=B._pit_rows(D,CY,m.isoformat())
      if V and V[-1][0]==U:
       ao=True
       if V[-1][1]<=0:a[_r]=True
    if not ao:
     G,J=B._pit_rows(D,CQ,m.isoformat()),B._pit_rows(D,Cz,m.isoformat());S=Fa(G)>=4 and all(rt.QUARTER_GAP_DAYS[0]<=(_a(G[k+1][0])-_a(G[k][0])).days<=rt.QUARTER_GAP_DAYS[1]for k in range(Fa(G)-4,Fa(G)-1))and(not J or G[-1][0]>=J[-1][0]);L=sum(v0 for _,v0 in G[-4:])if S else J[-1][1]if J else None
     if not a.get(_r)and L is not None and L<=0:a[_r]=True
   if not a.get(_r)and f in t and(nv:=_D(t[f].get(CX)))is not None and nv<=0:a[_r]=True
   if not a.get(_r)and d and(nt:=next((x for rs in _cands(d,E3,True,unit=a.get(_x)or unit_of(d))if(x:=_ttm(rs,m.isoformat()))is not None and(m-_a(x[1])).days<=STALE_DAYS),None))is not None and nt[0]<=0:a[_r]=True
   if an:=_4(lambda:u4.yoy_alt(d,e,tw.get(f)or tw.get(E.get(f,'')),m),None):a[DG]=an
   if d and(ak:=inventory_yoy(d,m,_X(a.get(_e)or[{}]).get(_Z)or(a.get(_u)or{}).get(_Z)))is not None:a[D9]=ak
   if not a.get(_e)and not a.get(_u):a[_i]=h.get(f)or a.get(_i)or next((v for k,v in NO_SOURCE.items()if f.endswith(k)),BB)
   if _C(z:=ag.get(f),Fh)and z:a[CL]=z[-1]
   if px:=_Q(((p or{}).get(Br)or{}).get(f),fx)or _V(A,f,fx,bars_cache):a[AK]=px
  except Fe:a.setdefault(_i,Du)
  if f in M:a[Cp]=M[f]
  ae[f]=a
 return ae
rt=cp;LADDERS_SCHEMA,ANCHOR_MAX_DAYS,LAYER_MIN,PEER_CAP,OWN_LABEL,OWN_CLAMP,PEER_LAYER_MIN,SANITY,LIABILITY_MIN=C7,rt.MAX_ANCHOR_DAYS,3,0.3,B4,0.5,5,(0.3,2.5),0.05;PS_MIN_SAMPLES,PS_FACT_MIN,FILING_LAG_DAYS,PS_WEEKS,PX_HORIZON_WEEKS,PX_ORIGIN_STEP,PX_MIN_HISTORY,PX_BACKTEST_MIN,PX_BASE_RANGE,PX_SPREAD_MAX=60,26,45,104,52,4,40,6,(-80.0,300.0),300.0;PX_RANGE_REASON,PX_SPREAD_REASON,HALVED=Fd(_l);REV_LABELS,ORD_LABELS={2:Bd,3:EQ,4:Dp,5:Bs},{4:Ak,5:AS};sig,_D,_3,_0=lambda x,n=3:Ff(f'{x:.{n}g}'),cp.finite_float,Fp,rt._day;_1=lambda g:min(rt.GROWTH_CAP,max(rt.GROWTH_FLOOR,g));_H=lambda a,g:[b*(1+g)for b in a];_n=lambda c:(None,D4)if not(b:=[r for r in c if r is not None])else(None,Ch)if abs(a:=rt._middle(b))>rt.YOY_FAULT else(g:=_1(a),CA if g!=a else None)
def _run(e):
 f={(d,v):_0(q.get(_m))for q in(e if _C(e,Fh)else[])if _C(q,Mapping)and(d:=_0(q.get(_Z)))and(v:=_3(q.get(_f)))};a=Fg(f);b=a[-1:]
 for c in reversed(a[:-1]):
  if not rt.QUARTER_GAP_DAYS[0]<=(b[0][0]-c[0]).days<=rt.QUARTER_GAP_DAYS[1]:break
  b.insert(0,c)
 return[{_Z:d.isoformat(),_f:v,_m:f[d,v]}for d,v in b]
def _base(i,h):
 if Fa(e:=_run(i.get(_e)))>=4:j=e[-4:];a,c,b=_0(j[-1][_Z]),AO if i.get(AE)==AO else DR,[q[_f]for q in j]
 elif _C((d:=i.get(_u)),Mapping)and(f:=_3(d.get(_f)))is not None and((g:=_0(d.get(_Z)))is not None):a,c,b=g,Er,[f/4]*4
 else:return Fd(Am)
 return Fd(Ar)if not 0<=(h-a).days<=ANCHOR_MAX_DAYS else(b,a,c,None)
def _p(a):y,b,r=_D(a.get(EP)),_D(a.get(Ct)),[q[_f]for q in _run(a.get(_e))];return[y if y is not None else r[-1]/r[-5]-1 if Fa(r)>=5 else None,b if b is not None else r[-2]/r[-6]-1 if Fa(r)>=6 else None]
_b=lambda d:c/a-1 if _C(b:=d.get(_u),Mapping)and(c:=_3(b.get(_f)))and(a:=_3(b.get(BF)))else sum(r[-4:])/sum(r[-8:-4])-1 if Fa(r:=[q[_f]for q in _run(d.get(_e))])>=8 else None;fact_yoy=lambda c:(Fb(a*100,1),'Y'if _C(c.get(_u),Mapping)else'T')if(a:=_b(c))is not None else(Fb(q*100,1),'Q')if(q:=_p(c)[0])is not None else(Fb(Ff(b[0]),1),{'Q':'Q','M':'M','C':'C','A':'Y','T':'X'}[b[1]])if _C(b:=c.get(DG),Fh)and Fa(b)==3 and(_D(b[0])is not None)and(abs(b[0])<100000)and(b[1]in BZ)else None;own_growth=lambda b:_1(a)if(g:=_n(_p(b))[0])is None and(a:=_b(b))is not None and(abs(a)<=rt.YOY_FAULT)else g;_own_errors=lambda r:{FO:[abs(r[t-3]*(1+g)-r[t+1])/r[t+1]for t in range(5,Fa(r)-1)if(g:=_n([r[t]/r[t-4]-1,r[t-1]/r[t-5]-1])[0])is not None],FP:[abs(r[t-3]*(1+_1(a))-r[t+1])/r[t+1]for t in range(7,Fa(r)-1)if abs((a:=(sum(r[t-3:t+1])/sum(r[t-7:t-3])-1)))<=rt.YOY_FAULT]}
def _t(e,c,d):r=c[e];p=[k for k in c if k!=e and d.get(k)==d.get(e)];b=p if Fa(p)>=LAYER_MIN else[k for k in c if k!=e];return[abs(r[t-3][_f]*(1+_1(Fq(g)))-r[t+1][_f])/r[t+1][_f]for a in range(1,Fa(r)-4)if(t:=Fa(r)-1-a)>=3 and(f:=r[t][_m])and(g:=[y[_f]/x[_f]-1 for p in b if Fa(s:=c[p])>=5+a and(x:=s[Fa(s)-5-a])[_m]and(y:=s[Fa(s)-1-a])[_m]and max(x[_m],y[_m])<=f])]
def backtests(c):a={k:r for k,v in c.items()if Fa(r:=_run(v.get(_e)))>=6};d={x:Fc(c[x].get(AJ))for x in a};b={k:{**_own_errors([q[_f]for q in r]),FQ:_t(k,a,d)}for k,r in a.items()};return{EI:b,Dh:{m:[e for o in b.values()for e in o[m]]for m in CZ}}
def band(g,f,e,proxy=False):d,c=g[EI].get(f,{}).get(e,[]),g[Dh][e];b,a=(d,EI)if Fa(d)>=3 else(c,Dh)if Fa(c)>=3 else([],None);return{BS:sig(Fq(b)*100)if b else None,EH:Fa(b),B1:F0+e if proxy and a else a,FW:FN}
_d=lambda d,b,e,c:(a,True)if Fa(a:=[v for k,v in d if e.get(k)==b])>=c else([v for _,v in d],False)
def _7(f,h,c,g):
 v=dict(Fk(h,-4))|dict(Fk(f))
 for y in g:
  d=(_a(y[_Z])-c).days;k=Fb(d/91.3)
  if abs(d-k*91.3)>20 or not 0<=k<=8:return None
  i=range(k-4,k);a=[t for t in i if t not in v]
  if not a:continue
  if any(t-4 not in v for t in a):return None
  e,b=y[_f]-sum(v[t]for t in i if t in v),sum(v[t-4]for t in a)
  if not SANITY[0]*b<=e<=SANITY[1]*b:return None
  v|={t:v[t-4]*e/b for t in a}
 return[v[t]for t in range(4)]if all(t in v for t in range(4))else None
def _l2(h,b,a,g,d):
 c=h.get(CL)
 if not _C(c,Mapping):return DU
 if not validate_consensus_entry(c):return Ao
 if not 0<=(d-_a(c[AB][:10])).days<=2:return Cv
 if c[AA]!=g:return Be
 j=[q for q in c[_e]if q[As]>=MIN_ANALYSTS]
 if not j:return Ao
 k=a
 for q in j:
  i=_0(q[_Z])
  if i is None or not rt.QUARTER_GAP_DAYS[0]<=(i-k).days<=rt.QUARTER_GAP_DAYS[1]:return Bv
  if not SANITY[0]<=q[_f]/(sum(b)/4)<=SANITY[1]:return Bf
  k=i
 e=[q[_f]for q in j];n=Fa(e);r={_h:c[AB][:10]}
 if f:=_7(e,b,a,c.get(C3,[])):return{DY:f,**r}
 return{DY:e+_H(b[n:],_1(e[-1]/b[n-1]-1)),B0:f'{Dw}{n}{Ed}{4-n}季',**r}
def revenue_ladder(z,w,y,x,G):
 e,c,p,q=_base(w,y)
 if e is None:return{BR:None,A6:Fc(w.get(_i)or q),C2:[f'L{i}:{q}'for i in range(2,6)],**({FU:[n[0],n[1],FB]}if(n:=fact_yoy(w))else{})}
 u,h,j,d,m=Fc(w.get(_x)or''),[],None,False,REV_LABELS[5];f=_l2(w,e,c,u,y)
 if _C(f,dict):j=2,f
 else:h.append(f'L2:{f}')
 if j is None:
  C,E=_n(_p(w))if p==AO else(None,CG)
  if C is not None:j,d=(3,{DY:_H(e,C),_h:c.isoformat()}),E==CA
  else:
   h.append(f'L3:{E}');B,F=_n(_p(w))if p==DR else(None,Cb);d=B is not None and F==CA
   if B is None and(a:=_b(w))is not None and abs(a)<=rt.YOY_FAULT:B,d=_1(a),_1(a)!=a
   if B is not None:j=4,{DY:_H(e,B),_h:c.isoformat()}
   else:h.append(f'L4:{F}')
 if j is None:
  if(v:=fact_yoy(w))is not None:r=v[0]/100;D=max(-OWN_CLAMP,min(OWN_CLAMP,r));j,d,m=(5,{DY:_H(e,D),_h:c.isoformat()}),D!=r,OWN_LABEL
  elif(s:=_d([(k,g)for k,g in x[CO].items()if k!=z and rt.GROWTH_FLOOR<g<rt.GROWTH_CAP],w.get(AJ),x[AJ],LAYER_MIN)[0]):j=5,{DY:_H(e,min(PEER_CAP,Fq(s))),_h:c.isoformat()}
  else:return{BR:None,A6:Fc(w.get(_i)or EA),C2:h+[DQ]}
 A,f=j;l,t=fact_yoy(w),_D(w.get(D9));r=_p(w)[0]if w.get(_e)else None;r=l[0]/100 if r is None and l else r;o='CAP'if d else'INV'if t is not None and r is not None and(t>r)else'MEM'if w.get(AJ)==Ez else None;b=band(G,z,FQ if A==5 else FP if A==4 else FO,proxy=A==2);return{BR:None,A6:Aa,C2:h,AU:e,Cj:f[DY],Az:o,E0:f[_h],Cy:b,**({FU:[l[0],l[1],o]}if l else{})}if o else{BR:A,B0:m if A==5 else f.get(B0)or REV_LABELS[A],Ai:u,CP:sig(sum(f[DY])),E2:sig(f[DY][0]+f[DY][1]),'g12':sig((sum(f[DY])/sum(e)-1)*100),_h:f[_h],FR:c.isoformat(),At:b,Cj:f[DY],AU:e}
def order_ladder(e,a,d):
 g,c=Fc(e.get(_x)or''),[];j=e.get(_br)if _C(e.get(_br),Mapping)else{};b,h,k=_3(j.get(AG)),_0(j.get(_h)),sum(a[AU])if a.get(AU)else None
 if b and k and(b/k>=LIABILITY_MIN)and h and 0<=(d-h).days<=ANCHOR_MAX_DAYS:return{BR:4,B0:ORD_LABELS[4],Ai:g,CP:sig(b),E2:sig(b/2),DA:HALVED,_h:j[_h],At:{BS:None,EH:0,B1:None,FW:FN,EN:Bw}}
 c.append(Bo);i={BR:5,B0:ORD_LABELS[5],Ai:g,DA:None}
 if a.get(BR):return{**i,CP:sig(a[CP]),E2:sig(a[E2]),_h:a[_h],At:a[At]}
 if a.get(Az)and a.get(Cj):f=a[Cj];return{**i,CP:sig(sum(f)),E2:sig(f[0]+f[1]),_h:a[E0],At:a[Cy],'cap':True,'hd':a[Az]}
 return{BR:None,A6:Fc(a.get(A6)or Ay),C2:c+[CD]}
_P={}
def adr_ratio(a):return(cp.stat_memo(ROOT/B3,_P,4,lambda p:{k:Fp(v.get(FI))for k,v in __import__('build_price_shards').load_adr_map(p).items()if _C(v,dict)},{})or{}).get(a.upper())
market_cap_usd=lambda a:None if not _C(p:=a.get(AK),Mapping)else __import__('build_price_shards').compute_market_cap(_3(p.get(De)),1.0 if p.get(Ai)==Ah else _3((p.get(Da)or{}).get(p.get(Ai))),{_av:p.get(AZ),FD:DJ},adr_ratio=adr_ratio(Fc(a.get(AD,'')))if p.get(BQ)else None)[DB];ps_now_usd=lambda c,b:None if(a:=market_cap_usd(c))is None or(d:=1.0 if c.get(_x)==Ah else _3(((c.get(AK)or{}).get(Da)or{}).get(c.get(_x))))is None else a/(b*d);_closes=lambda e:Fg((d,c)for a,b in(e.get(AK).get(BO)or[]if _C(e.get(AK),Mapping)else[])if(d:=_0(a))and(c:=_3(b)));_S,_T,_R=timedelta(FILING_LAG_DAYS),timedelta(75),timedelta(380)
def ps_relative(b,a,min_samples=PS_MIN_SAMPLES):
 p=_closes(b)[-PS_WEEKS:];C=b.get(_e)or b.get(BN);G={s:w for q in(C if _C(C,Fh)else())if _C(q,Mapping)and(s:=_0(q.get(_Z)))and(w:=_3(q.get(_f)))};m=Fg(G.items());f=[(s,w)for r in b.get(Bz)or()if _C(r,(Fh,Fd))and Fa(r)==2 and(s:=_0(r[0]))and(w:=_3(r[1]))]
 if not p or not _3(a)or Fa(m)<4 and not f:return None
 i,B=[e for e,_ in m],[v for _,v in m];D,E=rt.QUARTER_GAP_DAYS;u=[sum(B[j-3:j+1])if j>=3 and all(D<=(i[k+1]-i[k]).days<=E for k in range(j-3,j))else None for j in range(Fa(m))];g=all(f[k][0]<=f[k+1][0]for k in range(Fa(f)-1));x=[e for e,_ in f]if g else None;F,o=p[-1][1]/a,[]
 for d,c in p:
  y=d-_S;j=bisect_right(i,y)-1;l=u[j]if j>=3 else None
  if l is None and f:
   if g:n=bisect_right(x,d-_T)-1;h=f[n]if n>=0 and(d-x[n]).days<=460 else None
   else:h=next((r for r in reversed(f)if 75<=(d-r[0]).days<=460),None)
   if not h:continue
   t=bisect_right(i,h[0]);z=min(t+3,bisect_right(i,min(h[0]+_R,y)));A=B[t:z]if z>t else();l=sum(A)+(4-Fa(A))*(h[1]/4.0)
  if l and l>0:o.append(c/l/F)
 return o if Fa(o)>=min_samples else None
_pct=lambda a,q:(lambda s,k:s[math.floor(k)]+(s[math.ceil(k)]-s[math.floor(k)])*(k-math.floor(k)))(Fg(a),(Fa(a)-1)*q/100);ps_percentile=lambda c,b:[Fb(100*sum(r<=1 for r in a)/Fa(a)),Fa(a)]if(a:=ps_relative(c,b,PS_FACT_MIN))else None;price_percentile=lambda b:[Fb(100*sum(c<=a[-1]for c in a)/Fa(a)),Fa(a)]if Fa(a:=[c for _,c in _closes(b)][-PS_WEEKS:])>=PS_FACT_MIN else None;_W=lambda e:(sum(q[_f]for q in a[-4:]),a[-1][_Z])if Fa(a:=_run(e.get(_e)))>=4 else(c,d.isoformat())if _C(b:=e.get(_u),Mapping)and(c:=_3(b.get(_f)))is not None and(d:=_0(b.get(_Z)))is not None else None
def peer_estimate(j,i,h):
 d,l=fact_yoy(i),_latest_yoy(i)
 if d is not None and l is not None and(d[0]*l<0)and abs(d[0]-l)>50:d=None
 if d is not None:g,b,a=max(-OWN_CLAMP,min(OWN_CLAMP,d[0]/100)),[],'S'
 elif(m:=_d([(k,g)for k,g in h[CO].items()if k!=j and rt.GROWTH_FLOOR<g<rt.GROWTH_CAP],i.get(AJ),h[AJ],PEER_LAYER_MIN))[0]:b,e=m;g,a=min(PEER_CAP,Fq(b)),'L'if e else'P'
 else:return None
 c,f=_W(i),Fc(i.get(_x)or'');return{FF:sig(g*100),EH:Fa(b),'sc':a,**({'o':sig(d[0])}if d is not None and sig(g*100)!=sig(d[0])else{}),**({CP:sig(c[0]*(1+g)),Ai:f,FR:c[1]}if c and Fr(Ci,f)else{})}
def _latest_yoy(a):q=_p(a)[0];c=q if q is not None else _D(a.get(Cp));b=fact_yoy(a);return c*100 if c is not None else b and b[0]
_dm=lambda m:m if m<=1.0 else 1.0+0.75*(1.0-1.0/m)
def price_estimate(h,i,r):
 f,d=i.get(Cj),i.get(AU)
 if not f or not d:return None
 b,l,k,p=sum(f)/sum(d),_v(h)[2],ps_relative(h,sum(d)),Fn(h.get(_r));n=lambda m:_dm(min(m,1.0))if p else _dm(m)
 if r.get(FL)==BK and k:
  g=[sig((b*n(_pct(k,q))*l-1)*100)for q in Bt]
  if PX_BASE_RANGE[0]<=g[1]<=PX_BASE_RANGE[1]and g[2]-g[0]<=PX_SPREAD_MAX and g[2]-g[0]<abs(g[1]):return['A',g[1],g[0],g[2]]
 e,m='B',1.0
 if k and(o:=_pct(k,50))<1.0:e,m='A',o
 j=sig((b*m*l-1)*100)
 if not PX_BASE_RANGE[0]<=j<=PX_BASE_RANGE[1]:return None
 c=(i.get(At)or i.get(Cy)or{}).get(BS)
 if c is not None:return[e,j,sig(max(-99.9,(b*m*max(0.0,1.0-c/100)*l-1)*100)),sig((b*m*(1.0+c/100)*l-1)*100)]
 a=_w(h);return[e,j,None if a is None else sig(max(-99.9,j-a)),None if a is None else sig(j+a)]+(['V']if a is not None else[])
def px_backtest(h):
 a=_closes(h);f=[(_0(q[_Z]),q[_f])for q in _run(h.get(_e))]
 if Fa(a)<PX_MIN_HISTORY+PX_HORIZON_WEEKS+1 or Fa(f)<8:return None
 m,j=[e for e,_ in f],[v for _,v in f];c=[(sum(j[k-4:k])if(k:=bisect_right(m,d-_S))>=4 else None,sum(j[k-8:k-4])if k>=8 else None)for d,_ in a];b=[abs(a[i+PX_HORIZON_WEEKS][1]/a[i][1]-1-((1+_1(l/n-1))*_pct(g,50)-1))*100 for i in range(PX_MIN_HISTORY,Fa(a)-PX_HORIZON_WEEKS,PX_ORIGIN_STEP)if(l:=c[i][0])and(n:=c[i][1])and Fa(g:=[a[k][1]/c[k][0]/(a[i][1]/l)for k in range(i)if c[k][0]])>=PX_MIN_HISTORY];return{BS:sig(_pct(b,50)),EH:Fa(b)}if Fa(b)>=PX_BACKTEST_MIN else None
_v=lambda a:(b:=_3(c.get(CJ)),d:=_3(c.get(_bx)),b/d if b and d and(0.5<b/d<=1.0)else 1.0)if _C(c:=a.get(_av),Mapping)else(None,None,1.0)
def price_growth(k,l):
 if not l.get(BR):return{FL:None,A6:Fc(l.get(A6)or Ay)}
 h,f=l[AU],l[Cj];i=sum(h);v,o,(b,d,s)=(h[2]+h[3]+f[0]+f[1])/i,sum(f)/i,_v(k);a=ps_relative(k,i);n=None if a else BJ if not _C(k.get(AK),Mapping)else Cd;e=(l[At][BS]or 0)/100;j,c=([_pct(a,q)for q in Bt],BK)if a else([1-e,1.0,1+e],D3);t,u,g=ps_now_usd(k,i)if a else None,[sig((v*m*s-1)*100)for m in j],[sig((o*m*s-1)*100)for m in j]
 if not PX_BASE_RANGE[0]<=g[1]<=PX_BASE_RANGE[1]or g[2]-g[0]>PX_SPREAD_MAX:return{FL:None,A6:PX_RANGE_REASON if not PX_BASE_RANGE[0]<=g[1]<=PX_BASE_RANGE[1]else PX_SPREAD_REASON}
 r=px_backtest(k)if a else None;p={BS:r[BS],EH:r[EH],B1:Bl,FW:Eq}if r else{BS:None,EH:0,B1:None,FW:Eq,EN:BY if a else B9 if n==BJ else Ap};return{FL:c,EN:n,'sr':sig(s,4),FJ:Fn(b and d),'ps':None if t is None else sig(t),'adr':adr_ratio(Fc(k.get(AD,'')))if(k.get(AK)or{}).get(BQ)else None,'h6':u,'h12':g,B0:Bp if a else Do,_h:_X(k[AK][BO])[0]if a else l[_h],At:p}
_w=lambda d:(lambda e:None if Fa(r:=[math.log(b/a)for a,b in zip(e,e[1:])])<26 else Ff(f'{statistics.stdev(r)*math.sqrt(52)*100:.3g}'))([c for _,c in _closes(d)][-53:]);potentials=lambda b:{}if Fa(a:={k:g for k,v in b.items()if(g:=_latest_yoy(v))is not None})<5 else{k:['高'if(p:=100*sum(x<=y for x in a.values())/Fa(a))>=67 else'低'if p<33 else'中',F7 if(d:=None if(r:=_p(b[k]))[0]is None or r[1]is None else(r[0]-r[1])*100)is None else F6 if d>=5 else F9 if d<=-5 else F8]for k,y in a.items()}
def build_all(o,s):
 D,t,u,i=backtests(o),potentials(o),{_G:{},Df:{},Eb:{}},{};d={CO:{k:g for k,v in o.items()if(g:=own_growth(v))is not None and _base(v,s)[0]is not None},AJ:{k:v.get(AJ)for k,v in o.items()}}
 for e,h in o.items():
  c=revenue_ladder(e,h,s,d,D);f,A,n=order_ladder(h,c,s),price_growth(h,c),_base(h,s)[0];z,C=ps_percentile(h,sum(n))if n else None,False
  if not z and(z:=price_percentile(h)):C=True
  y,x=price_estimate(h,c,A),peer_estimate(e,h,d)if not c.get(BR)and not c.get(Az)else None
  if x and(not y)and PX_BASE_RANGE[0]<=x[FF]<=PX_BASE_RANGE[1]:y=['B',x[FF]]+([sig(max(-99.9,x[FF]-q)),sig(x[FF]+q),'V']if(q:=_w(h))is not None else[None,None])
  B=[c[Az],sig((sum(c[Cj])/sum(c[AU])-1)*100)]if y and c.get(Az)and c.get(Cj)and c.get(AU)else None;i[e]={F4:LADDERS_SCHEMA,_h:s.isoformat(),_G:c,Df:f,Eb:A,**({'pp':z}if z else{}),**({'pk':1}if C else{}),**({'pe':x}if x else{}),**({'pg':y}if y else{}),**({'ph':B}if B else{}),**({'pot':t[e]}if e in t else{})}
  for w,l,p in(_G,c,c.get(BR)),(Df,f,f.get(BR)),(Eb,A,A.get(FL)):b=u[w].setdefault(Ck if p else DE,{});r=Fc(p)if p else Fc(l.get(A6));b[r]=b.get(r,0)+1
 m=Fa(o);a={k:{'N':m,EH:sum(v.get(Ck,{}).values()),**v}for k,v in u.items()}
 for j in i.values():
  j['cov']={k:[a[k][EH],m]for k in a}
  for l in j[_G],j[Df],j[Eb]:
   for k in[k for k in l if k.startswith('_')]:l.pop(k)
 return{Eu:i,EV:a}
TICKERS_URL,TICKERS_CACHE=sec_ticker_cache.ORIGIN,ROOT/Cl/ED/A7
def ticker_ciks(h,*,today,cache=TICKERS_CACHE,max_age_days=7):
 f,g=cache,max_age_days;b=None
 try:
  with f.open('rb')as j:c=j.read(sec_ticker_cache.MAX_BYTES+1)
  e=sec_ticker_cache.acquired_at(c,f)
  if timedelta(0)<=cp.utc_now()-e<=timedelta(days=g)if e is not None else today-timedelta(days=g)<=date.fromtimestamp(f.stat().st_mtime)<=today:b=c
 except(Fj,Fi,UnicodeError):pass
 if b is None:b=h(TICKERS_URL);d=sec_ticker_cache.acquisition_bytes(b,cp.utc_now());f.parent.mkdir(parents=True,exist_ok=True);sec_ticker_cache.sidecar_path(f).unlink(missing_ok=True);f.write_bytes(b);sec_ticker_cache.sidecar_path(f).write_bytes(d)
 i=json.loads(b);a=i[Ev];return{Fc(r[a.index(BW)]).upper():Fc(r[a.index(EF)]).zfill(10)for r in i[Cl]}
if __name__==ES:sys.exit(main())
