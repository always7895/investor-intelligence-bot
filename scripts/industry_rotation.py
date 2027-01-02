from __future__ import annotations;_X,_Y,_U,_V,_W,_Z,_x='PRICE','SUPPLIER_REVENUE','ATM_CAPACITY','BACKLOG','DILUTION','INVENTORY_BUILD','COMPANY_MARGIN';import argparse,csv,html,io,json,math,os,re,statistics,sys,time,urllib.parse,urllib.request,xml.etree.ElementTree as ET;from collections.abc import Mapping;from concurrent.futures import ThreadPoolExecutor;from datetime import date,datetime,timedelta,timezone;from pathlib import Path;from typing import Sequence;from urllib.parse import urlparse;SCRIPT_DIR=Path(__file__).resolve().parent;ROOT=SCRIPT_DIR.parent
if str(SCRIPT_DIR)not in sys.path:sys.path.insert(0,str(SCRIPT_DIR))
import core_primitives as cp;_PC=cp.py_cat();_z,Ms,Mt,Mu,Mv,Mw,Mx,My,Mz,M_,N0,N1,N2,N3,N4,N5,N6,N7,N8,N9,NA,NB,NC,ND,NE,NF,NG,NH,NI=lambda s,i=-1:s[len(s)+i],ValueError,round,sorted,str,len,float,int,list,Exception,TypeError,KeyError,OSError,frozenset,RuntimeError,tuple,set,bool,cp.finite_float,date.fromisoformat,re.fullmatch,statistics.median,cp.pos_float,json.loads,json.dumps,cp.parse_iso_day,re.search,cp.sha256_hex,math.isfinite;A0,A1,A2,A3,A4,A5,A6,A7,A8,A9,AA,AB,AC,AD,AE,AF,AG,AH,AI,AJ,AK,AL,AM,AN,AO,AP,AQ,AR,AS,AT,AU,AV,AW,AX,AY,AZ,Aa,Ab,Ac,Ad,Ae,Af,Ag,Ah,Ai,Aj,Ak,Al,Am,An,Ao,Ap,Aq,Ar,As,At,Au,Av,Aw,Ax,Ay,Az,A_,B0,B1,B2,B3,B4,B5,B6,B7,B8,B9,BA,BB,BC,BD,BE,BF,BG,BH,BI,BJ,BK,BL,BM,BN,BO,BP,BQ,BR,BS,BT,BU,BV,BW,BX,BY,BZ,Ba,Bb,Bc,Bd,Be,Bf,Bg,Bh,Bi,Bj,Bk,Bl,Bm,Bn,Bo,Bp,Bq,Br,Bs,Bt,Bu,Bv,Bw,Bx,By,Bz,B_,C0,C1,C2,C3,C4,C5,C6,C7,C8,C9,CA,CB,CC,CD,CE,CF,CG,CH,CI,CJ,CK,CL,CM,CN,CO,CP,CQ,CR,CS,CT,CU,CV,CW,CX,CY,CZ,Ca,Cb,Cc,Cd,Ce,Cf,Cg,Ch,Ci,Cj,Ck,Cl,Cm,Cn,Co,Cp,Cq,Cr,Cs,Ct,Cu,Cv,Cw,Cx,Cy,Cz,C_,D0,D1,D2,D3,D4,D5,D6,D7,D8,D9,DA,DB,DC,DD,DE,DF,DG,DH,DI,DJ,DK,DL,DM,DN,DO,DP,DQ,DR,DS,DT,DU,DV,DW,DX,DY,DZ,Da,Db,Dc,Dd,De,Df,Dg,Dh,Di,Dj,Dk,Dl,Dm,Dn,Do,Dp,Dq,Dr,Ds,Dt,Du,Dv,Dw,Dx,Dy,Dz,D_,E0,E1,E2,E3,E4,E5,E6,E7,E8,E9,EA,EB,EC,ED,EE,EF,EG,EH,EI,EJ,EK,EL,EM,EN,EO,EP,EQ,ER,ES,EU,EV,EW,EX,EY,EZ,Ea,Eb,Ec,Ed,Ee,Ef,Eg,Eh,Ei,Ej,Ek,El,Em,En,Eo,Ep,Eq,Er,Es,Et,Eu,Ev,Ew,Ex,Ey,Ez,E_,F0,F1,F2,F3,F4,F5,F6,F7,F8,F9,FA,FB,FC,FD,FE,FF,FG,FH,FI,FJ,FK,FL,FM,FN,FO,FP,FQ,FR,FS,FT,FU,FV,FW,FX,FY,FZ,Fa,Fb,Fc,Fd,Fe,Ff,Fg,Fh,Fi,Fj,Fk,Fl,Fm,Fn,Fo,Fp,Fq,Fr,Fs,Ft,Fu,Fv,Fw,Fx,Fy,Fz,F_,G0,G1,G2,G3,G4,G5,G6,G7,G8,G9,GA,GB,GC,GD,GE,GF,GG,GH,GI,GJ,GK,GL,GM,GN,GO,GP,GQ,GR,GS,GT,GU,GV,GW,GX,GY,GZ,Ga,Gb,Gc,Gd,Ge,Gf,Gg,Gh,Gi,Gj,Gk,Gl,Gm,Gn,Go,Gp,Gq,Gr,Gs,Gt,Gu,Gv,Gw,Gx,Gy,Gz,G_,H0,H1,H2,H3,H4,H5,H6,H7,H8,H9,HA,HB,HC,HD,HE,HF,HG,HH,HI,HJ,HK,HL,HM,HN,HO,HP,HQ,HR,HS,HT,HU,HV,HW,HX,HY,HZ,Ha,Hb,Hc,Hd,He,Hf,Hg,Hh,Hi,Hj,Hk,Hl,Hm,Hn,Ho,Hp,Hq,Hr,Hs,Ht,Hu,Hv,Hw,Hx,Hy,Hz,H_,I0,I1,I2,I3,I4,I5,I6,I7,I8,I9,IA,IB,IC,ID,IE,IF,IG,IH,II,IJ,IK,IL,IM,IN,IO,IP,IQ,IR,IS,IT,IU,IV,IW,IX,IY,IZ,Ia,Ib,Ic,Id,Ie,If,Ig,Ih,Ii,Ij,Ik,Il,Im,In,Io,Ip,Iq,Ir,Is,It,Iu,Iv,Iw,Ix,Iy,Iz,I_,J0,J1,J2,J3,J4,J5,J6,J7,J8,J9,JA,JB,JC,JD,JE,JF,JG,JH,JI,JJ,JK,JL,JM,JN,JO,JP,JQ,JR,JS,JT,JU,JV,JW,JX,JY,JZ,Ja,Jb,Jc,Jd,Je,Jf,Jg,Jh,Ji,Jj,Jk,Jl,Jm,Jn,Jo,Jp,Jq,Jr,Js,Jt,Ju,Jv,Jw,Jx,Jy,Jz,J_,K0,K1,K2,K3,K4,K5,K6,K7,K8,K9,KA,KB,KC,KD,KE,KF,KG,KH,KI,KJ,KK,KL,KM,KN,KO,KP,KQ,KR,KS,KT,KU,KV,KW,KX,KY,KZ,Ka,Kb,Kc,Kd,Ke,Kf,Kg,Kh,Ki,Kj,Kk,Kl,Km,Kn,Ko,Kp,Kq,Kr,Ks,Kt,Ku,Kv,Kw,Kx,Ky,Kz,K_,L0,L1,L2,L3,L4,L5,L6,L7,L8,L9,LA,LB,LC,LD,LE,LF,LG,LH,LI,LJ,LK,LL,LM,LN,LO,LP,LQ,LR,LS,LT,LU,LV,LW,LX,LY,LZ,La,Lb,Lc,Ld,Le,Lf,Lg,Lh,Li,Lj,Lk,Ll,Lm,Ln,Lo,Lp,Lq,Lr,Ls,Lt,Lu,Lv,Lw,Lx,Ly,Lz,L_,M0,M1,M2,M3,M4,M5,M6,M7,M8,M9,MA,MB,MC,MD,ME,MF,MG,MH,MI,MJ,MK,ML,MM,MN,MO,MP,MQ,MR,MS,MT,MU,MV,MW,MX,MY,MZ,Ma,Mb,Mc,Md,Me,Mf,Mg,Mh,Mi,Mj,Mk,Ml,Mm,Mn,Mo,Mp,Mq,Mr=_PC['mc_ir'];_2=isinstance;_P=lambda:datetime.now(timezone.utc).date();_7=(cp.safe_read_json(ROOT/Cq/Do)or{}).get(MI)or{};_0,_1=_7['w9'],_7['wa'];CONFIG_PATH,OUTPUT_PATH,POLICY_PATH=ROOT/Cq/FQ,ROOT/Cd/Cz/ER,ROOT/Cq/Ez;MEMBER_CACHE_DIR,BLS_CACHE=ROOT/Cd/Cz/Iv,ROOT/Cd/Cz/G2;MEMBER_CACHE_DAYS,MAX_BLS_BYTES,RETRY_PAUSES=30,10000000,(3.0,8.0,15.0);PHASES=N5(AW);DIRECTIONS,HYSTERESIS_BAND,BAND_SUFFIXES=N5(Gk),0.05,(Mj,KH);PHASE_ZH={Co:_7['w0'],DM:_7['w1'],Af:_7['w2'],Em:LG,Bo:LE,Cn:_7['w3']};ADMITTED_PHASES=Af,DM;FAMILY_ZH={Ak:_7['w4'],CH:Bh,BJ:_7['w5'],E7:Bh,DY:_7['w6'],AJ:_7['w7'],BD:_7['w8']};utc_now,_A,_B=cp.utc_iso,cp.req,cp.try_call;RotationError=type(JR,(N4,),{});ThesisPhaseError=type(I7,(Ms,),{});_4=type(Gb,(M_,),{})
def load_policy(path=POLICY_PATH):p=ND(Path(path).read_text(C4));_A(p.get(Bm)==1 and N6(p.get(E2,[]))==N6(PHASES),Ep,ThesisPhaseError);return p
def _tp_day(v):
 if _2(v,date):return v.date()if _2(v,datetime)else v
 _A(_2(v,Mv)and NA(Ec,v),F7,ThesisPhaseError);return N9(v[:10])
def validate_signal(j,k):_A(_2(j,Mapping),GX,ThesisPhaseError);f,d,h,b,a,e,i=k[K4],j.get(B9),j.get(A1),j.get(AF),j.get(AO),j.get(AV),j.get(IM,LP);_A(_2(d,Mv)and d in f,F8,ThesisPhaseError);_A(_2(h,Mv)and h.startswith(IJ)and not any(c.isspace()for c in h),Eb,ThesisPhaseError);_A(_2(b,Mv)and NA(FL,b),Ea,ThesisPhaseError);_A(a is None or a in DIRECTIONS,E9,ThesisPhaseError);_A(e is None or not _2(e,N7)and _2(e,(My,Mx)),Eq,ThesisPhaseError);_A(_2(i,Mv),F9,ThesisPhaseError);g=_tp_day(j.get(AK));return{AD:Mv(j.get(AD)or f'{d}:{b}:{j.get(AK)}'),B9:d,AK:g,A1:h,AF:b,AO:a,AV:e,IM:i,GF:f[d][MT],Dd:f[d][Dd]}
_p=lambda b,a:b[AK]+timedelta(days=My(a[HD][b[GF]]))
def _b(a,b):_A(b in a and N8(v:=a[b])is not None,b,_4);return v
def _k(m,l,n):
 if n==CE:return'NA',[FV],N6(),None
 a,b,c=[],N6(),{}
 for d,k,i in(_W,Bc,Cs),(_U,Au,BO):
  if not(h:=[s for s in m if s[B9]==d]):a.append(f'{d}{GD}');continue
  g=max(s[AK]for s in h);f=[s for s in h if s[AK]==g];e=[s[AV]for s in f]
  if any(N8(v)is None or(d==_U and v<0)for v in e):a.append(f'{d}{Hn}');continue
  if Mw(N6(e))!=1:a.append(f'{d}{HM}');continue
  try:j=BN if e[0]>=_b(l,k)else By if e[0]>=_b(l,i)else CO
  except _4:a.append(f'{d}{FM}');continue
  c[d]=j;a.append(f'{d}_{j}');b.update(s[AD]for s in f)
 return(BN,a,b,True)if BN in c.values()else(By,a,b,False if Mw(c)==2 else None)if By in c.values()else(CO,a,b,False)if Mw(c)==2 else(Lo,a,b,None)
