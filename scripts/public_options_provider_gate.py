from __future__ import annotations;import core_primitives as cp;_PC=cp.py_cat();_9=_PC['qt_pg'];A0,A2,A3,A5,A6,A7,A8,A9,AA,AB=_9[:10];_8=lambda i,*a:_9[i].format(*a);_Q,_c,_d,_f,_k,_o,_p,_t,_u,_aA,_aB,_aD,_aE,_aG,_aH,_aI,_aJ,_aK,_aL,_aM,_aN,_aO,_aP,_aQ,_aR,_aS,_aT,_aU,_aV,_aW,_aX,_aY,_aZ,_aa,_ab,_ac,_ad,_ae,_af,_ah,_ai,_aj,_ak,_al,_am,_an,_ao,_ap,_aq,_ar,_as,_at,_au,_av,_aw,_ax,_ay,_az,_bA,_bB,_bC,_bD,_bE,_bF,_bG,_bH,_bI,_bJ,_bK,_bL,_bN,_bO,_bP,_bQ,_bR,_bS,_bT,_bU,_bV,_bW,_bX,_bY,_bZ,_ba,_bb,_be,_bf,_bg,_bh,_bi,_bj,_bk,_bl,_bm,_bo,_bp,_bq,_br,_bs,_bt,_bu,_bv,_bx,_by,_bz,_cA,_cB,_cC,_cE,_cF,_cJ,_cK,_cL,_cN,_cO,_cP,_cR,_cS,_cT,_cU,_cV,_cW,_cY,_cZ,_ca,_cd,_ce,_cf,_ci,_cj,_cl,_cp,_cq,_cr,_cs,_ct,_cu,_cv,_cw,_cx,_cy,_db,_dc,_dd,_de=_PC['qt_pg0'];import copy,hashlib,json,math,os,re,tomllib;from dataclasses import dataclass;from datetime import date,datetime,timedelta,timezone;from decimal import Decimal,ROUND_CEILING,ROUND_FLOOR;from pathlib import Path;from urllib.parse import parse_qsl,urlsplit;ROOT=Path(__file__).resolve().parents[1];_ag,_bd,_bn,_cz,_dt,_gk,_kg,_rd=timezone.utc,cp.parse_iso_day,re.compile,math.isfinite,cp.try_call,cp.utc_now,cp.atomic_write_bytes,re.fullmatch;_d9=_bU;_y=set(_9[183].split());OPERATOR_ACCEPTED_STATUS=_bY;_K=_ay;_z={_bB,_as,_aE,_aW,_bY};_b5={_9[202],_az,_ay,_aa};_i={_9[160],_9[192],_9[207],_9[286]};_v={_9[299]:{_d:{_av:_9[95],_ae:_9[21],_aw:_d9},_Q:frozenset({(_u,_bg,_aI,_aG,_aB),(_u,_bg,_aI,_bz,_aB)})},_9[199]:{_d:{_av:_9[96],_ae:_9[22],_aw:_d9},_Q:frozenset({('SE',_cy,_aI,_aG,_aB)})},_9[200]:{_d:{_av:_9[97],_ae:_9[23],_aw:_d9},_Q:frozenset({(_u,_bg,_aI,_aG,_aB)})}};_j={_az,_K};_b7={_p,_ar,_d};_i0={_af,_ad,_aL,_aq,_ap};CARRIED_QUOTE_BASIS=_bz;_b6={_aI};_e3={_aG,_bz};_a5={_aB};_k0=_bn(_9[141]);_h3=_ab,_af,_ad,_aL,_aq,_ap;OPTION_RIGHTS_NOT_ADMITTED=_9[100];OPTION_RIGHTS_UNAVAILABLE_ZH=_9[330];_h6=frozenset(s for s in cp.markets_registry()if s);PublicOptionsProviderError=type(_9[111],(ValueError,),{});MarketProductValidationError=type(_9[92],(Exception,),{});_try=_dt;_j6=Decimal('0.01');_j3=_bn(_9[139]);req=cp.req;_req=lambda cond,code:cp.req(cond,code,MarketProductValidationError);is_finite=finite=lambda value:not isinstance(value,bool)and isinstance(value,(int,float))and _try(lambda:_cz(value),False,(OverflowError,ValueError,TypeError));is_positive=positive=lambda value:is_finite(value)and value>0;is_two_sided,_e2,cent_exact=lambda bid,ask:is_positive(bid)and is_positive(ask)and bid<=ask,lambda row:isinstance(row,dict)and is_positive(row.get(_c))and is_two_sided(row.get(_o),row.get(_k)),lambda strike:is_positive(strike)and strike==round(strike,2);_i5=lambda a,d,c=ValueError:b if not isinstance(a,bool)and isinstance(a,(int,float))and(b:=_try(lambda:float(a),None,(OverflowError,ValueError,TypeError)))is not None and _cz(b)else req(False,_8(127,d),c);_0=isinstance
def parse_float(value,*,strip_commas=False):return None if value is None or _0(value,bool)or value==''else n if(n:=_try(lambda:(float(t)if(t:=str(value).replace(',','').strip())else None)if strip_commas else float(value),None,(TypeError,ValueError,OverflowError)))is not None and _cz(n)else None
def parse_int(value):return int(n)if(n:=parse_float(value,strip_commas=True))is not None else None
def _f4(g,f,a,*,k,c=_j6):
 if not(is_positive(g)and is_positive(f)and is_finite(a)and a>=0 and g<=f and c>0):return
 e=Decimal(str(g));i=Decimal(str(f));h=Decimal(str(a)).quantize(Decimal(_9[20]));j=(e+i)/2;d=(j/c).to_integral_value(rounding=ROUND_FLOOR)*c;b=(e/c).to_integral_value(rounding=ROUND_CEILING)*c;return None if b>d else float(min(d,max(b,(max(e,min(j,h))/c).to_integral_value(rounding=ROUND_CEILING if k else ROUND_FLOOR)*c)).quantize(c))
quote_limit_price=lambda bid,ask,*,buy=False,tick='0.01':bid if not buy and ask is None else ask if buy and bid is None else(lambda r:max(bid,min(ask,r))if buy else min(ask,max(bid,r)))(float(((Decimal(str(bid))+Decimal(str(ask)))/2).quantize(Decimal(tick),rounding=ROUND_CEILING if buy else ROUND_FLOOR)));utc_now=lambda:_gk(floor_sec=True);iso_utc=cp.utc_iso;parse_utc_instant=lambda stamp:datetime.strptime(stamp[:19],_cj).replace(tzinfo=_ag);sha256_text=cp.sha256_hex;iso_date=lambda value:_bd(value)if _0(value,str)and _j3.fullmatch(value)is not None else None;atomic_write_bytes=lambda path,data:_kg(path,data,fsync_dir=False);atomic_write_json=lambda path,value,*,indent=None,default=None,ensure_ascii=False,allow_nan=True,separators=None,mkstemp_fsync=False:_kg(path,(json.dumps(value,ensure_ascii=ensure_ascii,indent=indent,default=default,allow_nan=allow_nan,separators=separators)+('\n'if mkstemp_fsync else'')).encode(),fsync_dir=mkstemp_fsync);health_entry=lambda venue,underlying,cycle,status,*,expiry=None,read=False,two_sided=False,**extra:{_ad:venue,_9[289]:underlying,A8:expiry,'cycle':cycle,_9[279]:status,'read':read,_9[287]:two_sided,**extra};WEEKLY_DTE_BUCKET=0,14;MONTHLY_DTE_BUCKET=0,60;_l=_9[128];_e=_9[69];_i7=_l,_e;_c5=1;MIDDLE_DELTA=.25;_g4=1.025;CONSERVATIVE_DELTA_BAND=.2,.3;PROTECTIVE_PUT_DELTA=.15;PROTECTIVE_PUT_DELTA_BAND=.05,.25;_R=5e-4;_f5=_ax,_t;_c7=_9[56];_g5='NEXT';_m={_u:16*60,_aR:17*60+30,A5:13*60+30};_T=9*60+30;effective_days=lambda dte:max(int(dte),_c5);_nth_weekday=lambda year,month,weekday,nth:(lambda a:a+timedelta(days=(weekday-a.weekday())%7+7*(nth-1)))(date(year,month,1))if nth>0 else(lambda b:b-timedelta(days=(b.weekday()-weekday)%7))(date(year+(month==12),month%12+1,1)-timedelta(days=1));third_friday,_i6,weekly_window_end=lambda y,m:_nth_weekday(y,m,4,3),lambda day:day+timedelta(days=6-day.weekday()),lambda as_of:_i6(as_of)+timedelta(days=7);_g1=lambda a,b:(-4 if datetime.combine(_nth_weekday(a.year,3,6,2),datetime.min.time(),_ag)+timedelta(hours=7)<=a<datetime.combine(_nth_weekday(a.year,11,6,1),datetime.min.time(),_ag)+timedelta(hours=6)else-5)if b==_u else(2 if datetime.combine(_nth_weekday(a.year,3,6,-1),datetime.min.time(),_ag)+timedelta(hours=1)<=a<datetime.combine(_nth_weekday(a.year,10,6,-1),datetime.min.time(),_ag)+timedelta(hours=1)else 1)if b==_aR else 8 if b==A5 else req(False,_8(129,b))
def _b0(a,c):req(a.tzinfo is not None,_9[93]);b=a.astimezone(_ag);return(b+timedelta(hours=_g1(b,c))).replace(tzinfo=None)
exchange_date=lambda now_utc,venue:_b0(now_utc,venue).date()
def _close(d,v):
 return _m[v]if v!=_u else 0 if d.weekday()>4 or d in cp._us_holidays(d.year)else 780 if(d.month,d.day)in((7,3),(12,24))or d==_nth_weekday(d.year,11,3,4)+timedelta(1)else _m[v]
