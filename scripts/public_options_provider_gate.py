#!/usr/bin/env python3
from __future__ import annotations;_Q,_c,_d,_f,_k,_o,_p,_t,_u,_aA,_aB,_aC,_aD,_aE,_aF,_aG,_aH,_aI,_aJ,_aK,_aL,_aM,_aN,_aO,_aP,_aQ,_aR,_aS,_aT,_aU,_aV,_aW,_aX,_aY,_aZ,_aa,_ab,_ac,_ad,_ae,_af,_ah,_ai,_aj,_ak,_al,_am,_an,_ao,_ap,_aq,_ar,_as,_at,_au,_av,_aw,_ax,_ay,_az,_bA,_bB,_bC,_bD,_bE,_bF,_bG,_bH,_bI,_bJ,_bK,_bL,_bM,_bN,_bO,_bP,_bQ,_bR,_bS,_bT,_bU,_bV,_bW,_bX,_bY,_bZ,_ba,_bb,_bc,_be,_bf,_bg,_bh,_bi,_bj,_bk,_bl,_bm,_bo,_bp,_bq,_br,_bs,_bt,_bu,_bv,_bw,_bx,_by,_bz,_cA,_cB,_cC,_cD,_cE,_cF,_cG,_cH,_cI,_cJ,_cK,_cL,_cM,_cN,_cO,_cP,_cQ,_cR,_cS,_cT,_cU,_cV,_cW,_cX,_cY,_cZ,_ca,_cb,_cc,_cd,_ce,_cf,_cg,_ch,_ci,_cj,_ck,_cl,_cm,_cn,_co,_cp,_cq,_cr,_cs,_ct,_cu,_cv,_cw,_cx,_cy,_da,_db,_dc,_dd,_de,_df,_dg='scopes','strike','operator_decision','iv','ask','bid','admitted_scopes','HISTORICAL_VOL','US','delta_basis','public_line_quote','COVERAGE_PROVIDER_INVALID','automated_access_allowed','automated_access_prohibited','catalog_provider_count','delayed','delta_exact','equity_option','full','historical_volatility','instrument_kind','limit','line_quote_eligible','suggestions','unavailable','QUOTED','STOCKHOLM','admitted','audience','hv20','hv60','licence_required','limit_price','observations','production_quote_provider_selected','not_permitted','provider_id','strategies','venue','decided_at','jurisdiction','reason','delta','rights_status','runtime_enabled','adapter_status','currency','jurisdictions','providers','publication_scope','quote_basis','review_valid_through','reviewed_public_access','rights_reviewed_at','config','decision_id','record','QUOTE_IMPLIED','adapter_reviewed','candidate_implemented','rev_elig','review_before_enable','review_notes','rights_evidence_url','side','skipped','spot','ticker','timestamp','utf-8','weekly_week','2026-11-26','COVERAGE_SUMMARY_INVALID','COVERED_CALL','COVERED_CALL_SUGGESTION_COUNT','GLOBAL','OPERATOR-DECISION-V35-RESTORE-SCOPE-20261126','_entry','automatic_activation','collar','docs/PUBLIC_OPTIONS_PROVIDER_RIGHTS_REVIEW.md','ibkr_or_broker_account_fallback','line_display_eligible','op_acc','operator_accepted_unlicensed','paid_fallback','public_line_display','role','COVERAGE_JURISDICTION_INVALID','HIGH_STRIKE','QUOTED_IV','US_LISTED_OPTIONS','_providers','_wide','annualized_yield','asof_date','attempt','basis','call','computed','data_kind','data_roles','decision_item','findings','middle_suggestion','monthly','not_implemented','official_url','pend','previous_session_last','PROVIDER_ADJUSTED_CLOSE','SCOPE_ORDER_DRIFT','SOURCE_DELTA','[0-9a-f]{64}','all_friends','automated_access_allowed must be true, false or null','capability','catalog_version','cycle_count','delta_model','equity_daily_adjusted_close','fully_eligible_count','id name authority jurisdictions data_roles official_url rights_evidence_url rights_status automated_access_allowed rights_reviewed_at review_notes adapter_status runtime_enabled line_quote_eligible','indicators','invalid adapter_status','invalid rights_status','local_capabilities','operator_decision must equal the pinned operator decision','owner_watchlist_inheritance','price_basis','public-data-provider-rights-v1.json','public-options-provider-candidates.json','public-prices-provider-candidates.json','public_admitted_provider_count','quote_observation','review_notes are required','premium_per_contract','production_provider_selected','provider_ids','rev_acc','schema_version','source_sha256','status','utf8_bytes','weekly','%Y-%m-%dT%H:%M:%S','CHANGELOG.md','CONSERVATIVE','COVERAGE_LINK_INVALID','COVERAGE_LOCAL_INVALID','COVERAGE_OBSERVED_INVALID','DTE_OUTSIDE_PERIOD_BUCKET','EXPIRED_CONTRACT_REJECTED','EXPIRY_DAY_SESSION_CLOSED','INVALID_DELTA_BASIS','INVALID_DELTA_RANGE','INVALID_DTE','INVALID_QUOTE_TIMESTAMP','MONTHLY_OBSERVATION_ANNUALIZED','MONTHLY_OBSERVATION_SHAPE','NASDAQ_STOCKHOLM_OPTIONS','reviewed public access requires automated_access_allowed=true','source_quote_date','source_url','start_date_20','start_date_60','ticker_key_count','v213-options-coverage-v2';import sys as _sys_p,pathlib as _pl_p;_sd_p=str(_pl_p.Path(__file__).resolve().parent);_sd_p in _sys_p.path or _sys_p.path.insert(0,_sd_p);import copy,hashlib,json,math,os,re,sys,tomllib;from dataclasses import dataclass;from datetime import date,datetime,timedelta,timezone;from decimal import Decimal,ROUND_CEILING,ROUND_FLOOR;from pathlib import Path;from urllib.parse import parse_qsl,urlsplit;import core_primitives as cp;ROOT=Path(__file__).resolve().parents[1];_ag,_bd,_bn,_cz,_dt,_gk,_kg,_rd=(timezone.utc,cp.parse_iso_day,re.compile,math.isfinite,cp.try_call,cp.utc_now,cp.atomic_write_bytes,re.fullmatch);_d9=_bU;_y=set(_cM.split());OPERATOR_ACCEPTED_STATUS=_bY;_K=_ay;_z={_bB,_as,_aE,_aW,_bY};_b5={_bw,_az,_ay,_aa};_i={'cboe_public_options_market_data','marketdata_app_free_forever','occ_public_market_data','tradier_broker_market_data_api'};_v={'yahoo_finance_option_chain':{_d:{_av:'OPERATOR-DECISION-OPTIONS-DISPLAY-ALL-20261013',_ae:'2026-10-13',_aw:_d9},_Q:frozenset({(_u,_bg,_aI,_aG,_aB),(_u,_bg,_aI,_bz,_aB)})},'nasdaq_nordic_option_chain':{_d:{_av:'OPERATOR-DECISION-OPTIONS-NORDIC-DISPLAY-20261017',_ae:'2026-10-17',_aw:_d9},_Q:frozenset({('SE',_cy,_aI,_aG,_aB)})},'nasdaq_public_option_chain':{_d:{_av:'OPERATOR-DECISION-V18-BOUNDARY-ITEMS-A1-A4-C1-C3-20261019',_ae:'2026-10-19',_aw:_d9},_Q:frozenset({(_u,_bg,_aI,_aG,_aB)})}};_j={_az,_K};_b7={_p,_ar,_d};_i0={_af,_ad,_aL,_aq,_ap};CARRIED_QUOTE_BASIS=_bz;_b6={_aI};_e3={_aG,_bz};_a5={_aB};_k0=_bn('^[A-Z0-9][A-Z0-9_.-]{0,31}$');_h3=(_ab,_af,_ad,_aL,_aq,_ap);OPTION_RIGHTS_NOT_ADMITTED='OPTION_RIGHTS_NOT_ADMITTED';OPTION_RIGHTS_UNAVAILABLE_ZH='期權報價未取得公開散布權利准入（OPTION_RIGHTS_NOT_ADMITTED）；僅限本機研究，不公開顯示。';_h6=frozenset((s for s in cp.markets_registry()if s));PublicOptionsProviderError=type('PublicOptionsProviderError',(ValueError,),{});MarketProductValidationError=type('MarketProductValidationError',(Exception,),{});_try=_dt;_j6=Decimal('0.01');_j3=_bn('\\d{4}-\\d{2}-\\d{2}');req=cp.req;_req=lambda cond,code:cp.req(cond,code,MarketProductValidationError);is_finite=finite=lambda value:not isinstance(value,bool)and isinstance(value,(int,float))and _try(lambda:_cz(value),False,(OverflowError,ValueError,TypeError));is_positive=positive=lambda value:is_finite(value)and value>0;is_two_sided,_e2,cent_exact=(lambda bid,ask:is_positive(bid)and is_positive(ask)and(bid<=ask),lambda row:isinstance(row,dict)and is_positive(row.get(_c))and is_two_sided(row.get(_o),row.get(_k)),lambda strike:is_positive(strike)and strike==round(strike,2));_i5=lambda a,d,c=ValueError:b if not isinstance(a,bool)and isinstance(a,(int,float))and((b:=_try(lambda:float(a),None,(OverflowError,ValueError,TypeError)))is not None)and _cz(b)else req(False,f'STRICT_FINITE_NUMBER_REQUIRED: {d}',c)
def parse_float(value,*,strip_commas=False):return None if value is None or isinstance(value,bool)or value==''else n if(n:=_try(lambda:(float(t)if(t:=str(value).replace(',','').strip())else None)if strip_commas else float(value),None,(TypeError,ValueError,OverflowError)))is not None and _cz(n)else None
def parse_int(value):return int(n)if(n:=parse_float(value,strip_commas=True))is not None else None
def _f4(g,f,a,*,k,c=_j6):
 if not(is_positive(g)and is_positive(f)and is_finite(a)and(a>=0)and(g<=f)and(c>0)):return
 e=Decimal(str(g));i=Decimal(str(f));h=Decimal(str(a)).quantize(Decimal('0.000000000001'));j=(e+i)/2;d=(j/c).to_integral_value(rounding=ROUND_FLOOR)*c;b=(e/c).to_integral_value(rounding=ROUND_CEILING)*c;return None if b>d else float(min(d,max(b,(max(e,min(j,h))/c).to_integral_value(rounding=ROUND_CEILING if k else ROUND_FLOOR)*c)).quantize(c))
