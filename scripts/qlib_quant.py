from __future__ import annotations;import math;from statistics import NormalDist,median;import core_primitives as cp;_Q=cp.py_cat("qt_qq");MAD_SCALE=1.4826;_GE=.5772156649015329;_ND=NormalDist();_F,_P,_i,_f,_q,_s=cp.finite_float,cp.pos_float,isinstance,math.isfinite,math.sqrt,math.fsum;_KA,_KI,_KR,_KD,_KX,_KT,_KK=_Q[7],_Q[8],_Q[9],_Q[10],_Q[11],_Q[12],_Q[13];_cm=lambda v:{str(k):x for k,y in v.items()if(x:=_F(y))is not None}if _i(v,dict)else{};_oi=lambda v,l=0:_i(v,int)and not _i(v,bool)and v>=l;_r0=lambda v,d=4:round(v,d)+0.
def cs_robust_zscore(v,clip=3.0):
 a,c=_cm(v),_F(clip)
 if not a or not c or c<=0.:return{}
 if len(a)<3:return dict.fromkeys(a,0.)
 x=list(a.values());m=float(median(x));d=float(median(abs(u-m)for u in x))*MAD_SCALE
 if not _f(d)or d<=1e-12:return dict.fromkeys(a,0.)
 return{k:0. if abs(z)<1e-12 else round(z,4)for k,y in a.items()for u in[(y-m)/d]for z in[max(-c,min(c,u if _f(u)else(c if y>m else-c)))]}
def _ar(x):
 n=len(x);o=sorted(range(n),key=x.__getitem__);r=[0.]*n;i=0
 while i<n:
  j=i+1
  while j<n and x[o[j]]==x[o[i]]:j+=1
  for k in range(i,j):r[o[k]]=(i+j-1)*.5
  i=j
 return r
def cs_rank_norm(v):
 a=_cm(v);n=len(a)
 if n<2:return{next(iter(a)):0.}if n else{}
 k=list(a);d=float(n-1);return{s:round(2.*r/d-1.,4)for s,r in zip(k,_ar([a[s]for s in k]))}
_SB_SPECS=tuple(tuple(x)for x in _Q[0])
def cs_serenity_buffett_composite(m):
 if not _i(m,list)or not m:return{}
 b={str(x[_Q[14]]).upper():x for x in m if _i(x,dict)and x.get(_Q[14])}
 if len(b)<3:return{}
 t=[(w,cs_robust_zscore(r,3.))for f,w,v in _SB_SPECS if len(r:={s:-u if v else u for s,x in b.items()if(u:=_F(x.get(f)))is not None})>=3];c={s:0. if abs(z)<1e-12 else round(z,3)for s in b if(w:=sum(u for u,y in t if s in y))>=.3 for z in[max(-3.,min(3.,sum(u*y[s]for u,y in t if s in y)/w))]}
 if not c:return{}
 r=cs_rank_norm(c);return{s:{"z":c[s],"pct":round((r[s]+1.)*50.,1)}for s in c}
def _ols(y):
 n=len(y)
 if n<5 or y[-1]<=0.:return None,None,None
 x,m,u=(n-1)*.5,sum(y)/n,n*(n*n-1)/12.;v=sum((a-m)**2 for a in y);w=sum((i-x)*(a-m)for i,a in enumerate(y))
 if v<=1e-18:return 0.,0.,0.
 b=w/u;return b/y[-1],max(0.,min(1.,w*w/(u*v))),(y[-1]-(m+b*(n-1-x)))/y[-1]
def hv60_from_bars(b,window=60):
 if not _i(b,list)or len(b)<21:return None
 c=[x for r in b[-(window+5):]if _i(r,(list,tuple))and len(r)>=2 and(x:=(_P(r[2])or _P(r[1]))if len(r)>=4 else _P(r[1]))]
 if len(c)<21:return None
 s=c[-(window+1):];l=[math.log(y/x)for x,y in zip(s,s[1:])];n=len(l)
 if n<20:return None
 m=sum(l)/n;h=_q(sum((x-m)**2 for x in l)/(n-1)*252.);return round(h,4)if _f(h)and 0.<h<10. else None
