_Q=isinstance;_D,_F,_H='PRICE_HISTORY_UNDER_2Y','history_start','TAIEX_ELEC';import functools,json,math,re,sys,time;from collections import Counter;from datetime import date,datetime,timedelta,timezone;from pathlib import Path;_U=str(Path(__file__).resolve().parent);_U in sys.path or sys.path.insert(0,_U);from core_primitives import finite_float,markets_registry,parse_utc_iso,pos_float,sha256_hex as sha;import build_price_shards as yts,card_extras,company_news,core_primitives as cp,publish_sealed_snapshot as pub,v342_cadence as cadence,v345_collect as offslot;_PC=cp.py_cat();_i,MG,MH,MI,MJ,MK,ML,MM,MN,MO,MP,MQ,MR,MS,MT,MU,MV,MW,MX,MY,MZ,Ma,Mb,Mc,Md,Me=lambda s,i=-1:s[len(s)+i],str,sorted,float,round,ValueError,list,len,AttributeError,TypeError,Exception,KeyError,tuple,OSError,bool,int,enumerate,set,frozenset,re.fullmatch,timezone.utc,re.compile,re.search,re.sub,json.loads,json.dumps;_j,_k,_l,_m,_n,_o,_p,_q,_r,_s,_t,_u,_v,_w,_x,_y,_z,A0,A1,A2,A3,A4,A5,A6,A7,A8,A9,AA,AB,AC,AD,AE,AF,AG,AH,AI,AJ,AK,AL,AM,AN,AO,AP,AQ,AR,AS,AT,AU,AV,AW,AX,AY,AZ,Aa,Ab,Ac,Ad,Ae,Af,Ag,Ah,Ai,Aj,Ak,Al,Am,An,Ao,Ap,Aq,Ar,As,At,Au,Av,Aw,Ax,Ay,Az,A_,B0,B1,B2,B3,B4,B5,B6,B7,B8,B9,BA,BB,BC,BD,BE,BF,BG,BH,BI,BJ,BK,BL,BM,BN,BO,BP,BQ,BR,BS,BT,BU,BV,BW,BX,BY,BZ,Ba,Bb,Bc,Bd,Be,Bf,Bg,Bh,Bi,Bj,Bk,Bl,Bm,Bn,Bo,Bp,Bq,Br,Bs,Bt,Bu,Bv,Bw,Bx,By,Bz,B_,C0,C1,C2,C3,C4,C5,C6,C7,C8,C9,CA,CB,CC,CD,CE,CF,CG,CH,CI,CJ,CK,CL,CM,CN,CO,CP,CQ,CR,CS,CT,CU,CV,CW,CX,CY,CZ,Ca,Cb,Cc,Cd,Ce,Cf,Cg,Ch,Ci,Cj,Ck,Cl,Cm,Cn,Co,Cp,Cq,Cr,Cs,Ct,Cu,Cv,Cw,Cx,Cy,Cz,C_,D2,D3,D4,D5,D6,D7,D8,D9,DA,DB,DC,DD,DE,DF,DG,DH,DI,DJ,DK,DL,DM,DN,DO,DP,DQ,DR,DS,DT,DU,DV,DW,DX,DY,DZ,Da,Db,Dc,Dd,De,Df,Dg,Dh,Di,Dj,Dk,Dl,Dm,Dn,Do,Dp,Dq,Dr,Ds,Dt,Du,Dv,Dw,Dx,Dy,Dz,D_,E0,E1,E2,E3,E4,E5,E6,E7,E8,E9,EA,EB,EC,ED,EE,EF,EG,EH,EI,EJ,EK,EL,EM,EN,EO,EP,EQ,ER,ES,ET,EU,EV,EW,EX,EY,EZ,Ea,Eb,Ec,Ed,Ee,Ef,Eg,Eh,Ei,Ej,Ek,El,Em,En,Eo,Ep,Eq,Er,Es,Et,Eu,Ev,Ew,Ex,Ey,Ez,E_,F0,F1,F2,F3,F4,F5,F6,F7,F8,F9,FA,FB,FC,FD,FE,FF,FG,FH,FI,FJ,FK,FL,FM,FN,FO,FP,FQ,FR,FS,FT,FU,FV,FW,FX,FY,FZ,Fa,Fb,Fc,Fd,Fe,Ff,Fg,Fh,Fi,Fj,Fk,Fl,Fm,Fn,Fo,Fp,Fq,Fr,Fs,Ft,Fu,Fv,Fw,Fx,Fy,Fz,F_,G0,G1,G2,G3,G4,G5,G6,G7,G8,G9,GA,GB,GC,GD,GE,GF,GG,GH,GI,GJ,GK,GL,GM,GN,GO,GP,GQ,GR,GS,GT,GU,GV,GW,GX,GY,GZ,Ga,Gb,Gc,Gd,Ge,Gf,Gg,Gh,Gi,Gj,Gk,Gl,Gm,Gn,Go,Gp,Gq,Gr,Gs,Gt,Gu,Gv,Gw,Gx,Gy,Gz,G_,H0,H1,H2,H3,H4,H5,H6,H7,H8,H9,HA,HB,HC,HD,HE,HF,HG,HH,HI,HJ,HK,HL,HM,HN,HO,HP,HQ,HR,HS,HT,HU,HV,HW,HX,HY,HZ,Ha,Hb,Hc,Hd,He,Hf,Hg,Hh,Hi,Hj,Hk,Hl,Hm,Hn,Ho,Hp,Hq,Hr,Hs,Ht,Hu,Hv,Hw,Hx,Hy,Hz,H_,I0,I1,I2,I3,I4,I5,I6,I7,I8,I9,IA,IB,IC,ID,IE,IF,IG,IH,II,IJ,IK,IL,IM,IN,IO,IP,IQ,IR,IS,IT,IU,IV,IW,IX,IY,IZ,Ia,Ib,Ic,Id,Ie,If,Ig,Ih,Ii,Ij,Ik,Il,Im,In,Io,Ip,Iq,Ir,Is,It,Iu,Iv,Iw,Ix,Iy,Iz,I_,J0,J1,J2,J3,J4,J5,J6,J7,J8,J9,JA,JB,JC,JD,JE,JF,JG,JH,JI,JJ,JK,JL,JM,JN,JO,JP,JQ,JR,JS,JT,JU,JV,JW,JX,JY,JZ,Ja,Jb,Jc,Jd,Je,Jf,Jg,Jh,Ji,Jj,Jk,Jl,Jm,Jn,Jo,Jp,Jq,Jr,Js,Jt,Ju,Jv,Jw,Jx,Jy,Jz,J_,K0,K1,K2,K3,K4,K5,K6,K7,K8,K9,KA,KB,KC,KD,KE,KF,KG,KH,KI,KJ,KK,KL,KM,KN,KO,KP,KQ,KR,KS,KT,KU,KV,KW,KX,KY,KZ,Ka,Kb,Kc,Kd,Ke,Kf,Kg,Kh,Ki,Kj,Kk,Kl,Km,Kn,Ko,Kp,Kq,Kr,Ks,Kt,Ku,Kv,Kw,Kx,Ky,Kz,K_,L0,L1,L2,L3,L4,L5,L6,L7,L8,L9,LA,LB,LC,LD,LE,LF,LG,LH,LI,LJ,LK,LL,LM,LN,LO,LP,LQ,LR,LS,LT,LU,LV,LW,LX,LY,LZ,La,Lb,Lc,Ld,Le,Lf,Lg,Lh,Li,Lj,Lk,Ll,Lm,Ln,Lo,Lp,Lq,Lr,Ls,Lt,Lu,Lv,Lw,Lx,Ly,Lz,L_,M0,M1,M2,M3,M4,M5,M6,M7,M8,M9,MA,MB,MC,MD,ME,MF=_PC['mc_ss'];vm_builder,_c=pub,cp.req;_REPO=Path(__file__).resolve().parents[1];SCRATCH=_REPO;OUT=SCRATCH/B1;D0,D1=date.fromisoformat,cp.parse_iso_day;OPTIONS_FILE=SCRATCH/BM;PRICE_CACHE_FILE,MACRO_BODY_MAX_BYTES=SCRATCH/Af,180000;OPTION_BLOB_MAX_BYTES,OPTION_COVERAGE_MAX_BYTES,OPTION_SHARD_KEYS=300000,100000,(BI,FK);TAIFEX_KEY,TAIFEX_MAX_AGE_DAYS,TAIFEX_BLOB_MAX_BYTES,TAIFEX_EXPIRIES,TAIFEX_STRIKES=MR(Bs);jd,_rj,_try=cp.compact_json,cp.rjson,cp.try_do;_FrozenDict,_FrozenList,_g,_f=cp.FrozenDict,cp.FrozenList,cp.freeze_list,cp.freeze_hook;_JC={};_B=cp.load
def _rjc(p):
 q=Path(p);s=q.stat()
 if s.st_size<65536 or s.st_mtime_ns>=time.time_ns()-2000000000:return cp.rjson(q)
 k=MG(q.resolve()),s.st_mtime_ns,s.st_size
 if k not in _JC:
  if MM(_JC)>128:_JC.clear()
  v=Md(cp.read_shared(q).decode(GO),object_hook=_f);_JC[k]=_g(v)if _Q(v,ML)else v
 return _JC[k]
def _pool(root=None):r=Path(root or SCRATCH);return cp.load(r)if cp.load is not _B else _try(lambda:_rjc(p)if(p:=r/_v).is_file()else None)
_G=_rj(_REPO/Bc);_2=_G[KJ];_3=lambda default=None:lambda b:functools.wraps(b)(lambda*a,**kw:_try(lambda:b(*a,**kw),default));_C=lambda a:D0(MG(a[_w])[:10])if a.get(_w)else datetime.now(MZ).date()
def _0(a):
 e,d={},_2[KN]
 for c in a:
  s=MG(c or'').strip().upper()
  if DQ in s:f=DQ+s.rsplit(DQ,1)[1];e.setdefault(d.get(f,f),[]).append(s)
 return[b[i]for i in range(max((MM(v)for v in e.values()),default=0))for b in e.values()if i<MM(b)]
radar_symbols=lambda:_try(lambda:[MG(r[_l]).upper()for r in(_pool()or{}).get(BG)or()if _Q(r,dict)and r.get(_l)],ML,(MS,MK,MQ,MO,MN));global_top20_symbols=lambda:_try(lambda:[MG(r[_l]).upper()for r in(_pool()or{}).get(A0)or()if _Q(r,dict)and r.get(_l)],ML,(MS,MK,MQ,MO,MN))
def option_priority(a,c):
 f={r[_q].upper():i for i,r in MV(a[Bf])};b=_try(lambda:{MG(k).upper():MG(v[DX]).upper()for k,v in _rjc(SCRATCH/_p)[B6].items()},dict,(MS,MK,MQ,MO,MN))
 for d in global_top20_symbols():
  for s in d,b.get(d):
   if s:f.setdefault(s,MM(f))
 return MH(c,key=lambda k:f.get(MG(k).upper(),MM(f)))
@_3(dict)
def option_lazy(c,now):
 d=_rj(OPTIONS_FILE)
 if not pub.fresh_observations(d,now)or not(m:=pub.market_options(d,now)):return{}
 f={k:jd({k:v})[1:-1]for k,v in m.items()};o,h,a=(jd({BW:GQ,_w:d[_w]})[:-1]+',','}',{});u=MH(option_priority(c,f),key=lambda k:all(not _Q(m[k].get(p),dict)or AV in m[k].get(p)for p in Eh))
 for g in OPTION_SHARD_KEYS:
  j,e=0,MM((o+HB+h).encode())-1
  while j<MM(u)and e+MM(f[u[j]].encode())+1<=OPTION_BLOB_MAX_BYTES:e+=MM(f[u[j]].encode())+1;j+=1
  if not j:break
  a[g],u=o+Hr+','.join(f[k]for k in u[:j])+'}'+h,u[j:]
 if BI not in a:return{}
 a.update(pub.lazy_options_coverage_body(a[BI],now,MR(a[k]for k in OPTION_SHARD_KEYS[1:]if k in a),prevalidated=True));w=a.get(Dj);return{}if w is None or MM(w.encode())>OPTION_COVERAGE_MAX_BYTES or any(MM(b.encode())>OPTION_BLOB_MAX_BYTES for b in a.values())else a
@_3(dict)
def hv_blocks(b,c,bars_cache=None,tickers=None):
 a=bars_cache;d=[MG(r[_q]).upper()for r in b[_z]];o=pub.hv_blocks(SCRATCH,c,ML(dict.fromkeys([*d,*(MG(t).upper()for t in tickers or())])),bars_cache=a)
 for s,p in newest_closes([s for s in o if s not in d],a or{},_C(b)).items():o[s].update(p=p[0],c=p[1])
 return o
_R=_m
@_3(dict)
def newest_closes(a,b,d):
 if not a:return{}
 import global_universe as j;c=j.open_runtime_store(SCRATCH)
 if c is None:return{}
 try:
  g={}
  for s in a:
   if s:g.setdefault(MG(s).upper(),[]).append(s)
  o={}
  for u,e,i,h in c.execute(_R,(MG(d),jd(ML(g)))).fetchall():
   for s in g.get(u,()):
    if e and e.replace(LG,'')>MG(_i(b.get(s)or[[0]])[0]).replace(LG,'')and(v:=pos_float(i))and(f:=pub.quote_currency(s,h)):o[s]=[MI(f'{v*f[1]:.6g}'),f[0],e]
  return o
 finally:j.close_safely(c)
