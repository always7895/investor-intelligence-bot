from __future__ import annotations;import argparse,csv,html,io,json,os,re,sys,http.client,threading,time,unicodedata,urllib.error,urllib.parse;from concurrent.futures import ThreadPoolExecutor;from datetime import datetime,timedelta,timezone;from pathlib import Path;sys.path.insert(0,str(Path(__file__).resolve().parent));import core_primitives as cp;_PC=cp.py_cat();bG,b3=timedelta,sorted
if 1:g,l,o,q,y,B,C,D,E,F,G,H,J,K,L,M,N,O,P,Q,R,S,U,V,W,X,aa,ab,ac,ad,ae,af,ag,ah,ai,aj,ak,al,am,an,ao,ap,aq,ar,au,av,aw,ax,ay,az,aA,aB,aC,aD,aE,aF,aG,aH,aI,aJ,aK,aL,aM,aN,aO,aP,aQ,aR,aS,aT,aU,aV,aW,aX,aY,aZ,a0,a1,a2,a3,a4,a5,a6,a7,a8,a9,a_,ba,bb,bc,bd,be,bg,bh,bi,bj,bk,bl,bm,bn,bo,bp,bq,br,bs,bt,bu,bv,bw,bx,by,bz,bA,bB,bC,bD=_PC['ch_ne']
_7=isinstance;SCHEMA=aw;OUTPUT=J;KEEP_DAYS,KEEP_ROWS,b6=30,5,60;bR=7;REQUESTS_PER_DAY,COMPANY_STOP_AT,bZ=108,94,2;b0=COMPANY_STOP_AT;MAX_BYTES=12_000_000;NO_SOURCE=_PC['sgl'];cg=_PC['sgm'];bE=cp.safe_read_json(Path(__file__).resolve().parents[1]/D)or{};Z=bE.get(an)or{};HOSTS=(*(Z.get("hosts")or()),_PC['sgp']);bS={k:tuple(v)for k,v in(Z.get(bz)or{}).items()};_U=Z.get("urls")or{};TW_LINK,bU,b7,ce,b8=_U[bs],_U[aT],_U[bm],_U[bt],_U[bn];b5,bH,bI,bV=_U["tdnet"],_U[aU],_U[aV],_U["asx"];bQ=_PC['sgn'].replace(bl,bb);NASDAQ_EU_LINK=_PC['sgo'];SOURCE_OF={**(Z.get(be)or{}),aF:g,aG:g,aH:g};RIGHTS={k:tuple(v)for k,v in(Z.get("rights")or{}).items()};bT,AFM_REVIEW_ENDS=a2,a3;Y=lambda key:[(t,re.compile(m,re.I),re.compile(n,re.I))for t,m,n in(Z.get(key)or())];TDNET_RULES,HKEX_RULES,ASX_RULES=Y(aW),Y(a4),Y(bc);NASDAQ_EU_RULES=[("+",re.compile(_PC['sgz'],re.I),re.compile(_PC['sh0'],re.I)),("-",re.compile(_PC['sh1'],re.I),re.compile(_PC['sh2'],re.I))];b9=re.compile(_PC['sgq']);b_=[(d,e,tuple(b)if b else None,re.compile(f),re.compile(c))for d,e,b,f,c in(bE.get(bo)or())];b1,bJ=re.compile(_PC['sgt']),re.compile(_PC['sgu']);bL={k:tuple(v)for k,v in(bE.get(br)or{}).items()};bW=tuple(tuple(r)for r in(Z.get(aY)or()));bF=re.compile(_PC['sgr']);AFM_BUYBACK=re.compile(_PC['sgs']);bX=set(Z.get(aX)or())
def cut(text,limit=b6):
 text=" ".join(text.split())
 if len(text.encode(ab))<=2*limit:return text
 while text and(len(text.encode(ab))>2*(limit-1)or unicodedata.combining(text[-1])):text=text[:-1]
 return text.rstrip()+"…"