def expiry_day_open(now_utc,venue):return(a:=_b0(now_utc,venue)).hour*60+a.minute<_close(a.date(),venue)
def us_regular_session_open(now_utc):return(a:=_b0(now_utc,_u)).weekday()<5 and _T<=a.hour*60+a.minute<_close(a.date(),_u)
@dataclass(frozen=True)
class WeeklyChoice:expiry:date;week:str
def select_weekly_expiry(expiries,as_of,*,expiry_day_open_now=True):a=_i6(as_of);b=[d for d in sorted({d for d in expiries if _0(d,date)},reverse=True)if d>as_of or d==as_of and expiry_day_open_now];return next((WeeklyChoice(d,w)for e,w in((a,_c7),(a+timedelta(days=7),_g5))for d in b if d<=e),None)
@dataclass(frozen=True)
class MonthlyChoice:expiry:date;rule:str
def select_monthly(expiries,as_of,*,expiry_day_open_now=True,verified_monthly_expiries=(),venue=_u):f={d for d in expiries if _0(d,date)and not _0(d,datetime)};e=set(verified_monthly_expiries);return next((MonthlyChoice(a,_e if c else _l)if(a-as_of).days<=MONTHLY_DTE_BUCKET[1]and a in f else None for g in range(4)for h,i in[divmod(as_of.year*12+as_of.month-1+g,12)]for b in[third_friday(h,i+1)]for c in[[d for d in e if b-timedelta(days=4)<=d<b]or[b-timedelta(1)]*(b not in f and not _close(b,venue))]for a in[max(c)if c else b]if a>=as_of and(a!=as_of or expiry_day_open_now)),None)
_h7=lambda a,b:None if a<b or a>weekly_window_end(b)else _c7 if a<=_i6(b)else _g5
def pick_middle(candidates,high_strike,balanced_strike,spot):return None if not(a:=[r for r in candidates if balanced_strike<r[_c]<high_strike])else min(a,key=lambda r:(abs(r[_ai]-MIDDLE_DELTA),-r[_c]))if all(r.get(_ai)is not None for r in a)else min(a,key=lambda r:(abs(r[_c]/spot-_g4),-r[_c]))
_j8=.04;_r=is_finite;_M=is_positive;_k3=lambda a:.5*math.erfc(-a/math.sqrt(2))
def _k5(f,a,c,g,d):
 if not all(_M(v)for v in(f,a,c,g))or not _r(d):return
 try:b,e=g*math.sqrt(c),a*math.exp(-d*c);h=(math.log(f)-math.log(a)+d*c)/b+b/2 if _M(b)and _r(e)else math.nan;i=h-b;return None if math.isnan(h)or math.isnan(i)else(h,i,e)
 except(ValueError,OverflowError,ZeroDivisionError):return
_g8=lambda s,a,q:s*math.exp(-q*a)if q and _r(q)and _M(s)and _M(a)else s
def bs_call_delta(spot,strike,years,vol,rate=_j8,digits=3,q=0.):
 if(a:=_k5(_g8(spot,years,q),strike,years,vol,rate))is None:return
 d=_k3(a[0])*(math.exp(-q*years)if q else 1.);return d if digits is None else round(d,digits)
def _i3(a,c,d,g,f,i,q=0.):
 if not all(_M(v)for v in(a,c,d))or not _r(g)or g<0 or not _r(f)or not _r(q):return
 a=_g8(a,d,q)
 try:
  if g==0:b=c*math.exp(-f*d);return max(b-a if i else a-b,0.)if _r(b)else None
  if(h:=_k5(a,c,d,g,f))is None:return
  m,n,b=h;e=b*_k3(-n)-a*_k3(-m)if i else a*_k3(m)-b*_k3(n);return max(e,0.)if _r(e)else None
 except(ValueError,OverflowError):return
bs_call_price=lambda s,k,y,v,r=_j8,q=0.:_i3(s,k,y,v,r,False,q);bs_put_price=lambda s,k,y,v,r=_j8,q=0.:_i3(s,k,y,v,r,True,q)
def bs_greeks(s,k,t,v,is_put=False,r=.042,q=0.):
 if not all(_M(x)for x in(s,k,t,v))or not(_r(r)and _r(q)):return
 u=math.sqrt(t);w=v*u
 if w<1e-4:return
 try:
  a,b=math.exp(-q*t),math.exp(-r*t);c=(math.log(s/k)+(r-q+.5*v*v)*t)/w;d=c-w;p=math.exp(-.5*c*c)/math.sqrt(2.*math.pi)
  if is_put:e,f=_k3(-c),_k3(-d);x,y,z=k*b*f-s*a*e,-a*e,-(s*a*p*v)/(2.*u)+r*k*b*f-q*s*a*e
  else:e,f=_k3(c),_k3(d);x,y,z=s*a*e-k*b*f,a*e,-(s*a*p*v)/(2.*u)-r*k*b*f+q*s*a*e
  o={'price':max(x,0.),'delta':y,'gamma':(a*p)/(s*w),_9[284]:z/365.,'vega':s*a*p*u*.01};return o if all(_cz(m)for m in o.values())else None
 except(ValueError,OverflowError,ZeroDivisionError):return
def _j9(b,e,c,d,j,f=_j8,q=0.):
 if not _r(b)or b<0 or not all(_M(v)for v in(e,c,d))or not _r(f)or not _r(q):return
 e=_g8(e,d,q);g=_i3(e,c,d,0.,f,j);i=_dt(lambda:c*math.exp(-f*d)if j else e,None,(ValueError,OverflowError))
 if g is None or not _r(i)or b<g or b>=i:return
 if b==g:return 0.
 h=0.;a=math.inf;x=max(math.sqrt(2*math.pi/d)*b/e,math.sqrt(2*abs(math.log(e/c)+f*d)/d))
 for _ in range(200):
  if not h<x<a:x=h/2+a/2 if a<math.inf else max(2*h,1.)
  if x in(h,a)or not _cz(x):break
  if(k:=_k5(e,c,d,x,f))is None:return
  if(n:=max(k[2]*_k3(-k[1])-e*_k3(-k[0])if j else e*_k3(k[0])-k[2]*_k3(k[1]),0.))==b:break
  if n<b:h=x
  else:a=x
  if(v:=e*math.exp(-k[0]*k[0]/2)*math.sqrt(d/(2*math.pi)))<=1e-300:x=h/2+a/2 if a<math.inf else 2*x;continue
  s=(n-b)/v;t=1-s*k[0]*k[1]/(2*x);y=x-(s/t if t>.5 else s)
  if abs(y-x)<=1e-9*x:x=y if h<y<a else x;break
  x=y
 return x if _M(x)and _cz(x)else None