@_3()
def price_doc(now,path=None):
 j=path;import public_options_provider_gate as X;F,b=now.astimezone(MZ).date(),Path(j)if j is not None else PRICE_CACHE_FILE if SCRATCH==_REPO else SCRATCH/Af
 if not(X.price_provider_admitted(yts.PROVIDER_ID,SCRATCH if(SCRATCH/BE).is_file()else _REPO,today=F)and b.is_file()):return None
 c=_rj(b)
 if not _Q(c,dict)or not _Q(e:=c.get(AY),dict):return c
 I,p=SCRATCH/Ca,_try(lambda:yts.load(SCRATCH/Cf),dict);B={MG((x.get(_l)if _Q(x,dict)else x)or'').upper()for x in c.get(I1)or()};i=[s for s,r in e.items()if _Q(r,dict)and r.get(AG)==Cd and r.get(Ax)and r.get(EC)is None];f=[s for s in(cp.price_target_symbols(SCRATCH)if j is None else())if s not in e and s.upper()not in B];q=_try(lambda:yts._C(ML(dict.fromkeys([*i,*f])),a=SCRATCH/BL,root=SCRATCH,today=F),dict)if i or f else{};A=SCRATCH/Cs;h=[None]
 def w(D):
  if I.is_dir()and(V:=yts.load_bars(I,D)):return[(yts._b5(r[0]),MI(r[2]if MM(r)>2 and r[2]else r[1]),MI(r[1]))for r in V if _Q(r,ML)and MM(r)>=2 and r[1]>0]
  if not A.is_file():return[]
  import global_universe as R
  if h[0]is None:h[0]=R.open_runtime_store(SCRATCH)or False
  return[(d,MI(r[2]or r[1]),MI(r[1]))for r in R.prices_asof(h[0],D,F.isoformat(),limit=800)if(d:=D1(r[0]))is not None and pos_float(r[1])]if h[0]else[]
 try:
  K=c.get(EU)if _Q(c.get(EU),dict)else{}
  for s in i:
   r,g=e[s],w(s);H,M,_=yts.adjudicate_price_jumps(SCRATCH,s,g,{},r.get(Ax)or(),q.get(s.upper()))if g else(False,[],K0)
   if H and g:
    C={k:v for k,v in(r.get(AN)or{}).items()if k!=EC};r={**{k:v for k,v in r.items()if k!=AN},**yts.mask_jump_windows(yts._a(g,h=p.get(s)),M,shares_continuous=True),Ax:M,**({AN:C}if C else{})}
    for O,J in(GI,'QQQ'),(Fx,Lm):L=K.get(J)if _Q(K.get(J),dict)else{};r[O]=MJ(r[Df]-L[Df],6)if r.get(Df)is not None and L.get(Df)is not None else r.get(O)
    e[s]=r
   elif(Q:=D1(r.get(AR)))and(P:=D1(r.get(_F)))and((Q-P).days>=725):C=dict(r.get(AN)or{});C.setdefault(EC,Ds);e[s]={**r,AN:C}
  if f:
   import global_universe as W;G=(c.get(Je)or{}).get(GH)or{}if _Q(c.get(Je),dict)else{};y=_try(lambda:yts.load_adr_map(SCRATCH/_p),dict);U=W.cache_doc(SCRATCH,CJ).get(Am)or{}
   for s in f:
    g=w(s)
    if not g or(F-g[-1][0]).days>7:continue
    T,l=yts.symbol_market_currency(s);l=yts.normalize_quote_currency(l);_,o,_=yts.assess_outliers(g,{});H,o,_=yts.adjudicate_price_jumps(SCRATCH,s,g,{},o,q.get(s.upper()))if o else(False,[],JN);u=yts.mask_jump_windows(yts._a(g,h=p.get(s)),o,shares_continuous=H)if o else yts._a(g,h=p.get(s))
    if u.get(AR)is None or u.get(Ci)is None:continue
    t=G.get(yts.SUBUNIT_CCY.get(l,l));E=(MJ(t[C0]*0.01,10)if l in yts.SUBUNIT_CCY else t[C0])if _Q(t,dict)and pos_float(t.get(C0))else 1.0 if l==Ev else None;z,N=y.get(s),yts._a1([a for _,a,_ in g],252,21);e[s]={_l:s,Bx:T,AF:l,AG:Cd,Ab:JO,He:yts._q,Bj:f'{Ct}{s}',B8:MG(c.get(_w)or cp.utc_iso(now)),Ir:MM(g),HR:0,L6:[],**({Ax:o}if o else{}),**({M0:N}if N is not None else{}),**u,GB:E,JV:[[d.isoformat(),MJ(a,4)]for d,a,_ in g[::-1][:5*156:5][::-1]],It:t.get(He)if _Q(t,dict)else None,F9:MJ(u[Ci]*E,6)if E is not None else None,**yts.compute_market_cap(u[Ci],E,q.get(s.upper()),adr_ratio=z[LW]if z else None,splits=_try(lambda:{yts._b5(d):{I_:n,Hx:m}for d,n,m in U[s.upper()]['sp']},dict),asof=u[AR]),**({Ga:z[KD],Hu:z.get(EF)}if z else{})}
  return c
 finally:
  if h[0]:__import__('global_universe').close_safely(h[0])
without_options=lambda a:{k:v for k,v in a.items()if not k.startswith(Di)}
def worker_lazy_key_ok(a,root=SCRATCH):m=_try(lambda:Mb(CW,(Path(root)/CY).read_text(GO)),None,(MS,UnicodeError));return MT(m and _try(lambda:MY(m.group(1),a),None,re.error))
def _wk(x):x+='W3';d=date(MU(x[:4]),MU(x[4:6]),1);return d+timedelta((2+2*(x[6]=='F')-d.weekday())%7+7*MU(x[7])-7)
def _tx_exp(e,day=date.min):a=MH((x for x in e if MY(CG,x)and _wk(x)>day),key=_wk);w,m=[x for x in a if x[6:]],[x for x in a if not x[6:]];return MH([w[0],m[0]],key=_wk)if w and m else(a or MH(e))[:TAIFEX_EXPIRIES]
def _tx_flow(root,b,t):
 a=root;o,f={},[b if _Q(b,dict)else{}]
 for p in a/Bp,a/Bq,a.parent/Au:
  if p.is_file()and _Q(x:=_try(lambda p=p:_rjc(p)),dict):f.append(x)
 for s in f:
  if HX not in o and(v:=finite_float(s.get(HX)if s.get(HX)is not None else s.get(Gk)))is not None and(0<v<100)and(e:=D1(MG(s.get(Ac)or s.get(HK)or'')))is not None and 0<=(t-e).days<=TAIFEX_MAX_AGE_DAYS:o[HX]=MJ(v,4)
  if HO not in o and _Q(c:=s.get(HO),dict)and(e:=D1(g:=MG(c.get(Kj)or s.get(Ac)or'')))is not None and 0<=(t-e).days<=TAIFEX_MAX_AGE_DAYS:
   d=[finite_float(c.get(k))for k in DB]
   if all(v is not None for v in d):o[HO]={Kj:g,LR:MU(d[0]),Kq:MU(d[1]),LS:MU(d[2])}
 return o
@_3(dict)
def taifex_eod_lazy(root,now):
 q=root
 if not cadence.v346_flag(ES):return{}
 q=Path(q);g=MH((p for p in(q.parent/Ah,q/BY)if p.is_file()),key=lambda p:-p.stat().st_mtime)
 if not worker_lazy_key_ok(TAIFEX_KEY,q):return{}
 t,a,o,w,l=now.date(),None,None,None,None
 for p in g:
  l=_try(p.stat);D=p.with_suffix(Er)
  if l and D.is_file()and _Q(H:=_try(lambda:cp.rjson(D)),dict)and H.get(CN)==[l.st_mtime_ns,l.st_size]and H.get(AR)==MG(t)and(y:=D1(i:=MG(H.get(Kj)or'')))and(t-y).days<=TAIFEX_MAX_AGE_DAYS and _Q(H.get(Kf),dict)and _Q(H.get(Ki),dict):o,w=H,p;break
  a=_try(lambda p=p:_rjc(p));d=[r for r in(a.get(Ch)if _Q(a,dict)else None)or()if _Q(r,dict)and MG(r.get(Ac)or'')<=MG(t)and(r.get(GM)==GY)and(r.get(CM)in D9)and finite_float(r.get(FH))is not None];i=max((MG(r.get(Ac)or'')for r in d),default='')
  if(y:=D1(i))and(t-y).days<=TAIFEX_MAX_AGE_DAYS:w=p;break
 else:return{}
 if o is not None:F,K,h,u=o[Kf],o[Ki],o.get('h')or{},o.get(Kr)or{}
 else:
  m={MG(c):k if MG(k).upper().endswith((HC,Fg))else f'{k}.TW'for k,c in{**(_rjc(q/BD).get(Bi)or{}),**(_try(lambda:_rjc(q/BZ).get(Bi),None)or{})}.items()};b={'TXO':IG,'TEO':_H,'TFO':Eu,'TGO':JL,**m};P={c[:2]:y for c,y in m.items()if MM(c)==3 and c[2]=='O'};F,G={},{}
  for r in d:
   z=b.get(M:=MG(r.get(Gv)))or MM(M)==3 and P.get(M[:2])
   if r.get(Ac)==i and z:G.setdefault(z,{}).setdefault(M,[]).append(r)
  K={s:min(x,key=lambda c:(c not in b,c))for s,x in G.items()}
  for s,c in K.items():
   for r in G[s][c]:F.setdefault(s,{}).setdefault(MG(r.get(En)),[]).append(r)
  h=next((r[CI]for r in d if _Q(r.get(CI),dict)),{});u={k:a[k]for k in At if _Q(a,dict)and k in a}
  if w and l and MG(w).startswith(MG(q)):_try(lambda:cp.atomic_write_json(w.with_suffix(Er),{CN:[l.st_mtime_ns,l.st_size],AR:MG(t),Kj:i,Ki:K,Kf:F,'h':dict(h)if _Q(h,dict)else{},Kr:u}))
 import earnings_dates as A;N=_try(lambda:A.fields(q,now),dict);I=_tx_flow(q,u,t);n=lambda v:MU(finite_float(v,allow_str=True)or 0);f=lambda r:[r[FH],r.get(F_),n(r.get(_u)),n(r.get(B9))];j=lambda C,J:[f(r)for r in MH((r for r in[r for r in C if n(r.get(_u))]or C if r[CM]==J),key=lambda r:(-n(r.get(_u)),-n(r.get(B9)),r[FH]))[:TAIFEX_STRIKES]];E=lambda O:jd({BW:FJ,Ac:i,_w:i+IF,Is:IC,KK:GY,Fr:False,CI:{k:h.get(k)for k in AJ},**I,AY:{z:{JX:K[z],**({'ed':[*N[z].values()]}if z in N else{}),Jc:[{'e':L,Kz:[sum(n(r.get(_u))for r in B[L]if r[CM]==s)for s in D9],IL:j(B[L],Ls),M8:j(B[L],'put')}for L in _tx_exp([k for k,v in B.items()if any(n(r.get(_u))for r in v)]or B,max(y,(now.astimezone(MZ)-timedelta(hours=5.5)).date()))]}for z,B in MH(F.items())if z in O}});k=MH(F,key=lambda s:(s not in(IG,_H,Eu,JL),-sum(n(r.get(_u))+n(r.get(B9))for x in F[s].values()for r in x),s))
 while k and MM((e:=E(k)).encode())>TAIFEX_BLOB_MAX_BYTES:k.pop()
 return{TAIFEX_KEY:e}if k else{}
macro_file=lambda:SCRATCH/BF;_4=_G[H1];_CAPEX_UNMEASURED=_2[Fp];_8={1:LD,-1:LE,0:LC}
def macro_serenity(p,l):
 if not(i:=_pool()):return None,l
 A=[r for r in i.get(A0)or()if _Q(r,dict)and r.get(_l)];z=i.get(Cu)if _Q(i.get(Cu),dict)else{};o={MG(k).upper():v for k,v in(z.get(DK)or{}).items()if v in JF};R=[finite_float(r.get(BH))for r in A];g=MH(((sum(1 for r in A if r.get(AE)==a),_4[a])for a in _4),key=lambda t:-t[0]);b=lambda r,*H:any(c in(r.get(KG)or())for c in H);W=lambda Y:sum(1 for r in Y if(finite_float(r.get(Dw))or 0.0)>0);e=[_2['w3'],*([_2['ff'].format(MU(z[IQ]),z.get(Gc)or J9,MM(o),sum(v>0 for v in o.values()),sum(v<0 for v in o.values()))]if z.get(IQ)else[]),_2[Lv].format(sum(1 for x in R if x is not None and x>0),sum(1 for x in R if x is not None and x<0),sum(1 for x in R if not x)),_2['w6']+JE.join(f'{zh} {n}'for n,zh in g[:3]if n),_2['f5'].format(W(A),sum(1 for r in A if(finite_float(r.get(Bh))or 0.0)<0),sum(1 for r in A if MG(r.get(_t)or Co)!=Co or b(r,Es,EP,BA)))]
 if any(finite_float(r.get(k))is not None for r in A for k in BR):e.append(f'{D8}{sum(1 for r in A if(finite_float(r.get(B7))or 0.0)>0)}{Ff}{sum(1 for r in A if(finite_float(r.get(CT))or 0.0)>0 or(finite_float(r.get(AW))or 0.0)>0)}{Hq}{sum(1 for r in A if(finite_float(r.get(Fy))or 0.0)>=0.2)} 檔')
 d={MU(c):r for r in A if _Q(c:=r.get(CK),MU)or MG(c or'').isdigit()};P=[m for m in _try(lambda:_rjc(SCRATCH/Bo).get(LU),None,MP)or()if _Q(m,dict)and m.get(Ab)in FN and MG(m.get(HA)or'9')<=MG(z.get(AR)or'')and cp.link_life(m,MG(z.get(AR)))];f=[m for m in P if m.get(H2)==DK];h=_try(lambda:_rjc(SCRATCH/A1)[AB][Aj],{},MP)or{}if P and o else{};L={MG(r.get(A5)):r for r in _try(lambda:_rjc(SCRATCH/A7).get(Be),None,MP)or()if _Q(r,dict)and r.get(A5)};F={}
 for T,I in(_try(lambda:_rjc(SCRATCH/_p)[B6],dict,MP)or{}).items():
  if _Q(I,dict)and I.get(DX):M,K=MG(T).upper(),MG(I[DX]).upper();F[M]=K;F[K]=M
 C={J:{MG(m.get(CU)or'').upper()for m in f if MG(m.get(Bd)or'').upper()in(J,F.get(J))}&MW(o)for J in CQ}
 for m in P:
  if MG(m.get(Bd)or'').upper()in(E8,F.get(E8))and(U:=MG(m.get(CU)or'').upper())in E5:C[E8]|=C[U]
 B,l={},dict(l or{})
 for D in p or():
  y=MG(D.get(A5)or'');j=[MU(x[CK])for x in D.get(ED)or()if _Q(x,dict)and MG(x.get(CK)or'').isdigit()];q=[d[c]for c in j if c in d]
  if q:B[y]=_2['fa'].format(Hn.join(MG(r[_l])for r in q[:4]),W(q),sum(1 for r in q if(finite_float(r.get(BH))or 0.0)>0))[:90]
  Q=L.get(y)or{};w={MG((h.get(f'{c:010d}')or{}).get('t')or(d.get(c)or{}).get(_l)or'').upper()for c in j}|{MG(t).upper()for t in Q.get(EK)or()}|{MG(s).upper()for s in Q.get(HN)or()}|{f'{MG(tc).upper()}{Z}'for tc in Q.get(Ij)or()for Z in Gp};w|={F[s]for s in ML(w)if s in F};w-={''};E=MH({MG(m.get(CU)or'').upper()for m in f if MG(m.get(Bd)or'').upper()in w}&MW(o));V=MH({u for J,X in C.items()if X and any(MG(m.get(Bd)or'').upper()in w and MG(m.get(CU)or'').upper()in(J,F.get(J))for m in P)for u in X}-MW(E));O=l.get(y)
  if(E or V)and _Q(O,dict):
   N=f'{Az if E else AK}{Hn.join(u+Gr+_8[o[u]]for u in(E or V)[:4])}';G=MG(O.get(DK)or'')
   if G==_CAPEX_UNMEASURED:l[y]={**O,DK:N+_2['wk']}
   elif G and(not G.startswith((_2['wt'],_2['wu']))):l[y]={**O,DK:f'{N}；{G}'}
 return{GP:1,LT:[x[:90]for x in e if x],**({Iv:B}if B else{})},l
