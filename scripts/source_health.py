#!/usr/bin/env python3
import argparse,json,os;from pathlib import Path;import re,sqlite3,sys;from collections import Counter,namedtuple;from datetime import datetime,timedelta,timezone;sys.path.insert(0,str(Path(__file__).resolve().parent));import build_price_shards as prices;import core_primitives as cp;_PC=cp.py_cat();bh,bi=timedelta,sorted
if 1:e,i,j,o,u,w,x,y,z,A,B,C,D,E,G,I,J,K,L,N,O,P,Q,R,T,U,V,W,X,aa,ab,ac,ad,ae,af,ag,ah,ai,aj,ak,al,am,an,ao,ap,aq,ar,au,av,aw,ax,ay,az,aA,aB,aC,aD,aE,aF,aG,aH,aI,aJ,aK,aL,aM,aN,aO,aP=_PC['ch_sh']
_7=isinstance;import global_universe as store;import nonus_events,source_silence;import revenue_consensus_quarterly as consensus;import v345_collect as collect;MAX_BYTES=1500;a5=30;a3=0.02;a6=3;aW=bh(minutes=5);a1=bh(hours=8);a0=bh(hours=16);bd=cp.safe_read_json(Path(__file__).resolve().parents[1]/u)or{};_CFG=bd.get(K)or{};aV=dict(_CFG.get("closed")or{"US":0,G:8,"KOREA":5,"JAPAN":5});Z=3;RANK={"ok":0,am:1,j:2,e:3};MARKET_ZH=dict(bd.get(_PC['so4'])or{});CACHE=ai;TAIFEX_FILES=tuple(_CFG.get(T)or(CACHE+z,o))
class Problem(Exception):
 pass
def aS(a,c):
 b=cp.parse_utc_iso(a)
 if b is None or b.tzinfo is None:raise ValueError(aJ)
 if b>c+aW:raise Problem(e,_PC['so5'],None)
 return b
def aX(a,b):return aS(cp.utc_iso(datetime.fromtimestamp(a.stat().st_mtime,timezone.utc)),b)
def aR(day,a):return sum((day+bh(n)).weekday()<5 for n in range(1,(a-day).days+1))
def aU(a):
 b=Counter(map(cp.parse_iso_day,a));return b.most_common(1)[0][0]if b else None
def a9(a):
 b={}
 for d,e in a[N].items():b.setdefault((a[w][e[-1]]["id"],d.rpartition("|")[0]),[]).append(e[2])
 return[f for g in b.values()if len(g)*50>=len(a[N])and(f:=aU(g))]
M=None
def S(a):
 if M is None:return cp.rjson(a)
 k=("r",str(a))
 if k not in M:M[k]=cp.rjson(a)
 return M[k]
def a_(b,a):
 s=S(b/CACHE/E)["shards"].get(a);return json.loads(s)if _7(s,str)else s
def _taiwan_days(root):
 k=("tw",str(root))
 if M is not None and k in M:return M[k]
 b,c=a9(a_(root,G)),store.open_runtime_store(root)
 try:
  for a in(aL,aE)if c else():b+=cp.try_do(lambda:[cp.parse_iso_day(r[0])for r in store.prices_asof(c,a,"9999",20)],[])
 finally:store.close_safely(c)
 if M is not None:M[k]=b
 return b
def ba(a,d,g,i):
 h=(a.get("late")or{}).get(d)
 if not h:return g
 _,b,e,c=h;f=48 if d=="us"else 36
 if c and i-aS(c,i)>bh(hours=f):raise Problem(j,f"逾 {f} 小時沒更新",aS(c,i))
 if b>max(5,e*a3):raise Problem(j,f"{b} 檔逾期",g)
 return g
def cached(name,check=None,a="all"):
 def b(root,now):
  k=("cache",str(root),name)
  if M is not None and k in M:f=M[k]
  else:
   f=collect.load_fresh_cache(root,name,now,ignore_age=True,merge_shards=False)
   if M is not None:M[k]=f
  if f is None:
   aS(S(collect.cache_path(root,name))[D],now);raise ValueError(aF)
  d=aS(f[D],now)
  if check and(c:=check(f[O],now)):raise Problem(e,c,d)
  return ba(f[O],a,d,now)
 return b
a4=store.open_runtime_store;a7={}
def document(a,check=None,key=C):
 def b(root,now):
  p=Path(os.path.abspath(Path(root)/a))
  if not p.is_file():raise FileNotFoundError(str(p))
  f=cp.stat_memo(p,a7,16,cp.rjson)
  if f is None:f=cp.rjson(p)
  d=aS(f[key],now)
  if check and(c:=check(f,now)):raise Problem(e,c,d)
  return d
 return b