def assess_phase(signals,as_of,*,policy=None,scope=Db,prior_phase=None):
 i,A,B=prior_phase,policy,scope;A=A or load_policy();_A(B in GS,Gq,ThesisPhaseError);_A(i is None or i in PHASES,F6,ThesisPhaseError);q,h,u=_tp_day(as_of),A[Ad],N6(A.get(HA,[]));M=[validate_signal(s,A)for s in signals];O=[s for s in M if s[AK]<=q];N,V=[s for s in O if _p(s,A)>=q],[s for s in O if _p(s,A)<q];X,e=[s for s in N if s[IM]in u],[s for s in N if s[IM]not in u and(B!=CE or s[Dd]not in G3)];c=lambda G:Mu({r[AF]for r in G});a=[s for s in e if s[Dd]==C_ and s[AO]==Ka];m=[s for s in e if s[Dd]==MH or s[Dd]==C_ and s[AO]==I2];l=[s for s in e if s[Dd]==Lr and s[AO]==Ka];w={k:max((s for s in e if s[B9]==k),key=lambda s:(s[AK],s[AV]or 0.0),default=None)for k in(_W,_U)};o,I=w[_W],w[_U];j=lambda H:(Em,[f'{IS}{Mw(c(m))}{C6}'],m)if Mw(c(m))>=H(BU)and m and(not a or max(s[AK]for s in m)>=max(s[AK]for s in a))else(Co,[Ew],[])if not a else(DM,[CP],a)if Mw(c(a))<H(EP)else(Af,[f'{Gu}{Mw(c(a))}{Hg}'if B==CE else _7['w1s']],a)if B==CE or not l else(Cn,[_7['w1m']],a+l)
 def C(D):
  f={s[B9]for s,r in((o,Bc),(I,Au))if s and(s[AV]or 0)>=D[r]}
  if not f:E=j(lambda n:D[n]);return(E[0],Mz(E[1]),E[2]),E
  try:E=j(lambda n:_b(D,n))
  except _4:E=None,[DB],[]
  return(Bo,[HS+MX.join(Mu(f))],[s for s in(o,I)if s and s[B9]in f]),E
 (b,p,g),(y,t,K)=C(h);J=next((d for f in(1-HYSTERESIS_BAND,1+HYSTERESIS_BAND)if(d:=C({k:v*f if k.endswith(BAND_SUFFIXES)else v for k,v in h.items()}))[0][0]==i),None)if i not in(None,b)and b!=Bo else None
 if J:(b,p,g),(y,t,K)=J;p.append(f'{LY}{i}{Kt}{HYSTERESIS_BAND:.0%}{Hh}')
 R=None if i is None else IZ if J else K_ if b==i else KY if b==Bo else Jl if i==Bo else Li if PHASES.index(b)>PHASES.index(i)else Ll;x=N7(o and h[Cs]<=(o[AV]or 0)<h[Bc]or I and h[BO]<=(I[AV]or 0)<h[Au])
 if x:p.append(Cw)
 P=lambda k:Mu((s for s in e if s[B9]==k),key=lambda s:(s[AK],s[AD]));Q,F=P(_x),P(_V);L=[s for s in F if s[AK]<F[-1][AK]and s[AV]is not None];W=[Z for Z,au in((IX,N7(F)and(F[-1][AO]==I2 or N7(L)and F[-1][AV]is not None and F[-1][AV]<L[-1][AV])),(_Z,any(s[B9]==_Z for s in e)),(HI,N7(Q)and Q[-1][AO]==I2))if au];T,U,Y,S=_k(e,h,B);z=min((_p(s,A)for s in g),default=None);return{AK:q.isoformat(),MW:B,AA:b,Hw:b==Em,Hp:x,AI:Mz(A[E2]).index(b)+1,Ah:c(a),BU:c(m),Dy:c(l),JJ:p,Gh:Mu({s[AD]for s in g}),Fw:Mu(s[AD]for s in X),HR:Mu(s[AD]for s in V),Bf:Mu({s[AD]for s in M if s[AK]>q}),B7:z.isoformat()if z else None,Gs:A[Gs],Il:y,Ht:t,EC:Mu({s[AD]for s in K}),IG:T,GG:U,EB:Mu(Y),ES:S,Hz:R,Jn:Mu({s[B9]for s in g})if b==Bo else[],Bd:W}
_FrozenDict,_FrozenList,_y,_T=cp.FrozenDict,cp.FrozenList,cp.freeze_list,cp.freeze_hook;_H={}
def load_config(path=CONFIG_PATH):
 p=Path(path);b=p.stat();k=Mv(p),b.st_mtime_ns,b.st_size
 if k in _H:return _H[k]
 c=ND(p.read_text(C4),object_hook=_T);a=[r[A2]for r in c.get(AR,[])];_A(c.get(Bm)==1 and a and Mw(a)==Mw(N6(a))and not any(not all(NA(EF,s)for s in r[Cv])or not all(NA(Hl,x)for x in r[Im])for r in c[AR]),Fs,RotationError);_H.clear();_H[k]=c;return c
def screen(b,c,*,policy=None,scope=Db):_A(_2(b,Mapping)and all(_2(v,Sequence)and not _2(v,(Mv,bytes))for v in b.values()),FK,ThesisPhaseError);d=policy or load_policy();return Mu([{JM:s,**assess_phase(a,c,policy=d,scope=scope)}for s,a in b.items()],key=lambda r:(r[AI],-Mw(r[Ah]),-Mw(r[Dy]),r[JM]))
def _l(b,d,c,*,json_post=False):
 a=cp.make_https_getter(timeout=60.0,max_bytes=MAX_BLS_BYTES,allow_redirects=False,use_certifi=True,err=F4,exc_cls=Ms)
 def e(g,body=None):
  _A(g.startswith(b),d,Ms)
  try:return a(g,extra_headers={Aw:A3,**({Ji:CA}if json_post else{})},data=body)
  except Ms as f:raise Ms(c if Mv(f)==Di else Mv(f))from None
 return e
bls_post=lambda:_l((Gw,),Eo,G8,json_post=True);twse_get=lambda:_l((Ed,E0),EZ,Ft);_E=lambda a,c,b,**extra:{DZ:a,Iu:c,MK:NH(b),MR:Mw(b),CG:utc_now(),**extra}
def twse_monthly_revenue(o,l,f):
 a,k=[],0
 for g in l[At][AJ][Eu]:
  q=Mw(a)
  if _2(h:=_B(lambda u=g:(i:=o(u),f.append(_E(AJ,u,i)),ND(i))[2]),Mz):
   for r in h:
    try:(y,m),n,p=divmod(My(r[_7['w1t']]),100),Mx(r[_7['w1n']]),Mx(r[_7['w1o']])
    except(N1,N0,Ms,AttributeError):continue
    if 0<y<=200 and p>0 and NI(n)and NI(p):a.append((date(y+1911,m,1),r,n,p))
  k+=Mw(a)==q
 _A(a,Da,RotationError);j={}
 for t,*_ in a:j[t]=j.get(t,0)+1
 d=max((t for t,v in j.items()if v>=0.05*Mw(a)),default=max(j))if Mw(a)>=20 else max(j);e,c={},{}
 for t,r,n,p in a:
  if t!=d:continue
  b=e.setdefault(Mv(r.get(LF,'')),{DW:0.0,BT:0.0,Ac:0});b[DW]+=n;b[BT]+=p;b[Ac]+=1;c[Mv(r.get(_1,'')).strip()]={DW:n,BT:p,Ac:1}
 return{BS:d,An:{}if k else e,Gc:c}
def bls_series(e,i,g,*,start_year,end_year,receipts,cache=None,today=None):
 f,h=cache,receipts;k=today or _P()
 try:b=_u(e,i,g,start_year=start_year,end_year=end_year,receipts=h)
 except M_:
  if f is None:raise
  j,c=_B(lambda:(d:=ND(f.read_text(C4)),N9(d[B4])),None,(N2,Ms,N1))or(_A(False,Dm,RotationError),None);_A(k-c<=timedelta(days=35),DP,RotationError);h.append({DZ:JV,Iu:Mv(g[At][Ak][Ap]),B4:j[B4],CG:utc_now()});return{a:[(N9(d),v)for d,v in r]for a,r in j[B5].items()}
 if f is not None and b:cp.atomic_write_bytes(f,NE({B4:k.isoformat(),B5:{a:[[d.isoformat(),v]for d,v in r]for a,r in b.items()}}).encode())
 return b
def _u(j,l,k,*,start_year,end_year,receipts):
 c=k[At][Ak];d,e,h=My(c[GI]),{},Mu(N6(j))
 for i in range(0,Mw(h),d):
  b=h[i:i+d];f=l(c[Ap],NE({Le:b,L8:Mv(start_year),Lu:Mv(end_year)}).encode());a=ND(f);_A(a.get(BC)==Hm,En,RotationError);receipts.append(_E(Ak,c[Ap],f,series=b))
  for s in a.get(Ln,{}).get(B5,[]):
   if g:=[m for r in s.get(Cd,[])if NA(I3,p:=Mv(r.get(Ct,'')))and(m:=_B(lambda r=r,p=p:(date(My(r[Mr]),My(p[1:]),1),Mx(r[AV])),None,(N1,Ms)))is not None]:e[Mv(s.get(Ld))]=Mu(g)
 return e
_month_end=lambda a:date(a.year+(a.month==12),a.month%12+1,1)-timedelta(days=1)
def yoy_latest(a):
 if not a:return None
 d,b=dict(a),max(a);c=d.get(date(b[0].year-1,b[0].month,1));return{BS:b[0].strftime(FG),AK:_month_end(b[0]).isoformat(),Jw:b[1],BT:c,A0:Mt((b[1]/c-1)*100,2)}if c else None
def sic_members(o,p,n,*,today,cache_dir,receipts,sleep=time.sleep):
 l=cache_dir
 if(a:=l/f'SIC{o}.json'if l else None)and a.exists()and(k:=_B(lambda:c[JA]if N9((c:=ND(a.read_text(C4)))[B4])>=today-timedelta(days=MEMBER_CACHE_DAYS)else None,None,(N2,Ms,N1)))is not None:return k
 g,b=n[At][EJ],N6()
 for j in range(My(g[L6])):
  h=g[Ap].format(sic=o,start=j*My(g[HV]));i=cp.https_fetch_retry(p,h,pauses=RETRY_PAUSES[:-1],retry_codes=(503,),retry_exc=(),sleep_fn=sleep);receipts.append(_E(EJ,h,i,sic=o));d=re.findall(Dw,i.decode(C4,HU));b|={My(m.group(1))for e in d if(m:=NG(Hj,e))}
  if Mw(d)<My(g[HV]):break
 f=[{AY:c,Bw:''}for c in Mu(b)]
 if a and f:cp.atomic_write_bytes(a,NE({Cv:o,B4:today.isoformat(),JA:f},ensure_ascii=False).encode())
 return f
def frame(h,g,l,j,i,f,unit=Ic):
 b={}
 for a in h:
  k=a,g
  if k not in f:
   d=j[At][AM][Ap if unit==Ic else If].format(concept=a,period=g);c=_B(lambda u=d:l(u))
   if c is None:f[k]={}
   else:i.append(_E(AM,d,c,concept=a,period=g));f[k]={My(r[AY]):{A7:Mx(r[A7]),CU:r.get(CU),LU:r.get(LU),Bw:r.get(Kd,'')}for r in ND(c).get(Cd,[])if AY in r and A7 in r}
  b.update({e:{**r,Dc:a}for e,r in f[k].items()if e not in b or r[A7]>b[e][A7]})
 return b
def _frames(b,P,Q,*z):
 n,o,h=frame(b,P,*z),frame(b,Q,*z),z[3]
 for c in n.keys()&o.keys():
  if n[c][Dc]!=o[c][Dc]and(a:=max((a for a in b if c in h[a,P]and c in h[a,Q]),key=lambda a:h[a,P][c][A7],default=None)):n[c],o[c]={**h[a,P][c],Dc:a},{**h[a,Q][c],Dc:a}
 return n,o
_pit_dir=lambda root:next((d for d in(Path(root)/Cd/Cz/M1,Path(root).parent/JQ)if d.is_dir()),None);_Q=(C9,DK),(C9,Ca);_S=(C9,DL),(C9,EM),(C9,G6)
def _pit_quarter(h,y,q,c,root=None):
 import bottleneck_top20_v3 as b,global_universe as x
 if(l:=_pit_dir(root or ROOT))is None or not(u:=x.read(l,h)):return{}
 u=x.pit_facts_for(u,c.isoformat(),(*cp.REVENUE_TAGS,*cp.GROSS_TAGS,*cp.OI_TAGS,*_Q,*_S,*cp.SHARES_TAGS,cp.DILUTED_SHARES_TAG,*cp.SPLIT_TAGS));s=b._quarter_series(u,cp.REVENUE_TAGS)[1]
 if not((n:=cp.near_period(s,_month_end(date(y,q*3,1)).isoformat(),0,45))and(p:=cp.near_period(s,n[CU],364))and p[A7]>0):return{}
 e=n[CU],p[CU];o={}
 for k,f in(A5,s),(DU,b._quarter_series(u,cp.GROSS_TAGS)[1]),(BI,b._quarter_series(u,cp.OI_TAGS)[1]):
  if all((r:=f.get(d))and r[K8]==Ic and(not r.get(Lt)or cp.quarters_of({t:v[A7]for t,v in f.items()},d))for d in e):o[k]=f[e[0]],f[e[1]]
 if A5 not in o:return{}
 for k,j in(B6,_Q),(DR,_S):
  a=None
  for z in j:
   m={r[CU]:r for r in b._instant_series(u,(z,))[1]if r.get(K8)==Ic and NC(r.get(A7))};i,w=cp.near_period(m,e[0],0,20),cp.near_period(m,e[1],0,20)
   if i and w and(a is None or i[A7]>a[0][A7]):a=i,w
  if a:o[k]=a
 if(g:=b.split_adjusted_shares(u,e[0])[0])is not None:o[Bi]={A7:1.0+g,CU:e[0],Mp:1},{A7:1.0,CU:e[1]}
 return o
def _fill_pure(b,d,a,e,root=None):
 b={k:dict(v)for k,v in b.items()};j={B6,DR}
 for t,h,y,q in a:
  for c,m in d.items():
   g=c in b[f'{A5}{t}_now']and c in b[f'{A5}{t}_prior'];i=[k for k in h if not t and k in j and not(c in b.get(f'{k}_now',{})and c in b.get(f'{k}_prior',{}))]
   if g and(not i)or not(o:=_pit_quarter(c,y,q,e,root)):continue
   for k in i if g else h:
    if g and not all(o.get(k,(None,None))):continue
    for z,r in zip((DW,BT),o.get(k,(None,None))):
     f=b.setdefault(f'{k}{t}_{z}',{});f.pop(c,None)
     if r:f[c]={Bw:m,**r}
 return b
def latest_quarter(h,a,d,e,g,pure=(),root=None):
 y,q,b=d.year,(d.month-1)//3+1,None
 for _ in range(6):
  y,q=(y-1,4)if q==1 else(y,q-1);f=frame(a[Ax][A5],f'CY{y}Q{q}',h,a,e,g)
  if Mw(f)<My(a[Ad][JB]):continue
  n=sum(c in f or A5 in _pit_quarter(c,y,q,d,root)for c in pure)
  if n>=0.7*Mw(pure):return y,q
  if b is None or n>b[0]:b=n,y,q
 _A(b,EO,RotationError);return b[1:]
