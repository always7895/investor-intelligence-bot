#!/usr/bin/env python3
_7=isinstance;import argparse,calendar,functools,html,http.client,inspect,json,math,os,re,sqlite3,subprocess,sys,time,urllib.error,urllib.parse,urllib.request,xml.etree.ElementTree as ET;from collections import Counter;from datetime import date,datetime,timedelta,timezone;from pathlib import Path;from urllib.parse import urlparse;ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT/'scripts'));import company_news,source_silence,core_primitives as cp,ranking_write_policy as sec_lock,v342_cadence as cadence;_PC=cp.py_cat();ck,cm,db,dn=timedelta,enumerate,frozenset,sorted
if 1:_i,_k,_u,dT,gp,ln,kK,kM,lF,lb,_ak,k5,kY,lu,k3,lc,kZ,lo,_at,_au,_av,lh,lv,lm,lA,lG,lY,lL,lx,lM,lH,lN,lZ,kV,l0,lO,_aM,lB,mF,lI,lJ,_aR,lP,mh,l1,lQ,mi,l2,l3,l4,mj,l5,l6,mm,_be,l7,_bg,l8,mG,mH,lK,mn,mI,lR,mJ,nc,_br,nv,mK,mS,mT,mL,_bx,nd,mo,ne,ny,nz,l9,mU,mM,mV,mW,_bK,lS,mN,mr,mX,nf,nA,ng,mO,nB,nh,ni,nj,oM,nk,n3,nl,l_,ms,nC,n4,nD,oN,n5,oO,nE,pW,nF,mY,nG,nH,nI,mZ,m0,nJ,lT,nK,mu,nL,n6,oP,nM,nN,nO,nP,n7,n8,oQ,n9,n_,oa,ob,oc,od,pX,oe,og,oh,oi,nQ,nR,oj,pY,ol,nS,nT,om,oo,op,ot,_dm,m1,ou,ov,ow,pZ,ox,oy,nU,oz,oA,oR,oS,oT,oU,oV,oB,oW,oX,oY,p0,oZ,o0,o1,o2,o3,o4,o5,oC,mv,oD,nn,o6,oE,o7,o8,o9,o_,nV,pa,pb,pc,pd,_en,pe,pf,nq,pg,ph,m2,nW,pi,pj,pk,pl,pm,pn,po,pp,pq,pr,p4,p5,p6,p7,p8,p9,p_,qa,qb,qc,qd,pu,qe,qf,qg,qh,oF,qi,qj,qk,ql,qm,qn,oG,pw,qp,qq,qr,qt,qu,qv,qw,qx,py,pz,qy,qz,qA,pA,qB,qC,qD,qE,qF,qG,qH,qI,pB,qJ,qK,oH,pC,qL,qM,kI,kL,k1,nX,m3,m4,m5,_f,_o,_p,_t,_0,_1,_2,_3,_4,_5,_6,aW,aX,aY,aZ,a_,ba,bb,bc,be,bf,bg,bh,bi,bj,bk,bl,bm,bn,bo,bp,bq,br,bu,bv,bw,bx,bz,bA,bB,bC,bD,bE,bF,bG,bH,bI,bJ,bK,bL,bM,bN,bO,bP,bQ,bR,bS,bT,bU,bV,bW,bX,bY,bZ,b6,b7,b_,cb,cc,cd,ce,cg,ci,cj,cn,cq,cr,ct,cu,cv,cw,cx,cy,cz,cA,cB,cC,cD,cE,cF,cG,cH,cI,cJ,cK,cL,cM,cN,cO,cP,cQ,cR,cS,cT,cU,cV,cW,cX,cY,cZ,c4,c5,c6,c7,c8,c9,c_,da,dd,de,df,dg,dh,di,dj,dl,dm,do,dq,dr,du,dw,dx,dz,dA,dB,dC,dD,dE,dF,dG,dH,dI,dJ,dK,dL,dM,dN,dO,dP,dQ,dR,dS,dU,dV,dW,dX,dY,dZ,d0,d1,d2,d3,d4,d5,d6,d7,d8,d9,d_,ea,eb,ec,ed,ee,ef,eg,eh,ei,ej,ek,em,en,eo,ep,es,et,ev,ew,ey,ez,eA,eB,eC,eD,eE,eF,eG,eH,eI,eJ,eK,eL,eM,eN,eO,eP,eQ,eR,eS,eT,eU,eV,eW,eX,eY,eZ,e0,e1,e4,e5,e7,e8,fb,fc,fd,fe,ff,fg,fj,fo,fq,fr,ft,fu,fv,fw,fy,fz,fA,fB,fC,fD,fE,fF,fG,fH,fI,fJ,fK,fL,fM,fN,fO,fP,fQ,fR,fS,fT,fU,fV,fW,fX,fY,fZ,f0,f1,f2,f3,f5,f6,f7,f8,f9,f_,ga,gb,gc,gd,ge,gf,gg,gh,gi,gj,gk,gl,gm,gn,gq,gr,gs,gt,gv,gw,gx,gy,gz,gA,gB,gC,gD,gE,gF,gG,gH,gI,gJ,gK,gL,gM,gN,gO,gP,gQ,gR,gS,gT,gU,gV,gW,gX,gY,gZ,g0,g1,g2,g3,g4,g5,g6,g7,g8,g9,g_,ha,hb,hc,he,hf,hg,hh,hi,hj,hk,hl,hm,hn,ho,hp,hq,hr,hs,ht,hu,hv,hw,hx,hy,hz,hA,hB,hC,hD,hE,hF,hG,hH,hI,hJ,hK,hL,hM,hN,hO,hP,hQ,hR,hS,hT,hU,hV,hW,hX,hY,hZ,h0,h1,h2,h3,h4,h5,h6,h7,h8,h9,h_,ia,ib,ic,ie,ig,ih,ii,ij,ik,il,im,io,ip,iq,iu,iv,iw,iy,iz,iA,iB,iC,iD,iE,iF,iG,iH,iI,iJ,iK,iL,iM,iN,iO,iP,iQ,iR,iS,iT,iU,iV,iW,iX,iY,iZ,i0,i1,i2,i3,i4,i5,i6,i7,i8,i9,i_,ja,jb,jc,jd,je,jf,jg,jh,ji,jj,jk,jl,jm,jn,jo,jp,jq,jr,js,jt,ju,jv,jw,jx,jy,jz,jA,jB,jC,jD,jE,jF,jG,jH,jI,jJ,jK,jL,jM,jN,jO,jP,jQ,jR,jS,jT,jU,jV,jW,jX,jY,jZ,j0,j1,j2,j3,j4,j5,j6,j7,j8,j9,j_,ka,kb,kd,ke,kf,kg,kh,ki,kj,kk,km,kn,ko,kq,kr,kt,ku,kx,ky,kz,kA,kB,kC,kD,kE=_PC['ch_vc']
kP=lambda:__import__('build_price_shards');ld=lambda:__import__('global_universe');_ac,k4,kN,m6,lC,m7,_ed,mw,nY,mx,mP,qN,qO,pD,pE,oI,pF,qP=sec_lock.SecLockBusy,re.fullmatch,re.compile,cp.safe_read_json,re.search,math.isfinite,re.sub,timezone.utc,cp.sha256_hex,cp.req,cp.parse_iso_day,cp.read_bounded_stream,cp.pos_float,cp.utc_iso,cp.try_do,cp.finite_float,cp.throw,html.unescape;CIK=iy;SUBMISSIONS=f'https://data.sec.gov/submissions/CIK{CIK}.json';TICKERS=ROOT/ox/mN/'v21'/n7;CUSIP_MAP=ROOT/m0/c5;rr=ROOT/m0/cv;_e1='SC 13D',jB,'SC 13G',jC,hp,gh,hq,gi;ru=.25;rv=.5;rx='3','3/A','4',eB;qQ=20;_j0='P','S';ry=.005;STALE_13F_DAYS=200;rz=24*1024*1024;rA=kN(aW);lU=time.monotonic;m8=lambda d:d.date().isoformat();nZ=lambda a:dn(a.values(),key=lambda r:r[lb]);oJ=OSError,ValueError;md=http.client.HTTPException,OSError,ValueError;kW=date.fromisoformat;D3,D4,D5=cp.safe_parse_xml,subprocess.TimeoutExpired,urllib.error.HTTPError;D0,D1,D2=json.loads,cp.canonical_day,http.client.HTTPException
def normalize(name):a=_ed(iE,' ',name.lower().replace('&',' and '));return _ed(nM,' ',rA.sub(' ',a)).strip()
def ticker_index(path=TICKERS):
 a=D0(path.read_text(mG));c=a[pl];b={}
 for f in a[ox]:
  d=dict(zip(c,f));e=normalize(str(d[k3]))
  if e and e not in b:b[e]=str(d[_ak])
 return b
def qR(d,b):
 c=normalize(d)
 if not c:return
 return b[c]if c in b else next((v for k,v in b.items()if normalize(k)==c),None)if len(b)<64 else None
def kX(k):
 i=[]
 for h in k.iter():
  if _c4(h.tag).lower()==jk:
   e=lambda j:next((f.text or''for f in h.iter()if _c4(f.tag).lower()==j.lower()),'');g,d=float(e(lI).replace(',','').strip()),float(e(jA).replace(',','').strip());b=e(ky).strip().upper()or None;a=e(hn).strip().upper()or'SH';mx(all(m7(c)and c>=0 for c in(g,d))and b in(None,'PUT',i7)and a in('SH',gW),de);i.append({mF:e(qD).strip(),k5:e(k5).strip().upper(),lP:g,lo:d,l4:b,pe:a})
 return i
def parse_info_table(a):return kX(D3(a))
_S=lambda a:not a[l4]and a.get(pe,'SH')!=gW
def _c0(a):
 a=(a or'').strip().upper()
 if len(a)!=9 or not a[8].isdigit():return False
 d=0
 for i,c in cm(a[:8]):
  if c.isdigit():b=int(c)
  elif'A'<=c<='Z':b=ord(c)-55
  elif c in'*@#':b=36+'*@#'.index(c)
  else:return False
  if i%2==1:b*=2
  d+=b//10+b%10
 return int(a[8])==(10-d%10)%10
_i2=lambda a:D0(a.read_text(mG))
def load_cusip_map(path=CUSIP_MAP):
 a=dict(_i2(path)[mZ])
 for b in a:
  if not _c0(b):pF(ValueError(f'LEOPOLD_CUSIP_MAP_INVALID: {b}'))
 return a
rB=lambda a=rr:list(_i2(a)[pm])
def rC(e,c,f,b):
 if not _c0(c):return None,fB
 d=b.get(c)
 if d is not None:a=d.get(_ak);return(a,jm)if a else(None,fB)
 a=qR(e,f);return(a,'NAME')if a else(None,fB)
_l2=lambda root:None if root is None else next((' '.join((a.text or'').upper().split())for a in root.iter()if _c4(a.tag).lower()==hi and(a.text or'').strip()),None)
def rD(e):
 if e is None:return
 a={}
 for d in e.iter():
  c=_c4(d.tag).lower()
  if c in(bW,bX,bo)and c not in a:a[c]=(d.text or'').strip()
 b=my(a.get(bW));f=my(a.get(bX));return{mZ:None if b is None else int(b),lI:f,mm:a.get(bo,'').lower()in(fJ,'1','yes')}
def rE(e,a):
 if a is None or a[mZ]is None or a[lI]is None or a[lI]<0 or a[lI]==0 and a[mZ]!=0:return{nE:None,nH:None,mm:bool(a and a[mm]),_i:oa}
 b=len(e)==a[mZ];c=abs(sum(f[lP]for f in e)-a[lI])<=ry*a[lI];d=nD if not(b and c)else oS if a[mm]else pb;return{nE:b,nH:c,mm:a[mm],_i:d}
rF=nD,oa,oS,pb
def _l(b):
 if not b:return{nE:None,nH:None,mm:False,_i:oa}
 def a(key):d=[c[key]for c in b];return None if any(e is None for e in d)else all(d)
 return{nE:a(nE),nH:a(nH),mm:any(c[mm]for c in b),_i:min((c[_i]for c in b),key=rF.index)}
_c4=lambda a:a.rsplit('}',1)[-1];my=lambda b:cp.try_call(lambda:(a:=float(str(b).replace(',','').strip()),a if m7(a)and a>=0 else None)[-1],None,(TypeError,ValueError))
def nu(a):
 a=(a or'').strip();b=k4(_PC['ssv'],a)
 if b:a=f'{b.group(3)}-{b.group(1)}-{b.group(2)}'
 return cp.try_call(lambda:kW(a).isoformat()if k4(qe,a)else None,None,ValueError)
def qS(g,a):b=_ed(nM,' ',_ed(pg,' ',g));e=lC(_PC['ssw'],b,re.I);a[k5]=e.group(1).upper()if e else None;f=lC(_PC['ssx'],b,re.I);a[lA]=nu(f.group(1))if f else None;d=lC(_PC['ssy'],b,re.I);a[lo]=my(d.group(1))if d else None;c=lC(_PC['ssz'],b,re.I);a[mI]=my(c.group(1))if c else None;return a
lD=lambda c,b:next((a.text.strip()if(a.text or'').strip()else next(((d.text or'').strip()for d in a if _c4(d.tag)==lI),'')for a in c.iter()if _c4(a.tag)==b),'');mz=kN(bq);mA=kN(iz);mB=kN(be);mC=lambda s:bool(mz.search(s)or any(not mB.search(s[:m.start()])for m in mA.finditer(s)))
def _c7(g):
 c=D3(g);e=[];o=[]
 for b in c.iter():
  if _c4(b.tag)==gv:
   if d:=lD(b,ij):e.append(d)
   if n:=lD(b,hJ):o.append(normalize(n)or n.strip().upper())
 h=(f'{int(e[0]):010d}'if e[0].strip().isdigit()else e[0].strip())if e else(o[0]if o else'');i=lD(c,hK).strip()[:40];j=lD(c,jw).strip().lower()in('1',fJ,'y','yes')or bool(i);k={q.attrib.get(bi,''):(q.text or'')for q in c.iter()if _c4(q.tag)==jQ};l=' '.join(k.values());a=[]
 for b in c.iter():
  if _c4(b.tag)==_PC['stt']:
   f=[q.attrib.get(bi,'')for q in b.iter()if _c4(q.tag)==i9];m=' '.join(k.get(x,'')for x in f)if f and any(x in k for x in f)else l;a.append({mr:nu(lD(b,gc)),l_:lD(b,ge).upper(),lo:my(lD(b,fe)),o5:my(lD(b,_PC['sva'])),pq:lD(b,_PC['svp']).upper(),'px':my(lD(b,_PC['svb'])),df:mC(m)})
 return{kL:lD(c,_PC['suc']).upper(),mF:lD(c,qI),gj:e,hr:h,dK:j,es:i,hs:lD(c,i_).lower()in('1',fJ),pz:a}
def rG(a):
 for b in a:
  try:
   if int(b)==int(CIK):return True
  except ValueError:pass
 return False
def rH(b):
 a=[c for c in b if c[l_]in _j0 and c[o5]is not None and c[mr]]
 if not a:return None,None
 if len({c[pq]for c in a})>1:
  a=[c for c in a if c[pq]=='D']
  if not a:return None,None
 d=max(range(len(a)),key=lambda i:(a[i][mr],i));return a[d][o5],a[d][mr]
def currency(g,*,small_book,regimes,event,recon_mismatch=False):
 c=1.;b=[]
 if small_book:c*=ru;b.append(iQ)
 e=(event or{}).get(lA)or(event or{}).get(dT)or'';a=(event or{}).get(lo);f=event is not None and a is not None and g[l9]>0
 for d in regimes:
  if not(f and e>=d[mr]):c*=float(d[nJ]);b.append(kk+d[bi])
 if event is not None:
  if f:c*=min(1.,a/g[l9]);b.append(f"EVENT_{event['form']}_{event['filed']}")
  elif a is None:b.append(eh)
 if recon_mismatch:c*=rv;b.append(nD)
 return c,b
def _C(e):f=kM,k1,lO,oC;mx(not(not _7(e,dict)or not all(_7(e.get(d),list)for d in f)or len({len(e[d])for d in f})!=1),dl);a={d:list(e[d])for d in f};c=e.get(mJ,['']*len(a[kM]));mx(not(not _7(c,list)or len(c)!=len(a[kM])),c8);a[mJ]=list(c);b=e.get(n4,['']*len(a[kM]));mx(not(not _7(b,list)or len(b)!=len(a[kM])or not all(_7(g,str)for g in b)),cx);a[n4]=list(b);return a
def _y(c,j):
 f={};g={}
 for i,h in cm(c[kM]):
  d=nu(c[lO][i]);mx(not d is None,cP)
  if not kW(d)>j and not h not in(pr,nS):
   b=nu(c[oC][i]);mx(not(b is None or b[5:]not in(em,en,eo,ep)or b>d),cA);a=c[k1][i];_G(a);e=a,d,b,h
   if a in g:mx(not g[a]!=e,cX)
   else:g[a]=e;f.setdefault(b,[]).append(e)
 return f
def stale_quarter(period,now):b=(now.date()-kW(period)).days;a=b>STALE_13F_DAYS;return{mS:period,jD:b,gk:STALE_13F_DAYS,nJ:0. if a else 1.,_i:gX if a else eK,iF:fj,l3:_PC['st9']if a else _PC['sta']}
qT=dY;pG=8.;DEFAULT_SEC_RPS=6.5;_s=250;SEC_TICKERS_URL=bh;SEC_TICKERS_EXCHANGE_URL=bc;rI=a_;_q=bg;rJ=32*1024*1024;_a4=4*1024**3;_L=30.;SEC_LOCK_WAIT_SECONDS=60.;_i7=db((nh,o0));rK=ek;rL=nc,oN,nG,lM;_b0=(cadence.COLLECTOR_TASK_LIMIT_MINUTES-5)*60.;DEGRADED_RETRY_HOURS=24.;rM=2.;_h9=250;_d9=800;_Y=3;rN=40000;rO=8;rP=90;lV=(cp.safe_read_json(Path(__file__).resolve().parents[1]/bA)or{}).get(h5)or{};rQ={k:tuple(tuple(x)for x in v)for k,v in(lV.get('rights')or{}).items()};_a=dict(lV.get(j8)or{});COLLECTOR_ORDER=tuple(_PC['stb'].split());rR=kN(_PC['ss7']);rS=kN(dZ);_j4=3;rT=200;_h0=3;_g9=7;_a5=6.;_a1=7.;rU=400;_z=3;rV='10-K',j4,'10-KT','10-K/A';_b5=400;rW=9e2;rX=.6;_M=150;_V=7;rY=100;_U=1000;_g7=1.;NONSEC_MAX_STORED_SYMBOLS=45000;_a6=200;NONSEC_FUND_BATCH_PER_RUN=150;rZ=3e2;COLLECTOR_SAFE_STOP_SECONDS=1650.;_I=25;GLOBAL_PRICES_ROSTER_SEED=200;TASK_STOP_SECONDS=2280.;POST_STEP_MIN_SECONDS=180.;r0=3e2;LEOPOLD_13F_MAX_REQUESTS=400;r1=4.;r2=6.;_d2=120.;SEC_FILINGS_MAX_REQUESTS=800;_c1=3;_W=lambda:cp.utc_now(floor_sec=True);_iso=pD;_n=lambda r:cp.parse_utc_iso(r,strict_z=True);_canon_bytes=cp.canon_bytes;_F=nY;_b=cp.assert_inside;atomic_write_bytes=cp.atomic_write_bytes;_req=mx;atomic_write_json=lambda p,v:cp.atomic_write_json(p,v,newline=True);companyfacts_cache_dir=lambda root:Path(root).resolve().parent/rK/lv;_rj=cp.rjson;_try=lambda a,default=None,exc=(OSError,ValueError,KeyError,TypeError):pE(a,default,exc);r3=lambda a,cache_dir:(lambda b:(_req(b!=a and a not in b.parents,du),b)[1])(Path(cache_dir).resolve()if cache_dir is not None else companyfacts_cache_dir(a))
class _d(urllib.request.HTTPRedirectHandler):
 def __init__(self,check):self._check=check;return
 def redirect_request(self,b,d,code,c,headers,a):
  if callable(self._check):self._check(a)
  else:raise ValueError(self._check)
  return super().redirect_request(b,d,code,c,headers,a)
pH=lambda:kP()._ctx();_h2=lambda*a:urllib.request.build_opener(urllib.request.HTTPSHandler(context=pH()),*a)
def pI(a,*,b,d,c,f=45.,h=None):
 from core_primitives import sec_identity_headers;e=sec_identity_headers();g=_h2(_d(b))
 def i(j):
  a(urlparse(j))
  if h is not None:time.sleep(h)
  return cp.within(g.open(urllib.request.Request(j,headers=e),timeout=f),lambda r:qN(r,c,err=d,exc_cls=ValueError))
 return i
def r4(h,f,p,*,g=_a4,b=_L,l=db()):
 n=dn(((k.stat().st_mtime,k.stat().st_size,k,m.group(1))for k in Path(h).iterdir()if(m:=rS.fullmatch(k.name))and k.is_file()and not k.is_symlink()),key=lambda r:r[0]);j=p.timestamp();i=[];a=0;c=0
 for o in n:
  d=o
  if j-d[0]>b*864e2:d[2].unlink();f.pop(d[3],None);a=a+1
  else:i.append(d)
 e=sum(r[1]for r in i)
 for d in i:
  if e<=g:break
  if d[3]not in l:d[2].unlink();f.pop(d[3],None);e-=d[1];c+=1
 return{h6:a,ht:c,hu:max(e,0)}
r5=lambda a:type(a).__name__+(':'+m if(m:=cadence.sanitize_text(a))else'')
def cache_path(root,name):_req(rR.fullmatch(name),ci);return _b(root,Path(root)/i4/name/ib)
def write_stamped_cache(root,name,d,*,now=None,max_age_hours=None,source_meta=None):_req((a:=float(max_age_hours if max_age_hours is not None else _a.get(name,{}).get(ln,24.)))>0,dA);b=cache_path(root,name);c=_F(_canon_bytes(d));atomic_write_json(b,{l5:qT,_k:name,n5:_iso(now or _W()),ln:a,oY:c,lh:d,**({'meta':source_meta}if source_meta is not None else{})});_try(lambda:kQ(b,c,li(b),True),None,OSError);return b
pJ={};li=lambda h:(lambda t:f'{t.st_size} {t.st_mtime_ns}')(h.stat())
def kQ(h,s,t,a=False):
 if a:h.with_name(h.name+gF).write_text(f'{t} {s}',hA);pJ[str(h)]=t,s;return True
 return pJ.get(str(h))==(t,s)or _try(lambda:h.with_name(h.name+gF).read_text(hA)==f'{t} {s}',False,(OSError,UnicodeError))
def r6(j,i,k,b,f):
 if not(h:=cache_path(j,i)).is_file():return
 t=li(h)
 if not _7(d:=_rj(h),dict)or d.get(l5)!=qT or d.get(_k)!=i or lh not in d or(g:=_n(d.get(n5)))is None or not _7(a:=d.get(ln),(int,float))or _7(a,bool)or a<=0:return
 c=float(a)if b is None else min(float(a),float(b));e=((k or _W()).astimezone(mw)-g).total_seconds()
 if c<=0 or not f and(e<-300 or e>max(0.,c*36e2-120.))or not _7(s:=d.get(oY),str):return
 if kQ(h,s,t):return d
 if s!=_F(_canon_bytes(d[lh])):return
 if li(h)==t:_try(lambda:kQ(h,s,t,True),None,OSError);pJ[str(h)]=t,s
 return d
