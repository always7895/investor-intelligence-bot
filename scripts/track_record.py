import argparse,bisect,calendar,json,math,os;from datetime import date,datetime,timedelta,timezone;from pathlib import Path;import core_primitives as cp,global_universe as store,ranking_write_policy as carry;_PC=cp.py_cat();_T=_PC["qt_tr"];_SM={};_OM={};_i=isinstance;_fi=date.fromisoformat;RECORDS,RESULT,SNAPSHOTS=Path(_T[0]),Path(_T[1]),Path(_PC["sp8"]);SINCE,TOP,WORLD,US,HORIZONS,MIN_RECORDS,GAP_DAYS,SETTLE_DAYS="2026-12-04",20,"ACWI","SPY",(1,3,6,12),20,14,2;_KO,_KR,_KM=_T[12],_T[13],_T[14]
def add_months(d,m):y,n=divmod(d.year*12+d.month-1+m,12);return date(y,n+1,min(d.day,calendar.monthrange(y,n+1)[1]))
valid=lambda r:_i(r,dict)and cp.canonical_day(r.get("d"))and _i(r.get("rows"),list)and all(_i(x,dict)and _i(x.get("s"),str)for x in r["rows"]);parse=lambda l:r if valid(r:=cp.try_call(lambda:json.loads(l),None,(ValueError,RecursionError)))else None
def load(p):
 d={}
 for l in cp.try_call(Path(p).read_bytes,b"",FileNotFoundError).split(b"\n"):
  if r:=parse(l):d.setdefault(r["d"],r)
 return dict(sorted(d.items()))
def append(p,r):
 if not valid(r):raise ValueError(_T[8])
 p=Path(p)
 if r["d"]in load(p):return False
 p.parent.mkdir(parents=True,exist_ok=True)
 with open(p,"ab+")as f:
  f.seek(0);w=f.read();e=w.rfind(b"\n")+1;g=b"\n"if parse(w[e:])else b""
  if not g and w[e:]:f.truncate(e)
  f.write(g+cp.compact_json(r).encode()+b"\n");f.flush();os.fsync(f.fileno())
 return True
nearer=lambda x,f:abs(math.log(x/f))<abs(math.log(x));fresh=lambda b,d:b is not None and(d-_fi(b[0])).days<=GAP_DAYS;weights=lambda s:{k:1./len(s)for k in s};pct=lambda v:round(100.*sum(v)/len(v),1)if v else None
class Book:
 def __init__(self,c,splits=None):self.conn,self.splits,self.bars,self.rates,self._f=c,splits or{},{},{},{}
 def preload(self,y,q=""):
  t=[s for s in dict.fromkeys(y)if s and(s not in self.bars or q<self._f.get(s,""))]
  if not t:return
  for s in t:self.bars[s]=[];self._f[s]=q
  for s,d,c,u in self.conn.execute(_T[4]+(" AND trade_date>=?"if q else"")+_T[15],(cp.compact_json(t),*((q,)if q else()))):
   if cp.pos_float(c)and s in self.bars:self.bars[s].append((d,float(c),u))
  x=list({n[0]for s in t for _,_,r in self.bars[s]if(n:=store._norm_ccy(r))and n[0]!="USD"and n[0]not in self.rates})
  if x:
   for c in x:self.rates[c]=[]
   for c,d,u in self.conn.execute(_T[5],(cp.compact_json(x),)):
    if cp.pos_float(u)and c in self.rates:self.rates[c].append((d,float(u)))
 def close(self,s,d):
  k=d.isoformat()
  if s not in self.bars or k<self._f.get(s,""):self.preload((s,))
  r=self.bars[s];i=bisect.bisect_right(r,(k,math.inf));return r[i-1]if i else None
 def usd(self,c,d):
  if c=="USD":return 1.
  if c not in self.rates:self.rates[c]=[(a,float(b))for a,b in self.conn.execute(_PC["spw"],(c,))if cp.pos_float(b)]
  r=self.rates[c];i=bisect.bisect_right(r,(d.isoformat(),math.inf));return r[i-1][1]if i and(d-_fi(r[i-1][0])).days<=GAP_DAYS else None
 def split_factor(self,s,a,b,w=None,z=None):
  if not(g:=self.splits.get(s)):return 1.
  e=[(f"{str(d)[:4]}-{str(d)[4:6]}-{str(d)[6:8]}",n/o)for d,n,o in g if n and o and n>0 and o>0];e=[x for x in e if x[0]>a[0]];l=[x for x in e if w and x[0]>z];q=l and nearer(w/a[1],math.prod(f for _,f in l));c,m=1.,b.isoformat()
  for d,t in e:
   if d>m:continue
   if(d,t)in l:c*=1. if q else t;continue
   r=self.bars.get(s)or();i=bisect.bisect_left(r,(d,))
   if 0<i<len(r)and nearer(r[i-1][1]/r[i][1],t):c*=t
  return c