_r=N5(AS)
def _split_adj_ratio(c,d,*_,split_factor=None):b=split_factor;a=c/d;return a/b-1.0 if b is not None and b>0 and(abs(a/b-1.0)<=0.05)else a-1.0
def load_split_factors(root,u,ds_now=None,ds_prior=None,cik_sym=None,memo=None):
 d,f,w=ds_prior,ds_now,memo;w={}if w is None else w;i={};m=u.isoformat()if hasattr(u,L5)else Mv(u)[:10];g={Mv(s).upper():My(c)for c,s in(cik_sym or{}).items()if s};A=cp.safe_read_json(Path(root)/Cq/FO)or{}
 for e in(A.get(Lv)if _2(A,Mapping)else())or():
  if not _2(e,Mapping):continue
  F,x,t=NC(e.get(K6)),Mv(e.get(J6)or e.get(Hq)or e.get(L9)or'')[:10],Mv(e.get(Jc)or e.get(A9)or'').upper();j=e.get(AY)or g.get(t)
  if F and(not x or x<=m)and j is not None:
   y=My(j);C=Mv((_8(d,y)or{}).get(CU)or'')[:10]if _2(d,Mapping)else'';B=Mv((_8(f,y)or{}).get(CU)or'')[:10]if _2(f,Mapping)else''
   if(not C or not x or x>C)and(not B or not x or x<=max(B,m)):i[y]=F
 if _2(f,Mapping)and _2(d,Mapping):
  import global_universe as I
  if(l:=_pit_dir(root))is not None:
   for j,D in f.items():
    a=My(j)
    if a in i or not _2(D,Mapping):continue
    E=_8(d,a);G,z,h=NC(D.get(A7)),NC((E or{}).get(A7)),Mv((E or{}).get(CU)or'')[:10]
    if not(G and z and h):continue
    o=G/z;k=min(_r,key=lambda s:abs(o/s-1.0))
    if abs(o/k-1.0)>0.05:continue
    p=w.get(a)
    if p is None:H=((I.read(l,a)or{}).get(MV)or{}).get(C9)or{};p=w[a]={q:H.get(q)for q in AC}
    for q in AC:
     n=((p.get(q)or{}).get(Kr)or{}).get(K2)or();b=[v for _,v in Mu((Mv(r.get(Kg)or''),NC(r.get(A7)))for r in n if _2(r,Mapping)and Mv(r.get(CU)or'')==h and(Mv(r.get(Kg)or Mb)[:10]<=m)and(q!=CL or not r.get(Ir)or NF(r.get(Ir))and 75<=(N9(h)-N9(r[Ir])).days<=110))if v]
     if b and abs(b[-1]/(z*k)-1.0)<=0.02:i[a]=k;break
 return i
def _h(b,now,a,weights=None):d=weights;m=[c for c in b if c in now and c in a and a[c][A7]>0];t=lambda w:[sum(w.get(c,1.0)*f[c][A7]for c in m)for f in(now,a)];y=lambda n,p:Mt((n/p-1)*100,2)if p>0 else None;n,p=t({});return{AG:Mw(m),DW:n,BT:p,A0:y(n,p),Gt:m,**({AL:y(*t(d))}if d else{})}
_5=lambda v:'N/A'if v is None else f'{v:+.1f}%';_J=lambda v:f'US${v/1000000000.0:,.2f}B'if v>=1000000000.0 else f'US${v/1000000.0:,.1f}M';_R=lambda v,b,a:None if v is None else Ka if v>=b else I2 if v<=a else Mf;_9=lambda v,a,b:min(max(v or 0.0,0.0),a)*b
def _f(*,cid,name_zh,name_en,sics,ppi_series,member_count,q_lbl,q_end,pyoy,prows,rev_obj,bl_obj,inv_obj,gap,leaders,tw_obj,signals,phase,win_yoy,gm_b,gm_med,fml,fifth_yoy,extra_pts=0.0):e,f,g,h,i,j,k,m=rev_obj,fml,leaders,win_yoy,fifth_yoy,bl_obj,inv_obj,pyoy;a=e.get(AL,e.get(A0));d=_9(m,f[Hv],f[Gz])+_9(j.get(A0),f[DD],f[Cb])+_9(a if h is None or a is None else min(a,h),f[DH],f[Ch])+_9(i,f[GP],f[FR])-min(max(gap or 0,0),f[C2])+extra_pts;b,c=Mt(min(100.0,max(0.0,sum(l[A5]for l in g)/e[DW]*100)),1)if e[DW]>0 and g else None,sum(v is not None for v in(m,a,j.get(A0),k.get(A0),i));return{A2:cid,Df:name_zh,Ef:name_en,Cv:Mz(sics),Ko:Mz(ppi_series),DV:member_count,Al:q_lbl,GL:q_end,In:{A0:m,B5:prows},A5:e,B6:j,Av:k,Az:gap,De:g,BE:b,Cr:c*20,K7:tw_obj,Eg:signals,AA:phase,AN:My(Mt(min(max(d,0),100))),Hc:h,Gv:gm_b,Fg:gm_med}
def _load_serenity_macro_context(root,b,config=None,tickers=None):
 a,j=config,tickers;S,C,E={},N6(),{}
 if root is None:return S,C,{}
 r,f=Path(root),b.isoformat()
 if(p:=r/Br).is_file():C=_B(lambda:{Mv(x.get(A9)or'').upper()for x in(cp.safe_read_json(p)or{}).get(Jt)or()if _2(x,dict)and x.get(A9)},N6())
 try:
  import global_universe as h;Q=Mz(dict.fromkeys(Mv(s).strip().upper()for e in(a or{}).get(AR,())for s in[*(e.get(DT)or()),*(f'{t}.TW'for t in e.get(C3)or()),*(f'{t}.TWO'for t in e.get(C3)or())]if Mv(s).strip()));i,M,L={},{},{}
  if(n:=h.open_runtime_store(r))is not None:
   try:
    if Q:i=h.pit_series(n,f,Q)
   except M_:i={}
   finally:h.close_safely(n)
  if(G:=r/h.NONSEC_STORE_REL/KM).is_file():
   A=(cp.safe_read_json(G)or{}).get(JH)or{};L={Mv(k).upper():Mv(v)[:10]for k,v in(A.get(Kf)or{}).items()}
   if A.get(M2)is True:
    R={Mv(x).upper()for x in A.get(MU)or()};H=A.get(K1)if _2(A.get(K1),dict)else{};m=Q if a else Mz(L);q=[s for s in m if s in L and(s not in i or H and h.market_code_of(s)in H and s in R)]
    if q:M={Mv(k).upper():v for k,v in(h.merge_nonsec_shards(G,A,only_markets={h.market_code_of(s)for s in q}).get(JN)or{}).items()}
   else:M={Mv(k).upper():v for k,v in(A.get(JN)or{}).items()}
  for u in Q if a else Mu(N6(i)|N6(M)):
   z,y=i.get(u),M.get(u);B=h._pit_merge(z,y,f,L.get(u))if z and y else z or y
   if not B:continue
   U=h._pit_rows(B,Gf,f)
   if Mw(U)>=5:
    F,N=U[-1];O=[v for d,v in U[:-1]if abs((N9(F)-N9(d)).days-365)<=45 and v>0]
    if O and N>0 and(b-N9(F)).days<=220 and(yy:=N8((N/O[-1]-1.0)*100.0))is not None:S[u]=Mt(yy,2)
   for W,X in(Ey,220),(Fa,550):
    l=h._pit_rows(B,W,f)
    if Mw(l)<2:continue
    if W.startswith('q')and Mw(l)>=8 and(b-N9(l[-1][0])).days<=X and h._quarter_gap_ok([d for d,_ in l[-4:]])and h._quarter_gap_ok([d for d,_ in l[-8:-4]]):
     K,g=abs(sum(v for _,v in l[-4:])),abs(sum(v for _,v in l[-8:-4]))
     if g>0 and(o:=N8((K/g-1.0)*100.0))is not None and-90.0<=o<=1000.0:E[u]=Mt(o,1);break
    F,N=l[-1]
    if(b-N9(F)).days<=X and(O:=next((v for d,v in reversed(l[:-1])if 335<=(N9(F)-N9(d)).days<=395 and abs(v)>0),None))is not None and(o:=N8((abs(N)/abs(O)-1.0)*100.0))is not None and-90.0<=o<=1000.0:E[u]=Mt(o,1);break
 except M_:pass
 if(pd:=_pit_dir(r))is not None and a and j:
  try:
   import bottleneck_top20_v3 as V,dynamic_pool as dp,global_universe as h;J={Mv(s).upper():My(c)for c,s in j.items()}
   for I in Mu({Mv(t).upper()for e in a.get(AR,())for t in e.get(C8)or()if Mv(t).upper()in J}):
    if(u:=h.read(pd,J[I]))is None:continue
    T=V._quarter_series(dp._capex_pit(h.pit_facts_for(u,f,(*cp.CAPEX_TAGS,(C9,Dl)))),cp.CAPEX_TAGS)[1]
    if(w:=max(T,default=None))and 0<=(b-N9(w)).days<=220 and(Y:=V._near(T,w,364)):
     K,g=cp.ttm_daily(T,w,Y[CU])
     if K is not None and g is not None and(abs(g)>0)and(o:=N8((abs(K)/abs(g)-1.0)*100.0))is not None and-90.0<=o<=1000.0:E[I]=Mt(o,1)
  except M_:pass
 D={}
 for e in(a or{}).get(AR,()):
  Z={Mv(t).upper()for t in e.get(C8)or()}|{Mv(s).upper()for s in e.get(DT)or()}|{f'{Mv(tc).strip().upper()}.{sf}'for tc in e.get(C3)or()for sf in KD}
  if Mw(P:=[E[s]for s in Mu(Z)if s in E])>=2:D[e[A2]]={Ac:Mw(P),A0:Mt(NB(P),1),BR:Mt(sum(v>0 for v in P)/Mw(P),2)}
 return S,C,D
def _serenity_overlay(a,g,j,d,gm_med,om_med,dil_med,peer_yoy=None,top20_set=None,supply_capex=None,rev_yoy=None,gm_breadth=None):
 b,e,f=supply_capex,peer_yoy,top20_set;y=(g or{}).get(f'{BI}_now')or{};q=[v for c in j or()if(v:=N8(((_8(y,My(c))if Mv(c).isdigit()else y.get(c))or{}).get(A7)))is not None];n=Mt(sum(v>0 for v in q)/Mw(q),4)if Mw(q)>=3 else None;w=[Mv(s).upper()for s in a.get(DT)or()];p=[v for s in w if e and s in e and(v:=N8(e[s]))is not None];l=Mt(NB(p),2)if Mw(p)>=2 else None;A={Mv(s).upper()for s in a.get(C8)or()}|N6(w)|{x for E in a.get(C3)or()for s in(Mv(E).strip().upper(),)for x in(s,f'{s}.TW',f'{s}.TWO')};t=Mu(A&{Mv(s).upper()for s in f})if f else[];o,m,h=N8(gm_med),N8(om_med),0.0
 if m is not None:h+=_9(m,d.get(IO,0.0),d.get(CS,0.0))if m>0 else-min(-m*d.get(CS,0.0),d.get(Fz,0.0))if m<-2.0 else 0.0
 if l is not None and l>0:h+=_9(l,d.get(Ff,0.0),d.get(Ev,0.0))
 if t:h+=min(Mw(t)*d.get(EU,0.0),d.get(Fk,0.0))
 i=[]
 if a.get(Gy):h-=d.get(GK,0.0);i.append(_7['we'])
 if n is not None and n<0.5:h-=d.get(EX,0.0);i.append(_7['ff'].format(My(Mt(n*100))))
 if o is not None and o<=-5.0:h-=d.get(GN,0.0);i.append(_7['fg'].format(o))
 if _2(b,dict)and(b.get(Ac)or 0)>=3 and(z:=N8(b.get(A0)))is not None and(D:=N8(rev_yoy))is not None and(u:=N8(gm_breadth))is not None and u<0.5:
  C,B=Mx(d.get(EV,30.0)),Mx(d.get(Eh,25.0));H,G,F=min(1.0,max(0.0,(z-(C-10.0))/10.0)),min(1.0,max(0.0,(z-D-(B-10.0))/10.0)),min(1.0,max(0.0,(0.5-u)/0.15))
  if(r:=Mt(Mx(d.get(EW,8.0))*H*G*F,2))>0.0:h-=r;i.append(CY)
 return h,{k:v for k,v in((IQ,n),(Dz,{Ac:Mw(p),A0:l}if l is not None else None),(DI,t or None),(CI,Fo.join(i)if i else None))if v is not None}
def _lead_xbrl_extras(f,m,i,a):
 o={}
 if f.get(Cc)and f.get(CB)and(h:=_h(m,f[Cc],f[CB]))[AG]>=a and h[A0]is not None:o[Bz]=h[A0]
 if _2(g:=f.get(JI),dict)and Mw(e:=[j/l*100 for c in i if _2(g.get(c),dict)and(j:=N8(g[c].get(A7)))is not None and(j>=0)and(l:=N8(i[c][0]))is not None and l>0])>=a:o[IR]=Mt(NB(e),1)
 if all(f.get(k)for k in BM):
  d,b=_h(m,f[KL],f[JZ]),_h(m,f[Kj],f[Jv])
  if d[AG]>=a and b[AG]>=a and(d[A0]is not None)and b[A0]is not None:o[IK]=Mt(d[A0]-b[A0],1)
 return o