def tw_subject(d):
 b=html.unescape(str(d or"")).replace("\r","").replace("\n","");return"".join(unicodedata.normalize("NFKC",c)if"\u2e80"<=c<="\u2fdf"else c for c in b).strip()
def tw_tone(b,d,e=""):
 if b9.search(b):return"0"
 f={l for l,_,j,m,k in b_ if(j is None or d in j)and m.search(b)and not k.search(b)}
 if d==35 and b1.search(b)and bJ.search(e):f.add("+")
 return f.pop()if len(f)==1 else"0"
def tw_rows(n,source):
 c,f,o=bS[source][1],[],0;h=json.loads(n.decode(bg));cp.req(_7(h,list)and h,aI)
 for i in h:
  i={str(k).strip():v for k,v in i.items()};j,p=str(i.get("公司代號")or i.get(_PC['s3r'])or""),str(i.get("發言日期")or"");b=tw_subject(i.get("主旨"));l=cp.parse_iso_day(f"{int(p[:3])+1911}-{p[3:5]}-{p[5:]}")if re.fullmatch(r"\d{7}",p)else None
  if not(re.fullmatch(aD,j)and l and b):
   o+=1;continue
  d=re.search(r"\d+",str(i.get("符合條款")or""));m=tw_tone(b,int(d[0])if d else 0,str(i.get("說明")or""));g=str(i.get("發言時間")or"0").zfill(6);f.append((l.isoformat(),g,j+c,[l.isoformat(),m,cut(b),source,TW_LINK+j]))
 cp.req(o*10<=len(h),S);return[(r,s)for _,_,r,s in b3(f,key=lambda x:x[:2],reverse=True)]
ca=re.compile(F)
def kr_text(title):
 title=unicodedata.normalize("NFC",str(title or""));c,e="철회]"in title,"정정]"in title;g=ca.sub("ㆍ",re.sub(r"\s","",re.sub(aM,"",title)));g=re.sub(_PC['sgv'],r"\1",g);b=bool(bF.search(g));g=bF.sub("",g).replace("(자율공시)","");f,d=bL.get(g),""
 if f is None and(f:=bL.get(g.split("(")[0])):
  f=f if g.startswith(_PC['sh7'])else("0",f[1])
  if g.startswith(_PC['sh3']):f=("-",_PC['sh8'])
 if f is None:
  for h in(g,g.split("(")[0]):
   for j,l in bW:
    if h.endswith(j)and(k:=bL.get(h[:-len(j)])):
     f,d=("0",k[1]),l;break
   if f is not None:break
 if f is None:return"0",cut(_PC['sh9']+g)
 i="（撤回）"if c else("（更正）"if e else"");return"0"if(e or c)else f[0],cut(("子公司"if b else"")+f[1]+d+i)
def kr_rows(i,b):
 c=cp.safe_parse_xml(i);cp.req(c.tag=="rss"and c.find(bx)is not None,ao);cp.req("존재하지"not in(c.findtext(ay)or""),X);d=[]
 for e in c.findall(az):
  f,g=e.findtext("link",""),cp.parse_utc_flex(e.findtext(by,""));h=e.findtext(aQ,"").partition(" - ")[2];cp.req(re.fullmatch(_PC['sg6'],f)and g and h,al);d.append([(g+bG(hours=9)).date().isoformat(),*kr_text(h),V,f])
 return b3(d,key=lambda r:r[0],reverse=True)
def kr_corp(e,code):
 c=re.findall(_PC['sgw'],e.decode(E,l))
 match={g for g,f in c if f==code}
 return match.pop()if len(match)==1 else None
def name_words(name):
 b=re.findall(bd,unicodedata.normalize("NFKD",name.lower().replace(".","")));return tuple(w for w in b if w not in bX)