def growth(k,s,a,b,seen=None,written=None):
 f,l=k.close(s,a),k.close(s,b)
 if not fresh(f,a):return None
 u,v=store._norm_ccy(f[2]),store._norm_ccy(l[2])
 if not u or not v or u[0]!=v[0]or(x:=k.usd(u[0],a))is None or(y:=k.usd(v[0],b))is None:return None
 c=(l[1]*v[1])/(f[1]*u[1])*k.split_factor(s,f,b,seen,written);return c-1.,c*y/x-1.,not fresh(l,b)
def outcome(r,b,k):
 a,g,m=_fi(r["d"]),{},[]
 for w in r["rows"]:
  if x:=growth(k,w["s"],a,b,w.get("c"),r["at"][:10]):g[w["s"]]=x
  else:m.append(w["s"])
 h=weights(g);f={u:x[1]for u in(WORLD,US)if(x:=growth(k,u,a,b))and not x[2]};return dict(zip(_KO,(sum(h[s]*x[0]for s,x in g.items())if g else None,sum(h[s]*x[1]for s,x in g.items())if g else None,{s:x[0]for s,x in g.items()},[s for s,x in g.items()if x[2]],m,f)))
def _po(p):
 o,t,h=cp.safe_read_json(p),None,{}
 for k,x in(o or{}).items():
  if not _i(x,str)or('"gt20"'not in x and'"cards"'not in x and not k.endswith((_T[6],_T[7]))):continue
  if not _i(b:=cp.try_call(lambda:json.loads(x),None,(ValueError,TypeError)),dict):continue
  if _i(b.get("gt20"),dict):t=b
  for s,c in(b.get("cards")or{}).items()if _i(b.get("cards"),dict)else():
   if len(g:=(c.get(_PC["s4v"])or{}).get("pg")or())>1:h[s]=g[1]
 if t is None:return None
 for s,f in(t.get("x")or t["gt20"].get("x")or{}).items():h[s]=f.get("p12",h.get(s))
 return str(t["gt20"].get("asof")),[str(r[1])for r in t["gt20"]["rows"]][:TOP],h
def published(r):
 n=str((cp.safe_read_json(Path(r)/SNAPSHOTS/carry.CONFIRMED_NAME)or{}).get("run_id")or"");return(n,*v)if n and(v:=cp.stat_memo(Path(r)/SNAPSHOTS/n/"objects.json",_OM,4,_po))else None
def freeze(k,d,y,n,c,e=None):
 r,t=[],_fi(d)
 for s in y:
  b,v=k.close(s,t),cp.finite_float((e or{}).get(s));w={"s":s,"c":None,"ccy":None}
  if fresh(b,t):w.update(c=b[1],ccy=b[2],**({"cd":b[0]}if b[0]!=d else{}))
  r.append({**w,**({"p12":v}if v is not None else{})})
 return{"d":d,"at":cp.utc_iso(n),"src":c,"rows":r}