quote_limit_price=lambda bid,ask,*,buy=False,tick='0.01':bid if not buy and ask is None else ask if buy and bid is None else(lambda r:max(bid,min(ask,r))if buy else min(ask,max(bid,r)))(float(((Decimal(str(bid))+Decimal(str(ask)))/2).quantize(Decimal(tick),rounding=ROUND_CEILING if buy else ROUND_FLOOR)));utc_now=lambda:_gk(floor_sec=True);iso_utc=cp.utc_iso;parse_utc_instant=lambda stamp:datetime.strptime(stamp[:19],_cj).replace(tzinfo=_ag);sha256_text=cp.sha256_hex;iso_date=lambda value:_bd(value)if isinstance(value,str)and _j3.fullmatch(value)is not None else None;atomic_write_bytes=lambda path,data:_kg(path,data,fsync_dir=False);atomic_write_json=lambda path,value,*,indent=None,default=None,ensure_ascii=False,allow_nan=True,separators=None,mkstemp_fsync=False:_kg(path,(json.dumps(value,ensure_ascii=ensure_ascii,indent=indent,default=default,allow_nan=allow_nan,separators=separators)+('\n'if mkstemp_fsync else '')).encode(),fsync_dir=mkstemp_fsync);health_entry=lambda venue,underlying,cycle,status,*,expiry=None,read=False,two_sided=False,**extra:{_ad:venue,'underlying':underlying,'expiry':expiry,'cycle':cycle,_cg:status,'read':read,'two_sided':two_sided,**extra};WEEKLY_DTE_BUCKET=(0,14);MONTHLY_DTE_BUCKET=(0,60);_l='THIRD_FRIDAY';_e='HOLIDAY_SHIFT';_w='LATER_LISTED';_i7=(_l,_e,_w);_c5=1;MIDDLE_DELTA=0.25;_g4=1.025;CONSERVATIVE_DELTA_BAND=(0.2,0.3);PROTECTIVE_PUT_DELTA=0.15;PROTECTIVE_PUT_DELTA_BAND=(0.05,0.25);_R=0.0005;_f5=(_ax,_t);_c7='CURRENT';_g5='NEXT';_m={_u:16*60,_aR:17*60+30,'TAIFEX':13*60+30};_T=9*60+30;effective_days=lambda dte:max(int(dte),_c5);_nth_weekday=lambda year,month,weekday,nth:(lambda a:a+timedelta(days=(weekday-a.weekday())%7+7*(nth-1)))(date(year,month,1))if nth>0 else(lambda b:b-timedelta(days=(b.weekday()-weekday)%7))(date(year+(month==12),month%12+1,1)-timedelta(days=1));third_friday,_i6,weekly_window_end=(lambda y,m:_nth_weekday(y,m,4,3),lambda day:day+timedelta(days=6-day.weekday()),lambda as_of:_i6(as_of)+timedelta(days=7));_g1=lambda a,b:(-4 if datetime.combine(_nth_weekday(a.year,3,6,2),datetime.min.time(),_ag)+timedelta(hours=7)<=a<datetime.combine(_nth_weekday(a.year,11,6,1),datetime.min.time(),_ag)+timedelta(hours=6)else-5)if b==_u else(2 if datetime.combine(_nth_weekday(a.year,3,6,-1),datetime.min.time(),_ag)+timedelta(hours=1)<=a<datetime.combine(_nth_weekday(a.year,10,6,-1),datetime.min.time(),_ag)+timedelta(hours=1)else 1)if b==_aR else 8 if b=='TAIFEX'else req(False,f'UNKNOWN_VENUE: {b}')
def _b0(a,c):req(a.tzinfo is not None,'NAIVE_INSTANT');b=a.astimezone(_ag);return(b+timedelta(hours=_g1(b,c))).replace(tzinfo=None)
exchange_date=lambda now_utc,venue:_b0(now_utc,venue).date()
def expiry_day_open(now_utc,venue):return(a:=_b0(now_utc,venue)).hour*60+a.minute<_m[venue]
def us_regular_session_open(now_utc):return(a:=_b0(now_utc,_u)).weekday()<5 and _T<=a.hour*60+a.minute<_m[_u]
@dataclass(frozen=True)
class WeeklyChoice:expiry:date;week:str
def select_weekly_expiry(expiries,as_of,*,expiry_day_open_now=True):a=_i6(as_of);b=[d for d in sorted({d for d in expiries if isinstance(d,date)})if d>as_of or(d==as_of and expiry_day_open_now)];return next((WeeklyChoice(d,_c7)for d in b if d<=a),next((WeeklyChoice(d,_g5)for d in b if a<d<=a+timedelta(days=7)),None))
@dataclass(frozen=True)
class MonthlyChoice:expiry:date;rule:str
def select_monthly(expiries,as_of,*,expiry_day_open_now=True,verified_monthly_expiries=()):f={d for d in expiries if isinstance(d,date)and(not isinstance(d,datetime))};e=set(verified_monthly_expiries);return next((MonthlyChoice(a,_e if c else _l)if(a-as_of).days<=MONTHLY_DTE_BUCKET[1]and a in f else None for g in range(4)for h,i in[divmod(as_of.year*12+as_of.month-1+g,12)]for b in[third_friday(h,i+1)]for c in[[d for d in e if b-timedelta(days=4)<=d<b]]for a in[max(c)if c else b]if a>=as_of and(a!=as_of or expiry_day_open_now)),None)
_h7=lambda a,b:None if a<b or a>weekly_window_end(b)else _c7 if a<=_i6(b)else _g5
def pick_middle(candidates,high_strike,balanced_strike,spot):return None if not(a:=[r for r in candidates if balanced_strike<r[_c]<high_strike])else min(a,key=lambda r:(abs(r[_ai]-MIDDLE_DELTA),-r[_c]))if all((r.get(_ai)is not None for r in a))else min(a,key=lambda r:(abs(r[_c]/spot-_g4),-r[_c]))
_j8=0.04;_r=is_finite;_M=is_positive;_k3=lambda a:0.5*math.erfc(-a/math.sqrt(2));_k5=lambda f,a,c,g,d:None if not all((_M(v)for v in(f,a,c,g)))or not _r(d)else _dt(lambda:((b:=(g*math.sqrt(c))),(e:=(a*math.exp(-d*c))),(h:=((math.log(f)-math.log(a)+d*c)/b+b/2 if _M(b)and _r(e)else float('nan'))),(i:=(h-b)),(h,i,e)if not(math.isnan(h)or math.isnan(i))else None)[-1],None,(ValueError,OverflowError,ZeroDivisionError));_g8=lambda spot,a,q:spot*math.exp(-q*a)if q and _r(q)and _M(spot)and _M(a)else spot
def bs_call_delta(spot,strike,years,vol,rate=_j8,digits=3,q=0.0):return None if(a:=_k5(_g8(spot,years,q),strike,years,vol,rate))is None else(lambda d:d if digits is None else round(d,digits))(_k3(a[0])*(math.exp(-q*years)if q else 1.0))
def _i3(a,c,d,g,f,i,q=0.0):
 if not all((_M(v)for v in(a,c,d)))or not _r(g)or g<0 or(not _r(f))or(not _r(q)):return
 a=_g8(a,d,q);return _dt(lambda:((b:=(c*math.exp(-f*d))),max(b-a if i else a-b,0.0)if _r(b)else None)[-1]if g==0 else None if(h:=_k5(a,c,d,g,f))is None else([((m:=j),(n:=k),(b:=l))for j,k,l in[h]],(e:=(b*_k3(-n)-a*_k3(-m)if i else a*_k3(m)-b*_k3(n))),max(e,0.0)if _r(e)else None)[-1],None,(ValueError,OverflowError))
bs_call_price=lambda s,k,y,v,r=_j8,q=0.0:_i3(s,k,y,v,r,False,q);bs_put_price=lambda s,k,y,v,r=_j8,q=0.0:_i3(s,k,y,v,r,True,q)
def _j9(b,e,c,d,j,f=_j8,q=0.0):
 if not _r(b)or b<0 or(not all((_M(v)for v in(e,c,d))))or(not _r(f))or(not _r(q)):return
 e=_g8(e,d,q);g=_i3(e,c,d,0.0,f,j);i=_dt(lambda:c*math.exp(-f*d)if j else e,None,(ValueError,OverflowError))
 if g is None or not _r(i)or b<g or(b>=i):return
 if b==g:return 0.0
 # Halley/Newton from the Brenner-Subrahmanyam guess (floored at the Manaster-Koehler inflection point) inside a
 # bisection bracket [h,a] that every evaluated sigma tightens; ~5 BS evaluations instead of ~55 bisection steps
 h=0.0;a=math.inf;x=max(math.sqrt(2*math.pi/d)*b/e,math.sqrt(2*abs(math.log(e/c)+f*d)/d))
 for _ in range(200):
  if not h<x<a:x=h/2+a/2 if a<math.inf else max(2*h,1.0)
  if x in(h,a)or not _cz(x):break
  if(k:=_k5(e,c,d,x,f))is None:return
  if(n:=max(k[2]*_k3(-k[1])-e*_k3(-k[0])if j else e*_k3(k[0])-k[2]*_k3(k[1]),0.0))==b:break
  if n<b:h=x
  else:a=x
  if(v:=e*math.exp(-k[0]*k[0]/2)*math.sqrt(d/(2*math.pi)))<=1e-300:x=h/2+a/2 if a<math.inf else 2*x;continue
  s=(n-b)/v;t=1-s*k[0]*k[1]/(2*x);y=x-(s/t if t>0.5 else s)
  if abs(y-x)<=1e-9*x:
   x=y if h<y<a else x;break
  x=y
 return x if _M(x)and _cz(x)else None