def assess_industry(t,*,ppi,members,frames,quarter,config,today,taiwan=None,peer_yoy=None,top20_set=None,supply_capex=None):
 w,A,B,C,E=frames,taiwan,supply_capex,config,members;I,G,R,(y,q)=C[Ad],C[E8],C[At],quarter;ah=N3(Mv(x).upper()for x in t.get(Ge)or C.get(CR)or());H={My(m[AY]):0.5 if Mv(m.get(Bs)or'').upper()in ah else 1.0 for m in E};ay,j=[My(m[AY])for m in E],My(I[Ai]);i=[dict(series=s,**st)for s in t[Im]if(st:=yoy_latest(ppi.get(s,[])))];Y=Mt(sum(r[A0]for r in i)/Mw(i),2)if i else None;l={k:_h(ay,w[f'{k}_now'],w[f'{k}_prior'],H if k==A5 and Mw(N6(H.values()))>1 else None)for k in BB}
 for a in l.values():
  if a[AG]<j:a.update({A0:None,AL:None})
 ap,az,N,Z,e=l[A5][A0],l[B6][A0],_month_end(date(y,q*3,1)).isoformat(),R[AM][Ap],[];D={c:(w[Ar][c][A7],w[Bx][c][A7])for c in l[A5][Gt]if w[Ar][c][A7]>0};V=lambda k,c:(a[A7],b[A7])if(a:=(w.get(f'{k}_now')or{}).get(c))and(b:=(w.get(f'{k}_prior')or{}).get(c))and(b[A7]>0)else None;ac=lambda k,c:(av,bv)if(a:=(w.get(f'{k}_now')or{}).get(c))and(b:=(w.get(f'{k}_prior')or{}).get(c))and(av:=N8(a.get(A7)))is not None and(bv:=N8(b.get(A7)))is not None else None;J=lambda Q:Mw(Q)>=j;S=lambda Q:Mt(NB(Q)*100,2)if J(Q)else None;u,U=[(c,n/p-1)for c,(n,p)in D.items()],[D[c][0]/D[c][1]>v[0]/v[1]for c in D if(v:=V(J_,c))];O=[(c,g[0]/D[c][0]-g[1]/D[c][1])for c in D if(g:=ac(DU,c))and not cp.is_synthetic_full_gm(g[0],D[c][0],N7((cn:=(w.get(Bb)or{}).get(c))and NC(cn.get(A7))))and not cp.is_synthetic_full_gm(g[1],D[c][1],N7((be:=(w.get(BK)or{}).get(c))and NC(be.get(A7))))];bb,a7,bc=[o[0]/D[c][0]-o[1]/D[c][1]for c in D if(o:=ac(BI,c))],[_split_adj_ratio(d[0],d[1],split_factor=_8(w.get(BH),c))for c in D if(d:=V(Bi,c))],[g for _,g in O];au=_6([a8 for _,a8 in u])if J(u)and Mw({H.get(c,1.0)for c,_ in u})<=1 else sum(H.get(c,1.0)*min(max(b,Mu(ys:=[yy for _,yy in u])[My(0.2*Mw(ys))]),Mu(ys)[-1-My(0.2*Mw(ys))])for c,b in u)/sum(H.get(c,1.0)for c,_ in u)if J(u)else None;X,ak,L,h,K,z=Mt(au*100,2)if au is not None else None,Mt(sum(U)/Mw(U),4)if J(U)else None,Mt(sum(H.get(c,1.0)for c,g in O if g>0)/sum(H.get(c,1.0)for c,_ in O),4)if J(O)else None,S(bc),S(bb),S(a7);ag,aa=L is not None and L>=0.5 and h>0,(ap or 0)>0 and h is not None and(h<-1.0)and(L<0.5)and(K is None or K<=0.0)
 if(pd:=_R(Y,I[Cu],I[E3]))and i:e.append({AD:f'{t[A2]}:PRICE',B9:_X,AK:max(r[AK]for r in i),AO:pd,AV:Y,AF:Ak,A1:R[Ak][GM].format(series=i[0][B5])})
 if bd:=_R(az,I[DQ],I[BP]):e.append({AD:f'{t[A2]}{Mc}',B9:_V,AK:N,AO:bd,AV:az,AF:CH,A1:Z.format(concept=C[Ax][B6][0],period=f'CY{y}Q{q}I')})
 P=Mt(_h(gs,w[f'{Av}_now'],w[f'{Av}_prior'],H)[AL]-_h(gs,w[Ar],w[Bx],H)[AL],2)if J(gs:=[c for c in D if V(Av,c)])else None;F={An:Mz(t.get(KT,[])),Ac:0,A0:None,BS:None};W=[c for c in t.get(C3,())if c in((A or{}).get(Gc)or{})];aw=Mw(W)>=j
 if aw:F.update({An:W,C8:W})
 if A and A.get(BS)and F[An]:
  M=A[Gc]if aw else A[An];T=[M[c]for c in F[An]if c in M];a9,a6=sum(b[DW]for b in T),sum(b[BT]for b in T);F[Ac],F[BS]=sum(b[Ac]for b in T),A[BS].strftime(FG)
  if F[Ac]>=j and a6>0:F[A0]=Mt((a9/a6-1)*100,2);e.append({AD:f'{t[A2]}{Lg}',B9:_Y,AK:_month_end(A[BS]).isoformat(),AO:_R(F[A0],I[Gi],I[G1]),AV:F[A0],AF:AJ,A1:R[AJ][Eu][0]})
 if P is not None and P>=I[Aq]:e.append({AD:f'{t[A2]}{M4}',B9:_Z,AK:N,AV:P,AF:DY,A1:Z.format(concept=C[Ax][Av][0],period=f'CY{y}Q{q}I')})
 if ag:e.append({AD:f'{t[A2]}:MARGIN',B9:_x,AK:N,AO:Ka,AV:h,AF:CH,A1:Z.format(concept=KE,period=f'CY{y}Q{q}')})
 a1=assess_phase(e,today,scope=CE);sd,sm=_serenity_overlay(t,w,l[A5][Gt],G,h,K,z,peer_yoy,top20_set,supply_capex=B,rev_yoy=l[A5].get(AL,l[A5].get(A0)),gm_breadth=L);sm.update(_lead_xbrl_extras(w,ay,D,j));ra=l[A5].get(AL,l[A5].get(A0));an=ra if X is None or ra is None else min(ra,X);ax=Mt(Mw(sm.get(DI)or())*8.0+min(max(az or 0.0,0.0),100.0)*0.15+6.0*math.log1p(max((an or 0.0)-60.0,0.0)/60.0)+max(K or 0.0,0.0)*0.5-max((z or 0.0)-5.0,0.0)*1.0,4);a3=(_9(h,G[IH],G[CQ])if ag else 0)+(ak or 0)*G[Gr]-(min(-h*G[CQ],G[F_])if aa else 0)-(min(z*G[CC],G[D0])if(z or 0)>5 else 0)+sd;ba=Mu(l[A5][Gt],key=lambda c:w[Ar][c][A7],reverse=True)[:5];return{**_f(cid=t[A2],name_zh=t[Df],name_en=t[Ef],sics=t[Cv],ppi_series=t[Im],member_count=Mw(ay),q_lbl=f'{y} Q{q}',q_end=N,pyoy=Y,prows=i,rev_obj={f:l[A5][f]for f in Bg if f in l[A5]},bl_obj={f:l[B6][f]for f in B1},inv_obj={f:l[Av][f]for f in B1},gap=P,leaders=[{AY:c,Bw:w[Ar][c][Bw],A5:w[Ar][c][A7]}for c in ba],tw_obj=F,signals=e,phase=a1,win_yoy=X,gm_b=L,gm_med=h,fml=G,fifth_yoy=F[A0],extra_pts=a3),HN:t.get(HN),JT:ak,Jy:K,DE:z,CF:aa,B_:ax,**({CJ:B}if B else{}),**sm}
def _alt_bottleneck(c,i,f,e,h,g):
 d,a,b=c.get(CJ),N8(c.get(Bz)),[]
 if a is not None:b.append(f'{Bt}{a:+.1f}%')
 if _2(d,dict)and(d.get(Ac)or 0)>=2 and(j:=N8(d.get(A0)))is not None:b.append(f'{CK}{j:+.1f}{F2}{My(Mt(Mx(d.get(BR)or 0)*100))}%，{My(d[Ac])} 家）')
 if i.get(A0)is not None:b.append(f'{G5}{_5(i[A0])}')
 if h is not None:b.append(f'{Gj}{h:+.1f}{Ku}'+(f'{KC}{g*100:.0f}%）'if g is not None else''))
 if _2(e,dict)and e.get(A0)is not None:b.append(f'{F0}{_5(e[A0])}')
 k=EK if a is not None else Iy;return f'{Fo.join(b)}（{k}{Ks}{f[AG]} 家）'if b else _7['fo'].format(f[AG])
def _alt_supply(c,e):
 d,a,b=c.get(CJ),N8(c.get(Bz)),[]
 if _2(d,dict)and(d.get(Ac)or 0)>=2 and(f:=N8(d.get(A0)))is not None:b.append(f'{CK}{f:+.1f}{F2}{My(Mt(Mx(d.get(BR)or 0)*100))}%，{My(d[Ac])} 家）')
 if e.get(A0)is not None and e.get(AG,0)>=2:b.append(f'{e[AG]}{Je}{_5(e[A0])}')
 elif a is not None:b.append(f'{Bt}{a:+.1f}%')
 return f'{Ay}{Fo.join(b)}'if b else _7['wq']
def _v(j,m):p,a,q,i,t,u=j[In],j[A5],j[B6],j[Av],j[AA],m[Ad];x=_7['fk'].format(_5(p[A0]),MX.join(r[B5]for r in p[B5]),_z(Mu({r[BS]for r in p[B5]})))if p[A0]is not None and p.get(B5)else _7['f16'].format(_5(p[A0]))if p[A0]is not None else _7['w17'];A=_7['fl'].format(a[AG],_5(a[A0]),_J(a[BT]),_J(a[DW]),j[Al])if a[A0]is not None and a[AG]>=2 else _7['fm'].format(a[AG]);k,w,v,e=j.get(K7)or{},j.get(Fg),j.get(Gv,j.get(Dk)),j.get(DE);y=_7['fn'].format(q[AG],_5(q[A0]),_J(q[BT]),_J(q[DW]),j[Al])if q[A0]is not None and q[AG]>=2 else _alt_bottleneck(j,p,q,k,w,v);c=(_7['f18'].format(Iz if k.get(C8)else MM,Ix.join(k[An]),k[Ac],k[BS],_5(k[A0]))if k.get(BS)else _7['f19'].format(k[Ac],_5(k[A0])))if k.get(A0)is not None else'';b=j[Az];g=_7['fp'].format(_5(i[A0]),'高'if b>0 else'低',abs(b))if b is not None else _alt_supply(j,q);z,d,h=t.get(B7)or _7['w1a'],Ix.join(dict.fromkeys(FAMILY_ZH.get(f,_0)for f in t[Ah]))or MN,Ix.join(dict.fromkeys(FAMILY_ZH.get(f,_0)for f in t[BU]))or MN;s=(_7['f1p'].format(w)+(_7['f1u'].format(v*100)if v is not None else'')+(_7['w1q']if j.get(CF)else'')if w is not None else'')+(_7['f1b'].format(e)if e is not None else'');n=j.get(Dz);o=_7['fr'].format(n[Ac],_5(n[A0]))if _2(n,dict)and n.get(A0)is not None else'';return{D7:f'{x}；{A}；{y}'+(f'；{c}'if c else'')+(f'；{o}'if o else'')+(f'；{s.lstrip(Fo)}'if s else'')+'。',JE:_7['fi'].format(PHASE_ZH.get(t[AA],t[AA]),d,h,z),Fd:[A]+([c]if c else[])+([o]if o else[]),Ha:g,Cy:y,Dg:x+(f'；{s.lstrip(Fo)}'if s else''),Du:(f'{KA}{Ix.join(j[Ex])}'if j.get(Ex)else _7['f1l'].format(Ix.join(j[Cv])))+f' {j[DV]} 家'+(_7['f1d'].format(j[BE])if j[BE]is not None and j[DV]>5 else''),De:[l[Bw]for l in j[De]if l[Bw]]or[_7['w1e']],Gd:[_7['fs'].format(u[E3]),_7['ft'].format(u[BP]),_7['fu'].format(u[Aq]),_7['wv'],_7['ww']],Dq:z,H1:([f'{J2}{j[CI]}']if j.get(CI)else[])+([f'{KV}{g}']if b is not None and b>=u[Aq]else[])+([f'{Hd if j.get(CF)else Hf}：{s.lstrip(Fo)}']if j.get(CF)or(e or 0)>5 else[])+([f'{KU}{x}']if(p[A0]or 0)<0 else[])or[_7['w1f']]}
def to_macro_card(d,g,e):f,a,(y,q)=_v(d,e),d[A5],d[Al].split(LH);b={Lb:a[A0],Kr:MO,Ct:d[Al],D6:MA,HX:e[At][AM][HX],Jp:d[GL],L7:G0,Iu:e[At][AM][Ap].format(concept=e[Ax][A5][0],period=f'CY{y}Q{q}'),KO:f"{FY}{a[AG]} SIC {'/'.join(d[Cv])}{M3}{a[BT]:.0f} -> {a[DW]:.0f} USD"}if a[A0]is not None and a[AG]>=e[Ad][Ai]else None;c={k:d[k]for k in Aj if k in d and d.get(IE)};return{La:g,A2:d[A2],DA:f'{d[Df]} ({d[Ef]})',D7:f[D7],JF:f[JE],MD:b,J5:f[Fd],Ei:f[Cy],Dg:f[Dg],H4:f[Du],Et:f[De],HP:{Mm:_7['fx'].format(f[Dq]),Mq:_7['wy'],ML:Ag},Ip:Fo.join(f[H1]),Hu:d[AN],JW:d[AN],Kc:{Ho:d[Cr],HE:100 if Mw(d[AA][Ah])>1 else 50,HF:G7},AA:d[AA][AA],**{k:d[k]for k in AX if d.get(k)is not None},**c}
def to_deep_analysis(e,d):f,(y,q),c=_v(e,d),e[Al].split(LH),d[At][AM][Ap];b=[{DZ:f'{Md}{r[B5]}',Iu:d[At][Ak][GM].format(series=r[B5]),Ct:r[BS],JG:f'{r[BT]} -> {r[Jw]} ({r[A0]:+.2f}% YoY)'}for r in e[In][B5]]+[{DZ:f'{Jk}{d[Ax][a][0]}',Iu:c.format(concept=d[Ax][a][0],period=f"CY{y}Q{q}{''if a==A5 else'I'}"),Ct:e[Al],JG:f'{e[a][AG]}{Jd}'}for a in BB];return{A2:e[A2],DA:f'{e[Df]} ({e[Ef]})',Fd:Fo.join(f[Fd]),Ha:f[Ha],Cy:f[Cy],Dg:f[Dg],MS:_7['fz'].format(g[Ac],g[A0],My(Mt(g[BR]*100)))if _2(g:=e.get(CJ),dict)and g.get(Ac,0)>=2 else _7['w10'],KI:f[Du],JU:f[De],HP:{Mm:f'{KB}{f[Dq]}',Mq:_7['w12'],ML:Ag},H1:f[H1],Gd:f[Gd],Hx:b}
_G=lambda b,d,c:N7((a:=_8(b.get(d)or{},c))and NC(a.get(A7))is not None);_N=lambda a:_B(lambda:N6((b:=__import__('bottleneck_top20_v3')).pending_targets(b.load_actions(today=NF(Mv(a)[:10])or _P()))),N6(),(N2,Ms,N1,N0))
def rank_companies(rows,frames,config,today,tickers,quarter_end,ne=None):
 A,B=frames,config;C=A[Fb]if Fb in A else(cp.safe_read_json(ROOT/Br)or{}).get(Fb)or{};c,E,V,m=B[CT],B[Ad],B[At][AM][Ap],{};l=lambda I,H:_G(A,I,H);pt=_N(today)
 for n in rows:
  if n[AA][AA]not in ADMITTED_PHASES or n[AN]<My(E[Cg]):continue
  v=[s for s in n[Eg]if s[B9]in(_X,_Y)];Y=V.format(concept=B[Ax][A5][0],period=f"CY{n[Al].replace(LH,'Q')}")
  for f in n.get(Cf,[]):
   p,e,g=A[Ar].get(f),A[Bx].get(f),tickers.get(f)
   if not(p and e and(0<e[A7]<math.inf)and g and math.inf>p[A7]>=c[Fy])or Mv(g).upper()in pt:continue
   w=Mt((p[A7]/e[A7]-1.0)*100.0,2);q=lambda k:(av,bv)if(a:=_8(A.get(f'{k}_now')or{},f))and(b:=_8(A.get(f'{k}_prior')or{},f))and(av:=N8(a.get(A7)))is not None and(bv:=N8(b.get(A7)))is not None else(None,None);S,J=q(B6);i=Mt((S/J-1.0)*100.0,2)if S is not None and J is not None and(J>0)else None;F,G=q(DU);T=F is not None and cp.is_synthetic_full_gm(F,p[A7],l(Bb,f))or G is not None and cp.is_synthetic_full_gm(G,e[A7],l(BK,f));u=Mt((F/p[A7]-G/e[A7])*100.0,2)if F is not None and G is not None and(not T)else None;Q,R=q(BI);N=Mt((Q/p[A7]-R/e[A7])*100.0,2)if Q is not None and R is not None else None;K,L=q(Bi);sf=_8(A.get(BH),f);z=Mt(_split_adj_ratio(K,L,split_factor=sf)*100.0,2)if K is not None and L is not None and(K>0)and(L>0)else None;P,y=q(Av);O=(P/y-1.0)*100.0 if P is not None and y is not None and(y>0)else None;t=Mt(O-w,2)if O is not None else None;M=[dict(s,signal_id=f'{g}:{s[AD]}')for s in v]
   for W,Z,U,X,d,an in(i is not None,'RPO',_V,i,_R(i,E[DQ],E[BP]),D5),(u is not None,M7,_x,u,_R(u,1.0,-1.0),D5),(z is not None and z>0,_W,_W,z,None,D5),(g in C,'ATM',_U,C.get(g),None,D5),(t is not None and t>=E[Aq],Ky,_Z,t,None,H2):
    if W:M.append({AD:f'{g}:{Z}',B9:U,AK:quarter_end,AV:X,**({AO:d}if d is not None else{}),AF:an,A1:Y})
   D=assess_phase(M,today,scope=Db);am=_9(w,c[DH],c[Ch])+_9(i,c[DD],c[Cb])+_9(u,c[D2],c[D3])+_9(N,c[D2],c[D3])-min(max(z or 0,0)*c[CC],c[D0])-min(max(t or 0,0),c[C2]);o={Bs:g,AY:f'{f:010d}',Bw:p.get(Bw,''),A2:n[A2],DA:n[Df],J8:n[AA][AA],Al:n[Al],A5:p[A7],Io:w,KR:i,GH:u,FF:N,ID:z,Az:t,AA:D[AA],Ja:D[JJ],Bd:D[Bd],B7:D[B7],AI:D[AI],AN:My(Mt(min(max(am,0),100)))}
   if f not in m or(-o[AN],o[AI])<(-m[f][AN],m[f][AI]):m[f]=o
 x=Mu((r for r in m.values()if r[AA]in c[Ie]and r[AN]>=c[Gx]),key=lambda r:(r[AA]not in c[IB],-r[AN],r[Bs]));h,j=[],{}
 for o in x:
  if j.get(o[A2],0)<My(c[IN]):
   j[o[A2]]=j.get(o[A2],0)+1;o[La]=Mw(h)+1;h.append(o)
   if Mw(h)==My(c[K5]):break
 if ne is not None:ne.update({r[Bs]:r[AA]for r in m.values()if r[AA]in GR})
 return h