def _match_issuer(b,name):
 d=name_words(name);c={i for i,w in b.items()if d and w==d}or{i for i,w in b.items()if len(d)>1 and w[:len(d)]==d};return c if len(c)==1 else set()
def _index_issuers(b):
 c,d={},{}
 for f in b:
  if w:=name_words(f):
   c.setdefault(w,set()).add(f)
   for k in range(2,len(w)+1):d.setdefault(w[:k],set()).add(f)
 def e(g):
  i=name_words(g);h=i and(c.get(i)or(d.get(i)if len(i)>1 else None));return next(iter(h))if h and len(h)==1 else None
 return e
def afm_rows(h,names):
 e=[r for r in csv.reader(io.StringIO(h.decode("cp1252",l)),delimiter=";")if len(r)>=3];cp.req(len(e)>1000 and e[0][0].lstrip("\ufeff")==au,ah);f=e[1:];g=_index_issuers({r[1]for r in f if r[1]});b={s:g(o)for s,o in names.items()};c={i:[]for i in b.values()if i is not None}
 for r in f:
  if(i:=r[1])in c and cp.parse_iso_day(d:=r[0][:10]):
   t=re.sub(a6,"",";".join(r[2:]));j,k=("0",_PC['shd'])if AFM_BUYBACK.search(t)else en_text(t,prefix="英文公告：");c[i].append([d,j,k,N,b8])
 for m in c.values():m.sort(key=lambda r:r[0],reverse=True)
 return{s:list(c[i])if(i:=b[s])is not None else None for s in names}
def shorten(rows,limit):
 b=b3(range(len(rows)),key=lambda i:rows[i][1]=="0")[:limit];return[rows[i]for i in b3(b)]
def merge(d,e,today):
 b,c=(today-bG(days=KEEP_DAYS)).isoformat(),{}
 for f in[*e,*d]:
  if b<=f[0]<=(today+bG(days=1)).isoformat():
   if len(f)>=4 and f[3]==V and _7(f[2],str)and f[2].startswith(_PC['sh9']):f=[f[0],*kr_text(f[2][5:]),*f[3:]]
   c.setdefault((f[0],f[2]),f)
 return shorten(b3(c.values(),key=lambda r:r[0],reverse=True),KEEP_ROWS)
cb,b4=(aO,bu),(_PC['s2g'],_PC['s2h'],aA)
def a(f,b,d=cb+b4):
 g=cp.safe_read_json(Path(f)/O,{})or{};c=[str(e.get("symbol")if _7(e,dict)else e).upper()for i in d for e in g.get(i)or()]
 if d==cb+b4:c+=[s for s in cp.card_universe_symbols(f,include_options=False,include_layers=False)if"."in s]
 return[s for s in dict.fromkeys(c)if s.endswith(b)]
b2={aF:(ap,),aG:(ak,),aH:(ax,),".AS":(_PC['sgx'],)};bM=lambda c:re.sub(bv," ",str(c or"").strip().upper());cc={}
def bN(d):
 b=(cp.safe_read_json(d,{})or{}).get(aJ)or{};e={}
 for c in b.values():
  for r in c.get(B)or():
   if _7(r,list)and len(r)>=5 and(f:=bM(r[0])):e.setdefault(f,[]).append((str(r[1]or"").upper(),r[4]))
 return e
def listed_names(root,symbols,venues=(_PC['sgx'],)):
 if not symbols:return{}
 p=Path(os.path.abspath(Path(root)/H));g=cp.stat_memo(p,cc,4,bN,{})or{}
 if not g:return{}
 b=tuple(v.upper()for v in venues);h={}
 for s in symbols:
  e,_,i=s.rpartition(".");c=b2.get(f".{i}"if i else"")
  for f,d in g.get(bM(e or s),()):
   if f.startswith(b)and(not c or f.startswith(c)):h[s]=d
 return h