implied_vol=lambda p,s,k,y:_j9(p,s,k,y,False);_Z=lambda p,s,k,y:_j9(p,s,k,y,True);_d1=lambda history:(history[_aU],history[_aV])if isinstance(history,dict)and _r(history.get(_aY))and(history[_aY]==61)and _r(history.get(_aU))and _r(history.get(_aV))and(min(history[_aU],history[_aV])>=0)else None;DELTA_UNCERTAINTY_TRIGGER=0.1;_j7={'SOURCE_IV':_bf,_cC:_aQ,'MID_IV':_ax,_t:_t};_d0='Delta 不確定性過高的履約價非單調；僅剔除此不確定合約';_E='Delta 不確定側缺少經核驗的 61 筆調整後收盤價 HV20/HV60，不提供該側策略';_b1='該雙邊報價不能建立可核驗的逐腿 IV 區間；僅剔除此合約';_e5='買賣價差過寬致 Delta 不確定性過高；僅剔除此寬價差合約，同側窄價差合約仍以報價隱含波動率計算';_k4=lambda b,a:a is not None and a[0]-1e-06<=round(b,4)<=a[1]+1e-06;_k1=_bn('E1\\|[QH-],[0-9]{1,5},(?:-|[0-9]+(?:\\.[0-9]+)?)\\|[QH-],[0-9]{1,5},(?:-|[0-9]+(?:\\.[0-9]+)?)');_e9=lambda a:isinstance(a,str)and a.startswith('E1|');_h0=lambda a,history:_b4(a)is not None;cycle_model_wire=lambda calls,puts,call_chosen,put_chosen:f'E1|{_d4(calls,call_chosen)}|{_d4(puts,put_chosen)}';_k6=lambda a,b,put:a[_aH]<=b[_aH]+1e-12 if put else a[_aH]>=b[_aH]-1e-12;_entry=lambda row,*,mode,sigma,bounds,exact:{_c:row[_c],_o:row[_o],_k:row[_k],'mode':mode,'sigma':sigma,'iv_bid':bounds[0],'iv_ask':bounds[1],_aH:exact};_j5=lambda c,b,a,sigma:{**c,_ai:round(b,3),_aH:b,_aA:a,_f:None if a in(_t,_aQ)else round(sigma,4)if sigma is not None else None}
def _U(d,e,b,g):f=_Z if g else implied_vol;c=f(d[_o],e,d[_c],b);a=f(d[_k],e,d[_c],b);return(c,a)if c is not None and a is not None and finite(c)and positive(a)and(0<=c<=a)else None
_g7=lambda d,a,c,b,e:(1-v if e and v is not None else v)if(v:=bs_call_delta(d,a,c,b,digits=None))is not None else None
def quote_delta_uncertainty(row,spot,dte,*,put):
 if not _e2(row)or not positive(spot)or(not finite(dte))or(dte<0)or((a:=_U(row,spot,(d:=(max(dte,1)/365)),put))is None):return
 c,b=(_g7(spot,row[_c],d,e,put)for e in a);return abs(b-c)if finite(c)and finite(b)else None
_g2=lambda e,b,c,*,d:(a:=quote_delta_uncertainty(e,b,c,put=d))is not None and a>DELTA_UNCERTAINTY_TRIGGER;_j1=lambda b,a:None if not finite((v:=b.get(_ai)))or not-1<=v<=1 else-v if a and v<0 else v if not a and v>=0 else None;_e1=lambda d,b,c:None if not positive((a:=d.get(_c)))or(a>=b if c else a<=b)else f"{('Put'if c else 'Call')} 賣出 Bid／買進 Ask 非有效雙邊報價；跳過此合約"if not _e2(d)else f"{('Put'if c else 'Call')} 履約價不可精確顯示到分；跳過此合約"if round(a,2)!=a else None
def _i1(g,f,d):
 a=sorted(g,key=lambda r:(r[_c],r[_o],r[_k]))
 if not a or not any((r[_bi]for r in a)):return a
 e=[r for r in a if not r[_bi]];b=[]
 for c in a:
  if c[_bi]and(b and(not _k6(b[-1],c,f))or((h:=next((r for r in e if r[_c]>c[_c]),None))is not None and(not _k6(c,h,f)))):d.append({_c:c[_c],_ah:_d0})
  else:b.append(c)
 return b
def calculate_side(rows,spot,dte,history,*,put=False,cent_exact_only=True):
 g='puts'if put else 'calls';a=[];b=[]
 for l in rows:
  x=None if not cent_exact_only and(n:=_e1(l,spot,put))is not None and('履約價不可精確顯示到分'in n)else _e1(l,spot,put)
  if x is not None:a.append({_c:l.get(_c)if positive(l.get(_c))else None,_ah:x})
  elif _e2(l)and(l[_c]<spot if put else l[_c]>spot)and(not cent_exact_only or round(l[_c],2)==l[_c]):b.append(l)
 if not b:return{_bE:g,_bm:None,_bp:[],_bF:a,_ah:'本側沒有可核驗、價外、雙邊的完整合約'}
 q=[quote_delta_uncertainty(r,spot,dte,put=put)for r in b];s=[d is not None and d>DELTA_UNCERTAINTY_TRIGGER for d in q];y=[d is not None and d<=DELTA_UNCERTAINTY_TRIGGER for d in q];h=_t if any(s)and(not any(y))else _ax
 if not positive(spot)or not finite(dte)or dte<0:return{_bE:g,_bm:h,_bp:[],_bF:a,_ah:'現價或到期天數不可核驗'}
 if h==_ax:a.extend(({_c:r[_c],_ah:_e5}for r,w in zip(b,s)if w));b=[r for r,w in zip(b,s)if not w]
 if h==_t and(u:=_d1(history))is None:return{_bE:g,_bm:h,_bp:[],_bF:a,_ah:_E}
 k=max(dte,1)/365;z=_Z if put else implied_vol;e=[]
 for c in b:
  j=p=o=f=None;m=''
  if h==_t:
   if(i:=_U(c,spot,k,put))is None or not positive((j:=max((p:=i[0]),min((o:=i[1]),max(*u))))):a.append({_c:c[_c],_ah:_b1});continue
   m=_t;f=_g7(spot,c[_c],k,j,put)
  else:
   if(i:=_U(c,spot,k,put))is None:a.append({_c:c[_c],_ah:_b1});continue
   p,o=i
   if(t:=positive(c.get(_f)))and _k4(c[_f],i)and((A:=_g7(spot,c[_c],k,c[_f],put))is not None):j=c[_f];m='SOURCE_IV';f=A
   elif not t and(v:=_j1(c,put))is not None:f=v;m=_cC
   elif positive((j:=z((c[_o]+c[_k])/2,spot,c[_c],k))):f=_g7(spot,c[_c],k,j,put);m='MID_IV'
  if f is None or not finite(f)or(not 0<=f<=1):a.append({_c:c[_c],_ah:'無可核驗的逐腿 Delta，僅剔除此合約'})
  elif h==_t and _G(c,spot,dte,j,f=put,d=False)is None:a.append({_c:c[_c],_ah:'歷史波動率腿無有效 0.01 價格格點，已拒絕此合約'})
  else:e.append({**_j5(c,f,_j7[m],j),_bi:_g2(c,spot,dte,d=put),_bR:_entry(c,mode=m,sigma=j,bounds=(p,o),exact=f)})
 e=_i1(e,put,a);return{_bE:g,_bm:h,_bp:e,_bF:a,_ah:None if e else _E if h==_t and history is None else '本側已跳過無效或 Delta 非單調合約，無可用履約價'}
_d4=lambda a,c:f"{ {'QUOTE_IMPLIED':'Q','HISTORICAL_VOL':'H',None:'-'}[a['basis']]},{len(a['skipped'])},{(str(b)if(b:=next((x['strike']for x in a['skipped']if x['reason']==_d0),None))is not None else '-')}";_b4=lambda b:None if not _e9(b)or len(b)>100 or _k1.fullmatch(b)is None else f if((f:={}),all((not(n>100000 or(a!='-'and n==0)or(h is not None and(not positive(h))))and[f.__setitem__(e,({'Q':_ax,'H':_t,'-':None}[c],n,h))]for e,g in zip(('calls','puts'),b.split('|')[1:])for c,d,a in[g.split(',')]for n,h in[(int(d),None if a=='-'else float(a))])))[-1]else None;_G=lambda b,c,e,a,*,f,d:(_f4(b[_o],b[_k],g,k=d)if finite((g:=(bs_put_price if f else bs_call_price)(c,b[_c],max(e,1)/365,a)))else None)if _e2(b)and positive(c)and positive(a)else None;limit_from_computed=lambda row,spot,dte,*,put=False,buy=False:_G(row,spot,dte,row[_bR].get('sigma')if isinstance(row.get(_bR),dict)else None,f=put,d=buy)if row.get(_aA)==_t else None
def _V(a,p,m,e,l,*,j,q=False,h=None):
 if not isinstance(a,dict)or not _e2(a)or(not positive(e))or(not finite(l))or(l<0)or((n:=_b4(p))is None)or(not finite((g:=a.get(_ai))))or(not 0<=g<=1):return False
 k=n['puts'if j else 'calls'][0];c=a.get(_aA);f=max(l,1)/365;d=None;b=None
 if k==_t:
  if(o:=_d1(m))is None or c!=_t or(i:=_U(a,e,f,j))is None or(not positive((d:=min(i[1],max(*o,i[0])))))or(_f in a and a[_f]is not None):return False
  if _aX in a and((r:=_G(a,e,l,d,f=j,d=q))is None or not finite(a.get(_aX))or abs(a[_aX]-r)>1e-08):return False
  b=_g7(e,a[_c],f,d,j)
 elif k==_ax and(not _g2(a,e,l,d=j))and(c in(_ax,_bf,_aQ)):
  if c==_aQ:
   if _f in a and a[_f]is not None:return False
   b=g
  elif c==_bf:
   if _f in a and positive(a[_f]):
    if not _k4(a[_f],_U(a,e,f,j)):return False
    d=a[_f]
   else:b=g
  elif not positive((d:=(_Z if j else implied_vol)((a[_o]+a[_k])/2,e,a[_c],f)))or(_f in a and(not finite(a[_f])or abs(a[_f]-round(d,4))>5e-05+1e-12)):return False
  b=_g7(e,a[_c],f,d,j)if d is not None else b
 else:return False
 return b is not None and finite(b)and(abs(g-b)<=0.0005+1e-12)and(h is None or(isinstance(h,(tuple,list))and len(h)==2 and(0<=h[0]<=b<=h[1]<=1)))
_k7=frozenset(tuple('ticker currency hv20 hv60 observations start_date_20 start_date_60 asof_date source_url source_sha256 price_basis'.split()));_j4=frozenset('period1 period2 interval events includeAdjustedClose range'.split());_k2={'USD':_u,'SEK':_aR};_j2=lambda c,b,a:isinstance(c,str)and _rd('[A-Z0-9][A-Z0-9.\\-]{0,31}',c)is not None and('..'not in c)and isinstance(b,str)and(b in _k2)and(type(a)is date)
def _source_url(value,ticker):return False if not isinstance(value,str)or any((ord(c)<=32 or ord(c)==127 or c.isspace()for c in value))or '\\'in value or('#'in value)or(not re.match('^https://query1\\.finance\\.yahoo\\.com(?::443)?/',value))else _dt(lambda:((p:=urlsplit(value)),p.scheme=='https'and p.netloc in('query1.finance.yahoo.com','query1.finance.yahoo.com:443')and(p.path=='/v8/finance/chart/'+ticker)and all((k in _j4 for k,_ in parse_qsl(p.query,keep_blank_values=True))))[-1],False,ValueError)
def valid_historical_volatility(value,ticker,currency,capture_date):
 if(not _j2(ticker,currency,capture_date)or not isinstance(value,dict)or value.keys()!=_k7)or(value[_bH]!=ticker or value[_am]!=currency or any((not is_finite(value[k])or value[k]<0 for k in(_aU,_aV)))or(not is_finite(value[_aY]))or(value[_aY]!=61)or(value[_cT]!=_cA)or(not _source_url(value[_dc],ticker))or(not isinstance(value[_cf],str))or(_rd(_cD,value[_cf])is None)):return False
 a,b,c=(iso_date(value[k])for k in(_dd,_de,_bk));return not any((d is None or d.weekday()>=5 for d in(a,b,c)))and b<a<c and(1<=(capture_date-c).days<=4)and(20<=(c-a).days<=47)and(60<=(c-b).days<=127)