implied_vol=lambda p,s,k,y:_j9(p,s,k,y,False);_Z=lambda p,s,k,y:_j9(p,s,k,y,True);_d1=lambda history:(history[_aU],history[_aV])if _0(history,dict)and _r(history.get(_aY))and(history[_aY]==61)and _r(history.get(_aU))and _r(history.get(_aV))and(min(history[_aU],history[_aV])>=0)else None;DELTA_UNCERTAINTY_TRIGGER=.1;_j7={A3:_bf,_cC:_aQ,A2:_ax,_t:_t};_d0=_9[60];_E=_9[59];_b1=_9[336];_e5=_9[337];_k4=lambda b,a:a is not None and a[0]-1e-06<=round(b,4)<=a[1]+1e-06;_k1=_bn(_9[62]);_e9=lambda a:_0(a,str)and a.startswith('E1|');_h0=lambda a,history:_b4(a)is not None;cycle_model_wire=lambda calls,puts,call_chosen,put_chosen:_8(63,_d4(calls,call_chosen),_d4(puts,put_chosen));_k6=lambda a,b,put:a[_aH]<=b[_aH]+1e-12 if put else a[_aH]>=b[_aH]-1e-12;_entry=lambda row,*,mode,sigma,bounds,exact:{_c:row[_c],_o:row[_o],_k:row[_k],'mode':mode,'sigma':sigma,_9[188]:bounds[0],_9[187]:bounds[1],_aH:exact};_j5=lambda c,b,a,sigma:{**c,_ai:round(b,3),_aH:b,_aA:a,_f:None if a in(_t,_aQ)else round(sigma,4)if sigma is not None else None}
def _U(d,e,b,g):f=_Z if g else implied_vol;c=f(d[_o],e,d[_c],b);a=f(d[_k],e,d[_c],b);return(c,a)if c is not None and a is not None and finite(c)and positive(a)and(0<=c<=a)else None
_g7=lambda d,a,c,b,e:(1-v if e and v is not None else v)if(v:=bs_call_delta(d,a,c,b,digits=None))is not None else None
def quote_delta_uncertainty(row,spot,dte,*,put,iv=0):
 if not _e2(row)or not positive(spot)or not finite(dte)or dte<0 or(d:=max(dte,1)/365,a:=_U(row,spot,d,put)if iv==0 else iv)[1]is None:return
 c,b=(_g7(spot,row[_c],d,e,put)for e in a);return abs(b-c)if finite(c)and finite(b)else None
_g2=lambda e,b,c,*,d:(a:=quote_delta_uncertainty(e,b,c,put=d))is not None and a>DELTA_UNCERTAINTY_TRIGGER;_j1=lambda b,a:None if not finite(v:=b.get(_ai))or not-1<=v<=1 else-v if a and v<0 else v if not a and v>=0 else None;_e1=lambda d,b,c:None if not positive(a:=d.get(_c))or(a>=b if c else a<=b)else _8(306,'Put'if c else'Call') if not _e2(d)else _8(305,'Put'if c else'Call') if round(a,2)!=a else None
def _i1(g,f,d):
 a=sorted(g,key=lambda r:(r[_c],r[_o],r[_k]))
 if not a or not any(r[_bi]for r in a):return a
 e=[r for r in a if not r[_bi]];b=[]
 for c in a:
  if c[_bi]and(b and not _k6(b[-1],c,f)or(h:=next((r for r in e if r[_c]>c[_c]),None))is not None and not _k6(c,h,f)):d.append({_c:c[_c],_ah:_d0})
  else:b.append(c)
 return b
def calculate_side(rows,spot,dte,history,*,put=False,cent_exact_only=True):
 g='puts'if put else'calls';a=[];b=[]
 for l in rows:
  x=None if not cent_exact_only and(n:=_e1(l,spot,put))is not None and _9[329] in n else _e1(l,spot,put)
  if x is not None:a.append({_c:l.get(_c)if positive(l.get(_c))else None,_ah:x})
  elif _e2(l)and(spot/3<l[_c]<spot if put else spot<l[_c]<3*spot)and(not cent_exact_only or round(l[_c],2)==l[_c]):b.append(l)
 if not b:return{_bE:g,_bm:None,_bp:[],_bF:a,_ah:_9[332]}
 if not positive(spot)or not finite(dte)or dte<0:return{_bE:g,_bm:_ax,_bp:[],_bF:a,_ah:_9[335]}
 k=max(dte,1)/365;z=_Z if put else implied_vol;e=[];q=[(r,i,(d:=quote_delta_uncertainty(r,spot,dte,put=put,iv=i))is not None and d>DELTA_UNCERTAINTY_TRIGGER,d)for r in b for i in[_U(r,spot,k,put)]];s=[w for*_,w,d in q if d is not None];h=_t if s and all(s)else _ax
 if h==_ax:a.extend({_c:r[_c],_ah:_e5}for r,_,w,_ in q if w);q=[x for x in q if not x[2]]
 if h==_t and(u:=_d1(history))is None:return{_bE:g,_bm:h,_bp:[],_bF:a,_ah:_E}
 for c,i,w,_ in q:
  j=p=o=f=None;m=''
  if h==_t:
   if i is None or not positive(j:=max(p:=i[0],min(o:=i[1],max(*u)))):a.append({_c:c[_c],_ah:_b1});continue
   m=_t;f=_g7(spot,c[_c],k,j,put)
  else:
   if i is None:a.append({_c:c[_c],_ah:_b1});continue
   p,o=i
   if(t:=positive(c.get(_f)))and _k4(c[_f],i)and(A:=_g7(spot,c[_c],k,c[_f],put))is not None:j=c[_f];m=A3;f=A
   elif not t and(v:=_j1(c,put))is not None:f=v;m=_cC
   elif positive(j:=z((c[_o]+c[_k])/2,spot,c[_c],k)):f=_g7(spot,c[_c],k,j,put);m=A2
  if f is None or not finite(f)or not 0<=f<=1:a.append({_c:c[_c],_ah:_9[334]})
  elif h==_t and _G(c,spot,dte,j,f=put,d=False)is None:a.append({_c:c[_c],_ah:_9[333]})
  else:e.append({**_j5(c,f,_j7[m],j),_bi:w,_bR:_entry(c,mode=m,sigma=j,bounds=(p,o),exact=f)})
 e=_i1(e,put,a);return{_bE:g,_bm:h,_bp:e,_bF:a,_ah:None if e else _E if h==_t and history is None else _9[331]}
_d4=lambda a,c:f"{ {'QUOTE_IMPLIED':'Q','HISTORICAL_VOL':'H',None:'-'}[a['basis']]},{len(a['skipped'])},{(str(b)if(b:=next((x['strike']for x in a['skipped']if x['reason']==_d0),None))is not None else'-')}"
def _b4(b):
 if not _e9(b)or len(b)>100 or _k1.fullmatch(b)is None:return
 f={}
 for e,g in zip(('calls','puts'),b.split('|')[1:]):
  c,d,a=g.split(',');n,h=int(d),None if a=='-'else float(a)
  if n>100000 or a!='-'and n==0 or h is not None and not positive(h):return
  f[e]=({'Q':_ax,'H':_t,'-':None}[c],n,h)
 return f