def estimates(root,now):
 b=root/CACHE/x;c,d=cp.rjson(b),aX(b,now);e=(consensus.history_of(c,s)for s in consensus.registry_symbols(root/y));a=bi(t for h in e if h and(t:=cp.parse_utc_iso(h[-1].get(al))));return min(d,a[len(a)//2])if a else d
def closes(*a):
 def b(root,now):
  f=[]
  for c in a:
   g,q=a_(root,c),MARKET_ZH[c]
   if not g or not g.get(N):raise Problem(e,q+ao,None)
   l,h=aS(g[C],now),prices.CLOSE_UTC[c];o=prices.last_session(h,now-a1,c);m=a9(g)
   if prices.last_session(h,l,c)<o:raise Problem(j,f"{q}缺 {o:%m-%d} 收盤",l)
   if m and(aR(p:=min(m),o)>aV.get(c,Z)or c==G and any(p<d<=o for d in _taiwan_days(root))):raise Problem(j,f"{q}停在 {p:%m-%d} 收盤",l)
   i=[max((s[ah]for s in g[w]if s["id"]==t),default=None)for t,(r,_)in prices.FEEDS.items()if r==c]
   if any(r is None or prices.last_session(h,aS(r,now),c)<o for r in i):raise Problem(j,f"{q}缺 {o:%m-%d} 官方清單",l)
   f.append(l)
  return min(f)
 return b
def taifex(root,now):
 a=max((p for p in(root/f for f in TAIFEX_FILES)if p.is_file()),key=lambda p:p.stat().st_mtime,default=None)
 if a is None:raise FileNotFoundError(TAIFEX_FILES[0])
 b=aX(a,now);h=aU(k.get(ap)for k in cp.rjson(a)["items"])
 if h is None:raise Problem(e,ao,b)
 c=now if now.weekday()<5 else now.replace(hour=23,minute=59)-bh(now.weekday()-4);i=prices.last_session(510,c-a0);g=cp.try_do(lambda:_taiwan_days(root))or[i]
 if any(h<d<=i and(d<max(g)or len(set(g))<2)for d in g):raise Problem(j,f"停在 {h:%m-%d}",b)
 return b
def aT(d,h):
 b=cp.rjson(d/nonus_events.OUTPUT)[w];c=b.values()
 if any(s["status"]=="OFF"for s in c):raise Problem(e,_PC['so1'],None)
 if not all(s.get("at")for s in c):raise Problem(e,L,None)
 f=cp.try_do(lambda:_taiwan_days(d));i,g={},{}
 for k,s in b.items():
  j=aS(s["at"],h);a=bool(f and s.get("reason")==ac and not any(j.date()<l<=h.date()-bh(2)for l in f));i[k]=aS(s["tried"],h)if a else j;g[k]=s.get("status")=="OK"or a
 return i,g,min(i.values())
def notices(root,now):return aT(root,now)[2]
def aY(a,b):
 c=a[aq][ae]["US"]
 if not a[aM]or not c[ar]or c[aO]*2<c[ar]:return f"美股只讀到 {c['healthy']}/{c['read']}"
def _quotes(doc,now):
 b,a=doc[P]["quoted"],doc[P][ab];c=cp.parse_iso_day(doc["fx"][ax])
 if c is None or aR(c,now.date())>4:return f"匯率停在 {c or'無日期'}"
 if b*2<a:return f"報價只有 {b}/{a}"
def aZ(a,b):
 c=a[aC]
 if c["failed"]>max(c[aN],20):return f"{c['failed']} 家讀取失敗"
def a2(a,b):
 if not any(c.get("status")=="OK"for c in a[w].values()):return _PC['so0']
def _revenue_month(a,now):
 d=(now+bh(hours=8)).date();e=d.replace(day=1)-bh(days=1)
 if d.day<=20:e=e.replace(day=1)-bh(days=1)
 b=Counter(max(f)for f in a[az].values()if f);c=b.most_common(1)[0][0]if b else"無月份"
 if c<f"{e:%Y-%m}"or not b:return f"停在 {c}"
def _holdings(doc,now):
 if doc[V]!=aD:return aI
 a=cp.parse_iso_day((doc.get("filing")or{}).get("period"))
 if a and(now.date()-a).days>150:return f"13F 停在 {a}"
aQ={}
def ratios(root,now):
 l=document(CACHE+Q)(root,now);t,D=Path(root)/B,Path(root)/A;E=store.open_runtime_store is a4;F=(os.path.abspath(t),*(cp.try_call(lambda q=q:(q.stat().st_mtime_ns,q.stat().st_size))for q in(t,t.with_name(t.name+"-wal"),D)))if E and t.is_file()else None
 if F is not None and F in aQ:u=aQ[F]
 else:
  m=(sqlite3.connect(f"file:{t.as_posix()}?mode=ro",uri=True)if t.is_file()else None)if E else store.open_runtime_store(root);u=[]
  try:
   a=S(D)[aG]if m else{};n=bi({*a,*(v["adr"]for v in a.values())});f,o={},set()
   for w in n:
    G=[(d,p,*store._norm_ccy(c))for d,p,c in m.execute(_PC['soc'],(w,))];f[w]=G;o.update(b for _,_,b,_ in G if b and b!="USD")
   x={"USD":1.0}
   for c in o:
    if r:=m.execute(i,(c,)).fetchone():x[c]=r[0]
   h={I:{d:p*K*x.get(b,0)for d,p,b,K in J}for I,J in f.items()}
   for s,g in a.items():
    j,y=h.get(s,{}),h.get(g["adr"],{});k=[y[I]/(j[I]*g["ratio"])for I in bi(j.keys()&y.keys())[-3:]if j[I]and y[I]];z=float(g.get(ak)or 1.35)
    if len(k)>=2 and(min(k)>z or max(k)<1/z):u.append(f"{g['adr']} 換股比例可能已改：設定 {g['ratio']:g}，市價看約 {g['ratio']*k[-1]:.2g}")
  finally:store.close_safely(m)
  if F is not None:
   if len(aQ)>=8:aQ.clear()
   aQ[F]=tuple(u)
 if u:raise Problem(e,u[0]+(f"，另 {len(u)-1} 檔"if u[1:]else""),l)
 return l
bf=namedtuple("Check",_PC['snz']);bg={"quotes":_quotes,W:aY,X:aZ,aa:_revenue_month,an:a2,aB:_holdings};bb={"closes":lambda a:closes(*a),"cached":lambda a:cached(a[0],bg.get(a[1]),a[2]),"doc":lambda a:document(a[0],bg.get(a[1])),T:lambda _:taifex,aw:lambda _:estimates,aH:lambda _:notices,"ratios":lambda _:ratios,};CHECKS=tuple(bf(c["s"],c["p"],tuple(c["l"]),bb[c["r"]](c.get("a")),c["h"],c["sc"])for c in bd.get(_PC['sob'])or());RIGHTS={k:tuple(v)for k,v in(bd.get(_PC['sod'])or{}).items()};be=dict(_CFG.get(aK)or{})
def a8(d,j):
 b={};e=d/_PC['slp']
 for f in cp.try_do(lambda:e.read_text(af,errors=aP),"",OSError).splitlines():
  g,c,a,h=(f.split("\t")+["","","",""])[:4]
  if c==ay:i,_,h=h.partition(":")
  elif c=="step":i,(a,_,h)=a,h.partition(":")
  elif c=="pool":i,h=c,h.removeprefix("pre:")
  else:continue
  g=cp.parse_utc_iso(g)
  if g and g<=j+aW:b.setdefault(i,[]).append((g,a,h))
 return b
def _why(status,code):
 a=f"{status}:{code}"
 if U in a:return _PC['so1']
 if b:=re.search(_PC['so6'],a):return"HTTP "+b[1]
 if re.search(_PC['so2'],a):return"逾時"
 if re.search(_PC['so3'],a):return"連線失敗"
 return"沒有完成"
def _judge(check,root,now,lines):
 c=d=i=None
 try:i=check.read(root,now)
 except Problem as b:c,d,i=b.args
 except FileNotFoundError:c,d=e,L
 except Exception:c,d=e,_PC['so9']
 g=[s for r in check.logs for s in lines.get(r,())if i is None or s[0]>i]
 if check.logs==(ag,)and g and i is not None:
  p=cp.try_call(lambda:aT(root,now),None,Exception)
  if p is not None:
   o,k,_=p;h=set(o)|set(nonus_events.RIGHTS)|set(nonus_events.SOURCE_OF.values())|{"AFM"}
   def a(w):
    r,_,u=w;v=[t.replace(I,J)for t in re.split(aA,u.replace(J,I))if t];s=[t for t in v if t in h];return bool(s)and all((t not in o)or(k.get(t)and o[t]>=r)for t in s)
   g=[r for r in g if not a(r)]
 f=bi(r for r in g if"FAILED"in r[1]or U in r[1]);l=len({f"{r[0]:%Y-%m-%dT%H}"for r in f})
 if c is None and check.hours and now-i>bh(hours=check.hours):c,d=j,f"逾 {check.hours} 小時沒更新"
 if f and(c==j or d==L):return e,i,f"{d}，失敗 {l} 次（{_why(*f[-1][1:])}）"
 if c is None and l>=a6:return e,i,f"連續失敗 {l} 次（{_why(*f[-1][1:])}）"
 if c==j and any(r[1].startswith(R)for r in g):d+="，主機忙"
 if c is None and f:return"ok",i,f"最近失敗 {l} 次（{_why(*f[-1][1:])}），沿用上一版"
 return c or"ok",i,d or""
def expiries(root,today):
 g,a={},{}
 for i in collect.expiry_lines(root,today,a5):
  if n:=re.fullmatch(_PC['soa'],i):b,j=-999999,[("file:"+n[1],e,_PC['soe'])]
  else:
   o,k,h=re.fullmatch(_PC['sof'],i).groups();b=int(k);c,l=(e,"已於")if b<0 else(am,"將於");j=[(p,c,f"使用權{l} {o} 到期"if p in RIGHTS else f"{be.get(p)or p+' 併購資料'}{l} {o} 到期")for p in h.split()]
  for m,c,d in j:
   for f in RIGHTS.get(m,("人工資料",)):
    if f not in g or(RANK[c],-b)>(RANK[g[f][0]],-a[f]):g[f],a[f]=(c,d),b
 return g
def bc(b,f):
 import retention,shutil,state_backup;c=shutil.disk_usage(b).free
 if c<retention.LOW_DISK_BYTES:return e,f,f"磁碟只剩 {c>>30} GB"
 a=state_backup.archives(Path(state_backup.load_config(b)["target"]),f);d=datetime.strptime(a[0].name[6:21],ad).replace(tzinfo=timezone.utc)if a else None;return("ok",d,"")if d and f-d<bh(3)else(e,d,_PC['so7'])
def quiet(root,now):
 c,f={},{};d=max((v[2]for v in source_silence._state(root).values()),default="")
 for k,(g,l)in source_silence.silent(root,min(now,cp.parse_utc_iso(d+av)or now)).items():
  a,_,h=k.partition("/");c.setdefault(a,[]).append((g==aj,l,h))
 for a,e in c.items():
  m,l,h=min(e);b=f"等 {len(e)} 個來源"if len(e)>1 else"";i=cp.try_do(lambda:aS(l+au,now),now,Exception);f[a]=j,f"{l[5:]} 起沒有{'新資料'if m else'回應'}：{h} {b}".strip(),i
 return f
def hs(root,now):
 global M;root=Path(root);l,M=M,{}
 try:
  f,g=a8(root,now),{}
  for h in CHECKS:
   a,m,b=_judge(h,root,now,f)
   if b and h.part!=h.source and not b.startswith(tuple(MARKET_ZH.values())):b=f"{h.part}：{b}"
   p=-RANK[a],not b,m or datetime.min.replace(tzinfo=timezone.utc)
   if h.source not in g or p<g[h.source][0]:g[h.source]=p,a,m,b
  if __import__("state_backup").is_production(root):g["主機"]=None,*cp.try_do(lambda:bc(root,now),(e,None,_PC['so9']),Exception)
  n=cp.try_do(lambda:expiries(root,now.date()),{},Exception);c=cp.try_do(lambda:quiet(root,now),{},Exception)
 finally:M=l
 o=[]
 for d,(_,a,m,b)in g.items():
  for i in(n,c):
   if d in i and RANK[i[d][0]]>RANK[a]:
    a,b,*q=i[d];m=q[0]if q else m
  o.append([d,a,m and f"{m:%Y-%m-%dT%H:%MZ}",b])
 for j in(40,24,16,10,0):
  k=[s[:3]+([s[3][:j]]if s[3][:j]else[])for s in o]
  if len(cp.compact_json(k).encode())<=MAX_BYTES:break
 return k
def main():
 a=argparse.ArgumentParser();a.add_argument("--root",type=Path,default=Path(__file__).resolve().parents[1]);a.add_argument("--at",type=cp.parse_utc_iso,help=_PC['so8']);b=a.parse_args();sys.stdout.reconfigure(encoding=af)
 for c in hs(b.root,b.at or cp.utc_now()):print("\t".join(str(d)for d in c))
if __name__=="__main__":main()