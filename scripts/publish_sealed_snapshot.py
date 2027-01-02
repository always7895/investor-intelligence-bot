_Q=isinstance;import json,math,re,statistics,sys;from datetime import date,datetime,timedelta,timezone;from pathlib import Path;ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT/'scripts'));import build_identity_shards as build_zh_names,core_primitives as cp;_PC=cp.py_cat();_p,Ee,Ef,Eg,Eh,Ei,Ej,Ek,El,Em,En,Eo,Ep,Eq,Er=lambda s,i=-1:s[len(s)+i],list,float,round,str,len,sorted,AttributeError,tuple,TypeError,KeyError,enumerate,Exception,json.loads,date.fromisoformat;_t,_u,_x,A0,A1,A2,A3,A4,A5,A6,A7,A8,A9,AA,AB,AC,AD,AE,AF,AG,AH,AI,AJ,AK,AL,AM,AN,AO,AP,AQ,AR,AS,AT,AU,AV,AW,AX,AY,AZ,Aa,Ab,Ac,Ad,Ae,Af,Ag,Ah,Ai,Aj,Ak,Al,Am,An,Ao,Ap,Aq,Ar,As,At,Au,Av,Aw,Ax,Ay,Az,A_,B0,B1,B2,B3,B4,B5,B6,B7,B8,B9,BA,BB,BC,BD,BE,BF,BG,BH,BI,BJ,BK,BL,BM,BN,BO,BP,BQ,BR,BS,BT,BU,BV,BW,BX,BY,BZ,Ba,Bb,Bc,Bd,Be,Bf,Bg,Bh,Bi,Bj,Bk,Bl,Bm,Bn,Bo,Bp,Bq,Br,Bs,Bt,Bu,Bv,Bw,Bx,By,Bz,B_,C0,C1,C2,C3,C4,C5,C6,C7,C8,C9,CA,CB,CC,CD,CE,CF,CG,CH,CI,CJ,CK,CL,CM,CN,CO,CP,CQ,CR,CS,CT,CU,CV,CW,CX,CY,CZ,Ca,Cb,Cc,Cd,Ce,Cf,Cg,Ch,Ci,Cj,Ck,Cl,Cm,Cn,Co,Cp,Cq,Cr,Cs,Ct,Cu,Cv,Cw,Cx,Cy,Cz,C_,D0,D1,D2,D3,D4,D5,D6,D7,D8,D9,DA,DB,DC,DD,DE,DF,DG,DH,DI,DJ,DK,DL,DM,DN,DO,DP,DQ,DR,DS,DT,DU,DV,DW,DX,DY,DZ,Da,Db,Dc,Dd,De,Df,Dg,Dh,Di,Dj,Dk,Dl,Dm,Dn,Do,Dp,Dq,Dr,Ds,Dt,Du,Dv,Dw,Dx,Dy,Dz,D_,E0,E1,E2,E3,E4,E5,E6,E7,E8,E9,EA,EB,EC,ED,EE,EF,EG,EH,EI,EJ,EK,EL,EM,EN,EO,EP,EQ,ER,ES,ET,EU,EV,EW,EX,EY,EZ,Ea,Eb,Ec,Ed=_PC['mc_ps'];from v342_cadence import PRICE_MARKETS;_3,_4,_8,_o=timezone.utc,cp.try_call,cp.finite_float,cp.sha256_hex;MACRO_KEY=BY;_P=Bq;GENERATED_AT=CLAIMED_AT=PUBLISHED_DATA_AS_OF=C4;PROMOTED_AT=C5;SEAL_KEY=C3;COVERAGE_KEY=Bn;_b='@';_h=timedelta(hours=12);OBJECT_KEYS=_t.split();PAYLOAD_NAMES=A2.split();PAYLOAD_OBJECT=dict(zip(PAYLOAD_NAMES,A1.split()));_a=El(A6.split());_1=cp.req;_sha=_sha256=_o;_2=_w=_4;_T=lambda b,a=True:json.dumps(b,ensure_ascii=False,separators=(',',':'),allow_nan=a);_jd=lambda a:_T(a,False);_7=lambda s:datetime.strptime(s,At).replace(tzinfo=_3);_V=lambda v:_8(v)is not None;_d=Er;_n=cp.pos_float;_j=lambda v:_Q(v,(int,Ef))and not _Q(v,bool)
def _z(b,a=None):
 if not _Q(b,dict)or(d:=b.get(_x))!=_b and not _Q(d,Ee):return b
 c=a if d==_b else d;return{**b,_x:dict(zip(_a,c))}if _Q(c,Ee)and Ei(c)==Ei(_a)else b
def _s(g):
 for a in(c for c in g.values()if _Q(c,dict)):
  b,d=None,False
  for e in AG:
   if not _Q(c:=a.get(e),dict)or(f:=c.get(_x))is None:continue
   if _Q(f,dict)and set(f)==set(_a):f=c[_x]=[f[k]for k in _a]
   _1(_Q(f,Ee)and Ei(f)==Ei(_a),Az,RuntimeError)
   if b is None:b=f
   elif b!=f:d=True
  if d:a.pop(DO,None)
  elif b is not None:
   a[DO]=b
   for p in AG:
    if _Q(a.get(p),dict)and _Q(a[p].get(_x),Ee):a[p][_x]=_b