_G=lambda b,c,e,a,*,f,d:((r if d or r is None or(b[_k]-b[_o])/((b[_k]+b[_o])/2)<=.4 else b[_o])if finite(g:=(bs_put_price if f else bs_call_price)(c,b[_c],max(e,1)/365,a))and(r:=_f4(b[_o],b[_k],g,k=d),1)else None)if _e2(b)and positive(c)and positive(a)else None;limit_from_computed=lambda row,spot,dte,*,put=False,buy=False:_G(row,spot,dte,row[_bR].get('sigma')if _0(row.get(_bR),dict)else None,f=put,d=buy)if row.get(_aA)==_t else None
def _V(a,p,m,e,l,*,j,q=False,h=None):
 if not _0(a,dict)or not _e2(a)or not positive(e)or not finite(l)or l<0 or(n:=_b4(p))is None or not finite(g:=a.get(_ai))or not 0<=g<=1:return False
 k=n['puts'if j else'calls'][0];c=a.get(_aA);f=max(l,1)/365;d=None;b=None
 if k==_t:
  if(o:=_d1(m))is None or c!=_t or(i:=_U(a,e,f,j))is None or not positive(d:=min(i[1],max(*o,i[0])))or _f in a and a[_f]is not None:return False
  if _aX in a and((r:=_G(a,e,l,d,f=j,d=q))is None or not finite(a.get(_aX))or abs(a[_aX]-r)>1e-08):return False
  b=_g7(e,a[_c],f,d,j)
 elif k==_ax and not _g2(a,e,l,d=j)and c in(_ax,_bf,_aQ):
  if c==_aQ:
   if _f in a and a[_f]is not None:return False
   b=g
  elif c==_bf:
   if _f in a and positive(a[_f]):
    if not _k4(a[_f],_U(a,e,f,j)):return False
    d=a[_f]
   else:b=g
  elif not positive(d:=(_Z if j else implied_vol)((a[_o]+a[_k])/2,e,a[_c],f))or _f in a and(not finite(a[_f])or abs(a[_f]-round(d,4))>5e-05+1e-12):return False
  b=_g7(e,a[_c],f,d,j)if d is not None else b
 else:return False
 return b is not None and finite(b)and abs(g-b)<=5e-4+1e-12 and(h is None or _0(h,(tuple,list))and len(h)==2 and 0<=h[0]<=b<=h[1]<=1)
_k7=frozenset(tuple(_9[285].split()));_j4=frozenset(_9[224].split());_k2={'USD':_u,'SEK':_aR};_j2=lambda c,b,a:_0(c,str)and _rd(_9[138],c)is not None and'..'not in c and _0(b,str)and b in _k2 and type(a)is date
def _source_url(v,t):
 if not _0(v,str)or any(ord(c)<=32 or ord(c)==127 or c.isspace()for c in v)or'\\'in v or'#'in v or not re.match(_9[143],v):return False
 try:p=urlsplit(v);return p.scheme=='https'and p.netloc in(_9[249],_9[250])and p.path==_9[19]+t and all(k in _j4 for k,_ in parse_qsl(p.query,keep_blank_values=True))
 except ValueError:return False
def valid_historical_volatility(value,ticker,currency,capture_date):
 if(not _j2(ticker,currency,capture_date)or not _0(value,dict)or value.keys()!=_k7)or(value[_bH]!=ticker or value[_am]!=currency or any(not is_finite(value[k])or value[k]<0 for k in(_aU,_aV))or not is_finite(value[_aY])or value[_aY]!=61 or value[_cT]!=_cA or not _source_url(value[_dc],ticker)or not _0(value[_cf],str)or _rd(_9[137],value[_cf])is None):return False
 a,b,c=(iso_date(value[k])for k in(_dd,_de,_bk));return not any(d is None or d.weekday()>=5 for d in(a,b,c))and b<a<c and 1<=(capture_date-c).days<=7 and 20<=(c-a).days<=47 and 60<=(c-b).days<=127
_i4=cp._no_dup_pairs
def from_yahoo_chart(raw,ticker,currency,capture_date,source_url):
 if not _j2(ticker,currency,capture_date)or not _source_url(source_url,ticker)or not _0(raw,bytes)or not raw or len(raw)>8*1024*1024:return
 try:
  k=json.loads(raw,object_pairs_hook=_i4);m=k.get('chart')if _0(k,dict)else None;f=m.get(_9[252])if _0(m,dict)and m.get('error')is None else None;e=f[0]if _0(f,list)and len(f)==1 and _0(f[0],dict)else None;j=e.get('meta')if e else None
  if not _0(j,dict)or j.get(_9[283])!=ticker or j.get(_am)!=currency or j.get(_9[185])not in(_9[64],'ETF')or j.get(_9[164])!='1d':return
  o=(e.get(_cN)or{}).get(A7)if _0(e.get(_cN),dict)else None;h=o[0].get(A7)if _0(o,list)and len(o)==1 and _0(o[0],dict)else None;g=e.get(_bI)
  if not _0(h,list)or not _0(g,list)or len(g)!=len(h)or not 1<=len(g)<=4096:return
  a=[];b=None
  for i,q in zip(g,h):
   if not is_finite(i):return
   if(s:=exchange_date(datetime.fromtimestamp(i,_ag),_k2[currency]))>=capture_date:continue
   if s.weekday()>=5 or b is not None and i<=b or a and s<=a[-1][0]:return
   b=i;a.append((s,q))
  while a and a[-1][1]is None:a.pop()
  if sum(c is None for _,c in a[-63:])<=2:a=[r for r in a if r[1]is not None]
  if len(a)<61 or any(not is_finite(c)or c<=0 for _,c in a[-61:]):return
  d=a[-61:];n=[c for _,c in d];l=[math.log(r)if _cz(r:=c/p)and r>0 else math.log(c)-math.log(p)for p,c in zip(n,n[1:])];t=lambda w:math.sqrt(math.fsum((v-math.fsum(l[-w:])/w)**2 for v in l[-w:])/(w-1))*math.sqrt(252);u={_bH:ticker,_am:currency,_aU:t(20),_aV:t(60),_aY:61,_dd:d[-21][0].isoformat(),_de:d[0][0].isoformat(),_bk:d[-1][0].isoformat(),_dc:source_url,_cf:hashlib.sha256(raw).hexdigest(),_cT:_cA};return u if valid_historical_volatility(u,ticker,currency,capture_date)else None
 except(ValueError,TypeError,OverflowError,OSError,RecursionError):return
_h9=_bn(_9[142]);_I=.2;CARRIED_MAX_AGE_SECONDS=4*86400;_f1={_ci:WEEKLY_DTE_BUCKET,_bv:MONTHLY_DTE_BUCKET};_a6='cc','csp',_bT,_9[232],_9[157];_a1=_aj,_ab,_aq,_bI;_S=*_f5,_aQ,_bf;STRATEGY_ROLES=[_cl],[_cl,A0];_b9=200;_c6=_9[328];_b2=frozenset(set(_9[281].split()));_f6=frozenset(set(_9[282].split()));_d8=frozenset(set(_9[262].split()));MAX_COVERAGE_BODY_BYTES=200000;_f7=_bn(_9[140]);_b=lambda a,b:_i5(a,b,MarketProductValidationError)
def _X(v,b,a):_req(_0(v,dict)and set(v)==set(b),a);return v
_c9=lambda d,b,code,*,suffix=None:[_req(_cz(a)and abs(_b(d.get(c),c)-a)<=max(.005+1e-09 if c==_ca else 1e-4,abs(a)*.001),_8(322,code,c) if suffix is None else f'{code}{suffix}')for c,a in b.items()]
def _g9(d,b,c):
 try:return d()
 except b as a:raise c(a)from a
