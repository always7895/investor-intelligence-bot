_7=isinstance;import argparse,base64,csv,gzip,html,http.client,io,json,re,sys,threading,time,unicodedata,urllib.request,zipfile;from concurrent.futures import ThreadPoolExecutor;from datetime import date,datetime,timedelta,timezone;from pathlib import Path;from stat import S_ISREG;ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT/'scripts'));import company_news,core_primitives as cp;_PC=cp.py_cat();HK,HL,HM,HN,HO,HP,HQ,HR,HS,HT,HU,HV,HW,HX=ValueError,len,frozenset,enumerate,list,OSError,tuple,str,sorted,TypeError,Exception,KeyError,json.dumps,re.findall;Aa,Ab,Ac,Ad,Ae,Af,Ag,Ah,Ai,Aj,Ak,Al,Am,An,Ao,Ap,Aq,Ar,As,At,Au,Av,Aw,Ax,Ay,Az,A_,B0,B1,B2,B3,B4,B5,B6,B7,B8,B9,BA,BB,BC,BD,BE,BF,BG,BH,BI,BJ,BK,BL,BM,BN,BO,BP,BQ,BR,BS,BT,BU,BV,BW,BX,BY,BZ,Ba,Bb,Bc,Bd,Be,Bf,Bg,Bh,Bi,Bj,Bk,Bl,Bm,Bn,Bo,Bp,Bq,Br,Bs,Bt,Bu,Bv,Bw,Bx,By,Bz,B_,C0,C1,C2,C3,C4,C5,C6,C7,C8,C9,CA,CB,CC,CD,CE,CF,CG,CH,CI,CJ,CK,CL,CM,CN,CO,CP,CQ,CR,CS,CT,CU,CV,CW,CX,CY,CZ,Ca,Cb,Cc,Cd,Ce,Cf,Cg,Ch,Ci,Cj,Ck,Cl,Cm,Cn,Co,Cp,Cq,Cr,Cs,Ct,Cu,Cv,Cw,Cx,Cy,Cz,C_,D0,D1,D2,D3,D4,D5,D6,D7,D8,D9,DA,DB,DC,DD,DE,DF,DG,DH,DI,DJ,DK,DL,DM,DN,DO,DP,DQ,DR,DS,DT,DU,DV,DW,DX,DY,DZ,Da,Db,Dc,Dd,De,Df,Dg,Dh,Di,Dj,Dk,Dl,Dm,Dn,Do,Dp,Dq,Dr,Ds,Dt,Du,Dv,Dw,Dx,Dy,Dz,D_,E0,E1,E2,E3,E4,E5,E6,E7,E8,E9,EA,EB,EC,ED,EE,EF,EG,EH,EI,EJ,EK,EL,EM,EN,EO,EP,EQ,ER,ES,ET,EU,EV,EW,EX,EY,EZ,Ea,Eb,Ec,Ed,Ee,Ef,Eg,Eh,Ei,Ej,Ek,El,Em,En,Eo,Ep,Eq,Er,Es,Et,Eu,Ev,Ew,Ex,Ey,Ez,E_,F0,F1,F2,F3,F4,F5,F6,F7,F8,F9,FA,FB,FC,FD,FE,FF,FG,FH,FI,FJ,FK,FL,FM,FN,FO,FP,FQ,FR,FS,FT,FU,FV,FW,FX,FY,FZ,Fa,Fb,Fc,Fd,Fe,Ff,Fg,Fh,Fi,Fj,Fk,Fl,Fm,Fn,Fo,Fp,Fq,Fr,Fs,Ft,Fu,Fv,Fw,Fx,Fy,Fz,F_,G0,G1,G2,G3,G4,G5,G6,G7,G8,G9,GA,GB,GC,GD,GE,GF,GG,GH,GI,GJ,GK,GL,GM,GN,GO,GP,GQ,GR,GS,GT,GU,GV,GW,GX,GY,GZ,Ga,Gb,Gc,Gd,Ge,Gf,Gg,Gh,Gi,Gj,Gk,Gl,Gm,Gn,Go,Gp,Gq,Gr,Gs,Gt,Gu,Gv,Gw,Gx,Gy,Gz,G_,H0,H1,H2,H3,H4,H5,H6,H7,H8,H9,HA,HB,HC,HD,HE,HF,HG,HH,HI,HJ=_PC['mc_bi'];from core_primitives import atomic_write_bytes;_9,_d,_p,_t,_f,_H,A3,_J,A4,_u,AH,AI,A8,AJ,A5=re.compile,timezone.utc,re.fullmatch,cp.sha256_hex,io.StringIO,cp.try_call,cp.parse_utc_iso,cp.req,cp.safe_read_json,re.search,cp.read_bounded_stream,cp.atomic_write_bytes,cp.try_do,cp.compact_json,re.sub;_1=lambda v:HR(v or'').strip();_4=lambda v:_1(v).upper();_0=json.loads;dumps=lambda v:HW(v,ensure_ascii=False,separators=(',',':'));ORIGIN=B5;_M=CO;MAX_BYTES=32*1024*1024;_e=4096
def AX(a):
 b={}
 for k,v in a:_J(k not in b,Ca);b[k]=v
 return b