def market_options(g,now,i=None):
 import earnings_dates as n,public_options_provider_gate as o;from public_options_provider_gate import MarketProductValidationError as b,degrade_bad_strategy_blocks as f,validate_covered_call_cycle as l;i=i or o.load_public_option_policy(ROOT,today=now.astimezone(_3).date());a={}
 for d,h in((t,m)for t,m in g[AQ].items()if _Q(m,dict)):
  a[d]={}
  for e,c in h.items():
   try:
    if _Q(c,dict)and AF in c:a[d][e]={AF:Eh(c[AF])[:200],**({B2:{k:r[k]for k in Am}}if _Q(r:=c.get(B2),dict)and set(r)==frozenset(Am)and all(_Q(r[k],Eh)and 0<Ei(r[k])<=180 for k in r)else{})};continue
    if _Q(c,dict)and o.public_option_cycle_admission(c,i)is not None:a[d][e]={AF:o.OPTION_RIGHTS_UNAVAILABLE_ZH};continue
    c=f(c);l(c,evaluated_at=now,document_at=g[_u],period=e,allow_previous_session=True,max_age_seconds=43200)
    if _Q(c,dict)and _Q(c.get(Bs),Eh)and c[Bs].startswith('E1|')and _Q(c.get(_x),dict):c={**c,_x:[c[_x][k]for k in _a]}
    a[d][e]=c
   except b as j:a[d][e]={AF:f'{CE}{Eh(j)[:60]}）'}
 _s(a)
 for s,v in _4(lambda:n.fields(ROOT,now),{}).items():
  if s in a:a[s]['_ed']=[v['ed'],v['es']]
 return a
fresh_observations=lambda g,now:_Q(g,dict)and g.get(An)==BP and timedelta(0)<=now-_7(g[_u])<=_h
def _B(a,n,r,f=(),v=False):
 import public_options_provider_gate as y;from public_options_provider_gate import MarketProductValidationError as u,coverage_instant as q,validate_covered_call_cycle as w
 if a is None:return[]
 e=Eq(a)
 if not _Q(e,dict)or e.get(An)!=BD or not _Q(e.get(AQ),dict)or not q(e.get(_u)):return[]
 for s in f:
  p=Eq(s)
  if not _Q(p,dict)or p.get(An)!=BD or not _Q(p.get(AQ),dict)or p.get(_u)!=e[_u]:return[]
  e[AQ]={**p[AQ],**e[AQ]}
 j=r.astimezone(_3)
 if not-300<=(j-_7(e[_u][:19]+'Z')).total_seconds()<=43200:return[]
 m,x={},El(AA)
 for i,d in e[AQ].items():
  if not _Q(d,dict):return[]
  if re.fullmatch(CG,i)is None:continue
  for b in AG:
   if b not in d or _Q(c:=d[b],dict)and _Q(c.get(AF),Eh):continue
   try:
    h=_z(c,d.get(DO));v or w(h,evaluated_at=j,document_at=e[_u],period=b,allow_previous_session=True,max_age_seconds=43200)
    if h.get(AL)!=i:continue
   except(u,Em,ValueError,En,Ek,OverflowError):continue
   if q(h[Ah])and y.public_option_cycle_admission(h,n)is None:
    o=El(h[k]for k in x);l=datetime.strptime(h[Ah][:-1],CU+('.%f'if Ei(h[Ah])==24 else''));g=m.setdefault(o,{CN:0,C1:set(),Ag:h[Ah],Cj:l});g[CN]+=1;g[C1].add(i)
    if l>g[Cj]:g[Cj],g[Ag]=l,h[Ah]
 return[{**dict(zip(x,k)),D9:g[CN],Cc:Ei(g[C1]),Ci:g[Ag]}for k,g in Ej(m.items(),key=lambda t:'|'.join(t[0]))]
def lazy_options_coverage_body(a,now,extra_bodies=(),prevalidated=False):
 import public_options_provider_gate as b
 try:
  o=now.astimezone(_3).date()
  if b.audit_public_options_providers(ROOT,today=o)[0]:return{}
  h=Eq((ROOT/AN).read_text(CC));i=_jd({An:Bm,_u:now.astimezone(_3).strftime(At),CQ:[{Dz:m}for m in Ej(h[Cf])],De:_B(a,b.load_public_option_policy(ROOT,today=o),now,El(extra_bodies),prevalidated)})
 except(OSError,ValueError,En,Em,Ek):return{}
 return{COVERAGE_KEY:i}if Ei(i.encode())<=b.MAX_COVERAGE_BODY_BYTES else{}
def build_seal(d,e,lazy=None):c={**{k:{D2:_sha(d[k]),CD:Ei(d[k].encode())}for k in[*OBJECT_KEYS,MACRO_KEY]},**{k:{D2:_sha(b),CD:Ei(b.encode())}for k,b in Ej((lazy or{}).items())}};a=_T({AS:1,D8:_P,Bk:e[Bk],AT:e[AT],_u:GENERATED_AT,Ay:PUBLISHED_DATA_AS_OF,BI:Bt,Aa:False,Dn:c});return a,_sha(a)
pointer_text=lambda b,a:_T({AS:2,Bk:b[Bk],AT:b[AT],DD:a,Ay:PUBLISHED_DATA_AS_OF,DB:PROMOTED_AT,BI:Bt,Aa:False});_D=lambda c:(False,B3)if not(g:=c.get(CO))else(False,Ab)if any(t in Eh(g.get(DK,'')).lower()or t in Eh(g.get(DC,'')).lower()for t in AC)else(False,BL)if not _Q(g.get(Df),(int,Ef))else(False,BR)if not all(g.get(k)for k in As)else(True,DM)if g.get(DU)else(False,Bd);_i=lambda c:sum(min(a,max(0,int(c.get(E3,{}).get(k,0))))for k,a in((Dx,25),(DF,25),(Do,20),(DE,15),(DP,15)))
def evaluate_candidates(h):
 a,e=[],[]
 for d in h:
  g,b=_D(d);c=Eq(json.dumps(d));c[AY]=int(c[AW])if AW in c else _i(c)
  if g:c[Ac]=CW;a.append(c)
  else:c.update({Ac:Ba,Ae:b,BJ:None,CO:None});e.append(c)
 a.sort(key=lambda c:(-c[AY],c.get(Cx,0)))
 for f,c in Eo(a,1):c[BJ]=f
 return a,e