_f3=lambda a,c,*,b=False:(a if a.tzinfo else a.replace(tzinfo=_ag))if _0(a,datetime)else(datetime.now(_ag)if b else None)if not _0(a,str)else _g9(lambda:datetime.fromisoformat(a.replace('Z',_9[18])),ValueError,lambda d:MarketProductValidationError(c))
def _g0(b,c):a=iso_date(b)if _0(b,str)else None;_req(a is not None and a.isoformat()==b,c);return a
def _c3(d,*,h,c,b=False):f=None if d.get(_o)is None else _b(d[_o],_o);e=None if d.get(_k)is None else _b(d[_k],_k);a=_b(d.get(_aX),_aX);_req({_o,_k}<=set(d)and not any(s is not None and s<=0 for s in(f,e)),_8(10,c));_req(f is not None and e is not None,_8(327,c));_req(f<=a<=e,_8(10,c));g=(f+e)/2;_req(not h or(a<=g+1e-09 if b else a>=g-1e-09),_8(320,c));_req(h or a<=g+1e-09,_8(10,c));return f,e,g,a
has_two_sided_recommendations=lambda cycle:(lambda b,a:(lambda c:bool(c)and all(d[_o]is not None and d[_k]is not None for d in c))(list(cycle.get(_aO,[]))+([cycle[_bu]]if cycle.get(_bu)is not None else[])+list(b.get('csp',{}).get(_aO,[]))+([a['put'],*(i[_bo]for i in a['items'])]if'put'in a else[])))(cycle.get(_ac,{}),cycle.get(_ac,{}).get(_bT,{}));_n=lambda a:_aK in a and bool(_try(lambda:valid_historical_volatility(a[_aK],a.get(_bH),a.get(_am),exchange_date(parse_utc_instant(a.get(_bI)),_aR if a.get(_am)=='SEK'else _u)),False,(TypeError,ValueError,AttributeError)));_a8=lambda a:m if _h0(m:=a.get(_cJ),a.get(_aK)if _n(a)else None)else None
def _c0(c,*,j,h,k,d,b,n,g,f=None):_X(c,_b2,_8(323,b));a=_b(c.get(_c),_c);m,l,o,i=_c3(c,h=j,c=b,b=_e9(g)and c.get(_aA)==_t);_req(0<a<h if k else a>h>0,_8(326,b));_req(a==round(a,2),_8(325,b));e=_b(c.get(_ai),_ai);_req(0<e<=1,_ct);_req(d[0]-_R<=e<=d[1]+_R,_8(321,b));_req(c.get(_aA)in _S and c.get(_aA)is not None,_cs);_req(_V(c,g,f,h,n,j=k,q=j,h=d),_8(324,b));return{_c:a,_o:m,_k:l,'mid':o,_aM:i}
def _d3(c,d,a,e=()):
 _X({k:v for k,v in c.items()if k not in _a1},{a,*e},_9[119])
 for k in c.keys()&set(_a1):_req(c[k]==d.get(k),_8(124,k))
 _req(_0(b:=c[a],list)and 1<=len(b)<=2 and all(_0(i,dict)for i in b),_9[123]);_req([i.get(_bb)for i in b]in STRATEGY_ROLES,_9[125]);return b
def _B(l,b,c):
 _req(l in _a6 and _0(b,dict),_9[118])
 if _aP in b:_req(set(b)=={_aP}and _0(t:=b[_aP],str)and t.strip()and len(t)<=_b9,_9[126]);return
 _req(l!='cc',_9[120]);e=_b(c.get(_bG),_bG);g=c.get('dte');_req(_0(g,int)and not _0(g,bool)and g>=0,_cu);p=effective_days(g);n=CONSERVATIVE_DELTA_BAND;f=_a8(c);d=c.get(_aK)if _n(c)else None;_req(f is not None,_9[131])
 if l in _a6[3:]:import option_ideas;return option_ideas.check(l,b,e,g,f,d)
 if l=='csp':
  a=_d3(b,c,_aO)
  for i in a:_X(i,_f6,_9[55])and(h:=_c0({k:i[k]for k in _b2},j=False,h=e,k=True,d=n,b='CSP',n=g,g=f,f=d))and _c9(i,{_ca:h[_aM]*100,_9[159]:h[_c]*100,_bj:h[_aM]/h[_c]*365/p,_9[154]:h[_c]-h[_aM],_9[167]:1-h[_c]/e},'CSP')
  _req(len(a)!=2 or a[1][_c]>a[0][_c],_9[54]);return
 a=_d3(b,c,'items',('put',));o=_c0(b['put'],j=True,h=e,k=True,d=PROTECTIVE_PUT_DELTA_BAND,b=_9[38],n=g,g=f,f=d)
 for i in a:_X(i,_d8,_9[39])and(j:=_c0(i[_bo],j=False,h=e,k=False,d=n,b=_9[37],n=g,g=f,f=d))and(m:=j[_aM]-o[_aM])is not None and _c9(i,{_9[201]:m,_9[194]:e-o[_c]-m,_9[193]:j[_c]-e+m,_9[153]:e-m,_9[293]:j[_o]-o[_k]},_9[35])
 _req(len(a)!=2 or a[1][_bo][_c]<a[0][_bo][_c],_9[36]);return
def validate_strategies(cycle):
 a=cycle.get(_ac);c=cycle.get(_aO);_req(_0(a,dict)and a and set(a)<=set(_a6),_9[117]);_req(c!=[]or _0(a.get('cc'),dict),_9[122]);_req(c==[]or'cc'not in a,_9[121])
 for n,b in a.items():_B(n,b,cycle)
 _req(not(c==[]and cycle.get(_cY)is None and all(_aP in a.get(n,{_aP:''})for n in('csp',_bT))),_bO)
def degrade_bad_strategy_blocks(cycle):
 if not _0(cycle,dict)or _ac not in cycle:return cycle
 e,a,b=dict(cycle),cycle[_ac],{}
 if _0(a,dict):
  for c,d in a.items():
   if c in _a6:
    try:_B(c,d,cycle);b[c]=d
    except(MarketProductValidationError,TypeError,ValueError,KeyError,AttributeError,OverflowError):
     if c!='cc':b[c]={_aP:_c6}
 return{**e,_ac:b}if b else{k:v for k,v in e.items()if k!=_ac}
def _d5(a,d,g,i,c,f):
 _req(f==_bv and d.get(_aO)==[]and _bu not in d,_9[86]);_X(a,tuple(_9[190].split()),_cx);_req(a['kind']in(A6,_9[94]),_cx);e=_b(a[_c],_9[206]);_req(e>g>0 and e==round(e,2)and i>=0,_9[88]);_req(all(a[n]is None or type(a[n])is int and a[n]>=0 for n in('oi',AB)),_9[85])
 if a['kind']==A6:b=_b(a[_o],_9[204]);h=_b(a[_k],_9[203]);_req(0<b<=h and a['last']is None,_9[89])
 else:_req(a[_o]is None and a[_k]is None,_9[87]);b=None if a['last']is None else _b(a['last'],_9[205]);_req(b is None or b>0,_9[84])
 if b is None:_req(a[_bj]is None,_cw)
 else:_c9(a,{_bj:b/g*365/c},_cw,suffix='')
 if _ac in d:validate_strategies(d)
 return