def phase_knowledge_withheld(h):
 if not h:return None
 a,c={},False
 for f in h:
  d=f.get(A2)if _2(f,Mapping)else None;i=(f.get(AA)or{}).get(Bf)if _2(f,Mapping)and _2(f.get(AA),Mapping)else None
  if not _2(d,Mv)or not d or d!=d.strip()or not _2(i,Mz)or any(not _2(x,Mv)or not x.strip()for x in i):c=True
  else:a.setdefault(d,N6()).update(i)
 g,e=sum(N7(b)for b in a.values()),sum(Mw(b)for b in a.values())
 if g>9007199254740991 or e>9007199254740991:return None
 return(None if c else{DC:0,Eg:0})if e==0 else{DC:g,Eg:e}
_6=lambda a,frac=0.2:(lambda s:(lambda n,k:sum([s[k]]*k+s[k:n-k]+[s[n-1-k]]*k if k>0 and 2*k<n else s)/n)(Mw(s),My(frac*Mw(s))))(Mu(a));_8=lambda a,b:a.get(b)or a.get(Mv(b))or a.get(f'{b:010d}')if _2(a,Mapping)else None
def _D(b,c,a):d,e=_8(a.get(B3),b),_8(a.get(BQ),b);return c.get(HO)is True or Mv(c.get(AA)or'').upper()==Bo or c.get(LX)is False or N7(d and e and(e.get(A7)or 0)>0 and(d.get(A7)or 0)>0 and _split_adj_ratio(d[A7],e[A7],split_factor=_8(a.get(BH),b))>=0.2)
def _n(b):
 d={}
 for k,v in(b or{}).items():
  if _2(v,(Mz,N5,N6,N3)):
   c=Mv(k).strip().zfill(4)if Mv(k).strip().isdigit()else''
   if NA(EF,c):
    for m in v:d.setdefault(c,N6()).add(My(m[AY]if _2(m,Mapping)else m))
  else:
   e=Mv((v.get(Cv)if _2(v,Mapping)else v)or'').strip();c=e.zfill(4)if e.isdigit()else''
   if NA(EF,c):d.setdefault(c,N6()).add(My(k))
 return{s:Mu(a)for s,a in d.items()}
def _s(a,b):
 d={};c=[(Mv(s).strip().zfill(4),p)for s,g in a.items()for p in g or()]if _2(a,Mapping)else[(Mv(p.get(Cv)or p.get(Mo)or'').strip().zfill(4),p)for p in a or()if _2(p,Mapping)]
 for f,p in c:
  e=p if _2(p,Mapping)else{A9:Mv(p)}
  if NA(EF,f)and not(e.get(HO)is True or Mv(e.get(AA)or'').upper()==Bo or(h:=N8(e.get(CV)))is not None and h<b):d.setdefault(f,[]).append(e)
 return d
def _o(e,c,d):b=c.get(Ak)or c.get(Im)or d.get(Ak)or{};a=b.get(e)if _2(b,Mapping)else None;return Mt(Mx(a),2)if _2(a,(My,Mx))and not _2(a,N7)else N8(a.get(A0))if _2(a,Mapping)else f[A0]if _2(a,(Mz,N5))and a and(f:=yoy_latest(a))else None
def _is_broad_sic(b,c):
 s=Mv(b).zfill(4)
 if s in{Mv(x).zfill(4)for x in c.get(HB)or()}:return True
 try:n=My(s)
 except Ms:return False
 return any(Mw(a)==2 and My(a[0])<=n<=My(a[1])for a in c.get(FP)or())
config_sha256=lambda a:NH(NE(a,sort_keys=True,ensure_ascii=False,separators=(',',':')).encode()+Path(__file__).read_bytes())
def discover_emerging_clusters(a,B,global_peers=None,prior_state=None,config=None,today=None,tickers=None):
 b=prior_state;D=config or load_config();A=D.get(DS)or{DF:25000000,Dp:8,BA:6,Ba:150000000,D4:8,GJ:0.625,Ee:0.5,J9:10,Km:2.2,Fh:5};z,ax,bb,ba=a.get(Ar)or{},a.get(Bx)or{},a.get(E4),a.get(DX)
 if not(z and ax and B and bb and ba):return[]
 ay,i,M,U,ck=Mx(A[DF]),Mx(A[J9]),Mx(A[Km]),Mx(A.get(Lx,1.6)),N3(Mv(x).upper()for x in D.get(CR)or());an,bw,a3={Mv(s).zfill(4)for cu in D.get(AR)or()for s in cu.get(Cv)or()},_n(B),_s(global_peers,ay);ah,aa,N,u={},{},[],[];af=lambda mn,mp,F:(rv/pv-1.0,rv,pv,Mv(rn.get(Bw)or''))if(rn:=_8(mn,F))and(rp:=_8(mp,F))and(rv:=N8(rn.get(A7)))is not None and(rv>=ay)and(pv:=NC(rp.get(A7)))is not None and not _D(F,rn,a)else None
 for l,H in bw.items():
  if 6000<=My(l)<=6799 or 9900<=My(l)<=9999:continue
  qm,C=[],[]
  for b6 in H:
   J=af(bb,ba,b6)
   if E:=af(z,ax,b6):qm.append({AY:b6,Bw:E[3],Bl:E[1],Dh:E[2],HZ:E[1]-E[2],E_:E[0],Fl:J[0]if J else None});N.append(E[0])
   if J:C.append(J[0]);u.append(J[0])
  if qm:ah[l]=qm
  if C:aa[l]=C
 if not N or not u:return[]
 S,W=NB(N),NB(u);b2,bt=max(1.4826*NB(abs(y-S)for y in N),0.05),max(1.4826*NB(abs(y-W)for y in u),0.05);ab={Mv(k):v for k,v in b.items()}if _2(b,Mapping)else{Mv(k):{}for k in b}if _2(b,(Mz,N5,N6,N3))else{};bz=[Mv(r.get(CU))for r in z.values()if _2(r,Mapping)and NF(r.get(CU))];o=N9(max(bz))if bz else _month_end(today or _P());bi,bh=o.isoformat(),f'{o.year} Q{(o.month-1)//3+1}';P,cv,Z,ch=D[Ad],D[E8],D[At],[];by=Z[AM][Ap]
 for l,d in Mu(ah.items()):
  if l in an or _is_broad_sic(l,A):continue
  e,L=Mw(d),a3.get(l,[]);am,bd=e>=My(A[Dp]),My(A[BA])<=e<My(A[Dp])and NB(m[Bl]for m in d)>=Mx(A[Ba])and e+Mw(L)>=My(A[D4])
  if not(am or bd):continue
  mw={m[AY]:0.5 if Mv(_8(tickers,m[AY])or'').upper()in ck else 1.0 for m in d};co=Mw(N6(mw.values()))>1;w=mw.get if co else lambda c:1.0;bq=sum(1 for m in d if m[E_]>0 and m[Fl]is not None and m[E_]>m[Fl])/e;b3=[w(m[AY])*max(0.0,m[HZ])for m in d];bg=sum(b3);C=aa.get(l,[])
  if bq<Mx(A[GJ])or bg<=0 or(be:=max(b3)/bg)>min(Mx(A[Ee]),0.5)or Mw(C)<min(e,My(A[BA])):continue
  Q=[(m[AY],gn[A7]/m[Bl]-gp[A7]/m[Dh])for m in d if(gn:=_8(a.get(II),m[AY]))and(gp:=_8(a.get(HT),m[AY]))and None not in(N8(gn.get(A7)),N8(gp.get(A7)))and not any(cp.is_synthetic_full_gm(x[A7],r,_G(a,k,m[AY]))for x,r,k in((gn,m[Bl],Bb),(gp,m[Dh],BK)))];O,bo=(sum(w(c)for c,g in Q if g>0)/sum(w(c)for c,_ in Q),_6([g for _,g in Q],0.2))if Mw(Q)>=min(e,My(A[BA]))else(None,None)
  if O is not None and(O<Mx(A.get(JC,0.5))or bo<=0):continue
  ys,kk=Mu(m[E_]for m in d),My(0.2*e);Y=sum(w(m[AY])*min(max(m[E_],ys[kk]),ys[-1-kk])for m in d)/sum(w(m[AY])for m in d)if co else _6([m[E_]for m in d],0.2);ce=_6(C,0.2);bx,b4=e/(e+i)*Y+i/(e+i)*S,Mw(C)/(Mw(C)+i)*ce+i/(Mw(C)+i)*W;I,K,b7=(bx-S)/(b2/math.sqrt(e)),(b4-W)/(bt/math.sqrt(Mw(C))),f'{L3}{l}';R=ab.get(b7,ab.get(l));bk=My(R.get(Bj,0))if _2(R,Mapping)else 0
  if not(I>=M and K>=M or R is not None and(bk<1 and I>=U and(K>=U)or I>=M and K>=U)):continue
  a0,H,j=0 if I>=M else 1,[m[AY]for m in d],[BJ];t=_h(H,a.get(GE)or{},a.get(FC)or{});a1=sum(1 for c in H if(bn:=_8(a.get(GE),c))and(bp:=_8(a.get(FC),c))and(bp.get(A7,0)>0)and bn[A7]/bp[A7]-1.0>=0.15);G=_o(l,a,D);n=[y for p in L if(y:=N8(p.get(A_)if p.get(A_)is not None else p[A0]/100.0 if p.get(A0)is not None else None))is not None];ac=sum(1 for y in n if y>=0.2);j.extend(f for aA,f in((a1>=3 and t[AG]>=My(P[Ai]),E7),(G is not None and G>=Mx(P[Cu]),Ak),(ac>=3,BD))if aA);az=_h(H,a.get(FE)or{},a.get(EG)or{});aj=[(b5[A7]/bm[A7]-1.0-m[E_])*100.0 for m in d if(b5:=_8(a.get(FE),m[AY]))and(bm:=_8(a.get(EG),m[AY]))and bm.get(A7,0)>0];T=Mt(NB(aj),2)if Mw(aj)>=3 else None;q=Af if Mw({IT if f.startswith(IT)else f for f in j})>=2 and(T is None or T<10.0)else DM;a9,V=sum(m[Bl]for m in d),sum(m[Dh]for m in d);ag=Mt((a9/V-1.0)*100,2)if V>0 else Mt(Y*100,2);X,h=t[A0]if t[AG]>=My(P[Ai])else None,Mt(NB(n)*100,2)if Mw(n)>=3 else None;cf=Mu(d,key=lambda m:m[Bl],reverse=True)[:5];bl=f"CY{bh.replace(LH,'Q')}";cg=[{AD:f'{b7}:{cs}',B9:ci,AK:bi,AO:Ka,AV:cq,AF:cw,A1:cr}for cj,cs,ci,cq,cw,cr in((True,Lm,_Y,ag,BJ,by.format(concept=D[Ax][A5][0],period=bl)),(G is not None and G>=Mx(P[Cu]),_X,_X,G,Ak,Z[Ak][Ap]),(a1>=3 and X is not None,_V,_V,X,BJ,by.format(concept=D[Ax][B6][0],period=f'{bl}I')),(ac>=3 and h is not None,Jj,_Y,h,BD,Z[AJ][Eu][0]))if cj];a2,ak,a6=Mt(Y*100,2),None if O is None else Mt(O,4),None if bo is None else Mt(bo*100,2);ct=_f(cid=b7,name_zh=f'{(A.get(K3)or{}).get(l,He)}（SIC {l}）',name_en=f'{EN}{l})',sics=[l],ppi_series=[],member_count=e,q_lbl=bh,q_end=bi,pyoy=G,prows=[],rev_obj={AG:e,DW:a9,BT:V,A0:ag,**({AL:Mt((sum(w(m[AY])*m[Bl]for m in d)/sum(w(m[AY])*m[Dh]for m in d)-1.0)*100,2)}if co else{})},bl_obj={**{k:t[k]for k in C0},A0:X},inv_obj={**{k:az[k]for k in C0},A0:az[A0]},gap=T,leaders=[{AY:m[AY],Bw:m[Bw],A5:m[Bl]}for m in cf],tw_obj={An:[],Ac:Mw(L),A0:h,BS:None},signals=cg,phase={AA:q,AI:2 if q==Af else 4,Ah:Mu(j),BU:[],B7:(o+timedelta(days=135)).isoformat(),Bf:[]},win_yoy=a2,gm_b=ak,gm_med=a6,fml=cv,fifth_yoy=h);ch.append({**ct,Cf:H,IE:True,Id:Kz if am else I4,Ej:Mt(I,4),K9:Mt(K,4),JL:Mt(bx*100,2),Lq:Mt(bq,4),Dk:ak,Kq:Mt(be,4),Hr:Mu(j),Hs:Mw(L),Bj:a0})
 return Mu(ch,key=lambda r:(r[AA][AA]!=Af,-r[Ej],-r[AN],r[Cv][0]))[:My(A[Fh])]