def load_rotation_candidates(path=None,doc=None):
 i=doc;import industry_rotation as j;f=j.load_rotation(path or j.OUTPUT_PATH)if i is None else i if _2(lambda:i[AS]==1 and datetime.now(_3).date()-Er(i[Ag])<=timedelta(days=int(j.load_config()[DJ][B_])),False)else None
 if not f:return[],{},None
 b,d,g,e=Ee(f.get(B1,[])),dict(f.get(BT,{})),{c.get(A0)for c in f.get(B1,[])if _Q(c,dict)},None
 for a in f.get(AX)or():
  if _Q(a,dict)and a.get(A0)and a[A0]not in g:
   e=e or j.load_config();h=a if CO in a and AY in a else j.to_macro_card(a,None,e);b.append({**h,CZ:True});g.add(a[A0])
   if a[A0]not in d and Cr in a:d[a[A0]]=j.to_deep_analysis(a,e)
 return b,d,f
def _g(b):
 if not _Q(b,dict)or AI not in b:return
 v=b[AI];_1(_Q(v,dict)and set(v)=={AP,C0},AM);a,s=v[AP],v[C0];_1(not any(type(n)is not int or not 0<=n<=9007199254740991 for n in(a,s))and(a==0)==(s==0)and a<=s,AM);return{AP:a,C0:s}
def _r(a):
 b=set()
 for d in a:_1(_Q(c:=d.get(A0)if _Q(d,dict)else None,Eh)and c.strip(),BH);_1((k:=c.strip())not in b,B9);b.add(k)
def build_macro_overview_output(o,p,is_synthetic=False,deep_analyses=None,rotation=None,*,generated_at=None,rotation_history=None):
 n,q,r,s,t=rotation,rotation_history,deep_analyses,generated_at,is_synthetic;h=s if s is not None else cp.utc_iso();_r(o);d,b=o[:5],o[5:27]
 for k,i in Eo(d+b,1):_1(i.get(Ac)==CW and not _Q(l:=i.get(BJ),bool)and _Q(l,int)and l==k,BE)
 j=Ei(d);a=max(0,5-j);g=a==0 and j>=5;f=((n or{}).get(AX)if _Q(n,dict)else None)or[c for c in o if c.get(CZ)or Eh(c.get(A0)or'').startswith(Cu)];return{AS:1,EE:CX,_u:h,Dl:Dq,Ch:j,DT:a,D3:Ct if g else Bp,Bx:g and not t,BX:t,CH:Ei(o)+Ei(p),DH:d,**({CJ:b}if b else{}),BT:{c[A0]:(r or{})[c[A0]]for c in d+b if c.get(A0)in(r or{})},DG:{D0:n.get(D0),Ag:n.get(Ag),Cq:n.get(Cq),Cv:Ei(n.get(Dg,[]))}if n else None,CV:None,CI:[{A0:c.get(A0),BU:c.get(BU),CS:c.get(Ae)}for c in p],**({Cb:f'{AB}{j}{BZ}{a}{Aq}'}if a>0 else{}),**({AX:[{A0:e.get(A0),E5:e.get(E5),BA:e.get(BA),Bc:e[Bc][Bc]if _Q(e.get(Bc),dict)else e.get(Bc),Cs:e.get(Cs),Ck:e.get(Ck),CB:e.get(CB),Ax:e.get(Ax),AW:e.get(Di,e.get(AW))}for e in f[:5]if _Q(e,dict)]}if f else{}),**({AI:m}if(m:=_g(n))is not None else{}),**({Ca:q}if q is not None else{})}
VM_TOP20_KEY=Ce;VM_COMPANY_KEY=CT;VM_COMPANY_DEEP_KEY=Br;VM_TOP20_SCHEMA=Be;VM_COMPANY_SCHEMA=BS;VM_COMPANY_DEEP_SCHEMA=B5;VM_COMPANY_SHARD_KEYS=El(A4);_R=El(B8);VM_BLOB_MAX_BYTES=100000;_l=3;_J=Dk;COMPANY_SHARD_SAFE_PREFLIGHT_BYTES=98000;COMPANY_SHARD_HARD_LIMIT_BYTES=99000;COMPANY_SHARDS_MAX=3;OPTION_SHARD_KEYS=El(A8);PX_WITHDRAWN=Ai;_K=timedelta(days=4);_E=timedelta(days=7)
def company_shard_of(c,b):
 h=2166136261
 for a in c.upper().encode():h=(h^a)*16777619&4294967295
 return(h>>16)%b
def _C(a):
 c={}
 for g in OPTION_SHARD_KEYS if _Q(a,dict)else():
  if _Q(d:=a.get(g),Eh)and d and _Q(f:=_2(lambda:Eq(d)),dict)and _Q(e:=f.get(AQ),dict):
   for t,b in e.items():
    if(h:=Eh(t).upper())not in c and _Q(b,dict)and any(_Q(b.get(p),dict)and AF not in b[p]for p in AG):c[h]=g
 return c
_L=lambda e:[e[0],e[1]]if _Q(e,(Ee,El))and Ei(e)==2 and all(_Q(x,Eh)for x in e)and(0<Ei(e[0])<=40)and(0<Ei(e[1])<=24)else None;_5=lambda n:re.sub(Bb,'',n.strip())
def english_name_fallback(k,h,i,j,lookup=None,sec_titles=None):
 a,c=dict(k),{x.upper()for x in h};g=lambda n:_Q(n,Eh)and 0<Ei(n.strip())<=40
 try:
  f={j(t):t.upper()for t in h if t.upper()not in a}
  for e in i[Cy].values():
   for b in e[Ad]:
    if(t:=f.get(build_zh_names.row_key(b)))and t not in a and g(b[4]):a[t]=[_5(b[4]),Dr]
 except(En,Em,Ek,IndexError):pass
 try:
  for b in lookup[Ad]:
   if(t:=Eh(b['s']).upper())in c and t not in a and g(b.get(EA)):a[t]=[_5(b[EA]),Dr]
 except(En,Em,Ek):pass
 for t in(x.upper()for x in h):
  if t not in a and _Q(d:=(sec_titles or{}).get(t),Eh)and(n:=_5(d)[:40].strip()):a[t]=[n.title()if n.isupper()else n,Dr]
 return a