def record_days(r,k,n):
 p,a,h,l=r/RECORDS,[],load(r/RECORDS),published(r);g=(cp.safe_read_json(r/_T[3])or{}).get("days")or{};l=l if l and cp.canonical_day(l[1])and l[1]<n.date().isoformat()and len(l[2])==TOP else None;m=l[1]if l else(n.date()-timedelta(3)).isoformat()
 if hasattr(k,"preload"):k.preload([*(str(s)for d in g if SINCE<=d<m and d not in h for s in(g[d].get("order")or())[:TOP]),*(l[2]if l and l[1]not in h else())],(_fi(SINCE)-timedelta(GAP_DAYS+5)).isoformat())
 for d in sorted(g):
  if SINCE<=d<m and d not in h and(o:=[str(s)for s in g[d].get("order")or()][:TOP]):a+=[d]*append(p,freeze(k,d,o,n,"ledger"))
 if l and l[1]not in h:a+=[l[1]]*append(p,{**freeze(k,*l[1:3],n,"seal",l[3]),"run":l[0]})
 return a
def tracked(r,n,every=False):
 c=add_months(n.date(),-HORIZONS[-1]-1).isoformat();return[WORLD,US,*dict.fromkeys(w["s"]for d,x in load(Path(r)/RECORDS).items()if d>=c for w in x["rows"]if every or"."in w["s"])]
def _mtm(c,k,t,q):
 z=t.isoformat();v=[r for r in c if r["d"]<z and r.get("rows")]
 if not v:return None
 d,y,b=v[0]["d"],[US,*dict.fromkeys(x["s"]for r in v for x in r["rows"])],getattr(k,"bars",None);g=sorted({u for s in y for u,*_ in b.get(s,())if d<=u<=z})if _i(b,dict)else[u for u in sorted({*(r["d"]for r in v),z})if any(k.close(x["s"],_fi(u))for r in v for x in r["rows"])]
 if len(g)<2:return None
 n,u,w,i,l,o=1.,1.,{},0,[],set()
 for j in range(1,len(g)):
  a,e=g[j-1],g[j];p,m=_fi(a),_fi(e);f=False
  while i<len(v)and v[i]["d"]<=a:h=v[i];o.update(x["s"]for x in h["rows"]);i+=1;f=True
  if f:s=[x["s"]for x in h["rows"]if fresh(k.close(x["s"],p),p)];x=weights(s)if s else{};A=sum(abs(x.get(B,0.)-w.get(B,0.))for B in set(x)|set(w))if w else 0.;w=x
  else:A=0.
  if not w:continue
  C={B:D[1]for B in(set(w)|o)if(D:=growth(k,B,p,m))};E=sum(G*C.get(B,0.)for B,G in w.items())-.0015*A;n*=1.+E;l.append(E)
  if(H:=sum((I:={B:G*(1.+C.get(B,0.))for B,G in w.items()}).values()))>0.:w={B:G/H for B,G in I.items()}
  if J:=[C[B]for B in o if B in C]:u*=1.+sum(J)/len(J)
 if not l:return None
 K=growth(k,US,_fi(g[0]),_fi(g[-1]));L=round(K[1],4)+0. if K and not K[2]else None;M=lambda X:round(X,4)+0.;N=q.tail_risk_metrics(l)or{};return dict(zip(_KM,(len(l),M(n-1.),L,M(u-1.),M((n-1.)-K[1]if L is not None else n-u),*(N.get(X)for X in _KM[5:]))))