_i4=cp._no_dup_pairs
def from_yahoo_chart(raw,ticker,currency,capture_date,source_url):
 if not _j2(ticker,currency,capture_date)or not _source_url(source_url,ticker)or(not isinstance(raw,bytes))or(not raw)or(len(raw)>8*1024*1024):return
 try:
  k=json.loads(raw,object_pairs_hook=_i4);m=k.get('chart')if isinstance(k,dict)else None;f=m.get('result')if isinstance(m,dict)and m.get('error')is None else None;e=f[0]if isinstance(f,list)and len(f)==1 and isinstance(f[0],dict)else None;j=e.get('meta')if e else None
  if not isinstance(j,dict)or j.get('symbol')!=ticker or j.get(_am)!=currency or(j.get('instrumentType')not in('EQUITY','ETF'))or(j.get('dataGranularity')!='1d'):return
  o=(e.get(_cN)or{}).get('adjclose')if isinstance(e.get(_cN),dict)else None;h=o[0].get('adjclose')if isinstance(o,list)and len(o)==1 and isinstance(o[0],dict)else None;g=e.get(_bI)
  if not isinstance(h,list)or not isinstance(g,list)or len(g)!=len(h)or(not 1<=len(g)<=4096):return
  a=[];b=None
  for i,q in zip(g,h):
   if not is_finite(i):return
   if(s:=exchange_date(datetime.fromtimestamp(i,_ag),_k2[currency]))>=capture_date:continue
   if s.weekday()>=5 or(b is not None and i<=b)or(a and s<=a[-1][0]):return
   b=i;a.append((s,q))
  if len(a)<61 or any((not is_finite(c)or c<=0 for _,c in a[-61:])):return
  d=a[-61:];n=[c for _,c in d];l=[math.log(r)if _cz((r:=(c/p)))and r>0 else math.log(c)-math.log(p)for p,c in zip(n,n[1:])];t=lambda w:math.sqrt(math.fsum(((v-math.fsum(l[-w:])/w)**2 for v in l[-w:]))/(w-1))*math.sqrt(252);u={_bH:ticker,_am:currency,_aU:t(20),_aV:t(60),_aY:61,_dd:d[-21][0].isoformat(),_de:d[0][0].isoformat(),_bk:d[-1][0].isoformat(),_dc:source_url,_cf:hashlib.sha256(raw).hexdigest(),_cT:_cA};return u if valid_historical_volatility(u,ticker,currency,capture_date)else None
 except(ValueError,TypeError,OverflowError,OSError,RecursionError):return
_h9=_bn('^\\d{4}-(?:0[1-9]|1[0-2])-(?:0[1-9]|[12]\\d|3[01])T(?:[01]\\d|2[0-3]):[0-5]\\d:[0-5]\\d(?:\\.\\d+)?(?:Z|[+-](?:[01]\\d|2[0-3]):[0-5]\\d)$');_I=0.2;CARRIED_MAX_AGE_SECONDS=4*86400;_f1={_ci:WEEKLY_DTE_BUCKET,_bv:MONTHLY_DTE_BUCKET};_a6=('cc','csp',_bT);_a1=(_aj,_ab,_aq,_bI);_S=(*_f5,_aQ,_bf);STRATEGY_ROLES=([_cl],[_cl,'BALANCED']);_b9=200;_c6='報價未通過驗證';_b2=frozenset(set('strike bid ask limit_price delta delta_basis'.split()));_f6=frozenset(set('strike bid ask limit_price delta delta_basis role premium_per_contract cash_required annualized_yield breakeven downside_buffer'.split()));_d8=frozenset(set('role call net_premium_per_share max_loss_per_share max_gain_per_share break_even worst_case_net_per_share'.split()));_h1='v213-options-coverage-v1';_g3='SOURCE_COVERAGE_METADATA_ONLY';_d6='v213:options:v2';MAX_COVERAGE_BODY_BYTES=200000;_h8=frozenset(set('CATALOG_COUNT_IS_NOT_INDEPENDENT_CONFIRMATION DECLARED_IS_NOT_COLLECTED_OR_LIVE EOD_INDEX_AND_DELTA_NOT_ADMITTED_BY_THIS_VIEW NO_RAW_QUOTES_IN_THIS_OBJECT ORIGIN_LINEAGE_UNKNOWN_NO_CORROBORATION_METRIC UNCATALOGUED_JURISDICTIONS_ARE_NOT_COVERAGE'.split()));_g6=frozenset('review_before_enable reviewed_public_access automated_access_prohibited licence_required operator_accepted_unlicensed'.split());_f2=frozenset({_bw,_az,_ay,_aa});_a3=_bn('[a-z0-9_]{1,64}');_a7=_bn('[A-Z0-9_]{1,12}');_h5=_bn('[A-Z0-9][A-Z0-9_.-]{0,31}');_i8=_bn(_cD);_f7=_bn('\\d{4}-\\d{2}-\\d{2}T\\d{2}:\\d{2}:\\d{2}(?:\\.\\d{3})?Z');_b=lambda a,b:_i5(a,b,MarketProductValidationError)
def _X(v,b,a):_req(isinstance(v,dict)and set(v)==set(b),a);return v
_c9=lambda d,b,code,*,suffix=None:[_req(_cz(a)and abs(_b(d.get(c),c)-a)<=max(0.005+1e-09 if c==_ca else 0.0001,abs(a)*0.001),f'{code}_DERIVED_MISMATCH: {c}'if suffix is None else f'{code}{suffix}')for c,a in b.items()]
def _g9(d,b,c):
 try:return d()
 except b as a:raise c(a)from a
_f3=lambda a,c,*,b=False:(a if a.tzinfo else a.replace(tzinfo=_ag))if isinstance(a,datetime)else(datetime.now(_ag)if b else None)if not isinstance(a,str)else _g9(lambda:datetime.fromisoformat(a.replace('Z','+00:00')),ValueError,lambda d:MarketProductValidationError(c))
def _g0(b,c):a=iso_date(b)if isinstance(b,str)else None;_req(a is not None and a.isoformat()==b,c);return a
def _c3(d,*,h,c,b=False):f=None if d.get(_o)is None else _b(d[_o],_o);e=None if d.get(_k)is None else _b(d[_k],_k);a=_b(d.get(_aX),_aX);_req({_o,_k}<=set(d)and(not any((s is not None and s<=0 for s in(f,e)))),f'{c}_PRICES_INCONSISTENT');_req(f is not None and e is not None,f'{c}_TWO_SIDED_IV_BRACKET_REQUIRED');_req(f<=a<=e,f'{c}_PRICES_INCONSISTENT');g=(f+e)/2;_req(not h or(a<=g+1e-09 if b else a>=g-1e-09),f'{c}_BUY_LIMIT_OUTSIDE_MODEL_MID_BOUNDS');_req(h or a<=g+1e-09,f'{c}_PRICES_INCONSISTENT');return(f,e,g,a)
has_two_sided_recommendations=lambda cycle:(lambda b,a:(lambda c:bool(c)and all((d[_o]is not None and d[_k]is not None for d in c)))(list(cycle.get(_aO,[]))+([cycle[_bu]]if cycle.get(_bu)is not None else[])+list(b.get('csp',{}).get(_aO,[]))+([a['put'],*(i[_bo]for i in a['items'])]if 'put'in a else[])))(cycle.get(_ac,{}),cycle.get(_ac,{}).get(_bT,{}));_n=lambda a:_aK in a and bool(_try(lambda:valid_historical_volatility(a[_aK],a.get(_bH),a.get(_am),exchange_date(parse_utc_instant(a.get(_bI)),_aR if a.get(_am)=='SEK'else _u)),False,(TypeError,ValueError,AttributeError)));_a8=lambda a:m if _h0((m:=a.get(_cJ)),a.get(_aK)if _n(a)else None)else None
def _c0(c,*,j,h,k,d,b,n,g,f=None):_X(c,_b2,f'{b}_SHAPE');a=_b(c.get(_c),_c);m,l,o,i=_c3(c,h=j,c=b,b=_e9(g)and c.get(_aA)==_t);_req(0<a<h if k else a>h>0,f'{b}_STRIKE_NOT_OUT_OF_THE_MONEY');_req(a==round(a,2),f'{b}_STRIKE_NOT_CENT_EXACT');e=_b(c.get(_ai),_ai);_req(0<e<=1,_ct);_req(d[0]-_R<=e<=d[1]+_R,f'{b}_DELTA_OUTSIDE_BAND');_req(c.get(_aA)in _S and c.get(_aA)is not None,_cs);_req(_V(c,g,f,h,n,j=k,q=j,h=d),f'{b}_SIDE_DELTA_MODEL_INCONSISTENT');return{_c:a,_o:m,_k:l,'mid':o,_aM:i}
def _d3(c,d,a,e=()):
 _X(c,{a,*e,*_a1},'STRATEGY_BLOCK_KEYS')
 for k in _a1:_req(c[k]==d.get(k),f'STRATEGY_LABEL_MISMATCH: {k}')
 _req(isinstance((b:=c[a]),list)and 1<=len(b)<=2 and all((isinstance(i,dict)for i in b)),'STRATEGY_ITEM_COUNT');_req([i.get(_bb)for i in b]in STRATEGY_ROLES,'STRATEGY_ROLES');return b
def _B(l,b,c):
 _req(l in _a6 and isinstance(b,dict),'STRATEGY_BLOCK_INVALID')
 if _aP in b:_req(set(b)=={_aP}and isinstance((t:=b[_aP]),str)and t.strip()and(len(t)<=_b9),'STRATEGY_UNAVAILABLE_INVALID');return
 _req(l!='cc','STRATEGY_CC_BLOCK_MUST_BE_UNAVAILABLE');e=_b(c.get(_bG),_bG);g=c.get('dte');_req(isinstance(g,int)and(not isinstance(g,bool))and(g>=0),_cu);p=effective_days(g);n=CONSERVATIVE_DELTA_BAND;f=_a8(c);d=c.get(_aK)if _n(c)else None;_req(f is not None,'VALID_COMMON_DELTA_MODEL_REQUIRED')
 if l=='csp':
  a=_d3(b,c,_aO)
  for i in a:_X(i,_f6,'CSP_SHAPE')and(h:=_c0({k:i[k]for k in _b2},j=False,h=e,k=True,d=n,b='CSP',n=g,g=f,f=d))and _c9(i,{_ca:h[_aM]*100,'cash_required':h[_c]*100,_bj:h[_aM]/h[_c]*365/p,'breakeven':h[_c]-h[_aM],'downside_buffer':1-h[_c]/e},'CSP')
  _req(len(a)!=2 or a[1][_c]>a[0][_c],'CSP_BALANCED_NOT_HIGHER');return
 a=_d3(b,c,'items',('put',));o=_c0(b['put'],j=True,h=e,k=True,d=PROTECTIVE_PUT_DELTA_BAND,b='COLLAR_PUT',n=g,g=f,f=d)
 for i in a:_X(i,_d8,'COLLAR_SHAPE')and(j:=_c0(i[_bo],j=False,h=e,k=False,d=n,b='COLLAR_CALL',n=g,g=f,f=d))and((m:=(j[_aM]-o[_aM]))is not None)and _c9(i,{'net_premium_per_share':m,'max_loss_per_share':e-o[_c]-m,'max_gain_per_share':j[_c]-e+m,'break_even':e-m,'worst_case_net_per_share':j[_o]-o[_k]},'COLLAR')
 _req(len(a)!=2 or a[1][_bo][_c]<a[0][_bo][_c],'COLLAR_BALANCED_NOT_LOWER');return