def validate_covered_call_cycle(cycle,evaluated_at=None,document_at=None,period=None,*,allow_previous_session=False,max_age_seconds=18000):
 _req(_0(cycle,dict)and cycle.get(_9[280])==_bN,_9[41]);g=allow_previous_session and cycle.get(_aq)==CARRIED_QUOTE_BASIS;_req(cycle.get(_am)in('USD','SEK')and cycle.get(_9[198])==100 and(cycle.get(_aq)==_aG or g),_9[40]);_req(not g or evaluated_at is not None and cycle.get(_am)=='USD'and _0(cycle.get(_bk),str),_9[31]);_req(str(cycle.get(_9[277],'')).strip()and str(cycle.get(_9[233],'')).startswith(_9[178]),_9[83]);_req((v:=str(cycle.get(_bI,'')).strip())and _h9.match(v)and v.endswith('Z'),_cv);G=_f3(v,_cv);c=_f3(evaluated_at,_9[73],b=True);_req(G<=c and(c-G).total_seconds()<=(CARRIED_MAX_AGE_SECONDS if g else max_age_seconds),_9[68] if G>c else _9[116]);_req(not g or us_regular_session_open(G),_9[29])
 if document_at is not None and(F:=_f3(document_at,_9[72])):_req((G-F).total_seconds()<=300,_9[113])
 j=_n(cycle);y=_a8(cycle);A=_aR if cycle.get(_am)=='SEK'else _u;b=None;_req(_aK not in cycle or j,_9[75]);_req(_cJ not in cycle or y is not None,_9[71])
 if _db in cycle:b=_g0(cycle[_db],_9[79]);w=exchange_date(G,A);_req(b<=w and b<=exchange_date(c,A),_9[67]);_req((w-b).days<=4,_9[115])
 q=cycle.get('dte');_req(_0(q,int)and not _0(q,bool)and 0<=q<=60,_cu)
 if period is not None and(C:=_f1.get(period))is not None:_req(C[0]<=q<=C[1],_cp)
 d=_g9(lambda:datetime.strptime(str(cycle.get(A8)),_9[17]).replace(tzinfo=_ag),ValueError,lambda J:MarketProductValidationError(_9[74]));_req(d.date()>=c.date(),_cq)
 if evaluated_at and g:z=exchange_date(c.astimezone(_ag),_u);_req(not(d.date()<z or d.date()==z and not expiry_day_open(c.astimezone(_ag),_u)),_cr if d.date()==z else _cq)
 elif evaluated_at:_req(abs((d.date()-c.date()).days-q)<=1,_9[65]);_req(q!=0 or expiry_day_open(c.astimezone(_ag),A),_cr)
 if(D:=cycle.get(_bk))is not None:B=_g0(D,_9[70]);_req((d.date()-B).days==q,_9[27]);_req(abs((B-G.date()).days)<=1,_9[26]);_req(b is None or b<=B,_9[114]);h=_h7(d.date(),B);_req(period!=_ci or h is not None,_cp);_req(cycle.get(_bK)is None or cycle.get(_bK)==h,_9[132])
 _req(cycle.get(_bK)is None or cycle.get(_bK)in(_c7,_g5)and period!=_bv,_9[80]);t=third_friday(d.year,d.month);p=t-timedelta(days=4)<=d.date()<t;l=d.date()==t
 if(e:=cycle.get(_9[197]))is not None:_req(e in _i7 and period!=_ci,_9[78]);_req((l or p)and(e!=_l or l)and(e!=_e or p),_9[90])
 _req(_9[196] not in cycle and(period!=_bv or l or e==_e and p),_9[91]);r=_b(cycle.get(_bG),_bG);m=effective_days(q)
 if(H:=cycle.get(_cY))is not None:_d5(H,cycle,r,q,m,period);return
 a=cycle.get(_aO);_req(_0(a,list)and(1<=len(a)<=2 or not a and _ac in cycle)and all(_0(i,dict)for i in a),_bO if not _0(a,list)or not(1<=len(a)<=2 or not a and _ac in cycle)else _9[53]);_req([i.get(_bb)for i in a]in([],[_be],[_be,A0]),_9[49])
 def o(f):
  n=_b(f.get(_c),_c);_,_,E,x=_c3(f,h=False,c=_bN);_req(n>r>0,_9[52]);_req(n==round(n,2),_9[51]);_req(abs(_b(f.get('mid'),'mid')-E)<=.001,_9[48]);_c9(f,{_ca:x*100,_9[225]:x/r,_bj:x/r*365/m,_9[292]:n/r-1},_bN);s=f.get(_ai);_req(s is None or 0<=_b(s,_ai)<=1,_ct);_req(f.get(_bb)!=_be or s is not None and _b(s,_ai)<=_I,_9[42]);_req(f.get(_aA)in _S,_cs);_req(y is not None and _V(f,y,cycle.get(_aK)if j else None,r,q,j=False,h=(0.,_I)if f.get(_bb)==_be else None),_9[50]);_req(f.get(_f)is None or _b(f[_f],_f)>0,_9[76])
  for k in'oi',AB,_9[278]:_req((I:=f.get(k))is None or _b(I,k)>=0,_8(77,k))
  return n
 for f in a:o(f)
 _req(len(a)!=2 or a[0][_c]>a[1][_c],_9[43])
 if(u:=cycle.get(_bu))is not None:_req(_0(u,dict),_9[47]);_req(len(a)==2,_9[44]);_req(u.get(_bb)==_9[82],_9[46]);_req(a[0][_c]>o(u)>a[1][_c],_9[45])
 if _ac in cycle:validate_strategies(cycle)
 else:_req(a,_bO)
 _req(not g or has_two_sided_recommendations(cycle),_9[30])
coverage_instant=lambda value:_0(value,str)and len(value)in(20,24)and(_f7.fullmatch(value)is not None)and _try(lambda:datetime.strptime(value[:19],_cj)is not None,False,ValueError)
def _object(path,err=PublicOptionsProviderError):a=_g9(lambda:json.loads(path.read_text(_bJ)),json.JSONDecodeError,lambda b:err(_8(81,path,b)));req(_0(a,dict),_8(66,path),err);return a
_c8=_af,_ad,_aL,_aq,_ap;_F=_af,_ad,_bq,_ap;req(set(_c8)==_i0,_cB);_Y=lambda order:lambda a:tuple(a[k]for k in order)if _0(a,dict)and set(a)==set(order)and all(_0(a[k],str)for k in order)else None;_J=lambda f,g,d,b:lambda p:bool((a:=f.get(p.get('id'))if _0(p.get('id'),str)else None)and _0(c:=p.get(_p),list)and c and p.get(_aj)==g and p.get(_aD)is None and p.get(_al)in d and p.get(_at)==a[_d][_ae]and p.get(_d)==a[_d]and all(b(e)in a[_Q]for e in c));_b3=lambda a:bool((p:=_try(lambda:urlsplit(str(a or''))))and p.scheme.casefold()=='https'and p.hostname and not p.username and not p.password and p.port in(None,443));_f8=lambda a:(d:=_bd(a))is not None and d<=_gk().date();_c4=lambda p:p.get(_aj)==_as and p.get(_aD)is True and p.get(_al)==_K;_f9=_Y(_c8);_a9=_J(_v,OPERATOR_ACCEPTED_STATUS,_j,_f9);_e6=lambda p:_c4(p)or _a9(p)
def _d2(d,p,*,j,n,k=_c8,g=_a5,f=lambda e:((e[_aL]not in _b6,_9[271]),(e[_aq]not in _e3,_9[274]))):
 h=_Y(k);b=[_8(311,d)]if j and(_p not in p or _ar not in p)else[]
 if _ar in p:a=_bd(p.get(_ar));c=_bd(p.get(_at));b.extend(f'{d}: {m}'for o,m in((a is None,_9[254]),(a is not None and(c is None or a<c),_9[255]),(a is not None and c is not None and a>=c and j and a<n,_EXPIRED))if o)
 if _p in p:
  i,l=p.get(_p),p.get(_an)
  if not _0(i,list)or not i:return b+[_8(307,d)]
  for e in i:b.extend([_8(308,d,sorted(k))]if h(e)is None else(f'{d}: {r}'for q,r in((not _0(l,list)or e[_af]not in l,_9[272]),(not _k0.fullmatch(e[_ad]),_9[275]),*f(e),(e[_ap]not in g,_9[273]))if q))
 return b