load_fresh_cache=lambda root,a,now=None,*,max_age_hours=None,ignore_age=False,merge_shards=True:si(root,a,_try(lambda:r6(root,a,now,max_age_hours,ignore_age),None,(OSError,ValueError,TypeError,KeyError,UnicodeError)),merge_shards);_e2=lambda root,a:cache_path(root,gw)if a==lZ else _b(root,Path(root)/bH);r7=lambda c,a=0.,b=15.:(lambda f,e:any(0.<(e+ck(days=d,hours=h)-f).total_seconds()<b*60. for d in(0,1)for h in cadence.UTC_SLOTS))(cadence.utc(c)+ck(seconds=max(0.,a)),(cadence.utc(c)+ck(seconds=max(0.,a))).replace(hour=0,minute=0,second=0,microsecond=0));_w=lambda a,f,d,b=None,*,g=None:(lambda c:(a.__setitem__(0,c)if _7(a,list)and a[0]is None else None,(e:=c-(a[0]if _7(a,list)else a))>=COLLECTOR_SAFE_STOP_SECONDS or b is not None and c>=b or r7(f,e))[1])(d()if g is None else g);_O=lambda err:_7(err,D5)and err.code==429 or getattr(err,l_,None)==429 or _7(err,RuntimeError)and'429'in str(err);stall_next=lambda d,now,c,b,e:(lambda p:(lambda a:{oZ:a+1 if c>0 else a if e else 0,lu:b,ob:p.get(ob)if p.get(lu)==b and _n(p.get(ob))else _iso(now)})(int(p.get(oZ)or 0)))(d if _7(d,dict)else{});fail_reason=lambda err:(f'HTTP_{err.code}',not(400<=err.code<500 and err.code not in(403,429)))if _7(err,D5)else(r5(err),_7(err,OSError));fail_record=lambda fails,key,d,c,now:(lambda a,b:(fails.__setitem__(key,{kI:d,nL:b.get(nL,a),ms:a,lS:int(b.get(lS)or 0)+1,ov:c}if _7(b,dict)and str(b.get(kI)).split(':',1)[0]==d.split(':',1)[0]else{kI:d,nL:a,ms:a,lS:1,ov:c}),[fails.pop(k,None)for k in dn(fails,key=lambda k:(not fails[k].get(ov,True),str(fails[k].get(ms))))[:max(0,len(fails)-rT)]]))(m8(now),fails.get(key))and None;_T=lambda a:_7(a,dict)and int(a.get(lS)or 0)>=_h0 and not a.get(ov,True);EXPIRY_FILES=bC,bE,bL,c6
def expiry_lines(root,today,days=60):
 a=[]
 for c in EXPIRY_FILES:
  e=Path(root)/m0/c;h={}
  if not e.is_file():continue
  try:
   i=json.loads(e.read_text(mG))
   for j in[*(i.get(nR)or i.get(mZ)or[]),*([{bi:_PC['svq'],_PC['svc']:__import__('nonus_events').AFM_REVIEW_ENDS}]if c.startswith(im)else[])]:
    if j.get(_PC['srm'])is False:continue
    k=cp.parse_iso_day(j.get(_PC['svc'])or j.get(ei))
    if k and(k-today).days<=days:h.setdefault(k,[]).append(j.get(bi)or j.get(cN))
  except(OSError,ValueError,TypeError,AttributeError):a.append(f'EXPIRES unreadable {c}');continue
  a+=[f"EXPIRES {m}:d={(m-today).days}:n={len(n)} {' '.join(map(str,n))}"for m,n in dn(h.items())]
 for c,b,f in((cp.LEAD_GRAPH_REL.name,_PC['stc'],lambda d:[x[kr]for x in d['links']if x.get('status')!=io]),(bS,_PC['std'],lambda d:[d[f9]])):
  e=Path(root)/m0/c
  if not e.is_file():continue
  try:g=[date.fromisoformat(x)+ck(cp.LINK_HALF_DAYS)for x in f(json.loads(e.read_text(mG)))]
  except(OSError,ValueError,TypeError,KeyError,AttributeError):a.append(f'EXPIRES unreadable {c}');continue
  a+=[f'EXPIRES {m}:d={(m-today).days}:n={g.count(m)} {b}'for m in dn(set(g))if(m-today).days<=days]
 return a
def stale_lines(root,now):p=Path(root)/oA;return[*pK(root,now),*expiry_lines(root,now.date()),*([f'STALE active_pool: generated {g}']if p.is_file()and(g:=cp.pool_stale(cp.safe_read_json(p),now))else[]),*(f"STALE {k.partition('/')[2]}: {w} since {d}"for k,(w,d)in source_silence.silent(root,now).items())]
def pK(root,now):return[]if not _7(b:=(a:=(load_fresh_cache(root,lv,now,ignore_age=True)or{}).get(lh)or{}).get(et),dict)else[*([f"STALE sec_companyfacts: failed > 0 for {b['failed_streak']} consecutive runs"]if int(b.get(oZ)or 0)>=_j4 else[]),*([f"STALE sec_companyfacts: PIT records unchanged at {b.get('records')} of {a.get('universe_count')} for {_a5:g} h or more"]if(c:=_n(b.get(ob)))and(now-c).total_seconds()>=_a5*36e2 and int(b.get(lu)or 0)+int(a.get(p9)or 0)<int(a.get(oX)or 0)else[])]
_B,r8,_e=lambda target,now,hours,allow_future=False:(a:=_try(lambda:_n(_rj(target).get(_be)),None,oJ))is not None and(-3e2 if allow_future else 0.)<=(now-a).total_seconds()<hours*36e2,lambda root,a,now:load_fresh_cache(root,a,now,merge_shards=False)is not None if a not in(lZ,lG)else _B(_e2(root,a),now,_a[a][ln],allow_future=True),lambda root,b,now,a:a>0 and load_fresh_cache(root,b,now,max_age_hours=a,merge_shards=False)is not None
class SecRateLimiter:
 def __init__(self,max_rps=DEFAULT_SEC_RPS,*,clock_fn=lU,sleep_fn=time.sleep):_req(not _7(max_rps,bool)and _7(max_rps,(int,float))and 0<max_rps<=pG,p8);self.max_rps,self.min_interval,self._clock,self._sleep,self._last_at,self.requests=float(max_rps),1./float(max_rps),clock_fn,sleep_fn,None,0
 def acquire(self):
  b=self._clock();a=0.
  if self._last_at is not None and(c:=self.min_interval-(b-self._last_at))>0:self._sleep(c);a=c;b=self._clock()
  self._last_at=b;self.requests+=1;return a
def r9(b):
 import winreg
 with winreg.OpenKey(winreg.HKEY_CURRENT_USER,ic)as a:v=winreg.QueryValueEx(a,b)[0]
 return v if _7(v,str)and v else None
def _N():
 a=dict(os.environ)|{'PYTHONUTF8':'1','PYTHONDONTWRITEBYTECODE':'1'}
 for b in'SEC_CONTACT_EMAIL','SEC_CORE_USER_AGENT','SEC_USER_AGENT':
  if not a.get(b)and(c:=_try(lambda v=b:r9(v),None,(ImportError,OSError,ValueError))):a[b]=c
 return a
_g=lambda a,cwd,timeout,env:subprocess.run(a,cwd=str(cwd),stdout=subprocess.PIPE,stderr=subprocess.PIPE,encoding=mG,errors=_bg,timeout=timeout,env=env,creationflags=cp.ABOVE_NORMAL).returncode
def _v(b,n,d,f,l,g,a,*,k,i):
 j=_a[d];c=False
 if d==nc and not i and(m:=b/m0/dg).is_file():import industry_rotation as ir;p=_old_payload(b,d,n);c=not _7(p,dict)or p.get(ha)!=ir.config_sha256(ir.load_config(m))
 if d==nG:c=any(k.startswith(km)for k in _old_payload(b,d,n).get(m1)or())
 if not i and not c and _e(b,d,n,j[lF]):return{_k:d,_i:lm}
 e=_b(b,b/f);e.parent.mkdir(parents=True,exist_ok=True)
 if(o:=k([sys.executable,cT,str(b/kz/l),*g,n8,'0',ol,str(e)],b,int(j[_at]),_N()))!=0 or not e.is_file():return{_k:d,_i:kV,ea:o}
 h=_rj(e)
 if d==nc:atomic_write_bytes(_b(b,b/bz),e.read_bytes())
 write_stamped_cache(b,d,h,now=n,max_age_hours=j[ln],source_meta={ql:f});return{_k:d,_i:gp,**({a:len(h.get(a,{}if a==m1 else[]))}if a else{})}
collect_macro_industry=lambda root,now,*,runner=_g,force=False:_v(root,now,nc,bl,qb,(jl,),None,k=runner,i=force);_f1=lambda root,now,*,runner=_g,force=False:_v(root,now,oN,bm,qb,(_PC['sfg'],gY),pm,k=runner,i=force);_k2=lambda root,now,*,runner=_g,force=False:_v(root,now,nG,_o,dm,(iR,),m1,k=runner,i=force)
def _d5(d):
 import build_identity_shards as bis;c=_try(lambda:_rj(d),None)
 if not _7(c,dict):return[]
 a=[f for f in c.get(n6)or()if _7(f,dict)];b={str(f.get(bi))for f in a}|{str(f.get(o3))for f in a if f.get(o3)};b|={str(f)for f in[*(c.get(_PC['s12'])or()),*(c.get(ng)or())]};return dn(set(bis.FEEDS)-b-{kh})
def collect_identity_shards(root,now,*,runner=_g,force=False):
 import build_identity_shards as bis;k=_a[lM];e=load_fresh_cache(root,lM,now);c=_b(root,root/oz);a=_d5(c);z=_try(lambda:(_rj(c).get(nG)or{}).get(_2)!=(bis._w(root/_o,root/m0/dz)[1]or{}).get(_2),False);b=DEGRADED_RETRY_HOURS if bool(e and e[lh].get(pc))else k[lF]
 if not force and not a and not z and _e(root,lM,now,b):return{_k:lM,_i:lm}
 c.parent.mkdir(parents=True,exist_ok=True);j=0. if force or a or z else b;h=runner([sys.executable,cT,str(root/bZ),n8,str(j),ol,str(c)],root,int(k[_at]),_N())
 if h not in(0,2)or not c.is_file():return{_k:lM,_i:kV,ea:h}
 m=c.read_bytes();d=D0(m);i={l5:d.get(l5),_be:d.get(_be),lu:d.get(lu,0),qt:len(d.get(qt,{})),pc:(g:=h==2 or bool(d.get(ng))or d.get(pc)is True),ng:d.get(ng,[]),gS:_F(m)};write_stamped_cache(root,lM,i,now=now,max_age_hours=k[ln],source_meta={ql:oz})
 if not g:return{_k:lM,_i:gp,**({jp:a}if a else{})}
 if i[ng]:l=_PC['ste']if any(f.get(o3)for f in d.get(n6,[]))else gx;return{_k:lM,_i:l,kI:','.join(i[ng])}
 return{_k:lM,_i:d9}
def parse_sec_universe(i):
 e=D0(i.decode());_req(_7(e,dict)and not(_7(e.get(pl),list)and _7(e.get(ox),list)and not{_u,_ak,k3}.issubset(e[pl])),cO);a={}
 for g,b,h,d in cp.iter_sec_tickers(e):
  if g>0 and b:f=a.setdefault(g,{_u:g,kZ:[],k3:h,pd:d});b not in f[kZ]and f[kZ].append(b)
 return[a[c]for c in dn(a)]
_r=lambda:pI(lambda p:_req(p.scheme==ow and p.hostname in _i7 and p.port in(None,443)and not(p.username or p.password or p.fragment or p.query),qm),b=qd,d=p_,c=rJ)
def _old_payload(root,name,now):return p if(c:=load_fresh_cache(root,name,now,ignore_age=True))and _7(p:=c.get(lh),dict)else{}
oK=lambda root,b,max_rps,cache_dir:(lambda c,a:(_req(c.max_rps<=pG,p8),(a,r3(a,cache_dir),c))[1])(b or SecRateLimiter(max_rps=max_rps),Path(root).resolve());r_=lambda a,now:a.is_file()and 0<=(now-datetime.fromtimestamp(a.stat().st_mtime,mw)).total_seconds()<24*3600
def _Q(c,e,b,d,*,a=False):
 if r_(c,d):return True
 try:_req(parse_sec_universe(d:=b(e)),bF);atomic_write_bytes(c,d);return True
 except _ac:return False
 except md:
  if a and c.is_file():return True
  raise
def _fetch_retry(b,a,sleep_fn=time.sleep):return pE(lambda:b(a),lambda:(sleep_fn(1.),b(a))[-1],(http.client.IncompleteRead,http.client.RemoteDisconnected))
def _j(j,l,e,k,*,f=None,n='',d=None,c=None,g=False,a=None,h=time.sleep):
 def b(m):
  for i in 0,1:
   if f is not None and(a[kK]if a is not None else l.requests)>=f or d is not None and c is not None and c()>=d:pF(TimeoutError(n))
   if a is not None:a[kK]=a[kK]+1
   l.acquire()
   try:
    if g and not(urlparse(m).hostname or'').endswith(fI):return e(m)
    with sec_lock.sec_fair_access(j,wait_seconds=k):return e(m)
   except(http.client.IncompleteRead,http.client.RemoteDisconnected):
    if i:raise
    h(1.)
 return b