def _pr(x,y):
 n=len(x)
 if n<3 or n!=len(y):return None
 a,b=sum(x)/n,sum(y)/n;u,v=sum((z-a)**2 for z in x),sum((z-b)**2 for z in y)
 if u<=1e-18 or v<=1e-18:return None
 w=sum((c-a)*(d-b)for c,d in zip(x,y))/_q(u*v);return max(-1.,min(1.,w))if _f(w)else None
def alpha158_snapshot(b):
 if not _i(b,list)or len(b)<21:return None
 c,v,h=[],[],True
 for r in b[-65:]:
  if not _i(r,(list,tuple))or len(r)<2 or not(x:=(_P(r[2])or _P(r[1]))if len(r)>=4 else _P(r[1])):continue
  u=_F(r[3])if len(r)>=4 else(_F(r[2])if len(r)==3 else None);c.append(x)
  if u is None or u<0.:h=False
  else:v.append(u)
 n=len(c)
 if n<21:return None
 p,q=c[-20:],c[-60:];d,e=c[-1]/c[-21]-1.,(c[-1]/c[-61]-1.)if n>=61 else None;k,o,s=_ols(p);x,y=min(q),max(q);w=max(0.,min(1.,(c[-1]-x)/(y-x)if y>x else .5));g,l=sum(max(0.,c[i]-c[i-1])for i in range(n-20,n)),sum(max(0.,c[i-1]-c[i])for i in range(n-20,n));m=(g-l)/(g+l)if g+l>1e-18 else 0.;a=z=None
 if h and len(v)==n:
  a=_pr(p,[math.log1p(u)for u in v[-20:]]);r=[abs(c[i]/c[i-1]-1.)*v[i]for i in range(n-20,n)];u=sum(r)/20.
  if u>1e-18 and _f(j:=_q(sum((t-u)**2 for t in r)/20.)/u):z=round(min(10.,j),3)
 t=_Q[1];f=(t[0]if a is not None and a>=.2 else t[1])if k and k>0 and o is not None and o>=.7 else t[2]if w>=.9 and a is not None and a<=-.15 else t[3]if s is not None and s>=.08 and w>=.9 else t[4]if d<=-.1 and w<=.25 else t[5];return{k:u for k,u in zip(_KA,(round(d,4),None if o is None else round(o,3),round(w,3),round(m,3),f,round(e,4)if e is not None and _f(e)else None,None if a is None else round(a,3),z))if u is not None}
def signal_ic_analysis(p,l):
 a,b=_cm(p),_cm(l);k=sorted(set(a)&set(b));n=len(k)
 if n<3:return dict(zip(_KI,(n,None,None)))
 x,y=[a[s]for s in k],[b[s]for s in k];u,v=_pr(x,y),_pr(_ar(x),_ar(y));return dict(zip(_KI,(n,None if u is None else round(u,4),None if v is None else round(v,4))))
def icir_summary(s):
 if not _i(s,(list,tuple))or len(x:=[v for u in s if(v:=_F(u))is not None and-1.<=v<=1.])<2:return None
 n=len(x);m=sum(x)/n;d=_q(sum((u-m)**2 for u in x)/(n-1));r=m/d if d>1e-12 else None;return dict(zip(_KR,(n,_r0(m),round(d,4),_r0(r)if r is not None and _f(r)else None,round(sum(u>0. for u in x)/n,4))))
def drawdown_recovery_stats(s):
 if not _i(s,(list,tuple))or len(x:=[v for u in s if(v:=_P(u))])<2:return None
 n,p,m,d,q,w,t=len(x),0.,0.,0.,0.,0,0
 for u in x:
  if u>=p:p,d,w=u,0.,0
  else:d=u/p-1.;q+=d*d;w+=1;m=min(m,d);t=max(t,w)
 return dict(zip(_KD,(n,_r0(m),_r0(d),t,w,_r0(_q(q/n)))))