@_3()
def macro_body(m):
 import industry_rotation as J;d,i=pub.macro_builder,parse_utc_iso(m);f=offslot.load_fresh_cache(SCRATCH,Gh,i);b=f is not None and _Q(f.get(AB),dict)
 if b and macro_file().is_file()and(n:=SCRATCH/A7).is_file():
  e,h=J.config_sha256(J.load_config(n)),cp.safe_read_json(macro_file())
  if f[AB].get(DF)!=e and _Q(h,dict)and h.get(DF)==e:b=False
 j,u,A=d.load_rotation_candidates(doc=f[AB])if b else d.load_rotation_candidates(macro_file())
 if A is None:return None
 g,(x,y)={k:v for k,v in A.items()if k!=G9},d.evaluate_candidates(j);o,u=_try(lambda:macro_serenity(g.get(Be)or[],u),(None,u));z=update(SCRATCH/CL,[{Gg:c[A5],Cw:c[DH]}for c in x[:5]],g.get(Be)or[],(i+timedelta(hours=8)).strftime(JH),{c[A5]for c in x});F=g.get(GN);F={'ty':{Kj:MG(F.get(HK)or'')[:10],**dict(zip(MR(DP),q))}}if _Q(F,dict)and None not in(q:=[finite_float(F.get(k))for k in Bk])else{};G=g.get(IU);H=MR(_n);l={}
 if _Q(G,dict):
  for C in H:
   if C not in G:continue
   D=G[C]
   if C==FC:
    if D in CP:l[C]=D
   elif C.endswith(LN):
    if _Q(D,MG)and _ymd(D[:10]):l[C]=D[:10]
   elif finite_float(D)is not None:l[C]=D
  if l and FC not in G and(P:=J.synthesize_macro_regime(l)):l[FC]=P
 N={'fr':l}if l else{};I=g.get(Gd);B={k:I[k]for k in D2 if _Q(I.get(k),dict)}if _Q(I,dict)else{};M={'eu':B}if B else{};L,s=g.get(Ib),{}
 if _Q(L,dict):
  for K in Ba:
   if _Q(E:=L.get(K),dict)and _Q(E.get(Dc),MG)and _ymd(MG(E.get(Bz)or'')[:10])and finite_float(E.get(KP))is not None:s[K]={r:E[r]for r in AI if r in E and(r in DO or finite_float(E[r])is not None)}
 O={M5:s}if s else{};k=[c for c in x[:27]if c[A5]in u];p=lambda k,t,*a:(print(t,*(f'#{c[Fw]} {c[DH]}'for c in a),file=sys.stderr),cadence.append_run_log(SCRATCH,MA,f'MACRO_{k}:{MM(a)}',a[0][A5]))
 if x[27:]:p(Io,_2['w7'],*x[27:])
 while MM((w:=jd({**d.build_macro_overview_output(x,y,deep_analyses=u,rotation=g,generated_at=m,rotation_history=z),**({Fz:o}if o else{}),**F,**N,**M,**O})).encode())>MACRO_BODY_MAX_BYTES:
  if k:c=k.pop();del u[c[A5]];p(GZ,_2['wb'],c)
  elif x[5:]:*x,c=x[:27];p(GZ,_2['wg'],c)
  else:return
 return w
@_3(lambda:(None,{}))
def _nonsec_payload(now):a=offslot.load_fresh_cache(SCRATCH,Ag,now,max_age_hours=336.0);p=a[AB]if a else{};return{MG(s).upper():v for s,v in(p.get(AY)or{}).items()}if a else None,{MG(s).upper():v for s,v in(p.get(MB)or{}).items()}
_L=MR(_j)
@_3(lambda:(None,{},{}))
def _nonsec_subset(now,w,*,ignore_age=False,conn=None):
 m=conn;import global_universe as n;o=offslot.load_fresh_cache(SCRATCH,Ag,now,max_age_hours=336.0,ignore_age=ignore_age,merge_shards=False)
 if not o:return None,{},{}
 p,g=o[AB],{s for x in w if(s:=MG(x or'').strip().upper())};z={MG(s).upper():v for s,v in(p.get(MB)or{}).items()};a={MG(k).upper():MG(v)[:10]for k,v in(p.get(IT)or{}).items()};q={u:a[u]for u in g if u in a}
 if not g:return{},z,{}
 d=p.get(KL)is True;e=g&MW(a)if d and a else g
 if not e:return{},z,q
 l,f,i=now.date().isoformat(),{},False
 if d:
  c=m if m is not None else n.open_runtime_store(SCRATCH);i=m is None and c is not None
  if c is not None:
   try:f={u:v for u,v in n.pit_series(c,l,MH(e)).items()if _Q(v,dict)and v}
   finally:
    if i:n.close_safely(c)
 y={MG(s).upper()for s in p.get(IO)or()};t=p.get(Hd)if _Q(p.get(Hd),dict)else{};h={u for u in e if u not in f or t and n.market_code_of(u)in t and(any(k not in f[u]for k in _L)or u in y or q.get(u,'')and q[u]>max((MG(r.get(CR)or'')[:10]for C in f[u].values()for r in C or()if _Q(r,dict)),default=''))}
 if h:
  B=n.merge_nonsec_shards(offslot.cache_path(SCRATCH,Ag),p,only_markets={n.market_code_of(s)for s in h})if d else p
  for s,v in(B.get(AY)or{}).items():
   if _Q(v,dict)and(u:=MG(s).upper())in h:
    if u in f:
     A=n._pit_lag_filter(v,l,q.get(u))
     if _Q(A,dict):
      j=dict(f[u])
      for k,b in A.items():
       if _Q(b,ML):D={MG(x.get(CR)or'')[:10]for x in j.get(k)or()if _Q(x,dict)};j[k]=MH([*(j.get(k)or()),*(r for r in b if _Q(r,dict)and MG(r.get(CR)or'')[:10]not in D)],key=lambda r:MG(r.get(CR)or''))
      f[u]=j
    else:f[u]=v
 return f,z,q
fundamentals_cache=lambda now:_nonsec_payload(now)[0]
@_3(dict)
def ladder_blocks(a,now,prices=None,fund=None,index=None,tw=None,load=None,bars_cache=None):
 if not cadence.v346_flag(FS):return{}
 import revenue_consensus_quarterly as b;return b.build_all(b.build_inputs(a,SCRATCH,now,prices,fund if fund is not None else fundamentals_cache(now),index=index,tw=tw,load=load,bars_cache=bars_cache),now.date())[Kd]
@_3()
def u4_blocks(b,now,a,prices=None,index=None,fund=None,tw=None,load=None):
 c=fund;import revenue_consensus_quarterly as d
 if c is None and tw is None:c,tw=_nonsec_payload(now)
 return pub.build(b[_z],index if index is not None else d.facts_index(SCRATCH,now),a,c or{},tw or{},now.date(),load,pub.adr_parents(SCRATCH),((prices or{}).get(Je)or{}).get(GH))or None
@_3()
def metric_blocks(b,now,a,index=None,fund=None,load=None):
 c=now
 if not cadence.v346_flag(FT):return None
 import revenue_consensus_quarterly as d;return d.build([MG(r[_q])for r in b[_z]],index if index is not None else d.facts_index(SCRATCH,c),a if vm_builder.quote_map(a,[],c)is not None else None,c.date(),load=load,fund=fund if fund is not None else fundamentals_cache(c),root=SCRATCH)or None
@_3()
def nonus_lookup(a):
 f=_try(lambda:_rjc(SCRATCH/_x),exc=(MS,MK))
 def c():
  g=_pool();e=[*(s for r in(g or{}).get(A0)or()if _Q(r,dict)and DQ in(s:=MG(r.get(_l)or'').upper())),*(s for s in radar_symbols()if DQ in s),*_try(lambda:[MG(k).upper()for k in _rjc(SCRATCH/_p)[B6]],ML,(MS,MK,MQ,MO,MN))]
  if g is None:return e,False
  i=[MG(m[_l]).upper()for m in g.get(C2)or()if _Q(m,dict)and DQ in MG(m.get(_l)or'')];h=[s for s in MH(cp.evicted(SCRATCH,_C(a)))if DQ in s];j=MW(e)|MW(i)|MW(h);return[*e,*i,*h,*_0(s for s in cp.global_symbols(SCRATCH)if s not in j)],True
 d,b=_try(c,([],False));return build([MG(r[_q])for r in a[_z]],f,_rjc(SCRATCH/AS),extra_symbols=d or None,numeric_aliases=b)
@_3(dict)
def evicted_rows(a):
 b={MG(x[_q]).upper()for x in a[_z]};d={}
 for s,r in cp.evicted(SCRATCH,D0(MG(a[_w])[:10])).items():
  if s in b:continue
  e=r.get(Dy)or r.get(L3);d[s]={Lu:r[IR],'rk':r.get(Iw),GP:r.get(IX),Ic:MG(r.get(Cw)or'')[:40],**({'rsn':(FP if e==HD else MG(e))[:40]}if e else{}),**{c:MG(v)[:f]for c,g,f in(MR(DA),MR(E6),MR(E7))if(v:=r.get(g))},**{c:MJ(h,4)for c,g in((As,As),('sy',Bh),(Lz,_o))if(h:=cp.finite_float(r.get(g)))is not None and-100<h<10000}}
 return d
_SR_SIG_ZH,_SR_FQ_ZH,_SR_DENY_PAT=_G[J6],_G[Jv],_2['w0'];_sr_usd=lambda v:f'${v/1000000000.0:.1f}B'if v>=999500000.0 else f'${v/1000000.0:.0f}M'if v>=999500.0 else f'${v/1000.0:.0f}K'if v>=999.5 else f'${v:.0f}';_sr_cr=lambda m:JE.join([*(f'{a} {_sr_usd(v)}'for a,k in((LB,Dw),(LF,Gw),('SBC',Cz))if(v:=finite_float(m.get(k)))is not None and v>=0),*((f"股數 {JI if(b:=MJ(c*100,1))==0 else f'{b:+.1f}%'}",)if(c:=finite_float(m.get(Bh)))is not None else())])or None
def _sr_vg(m,mc=None):
 f,a,mc,g=finite_float(m.get(BU)),finite_float(m.get(Cz)),pos_float(mc if mc is not None else m.get(AM)),finite_float(m.get(_o));e=finite_float(m.get(AW));d=e is not None or a is not None;e=e if e is not None else None if f is None else f-abs(a)if a is not None else f;k=finite_float(e/mc*100)if e is not None and mc else None;h=J8 if d else'FCF';b=JE.join([*([f"{h} {LG if e<-0.5 else''}{_sr_usd(abs(e))}"]if e is not None else()),*([f"{Im}{JI if(n:=MJ(k,1))==0 else f'{n:+.1f}%'}"]if k is not None and abs(k)<10000.0 else()),*([f'毛利 {g*100:.1f}%']if g is not None and 0<g<1 else())])
 for p in*([f'ROIC {0 if MJ(j*100)==0 else MJ(j*100)}%']if(j:=finite_float(m.get(Fy)))is not None and-5<j<50 else()),*([f'{JC if i<-0.5 else JB} {_sr_usd(abs(i))}']if(i:=finite_float(m.get(B7)))is not None and abs(i)<100000000000000.0 else()),*([f'{KV}{l:.1f}x']if(l:=pos_float(m.get(Fq)))is not None and l<500 else()):
  c=f'{b}｜{p}'if b else p
  if MM(c)<=64:b=c
 return b or None