_6=lambda a:a if not _Q(a,dict)else{k:int(v)if k in D4 and _Q(v,Ef)and v.is_integer()and(abs(v)<1000000000000000.0)else v for k,v in a.items()if k!=EF and not(k==Dm and v is None)};_H=lambda b:b if not _Q(b,dict)or not _Q(b.get(Cp),dict)else{**b,Bz:_6(b.get(Bz)),D1:_6(b.get(D1)),Cp:{'v':None,CS:PX_WITHDRAWN},**({Dv:{**a,Cp:[0,a[Cp][1]]}}if _Q(a:=b.get(Dv),dict)and _Q(a.get(Cp),Ee)and(Ei(a[Cp])==2)else{})};_Y=lambda a:_Q(a,Ee)and Ei(a)in(4,5)and(a[0]in DV)and _V(a[1])and-100<a[1]<100000 and(Ei(a)==4 or a[4]=='V')and all(x is None or(_V(x)and-100<x<100000)for x in a[2:4])and(a[2]is None)==(a[3]is None)and(a[2]is None or a[2]<=a[1]<=a[3])
def compact_estimate(h):h=_H(h);b,a=h.get(Bz)or{},h.get(D1)or{};e,c,g,d,f=b.get(EP),h.get(Eb),h.get(EY),h.get('pot'),h.get(EZ);return _4(lambda:{Bz:[b[Cm],b[DQ],b[Dy]]if b.get(Cm)else None,D1:[a[Cm],a[DQ],a[Dy]]if a.get(Cm)else None,Cp:None,**({'rg':b[DR]}if b.get(Cm)and _V(b.get(DR))and(abs(b[DR])<100000)else{}),**({EP:[e[0],e[1],e[2]]}if not b.get(Cm)and _Q(e,Ee)and(Ei(e)==3)and _V(e[0])and(abs(e[0])<100000)and(e[1]in BG)and(e[2]in BF)else{}),**({Eb:c[0]}if _Q(c,Ee)and Ei(c)==2 and _V(c[0])and(0<=c[0]<=100)else{}),**({Ea:1}if h.get(Ea)==1 and _Q(c,Ee)and(Ei(c)==2)else{}),**({'pw':c[1]}if _Q(c,Ee)and Ei(c)==2 and(type(c[1])is int)and(1<=c[1]<100)else{}),**({EY:Ee(g)}if _Y(g)else{}),**({EZ:[f[0],f[1]]}if _Q(f,Ee)and Ei(f)==2 and(f[0]in Ar)and _V(f[1])and-100<f[1]<100000 and _Y(g)else{}),**({'pt':[d[0],d[1]]}if _Q(d,Ee)and Ei(d)==2 and all(_Q(x,Eh)for x in d)else{}),**({'oc':{'CAP':1,'INV':2,'MEM':3}[a[ES]]}if a.get('cap')is True and a.get(Cm)and(a.get(ES)in Ar)else{})},None,(En,IndexError,Em))
def compact_quote(a):return _2(lambda:None if a.get(AK)!=Cz or not Ef(a[C7])>0 else{EB:Ef(f'{Ef(a[C7]):.6g}'),'c':Eh(a[CY]),Dw:Eh(a[EJ]),**{k:Eg(v)if k==Dd else Eg(v*100,1)for k,f in((Dd,Cn),('r6',E2),('r1',E1))if(v:=_8(a.get(f)))is not None},**({'on':a[Au]}if _Q(a.get(Au),Eh)and 0<Ei(a[Au])<=60 else{})})
def quote_map(f,g,now):
 if not _Q(f,dict)or not _Q(f.get(BK),dict)or(c:=cp.parse_utc_iso(Eh(f.get(_u)or''),strict_z=True))is None or not timedelta(minutes=-5)<=now-c<=_K:return
 b={}
 for t in g:e=t.upper();a=f[BK].get(e);q=compact_quote(a);d=cp.parse_iso_day(q[Dw])if q else None;q=q if d else None;b[e]={EV:D7}if q and now-datetime.combine(d,datetime.min.time(),tzinfo=c.tzinfo)>_E else{'q':q}if q else{EV:(Eh(a.get(CS)or a.get(D3)or Ao)if _Q(a,dict)else CK)[:40]}
 return b
def _f(b):
 d={k:v[0]if _Q(v,Ee)else v for k in _R if _Q(v:=(b or{}).get(k),(Ee,Eh))}
 if _Q(a:=(b or{}).get(E0),Ee)and Ei(a)==3 and(c:=_2(lambda:(_d(a[1])-_d(a[2])).days))is not None:d[E0]=[a[0],c]
 return d
_q=lambda a,*,b,c,f=None,d=None,h=None,e=None,g=None:{An:VM_TOP20_SCHEMA,_u:Eh(a[_u]),BW:b,AK:Ao,A_:{**{k:int(a[A_][k])for k in A3},**{k:Eh(a[A_][k])for k in A7}},Ad:[{BJ:int(r[BJ]),AL:(t:=Eh(r[AL]).upper()),C8:Ef(r[C8]),AR:Eh(r[AR]),Al:Ef(r[Al]),A5:None if r.get(A5)is None else Ef(r[A5]),AH:Ef(r[AH]),A9:Ef(r[A9]),BB:Eh(r[BB]),Ap:Eh(r[Ap]),AK:Ao,BC:(l:=c.get(t))is not None,Bi:l,Co:_L((f or{}).get(t)),**(h or{}).get(t,{}),**({'bd':(e or{})[t]}if(e or{}).get(t)else{}),**({ET:j}if(j:=_f((g or{}).get(t)))else{}),**({'est':i}if _Q((d or{}).get(t),dict)and(i:=compact_estimate(d[t]))is not None else{})}for r in a[DI]]}
def _y(b,c,a,f,d=None):t=Eh(b[AL]).upper();e=a.get(t);return{AL:t,CA:Eh(b[CA]),AK:Ao,BC:e is not None,Bi:e,Co:_L(f.get(t)),BJ:int(c[BJ])if c else None,C8:Ef(c[C8])if c else None,AR:Eh(c[AR])if c else None,AH:Ef(c[AH])if c else None,A9:Ef(c[A9])if c else None,**(d or{}).get(t,{}),**({Bh:Eh(b[Bh])}if b.get(Bh)else{}),**({Al:Ef(b[Al]),A5:None if b.get(A5)is None else Ef(b[A5]),BB:Eh(b[BB]),Ap:Eh(b[Ap])}if b[CA]==Ak else{})}
def _N(b,c):
 if not _Q(b,dict)or not _Q(b.get(Ad),Ee)or Ei(b[Ad])<=c:return b
 g=[r for r in b[Ad]if _Q(r,dict)];a={};d=lambda r:r.get('cv')or Eh(r.get('src')or'').startswith(El(Aw));e=[r for r in g if d(r)][:c]
 for r in g:
  if not d(r):a.setdefault(Eh(r.get('k')or''),[]).append(r)
 while Ei(e)<c and any(a.values()):
  for f in Ee(a):
   if a[f]and Ei(e)<c:e.append(a[f].pop(0))
   if not a[f]:a.pop(f,None)
 return{**b,Ad:Ej(e,key=lambda r:Eh(r.get('s')or''))}