def validate_strategies(cycle):
 a=cycle.get(_ac);c=cycle.get(_aO);_req(isinstance(a,dict)and a and(set(a)<=set(_a6)),'STRATEGIES_INVALID');_req(c!=[]or isinstance(a.get('cc'),dict),'STRATEGY_CC_UNAVAILABLE_REQUIRED');_req(c==[]or 'cc'not in a,'STRATEGY_CC_PRESENT_WITH_SUGGESTIONS')
 for n,b in a.items():_B(n,b,cycle)
 _req(not(c==[]and cycle.get(_cY)is None and all((_aP in a.get(n,{_aP:''})for n in('csp',_bT)))),_bO)
def degrade_bad_strategy_blocks(cycle):
 if not isinstance(cycle,dict)or _ac not in cycle:return cycle
 e=dict(cycle);a=cycle[_ac];b={}
 if not isinstance(a,dict):return{k:v for k,v in e.items()if k!=_ac}
 for c,d in(x for x in a.items()if x[0]in _a6):cp.try_do(lambda:(_B(c,d,cycle),b.__setitem__(c,d)),lambda:b.__setitem__(c,{_aP:_c6})if c!='cc'else None,(MarketProductValidationError,TypeError,ValueError,KeyError,AttributeError,OverflowError))
 return{**e,_ac:b}if b else{k:v for k,v in e.items()if k!=_ac}
def _d5(a,d,g,i,c,f):
 _req(f==_bv and d.get(_aO)==[]and(_bu not in d),'MONTHLY_OBSERVATION_NOT_A_STRATEGY');_X(a,tuple('kind strike bid ask last annualized_yield oi volume'.split()),_cx);_req(a['kind']in('TWO_SIDED','NO_TWO_SIDED'),_cx);e=_b(a[_c],'observation.strike');_req(e>g>0 and e==round(e,2)and(i>=0),'MONTHLY_OBSERVATION_STRIKE_DTE');_req(all((a[n]is None or(type(a[n])is int and a[n]>=0)for n in('oi','volume'))),'MONTHLY_OBSERVATION_LIQUIDITY')
 if a['kind']=='TWO_SIDED':b=_b(a[_o],'observation.bid');h=_b(a[_k],'observation.ask');_req(0<b<=h and a['last']is None,'MONTHLY_OBSERVATION_TWO_SIDED')
 else:_req(a[_o]is None and a[_k]is None,'MONTHLY_OBSERVATION_NOT_TWO_SIDED');b=None if a['last']is None else _b(a['last'],'observation.last');_req(b is None or b>0,'MONTHLY_OBSERVATION_LAST')
 if b is None:_req(a[_bj]is None,_cw)
 else:_c9(a,{_bj:b/g*365/c},_cw,suffix='')
 if _ac in d:validate_strategies(d)
 return
def validate_covered_call_cycle(cycle,evaluated_at=None,document_at=None,period=None,*,allow_previous_session=False,max_age_seconds=18000):
 _req(isinstance(cycle,dict)and cycle.get('strategy')==_bN,'COVERED_CALL_CYCLE_INVALID');g=allow_previous_session and cycle.get(_aq)==CARRIED_QUOTE_BASIS;_req(cycle.get(_am)in('USD','SEK')and cycle.get('multiplier')==100 and(cycle.get(_aq)==_aG or g),'COVERED_CALL_CONTRACT_TERMS_INVALID');_req(not g or(evaluated_at is not None and cycle.get(_am)=='USD'and isinstance(cycle.get(_bk),str)),'CARRIED_QUOTE_US_CAPTURE_REQUIRED');_req(str(cycle.get('source','')).strip()and str(cycle.get('provenance','')).startswith('https://'),'MISSING_QUOTE_PROVENANCE');_req((v:=str(cycle.get(_bI,'')).strip())and _h9.match(v)and v.endswith('Z'),_cv);G=_f3(v,_cv);c=_f3(evaluated_at,'INVALID_EVALUATION_TIMESTAMP',b=True);_req(G<=c and(c-G).total_seconds()<=(CARRIED_MAX_AGE_SECONDS if g else max_age_seconds),'FUTURE_TIMESTAMP_REJECTED'if G>c else 'STALE_TIMESTAMP_REJECTED');_req(not g or us_regular_session_open(G),'CARRIED_QUOTE_CAPTURE_NOT_IN_SESSION')
 if document_at is not None and(F:=_f3(document_at,'INVALID_DOCUMENT_TIMESTAMP')):_req((G-F).total_seconds()<=300,'ROW_TIMESTAMP_LATER_THAN_DOCUMENT')
 j=_n(cycle);y=_a8(cycle);A=_aR if cycle.get(_am)=='SEK'else _u;b=None;_req(_aK not in cycle or j,'INVALID_HISTORICAL_VOLATILITY_EVIDENCE');_req(_cJ not in cycle or y is not None,'INVALID_COMMON_DELTA_MODEL')
 if _db in cycle:b=_g0(cycle[_db],'INVALID_SOURCE_QUOTE_DATE');w=exchange_date(G,A);_req(b<=w and b<=exchange_date(c,A),'FUTURE_SOURCE_QUOTE_DATE');_req((w-b).days<=4,'STALE_SOURCE_QUOTE_DATE')
 q=cycle.get('dte');_req(isinstance(q,int)and(not isinstance(q,bool))and(0<=q<=60),_cu)
 if period is not None and(C:=_f1.get(period))is not None:_req(C[0]<=q<=C[1],_cp)
 d=_g9(lambda:datetime.strptime(str(cycle.get('expiry')),'%Y-%m-%d').replace(tzinfo=_ag),ValueError,lambda J:MarketProductValidationError('INVALID_EXPIRY_FORMAT'));_req(d.date()>=c.date(),_cq)
 if evaluated_at and g:z=exchange_date(c.astimezone(_ag),_u);_req(not(d.date()<z or(d.date()==z and(not expiry_day_open(c.astimezone(_ag),_u)))),_cr if d.date()==z else _cq)
 elif evaluated_at:_req(abs((d.date()-c.date()).days-q)<=1,'EXPIRY_DTE_INCONSISTENT');_req(q!=0 or expiry_day_open(c.astimezone(_ag),A),_cr)
 if(D:=cycle.get(_bk))is not None:B=_g0(D,'INVALID_ASOF_DATE');_req((d.date()-B).days==q,'ASOF_DTE_INCONSISTENT');_req(abs((B-G.date()).days)<=1,'ASOF_DATE_NOT_NEAR_TIMESTAMP');_req(b is None or b<=B,'SOURCE_QUOTE_DATE_AFTER_ASOF');h=_h7(d.date(),B);_req(period!=_ci or h is not None,_cp);_req(cycle.get(_bK)is None or cycle.get(_bK)==h,'WEEKLY_WEEK_INCONSISTENT')
 _req(cycle.get(_bK)is None or(cycle.get(_bK)in(_c7,_g5)and period!=_bv),'INVALID_WEEKLY_WEEK');t=third_friday(d.year,d.month);p=t-timedelta(days=4)<=d.date()<t;l=d.date()==t
 if(e:=cycle.get('monthly_rule'))is not None:_req(e in _i7 and period!=_ci,'INVALID_MONTHLY_RULE');_req((l or p)and(e!=_l or l)and(e!=_e or p),'MONTHLY_RULE_INCONSISTENT')
 _req('monthly_nonstandard'not in cycle and(period!=_bv or l or(e in(_e,_w)and p)),'MONTHLY_UNPROVEN_EXPIRY');r=_b(cycle.get(_bG),_bG);m=effective_days(q)
 if(H:=cycle.get(_cY))is not None:_d5(H,cycle,r,q,m,period);return
 a=cycle.get(_aO);_req(isinstance(a,list)and(1<=len(a)<=2 or(not a and _ac in cycle))and all((isinstance(i,dict)for i in a)),_bO if not isinstance(a,list)or not(1<=len(a)<=2 or(not a and _ac in cycle))else 'COVERED_CALL_SUGGESTION_SHAPE');_req([i.get(_bb)for i in a]in([],[_be],[_be,'BALANCED']),'COVERED_CALL_ROLES')
 def o(f):
  n=_b(f.get(_c),_c);_,_,E,x=_c3(f,h=False,c=_bN);_req(n>r>0,'COVERED_CALL_STRIKE_NOT_OUT_OF_THE_MONEY');_req(n==round(n,2),'COVERED_CALL_STRIKE_NOT_CENT_EXACT');_req(abs(_b(f.get('mid'),'mid')-E)<=0.001,'COVERED_CALL_PRICES_INCONSISTENT');_c9(f,{_ca:x*100,'period_yield':x/r,_bj:x/r*365/m,'upside_to_strike':n/r-1},_bN);s=f.get(_ai);_req(s is None or 0<=_b(s,_ai)<=1,_ct);_req(f.get(_bb)!=_be or(s is not None and _b(s,_ai)<=_I),'COVERED_CALL_HIGH_STRIKE_DELTA_ABOVE_LIMIT');_req(f.get(_aA)in _S,_cs);_req(y is not None and _V(f,y,cycle.get(_aK)if j else None,r,q,j=False,h=(0.0,_I)if f.get(_bb)==_be else None),'COVERED_CALL_SIDE_DELTA_MODEL_INCONSISTENT');_req(f.get(_f)is None or _b(f[_f],_f)>0,'INVALID_IMPLIED_VOLATILITY')
  for k in('oi','volume','spread_pct'):_req((I:=f.get(k))is None or _b(I,k)>=0,f'INVALID_LIQUIDITY_FIELD: {k}')
  return n
 for f in a:o(f)
 _req(len(a)!=2 or a[0][_c]>a[1][_c],'COVERED_CALL_HIGH_STRIKE_NOT_HIGHER')
 if(u:=cycle.get(_bu))is not None:_req(isinstance(u,dict),'COVERED_CALL_MIDDLE_SHAPE');_req(len(a)==2,'COVERED_CALL_MIDDLE_NEEDS_TWO_NEIGHBOURS');_req(u.get(_bb)=='MIDDLE','COVERED_CALL_MIDDLE_ROLE');_req(a[0][_c]>o(u)>a[1][_c],'COVERED_CALL_MIDDLE_NOT_BETWEEN')
 if _ac in cycle:validate_strategies(cycle)
 else:_req(a,_bO)
 _req(not g or has_two_sided_recommendations(cycle),'CARRIED_QUOTE_TWO_SIDED_REQUIRED')