_OGC=(cp.safe_read_json(ROOT/_9[162])or{}).get(_9[218])or{};_e8={k:tuple(v)for k,v in(_OGC.get('e8')or{}).items()};_i9=dict(_OGC.get('i9')or{})
def audit_public_options_providers(root=ROOT,today=None):
 a=[];a1=today or _gk().date();c=_object(root/_au/_cV);h=_object(root/_au/_9[246]);y=_object(root/_au/_9[263]);u=tomllib.loads((root/'cloud'/_9[294]).read_text(_bJ));s=(root/_9[276]/_9[156]).read_text(_bJ);G=set(_9[268].split());H=sorted(set(c)-G);a.extend(_8(248,d) for m,d in((H,_8(291,', '.join(H))),(c.get(_ce)!=2,_9[267]),*((c.get(k)is not False,_8(304,k))for k in(_bS,_cS,_bV,_bZ)),(type(c.get(_aZ))is not bool,_9[230]))if m);req(_0(g:=c.get(_ao),list),_9[242],PublicOptionsProviderError)
 if len(g)<8:a.append(_9[237])
 N=set();F=set();z=set();w=set();l=[];b={_aJ:0,_bA:0,_bl:0,'rej':0,_by:0,_cd:0,_bX:0}
 for i,p in enumerate(g):
  O=_8(12,i)
  if not _0(p,dict):a.append(_8(15,O));continue
  j=str(p.get('id')or'').strip();H=sorted(set(p)-(_y|_b7));W=sorted(_y.difference(p));a.extend(f'{O}: {d}'for m,d in((H,_8(290,', '.join(H))),(W,_8(195,', '.join(W))),(not j,_9[180]),(bool(j and j in N),_8(11,j)))if m);N.add(j);C=j or O
  if R:=str(p.get(_9[149])or'').strip():z.add(R)
  for P,a0,a2 in(p.get(_an),F,_an),(p.get(_br),w,_br):
   if not _0(P,list)or not P:a.append(_8(318,C,a2))
   else:a0.update(str(x).strip()for x in P if str(x).strip())
  a.extend(f'{C}: {d}'for m,d in(*((not _b3(p.get(f)),_8(14,f))for f in(_bx,_bD)),(not _0(p.get(_bC),str)or not p[_bC].strip(),_cZ))if m);E=p.get(_aj);M=p.get(_al);q=p.get(_aD);o=p.get(_at);a.extend(f'{C}: {d}'for m,d in((E not in _z,_cP),(M not in _b5,_cO),(q is not None and type(q)is not bool,_cF))if m)
  if E==_bB:b[_by]+=1;a.extend(f'{j}: {d}'for t,d in((q is not None,_9[220]),(o is not None,_9[221]),(M==_aa,_9[222]))if t)
  elif E in _e8:B,op,A,J,K,V=_e8[E];b['rej'if E==_aE else _cd if E==_as else _by]+=0 if E==_aW else 1;a.extend(f'{j}: {d}'for t,d in((q is not B,J),(not _f8(o),K),(M!=A if op=='=='else M==A,V))if t)
  elif E==OPERATOR_ACCEPTED_STATUS:
   b[_bX]+=1;n=_v.get(j);a.extend(f'{j}: {d}'for t,d in((n is None,_8(303,OPERATOR_ACCEPTED_STATUS)),(q is not None,_9[213]),(M not in _j,_9[209]),(not _f8(o),_9[211]))if t)
   if n is not None:T=n[_d];a.extend(f'{j}: {d}'for m,d in((p.get(_d)!=T,_cR),(o!=T[_ae],_9[215]),(_0(p.get(_p),list)and not all(_f9(e)in n[_Q]for e in p[_p]),_9[145]))if m)
  if _d in p and E!=OPERATOR_ACCEPTED_STATUS:a.append(_8(313,C,OPERATOR_ACCEPTED_STATUS))
  if j in _i:a.extend(f'{j}: {d}'for t,d in((E!=_aE,_9[234]),(q is not False,_9[227]),(M!=_aa,_9[228]))if t)
  a.extend(_8(16,C,f) for f in(_ak,_aN)if type(p.get(f))is not bool);Y=p.get(_ak)is True;Z=p.get(_aN)is True;X=_c4(p);Q=_a9(p)
  if Y or Z:b[_bl]=b[_bl]+1;a.extend(f'{j}: {d}'for m,d in(((not Q,_9[169]),)if E==OPERATOR_ACCEPTED_STATUS else((E!=_as,_9[172]),(q is not True,_9[170]),(M!=_K,_9[171])))if m)
  if Y!=Z:a.append(_8(317,j))
  if Y and Z and(X or Q):b[_aJ]=b[_aJ]+1;l.append(j);b[_bA]=b[_bA]+int(bool(X))
  a.extend(_d2(C,p,j=Y or Z,n=a1))
 if _i.difference(N):a.append(_9[151])
 a.extend(d for m,d in((len(F)<6,_9[239]),(len(z)<8,_9[238]),(not any('quote'in r for r in w),_9[241]),(not any(_9[208] in r for r in w),_9[240]))if m);a.extend(_8(247,k,U) for k,U in _i9.items()if h.get(k)!=U)
 if h.get(_ab)!=_9[300]:a.append(_9[61])
 D=u.get('vars')if _0(u.get('vars'),dict)else{};I=str(D.get(_9[57])or'').casefold()=='true';L,S=(y.get(k)if _0(y.get(k),dict)else{}for k in('line','data'));a.extend(d for m,d in((b[_bA]==0 and I,_9[161]),(b[_aJ]==0 and c.get(_aZ)is not False,_9[231]),(b[_aJ]>0 and c.get(_aZ)is not True,_9[168]),(_9[184] not in s,_9[108]),(_9[175] in s or _9[219] in s,_9[109]),(L.get(_9[179])is not False or L.get(_9[155])is not False,_9[264]),(S.get(_9[251])is not True,_9[265]))if m);return a,{_9[158]:len(g),_9[150]:len(z),_9[189]:len(F),_9[165]:len(w),_9[223]:b[_by],_9[152]:b['rej'],_9[259]:b[_cd],_9[216]:b[_bX],_9[266]:sum(_0(v,dict)and v.get(_ak)is True for v in g),_9[191]:sum(_0(v,dict)and v.get(_aN)is True for v in g),_9[148]:b[_bl],_cL:b[_aJ],_9[177]:sorted(l),_9[166]:h.get(_ab),_9[229]:c.get(_aZ)}
class _Policy:
 __slots__=_bh,;__init__=lambda self,providers:object.__setattr__(self,_bh,copy.deepcopy(providers));provider_ids=lambda self:sorted(self._providers);provider=lambda self,provider_id:copy.deepcopy(self._providers.get(provider_id))
 def __setattr__(self,name,value):raise AttributeError(_8(13,type(self).__name__))
 def __delattr__(self,name):raise AttributeError(_8(13,type(self).__name__))
class PublicOptionPolicy(_Policy):__slots__=()
class PublicDataProviderPolicy(_Policy):__slots__=()
_EXPIRED=_9[253];_hard=lambda f:[x for x in f if not x.endswith(_EXPIRED)]
def load_public_option_policy(root=ROOT,today=None):return _try(lambda:(lambda d:(lambda a,c:PublicOptionPolicy({})if a or c.get(_aZ)is not True or not _0(b:=c.get(_ao),list)or any(not _0(p,dict)for p in b)else PublicOptionPolicy({str(p['id']):p for p in b if p.get(_ak)is True and p.get(_aN)is True and _e6(p)and(e:=_bd(p.get(_at)))is not None and(f:=_bd(p.get(_ar)))is not None and e<=d<=f and f>=e and _b3(p.get(_bx))and _b3(p.get(_bD))and _0(p.get(_p),list)and p[_p]}))(_hard(audit_public_options_providers(root,today=d)[0]),_object(root/_au/_cV)))(today or _gk().date()),PublicOptionPolicy({}))
def public_option_cycle_admission(cycle,policy):
 if not _0(policy,PublicOptionPolicy)or not _0(cycle,dict):return OPTION_RIGHTS_NOT_ADMITTED
 a={f:cycle.get(f)for f in _h3};p=policy.provider(a[_ab])if not any(type(v)is not str or not v for v in a.values())else None;b=p.get(_p)if p else None;d,c=(str(cycle.get(k)or'').strip().upper()if _0(cycle.get(k),str)else''for k in(_bH,_am));return OPTION_RIGHTS_NOT_ADMITTED if not(_0(b,list)and any(_0(s,dict)and all(s.get(k)==a[k]for k in _i0)for s in b))or(a[_ad]==_cy or a[_af]=='SE')and(d and not d.endswith('.ST')or c and c!='SEK')or(a[_ad]==_bg or a[_af]==_u)and(c and c!='USD'or'.'in d and'.'+d.rsplit('.',1)[1]in _h6)else None