cf=tuple((t,re.compile(m,re.I),n and re.compile(n,re.I),z)for t,m,n,z in _PC['ch_ne_en'])
def bO(b,c):
 d={t for t,h,g in c if h.search(b)and not g.search(b)};return d.pop()if len(d)==1 else"0"
def en_text(title,b=(),prefix=""):
 e=bO(title,b)if b else"0"
 for f,c,d,g in cf:
  if c.search(title)and not(d and d.search(title)):return(e if f=="0"and e!="0"else f),cut(g)
 return e,cut(prefix+title)
def bK(u,prefix,b):return u if _7(u,str)and len(u)<=160 and u.startswith(prefix)and not any(ord(c)<=32 for c in u)else b
def tdnet_rows(e):
 f=json.loads(e.decode(E,l));b=f.get(aP)if _7(f,dict)else None
 if not _7(b,list):return[]
 g=[]
 for i in b:
  j=i.get("Tdnet")if _7(i,dict)else None
  if not _7(j,dict):continue
  h,c,d=str(j.get(bC)or"")[:10],str(j.get(aQ)or"").strip(),str(j.get(aR)or"")
  if d.startswith(_PC['sh4']):d=d.split("?",1)[1]
  if cp.parse_iso_day(h)and c:g.append([h,bO(c,TDNET_RULES),cut("日文開示："+c),P,bK(d,_PC['shb'],_PC['shb'])])
 return b3(g,key=lambda r:r[0],reverse=True)
def hkex_rows(f):
 d=json.loads(f.decode(E,l));cp.req(_7(d,dict)and L in d,C);b=json.loads(d[L])if _7(d.get(L),str)else d.get(L);cp.req(b is None or _7(b,list),C);g=[]
 for i in b or():
  if not _7(i,dict):continue
  m=re.match(_PC['sh5'],str(i.get(bh)or""));c=html.unescape(re.sub(bA," ",str(i.get("TITLE")or i.get(a_)or""))).strip()
  if not(m and c):continue
  h,e=f"{m[3]}-{m[2]}-{m[1]}",str(i.get(bi)or"")
  if cp.parse_iso_day(h):g.append([h,*en_text(c,HKEX_RULES),y,bK(_PC['shh']+e if e.startswith("/")else"",_PC['shc'],_PC['shc'])])
 return b3(g,key=lambda r:r[0],reverse=True)
def asx_rows(c):
 e=json.loads(c.decode(E,l));b=(e.get(a7)or{}).get(aP)if _7(e,dict)and _7(e.get(a7),dict)else None
 if not _7(b,list):return[]
 return b3([[d,*en_text(t,ASX_RULES),ai,bK(str(g.get("url")or""),bq,_PC['sha'])]for g in b if _7(g,dict)and cp.parse_iso_day(d:=str(g.get("date")or"")[:10])and(t:=str(g.get(aj)or g.get("header")or"").strip())],key=lambda r:r[0],reverse=True)
def nasdaq_eu_rows(h,names):
 j=json.loads(h.decode(E,l));e=(j.get(bB)or{}).get("item")if _7(j,dict)else None;cp.req(_7(e,list),R);f=_index_issuers({s for p in e if _7(p,dict)and(s:=str(p.get(av)or"").strip())});b={s:f(p)for s,p in names.items()};c={i:[]for i in b.values()if i is not None}
 for k in e:
  if _7(k,dict)and(m:=str(k.get(av)or"").strip())in c and cp.parse_iso_day(d:=str(k.get(a1)or"")[:10])and(t:=str(k.get(aj)or"").strip()):c[m].append([d,*en_text(t,NASDAQ_EU_RULES),g,bK(str(k.get(ba)or""),NASDAQ_EU_LINK,NASDAQ_EU_LINK)])
 for n in c.values():n.sort(key=lambda r:r[0],reverse=True)
 return{s:list(c[i])if(i:=b[s])is not None else None for s in names}