coverage_instant=lambda value:isinstance(value,str)and len(value)in(20,24)and(_f7.fullmatch(value)is not None)and _try(lambda:datetime.strptime(value[:19],_cj)is not None,False,ValueError)
def validate_options_coverage_document(doc):
 e=lambda v,q:isinstance(v,str)and q.fullmatch(v)is not None;g=lambda v,q,s,l:v if _req(isinstance(v,list)and 1<=len(v)<=s and all((e(i,q)for i in v)),l)is None else v;j=tuple('schema generated_at purpose options_link catalog_summary providers jurisdictions local_capabilities observed data_completeness notes'.split());m=isinstance(doc,dict)and doc.get('schema')==_dg;_X(doc,(*j,_cH)if m else j,'COVERAGE_SCHEMA_INVALID');_req(doc['schema']in(_h1,_dg)and doc['purpose']==_g3 and(doc['data_completeness']=='NOT_REAUDITED')and coverage_instant(doc['generated_at']),'COVERAGE_HEADER_INVALID');_req(not m or e(doc[_cH],_bn('sha256:[0-9a-f]{64}')),'COVERAGE_CATALOG_VERSION_INVALID')
 if(f:=doc['options_link'])is not None:_X(f,('key','sha256',_ch),_cm);_req(f['key']==_d6 and e(f['sha256'],_i8)and(type(f[_ch])is int)and(1<=f[_ch]<=1900000),_cm)
 a=_X(doc['catalog_summary'],(_aF,_cX,_cb),_bM);_req(all((type(a[k])is int and 0<=a[k]<=32 for k in(_aF,_cX)))and type(a[_cb])is bool,_bM);_req(isinstance((d:=doc['notes']),list)and len(d)<=8 and(len(set(d))==len(d))and all((isinstance(n,str)and n in _h8 for n in d)),'COVERAGE_NOTES_INVALID');_req(all((isinstance(doc[k],list)and len(doc[k])<=p for k,p in((_ao,32),(_an,32),(_cQ,8),('observed',64)))),'COVERAGE_BOUNDS_INVALID');h=[];b={}
 for r in doc[_ao]:
  _X(r,tuple('provider_id name authority jurisdictions data_roles rights_status rights_reviewed_at adapter_status runtime_enabled line_quote_eligible public_admission declared'.split()),_aC);g(r[_an],_a7,8,_aC);g(r[_br],_a3,8,_aC);_req(r[_at]is None or iso_date(r[_at])is not None,_aC);_req(e(r[_ab],_a3)and all((isinstance(r[k],str)and 1<=len(r[k])<=120 and(not any((ord(c)<32 for c in r[k])))for k in('name','authority')))and(r[_aj]in _g6)and(r[_al]in _f2)and(type(r[_ak])is bool)and(type(r[_aN])is bool)and(r['public_admission']in('ADMITTED','NOT_ADMITTED'))and(r['declared']=='CATALOG_DECLARED_UNVERIFIED'),_aC);h.append(r[_ab])
  for c in r[_an]:
   if r[_ab]not in b.get(c,()):b.setdefault(c,[]).append(r[_ab])
 _req(len(set(h))==len(h),_aC);_req(a[_aF]==len(doc[_ao]),_bM)
 for r in doc[_an]:_X(r,('code',_cc,_aF),_bc);o=g(r[_cc],_a3,32,_bc);_req(e(r['code'],_a7)and r[_aF]==len(o)and(type(r[_aF])is int),_bc)
 _req([(r['code'],r[_cc])for r in doc[_an]]==sorted(b.items()),_bc)
 for r in doc[_cQ]:_X(r,('market',_cG,_cg),_cn)and _req(e(r['market'],_bn('[A-Z]{2,12}'))and r[_cG]=='COVERED_CALL_DELAYED_LOCAL_CANDIDATE'and(r[_cg]=='LOCAL_UNADMITTED_NO_CATALOG_IDENTITY'),_cn)
 for r in doc['observed']:_X(r,tuple('provider_id jurisdiction venue instrument_kind quote_basis publication_scope cycle_count ticker_key_count quote_as_of_max'.split()),_co)and _req(e(r[_ab],_a3)and e(r[_af],_a7)and e(r[_ad],_h5)and(r[_aL]==_aI)and(r[_aq]in(_aG,_bz))and(r[_ap]==_aB)and(type(r[_cI])is int)and(1<=r[_cI]<=100000)and(type(r[_df])is int)and(1<=r[_df]<=100000)and coverage_instant(r['quote_as_of_max']),_co)
 return
def _object(path,err=PublicOptionsProviderError):a=_g9(lambda:json.loads(path.read_text(_bJ)),json.JSONDecodeError,lambda b:err(f'Invalid JSON in {path}: {b}'));req(isinstance(a,dict),f'Expected an object in {path}',err);return a
_c8=(_af,_ad,_aL,_aq,_ap);_F=(_af,_ad,_bq,_ap);req(set(_c8)==_i0,_cB);_Y=lambda order:lambda a:tuple((a[k]for k in order))if isinstance(a,dict)and set(a)==set(order)and all((isinstance(a[k],str)for k in order))else None;_J=lambda f,g,d,b:lambda p:bool((a:=(f.get(p.get('id'))if isinstance(p.get('id'),str)else None))and isinstance((c:=p.get(_p)),list)and c and(p.get(_aj)==g)and(p.get(_aD)is None)and(p.get(_al)in d)and(p.get(_at)==a[_d][_ae])and(p.get(_d)==a[_d])and all((b(e)in a[_Q]for e in c)));_b3=lambda a:bool((p:=_try(lambda:urlsplit(str(a or ''))))and p.scheme.casefold()=='https'and p.hostname and(not p.username)and(not p.password)and(p.port in(None,443)));_f8=lambda a:(d:=_bd(a))is not None and d<=_gk().date();_c4=lambda p:p.get(_aj)==_as and p.get(_aD)is True and(p.get(_al)==_K);_f9=_Y(_c8);_a9=_J(_v,OPERATOR_ACCEPTED_STATUS,_j,_f9);_e6=lambda p:_c4(p)or _a9(p)
def _d2(d,p,*,j,n,k=_c8,g=_a5,f=lambda e:((e[_aL]not in _b6,'scope instrument_kind is not an admissible kind'),(e[_aq]not in _e3,'scope quote_basis is not admissible'))):
 h=_Y(k);b=[f'{d}: enabled/eligible provider requires admitted_scopes and review_valid_through']if j and(_p not in p or _ar not in p)else[]
 if _ar in p:a=_bd(p.get(_ar));c=_bd(p.get(_at));b.extend((f'{d}: {m}' for o,m in((a is None,'review_valid_through must be a real YYYY-MM-DD date'),(a is not None and(c is None or a<c),'review_valid_through must not precede a valid rights_reviewed_at'),(a is not None and c is not None and(a>=c)and j and(a<n),_EXPIRED))if o))
 if _p in p and((i:=p.get(_p)),(l:=p.get(_an)),not isinstance(i,list)or not i)[-1]:return b+[f'{d}: admitted_scopes must be a non-empty array']
 if _p in p:
  for e in i:b.extend([f'{d}: each admitted scope needs exactly the string keys {sorted(k)}']if h(e)is None else(f'{d}: {r}' for q,r in((not isinstance(l,list)or e[_af]not in l,'scope jurisdiction must be one of the provider jurisdictions'),(not _k0.fullmatch(e[_ad]),'scope venue is malformed'),*f(e),(e[_ap]not in g,'scope publication_scope is not admissible'))if q))
 return b