@_3()
def serenity_blocks(b,nonsec=None,mcaps=None,*,extra_syms=(),now=None,load=None,conn=None,index=None):
 y,B,J=nonsec,mcaps,conn
 if not(ad:=_pool()):return None
 A=now or parse_utc_iso(MG(b.get(_w)or''))or datetime.now(MZ);j,q,C=Ma(C1),Ma(_SR_DENY_PAT),{}
 def l(h):
  if not _Q(h,MG):return None
  s=Mc(K3,Gr,j.sub('',Mc(HG,Gr,h))).strip(C7);return None if not s or j.search(s)or q.search(s)else s[:64].rstrip(C7)or None
 R=ML((ad.get(C2)or())[:30]);ag={MG(m.get(_l)or'').upper()for m in R if _Q(m,dict)}
 for m in[*R,*(r for r in ad.get(A0)or()if _Q(r,dict)and MG(r.get(_l)or'').upper()not in ag)]:
  if not _Q(m,dict)or not m.get(_l):continue
  a,au,E=MG(m[_l]).upper(),m.get(_y)or{},MG(m.get(AE)or'')[:40];th,N=MG(au.get(AC)or'')[:24],MG(m.get(_t)or au.get(_t)or Co)[:32]
  if not(E and th):continue
  op=[_SR_SIG_ZH.get(x,MG(x))[:40]for x in(au.get(FX)or())[:4]if x];rf=[_SR_SIG_ZH.get(x,MG(x))[:40]for x in(au.get(Ec)or())[:4]if x];fl=[(f"{x.get(HK,'')} {x.get(Hg,'')}".strip()if _Q(x,dict)else MG(x))[:80]for x in(au.get(IS)or())[:2]if x];al=[MG(x)for x in au.get(Ec)or()if MG(x)in _SR_FQ_ZH];cf=finite_float(m.get(BH));C[a]={Ka:E,L8:th,Kk:N,**({Jk:op}if op else{}),**({L4:rf}if rf else{}),**({'fl':fl}if fl else{}),**{k:cv for k,h in(('ue',Hn.join(op[:3])),(Lx,Dm if{DT,Cl}<=MW(al)else Hn.join(_SR_FQ_ZH[x]for x in al[:2])),(Kh,_sr_cr(m)),(L9,_sr_vg(m,(B or{}).get(a))),('lc',cf and(D7 if cf>0 else Ck)),(Jq,next(iter(fl),None)))if(cv:=l(h))}}
 import bottleneck_top20_v3 as bt,global_universe as o,serenity_archetypes as sa;z={}
 for m in[*R,*(ad.get(A0)or())]:
  if _Q(m,dict)and m.get(_l):z.setdefault(MG(m[_l]).upper(),m)
 aH={MG(r.get(_q)or'').upper():r for r in b.get(_z)or()if _Q(r,dict)and r.get(_q)};aI=b.get(_r)if _Q(b.get(_r),dict)else{};aE=SCRATCH/A1;aD=((_try(lambda:_rjc(aE))or{}).get(AB)or{}).get(Aj)if aE.is_file()else None;ab={MG(v['t']).upper():(MU(k),v)for k,v in(aD.items()if _Q(aD,dict)else())if _Q(v,dict)and v.get('t')and MG(k).isdigit()};F={MG(r.get(_l)or'').upper():r for k in AZ for r in ad.get(k)or()if _Q(r,dict)and r.get(_l)}
 if aE.is_file():
  for r in[*(b.get(Bf)or()),*(u0 for u0 in b.get(_z)or()if _Q(u0,dict)and u0.get(GL)==AU)]:
   a=MG((r or{}).get(_q)or'').upper()
   if not a or a in C:continue
   d=F.get(a)or{};ci,aF=ab.get(a,(d.get(CK),None));ak=MG(d.get(J5)or(aF or{}).get(Jr)or'');g=finite_float(d.get(_o)if d.get(_o)is not None else(aF or{}).get(Lz));E=MG(d.get(AE)or sa.classify_archetype(a,ak,MG(r.get(Ai)or''),{_o:g})[AE])[:40];th,N=MG(d.get(AC)or(AQ if E==A2 else B3))[:24],MG(d.get(_t)or Co)[:32];z[a]={**d,_l:a,**({CK:ci}if _Q(ci,MU)and ci>0 else{}),IJ:JK,Al:MG(r.get(Al)or'')[:10],A4:MG(r.get(A4)or(aF or{}).get(HY)or'')[:10],_t:N,BV:Ap if not MG(r.get(Ai)or'').startswith(Ju)else Aa,C3:{AT:KZ,BN:r.get(BN),**({_o:g}if g is not None else{})}};C[a]={Ka:E,L8:th,Kk:N,**{k:cv for k,h in((Kh,_sr_cr(d)if d else None),(L9,_sr_vg({**d,**({_o:g}if g is not None else{})},(B or{}).get(a))))if(cv:=l(h))}}
 c={MG(it[0]).upper():(MG(t.get(Lo)or A2),MG(t.get(EF)or''))for t in _G.get(Hh)or()for it in t.get(ED)or()if _Q(it,ML)and it}
 for aa in extra_syms or():
  a=MG(aa or'').strip().upper()
  if not a or DQ not in a or a in C:continue
  d,ba=F.get(a)or{},c.get(a);g=finite_float(d.get(_o));E=MG(d.get(AE)or ba and ba[0]or sa.classify_archetype(a,MG(d.get(J5)or''),MG(d.get(B5)or ba and ba[1]or''),{_o:g})[AE])[:40];th,N=MG((d.get(_y)or{}).get(AC)or d.get(AC)or(AQ if E==A2 else B3))[:24],MG(d.get(_t)or Co)[:32];af=Cp if a.endswith((HC,Fg))else Bm;z[a]={**d,_l:a,Bx:MG(d.get(Bx)or yts.symbol_market_currency(a)[0]),IJ:JK,_t:N,AT:af,BV:Ap if a in c else Aa,C3:{AT:af,**({_o:g}if g is not None else{})}};C[a]={Ka:E,L8:th,Kk:N,**{k:cv for k,h in((Kh,_sr_cr(d)if d else None),(L9,_sr_vg(d,(B or{}).get(a))if d else None))if(cv:=l(h))}}
 H=(p[Gi]if _Q(p.get(Gi),dict)else p)if _Q(I:=offslot.load_fresh_cache(SCRATCH,H9,A),dict)and _Q(p:=I.get(AB),dict)else{};f=max((x for x in(MG(ad.get(AR)or'')[:10],MG(b.get(_w)or'')[:10])if D1(x)),default='');G=D1(f);nu=[s for s in C if DQ in s];X=J is None and MT(nu);i=J if J is not None else o.open_runtime_store(SCRATCH)if nu else None
 try:
  ps=o.pit_series(i,f,nu)if i is not None and nu else{}
  if y is not None:u,e=y[0]or{},y[1]or{}
  elif(ai:=[s for s in nu if not ps.get(s)]):u,_,e=_nonsec_subset(A,ai,ignore_age=True,conn=i);u=u or{}
  else:u,e={},{}
  for a,M in C.items():
   K=dict(z.get(a,{}));K.pop(Iy,None);K.pop(I7,None);K.setdefault(BV,Ap if a in c or K.get(IY)and not MG(K.get(IY)).startswith(Ju)else Aa)
   if f:K[LO]=f
   if not((K.get(C3)if _Q(K.get(C3),dict)else{}).get(Ih)is True or K.get(Ih)is True):
    if _Q(rq:=aI.get(a),dict)and rq.get(An):K.setdefault(An,MG(rq[An])[:10])
    if _Q(ru:=aH.get(a),dict):
     if ru.get(A4):K.setdefault(A4,MG(ru[A4])[:10])
     if ru.get(Al):K.setdefault(Al,MG(ru[Al])[:10])
    if a in ab and _Q(aG:=ab[a][1],dict)and aG.get(HY):K.setdefault(An,MG(aG[HY])[:10])
    if DQ in a:
     K.setdefault(AT,Cp if a.endswith((HC,Fg))else Bm)
     if not(K.get(An)or K.get(A4)or K.get(Al))and(aM:=o._pit_merge(ps.get(a),u.get(a),f,min(f,es)if(es:=e.get(a))and f else es)):
      if pe:=max((d0 for k0 in A3 for d0,_ in o._pit_rows(o._ccy_guard(aM,f)[0],k0,f)if not f or d0<=f),default=''):K[A4]=pe
   if G is not None and HW not in K and Aq not in K:
    if DQ not in a and _Q(aw:=K.get(CK),MU)and not _Q(aw,MT)and aw>0:
     fp=(index or{}).get(a);ac=_try(lambda:load(fp[1]if _Q(fp,MR)else fp))if load and fp else None
     if not(_Q(ac,dict)and ac.get(DL)):
      U=SCRATCH.parent/LI;L=o.read(U/Go,aw)if(U/Go).is_dir()else None
      if _Q(L,dict)and _Q(L.get(M1),ML)and L[M1]and not K.get(Al):K.setdefault(Al,MG(_i(L[M1])[0])[:10])
      ac=({CK:aw,DL:L[DL]}if _Q(L,dict)and _Q(L.get(DL),dict)else None)or cp.safe_read_json(U/EJ/f'CIK{aw:010d}.json')
     if _Q(ac,dict)and ac.get(DL):
      ao=o.pit_facts_for(ac,f,(*cp.RPO_TAGS,*cp.DR_TAGS,*sum(cp.DR_SPLIT,[])));w=bt._instant_series(ao,cp.RPO_TAGS)[1];av=[r for r in w if(P:=D1(r.get(F2)))is not None and 0<=(G-P).days<=180 and pos_float(r.get(EM))]
      if av:az=av[-1];ap=[r for r in w if(P:=D1(r.get(F2)))is not None and abs((D0(az[F2])-P).days-365)<=45 and pos_float(r.get(EM))];K[HW]={Jh:'RPO',DY:MI(az[EM]),AF:MG(az.get(Hj)or Ev),**({As:MI(az[EM])/MI(ap[-1][EM])-1.0}if ap else{})}
      else:
       n=None
       for Z in*([[t]]for t in cp.DR_TAGS),cp.DR_SPLIT:
        ay,Y,ah=0.0,None,None
        for am in Z:
         O=[r for r in bt._instant_series(ao,am)[1]if(P:=D1(r.get(F2)))is not None and 0<=(G-P).days<=180 and pos_float(r.get(EM))and(ah is None or r.get(F2)==ah)]
         if O and(Y is None or MG(O[-1].get(Hj)or Ev)==Y):ah=ah or MG(O[-1].get(F2)or'');Y=MG(O[-1].get(Hj)or Ev);ay+=MI(O[-1][EM])
        if ay>=1000000.0 and(n is None or(MG(ah or''),ay)>(n[0],n[1])):n=MG(ah or''),ay,Y or Ev
       if n:K[Aq]={DY:n[1],AF:n[2]}
    elif DQ in a and(aA:=o._pit_merge(ps.get(a),u.get(a),f,min(f,es)if(es:=e.get(a))and f else es)):
     Q,V,_=o._ccy_guard(aA,f);D=dict(o._pit_rows(Q,Cc,f)or o._pit_rows(Q,De,f)or o._pit_rows(Q,Cq,f)or o._pit_rows(Q,EA,f))
     if D and(P:=D1(ek:=max(D)))is not None and 0<=(G-P).days<=220:
      W=dict(o._pit_rows(Q,CE,f)or o._pit_rows(Q,CX,f))
      if(aj:=D[ek]+max(0.0,W.get(ek,0.0)))>=1000000.0:K[Aq]={DY:MI(aj),AF:MG(V or K.get(AF)or Ev)}
   M.update(sa.serenity_evidence(K))
   if _Q(ae:=H.get(a),dict)and(T:=[zh for k,zh in((Hy,_2['ww']),(Iq,_2['wx']))if ae.get(k)is True]):M[L4]=ML(dict.fromkeys([*T,*(M.get(L4)or())]))[:4]
 finally:
  if X and i is not None:i.close()
 return C or None
_nf=lambda b:pub.build_zh_names.names_for(b,SCRATCH/_x,SCRATCH/Cb,SCRATCH/CZ);_en=lambda b,l=None:(d:=_nf(b),{k:v for k,v in _try(lambda:vm_builder.english_name_fallback(d,b,_rjc(SCRATCH/_x),pub.build_zh_names.listing_key,l),d).items()if not Mb(Ez,MG(v))})[1]
@_3()
def zh_blocks(w):
 g,r=(w.get(k)or{}for k in Gq);q=[(b,x[1])for b in(r,g)for x in b.get(Bg,())];z,d=_nf([s for _,s in q]),_deny()
 for b,s in q:
  if not Mb(Ez,n:=_clean_ind((z.get(s)or('',))[0],d))and(Mb(Ey,n)or n and s.endswith((KS,KR))):
   m=b.setdefault(Am,{});o=m.get(s,n);m[s]=n
   if o and o!=n:r.setdefault(Am,{}).setdefault(s,o)
 k=[s for s in(w.get(Ke)or{}).get(Ch,())if s not in _BNK_SYMS and not any(s in(b.get(Am)or{})for b in(g,r))];e=_en(k)
 for s in k:
  if s in e:r.setdefault(Am,{})[s]=_clean_ind(Mc(El,'',e[s][0]),d)
@_3(dict)
def view_model_lazy(a,c,ladders=None,extras=None,quotes=None,lookup=None,deep=None,badges=None,metrics=None,split=False,u4=None,serenity=None,deep_extra=None):
 def d():b=[MG(r[_q]).upper()for r in a.get(_z,[])];e=_en(b,lookup);return dict(_try(lambda:vm_builder.english_name_fallback(e,b,None,pub.build_zh_names.listing_key,None,{MG(v[_q]).upper():MG(v[Lb])for v in _rj(offslot.companyfacts_cache_dir(SCRATCH)/Bb).values()}),e,(MS,MK,MQ,MO,MN)))
 return vm_builder.build_view_model_lazy(a,report_body=jd(a),option_lazy=c,zh_names=_try(d,dict),ladders=ladders,extras=extras,quotes=quotes,lookup=lookup,deep=deep,badges=badges,metrics=metrics,split=split,u4=u4,evicted=evicted_rows(a),serenity=serenity,deep_extra=deep_extra)
_d=lambda p,t:cp.atomic_write_bytes(p,t.encode())
def write_run(p,a,l,c,salt='',macro=False):m=l.strftime(Ao);pub.GENERATED_AT=pub.PUBLISHED_DATA_AS_OF=pub.PROMOTED_AT=pub.CLAIMED_AT=m;y=sha(a+salt.encode());j,r,u,q=f'{l:{IA}}-{y[:12]}',y[:32],_2[Jg],macro_body(m)if macro is False else macro;o={**{k:'[]'for k in _2[Hz]},H6:'{}',**{k:jd(u)for k in _2[IP]},CC:m,Dh:jd({**u,Aj:[]}),Dk:jd(p),pub.MACRO_KEY:q if q is not None else jd(u)};assert all(k in o for k in pub.OBJECT_KEYS if k!=BX);o[BX]=jd({Gn:1,C_:r,FF:j,GF:{n:pub._sha(o[pub.PAYLOAD_OBJECT[n]])for n in pub.PAYLOAD_NAMES},IN:m});x={FF:j,C_:r};w,d=pub.build_seal(o,x,c or None);g=pub.pointer_text(x,d);i=f'{LY}{j}:';f={JT+pub._sha(b):b for b in(c or{}).values()};f.update({i+k:o[k]for k in[*pub.OBJECT_KEYS,pub.MACRO_KEY]});f[i+pub.SEAL_KEY]=w;e=SCRATCH/Eo/j;_c(not e.exists(),Dn,RuntimeError);e.mkdir(parents=True);_d(e/HU,jd(f));_d(e/Fv,g);h={BW:DD,FF:j,HT:MM(f),F1:MM(pub.OBJECT_KEYS)+1,FY:sum(1 for k in c or{}if k.startswith(Di)),EN:sum(1 for k in c or{}if k.startswith(Jz)),I5:d,FW:q is not None,Ft:MM(q.encode())if q is not None else 0,H4:sha(a),Ha:0,EH:0,FA:False,Dp:Bt};_d(e/Hf,jd(h)+KQ);return e,MM(f)
def _r2_copy(d,b):
 for s,m in(d or{}).items():
  r=((b or{}).get(AY)or{}).get(s)or{};h=r.get(FU)or(r.get(KC)or{}).get(Fa)or r.get(_F)
  if _Q(m,dict)and m.get(Jn)==_D and _ymd(c:=MG(h or'')[:10])and _ymd(a:=MG(r.get(AR))[:10])and 0<=(e:=(D0(a)-D0(c)).days)<730:m[Jn]=_2['f8'].format(c[:7],max(1,min(23,MJ(e/30.4375))))
 return d