def _ld(r):
 e=p=0.;l,d=[],[]
 for u in r:x=math.log1p(u);l.append(x);e+=x;p=max(p,e);d.append(math.expm1(e-p))
 return e,l,d
def risk_analysis(r,n_periods=252,mode="product"):
 x=[v for u in(r or())if(v:=_F(u))is not None];n=len(x);e=dict(zip(_KX,(n,*(None,)*6)))
 if n<2 or not _oi(n_periods,1):return e
 if mode not in("product","sum"):raise ValueError(_Q[4]+str(mode))
 w,s=sum(u>0. for u in x)/n,_q(n_periods)
 if mode=="sum":
  m=sum(x)/n;d=_q(sum((u-m)**2 for u in x)/(n-1));a,v,c,p,k=m*n_periods,d*s,0.,0.,0.
  for u in x:c+=u;p=max(p,c);k=min(k,c-p)
 else:
  if any(u<=-1. for u in x):return{**e,_KX[4]:-1.,_KX[6]:round(w,4)}
  g,l,y=_ld(x);k=min(y);b=g/n;m=math.expm1(b)if b<700. else math.inf;d=_q(sum((u-b)**2 for u in l)/(n-1));h=b*n_periods;a,v=math.expm1(h)if h<700. else math.inf,d*s
 i=m/d*s if d>1e-12 else None;o=a/abs(k)if k<-1e-12 else None;f=lambda u,j:round(u,j)if u is not None and _f(u)else None;return dict(zip(_KX,(n,f(a,4),f(v,4),f(i,3),f(k,4),f(o,3),round(w,4))))
def tail_risk_metrics(r,n_trials=12):
 if not _i(r,(list,tuple))or not _oi(n_trials,1)or len(x:=[v for u in r if(v:=_F(u))is not None and v>-1.])<10:return None
 n=len(x);a=.05*n;k=int(a);e=lambda z:(_s(z[:k])+(a-k)*z[k])/a;_,_,d=_ld(x);m=_s(x)/n;v=_q(_s(min(u,0.)**2 for u in x)/n*252.);o=_r0(m*252./v)if v>1e-12 and _f(m*252./v)else None;y=[u-m for u in x];w=_s(u*u for u in y)/n;p=None
 if w>1e-24:
  s=_q(w);h,b,c=m/s,_s(u**3 for u in y)/n/(w*s),_s(u**4 for u in y)/n/(w*w)
  if(g:=1.-b*h+(c-1.)*.25*h*h)>1e-12:
   t=0. if n_trials<=1 else((1.-_GE)*_ND.inv_cdf(1.-1./n_trials)+_GE*_ND.inv_cdf(1.-1./(n_trials*math.e)))/_q(n-1)
   if _f(z:=(h-t)*_q((n-1)/g)):p=_r0(.5*math.erfc(-z/_q(2.)))
 return dict(zip(_KT,(n,_r0(e(sorted(x))),_r0(e(sorted(d))),o,_r0(_q(_s(u*u for u in d)/n)),p)))
def topk_dropout_plan(c,r,*,topk=20,n_drop=3,hold_thresh=5,held_days=None,hard_exit=None):
 for a,v in zip(_Q[15],(topk,n_drop,hold_thresh)):
  if not _oi(v):raise ValueError(a+_Q[5])
 h={str(s).upper()for s in(hard_exit or())};u=list(dict.fromkeys(w for s in(r or())if(w:=str(s).upper())not in h));p={s:i for i,s in enumerate(u)};l=list(dict.fromkeys(str(s).upper()for s in(c or())));m={str(k).upper():v for k,v in(held_days or{}).items()if _oi(v,-10**9)};f=[s for s in l if s in h or s not in p];v=sorted((s for s in l if s in p),key=p.__getitem__);y=[s for s in u if s not in set(v)];t,d=min(topk,len(u)),[]
 if len(v)>t:d,v=v[t:],v[:t]
 q=max(0,t-len(v));w,k,b,x=0,list(v),list(y[:q]),y[q:]
 for s in[z for z in reversed(v)if m.get(z,hold_thresh)>=hold_thresh]:
  if w>=n_drop or not x or p[x[0]]>=p[s]:break
  k.remove(s);d.append(s);b.append(x[0]);x=x[1:];w+=1
 return dict(zip(_KK,(sorted(k+b,key=p.__getitem__)[:t],f,d,b,w,round((len(f)+len(d))/max(1,t)if c else 0.,4))))