def _W(a,b):
 for c in a.values():
  if _Q(d:=c.get(Bw),dict):
   c[Bw]={k:v for k,v in d.items()if k not in b}
   if not c[Bw]:c.pop(Bw,None)
def _A(c,b,a=_l):
 for d,k in Eo(VM_COMPANY_SHARD_KEYS[:a]):
  c[k].pop(Dc,None)
  if d==0 and b:c[k][Dc]=b
  elif d and(e:=[r for r in(b or{}).get(Ad,[])if company_shard_of(Eh(r.get('s','')),a)==d]):c[k][Dc]={**b,Ad:e}
def _M(d,b,g,f,a=_l):
 e=[{}for _ in range(a)]
 for t,c in b.items():e[company_shard_of(t,a)][t]={**c,**({Bw:dict(c[Bw])}if _Q(c.get(Bw),dict)else{})}
 j={VM_COMPANY_SHARD_KEYS[i]:{**d,ED:_J,Bv:i,Bu:a,C6:h,Cl:{s:r for s,r in(f or{}).items()if company_shard_of(s,a)==i}}for i,h in Eo(e)};_A(j,g,a);return j
def build_company_view_models(p,*,report_sha256,option_index,zh_names=None,ladders=None,quotes=None,lookup=None,deep=None,metrics=None,u4=None,evicted=None,serenity=None):k,l,m,n,o=ladders,quotes,metrics,serenity,lookup;g=dict(report_sha256=report_sha256,option_index=option_index,zh_names=zh_names,evicted=evicted);_1(b:=_company_blobs(p,**g),AU);a=(k,l,o,deep,m,n),(k,l,o,None,m,n),(k,l,o,None,m,None),(k,l,None,None,m,n),(k,l,None,None,m,None),(k,l,o,None,None,None),(k,l,None,None,None,None),(k,None,None,None,None,None),(None,l,None,None,None,None);return next((d for i,j,e,h,c,f in a if(i or j or e or h or c or f)and(d:=_company_blobs(p,**g,ladders=i,quotes=j,lookup=e,deep=h,metrics=c,u4=u4 if c else None,serenity=f))),b)
def build_company_deep(e,f,extra_tickers=None):
 c={Eh(r[AL]).upper()for r in e[Cd]}|{t.upper()for t in extra_tickers or()};b={t.upper():{**d,**({Bw:dict(d[Bw])}if _Q(d.get(Bw),dict)else{})}for t,d in Ej((f or{}).items())if t.upper()in c and _Q(d,dict)and d}
 if not b:return''
 for l in(),El(Aj),(EO,Ed),El(BQ):
  if l:_W(b,l)
  if Ei((a:=_jd({An:VM_COMPANY_DEEP_SCHEMA,Ag:Eh(e[_u])[:10],C6:b})).encode())<=VM_BLOB_MAX_BYTES:return a
 return''
def _company_blobs(report,*,report_sha256,option_index,zh_names=None,ladders=None,quotes=None,lookup=None,deep=None,metrics=None,u4=None,evicted=None,serenity=None,raise_on_exceed=False):
 w,x,y=lookup,report,evicted;u=zh_names or{};j={Eh(r[AL]).upper():r for r in x[DI]};a={Eh(r[AL]).upper():_y(r,j.get(Eh(r[AL]).upper()),option_index,u,quotes)for r in Ej(x[Cd],key=lambda s:Eh(s[AL]).upper())}
 for i,p,q in(B0,ladders,_H),('dc',deep,None),(ET,metrics,None),('u4',u4,None),(Bw,serenity,None):
  for t,v in(p or{}).items():
   if t.upper()in a and _Q(v,dict)and(i==B0 or v):a[t.upper()][i]=q(v)if q else v
 e={An:VM_COMPANY_SCHEMA,_u:Eh(x[_u]),BW:report_sha256,AK:Ao,Af:Eh(x[A_][Af])};h=_jd({**e,**({Dc:w}if w else{}),Bv:0,Bu:1,C6:a,**({Cl:y}if y else{})})
 if Ei(h.encode())<=COMPANY_SHARD_SAFE_PREFLIGHT_BYTES:return{VM_COMPANY_KEY:h}
 g=lambda b,o=COMPANY_SHARD_SAFE_PREFLIGHT_BYTES:[k for k,v in b.items()if Ei(v.encode())>o]
 for f in dict.fromkeys((_l,COMPANY_SHARDS_MAX)):
  d=_M(e,a,w,y,f);c={k:_jd(m)for k,m in d.items()}
  for l in El(Aj),(EO,Ed):
   for k in g(c):_W(d[k][C6],l);c[k]=_jd(d[k])
  if g(c)and _Q(w,dict)and _Q(w.get(Ad),Ee):
   for n in D6:
    if Ei(w[Ad])>n:
     _A(d,_N(w,n),f);c={k:_jd(m)for k,m in d.items()}
     if not g(c):break
  if not g(c,COMPANY_SHARD_HARD_LIMIT_BYTES):return c
 _1(not raise_on_exceed,AU);return{}