def _ma(a):
 m={}
 for s,r in((a or{}).get(AY)or{}).items():
  c=yts.symbol_market_currency(s)[0];g={DV:FM,LJ:FM,LK:FM,'HK':FM,GU:FM,GV:FM,KU:JA,'UK':JA,KX:JA}.get(c)
  if g and _Q(r,dict)and _ymd(d:=MG(r.get(AR))[:10]):m.setdefault((g,c),[]).append(d)
 o={}
 for(g,_),v in m.items():
  b=Counter(v);d=max(b,key=lambda x:(b[x],x))
  if g not in o or d>o[g]:o[g]=d
 return o
def _ma_txt(b,a):p=[(g,d)for g,d in MH(b.items())if d>a];return p and(''.join(g for g,_ in p)+Gr+p[0][1][5:].replace(LG,LH)if MM({d for _,d in p})==1 else Gr.join(g+Gr+d[5:].replace(LG,LH)for g,d in p))
_flat_fx=cp.flat_fx
def _yahoo_mcap(s,pr,px,nd,fx_f,asof_s,adr_r):
 if not _ymd(asof_s)or not(e:=pub.yahoo_ordinary_shares(nd,asof_s)):return None
 import global_universe as c;a=pos_float(pr.get(F9))if _Q(pr,dict)and pr.get(AG)==Cd else None
 if not a and _Q(pr,dict)and(pr.get(AG)==Cd)and(d:=pos_float(pr.get(Ci))):b=c.fx_usd(pr.get(AF)or yts.symbol_market_currency(s)[1],fx_f);a=d*b if b else None
 if not a and _Q(px,ML)and(MM(px)>=2)and(d:=pos_float(px[0])):b=c.fx_usd(px[1],fx_f);a=d*b if b else None
 return MJ(a*(e/(pos_float((adr_r or{}).get(s))or 1.0)),2)if a else None
def _M(m,f,b,d,c,a,e):
 if f:m[AM]=f
 if f and b and b>0:g=(d+(finite_float(c)or 0.0)-a)*e if d is not None and a is not None else 0.0;m[Km],m[IV]=f-g,b*e
def _bf_fallback(s,mc,fx_r,asof,index,load,fund):
 l=asof;import dynamic_pool as r,global_universe as g,serenity_archetypes as J;b=l.isoformat()if hasattr(l,F6)else MG(l or'')[:10];n=_flat_fx(fx_r);m,h,D={},1.0,None
 if DQ not in s and index and load and _ymd(b)and(p:=index.get(s))and _Q(z:=_try(lambda:load(p[1]if _Q(p,MR)else p)),dict):
  K=MU(p[0])if _Q(p,MR)and MG(p[0]).isdigit()else MU(z.get(CK)or 0);a,j=g.facts_metrics_bundle(z,K,D0(b))
  if _Q(a,dict):
   o=r._v5_pre(z,a,b,j);e=r._v5_extra_metrics(z,a,b,j,o);u=o.get(AF);h=1.0 if u in Ho else g.fx_usd(u,n)
   if h:D=pos_float(a.get(E0))and a[E0]*h;c,i=finite_float(e.get(BU)),finite_float(e.get(Cz));M=pos_float(e.get(Ks))or pos_float(e.get(Da))and e[Da]*4.0;q=cp.resolve_total_debt(e.get(Ee),e.get(Cj),e.get(Cv),e.get(CS),e.get(HL),e.get(Dg),e.get(Cx));m={**a,**e,**({AW:c-abs(i)}if c is not None and i is not None else{}),**({BU:c*h}if c is not None else{})};_M(m,mc,M,finite_float(e.get(JU)),e.get(BO),q,h)
 if(DQ in s or m.get(Fy)is None and m.get(BU)is None)and _Q(N:=(fund or{}).get(s),dict)and _ymd(b):
  Q,B,_=g._ccy_guard(N,b);w=g.fx_usd(B,n)
  if w:
   E=[(d,v)for d,v in g._pit_rows(Q,EG,b)if v>0];A=E[-4:];H=[d for d,_ in A]if MM(A)==4 and g._quarter_gap_ok([d for d,_ in A])else[]
   if H:h,f=w,sum(v for _,v in A);D,I=f*h,E[-8:-4];y=sum(v for _,v in I);_,t,_,L,O,C,c,_,G,_,_,_,k=g._nonsec_ttm_pack(Q,b,H,[],E);i,x=finite_float(k.get(Cz)),J.classify_archetype(s,'','',{_o:t/f if t is not None and f>0 else None})[AE]==DS;q=cp.resolve_total_debt(k.get(Ee),k.get(Cj),k.get(Cv),k.get(CS),k.get(HL),k.get(Dg),k.get(Cx),x);m={**m,Kv:x,KH:f,As:f/y-1.0 if MM(I)==4 and y>0 else m.get(As),_o:t/f if t is not None and f>0 else m.get(_o),Jb:L,Ky:O,K6:C,JU:G,BU:c*h if c is not None else None,AW:c-abs(i)if c is not None and i is not None else None,**k};_M(m,mc,t,G,k.get(BO),q,h)
 F=r._buffett_fields(m,h,D)if m and h else{};return F,{_l:s,**m,**F}if m else{}
_V=MR(_s);_W=MX(MR(A8))
def global_deep(u,R,O,P,sr,E,j,prices=None,mcaps=None,fund=None,index=None,load=None):
 q,G=prices,fund;e,f={},dict(R or{});X=q.get(AY)if _Q(q,dict)and _Q(q.get(AY),dict)else{};ai=((q or{}).get(Je)or{}).get(GH)or{};U=_flat_fx(ai);B=_C(u);C=B.isoformat()if hasattr(B,F6)else MG(B or'')[:10]
 for k,y in(L2,4),(Jf,3):
  b=P.get(k)or{}
  for r in b.get(Bg)or():e[r[1]]={Kx:r[2],As:r[y],Iv:r[7],Id:b.get(Am,{}).get(r[1]),F5:b.get(F5,{}).get(r[1])}
 z,D,ad,nw=_en(O),_deny(),_pool()or{},newest_closes(O,E,B);Y=_try(lambda:_rjc(SCRATCH/_p)[B6],dict)or{};Z={MG(v[DX]).upper():pos_float(v.get(Bw))for v in Y.values()if _Q(v,dict)and v.get(DX)and pos_float(v.get(Bw))};qy={**{t:v.get(As)for t,v in(u.get(_r)or{}).items()if _Q(v,dict)},**{MG(m.get(_l)).upper():m.get(As)for k in Av for m in ad.get(k)or()if _Q(m,dict)and m.get(As)is not None}};l,i,M={},{},{};x=lambda an:{fk:MJ(fv,4 if fk in _W else 2)for fk in _V if(fv:=finite_float(an.get(fk)))is not None}
 for k in AP:
  for m in ad.get(k)or():
   if _Q(m,dict)and m.get(_l):
    o=MG(m[_l]).upper();i.setdefault(o,m)
    if bm:=x(m):l.setdefault(o,bm)
 for o in j:
  L=pos_float((mcaps or{}).get(o))or pos_float((X.get(o)or{}).get(AM)if _Q(X.get(o),dict)else None)
  if not L and G and o in G:
   b0=[r for r in E.get(o)or()if _Q(r,ML)and MM(r)>=2];d0=MG(b0[-1][0])if b0 else'';ak=X.get(o)if _Q(X.get(o),dict)else{};am=ak.get(AF);al=nw.get(o)or([MI(f'{v*Q[1]:.6g}'),Q[0],d0[:10]]if b0 and(v:=pos_float(b0[-1][1]))and(Q:=pub.quote_currency(o,am))else None)
   if L:=_try(lambda:_yahoo_mcap(o,ak,al,G.get(o),U,C,Z),None):M[o]=L
  h=l.get(o)or{};N=not h or any(k not in h for k in BQ)or MT(L)and Fq not in h
  if N and(index or G):
   K,F=_try(lambda:_bf_fallback(o,L,U,C,index,load,G),({},{}))
   if K and(ah:=x(K)):l[o]={**ah,**h}
   if F:i[o]={**F,**(i.get(o)or{})}
 import qlib_quant as J;p={MG(m[_l]).upper():m for k in Aw for m in ad.get(k)or()if _Q(m,dict)and m.get(_l)}
 for rk,rv in i.items():
  if rk not in p and _Q(rv,dict):p[rk]={_l:rk,**rv}
 ac=J.cs_serenity_buffett_composite(ML(p.values())or ML(ad.get(A0)or()));ae=MR(AL)
 def A(s,br,dc_hv=None):a,c,m=J.alpha158_snapshot(br)or{},ac.get(s)or{},i.get(s)or{};n=J.forensic_quality_score(m);w=pos_float((mcaps or{}).get(s))or pos_float(M.get(s))or pos_float((X.get(s)or{}).get(AM)if _Q(X.get(s),dict)else None);H,I=finite_float(m.get(B7)),finite_float(m.get(AW));W=pos_float(I)if I is not None else pos_float(m.get(BU));T=w-H if w and H is not None and(w>H)else w if w and H is None else None;V=J.reverse_dcf_implied_growth(T/W)if T and W else None;aj=(pos_float(dc_hv[2])/100.0 if _Q(dc_hv,ML)and MM(dc_hv)>=3 and pos_float(dc_hv[2])else None)or J.hv60_from_bars(br);ag=y>=0.15 and(m.get(Bh)or 0)<0.2 if(y:=finite_float(m.get(As)))is not None else None;aa=ro>=0.15 and((m.get(CT)or 0)>0 or(m.get(B7)or-1)>=0)if(ro:=finite_float(m.get(Fy)))is not None else None;af=c.get(K_,0)>=50.0 if K_ in c else a.get(Ig,0)>0 and a.get(Jn,0)>=0.4 if Ig in a else None;ab=n['f']/n[Ic]>=0.56 if n else None;cm=J.committee_synthesis(ag,aa,af,ab,hv60=aj,veto=MT(m.get(Dy)==GW))or{};mg={**c,**a,**({'ig':V}if V is not None else{}),**({Kr:[n['f'],n[Ic]]}if n else{}),**({Ja:cm[Ja]}if cm.get(Ja)else{}),**({Jq:cm[Jq]}if cm.get(Jq)else{})};return{k:v for k,v in mg.items()if k in ae and v is not None}or None
 for s in O:
  b=[r for r in E.get(s)or()if _Q(r,ML)and MM(r)>=2];d=MG(b[-1][0])if b else'';pr=X.get(s)if _Q(X.get(s),dict)else{};qc=pr.get(AF);px=[MI(f'{v*Q[1]:.6g}'),Q[0],f'{d[:4]}-{d[4:6]}-{d[6:8]}'if d.isdigit()else d[:10]]if b and(v:=pos_float(b[-1][1]))and(Q:=pub.quote_currency(s,qc))else None;px=nw.get(s)or px or([MI(f'{v*Q[1]:.6g}'),Q[0],MG(pr.get(AR))[:10]]if pr.get(AG)==Cd and(v:=pos_float(pr.get(Ci)))and _ymd(MG(pr.get(AR)or'')[:10])and(Q:=pub.quote_currency(s,qc))else None)
  if g:={k:v for k,v in{**({Kx:KY}if DQ not in s else{}),**e.get(s,{}),Id:e.get(s,{}).get(Id)or _clean_ind((z.get(s)or[0])[0],D),'sr':(sr or{}).get(s),'px':px,IK:l.get(s),HZ:A(s,b,((f.get(s)or{}).get(Jk)or{}).get(GP))}.items()if v not in Fe}:f[s]={**f.get(s,{}),**g}
 for s in j:
  if s in l and not(f.get(s)or{}).get(IK):f[s]={**f.get(s,{}),IK:l[s]}
  if not(f.get(s)or{}).get(HZ)and(qv:=A(s,[r for r in E.get(s)or()if _Q(r,ML)and MM(r)>=2],((f.get(s)or{}).get(Jk)or{}).get(GP))):f[s]={**f.get(s,{}),HZ:qv}
  if(v:=finite_float(qy.get(s)))is not None and abs(v)<10000:f[s]={As:MJ(v,4),**f.get(s,{})}
 return f if pub.build_company_deep(u,f,j)else R