def admitted(root,now):
 import public_options_provider_gate as gate;c=gate.load_public_data_policy(root,today=now.date());e=now.date().isoformat();i={N,P,y,ai,g}if bT<=e<=AFM_REVIEW_ENDS else set();return i|{k for k,(j,l,m)in RIGHTS.items()if gate.public_data_source_admission({aZ:j,aS:l,"venue":m,bj:_PC['shf'],_PC['she']:_PC['shg']},c)is None}
def load(root):
 b=cp.safe_read_json(Path(root)/OUTPUT,None);return b if _7(b,dict)and b.get(aB)==SCHEMA and _7(b.get(B),dict)else{}
def bP(b):
 if _7(b,urllib.error.HTTPError):return f"HTTP_{b.code}"
 if _7(b,TimeoutError)or _7(getattr(b,G,None),TimeoutError):return aq
 if _7(b,(OSError,http.client.HTTPException)):
  s=str(b)
  if m:=re.search(am,s,re.I):return f"HTTP_{m[1]}"
  if re.search(W,s,re.I):return aq
  return type(b).__name__
 return""
def collect(root,now,fetch,*,allowed,sleep=time.sleep,deadline=None):
 root=Path(root);aK,W,X=load(root),now.date(),cp.utc_iso(now);ax,p=dict(aK.get(B)or{}),dict(aK.get(Q)or{});e,u=dict(aK.get(K)or{}),aK.get(aC)or{};used=ab=u.get("n",0)if u.get("d")==W.isoformat()else 0;x,ah,z,aj=[],threading.Lock(),{},set()
 def aL(value,hours):
  aX=cp.parse_utc_iso(value);return aX is None or not bG(0)<=now-aX<bG(hours=hours)
 def aM(aY,**extra):
  nonlocal used
  if deadline is not None and time.monotonic()>=deadline:raise TimeoutError(bp)
  aX=urllib.parse.urlsplit(str(aY)).hostname or""
  with ah:
   cp.req(used<REQUESTS_PER_DAY,ae);used+=1;hl=z.setdefault(aX,threading.Lock())
  with hl:
   if aX in aj:sleep(1.0)
   aj.add(aX);return fetch(aY,**extra)
 def ay(aX):return bP(aX)or str(aX)[:80]or type(aX).__name__
 def aO(source,hours):
  aX=p.get(source,{});return source in allowed and aL(aX.get(U),hours)and aL(aX.get(q),min(hours,2))
 def C(source):
  aY={}
  for aX,aZ in tw_rows(aM(bS[source][0]),source):aY.setdefault(aX,[]).append(aZ)
  return aY,sum(map(len,aY.values()))
 def d(a1,aX,a2,fn):
  aY=listed_names(root,a(root,a1),aX)
  if not aY:return{},0
  aZ=fn(aM(a2),aY);return aZ,sum(len(n or())for n in aZ.values())
 ak=[]
 for D in bS:
  if aO(D,6):ak.append((D,"tw",lambda s=D:C(s)))
 if aO(N,20):ak.append((N,"bf",lambda:d((".AS",),(_PC['sgx'],),ce,afm_rows)))
 if aO(g,12):ak.append((g,"bf",lambda:d((aF,aG,aH),(bD,),bQ,nasdaq_eu_rows)))
 if ak:
  with ThreadPoolExecutor(min(4,len(ak)))as ex:al=[(s,k,ex.submit(fn))for s,k,fn in ak]
  for D,az,aP in al:
   am={**p.get(D,{}),q:X}
   try:
    an,aQ=aP.result()
    for aR,aS in an.items():
     if az=="bf":e[aR]={U:X}
     if aS is not None:ax[aR]=merge(ax.get(aR,[]),aS,W)
    am.update(status="OK",at=X,n=aQ);am.pop(G,None)
   except Exception as ao:
    am.update(status=ar,reason=ay(ao));x.append(D)
   p[D]=am
 in_co=0
 def i(aX):
  nonlocal in_co
  if deadline is not None and time.monotonic()>=deadline:return False
  with ah:
   if used+in_co>=aX:return False
   in_co+=1;return True
 def F():
  nonlocal in_co
  with ah:in_co-=1
 def ap(symbol,c0):
  aX=c0.get(a5)
  if not aX:
   aY=urllib.parse.urlencode({bk:symbol[:6],a0:1,a9:15}).encode();aX=kr_corp(aM(bU,data=aY),symbol[:6]);cp.req(aX,af)
  return aX,kr_rows(aM(b7+aX),aX)
 def f(a8,aX,aY,fn,aZ=None):
  if a8 not in allowed:return None
  a2=COMPANY_STOP_AT if aZ is None else aZ;a3=a(root,aX,cb);a6={s:e.get(s,{}).get(q)or""for s in a(root,aX)}
  if not a6:
   p.pop(a8,None);return None
  a1=b3((s for s in a6 if aL(a6[s],20)),key=lambda s:(s not in a3,a6[s]))[:aY];a4={s:dict(e.get(s)or{})for s in a1}
  def a7():
   a_=[]
   for ba in a1:
    if not i(a2):break
    try:a_.append((ba,True,fn(ba,a4[ba]),""))
    except Exception as bb:a_.append((ba,False,bb,bP(bb)))
    finally:F()
   return a_
  return a8,a7
 aq=[j for j in(f(V,(".KS",".KQ"),bZ,ap,b0),f(P,(".T",),3,lambda s,_:(None,tdnet_rows(aM(b5.format(code=s[:-2]))))),f(ai,(".AX",),2,lambda s,_:(None,asx_rows(aM(bV.format(code=s[:-3]))))),)if j is not None];c=None
 if y in allowed and a(root,(aN,)):
  aA=root/M;h=lambda b:{str(r.get("c")or"").lstrip("0").zfill(4)+aN:int(r["i"])for r in json.loads(b.decode(E,l))if _7(r,dict)and r.get("c")and r.get("i")};H,I,J={},None,""
  if aA.is_file()and not aL(cp.utc_iso(datetime.fromtimestamp(aA.stat().st_mtime,timezone.utc)),24):H=cp.try_call(lambda:h(aA.read_bytes()),{},Exception)
  if len(H)<500 and used<COMPANY_STOP_AT:
   try:
    L=aM(bH);at=h(L);cp.req(len(at)>=500,ac);cp.atomic_write_bytes(aA,L);H=at
   except Exception as ao:
    I,J=ay(ao),bP(ao);H=cp.try_call(lambda:h(aA.read_bytes()),{},Exception)if aA.is_file()else{}
  if len(H)>=500:
   aT,aU=(W-bG(days=KEEP_DAYS)).strftime(aE),W.strftime(aE)
   if j:=f(y,(aN,),2,lambda s,_:(cp.req(s in H,ag),hkex_rows(aM(bI.format(sid=H[s],f=aT,t=aU))))):aq.append(j)
  elif I:c=(I,J)
 if aq:
  with ThreadPoolExecutor(min(4,len(aq)))as ex:au=[(s,ex.submit(w))for s,w in aq]
  for aV,aP in au:
   aD=av=0;aw=O=None
   for aR,ok,aW,_ in aP.result():
    e[aR]={**e.get(aR,{}),q:X}
    if ok:
     aI,nr=aW
     if aI:e[aR][a5]=aI
     ax[aR]=merge(ax.get(aR,[]),nr,W);e[aR][U]=X;av+=len(ax[aR]);aD+=1
    else:
     aw=ay(aW);x.append(aV)
   if aD or aw:
    am={**p.get(aV,{}),q:X}
    if aD:am.update(status="OK",at=X,n=av);am.pop(G,None)
    else:am.update(status=ar,reason=aw)
    p[aV]=am
 if c:
  p[y]={**p.get(y,{}),q:X,"status":ar,G:c[0]};x.append(y)
 for D in(set(RIGHTS)|{N}|(set(p)&set(SOURCE_OF.values())))-set(allowed):p[D]={"status":"OFF",G:ad}
 ax={s:aJ for s,aX in ax.items()if(aJ:=merge(aX,[],W))};t={aX for aX,aY in SOURCE_OF.items()if aY in allowed};R=any(s.get(U)==X for s in p.values());S=X if R or not aK.get(o)else aK[o];return{aB:SCHEMA,o:S,B:ax,Q:p,K:{s:v for s,v in e.items()if not aL(v.get(q)or v.get(U),24*90)},aa:b3(s for s in cp._markets()if s and s not in t),aC:{"d":W.isoformat(),"n":used},},used-ab,x