def build_view_model_lazy(report,*,report_body,option_lazy=None,zh_names=None,ladders=None,extras=None,quotes=None,lookup=None,deep=None,badges=None,metrics=None,split=False,u4=None,evicted=None,serenity=None,deep_extra=None):
 n,o,p,q,r,s,t,u,w,y,z=extras,metrics,quotes,ladders,zh_names,serenity,evicted,badges,deep,report,split
 try:
  e=_sha256(report_body);c=_C(option_lazy);B=lambda v:_2(lambda:(_jd(v).encode(),True)[1],False,Ep);E=lambda m:(m if m and B(m)else{C:D for C,D in m.items()if B({C:D})}or None)if _Q(m,dict)else m if m is None or B(m)else None;n,q,p,u,o,r,u4,t,s,w=(E(x)for x in(n,q,p,u,o,r,u4,t,s,w));A={k:n[k]for k in D5 if k in n}if _Q(n,dict)else None
  if not(a:=build_company_view_models(y,report_sha256=e,option_index=c,zh_names=r,ladders=q,quotes=p,lookup=lookup,deep=None if z else w,metrics=o,u4=u4,evicted=t,serenity=s)):return{}
  if z and(d:=build_company_deep(y,w,extra_tickers=deep_extra)):a[VM_COMPANY_DEEP_KEY]=d
  f=None if w and(not z or not a.get(VM_COMPANY_DEEP_KEY))and not any(E8 in b for b in a.values())else u;return next(({VM_TOP20_KEY:i,**a}for k,g,l,j,h in((q,n,p,f,o),(q,{k:n[k]for k in CF if k in n}if _Q(n,dict)and ER in n else None,p,f,o),(q,A,p,f,o),(q,A,p,None,o),(None,A,p,None,o),(None,A,p,None,None),(None,A,None,None,None))if Ei((i:=_jd({**_q(y,b=e,c=c,f=r,d=k,h=l,e=j,g=h),**(g or{})})).encode())<=VM_BLOB_MAX_BYTES),{})
 except Ep:return{}
_9=21;_X=26;WEEKLY_HORIZON=7;MONTHLY_HORIZON=30;_m=900;_F=(C2,El(AE)),(CP,(Bo,B4));_G=AJ;_v=lambda e,d,n:None if Ei(f:=[_n(c)for c in e[-(n+1):]])<n+1 or any(x is None for x in f)else Eg(statistics.stdev([math.log(b/a)for a,b in zip(f,f[1:])])*math.sqrt(d)*100,1)
def _O(d,c,*,a=None):
 e=c.upper();b=a[e]if a is not None and e in a else _w(lambda:Eq((Path(d)/B6/cp.bar_cache_name(e)).read_text(CC)),())
 if a is not None and e not in a and _Q(b,Ee):a[e]=b
 return[r[1]for r in b if _Q(r,Ee)and Ei(r)>=2]if _Q(b,Ee)else[]
def quote_currency(j,row_ccy=None,shards=None):import build_price_shards as l;i=j.upper();d=EH+i.rsplit(EH,1)[1]if EH in i else'';f,g=l.SUFFIX_MARKET_CURRENCY.get(d,(None,None))if d else('US',DN);a=i.rsplit(EH,1)[0];c=((shards or{}).get(f)or{}).get(Ad)or{}if d else{};e=next((r[3]for k in(a,a.replace('-',' '))if _Q(r:=c.get(k),Ee)and Ei(r)>3 and r[3]),None)or next((r[3]for k,r in c.items()if f==Ds and k.endswith('|'+a)and _Q(r,Ee)and(Ei(r)>3)and r[3]),None);b=Eh(row_ccy or e or g or'').strip();return(h,0.01)if(h:={'GBp':DL,'GBX':DL,'GBx':DL,'ZAc':Dt,'ZAC':Dt,'ILA':'ILS'}.get(b))else(b.upper(),1.0)if Ei(b)==3 and b.isalpha()else None
def hv_blocks(root,l,tickers,*,bars_cache=None):
 k=bars_cache;i={};g=(l or{}).get(BK)or{};f=_w(lambda:Eq((Path(root)/Av).read_text(CC))[E4],{})
 for t in(x.upper()for x in tickers):
  try:
   a=g.get(t)if _Q(g.get(t),dict)else{};d=_O(root,t,a=k);h,e,b,m,n=_v(d,252,_9),'D',_n(d[-1])if d else None,_v(d,252,20),_v(d,252,60)
   if h is None and _n(a.get(Da)):h=Eg(Ef(a[Da]),1)
   if h is None:h,e=_v([c for _,c in a.get(Bg)or[]],52,_X),'W'
   if h is None:continue
   if a.get(AK)==Cz and _n(a.get(C7)):b=_n(a[C7])
   elif b is None and a.get(Bg):b=_n(_p(a[Bg])[1])
   if b is not None and(j:=quote_currency(t,a.get(CY),f)):p=k.get(t)if k is not None else None;o=Eh(p[-1][0])if _Q(p,Ee)and p and _Q(p[-1],Ee)and p[-1]else'';q=f'{o[:4]}-{o[4:6]}-{o[6:8]}'if Ei(o)==8 and o.isdigit()else'';i[t]={DZ:h,'b':e,EB:Ef(f'{b*j[1]:.6g}'),'c':j[0],**({'hv2':[Eg(m/100,4),Eg(n/100,4),q]}if m and n and q else{})}
  except Ep:pass
 return i
