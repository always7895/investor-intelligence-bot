import core_primitives as cp,public_options_provider_gate as g;A,B,C,D,E,G,H,I,J,K,L,M,N,O,P,Q,S,U,V,W,X,Y,Z,a0,a1,a2,a3,a4,a5,a6,a7,a8,a9,b0=cp.py_cat("qt_oi");RULES,NAMES,bs_greeks,_0,T,F=cp.rjson(g.ROOT/U),g._a6[3:],g.bs_greeks,isinstance,True,False;_A,_B=NAMES;_W=lambda r,p,u,b:[r[C],r[P],r[Q],p(r,u,b),r[A]];_l=lambda r,b,c,f:V if not r else f(i,c)or W if(i:=[x for x in r if b[0]<=x[D]<=b[1]])else A
def choose(c,p,s,d,y,f,w):
 if d<RULES[J]:return{n:{B:X}for n in NAMES}
 q,e=RULES[_A],RULES[_B];x,u,v=_l(p,q[A],y,f),_l(c,e[L],y,f),_l(c,e[M],y,f);j=_0(u,str)or _0(v,str);o={B:x}if _0(x,str)else{G:_W(min(z,key=lambda r:(abs(r[D]-q[Y]),r[C])),w,T,T)}if(z:=[r for r in x if w(r,T,T)<=q[K]*s+1e-9])else{B:E};m=None if j else min(((abs(x[D]-e[Z])+abs(t[D]-e[a0]),x[C],t[C],x,t)for x in u for t in v if x[C]<t[C]and 0<w(x,F,T)-w(t,F,F)<=e[N]*(t[C]-x[C])+1e-9),key=lambda t:t[:3],default=None);return{_A:o,_B:{B:u if _0(u,str)else v}if j else{H:_W(m[3],w,F,T),I:_W(m[4],w,F,F)}if m else{B:E}}
def check(n,k,s,d,m,h):
 r,z,i=RULES[n],g._b4(m),n==_A;l=[(G,r[A],T,T)]if i else[(H,r[L],F,T),(I,r[M],F,F)];g._req(set(k)=={x[0]for x in l}and d>=RULES[J],a1);q=[]
 for x,b,u,p in l:
  g._req(_0(k[x],list)and len(k[x])==5,a2);o=z[a3 if u else a4][0]==O;w={**dict(zip((C,P,Q,a6,A),k[x])),a7:O if o else a5};q.append(g._c0(w,j=p,h=s,k=u,d=b,b=a8,n=d,g=m,f=h))
  if not o:y=max(d,1)/365;e=[g._g7(s,w[C],y,v,u)for v in g._U(w,s,y,u)or(None,)];g._req(None not in e and min(e)-.005<=w[A]<=max(e)+.005,a9)
 g._req(q[0][S]<=r[K]*s+1e-9 if i else 0<q[0][S]-q[1][S]<=r[N]*(q[1][C]-q[0][C])+1e-9,b0)