def _d(root,l):
 g={};e=cp.safe_read_json(Path(root)/Cd/Cz/I9)or{}
 if not _2(e,Mapping):return g
 a={Mv(m[A9]).upper():{A9:Mv(m[A9]).upper(),Cv:f,AA:m.get(AA),HO:Mv(m.get(AA)or'').upper()==Bo,A_:N8(m.get(E_)),CV:N8(m.get(CV))}for k in CZ for m in e.get(k)or()if _2(m,Mapping)and m.get(A9)and'.'in Mv(m[A9]).upper()and NA(EF,f:=Mv(m.get(Cv)or'').strip().zfill(4))}
 if a:
  import global_universe as n
  if(c:=n.open_runtime_store(Path(root)))is not None:
   try:
    for d,j in n.pit_series(c,l.isoformat(),Mz(a)).items():
     b=n._feature(j)
     if a[d][A_]is None and b.get(A_)is not None:a[d][A_]=b[A_]
     if a[d][CV]is None and(i:=NC(b.get(KP)))is not None and(o:=n.spot_fx_usd(c,b.get(LW),l.isoformat())[0])is not None:a[d][CV]=i/4.0*o
   except M_:pass
   finally:n.close_safely(c)
 for h in a.values():g.setdefault(h[Cv],[]).append(h)
 return g
_e=lambda b:(lambda a:{Mv(r[A2]):{Bj:My(r.get(Bj)or 0),Ej:N8(r.get(Ej))}for r in(a.get(Dj)if _2(a,Mapping)else())or()if _2(r,Mapping)and r.get(A2)})(cp.safe_read_json(b)or{})
def build_rotation(config,*,fetch_sec,post_bls,today,member_cache=MEMBER_CACHE_DIR,fetch_twse=None,tickers=None,bls_cache=BLS_CACHE,sic_map=None,global_peers=None,prior_state=None,runtime_root=None):
 A,C,D,E,F,G=config,today,runtime_root,fetch_sec,tickers,fetch_twse;a,p,f,h,U=[],{},[],[],{};j=_B(lambda:twse_monthly_revenue(G,A,a))if G is not None else None;i=(A.get(DS)or{}).get(KS)or{};T=bls_series(Mz(dict.fromkeys([*(s for m in A[AR]for s in m[Im]),*(s for v in i.values()for s in(v if _2(v,(Mz,N5))else[v])if _2(s,Mv))])),post_bls,A,start_year=C.year-2,end_year=C.year,receipts=a,cache=bls_cache,today=C);d={s:My(c)for c,s in(F or{}).items()};l={c:s for s,c in d.items()};H={d[t]:t for m in A[AR]for t in m.get(C8,())if t in d};y,q=latest_quarter(E,A,C,a,p,H,D);e,b,qe=A[Ax],{},_month_end(date(y,q*3,1)).isoformat();Q,N=(y-1,4)if q==1 else(y,q-1);z=E,A,a,p;J=[A5,B6,Av,*(k for k in AE if k in e)];I=lambda k:(k,_frames(e[k],*(f"CY{v}Q{q}{'I'if k in B0 else''}"for v in(y,y-1)),*z,K2 if k==Bi else Ic))
 with ThreadPoolExecutor(max_workers=min(6,max(1,Mw(J))))as fx:
  for k,(fn,fp)in fx.map(I,J):b[f'{k}_now'],b[f'{k}_prior']=fn,fp
 b[E4],b[DX]=_frames(e[A5],f'CY{Q}Q{N}',f'CY{Q-1}Q{N}',*z);B=_fill_pure(b,H,(('',[k for k in Ae if k in e],y,q),(MQ,(A5,),Q,N)),C,D);V={};b[BH]=load_split_factors(ROOT,C,b.get(B3),b.get(BQ),l,V);B[BH]={k:v for k,v in load_split_factors(ROOT,C,B.get(B3),B.get(BQ),l,V).items()if not(B.get(B3)or{}).get(k,{}).get(Mp)};b[Ak]={Mv(Y).zfill(4):Mt(sum(X)/Mw(X),2)for Y,M in i.items()if(X:=[st[A0]for ap in(M if _2(M,(Mz,N5))else[M])if(st:=yoy_latest(T.get(ap,[])))])};R,K,O=_load_serenity_macro_context(D,C,A,F)
 for L in A[AR]:
  g={d[t]:{AY:d[t],Bs:t}for t in L.get(C8,())if t in d};P=[m[Bs]for m in g.values()]
  if Mw(P)<My(A[Ad][Ai]):
   g,P={},[]
   for s in L[Cv]:
    if _B(lambda:g.update({My(m[AY]):{Bs:l.get(My(m[AY])),**m}for m in sic_members(s,E,A,today=C,cache_dir=member_cache,receipts=a)})or True)is None:f.append(s)
  h.append({**assess_industry(L,ppi=T,members=Mz(g.values()),frames=B,quarter=(y,q),config=A,today=C,taiwan=j,peer_yoy=R,top20_set=K,supply_capex=O.get(L[A2])),Cf:Mu(g),Ex:P})
 if(u:=sic_map)is None:w=cp.safe_read_json(ROOT/Cd/Cz/Fj)or{};S=(w.get(JH)or w).get(M0)if _2(w,dict)else{};u={My(k):Mv(r[Mo])for k,r in(S.items()if _2(S,dict)else())if _2(r,dict)and r.get(Mo)}
 n=discover_emerging_clusters(b,u or{},global_peers=global_peers,prior_state=prior_state,config=A,today=C,tickers=l);h.extend(n);h.sort(key=lambda r:(r[AA][AI],-r[AN],-r.get(B_,0.0),r[A2]));o=Mu([r for r in h if r[AA][AA]in ADMITTED_PHASES and r[A5][A0]is not None and r[AN]>=My(A[Ad][Cg])],key=lambda r:(-r[AN],-r.get(B_,0.0),r[AA][AI],r[A2]));Z,an=[{**to_macro_card(r,W,A),Jb:W}for W,r in enumerate(o,1)],{r[A2]:to_deep_analysis(r,A)for r in o};x=rank_companies(h,B,A,C,F,qe,U)if CT in A and F is not None else[]
 for r in h:r.pop(Cf,None)
 return{Bm:1,HW:A[HW],FD:config_sha256(A),Js:utc_now(),AK:C.isoformat(),CT:x,HC:U,Al:f'{y} Q{q}',BC:LN,H0:False,ME:_7['wc'],AR:h,Dj:n,E1:Z,JX:an,Lc:a,It:Mu(N6(f)),Be:[GC]if j is None else[]if j[An]else[HL],**({Fi:kw}if(kw:=phase_knowledge_withheld(h))is not None else{})}
atomic_write=lambda b,a:cp.atomic_write_bytes(b,NE(a,ensure_ascii=False,indent=2).encode(),fsync_dir=False)
def load_rotation(path=OUTPUT_PATH,*,max_age_days=None,today=None):c=max_age_days;a=_B(lambda:(b:=ND(Path(path).read_text(C4)),N9(b[AK])),None,(N2,Ms,N1,N0));return None if a is None or a[0].get(Bm)!=1 or(today or _P())-a[1]>timedelta(days=c if c is not None else My(load_config()[Ad][Gg]))else a[0]
TREASURY_CSV_URL=A8
def parse_treasury_yield_curve_csv(i,as_of=None):
 h=as_of;b,h=csv.DictReader(io.StringIO(i.decode(CW))),h or _P();_A(N3(Dv)<=N6(b.fieldnames or()),H7,Ms);a=None
 for f in b:
  try:c,d=datetime.strptime(Mv(f[Me]).strip(),LI).date(),N5(Mx(f[k])for k in FS)
  except(N0,Ms):continue
  if all(NI(v)and-5<v<30 for v in d)and c<=h and(a is None or c>a[0]):a=c,*d
 _A(a is not None,H6,Ms);c,j,e,g=a;return{Jp:c.isoformat(),ML:j,'y10':e,'y30':g,Hy:Mt((e-j)*100,1),DZ:D8}
def fetch_treasury_yields(as_of=None):
 e=as_of;e=e or _P()
 for a in(e.year,e.year-1)if e.month==1 and e.day<=10 else(e.year,):
  b=TREASURY_CSV_URL.format(year=a)
  try:
   with cp.opener_for(b)(urllib.request.Request(b,headers={Aw:A3,FT:IU}),timeout=60)as c:d=parse_treasury_yield_curve_csv(cp.read_bounded_stream(c,2000000),e)
  except M_:continue
  return d if(e-N9(d[Jp])).days<=10 else None
 return None
FRED_CSV_URL=BY;_c=A4
def parse_fred_csv(c,as_of=None):
 a=as_of;a,b=a or _P(),{}
 for r in csv.reader(io.StringIO(c.decode(CW))):
  if Mw(r)>=2 and(d:=NF(r[0].strip()))and(d<=a)and(v:=N8(r[1].strip(),allow_str=True))is not None:b[d]=v
 return Mu(b.items())
_I=None
def _O(u,i,*,timeout=20,max_bytes=2000000,headers=None):
 b,c,d=max_bytes,headers,timeout;global _I
 try:
  import requests as h,threading as g;from requests.adapters import HTTPAdapter as e
  if _I is None:_I=g.local()
  s=getattr(_I,Mo,None)
  if s is None:s=h.Session();a=e(pool_connections=8,pool_maxsize=8,max_retries=0);s.mount(IJ,a);s.mount(Ly,a);_I.s=s
  with s.get(u,headers={Aw:A3,FT:i,**(c or{})},timeout=d,allow_redirects=False,stream=True)as r:
   if r.status_code>=300:raise urllib.error.HTTPError(u,r.status_code,KZ,None,None)
   f=bytearray()
   for j in r.iter_content(65536):
    f+=j
    if Mw(f)>b:raise Ms(Di)
   return bytes(f)
 except ImportError:
  with cp.opener_for(u)(urllib.request.Request(u,headers={Aw:A3,FT:i,**(c or{})}),timeout=d)as r:return cp.read_bounded_stream(r,b)
_M=lambda u,a,fetch_fn=None:fetch_fn(u)if fetch_fn is not None else _O(u,a)
def synthesize_macro_regime(o):
 if not _2(o,Mapping):return None
 g=lambda k:N8(o.get(k));b,c,h,f,d,e,j,a=(g(k)for k in AU)
 if sum(x is not None for x in(b,c,h,f,d,e))<2:return None
 i=(2 if b is not None and b>=5.0 else 1 if b is not None and b>=4.4 else 0)+(2 if c is not None and c>=0.35 else 1 if c is not None and c>=0.1 else 0)+(2 if d is not None and d>=1.08 else 1 if d is not None and d>=1.02 else 0)+(1 if h is not None and h<=-0.5 else 0)+(1 if f is not None and f>=2.5 else 0)+(1 if a is not None and a<=-4.0 or(a is None and j is not None and j<=-3.0)or(a is None and j is None and(e is not None)and e<5000.0)else 0);l=(1 if b is not None and b<=3.6 else 0)+(1 if c is not None and c<=-0.2 else 0)+(1 if d is not None and d<=0.93 else 0)+(1 if h is not None and h>=0.15 else 0)+(1 if f is not None and f<=2.2 else 0)+(1 if a is not None and a>=1.0 or(a is None and e is not None and e>=5600.0)else 0);return M8 if i>=3 or i-l>=2 else Kx if i<=1 and l-i>=2 else Lj