def reverse_dcf_implied_growth(e,wacc=0.10,g_term=0.03,years=5):
 m,r,t=_P(e),_F(wacc),_F(g_term)
 if not m or not(.5<=m<=500.)or r is None or t is None or r<=0. or r<=t or t<=-.5 or not _oi(years,1)or years>15:return None
 i,k=1./(1.+r),(1.+t)/(r-t)
 def f(g):
  q,p,d,c=(1.+g)*i,0.,0.,1.
  for j in range(1,years+1):d+=j*c;c*=q;p+=c
  return p+c*k,(d+(years*(c/q)*k if q>0. else 0.))*i
 a,b=-.5,1.5
 if m<f(a)[0]or m>f(b)[0]:return None
 x=.5*(a+b)
 for _ in range(24):
  y,z=f(x);d=y-m
  if abs(d)<=1e-11:break
  a,b=(x,b)if d<0. else(a,x);u=x-d/z if z>1e-15 else .5*(a+b);x=u if a<u<b else .5*(a+b)
  if b-a<=1e-10:break
 s=_r0(x);return s if _f(s)else None
def forensic_quality_score(m):
 if not _i(m,dict)or not m or m.get(_Q[16])is True:return None
 g=lambda*k:next((v for s in k if(v:=_F(m.get(s)))is not None),None);a,b,c,d,e,f,h,j,k,l,o,p,q,r,s,t,u,v,w,x,y,z=(g(*n)for n in _Q[6]);i=[B for A,B in((1,a>0.)if a is not None else(1,c>0.)if c is not None else(d is not None,bool(d and d>0.)),(1,h>0.)if h is not None else(1,j>0.)if j is not None else(f is not None,bool(f and f>0.)),(1,k>=.8)if k is not None else(1,f>d)if f is not None and d is not None else(l is not None,l is not None and l<=.05),(1,p>0.)if p is not None else(o is not None,bool(o and o>=.35)),(1,r>0.)if r is not None else(q is not None,bool(q and q>=.10)),(1,u<=0.)if u is not None else(1,s>=0.)if s is not None else(t is not None,t is not None and t<=1.5),(1,w>0.)if w is not None else(1,v>=5. or bool(s and s>0. and(e is None or e>0.)))if v is not None else(s is not None and s>=0.,True),(x is not None or y is not None,bool(x and x>0.)or(y is not None and y<=.02)),(1,z>0. or bool(b and b>=.15))if z is not None else(a is not None or b is not None,bool(a and a>=.15)or bool(b and b>=.15)),)if A]
 if(n:=len(i))<4:return None
 C=sum(1 for D in i if D);E,G=C/n,_Q[2];return{"f":C,"n":n,"grade":G[0]if E>=.78 else G[1]if E>=.56 else G[2]if E>=.34 else G[3]}
def committee_synthesis(a,b,q,d,hv60=None,veto=False):
 h=_P(hv60);h=None if h and h>=10. else h;c=_Q[3];r=None if h is None else(c[0]if h<.25 else c[1]if h<.45 else c[2]if h<.7 else c[3])
 if veto:return{"v":0,"t":4,"cv":c[4],"rt":c[5]}
 l=[x for x in(a,b,q,d)if _i(x,bool)];t=len(l)
 if t<2:return{"v":0,"t":0,"cv":None,"rt":r}if r else None
 v=sum(l);s=c[6]if a is False and v>=t-1 else(c[7]if t==4 else c[8])if v==t else c[9]if v>=t-1 and v>=2 else c[10]if v*2>=t else c[11];return{"v":v,"t":t,"cv":f"{s} {v}/{t}","rt":r}