_e8={_aE:(False,'==',_aa,'prohibited source must set automated_access_allowed=false','prohibited source requires a review date','prohibited source adapter must be not_permitted'),_aW:(False,'==',_aa,'licence-required source cannot allow unlicensed automated access','licence-required source requires a review date','licence-required source adapter must be not_permitted'),_as:(True,'!=',_aa,_da,'reviewed public access requires a review date','reviewed public access cannot use a not_permitted adapter')};_i9={'official_authority':False,_aj:'unreviewed','production_eligible':False,'line_live_fetch_eligible':False,_ak:False,'paid':False,'ibkr_or_broker_derived':False,'may_be_used_when_current_public_data_enabled':False,'may_be_published_as_current':False,'replacement_required_before_external_live_options':True}
def audit_public_options_providers(root=ROOT,today=None):
 a=[];a1=today or _gk().date();c=_object(root/_au/_cV);h=_object(root/_au/'public-options-development-provider.json');y=_object(root/_au/'runtime-policy.json');u=tomllib.loads((root/'cloud'/'wrangler.v342.production.template.toml').read_text(_bJ));s=(root/'scripts'/'build_market_quotes_options.py').read_text(_bJ);G=set('schema_version purpose automatic_activation owner_watchlist_inheritance ibkr_or_broker_account_fallback paid_fallback production_quote_provider_selected providers'.split());H=sorted(set(c)-G);a.extend((f'public-options-provider-candidates.json: {d}' for m,d in((H,f"unknown top-level field(s): {', '.join(H)}"),(c.get(_ce)!=2,'schema_version must be 2'),*((c.get(k)is not False,f'{k} must be false')for k in(_bS,_cS,_bV,_bZ)),(type(c.get(_aZ))is not bool,'production_quote_provider_selected must be a boolean'))if m));req(isinstance((g:=c.get(_ao)),list),'public options candidates require a providers array',PublicOptionsProviderError)
 if len(g)<8:a.append('public options candidate catalog must contain at least eight providers')
 N=set();F=set();z=set();w=set();l=[];b={_aJ:0,_bA:0,_bl:0,'rej':0,_by:0,_cd:0,_bX:0}
 for i,p in enumerate(g):
  O=f'providers[{i}]'
  if not isinstance(p,dict):a.append(f'{O}: provider must be an object');continue
  j=str(p.get('id')or '').strip();H=sorted(set(p)-(_y|_b7));W=sorted(_y.difference(p));a.extend((f'{O}: {d}' for m,d in((H,f"unknown field(s): {', '.join(H)}"),(W,f"missing field(s): {', '.join(W)}"),(not j,'id is required'),(bool(j and j in N),f'duplicate id {j}'))if m));N.add(j);C=j or O
  if(R:=str(p.get('authority')or '').strip()):z.add(R)
  for P,a0,a2 in((p.get(_an),F,_an),(p.get(_br),w,_br)):
   if not isinstance(P,list)or not P:a.append(f'{C}: {a2} cannot be empty')
   else:a0.update((str(x).strip()for x in P if str(x).strip()))
  a.extend((f'{C}: {d}' for m,d in(*((not _b3(p.get(f)),f'{f} must be safe HTTPS')for f in(_bx,_bD)),(not isinstance(p.get(_bC),str)or not p[_bC].strip(),_cZ))if m));E=p.get(_aj);M=p.get(_al);q=p.get(_aD);o=p.get(_at);a.extend((f'{C}: {d}' for m,d in((E not in _z,_cP),(M not in _b5,_cO),(q is not None and type(q)is not bool,_cF))if m))
  if E==_bB:b[_by]+=1;a.extend((f'{j}: {d}' for t,d in((q is not None,'pending rights review requires automated_access_allowed=null'),(o is not None,'pending rights review requires rights_reviewed_at=null'),(M==_aa,'pending source cannot be marked not_permitted without a decision'))if t))
  elif E in _e8:B,op,A,J,K,V=_e8[E];b['rej'if E==_aE else _cd if E==_as else _by]+=0 if E==_aW else 1;a.extend((f'{j}: {d}' for t,d in((q is not B,J),(not _f8(o),K),(M!=A if op=='=='else M==A,V))if t))
  elif E==OPERATOR_ACCEPTED_STATUS:
   b[_bX]+=1;n=_v.get(j);a.extend((f'{j}: {d}' for t,d in((n is None,f'{OPERATOR_ACCEPTED_STATUS} is accepted only for the pinned operator decisions'),(q is not None,'operator-accepted provider requires automated_access_allowed=null (no rights review exists)'),(M not in _j,'operator-accepted provider requires a candidate or reviewed adapter'),(not _f8(o),'operator-accepted provider requires a real, non-future decision date'))if t))
   if n is not None:T=n[_d];a.extend((f'{j}: {d}' for m,d in((p.get(_d)!=T,_cR),(o!=T[_ae],'operator-accepted provider requires rights_reviewed_at equal to the decision date'),(isinstance(p.get(_p),list)and(not all((_f9(e)in n[_Q]for e in p[_p]))),'admitted_scopes must be a subset of the pinned operator-accepted scopes'))if m))
  if _d in p and E!=OPERATOR_ACCEPTED_STATUS:a.append(f'{C}: operator_decision is allowed only with rights_status {OPERATOR_ACCEPTED_STATUS}')
  if j in _i:a.extend((f'{j}: {d}' for t,d in((E!=_aE,'provider is pinned as automation-prohibited'),(q is not False,'pinned provider cannot allow automated access'),(M!=_aa,'pinned provider cannot receive an executable adapter'))if t))
  a.extend((f'{C}: {f} must be a boolean' for f in(_ak,_aN)if type(p.get(f))is not bool));Y=p.get(_ak)is True;Z=p.get(_aN)is True;X=_c4(p);Q=_a9(p)
  if Y or Z:b[_bl]=b[_bl]+1;a.extend((f'{j}: {d}' for m,d in(((not Q,'enabled/eligible operator-accepted provider does not satisfy its pinned decision'),)if E==OPERATOR_ACCEPTED_STATUS else((E!=_as,'enabled/eligible provider lacks rights review'),(q is not True,'enabled/eligible provider does not allow automation'),(M!=_K,'enabled/eligible provider lacks reviewed adapter')))if m))
  if Y!=Z:a.append(f'{j}: runtime_enabled and line_quote_eligible must change atomically')
  if Y and Z and(X or Q):b[_aJ]=b[_aJ]+1;l.append(j);b[_bA]=b[_bA]+int(bool(X))
  a.extend(_d2(C,p,j=Y or Z,n=a1))
 if _i.difference(N):a.append('automation-prohibited provider decisions were removed from the catalog')
 a.extend((d for m,d in((len(F)<6,'public options candidates lack jurisdictional diversity'),(len(z)<8,'public options candidates lack authority diversity'),(not any(('quote'in r for r in w)),'public options candidates lack quote-oriented roles'),(not any(('open_interest'in r for r in w)),'public options candidates lack open-interest roles'))if m));a.extend((f'public-options-development-provider.json: {k} must be {U!r}' for k,U in _i9.items()if h.get(k)!=U))
 if h.get(_ab)!='yfinance_unreviewed_delayed':a.append('Development provider must be explicitly identified as unreviewed yfinance')
 D=u.get('vars')if isinstance(u.get('vars'),dict)else{};I=str(D.get('CURRENT_PUBLIC_DATA_ENABLED')or '').casefold()=='true';L,S=(y.get(k)if isinstance(y.get(k),dict)else{}for k in('line','data'));a.extend((d for m,d in((b[_bA]==0 and I,'cloud/wrangler.v342.production.template.toml: CURRENT_PUBLIC_DATA_ENABLED must remain false without an eligible provider'),(b[_aJ]==0 and c.get(_aZ)is not False,'production_quote_provider_selected must remain false'),(b[_aJ]>0 and c.get(_aZ)is not True,'eligible provider requires explicit production_quote_provider_selected=true'),('import yfinance as yf'not in s,'Public option builder development-provider classification is stale'),('fetch_options_ibkr'in s or 'options_service'in s,'Public option builder must not import broker/provider orchestration'),(L.get('ibkr_bridge')is not False or L.get('brokerage_connection')is not False,'runtime-policy.json: LINE broker boundary must remain false'),(S.get('required_sources_must_be_free')is not True,'runtime-policy.json: public option sources must remain free-only'))if m));return(a,{'candidate_count':len(g),'authority_count':len(z),'jurisdiction_count':len(F),'data_role_count':len(w),'pending_rights_count':b[_by],'automation_prohibited_count':b['rej'],'reviewed_public_access_count':b[_cd],'operator_accepted_count':b[_bX],'runtime_enabled_count':sum((isinstance(v,dict)and v.get(_ak)is True for v in g)),'line_quote_eligible_count':sum((isinstance(v,dict)and v.get(_aN)is True for v in g)),'attempted_activation_count':b[_bl],_cL:b[_aJ],'fully_eligible_provider_ids':sorted(l),'development_provider':h.get(_ab),_cb:c.get(_aZ)})
class PublicOptionPolicy:
 __slots__=(_bh,);__init__=lambda self,providers:object.__setattr__(self,_bh,copy.deepcopy(providers));provider_ids=lambda self:sorted(self._providers);provider=lambda self,provider_id:copy.deepcopy(self._providers.get(provider_id))
 def __setattr__(self,name,value):raise AttributeError('PublicOptionPolicy is immutable')
_EXPIRED='review_valid_through has passed for an enabled/eligible provider';_hard=lambda f:[x for x in f if not x.endswith(_EXPIRED)]
def load_public_option_policy(root=ROOT,today=None):return _try(lambda:(lambda d:(lambda a,c:PublicOptionPolicy({})if a or c.get(_aZ)is not True or(not isinstance((b:=c.get(_ao)),list))or any((not isinstance(p,dict)for p in b))else PublicOptionPolicy({str(p['id']):p for p in b if p.get(_ak)is True and p.get(_aN)is True and _e6(p)and((e:=_bd(p.get(_at)))is not None)and((f:=_bd(p.get(_ar)))is not None)and(e<=d<=f)and(f>=e)and _b3(p.get(_bx))and _b3(p.get(_bD))and isinstance(p.get(_p),list)and p[_p]}))(_hard(audit_public_options_providers(root,today=d)[0]),_object(root/_au/_cV)))(today or _gk().date()),PublicOptionPolicy({}))
def public_option_cycle_admission(cycle,policy):
 if not isinstance(policy,PublicOptionPolicy)or not isinstance(cycle,dict):return OPTION_RIGHTS_NOT_ADMITTED
 a={f:cycle.get(f)for f in _h3};p=policy.provider(a[_ab])if not any((type(v)is not str or not v for v in a.values()))else None;b=p.get(_p)if p else None;d,c=(str(cycle.get(k)or '').strip().upper()if isinstance(cycle.get(k),str)else '' for k in(_bH,_am));return OPTION_RIGHTS_NOT_ADMITTED if not(isinstance(b,list)and any((isinstance(s,dict)and all((s.get(k)==a[k]for k in _i0))for s in b)))or((a[_ad]==_cy or a[_af]=='SE')and(d and(not d.endswith('.ST'))or(c and c!='SEK')))or((a[_ad]==_bg or a[_af]==_u)and(c and c!='USD'or('.'in d and '.'+d.rsplit('.',1)[1]in _h6)))else None
_e4=ROOT/_au/_cW;_a2={_bw,_az,_ay,_aa};_C={'yahoo_finance_daily_prices':{_d:{_av:_bQ,'item':'D1',_ae:_bL,_aw:'_archive/rollout-v330-20261108/OPERATOR-DECISION-V35-RESTORE-SCOPE-20261126.txt'},_aT:_cE,_Q:frozenset({(_bP,'YAHOO_CHART_1D',_cK,'daily_adjusted_close',_aB)})}};_h4=set(_cM.split());_b8=(_af,_ad,_aL,_aq,_ap);_i2=_bd;PublicPricesProviderError=type('PublicPricesProviderError',(ValueError,),{});_e7=lambda a:_dt(lambda:((p:=urlsplit(str(a or ''))),p.scheme.casefold()=='https'and bool(p.hostname)and(not p.username)and(not p.password)and(p.port in(None,443)))[-1],False,ValueError);_j0=lambda a:frozenset(b)if isinstance(a,list)and a and all((isinstance(r,dict)and set(r)==set(_b8)and all((str(r[k])for k in _b8))for r in a))and all((b:=[tuple((str(r[k])for k in _b8))for r in a]))else frozenset()
def _c1(j=None,*,m=None):
 h=m or _gk().date();c=j/_au/_cW if j else _e4;d={};e=[]
 try:i=json.loads(c.read_text(_bJ))
 except(OSError,ValueError):return{_aS:{},_bt:['CATALOG_UNAVAILABLE']}
 if not isinstance(i,dict)or i.get(_ce)!=1 or(not isinstance(i.get(_ao),list)):return{_aS:{},_bt:['CATALOG_SCHEMA_INVALID']}
 if any((i.get(k)is not False for k in(_bS,_bV,_bZ))):return{_aS:{},_bt:['CATALOG_SAFETY_FLAGS_INVALID']}
 for a in i[_ao]:
  if(n:=('PROVIDER_FIELDS_INCOMPLETE'if not isinstance(a,dict)or not _h4<=set(a)else((f:=str(a['id'])),(b:=a[_aj]),f'PROVIDER_ENUM_INVALID:{f}'if b not in _z or a[_al]not in _a2 else f'PROVIDER_URL_INVALID:{f}'if not _e7(a[_bx])or not _e7(a[_bD])else ''if not(a[_ak]is True and a[_aN]is True)else((o:=_i2(a.get(_ar))),(p:=_i2(a.get(_at))),(g:=_j0(a.get(_p))),f'PROVIDER_WINDOW_OR_SCOPE_INVALID:{f}'if o is None or p is None or h>o or(not g)else(f'PROVIDER_PIN_MISMATCH:{f}'if(l:=_C.get(f))is None or a.get(_d)!=l[_d]or a.get(_aT)!=l[_aT]or(not g<=l[_Q])or(a[_al]not in{_az,_ay})else None)if b==OPERATOR_ACCEPTED_STATUS else(f'PROVIDER_REVIEWED_INVALID:{f}'if a[_aD]is not True or a[_al]!=_ay else None)if b==_as else f'PROVIDER_RIGHTS_NOT_ADMITTED:{f}')[-1])[-1])):e.append(n)
  elif n is None:d[f]={'id':f,_aj:b,_aT:str(a.get(_aT)or _cE),_ar:o.isoformat(),_Q:g,_d:a.get(_d)}
 return{_aS:d,_bt:e}