def collect_sec_companyfacts(root,now,*,fetch=None,limiter=None,batch_size=_s,max_rps=DEFAULT_SEC_RPS,item_ttl_hours=168.,cache_dir=None,cache_max_bytes=_a4,cache_max_age_days=_L,lock_wait_seconds=SEC_LOCK_WAIT_SECONDS,deadline=None,clock_fn=lU,force=None):
 _req(0<batch_size<=2000,dL);D,g,J=oK(root,limiter,max_rps,cache_dir);w=_b(g,g/l6);z=_b(g,g/oT);w.mkdir(parents=True,exist_ok=True);y=_j(D,J,fetch or _r(),lock_wait_seconds)
 if not _Q(z,SEC_TICKERS_URL,y,now,a=True):return{_k:lv,_i:lJ}
 _req(a:=parse_sec_universe(z.read_bytes()),bF);ab=cp;import build_identity_shards as sec_full_index;ac=ld();H=len(a);b2={it[_u]for it in a};a+=[{_u:c,kZ:[],k3:h[k3],pd:''}for c,h in dn(sec_full_index.load_cached(cache_path(D,lc).parent/o8,now.date()).items(),key=lambda kv:kv[1]['lf'],reverse=1)if c not in b2];C=_old_payload(root,lv,now);d=dict(C[l6])if _7(C.get(l6),dict)else{};G=C[mW]%len(a)if _7(C.get(mW),int)and C[mW]>=0 else 0;R=C.get(et);F=len(a);s=0;a2=_try(lambda:set(ab.symbols(D)),set);l=[n for n,e in cm(a)if a2.intersection(e[kZ])];a7=db(f"{a[n]['cik']:010d}"for n in l);t=g.parent/nj;o={};pit_written=0;pit_failed=0;E=now.timestamp()-ac.REFRESH_DAYS*864e2;m=set()
 try:o=ac.listing(t);T=_try(lambda:{x[_u]for x in ac.parse_exchange_lines((g/n7).read_bytes())if ac.us_listed(x[pd])},None,oJ);m={c for n in l if(c:=a[n][_u])in o and not(w/f'CIK{c:010d}.json').is_file()and ac.read(t,c,min_version=ac.VERSION)is None};l=dn(l,key=lambda n:a[n][_u]not in m)if m else l;V=set(l);l+=dn((n for n in range(F)if a[n][_u]not in o and n not in V),key=lambda n:(n>=H,T is not None and a[n][_u]not in T,n if n>=H else a[n][_u]));l+=dn((n for n in range(F)if o.get(a[n][_u],E)<E and n not in V),key=lambda n:o[a[n][_u]]);q=None
 except Exception as W:q=type(W).__name__
 if force is False and q is None and not m and all(o.get(int(k),0.)>0. for k in a7)and _e(D,lv,now,_a[lv][lF])and not behind(D,lv,now):return{_k:lv,_i:lm}
 L={k:v for k,v in(C.get(hw)or{}).items()if v>=(now-ck(ac.REFRESH_DAYS)).date().isoformat()};r={k:v for k,v in(C.get(ou)or{}).items()if _7(v,dict)};p=(now-ck(_g9)).date().isoformat();O={k for k,v in r.items()if _T(v)and str(v.get(ms))>p};i=[0,0,0,False,0];f={};P=item_ttl_hours*36e2;a0=[None]
 def I(b9,cik,b5):
  nonlocal pit_written,pit_failed
  try:ac.write(t,ac.record(b9,cik,now.date(),b5.stat().st_mtime_ns));o[cik]=now.timestamp();pit_written+=1;return True
  except Exception:pit_failed+=1;return False
 while(l or i[2]<F)and s+i[4]<batch_size and not _w(a0,now,clock_fn,deadline):
  b0,Y=(l.pop(0),False)if l else(G,True);Q=a[b0];aa=Q[_u];b=f"{Q['cik']:010d}";j=_b(g,w/f'CIK{b}.json');a8=d.get(b);a9=aa not in m and(_7(a8,dict)and j.is_file()and(b4:=_n(a8.get(n5)))is not None and 0<=(now-b4).total_seconds()<(86400. if b in a7 else P)or(b in L or not Q[kZ]and o.get(aa,0.)>=E))or b in O or b in f
  if a9:
   i[0]+=1
   if j.is_file()and(o.get(aa,0.)<=0. or ac.read(t,aa,min_version=ac.VERSION)is None)and not _try(lambda cf=j,c=aa:I(_rj(cf),c,cf),False,(OSError,ValueError,UnicodeError)):pit_failed+=1
  else:
   try:
    a4=y(rI.format(cik=aa));N=D0(a4.decode());_req(_7(N,dict)and int(N.get(_u,-1))==aa,cC);atomic_write_bytes(j,a4);X=I(N,aa,j)
    if Q[kZ]:d[b]={_u:aa,kZ:Q[kZ],n5:_iso(now),_2:_F(a4),hu:len(a4)}
    elif X:j.unlink(missing_ok=True)
    else:L[b]=m8(now)
    s+=1;r.pop(b,None);f.pop(b,None)
   except _ac:i[3]=True;break
   except D5 as W:
    if W.code!=404:f[b]=fail_reason(W)
    else:r.pop(b,None);f.pop(b,None);i[4]=i[4]+1;L[b]=m8(now);pit_failed+=int(_try(lambda:(ac.write(t,{'v':ac.VERSION,_u:aa,'at':m8(now),'m':None,'i':[],'r':{},'c':None,lx:{}}),o.__setitem__(aa,now.timestamp()),False)[2],True,OSError))
   except(*md,TypeError,KeyError,UnicodeError)as W:f[b]=fail_reason(W)
  if Y:G=(G+1)%F;i[2]=i[2]+1
 u,B,_,a6,S=i;a1=m8(now);M=len(f);U=a1 if s+S>0 else str(C.get(gl)or'');K=M>=20 or M>=3 and M*10>=J.requests
 for b1,(a5,b3)in()if K else f.items():fail_record(r,b1,a5,b3 or U<(r.get(b1)or{}).get(nL,a1),now);i[1]=i[1]+int(not _T(r.get(b1)))
 B=i[1]+(M if K else 0);A=[k for k,v in r.items()if _T(v)and str(v.get(ms))>p];a3=r4(w,d,now,g=cache_max_bytes,b=cache_max_age_days,l=a7);Z={oX:F,qy:len(d),hv:a3,'pit':{j9:pit_written,kY:pit_failed,lu:len(o)},et:stall_next(R,now,B,len(o),a6),hw:L,ou:r,gl:U,p9:sum(1 for k in A if int(k)not in o),qE:len(A),mW:G,l7:J.max_rps,iG:batch_size,jE:{pf:s,qu:u,kY:B,kK:J.requests},bM:{eD:lp((int((now.timestamp()-o[x[_u]])//864e2)-ac.REFRESH_DAYS for x in a if x[_u]in o and f"{x['cik']:010d}"not in r),mQ(max(o.values(),default=0)))},l6:d};write_stamped_cache(root,lv,Z,now=now,max_age_hours=_a[lv][ln],source_meta={qp:SEC_TICKERS_URL,l7:J.max_rps});return{_k:lv,_i:lJ if a6 else gp if B==0 else l1,oX:F,qy:len(d),pf:s,qu:u,kY:B,qE:len(A),h7:pit_written,iH:pit_failed,**({jn:q}if q else{}),l7:J.max_rps}
def lp(days,b=None):a=[*days];return[sum(d>0 for d in a),sum(d>1 for d in a),len(a),b]
mQ=lambda t:_iso(datetime.fromtimestamp(t,mw))if t else None
def behind(root,name,now):return sum(v[0]for v in(((load_fresh_cache(root,name,now,ignore_age=True,merge_shards=False)or{}).get(lh)or{}).get(bM)or{}).values())
def bar_limit(symbol):a=kP();m=a.symbol_market_currency(symbol)[0];return 14 if m in a.CLOSE_UTC and m!='SWEDEN'else 7
pL=lambda g,h,c,d:write_stamped_cache(g,lH,{**c,mU:d},now=h,max_age_hours=_a[lH][ln],source_meta={qp:SEC_TICKERS_URL,l7:DEFAULT_SEC_RPS})
def _g2(p,l,*,V=None,L=None,N=DEFAULT_SEC_RPS,B=None,h=SEC_LOCK_WAIT_SECONDS,H=None,G=lU,W=False,o=None,M=None):
 ab=ld();P,d,O=oK(p,L,N,B);g=d/oT;c=_j(P,O,V or _r(),h)
 if not _Q(g,SEC_TICKERS_URL,c,l,a=True):return{_k:lH,_i:lJ}
 b=parse_sec_universe(g.read_bytes());C=_old_payload(p,lH,l);f={lu:dict(C.get(lu,{})),**({nv:C[nv]}if C.get(nv)else{})};a=f[lu];Z=l.date().isoformat();J=(l-ck(_a1)).date().isoformat();nm=_old_payload(p,lc,l).get(m1)or{};dv=lambda t:(v.get('dv60')or 0)if(v:=nm.get(t))and(x:=mP(v.get(ms)))and(y:=mP(v.get('u')))and(y-x).days<8 else 0;A,aa={t for Y in b for t in Y[kZ]},(l-ck(10)).date().isoformat()
 for Y in b:
  r=a.get(f"{Y['cik']:010d}")or{};Y[kZ]+=[t]if(t:=r.get('t'))not in A and dv(t)and nm[t][ms]>=aa else[];Y[kZ].sort(key=lambda t,f=Y[kZ][0]:-dv(t)*(1+(t in(f,r.get('t')))))
  if Y[kZ]and r:r['t']=Y[kZ][0];r.pop('to',None)
 ac={Y[kZ][0]:Y[_u]for Y in b if Y[kZ]}
 for k,r in a.items():
  if ac.get(r.get('t'),int(k))!=int(k):r.update(to=ac[r['t']],t=None)
 if not(U:=dn((Y for Y in b if W or not a.get(f"{Y['cik']:010d}")or(a[f"{Y['cik']:010d}"].get('u')or'')<J),key=lambda Y:((a.get(f"{Y['cik']:010d}")or{}).get('u')or'',Y[_u]))):_e(p,lH,l,24.)or pL(p,l,{**f,bM:{eD:[0,0,len(b),None]}},True);return{_k:lH,_i:lm,nI:len(b),lu:len(a)}
 x=ab.load_mapping();F=d/l6;w=0;m=0;R=0;q=False;Q=[None]
 for j in U:
  if _w(Q,l,G,H)or o is not None and w>=o:break
  s=j[_u];K=f'{s:010d}'
  try:D=D0(c(_q.format(cik=s)).decode());_req(int(D.get(_u,-1))==s,p6)
  except _ac:q=True;break
  except(*md,TypeError,KeyError,UnicodeError):X=a.get(K)or{};n=int(X.get('f',0))+1;a[K]={**X,'f':n}if X.get(lQ)not in(None,nB,qq)and n<_z else{'c':s,'t':j[kZ][0]if j[kZ]else None,'n':j[k3][:40],'s':None,'l':None,'b':None,'h':0,'sc':0.,'sb':fV,'q':None,'y':None,nK:False,lQ:qq if n>=_z else nB,'f':n,'u':Z if n>=_z else None};m+=1;continue
  a2=str(D.get('sic')or'')or None;I=m6(F/f'CIK{K}.json')or({_u:s,lx:z[lx]}if(z:=ab.read(d.parent/nj,s))and _7(z.get(lx),dict)else None);y=ab.facts_metrics(I if _7(I,dict)else None,s,l.date());E=None
  if ab.needs_text(a2,y,x)and(a1:=next(((T,a3,a0)for T,a3,a0 in zip(*((D.get(l8)or{}).get(_bK,{}).get(k,[])for k in(kM,k1,mJ)))if T in rV and a0),None)):
   try:E=ab.item1_text(c(f"https://www.sec.gov/Archives/edgar/data/{s}/{a1[1].replace('-','')}/{a1[2].rsplit('/',1)[-1]}"));R+=1
   except _ac:q=True;break
   except(*md,UnicodeError):E=None
  a[K]={**ab.build_record(s,j[kZ][0]if j[kZ]else None,str(D.get(k3)or j[k3]),a2,y,E,x,Z),**({'fk':S}if E is None and(S:=(a.get(K)or{}).get('fk'))else{})};w+=1
  if w%rU==0:pL(p,l,f,False)
 u=sum(1 for i in b if(r:=a.get(f"{i['cik']:010d}"))and(r.get('u')or'')>=J and r.get(lQ)!=nB);e=not q and u==len(b)
 if e:f[nv]=ab.advance_from_records(a,C.get(nv),M if M is not None else se(p,l),l)
 f[bM]={eD:lp((l.date()-kW(u)).days-8 for i in b if(u:=(a.get(f"{i['cik']:010d}")or{}).get('u')))};pL(p,l,f,e);return{_k:lH,_i:lJ if q else gp if e and m==0 else l1,nI:len(b),o7:w,kY:m,'texts':R,ni:len(U)-w-m,kK:O.requests,mU:e,l7:O.max_rps}
def qU(a,c,b,d):
 if a is None:return
 try:
  if c:b(a,c)
 finally:d.close_safely(a)
def sa(root,now,*,fetch=None,sec_fetch=None,limiter=None,max_rps=DEFAULT_SEC_RPS,max_names=_b5,min_interval=rX,max_seconds=rW,rebuild_seconds=None,candidate_cap=_U,universe_only=False,cache_dir=None,lines_dir=None,pit_dir=None,lock_wait_seconds=SEC_LOCK_WAIT_SECONDS,deadline=None,clock_fn=lU,sleep_fn=time.sleep):
 ac=kP();U=ac;a=Path(root).resolve()
 if not universe_only and not ac.price_gate.price_provider_admitted(ac.PROVIDER_ID,a,today=now.date()):return{_k:lc,_i:n9,nR:[ac.PROVIDER_ID]}
 a,D,b5=oK(root,limiter,max_rps,cache_dir);K=[sec_fetch];g=now.date();b1=m8(now);i=_j(a,b5,lambda u:(K[0]or K.__setitem__(0,_r())or K[0])(u),lock_wait_seconds);F=(Path(lines_dir).resolve()if lines_dir is not None else D)/n7
 if not _Q(F,SEC_TICKERS_EXCHANGE_URL,i,now,a=True):return{_k:lc,_i:lJ}
 q=dict(_old_payload(a,lc,now));c=q.setdefault(m1,{});Q=q.setdefault('terms',{});T=q.get(nI);L=clock_fn();p=universe_only or not T or(g-kW(T[fz])).days>=_V
 def B():return _w(L,now,clock_fn,deadline,g=(b8:=clock_fn()))or max_seconds is not None and b8-L>=max_seconds
 def a5():q[gm]={k:v for k,v in U.settle(q[nI][mM],c,g,Q).items()if k!=hb};return write_stamped_cache(a,lc,q,now=now,max_age_hours=_a[lc][ln],source_meta={jU:ac.PROVIDER_ID,hL:min_interval,'kv':False})
 if p:
  b=cp;import build_identity_shards as sec_full_index;ad=ld();C=_old_payload(a,lH,now).get(lu)or{};h={int(k):v[kZ][0]for k,v in(_old_payload(a,lv,now).get(l6)or{}).items()if v.get(kZ)};h.update({int(k):r['t']for k,r in C.items()if r.get('t')and int(k)not in h});a6=_try(lambda:b.symbols(a),[]);a0=cache_path(a,lc).parent/o8;V=_try(lambda:sec_full_index.refresh(a0,g,now,i),{pf:0,kY:0,nN:True},_ac);b0=min(x for x in(rebuild_seconds if rebuild_seconds is not None else U.REBUILD_MAX_SECONDS,None if deadline is None else max(0.,deadline-clock_fn()),None if max_seconds is None else max(0.,max_seconds-(clock_fn()-L)))if x is not None);f=U.rebuild(F.read_bytes(),D/l6,Path(pit_dir).resolve()if pit_dir is not None else D.parent/nj,g,historical=sec_full_index.load_cached(a0,g),sic={int(k):r.get('s')for k,r in C.items()},last_tickers=h,names={int(k):r.get('n','')for k,r in C.items()},cohort_tickers=a6,top_ciks=[r['c']for r in ad.ranked(C)[:U.TOP_N]],cap=candidate_cap,max_seconds=b0,clock_fn=clock_fn,listing={int(k):v.get('xd')or v.get(hM)for k,v in Q.items()if'xd'in v})
  if f[mU]:
   T=q[nI]={k:f[k]for k in(fz,oM,mM)}|{f7:f[mV],i5:V};a8=U.prune_bars(cache_path(a,lc).parent/dM,{t for m in T[mM]for t in m[m5]}|set(_global_price_targets(a,now,c)).union(__import__('track_record').tracked(a,now,True)),now.timestamp())
   for t in a8:c.pop(t,None)
   T[ig]=len(a8)
  else:
   if not T:return{_k:lc,_i:qa,nk:f[nk],ni:f[ni],mV:f[mV]}
   p=False
 if universe_only:
  if not p:return{_k:lc,_i:qa,nk:f[nk],ni:f[ni],mV:f[mV]}
  a5();return{_k:lc,_i:ie,mV:f[mV],nk:f[nk],oM:T[oM]}
 H=T[mM];S=dn(t for m in H for t in m[m5]);nt=int(now.timestamp());I=U.plan(H,c,g,now_ts=nt);R=cp;from collections import deque;from concurrent.futures import ThreadPoolExecutor;c0=_try(lambda:[iS,iT,iU,*(s for s in R.symbols(a)if'.'not in s),*(s for s in R.evicted(a,g)if'.'not in s),*_try(lambda:_rj(a/bp)[pi],())],[iS,iT,iU]);h=set(I)|{t for t in S if((c.get(t)or{}).get('u')or'')<b1 and not U._hold(c.get(t)or{},nt)};O=[t for t in dict.fromkeys(c0)if t in h];a2=[*O,*(t for t in I if t not in set(O))];tg=_global_price_targets(a,now,c);l=[s for s in tg if((cs:=c.get(s)or{}).get('u')!=b1 or U._c1(cs,nt))and not _price_backoff(c.get(s),g)];M=cache_path(a,lc).parent/dM;o=lambda:[m for m in H if U.needs_terminal(m,c,g,Q)]
 if not(a2 or l or o()or p):return{_k:lc,_i:lm,m5:len(S)}
 b3=ac.RateLimiter(min_interval,sleep_fn=sleep_fn);W=fetch or ac.default_http_fetch;Z=w=z=A=j=0;a3=False;ae=fetch is None and _yc(a);P=[3 if ae else 0]
 def G(c3):
  if P[0]>2:raise la
  try:c1=W(c3)
  except Exception as b9:
   with U._PL:P[0]=P[0]if P[0]>2 else P[0]+1 if _O(b9)else 0
   raise
  with U._PL:P[0]=P[0]if P[0]>2 else 0
  return c1
 d=[];e=0;X=[200];af=lq(a,now);ag=ld();E,ab=lg(a)if l else(None,'');b2=int((_try(lambda:_rj(a/oR),{}).get(oE)or{}).get(_PC['stf'],_a6));q9=deque();k9=1 if fetch else 4
 def aa(n):
  nonlocal e,j,w,z,Z;t,f=q9.popleft()
  try:s=c[t]=f.result()
  except la:z+=1;return
  z+=(s.get('f')or 0)>0 and s.get('s')!=U._bK;Z+=1;j+=n;w+=not n
  if n and E is not None and s['s']==gp:
   d.extend(kR(t,_pit_bars(E,t,U.load_bars(M,t),260),af(t,s)));e+=1
   if e>=_I:ag.upsert_prices(E,d);d.clear();e=0
  if Z%rY==0:a5()
 try:
  with ThreadPoolExecutor(k9)as x9:
   for n,c2 in(False,a2),(True,l):
    for t in c2:
     if len(q9)>=k9:aa(n)
     if P[0]>2 or(j if n else w)+len(q9)>=(b2 if n else max_names)or B():break
     q9.append((t,x9.submit(U.refresh,t,c.get(t),M,G,b3,g,sleep_fn,X,now_ts=int(now.timestamp()))))
    while q9:aa(n)
 finally:qU(E,d,ag.upsert_prices,ag)
 fetch is None and not ae and(P[0]>=3 or Z and P[0]==0)and U.yahoo_mark(P[0]>=3,path=a/m3)
 for m in o():
  if A>=_M or B():break
  a9=next((t for t in m[m5]if t in c),None)
  try:
   b4=D0(i(_q.format(cik=m[_u])).decode());Y=(c.get(a9)or{}).get(ms)or m.get('lf');y=(b4.get(l8)or{}).get(_bK)or{};a1=U.terminal_reason(y,kW(Y)if Y else None,g,str(b4.get('sic')or'')or None)
   if m.get('bt'):Q[f"{m['cik']:010d}"]={'term':U.LIVE_OTC if m.get(hk)and any(U.is_live(c[t])for t in m[m5]if t in c)else a1,'xd':U.delisting_day(y),hM:U.item_day(y,cG),'x103d':U.item_day(y,dI),'tu':b1}
   else:c[a9].update(term=a1,x301d=U.item_day(y,cG),x103d=U.item_day(y,dI),tu=b1)
   A+=1
  except _ac:a3=True;break
  except(*md,TypeError,KeyError,UnicodeError):z+=1;A+=1
 dy=lambda s,ah:(g-kW(c[s]['u'])).days-ah-1;nw=lambda x:mQ(max((c[s].get('k')or 0 for s in x if s in c),default=0));q[bM]={'us':lp((dy(t,0 if m.get('cand')else 6)for m in H for t in m[m5]if(c.get(t)or{}).get('u')),nw(S)),j5:lp((dy(s,bar_limit(s))for s in tg if(v:=c.get(s)or{}).get('s')==gp and v.get('u')),nw(tg))};a5();J=q[gm];N=not a3 and J[mU]and w>=len(a2)and z==0;return{_k:lc,_i:kV if ab else lJ if a3 else gp if N else l1,mu:ab,m5:len(S),o7:Z,kY:z,ni:len(a2)-w,fo:A,mM:J[mM],eE:J[eE],mU:N,fq:p}
def qV(c,e,*d,catch_busy=False,**b):
 try:return e(*d,**b)
 except _ac if catch_busy else():return{_k:c,_i:lJ}
 except Exception as a:return{_k:c,_i:qx,mu:type(a).__name__}
collect_universe_prices=lambda*a,**b:qV(lc,sa,*a,catch_busy=True,**b);_i5=lambda*a,**b:qV(l2,collect,*a,**b);se=lambda a,b:c[lh]if(c:=load_fresh_cache(a,nc,b,ignore_age=True))and _7(c.get(lh),dict)else None
def rights_gate(root,name,now):
 if not(a:=rQ.get(name)):return[]
 import public_options_provider_gate as gate;b=gate.load_public_data_policy(Path(root),today=now.date());return dn({c[0]for c in a if gate.public_data_source_admission({ip:c[0],hY:c[1],'venue':c[2],jv:c[3],_PC['she']:_PC['shg']},b)is not None})
def sf(f,g,j,a,e,h=None):
 d=f"https://www.sec.gov/Archives/edgar/data/{j}/{a['acc'].replace('-','')}/";c=[a[ph]];b=False
 while c:
  if k:=f.parse_sec_6k_exhibit(l:=e(m:=d+c.pop(0)),filed=a[dT],source_url=m,accession=a[dE],default_currency=h):return k
  if b or len(l)>rN:break
  b=True;c=[i[k3]for i in D0(e(d+pC).decode()).get(nV,{}).get(nP,[])if str(i.get(k3,'')).lower().endswith(('.htm','.html'))and'-index'not in i[k3]and i[k3]!=a[ph]][:_Y]
 return[]
def _f0(q,E,*,R=None,T=False,D=None,C=lU,F=time.sleep,I=rM):
 Q=_a[l0]
 if not T and _e(q,l0,E,Q[lF]):return{_k:l0,_i:lm}
 y=ld();X=_try(lambda:_rj(cache_path(q,_av).parent/lT/kt)[_aM],{});A=Path(q).resolve().parent/ek
 def G(t,c):return _observed_ccy(X.get(t))or(Y:=m6(A/lv/l6/f'CIK{c:010d}.json')or({_u:c,lx:M[lx]}if(A/nj).is_dir()and(M:=y.read(A/nj,c))and _7(M.get(lx),dict)else None))and canonical_fpi_currency(Y,t,default=None)[0]
 e=sys.modules[__name__];w=SecRateLimiter(max_rps=I,sleep_fn=F);O=R or(lambda u:e.fetch_public_bytes(u)[0]);b={kK:0,kY:0};k=Path(q).resolve();U=_j(k,w,O,SEC_LOCK_WAIT_SECONDS,f=_h9,n=dN,d=D,c=C,g=True,a=b);B=_old_payload(q,l0,E);J={t:dict(v)for t,v in(B.get(hB)or{}).items()};g={s:dict(v)for s,v in(B.get(o9)or{}).items()};z={};x={};d={};K=(E.date()-ck(_d9)).isoformat();P=False
 for m,L in e.fpi_issuers(k).items():
  j=J.setdefault(m,{});V=G(m,L)
  try:
   l=D0(U(_q.format(cik=L)).decode())[l8][_bK];S=b[kK]
   for h in[{dE:a,dT:f,ph:p}for a,Z,f,p in zip(l[k1],l[kM],l[lO],l[mJ])if Z in('6-K','6-K/A')and f>=K and p and(a not in j or 0<j[a].get(kY,0)<3)]:
    if len({o[lb]for v in j.values()for o in v.get(mX,[])})>=rO or b[kK]-S>=rP:break
    try:j[h[dE]]={dT:h[dT],mX:sf(e,m,L,h,U,V)}
    except(_ac,TimeoutError):raise
    except(*md,KeyError,TypeError,e.NonUsSourceError):b[kY]+=1;j[h[dE]]={dT:h[dT],mX:[],kY:j.get(h[dE],{}).get(kY,0)+1}
  except _ac:P=True
  except(D2,TimeoutError,OSError,ValueError,KeyError,TypeError)as a1:b[kY]+=0 if _7(a1,TimeoutError)else 1
  for a0 in[a for a,v in j.items()if v.get(dT,'')<K]:j.pop(a0,None)
  d[m]=e.build_basis_from_quarters([o for v in j.values()for o in v.get(mX,[])],report_day=E.date(),source_label=fK,source_url=f'https://www.sec.gov/cgi-bin/browse-edgar?action=getcompany&CIK={L}&type=6-K')
 for i,W in(oy,e.TWSE_MONTHLY_URL),(iV,e.TPEX_MONTHLY_URL):
  try:n=U(W);qW(k,i,n);H=e.parse_tw_monthly_feed(n,source_id=i,source_url=W)
  except(D2,TimeoutError,OSError,ValueError,e.NonUsSourceError):b[kY]+=1;H={}
  for r,M in H.items():g[r]=e.merge_monthly_history(g.get(r),M[gC])
 for r,N in d.items():
  if N.get(_i)==gp and N.get(nA)is not None:z[r]=N[nA]
  else:x[r]=str(N.get(kI)or kn)
 write_stamped_cache(q,l0,{hx:z,fr:x,hB:J,o9:g,kK:b[kK]},now=E,max_age_hours=Q[ln],source_meta={l7:w.max_rps});return{_k:l0,_i:lJ if P else gp if b[kY]==0 else l1,hx:len(z),j6:len(d),kK:b[kK],kY:b[kY]}
qW=lambda d,b,a:_try(lambda:_7(c:=D0(a.decode(mY)),list)and c and atomic_write_bytes(_b(d,Path(d)/_PC['svr']/(jx if b==oy else jy)),a),exc=(OSError,ValueError,UnicodeError))
def _price_backoff(b,today):a=mP(max(str((b or{}).get('a')or''),str((b or{}).get('u')or'')));return bool(b)and b.get('s')in(nB,g3)and a is not None and(today-a).days<(1,3,7,14)[min(max(int(b.get('f')or 1),1),4)-1]
def _global_price_targets(root,now,names=None):
 v=kP();B=ld();p=cp;a=cache_path(root,lc).parent/dM;c=B.nonsec_priority_anchors(Path(root));q=(load_fresh_cache(root,_av,now,ignore_age=True,merge_shards=False)or{}).get(lh)or{};h=B.interleave_nonsec_markets(dn(q.get(mv)or(),key=lambda s:(B.market_code_of(s),s))if q.get(nq)is True else _old_payload(root,_av,now).get(_aM)or());n=lambda s:0<len(s)<=15 and set(s)<=v._TICKER_OK and not s.startswith('.');e=_try(lambda:[str(s).upper()for s in p.global_symbols(Path(root))],[],Exception);f=[s for s in dict.fromkeys([*c,*h,*e])if n(s)];names=names or{};t=set(_try(lambda:os.listdir(a),[]));y=Path(root)/B.DEFAULT_REL;u=_try(lambda:(C:=sqlite3.connect(f'file:{y.as_posix()}?mode=ro',uri=True,timeout=1),D:={str(r[0]).upper()for r in C.execute(aY)if r and r[0]},C.close(),D)[1],set(),Exception)if y.is_file()else set();z=lambda s:cp.bar_cache_name(s)in t or((names.get(s)or{}).get('s')==gp and s.upper()in u);m=(now.date()-ck(7)).isoformat()
 def A(s):
  o=names.get(s)or{};k,e=o.get('k'),o.get('re')
  if type(k)==type(e)==int and k<e+1200 and o.get(ms)==datetime.fromtimestamp(e,mw).date().isoformat():return''
  return str((mP(o.get('u'))or date(2000,1,1))+ck(bar_limit(s)-7))
 d=[s for s in f if not z(s)];w={s:A(s)for s in f if z(s)};j=dn(w,key=w.get);i=B.load_global_identity_roster_file(Path(root)/oz)[0];l=set(f);g={}
 for s in B.interleave_nonsec_markets(i):
  o=names.get(s)or{}
  if s not in l and n(s)and max(str(o.get('a')or''),str(o.get('u')or''))<m and not z(s):g.setdefault(s.rpartition('.')[2],[]).append(s)
 k=B.fair_nonsec_schedule(g,GLOBAL_PRICES_ROSTER_SEED);b=set(c);P=_try(lambda:dict(_rj(Path(root)/oA)),{});return list(dict.fromkeys([*(s for x in(_3,mM,pw,_t,gM)for C in P.get(x)or()if v.symbol_market_currency(s:=str((C.get(kL)if _7(C,dict)else C)or'').strip().upper())[0]!='US'and n(s)),*__import__('track_record').tracked(root,now),*(s for s in d if s in b),*(s for s in j if w[s]<m),*k,*(s for s in d if s not in b),*j]))
def _append_pit_obs(i,m,j,k,h,l=None):
 n=ld()
 for c,e in k.items():
  for a,g in({str(r.get(mj)):float(r[oc][eX])for r in j.get(c)or()if _7(r,dict)and r.get(mj)and _7((r.get(oc)or{}).get(eX),(int,float))},n.NONSEC_LAG_DAYS[pa if c.startswith(pa)else'annual']),:i.extend({kL:m,po:c,oD:b,nn:d,oG:h,lI:f,eL:r.get(od),ja:2,oj:_PC['sut']}for r in e for b,f in((r[mj],float(r[oc][eX])),)if(not(b in a and abs(a[b]-f)<=1e-12)or l is not None and(c,b)not in l)and(d:=min((kW(b)+ck(g)).isoformat(),h[:10]))>=b)
_MS={}
def si(d,c,b,a):
 if b is None or c!=_av or not a or b[lh].get(nq)is not True:return b
 e=ld();k=str(cache_path(d,c)),b[oY]
 if(m:=_MS.get(k))is None:_MS.clear();m=_MS[k]=e.merge_nonsec_shards(cache_path(d,c),b[lh])
 return{**b,lh:m}
def _evict_nonsec(symbols,c,keep,cap):
 b=len(symbols)-cap
 if b<=0:return[]
 a=dn((k for k in symbols if k not in keep),key=lambda k:(c.get(k,''),k))[:b]
 for k in a:symbols.pop(k,None);c.pop(k,None)
 return a
def lE(p):
 try:
  if not p.is_file()or(a:=p.stat().st_size)<2:return False
  with p.open('rb')as b:c=b.read(16);b.seek(max(0,a-4));d=b.read()
  return c.lstrip()[:1]==b'{'and b'\0'not in c and d.rstrip()[-1:]==b'}'
 except OSError:return False
def _write_nonsec_store(root,t,v,*,now,max_age_hours,source_meta):
 x=ld();_MS.clear();b=t.pop(_aM);a=v.get(_aM)or{};e=v.get(lT)if v.get(nq)is True and _7(v.get(lT),dict)else{};f={}
 for r,s in b.items():f.setdefault(x.market_code_of(r),{})[r]=s
 w={k for k in b.keys()|a.keys()if b.get(k)!=a.get(k)}|set(v.get(bT)or());c=cache_path(root,_av).parent/lT;d={};u=bool(e)and len(w)<=3000 and w<=b.keys()and all(isinstance(e.get(i),dict)and(c/f'{i}.json').is_file()for i in f);j=()if u else{x.market_code_of(k)for k in w}
 if u and w:m=_canon_bytes({cn:'~delta',_aM:{k:b[k]for k in w}});atomic_write_bytes(c/bK,m);d['~delta']={lS:len(w),_2:_F(m)};t[bT]=dn(w)
 for i,n in dn(f.items()):
  g=_b(root,c/f'{i}.json');h=e.get(i)
  if i in j or not _7(h,dict)or not g.is_file():m=_canon_bytes({cn:i,_aM:n});atomic_write_bytes(g,m);h={lS:len(n),_2:_F(m)}
  d[i]=h
 o={**t,nq:True,lT:d,cR:len(b)};q=write_stamped_cache(root,_av,o,now=now,max_age_hours=max_age_hours,source_meta=source_meta)
 for l in(p for p in c.glob(gA)if p.stem not in d):_try(lambda p=l:p.unlink(missing_ok=True),None,(OSError,))
 return q
def sj(a,c):import build_identity_shards as fi;b=_try(lambda:fi.load_cached(cache_path(a,lc).parent/o8,c.date()),{});d=_old_payload(a,lH,c).get(lu)or{};return{str(r['t']).upper()for k,r in d.items()if str(k).isdigit()and _7(r,dict)and r.get('t')and(b.get(int(k))or{}).get(kM)in('20-F','40-F')}
def _new_pit_rows(conn,rows):
 b=[];g={};u={(r[kL],r[po],r[oD],r[oj]):r for r in dn(rows,key=lambda r:(r[oG]or r[nn],r[nn]))}
 for y in{k[0]for k in u}:
  for*k,v in _try(lambda:conn.execute(_PC['svd'],(y,)).fetchall(),[],(sqlite3.Error,)):g[*k,]=v
 for k,r in u.items():
  if(a:=g.get(k))is None:b.append(r)
  elif abs(a-r[lI])>1e-09*max(1.,abs(r[lI])):b.append({**r,nn:max(r[nn],r[oG][:10])})
 return b
def _observed_ccy(series):
 for a in nf,oV:
  for r in reversed((series or{}).get(a)or[]):
   if _7(r,dict)and lX.fullmatch(str(r.get(od))):return r[od]
 return
_yc=lambda root:kP().yahoo_cooldown(path=Path(root)/m3)>0
def collect_nonsec_fundamentals(root,now,*,fetch=None,force=False,deadline=None,clock_fn=lU,sleep_fn=time.sleep,max_rps=_g7):
 aS=_a[_av]
 if aT:=rights_gate(root,_av,now):return{_k:_av,_i:n9,nR:aT}
 if not force and _e(root,_av,now,aS[lF])and not behind(root,_av,now):return{_k:_av,_i:lm}
 if fetch is None and _yc(root):return{_k:_av,_i:p4}
 b=cp;M=kP();import dynamic_pool as dp;N=ld();gu=ld();aM=O=sys.modules[__name__];P=M;ah=Path(root).resolve();Q=lambda u,f=fetch or(lambda u:M.default_http_fetch(u)[0]):_fetch_retry(f,u,sleep_fn);aB=SecRateLimiter(max_rps=max_rps,sleep_fn=sleep_fn);al=[None];D=load_fresh_cache(root,_av,now,ignore_age=True,merge_shards=False);E=(D.get(lh)if _7(D,dict)and _7(D.get(lh),dict)else None)or{};F=cache_path(root,_av).parent/lT;t=E.get(lT)if E.get(nq)is True and _7(E.get(lT),dict)else None
 if t is not None:
  w={mk for mk in t if not lE(F/f'{mk}.json')};G=(cp.safe_read_json(F/bK,{})or{}).get(_aM)or{}if'~delta'in t and'~delta'not in w else{};ae={str(k).upper():v for k,v in G.items()if _7(v,dict)and gu.market_code_of(k)not in w};H=set();R=E;j={str(k).upper()for k in(R.get(bT)or())}if'~delta'in w else set();af={str(k).upper():str(v)for k,v in(R.get(mv)or{}).items()if(gu.market_code_of(k)not in w and gu.market_code_of(k)in t and str(k).upper()not in j)or str(k).upper()in ae}if _7(R.get(mv),dict)else{}
  def I(am):
   mk=gu.market_code_of(am)
   if mk not in H:
    H.add(mk)
    if mk in t and mk not in w:
     for k0,v0 in((cp.safe_read_json(F/f'{mk}.json',{})or{}).get(_aM)or{}).items():
      if _7(v0,dict):ae.setdefault(str(k0).upper(),v0)
   return ae.get(am)
  if j:
   for mk in{gu.market_code_of(k)for k in j}-w:I(f'X.{mk.lower()}')
   for k in j:
    if k in ae:af.setdefault(k,str((R.get(mv)or{}).get(k)or now.strftime(oB)))
 else:R=_old_payload(root,_av,now);ae=dict(R.get(_aM)or{});af={str(k).upper():str(v)for k,v in(R.get(mv)or{}).items()if k in ae}if _7(R.get(mv),dict)else{};w,H=set(),None;I=ae.get
 y=set();tw=dict(R.get('tw')or{});aA={};ay=0;ab=0;ad=now.strftime(oB);p2=int(now.timestamp());ax=_try(lambda:dp.load_config(ah/oR)if(ah/oR).is_file()else dp.load_config(),{},oJ);aL=int((ax.get(oE)or{}).get(_PC['stg'],NONSEC_FUND_BATCH_PER_RUN));aw=int(R.get(mW)or 0)if _7(R.get(mW),int)else 0;S=sj(ah,now);T=[];aq,ao,av=gu.select_nonsec_batch(ah,admitted=T,cursor=aw,batch_size=aL,cfg=ax,store={**R,mv:af}if t is not None else R,now=now,**{qF:S}if qF in inspect.signature(gu.select_nonsec_batch).parameters else{});ag,J=lg(ah);ai=[];ar=0;az=dict(R.get(qz)or{});au=max(aL+80,330);aj=0;at=False;U=set(_try(lambda:b.symbols(ah),[],Exception));aH=(now-ck(30)).strftime(oB);ak={str(k).upper():str(v)for k,v in(R.get(d_)or{}).items()if str(v)>=aH};nr={str(k).upper():str(v)for k,v in(R.get(ec)or{}).items()if str(v)>=aH}
 def a(am):return not force and((ts:=af.get(am))is not None and(dt:=_n(ts))is not None and 0<=(now-dt).total_seconds()<(1 if am in U else 7)*86400 and('.'not in am or(s0:=I(am))is not None and not gu.nonsec_needs_repair(s0,fetched_at_ts=ts,now=now,market=gu.market_code_of(am)))or(na:=nr.get(am))is not None and(ap:=_n(na))is not None and 0<=(now-ap).total_seconds()<7*86400 or(fa:=ak.get(am))is not None and(aW:=_n(fa))is not None and 0<=(now-aW).total_seconds()<86400)
 ac=0;aE={};an=[];aV=int((ax.get(oE)or{}).get(_PC['sth'],40));aP=max(1,au-aV)if any(len((I(s)or{}).get(nf)or())<6 for s in aq if not a(s))else au
 if ag is not None:
  ds=[s.upper()for s in aq if not a(s)]
  for ix in range(0,len(ds),200):
   ch=ds[ix:ix+200]
   for s in ch:aE[s]=set()
   for s,m_,e_ in _try(lambda c=ch:ag.execute(f"SELECT DISTINCT symbol,metric,period_end FROM fundamentals_pit WHERE symbol IN ({','.join('?'*len(c))})",c).fetchall(),(),(N.sqlite3.Error,)):aE[s].add((m_,e_))
 try:
  for V in aq:
   if a(V):continue
   if aj>=aP or ab>=3 or ac>=8 or _w(al,now,clock_fn,deadline):
    at=True
    if ab>=3 or ac>=8 or _w(al,now,clock_fn,deadline):aA[V]=fW if ab>=3 else gd if ac>=8 else dx;continue
    break
   aB.acquire();aj+=1
   try:
    aJ=I(V)or{};aG=P.on_one_basis(aJ,P.parse(Q(P.url_for(V,p2-4*365*86400,p2))));mg=P.merge_series(aJ,aG)
    if mg!=aJ:y.add(V)
    ae[V],af[V],ab,ac=mg,ad,0,0;ak.pop(V,None);nr.pop(V,None)
    if ag is not None:
     _append_pit_obs(ai,V,aJ,aG,ad,aE.setdefault(V,_try(lambda s=V:{(m_,e_)for m_,e_ in ag.execute(_PC['swf'],(s.upper(),))},None,(N.sqlite3.Error,))));an.append((V.upper(),_PC['svs']if V in S or'.'not in V else N.JURISDICTIONS[N.jurisdiction_of(V)][0],max((min((kW(str(r[mj])[:10])+ck(N.NONSEC_LAG_DAYS[pa])).isoformat(),ad[:10])for r in aG.get(nf)or()if D1(str(r.get(mj))[:10])),default=None),ad,None));ar=ar+1
     if ar>=_I:N.upsert_fundamentals(ag,ai,an);ai.clear();an.clear();ar=0
   except(*md,KeyError,TypeError)as W:
    if _7(W,ValueError)and str(W)==b6:ab=ac=0;aA[V]=b6;ak[V]=nr[V]=ad
    else:ay+=1;ab=ab+1 if _O(W)else 0;ac=ac+1 if _7(W,(OSError,D2))and not _O(W)else 0;aA[V]=fail_reason(W)[0];ak[V]=ad
  for V in aq:
   if ab>=3 or ac>=8 or aj>=au or _w(al,now,clock_fn,deadline):break
   if af.get(V)!=ad or len((aK:=I(V)or{}).get(nf)or())>=6:continue
   aB.acquire();aj+=1
   try:
    aU=P.parse(Q(P.url_windows_for(V,p2)[0]));mg=P.merge_series(aK,aU)
    if mg!=aK:y.add(V)
    ae[V]=mg
    if ag is not None:_append_pit_obs(ai,V,aK,aU,ad,aE.get(V))
    ab=ac=0
   except Exception as W:ab=ab+1 if _O(W)else 0;ac=ac+1 if _7(W,(OSError,D2))and not _O(W)else 0
  d=not force and bool(tw)and(X:=_n(R.get(bN)))is not None and 0<=(now-X).total_seconds()<12*3600;m=0
  if not d and not rights_gate(root,hN,now)and not _w(al,now,clock_fn,deadline):
   aD=_try(lambda:_old_payload(root,l0,now).get(o9)or{},{});aR,az,aI,z=_try(lambda:O.collect_tw_quarterly(Q,prev_ytd=az,tw_months=aD,today=now.date()),({},az,[],{aZ:1}),Exception);ay+=z[aZ];m+=z[aZ]
   for aQ,K in aR.items():
    if aN:={k:v for k,v in K.items()if not k.startswith('_')}:
     Y=I(aQ);n=P.merge_series(Y,aN)
     if n!=Y:ae[aQ]=n;y.add(aQ)
     if n:af.setdefault(aQ,ad)
   if ag is not None and aI:ai.extend(_new_pit_rows(ag,aI))
 finally:
  try:
   if ag is not None and(ai or an):N.upsert_fundamentals(ag,ai,an)
  finally:qU(ag,[],N.upsert_fundamentals,N)
 if ag is not None:J=co(lambda:N.clamp_future_filed_dates(ah/N.DEFAULT_REL,now.date()))
 fetch is None and(ab>=3 or ad in af.values()or ad in nr.values())and M.yahoo_mark(ab>=3,path=ah/m3);e=max(len(af),len(ae))if t is not None else len(ae)
 if e>NONSEC_MAX_STORED_SYMBOLS:
  if t is not None:
   for mk in t:
    if mk!='~delta'and mk not in w:I(f'X.{mk.lower()}')
   for mk in[k for k in t if k!='~delta'and k not in w and k not in H]:
    for k0,v0 in((cp.safe_read_json(F/f'{mk}.json',{})or{}).get(_aM)or{}).items():
     if _7(v0,dict):ae.setdefault(str(k0).upper(),v0)
   t=None
  aO=set(aq)|_try(lambda:{str(s).upper()for s in b.global_symbols(ah)},set());_evict_nonsec(ae,af,aO,NONSEC_MAX_STORED_SYMBOLS)
 if not d and not rights_gate(root,l0,now)and not _w(al,now,clock_fn,deadline):
  for aC,Z in(oy,aM.TWSE_MONTHLY_URL),(iV,aM.TPEX_MONTHLY_URL):
   try:
    aB.acquire();aF=Q(Z);qW(ah,aC,aF)
    for V,aa in aM.parse_tw_monthly_feed(aF,source_id=aC,source_url=Z).items():tw[V]={k:aa[k]for k in(pX,qf,qG,fS,mK,lN)}
   except(*md,aM.NonUsSourceError):ay+=1;m+=1
 g=R.get(bN)if d else(ad if m==0 and tw else R.get(bN));ao=ao if not at or any(ad in(af.get(s),ak.get(s),nr.get(s))for s in aq)else aw;h={mv:af,d_:ak,**({ec:nr}if nr else{}),'tw':tw,**({bN:g}if g else{}),qz:az,fr:aA,mW:ao,qg:av,bM:{eD:lp((int((now-x).total_seconds()//864e2)-7 for s in T if s not in ak and s not in nr and(x:=_n(af.get(s)))),max((af[s]for s in T if s in af),default=None))}}
 if t is not None:
  _MS.clear();A={mk:t[mk]for mk in dn(t)if mk!='~delta'and mk not in w};o={k for k in(R.get(bT)or())if gu.market_code_of(k)not in w};B=o|y
  if not w and len(B)<=3000:
   if B:
    L={k:ae[k]for k in B if k in ae}
    if y or'~delta'not in t:mb=_canon_bytes({cn:'~delta',_aM:L});atomic_write_bytes(F/bK,mb);A['~delta']={lS:len(L),_2:_F(mb)}
    else:A['~delta']=t['~delta']
    h[bT]=dn(L)
  else:
   q={gu.market_code_of(k)for k in B}
   for mk in dn(q):
    if mk not in H and mk not in w:
     for k0,v0 in((cp.safe_read_json(F/f'{mk}.json',{})or{}).get(_aM)or{}).items():
      if _7(v0,dict):ae.setdefault(str(k0).upper(),v0)
    C={k:v for k,v in ae.items()if gu.market_code_of(k)==mk}
    if C:mb=_canon_bytes({cn:mk,_aM:C});atomic_write_bytes(_b(root,F/f'{mk}.json'),mb);A[mk]={lS:len(C),_2:_F(mb)}
    else:A.pop(mk,None)
  i=max(len(af),sum(v.get(lS,0)for k,v in A.items()if k!='~delta'));write_stamped_cache(root,_av,{**h,nq:True,lT:A,cR:i},now=now,max_age_hours=aS[ln],source_meta={l7:max_rps})
  for l in(p for p in F.glob(gA)if p.stem not in A):_try(lambda p=l:p.unlink(missing_ok=True),None,(OSError,))
 else:af={k:af.get(k,ad)for k in ae};h[mv]=af;_write_nonsec_store(root,{_aM:ae,**h},R,now=now,max_age_hours=aS[ln],source_meta={l7:max_rps});i=len(ae)
 return{_k:_av,_i:kV if J else gp if ay==0 else l1,mu:J,_aM:i,'tw':len(tw),kY:ay,qg:av}
def collect_tw_regulatory(root,now,*,force=False):
 b=_a[_br]
 if not force and _e(Path(root),_br,now,b[lF]):return{_k:_br,_i:lm}
 import global_free_sources as gfs;a=gfs.fetch_tw_regulatory_notices(cache_dir=Path(root)/gfs.CFG[qj],as_of=(now+ck(hours=8)).date())
 if not a:return{_k:_br,_i:fZ}
 write_stamped_cache(root,_br,{j_:a,lS:len(a)},now=now,max_age_hours=b[ln]);return{_k:_br,_i:gp,lS:len(a)}
us_close_boundary=lambda now,hour=21:(lambda c:c if c<=now else c-ck(1))(now.replace(hour=hour,minute=0,second=0,microsecond=0))
def collect_prices_fx_job(root,now,*,force=False,deadline=None,clock_fn=lU,collect=None):
 g=_a[lZ];i=cp;t=kP();import revenue_consensus_quarterly as ladder_inputs;x=Path(root)
 if deadline is not None and deadline-clock_fn()<rZ:return{_k:lZ,_i:lR}
 if collect is None and not force and _yc(root):return{_k:lZ,_i:p4}
 b=_b(root,x/ba);a=m6(b)if not force and b.is_file()else None;r=_try(lambda:bool(i.load(x)is not None and _7(A:=a.get(_aM),dict)and A and set(i.price_target_symbols(x))-set(A)),False,Exception)if _7(a,dict)else False
 if _7(a,dict)and(f:=_n(a.get(_be)))is not None and 0<=(now-f).total_seconds()<g[lF]*36e2 and all(f>=us_close_boundary(now-(q:=ck(minutes=30)),h)+q for h in(6,21))and not r:return{_k:lZ,_i:lm}
 d=_try(lambda:{j:m for o in(ladder_inputs.facts_index(x,now),)for j in i.price_target_symbols(x)if(l:=o.get(j.upper(),(None,None))[1])and(p:=ladder_inputs._read_facts_file(l))and(m:=t.extract_sec_dei_shares(p,now.date()))},dict)
 try:y=collect or t.collect_prices_fx;h=inspect.signature(y).parameters;e=any(p.kind is inspect.Parameter.VAR_KEYWORD for p in h.values());c=y(now=now,shares_map=d,root=x,**{k:v for k,v in((eH,deadline),(h1,clock_fn))if e or k in h})
 except t.price_gate.PublicPricesProviderError:return{_k:lZ,_i:n9,nR:[t.PROVIDER_ID]}
 t.write_cache_atomic(b,c);u=ld();w=_b(x.resolve(),x.resolve()/u.DEFAULT_REL);s=co(lambda:t.sync_fx_to_pit_store(c,db_path=w))if _7(c.get('fx'),dict)else'';z=x/_PC['sb1']
 if w.is_file()and z.is_dir()and _7(c.get(_aM),dict):
  def n():
   A=u.connect(w);B=[]
   try:
    for C,E in c[_aM].items():
     if not _7(E,dict)or E.get(iv)!='QUOTED':continue
     D=str(E.get(mK)or t.symbol_market_currency(C)[1]);B+=kR(C,[b for b in _pit_bars(A,C,t.load_bars(z,C),120)if _7(b,list)and len(b)>=4 and b[1]>0 and b[3]>0],D)
    if B:u.upsert_prices(A,B)
   finally:u.close_safely(A)
  s=s or co(n,Exception)
 return{_k:lZ,_i:kV if s else gp,mu:s,gn:c[nX][gn],eF:c[nX][eF]}
m9=_PC['srw']
def co(a,exc=(ValueError,OSError,sqlite3.Error)):
 try:a();return''
 except exc as e:return type(e).__name__
def lg(root):c=ld();b=[None];a=co(lambda:b.__setitem__(0,c.connect(Path(root)/c.DEFAULT_REL)));return b[0],a
def lq(root,now):
 a=kP();q={str(k).upper():a.normalize_quote_currency(v[mK],'')for k,v in(_old_payload(root,gw,now).get(_aM)or{}).items()if _7(v,dict)and _7(v.get(mK),str)and v[mK].strip()};return lambda t,s:s.get('c')or q.get(t.upper())or(g4 if t.endswith('.L')else a.symbol_market_currency(t)[1])
def kR(t,a,c):return[{kL:t,oH:f'{(d:=str(b[0]))[:4]}-{d[4:6]}-{d[6:8]}',hC:b[1],_1:b[2],_6:b[3],**({i6:b[4],_5:b[5],'low':b[6]}if len(b)>=7 else{}),eL:c}for b in a if _7(b,list)and len(b)>=4]
def refill_prices(root,c,a,stop):
 d=kP();g=ld();e=_W();M=cache_path(root,lc).parent/dM;f=lq(root,e);b=[];n=0;_try(lambda:d.sync_fx_to_pit_store(_rj(Path(root)/ba),pit_conn=c))
 for t,s in(_old_payload(root,lc,e).get(m1)or{}).items():
  if stop():break
  if'.'in t and s.get('s')==gp and str(s.get('u')or'')>=a:b+=kR(t,_pit_bars(c,t,d.load_bars(M,t),260),f(t,s));n+=1
  if len(b)>=g.WAL_BATCH_SIZE:g.upsert_prices(c,b);b=[]
 g.upsert_prices(c,b);return n
def _pit_bars(a,t,B,n):k=max(0,len(B)-n);o=dict(a.execute(_PC['sti'],(t.upper(),)));return B if any(_7(b,list)and len(b)>1 and(v:=o.get(str(b[0])))and abs(b[1]/v-1)>.001 for b in B[:k])else B[k:]
import threading as _thr;kJ=_thr.Lock()
def _pit_write(root,a):
 b=ld()
 with kJ:
  c=b.connect(_b(root,Path(root)/b.DEFAULT_REL))
  try:return a(c)
  finally:b.close_safely(c)
def sync_tw_official_daily_prices(root,fetch_fn=None,today=None,now=None):
 b=kP();t=str(today or _W().date())[:10];a=[];e={}
 for f,i,j,m in(hD,m4,'Code',_PC['stj']),(_0,mL,_p,_PC['stk']):
  try:
   g=fetch_fn or b.http_get
   for r in b.tw_rows(f!=_0 and b.twse_csv(g)or g(b.FEEDS[f][1])):
    o,h,l,c,v=(b.number(r.get(k))for k in m.split());d=b._e1(r.get(bf));p=lambda x:x if x and x>0 else c
    if re.fullmatch(m9,s:=str(r.get(j)or'').strip())and c and c>0 and D1(d)and d<=t and b.bar_final(cr,d,now or _W()):a.append({kL:s+i,oH:d,i6:p(o),_5:p(h),'low':p(l),hC:c,_1:c,_6:max(v or 0.,0.),eL:nd})
  except Exception as x:e[f]=type(x).__name__
 return{_i:kV if len(e)>1 else gp,**({aZ:e}if e else{}),_4:a and _pit_write(root,lambda n:ld().upsert_prices(n,a))or 0,jF:max((r[oH]for r in a),default=None)}
def _pit_shard_rows(k,rows,a):
 h={y:c[0]for y,*_ in rows if(c:=k.execute(_PC['svt'],(y,)).fetchone())and c[0]};n=k.executemany(_PC['stl'],[(y,d,p*u,p*u,h.get(y)or c)for y,d,p,c in rows for u in[{('GBP',g4):100,(g4,'GBP'):.01}.get((c,h.get(y)),1)]]).rowcount;i=kP();b={};j=[]
 for y in dict.fromkeys(r[0]for r in rows):
  f=None
  for d,p,v in k.execute(_PC['stm'],(y,a)):
   if f and v is None and not.004<=p/f<=250:j.append((y,d));continue
   if f:b.setdefault((i.symbol_market_currency(y)[0],d),[]).append((math.isclose(p,f,rel_tol=1e-4),v is None,y))
   f=p
 for(_,d),x in b.items():
  if len(x)>=50 and sum(e for e,*_ in x)*5>4*len(x):j+=[(y,d)for e,l,y in x if e and l]
 k.executemany(_PC['st0'],j);k.commit();return n
def sync_price_shards_to_pit(root,today=None,now=None,skip=()):
 b=kP();n=now or _W();t=str(today or n.date())[:10];c=_try(lambda:dict(_rj(Path(root)/_f)),{});g=c.get(lT)or{};a=[];h=b.symbol_market_currency;f={(m,k):y for m,d in(_try(lambda:b.yahoo_symbols(Path(root)/oz),{})or{}).items()for y,(k,_)in d.items()};j=__import__('build_identity_shards')._F
 for m,s in g.items():
  if m in skip or not _7(s,dict):continue
  l={i for i,x in cm(s.get(lB)or())if(x or{}).get(bi)==_0}
  for k,r in(s.get(_4)or{}).items():
   if _7(r,list)and len(r)>=4 and(p:=cp.finite_float(r[0]))and p>0 and D1(d:=r[2])and d<=t and b.row_final(m,r,s,c.get(_be))and(m!=cr or re.fullmatch(m9,k)):
    x,_,e=k.partition('|');y=f.get((m,k))or(k.replace('.','-')if m=='US'else k+(mL if r[-1]in l else m4)if m==cr else e.replace('.','-').replace(' ','-')+j.get(x,'?')if m=='EUROPE'else k.rstrip('.').replace('.','-').replace(' ','-')+'.L'if m=='UK'else k.replace(' ','-').rstrip('.')+{'JAPAN':'.T','HK':'.HK'}.get(m,'?'))
    if len(y)<=15 and set(y)<=b._TICKER_OK and h(y)[0]==m:a.append((y,d,p,str(r[3]or h(y)[1])))
 return{_i:gp,_4:a and _pit_write(root,lambda o:_pit_shard_rows(o,a,str(kW(t)-ck(10))))or 0,oE:len(a)}
def consensus_13f(fetch,index,now,cusip_map=None,primary_positions=None,cache_path_peer=None):
 m=(_try(lambda:_i2(CUSIP_MAP),{})or{}).get(f0)or()
 if not m:return None
 y=load_cusip_map()if cusip_map is None else cusip_map;z,A,B,g={},[],{},{};b=dict(cp.safe_read_json(cache_path_peer,{})or{})if cache_path_peer else{};pc_dirty=False;i=lambda p:max(0.,float(p.get(mO)or 0.)-float(p.get(py)or 0.));j=sum(i(p)for p in primary_positions or()if(p.get(l9)or 0)>0)
 for p in primary_positions or():
  if(t:=p.get(_ak))and(n:=float(p.get(l9)or 0.))>0:
   z.setdefault(t,set()).add(fL);C=round((i(p)/j)*100.,2)if j>0 else 0.;D=p.get(cV);o=qoq_action(D,n)if D is not None or p.get(_i)==nC else((p.get(eM)or{}).get(lL)or nQ);B.setdefault(t,{})[fL]={lL:o,bO:C}
 def a(Q,P,S):
  nonlocal pc_dirty;T=f"{Q}:{','.join(dn(r[0]for r in P))}"
  if T in b and _7(b[T],dict):return b[T],P[-1][1]
  _,U,_,(_,V)=pM(fetch,P,c=S,A=Q);W,_=_h([r for r in U if _S(r)],index,y);R={k:[v[_ak],v[l9],v[mO]]for k,v in W.items()if v.get(_ak)and v[l9]>0}
  if cache_path_peer:b[T]=R;pc_dirty=True
  return R,V
 for f in m:
  q,s=str(f.get(_u)or'').zfill(10),str(f.get(bi)or'')
  if not s or q==CIK:continue
  try:
   E=D0(fetch(f'https://data.sec.gov/submissions/CIK{q}.json').decode());u=_C((E.get(l8)or{})[_bK])
   if not(h:=_y(u,now.date())):continue
   l=dn(h,reverse=True);w=l[0]
   if(now.date()-kW(w)).days>STALE_13F_DAYS:continue
   F=dict(zip(u[k1],u[n4]));c,G=a(q,h[w],F);d=sum(v[2]for v in c.values());e=_try(lambda:a(q,h[l[1]],F)[0],None,Exception)if len(l)>1 else None;H=dn(c.values(),key=lambda r:-r[2])[:15];I=[x[0]for x in H];J=[]
   for t,K,L in H:
    z.setdefault(t,set()).add(s);C=round(L*100./d,2)if d>0 else 0.;o=qoq_action((M[1]if(M:=e.get(t))else None),K)if e is not None else nQ;B.setdefault(t,{})[s]={lL:o,bO:C};J.append({_ak:t,lL:o,bO:C})
   A.append({bi:s,k3:str(f.get(k3)or s),hO:str(f.get(hO)or''),mS:w,dT:G,'top':I[:8],jV:J})
  except Exception as N:g[s]=fail_reason(N)[0];continue
 if pc_dirty and cache_path_peer:_try(lambda:atomic_write_json(cache_path_peer,dict(list(b.items())[-96:])),None,Exception)
 return{'funds':A,ka:{t:dn(P)for t,P in dn(z.items())if len(P)>=2},eM:{t:B[t]for t in dn(B)},**({aZ:g}if g else{})}if A else None
def collect_leopold_13f(root,now,*,fetch=None,force=False,deadline=None,clock_fn=lU,sleep_fn=time.sleep,max_rps=r1):
 m=_a[lG];e=_e2(root,lG);c=e.with_name(cH)
 if deadline is not None and deadline-clock_fn()<r0:return{_k:lG,_i:lR}
 if not force and _B(e,now,m[lF]):return{_k:lG,_i:lm}
 if not force and _B(c,now,r2):return{_k:lG,_i:f1}
 j=SecRateLimiter(max_rps=max_rps,sleep_fn=sleep_fn);g=Path(root).resolve();d={kK:0};h=lambda p:(atomic_write_bytes(c,json.dumps({_be:_iso(now)}).encode()),p)[1]
 try:o=fetch or sec_fetcher(pace=0.);l=_j(g,j,o,SEC_LOCK_WAIT_SECONDS,f=LEOPOLD_13F_MAX_REQUESTS,n=bb,d=deadline,c=clock_fn,a=d);b=l(SUBMISSIONS);i=ticker_index(g/bn);a=build(lambda u:b if u==SUBMISSIONS else l(u),i,now)
 except _ac:return{_k:lG,_i:lJ,kK:d[kK]}
 except Exception as n:return h({_k:lG,_i:qx,mu:type(n).__name__,kK:d[kK]})
 if a.get(n_)!=eG:return h({_k:lG,_i:d4,n_:a.get(n_),kK:d[kK]})
 if fetch is None and(f:=_try(lambda:consensus_13f(_j(g,j,_r(),SEC_LOCK_WAIT_SECONDS,f=LEOPOLD_13F_MAX_REQUESTS,n=bb,d=deadline,c=clock_fn,a={kK:0}),i,now,primary_positions=a.get(pW),cache_path_peer=e.with_name(dX)))):a[gZ]=f
 c.unlink(missing_ok=True);atomic_write_bytes(e,json.dumps(a,ensure_ascii=False,allow_nan=False).encode());return{_k:lG,_i:gp,mS:a[gs][mS],kK:d[kK]}
sk=lambda v:[str(r[0])for r in v.get('k8')or()if _7(r,(list,tuple))and r]+[str(r[1])for r in v.get('kl')or()if _7(r,(list,tuple))and len(r)>1]+[str(x[0])for k,x in((v.get(mo)or{}).items()if _7(v.get(mo),dict)else())if k!='b5'and _7(x,(list,tuple))and x]+[str(d)for d in((v.get(mo)or{}).get('b5')or()if _7(v.get(mo),dict)else())if _7(d,str)]
def collect_sec_filings(root,now,*,fetch=None,limiter=None,max_rps=DEFAULT_SEC_RPS,lock_wait_seconds=SEC_LOCK_WAIT_SECONDS,deadline=None,clock_fn=lU,force=False,cache_dir=None):
 G=_a[mi]
 if deadline is not None and deadline-clock_fn()<_d2:return{_k:mi,_i:lR}
 u=load_fresh_cache(root,mi,now,max_age_hours=G[lF])if G[lF]>0 else None;Q=cp;import bottleneck_top20_v3 as actions;R=ld();b=Path(root).resolve();A=Q.load(b)or{};C=m6(b/bP)or{};g=(now.date()-ck(400)).isoformat();l=(now.date()-ck(365)).isoformat();N=lambda P:{s for s in(str(x or'').upper()for x in P)if'.'not in s and actions.SYMBOL.fullmatch(s)};h=dn(N(Q.symbols(b))|N(r.get(kL)for k in(_t,_PC['s6z'])for r in A.get(k)or()if _7(r,dict))|N(r.get(kL)for r in A.get(kA)or()if _7(r,dict)and str(r.get(jf)or'')>=l)|N(s for d,e in((C.get(nO)or{}).items()if _7(C,dict)and _7(C.get(nO),dict)else())if str(d)>=l and _7(e,dict)for s in e.get('exited')or{}))
 if not force and u is not None and(u.get(lh)or{}).get(mU)and _try(lambda:not any(s not in(O:=(u.get(lh)or{}).get(lu)or{})or not O[s].get('u')and O[s].get(lQ)!=pp for s in h),True,Exception):return{_k:mi,_i:lm}
 b,i,B=oK(root,limiter,max_rps,cache_dir);fetch=fetch or _r();y={nN:False};c=_j(b,B,fetch,lock_wait_seconds,f=SEC_FILINGS_MAX_REQUESTS,n=p5);m=C.get(nO)if _7(C,dict)and _7(C.get(nO),dict)else{};n=m[max(m)]if m and _7(m[max(m)],dict)else{};I=[*(A.get(_dm)or()if _7(A.get(_dm),(list,dict))else()),*(n.get(_dm)or{}if _7(n.get(_dm),dict)else()),*(r.get(kL)for r in A.get(pw)or()if _7(r,dict))]
 try:J={t:e[_u]for e in parse_sec_universe((i/oT).read_bytes())for t in e[kZ]};p=list(dict.fromkeys([*h,*dn(N(I)-set(h)),*dn(N(r.get('t')for r in _try(lambda:R.ranked(_old_payload(root,lH,now).get(lu)or{})[:240],[],Exception))-set(h)),*dn(N(e.get(cN)for e in(m6(b/b7)or{}).get(mZ)or()))]))
 except(*md,KeyError,TypeError):return{_k:mi,_i:fM}
 o=dict(_old_payload(root,mi,now).get(lu,{}));a={k:v for k,v in o.items()if _7(v,dict)and(str(v.get('u')or'')>=g or max(sk(v),default='')>=g)};L=m8(now);z=0;K=0;D=set(h)
 for f in dn(p,key=lambda s:(s not in D,str((o.get(s)or{}).get('u')or''))):
  if deadline is not None and clock_fn()>=deadline:a[f]=o.get(f)or{lQ:oh};continue
  if type(E:=J.get(f))is not int:a[f]={**(o.get(f)or{}),lQ:pp};continue
  try:H=D0(c(_q.format(cik=E)).decode());_req(int(H.get(_u,-1))==E,p6);F=m6(i/l6/f'CIK{E:010d}.json');a[f]={'u':L,_u:E,**_m7((H.get(l8)or{}).get(_bK),E,now.date(),c,F if _7(F,dict)else None,o.get(f),str(H.get(k3)or'')),**merger_target((H.get(l8)or{}).get(_bK),E,now.date(),c,(w:=o.get(f)or{}).get('mt')),**merger_role((H.get(l8)or{}).get(_bK),E,now.date(),c,str(H.get(k3)or''),w.get('ml')),**merger_end((H.get(l8)or{}).get(_bK),E,now.date(),c,w.get('me'),str(H.get(k3)or''))};K+=1
  except _ac:y[nN]=True;a[f]=o.get(f)or{lQ:oh};break
  except(*md,TypeError,KeyError,UnicodeError)as M:
   if _7(M,TimeoutError)and str(M)==p5:a[f]=o.get(f)or{lQ:oh};break
   w=o.get(f)or{};q=int(w.get('f',0))+1;a[f]={**w,'f':q}if w.get('u')and q<_c1 else{lQ:nB,'f':q};z+=1
 [a.setdefault(f,o.get(f)or{lQ:oh})for f in h];j=not y[nN]and all((a[s].get('u')or'')==L for s in h if a[s].get(lQ)!=pp);write_stamped_cache(root,mi,{'as_of':L,lu:a,mU:j,kK:B.requests},now=now,max_age_hours=G[ln]);return{_k:mi,_i:lJ if y[nN]else gp if j else l1,m1:len(p),o7:K,kY:z,kK:B.requests,l7:B.max_rps}
_D=8.;_Z=600;_H=12.;_b4=300
def heal_stale_caches(root,now,*,runner=_g,tw_bulk=None,seconds=_Z):
 g=kP();a=_b(root,root/_f);b={};h=_try(lambda:any(g.close_due(m,_n((s or{}).get(_be)or j[_be]),now,s)for j in[_rj(a)]for m,s in(j.get(lT)or{}).items()),False)
 if _B(a,now,_D)and not h:b[qA]=lm
 else:d=runner([sys.executable,cT,str(root/cE),n8,str(0 if h else _D),jo,str(int(seconds)-20),ol,str(a)],root,seconds,_N());b[qA]={0:gp,2:l1}.get(d,f'FAILED:{d}')
 c=rights_gate(root,l0,now);k={}
 if f:=co(lambda:k.update(sync_price_shards_to_pit(root,now=now,skip=(cr,)if c else())),Exception):b[cI]=nW+f
 elif k.get(_4):b[cI]=k[_4]
 if c:b[fC]=pu+','.join(c)
 else:
  if tw_bulk is None:
   l={};f=co(lambda:l.update(sync_tw_official_daily_prices(root,today=now.date(),now=now)),Exception)
   if(i:=f or l.get(aZ))or l.get(_4)or l.get(_i)!=gp:b[jq]=f'FAILED:{i}'if i else l.get(_4)or kV
  else:import global_free_sources as gfs;e=_try(lambda:tw_bulk(Path(root)/gfs.CFG[qj]),None,Exception);b[fC]=kV if not e else f'OK:{len(e)}'
 t=_b(root,root/bw);n=g.last_session(510,now).isoformat()
 if not(root/bj).is_file():pass
 elif t.is_file()and(now.timestamp()-t.stat().st_mtime<10800 or _try(lambda:str(_rj(t)[lK][0][oH])>=n,False,Exception)):b[pB]=lm
 else:d=runner([sys.executable,cT,str(root/bu),ko,jW,_PC['sud'],ol,str(t)],root,_Z,_N());b[pB]=gp if d==0 else f'FAILED:{d}'
 if pB in b:b[_PC['stn']]=_try(lambda:collect_taifex_underlyings(root,now=now),kV,Exception);b[f2]=_try(lambda:collect_taifex_pcr_inst(root,now=now),kV,Exception)
 if(root/bI).is_file():import build_market_quotes_options as mq;u=_b(root,root/bY);b[fD]=gp if _try(lambda:mq.collect(['u'],lambda _:mq._h9(now,u,max_age_hours=24.),time.monotonic()+180)['u']['us'],None,Exception)else kV
 return b
def refresh_revenue_consensus(root,now,*,runner=_g):
 if b:=rights_gate(root,oF,now):return pu+','.join(b)
 a=_b(root,Path(root)/br)
 if _try(lambda:-300<=now.timestamp()-a.stat().st_mtime<_H*3600,False):return lm
 try:c=runner([sys.executable,cT,str(Path(root)/bJ),n8,str(_H),hF,str(a)],Path(root),_b4,_N())
 except(OSError,D4)as d:return nW+type(d).__name__
 return gp if c==0 else f'FAILED:{c}'
n0=kN(_PC['ss8'],re.I);n1=kN(_PC['ss9'],re.I);lj=kN(_PC['ssa'],re.I);lW=kN(_PC['ssb'])
def merger_role(recent,cik,today,get,name,prev=None):
 b=dn((r for r in _rows(recent)if r[0]=='425'and(a:=ly(r[1],today))is not None and 0<=a<=400),key=lambda r:r[1],reverse=True)[:5]
 if not b:return{}
 d={'ml':prev}if prev else{}
 for e in b:
  c=_X(cik,e[2],e[3])
  if not c:continue
  if d and prev[2]==c:return d
  if(f:=kH(get,kG+c))is not None and(m:=lW.search(plain(f)[:20000])):return{'ml':[e[0],e[1],c,int(normalize(m[1])==normalize(name))]}
 return d
mD=kN(_PC['ssc']);nb=kN(_PC['ssd'],re.I)
def k6(a,b):
 import dynamic_pool as dp;s=cl(a,dJ);d=re.escape(dp._issuer_root(b));m=mD.search(s)
 if not d or not lj.search(s)or m and re.search(rf'\b{d}\b[^“”"()]*$',s[max(0,m.start()-160):m.start()],re.I):return False
 c=kN(rf'\b{d}\b'+(_PC['stu']if m else''),re.I);t=a[max(0,a.find(s[:200])):][:30000];return any(c.search(h[1])for r in re.finditer(fP,t,re.I)for h in nb.finditer(t[max(0,r.start()-1500):r.start()]))
def merger_end(recent,cik,today,get,prev=None,name=''):
 import bottleneck_top20_v3 as ca;n=ld();d=_rows(recent);a={x[2]:x for x in prev or()};h=[]
 for e,b,j,k,c in d:
  s={i.strip()for i in c.split(',')};f=_X(cik,j,k);l=ly(b,today)
  if e not in(cL,bx)or not f or l is None or not 0<=l<=400:continue
  if{i0,'5.01'}<=s:
   if any(r[0]in n.TERMINAL_FORMS and mP(r[1])and abs((kW(r[1])-kW(b)).days)<=15 for r in d):h.append([b,'CLOSED',f])
  elif x:=a.get(f):h.append(x)
  elif(dJ in s and l<=90 or fR in s and any(r[0]in(*ca.FORMS,kC,kD)and r[1]<=b for r in d))and(m:=kH(get,kG+f))is not None:t=plain(m);g=lj.search(cl(t,fR))and not lj.search(cl(t,dJ));h.append([b,jd if g else'SIGNED'if k6(t,name)else'',f])
 return{'me':h}if h else{}
def merger_target(recent,cik,today,get,prev=None):
 c=pN(recent,(kb,kd,fE),today,400);a=c and _X(cik,c[2],c[3])
 if not a:return{}
 if prev and prev[2]==a:return{'mt':prev}
 if(d:=kH(get,kG+a))is None:return{'mt':prev}if prev else{}
 b=plain(d)[:30000];return{'mt':[c[0],c[1],a,int(c[0]==fE or bool(n0.search(b))and not n1.search(b))]}
def refresh_company_profile(root,*,runner=_g):
 try:c=runner([sys.executable,cT,str(Path(root)/cY),'--runtime-root',str(root),_PC['s5o'],'20',g5,'240'],Path(root),300,_N())
 except(OSError,D4)as d:return nW+type(d).__name__
 return gp if c==0 else f'FAILED:{c}'
def last_steps(root,runner,b):
 import earnings_dates,state_backup,track_record;a=600. if _try(lambda:state_backup.is_production(root)and state_backup.full_copy_due(Path(state_backup.load_config(root)['target']),_W()),False,Exception)else 0.;return((eb,POST_STEP_MIN_SECONDS,lambda:refresh_revenue_consensus(root,_W(),runner=runner)),(cU,60.,lambda:track_record.run(root,_W())),(eN,POST_STEP_MIN_SECONDS,lambda:pu+oF if rights_gate(root,oF,_W())else earnings_dates.run(root,_W())),(_PC['sto'],POST_STEP_MIN_SECONDS,lambda:refresh_company_profile(root,runner=runner)),(dO,POST_STEP_MIN_SECONDS,lambda:state_backup.run_daily(root,min(b(),900.))),(cb,a,lambda:state_backup.run_daily(root,min(b()-POST_STEP_MIN_SECONDS,1200.),full=True)))
def refresh_dynamic_pool(root,now,*,runner=_g):
 if _slot_busy(root,now,30):return eZ
 try:c=runner([sys.executable,cT,str(Path(root)/dF),'seal','--root',str(root)],Path(root),1800,_N())
 except(OSError,D4)as d:return nW+type(d).__name__
 return gp if c==0 else f'FAILED:{c}'
def pool_step(root,runner,b):a=refresh_dynamic_pool(root,_W(),runner=runner);return refresh_dynamic_pool(root,_W(),runner=runner)if a==nW+'3'and b(nU)else a
_HV=db((lH,lv,_av,lc))
def overdue(root,name,now):h=.5*_a[name][ln]if name in _HV else min(2*_a[name][lF],_a[name][ln]);return _try(lambda:not(_B(_e2(root,name),now,h,allow_future=True)if name in(lZ,lG)else _e(root,name,now,h)),True)
_turns=lambda root:_b(root,Path(root)/cz);mR=lambda root,**k:_try(lambda:cp.within(kJ,lambda _:atomic_write_json(_turns(root),{**_try(lambda:dict(_rj(_turns(root))),{}),**k})),None,Exception);prioritize_offslot_collectors=lambda root,collectors,now:(lambda t:dn(collectors,key=lambda c:(x if(x:=str(t.get(c,'')))<=_iso(now)else'',2 if not overdue(root,c,now)else int(c in _HV))))(_try(lambda:dict(_rj(_turns(root))),{}))
def _cycle_done_since(root,mtime):
 p=Path(root)/_PC['slp']
 if not p.is_file():return False
 with p.open('rb')as f:f.seek(max(0,p.stat().st_size-65536));t=f.read().decode(mG,_bg)
 return any(x[1]=='cycle'and _try(lambda:datetime.strptime(x[0],oB).replace(tzinfo=timezone.utc).timestamp()>=int(mtime),False)for x in(l.split('\t')for l in t.splitlines())if len(x)>=2)
_in_flight=lambda root,a:_try(lambda:-300<=a.timestamp()-(m:=(Path(root)/bB).stat().st_mtime)<cadence.SLOT_TASK_LIMIT_MINUTES*60 and not _cycle_done_since(root,m),False);_slot_busy=lambda root,now,minutes:cadence.overlaps_slot(now,minutes)and not(now.hour in cadence.UTC_SLOTS and _try(lambda:_cycle_done_since(root,now.replace(minute=0,second=0).timestamp()),False))
def run_all(root,*,collectors=COLLECTOR_ORDER,now=None,sec_batch_size=_s,sec_max_rps=DEFAULT_SEC_RPS,force=False,deadline_seconds=_b0,clock_fn=lU):
 e=clock_fn();i=[e];a=now or _W();d=[];b=e+min(deadline_seconds,COLLECTOR_SAFE_STOP_SECONDS);collectors=prioritize_offslot_collectors(root,collectors,a)if collectors==COLLECTOR_ORDER else collectors;f=lambda m,n,h,o:_g(m,n,max(1,min(h,int(b-clock_fn()))),o)
 def g(m,n,h,o):
  with sec_lock.sec_fair_access(root,wait_seconds=SEC_LOCK_WAIT_SECONDS):return f(m,n,h,o)
 if _in_flight(root,a):return{l5:oU,pn:_iso(a),nT:[],kY:0,m2:d3,o1:0}
 if _slot_busy(root,a,cadence.COLLECTOR_TASK_LIMIT_MINUTES):return{l5:oU,pn:_iso(a),nT:[],kY:0,m2:ev,o1:0}
 j={nc:collect_macro_industry,oN:_f1,nG:_k2,lM:collect_identity_shards};l={lv:lambda:collect_sec_companyfacts(root,a,batch_size=sec_batch_size,max_rps=sec_max_rps,deadline=b,clock_fn=clock_fn,force=force),l0:lambda:_f0(root,a,T=force,D=b,C=clock_fn),lZ:lambda:collect_prices_fx_job(root,a,force=force,deadline=b,clock_fn=clock_fn),_av:lambda:collect_nonsec_fundamentals(root,a,force=force,deadline=b,clock_fn=clock_fn),_br:lambda:collect_tw_regulatory(root,a,force=force),lG:lambda:collect_leopold_13f(root,a,force=force,deadline=b,clock_fn=clock_fn),mi:lambda:collect_sec_filings(root,a,force=force,deadline=b,clock_fn=clock_fn,max_rps=sec_max_rps),l2:lambda:_i5(root,a,force=force,deadline=b,clock_fn=clock_fn,max_rps=sec_max_rps),lc:lambda:collect_universe_prices(root,a,deadline=b,clock_fn=clock_fn,max_rps=sec_max_rps),lH:lambda:_g2(root,a,W=False,H=b,G=clock_fn,N=sec_max_rps)};T=_try(lambda:dict(_rj(_turns(root))),{});n=0
 def s():
  with kJ:_try(lambda:atomic_write_json(_turns(root),dict(T)),None,Exception)
 for c in collectors:
  _req(c in _a,f'UNKNOWN_COLLECTOR:{c}')
  if _w(i,a,clock_fn,b):d.append({_k:c,_i:lR});continue
  if k:=rights_gate(root,c,a):d.append({_k:c,_i:n9,nR:k});continue
  t,T[c]=T.get(c,''),_iso(a);n+=1;s()
  try:
   if c in rL:p=pE(lambda:j[c](root,a,force=force,runner=g),lambda:{_k:c,_i:lJ},_ac)
   else:p=l[c]()
  except Exception as q:p={_k:c,_i:kV,mu:type(q).__name__}
  if str(p.get(_i)).startswith((lR,lJ))or n>1 and _w(i,a,clock_fn,b):T[c]=t;s()
  d.append(p)
 return{l5:oU,pn:_iso(a),nT:d,kY:sum(1 for r in d if r.get(_i)==kV),o1:0}
kS=600.
def drain_system_one(root,seconds):
 d=_try(lambda:cp.s1_drain(root,seconds),None,Exception);cadence.append_run_log(root,jG,gp if d else kV,':'.join([*(f'{k}={d[k]}'for k in('asked',j2,'review',kY,'queue')),*(f'{e}={t}s'for e,t in d[kB].items())])if d else'')
def catch_up(root,b,a=(),*,run=None,now=_W):
 n={**{c:behind(root,c,now())for c in _HV},**dict.fromkeys(a,math.inf)}
 while(d:=tuple(c for c in prioritize_offslot_collectors(root,COLLECTOR_ORDER,now())if n.get(c)))and b()>2*POST_STEP_MIN_SECONDS and not(run or run_all)(root,collectors=d,deadline_seconds=b()-60).get(m2):n={c:v if c in _HV and(v:=behind(root,c,now()))<n[c]else 0 for c in d};cadence.append_run_log(root,jM,gp,':'.join(f'{c}={n[c]}'for c in d)[:80])
def main(C=None):
 p=argparse.ArgumentParser(description=__doc__)
 for k,t in('--runtime-root',{_bx:Path,oo:ROOT}),(hE,{oo:','.join(COLLECTOR_ORDER)}),(fF,{_bx:int,oo:_s}),(g0,{_bx:float,oo:DEFAULT_SEC_RPS}),(ke,{lL:qJ}),(f3,{lL:qJ}):p.add_argument(k,**t)
 d=p.parse_args(C);c=d.runtime_root.resolve();b=tuple(i.strip()for i in d.collectors.split(',')if i.strip())
 if j:=[s for m,s in((not(c/dH).is_file(),dh),(d.sec_max_rps<=0 or d.sec_max_rps>pG,cg),(not b or any(i not in _a for i in b),cF))if m]:print(j[0],file=sys.stderr);return 1
 if d.offline_check:l=_W();print(json.dumps({_i:d6,'fresh':{n:r8(c,n,l)for n in b},l7:d.sec_max_rps,nK:stale_lines(c,l)},sort_keys=True));return 0
 u=time.monotonic();f=lambda o,q,h,r:_try(lambda:_g(o,q,max(1,min(h,int(u+TASK_STOP_SECONDS-time.monotonic()))),r),124,D4);I=None;g=lambda:u+TASK_STOP_SECONDS-time.monotonic();v=[]
 def D(L):import state_backup;M=state_backup.repair(c,L,g());v.append(M);M and _try(lambda:sync_price_shards_to_pit(c,now=_W()),None,Exception);return M
 if J:=_try(lambda:__import__('state_backup').probe(c),'',Exception):D(J)
 if not _in_flight(c,_W())and _try(lambda:bool(cp.pool_stale(cp.safe_read_json(c/oA),_W(),3)),False):I=pool_step(c,f,D);cadence.append_run_log(c,nU,gp if I==gp else ot if I.startswith(ot)else kV,('pre:'+I.split(':',1)[-1])[:40])
 def y():
  r={P:_try(Q,kV,Exception)if g()>O else lR for P,O,Q in((cZ,POST_STEP_MIN_SECONDS+300,lambda:__import__('nonus_events').run(c,_W())),(cd,POST_STEP_MIN_SECONDS,lambda:heal_stale_caches(c,_W(),runner=f,seconds=min(_Z,g()-60))),*last_steps(c,f,g))};mR(c,steps=lR in r.values()and not z);return r
 try:
  E=not(_in_flight(c,_W())or _slot_busy(c,_W(),cadence.COLLECTOR_TASK_LIMIT_MINUTES));z=E and bool(_try(lambda:dict(_rj(_turns(c))).get('steps')))
  if E:mR(c,steps=not z)
  A=y()if z else{};a=run_all(c,collectors=b,sec_batch_size=d.sec_batch_size,sec_max_rps=d.sec_max_rps,force=d.force,deadline_seconds=max(60.,g()-POST_STEP_MIN_SECONDS))
  if A:a.update(A)
  if not a.get(m2):
   a[nU]=K=I if I==gp else pool_step(c,f,D)if g()>120. else lR;cadence.append_run_log(c,nU,gp if K==gp else ot if K.startswith(ot)else kV,K.split(':',1)[1]if':'in K else K);a.update(A or y())
   if not any(v)and re.search(_PC['sue'],str(a)):D('step')
   import retention;a[cc]=_try(lambda:retention.run(c,apply=True,in_collector=True,daily=True,seconds=min(g(),900.),echo=lambda _:None),kV,Exception)if g()>POST_STEP_MIN_SECONDS else lR
  for k in dO,cb,cc:a.get(k)==kV and cadence.append_run_log(c,k,kV)
  F=lambda x:re.sub(_PC['s8s'],'_',x)[:80];G=a.get(cd);B=[(r[_k],':'.join(str(r[k])for k in(_i,mu,kI)if r.get(k)))for r in a[nT]]+[(k,a.get(k))for k in(cZ,eb,cU,eN,_PC['sto'])]+[(k,a[k])for k in(dO,cb,cc)if a.get(k)==lR]+(list(G.items())if _7(G,dict)else[(cd,G)])
  for H,r in B:
   if _7(r,str)and not r.startswith((gp,lm)):w,_,J=r.partition(':');cadence.append_run_log(c,_k,F(w),F(H+(':'+J if J else'')))
  a[kY]+=str(a.get(nU)).startswith(kV);_try(lambda:source_silence.watch(c,_W()),None,Exception);a[nK]=stale_lines(c,_W());[cadence.append_run_log(c,nK,F(x))for x in a[nK]];print(json.dumps(a,sort_keys=True,separators=(',',':')));cadence.append_run_log(c,c7,gp if a[kY]==0 else kV,a.get(m2)or f"failed={a['failed']}")
  if not a.get(m2)and g()>POST_STEP_MIN_SECONDS:drain_system_one(c,min(kS,g()-60))
  if not a.get(m2):_try(lambda:catch_up(c,g,[r[_k]for r in a[nT]if r.get(_i)==lR]),None,Exception)
 except Exception as e:cadence.append_run_log(c,c7,ki,type(e).__name__);raise
 return 0 if a[kY]==0 else 1
def _end_with_wrapper(root,seconds=TASK_STOP_SECONDS+240,phase=c7):
 import ctypes,struct,threading;k=ctypes.WinDLL(jH)
 for b in ft,e0,h8:getattr(k,b).restype=ctypes.c_void_p
 h=ctypes.c_void_p;e=h(k.CreateJobObjectW(None,None));c=ctypes.create_string_buffer(144);struct.pack_into('<I',c,16,0x2000)
 if k.SetInformationJobObject(e,9,c,144):k.AssignProcessToJobObject(e,h(k.GetCurrentProcess()))
 a=k.OpenProcess(0x100000,False,os.getppid())
 def d():
  f=a and k.WaitForSingleObject(h(a),int(seconds*1000))==0
  if not a:time.sleep(seconds)
  cadence.append_run_log(root,phase,kV,hG if f else i1);os._exit(1)
 threading.Thread(target=d,daemon=True).start()
sl=_PC['srx'];qX=.01;sm=45;so=nC,'ADD',pZ,oP,nQ;sq=lambda a,d,b:c.get(_ak)if(c:=b.get(a[k5]or''))else qR(a[mh],d)if a[mh]else None;sec_fetcher=lambda pace=.15:pI(lambda p:_req(p.scheme==ow and(p.hostname==o0 and p.path.startswith(hm)or p.hostname==nh and p.path.startswith(f'/Archives/edgar/data/{int(CIK)}/'))and not p.username and not p.password and p.port in(None,443)and not p.query and not p.fragment,dC),b=cJ,d=c_,c=rz,f=60.,h=pace)
def _G(accession,cik=CIK):_req(_7(accession,str)and k4(_PC['sfd'],accession),c9);return f"https://www.sec.gov/Archives/edgar/data/{int(cik)}/{accession.replace('-','')}/"
def ss(d,b,f=CIK):
 c=_G(b,f);a=[];h=D0(d(c+pC).decode())[nV][nP]
 for e in h:
  if _7(g:=e.get(k3),str)and k4(_PC['suf'],g,re.I)and ih not in g.lower():
   i=_try(lambda u=c+g:D3(d(u)),exc=(ET.ParseError,ValueError,OSError))
   if i is not None and _c4(i.tag).lower()==fQ:a.append((c+g,kX(i)))
 if len(a)>1 and f!=CIK:a=[max(a,key=lambda x:('info'in x[0].lower(),len(x[1])))]
 _req(len(a)==1,bD);return a[0]
def su(a,accession,cik=CIK):
 p=_try(lambda:D3(a(_G(accession,cik)+qn)),exc=(ET.ParseError,OSError,KeyError,ValueError))
 if p is not None or cik==CIK:return p
 c=_G(accession,cik)
 for e in _try(lambda:D0(a(c+pC).decode())[nV][nP],(),Exception):
  if _7(g:=e.get(k3),str)and g.lower().endswith(i2)and(b:=_try(lambda u=c+g:D3(a(u)),exc=(ET.ParseError,OSError,KeyError,ValueError)))is not None and _c4(b.tag).lower()==f5:return b
 return None
def pM(s,d,j=None,*,c=None,A=CIK):
 C=A==CIK;_req(d and len({m[2]for m in d})==1,cy);g={};r={}
 for h,u in(c or{}).items():
  if u:E=datetime.fromisoformat(u.replace('Z','+00:00'));_req(E.tzinfo is not None,bQ);g[h]=E.astimezone(mw)
 [r.setdefault(i,[]).append(h)for h,i,_,o in d if o==nS]
 if C:_req(not any(len(l)>1 and(any(a not in g for a in l)or len({g[a]for a in l})!=len(l))for l in r.values()),ce)
 f=dn(d,key=lambda B:(B[1],g.get(B[0],datetime.min.replace(tzinfo=mw)),B[3]==nS,B[0]));z='';v=[];e=[];b=False
 for h,i,p,o in f:
  w,k=ss(s,h,A);q=su(s,h,A)if(C or j is not None or o==nS)else None
  if C and q is not None and(x:=next(((n.text or'').strip()for n in q.iter()if _c4(n.tag)in(_PC['swa'],gO)),None))is not None:_req(nu(x)==p,cB)
  y=rE(k,rD(q))if j is not None else None
  if o==nS:
   t=_l2(q)or(None if C else(pA if b and len(k)*4<len(v)else dw));e.append({_aR:h,dT:i,mS:p,_bx:t});_req(t in(pA,dw),cq)
   if t==pA:
    if C:_req(b,ct)
    v.extend(k);b=True;z=w
    if y is not None:j.append(y)
    continue
  elif C:_req(o==pr and not b,bV)
  v=k;b=True;z=w
  if y is not None:j[:]=[y]
 return z,v,e,(f[-1][0],f[-1][1])
def sv(e):
 a={mh:None,k5:None,lA:None,lo:None,mI:None,ne:False}
 try:i=D3(e)
 except(ET.ParseError,ValueError):return qS(e.decode(errors=_bg),a)
 b=[];c=set()
 for n in i.iter():
  h=_c4(n.tag);f=(n.text or'').strip()
  if h==fG:c|={(g.text or'').strip().lstrip('0')for g in n if _c4(g.tag)==_u}
  elif h in(qI,qD)and f and not a[mh]:a[mh]=f
  elif h in(ff,iq,k5)and f and not a[k5]:a[k5]=f
  elif h in(iw,_PC['svu'])and f and not a[lA]:a[lA]=nu(f)
  elif h in(_PC['svv'],_PC['svw']):b.append({_c4(g.tag):(g.text or'').strip()for g in n.iter()})
 if len(d:=[p for p in b if p.get(_PC['swe'],'').lstrip('0')==CIK.lstrip('0')or CIK.lstrip('0')in c and' '.join(p.get(_PC['swh'],'').lower().split())==sl])==1:a[lo],a[mI],a[ne]=my(d[0].get(_PC['suu'])or d[0].get(_PC['suv'])),my(d[0].get(gG)or d[0].get(hR)),True
 return qS(e.decode(errors=_bg),a)if not b and not a[k5]else a
def sw(b,c,a):
 for d in dict.fromkeys([qn]+([str(a).rsplit('/',1)[-1]]if a else[])):
  try:u=_G(c)+d;return sv(b(u)),u
  except(OSError,KeyError,ValueError):pass
 return None,None
def sy(k,a,d,l,b=None):
 h=dn(((str(a[lO][i]),a[k1][i],i)for i,f in cm(a[kM])if f in rx and str(a[lO][i])>d),reverse=1)
 if len(h)>qQ and b is not None:b.append({_i:dP,l3:_PC['stv']})
 j=set(l.values());g=[]
 for o,p,q in h[:qQ]:
  e=o;m=p;i=q
  if not(r:=(a.get(mJ)or[None]*(i+1))[i]):
   if b is not None:b.append({kM:a[kM][i],dT:e,_i:oQ,l3:_PC['suw']})
  else:
   n=_G(m)+str(r).rsplit('/',1)[-1]
   if(c:=_try(lambda:_c7(k(n)),exc=(ET.ParseError,OSError,KeyError,ValueError,TypeError)))is None:
    if b is not None:b.append({kM:a[kM][i],dT:e,_i:oQ,l3:_PC['sve']})
   elif rG(c[gj]):t,s=rH(c[pz]);g.append({kM:a[kM][i],_aR:m,dT:e,lA:s,mh:c[mF]or None,k5:None,_ak:c[kL]if c[kL]in j else None,lo:t,mI:None,lN:n,ne:True})
 return g
def sA(k,c,b,l,f,d=None):
 h=[]
 for i,j in cm(c[kM]):
  if not(j not in _e1 or str(c[lO][i])<=b):
   n=c[k1][i];g=c[lO][i];o=(c.get(mJ)or[None]*(i+1))[i];a,m=sw(k,n,o);a=a or{mh:None,k5:None,lA:None,lo:None,mI:None}
   if m is None and d is not None:d.append({kM:j,dT:g,_i:oQ,l3:_PC['sux']})
   if not a.get(ne):
    a[lo]=None;a[mI]=None
    if m is not None and d is not None:d.append({kM:j,dT:g,_i:dj,l3:_PC['svf']})
   h.append({kM:j,_aR:n,dT:g,lA:a[lA],mh:a[mh],k5:a[k5],_ak:sq(a,l,f),lo:a[lo],mI:a[mI],lN:m,ne:a.get(ne,False)})
 return dn(h+sy(k,c,b,l,d),key=lambda e:(e[dT],e[_aR]),reverse=1)
def _h(f,h,b):
 a={};d={jI:sum(r[lP]for r in f if not r[l4]),nz:0.,ny:0.}
 for j in f:
  r=j;c,i=rC(r[mF],r[k5],h,b);e=a.setdefault(c or f"CUSIP:{r['cusip']}",{_ak:c,mF:r[mF],k5:r[k5],'match':i,n3:[],mO:0.,l9:0.,og:0.,py:0.,pi:[],nz:0.,ny:0.})
  if r[k5]not in e[n3]:e[n3].append(r[k5])
  if r[l4]:
   e[pi].append({_bx:r[l4],lP:r[lP],lo:r[lo]});g=nz if r[l4]=='PUT'else ny;e[g]+=r[lP];d[g]+=r[lP]
   if r[l4]==i7 and r.get(pe,'SH')!=gW:e[og]=e[og]+r[lo]
  else:e[mO]+=r[lP];e[l9 if _S(r)else py]+=r[lo]if _S(r)else r[lP]
 return a,d
qoq_action,sB=lambda b,c:(nC if c>0 else nQ)if not b else oP if c<=0 else'ADD'if(a:=c/b-1)>qX else pZ if a<-qX else nQ,lambda g,f:(lambda h:[{'key':c,_ak:(a or b)[_ak],mF:(a or b)[mF],lL:qoq_action(d:=h(b)or None,e:=h(a)),hf:d,hS:e,_PC['srh']:None if not d else round(e/d-1,4),_PC['sro']:a[mO]if a else 0.,_PC['srp']:b[mO]if b else 0.,gH:b[nz]if b else 0.,hg:a[nz]if a else 0.,_PC['srq']:b[ny]if b else 0.,gI:a[ny]if a else 0.}for c in dn(set(g)|set(f))for b,a in((g.get(c),f.get(c)),)])(lambda h:h[l9]+h[og]if h else 0.)
def filing_lag(period,filed):
 b=kW(period);c=kW(filed);a=b+ck(sm)
 while a.weekday()>=5 or a in cp._us_holidays(a.year):a+=ck(1)
 return{nO:(c-b).days,eH:a.isoformat(),jg:max(0,(c-a).days),h9:filed}
sC=lambda d,c,b,*,a=None:(_req(_7(b,list)and len(b)<=8,bU),[(_req(k4(bR,g:=f.get(k3,''))and(not a or g.startswith(f'CIK{a}-')),cu),e:=_C(D0(d(_PC['swb']+g))),[c[k].extend(e[k])for k in c])for f in b])and None
def build(fetch,index,now,cusip_map=None,regime_events=None):
 cusip_map=load_cusip_map()if cusip_map is None else cusip_map;regime_events=rB()if regime_events is None else regime_events;V=D0((L:=fetch(SUBMISSIONS)).decode());_req(V.get(_u)is None or int(V[_u])==int(CIK),cj);g=_C(V[l8][_bK]);h=_y(g,now.date());N=dn(h,reverse=1)[:2]
 if len(N)<2 or any(not any(m[3]==pr for m in h[p])for p in N):sC(fetch,g,V[l8].get('files',[]),a=CIK);h=_y(g,now.date())
 Z=[i for i,f in cm(g[lO])if kW(f)<=now.date()];g={k:[v[i]for i in Z]for k,v in g.items()};R=dict(zip(g[k1],g[n4]));_req(h,gq);u=dn(h,reverse=1);Q=[];d=u[0];X,D,M,(W,F)=pM(fetch,h[d],Q,c=R);b=_l(Q);z=[];y=[];j=None
 if len(u)>1:_,y,P,np=pM(fetch,h[u[1]],z,c=R);j=np[0],np[1],u[1];M+=P
 s={}
 for r in y:
  if not r[l4]:s[r[k5]]=s.get(r[k5],0.)+(r[lo]if _S(r)else 0.)
 w=sum(1 for r in D if not _c0(r[k5]));q=sum(r[lP]for r in D if not r[l4]);A=sum(r[lP]for r in y if not r[l4]);t,O=_h(D,index,cusip_map);K,_=_h(y,index,cusip_map);l=[{_i:dq,l3:_PC['stw']}]if j is not None and _l(z)[_i]!=pb else[];C=sA(fetch,g,d,index,cusip_map,l);H=stale_quarter(d,now);a=[e for e in regime_events if d<e[_PC['suy']]and d<e[mr]];Y=now.strftime(jJ);l.extend({kM:e[kM],dT:e[dT],_i:d5,l3:_PC['stx']}for e in C if e.get(lA)and e[lA]>e[dT]);G=any(Y>e[ei]for e in a);J=bool(A)and q<.1*A;o=sB(K,t)if j is not None else[];S={r['key']:r for r in o}
 for k,E in t.items():E[eM],E[ii],E[_PC['sty']]=S.get(k),round(E[mO]/q,4)if q else 0.,H[nJ];I=[s[c]for c in E[n3]if c in s];B=sum(I)if I else None;E[cV],E[g6],E[_i]=B,None if B is None else E[l9]-B,g7 if j is None else nC if E[eM][lL]==nC else'HELD';nw=next((e for e in C if(e[k5]==E[k5]or E[_ak]and e[_ak]==E[_ak])and(e.get(lA)is None or d<e[lA]<=e[dT])),None);E[e4]=nw;E[_PC['sg']],E[f6]=currency(E,small_book=J,regimes=a,event=nw,recon_mismatch=b[_i]==nD)
 U={bi:(a or regime_events)[0][bi],kf:bool(a),nJ:round(math.prod(float(e[nJ])for e in a),6)if a else 1.,gy:G}if regime_events else None;T=_PC['st1']+(f" Regime event {a[0]['id']} ({a[0]['kind']}, {a[0]['date']}, press reports of one lineage, no primary confirmation) is later than the 13F period: positions are discounted by currency_factor."if a else'')
 if b[_i]in(oa,nD,oS):l.append({_i:b[_i],l3:_PC['stz']})
 if w:l.append({_i:cW,l3:_PC['su0']})
 return{gr:2,_be:pD(now),_PC['sn8']:nY(L),n_:l1 if l else eG,fu:eO if l else da,gT:l,gU:H,'fund':_PC['st3'],_u:CIK,jh:cS,gs:{_aR:W,dT:F,mS:d,'url':X,p0:b,gz:w},hy:None if j is None else{_aR:j[0],dT:j[1],mS:j[2],p0:_l(z)},iI:filing_lag(d,F),'exits':[r for r in o if r[lL]==oP],iJ:{n:sum(1 for r in o if r[lL]==n)for n in so},iK:M,gV:q,hz:O,pW:dn(t.values(),key=lambda x:-x[mO]),pm:C,'regime':U,_PC['st2']:G,'caveat':T}
LP_folder_url=_G;LP_build=build;kG=_PC['sdr'];sD=30;sE=2;_J=2
def kH(a,b):
 try:return a(b)
 except(_ac,TimeoutError):raise
 except oJ:return
_X=lambda cik,accession,a:(lambda c,b:f'{int(cik)}/{b}/{c}'if k4(ku,b)and k4(_PC['suz'],c)else None)(str(a).rsplit('/',1)[-1],str(accession).replace('-',''))
def _rows(recent):return[]if not _7(recent,dict)or len(b:=[recent.get(k)for k in(kM,lO,k1,mJ)])!=4 or any(not _7(c,list)for c in b)or len({len(c)for c in b})!=1 else[(f,d,a,p,str(i))for f,d,a,p,i in zip(*b,recent.get(lK)if _7(recent.get(lK),list)and len(recent.get(lK))==len(b[0])else['']*len(b[0]))if all(_7(x,str)for x in(f,d,a,p))]
sF=ROOT/m0/d0;_n7=lambda:_rj(sF);ly=lambda filed,today:mP(filed)and(today-kW(filed)).days if k4(qe,str(filed or''))and mP(filed)else None;_s2=lambda e,m,h:(lambda d:dn(dn(dn({f:[b,f,k]for j,b,a,c,g in reversed(dn(_rows(e),key=lambda r:(r[1],r[2]),reverse=1))if j in(cL,bx)and(l:=ly(b,h))is not None and 0<=l<=int(d[oe])and(k:=_X(m,a,c))for f in{i.strip()for i in g.split(',')}&d[lK].keys()}.values(),key=lambda r:(r[0],r[1]),reverse=1),key=lambda r:d[lK][r[1]][g1]!='利空')[:int(d[h2])],key=lambda r:(r[0],r[1]),reverse=1))(_n7());sG=lambda c,i,e,f=sD:[[g,d,h]for g,d,a,b in dn(__import__('bottleneck_top20_v3').merger_rows(c,e,f),key=lambda r:r[1],reverse=1)if(h:=_X(i,a,b))][:sE];SHELF_FORMS=gQ,'S-3ASR',gR,'F-3ASR';sH=3*365;_K=365;_R=135;qY=6000000;sI=8000;sJ=kN(_PC['sse'],re.I);sK=kN(_PC['ssf'],re.I);sL=kN(_PC['ssg'],re.I);qZ=kN(_PC['ssh'],re.I);sM=kN(_PC['ssi']);plain=lambda a:_ed(nM,' ',qP(_ed(pg,' ',(a.decode(mG,_bg)if _7(a,bytes)else a)[:qY*3]))).strip()[:qY];mE=lambda a,b:float(a.replace(',',''))*{kq:1e6,pj:1e9}.get((b or'').lower(),1.);sN=lambda a:mE(m[1],m[2])if(m:=sJ.search(plain(a)[:60000]))else None;pN=lambda a,b,c,d:max(e,key=lambda r:r[1])if(e:=[r for r in _rows(a)if r[0]in b and(f:=ly(r[1],c))is not None and 0<=f<=d])else None;kT=365;KILLER_TEXT_CODES={dI,iA,cG,'15-12B','15-12G','15-15D'}
def false_killer(code,a,e):
 def f(g):return re.search(g,d,re.I)is not None
 d=re.sub(_PC['st4'],'',plain(e),flags=re.I)
 if code.startswith('15-'):
  b=re.search(_PC['stp'],d,re.I);return bool(b and re.search(_PC['sv0'],b[1],re.I))or f(_PC['sug'])and f(_PC['suh'])
 if code==dI:return f(_PC['su1'])and not f(_PC['sui'])
 if code==cG:
  c=set(re.findall(_PC['su2'],d))
  if c and all(r.startswith(('5605','5606','303A'))for r in c)and not f(_PC['suj']):return True
  if len(c)==1 and f(_PC['su3']):return True
  return f(_PC['su4'])and not f(_PC['suk'])
 return bool({fR,i0}&set(a))and f(_PC['stq'])and not f(_PC['su5'])
kF={cG:(iL,{jN,jO,iW,fH}),iA:(iM,{iX,fH})};lk=30
def lz(a,b,priority):
 if c:=cp.s1_key(a,{fv:b}):cp.s1_ask(a,{fv:b},priority=priority)
 return c
def cl(b,c):
 a=[b[m.start():]for m in re.finditer(jX+re.escape(c),b,re.I)];d=[re.search(_PC['str'],p[12:])for p in a];return max((p[:12+e.start()]if e else p for p,e in zip(a,d)),key=len,default='')[:1800]
def lr(b,key,c):
 a=cp.s1_answer(key);return a in kF[b][1]and(a!=fH or c>=lk)
def drop_false_killers(recent,cik,today,get,seen=None):
 seen=seen if _7(seen,dict)else{};b={}
 if not _rows(recent):return recent,b
 e=list(recent[kM]);f=recent.get(lK);f=list(f)if _7(f,list)and len(f)==len(e)else['']*len(e)
 for i,(j,g,a,n)in cm(zip(recent[kM],recent[lO],recent[k1],recent[mJ])):
  if(o:=ly(g,today))is None or not 0<=o<=kT:continue
  h=[c.strip()for c in str(f[i]).split(',')]if j in(cL,bx)else[j]
  for k in dn(KILLER_TEXT_CODES.intersection(h)):
   p=f'{a}|{k}';d=seen.get(p)
   if d is None and(l:=_X(cik,a,n))and(q:=kH(get,kG+l))is not None:
    d=int(false_killer(k,h,q))
    if not d and k in kF and(m:=cl(plain(q),k)):d=lz(kF[k][0],m,1)or 0
   if d is None:continue
   b[p]=d
   if d==1 or _7(d,str)and lr(k,d,o):h.remove(k)
  if j in(cL,bx):f[i]=','.join(h)
  elif not h:e[i]=''
 return{**recent,kM:e,lK:f},b
def killers_meta(recent,cik,today,days=None):
 w=ld();h=2*(w.KILLER_WINDOW_DAYS if days is None else int(days));e={};k=_rows(recent);s=today.isoformat();t=recent.get(oC)if _7(recent,dict)else None;m={(r[0],r[1],r[2]):str(p or'')for r,p in zip(zip(recent[kM],recent[lO],recent[k1]),t)}if _7(t,list)and len(t)==len(recent.get(kM)or())else{};n=[(f,d,m.get((f,d,a),''))for f,d,a,u,v in k if d<=s]
 for c,b,o,u,l in dn(k,key=lambda r:(r[1],r[2]),reverse=1):
  if(q:=ly(b,today))is None or not 0<=q<=h:continue
  if c in w.TERMINAL_FORMS:e.setdefault((p7,b,c),[p7,b,c])
  elif c.startswith('NT '):e.setdefault((qh,b,c),[qh,b,c,w.nt_cured_on(n,c,b,j:=m.get((c,b,o),'')),*([j]if j else[])])
  elif c in(cL,bx):
   for g in(i.strip()for i in l.split(',')):
    if g in w.KILLER_ITEMS:e.setdefault((w.KILLER_ITEMS[g],b,g),[w.KILLER_ITEMS[g],b,g])
 return dn(e.values(),key=lambda r:(r[1],r[0],r[2]),reverse=1)
def ls(d,path):
 if ji not in path.lower():return kH(d,kG+path)
 a=path.rsplit('/',1)[0]
 if(e:=kH(d,f'{kG}{a}/index.json'))is None:return
 b=_try(lambda:[str(i[k3])for i in D0(e)[nV][nP]],[],(ValueError,KeyError,TypeError));c=next((n for n in b if k4(_PC['sul'],n,re.I)),None);return kH(d,f'{kG}{a}/{c}')if c else None
def shelf_and_prospectus(recent,cik,today,get,prev=None):
 p=ld();h={};j=(prev or{}).get(mo)or{}if(prev or{}).get('pv')in(1,_J)else{}
 if(g:=pN(recent,SHELF_FORMS,today,sH))and(d:=_X(cik,g[2],g[3])):
  f=j.get('sh');l=kH(get,kG+d)if not(f and f[2]==d)and g[0]in(gQ,gR)else b''
  if l is not None:h['sh']=f if f and f[2]==d else[g[0],g[1],d,sN(l)if g[0]in(gQ,gR)else None]
 a=dn((r for r in _rows(recent)if r[0]==hP and(o:=ly(r[1],today))is not None and 0<=o<=_K),key=lambda r:(r[1],r[2]),reverse=1)[:12]
 if a:
  h['b5']=[r[1]for r in a];i={r[1]:r for r in(prev or{}).get('sp')or()};q=[]
  for _,k,c,t,_ in a:
   if(d:=_X(cik,c,t))is None:continue
   if(r:=i.get(d))is None and(l:=ls(get,d))is not None:
    s=plain(l)[:sI];e=p.parse_offering_text(s,hP);n=re.search(_PC['sum'],s[:1500],re.I);r=[k,d,1 if e[mo]else 0,e[hZ]or(mE(n[1],n[2])if e[mo]and n else None),list(e[iu])]
    if not r[2]:r.append(lz(hj,s[max(0,s.lower().find(_PC['swg'])):][:2600],5))
   if r:q.append(r)
  h['sp']=q
  if r:=next((r for r in q if r[2]),None):h['p']=r[:4]
  elif r:=next((r for r in q if len(r)>5 and cp.s1_answer(r[5])=='ATM'),None):h['p']=[r[0],r[1],1,r[3]];h['s1']=1
  elif q:h['p']=q[0][:4]
  if r:=next((r for r in q if r[4]),None):h['tx']=[r[0],r[1],r[4]]
  elif _7(b:=j.get('tx'),list)and len(b)==3 and b[2]and(m:=ly(str(b[0]),today))is not None and 0<=m<=_K:h['tx']=b
 return h
q1=lambda f,e,k,g:None if(c:=max(((r[dT],float(r[_au]),str(r[fY]))for b in((f or{}).get(lx)or{}).values()for i,h in(b or{}).items()if sM.search(i)for r in((h or{}).get(ew)or{}).get(eC)or[]if r.get(kM)==i8 and _7(r.get(_au),(int,float))and r[_au]>0 and r.get(dT)and r.get(fY)and(j:=ly(str(r[dT]),g))is not None and 0<=j<=_R),key=lambda x:x[0],default=None))is None else[c[0],None,c[1],g1,next((_X(k,a,d)for _,_,a,d,_ in _rows(e)if a==c[2]),None)];q2=lambda a,f,e:a if len(a)<=200 else(lambda b:(lambda d:(lambda c:('…'if b else'')+(c[:k]if d<len(a)and(k:=c.rfind(' '))>=e-b else c)+('…'if d<len(a)else''))(a[b:d]))(b+200 if e-b<=200 else e))(0 if e<=200 else a.rfind(' ',0,max(0,f-80))+1);lw=kN(_PC['ssj'],re.I);kU=kN(_PC['ssk'],re.I);kO=lambda s:q2(s,*(m.span()if(m:=qZ.search(s))else(0,0)))
def _i4(b,a,f=None):
 g=ld();d=None;h=plain(b);c=re.search(eI,h,re.I)
 for s in re.split(_PC['st5'],h):
  if len(s)>700 or not(g._ATM.search(s)and sK.search(s))or lw.search(s):continue
  e=[int(y)for y in re.findall(gD,s)];m=qZ.search(s)
  if m and not kU.search(s)and max(e,default=a)>=a and(m[2]or m[4]or not c):return q2(s,*m.span()),mE(m[1]or m[3],m[2]or m[4])
  if sL.search(s):
   d=d or(kO(s),None)
   if f is not None:f.append(s)
 return d
def _h4(recent,cik,today,facts,get,prev=None,c=None):
 if(g:=pN(recent,(i8,),today,_R))is None:return
 if b:=q1(facts,recent,cik,today):return b
 if not(d:=_X(cik,g[2],g[3])):return
 f=prev if(prev or{}).get('pv')==_J else{};h,a=f.get('qs')or((f.get(mo)or{}).get('q'),[])
 if h and h[4]==d:
  if c is not None:c.extend(a)
  return h
 if(i:=kH(get,kG+d))is None or(e:=_i4(i,(kW(g[1])-ck(60)).year,c))is None:return
 return[g[1],*e,fv,d]
def lt(f,b,c):
 g=next((d for a,d in zip(c[k1],c.get(oC)or())if a.replace('-','')in f[4]),None)
 if not g or not b:return f
 e=next((s for s in b if cp.s1_ask(hT,{oD:g,eY:s},priority=3)not in(jt,f_)),None);return e and[f[0],kO(e),*f[2:]]
sO=dJ,'7.01','8.01';_d1=60;sP=4;q3=2;_j1=240;sQ=kN(_PC['ssl'],re.I);q4=kN(_PC['ssm'],re.I);sR=kN(_PC['ssn']);sS=kN(_PC['sso'],re.I)
def _l5(f,a=''):
 e=[]
 for b in re.split(_PC['st6'],plain(f)):
  if len(b)<=700 and sQ.search(b)and not q4.search(b)and b.count('$')<=3 and len(re.findall(hU,b))>=8:
   c=mE(m[1],m[2])if(m:=sS.search(b))else None;d=next((m[1].strip()for m in sR.finditer(b)if a[:12].lower()not in m[1].lower()or not a),None)
   if c is not None or d is not None:e.append((b if len(b)<=_j1 else b[:_j1].rsplit(' ',1)[0]+'…',c,d[:60]if d else None,b))
 return e
sT=lambda a:next((n for n in dn(_try(lambda:[str(i.get(k3,''))for i in D0(a.decode())[nV][nP]],(),(ValueError,KeyError,TypeError,UnicodeError)))if lC(jb,n,re.I)and k4(_PC['sv1'],n)),None)
def _r5(h,y,o,B,e='',m=None):
 w=(m or{}).get('pv')in(1,_J);t=set((m or{}).get('nx')or[])if w else set();C=[[*r[:5],r[5]if len(r)>5 else None if str(r[1]).endswith('…')else r[1]]for r in(m or{}).get('oq')or(m or{}).get('on')or[]if w and _7(r,list)and len(r)in(5,6)and not q4.search(str(r[1]))];v=dn((r for r in _rows(h)if r[0]in(cL,bx)and any(i.strip()in sO for i in r[4].split(','))and(x:=ly(r[1],o))is not None and 0<=x<=_d1),key=lambda r:r[1],reverse=1)[:sP];l=[];n=set()
 for k,f,b,d,_ in v:
  p=b.replace('-','')
  if p in t or not(A:=_X(y,b,d)):continue
  s=[A];c=True;g=kH(B,f'{kG}{y}/{p}/index.json');c=c if g is not None else False
  if g is not None and(L:=sT(g)):s.append(f'{y}/{p}/{L}')
  for u in s:
   if(J:=kH(B,kG+u))is None:c=False
   else:l.extend([f,j,q,K,u,s]for j,q,K,s in _l5(J,e)[:q3])
  if not c:n.add(p)
 D=dn((t|{r[2].replace('-','')for r in v}-n)&{a.replace('-','')for _,_,a,_,_ in _rows(h)});z=[r for r in C+l if(x:=ly(str(r[0]),o))is not None and 0<=x<=_d1];return dn({(r[0],r[1]):r for r in z}.values(),key=lambda r:(r[0],r[4]),reverse=1),D
def le(a):
 b=[]
 for r in a:
  if len(b)<q3 and(not r[5]or cp.s1_ask(gJ,{eY:r[5]},priority=3)!=jr):b.append(r[:5])
 return b
def form4_insider(rc,cik,k,get,l=None,days=30,limit=16):
 m=set((l or{}).get('f4x')or[]);n=[r for r in(l or{}).get('f4')or[]if _7(r,list)and len(r)>=6 and(x:=ly(str(r[0]),k))is not None and 0<=x<=days];o=[];p=set(m);q=set()
 for s,t,u,v,_ in dn((r for r in _rows(rc)if r[0]in('4',eB)and str(r[3]).lower().endswith(i2)and(x:=ly(r[1],k))is not None and 0<=x<=days),key=lambda r:(r[1],r[0]==eB,r[2]),reverse=1)[:limit]:
  e=u.replace('-','')
  if e in p or not(w:=_X(cik,u,v))or(y:=kH(get,kG+w))is None:continue
  p.add(e)
  if not(z:=_try(lambda:_c7(y),None,(ET.ParseError,OSError,KeyError,ValueError,TypeError))):continue
  f,g,h=z.get(hr)or'',int(bool(z.get(dK))),z.get(es)or''
  for A in z.get(pz)or():
   B=oI(A[lo]);c=A[mr]or t;i=ly(str(c),k)
   if A[l_]in('P','S')and B is not None and B>0 and i is not None and 0<=i<=days:
    if A[l_]=='S'and A.get(df):continue
    C=(f,c,A[l_],round(B,2))
    if C in q:continue
    if s==eB:q.add(C)
    D=oI(A.get('px'));j=round(B*D,0)if D is not None and D>0 and m7(B*D)else None;o.append([c,A[l_],round(B,2),j,int(bool(z.get(hs)or A.get(df))),w,f,g,h])
 d={r[5]for r in o};b=[r for r in n if r[5]not in d and((r[6]if len(r)>6 else''),r[0],r[1],r[2])not in q]+o;return dn(b,key=lambda r:(r[0],r[5]),reverse=1)[:max(24,limit)],dn(p&{a.replace('-','')for _,_,a,_,_ in _rows(rc)})
def _m7(a,d,b,h,f=None,g=None,c=''):
 a,m=drop_false_killers(a,d,b,h,(g or{}).get('kc')if(g or{}).get('pv')==_J else None);i,l=_r5(a,d,b,h,c,g);r,p=form4_insider(a,d,b,h,g,90,16);j={k:v for k,v in(('on',le(i)),('oq',i),('nx',l),('f4',r),('f4x',p),('ma',sG(a,d,b)),('k8',_s2(a,d,b)),('kl',killers_meta(a,d,b)),('kc',m))if v};e=shelf_and_prospectus(a,d,b,h,g)
 if n:=e.pop('sp',None):j['sp']=n
 o=[]
 if(e.get('p',[0,0,0])[2]and not e.get('s1')or e.get('sh')or q1(f,a,d,b))and(q:=_h4(a,d,b,f,h,g,o)):
  if q[2]is None:j['qs']=[q,o];q=lt(q,o,a)
  if q:e['q']=q
  else:e['q0']=[j['qs'][0][0],None,None]
 return{**j,**({mo:e}if e else{}),**({'pv':_J}if j or e else{})}
lX=kN(iB)
def canonical_fpi_currency(facts,ticker=None,default=eC):
 import revenue_consensus_quarterly as m351;i=(facts or{}).get(lx)or{};d={};f={};c={}
 for l,j in(kg,m351.TAGS[mn]),(nF,m351.IFRS_TAGS[mn]):
  for k in j:
   for a,g in((i.get(l)or{}).get(k)or{}).get(ew,{}).items():
    if _7(a,str)and lX.fullmatch(a)and _7(g,list):
     for r in g:
      if _7(r,dict)and r.get(kM)in m351.FORMS and r.get(lb)and mH in r and oI(r.get(_au))is not None:e=str(r[lb]);d.setdefault(e,set()).add(a);f[a]=f.get(a,0)+1;c[a]=max(c.get(a,''),e)
 if not f:return default,[]
 b=max(c.values());h=f'{int(b[:4])-1}{b[4:]}'if b[:4].isdigit()else'';return max(f,key=lambda u:(c[u]>=h,f[u],c[u],u!=eC)),[dD]if any(len(m)>1 for m in d.values())else[]
sU=db((o0,nh,_PC['se9'],_PC['sea'],e1,d1));TWSE_MONTHLY_URL=_PC['sry'];TPEX_MONTHLY_URL=_PC['srz'];q5=(nF,j7),(nF,_PC['sml']);q6={'ASX':1122411,'CCJ':1009001,'NBIS':1513845,'POET':1437424,'TSM':1046179};sV=.22;sW=12000000;_c=0.;pO={**{n:i for i,n in cm(tuple(_PC['svg'].split()),1)},**{n:i for i,n in cm(tuple(_PC['svh'].split()),1)},'sept':9};pP={1:('01-01',em),2:('04-01',en),3:('07-01',eo),4:('10-01',ep)}
def fpi_issuers(root):
 n=cp;o=ld();import sec_core_b33 as sec_b33
 if(h:=n.load(root))is None:return dict(q6)
 k=set(n.symbols(root));e=Path(root).resolve().parent/ek;g={t:c for t,c in q6.items()if t in k};d=e/lv/l6;b=e/nj
 for m in h.get(mM,[]):
  if(j:=str(m.get(kL)or'').upper())and j not in g and(l:=m.get(_u))is not None and(a:=_try(lambda c=l:int(c),None,(TypeError,ValueError)))is not None and(f:=m6(d/f'CIK{a:010d}.json')or({_u:a,lx:i[lx]}if b.is_dir()and(i:=o.read(b,a))and _7(i.get(lx),dict)else None))and sec_b33._is_ifrs_or_fpi(f):g[j]=a
 return g
class NonUsSourceError(RuntimeError):
 def __init__(self,reason):self.reason=reason;super().__init__(reason)
ll=nY;oL=lambda b,a,c=NonUsSourceError:mx(b,a,c);_x=lambda a:(lambda p:oL(p.scheme==ow and p.hostname in sU and not(p.username or p.password)and p.port in(None,443)and not p.fragment,dQ))(urllib.parse.urlsplit(a))
def fetch_public_bytes(e,*,timeout=30):
 import sec_core_b33 as sec_b32;global _c;_x(e);d=sec_b32.declared_agent()if(urllib.parse.urlsplit(e).hostname or'').endswith(fI)else _PC['st7']
 if(b:=_c+sV-time.monotonic())>0:time.sleep(b)
 _c=time.monotonic()
 with _h2(urllib.request.ProxyHandler({}),_d(_x)).open(urllib.request.Request(e,headers={jc:d,'Accept':_PC['sv2'],_PC['sn5']:jY},method='GET'),timeout=timeout)as a:oL(a.getcode()==200,cK);c=qN(a,sW,err=ed,exc_cls=NonUsSourceError)
 return c,ll(c)
_E=lambda b,a:(f'{b:04d}-{pP[a][0]}',f'{b:04d}-{pP[a][1]}');_m=lambda b:None if not(a:=b.replace(',','').replace('$','').replace('NT','').replace('US','').replace('CA','').strip())or a in('-','—','–','N/A','n/a','n/m')else oI('-'+a[1:-1].strip()if a.startswith('(')and a.endswith(')')else a,allow_str=True);q7=lambda s:qP(_ed(pg,' ',s)).replace('\xa0',' ').replace('\u200b',' ');sX=lambda a:'\n'.join(_ed(kx,' ',b).strip()for b in q7(_ed(_PC['svx'],' | ',_ed(_PC['sw6'],'\n',_ed(_PC['swc'],' ',a)))).splitlines()if b.strip());sY=lambda a:[b for f in re.finditer(_PC['su6'],a)if(b:=[r for e in re.finditer(_PC['svi'],f.group(1))if(r:=[c for d in re.finditer(_PC['swd'],e.group(1))if(c:=_ed(nM,' ',q7(d.group(1))).strip())])])]
def extract_ifrs_companyfacts(facts,source_sha256,*,report_day):
 import bottleneck_top20_v3 as rank,sec_core_b33 as sec_b33;f=(facts.get(lx,{})if _7(facts,dict)else{}).get(nF)or{};b=[];a=[]
 for _,i in q5:
  for g in(f.get(i)or{}).get(ew,{}),:
   if _7(g,dict):
    for d,h in g.items():
     if _7(d,str)and cp.CURRENCY.fullmatch(d)and _7(h,list):
      if d not in a:a.append(d)
      b.extend({g1:f'ifrs-full:{i}',mH:s,lb:e,dT:r[dT],_au:float(r[_au]),mT:d,kM:r.get(kM),_aR:r.get(fY)}for r in rank._latest_facts(h,duration=True)if D1(s:=r.get(mH))and D1(e:=r.get(lb))and 330<=(kW(e)-kW(s)).days<=385 and r[_au]>0)
 b.sort(key=lambda r:(r[lb],r[dT]),reverse=1);return{_PC['sma']:next((c for c in a if c!=eC),a[0]if a else None),iN:a,h_:b[:6],fw:sec_b33.derive_quarterly_revenue({_u:facts.get(_u),lx:{nF:{t:f[t]for _,t in q5 if t in f}}},source_sha256,report_day=report_day)}
pQ=tuple(tuple(x)for x in(lV.get('ccy_re')or()));sZ=lambda b:_try(lambda:date(int(m.group(3))+(2000 if len(m.group(3))==2 else 0),a,int(m.group(1))),None,ValueError)if(m:=k4(_PC['sun'],d:=b.strip().replace(',','')))and(a:=pO.get(m.group(2).lower()))else _try(lambda:date(int(c.group(3)),a,int(c.group(2))),None,ValueError)if(c:=k4(_PC['sv3'],d))and(a:=pO.get(c.group(1).lower()))else None;_P=lambda a:next((f'{a.year:04d}-{s}'for s,e in pP.values()if a.strftime('%m-%d')==e),(a-ck(90)).isoformat());pR=lambda a,d,b,mode='p1':(1e6 if lC(_PC['suo']if mode=='p2'else hQ,a)else 1e3 if lC(_PC['sv4']if mode=='p2'else hh,a)else 1.,next((c for e in((a,d[:8000])if mode=='p1'else(a,))for c,f in(pQ if mode=='p1'else(*pQ[-1:],*pQ[:-1]))if e and lC(f,e)),b));_c6=lambda d,a:next((b for r in d if r and k4(_PC['sv5'],r[0].strip())and len(b:=[n for c in r[1:]if(n:=_m(c))is not None])>=a),None)
def parse_sec_6k_exhibit(R,*,filed,source_url,accession='',default_currency=None):
 _x(source_url);oL(urllib.parse.urlsplit(source_url).hostname==nh,b_);H=ll(R);s=R.decode(errors=_bg);q=sX(s);k=sY(s);a={};e=_ed(nM,' ',q);f=lambda m,o,B,g:a.__setitem__(o,{mH:m,lb:o,dT:filed,_au:float(B),mT:g,_aR:accession,lN:source_url,lY:H})if qO(B)and cp.CURRENCY.fullmatch(g or'')and all(D1(d)for d in(m,o,filed))and 80<=(kW(o)-kW(m)).days<=100 and filed>=o else None
 if(p:=lC(_PC['su7'],e))and(x:=_m(p.group(1)))and(O:=lC(_PC['su8'],e[:1500]))and(P:=lC(fN,e[:1000])):w={nL:1,'second':2,'third':3,'fourth':4}[O.group(1).lower()];v=int(P.group(1));z=kW(filed);v-=w==4 and v==z.year and z.month<=3;f(*_E(v,w),round(x*(1e9 if p.group(2).lower()==pj else 1e6),2),nd);return nZ(a)
 if(j:=lC(_PC['su9'],e))and(x:=_m(j.group(1))):f(*_E(2000+int(j.group(4)),int(j.group(3))),round(x*(1e9 if j.group(2).lower()==pj else 1e6),2),nd);return nZ(a)
 for b in k:
  if 3<=len(b)<=35 and(D:=next((i for i,r in cm(b[:4])if len([c for c in r if k4(gL,c.strip(),re.I)])>=4),None))is not None and(y:=[int(c)for r in b[:D+1]for c in r if k4(j0,c.strip())]):
   u,(A,g),J,h,G=[c.upper()for c in b[D]if k4(gL,c.strip(),re.I)],pR(' '.join(' '.join(r)for r in b[:D+1]),q,default_currency),y[0],[],None
   for I in u:w=int(I[1]);J-=1 if G is not None and w>G else 0;h.append((J,w));G=w
   if l:=_c6(b[D+1:],len(h)):
    for(v,w),n in zip(h,l):f(*_E(v,w),n*A,g)
   if a:return nZ(a)
 for b in k:
  if 2<=len(b)<=40 and(t:=next(((i,E)for i,r in cm(b[:5])if len(E:=[d for c in r if(d:=sZ(c))])>=4),None)):
   A,g=pR(' '.join(' '.join(r)for r in b[:t[0]+1]),'',default_currency,mode='p2')
   if l:=_c6(b[t[0]+1:],len(t[1])):
    for K,n in zip(t[1],l):f(_P(K),K.isoformat(),n*A,g)
   if a:return nZ(a)
 for b in k:
  if 3<=len(b)<=40 and(M:=lC(_PC['sup'],N:=' '.join(' '.join(r)for r in b[:6])))and(F:=pO.get(M.group(1).lower())):
   C,(A,g)=next((Q[:2]for r in b[:6]if len(Q:=[int(_ed('\\D','',c))for c in r if k4(h4,c.strip())])>=2),[]),pR(N,'',default_currency,mode='p3')
   if len(C)>=2 and(l:=_c6(b,2)):
    for v,n in zip(C,l[:2]):_try(lambda v=v,n=n:(L:=date(v,F,int(M.group(2))))and f(_P(L),L.isoformat(),n*A,g),None,ValueError)
   if a:return nZ(a)
 return[]
n2=lambda b,a=None,c=None,count=0,adr=None:{_i:ia,kI:b,o4:a,mK:c,qv:count,nA:None,qw:None,**({qB:adr}if adr else{})}
def build_basis_from_quarters(w,*,report_day,source_label,source_url,adr_identity=None):
 b={}
 for p in w:
  r=p;e=r.get(lb);s=r.get(mH);f=r.get(dT);u=r.get(mT);v=r.get(_au);n=r.get(lY)
  if all(D1(d)for d in(e,s,f))and qO(v)and _7(u,str)and cp.CURRENCY.fullmatch(u)and _7(n,str)and cp.SHA256_RE.fullmatch(n)and(e not in b or f>=b[e][dT]):b[e]={mH:s,lb:e,dT:f,_au:float(v),mT:u,lY:n,lN:r.get(lN)or source_url}
 if not b:return n2(dd,adr=adr_identity)
 a=max(b);c=b[a][mT];h={e:r for e,r in b.items()if r[mT]==c};o=cp.quarters_of({e:r[_au]for e,r in h.items()},a)
 if not o:return n2(fO if len(h)<cp.QUARTERS else'GAP',a,c,len(h),adr_identity)
 k=h[a];i=cp.near_period(h,a,91);l=cp.near_period(h,a,364);j=cp.near_period(h,i[lb],364)if i else None;m={o4:a,'yoy':cp.yoy_ratio(k[_au],l[_au])if l else None,jK:cp.yoy_ratio(i[_au],j[_au])if i and j else None,_PC['s6']:o,jL:[[{mH:h[q[lb]][mH],lb:q[lb],dT:h[q[lb]][dT],_au:h[q[lb]][_au],mT:c}]for q in o],lY:k[lY]};return n2(dB,a,c,len(h),adr_identity)if(g:=cp.validate_basis(m,report_day))is None else n2(hH,a,c,len(h),adr_identity)if not 0<=(report_day-kW(a)).days<=cp.MAX_ANCHOR_DAYS else n2(eU,a,c,len(h),adr_identity)if(t:=cp.build({'source':source_label,lN:k[lN],nA:g},report_day,basis=g))is None else{_i:gp,kI:None,o4:a,mK:c,qv:len(h),lY:k[lY],_PC['suq']:{q[lb]:h[q[lb]][lY]for q in o},nA:g,qw:t,**({qB:adr_identity}if adr_identity else{})}
s2=lambda a:f'{y:04d}-{m:02d}'if k4(jR,s:=str(a or'').strip())and 1990<=(y:=int(s[:-2])+1911)<=2100 and 1<=(m:=int(s[-2:]))<=12 else None;s3=lambda a:s.isoformat()if(s:=rh(a))is not None else None;q8=lambda c,a:f'{(b:=(int(c[:4])*12+int(c[5:7])-1+a))//12:04d}-{b%12+1:02d}'
def parse_tw_monthly_feed(z,*,source_id,source_url,symbols=None):
 _x(source_url);t=ll(z);n=D0(z.decode(mY));oL(_7(n,list),d2);i=None if symbols is None else{s.upper()for s in symbols};q={}
 for r in n:
  if _7(r,dict)and k4(m9,o:=str(r.get(qM,'')).strip())and(u:=o+(m4 if source_id==oy else mL))and(i is None or u in i):
   m=s2(r.get('資料年月',''));c=s3(r.get(qL,''));b=_m(str(r.get(_PC['sv6'],'')));y,x=(int(m[:4]),int(m[5:7]))if m else(0,0)
   if not(not m or not c or not b or b<=0 or c<f'{y:04d}-{x:02d}-{calendar.monthrange(y,x)[1]:02d}'):l,g,d,a=(_m(str(r.get(f,'')))for f in(_PC['svj'],_PC['svk'],_PC['s99'],_PC['svl']));j=_m(str(r.get(_PC['s97'],'')));h=_m(str(r.get(_PC['s98'],'')));e={p:{'ym':p,oO:round(w*1e3,2),dT:c,lN:source_url,lY:t}for p,w in((m,b),(q8(m,-1),l),(q8(m,-12),g))if w is not None and w>0};e[m].update({k:round(v*1e3,2)for k,v in((gN,g),(gg,d),(_PC['sw7'],a))if v and v>0});q[u]={kL:u,l_:o,oj:source_id,lN:source_url,lY:t,mK:nd,pX:m,dT:c,qf:round(b*1e3,2),qG:round(j/1e2,6)if j is not None else None,f8:round(d*1e3,2)if d and d>0 else None,_PC['sur']:round(a*1e3,2)if a and a>0 else None,fS:round(h/1e2,6)if h is not None else None,gC:e}
 return q
merge_monthly_history=lambda d,c:dict(dn({**{b:dict(a)for b,a in(d or{}).items()},**{b:{**(d or{}).get(b,{}),**a}for b,a in c.items()if k4(ho,b)and(b not in(d or{})or str(a.get(dT,''))>=str((d or{})[b].get(dT,'')))}}.items()));TWSE_IS=_PC['ss0'];s4=_PC['ss1'];s5=_PC['ss2'];q_=_PC['ss3'];ra=_PC['ss4'];s7=kN(_PC['ssp']);s8=kN(iC);rd={1:em,2:en,3:eo,4:ep};rg=lambda a:None if _7(a,bool)or a is None else(float(a)if m7(a)else None)if _7(a,(int,float))else None if not(s:=str(a).replace(',','').strip())or s in('-','--','N/A','n/a','—','–')else _try(lambda:v if m7(v:=float(s))else None,None,ValueError);_h3=lambda a:v if _7(a,str)and(m:=s7.fullmatch(a))and(v:=_try(lambda:float(m.group(1)),None,ValueError))is not None and m7(v)and v>0 else None;rh=lambda a:_try(lambda:date(int(s[:-4])+1911,int(s[-4:-2]),int(s[-2:])),None,ValueError)if s8.fullmatch(s:=str(a or'').strip())else None
def s9(c,b,days,today):p=kW(b);a=rh(c);l=p+ck(days);return max(p,min(a if a and a>p else l,l,today)).isoformat()
def s_(r):
 try:a=int(str(r.get('年度')or r.get('Year')or'').strip());b=int(str(r.get('季別')or r.get('Season')or'').strip());return(c,b)if b in rd and 1990<=(c:=a+1911 if a<1900 else a)<=2100 else None
 except(ValueError,TypeError):return
mf=lambda r,*a:next((v*1e3 for k in a if(v:=rg(r.get(k)))is not None),None);ta=lambda r,f:max(v,f and mf(r,_PC['sv7'])or v)if(v:=mf(r,'營業收入','淨收益','收益','收入'))is not None else i+x if(i:=mf(r,'利息淨收益'))is not None and(x:=mf(r,_PC['svm'],_PC['sv7']))is not None else None;tb=lambda a:[r for r in b if _7(r,dict)]if _7(b:=_try(lambda:D0(a.decode(mY)if _7(a,bytes)else a),None,(ValueError,UnicodeError)),list)else[];ri='_ci','14_L',iD
def collect_tw_quarterly(fetch_fn,*,prev_ytd=None,tw_months=None,today=None):
 C=today or datetime.now(mw).date();B=pD();c={str(k):dict(v)for k,v in(prev_ytd or{}).items()if _7(v,dict)};g={};f={fy:0,oW:0,qi:0,o2:0,aZ:0}
 for O,N,A in(TWSE_IS,m4,'is'),(s4,m4,'bs'),(s5,m4,eP),(q_,mL,'is'),(ra,mL,'bs'),(ra[:-7]+iD,mL,eP),*((u[:-2]+k,n,'is')for u,n in((TWSE_IS,m4),(q_,mL))for k in('basi','bd','fh','ins','mim')):
  try:K=tb(fetch_fn(O))
  except Exception:f[aZ]+=O.endswith(ri);continue
  for L in K:
   r=L;H=str(r.get(qM)or r.get(_p)or'').strip().upper()
   if k4(hc,H)and(Q:=s_(r)):
    j,(D,q)=f'{H}{N}',Q;m=g.setdefault((j,D,q),{lb:f'{D:04d}-{rd[q]}'});m[dT]=max(m.get(dT,''),s9(r.get(qL)or r.get(bf),m[lb],90 if q==4 else 45 if O.endswith(ri)else 60,C))
    if A in('is',eP):
     for d,v in(mn,ta(r,F:=O[-3:]=='_fh')),(dR,mf(r,_PC['svy'],_PC['svz'])),(dS,mf(r,_PC['sw0'],'營業利益')),(dU,mf(r,_PC['sw1'],_PC['sw2'],_PC['sw3'],_PC['sw4'],'稅後淨利')):
      if v is not None and(A=='is'and not F or d not in m):m[d]=v
     if A==eP and(M:=_h3(r.get(_PC['sw8']))):m[g8]=M
    else:
     for d,v in(gB,mf(r,'資產總計','資產總額')),('eq',mf(r,_PC['sw5'],'權益總計','權益總額')),('cap',mf(r,'股本')),(hk,rg(r.get(_PC['sw9']))):
      if v is not None:m[d]=v
 c.update({f'{j}|{D}|Q{q}':{k:a[k]for k in(mn,dR,dS,dU,lb,dT)if k in a}for(j,D,q),a in g.items()if a.get(mn)is not None});h={};l=[];i=set()
 for j,D,q in dn(g):
  a=g[j,D,q];i.add(j);x=h.setdefault(j,{});z=a[lb];J=a[dT];e=lambda key,E,w=None:(x.setdefault(key,[]).append({mj:z,od:nd,oc:{eX:float(E)}}),l.append({kL:j,po:w,oD:z,nn:J,oG:B,lI:float(E),eL:nd,ja:1,oj:gf})if w else None)if E is not None and m7(E)else None
  for G,d in(ee,gB),(cQ,'eq'):e(G,a.get(d),G)
  if(y:=a.get('cap'))and y>0 and a.get(g8):
   if(n:=y/a[g8]-(a.get(hk)or 0))>0:
    for G in cD,d7:e(G,n,G)
  if(u:=a.get(mn))is None:continue
  if q==1:o={mn:0.,dR:0.,dS:0.,dU:0.}
  elif not _7(o:=c.get(f'{j}|{D}|Q{q-1}'),dict)or o.get(mn)is None:
   f[qi]+=1
   for b,v in(hV,u),(il,a.get(dR)),(_PC['s43'],a.get(dS)),(ju,a.get(dU)):e(f'ytd{b}_Q{q}',v,f'ytd{b}_Q{q}')
   x.setdefault(hW,[]).append({mj:z,l_:di});continue
  t=u-float(o[mn]);p=sum(float(P[f'{D:04d}-{3*(q-1)+k:02d}'][oO])for k in(1,2,3))if tw_months and _7(P:=tw_months.get(j),dict)and all(_7((P.get(f'{D:04d}-{3*(q-1)+k:02d}')or{}).get(oO),(int,float))for k in(1,2,3))else None
  if t<=0 or p and p>0 and abs(t/p-1.)>.15:f[o2]=f[o2]+1;x.setdefault(hW,[]).append({mj:z,l_:cM})
  else:
   f[oW]=f[oW]+1;e(nf,t,nf)
   for I,d in(ej,dR),(dr,dS),(eV,dU):
    if a.get(d)is not None and o.get(d)is not None:e(I,float(a[d])-float(o[d]),I)
   if q==4 and u>0:
    e(oV,u,oV)
    for F,d in(fc,dR),(d8,dS),(ga,dU):e(F,a.get(d),F)
 f[fy]=len(i);return{s:{k:dn(v,key=lambda r:r[mj])for k,v in x.items()}for s,x in h.items()},c,l,f
TAIFEX_LISTS='https://www.taifex.com.tw/enl/eng2/stockLists';rj=lambda u:fetch_public_bytes(u)[0]
def parse_taifex_stock_lists(a):
 o={}
 for d in re.findall(_PC['st8'],a):
  t=[_ed(hX,' ',c).strip()for c in re.findall(_PC['sus'],d)]
  if len(t)>=5 and'Option'in t[4]and k4(jS,t[0])and k4(g9,t[2]):o[t[2]+(mL if'TPEx'in''.join(t[6:10])else'')]=t[0]+'O'
 return o
def collect_taifex_underlyings(root,fetch_fn=None,now=None):
 p=Path(root)/bv;now=now or datetime.now(mw)
 if p.is_file()and now.timestamp()-p.stat().st_mtime<7*86400:return lm
 _req(len(m:=parse_taifex_stock_lists((fetch_fn or rj)(TAIFEX_LISTS).decode(mY,_bg)))>=20,do);atomic_write_json(p,{l5:_PC['sts'],_be:_iso(now),lN:TAIFEX_LISTS,_PC['s9b']:m});return f'OK:{len(m)}'
k7=bk;k2=aX
def k_(a):
 s=str(a or'').strip().replace('/','').replace('-','');return f'{s[:4]}-{s[4:6]}-{s[6:8]}'if len(s)==8 and s.isdigit()and mP(f'{s[:4]}-{s[4:6]}-{s[6:8]}')else None
def collect_taifex_pcr_inst(root,fetch_fn=None,now=None):
 p=Path(root)/bG;now=now or datetime.now(mw)
 if p.is_file()and now.timestamp()-p.stat().st_mtime<6*3600:return lm
 c=fetch_fn or rj;d={_be:_iso(now)};b=_try(lambda:json.loads(c(k7).decode(mY,_bg)),None,Exception)
 if isinstance(b,list):
  for r in dn((x for x in b if isinstance(x,dict)and k_(x.get(bf))),key=lambda x:k_(x.get(bf)),reverse=True):
   v=cp.pos_float(r.get(gb)or r.get(ey),allow_str=True)
   if v is not None and 0<v<10000:d[mr]=k_(r[bf]);d['pcr']=round(v/100.,4);break
 a=_try(lambda:json.loads(c(k2).decode(mY,_bg)),None,Exception)
 if isinstance(a,list):
  for r in dn((x for x in a if isinstance(x,dict)and x.get(h3)=='臺指選擇權'and'外資'in str(x.get('Item')or'')and k_(x.get(bf))),key=lambda x:k_(x.get(bf)),reverse=True):
   e=[cp.finite_float(str(r.get(k)or'').replace(',',''),allow_str=True)for k in(fd,eW,ez)]
   if all(v is not None for v in e):d[iY]={'d':k_(r[bf]),'f_net':int(e[0]),'f_call':int(e[1]),'f_put':int(e[2])};d.setdefault(mr,k_(r[bf]));break
 if'pcr'not in d and iY not in d:return kV
 atomic_write_json(p,d);return f"OK:{d.get('date','')}"
tc=c4;rl=eA;rn=2*1024*1024;te=_PC['ss5'];_A=_PC['ss6'];tf=kN(_PC['ssq']);th=kN(_PC['ssr']);ti=kN(_PC['sss']);tj=kN(_PC['sst']);tk=db(tuple(_PC['sua'].split()));_DAY=kN(cw);tm=db(_PC['ssu']);la=type('_Bound',(Exception,),{});load_config=lambda root:_rj(Path(root)/tc);tn=lambda a:nY(a)[:12];_dt=cp.parse_utc_flex;rp=lambda a,b:Path(a)/(nY(b)[:32]+'.json');pS=lambda b,e,a,d:_try(lambda:c if(f:=_n((c:=_rj(rp(b,e))).get('at')))is not None and 0<=(d-f).total_seconds()<=a*36e2 else None,None,(OSError,ValueError,AttributeError));pT=lambda b,c,now,a:atomic_write_json(rp(b,c),{'at':_iso(now),**a})
def rq(d):
 a=d.encode();b=[];i=0
 while i<len(a):
  c=a[i]
  if c==37 and i+2<len(a)and k4(b'[0-9A-Fa-f]{2}',a[i+1:i+3]):v=int(a[i+1:i+3],16);b.append(chr(v)if chr(v)in tm else f'%{v:02X}');i=i+3
  else:b.append(f'%{c:02X}'if c>=128 else chr(c));i=i+1
 return''.join(b)
def tq(n,h,q):
 c={};b=[];e=False
 for f,o,l in(t.split('#',1)[0].partition(':')for t in n.lstrip('\ufeff').splitlines()):
  if o:
   f=f.strip().lower();l=l.strip()
   if f==i3:b,e=([],False)if e else(b,False);b.append(l.lower());c.setdefault(l.lower(),[])
   elif f in(h0,j1)and b:
    e=True
    for a in b:c[a].append((f==h0,l))
 u=h.lower();p=urllib.parse.urlparse(q);j=[a for a in c if a!='*'and a and a in u];m=rq((p.path or'/')+('?'+p.query if p.query else''));d=-1;g=True
 for k,i in((rq(r),s)for s,r in(c.get(max(j,key=len))if j else c.get('*'))or()if r):
  if re.match(re.escape(k.removesuffix('$')).replace('\\*','.*')+('$'if k.endswith('$')else''),m)and(len(k)>d or len(k)==d and i):d=len(k);g=i
 return g
pU=lambda a,b:(u:=_n(a.get(oi)))is not None and b<u;tt=lambda a,c,now,cfg,b=None:a.clear()if c else(a.update(fails=int(a.get(ou,0))+1,last_error=b or kV),a.__setitem__(oi,_iso(now+ck(hours=cfg[pk][gP])))if a[ou]>=cfg[pk][qr]else None)and None;pV=lambda a:(lambda w:tuple(w[:next((i for i in range(len(w)-1,-1,-1)if w[i]not in tk),-1)+1]))(re.findall(iZ,_ed(_PC['sv8'],'',a.lower()).replace("'",'')))
class Matcher:
 def __init__(self,records,cfg):
  self.drops,self.t2c,self.names,self.legal,self.conf_words,a=Counter(),{},{},{},db(cfg[fT]),db(cfg[fU])
  for b in records:
   self.legal[b[_u]]=b[k3]
   for t in b[kZ]:self.t2c[t]=b[_u]if self.t2c.get(t,b[_u])==b[_u]else None
   if(c:=pV(b[k3]))and not(len(c)==1 and(len(c[0])<5 or c[0]in a)):self.names.setdefault(c,set()).add(b[_u])
  self.maxn,self.trusted=min(4,max((len(k)for k in self.names),default=1)),set();return
 tokens=staticmethod(pV);of_name=lambda self,a:next(iter(c))if len(c:=self.names.get(pV(a))or())==1 else None;cik_of=lambda self,a:(lambda u:self.t2c.get(u,self.t2c.get(u.replace('.','-'))))(a.upper().rstrip('.'))
 def _tag(self,b):
  if(a:=self.cik_of(b))is not None:return a
  self.drops[ef if b.upper().rstrip('.')in self.t2c else jT]+=1;return
 def find(self,text,*,names=True):
  b={c for h in(th,ti)for m in h.finditer(text)if(c:=self._tag(m.group(1)))is not None}
  if not names:return b
  e=b|self.trusted;a=[m.group()for m in tj.finditer(text)];f=[t.lower().removesuffix("'s")for t in a];i=0
  while i<len(a):
   for n in range(min(self.maxn,len(a)-i),0,-1):
    d=self.names.get(tuple(f[i:i+n]));g=a[i].removesuffix("'s")
    if not(d is None or not g[0].isupper()or(f[i]in self.conf_words or len(f[i])<=3)and g!=g.upper()):
     if len(d)!=1:self.drops.update((ef,))
     elif n>1 or d<=e:b.__ior__(d)
     else:self.drops.update((dG,))
     i+=n-1;break
   i+=1
  return b
tv=company_news.feed_root;_m9=lambda f,c,d,g,a:[h for e in tv(f).iter(_A+'entry')if(b:=(e.findtext(_A+es)or'').strip(),m:=tf.match(b))and((m is not None and m['role']in d)and(h:=(c,tn((e.findtext(_A+bi)or b).split(fg)[-1]),int(m[_u]),_iso(_dt(e.findtext(_A+kE))or g)))or a.update((jz if m is None else j3,))and False)]
def _r4(f,a,b,n):
 f.mkdir(parents=True,exist_ok=True);l=a-ck(b-1);d={};j={}
 for e in(m for m in dn(f.iterdir())if _DAY.fullmatch(m.name)and m.is_file()):
  try:
   if kW(e.stem)<l:e.unlink();continue
   h=_rj(e)[lK];d.update(h)
   if e.stem==a.isoformat():j.update(h)
  except(OSError,ValueError,KeyError):pass
 for g,i,c,o in n:
  if(k:=f'{g}|{i}|{c}')not in d:j[k]=d.setdefault(k,o)
 atomic_write_json(f/f'{a.isoformat()}.json',{l5:rl,'day':a.isoformat(),lK:j});return d
def heat_rows(d,e):
 a={}
 for h,f in((h,f)for h,f in d.items()if not h.startswith(js)):g,_,c=h.split('|');r=a.setdefault(int(c),{_u:int(c),_en:0,lB:set(),o6:f,o_:f});r[_en]+=1;r[lB].add(g);r[o6],r[o_]=min(r[o6],f),max(r[o_],f)
 b=dn([{**r,kj:gE in r[lB],lB:dn(r[lB]),eg:len(r[lB]),om:gE in r[lB]or len(r[lB])>=2}for r in a.values()],key=lambda r:(not r[om],-r[eg],-r[_en],r[_u]));return b[:e],max(0,len(b)-e)
_i3=lambda:(lambda a,b:lambda c:a(c)if not(p:=urlparse(c)).query and p.hostname==nh else b(c))(_r(),pI(lambda p:_req(p.scheme==ow and p.hostname==nh and p.port in(None,443)and not(p.username or p.password or p.fragment)and p.path==_PC['svn']and urllib.parse.parse_qs(p.query).get(lL)==[je],qm),b=qd,d=p_,c=rn,f=30.))
def _j8(a):p=Path(a);b=cp.safe_read_json(p/oA)or{};return list(dict.fromkeys(str(x).strip().upper()for x in[*(r.get(kL)for k in(_3,pw)for r in b.get(k)or()if _7(r,dict)),*cp.symbols(p),*(r.get(kL)for r in b.get(_PC['s6z'])or()if _7(r,dict))]if x))
def collect(root,now,*,force=False,deadline=None,clock_fn=lU,sleep_fn=time.sleep,fetch=None,sec_fetch=None,max_rps=DEFAULT_SEC_RPS,limit=None,tickers_file=None,candidates=None,config=None):
 g=Path(root).resolve();l=config or load_config(g)
 if not force and eQ not in((load_fresh_cache(g,l2,now,max_age_hours=l[lF])or{lh:{lB:{eQ:0}}})[lh].get(lB)or{}):return{_k:l2,_i:lm}
 W=_b(g,g/ox/mN/l2);m=W/'http';j=dict(_old_payload(g,l2,now).get(eJ)or{});U=clock_fn();B=Counter();a={};V=[];q=SecRateLimiter(max_rps=max_rps);sec=sec_fetch;H=lambda n:n if limit is None else min(n,limit);A=lambda:deadline is not None and clock_fn()>=deadline or clock_fn()-U>l[ik]
 def M(I):
  nonlocal sec;sec=sec or _i3();q.acquire()
  with sec_lock.sec_fair_access(g,wait_seconds=SEC_LOCK_WAIT_SECONDS):return sec(I)
 S=(lambda I,aa:(fetch(I),{}))if fetch else lambda I,aa:company_news.fetch(I,l[qH],aa,rn);L={}
 def Q(I,seen={}):
  h=urllib.parse.urlparse(I).hostname or''
  if(w:=l[he][_PC['sv9']]-(clock_fn()-L.get(h,-1e9)))>0:sleep_fn(w)
  L[h]=clock_fn();return S(I,seen)
 def F(p,C,Y,X):
  st=j.setdefault(p,{})
  if pU(st,now):a[p]={_i:qC,hI:st[oi]};return
  s=a[p]={_i:gp,kK:0,mN:0,nl:0,'ok':0,lK:0};D=0;y=None
  for I,b0 in C:
   if A():s[kI]=eR;break
   try:
    if(a1:=pS(m,I,b0,now))is not None and _7(a1.get(mX),list):x=[tuple(o)for o in a1[mX]];a2=mN
    elif s[kK]>=X:pF(la())
    else:s[kK]=s[kK]+1;x,aa=Y(I,pS(m,I,48,now)or{});a2='net';pT(m,I,now,{mX:x,**aa})
   except la:s[kI]='BOUND';break
   except _ac:s[kI],s[kK]=jZ,s[kK]-1;break
   except Exception as P:
    s[nl],D,y=s[nl]+1,D+1,type(P).__name__
    if D>=l[pk][qr]:s[kI]=gK;break
    continue
   s[mN if a2==mN else'ok']+=1;D=0;s[lK]+=len(x);V.extend(x);s[dV]=max(s.get(dV,''),(a1 if a2==mN else aa).get(dV)or max((o[3]for o in x),default=''))
  if s['ok']+s[nl]:tt(st,s['ok']>0,now,l,y)
  s[_i]=kV if s[nl]and not(s['ok']or s[mN])else l1 if s[nl]else gp
  if y:s[mu]=y
 E=Path(tickers_file)if tickers_file else companyfacts_cache_dir(g)/n7;_try(lambda:_Q(E,SEC_TICKERS_EXCHANGE_URL,M,now),exc=Exception);d=_try(lambda:Matcher(parse_sec_universe(E.read_bytes()),l)if E.is_file()else None,None,(OSError,ValueError,KeyError));G=l['sec'];J=l['sec'][qk]
 for p,e in G[n6].items():
  if not e[op]:a[p]={_i:eS,kI:eT}
  else:C=[(te.format(type=urllib.parse.quote(t),start=i*G[qK],count=G[qK]),e[pY])for t in e['types']for i in range(e['pages'])];F(p,C,lambda I,aa,k=p,f=e:(_m9(M(I).decode(mG,_bg),k,f['roles'],now,B),{}),min(J,H(len(C))));J=max(0,J-a[p].get(kK,0))
 K={};ua=l[qH]
 def N(I):
  O=urllib.parse.urlparse(I).hostname or''
  if O not in K:
   u=f'https://{O}/robots.txt'
   if(e:=pS(m,u,l[he][fX],now))is not None and _7(e.get(dW),str):K[O]=e[dW]
   else:
    try:K[O]=Q(u)[0].decode(mY,_bg);pT(m,u,now,{dW:K[O]})
    except D5 as P:
     if P.code in(401,403):K[O]=_PC['svo']
     elif 400<=P.code<500:K[O]='';pT(m,u,now,{dW:''})
     else:raise
  return tq(K[O],ua,I)
 b=candidates if candidates is not None else[*_j8(g),*company_news.watchlist(g)]
 if d is not None:d.trusted={c for c in map(d.cik_of,b)if c is not None};company_news.add_short_names(d);zh=company_news.chinese_names(g,d,b,l[g_])
 for p,e in l[he][n6].items():
  if(not e[op]or d is None or pU(j.get(p,{}),now)or A())or(C:=[(u,e[pY])for u in e['urls']],False)[-1]:a[p]={_i:qC,hI:j[p][oi]}if e[op]and d is not None and pU(j.get(p,{}),now)else{_i:eS,kI:eT if not e[op]else hl if d is None else eR};continue
  try:z=[(u,t)for u,t in C if N(u)]
  except Exception as P:a[p]={_i:eS,kI:e7,mu:type(P).__name__};continue
  if not z:a[p]={_i:eS,kI:e5}
  else:
   F(p,z,lambda I,aa,f=e:company_news.read(Q,I,aa,f,d,zh,now,l[_PC['sub']],B),H(e[qk]))
   if len(z)<len(C):a[p][e8]=len(C)-len(z)
 if d is not None:B.update(d.drops)
 T,Z=heat_rows(_r4(W/iO,now.date(),l[oe],company_news.for_heat(V,now,l[fb])),l[g2]);R={l5:rl,fz:_iso(now),oe:l[oe],iO:T,gt:Z,iP:company_news.newest(V,_old_payload(g,l2,now).get(iP),now,l[_PC['sub']]),lB:a,eJ:{k:v for k,v in j.items()if v},qc:dict(dn(B.items()))};write_stamped_cache(g,l2,R,now=now,max_age_hours=_a[l2][ln]);a3=[v for v in a.values()if v[_i]in(gp,l1)];return{_k:l2,_i:gp if a3 else jP,jj:len(T),om:sum(r[om]for r in T),fA:len(V),kK:sum(v.get(kK,0)for v in a.values()),lB:{k:v[_i]+(':'+v[kI]if v.get(kI)else'')for k,v in a.items()},qc:dict(dn(B.items()))}
if __name__=='__main__':
 cp.raise_priority()
 if os.name=='nt':_end_with_wrapper(ROOT)
 raise SystemExit(main())