def main():
 H=OUT/Ar;a=_rj(H);_c(a[BW]==DW and a.get(J3)is True and(MM(a[Bf])==20)and a.get(Aj)==a[Bf],Et);W,T=datetime.now(MZ).replace(microsecond=0),H.read_bytes();opt_lazy,I=option_lazy(a,W),price_doc(W);K,Q=cadence.v346_flag(Fo),cadence.v346_flag(Fn);N,i=blocks347.rotation(SCRATCH,W)if K else(None,JJ);r5,V,Y=display(SCRATCH)if K else None,blocks347.global_top20(SCRATCH,W)[0]if K else None,bottleneck_search_block(SCRATCH,W,a)if K else None;w={k:v for k,v in((L5,N),('r5',r5),(Jf,V),(L2,discovery_radar_block(SCRATCH,W)if K else None),(Ke,Y),('tr',__import__('track_record').sealed(SCRATCH,W)if K else None),('pst',cp.pool_stale(cp.safe_read_json(SCRATCH/_v),W)),('hs',_try(lambda:__import__('source_health').hs(SCRATCH,W))))if v is not None};zh_blocks(w);E=vm_builder.quote_map(I,[MG(r[_q])for r in a[_z]],W)if Q else None;L,q,j=nonus_lookup(a)if K else None,{},{};import global_universe as aa,revenue_consensus_quarterly as ac;h=lambda p:q[MG(p)]if MG(p)in q else q.setdefault(MG(p),ac._read_facts_file(p));n,Z,c=ac.facts_index(SCRATCH,W),_pool()or{},_try(lambda:aa.open_runtime_store(SCRATCH))
 try:
  J=evicted_rows(a);l={MG(r[_q]).upper()for r in a[_z]};y=[r for r in(L or{}).get(Bg,[])if MG(r.get(Jr,'')).upper().endswith(yts.NON_SEC_SUFFIXES)];g=[MG(r[1]).upper()for r in V.get(Bg)or()if _Q(r,ML)and MM(r)>=2 and MG(r[1]).upper()not in l]if _Q(V,dict)else[];f=g+[s for s in radar_symbols()if s not in l]+[s for s in MH(J or{})if s not in l]+[MG(r[Jr]).upper()for r in y if r.get(CN)in Ak];x=ML(dict.fromkeys([*f,*_0(MG(r[Jr]).upper()for r in y)]))[:40];d=ML(dict.fromkeys([MG(r[_q]).upper()for r in a[_z]]+x));u,G,F=_nonsec_subset(W,{*pub.adr_parents(SCRATCH).values(),*d,*(s for s in _BNK_SYMS if DQ in s),*(MG(m.get(_l)or'').upper()for m in(Z.get(C2)or())[:30]if _Q(m,dict)),*global_top20_symbols(),*radar_symbols()},conn=c)
  try:C={MG(v[DX]).upper():pos_float(v.get(Bw))for v in(_try(lambda:_rjc(SCRATCH/_p)[B6],dict)or{}).values()if _Q(v,dict)and v.get(DX)and pos_float(v.get(Bw))};E=pub.add_yahoo_caps(E,I,u,C)
  except MP:pass
  E=E and{t:{**v,HY:{k:x+0.0 if type(x)is MI else x for k,x in v[HY].items()}}if _Q(v.get(HY),dict)else v for t,v in E.items()};mr=_try(lambda:_ma(I),dict)
  for b in(w.get(k)for k in EO):
   if _Q(b,dict)and(ae:=_ma_txt(mr,MG(b.get(AR)))):b[IZ]=ae
  U={t:v[HY][M3]for t,v in(E or{}).items()if M3 in v.get(HY,{})};e={**{MG(k).upper():v.get(AM)for k,v in((I or{}).get(AY)or{}).items()if _Q(v,dict)and pos_float(v.get(AM))},**U};R=blocks349.deep_cards(SCRATCH,W,d,e,opt_lazy,hv_blocks(a,I,bars_cache=j,tickers=d))if K else None;D=serenity_blocks(a,nonsec=(u,F)if u is not None else None,mcaps=e,extra_syms=x,now=W,load=h,conn=c,index=n)if K else None;R=_try(lambda:global_deep(a,R,x,w,D,j,d,I,mcaps=e,fund=u,index=n,load=h),R)if K else None;X={t:b for t,dc in(R or{}).items()if(b:=blocks349.badges(dc))};B,P=metric_blocks(a,W,I,index=n,fund=u,load=h),cadence.v346_flag(Ew);ca=_try(lambda:audit_sealed_cards(SCRATCH,a,E,B,D,W,deep=R),None);_try(lambda:_r2_copy(B,I),None);ab=ladder_blocks(a,W,I,fund=u,index=n,tw=G,load=h,bars_cache=j);A=view_model_lazy(a,opt_lazy,ab,w,E,L,R,X,B,P,u4_blocks(a,W,B,I,index=n,fund=u,tw=G,load=h),serenity=D,deep_extra=MW(d));ad=lambda s:_nonsec_subset(W,s,conn=c)[0];A=card_extras.attach(A,a,SCRATCH,W,I,u,index=n,tw=G,load=h,bars_cache=j,more_fund=ad,classify=classify_filing_events,filed=_try(lambda:filing_records(SCRATCH,W),dict),news=_try(lambda:company_news.event_rows((offslot.load_fresh_cache(SCRATCH,EY,W)or{}).get(AB)or{},offslot.parse_sec_universe((offslot.companyfacts_cache_dir(SCRATCH)/Cn).read_bytes())),dict))if K else A;o={**opt_lazy,**A,**taifex_eod_lazy(SCRATCH,W)};mb=macro_body(W.strftime(Ao));z,O=write_run(a,T,W,o,macro=mb);M={Ep:MG(z.relative_to(SCRATCH)),F7:O,FB:0,**({IM:ca}if _Q(ca,dict)else{})}
 finally:
  if c is not None:aa.close_safely(c)
 if opt_lazy:M[Dx]=MG(write_run(a,T,W,without_options(o),salt=G5,macro=mb)[0].relative_to(SCRATCH))
 _d(OUT/EL,jd(M)+KQ);print(Me({Ab:Ej,LP:MM(pub.OBJECT_KEYS)+1,H0:O,I0:MM(opt_lazy),GS:MM(A),L5:i,C3:0 if B is None else MM(B),LZ:P,FB:0}))
ROTATION_MAX_AGE=timedelta(days=21)
def rotation(root,now,path=None):
 try:
  g=path or root/A1
  if not g.is_file():return None,Gs
  a=_rj(g)
  if not timedelta(minutes=-5)<=now-datetime.strptime(a[HJ],Ao).replace(tzinfo=MZ)<=ROTATION_MAX_AGE:return None,ER
  b=(a[AB].get(Jp)or{}).get(Be)or{}
  if not b.get(Bg):return None,EQ
  return{GP:1,HY:b[KF],IW:None,'co':[],Iv:[[r[Gg],MG(r[IW])[:40],r[Fw],r[M6],r[J4]]for r in b[Bg][:10]]},JO
 except MP as c:return None,f'{IB}{type(c).__name__}'
_P={}
def _deny():return cp.stat_memo(p if(p:=SCRATCH/BB).is_file()else _REPO/BB,_P,8,lambda q:Ma('|'.join(_rjc(q)[Lf]),re.I))
def _clean_ind(g,c):
 s=Mc(D3,'',''.join(e for e in Mc(Dv,Gr,MG(g or''))if(a:=ord(e))<=65535 and not(127<=a<=159 or 55296<=a<=57343 or 8203<=a<=8207 or(8234<=a<=8238)or(8288<=a<=8303)or(65279==a)or(64976<=a<=65007)or a>=65534)))
 for b in JG:
  s=s.strip()[:b]
  while c.search(s):s=Mc(I9,Gr,c.sub('',s))
 d,f=[],[]
 for e in s:
  if e in ME:f.append(('）'if e=='（'else')',MM(d)));d.append(e)
  elif e in MF:
   if f:d.append(f.pop()[0])
  else:d.append(e)
 if f:d=d[:f[0][1]]
 s=''.join(d).strip()
 while c.search(s):s=Mc(I9,Gr,c.sub('',s)).strip()
 return s[:24].strip()
def _enrich(m,c,a,f):
 d,b=_clean_ind(m.get(B5),a),_4.get(e:=MG(m.get(AE)or''),'')
 for k,v in(Am,_clean_ind(m.get(Cw),a)),(F5,b and e.replace('_',Gr).title()):
  if v:f.setdefault(k,{})[c]=v
 return b if b and(not d or d.endswith(_2['wh']))else d
_ymd=lambda s:MT(MY(DE,s));_pool_asof=lambda doc:max(x for x in(MG(doc.get(AR)or''),MG(doc.get(HS)or''))if _ymd(x))if any(_ymd(MG(doc.get(k)or''))for k in Dr)else''
def global_top20(root,now,path=None):
 try:
  n=path or root/_v
  if not n.is_file():return None,HF
  a=_rjc(n);i=_pool_asof(a)
  if not _ymd(i):return None,FQ
  if not 0<=(now.date()-D0(i)).days<=14:return None,ID
  if not _Q(b:=a.get(A0),ML)or not b:return None,G4
  q=a.get(Cg)if _Q(a.get(Cg),dict)else{};g,h,f,p=_deny(),{},[],{}
  for m in b[:20]:
   if not(_Q(m,dict)and m.get(_l)):continue
   c,o=MG(m[_l]).upper()[:15],MG(m.get(Bx)or KY).upper()[:8];h[o]=h.get(o,0)+1;e=m.get(_y)if _Q(m.get(_y),dict)else{};d=m.get(As);j=MJ(MI(d),4)if _Q(d,(MU,MI))and not _Q(d,MT)else None;f.append([MM(f)+1,c,o,j if j is not None and abs(j)<10000 else None,MG(e.get(AC)or B3)[:24],MG(m.get(_t)or e.get(_t)or Co)[:24],MG(m[If])[:32]if m.get(If)else None,_enrich(m,c,g,p)])
  if not f:return None,FO
  return{GP:1,AR:i,'cov':[MU(q.get(k)or 0)for k in AA],M4:dict(MH(h.items())),Bg:f,**p},JO
 except MP as l:return None,f'{In}{type(l).__name__}'
_RADAR_WARN=MX(_k)
def discovery_radar_block(root,now,path=None):
 try:
  c=_rjc(path or root/_v);j=_pool_asof(c)
  if not _ymd(j)or not 0<=(now.date()-D0(j)).days<=14 or not _Q(b:=c.get(BG),ML):return None
  i,n,k=_deny(),[],{}
  for m in b:
   m=m if _Q(m,dict)else{};z,d,u,w=pos_float(m.get(GJ)),finite_float(m.get(C4)),finite_float(m.get(K5)),finite_float(m.get(As));a,y=MG(m.get(_l)or'').strip().upper(),MG(m.get(Bx)or'').strip().upper()or KY
   if MM(n)==15 or z is None or d is None or not MY(B4,a)or not MY(IH,y)or(not 0.0<(g:=MJ(z/1000000.0,1))<=10000000.0)or not 0.0<=(h:=MJ(d,1))<=100.0:continue
   q={x for x in(m.get(FE)if _Q(m.get(FE),ML)else())if _Q(x,MG)};f={x for x in(m.get(GA)if _Q(m.get(GA),ML)else())if _Q(x,MG)}
   if f&_RADAR_WARN:k.setdefault(Le,{})[a]=1
   o=Ek in q or z<200000000.0,Fk in q or u is not None and u<5000000.0,m.get(_t)not in Fd or BA in f,Ei in f,Dt in f;w=None if w is None or abs(e:=MJ(w,4))>=10000 else e;n.append([MM(n)+1,a,y,g,w,h,''.join(t for t,l in zip(LL,o)if l),_enrich(m,a,i,k)])
  return{GP:1,AR:j,Bg:n,**k}if n else None
 except MP:return None
_BNK_SYMS=MX(MG(it[0]).upper()for t in _G.get(Hh)or()for it in t.get(ED)or()if _Q(it,ML)and it);_J=_2[Jx];_9=lambda s:f'{u}.AS'if DQ not in(u:=MG(s or'').strip().upper())and u not in _BNK_SYMS and(f'{u}.AS'in _BNK_SYMS)else u;UNSCREENED_ZH=_2['w1']
def bottleneck_search_block(root,now,report=None,path=None):
 c=report
 try:
  o=Path(path)if path is not None else Path(root)/_v;d=_rjc(o)if o.is_file()else{};h=_pool_asof(d);e=_ymd(h)and 0<=(now.date()-D0(h)).days<=14
  if not e:
   h=MG((c or{}).get(_w)or'')[:10]
   if not _ymd(h):return None
  C={_9(m.get(_l))for k in AO for m in d.get(k)or()if _Q(m,dict)and(m.get(F4)or m.get(E4)==Ae)}if e else MW();B=_try(lambda:{MG(x).upper()for x in __import__('bottleneck_top20_v3').pending_targets(__import__('bottleneck_top20_v3').load_actions(Path(root)/AX,today=now.date()))},MW);b,D={},_deny();w=lambda m:(m.get(AE)==A2 and m.get(G7)!=IE or m.get(Lp))and MG(m.get(J5)or'').strip()!=Lg
  def l(q,I,t,H,z,E,J,ind='',un=False):
   u=_9(q)
   if u in b or u in B or MG(q or'').strip().upper()in B or(MM(b)>=200)or not MY(B4,u)or'_'in u:return
   s=_clean_ind(MG(ind or'').rpartition('・')[2][:16],D);y='C'if u in _BNK_SYMS else(s if s and Mb(Ey,s)and not Mb(Ex,s)else _J.get(MG(J or''),Dl))[:16]or Dl;y=UNSCREENED_ZH if un or u in C else y;G=MJ(MI(f),1)if(f:=finite_float(H))is not None and 0.0<=f<=100.0 else None;K=MJ(MI(j),4)if(j:=finite_float(z))is not None and abs(j)<10000 else None;F=MJ(MI(n),4)if(n:=finite_float(E))is not None and-5.0<n<5.0 else None;g=MU(t)if _Q(t,MU)and not _Q(t,MT)and(1<=t<=500)else None;b[u]=[I,g,G,K,F,y]
  for a in Hp:
   p=lambda u,m:(lambda A:A in _BNK_SYMS if a else A not in _BNK_SYMS and w(m))(_9(u))
   if e:
    for i,m in MV((d.get(A0)or())[:20],1):
     if _Q(m,dict)and p(MG(m.get(_l)or'').strip().upper(),m):v=m.get(_y)if _Q(m.get(_y),dict)else{};l(m.get(_l),'T',i,m.get(C4),m.get(As),m.get(_o),v.get(AC),m.get(B5))
    for i,m in MV((d.get(BG)or())[:15],1):
     if _Q(m,dict)and p(MG(m.get(_l)or'').strip().upper(),m):l(m.get(_l),'R',i,m.get(C4),m.get(As),m.get(_o),AQ,m.get(B5))
    for i,m in MV((d.get(C2)or())[:150],1):
     if _Q(m,dict)and p(MG(m.get(_l)or'').strip().upper(),m):v=m.get(_y)if _Q(m.get(_y),dict)else{};l(m.get(_l),Lk,i,m.get(C4),m.get(As),m.get(_o),v.get(AC),m.get(B5))
    for m in d.get(EV)or():
     if _Q(m,dict)and p(MG(m.get(_l)or'').strip().upper(),m):l(m.get(_l),Lk,None,m.get(C4),m.get(As),m.get(_o),m.get(AC),m.get(B5),m.get(E4)==Ae)
   if a:
    for r in((c or{}).get(Bf)or())[:20]:
     if _Q(r,dict)and MG(r.get(_q)or'').strip().upper()in _BNK_SYMS:l(r.get(_q),Lk,None,None,((c.get(_r)or{}).get(r.get(_q))or{}).get(As),None,AQ)
  return{GP:1,AR:h,Ch:b}if b else None
 except MP:return None