price_provider_admitted=lambda pid,root=None,*,today=None:pid in _c1(root,m=today)[_aS];_a=_bY;_s=_ay;DATA_RIGHTS_NOT_ADMITTED='DATA_RIGHTS_NOT_ADMITTED';_W=frozenset({_bB,_as,_aE,_aW,_a});_N=frozenset({_bw,_az,_s,_aa});_h=frozenset({_az,_s});_a0=frozenset(set('schema_version purpose automatic_activation owner_watchlist_inheritance ibkr_or_broker_account_fallback paid_fallback providers'.split()));_q=frozenset(set('id name authority jurisdictions data_roles official_url rights_evidence_url rights_status automated_access_allowed rights_reviewed_at review_notes adapter_status runtime_enabled line_display_eligible'.split()));_O=frozenset({_p,_ar,_d});DATA_SCOPE_KEYS=frozenset({_af,_ad,_bq,_ap});_f0=frozenset(set('equity_daily_adjusted_close analyst_consensus listing_directory issuer_monthly_revenue exchange_notice_metadata statutory_financial_filings issuer_zh_names macro_ppi_series issuer_fundamentals_timeseries fx_reference_rates exchange_eod_statistics exchange_market_statistics exchange_delayed_options'.split()));_H=frozenset({_ba});_d7=(_ab,_af,_ad,_bq,_ap);_g={'yahoo_finance_daily_quotes':{_d:{_av:_bQ,_bs:'D1',_ae:_bL,_aw:_bU},_Q:frozenset({(m,'YAHOO_FINANCE_EQUITY',_cK,_ba)for m in tuple('US TW SE EU JP KR UK HK'.split())})},'yahoo_finance_earnings_trend':{_d:{_av:_bQ,_bs:'D2',_ae:_bL,_aw:_bU},_Q:frozenset({(_bP,'YAHOO_EARNINGS_TREND','analyst_consensus',_ba)})},'yahoo_finance_fundamentals_timeseries':{_d:{_av:'OPERATOR-DECISION-V42-D3-20261201',_bs:'D3',_ae:'2026-12-01',_aw:_ck},_Q:frozenset({(_bP,'YAHOO_FUNDAMENTALS_TIMESERIES','issuer_fundamentals_timeseries',_ba)})},'asx_markitdigital_options':{_d:{_av:'OPERATOR-DECISION-V600-GLOBAL-LIVE-20261206',_bs:'D7',_ae:'2026-12-06',_aw:_ck},_Q:frozenset({('AU','ASX_MARKITDIGITAL','exchange_delayed_options',_ba)})}};_x=frozenset(set('twse_openapi_public tpex_openapi_public fss_dart_public_filings fsa_edinet_public_filings wikidata_zh_labels bls_public_data_ppi'.split()));PublicDataProviderError=type('PublicDataProviderError',(ValueError,),{})
def DATA_object(path):return _object(path,PublicDataProviderError)
_h2,_e0,_L,_c2,_P=(_b3,_bd,lambda value,today:(d:=_e0(value))is not None and d<=today,_Y(_F),lambda p:p.get(_aj)==_as and p.get(_aD)is True and(p.get(_al)==_s));_D=_J(_g,_a,_h,_c2);_A=lambda p:_P(p)or _D(p);req(set(_F)==DATA_SCOPE_KEYS,_cB)
def DATA_scope_findings(label,p,*,enabled,today):return _d2(label,p,j=enabled,n=today,k=_F,g=_H,f=lambda e:((e[_bq]not in _f0,'scope data_kind is not admissible'),))
def _a4(E=ROOT,A=None):
 f=[];v=A or datetime.now(_ag).date();s=DATA_object(E/_au/_cU);f.extend([*(f"public-data-provider-rights-v1.json: {u} top-level field(s): {', '.join(l)}" for u,l in(('unknown',sorted(set(s)-_a0)),('missing',sorted(_a0-set(s))))if l),*(['public-data-provider-rights-v1.json: schema_version must be 1']if s.get(_ce)!=1 else[]),*(f'public-data-provider-rights-v1.json: {D} must be false' for D in(_bS,_cS,_bV,_bZ)if s.get(D)is not False)]);cp.req(not(not isinstance((c:=s.get(_ao)),list)or len(c)<8),'public data rights catalog requires at least 8 providers',PublicDataProviderError);z=set();a=[];r=[];n=[]
 for G,p in enumerate(c):
  w=f'providers[{G}]'
  if not isinstance(p,dict):f.append(f'{w}: provider must be an object')
  else:
   d=p.get('id');o=not isinstance(d,str)or not d.strip()or d!=d.strip();b=''if o else d;x=b or w;f.extend([*(f"{w}: {u} field(s): {', '.join(l)}" for u,l in(('unknown',sorted(set(p)-(_q|_O))),('missing',sorted(_q-set(p))))if l),*(f'{w}: {k}' for j,k in((o,'id must be a non-empty trimmed string'),(bool(b and b in z),f'duplicate id {b}'))if j)])
   if b:z.add(b)
   y=p.get(_aj);B=p.get(_al);i=p.get(_aD);m=p.get(_at);f.extend((f'{x}: {k}' for j,k in(*((not _h2(p.get(t)),f'{t} must be safe HTTPS')for t in(_bx,_bD)),(not isinstance(p.get(_bC),str)or not p[_bC].strip(),_cZ),*((not isinstance(p.get(H),list)or not p[H],f'{H} cannot be empty')for H in(_an,_br)),(y not in _W,_cP),(B not in _N,_cO),(i is not None and type(i)is not bool,_cF))if j))
   if y==_as:n.append(b);f.extend((f'{b}: {k}' for j,k in((i is not True,_da),(not _L(m,v),'reviewed public access requires a valid non-future review date'),(B==_aa,'reviewed public access cannot use not_permitted adapter'))if j))
   elif y==_a:
    r.append(b);h=_g.get(b);f.extend((f'{b}: {k}' for j,k in((h is None,f'{_a} is accepted only for pinned operator decisions'),(i is not None,'operator-accepted provider requires automated_access_allowed=null'),(B not in _h,'operator-accepted provider requires candidate or reviewed adapter'),(not _L(m,v),'operator-accepted provider requires a real non-future decision date'))if j))
    if h is not None:C=h[_d];f.extend((f'{b}: {k}' for j,k in((p.get(_d)!=C,_cR),(m!=C[_ae],'rights_reviewed_at must equal the pinned decision date'),(isinstance(p.get(_p),list)and(not all((_c2(e)in h[_Q]for e in p[_p]))),'admitted_scopes must be a subset of pinned operator-accepted scopes'))if j))
   elif y==_bB and(i is not None or m is not None or B==_aa):f.append(f'{b}: pending rights review invariants violated')
   else:y in(_aE,_aW)and(i is not False or not _L(m,v)or B!=_aa)and f.append(f'{b}: prohibited/licence-required invariants violated')
   _d in p and y!=_a and f.append(f'{x}: operator_decision allowed only with {_a}');f.extend((f'{x}: {t} must be a boolean' for t in(_ak,_bW)if type(p.get(t))is not bool));F=p.get(_ak)is True;q=p.get(_bW)is True;F!=q and f.append(f'{b}: runtime_enabled and line_display_eligible must change atomically');(F or q)and(f.append(f'{b}: enabled operator-accepted provider fails pinned decision check')if y==_a and(not _D(p))else y!=_a and(not _P(p))and f.append(f'{b}: enabled provider lacks rights review and reviewed adapter'));F and q and _A(p)and a.append(b);f.extend(DATA_scope_findings(x,p,enabled=F or q,today=v))
 (g:=sorted((set(_g)|_x)-z))and f.append(f"pinned data providers missing from catalog: {', '.join(g)}");return(f,{'provider_count':len(c),'operator_accepted_ids':sorted(r),'reviewed_public_access_ids':sorted(n),'fully_eligible_ids':sorted(a),_cL:len(a)})
class PublicDataProviderPolicy:
 __slots__=(_bh,)
 def __init__(self,providers):object.__setattr__(self,_bh,copy.deepcopy(providers));return
 def __setattr__(self,name,value):raise AttributeError('PublicDataProviderPolicy is immutable')
 provider_ids=lambda self:sorted(self._providers)
 def provider(self,provider_id):return copy.deepcopy(a)if(a:=self._providers.get(provider_id))is not None else None
def load_public_data_policy(root=ROOT,today=None):
 def b():c=today or datetime.now(_ag).date();return PublicDataProviderPolicy({})if _hard(_a4(root,A=c)[0])else PublicDataProviderPolicy({str(p['id']):p for p in DATA_object(root/_au/_cU)[_ao]if p.get(_ak)is True and p.get(_bW)is True and _A(p)and((d:=_e0(p.get(_at)))is not None)and((a:=_e0(p.get(_ar)))is not None)and(d<=c<=a)and(a>=d)})
 return _try(b,PublicDataProviderPolicy({}))
def public_data_source_admission(claim,policy):
 if not isinstance(policy,PublicDataProviderPolicy)or not isinstance(claim,dict):return DATA_RIGHTS_NOT_ADMITTED
 a={c:claim.get(c)for c in _d7}
 if any((type(v)is not str or not v for v in a.values())):return DATA_RIGHTS_NOT_ADMITTED
 p=policy.provider(a[_ab]);b=p.get(_p)if p else None;return None if isinstance(b,list)and any((isinstance(s,dict)and all((s.get(k)==a[k]for k in DATA_SCOPE_KEYS))for s in b))else DATA_RIGHTS_NOT_ADMITTED