def hv_cycle(a,b):return None if not a else[DZ,b,a[DZ],a[EB],a['c'],Ef(f'{a[EB]*math.exp(-(m:=a[DZ]/100*math.sqrt(b/365))):.5g}'),Ef(f'{a[EB]*math.exp(m):.5g}'),a['b']]
def _I(f,q,i):
 f,q,c=Ej({(e,v)for e,v in f if v>0}),Ej({(e,v)for e,v in q if v>0}),[]
 if q and(h:=next((v for e,v in q if 350<=(_d(q[-1][0])-_d(e)).days<=380),None)):c.append([Eg((q[-1][1]/h-1)*100,1),'Q',q[-1][0]])
 if Ei(f)>=2 and 350<=(_d(f[-1][0])-_d(f[-2][0])).days<=380:c.append([Eg((f[-1][1]/f[-2][1]-1)*100,1),'A',f[-1][0]])
 if f and Ei(d:=q[-4:])==4 and all(75<=(_d(b[0])-_d(a[0])).days<=110 for a,b in zip(d,d[1:]))and _d(d[-1][0])>_d(f[-1][0]):c.append([Eg((sum(v for _,v in d)/f[-1][1]-1)*100,1),'T',d[-1][0]])
 return max(c,key=lambda g:(g[2],'TAQ'.index(g[1])))if c else None
_Z=lambda a:_w(lambda:next(([Eg(Ef(a[k])*100,1),b,Eh(a[C_])]for k,b in((DA,'M'),(Dp,'C'))if _j(a.get(k))and abs(a[k])<100000),None));_c=lambda r:_w(lambda:(Eh(r[DW]),Ef(r[Cw]['raw'])))
def _0(a,b):return Ej(x for r in(a or{}).get(b)or[]if(x:=_c(r))is not None)
def yahoo_ordinary_shares(c,asof_s=None):
 a=asof_s
 if not _Q(c,dict):return None
 if a:import global_universe as f;q,_,_=f._ccy_guard(c,a);e=f._pit_rows(q,AO,a)or f._pit_rows(q,AV,a);return e[-1][1]if e and _n(e[-1][1])and _2(lambda:0<=(_d(a)-_d(Eh(e[-1][0])[:10])).days<=450)else None
 b=max(((d[-1][0],d[-1][1])for d in(_0(c,AO),_0(c,AV))if d and d[-1][1]>0),default=None);return b[1]if b else None
def _S(b,k):
 d,q,a={},_0(b,By),_0(b,CM)
 if o:=_I(a,q,k):d[EG]=o
 m,l=_0(b,BM),_0(b,Bf)
 if m and q and(dict(q).get(m[-1][0])or 0)>0:d[Dw]=[Eg(m[-1][1]/(dict(q)[m[-1][0]]*4)*365,1),'Q',m[-1][0]]
 elif l and a and((dict(a).get(l[-1][0])or 0)>0):d[Dw]=[Eg(l[-1][1]/dict(a)[l[-1][0]]*365,1),'A',l[-1][0]]
 n,h,g=dict(_0(b,BV)),dict(_0(b,BN)),[e for e,_ in q[-4:]]
 if Ei(g)==4 and all(e in n and e in h for e in g)and sum(v for _,v in q[-4:])>0:d[EL]=[Eg(sum(n[e]+h[e]for e in g)/sum(v for _,v in q[-4:])*100,1),'Q',g[-1]]
 elif a and a[-1][0]in(j:=dict(_0(b,CL)))and(a[-1][1]>0):d[EL]=[Eg(j[a[-1][0]]/a[-1][1]*100,1),'Y',a[-1][0]]
 r,p,i,f=_0(b,Bj),dict(_0(b,BO)),dict(_0(b,B7)),_0(b,CR)
 if Ei(c:=[e for e,_ in r[-4:]])==4 and c[-1]in p and(c[-1]in i)and f and f[-1][0]<c[-1]and(_d(c[-1])-_d(f[-1][0])).days<=400 and(s:=f[-1][1]+p[c[-1]]-i[c[-1]])>0:d[Ec]=[Eg(sum(v for _,v in r[-4:])*0.79/s*100,1),'D',c[-1]]
 return d
def _U(c,f,g,a):
 import revenue_consensus_quarterly as m;e=[]
 for i,d in f:
  for h in d:
   b={}
   for r in((((c.get(Cg)or{}).get(i)or{}).get(h)or{}).get(DK)or{}).get(g)or[]:
    if _Q(r,dict)and r.get(EN)in m.FORMS and r.get(AD)and _Q(r.get(AZ),(int,Ef))and(C9 in r)==a and((k:=(r.get(C9,''),r[AD]))not in b or Eh(r.get(BB))>=Eh(b[k].get(BB))):b[k]=r
   if b:e.append(Ee(b.values()))
 return Ej(e,key=lambda j:max(r[AD]for r in j),reverse=True)