EVENTS_MAX_AGE,EVENTS_PER_NAME,RECORD_MAX_AGE_DAYS,HEAT_MAX_AGE=timedelta(days=7),2,4,timedelta(days=7);_X,NO_ROW_REASON=Ma(AD),_2[H3];SUFFIX_JURISDICTION={s:markets_registry()[DQ+s][JW]for s in _2[KM]};edgar_path=lambda a:f'{m[1]}/{m[2]}/{m[3]}'if _Q(a,MG)and(m:=_X.match(a))else None;_h=_rj;layers=lambda root,now=None:{MG(c[_l]).upper():[MG(a[Gg]),MG(a[EF])[:24]]for a in cp.layers_doc(root)[HQ]for c in a[F0]}
def f13(root,now,path=None):
 a,b=_rj(path or root/AH),{}
 if a.get(Cy)!=Fi or offslot.stale_quarter(a[F3][Dc],now)[Ab]==DC:return{}
 for d in[p[GG]for p in a[J1]if p.get(GG)]+ML(a[LQ]):
  try:
   if d.get(_q)and d.get(Ce):f=d.get(Fc);e=d[GR]+d.get(Gb,0)if d[Ce]!=Lh else d[G1]+d.get(G8,0);b[MG(d[_q]).upper()]=[a[F3][Dc],MG(d[Ce]),None if f is None else MJ(MI(f),4),MJ(MI(e))]
  except(MQ,MO,MK):pass
 return b
_5=_rj(_REPO/Cr).get(Ch)or{}
def classify_filing_events(root,b,now,f_recs=None):
 l=f_recs if _Q(f_recs,dict)else _try(lambda:filing_records(root,now),dict);m=[]
 for e in b or():
  if not _Q(e,dict):continue
  c,a,h=MG(e.get(_l)or'').upper(),MG(e.get(Bz)or''),MG(e.get(H_)or'').strip();v=D1(a)
  if not c or v is None or not 0<=(now.date()-v).days<=180:continue
  n=edgar_path(e.get(Bj));g=n.split(LH)[1]if n and LH in n else'';k=l.get(c)if _Q(l,dict)else None
  if not h or _2['wc']in h or _2['wd']in h:
   i=next((f'{GT}{f}｜{_5[f][MD]}'for f in MG(e.get(Ch)or'').split(',')if f in _5),None)
   if not i and _Q(k,dict):
    i=next((f'{GT}{f}｜{_5[f][MD]}'for j,f,r in k.get(Kw)or()if f in _5 and(g in MG(r)if g and r else j==a)),None)or next((_2['wp']for j,*_,u in k.get(HV)or()if(g in MG(u)if g and u else j==a)),None)or next((_2[Lx].format(d)for d,j,s in k.get(IZ)or()if(g in MG(s)if g and s else j==a)),None)
    if not i and _Q(q:=k.get(D4),dict):i=_2['wl']if _Q(p:=q.get(M8),ML)and MM(p)>=3 and(p[0]==a)else f'{o[0]}{G2}'if _Q(o:=q.get('sh'),ML)and MM(o)>=2 and(o[1]==a)else None
   if i:h=i
   else:d,x=MG(e.get(Lw)or'').strip().upper(),MG(e.get(Bj)or'');w=_i(x.rsplit(LH,1)).lower()[:48];h=_2['fj'].format(d)if d in BP else _2['fm'].format(d or'8-K')if any(t in w for t in Ad)else _2['ws']if d==Hs or c.endswith((HC,Fg))else _2['wv']if c.endswith((KS,KR))else _2['fy'].format(d)if d else _2['wz']
  m.append((c,a,h[:40],n,1 if e.get(Ab)==Fl else 0))
 return m
def events(root,now,path=None):
 e=root;g,d,i=_rj(path or e/BK),{},MW()
 if not timedelta(minutes=-5)<=now-parse_utc_iso(g[B8])<=EVENTS_MAX_AGE:return{}
 for f,a,h,j,k in classify_filing_events(e,MH(g.get(BT)or(),key=lambda x:MG((x or{}).get(Bz)or''),reverse=True),now):
  if(f,a,h)not in i and MM(b:=d.setdefault(f,[]))<EVENTS_PER_NAME:i.add((f,a,h));b.append([a,h,j,k])
 import nonus_events as c;d.update(c.seal_events(e,now,EVENTS_PER_NAME));return d
def audit_sealed_cards(root,e,d,b,a,now,deep=None):
 c=deep;h=[]
 for r in e.get(_z)or():
  if not _Q(r,dict)or not(s:=MG(r.get(_q)or'').upper()):continue
  q,l,m=((d or{}).get(s)or{}).get(HY)if _Q(d,dict)else None,(b or{}).get(s)if _Q(b,dict)else None,(a or{}).get(s)if _Q(a,dict)else None
  if _Q(q,dict)and _Q(l,dict)and(l.get(Jn)==_D)and _2['we']in MG(q.get(HV)or''):h.append({_l:s,EW:Bu})
  elif _Q(m,dict)and _Q((j:=m.get(Lq)),ML)and(Co in j or K2 in j):h.append({_l:s,EW:G3,Lq:j})
 k=None
 if _Q(c,dict)and c:
  g,i,f=sum(1 for v in c.values()if _Q(v,dict)and _Q(v.get(IK),dict)and v[IK]),sum(1 for v in c.values()if _Q(v,dict)and _Q(v.get(HZ),dict)and v[HZ]),sum(1 for v in c.values()if _Q(v,dict)and _Q(o:=v.get(HZ),dict)and(n:=finite_float(o.get(Lt)))is not None and abs(n)>=0.995);k={Kb:g,L0:i,JY:f}
  if MM((_pool()or{}).get(C2)or(_pool()or{}).get(A0)or())>=5 and g==0:h.append({_l:HE,EW:BS});cadence.append_run_log(root,II,JQ,BS)
  if f>=5:h.append({_l:Ll,EW:DR,Ic:f});cadence.append_run_log(root,II,JQ,f'{E9}{f}')
 return{Gc:MM(e.get(_z)or()),Gy:MM(h),KA:h[:5],**({Jm:k}if k else{})}
def actions(root,now):
 import bottleneck_top20_v3 as j,dynamic_pool as k,global_universe as l;a=j.load_actions(root/AX,today=now.date());g,d=l.cache_doc(root,Cm).get(Aj)or{},now.date().isoformat();f={MG(e[Ay]).upper():e for e in a[K9]if e.get(Ab)==GX};h={}
 for c,n in j.public_notes(a,asof=now.date()).items():
  i=MG(n.get(Ay)or'').upper()
  if n.get(Ab)==GX and k.pending_released(g,i,f.get(i,n),d):continue
  u=c.upper();b=MG(n.get(G6)or n.get(Gl)if c==n[Ay]else n[Ay]);r=pos_float(n.get(Ge));h[u]=[MG(n[Jh]),MG(n[Ab]),n.get(Gf)or n.get(FV),b,edgar_path(n.get(Bj)),*([MI(r)]if u==i and r else())]
 return h
def _cycle(a):
 if not _Q(a,dict)or AV in a:return[Jj,MG((a or{}).get(AV)or NO_ROW_REASON)[:40]]
 b=next((x for x in a.get(CO)or[]if x.get(Jo)==Fh),None)or next(iter(a.get(CO)or[]),None)
 if b is None:return[Jj,_2[Fu]]
 c,d=b.get('iv'),b.get(IO);return[M7,MG(a[Ko]),MU(a['dte']),MJ(MI(c),4)if _Q(c,(MU,MI))and not _Q(c,MT)else None,MJ(MI(d),3)if _Q(d,(MU,MI))and not _Q(d,MT)else None,b.get(Hw)]
def rights_reason(root,a,c):b=[p for p in _rj(root/BC)[J2]if a in p[G_]];d=next((p for p in b if p.get(GK)),None)or next(iter(b),None);return[a,d[Gg]if d else None,d[H5]if d else Ht,c]
def _adr_cycles(root,a,c):
 if(f:=_try(lambda:MG(_rj(root/_p)[B6][a][DX]).upper(),None,(MS,MK,MQ,MO)))is None:return None
 b=c.get(f)if _Q(c.get(f),dict)else{};g={}
 for k,d in(Le,FL),(M2,EE):
  h=b.get(d);e=next((x for x in h.get(CO)or[]if x.get(Jo)==Fh),None)if _Q(h,dict)else None
  if e and _Q(e.get(Kc),(MU,MI))and(e[Kc]>0)and _Q(e.get(Kz),(MU,MI))and e[Kz]>=100:g[k]=_cycle(h)
 return{**g,Ln:f}if g else None
def options(root,j,l,hv=None):
 g={}
 for n in OPTION_SHARD_KEYS:
  if _Q(f:=(j or{}).get(n),MG)and f:
   for t,b in(Md(f).get(Gj)or{}).items():g.setdefault(MG(t).upper(),b)
 h={}
 for o in l:
  t=o.upper();d=t.rsplit(DQ,1)[1]if DQ in t else'';b=g.get(t)if _Q(g.get(t),dict)else{};a=(hv or{}).get(t)
  if d in SUFFIX_JURISDICTION and not(d=='ST'and any(_Q(c,dict)and AV not in c for c in(b.get(FL),b.get(EE)))):
   e=next((c[AV]for c in b.values()if _Q(c,dict)and AV in c),None);h[t]={'r':rights_reason(root,SUFFIX_JURISDICTION[d],MG(e)[:40]if e else None)}
   if hv is not None:i=_adr_cycles(root,t,g)or{};h[t].update({k:v for k,v in((Le,i.get(Le)or pub.hv_cycle(a,pub.WEEKLY_HORIZON)),(M2,i.get(M2)or pub.hv_cycle(a,pub.MONTHLY_HORIZON)),(Ln,i.get(Ln)),(Ku,a.get(Iu)if a else None))if v})
  else:
   w,m=_cycle(b.get(FL)),_cycle(b.get(EE))
   if hv is not None:
    if w[0]==Jj:w=[Id,*m[1:]]if m[0]==M7 else pub.hv_cycle(a,pub.WEEKLY_HORIZON)or w
    if m[0]==Jj:m=pub.hv_cycle(a,pub.MONTHLY_HORIZON)or m
   h[t]={Le:w,M2:m,**({GP:p}if hv is not None and w[0]==Id and(p:=pub.hv_cycle(a,pub.WEEKLY_HORIZON))else{}),**({Ku:a[Iu]}if a and a.get(Iu)else{}),**({'h':a[Ku]}if a and any(c[0]in I8 and c[3]is None for c in(w,m))else{})}
 return h
filing_records=lambda root,now:{MG(a).upper():r for a,r in(((offslot.load_fresh_cache(root,E1,now)or{}).get(AB)or{}).get(Aj)or{}).items()if _Q(r,dict)and r.get(MC)and 0<=(now.date()-D0(r[MC])).days<=RECORD_MAX_AGE_DAYS}
def atm_reason(c,a):
 import global_universe as e;p=c.get(M8)
 if not(p and p[2]or c.get(HY)or c.get('q0')):return None
 d=e.dilution_flags([{D4:True,HI:p[3]if p and p[2]else None}],a,None);b=next((f for f in d[GA]if f.startswith(KT)),None);return[b,d[EB]]if b else None
_1=lambda a:lambda b,c:{d:r[a]for d,r in filing_records(b,c).items()if r.get(a)}
def radar_heat(root,now):
 f=((offslot.load_fresh_cache(root,EY,now)or{}).get(AB)or{}).get(L_)or[]
 if not f:return{}
 b={}
 for e in offslot.parse_sec_universe((offslot.companyfacts_cache_dir(root)/Bb).read_bytes()):
  if e.get(EK):b.setdefault(MU(e[CK]),MG(e[EK][0]).upper())
 g={}
 for r in f:
  try:
   a=b.get(MU(r.get(CK,-1)));d=MG(r.get(Ix)or'')[:10]
   if a and r.get(KB)is True and MY(ET,d)and 0<=(now.date()-D0(d)).days<=HEAT_MAX_AGE.days:g[a]=[d,MU(r[Ji]),MU(r[Iz]),1 if r.get(K8)else 0]
  except(MN,MQ,MO,MK):pass
 return g
_a=Ma(A_)
def _O(r):
 if _Q(r,dict):
  a,c=r.get(I4)or r.get(J0)or r.get(CK),r.get(Hb)or r.get(Ie)or r.get(LV)or r.get(Cw)
  if a is not None and MG(a).strip().isdigit()and MU(MG(a).strip())>0:return f'c:{MU(MG(a).strip())}'
  if c and(b:=Mc(B0,Gr,MG(c).upper()).strip()):return f'n:{b}'
  return f"p:{r.get(M9)or r.get('pt')or''}"
 if MM(r)>6 and r[6]not in Fe:
  v=r[6]
  if _Q(v,dict):return _O(v)
  if _Q(v,(ML,MR)):v=v[0]if v else''
  s=Mc(LM,'',MG(v).strip(),flags=re.I).strip()
  if s.isdigit()and MU(s)>0:return f'c:{MU(s)}'
  if b:=Mc(B0,Gr,s.upper()).strip():return f'n:{b}'
 return f'p:{r[5]}'
def ins_blocks(root,now):
 o={}
 for f,a in(((offslot.load_fresh_cache(root,E1,now)or{}).get(AB)or{}).get(Aj)or{}).items():
  if not _Q(a,dict)or a.get(MC)and not 0<=(now.date()-D0(a[MC])).days<=RECORD_MAX_AGE_DAYS:continue
  h,i,g,c=MG(f).upper(),0.0,0.0,MW()
  for r in a.get(Lv)or():
   if _Q(r,dict):e,b,d=MG(r.get(JW)or''),finite_float(r.get('usd')or r.get(DY))or 0.0,MT(r.get(La))or MT(_a.search(MG(r.get(Jd)or'')))
   elif _Q(r,ML)and MM(r)>=6:e,b,d=MG(r[1]),finite_float(r[3])or 0.0,MT(r[4])or any(_Q(x,MG)and MT(_a.search(x))for x in r[6:])
   else:continue
   if d or b<=0:continue
   if e==Lk:i+=b;c.add(_O(r))
   elif e=='S':g+=b
  if c or g>0:o[h]=[MM(c),MJ(i),MJ(g)]
 return o