def fetch_fred_macro(as_of=None,*,config=None,fetch_fn=None):
 a=as_of;a=a or _P();A=(config or _B(load_config)or{}).get(KK)or _c;E=(a-timedelta(760)).isoformat();l=lambda s:(s,_B(lambda:parse_fred_csv(_M(FRED_CSV_URL.format(series=s[LZ])+f'&cosd={E}',IU,fetch_fn),a),[]))
 with ThreadPoolExecutor(min(8,max(1,Mw(A))))as G:q=Mz(G.map(l,A))
 o,b,c={},{},{}
 for s,f in q:
  if not f:continue
  i,e=f[-1];n,e=My(s.get(MB,2)),N8(e)
  if e is None or(a-i).days>My(s.get(Lz,75))or not Mx(s.get('lo',-1000000000.0))<=e<Mx(s.get('hi',1000000000000.0)):continue
  if s.get(Mn)==E_:
   y=next((u for F,K in reversed(f[:-1])if 335<=(i-F).days<=395 and(u:=N8(K))is not None and u>0),None)
   if y is None or(r:=N8((e/y-1.0)*100.0))is None:continue
   o[s[Ii]]=Mt(r,n)
  else:o[s[Ii]]=Mt(e,n)if n else My(Mt(e))
  b[s[Ii]]=i
  if s[Ii]in AT:c[s[Ii]]=f
  if s.get(IC):o[s[IC]]=i.isoformat()
 if(D:=N8(o.get(LC)))and D>0 and(C:=N8(o.get(Iw)))and(C>0)and(LC in b)and(Iw in b)and abs((b[LC]-b[Iw]).days)<=5:o[LD]=Mt(D/C,3)
 if all(k in o for k in AT)and(x:=N8((o[Fe]-o[Kp])/1000.0-o[IP]))is not None:
  o[Ik]=Mt(x,1);j=lambda f,B:next((v for d,v in reversed(f)if d<=B and(B-d).days<=14 and N8(v)is not None),None);p=max(b[Fe],b[Kp],b[IP])
  for g,I in(28,JD),(91,Ij):
   J=p-timedelta(days=g);t,w,z=(j(c[k],J)for k in AT)
   if None not in(t,w,z)and(h:=N8((t-w)/1000.0-z))and(h>0)and(m:=N8((x/h-1.0)*100.0))is not None:o[I]=Mt(m,2)
 if o and(H:=synthesize_macro_regime(o)):o[MG]=H
 return o or None
def _L(b,a,c):
 if _2(a,N7)or not _2(a,My)or a<0 or c is not None and a>=c:return None
 return(N8(b[a])if a<Mw(b)else None)if _2(b,Mz)else N8(b.get(Mv(a)))if _2(b,dict)else None
def parse_eurostat_json(b,as_of=None,*,compute_yoy=None):
 a=compute_yoy
 if _2(b,bytes):b=b.decode(CW)
 if not _2(b,Mv)or not b.strip()or not _2(j:=_B(lambda:ND(b)),dict):return None
 t=None
 if LZ in j or K5 in j:
  c,g=j.get(LZ),j.get(K5)
  if not(_2(c,Mz)and _2(g,Mz)and Mw(c)==Mw(g)==Mw(N6(c))and IV in c):return None
  for r,h in zip(c,g):
   if _2(h,N7)or not _2(h,My)or(h<=0 if r==IV else h!=1):return None
   if r==IV:t=h
 e=j.get(L2);s=((e.get(IV)or{}).get(IA)or{}).get(Ih)if _2(e,dict)else None;w=j.get(AV)
 if not _2(s,dict)or not _2(w,(dict,Mz)):return None
 if a is None:n=((e.get(K8)or{}).get(IA)or{}).get(Ih);a=not(_2(n,dict)and any(Mv(k).upper().startswith(Mh)for k in n))
 o=(as_of or _P()).strftime(FG);f=Mu((p,v)for p,i in s.items()if _2(p,Mv)and p and(p<=o)and(v:=_L(w,i,t))is not None)
 if not f:return None
 d,u=f[-1];m=Mt(u,2)
 if not NI(m):return None
 l={Ct:d,AV:m}
 if a and Mw(d)==7 and(d[4]==MY)and d[:4].isascii()and d[:4].isdigit()and My(d[:4])>1:
  if(x:=next((v for p,v in f if p==f'{My(d[:4])-1:04d}{d[4:]}'and v>0),None))is not None and(q:=N8((u/x-1.0)*100.0))is not None and NI(y:=Mt(q,2)):l[A0]=y
 return l
def fetch_eurostat_macro(as_of=None,*,config=None,fetch_fn=None):
 b=(config or _B(load_config)or{}).get(Ig)or{};o={}
 if not b:return None
 _1=lambda a:(a[0],_B(lambda:parse_eurostat_json(_M(a[1],CA,fetch_fn),as_of,compute_yoy=False if LB in Mv(a[1])else None)))
 with ThreadPoolExecutor(min(4,Mw(b)))as c:
  for k,v in c.map(_1,b.items()):
   if v:o[k]=v
 return o or None
MOEA_URLS=A6
def parse_moea_bulletin(b,kind=Bv,as_of=None):
 if _2(b,(bytes,bytearray)):b=b.decode(C4,HU)
 if not _2(b,Mv)or not b.strip():return None
 c,a=as_of or _P(),re.sub(Mi,' ',html.unescape(re.sub(Lh,' ',b))).strip();j=Fm if kind==Bv else Fn;l,o=NG(f'(\\d{{2,3}})\\s*年\\s*(\\d{{1,2}})\\s*月\\s*{j}統計',a),NG(Ci,a)
 if not(l and o and(h:=NF(o.group(1)))):return None
 t,q=My(l.group(1))+1911,My(l.group(2));e=f'{t:04d}-{q:02d}'
 if not(1<=q<=12 and h<=c and(c-h).days<=95 and e<=c.strftime(FG)):return None
 m=lambda s,v:-Mx(v)if'減'in s else Mx(v)
 if kind==Bv:
  n,d=NG(C5,a),NG(AQ,a)
  if not(n and d)or(i:=NC(Mx(n.group(1).replace(',',''))*0.1))is None or(f:=N8(m(d.group(1),d.group(2))))is None:return None
  return{Ct:e,AB:h.isoformat(),Jo:Mt(i,2),A0:Mt(f,2)}
 p,d=NG(Cl,a),NG(AP,a)
 if not(p and d)or(r:=NC(Mx(p.group(1).replace(',',''))))is None or(f:=N8(m(d.group(1),d.group(2))))is None:return None
 k=NG(B8,a);g=N8(m(k.group(1),k.group(2)))if k else None;return{Ct:e,AB:h.isoformat(),Ih:Mt(r,2),A0:Mt(f,2),**({KN:Mt(g,2)}if g is not None else{})}
def fetch_moea_macro(as_of=None,*,config=None,fetch_fn=None):
 if os.getenv(G4)=='1':return None
 b=as_of or _P();h,o=b.strftime(FG),{};g=fetch_fn or cp.make_https_getter(allowed_hosts=(CX,),headers={Aw:A3,FT:LA},timeout=12.0,max_bytes=2000000)
 for k,u in MOEA_URLS.items():
  try:
   cp.check_https_url(u,allowed_hosts=(CX,));a=g(u)
   if p:=parse_moea_bulletin(a,k,b):o[k]=p;continue
   t=a.decode(C4,HU)if _2(a,(bytes,bytearray))else Mv(a);e=Fm if k==Bv else Fn;c=Mz(dict.fromkeys(m.group(1)for m in re.finditer(f'bull_id=(\\d+)[^>]*>\\s*(\\d{{2,3}})\\s*年\\s*(\\d{{1,2}})\\s*月\\s*{e}統計',t)if f'{My(m.group(2))+1911:04d}-{My(m.group(3)):02d}'<=h))
   for d in c[:3]:
    f=f'{u}{MP}{d}';cp.check_https_url(f,allowed_hosts=(CX,))
    if p:=parse_moea_bulletin(g(f),k,b):o[k]=p;break
  except M_:continue
 return o or None
def main():
 c=argparse.ArgumentParser(description=__doc__);c.add_argument(Kv,action=H3);c.add_argument(Cm,type=Mx);c.add_argument(H_,type=Path,default=OUTPUT_PATH);c.add_argument(Kw,type=Path);c.add_argument(I_);c.add_argument(Lf,choices=(Db,CE),default=Db);a=c.parse_args()
 if a.signals is not None or a.as_of is not None:
  if a.signals is None or a.as_of is None:c.error(Cj)
  try:print(NE(screen(ND(a.signals.read_text(C4)),a.as_of,scope=a.scope),ensure_ascii=False,indent=2));return 0
  except(N2,Ms)as o:print(NE({Ke:Mv(o)}));return 1
 a.refresh or c.error(_7['wh']);k=load_config();d=config_sha256(k)
 if a.if_older_than_hours is not None and a.output.exists()and(m:=(datetime.now(timezone.utc).timestamp()-a.output.stat().st_mtime)/3600)<a.if_older_than_hours and _2(h:=cp.safe_read_json(a.output),dict)and h.get(FD)==d:print(NE({BC:JS,L0:Mt(m,1)}));return 0
 p=_P()
 with ThreadPoolExecutor(4)as w:
  v,s,q,u=w.submit(fetch_treasury_yields,p),w.submit(fetch_fred_macro,p,config=k),w.submit(fetch_eurostat_macro,p,config=k),w.submit(fetch_moea_macro,p,config=k)
  try:
   import revenue_consensus_quarterly as z;B,b,l=cp.sec_identity_headers()[Aw],{},cp.PaceLimiter(max_rps=8.0)
   def e(n):_A(urllib.parse.urlsplit(n).hostname in EL,I6,Ms);return _O(n,CA,timeout=30,max_bytes=20000000,headers={Aw:B})
   f=lambda n:(l.wait(),e(n))[1]
   for t,j in z.ticker_ciks(f,today=p).items():
    if NA(Kb,t)and((i:=b.get(My(j)))is None or(Mw(t),t)<(Mw(i),i)):b[My(j)]=t
   g=build_rotation(k,fetch_sec=f,post_bls=bls_post(),today=p,fetch_twse=twse_get(),tickers=b,global_peers=_d(ROOT,p),prior_state=_e(a.output),runtime_root=a.output.resolve().parents[2]if Mw(a.output.resolve().parents)>=3 else ROOT)
  except M_ as o:print(NE({BC:M5,Ke:type(o).__name__}));return 1
  for x,y in(Is,v),(Kh,s),(J7,q),(Kn,u):
   if A:=_B(y.result):g[x]=A
 atomic_write(a.output,g);print(NE({BC:'OK',Al:g[Al],LV:Mw(g[E1]),Be:g[Be],'top':[{A2:r[A2],AA:r[AA][AA],AN:r[AN]}for r in g[AR][:8]]},ensure_ascii=False));return 0
DEFAULT_UNIVERSE,DEFAULT_TICKERS,DEFAULT_CACHE=ROOT/Cq/FN,ROOT/Cd/Cz/Dt,ROOT/Cd/Cz/Ds;SCHEMA,SEC_FORMS,EVENT_LIMIT_PER_SYMBOL=G_,N3(N5(DJ)),5;SYMBOL,DATE,SEC_ARCHIVES=re.compile(FB),re.compile(Dn),D1;SUPPORTED_ORIGINS={J3:(GQ,Fc),LQ:N5(AZ),LO:N5(BV)};TW_NOTICE_URLS,DART_RSS_URL,BODY_LIMIT=(C1,Bu),D9,12*1024*1024;METADATA_LABELS={J3:_7['wb'],LQ:BF,LO:BF};_a=lambda b,c,a,**extra:{DZ:b,BC:c,HY:a,**extra};_F=lambda a:NF(a)if _2(a,Mv)and DATE.fullmatch(a)else None;_j=lambda p:ND(p.read_text(C4));_3=cp.req;_m=lambda sym,mkt,form,day,url,**extra:{A9:sym,Ao:mkt,Jr:form,AB:day,A1:url,Ce:METADATA_LABELS[mkt],BC:Cp,EI:Ab,**extra}
def _q(b,c):_3(type(a:=b(c))is bytes and a and Mw(a)<=BODY_LIMIT,EY);return a
_w=lambda b,a:_2(b,Mv)and Mw(b)<=500 and cp.try_do(lambda:(u:=urlparse(b)).scheme==Ki and u.hostname in SUPPORTED_ORIGINS.get(a,())and(u.port in HG)and(u.username is None)and(u.password is None)and not u.fragment,False,Ms)
def sec_daily_index_events(j,*,cik_map,cutoff):
 _3(NG(BW,h:=j.decode(CW)),Fu);d,c={},[]
 for i,b in cik_map.items():
  if SYMBOL.fullmatch(i)and type(b)is My and b>0:d.setdefault(b,[]).append(i)
 for l in h.splitlines():
  a=l.split('|')
  if Mw(a)<3 or a[2]not in SEC_FORMS:continue
  _3(Mw(a)==5,Bq);b,_,p,g,f=a;e,m=_F(re.sub(FA,KG,g)),NA(CM,f);_3(b.isdigit()and m and My(b)==My(m[1])and e and e<=cutoff,Bq);c.extend(_m(k,J3,p,e.isoformat(),EQ+f)for k in d.get(My(b),[]))
 return c
def twse_notice_events(i,*,source_url,cutoff):
 h=source_url;_3(h in TW_NOTICE_URLS,FZ);_3(_2(g:=ND(i),Mz),Ib);b,e=[],'.TW'if h==TW_NOTICE_URLS[0]else MZ
 for c in g:
  _3(_2(c,dict),GY);d,a=c.get(_1)or c.get(GW),Mv(c.get(_7['w1z'],''));_3(_2(d,Mv)and NA(LS,d)and NA(M9,a),EA);_3((f:=_F(f'{My(a[:3])+1911:04d}-{a[3:5]}-{a[5:]}'))is not None,GB)
  if f<=cutoff:b.append(_m(d+e,LQ,KF,f.isoformat(),h,source_record_sha256=NH(NE(c,sort_keys=True,ensure_ascii=False))))
 return b
def dart_rss_notices(f,*,cutoff):
 b=ET.fromstring(f);_3(b.tag=='rss'and b.find(Ls)is not None,I1);a=[]
 for c in b.findall(J0):
  _3(NA(BX,e:=c.findtext(Ml,'')),Gm);_3((d:=cp.parse_utc_flex(c.findtext(L_,'')))is not None,Hk)
  if d.date()<=cutoff:a.append({Ao:LO,AB:d.date().isoformat(),A1:e,BC:F3,EI:Ab,HY:_7['w1v']})
 return a
EFTS_ORDER_URL=AH
def efts_order_events(m,*,cik_map,cutoff):
 l,o,e={},[],N6()
 for s,c in cik_map.items():
  if SYMBOL.fullmatch(s)and type(c)is My and c>0:l.setdefault(c,[]).append(s)
 f=ND(m.decode(CW));d=(f.get(Ju)or{}).get(Ju)if _2(f,dict)and _2(f.get(Ju),dict)else None
 if not _2(d,Mz):return o
 for h in d:
  g=h.get(Lp)if _2(h,dict)else None
  if not _2(g,dict):continue
  j,k,a=_F(Mv(g.get(L4)or'')),Mv(g.get(Mk)or''),g.get(Gt)
  if not(j and j<=cutoff and NA(Ga,k)and _2(a,Mz)):continue
  n=Mv(g.get(Jr)or'8-K')
  for b in a:
   i=b if type(b)is My and b>0 else My(b)if _2(b,Mv)and b.isascii()and b.isdigit()and(My(b)>0)else None
   if i is not None and i in l:
    u=f"{SEC_ARCHIVES}{i}/{k.replace(MY,'')}/{k}.txt"
    for s in l[i]:
     if(p:=(s,n,j.isoformat(),u))not in e:e.add(p);o.append(_m(s,J3,n,j.isoformat(),u))
 return o