def sec_annual(e):import revenue_consensus_quarterly as m;a=max(((b[-1][0],{AD:b[-1][0],Cr:b[-1][1],EC:b[-2][1]})for d in(m._cands(e,Bz,True)if e else())if Ei(b:=Ej((r[AD],r[AZ])for r in d if m._fy(r)and r[AZ]>0))>=2 and 350<=(_d(b[-1][0])-_d(b[-2][0])).days<=380),key=lambda c:c[0],default=None);return{**a[1],DQ:m.unit_of(e)}if a and e else None
def _e(a,c):import revenue_consensus_quarterly as m;b=(m._cands(a,Bz,True)or[[]])[0]if a else[];y=_I([(r[AD],r[AZ])for r in b if m._fy(r)],[(r[AD],r[AZ])for r in b if 80<=(_d(r[AD])-_d(r[C9])).days<=100],c)if b else None;return y if y and(c-_d(y[2])).days<=_m else None
yoy_alt=lambda d,a,c,b:_Z(c)or _e(d,b)or(_S(a,b).get(EG)if a else None)
def _k(a,C,l,*,b=None):
 import revenue_consensus_quarterly as m;h={}
 if not a or not((a.get(Cg)or{}).get(C2)or(a.get(Cg)or{}).get(CP)):return h
 C=C or{};b=b if b is not None else m.unit_of(a);f=m._cands(a,Bz,True,unit=b);A=f[0]if f else[];K,O=[(r[AD],r[AZ])for r in A if m._fy(r)],[(r[AD],r[AZ])for r in A if 80<=(_d(r[AD])-_d(r[C9])).days<=100]
 if(y:=_I(K,O,l))and(l-_d(y[2])).days<=_m:h[EG]=y
 if(c:=next((t for i in f if(t:=m._ttm(i))is not None),None))and c[0]>0:
  B=c[1];p=lambda t:t is not None and abs((_d(t[1])-_d(B)).days)<=m.TTM_SAME_PERIOD_DAYS
  if N:=next((t for i in m._cands(a,EU,True,unit=b)if p(t:=m._ttm(i))),None):h[EA]=[Eg(N[0]/c[0]*100,1),'T',B]
  elif(o:={r[AD]:r[AZ]for i in reversed(f)for r in reversed(i)if m._fy(r)and r[AZ]>0})and(q:={r[AD]:r[AZ]for i in m._cands(a,EU,True,unit=b)for r in i if m._fy(r)and r[AD]in o}):e=max(q);h[EA]=[Eg(q[e]/o[e]*100,1),'A',e]
  if not _Q(C.get(EQ),Ee):
   z,D,s=next((t for i in _U(a,((C2,(_G,)),),b,True)if p(t:=m._ttm(i))),None),next((t for i in m._cands(a,EW,True,unit=b)if p(t:=m._ttm(i))),None),next((t for i in m._cands(a,D_,True,unit=b)if p(t:=m._ttm(i))),None)
   if g:=next(([Eg(v/c[0]*100,1),k,B]for v,k in((c[0]-z[0]if z else None,'X'),(D[0]if D else None,'O'),(s[0]if s else None,'P'))if v is not None),None):h['g']=g
  if not _Q(C.get(Dh),Ee)and(w:=next(iter(m._cands(a,Du,False,unit=b)),None)):
   x=(n:=max(w,key=lambda r:r[AD]))[AD];j=lambda k:next((r[AZ]for i in m._cands(a,k,False,unit=b)for r in i if r[AD]==x),None);u=lambda k:next((t for i in m._cands(a,k,True,unit=b)if(t:=m._ttm(i))is not None and abs((_d(t[1])-_d(x)).days)<=m.TTM_ALIGN_DAYS),None);J,F,L=j('eq'),j(EK)or 0.0,j(Dj);G=(j(DX)or 0.0)+L if L is not None else j(DY)or 0.0;D,s,H=u(EW),u(D_),None if J is None else G+J-F
   if D is None and s is not None and H and H>0:h[Ec]=[Eg(s[0]*(1-m.TAX_DEFAULT)/H*100,1),'E',x]
   elif D is not None and H is not None and(H<=0)and(n[AZ]>0):h[Ec]=[Eg(D[0]*(1-m.TAX_DEFAULT)/n[AZ]*100,1),'S',x]
 if not _Q(C.get(EM),Ee)and(d:=Ej((r for r in next(iter(m._cands(a,'cfo',True,unit=b)),[])if m._fy(r)),key=lambda r:r[AD]))and(I:=next((r for r in next(iter(m._cands(a,E9,True,unit=b)),[])if m._fy(r)and r[AD]==d[-1][AD]),None))and(E:=next((v for e,v in K if e==d[-1][AD]),None))and(E>0)and(l-_d(d[-1][AD])).days<=_m:h[EL]=[Eg((d[-1][AZ]-I[AZ])/E*100,1),'Y',d[-1][AD]]
 if not _Q(C.get(EX),Ee)and(M:=_U(a,_F,b,False))and c and(c[0]>0)and(E:=next((t for i in f if(t:=m._ttm(i,(n:=max(M[0],key=lambda r:r[AD]))[AD]))is not None),None))and(E[0]>0)and(n[AZ]>=0)and abs((_d(E[1])-_d(n[AD])).days)<=100:h[Dw]=[Eg(n[AZ]/E[0]*365,1),'T',n[AD]]
 return h
def add_yahoo_caps(b,d,f,adr_ratios=None):
 for t,v in(b or{}).items():
  q=v.get('q')if _Q(v,dict)else None;a,c,g=(f or{}).get(t),((d or{}).get(BK)or{}).get(t),_n((adr_ratios or{}).get(Eh(t).upper()))or 1.0
  if q and Dd not in q and a and _Q(c,dict)and(h:=yahoo_ordinary_shares(a))and(e:=_n(c.get(DS))):q[Dd],q['ms']=Eg(e*h/g),'Y'
 return b
adr_parents=lambda root:_w(lambda:{Eh(v['adr']).upper():Eh(k).upper()for k,v in Eq((Path(root)/AN).read_text(CC))[Db].items()if Eh(k).upper().endswith(('.TW',EI))},{})
def build(universe,index,mx_all,fund,tw,today,load=None,parents=None,fx=None):
 import revenue_consensus_quarterly as m;j={}
 for g in universe:
  b=Eh(g[AL]).upper()
  try:
   f=(mx_all or{}).get(b)or{};e=f.get(E7)if _Q(f.get(E7),Ee)and Ei(f[E7])==7 else None;d,p=g.get(CA)==Ak,index.get(b,(None,None))[1];a=_w(lambda:m._load_facts_with(p,load));u=m.unit_of(a)if a else DN;h={**(_S(fund[b],today)if(fund or{}).get(b)else{}),**(_k(a,f,today,b=u)if a else{})}
   if(t:=_Z((tw or{}).get(b)or(tw or{}).get((parents or{}).get(b,''))))is not None:h[EG]=t
   i={EG:d or e is not None and _j(e[5]),EA:d and g.get(A5)is not None or e is not None and _j(e[6]),'g':_Q(f.get(EQ),Ee)or e is not None and _j(e[4]),Ec:_Q(f.get(Dh),Ee)or e is not None and _j(e[0]),EL:_Q(f.get(EM),Ee)or e is not None and _j(e[3]),Dw:_Q(f.get(EX),Ee)};q={k:v for k,v in h.items()if not i.get(k)}
   if a and _Q(f.get('fcf'),Ee)and(u!=DN)and _Q((c:=(fx or{}).get(u)or{}).get(Bl),(int,Ef))and c.get(Ag):q['x']=[u,c[Bl],Eh(c[Ag])[:10],Eh(c.get(E6)or'')[:40]]
   if q:j[b]=q
  except Ep:pass
 return j
macro_builder=sys.modules[__name__]