def run(root,now=None,fetch=None,sleep=time.sleep,deadline=None):
 root,now=Path(root),now or cp.utc_now()
 try:
  if fetch is None and deadline is None:deadline=time.monotonic()+90.0
  fetch=fetch or cp.make_https_getter(allowed_hosts=HOSTS,headers={a8:cg},timeout=25.0,max_bytes=MAX_BYTES);c=admitted(root,now)
  if not c:return _PC['sh6']
  f,b,d=collect(root,now,fetch,allowed=c,sleep=sleep,deadline=deadline)
  if not b and load(root)and not d:return aK
  cp.atomic_write_json(root/OUTPUT,f);return"OK"if not d else bw+",".join(dict.fromkeys(d))
 except Exception as e:return f"FAILED:{type(e).__name__}"
def fresh(doc,now):
 b=cp.parse_utc_iso((doc or{}).get(o));return b is not None and bG(minutes=-5)<=now-b<=bG(days=bR)
def card_events(doc,symbol,now,limit=2):
 b=merge(doc[B].get(symbol.upper(),[]),[],now.date())if fresh(doc,now)else[];return shorten(b,limit)
def card_note(doc,symbol,now):
 symbol=symbol.upper();c=symbol[symbol.rfind("."):]if"."in symbol else""
 if c not in cp._markets()or not c:return None
 if not fresh(doc,now):return _PC['s4w']if c in SOURCE_OF else NO_SOURCE
 if c in doc.get(aa,()):return NO_SOURCE
 d=SOURCE_OF[c];e=doc[K].get(symbol,{})if d in(V,N,P,y,ai,g)else doc[Q].get(d,{});h=cp.parse_utc_iso(e.get(U))
 if h is None:return _PC['sgy']
 if now-h>bG(days=4):return f"公告來源自 {h.date().isoformat()} 起未更新"
 b={"TWSE":"證交所","TPEx":"櫃買中心"}.get(d)
 if b and not doc[B].get(symbol):
  f=_earliest_by_source(doc).get(d,"")
  if f>(now.date()-bG(days=KEEP_DAYS-2)).isoformat():return f"自 {f} 起未收到公告（來源：{b}）"
 return None
A=[None,0,{}]
def _earliest_by_source(doc):
 c=doc.get(B)or{}
 if A[0]is c and A[1]==len(c):return A[2]
 b={}
 for d in c.values():
  for r in d:
   if len(r)>=4 and(r[3]not in b or r[0]<b[r[3]]):b[r[3]]=r[0]
 A[:]=[c,len(c),b];return b
def seal_events(root,now,limit=2):
 c,b=load(root),{"+":"利多：","-":"利空：","0":""}
 if not fresh(c,now):return{}
 return{s:[[r[0],cut(b[r[1]]+r[2],40),None,0]for r in card_events(c,s,now,limit)]for s in c[B]}
def main(d=None):
 b=argparse.ArgumentParser();b.add_argument("--root",type=Path,default=Path(__file__).resolve().parents[1]);c=run(b.parse_args(d).root);print(aL+c);return 1 if c.startswith("FAILED")else 0
if __name__=="__main__":raise SystemExit(main())