AT=lambda _:_J(False,D7);sidecar_path=lambda a:a.with_suffix(DO);AG=lambda a:_0(a.decode(),object_pairs_hook=AX,parse_constant=AT)
def _y(b):_J(HL(b)<=MAX_BYTES,D8);a=AG(b);_J(_7(a,dict)and BY not in a and _7(a.get(EN),HO)and _7(a.get(CX),HO),Cp)
def acquisition_bytes(b,a):_y(b);_J(a.tzinfo is not None and a.utcoffset()is not None,Co);return AJ({BY:_M,D2:ORIGIN,Cg:a.astimezone(_d).strftime(Af),BQ:_t(b)}).encode()
def acquired_at(e,f):
 _y(e)
 try:
  with sidecar_path(f).open(HG)as d:
   if HL(c:=d.read(_e+1))>_e:return
   a=AG(c);return None if not _7(a,dict)or set(a)!=HM(B8)or a[BY]!=_M or(a[D2]!=ORIGIN)or not _7(a[BQ],HR)or(_p(EI,a[BQ])is None)or _t(e)!=a[BQ]or not _7(b:=a[Cg],HR)or(_p(BW,b)is None)else datetime.strptime(b,Af).replace(tzinfo=_d)
 except(HP,HK,UnicodeError,RecursionError):return