_e4=ROOT/_au/_cW;_C={_9[295]:{_d:{_av:_bQ,'item':'D1',_ae:_bL,_aw:_bU},_aT:_cE,_Q:frozenset({(_bP,_9[133],_cK,_9[163],_aB)})}};PublicPricesProviderError=type(_9[112],(ValueError,),{});_j0=lambda a:frozenset(b)if _0(a,list)and a and all(_0(r,dict)and set(r)==set(_c8)and all(str(r[k])for k in _c8)for r in a)and all(b:=[tuple(str(r[k])for k in _c8)for r in a])else frozenset()
def _c1(j=None,*,m=None):
 h=m or _gk().date();c=j/_au/_cW if j else _e4;d={};e=[]
 try:i=json.loads(c.read_text(_bJ))
 except(OSError,ValueError):return{_aS:{},_bt:[_9[34]]}
 if not _0(i,dict)or i.get(_ce)!=1 or not _0(i.get(_ao),list):return{_aS:{},_bt:[_9[33]]}
 if any(i.get(k)is not False for k in(_bS,_bV,_bZ)):return{_aS:{},_bt:[_9[32]]}
 for a in i[_ao]:
  if not _0(a,dict)or not _y<=set(a):e.append(_9[102]);continue
  f,b=str(a['id']),a[_aj]
  if b not in _z or a[_al]not in _b5:e.append(_8(101,f));continue
  if not _b3(a[_bx])or not _b3(a[_bD]):e.append(_8(106,f));continue
  if not(a[_ak]is True and a[_aN]is True):continue
  o,p,g=_bd(a.get(_ar)),_bd(a.get(_at)),_j0(a.get(_p))
  if o is None or p is None or h>o or not g:n=_8(107,f)
  elif b==OPERATOR_ACCEPTED_STATUS:l=_C.get(f);n=_8(103,f) if l is None or a.get(_d)!=l[_d]or a.get(_aT)!=l[_aT]or not g<=l[_Q]or a[_al]not in{_az,_ay}else None
  elif b==_as:n=_8(104,f) if a[_aD]is not True or a[_al]!=_ay else None
  else:n=_8(105,f)
  if n:e.append(n)
  else:d[f]={'id':f,_aj:b,_aT:str(a.get(_aT)or _cE),_ar:o.isoformat(),_Q:g,_d:a.get(_d)}
 return{_aS:d,_bt:e}
price_provider_admitted=lambda pid,root=None,*,today=None:pid in _c1(root,m=today)[_aS];_a=_bY;_s=_ay;DATA_RIGHTS_NOT_ADMITTED=_9[58];_W,_N,_h,_O=_z,_b5,_j,_b7;_a0=frozenset(set(_9[269].split()));_q=frozenset(set(_9[182].split()));DATA_SCOPE_KEYS=frozenset({_af,_ad,_bq,_ap});_f0=frozenset(set(_9[173].split()));_H=frozenset({_ba});_d7=_ab,_af,_ad,_bq,_ap;_g={_9[296]:{_d:{_av:_bQ,_bs:'D1',_ae:_bL,_aw:_bU},_Q:frozenset({(m,_9[135],_cK,_ba)for m in tuple(_9[130].split())})},_9[297]:{_d:{_av:_bQ,_bs:'D2',_ae:_bL,_aw:_bU},_Q:frozenset({(_bP,_9[134],_9[146],_ba)})},_9[298]:{_d:{_av:_9[98],_bs:'D3',_ae:_9[24],_aw:_bU},_Q:frozenset({(_bP,_9[136],_9[186],_ba)})},_9[147]:{_d:{_av:_9[99],_bs:'D7',_ae:_9[25],_aw:_bU},_Q:frozenset({('AU',_9[28],_9[174],_ba)})}};_x=frozenset(set(_9[288].split()));PublicDataProviderError=type(_9[110],(ValueError,),{})
def DATA_object(path):return _object(path,PublicDataProviderError)
_h2,_e0,_L,_c2,_P=_b3,_bd,lambda value,today:(d:=_bd(value))is not None and d<=today,_Y(_F),_c4;_D=_J(_g,_a,_h,_c2);_A=lambda p:_P(p)or _D(p);req(set(_F)==DATA_SCOPE_KEYS,_cB)
def DATA_scope_findings(label,p,*,enabled,today):return _d2(label,p,j=enabled,n=today,k=_F,g=_H,f=lambda e:((e[_bq]not in _f0,_9[270]),))
def _a4(E=ROOT,A=None):
 f=[];v=A or datetime.now(_ag).date();s=DATA_object(E/_au/_cU);f.extend([*(_8(245,u,', '.join(l)) for u,l in((AA,sorted(set(s)-_a0)),(A9,sorted(_a0-set(s))))if l),*([_9[243]]if s.get(_ce)!=1 else[]),*(_8(244,D) for D in(_bS,_cS,_bV,_bZ)if s.get(D)is not False)]);cp.req(not(not _0(c:=s.get(_ao),list)or len(c)<8),_9[236],PublicDataProviderError);z=set();a=[];r=[];n=[]
 for G,p in enumerate(c):
  w=_8(12,G)
  if not _0(p,dict):f.append(_8(15,w))
  else:
   d=p.get('id');o=not _0(d,str)or not d.strip()or d!=d.strip();b=''if o else d;x=b or w;f.extend([*(_8(319,w,u,', '.join(l)) for u,l in((AA,sorted(set(p)-(_q|_O))),(A9,sorted(_q-set(p))))if l),*(f'{w}: {k}'for j,k in((o,_9[181]),(bool(b and b in z),_8(11,b)))if j)])
   if b:z.add(b)
   y=p.get(_aj);B=p.get(_al);i=p.get(_aD);m=p.get(_at);f.extend(f'{x}: {k}'for j,k in(*((not _h2(p.get(t)),_8(14,t))for t in(_bx,_bD)),(not _0(p.get(_bC),str)or not p[_bC].strip(),_cZ),*((not _0(p.get(H),list)or not p[H],_8(301,H))for H in(_an,_br)),(y not in _W,_cP),(B not in _N,_cO),(i is not None and type(i)is not bool,_cF))if j)
   if y==_as:n.append(b);f.extend(f'{b}: {k}'for j,k in((i is not True,_9[258]),(not _L(m,v),_9[257]),(B==_aa,_9[256]))if j)
   elif y==_a:
    r.append(b);h=_g.get(b);f.extend(f'{b}: {k}'for j,k in((h is None,_8(302,_a)),(i is not None,_9[212]),(B not in _h,_9[214]),(not _L(m,v),_9[210]))if j)
    if h is not None:C=h[_d];f.extend(f'{b}: {k}'for j,k in((p.get(_d)!=C,_cR),(m!=C[_ae],_9[261]),(_0(p.get(_p),list)and not all(_c2(e)in h[_Q]for e in p[_p]),_9[144]))if j)
   elif y==_bB and(i is not None or m is not None or B==_aa):f.append(_8(314,b))
   else:y in(_aE,_aW)and(i is not False or not _L(m,v)or B!=_aa)and f.append(_8(315,b))
   _d in p and y!=_a and f.append(_8(312,x,_a));f.extend(_8(16,x,t) for t in(_ak,_bW)if type(p.get(t))is not bool);F=p.get(_ak)is True;q=p.get(_bW)is True;F!=q and f.append(_8(316,b));(F or q)and(f.append(_8(309,b))if y==_a and not _D(p)else y!=_a and not _P(p)and f.append(_8(310,b)));F and q and _A(p)and a.append(b);f.extend(DATA_scope_findings(x,p,enabled=F or q,today=v))
 (g:=sorted((set(_g)|_x)-z))and f.append(_8(226,', '.join(g)));return f,{_9[235]:len(c),_9[217]:sorted(r),_9[260]:sorted(n),_9[176]:sorted(a),_cL:len(a)}
def load_public_data_policy(root=ROOT,today=None):
 def b():c=today or datetime.now(_ag).date();return PublicDataProviderPolicy({})if _hard(_a4(root,A=c)[0])else PublicDataProviderPolicy({str(p['id']):p for p in DATA_object(root/_au/_cU)[_ao]if p.get(_ak)is True and p.get(_bW)is True and _A(p)and(d:=_e0(p.get(_at)))is not None and(a:=_e0(p.get(_ar)))is not None and d<=c<=a and a>=d})
 return _try(b,PublicDataProviderPolicy({}))
def public_data_source_admission(claim,policy):
 if not _0(policy,PublicDataProviderPolicy)or not _0(claim,dict):return DATA_RIGHTS_NOT_ADMITTED
 a={c:claim.get(c)for c in _d7}
 if any(type(v)is not str or not v for v in a.values()):return DATA_RIGHTS_NOT_ADMITTED
 p=policy.provider(a[_ab]);b=p.get(_p)if p else None;return None if _0(b,list)and any(_0(s,dict)and all(s.get(k)==a[k]for k in DATA_SCOPE_KEYS)for s in b)else DATA_RIGHTS_NOT_ADMITTED