def refresh_public_discovery(*,cutoff,cik_map,fetch,sec_fetch=None,lookback_days=7):
 h,j,k,l,m=cutoff,lookback_days,sec_fetch,cik_map,fetch;_3(1<=j<=31,FU);c,a,b=[],[],[]
 for i in range(j):
  if(g:=h-timedelta(days=i)).weekday()>=5:continue
  e=f'{Ck}{g.year}/QTR{(g.month-1)//3+1}{Ma}{g:%Y%m%d}.idx'
  try:f=_q(k or m,e);d=sec_daily_index_events(f,cik_map=l,cutoff=h);c.extend(d);a.append(_a(e,Bp,_7['w13'],source_sha256=NH(f),count=Mw(d)))
  except(Ms,N0,N1):a.append(_a(e,J1,_7['w1g']))
  except N2:a.append(_a(e,Bn,_7['w1h']))
 if k is not None:
  try:c.extend(efts_order_events(_q(k,EFTS_ORDER_URL.format(start=(h-timedelta(days=j)).isoformat(),end=h.isoformat())),cik_map=l,cutoff=h))
  except M_:pass
 for e in TW_NOTICE_URLS:
  try:f=_q(m,e);d=twse_notice_events(f,source_url=e,cutoff=h);c.extend(d);a.append(_a(e,Bp,_7['w14'],source_sha256=NH(f),count=Mw(d)))
  except(N2,Ms,N0,N1):a.append(_a(e,Bn,_7['w1i']))
 try:f=_q(m,DART_RSS_URL);b=dart_rss_notices(f,cutoff=h);a.append(_a(DART_RSS_URL,H5,_7['wj'],source_sha256=NH(f),count=Mw(b)))
 except(N2,Ms,N0,N1,ET.ParseError):a.append(_a(DART_RSS_URL,Bn,_7['w15']))
 return{HQ:c,BL:open_discovery([{A9:r[A9],Ao:r[Ao],Dr:r[AB],A1:r[A1]}for r in c],cutoff=h),Hb:b,BG:a,Bk:Lk,CD:DN,KJ:_7['wd']}
def _g(allow_fn,redir_err,url_err,size_err,headers,pace=0.0):
 class NoRedirect(urllib.request.HTTPRedirectHandler):
  def redirect_request(self,*a):raise Ms(redir_err)
 a=urllib.request.build_opener(NoRedirect)
 def fetch(url):
  _3(allow_fn(url),url_err)
  if pace:time.sleep(pace)
  with a.open(urllib.request.Request(url,headers=headers),timeout=35)as b:c=b.read(BODY_LIMIT+1)
  _3(Mw(c)<=BODY_LIMIT,size_err);return c
 return fetch
public_notice_fetcher=lambda:_g(lambda u:u in(*TW_NOTICE_URLS,DART_RSS_URL),ED,FI,El,{Aw:HJ});sec_public_fetcher=lambda:_g(lambda a:(p:=urlparse(a)).scheme==Ki and(p.hostname==Fc and p.path.startswith(JP)and(not p.query)or(p.hostname==GQ and p.path.startswith(I0)and not p.query)or p.hostname==Jq and p.path==Gl)and(not p.username)and(not p.password)and(not p.fragment)and p.port in HG,F5,GU,Fv,cp.sec_identity_headers(),pace=0.15);_t=lambda v:My(v)if type(v)is My or _2(v,Mv)and v.isascii()and v.isdigit()else None;_i=lambda c,*,cutoff:False if not _2(a:=c.get(Jz),dict)or not(b:=_F(a.get(KQ)))else N7(b<=cutoff and b>=(_F(c.get(AB))or cutoff)and(a.get(J4)is True)and a.get(A1)==c.get(A1)and all(_2(a.get(k),Mv)and NA(Jm,a[k])for k in F1))
def sec_submission_events(i,j,*,cutoff):_3(SYMBOL.fullmatch(i),Gn);a,b=j.get(Lw,{}).get(MF,{}),N5(BZ);_3(all(_2(a.get(k),Mz)for k in b),Gp);_3(Mw({Mw(a[k])for k in b})==1,GV);_3((g:=_t(j.get(AY)))is not None and g>0,HK);h=[_m(i,J3,d,c,f"{SEC_ARCHIVES}{g}/{f.replace(MY,'')}/{e}",**{Kl:x}if x else{})for d,c,f,e,x in zip(*(a[k]for k in b),a.get(Kl)or['']*Mw(a[Jr]))if d in SEC_FORMS and(w:=_F(c))and(w<=cutoff)and _2(f,Mv)and NA(Er,f)and _2(e,Mv)and NA(GZ,e)];return Mu(h,key=lambda x:(x[AB],x[A1]),reverse=True)[:EVENT_LIMIT_PER_SYMBOL]
def exchange_notice_events(b,c,f,*,cutoff):_3(b in KW and SYMBOL.fullmatch(c),Go);a=[_m(c,b,IY,d.isoformat(),e.get(A1))for e in f if _2(e,dict)and e.get(A9)==c and(d:=_F(e.get(AB)))and(d<=cutoff)and _w(e.get(A1),b)];return Mu(a,key=lambda x:(x[AB],x[A1]),reverse=True)[:EVENT_LIMIT_PER_SYMBOL]
def refresh_sec_events(*,symbols,cik_map,cutoff,fetch):
 f=symbols;_3(Mw(f)<=100 and Mw(N6(f))==Mw(f),FW);b=[]
 for d in f:
  a=cik_map.get(d)
  if type(a)is My and a>0:_3(type(c:=fetch(f'{D_}{a:010d}.json'))is bytes and Mw(c)<=BODY_LIMIT,Ia);_3(_t((e:=ND(c)).get(AY))==a,FJ);b.extend(sec_submission_events(d,{**e,AY:a},cutoff=cutoff))
 return b
def official_ticker_map(h):
 a,f=(h.get(MC),h.get(Cd))if type(h)is dict else(None,None);_3(_2(a,Mz)and _2(f,Mz)and(Bs in a)and AY in a,GA);t,c,e=a.index(Bs),a.index(AY),{}
 for d in f:
  if _2(d,Mz)and Mw(d)>max(t,c)and _2(b:=d[t],Mv)and SYMBOL.fullmatch(b)and(type(g:=d[c])is My)and g>0:_3(b not in e or e[b]==g,FX);e[b]=g
 return e
registered_us_symbols=lambda a:Mu({r.get(A9)for l in a.get(Jx,[])for r in l.get(L1,[])if _2(r.get(A9),Mv)and'.'not in r[A9]and SYMBOL.fullmatch(r[A9])});curated_company_event=lambda c,*,cutoff:({AB:a.isoformat(),A1:c[A1],Ce:d,BC:I5}if(a:=_F(c.get(AB)))and a<=cutoff and(b:=c.get(Ao))in SUPPORTED_ORIGINS and _w(c.get(A1),b)and _2(d:=c.get(Ce),Mv)and(1<=Mw(d)<=70)and'\n'not in d and(c.get(E5)is True)and(c.get(EI)==Ab)and _i(c,cutoff=cutoff)else None)if _2(c,dict)else None
def open_discovery(b,*,cutoff):a={(r.get(Ao),r.get(A9)):{Ao:r[Ao],A9:r[A9],Dr:d.isoformat(),A1:r[A1],Es:GT}for r in b if _2(r,dict)and r.get(Ao)in SUPPORTED_ORIGINS and _2(r.get(A9),Mv)and SYMBOL.fullmatch(r[A9])and(d:=_F(r.get(Dr)))and(d<=cutoff)and _w(r.get(A1),r[Ao])};return[a[k]for k in Mu(a)]
def admitted_candidate_rows(l,*,cutoff,layer_ids):
 k=cutoff;_3(_2(l,Mz)and Mw(l)<=100,Fp);b,g=[],N6()
 for o in l:
  if not _2(o,dict):continue
  d,f,e,a,h,n=o.get(A9),o.get(IL),o.get(K0),o.get(JK),_F(o.get(GO)),o.get(IF)
  if not(o.get(E5)is True and o.get(Es)==Dx and(o.get(Ao)==J3)and _2(d,Mv)and SYMBOL.fullmatch(d)and(d not in g)and(f in layer_ids)and _2(e,Mv)and(1<=Mw(e)<=160)and _2(a,Mv)and(1<=Mw(a)<=160)and h and(h<=k)and _2(n,Mz)and Mw(n)==2):continue
  c=[]
  for i,p in enumerate(n):
   if not(_2(p,dict)and p.get(E5)is True and(p.get(EI)==Ab)and _i(p,cutoff=k)and p.get(K0)==(M6 if i==0 else Jh)and(q:=_F(p.get(AB)))and(q<=k)and _2(j:=p.get(A1),Mv)and(m:=NA(As,j))and p.get(Kk)==My(m.group(1))and(i!=0 or p.get(A9)==d)):break
   c.append(My(m.group(1)))
  if Mw(c)==2 and c[0]!=c[1]:g.add(d);b.append({A9:d,IL:f,K0:e,JK:a,GO:h.isoformat(),A1:n[0][A1],Fx:n[1][A1],Es:Dx,E5:True,Ao:J3,IF:n})
 r=_N(k);return Mu((x for x in b if x[A9]not in r),key=lambda x:x[A9])
def _C(a):b=lambda r:(r[A9],m[1].replace(MY,'')if(m:=NG(Cx,r[A1]))else r[A1]);c={b(r)for r in a if not r[A1].endswith(LL)};return[r for r in a if not r[A1].endswith(LL)or b(r)not in c]
def build(event_rows,*,cutoff,universe=None,admissions=None,layer_ids=None):
 c=cutoff;a=[]
 for e in event_rows:
  if not(_2(e,dict)and _2(b:=e.get(A9),Mv)and SYMBOL.fullmatch(b)):continue
  if(f:=curated_company_event(e,cutoff=c))is not None:a.append({**{k:e[k]for k in CN},A9:b,**f})
  elif e.get(BC)==Cp and e.get(Ao)in SUPPORTED_ORIGINS and(d:=_F(e.get(AB)))and(d<=c)and _w(e.get(A1),e[Ao])and(e.get(Ce)==METADATA_LABELS[e[Ao]])and(e.get(EI)==Ab):a.append({k:e[k]for k in Aa if k in e})
 a=Mu(_C(a),key=lambda x:(x[A9],x[AB],x[A1]));return{MJ:SCHEMA,JY:c.isoformat(),HQ:a,BG:[],Bk:I8,CD:DN,BL:open_discovery(universe or[],cutoff=c),H8:admitted_candidate_rows(admissions or[],cutoff=c,layer_ids=layer_ids or N6()),Iq:Mg,DG:True}
def PE_main(argv=None):
 v=argparse.ArgumentParser(description=__doc__);o=v.add_mutually_exclusive_group(required=True);o.add_argument(LJ,type=Path);o.add_argument(JO,action=H3)
 for x,y in(KX,{D6:Path}),(Jg,{D6:Path,C7:DEFAULT_TICKERS}),(LK,{D6:Path,C7:DEFAULT_UNIVERSE}),(HH,{D6:Path}),(Hi,{D6:Path,C7:ROOT/Cq/EH}),(Jf,{D6:Path,C7:ROOT/Cq/E6}),(H_,{D6:Path,C7:DEFAULT_CACHE}),(I_,{D6:Mv,C7:cp.utc_now().date().isoformat()}),(Cm,{D6:Mx,C7:0.0}):v.add_argument(x,**y)
 a=v.parse_args(argv);c=_F(a.as_of)
 if c is None:return 2
 try:
  if a.if_older_than_hours>0 and a.output.is_file():
   w=_j(a.output);h=cp.parse_utc_iso(w.get(CG))
   if h and w.get(Bk)==LM and(w.get(CD)==LR)and 0<=(cp.utc_now()-h).total_seconds()<a.if_older_than_hours*3600:print(DO);return 0
  f,d=None,[]
  if a.refresh_sec:
   g,n=official_ticker_map(_j(a.ticker_map)),cp.layers_doc(ROOT,a.layers)if a.layers==DEFAULT_UNIVERSE else _j(a.layers)
   try:b=sec_public_fetcher()
   except(N2,Ms,N4,N0,N1):b=lambda z:(_ for _ in()).throw(Ms(G9))
   try:e=refresh_sec_events(symbols=registered_us_symbols(n),cik_map=g,cutoff=c,fetch=b);d.append(_a(EE,Bp,_7['w1j']))
   except(N2,Ms,N4,N0,N1):e,d=[],d+[_a(EE,Bn,_7['w1w'])]
   f=refresh_public_discovery(cutoff=c,cik_map=g,fetch=public_notice_fetcher(),sec_fetch=b);e.extend(f[HQ])
  else:e=_j(a.events)
  if a.exchange_notices:
   i=_j(a.exchange_notices);_3(_2(i,dict)and not N6(i)-{LQ,LO},B2)
   for u,p in i.items():
    _3(_2(p,dict),B2)
    for t,r in p.items():_3(_2(r,Mz),B2);e.extend(exchange_notice_events(u,t,r,cutoff=c))
  m,q=_j(a.universe)if a.universe else[],_j(a.reviewed_events)if a.reviewed_events.is_file()else[]
  if f is not None:m.extend(f[BL])
  if not(_2(e,Mz)and _2(m,Mz)and _2(q,Mz)):return 2
  s=_j(a.admissions)if a.admissions.is_file()else[];_3(_2(s,Mz),Fq);j=build(e+q,cutoff=c,universe=m,admissions=s,layer_ids={l[LZ]for l in _j(a.layers)[Jx]})
  if f is not None:
   for k in Am:j[k]=f[k]
   j[BG]=d+j[BG]
  _3(f is None or any(s[BC]!=Bn for s in j[BG]),FH);j[CG]=cp.utc_iso();cp.atomic_write_bytes(a.output,NE(j,ensure_ascii=False,allow_nan=False).encode(),fsync_dir=False);print(Fr+j[Bk]);return 0
 except(N2,N0,Ms,N4,ET.ParseError):print(Ek);return 1
if __name__==LT:raise SystemExit(PE_main(sys.argv[2:])if sys.argv[1:2]==[IW]else main())