_B=(A4(ROOT/Bc)or{}).get(EO)or{};AM=HQ((_9(p,re.I),c)for p,c in _B.get(Dq,()));_g=lambda b,a:DF if a else next((c for d,c in AM if d.search(b)),Az)
def _eq_cls(n):return Ab if(c:=_g(n,False))==Az else c
FORMS=HM(Bq.split());QUARTERS=12;_Y=20.0;URL=At;quarters=lambda b,n=QUARTERS:[(y,a+1)for y,a in(divmod(b.year*4+(b.month-1)//3-i,4)for i in range(n))];quarter_end=lambda a,q:date(a,3*q,1).replace(day=[31,30,30,31][q-1]);AR=lambda a:(A3(b.get(Cv),strict_z=True)if _7(b:=A4(a),dict)else None)or datetime.min.replace(tzinfo=_d)
def parse(f):
 c={}
 for e in(gzip.decompress(f)if f[:2]==b'\x1f\x8b'else f).decode(G1).splitlines():
  if HL(a:=e.rstrip().rsplit(None,3))==4 and a[3].startswith(GV)and(b:=a[0].split(None,1))and(b[0]in FORMS)and a[1].isdigit()and(HL(a[2])==10)and(a[2][4]==Gx)and((d:=int(a[1]))not in c or a[2]>c[d][0]):c[d]=[a[2],b[0],b[1].strip()if HL(b)>1 else'']
 return c
def load_cached(i,j,n=QUARTERS):
 b={}
 for c,q in reversed(quarters(j,n)):
  if _7(a:=A4(i/f'{c}Q{q}.json'),dict)and _7(a.get(DL),dict):A8(lambda d=a:b.update((int(e),{'lf':g,HC:f,DZ:h})for e,(g,f,h)in d[DL].items()),None,(HK,HT))
 return b
def refresh(i,j,now,k,n=QUARTERS):
 a=b=0;g=object()
 for e,q in quarters(j,n):
  if not((d:=i/f'{e}Q{q}.json').is_file()and((h:=AR(d)).date()>quarter_end(e,q)+timedelta(1)or 0<=(now-h).total_seconds()<_Y*3600)):
   if(f:=A8(lambda:parse(k(URL.format(year=e,q=q))),g,(HP,HK,EOFError,http.client.HTTPException)))is g:b+=1
   else:AI(d,AJ({Cv:cp.utc_iso(now),DL:{HR(c):v for c,v in HS(f.items())}}).encode(),fsync_dir=False);a+=1
 return{Cv:a,GZ:b,GS:sum((i/f'{y}Q{q}.json').is_file()for y,q in quarters(j,n))}
OUTPUT=ROOT/Bg;A7=ROOT/Bw;_m=ROOT/Bx;OFFICIAL=ROOT/Aw;ZH_SOURCES=HM(BP);SCHEMA=Cj;_q=168.0;_O=Ay;_D={k:dict(v)for k,v in(_B.get(G0)or{}).items()};AP=dict(_B.get(Gf)or{});FEEDS=dict(_B.get(BD)or{});OPTIONAL_FEEDS=set(Ac.split());_n=Be,Dp;_a={k:HQ(v)for k,v in(_B.get(Dn)or{}).items()};_l={Gi:(GG,Ey),Eb:(GG,Ey),FU:(ED,ED)};_K=Am;MINIMUM_ROWS=dict(_B.get(Ft)or{});_i={F9:HQ(BL),F8:HQ(BE),FA:HQ(BN)};A6=_9(C7);AF=CA;AU=ROOT/BR;AO=timedelta(7);_z=Bl;_N=HQ(Bk);IdentityShardError=type(DJ,(RuntimeError,),{});_2=lambda b,a,cls=IdentityShardError:_J(b,a,cls);_8=_H;_I=B1;_LSE_BOOK={};_6=threading.Lock()
def http_get(b):
 if b.startswith(_I):
  with _6:
   if(k:=date.today())not in _LSE_BOOK:a=_8(lambda:_0(_fetch(_I+En))[H0][0][EM],'');_LSE_BOOK.clear();_LSE_BOOK[k]=_fetch(a if HR(a).startswith(_I)else b.split('#',1)[0])
   return _LSE_BOOK[k]
 try:return _fetch(b)
 except(http.client.HTTPException,urllib.error.URLError,TimeoutError,ConnectionError):time.sleep(1.5);return _fetch(b)
def _fetch(b):
 with cp.opener_for(b)(urllib.request.Request(b,headers={B_:_O,DE:'*/*',**_D.get(urllib.parse.urlsplit(b).hostname or'',{})}),timeout=60)as a:return AH(a,32000000)
_b=lambda a:A5(H8,G6,a.strip().lower());_nm=lambda a:G6.join(A5(Bt,G6,html.unescape(HR(a))).split());_P=lambda a:_u(D9,a)is not None;AK=_9(Ah,re.I);tw_zh=lambda r:r[4]if r[5]and not _P(r[5])and AK.search(r[5])else r[5]or r[4];_x=lambda a:a[:1].upper()if _p(Fh,a[:1].upper())else'_'
@cp.functools.lru_cache(20000)
def _5(s):return sum((ord(a)-64)*26**k for k,a in HN(reversed(m.group(1))))-1 if(m:=re.match(De,s))else None
def _xl_col(a,b):s=a.rstrip(Es)if _7(a,HR)else'';i=_5(s)if s and HL(s)<HL(a)else None;return _J(b<=(i:=b if i is None else i)<16384,DQ)or i
def AY(b):
 a=[]
 for c,v in b:i=_xl_col(c,HL(a));a.extend(['']*(i-HL(a)));a.append(v)
 return a
@cp.functools.lru_cache(2)
def xlsx_rows(j):d=A_;b=zipfile.ZipFile(io.BytesIO(j));e=lambda m:cp.safe_parse_xml(cp.within(b.open(m),lambda h:AH(h,64000000,err=Cr)));a=[''.join(n.text or''for n in i.iter(d+HI))for i in e(Bd).findall(d+'si')]if Bd in b.namelist()else[];g=lambda c,t:''.join(n.text or''for n in c.iter(d+HI))if c.get(HI)==FQ else a[int(t)]if c.get(HI)=='s'and t else t;return[AY([(c.get('r'),g(c,c.findtext(d+'v')or''))for c in f.findall(d+'c')])for f in e(CZ).iter(d+'row')]
_T=lambda a:[b for d in HX(Dw,a.decode(GX,B4),re.S)[1:]if HL(b:=[html.unescape(A5(Dv,'',c)).strip()for c in HX(D5,d,re.S)])>=3 and b[1]in _l];AE=lambda b:[{**r,BF:a}for r in _0(b.decode()).get(Gd)or()if _7(r,dict)and r.get(F0)!='2'and(r.get(Ed)in E6)and _p(EJ,a:=_1(r.get(BF)))];AV=lambda a:[x for q in _0(_u(As,a.decode(),re.S).group(1))[Gu][FR][Dl][G3]for x in((q.get(Gv)or{}).get(CX)if q.get(Fv)==[DR]else None)or()if _7(x,dict)and x.get(E8)=='E'and x.get(F7)==H3];AC=lambda b:(lambda a:HO(csv.DictReader(_f(G5.join(a[next(i for i,c in HN(a)if CR in c):])))))(b.decode(B6,B4).splitlines());_Z=Aa;AN=HM(Bj)
def AD(c,g):
 b=xlsx_rows(g);h=next(i for i,r in HN(b)if DW in r);f=[]
 for r in b[h+1:]:
  d={k:v.strip()for k,v in zip(b[h],r)};e=d.get(Ez,'').upper();a=d.get(Df,'').upper()
  if d.get(DW)and d.get(BT)in Du and(e.startswith(Ef)if c==Do else e=='AIM'):d[GT]='ADR'if d[BT]==G_ or _u(CK,a)else Dh if _u(F_,a)else Ab;f.append(d)
 return f
def feed_sectors(n,o):
 a=[];t=lambda x:_1(x).rstrip(G7).replace(G7,Gx)
 if n==D0:b=xlsx_rows(o);e=[h.strip().lower()for h in b[0]];f=e.index(F6);i=next((e.index(k)for k in Aq if k in e),None);a=[(r[f],GN,r[i])for r in b[1:]if i is not None and HL(r)>max(f,i)]
 elif n==D1:a=[(g[2],_l[g[1]][0],g[3])for g in _T(o)if HL(g)>=4]
 elif n==C_:a=[(r.get(CR)or'',G8,next((v or''for k,v in r.items()if k and k.strip().lower()==DA),''))for r in AC(o)]
 elif n in Aj:a=[(HR(r.get(EX)or r.get(Cq)or''),Ff if n==Bs else Fd,AP.get(_1(r.get(FT)or r.get(Cd)),''))for r in _0(o)if _7(r,dict)]
 elif n==D3:a=[(r[BF],GM,HR(r.get(Dz)or''))for r in AE(o)]
 elif n==Ci:b=xlsx_rows(o);f,m=b[0].index(By),b[0].index(EZ);a=[(r[f],Fc,A5(F4,'',r[m]))for r in b[1:]if HL(r)>max(f,m)]
 elif n.startswith(Fs):a=[(t(d[DW]),GH,d.get(Cm)or d.get(EC,''))for d in AD(n,o)]
 elif n in _i or n.startswith(Da):a=[(_4(r.get(BI)).replace(G6,Gx),_i.get(n,(DU,))[0],HR(r.get(ES)or''))for r in _0(o)[CX][Bo][B9]]
 elif n.startswith(HJ):a=[(t(r.get(BI)),GO if n==E4 else Fe,r.get(ES))for r in _0(o).get(Av)or()if _7(r,dict)]
 elif n==Bm:e=HO(csv.reader(_f(o.decode(B6,B4)),delimiter=Gz));j=next((i for r in e if r and r[0]==Fa for i,h in HN(r)if h.strip().lower()in Ck),99);a=[(r[2],_a[v][0],r[j])for r in e if HL(r)>j and(v:=r[3].split(',')[0].strip())in _a]
 elif n==WIKIDATA_FEED:a=[(t(_wd_ticker(c.get(CY)or'',g)),g[0],c.get(Eo))for b in _0(o)[Av][CW]for c in({k:v.get(D4)for k,v in b.items()if _7(v,dict)},)if(g:=WIKIDATA_VENUES.get(HR(c.get(GY)).rpartition(Gj)[2]))]
 return{f'{c.strip().upper()}{l}':j[:80]for c,v,s in a if c.strip()and(l:=_Z.get(v)or _F.get(v))and(j:=_1(s)).upper()not in AN}
def parse_feed(w,H):
 if w==WIKIDATA_FEED:return parse_wikidata_listings(H)
 if w==BX:return[[c.lstrip(Gy).zfill(4),EB,Ew,DI,n,n,Ab,GF]for r in xlsx_rows(H)if HL(r)>1 and(c:=_1(r[0])).isdigit()and(HL(c)<=5)and _P(n:=_nm(r[1])[:100])]
 a=[]
 if w in _n:a=[[c,GI if w==Be else _K.get(_4(r.get(FX)),Fb),Fg,CI,b,None,_g(b,_4(r.get(DF)or'N')=='Y'),GQ]for r in csv.DictReader(_f(G5.join(z for z in H.decode(CP,B4).splitlines()if z and not z.startswith(DH))),delimiter='|')if(c:=_4(r.get(EG)or r.get(Et)))and _4(r.get(F2)or'N')!='Y'for b in(_1(r.get(E7)),)]
 elif w in Aj:y=HQ(BM)if w==Bs else HQ(Ax);a=[[f,Ff if w==Bs else Fd,EH,GP,o,x or(e if e and e!=o else None),_eq_cls(o),'TWD']for r in _0(H)for f,o,e in(HQ(_nm(r.get(k)or'')for k in y),)if f for o,x in((e,o or None)if _P(e)and not _P(o)else(o or e,None),)]
 elif w==D0:g=xlsx_rows(H);q,A,G=(g[0].index(k)for k in BB);a=[[r[q].strip().upper(),GN,Gm,Gn,r[A].strip(),None,DF if DF in(B:=r[G].upper())else Az if H5 in B or E_ in B else Ab,'JPY']for r in g[1:]if HL(r)>max(q,A,G)and r[q]]
 elif w==D1:a=[[C[2].upper(),_l[C[1]][0],Go,Gp,C[0],C[0],Ab,'KRW']for C in _T(H)]
 elif w==Bm:a=[[r[2].strip().upper(),_a[v][0],EA,_a[v][1],r[0].strip(),None,Ab,r[4].strip()or FL]for r in csv.reader(_f(H.decode(B6,B4)),delimiter=Gz)if HL(r)>=5 and(v:=r[3].split(',')[0].strip())in _a and r[0]!=Fa]
 elif w.startswith(Fs):a=[[d[DW].upper(),GH,'UK',E1,d.get(Ee,''),None,d[GT],d.get(DX)or'GBX']for d in AD(w,H)]
 elif w==FE:a=[[c,'SIX',Ei,Ej,b,None,Ab,_1(r.get(Dk))or'CHF']for r in csv.DictReader(_f(_8(lambda:H.decode(B6),H.decode(GU,B4),UnicodeDecodeError)),delimiter=Gz)if _4(r.get(Di))==H6 and(c:=_4(r.get(EG)))and(b:=_1(r.get(Fy)))]
 elif w==El:g=xlsx_rows(H);D=g[E:=next(i for i,r in HN(g)if F1 in r)];q,A,l,m=(D.index(k)for k in Au);a=[[f.lstrip(Gy).zfill(4),EB,Ew,DI,b,None,_eq_cls(b),{'RMB':FK}.get(c,c)]for r in g[E+1:]if HL(r)>max(q,A,l,m)and r[l].strip()==GE and(c:=r[m].strip().upper()or GF)in CE and(f:=r[q].strip()).isdigit()and not(HL(f)==5 and f.startswith('8'))for b in(r[A].strip(),)]
 elif w==EV:j=H.decode(B6,B4).splitlines();E=next(i for i,z in HN(j)if z.startswith(Dj));a=[[c,Gq,EA,Fz,b,None,Ab,_1(r.get(FW)or FL)or FL]for r in csv.DictReader(_f(G5.join(j[E:])),delimiter=Gz)if _1(r.get(E0))==G9 and _1(r.get(FY))==H7 and _1(r.get(Dg))=='CS'and(c:=_4(r.get(FZ)))and(b:=_1(r.get(Ex)))]
 elif w==FB:a=[[s[EF].upper(),'NSE',Gk,Gl,s[Bz],None,Ab,'INR']for r in csv.DictReader(_f(H.decode(B6,B4)))for s in({k.strip():_1(v)for k,v in r.items()if k},)if s.get(GK)in Eq and s.get(EF)and s.get(Bz)]
 elif w==C_:a=[[c,G8,FI,FJ,b,None,Ab,'AUD']for r in AC(H)if(c:=_4(r.get(CR)))and(b:=_1(r.get(E9)))]
 elif w in Cl:p=GO if w==E4 else Fe;a=[[c,p,GC,GD,b,None,_eq_cls(b),'CAD']for r in _0(H).get(Av)or()if _7(r,dict)and(b:=_1(r.get(DZ)))and not _u(Ad,b)for t in(_4(r.get(BI)),)for c in dict.fromkeys((t,*(_4(i.get(BI))for i in r.get(Em)or()if _7(i,dict))))if c and(c==t and _eq_cls(b)!=Ab or(c==t or c[-2:]!='.U')and not _u(C9,c))]
 elif w==FD:a=[[c,'SGX',FN,FO,b,None,_eq_cls(b),_1(r.get('cur')or GL)or GL]for r in(_0(H).get(CX)or{}).get(Gb)or()if _7(r,dict)and _1(r.get(Db)).lower()in DD and(c:=_4(r.get('nc')))and(b:=_1(r.get(HE)))]
 elif w==D3:a=[[r[BF],GM,Dx,Ev,_1(r.get(Cz)or r.get(FM)or r.get(Cc)),to_traditional(_1(r.get(Cc)))or None,Ab,FK]for r in AE(H)]
 elif w==Ci:g=xlsx_rows(H);t={k:g[0].index(k)for k in B0};a=[[r[t[By]].strip(),Fc,Dy,Ev,(r[t[Ea]]or r[t[EY]]).strip(),to_traditional(r[t[Eu]].strip())or None,Ab,FK]for r in g[1:]if HL(r)>max(t.values())and _p(EJ,r[t[By]].strip())]
 elif w==Cs:a=[[_4(r.get('cod')),'B3',GA,GB,_1(r.get(Gs)),None,Ab,'BRL']for r in _0(H).get(Av)or()if _7(r,dict)]
 elif w==Fu:a=[[_4(x.get(HA)),'NZX',Eg,Eh,_1(x.get(DZ)),None,DF if x.get(Ep)==DF else Ab,_1(x.get(EK)or GJ)or GJ]for x in AV(H)]
 else:p,F,u,h=_i.get(w,HQ(BO));a=[[c,p,F,u,_1(r.get(Fo)),None,Ab,_1(r.get(Fl)or h)or h]for r in _0(H)[CX][Bo][B9]if(c:=_4(r.get(BI)))and _4(r.get(F5)or EE)==EE]
 return[[r[0],*r[1:4],n[:300],_nm(r[5])[:100]or None if r[5]else None,*r[6:]]for r in a if A6.fullmatch(r[0])for n in(_nm(r[4]),)if n]
AW=lambda v:None if _7(v,bool)else n if(n:=v if _7(v,int)else int(v)if _7(v,HR)and _p(Ek,v)else None)is not None and 0<n<=9999999999 else None
def _U(i,x,m,*,f=None):
 try:
  d=i.stat();_2(S_ISREG(d.st_mode),C4);_2(d.st_size<=MAX_BYTES,B2)
  with i.open(HG)as C:o=C.read(MAX_BYTES+1)
  _2(HL(o)<=MAX_BYTES,B2);l=i.stat();_2(HL(o)==d.st_size and(l.st_size,l.st_mtime_ns)==(d.st_size,d.st_mtime_ns),CG);c=acquired_at(o,i);w=c if c is not None else datetime.fromtimestamp(d.st_mtime,_d);_2(x-w>=timedelta(0),CL);_2(x-w<=AO,CT);t=_0(o.decode());a,p=(t.get(EN),t.get(CX))if _7(t,dict)else(None,None);_2(_7(a,HO)and _7(p,HO)and all(_7(n,HR)for n in a)and HL(set(a))==HL(a)and all(a.count(n)==1 for n in _N),BC);y={n:a.index(n)for n in _N};b={};g=0
  for h in p:
   _2(_7(h,HO)and HL(h)==HL(a),BC);A,k,e,s=h[y[Fm]],h[y[CY]],h[y[DZ]],AW(h[y['cik']])
   if not _7(A,HR)or A not in _z or not _7(k,HR)or not _7(e,HR)or(s is None)or(A6.fullmatch(k:=k.strip())is None)or(q:=_8(lambda n=e.strip():(HL(n.encode(DN,EU))//2,HL(_b(n).encode(DN,EU))//2),None,UnicodeEncodeError))is None or not(0<q[0]<=300 and 0<q[1]<=300):g+=1
   else:
    e=e.strip();u=_z[A],k
    if u in b:_2(b[u]==(e,s),CC)
    else:b[u]=e,s
  j=[[k,v,Fg,CI,e,None,Az,GQ]for(v,k),(e,_)in HS(b.items(),key=lambda B:(B[0][1],B[0][0]))];_2(HL(j)>=m and{r[1]for r in j}==set(_z.values()),f'{CS}{HL(j)}')
  if f is not None:f.update(retrieval_basis=D6 if c is not None else C8,cache_integrity=C5 if c is not None else F3)
  return o,w.replace(microsecond=0),j,g
 except IdentityShardError:raise
 except HU as z:raise IdentityShardError(f'{Cb}{type(z).__name__}')from None
def _w(d=None,o=None):c=A4(d or A7);c=c if _7(c,dict)else{};b=c.get(C2)if c.get(BY)==Bu else None;a={**{k:v for k,v in(b if _7(b,dict)else{}).items()if _7(v,HO)and HL(v)>1 and all(_7(x,HR)for x in v)and(0<HL(v[0])<=40)and v[1]in ZH_SOURCES},**_H(lambda:_s(o or OFFICIAL),{},(HP,HK,HV,HT))};return(_ky(d or A7)|a,{Bh:Fx,Cx:CM,Ae:c.get(Ar),Bi:_t(HW(a,ensure_ascii=False,sort_keys=True).encode()),B9:HL(a)})if a else({},None)
def zh_name(a,b):
 if a[2]==EH:return[HR(tw_zh(a))[:40],a[1]]
 if a[5]and a[2]in Ba:return[(a[5]if a[2]==Ew else to_traditional(a[5]))[:40],CV]
 n=b.get(row_key(a));return n[:2]if n and(a[2]!=Fg or not n[2:]or any(same_company(c,a[4])for c in n[2:]))else None
def _b3_pages(a,u=None):
 u=u or FEEDS[Cs];k=u.rsplit(Gj,1);w=_0(a(u).decode());r=HO(w.get(Av)or())
 for n in range(2,min(int((w.get(HF)or{}).get(FH)or 1),25)+1):q=_0(base64.b64decode(k[1]));q[FC]=n;r+=_0(a(k[0]+Gj+base64.b64encode(dumps(q).encode()).decode()).decode()).get(Av)or[]
 return dumps({**w,Av:r}).encode()
FEEDS.update({BA:B7,BX:Ag});OPTIONAL_FEEDS.update((BA,BX));MINIMUM_ROWS.update({BA:150,BX:500})
def build(fetch=http_get,now=None,zh=None,*,sec_cache=AU,minimum_rows=None,prev=None):
 t,w,M=sec_cache,now,prev
 with ThreadPoolExecutor(max_workers=6)as X:P={a:X.submit(lambda a=a,E=E:_b3_pages(fetch,E)if a==Cs else fetch(E))for a,E in FEEDS.items()}
 w=w or cp.utc_now();J=(M or{}).get(BD);J=J if _7(J,HO)else[];q={a:max(k,0.8*next((f.get(B9,0)for f in J if _7(f,dict)and f.get(Bh)==a and(X:=A3(f.get(Ae),strict_z=True))and w-X<=timedelta(30)),0))for a,k in{**MINIMUM_ROWS,**(minimum_rows or{})}.items()};A,D=zh if zh is not None else _w();m=w.strftime(Af);l,g,L,o,p,d,s,j,n,h=[],[],{},[],[],[],[],None,{},[]
 for a in _n:
  try:y=P[a].result();c=parse_feed(a,y);_2(HL(c)>=q[a],f'{Bb}{a}: {HL(c)}');s.append(({Bh:a,Cx:FEEDS[a],Ae:m,Bi:_t(y),B9:HL(c)},c))
  except IdentityShardError as u:j=u;break
  except HU as u:j=IdentityShardError(f'{DP}{a}: {type(u).__name__}');break
 if j is None:d.extend(s)
 else:
  if t is None:cp.throw(j)
  G={}
  try:y,W,c,H=_U(t,w,q[Be],f=G)
  except IdentityShardError as N:raise j from N
  d.append(({Bh:AF,Cx:ORIGIN,Ae:W.strftime(Af),Bi:_t(y),B9:HL(c),**G,BH:HO(_n),C1:HR(j),EQ:H},c))
 for a,E in FEEDS.items():
  if a in _n:continue
  try:y=P[a].result();c=parse_feed(a,y);_2(HL(c)>=q[a],f'{Bb}{a}: {HL(c)}');d.append(({Bh:a,Cx:E,Ae:m,Bi:_t(y),B9:HL(c)},c));n.update(_8(lambda:feed_sectors(a,y),{}))
  except HU as u:
   if a in OPTIONAL_FEEDS:o.append(a);h.append(f'{a}:{type(u).__name__}')
   else:p.append(f'{a}:{type(u).__name__}')
 if _7(J:=(M or{}).get(BD),HO):
  for f in[*o,*(x.split(':')[0]for x in p)]:
   C=next((i for i,U in HN(J)if _7(U,dict)and U.get(Bh)==f and(X:=A3(U.get(Ae),strict_z=True))and timedelta(0)<=w-X<=timedelta(180)),None)
   if C is not None and(K:=[r[:8]for Z in((M or{}).get(Ao)or{}).values()if _7(Z,dict)for r in Z.get(B9)or()if _7(r,HO)and HL(r)>=9 and r[8]==C]):
    d.append(({**J[C],C0:True},K))
    for k,v in((M or{}).get(E3)or{}).items():
     if _7(v,HR):n.setdefault(k,v)
 for V,c in _h(wikidata_fill_only(d)):
  C=HL(l);l.append(V)
  for e in c:
   I=zh_name(e,A);B=*e[2:8],HQ(I)if I else None;F=L.setdefault((e[1],e[0]),set())
   if B not in F:F.add(B);g.append([*e,C,I])
 if any(f.get(BH)for f in l):m=min(f[Ae]for f in l)
 z={}
 for e in HS(g,key=lambda x:(x[0],x[1])):b=_x(e[0]);z.setdefault(b,{BY:SCHEMA,HD:BI,GR:b,Ar:m,BD:l,B9:[]})[B9].append(e)
 return{BY:SCHEMA,Ar:m,BD:l,Cw:HL(g),Dd:D,Dc:sum(1 for r in g if r[9]),Ch:o,**({CB:h}if h else{}),**({B3:p}if p else{}),**({Ct:T}if(T:=[{Bh:f[Bh],Fk:(w-X).days}for f in l if f.get(C0)and(X:=A3(f.get(Ae),strict_z=True))])else{}),Ao:z,**({E3:dict(HS(n.items()))}if n else{})}
def main(argv=None):
 j=argparse.ArgumentParser();j.add_argument(DT,type=Path,default=OUTPUT);j.add_argument(BS,type=float,default=0.0);j.add_argument(FV,action=FG);a=j.parse_args(argv);d=max(a.if_older_than_hours,_q)if a.weekly else a.if_older_than_hours
 if d>0 and a.output.exists()and(g:=_8(lambda:(e:=_0(a.output.read_bytes()),m:=A3(e[Ar],strict_z=True),(cp.utc_now()-m).total_seconds()/3600 if m else 1000000000.0,(_w()[1]or{}).get(Bi)!=(e.get(Dd)or{}).get(Bi),e.get(BD)if _7(e.get(BD),HO)else[],e),None,(HP,HK,HV)))and(g[2]<d)and not g[3]and not any(_7(f,dict)and f.get(Bh)==AF and f.get(BH)==HO(_n)for f in g[4])and not g[5].get(B3):print(HW({BZ:CH,DK:round(g[2],1)}));return 0
 try:b=build(prev=_8(lambda:_0(a.output.read_bytes()),None,(HP,HK)))
 except IdentityShardError as l:print(HW({BZ:DG,Dm:HR(l)}));return 1
 if(c:=max(HL(dumps(s).encode())for s in b[Ao].values()))>1900000:print(HW({BZ:DG,Dm:f'{Cn}{c}'}));return 1
 AI(a.output,dumps(b).encode(),fsync_dir=False);i=[f for f in b[BD]if f.get(BH)];k=b.get(B3)or[];print(HW({BZ:'+'.join(n for n,o in((Cy,i),(D_,k))if o)or H4,Cw:b[Cw],Ao:HL(b[Ao]),DB:c,BD:{f[Bh]:f[B9]for f in b[BD]},**({Fn:{HB:i[0][Bh],Ae:i[0][Ae],C3:i[0][C3],Gc:i[0][C1]}}if i else{}),**({B3:k}if k else{})}));return 2 if i or k else 0
_r=Ai;SPARQL=Br;AS=Bn;_E=30*86400;AB=dict(_B.get(EW)or{});AZ=_B.get(FS,'');A9=_9(CJ);AL=_9(Ak);_X=_9(C6);AA=_9(Dv);SUFFIX_MARKET={s[1:]:m[EP]for s,m in cp.markets_registry().items()if s};AQ=lambda a:cp.within(urllib.request.urlopen(urllib.request.Request(a,headers={B_:_r,DE:DY}),timeout=120),lambda r:r.read());_C=lambda d:(c if A9.search(c:=a if A9.search(a:=AL.sub('',b).strip())else b)and HL(c)<=40 else None)if d and(b:=_X.sub('',html.unescape(AA.sub('',d))).strip())is not None else None;_V=lambda a,b:name_key(a,b)if A6.fullmatch(_4(b))else None
def _3():import ctypes as d;c=''.join(map(chr,range(19968,40870)));e=d.create_unicode_buffer(HL(c)+1);_J(d.windll.kernel32.LCMapStringEx(Gw,67108864,c,HL(c),e,HL(c),None,None,0)==HL(c),DV);return{ord(a):b for a,b in zip(c,e.value)if a!=b}
_S=_H(lambda:_0(OFFICIAL.read_text(CP)),{});S2T=_H(_3,{})|HR.maketrans(*_S.get(HH,('','')))
def to_traditional(a):
 a=a.translate(S2T)
 for w,r in _S.get(ER,{}).items():a=a.replace(w,r)
 return a
def name_key(b,a,suffix=''):
 a=A5(Fi,Gx,_4(a).rstrip(G7))
 if b==Ew and a.isdigit():a=a.lstrip(Gy).zfill(4)
 return f'{suffix if b in DC else b}:{a}'
row_key=lambda a:name_key(a[2],a[0],_F.get(HR(a[1]).upper(),'')[1:])
def listing_key(b):c,d,a=b.upper().rpartition(G7);return name_key(SUFFIX_MARKET[a],c,a)if d and a in SUFFIX_MARKET else name_key(Fg,b)
_A=company_news.GENERIC|HM(Ap.split())
def same_company(d,c):x,y=(HX(FP,unicodedata.normalize(H2,s).encode(Gr,Ga).decode().lower())for s in(d,c));a,b=([w for w in s if w not in _A]for s in(x,y));return any(HL(w)>1 for w in set(a)&set(b))or bool(a)and''.join(b).startswith(''.join(a))or bool(x)and x==y[:HL(x)]
def listings(c):a=[{k:v[D4]for k,v in b.items()}for b in _0(c(SPARQL+Bf+urllib.parse.quote(AZ%G6.join(Gh+i for i in AB))).decode())[Av][CW]];_J(HL(a)>=1000,f'{Ce}{HL(a)}',RuntimeError);return a
def _a1(f,c,h,j,d,b=None,seconds=420.0):
 a,l,k=0,object(),time.monotonic()+seconds
 for e in f:
  if(g:=c.get(e))and j-g.get(H9,0)<_E:continue
  if a>=d or time.monotonic()>k:break
  i=A8(lambda:_0(h(AS+An+urllib.parse.quote(e)).decode()).get(Gt,{}).get(EL),l)
  if i is not l:
   c[e]={Fw:AA.sub('',i or'').strip()or None,H9:j};a+=1
   if b and a%200==0:b(c)
   time.sleep(0.05)
 return a
def _s(f=OFFICIAL):
 a={}
 for e in _0(Path(f).read_text(CP))[C2]:d,b,c,g=_V(e[EP],e[BI]),_C(e[E2])or e.get(ET)==H1 and e[E2][:40],HR(e.get(ET)or CV),HR(e.get(FF,''));_J(bool(d and b and g.startswith(Fq)and(c in CF)and(c!=BV or g.startswith(CN))),f'{Cf}{e.get(BI)}');a[d]=[b,c]
 return a
A0,_v,A2,A1={},{},{},{}
def _k(u):return{listing_key(s):[v[HE],H1]for s,v in(((A4(u)or{}).get(G2)or{}).get(C2)or{}).items()if _7(v,dict)and _7(v.get(HE),HR)and v[HE]}
_c=lambda p:_H(lambda:cp.stat_memo(Path(p).parent/CD,A0,8,_k,{}),{})or{};_ky=lambda p:{k:HO(v)for k,v in _c(p).items()}
def _j(q):
 c,a=set(),{}
 for d in _0(q.read_bytes())[Ao].values():
  for r in d[B9]:
   b=row_key(r);c.add(b)
   if HL(r)>=10 and r[9]:a.setdefault(b,[]).append(HO(r[9]))
 return HM(c),{k:v[0]for k,v in a.items()if all(n==v[0]for n in v)}
_o=lambda q:{k:v[:2]for k,v in _0(q.read_bytes())[C2].items()if _7(v,HO)and v and _7(v[0],HR)and v[0].strip()}
def names_for(a,identity_path=None,names_path=None,official_path=None):
 d={s:listing_key(s)for s in a};b=HP,HK,HV,HT,AttributeError;c,f,h=Path(identity_path or OUTPUT),Path(names_path or A7),Path(official_path or OFFICIAL);i,io=_H(lambda:cp.stat_memo(c,_v,8,_j,(HM(),{})),(HM(),{}),b);j=_H(lambda:cp.stat_memo(f,A2,8,_o,{}),{},b);g=_H(lambda:cp.stat_memo(h,A1,8,_s,{}),{},b);e=_c(c);o={}
 for s,k in d.items():
  if v:=g.get(k)or io.get(k)or(None if k in i else j.get(k))or e.get(k):o[s]=HO(v)
 return o
def _c7(m=AQ,p=None,a=None,i=800,d=None,g=None):
 p=p or datetime.now(_d);a={}if a is None else a;o=listings(m);j=HS({r[Ds]for r in o if r.get(Ds)});q=_a1(j,a,m,p.timestamp(),i,g);l,f,e,u,w={},{},{},0,{}
 for r in o:
  if k:=_V(AB[r[GY].rsplit(Gj,1)[1]],r[CY]):
   t=r.get(Ds);c,v=(_C((a.get(t)or{}).get(Fw)),BV)if t else(None,BV);c,v=(c,v)if c else(_C(r.get(Fw)or r.get(Fp)),BU)
   if c:
    l.setdefault(k,set()).add((c,v))
    if r.get(GW):w.setdefault((k,c),set()).add(r[GW])
    if r.get('pub'):f.setdefault(k,set()).add(c)
 for k,h in l.items():
  b={n for n,s in h if s==BV}or{n for n,_ in h};b=b&f[k]if HL(b)>1 and HL(b&f.get(k,set()))==1 else b
  if HL(b)==1:n=next(iter(b));e[k]=[n,BV if(n,BV)in h else BU,*HS(w.get((k,n),()))]
  else:u+=1
 e.update(d if d is not None else _s());return{BY:Bu,Ar:p.strftime(Af),G4:[{Bh:CV,Cx:Aw},{Bh:BV,Cx:BK},{Bh:BU,Cx:BJ}],Dr:{Fr:HL(o),Ge:HL(j),Bp:q,C2:HL(e),DS:u},C2:dict(HS(e.items()))},a
_W=lambda b,a:atomic_write_bytes(b,dumps(a).encode(),fsync_dir=False);WIKIDATA_FEED=CQ;WIKIDATA_VENUES={k:HQ(v)for k,v in(_B.get(Dt)or{}).items()};WIKIDATA_QUERY=_B.get(E5,'');FEEDS[WIKIDATA_FEED]=SPARQL+Bf+urllib.parse.quote(WIKIDATA_QUERY%G6.join(Gh+q for q in WIKIDATA_VENUES));OPTIONAL_FEEDS.add(WIKIDATA_FEED);MINIMUM_ROWS[WIKIDATA_FEED]=500;_D[DM]={B_:_r,DE:Bv};_R=_9(Al,re.I);_F={v:m[BG]for m in cp.markets_registry().values()for v in m[Gg]};_L=HM(m[BG]for m in cp.markets_registry().values()if m[BG])
def _wd_ticker(f,e):a=f.strip().upper();b,c,d=a.rpartition(G7);a=b if c and G7+d in _L else a;return a.lstrip(Gy).zfill(4)if e is not None and e[1]==Ew and a.isdigit()else a
_G=lambda a:(_F.get(HR(a[1]).upper(),HR(a[1]).upper()),HR(a[0]).upper())
def parse_wikidata_listings(l):
 i=_0(l);c=(i.get(Av)or{}).get(CW)if _7(i,dict)else None;_2(_7(c,HO)and bool(c),CU);f={}
 for b in c:
  e={k:v[D4]for k,v in b.items()if _7(v,dict)and _7(v.get(D4),HR)}if _7(b,dict)else{};a=WIKIDATA_VENUES.get(e.get(GY,'').rpartition(Gj)[2]);d=_wd_ticker(e.get(CY,''),a);g=e.get(GW,'').strip()
  if a is None or not g or not A6.fullmatch(d)or _R.search(g):continue
  j=_1(e.get(Fw)or e.get(Fp));h=a[0],d
  if h not in f or g<f[h][4]:f[h]=[d,a[0],a[1],a[2],g[:300],j[:100]or None,Ab,a[3]]
 return[f[k]for k in HS(f)]
_Q={WIKIDATA_FEED,BA}
def _h(a):m={d[0]:d[4]for h,c in a if h.get(Bh)==BX for d in c};return[(h,[[*d[:5],d[5]or m.get(d[0])if d[1]==EB else d[5],*d[6:]]for d in c])for h,c in a if h.get(Bh)!=BX]
def wikidata_fill_only(i):
 a=[e for e in i if e[0].get(Bh)not in _Q];g={_G(d)for _,c in a for d in c};b=[]
 for h,c in i:
  if h.get(Bh)in _Q:f=[d for d in c if _G(d)not in g];b.append(({**h,B9:HL(f)},f))
 return a+b
def _d1(g=None):
 p=argparse.ArgumentParser()
 for k,n in(DT,{Db:Path,Cu:A7}),(BS,{Db:float,Cu:0.0}),(Ec,{Db:int,Cu:800}):p.add_argument(k,**n)
 a=p.parse_args(g);j=datetime.now(_d);b=_H(lambda:c if _7(c:=_0(_m.read_text(CP)),dict)else{},{},(HP,HK))
 def m():e=_0(a.output.read_text(CP));return(j-datetime.strptime(e[Ar],Af).replace(tzinfo=_d)).total_seconds()/3600,e.get(Dr,{}).get(Bp,0)>=a.max_parse
 f,d=_H(m,(None,False),(HP,HK,HV,HT))
 if f is not None and f<a.if_older_than_hours and not d:print(HW({BZ:CH,DK:round(f,1)}));return 0
 try:h,b=_c7(p=j,a=b,i=a.max_parse,g=lambda v:_W(_m,v))
 except HU as i:print(HW({BZ:DG,Dm:f'{type(i).__name__}: {HR(i)[:160]}'}));return 1
 for l,w in(_m,b),(a.output,h):_W(l,w)
 print(HW({BZ:H4,**h[Dr]}));return 0
if __name__==Fj:sys.exit(_d1(sys.argv[2:])if sys.argv[1:2]==[Er]else main())