def summarize(c,k,t):
 if c and hasattr(k,"preload"):k.preload([WORLD,US,*(x["s"]for r in c for x in r["rows"])],(_fi(min(r["d"]for r in c))-timedelta(GAP_DAYS+5)).isoformat())
 w,e,d=[],[],[]
 for m in HORIZONS:
  a=[(r,o)for r in c if(b:=add_months(_fi(r["d"]),m))+timedelta(SETTLE_DAYS)<=t and(o:=outcome(r,b,k))["usd"]is not None]
  if m==1:d=a
  s=[o for _,o in a];f=lambda u:pct([o["funds"][u]for o in s])if all(u in o["funds"]for o in s)else None;l=f(WORLD);w.append(dict(zip(_KR,(f"{m}M",len(a),pct([o["usd"]for o in s]),l,pct([o["usd"]>o["funds"][WORLD]for o in s])if l is not None else None,_T[10]if len(a)>=MIN_RECORDS else _T[11],pct([o["local"]for o in s]),f(US),sorted({u for o in s for u in o["gone"]}),sorted({u for o in s for u in o["missing"]})))))
  if m==12:e=[[x["p12"]/100.-o["names"][x["s"]]for x in r["rows"]if"p12"in x and x["s"]in o["names"]]for r,o in a]
 p=[u for x in e for u in x];import qlib_quant as q;g={"n":0,"ir":None,"mdd":None,"ic":None,"ric":None,"turn":None}
 if len(c)>=2:h=[1.-len({x["s"]for x in c[i]["rows"]}&{x["s"]for x in c[i-1]["rows"]})/max(1,len(c[i]["rows"]))for i in range(1,len(c))];g["turn"]=round(sum(h)/len(h),3)
 if len(d)>=3:
  n=q.risk_analysis([o["usd"]for _,o in d],n_periods=12,mode="product");g.update(n=len(d),ir=n["ir"],mdd=None if n["max_dd"]is None else round(100.*n["max_dd"],1));j=[q.signal_ic_analysis({x["s"]:x["p12"]for x in r["rows"]if"p12"in x},o["names"])for r,o in d];u,v=[x["ic"]for x in j if x["ic"]is not None],[x["rank_ic"]for x in j if x["rank_ic"]is not None]
  if u:
   g["ic"]=round(sum(u)/len(u),3)
   if y:=q.icir_summary(u):g["icir"],g["icp"]=y["icir"],y["pos_ratio"]
  if v:g["ric"]=round(sum(v)/len(v),3)
 o={"since":c[0]["d"]if c else None,"d":t.isoformat(),"rows":w,"p12":{"n":len(p),"mae":pct([abs(u)for u in p]),"bias":pct(p),"status":_T[10]if sum(map(bool,e))>=MIN_RECORDS else _T[11]}}
 if g["n"]>=3 or g["turn"]is not None:o["qlib"]=g
 if z:=_mtm(c,k,t,q):o["mtm"]=z
 return o
def open_book(r):
 r=Path(r);return Book(store.connect(r/store.DEFAULT_REL,readonly=True),cp.stat_memo(r/_T[2],_SM,4,lambda q:{s:v["sp"]for s,v in(((cp.safe_read_json(q)or{}).get("payload")or{}).get("names")or{}).items()if _i(v,dict)and v.get("sp")},{}))
def run(r,n):
 r=Path(r)
 try:
  if(cp.safe_read_json(r/RESULT)or{}).get("d")==n.date().isoformat()and((l:=published(r))is None or l[1]in load(r/RECORDS)):return _T[9]
  k=open_book(r)
  try:a=record_days(r,k,n);s=summarize(list(load(r/RECORDS).values()),k,n.date())
  finally:k.conn.close()
  cp.atomic_write_json(r/RESULT,s);return f"OK:added={len(a)}"
 except Exception as e:return"FAILED:"+type(e).__name__
def sealed(r,n):
 s=cp.safe_read_json(Path(r)/RESULT);a=cp.try_call(lambda:(n.date()-_fi(s["d"])).days,None);return s if a is not None and 0<=a<=7 else None
def main():
 p=argparse.ArgumentParser(description=_PC["spu"]);p.add_argument("--root",type=Path,default=Path(__file__).resolve().parents[1]);p.add_argument("--day",type=_fi,default=datetime.now(timezone.utc).date(),help=_PC["spv"]);a=p.parse_args();k=open_book(a.root);c=list(load(a.root/RECORDS).values());print(_PC["spt"]);w=lambda v:"    -"if v is None else f"{100*v:+5.1f}"
 if c:k.preload([WORLD,US,*(x["s"]for r in c for x in r["rows"])],(_fi(c[0]["d"])-timedelta(GAP_DAYS+5)).isoformat())
 for r in c:
  if _fi(r["d"])<a.day:o=outcome(r,a.day,k);print(r["d"],f"{r['src']:7}",w(o["usd"]),"  ",w(o["local"])," ",w(o["funds"].get(WORLD))," ",w(o["funds"].get(US))," ",*o["gone"],"/",*o["missing"])
 print(json.dumps(summarize(c,k,a.day),ensure_ascii=False))
if __name__=="__main__":main()