def c13_blocks(root,now):
 a=_try(lambda:_rjc(root/AH))
 if not _Q(a,dict)or a.get(Cy)!=Fi or offslot.stale_quarter((a.get(F3)or{}).get(Dc),now)[Ab]==DC:return{}
 f=a.get(DG)if _Q(a.get(DG),dict)else{};j,h=f.get(KE),f.get(GG)or f.get(K4)or f.get(K7)
 if not _Q(j,dict):return{}
 o={}
 for k,v in j.items():
  if not(_Q(v,ML)and v):continue
  m=MG(k).upper();l=h.get(m)or h.get(k)if _Q(h,dict)else None;g=[]
  for x in v[:8]:
   if _Q(x,dict):c,e,i=MG(x.get(Ly)or x.get(Gg)or x.get(Cw)or'').strip(),MG(x.get(Ce)or x.get(GG)or'').strip().upper(),pos_float(x.get(Ef))or(MJ(d*100,1)if(d:=pos_float(x.get(Hm)))and d<=1.0 else None)
   else:c=MG(x or'').strip();b=l.get(c)if _Q(l,dict)else None;e=MG(b.get(Ce)or b.get(GG)or''if _Q(b,dict)else b or'').strip().upper();i=pos_float(b.get(Ef))or(MJ(d*100,1)if(d:=pos_float(b.get(Hm)))and d<=1.0 else None)if _Q(b,dict)else None
   if not c:continue
   if e in B2 and'('not in c:n=f"({Li if e==Ip else e}{f' {i:.1f}%'if i else''})";g.append(f'{c[:max(1,32-MM(n))]}{n}'[:32])
   else:g.append(c[:32])
  if g:o[m]=g
 return o
_7=lambda:[(IZ,_1(IZ)),(D4,_1(D4)),(HV,_1(HV)),(Kw,_1(Kw)),('ins',ins_blocks),('c13',c13_blocks),('hm',radar_heat)]
def deep_cards(root,now,c,market_caps=None,option_bodies=None,hv=None):
 a=option_bodies;b=[('ly',layers),(Kp,f13),(Lu,events),(Lr,actions),*_7(),(Jk,lambda r,n:options(r,a,c,hv)if a else{})];f={k:_try(lambda fn=fn:fn(root,now),dict)for k,fn in b};g={}
 for i in c:
  t=i.upper();h={k:f[k][t]for k,_ in b if f.get(k,{}).get(t)}
  if not h:continue
  if h.get(D4)and(e:=_try(lambda d=h[D4]:atm_reason(d,(market_caps or{}).get(t)))):h={**h,D4:{**h[D4],'ab':e}}
  g[t]=h
 return g
def badges(a):d=a or{};b=d.get(D4)or{};return[c for c,e in(('13F',MT(d.get(Kp))),(KT,MT((b.get(M8)or[0,0,0])[2]or b.get(HY))),('MA',MT(d.get(IZ)or d.get(Lr))),('ORD',MT(d.get(HV))))if e]
KEEP,CONFIG=5,SCRATCH/A7;COMPONENTS=MR((k,l,MR(p),ck,pk)for k,l,p,ck,pk in _G[Gm]);_Z=lambda a:MG(a).split(' (')[0][:40];_6=lambda v:MI(v)if _Q(v,(MU,MI))and not _Q(v,MT)else None;_b=lambda b,a:JD if a is None else f'{a:+.1f}pp'if b=='inv'else f'{a:+.1f}%';_N=lambda:_try(lambda:_rj(CONFIG).get(G0)or{})
def _Y(c,a):
 e={}
 for k,_,i,d,b in COMPONENTS:f=_6(functools.reduce(lambda h,j:h.get(j)if _Q(h,dict)else None,i,c));g=a.get(d);e[k]=[f,None if g is None else min(max(f or 0.0,0.0),g)*(a.get(b,1.0)if b else-1.0)]
 return{Jr:_6(c.get(Jw)),IL:e,**({L7:l}if(l:=_6(c.get(Fb)))is not None else{})}
def _why(c,e,qualified=True,unpriced=None):
 if not qualified:return _2[Il]
 if not _Q(e,dict)or not _Q(c,dict):return _2[J7]if _Q(e,dict)else _2[Ik]
 d=[(abs(a[1]-b[1]),g,f,b[0],a[0])for g,f,*_ in COMPONENTS if _Q(b:=(c.get(IL)or{}).get(g),ML)and _Q(a:=(e.get(IL)or{}).get(g),ML)and(MM(b)==MM(a)==2)and(b[1]is not None)and(a[1]is not None)and abs(a[1]-b[1])>1e-09]
 if not d:return _2['w9']if c.get(Jr)!=e.get(Jr)or c.get(L7)!=e.get(L7)else unpriced or _2[J_]
 _,g,f,i,h=max(d,key=lambda m:m[0]);return _2['f2'].format(f,_b(g,i),_b(g,h))
def advance(prev,l,c,m,qualified=None):
 a,k=prev,qualified;u,n,g=[t[Gg]for t in l],{t[Gg]:_Z(t[Cw])for t in l},_N();e=None if g else _2[Hk]if g is None else _2[Hl];q={MG(r.get(A5)):_Y(r,g or{})for r in c if _Q(r,dict)}
 if not(_Q(a,dict)and a.get(GP)==1 and _Q(a.get(GD),ML)and _Q(a.get(BT),ML)):return{GP:1,DN:m,GD:u,Am:n,HM:q,BT:[]}
 b=ML(a[BT])
 if u!=a[GD]:
  j,d,f=a[GD],a.get(Am)or{},a.get(HM)or{};h,o=[i for i in u if i not in j],[i for i in j if i not in u];p={Kj:m,'in':[[i,n[i],_why(f.get(i),q.get(i),unpriced=e)]for i in h],'out':[[i,MG(d.get(i,i)),_why(f.get(i),q.get(i),k is None or i in k,e)]for i in o]}
  if not h and not o:p['mv']=[[i,n[i],j.index(i)+1,u.index(i)+1]for i in u if j.index(i)!=u.index(i)]
  b.insert(0,p)
 return{GP:1,DN:a.get(DN)or m,GD:u,Am:{**(a.get(Am)or{}),**n},HM:q,BT:b[:KEEP]}
block=lambda a:None if not a else{GP:1,DN:a[DN],BT:a[BT]}
def update(c,d,a,f,qualified=None):
 def e():
  b=cp.safe_read_json(c)
  if not d:return block(b)if _Q(b,dict)and b.get(GP)==1 else None
  g=advance(b,d,a,f,qualified);cp.atomic_write_bytes(c,Me(g,ensure_ascii=False).encode(),fsync_dir=False);return block(g)
 return _try(e)
TICKER_MAP=SCRATCH/AS;SUFFIX_MARKET={s[1:]:m[Bx]for s,m in markets_registry().items()if s};_T,_I=Ma(Do),Ma(Em);_E=lambda a:SUFFIX_MARKET.get(a.rsplit(DQ,1)[1])if DQ in a else None
def _A(a):
 from global_universe import identity_to_yahoo_symbol as c;e={}
 for b in((a or{}).get(H8)or{}).values():
  for d in b.get(Bg,[]):
   if y:=c(d[0],d[1],d[2]):e.setdefault(y,d)
 return e
def build(universe,identity=None,ticker_map=None,*,extra_symbols=None,numeric_aliases=False):
 c=ticker_map;d=c if c is not None else _try(lambda:_rj(TICKER_MAP),dict,(MS,MK));b,n,e,h=_A(identity),{MG(t).upper()for t in universe},{},{};n|={s for s in b if DQ not in s}
 for g in Eg:
  for k,w in(d.get(g)or{}).items():
   a=MG(w[_l]).upper();e.setdefault(a,{Ic:w.get(Cw),LA:w.get(DZ),IL:w.get(AF),CN:JP});x=MG(k).upper().replace(Gr,'')
   if _T.match(x)and x not in n:h.setdefault(a,MW()).add(x)
 for a in n:
  if _E(a)is not None:e.setdefault(a,{Ic:None,LA:None,IL:None,CN:Fm})
 for f in extra_symbols or():
  a=MG(f or'').strip().upper()
  if a and _E(a)is not None and(a not in e)and MM(e)<195:e[a]={Ic:None,LA:None,IL:None,CN:HE}
 l={MG(d[0])for d in b.values()if d[2]==DV};y=[]
 for a,w in MH(e.items()):
  if(i:=_E(a))is None:continue
  j=a.rsplit(DQ,1)[0]
  if q:=b.get(a):w={Ic:q[9][0]if MM(q)>9 and q[9]else pub.build_zh_names.tw_zh(q)if q[2]==DV else MG(q[4]or'').translate(pub.build_zh_names.S2T)if q[2]in C6 else q[4],LA:q[1],IL:q[7],CN:JM if w[CN]==Fm else Gt if w[CN]==HE else FR}
  u=j.upper();o=h.get(a,MW())|({u}if _T.match(u)and u not in n else MW())|({u}if numeric_aliases and _I.match(u)and not(MM(u)==4 and 1900<=MU(u)<=2100)and(u not in n)and(i==DV or u not in l)else MW());y.append({Jr:a,Ln:MH(o-{a}),Ic:MG(w[Ic]or a)[:40],LA:MG(w[LA]or'?')[:24],IL:MG(w[IL]or'?')[:4],'k':i,M1:None,Ja:MU(a in n),CN:w[CN]})
 return{GP:1,Bg:y[:195]}
RECEIPT,SCHEMA,OUTCOME,_e=Path(CA),E3,KW,E2;_S=lambda v:_Q(v,(MU,MI))and not _Q(v,MT)and math.isfinite(v)
def oos_from_receipt(a):
 if a.get(BW)not in(SCHEMA,_e)or not _Q(a.get(HP),ML)or not a[HP]:return None
 d,e=(a.get(JS)or{}).get(LX)or{},[]
 for g in a[HP]:
  b=d.get(g)
  if not _Q(b,dict)or not(a[BW]==_e or b.get(KO)==Lj and b.get(Kn)==Kt):continue
  f=(((b.get(Jl)or{}).get(OUTCOME)or{}).get(K1)or{}).get(Hg)or((b.get(Ii)or{}).get(Fj)or{}).get(Hg)or{};q=f.get(Ea)
  if f.get(Kl)is True and _S(f.get(D_))and _Q(q,MU)and not _Q(q,MT)and q>=1:e.append((MI(f[D_]),q))
 if not e:return None
 h=sum(s for s,_ in e)/MM(e)*100;return[MJ(h,1),min(q for _,q in e)]if abs(h)<10000 else None
display=lambda root,receipt=None:_try(lambda:{'oos':b,**({HV:a[Hc]}if D1(a.get(Hc))else{})}if _Q(a:=receipt if receipt is not None else _rj(p if(p:=Path(root)/RECEIPT).is_file()else Path(root)/Kg/f'{_e}.json'),dict)and(b:=oos_from_receipt(a))else None);blocks347=blocks349=sys.modules[__name__];S=_REPO;RUN,U_OUT=S/D5,S/B1
def read(a):p=a.resolve();cp.req(p==S or S in p.parents,CV,RuntimeError);return Md(p.read_text(GO))
U_sha,canon=lambda p:cp.sha256_hex(p.read_bytes()),lambda v:cp.canon_bytes(v,ensure_ascii=False,allow_nan=False).decode()
def U_main():
 sys.path.insert(0,MG(S/KI));H=cp.layers_doc(S)[HQ];w,u,y=read(RUN/Gz),read(RUN/Gx),read(RUN/Br);E=w.get(F8);o=MH(MW(E))if _Q(E,ML)and E and all(_Q(x,MG)for x in E)else MH({x[_l]for l in H for x in l[F0]});N,q,A=MM(o),{x[_q]:x for x in w[Jt]},{x[_q]:x for x in u[Ch]};assert 20<=N<=80 and 20<=MM(q)<=N and 20<=MM(A)<=MM(q)and MW(A)<=MW(q)<=MW(o)and MM(y[Bf])==20;z=[]
 for t in o:
  s=AU if t in A else C8 if t in q else C9;m={_q:t,GL:s,Eq:True,I2:DU,Ci:None,C5:t in q}
  if t in q:m[DZ]=q[t][DZ]
  if t in A:a=A[t];assert a[A9]is True and a[BJ]is True;m.update({k:a[k]for k in A6},accession_crosschecked=True,both_revenue_operands_sec_bound=True)
  z.append(m)
 j=[]
 for i,r in MV(y[Bf],1):assert r[Fw]==i and r[_q]in A and(r[AG]==DU)and(r[EX]is None)and(r[Eb]is None)and(r[By]is True)and(r[EZ][FD]==75)and(r[A9]is True)and r[BJ]is True;j.append({Fw:i,_q:r[_q],C4:r[C4],Ai:r[Ai],BN:r[BN],CD:r[CD],E_:r[I3],Dd:r[FZ],Al:r[Al],A4:r[A4],DJ:r[DJ],B_:r[B_],A9:True,By:True,GE:CF,AG:DU,EX:None,Eb:None,Ia:None,Fs:None})
 B={s:sum(x[GL]==s for x in z)for s in _2[Jy]};assert sum(B.values())==N and B[AU]==MM(A)and MM({x[_q]for x in j})==20;e,g,n,b,d=max(x[Al]for x in A.values()),max(x[A4]for x in A.values()),w[B8],u[B8],100000;f={t:m[_r]for t,m in MH(A.items())if _Q(m.get(_r),dict)}
 if(RUN/CB).is_file():
  try:
   F=read(RUN/CB)
   for t,p in MH((F.get(FG)or{}).items()):
    if t not in f and _Q(p,dict)and(p.get(Ab)==JO)and _Q(p.get(_r),dict):f[t]=p[_r]
  except(MS,MK,MQ,MO):pass
 c={**_2[Ld],_w:y[Hv],Ed:U_sha(RUN/Br),JZ:{**_2[Lc],D6:MM(H),EI:N,DI:MM(q),CH:MM(A),Bl:MM(q)-MM(A),Bv:N-MM(q),FI:N,DM:n,Dq:b,Dz:e,Db:g},_z:z,Bf:j,Aj:j}
 for h in[f,{r[_q]:f[r[_q]]for r in j if r[_q]in f}]if f else():
  G={**c,_r:h}
  if MM(canon(G).encode())<=d:c=G;break
 _d(U_OUT/Ar,canon(c)+KQ);print(Me({BW:Gu,Js:N,I6:MM(q),HH:MM(A),L1:MM(j),Gj:Du}))
if __name__==JR:U_main();main()
