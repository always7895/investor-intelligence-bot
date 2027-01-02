#!/usr/bin/env python3
from __future__ import annotations;import sys as _sys_p,pathlib as _pl_p;_sd_p=str(_pl_p.Path(__file__).resolve().parent);_sd_p in _sys_p.path or _sys_p.path.insert(0,_sd_p);import marshal,math,re,statistics,sys,unicodedata;from datetime import date,datetime,timedelta,timezone;from pathlib import Path;from typing import Any;import bottleneck_top20_v3 as top20,core_primitives as cp;_DO,_FF,_PF,_TC=cp._day_ord,cp.finite_float,cp.pos_float,cp.try_call;from collections import Counter;import bisect,copy;from itertools import groupby;import hashlib,operator,os;from urllib.parse import quote;import revenue_consensus_quarterly as sc,sqlite3,time;import urllib.parse,urllib.request;ROOT=Path(__file__).resolve().parents[1];CIK_FILE=re.compile(r"CIK\d{10}\.json");DEFAULT_REL,WAL_BATCH_SIZE,WAL_CHECKPOINT_BYTES=Path("data")/"cache"/"global_pit.sqlite",5000,64*1024*1024;SCHEMA=(cp.safe_read_json(ROOT/"config/bottleneck-search-catalog-v1.json")or{}).get("pit_schema")or"";JURISDICTIONS:dict[str,tuple[str,int]]={"US":("sec-edgar",1),"TW":("tw-mops",30),"JP":("jp-edinet",1),"KR":("kr-opendart",1),"HK":("hkex-news",7),"OTHER":("issuer-quarterly",91)};_SUFFIX_JUR,QUARTER_FILING_DUE_DAYS,NONSEC_LAG_DAYS={".TW":"TW",".TWO":"TW",".T":"JP",".KS":"KR",".KQ":"KR",".HK":"HK"},100,{"quarterly":60,"annual":90};jurisdiction_of=lambda symbol:"US"if"."not in(a:=str(symbol or"").strip().upper())else _SUFFIX_JUR.get("."+a.rsplit(".",1)[1],"OTHER");_z=lambda r:{"symbol":r[0],"terminal_status":r[1],"terminal_date":r[2],"observed_at_utc":r[3],"source_id":r[4]};_asof_cutoffs=lambda asof:(str(asof)[:10],str(asof)if"T"in str(asof)else f"{str(asof)[:10]}T23:59:59Z");
_PC=cp.py_cat();Z_=_PC['sm_gu_z'].split('\n');_Aj,_GA,_ML=isinstance,getattr,460;_k,_l,_n,_y,_A,_B,_E,_G,_I,_J,_K,_L,_M,_N,_O,_P,_R,_S,_T,_V,_W,_Y,_aa,_ab,_ac,_ag,_ah,_aj,_al,_am,_an,_aq,_as,_at,_az,_aA,_aB,_aC,_aD,_aE,_aF,_aG,_aH,_aI,_aJ,_aK,_aL,_aM,_aN,_aO,_aP,_aQ,_aR,_aS,_aT,_aU,_aV,_aW,_aX,_aY,_aZ,_a2,_a3,_a4,_a7,_a9,_ba,_bd,_bf,_bh,_bk,_bl,_bm,_bn,_bo,_bp,_bq,_br,_bs,_bt,_bu,_bv,_bw,_bx,_by,_bz,_bA,_bB,_bC,_bD,_bE,_bF,_bG,_bH,_bI,_bJ,_bK,_bL,_bM,_bN,_bO,_bP,_bQ,_bR,_bS,_bT,_bU,_bV,_bW,_bX,_bY,_bZ,_b0,_b2,_b3,_b4,_b6,_b7,_b8,_ca,_cb,_cc,_cd,_ce,_cf,_cg,_ch,_cj,_ck,_cl,_cm,_co,_cp,_cq,_cr,_cs,_cu,_cv,_cw,_cx,_cy,_cz,_cA,_cB,_cC,_cD,_cE,_cF,_cG,_cH,_cI,_cJ,_cK,_cL,_cM,_cN,_cO,_cP,_cQ,_cR,_cS,_cT,_cU,_cV,_cW,_cX,_cY,_cZ,_c0,_c1,_c3,_c4,_c5,_c6,_c7,_c8,_c9,_da,_db,_dc,_dd,_de,_df,_dh,_di,_dj,_dk,_U17,_U36,_U38,_U5,_U6,_U9,_q0,_q1,_q2,_q3,_q8,_b5,_ci,_ct,_dg,_dl,_dm,_dn,_do,_dr,_dt,_du,_dv,_dw='cik',Z_[298],Z_[273],'symbol',Z_[98],Z_[573],Z_[299],'config',Z_[138],Z_[239],Z_[300],'facts','layer','basis','filed',Z_[398],Z_[274],'gross_margin',Z_[183],'flags','end',Z_[171],Z_[359],'ticker','gates','yoy',Z_[301],'sector','utf-8','units','asof','form','ccy',Z_[399],Z_[209],Z_[210],Z_[240],Z_[241],Z_[333],Z_[604],Z_[605],Z_[606],Z_[607],'layers','state','data','val',Z_[334],Z_[574],Z_[360],'hits','raw',Z_[112],Z_[302],Z_[303],Z_[575],Z_[608],Z_[609],Z_[184],'shards','cache','stale','lines','rows',Z_[23],Z_[65],Z_[400],Z_[172],Z_[401],Z_[173],Z_[174],Z_[185],Z_[211],Z_[275],Z_[335],Z_[336],Z_[337],Z_[338],Z_[361],Z_[576],Z_[610],Z_[611],Z_[612],Z_[613],'px_usd','reason','passed','phase','rules','start','code','bars','unit','-wal',Z_[33],Z_[34],Z_[48],Z_[83],Z_[402],Z_[113],Z_[403],Z_[404],Z_[405],Z_[153],'capex_to_revenue',Z_[175],Z_[406],Z_[186],Z_[187],Z_[407],Z_[188],Z_[212],Z_[213],Z_[214],Z_[242],Z_[243],Z_[244],Z_[276],Z_[277],Z_[304],Z_[305],Z_[339],Z_[340],Z_[362],Z_[363],Z_[364],Z_[577],Z_[578],Z_[614],Z_[615],Z_[616],'limits','phases','slices',Z_[408],Z_[409],Z_[410],Z_[411],Z_[28],Z_[53],Z_[412],Z_[66],Z_[67],Z_[413],Z_[414],Z_[415],Z_[416],Z_[84],Z_[417],Z_[418],Z_[419],Z_[420],Z_[114],Z_[421],Z_[422],Z_[423],Z_[424],Z_[425],Z_[426],Z_[139],Z_[427],Z_[428],Z_[603],Z_[176],Z_[189],Z_[429],Z_[35],Z_[215],Z_[216],Z_[217],Z_[245],Z_[246],Z_[247],Z_[278],Z_[279],Z_[280],Z_[281],Z_[306],Z_[307],Z_[308],Z_[309],Z_[310],Z_[311],Z_[312],Z_[341],Z_[342],Z_[343],Z_[617],'label',Z_[579],'name','id','score',Z_[29],Z_[115],Z_[344],Z_[430],Z_[431],Z_[345],Z_[346],Z_[154],Z_[190],Z_[191],'fcf_margin',Z_[36],Z_[37],Z_[432],Z_[99],Z_[116],Z_[117],Z_[433];_o={"GBp":"GBP","GBX":"GBP","GBx":"GBP","ZAc":"ZAR","ZAC":"ZAR","ILA":"ILS"}
def _norm_ccy(a):
 s=str(a or"").strip()
 if not s:return None
 if s in _o:return _o[s],.01
 return"CNY"if s.upper()=="CNH"else s.upper(),1.
def fx_usd(c,fx_rates):
 a=_norm_ccy(c)
 if a is None:return None
 if a[0]=="USD":return 1.
 b=_PF((fx_rates or{}).get(a[0]));return b*a[1]if b is not None else None
def connect(path=_ch,*,readonly=False):
 a=c=None
 try:
  if((a:=sqlite3.connect(_ch))if str(path)==_ch else(p:=Path(path),[cp.assert_no_reparse(s,err=Z_[95])for s in(p,p.with_name(p.name+_bH),p.with_name(p.name+"-shm"))],a:=sqlite3.connect(Z_[639]+(""if(b:=p.resolve().as_posix()).startswith("/")else"/")+quote(b,safe="/:")+Z_[600],uri=True)if readonly else(p.parent.mkdir(parents=True,exist_ok=True),c:=sqlite3.connect(str(p)),c.execute(_cD),c.execute(_cy))[1]),[a.execute(f"PRAGMA {x}")for x in(Z_[167],Z_[168],Z_[169],*((Z_[64],Z_[64])if str(path)!=_ch else()))],not readonly)[-1]:
   if(e:={r[1]for r in a.execute(Z_[540])})and _cW not in e:
    with a:a.execute(Z_[519]);a.executescript(SCHEMA);a.execute(Z_[520]);a.execute(Z_[521])
   else:a.executescript(SCHEMA)
   d={r[1]for r in a.execute(Z_[522])};[a.execute(f"ALTER TABLE prices_daily ADD COLUMN {f} REAL")for f in("open","high","low")if f not in d]
  return a
 except Exception:
  for x in(a,c):x and x.close()
  raise
def _a(conn,c=WAL_CHECKPOINT_BYTES):
 try:
  if(a:=next((r[2]for r in conn.execute(_cN).fetchall()if r[1]=="main"and r[2]),""),a and(b:=Path(a+_bH)).is_file()and b.stat().st_size>c and not conn.in_transaction)[-1]:conn.execute(Z_[498]);return True
 except(sqlite3.Error,OSError):pass
 return False
def close_safely(conn):
 if conn is None:return
 try:conn.execute(Z_[499])if conn.total_changes and not conn.in_transaction else None
 except sqlite3.Error:pass
 finally:conn.close()
def upsert_fx_daily(conn,rows):
 a=[(c,d,b,str(r.get(_cg)or r.get("source")or Z_[329]))for r in rows if(c:=str(r.get(_as)or r.get(_J)or"").strip().upper())and cp.canonical_day(d:=r.get(Z_[390])or r.get("date")or r.get("as_of"))and(b:=_PF(r.get(_bn)if _bn in r else r.get("rate")))is not None]
 with conn:conn.executemany(Z_[485],a)
 return len(a)
spot_fx_usd=lambda conn,ccy,g,fallback=None,h=10:(None,_b5)if(a:=_norm_ccy(ccy))is None else(1.,Z_[326])if(b:=a[0])=="USD"else(e,Z_[262])if(e:=(_PF(d[0])or 0.)*a[1]if conn is not None and cp.canonical_day(c:=str(g or"")[:10])and(d:=conn.execute(Z_[568],(b,c,c)).fetchone())else 0.)and _DO(c)-_DO(d[1])<=h else(f,Z_[25])if(f:=fx_usd(ccy,fallback)or e or None)else(None,_b5)
def flow_avg_fx_usd(conn,ccy,i,k,j,fallback=None):
 if(e:=_norm_ccy(ccy))is None:return None,_b5
 (b,c),h,g=e,str(i or"")[:10],min(str(k or"")[:10],str(j or"")[:10])
 if b=="USD":return 1.,_ct
 if conn is not None and cp.canonical_day(h)and cp.canonical_day(g)and h<=g and(d:=conn.execute(Z_[523],(b,h,g)).fetchone())and d[1]>=.8*5/7*(_DO(g)-_DO(h)+1)and(f:=_PF(d[0]))is not None:return f*c,_ct
 a,_=spot_fx_usd(conn,ccy,g,fallback,366);return(a,Z_[25])if a is not None else(None,_b5)
terminals_asof=lambda conn,asof,symbols=None:(lambda keep:{r[0]:_z(r)for r in conn.execute(Z_[541],(str(asof)[:10],)).fetchall()if keep is None or r[0]in keep})(None if symbols is None else{str(s).upper()for s in symbols});_UV=Z_[395];_UX=Z_[365]+_UV.replace(",",Z_[347]);_UP=f"INSERT INTO prices_daily(symbol,trade_date,{_UV})VALUES(?,?,?,?,?,?,?,?,?)ON CONFLICT(symbol,trade_date)DO UPDATE SET({_UV})=({_UX})WHERE({_UV})IS NOT({_UX})"
def upsert_prices(conn,rows):
 for i in(a:=[(str(r[_y]).upper(),r[_br],o,h,e,c,d,b,r.get(_as))for r in rows if cp.canonical_day(r.get(_br))and(c:=_PF(r.get("close")))is not None and((o:=_FF(r.get("open")))is None or o>0)and((h:=_FF(r.get("high")))is None or h>0)and((e:=_FF(r.get("low")))is None or e>0)and((d:=_FF(r.get(Z_[207])))is None or d>0)and((b:=_FF(r.get(Z_[385])))is None or b>=0)and(e is None or h is None or e<=h)],range(0,len(a),WAL_BATCH_SIZE))[-1]:
  with conn:conn.executemany(_UP,a[i:i+WAL_BATCH_SIZE])
 with conn:conn.executemany(Z_[486],{r[:1]for r in a if r[0][-3:]in(".AX",".NZ")})
 _a(conn);return len(a)
_bi=lambda t:cp.req(t is None or _Aj(t,int)and not _Aj(t,bool)and t in(1,2,3),f"INVALID_TIER:{t!r}")or t
def clamp_future_filed_dates(db_path,today=None):
 t=str(today or time.strftime(Z_[593],time.gmtime()))[:10];c=connect(db_path)
 try:
  with c:return c.execute(Z_[504],(t,t,t)).rowcount
 finally:close_safely(c)
def upsert_fundamentals(conn,rows,m=()):
 for k,(g,j)in((b:=[],a:=[]),[((l:=_bi(r.get("tier")),d:=str(r.get("metric")or r.get(Z_[640])or"").strip(),h:=str(r.get(_cW)or"").strip()),c:=r.get(Z_[357])or(h[:10]if cp.canonical_day(h[:10])else None),(b if h else a).append((str(r[_y]).upper(),d,r[_cd],c,h,float(r["value"]),r.get(_as),l,str(r.get(_cg)or Z_[329])))if d and cp.canonical_day(r.get(_cd))and cp.canonical_day(c)and c>=r[_cd]and _FF(r.get("value"))is not None else None,None)[-1]for r in rows],e:=[(g,f[i:i+WAL_BATCH_SIZE])for g,f in((Z_[552],b),(Z_[553],a))for i in range(0,len(f),WAL_BATCH_SIZE)]or[("",[])],enumerate(e))[-1]:
  with conn:conn.executemany(g,j)if g else None;conn.executemany(Z_[505],list(m))if m and k==len(e)-1 else None
 _a(conn);return len(b)+len(a)
prices_asof=lambda conn,symbol,asof,limit=60:conn.execute(Z_[506],(str(symbol).upper(),asof,int(limit))).fetchall()[::-1]
def pit_rows(conn,asof,symbols=None,*,min_period_end=None,metrics=None):
 a,q=_asof_cutoffs(asof),Z_[441];f,g="",[]
 if symbols is not None:
  if not(b:=sorted({str(s).upper()for s in symbols if str(s or"").strip()})):return[]
  f+=Z_[442];g.append(json.dumps(b))
 if min_period_end:f+=Z_[85];g.append(str(min_period_end)[:10])
 if metrics:f+=Z_[3];g.append(json.dumps(sorted(set(metrics))))
 c=conn.execute(q.format(f),(*g,a[0],a[0],a[1]));i=[];h=None;d=None;e=99
 for r in c:
  k=r[:3];t=99 if r[5]is None else r[5]
  if k!=h:
   if d is not None:i.append(d[:6])
   h,d,e=k,r,t
  elif(t,d[6:])<(e,r[6:]):d,e=r,t
 if d is not None:i.append(d[:6])
 return i
def pit_series(conn,asof,symbols=None,*,min_period_end=None,metrics=None):
 g=pit_rows(conn,asof,symbols,min_period_end=min_period_end,metrics=metrics);h=cp.gc.isenabled()
 if h and len(g)>5000:cp.gc.disable()
 try:
  b={}
  for e,a,d,f,c,_ in g:b.setdefault(e,{}).setdefault(a,[]).append({_B:d,_n:c,_aC:{_aQ:float(f)}})
  return b
 finally:
  if h and len(g)>5000:cp.gc.enable()
def radar_dv_floor(cfg):a,b=float((cfg.get(_ac)or{}).get(_cv,5e6)),cfg.get(_bX)or{};return min(a,float(b.get(_de,a)))if b.get(_ck)else a
_LB_CACHE:dict={};_LQ_CACHE:dict={};_lb_stat=lambda conn:tuple(tuple(x)if isinstance(x,list)else x for x in ds)if(ds:=_db_stat(conn))is not None else None
def _last_bars(conn,asof,lo,n,symbols=None):
 if n<=0 or symbols is not None and not(b:=sorted({str(s).upper()for s in symbols if str(s or"").strip()})):return{}
 dk=_lb_stat(conn);ck=None if dk is None else(dk,asof,lo,n,None if symbols is None else tuple(b))
 if ck is not None and(c:=_LB_CACHE.get(ck))is not None:return{k:list(v)for k,v in c.items()}
 a,p=(Z_[487],())if symbols is None else(Z_[488],(json.dumps(b),));d={}
 for r in conn.execute(f"{a} SELECT p.symbol, p.trade_date, p.close, p.adj_close, p.volume, p.ccy FROM sk JOIN prices_daily p ON p.symbol = sk.s AND p.trade_date <= ? AND p.trade_date >= COALESCE((SELECT p2.trade_date FROM prices_daily p2 WHERE p2.symbol = sk.s AND p2.trade_date <= ? AND p2.trade_date >= ? ORDER BY p2.trade_date DESC LIMIT 1 OFFSET ?), ?) WHERE sk.s IS NOT NULL ORDER BY p.symbol, p.trade_date",(*p,asof,asof,lo,n-1,lo)):d.setdefault(r[0],[]).append(r)
 if ck is not None:
  if len(_LB_CACHE)>=8:_LB_CACHE.clear()
  _LB_CACHE[ck]=d;return{k:list(v)for k,v in d.items()}
 return d
def liquidity_screen(conn,asof,cfg,fx_rates,out=None,symbols=None,*,bars=None):
 t=cfg.get(_ac)or{};c,o,p,i=int(t.get(Z_[236],20)),float(t.get(_c4,1.)),radar_dv_floor(cfg),date.fromisoformat(asof);mb=int(t.get(_bk,cfg.get(_bk,2)));dk=None if out is not None or bars is not None else _lb_stat(conn);fk=None if dk is None else _TC(lambda:tuple(sorted((fx_rates or{}).items())),None,TypeError);lk=None if fk is None else(dk,asof,c,o,p,mb,None if symbols is None else tuple(sorted({str(s).upper()for s in symbols if str(s or"").strip()})),fk)
 if lk is not None:
  try:lh=_LQ_CACHE.get(lk)
  except TypeError:lk=lh=None
  if lh is not None:return{k:dict(v)for k,v in lh[0].items()},dict(lh[1])
 l,j=(i-timedelta(days=c*3+10)).isoformat(),(i-timedelta(days=10)).isoformat();d=_last_bars(conn,asof,l,c,symbols)if bars is None else bars
 if out is not None:out.update(d)
 k,g,b=set(terminals_asof(conn,asof)),{},{};a={Z_[76]:0,_b5:0,Z_[128]:0,_dg:0,Z_[249]:0}
 for u in sorted(d):
  if u in k:a[Z_[255]]=a.get(Z_[255],0)+1;continue
  e=d[u]
  if len(e)<c:a[Z_[76]]+=1;continue
  n=e[-1][5];m=b[n]if n in b else b.setdefault(n,spot_fx_usd(conn,n,asof,fallback=fx_rates)[0])
  if m is None:a[_b5]+=1;continue
  q=e[-1][1]
  if q<j:a[Z_[128]]+=1;continue
  f=float(e[-1][2])*m;s=sorted(float(r[3]if r[3]is not None else r[2])*float(r[4])for r in e if r[4]is not None);nm=len(s);h=((s[nm>>1]if nm&1 else.5*(s[(nm>>1)-1]+s[nm>>1]))if nm else 0.)*m
  if f<o:a[_dg]+=1
  elif h<p:a[Z_[249]]+=1
  elif sum(1 for r in e[-5:]if r[4]is not None and r[4]<=0)>=mb:a[Z_[381]]=a.get(Z_[381],0)+1
  else:g[u]={_by:round(f,4),Z_[382]:round(h,2),"last":q,_as:n}
 if lk is not None:
  if len(_LQ_CACHE)>=8:_LQ_CACHE.clear()
  _LQ_CACHE[lk]=(g,a);return{k:dict(v)for k,v in g.items()},dict(a)
 return g,a
_x=lambda asof,a:a is None or a<(asof.replace(day=10)if asof.day>=10 else(asof.replace(day=1)-timedelta(days=1)).replace(day=10))
def build_refresh_queue(conn,asof,symbols=(),*,limit=None):
 h,g=date.fromisoformat(asof),set(terminals_asof(conn,asof));d={(r[0],r[1]):r for r in conn.execute(Z_[500])};j=[]
 for i in sorted({str(s).upper()for s in symbols}|{k[0]for k in d}):
  if i in g:continue
  n=jurisdiction_of(i);f,e=JURISDICTIONS[n];l=d.get((i,f));a=(m.date()if(m:=cp.parse_utc_iso(l[3]))else None)if l else None;c=cp.parse_iso_day(l[2])if l else None
  if a is not None and a>h:a=None
  if c is not None and c>h:c=None
  if a is None:b,B=1e2+1./e,Z_[256]
  else:
   b,B=(h-a).days/e,Z_[257]
   if n=="TW"and _x(h,a):b,B=max(b,1.)+.5,Z_[225]
   if c is None or(h-c).days>QUARTER_FILING_DUE_DAYS:b,B=b+2.,Z_[122]
   if b<1.:continue
  j.append({_y:i,_cg:f,Z_[291]:n,_bz:B,Z_[258]:round(b,4)})
 j.sort(key=lambda r:(-r[Z_[258]],r[_y]));return j[:limit]if limit else j
_feature=lambda series:(b:=[r for r in series.get(_A,[])if r[_aC][_aQ]>0],c:=b[-1].get(_n)if b else None,a:=[(r[_B],r[_aC][_aQ])for r in b if r.get(_n)==c],{_l:None,_J:c,_bz:Z_[32]}if len(a)<5 else(e:=lambda i:b[-1]if(b:=[v for d,v in a[:i]if 330<=_DO(a[i][0])-_DO(d)<=400])else None,(g:=cp.yoy_ratio(a[-1][1],e(len(a)-1)),f:=cp.yoy_ratio(a[-2][1],e(len(a)-2))),h:={r[_B]:r[_aC][_aQ]for r in series.get(_aR,[])if r.get(_n)==c},{_E:a[-1][0],_l:g,_Y:f,_K:sum(v for _,v in a[-4:]),_S:cp.gross_margin_from(a[-1][1],h.get(a[-1][0])),_J:c or None,_bz:None if g is not None else Z_[135]})[-1])[-1];run_global_funnel=lambda conn,asof,cfg,fx_rates=None,symbols=None,*,queue_limit=None:(lambda d,e:(lambda c,series:(lambda b:{_cq:a,_an:asof,"stage0":{Z_[634]:len(d)+sum(e.values()),_bA:len(d),Z_[597]:e},Z_[270]:c,Z_[271]:b,Z_[391]:sorted(b,key=lambda s:(b[s][_l]is None,-(b[s][_l]or 0.),-b[s][Z_[382]],s)),Z_[392]:series,Z_[393]:terminals_asof(conn,asof)})({s:{**_feature(series.get(s,{})),**d[s]}for s in d}))(build_refresh_queue(conn,asof,d,limit=queue_limit),pit_series(conn,asof,d)))(*liquidity_screen(conn,asof,cfg,fx_rates,a:={},symbols));open_runtime_store=lambda root:None if not(a:=Path(root)/DEFAULT_REL).is_file()else _TC(lambda:connect(a,readonly=True),None,(sqlite3.Error,ValueError,OSError));CONFIG=ROOT/_G/Z_[54];RPO_MAX_STALE_DAYS,OPS=200,{">=":operator.ge,"<=":operator.le,">":operator.gt};FACT_TAXONOMIES={*cp.REVENUE_TAGS,(_aE,_aS),(Z_[194],_aS),(_aE,Z_[250]),(_aE,Z_[443]),(Z_[194],Z_[313]),(_aE,Z_[444]),("dei",Z_[445]),(_aE,Z_[446])};load_config=lambda p=CONFIG:copy.deepcopy(v)if(v:=_stat_memo(Path(p),_JSON_MTIME_CACHE,24,lambda q:json.loads(q.read_text(_al))))is not None else json.loads(Path(p).read_text(_al));config_sha256=lambda path=CONFIG:hashlib.sha256(path.read_bytes()).hexdigest();ANNUAL_QUARTERLY,FPI_FORMS=frozenset(("10-K",Z_[622],"10-KT","10-Q","20-F","40-F")),frozenset(("20-F","40-F"));us_listed,SPAC_SIC,FUND_SIC,TRUST_SIC=lambda e:bool(e)and not e.lower().startswith("otc"),frozenset(("6770",)),frozenset(("6722","6726","6221")),frozenset(("6792",));SPAC_NAME,FUND_NAME,TRUST_NAME,DERIVATIVE_SUFFIX=re.compile(Z_[447],re.I),re.compile(Z_[448],re.I),re.compile(Z_[449],re.I),re.compile(Z_[450]);WINDOW_DAYS,_DAY=1096,re.compile(Z_[451]);LEGACY_BUCKETS=_ci,"FUND","TRUST",_dv,Z_[55];BUCKETS=Z_[75],Z_[100],Z_[56],_ci,"FUND","TRUST",_dl,_dt;base_form=lambda a:a[:-2]if a.endswith("/A")else a
def usable_day(filed):
 a=filed+timedelta(days=1)
 while a.weekday()>=5:a+=timedelta(days=1)
 return a
def parse_exchange_lines(m):
 g=json.loads(m.decode());b,e=g.get("fields"),g.get(_aK);cp.req(_Aj(b,list)and _Aj(e,list)and{_k,_ab,_U5,_U38}<=set(b),Z_[16]);h,l,j,i=(b.index(k)for k in(_k,_ab,_U5,_U38));c={}
 for d in e:
  try:f,a=int(d[h]),str(d[l]or"").strip().upper()
  except(TypeError,ValueError,IndexError):continue
  if f>0 and a:c[f,a]={_k:f,_ab:a,_U5:str(d[j]or"").strip(),_U38:str(d[i]or"").strip()}
 return[c[k]for k in sorted(c)]
filing_index=lambda facts:sorted({(a,b)for a,f in{(r.get("filed"),r.get("form"))for d in((facts or{}).get("facts")or{}).values()for e in d.values()for c in(e.get("units")or{}).values()for r in c}if(b:=base_form(str(f or"")))in ANNUAL_QUARTERLY and isinstance(a,str)and _DAY.fullmatch(a)});is_derivative,structural_bucket,_filer=lambda ticker,a:bool(DERIVATIVE_SUFFIX.search(ticker))or len(ticker)==5 and ticker[-1]in"WUR"and ticker[:-1]in set(a),lambda name,sic:_ci if sic in SPAC_SIC or not sic and SPAC_NAME.search(name)else"FUND"if sic in FUND_SIC or FUND_NAME.search(name)else"TRUST"if sic in TRUST_SIC or TRUST_NAME.search(name)else None,lambda c:(b:=max(f for f,_ in c))and("FPI"if{a for f,a in c if f==b}<=FPI_FORMS else Z_[591])
def legacy_members(asof,legacy,p,filings,sic,listing=None):
 j,e,h,c=[],Counter(),0,0;l,k,listing=sorted(legacy,key=lambda x:x[_k]),(asof-timedelta(days=WINDOW_DAYS)).isoformat(),listing or{}
 for i in l:
  d,a=i[_k],(i.get(_ab)or"").upper();b=structural_bucket(i.get(_U5)or"",sic.get(d))
  if b is None and d in listing and(listing[d]is None or listing[d]<k):b=_dv
  g=[(f,o)for f,o in filings.get(d)or[]if f>=k and usable_day(date.fromisoformat(f))<=asof]
  if b is None and not g:b=Z_[55]
  if b:e[b]+=1;c+=int(b==_ci and sic.get(d)not in SPAC_SIC)
  else:n=bool(i.get("own"));h+=int(a in p and not n);j.append({_k:d,_U5:i.get(_U5)or"","filer":_filer(g),_a3:[a]if a and(n or a not in p)else[],"bt":True,**({"own":True}if n else{}),**({"xd":listing[d]}if listing.get(d)else{})})
 return j,{_aV:len(l),Z_[370]:len(j),Z_[314]:{b:e[b]for b in LEGACY_BUCKETS},Z_[371]:sum(not m[_a3]for m in j),Z_[253]:h,Z_[489]:sum(bool(m.get("own"))for m in j),_cZ:c}
def build(asof,lines,filings,sic,legacy=(),listing=None):
 e:dict[int,list[dict[str,Any]]]={}
 for u in lines:e.setdefault(u[_k],[]).append(u)
 d,a,g,c,i=[],Counter(),0,0,[]
 for p in sorted(e):
  j=sorted(e[p],key=lambda x:x[_ab]);q=j[0][_U5];o=[x for x in j if us_listed(x[_U38])]
  if not o:a[Z_[100]if any(x[_U38].lower().startswith("otc")for x in j)else Z_[75]]+=1;n=[x[_ab]for x in j];i.append({_k:p,_ab:([t for t in n if not is_derivative(t,n)]or n)[0],_U5:q,"own":True});continue
  h=[x[_ab]for x in o];k=[t for t in h if not is_derivative(t,h)];g+=len(h)-len(k)
  if not k:a[Z_[56]]+=1
  elif b:=structural_bucket(q,sic.get(p)):a[b]+=1;c+=int(b==_ci and sic.get(p)not in SPAC_SIC)
  elif(w:=filings.get(p))is None:a[_dl]+=1
  elif not(r:=[(f,y)for f,y in w if usable_day(date.fromisoformat(f))<=asof]):a[_dt if w else _dl]+=1
  else:d.append({_k:p,_U5:q,"filer":_filer(r),_a3:k})
 l={_an:asof.isoformat(),_aV:len(e),Z_[348]:len(d),Z_[314]:{b:a[b]for b in BUCKETS},Z_[218]:sum(len(m[_a3])for m in d),Z_[195]:sum(len(m[_a3])>1 for m in d),Z_[452]:g,_cZ:c,Z_[282]:Z_[2],Z_[366]:Z_[129]};s,l["legacy"]=legacy_members(asof,[x for x in legacy if x[_k]not in e]+i,{x[_ab]for x in lines},filings,sic,listing);return{_an:asof.isoformat(),Z_[618]:d+s,Z_[619]:l}
def pit_facts(facts,asof):
 o={}
 for t,g in FACT_TAXONOMIES:
  if u:={u:r for u,w in(facts.get(_L,{}).get(t,{}).get(g)or{}).get(_am,{}).items()if(r:=[r for r in w if str(r.get(_O,"9999"))<=asof])}:o.setdefault(t,{})[g]={_am:u}
 return{_k:facts.get(_k),_L:o}
features=lambda facts,cik,asof,*,offerings_12m=None,late_notices_12m=None:None if(a:=top20.sec_fundamentals("",cik,pit_facts(facts,asof)))is None else((b:=a.get(_Y),c:=a[_U17]if a.get(_bx)and(date.fromisoformat(a[_E])-date.fromisoformat(a[_bx])).days<=RPO_MAX_STALE_DAYS else None),{_an:asof,_E:a[_E],_O:a[_O],_l:a[_l],_Y:b,_ba:None if b is None else a[_l]-b,_P:a[_P],_U17:c,_aD:a[_aD],_b3:offerings_12m,_bd:late_notices_12m,_aB:round(top20.capture_score({**a,_U17:c})[0],4)})[-1];evaluate,run=lambda a,cfg=None:(lambda c:{_bC:{r[_U6]:Z_[629]if(v:=None if a is None else a.get(r["input"]))is None else"PASS"if OPS[r["op"]](v,r[Z_[394]])else"FAIL"for r in c[_bC]if r["status"]==Z_[233]},_aB:None if a is None else a[_aB],Z_[626]:[]if a is None or not a.get(_bd)else[Z_[150]]})(cfg or load_config()),lambda b,cfg=None:(lambda c:[{_k:a[_k],_an:a[_an],**evaluate(a[Z_[271]],c)}for a in b])(cfg or load_config());VERSION,WINDOW_YEARS,REFRESH_DAYS=3,6,7;SCAN_RULES,RECORD_FILE,CONCEPTS=(Z_[17],Z_[12],Z_[18]),re.compile(Z_[86]),cp.PIT_CONCEPTS
def compact_facts(facts,today):
 g,n=(today-timedelta(days=int(365.25*WINDOW_YEARS))).isoformat(),{}
 for i,j in sorted(CONCEPTS):
  a={}
  for h,l in((((facts.get(_L)or{}).get(i)or{}).get(j)or{}).get(_am)or{}).items():
   o,d={},[]
   for r in l:
    e,b=r.get(_W),r.get(_O)
    if _Aj(e,str)and _Aj(b,str)and b>=e>=g and _FF(r.get(_aL))is not None:o.setdefault((r.get(_bD)or"",e),[]).append({**({_bD:r[_bD]}if r.get(_bD)else{}),_W:e,_aL:r[_aL],_O:b,_aq:r.get(_aq)or""})
   for k in sorted(o):
    c=None
    for f in sorted({x[_O]for x in o[k]}):
     m={}
     for x in sorted(o[k],key=lambda x:(float(x[_aL]),str(x.get(_aq)or""))):
      if x[_O]==f:m.setdefault(float(x[_aL]),x)
     if len(m)>1 or c is None or len(c)>1 or set(m)!=set(c):d+=list(m.values());c=m
   if d:a[h]=d
  if a:n.setdefault(i,{})[j]={_am:a}
 return{_k:facts.get(_k),_L:n}
def record(facts,cik,today,g=None):
 if((b:=compact_facts(facts,today),f:=(today-timedelta(days=int(365.25*WINDOW_YEARS))).isoformat()),(e:=[list(x)for i,x in enumerate(filing_index(facts))if i==0 or x[0]>=f],d:={},c:=None),e)[-1]:
  try:a=evaluate(features(b,cik,today.isoformat()));d,c={k:v for k,v in a[_bC].items()if k in SCAN_RULES},a[_aB]
  except(KeyError,TypeError,ValueError,ArithmeticError):pass
 return{"v":VERSION,_k:cik,"at":today.isoformat(),"m":g,"i":e,"r":d,"c":c,_L:b[_L]}
path=lambda d,cik:d/f"CIK{cik:010d}.json.gz";write,read=lambda a,c:(t:=path(a,c[_k]),cp.atomic_write_gzip_json(t,c),t.stat().st_size)[2],lambda b,cik,*,min_version=1:a if _Aj(a:=cp.safe_read_gzip_json(path(b,cik)),dict)and _Aj(v:=a.get("v"),int)and not _Aj(v,bool)and min_version<=v<=VERSION else None
def listing(d):
 try:
  a=Path(d)/Z_[490]
  if not a.exists():
   b=a.parent.is_dir()and any(RECORD_FILE.fullmatch(n)for n in os.listdir(a.parent));a.parent.mkdir(parents=True,exist_ok=True);a.touch()
   if not b:os.utime(a,(0,0))
  c=a.stat().st_mtime;return{int(m.group(1)):t if(t:=e.stat().st_mtime)>=c else 0. for e in os.scandir(d)if e.is_file()and(m:=RECORD_FILE.fullmatch(e.name))}
 except OSError:return{}
def _db_stat(conn):
 try:
  if conn.in_transaction or not(f:=next((r[2]for r in conn.execute(_cN).fetchall()if r[1]=="main"and r[2]),"")):return None
  return[os.path.realpath(f),*([s.st_mtime_ns,s.st_size]if(s:=_TC(lambda x=x:os.stat(x),None,OSError))and(x==f or s.st_size>0)else None for x in(f,f+_bH)),conn.execute(Z_[531]).fetchone()[0],conn.total_changes]
 except sqlite3.ProgrammingError:return None
def _au(conn,asof,cfg,fx):return _au_inc(None,conn,asof,cfg,fx)
_ap=frozenset(("GBp","GBx","ZAc","ILA"))
def _price_fx(b):a={str(c):float(v[_bn])for c,v in((b.get("fx")or{}).get("rates")or{}).items()if _Aj(v,dict)and _PF(v.get(_bn))is not None}if _Aj(b,dict)else{};return{"USD":1.,**{c.upper():v for c,v in a.items()if c not in _ap and c.upper()not in a},**a}
_DAY_MEMO:dict[tuple[str,str,bytes],bytes]={}
def _pz(v):a=_TC(lambda:marshal.dumps(v,4),None,(ValueError,TypeError));return cp.zlib.compress(b"M"+a if a is not None else json.dumps(v,separators=(",",":")).encode(),1)
def _pu(b):a=cp.zlib.decompress(b);return marshal.loads(a[1:])if a[:1]==b"M"else cp.loads_quiet(a)if len(b)>65536 else json.loads(a)
def _day_pu(k,f,b):
 d=k,f,hashlib.blake2b(b,digest_size=16).digest()
 if(c:=_DAY_MEMO.get(d))is not None:return marshal.loads(c)
 a=_pu(b)
 if(e:=_TC(lambda:marshal.dumps(a,4),None,(ValueError,TypeError)))is not None:
  if len(_DAY_MEMO)>=6:_DAY_MEMO.clear()
  _DAY_MEMO[d]=e
 return a
scan_all=lambda c:{f"{b:010d}":{"v":a["v"],"i":a["i"],"r":a["r"],"c":a["c"],"at":a["at"]}for b in listing(c)if(a:=read(c,b))};PEC_DB=Z_[97];_PEC_TABLES,_PEC_ERR,_PEC_PRUNE=frozenset((Z_[289],Z_[322],Z_[323],_da,Z_[586])),(sqlite3.Error,cp.zlib.error,EOFError,ValueError,TypeError,KeyError,IndexError,AttributeError),Z_[434];_pec_w=lambda c,fn:_TC(lambda:(cp.within(c,fn),_a(c,16<<20))[0],None,sqlite3.Error);pec_dir=lambda root,b=None:None if os.environ.get("II_FAST_CACHE_DISABLE")=="1"else Path(b or os.environ.get("II_FAST_CACHE_DIR")or Path(root).parent/"Cache");_a8=lambda c,a:(c.execute(_cD).fetchall(),c.execute(_cy),None if{r[0]for r in c.execute(Z_[554])}>=_PEC_TABLES and c.execute(Z_[555]).fetchall()==[(a[:12],)]else cp.within(c,lambda cc:(cc.execute(Z_[542]),[cc.execute(f"DROP TABLE IF EXISTS {t}")for t in sorted(_PEC_TABLES)],[cc.execute(q)for q in Z_[563].split("; ")],cc.execute(Z_[543],(a[:12],)))),{"c":c,"e":a})[-1];pec_memo=lambda pc,k,g,f,e=lambda v:v:d[0]if(a:=_TC(lambda:pc["c"].execute(_cs,(k,)).fetchone(),None,sqlite3.Error))and a[0]==g and(d:=_TC(lambda:[e(_pu(a[1]))],None,_PEC_ERR))else(v:=f(),(b:=_TC(lambda:_pz(v),None,(TypeError,ValueError)))is not None and _TC(lambda:e(_pu(b))==v,False,_PEC_ERR)and _pec_w(pc["c"],lambda c:(c.execute(_cr,(k,g,b)),c.execute(Z_[556],(a:=k.split("|")[0]+"|%",a)))),v)[-1];_FUND_DIGEST=Z_[396];_PRICE_DIGEST=Z_[397]
def _db_id(conn):p=_TC(lambda:conn.execute(_cN).fetchone()[2],"",sqlite3.Error);return _TC(lambda:(s:=os.stat(p),(s.st_ino,s.st_ctime_ns))[1],None,OSError)if p else None
_pit_rev=lambda conn:_TC(lambda:dict(conn.execute(Z_[507])),None,sqlite3.Error)
def _au_inc(pc,conn,asof,cfg,fx):
 c=int((cfg.get(_ac)or{}).get(Z_[236],20));lo=(date.fromisoformat(asof)-timedelta(c*3+10)).isoformat();e,db,st=_pit_rev(conn),_db_id(conn),_db_stat(conn);ck=f"glt|{asof}";k=[pc["e"],list(db),asof,lo,c]if pc and db and e is not None else None;f=_TC(lambda:_pu(pc["c"].execute(_cs,(ck,)).fetchone()[1]),{},_PEC_ERR)if k else{}
 if k and f.get("k")==k and _Aj(w:=f.get("r"),dict):
  if st is not None and f.get("st")==st:d=f["d"]
  elif e!=w:
   d=dict(f["d"]);ch=[s for s in e.keys()|w if e.get(s)!=w.get(s)]
   for s in ch:d.pop(s,None)
   ch and d.update(_last_bars(conn,asof,lo,c,ch))
  else:d=_last_bars(conn,asof,lo,c)
 else:d=_last_bars(conn,asof,lo,c)
 k and(b:=_TC(lambda:_pz({"d":d,"r":e,"k":k,"st":st}),None,(TypeError,ValueError)))and _pec_w(pc["c"],lambda q:q.execute(_cr,(ck,pc["e"],b)));return liquidity_screen(conn,asof,cfg,fx,bars=d)[0],{s:a[-1][5]for s,a in d.items()if a and a[-1][5]}
def _pit_digests(pc,conn,asof):
 b=_asof_cutoffs(asof);f,p,c,g={},{},"",();d=_pit_rev(conn);a=_TC(lambda:_pu(pc["c"].execute(_cs,(f"gl|{asof}",)).fetchone()[1]),{},_PEC_ERR);e=_db_id(conn)
 if d is not None and isinstance(a.get("rev"),dict)and a.get("eng")==pc["e"]and a.get("dbid")==e:
  f,p,h=a["f"],a["p"],a["rev"];i=[s for s in d.keys()|h.keys()if d.get(s)!=h.get(s)]
  for s in i:f.pop(s,None);p.pop(s,None)
  c,g=Z_[491],(json.dumps(i),)
 f.update((r[0],list(r[1:]))for r in conn.execute(_FUND_DIGEST.format(c),(*g,b[0],b[0],b[1])));p.update((r[0],list(r[1:]))for r in conn.execute(_PRICE_DIGEST.format(c),(*g,asof)));return{"f":f,"p":p,"rev":d,"eng":pc["e"],"dbid":e}
_be=lambda inp,pc,conn,asof:(b:=_asof_cutoffs(asof),c:=_dattr(inp,_aN,{"USD":1.}),a:=lambda:(lambda b,ccy:{**_pit_digests(pc,conn,asof),"fx":[list(r)for r in conn.execute(Z_[564],(asof,))],_bA:sorted(b),_as:ccy})(*_au_inc(pc,conn,asof,inp.cfg,c)),a()if(d:=_db_stat(conn))is None else pec_memo(pc,f"gl|{asof}",json.dumps([d,asof,pc["e"],c],default=str),a))[-1];_ns_meta=lambda inp,pc:(a:=lambda:(lambda ns,a:{s:hashlib.sha1(marshal.dumps(v,2)+b"|"+str(a.get(s)).encode()).hexdigest()[:20]for s,v in ns.items()})(_dattr(inp,_az),_dattr(inp,_aA)),b:=_TC(lambda:nonsec_store_stat(inp.root),None,OSError),d:=_GA(inp,_aU,{}),a()if b is None or any(n in d and d[n]is not d.get("_nsl",{}).get(n)for n in(_az,_aA))else pec_memo(pc,"ns|",json.dumps([b,pc["e"]]),a))[-1];_gl_store=lambda pc,e,d:_pec_w(pc["c"],lambda c:(c.executemany(Z_[524],[(s,e[s],pc["e"],b)for s,v in d.items()if(b:=_TC(lambda v=v:_pz(v),None,(TypeError,ValueError)))is not None and _pu(b)==v]),c.executemany(Z_[525],[(s,pc["e"],s,pc["e"])for s in sorted(d)]),len(d)<_CK and c.execute(_PEC_PRUNE.format(_da))))if d else None
if 1:_C,_D,_F,_H,_Q,_U,_X,_Z,_d,_f,_h,_r,_s,_w,_0,_1,_2,_3,_4,_5,_6,_7,_8,_9,_AA,_AB,_AC,_AD,_AE,_AF,_AG,_AH,_AI,_AJ,_AK,_AL,_AM,_AN,_AO,_AP,_AQ,_AR,_AS,_AT,_AU,_AV,_AW,_AX,_AY,_AZ,_Aa,_Ab,_Ac,_Ad,_Ae,_Af,_Ag,_Ai=_PC['sm_gu_t0'].split('\n')
class _PecCursor(sqlite3.Cursor):
 def _guard(name):
  def call(b,*a):
   c=b.connection;cp.req(not c.bad,Z_[327],sqlite3.DatabaseError)
   try:return _GA(sqlite3.Cursor,name)(b,*a)
   except sqlite3.DatabaseError as e:
    if type(e)is sqlite3.DatabaseError:c.bad=True;_TC(lambda:c.mark.touch(),None,OSError)
    raise
  return call
 execute,executemany,fetchone,fetchmany,fetchall,__next__=map(_guard,(Z_[623],Z_[324],Z_[587],Z_[372],Z_[588],Z_[589]))
class _PecConnection(sqlite3.Connection):bad=False;execute,executemany=(lambda c,*a:c.cursor(_PecCursor).execute(*a)),(lambda b,*a:b.cursor(_PecCursor).executemany(*a))
pec_damaged=lambda root:(d:=pec_dir(root))is not None and(d/(PEC_DB+Z_[263])).exists()
def pec_open(h,root,i,g=False):
 b,f=Path(os.path.abspath(h)),Path(os.path.abspath(root));cp.assert_no_reparse(b,check_file=False,err=_AI);[cp.req(c!=r and r not in c.parents,Z_[58])for c,r in((b,f),(b.resolve(),f.resolve()))];a,d=[b/(PEC_DB+x)for x in("",_bH,"-shm",Z_[263])],[];g=g or a[3].exists()and __import__("v342_cadence").append_run_log(root,"heal","REBUILD",PEC_DB)or a[3].exists();[cp.assert_no_reparse(x,err=_AI)for x in a]
 try:return([x.unlink(missing_ok=True)for x in a]if g else None,b.mkdir(parents=True,exist_ok=True),d.append(sqlite3.connect(a[0],timeout=30,check_same_thread=False,factory=_PecConnection)),setattr(d[0],"mark",a[3]),_a8(d[0],i))[-1]
 except(sqlite3.Error,OSError)as e:d.pop().close()if d else None;return pec_open(h,root,i,True)if not g and type(e)is sqlite3.DatabaseError else None
PIT_EVAL_SCHEMA_V="19.0.0";_SIG_CONFIGS=_bN,Z_[9],Z_[57],_bL,_cx,Z_[192];_CODE_SIG=hashlib.sha256(b"".join((Path(__file__).resolve().parent/n).read_bytes()for n in(Z_[92],Z_[205],Z_[151],Z_[152],Z_[93],Z_[111]))).hexdigest()
def engine_sig(cfg,limits,root=None):c=[cp.safe_read_json(Path(root or ROOT)/_G/n)for n in _SIG_CONFIGS];a=hashlib.sha256(PIT_EVAL_SCHEMA_V.encode()).hexdigest();return a[:12]+hashlib.sha256(json.dumps([PIT_EVAL_SCHEMA_V,_CODE_SIG,c,cfg,limits],sort_keys=True,default=str).encode()).hexdigest()[:16]
import serenity_archetypes as sa,build_price_shards as yts;SUFFIX_TO_MARKET={s:m[_bE]for s,m in cp.markets_registry().items()};MARKET_ZH={m[_bE]:m[Z_[367]]for m in cp.markets_registry().values()};VENUE_TO_SUFFIX={v:s for s,m in reversed(cp.markets_registry().items())if s==m[Z_[178]]for v in m["venues"]};SEMI_ANNUAL_MARKETS=frozenset({"UK","AU","CH","EU","DE","FI","DK","NO","IS","SG","HK","NZ"});MARKET_TO_CCY={m[_bE]:m[_as]for m in cp.markets_registry().values()};MARKET_QUOTE_CCY={m[_bE]:m.get(Z_[373])or m[_as]for m in cp.markets_registry().values()};GLOBAL_SUFFIXES=yts.NON_SEC_SUFFIXES;ENGINE_RISK_FLAGS="CASHFLOW_FLOAT_ANOMALY","NON_OPERATING_INTEREST_WINDFALL","MA_INORGANIC_DISCOUNT","INTEREST_COVERAGE_DISTRESS","SLOAN_ACCRUAL_HIGH","CAPEX_BLOAT_LOW_IROIC","CYCLICAL_PEAK_MARGIN_HIGH","BASE_EFFECT_2Y_STACK","SBC_MASKED_FCF","LOW_MARGIN_PASSTHROUGH_DRAG","FCF_BURN_DAMPER","CYCLICAL_PEAK_INVENTORY_TRAP";ADVERSARIAL_RISK_FLAGS=frozenset((_0,_C,_F,_s,_2,_AN,_AT,_AR,*ENGINE_RISK_FLAGS,_6,_AL,Z_[156]));POSITIVE_SIGNAL_FLAGS=frozenset((_H,_f,_1,_AO));_p=({_C},Z_[453]),({_F},Z_[454]),({_s},Z_[455]),({_2,_AT,_AR},Z_[456]),({_AL},Z_[457]);MAX_ANNUAL_PROXY_AGE_DAYS,MAX_ANNUAL_TO_QUARTER_LAG_DAYS,_JSON_MTIME_CACHE,_ROSTER_FILE_CACHE=550,460,{},{};_pos_finite,_read_json,_fx_for_ccy,_stat_memo=lambda v:_PF(v)is not None,lambda path,encoding=_al:cp.safe_read_json(path,encoding=encoding),lambda a,fx_rates:fx_usd(a,fx_rates),cp.stat_memo;_ORIG_READ_JSON=_read_json;_pct,_div,_dattr=lambda v:None if(x:=_FF(v))is None else x/1e2,lambda a,b:a/b if a is not None and b else None,lambda o,a,d=None:v if _Aj(v:=_GA(o,a,None),dict)else{}if d is None else d;_aind=lambda b,market:b.update(industry=f"{MARKET_ZH.get(market,market)}・{_aw[a]}")if(a:=b[_aa])and(b[Z_[141]]or Z_[104]).endswith(Z_[104])else None;_pend=lambda inp,d:inp.pending_for(d)if d is not None and callable(_GA(inp,Z_[330],None))else _dattr(inp,Z_[624]);_ROSTER_DOC_CACHE:dict[int,tuple[Any,Any]]={};market_code_of=lambda symbol:SUFFIX_TO_MARKET.get("."+a.rsplit(".",1)[1],"GLOBAL")if"."in(a:=str(symbol).strip().upper())else"US"
def load_global_identity_roster(t):
 if _Aj(t,dict)and(p:=_ROSTER_DOC_CACHE.get(id(t)))is not None and p[0]is t:return p[1]
 b,c={},{};k=r if _Aj(t,dict)and _Aj(r:=t.get(Z_[628]),dict)else{};f=t[_c5].values()if _Aj(t,dict)and _Aj(t.get(_c5),dict)else();o,j,q=identity_to_yahoo_symbol,market_code_of,MARKET_TO_CCY
 for e in f:
  for a in(e.get(_a4)if _Aj(e,dict)else None)or():
   if not(_Aj(a,list)and len(a)>=8):continue
   h,d=str(a[6]or"").upper(),str(a[1]or"")
   if h!=Z_[292]and not(h==Z_[206]and d.upper()in("HKEX","TSX","TSXV","SGX")):continue
   if not(m:=o(str(a[0]),d,str(a[2]))):continue
   g=j(m);s=a[9][0]if len(a)>9 and _Aj(a[9],list)and a[9]and _Aj(a[9][0],str)else None
   if m not in b:c[g]=c.get(g,0)+1
   i=k.get(m);n={_y:m,_U5:(s or str(a[4]or a[5]or m).strip())[:40],_aX:g,"venue":d,_J:str(a[7]or q.get(g,_D)).upper()}
   if _Aj(i,str)and i.strip():n[_aj]=i[:80]
   b[m]=n
 l=b,c
 if _Aj(t,dict):
  if len(_ROSTER_DOC_CACHE)>=4:_ROSTER_DOC_CACHE.clear()
  _ROSTER_DOC_CACHE[id(t)]=t,l
 return l
load_global_identity_roster_file=lambda path:_stat_memo(path,_ROSTER_FILE_CACHE,8,lambda p:load_global_identity_roster(a.get(_aH,a)if _Aj(a:=cp.safe_read_json(p),dict)else{}),({},{}));cache_doc=lambda root,rel:load_nonsec_fundamentals(root)if rel==Z_[8]else _stat_memo(Path(root)/_aK/rel,_JSON_MTIME_CACHE,24,lambda p:merge_nonsec_shards(p,a[_aH]if _Aj(a.get(_aH),dict)else a)if _Aj(a:=cp.safe_read_json(p,{},encoding=_bs),dict)else{},{})
def _bar_screen(bars,a):
 if not isinstance(bars,list)or not bars:return"NONE"
 if is_halted_5d(bars,max_bad_days=a):return"HALT"
 d=[b for b in bars if isinstance(b,list)and len(b)>=4 and _pos_finite(b[1])and _FF(b[3])is not None];return"SHORT"if len(d)<20 else statistics.median((_PF(b[2])or float(b[1]))*float(b[3])for b in d[-20:])
def _sbf(p,sz,h):return _bar_screen(_read_json(p),h)if _read_json is not _ORIG_READ_JSON or sz<=4096 or(v:=_bar_screen(yts.load_bars_tail(p,30),h))in("SHORT","HALT")else v
def bar_screens(root,symbols,a):
 d=Path(root)/Z_[235];f=d.parent/Z_[177]
 if not d.is_dir():return{}
 h=[cp.sha256_hex(Path(__file__).read_bytes()),a];g=_read_json(f);g=g["rows"]if isinstance(g,dict)and g.get("key")==h else{};i={cp.bar_cache_name(s)for s in symbols};b={e.name:[(t:=e.stat()).st_mtime_ns,t.st_size]for e in os.scandir(d)if e.name in i};c={}
 for s in symbols:
  n=cp.bar_cache_name(s)
  if n in b:c[s]=r if(r:=g.get(s))and r[:2]==b[n]else[*b[n],_sbf(d/n,b[n][1],a)]
 if c!=g:cp.atomic_write_json(f,{"key":h,"rows":c})
 return{s:r[2]for s,r in c.items()}
def _stage0_tier(b,i,k,fx,e,j,h=5e5,d=None):
 a=_bar_screen(_read_json(g)if(g:=Path(b)/Z_[235]/cp.bar_cache_name(i)).is_file()else None,j)if d is None else d.get(i,"NONE")
 if a=="HALT":return None
 f=None if isinstance(a,str)else _fx_for_ccy(_af(b,i)or next((c for c in(str(k.get(Z_[239])or"").strip(),)if c.upper()in("USD","EUR")or c in _o),None)or MARKET_QUOTE_CCY.get(k[Z_[184]],MARKET_TO_CCY.get(k[Z_[184]],"USD")),fx);return(2,i)if f is None else(0,i)if a*f>=e else(1,i)if a*f>=h else None
_ADR_SIC_MEMO:dict[int,Any]={}
def _adr_sic(inp,g):
 a=_GA(inp,Z_[620],None);a=a if _Aj(a,dict)else{};b=_ADR_SIC_MEMO.get(id(a))
 if b is None or b[0]is not a:c=_read_json(Path(_GA(inp,"root",ROOT))/_G/_bL);c=c if _Aj(c,dict)else{};d={str(v.get("t")or"").upper():str(v["s"])for v in a.values()if _Aj(v,dict)and v.get("s")};f={str(k).upper():d.get(str(v.get("adr")or"").upper())for e in(Z_[264],)for k,v in(c.get(e)or{}).items()if _Aj(v,dict)};_ADR_SIC_MEMO.clear();b=_ADR_SIC_MEMO[id(a)]=a,f
 return b[1].get(str(g).upper())
_xs=lambda inp:[_TC(lambda:(inp.split_events(""),{k:v["sp"]for k,v in inp._sp.items()if _Aj(v,dict)and v.get("sp")})[1]),(_adr_sic(inp,""),*_ADR_SIC_MEMO.values())[1][1],_pn(inp)];_pn=lambda inp:{s:v.get("c")for s,v in(cache_doc(r,Z_[1]).get("names")or{}).items()if _Aj(v,dict)}if(r:=_GA(inp,"root",None))else{}
def identity_to_yahoo_symbol(d,venue,market):
 c=str(d or"").strip().upper()
 if not c:return None
 if str(market or"").strip().upper()=="US":return c if"."not in c and" "not in c else None
 if"."in c and c.endswith(GLOBAL_SUFFIXES):return c
 b=VENUE_TO_SUFFIX.get(str(venue or"").strip().upper());a=re.sub(Z_[580],"-",c.rstrip("."))
 if b==".HK"and a.isdigit()and len(a)<4:a=a.zfill(4)
 return a+b if b and a else None
def _semi_cadence(rev,market,i=None):c=sorted(_DO(str(e)[:10])for e in rev);d=[b-a for a,b in zip(c,c[1:])];return market in SEMI_ANNUAL_MARKETS and bool(d)and all(150<=g<=400 for g in d)and all(rev[h]+rev[f]>=.8*t for e,t in(i or{}).items()if(h:=_e(rev,e))and(f:=_e(rev,_ax(e,-6))))
def nonsec_needs_repair(series,fetched_at_ts=None,now=None,market=None):
 if not _Aj(series,dict):return True
 a=lambda key:[r for r in series.get(key)or()if _Aj(r,dict)and _PF((r.get(_aC)or{}).get(_aQ))and cp.parse_iso_day(str(r.get(_B)or""))];d,c=a(_A),sorted({str(r[_B])for r in a(_I)});b=30*86400 if len(c)>=2 and len(d)<=4 else 72*3600
 if fetched_at_ts and now is not None and(e:=cp.parse_utc_iso(str(fetched_at_ts)))is not None and 0<=(now-e).total_seconds()<b:return False
 if _semi_cadence({str(r[_B]):0. for r in d},market):return False
 return len(d)<5 or len(c)>=2 and _DO(c[-1])-_DO(c[-2])>400
interleave_nonsec_markets=lambda symbols:(a:={},c:=set(),[(d:=str(b or"").strip().upper(),(c.add(d),a.setdefault(market_code_of(d),[]).append(d))if d and d.endswith(yts.NON_SEC_SUFFIXES)and d not in c else None,None)[-1]for b in symbols],[b[i]for i in range(max((len(v)for v in a.values()),default=0))for b in a.values()if i<len(b)])[-1]
def nonsec_priority_anchors(o,p=None):
 if(a:=list(cp.global_symbols(o)),b:=p or{},a.extend(str(s)for s in j.get(Z_[557])or())if _Aj(j:=_read_json(o/_G/Z_[46]),dict)else None,_Aj(l:=_read_json(o/_G/Z_[63]),dict))[-1]:
  for d in l.get(_aM)or():
   if _Aj(d,dict):
    a.extend(str(x or"").strip().upper()for x in d.get(Z_[296])or()if str(x or"").strip())
    for c in d.get(Z_[356])or():
     if u:=str(c or"").strip().upper():m,e=(u,u)if"."in u else(u+".TW",u+".TWO");a.append(m if m in b and not m.endswith(".TWO")else e if e in b else m)
 a.extend(str(v.get(_y)or"")for k in(Z_[596],"names")for v in(f.get(k).values()if _Aj(f.get(k),dict)else())if _Aj(v,dict))if _Aj(f:=_read_json(o/_G/Z_[45]),dict)else None;a.extend(str(k)for q in(Z_[264],)if _Aj(h:=n.get(q),dict)for k in h)if _Aj(n:=_read_json(o/_G/_bL),dict)else None;a.extend(q if q in b and a not in b else a for k in i for a,q in((f"{str(k).strip().upper()}.TW",f"{str(k).strip().upper()}.TWO"),))if _Aj(g:=_read_json(o/_G/Z_[6]),dict)and _Aj(i:=g.get(Z_[526]),dict)else None;return interleave_nonsec_markets(a)
NONSEC_STORE_REL=Path(_aK)/_aZ/_cO
def merge_nonsec_shards(e,d,only_markets=None):
 if not _Aj(d,dict)or d.get(Z_[328])is not True:return d
 a:dict[str,Any]={}
 for c in sorted(d.get(_aY)or{}):
  if only_markets is not None and c!='~delta'and c not in only_markets:continue
  b=cp.safe_read_json(Path(e).parent/_aY/f"{c}.json",{})
  if _Aj(b,dict)and _Aj(b.get(_bu),dict):a.update(b[_bu])
 return{**d,_bu:a}
def load_nonsec_fundamentals(root):
 try:c=repr(nonsec_store_stat(root))
 except OSError:return{}
 d=os.path.realpath(Path(root)/NONSEC_STORE_REL)
 if(b:=_NONSEC_DOC_CACHE.get(d))is None or b[0]!=c:p=Path(root)/NONSEC_STORE_REL/_aT;a=cp.safe_read_json(p,{},encoding=_bs);b=_NONSEC_DOC_CACHE[d]=c,merge_nonsec_shards(p,a[_aH]if _Aj(a.get(_aH),dict)else a)if _Aj(a,dict)else{}
 return{k:dict(v)if _Aj(v,dict)else v for k,v in b[1].items()}
_NONSEC_DOC_CACHE:dict[str,Any]={};_NONSEC_MANIFEST_CACHE:dict[Any,Any]={}
def _t(p):a=cp.safe_read_json(p,{},encoding=_bs);a=a.get(_aH)if _Aj(a,dict)and _Aj(a.get(_aH),dict)else a;return sorted(a[_aY])if _Aj(a,dict)and a.get(Z_[328])is True and _Aj(a.get(_aY),dict)else[]
def nonsec_store_stat(root):
 a=Path(root)/NONSEC_STORE_REL;d=(a/_aT).stat();b:list[Any]=[[_aT,d.st_mtime_ns,d.st_size]]
 for c in cp.stat_memo(a/_aT,_NONSEC_MANIFEST_CACHE,8,_t,[]):
  try:s=(a/_aY/f"{c}.json").stat();b.append([f"{c}.json",s.st_mtime_ns,s.st_size])
  except FileNotFoundError:b.append([f"{c}.json",None,None])
 return b
def fair_nonsec_schedule(g,batch_size,*,skip=(),start=0):
 skip=set(skip);a=sorted(m for m,q in g.items()if q)
 if not a or batch_size<=0:return[]
 a=a[start%len(a):]+a[:start%len(a)];c={m:math.sqrt(len(g[m]))+2. for m in a};f=max(c.values());b={m:1. for m in a};d={m:0 for m in a};e:list[str]=[]
 while d and len(e)<batch_size:
  for m in[m for m in a if m in d]:
   if len(e)>=batch_size:break
   q,i=g[m],d[m]
   if b[m]>=1.:
    while i<len(q)and q[i]in skip:i+=1
    if i<len(q):e.append(q[i]);skip.add(q[i]);b[m]-=1.;i+=1
   b[m]+=c[m]/f;d[m]=i
   if i>=len(q):del d[m]
 return e
def select_nonsec_batch(root,*,cursor=0,batch_size=40,cfg=None,store=None,now=None,fpi_symbols=(),fpi_batch_size=0,admitted=None):
 now=now or datetime.now(timezone.utc)
 if((b:=Path(root),a:=(cfg or{}).get(_cc)or{},E:=(cfg or{}).get(_ac)or{},e:=[],p:=set()),A:=lambda b:(p.add(a),e.append(a))if(a:=str(b or"").strip().upper())and a.endswith(yts.NON_SEC_SUFFIXES)and a not in p else None,[A(c)for c in cp.global_symbols(b)],[(y:=b,_:=a)for b,a in[load_global_identity_roster(_read_json(b/_aK/_aZ/Z_[47]))]],[A(c)for c in nonsec_priority_anchors(b,y)],f:=store if _Aj(store,dict)else load_nonsec_fundamentals(b),d:=f.get(_bu),H:=interleave_nonsec_markets(s for s,h in sorted(d.items())if nonsec_needs_repair(h,(f.get(_dk)or{}).get(s),now,market_code_of(s)))[:int(a.get(Z_[170])or 40)]if _Aj(d,dict)else[],(K:=b/_aK/_aZ/Z_[181]).is_dir())[-1]:
  for O,L in((I:=float(a.get(Z_[544],6e9)),q:=float(a.get(Z_[234],20.)),J:=int(U if(U:=a.get(Z_[565]))is not None else a.get("tw_top")or 25),n:=[]),((Z_[383],".TW"),(Z_[384],".TWO")))[-1]:
   for r in Q if _Aj(Q:=_read_json(K/O,encoding=_bs),list)else():
    try:B,l,C=(float(str(r[k]).replace(",",""))for k in(Z_[545],Z_[546],Z_[547]));n.append((B,str(r[Z_[297]]).strip()+L))if(all(math.isfinite(x)for x in(B,l,C))and C*1e3>=I and B>=q and l>=q)else None
    except(KeyError,TypeError,ValueError):pass
  [A(c)for _,c in sorted(n,key=lambda a:(-a[0],a[1]))[:max(J,0)]]
 R=_read_json(b/_aK/_aZ/"prices"/_aT);V=_price_fx(R);w,G,z=float(E.get(_cv,5e6)),int(E.get(_bk,(cfg or{}).get(_bk,2))),{};i={str(k).upper():str(v)for k,v in(f.get(_dk)or{}).items()};j={str(k).upper():str(v)for k,v in(f.get(Z_[387])or{}).items()};D=lambda ts:(now-a).total_seconds()/36e2 if ts and(a:=cp.parse_utc_iso(ts))is not None else None;u,t=0,lambda b:any(h is not None and 0<=h<a for h,a in((D(i.get(b)),168.),(D(j.get(b)),24.)));K1=bar_screens(b,[c for c,F in y.items()if F[Z_[184]]!="US"and c.endswith(yts.NON_SEC_SUFFIXES)],G)
 for c,F in y.items():
  if F[_aX]=="US"or not c.endswith(yts.NON_SEC_SUFFIXES):continue
  o=_stage0_tier(b,c,F,V,w,G,float(W.get(_de,3e5))if(W:=(cfg or{}).get(_bX)or{}).get(_ck)else 5e5,K1);u+=o is not None
  if o is not None and o[0]<2 and admitted is not None:admitted.append(c)
  if o is not None and not t(c):S=max(i.get(c,""),j.get(c,""));z.setdefault("."+c.rsplit(".",1)[1],[]).append((S,o))
 M={m:[o[1]for _,o in sorted(a)]for m,a in z.items()};N=fpi_batch_size or int(a.get(_cG,(cfg or{}).get(_cG,0)));T=sorted((len(s)==5 and s[-1]in"FY",max(i.get(s,""),j.get(s,"")),s)for s in{str(x).strip().upper()for x in fpi_symbols}-p if s and not t(s));g=[c for _,_,c in T[:max(N,0)]];p.update(g);e[35:35]=g
 for c in H:A(c)
 P=fair_nonsec_schedule(M,batch_size,skip=p,start=cursor)
 for c in P:A(c)
 return e,cursor+1 if u else 0,u
archetype_of=lambda symbol,industry="",metrics=None,sic=None:None if(c:=sa.classify_archetype(symbol,sic,str(industry or""),metrics))[_N]==_AX else c[_aa]
class _LiteBars(yts.SortedBars):__slots__=_aV,
class _av:
 def __init__(self,inp,conn,asof,ccys,slices=None,pinned=()):self._inp,self._conn,self._asof,self._bars,self.fx_memo,self.price_currencies,self._slices,self._pinned=inp,conn,asof,{},{},{**ccys,**_dattr(inp,_bf)},slices or{},frozenset(pinned)
 lite_bars=lambda f,g:None if g in f._pinned or not(e:=f._slices.get(g))else(b:=_LiteBars([int(d.replace("-","")),c,a if a is not None else c,v]for _,d,c,a,v,_ in e),setattr(b,_aV,f._conn.execute(Z_[559],(g,f._asof)).fetchone()[0]),b)[-1];__getattr__=lambda a,key:_GA(a._inp,key)
 def bars(e,h):
  if h not in e._bars:
   g=e._inp.bars(h)if hasattr(e._inp,"bars")else[];j=[(int(d.replace("-","")),c,a if a is not None else c,v,_norm_ccy(k))for d,c,a,v,k in prices_asof(e._conn,h,e._asof,60 if g else 400)]
   if g:f=[r for r in j if r[0]>=g[-1][0]];i=f and f[0][0]==g[-1][0]and abs(f[0][1]/g[-1][1]-1)<=.02 and all(b[4]==f[0][4]and.6<b[1]/a[1]<1.7 for a,b in zip(f,f[1:]));e._bars[h]=yts.SortedBars([*g,*(list(r[:4])for r in f[1:])])if i and f[1:]else g
   else:e._bars[h]=[list(r[:4])for r in j]
  return e._bars[h]
def _norm_ym(ym):
 if not(s:=str(ym or"").strip()):return None
 if"-"in s and(p:=s.split("-",1))and p[0].isdigit()and p[1].isdigit():b,a=int(p[0])+1911 if len(p[0])<=3 else int(p[0]),int(p[1])
 elif len(s)==6 and s.isdigit():b,a=int(s[:4]),int(s[4:6])
 elif len(s)in(4,5)and s.isdigit():b,a=int(s[:-2])+1911,int(s[-2:])
 else:return None
 return f"{b:04d}-{a:02d}"if 1<=a<=12 else None
def _tw_ym_pit_ok(ym,day):
 a=_norm_ym(ym)
 if a is None or not 1990<=int(a[:4])<=2100:return False
 y,m=int(a[:4]),int(a[5:7]);return(day.year,day.month,day.day)>=(y+m//12,m%12+1,11)
def statutory_freshness(k,market,asof,*,basis=None,annual_age=None):l=lambda lo,hi:annual_age is not None and lo<=annual_age<=hi;g,e=cp.parse_iso_day(asof)if _Aj(asof,str)else asof,sorted({_DO(str(s))for s in k if cp.parse_iso_day(str(s))is not None});i,f=str(market or"").strip().upper(),[b-a for a,b in zip(e,e[1:])];h=basis==_w or i in SEMI_ANNUAL_MARKETS and bool(f)and 165<=statistics.median(f)<=200;d,j=(Z_[325],304 if l(150,200)else 274)if h else(Z_[259],136)if i=="US"else(_Z if i=="TW"or basis==_Z else Z_[162],(212 if i=="CN"else 182)if l(260,290)else 151);return(0.,d,999)if not e or g is None else(c:=max(0,g.toordinal()-e[-1]-j),(math.exp(-.015*c),d,c))[-1]
_g=lambda val:None if val is None or _Aj(val,bool)else(val if 19000101<=val<=99991231 else None)if type(val)is int else val.year*10000+val.month*100+val.day if hasattr(val,"year")else d.year*10000+d.month*100+d.day if(d:=cp.parse_iso_day(s:=str(val).strip()))is not None else int(s)if len(s)==8 and s.isdigit()else None
def _fast_bisect_bars(bars,d):
 b,c=0,len(bars)
 while b<c:a=b+c>>1;b,c=(a+1,c)if bars[a][0]<=d else(b,a)
 return b
_ao=lambda d,max_bad_days:False if not d else(lambda c:(lambda b:sum(1 for h,a,v in d[:5]if v is not None and v<=0 or h is not None and a is not None and h==a and v is not None and b>0 and v<.1*b)>=max_bad_days)((lambda n:(c[n>>1]if n&1 else.5*(c[(n>>1)-1]+c[n>>1]))if n else 0.)(len(c))))(sorted(v for _,_,v in d if v is not None and v>=0))
def _j(bars,f,max_bad_days):
 for b in(a:=[],bars or())[-1]:
  if _Aj(b,dict):d,h,e,c,v=_g(b.get("date")or b.get(_br)),_FF(b.get("high")),_FF(b.get("low")),_PF(b.get("close"))or _PF(b.get(Z_[207])),_FF(b.get(Z_[385]))
  elif _Aj(b,(list,tuple))and len(b)>=2:d=_g(b[0]);h,e,c,v=(_FF(b[2]),_FF(b[3]),_PF(b[4])or _PF(b[1]),_FF(b[5]))if len(b)==6 else(None,None,_PF(b[1])or(_PF(b[2])if len(b)>2 else None),_FF(b[3])if len(b)>3 else None)
  else:continue
  a.append((d,h,e,c,v))if c is not None and(d is None or f is None or d<=f)else None
 return False if not a else(a.sort(key=lambda x:x[0])if all(x[0]is not None for x in a)else None,_ao([(h,a,v)for _,h,a,_,v in reversed(a[-20:])],max_bad_days))[-1]
def acute_drawdown_break(bars,e,d=252):a=bars[:_fast_bisect_bars(bars,e)]if _GA(bars,_bq,False)else[b for b in bars if b[0]<=e];c=[p for b in a[-d-1:]if(p:=_PF(b[2]if len(b)>2 else b[1])or _PF(b[1]))is not None];return any(c[i]<=.65*c[i-1]and max(c[i:])<.85*c[i-1]for i in range(1,len(c)))
def offer_holds(bars,f):a=bars[:_fast_bisect_bars(bars,f)]if _GA(bars,_bq,False)else[b for b in bars or()if b[0]<=f];c=[p for b in a[-261:]if(p:=(_PF(b[2]if len(b)>2 else b[1])or _PF(b[1])))is not None];r=[y/x-1 for x,y in zip(c,c[1:])];j=next((i for i in range(len(r)-1,-1,-1)if abs(r[i])>=.1),0);d,e=[abs(x)for x in r[j+1:]],sorted(abs(x)for x in r[max(0,j-60):j]);return j>19 and r[j]>0 and 15<=len(d)<=200 and max(c[j+1:])<=1.03*min(c[j+1:])and sum(d)<=.004*len(d)and e[len(e)//2]>=.006
def finish_row(c,metrics,flags,cfg,b,a):
 if c.get(_ah)in(None,_X,_AE)and b and b():flags.append(Z_[40])
 c[_V],c[_at]=flags,a
 if _Aj(metrics,dict):
  metrics[_at]=a
  if _V in metrics:metrics[_V]=flags
 c[_c0]=build_serenity_audit(c,metrics,flags,cfg);return c
_today=lambda:datetime.now(timezone.utc).date()
def exchange_st_status(symbol,*b):
 if not str(symbol).upper().endswith((".SS",".SZ")):return None
 a=[unicodedata.normalize("NFKC",str(n)).strip()for n in b if n]
 if any(re.match(Z_[226],t)or re.search(Z_[508],t)for t in a):return Z_[368]
 return"WARN"if any(re.match(Z_[509],t)for t in a)else None
fcf_burn_unfunded=lambda fcf,rev,cash,fm=None:fcf is not None and(fm is not None or rev is not None and rev>0)and(m:=fm if fm is not None else fcf/rev)<=-.35 and(4.*cash/abs(fcf)<4. if cash is not None and cash>=0 else m<=-.5)
def is_halted_5d(bars,asof=None,*,max_bad_days=2):
 if not bars:return False
 if(a:=_g(asof),_GA(bars,_bq,False))[-1]:
  if(g:=_fast_bisect_bars(bars,a)if a is not None else len(bars))==0:return False
  for i in(d:=[],range(g-1,-1,-1))[-1]:
   if((b:=bars[i],f:=len(bars[i])),f==6)[-1]:c,h,e,v=b[4]if type(b[4])in(int,float)and b[4]>0 and math.isfinite(b[4])else b[1],b[2],b[3],b[5]
   elif f>=2:c,h,e,v=b[1]if type(b[1])in(int,float)and b[1]>0 and math.isfinite(b[1])else b[2]if f>2 else None,None,None,b[3]if f>3 else None
   else:continue
   if type(c)not in(int,float)or c<=0 or not math.isfinite(c):continue
   if((v:=_FF(v)if v is not None and(type(v)not in(int,float)or not math.isfinite(v))else v,h:=_FF(h)if h is not None and type(h)not in(int,float)else h,e:=_FF(e)if e is not None and type(e)not in(int,float)else e),d.append((h,e,v)),len(d)==20)[-1]:break
  return _ao(d,max_bad_days)
 return _j(bars,a,max_bad_days)
class _bb(dict):pass
_a5=lambda series,key:(a[key]if key in a else a.setdefault(key,nsf._rows(series,key)))if(a:=_GA(series,"_rc",None))is not None else nsf._rows(series,key);_pit_rows=lambda series,key,asof:[(d,v)for d,v in _a5(series,key)if d<=asof];_quarter_gap_ok=lambda ends:False if len(ends)<2 else all(75<=_DO(b)-_DO(a)<=115 for a,b in zip(ends,ends[1:]));_semi_gap_ok,_year_ago_val,_ttm_at,_series_yoy=lambda ends:False if len(ends)<4 else(lambda ds:all(165<=b-a<=200 for a,b in zip(ds,ds[1:]))and 330<=ds[-1]-ds[-3]<=400 and 330<=ds[-2]-ds[-4]<=400)([_DO(e)for e in ends]),lambda rows,end:a[-1]if(a:=[v for d,v in rows if v>0 and 330<=_DO(end)-_DO(d)<=400])else None,lambda rows,ends:(lambda a:sum(a[e]for e in ends)if ends and all(e in a for e in ends)else None)(dict(rows)),lambda series,c,asof,*,a_key=None,min_q=1,end=None:None if not series else(lambda rows:rows[-1][1]/a-1. if rows and(end is None or abs(_DO(end)-_DO(rows[-1][0]))<=220)and(a:=_year_ago_val(rows,rows[-1][0]))and a>0 and rows[-1][1]>0 else None)(b if len(b:=_qr(series,c,asof))>=min_q or not a_key else _pit_rows(series,a_key,asof));_LENDING_KEYS:list[tuple[str,...]]=[]
def lending_hits(text):return[]if not text else(c:=_LENDING_KEYS[0]if _LENDING_KEYS else(_LENDING_KEYS.append(tuple(((cp.safe_read_json(ROOT/_G/_bN)or{}).get(_bw)or{}).get(_cJ)or())),_LENDING_KEYS[0])[1],t:=re.sub("\\s+"," ",re.sub(_AQ," ",str(text).lower())),a:=[(k,len(b.findall(t)))for k,b in sa._compiled_kw_pairs(c)if b is not None],[k for k,n in a if n>0]if sum(n for _,n in a)>=2 else[])[-1]
def non_operating_financial(sic,text,b):s,a=str(sic or"").strip(),re.sub("\\s+"," ",re.sub(_AQ," ",str(text or"")));return s in set(b.get(Z_[532])or())or s in set(b.get(_cI)or())and bool(sa._kw_hits(a,b.get(_cJ)or()))if s else bool(sa._kw_hits(a,b.get(Z_[533])or()))and not sa._kw_hits(str(text or""),b.get(Z_[534])or())
def _extra_falsifiers(c,m,d):
 m,c=m or{},c or{};g=lambda k:v if(v:=_FF(m.get(k)))is not None else _FF(c.get(k));eg=g(Z_[590])or(ev/gp if(ev:=g("ev_usd"))and(gp:=g(_di))and gp>0 else None);of,ic,nc=g(Z_[13]),g(_cS),g(Z_[290])
 if nc is None and(ca:=g("cash"))is not None and(m.get(_bV)is not None or m.get(_bZ)is not None):nc=ca+(g(_cE)or 0)-(g(_bV)or 0)-(g(_bZ)or 0)
 return[t for q,t in(("SBC_MASKED_FCF"in d or of is not None and of<0<(g(_bv)or 0),Z_[510]),("CAPEX_BLOAT_LOW_IROIC"in d,Z_[511]),({"CYCLICAL_PEAK_MARGIN_HIGH",Z_[11]}&d,Z_[512]),(eg and eg>=18,Z_[513]),(ic is not None and ic<3 and nc is not None and nc<0,Z_[514]))if q]
def build_serenity_audit(g,metrics,flags,cfg):d,c,h=set(flags),(metrics or{}).get(_P),(metrics or{}).get(_S);a=[f for f in flags if f in POSITIVE_SIGNAL_FLAGS]+([_AK]if c is not None and c>=.02 else[]);b=set(a)&{_AK,_H,_1};e={_9:Z_[163],_AG:Z_[202],_AH:Z_[89],_AD:Z_[164]}.get(g.get(_aa))if len(b)>=2 or b and h is not None and h>=.4 else None;return{Z_[581]:Z_[459],Z_[315]:e or("HYBRID"if b or _f in a and h is not None and h>=.35 and(c or 0.)>=0 else Z_[179]),_bB:g.get(_bB),_bm:g.get(_bm,"NONE"),Z_[316]:g.get(_N,_Ag),Z_[283]:bool(g.get(Z_[260])),Z_[458]:a,Z_[349]:[f for f in flags if f in ADVERSARIAL_RISK_FLAGS or f in(_AS,Z_[73])],Z_[350]:[*(b for a,b in _p if a&d),*_extra_falsifiers(g,metrics,d),Z_[492],Z_[493],Z_[494]]}
def _q(inp,d,c={}):
 if(b:=c.get(id(a:=_GA(inp,_cm,None)or[])))is None or b[0]is not a:c.clear();b=c[id(a)]=a,{};[b[1].setdefault(str(r.get(_y)or"").upper(),[]).append(r)for r in a if _Aj(r,dict)]
 return b[1].get(d,[])+b[1].get("",[])
def _ad(e,day,tw_row,inp):
 c:dict={}
 def put(ym,d):
  if(k:=_norm_ym(ym))and _tw_ym_pit_ok(k,day):c[k]={**c.get(k,{}),**{a:b for a,b in d.items()if b is not None}}
 for r in[*_q(inp,e),*([tw_row]if _Aj(tw_row,dict)else())]:
  if _Aj(r,dict)and str(r.get(_y)or e).upper()==e and r.get("ym"):put(r["ym"],r)
 for d in tw_row.get("months")if _Aj(tw_row,dict)else None,_dattr(inp,_cf).get(e):
  for k,v in d.items()if _Aj(d,dict)else():put(k,v if _Aj(v,dict)else{_ag:v})
 return c
def _ak(p,day,n,o,tw_row,inp,rev_ccy="TWD"):
 a,g=_ad(p,day,tw_row,inp),day.isoformat();b=lambda m:_PF(m.get(_ca)or m.get(Z_[238])or m.get(_aG)or m.get(_aL))
 for l in sorted({int(k[:4])for k in a},reverse=True):
  for j in 4,3,2,1:
   i,h=f"{l:04d}-{('03-31','06-30','09-30','12-31')[j-1]}",[f"{l:04d}-{3*j-3+m:02d}"for m in(1,2,3)]
   if i<=n or i>g or not all(k in a for k in h):continue
   c=[b(a[k])for k in h]
   if None not in c:
    e=[_PF(a[k].get(Z_[60]))or(b(a[pk])if(pk:=f"{l-1:04d}{k[4:]}")in a else None)for k in h]
    if None not in e:return sum(c)/sum(e)-1.
    if str(rev_ccy or"").upper()=="TWD"and(f:=_year_ago_val(o,i)):return sum(c)/f-1.
   d=[_FF(a[k].get(_df))if a[k].get(_df)is not None else None if(v:=_FF(a[k].get(_ag)))is None else v/1e2 for k in h]
   if None not in d:return statistics.fmean(d)
 return None
def _bg(e,end):d=int(end[:4])*12+int(end[5:7])-1;b=[k for k in(f"{(d+i)//12:04d}-{(d+i)%12+1:02d}"for i in(1,2,3))if k in e];gv=lambda m:_PF(m.get(_ca)or m.get(Z_[238]));a=[gv(e[k])for k in b];c=[_PF(e[k].get(Z_[60]))or gv(e.get(f"{int(k[:4])-1:04d}{k[4:]}")or{})for k in b];return(sum(a)/sum(c)-1.,len(b))if len(b)>=2 and None not in a+c else None
_ae={"UK":("GBP","GBX"),"IL":("ILS","ILA"),"ZA":("ZAR","ZAC")};_aw={_9:Z_[435],_AG:Z_[436],_AH:Z_[437],_AA:Z_[438],Z_[5]:Z_[439],_AD:Z_[440]};_m={}
def _localize_sector(market,b):
 a=str(b or"").strip()
 if not _m:_m.update((_read_json(LAYERS)or{}).get(Z_[377])or{"":""})
 return f"{MARKET_ZH.get(market,market)}・{_m.get(a.lower(),a)}"
def _af(root,b):a=(cache_doc(root,Z_[1]).get("names")or{}).get(b)if root else None;return(str(a.get("c")or"").strip()or None)if _Aj(a,dict)else None
def _lse_scale_check(market,n,q,bars,u,end,p,o,t,s,m,series):
 if market not in _ae:return q,str(n),False
 h,j=_ae[market]
 if(e:=[c for b in bars if((d:=_g(b[0]if _Aj(b,(list,tuple))and b else b.get("date")or b.get(_br)if _Aj(b,dict)else None))is None or d<=u)and(c:=_PF(b[4]if len(b)==6 else b[1])if _Aj(b,(list,tuple))and len(b)>=2 else _PF(b.get("close"))if _Aj(b,dict)else None)is not None],any(b/a>=50. or b/a<=.02 for a,b in zip(e,e[1:])))[-1]:return q,str(n),True
 if(i:={str(r.get(_n)or"").strip()for k in(series or{}).values()for r in k or()if _Aj(r,dict)and r.get(_n)},h in i and any(_o.get(c)==h for c in i)or t is not None and p>0 and abs(t)/p>=50. or s and p>0 and abs(_DO(end)-_DO(s[-1][0]))<=400 and(s[-1][1]/p>=50. or p/s[-1][1]>=50.))[-1]:return q,str(n),True
 g,f=str(n),q
 if not m and f and g.upper()==h and e and statistics.median(e[-20:])>500 and 0<o<1e9:return f*.01,j,False
 if e and m and f and o>0:
  if(l:=e[-1]*m*f/o,(f:=f*.01,g:=j,l:=l*.01)if g.upper()==h and l>=50. and.05<=l*.01<=50. else None,l>=2e2 or l<=.02)[-1]:return f,g,True
 return f,g,False
_flow_fx=lambda pit_conn,e,g,day,asof,f,fx_rates:(f,_ct if str(e).upper()==_D else _h)if pit_conn is None or str(e).upper()==_D else(lambda d:(a if a is not None else f,c)if(b:=flow_avg_fx_usd(pit_conn,e,date.fromordinal(d.toordinal()-364).isoformat(),d.isoformat(),asof,fallback=fx_rates))and(a:=b[0],c:=b[1])else(f,_h))(date.fromordinal(min(g,day.toordinal())))
def _sane(rows,lo=.02,hi=51.):
 if all(lo<b[1]/a[1]<hi for a,b in zip(rows,rows[1:])if a[1]>0<b[1]):return rows
 m=statistics.median(v for _,v in rows if v>0);return[r for r in rows if lo*m<r[1]<hi*m]if len(rows)>2 else[]
def _qr(series,key,asof):
 q=_pit_rows(series,key,asof)
 if key in(_bI,_cR):return _sane(q,.04,25.)
 if key!=_cA:return q
 g=dict(_pit_rows(series,_aR,asof));e={d:1.-v/g[d]for d,v in q if g.get(d,0)>0};return[r for r in q if abs(e.get(r[0],1.))>=.001 or not(o:=[x for d,x in e.items()if d!=r[0]])or statistics.median(o)<=.02]
_mat=lambda v,r:v is None or not r or v>=.03*r
def _nonsec_ttm_pack(series,asof,a0,a1=(),a2=()):
 if not a1 and len(a0)==4:p4=[d for d,_ in a2 if d<a0[0]][-4:];a1=p4 if len(p4)==4 and _quarter_gap_ok(p4)and 65<=_DO(a0[0])-_DO(p4[-1])<=125 else()
 p,S,an,ak,aj,R,ao,ai=[_qr(series,k,asof)if series else[]for k in(_aR,_cA,Z_[145],Z_[52],Z_[105],Z_[42],Z_[68],Z_[19])];y,n,ad,h,o,b,l,i=(_ttm_at(q,a0)if a0 else None for q in(p,S,an,ak,aj,R,ao,ai));G=lambda k:g[-1][1]if series and a0 and(g:=_pit_rows(series,f"annual{k}",asof))and abs(_DO(a0[-1])-_DO(g[-1][0]))<=_ML else None;w,W,iq=b,h,i;h,b,l,i=(q if q is not None else G(k)for q,k in((h,_bP),(b,_q8),(l,Z_[44]),(i,_dr)));B=lambda k:dict(_pit_rows(series,_aO+k,asof));C=B(_R);E=max(B(_bP))if W is None and h is not None else None;H=B(_q8);xo=W is not None and w is None and b is not None and abs(_DO(a0[-1])-_DO(max(H)))>15;A=None if o is not None else max(H)if xo else E
 if o is None and(hf:=B(_bP).get(A)if A else h)is not None and(cx:=H.get(A)if A else b)is not None:o=hf-abs(cx)
 c,e,M,t,u,a4=(_pit_rows(series,f"quarterly{k}",asof)or _pit_rows(series,f"annual{k}",asof)if series else[]for k in(Z_[43],Z_[136],Z_[137],Z_[132],Z_[106],Z_[107]));e=M if M and(not e or M[-1][0]>e[-1][0])else e;c=_sane(c);U,r=dict(a2),a0[-1]if a0 else None;t=t if t and(not r or abs(_DO(r)-_DO(t[-1][0]))<=_ML)else[];u=u if u and(not r or abs(_DO(r)-_DO(u[-1][0]))<=_ML)else[];a4=a4 if a4 and(not r or abs(_DO(r)-_DO(a4[-1][0]))<=_ML)else[];a5=a4[-1][1]if a4 else None;ag=a5 if(not t and not u and a5 is not None)else(t[-1][1]if t else 0.)+(u[-1][1]if u else 0.);z=_ttm_at(R,a1);f=_ttm_at(a2,a0);x=[(d,abs(v))for d,v in(_pit_rows(series,Z_[72],asof)if series and w is None and b is not None else())if v];z=_year_ago_val(x,x[-1][0])if x else z;D=c[-1][1]if c else None;aT=_sane(_pit_rows(series,Z_[159],asof));aa=lambda k:next((q[-1][1]for q,n in((_qr(series,_T+k,asof),220),(_pit_rows(series,_aO+k,asof),_ML))if q and(not r or abs(_DO(r)-_DO(q[-1][0]))<=n)),None);Z=next((a2[j-3:j+1]for j in range(3,len(a2))if len(a0)==4 and 700<=_DO(a0[-1])-_DO(a2[j][0])<=760 and _quarter_gap_ok([d for d,_ in a2[j-3:j+1]])),None);m=_year_ago_val(c,c[-1][0])if c else None;m=m if m and.02<D/m<51. else None;al=_pit_rows(series,_I,asof)if series and len(a0)==4 else[];T=_pit_rows(series,_bJ,asof)or _pit_rows(series,_a9,asof)if series else[];Q=lambda a:next((v for d,v in reversed(al)if v>0 and abs(_DO(a0[-1])-a-_DO(d))<=100),None);af=(lambda ar:[g/ar[d]for d,g in _pit_rows(series,_bR,asof)if ar.get(d,0)>0 and(not p or d<p[0][0])])(dict(_pit_rows(series,_I,asof)))if series else[];F=lambda d:C.get(d)or(f if abs(_DO(a0[-1])-_DO(d))<=15 else None);eT=[(d,max(v,dict(M).get(d,v)))for d,v in e];Cp,Tp=(_year_ago_val(q,e[-1][0])if e else None for q in(e,eT));a9,am=T[-1][1]if T else None,_prepay(series,asof,r,f);n0,ab,a6=_ttm_at(S,a1),_ttm_at(a2,a1),a1[-1]if a1 else None
 if n0 is None and series and r:
  ap=[(d,v)for d,v in _pit_rows(series,_aO+_bU,asof)if 250<=_DO(r)-_DO(d)<=550 and(aw:=C.get(d))and aw>0]
  if ap:a6,n0=min(ap,key=lambda kv:abs(_DO(r)-_DO(kv[0])-365));ab=C[a6]
 mp=lambda k:sorted({**B(k),**dict(_pit_rows(series,_T+k,asof))}.items())if series else[];a3=lambda rows:next((v for d,v in reversed(rows)if abs(_DO(a6)-_DO(d))<=65),None)if a6 else None;ah,ax=a3(mp(Z_[146])),a3(_sane(mp(Z_[43])));ay=_ttm_at(ao,a1)if a1 else B(Z_[44]).get(a6)if a6 else None;a7,ac=a3(mp(Z_[136])),a3(mp(Z_[137]));az=max(a7,ac)if a7 is not None and ac is not None else a7 if a7 is not None else ac;d1=cp.resolve_total_debt(a5,t[-1][1]if t else None,u[-1][1]if u else None,l,a9,D,am[1]);ae=cp.op_ic(d1,a9,eT[-1][1]if e else None,f);d0=cp.resolve_total_debt(a3(mp(Z_[107])),a3(mp(Z_[132])),a3(mp(Z_[106])),ay,ah,ax)if a6 else None;a8=cp.op_ic(d0,ah,az,ab);au,av=cp.calc_iroic(n,n0,ae,a8,f,ab,a9,ah);aq=y if y is not None else G(_aS);at=cp.calc_gpa(aq,D,f);I={**{k:abs(v)if(v:=_ttm_at(_pit_rows(series,f"quarterly{s}",asof),a0)if series and a0 else None)is not None else None if(a:=G(s))is None else abs(a)for k,s in((_cb,Z_[527]),(_b6,Z_[528]))},**dict(zip((_b2,Z_[515]),am)),Z_[284]:a9,Z_[285]:ah,Z_[101]:D,**({Z_[7]:a5}if a5 is not None else{}),Z_[351]:Cp if Cp or Tp is None else 0.,_cE+"_prior":None if Tp is None else Tp-(Cp or 0.),_cE:max(0.,N-e[-1][1])if e and M and(N:=dict(M).get(e[-1][0]))is not None else None,_bQ:_ttm_at(a2,a1)or Q(365),Z_[460]:sum(v for _,v in Z)if Z else Q(730),Z_[352]:D/m-1. if D and m and m>0 else aT[-1][1]/v-1. if aT and(not r or abs(_DO(r)-_DO(aT[-1][0]))<=_ML)and(v:=_year_ago_val(aT,aT[-1][0]))else None,_dw:aa(Z_[495]),Z_[196]:aa(Z_[374]),_cT:a9+ag-(eT[-1][1]if e else 0.)if a9 is not None else None,"ic_op":ae,Z_[87]:a8,"iroic":au,Z_[369]:aq,Z_[22]:at,**({Z_[0]:True}if av else{}),Z_[461]:.5*(D+m)if D and m and D>0 else D,Z_[582]:n,Z_[219]:n0,_c6:y,_cQ:_ttm_at(p,a1),_aF:i,Z_[220]:None if i is None else _div(abs(i),F(max(B(_dr)))if iq is None else f),Z_[24]:l,Z_[462]:O if(O:=_ttm_at(_pit_rows(series,Z_[10],asof)or _pit_rows(series,Z_[81],asof),a0)if series and a0 else None)is not None else L if(L:=G(Z_[535]))is not None else G(Z_[227]),_cS:None if(n is None and h is None)or not l else max(x for x in(n,h)if x is not None)/abs(l),_bV:t[-1][1]if t else None,_bZ:u[-1][1]if u else None,"_gmh":(gh:=[g for g in(*af,*(g/U[d]for d,g in p if U.get(d,0)>0 and(not a0 or d<a0[-1])))if g<.985][-20:]),_bo:[g for g in gh if g>0],"capex_yoy":abs(b)/abs(z)-1. if b is not None and z else None,_bS:abs(b)/rd if b is not None and(rd:=F(max(H))if w is None and H else f)and rd>0 else None}
 if E:K=sorted({**B(Z_[43]),**dict(_pit_rows(series,Z_[126],asof))}.items());K=_sane(K);J,P,X=dict(K).get(E),_year_ago_val(K,E),B(_ce).get(E);Y=J and X is not None;I.update(net_income=X-max(0.,B(_q3).get(E)or 0.)if Y else None,total_assets_avg=(.5*(J+P)if P and.02<J/P<51. else J)if Y else None)
 if A:f=C.get(A)
 if o is not None and f and f>0 and(fl:=next((v for k in(Z_[548],Z_[549])if(v:=B(k).get(A)if A else(lambda q:G(k)if q is None else q)(_ttm_at(_pit_rows(series,_T+k,asof),a0)if series and a0 else None))is not None),None))is not None and(V:=abs(fl)-.05*f)>0:o-=V;I[_cC]=V
 if A:I[_dm]=o/f if o is not None and f and f>0 else None
 return p,y,S,n,ad,h,o,c[-1][1]if c else None,e[-1][1]if e else None,_series_yoy(series,_a7,asof,a_key=_bK,min_q=2,end=r),_series_yoy(series,_bI,asof,end=r),_series_yoy(series,_cR,asof,end=r),I
def erosion_flags(m,flags,n):c,e,d,g,l,j,i=(_FF(m.get(k))for k in(_P,_cS,"cash",_cE,Z_[7],_bV,_bZ));b=l if l is not None else None if j is None and i is None else(j or 0.)+(i or 0.);a=e is not None and b is not None and e<float(n.get(Z_[516],2.))and(d is None or b>d+(g or 0.));return[f for f,h in((Z_[228],c is not None and c>=float(n.get(Z_[558],.1))and bool({_C,_F}&set(flags))),(Z_[90],a))if h and f not in flags]
_residual_1a=lambda h,g,i:(b:=h[-4:],(None,None,None)if len(b)<4 or not _quarter_gap_ok([d for d,_ in b])or not(f:=[a for a in g if b[0][0]<=a[0]<b[-1][0]and a[1]>0])else((c:=[v for d,v in b if d>f[-1][0]],e:=f[-1][1]-sum(v for d,v in b if d<=f[-1][0])),(None,None,None)if e<=0 or len(c)<2 or min(c)<=0 or abs(_DO(b[-1][0])-_DO(f[-1][0])-round(91.25*len(c)))>20 else(sum(c)/e-1.,None,None))[-1])[-1]
def _five_q_annual_bridge(s,t):
 if len(s)<5 or not _quarter_gap_ok([d for d,_ in s[-5:]]):return None,None,None
 l,m,o,r,k=(j:=s[-5:])
 if any(v<=0 for _,v in j)or not 330<=_DO(k[0])-_DO(l[0])<=400:return None,None,None
 f=[(d,float(v))for d,v in t if v>0];h=k[1]/l[1]-1.
 if p:=next(((d,v)for d,v in reversed(f)if abs(_DO(d)-_DO(k[0]))<=7),None):
  g,c=p
  if n:=next(((d,v)for d,v in reversed(f)if 330<=_DO(g)-_DO(d)<=400),None):
   if abs(sum(v for _,v in j[1:])/c-1.)>.05:return None,None,_q0
   a=n[1]-l[1];return(None,None,_q0)if a<=0 or a<.05*n[1]else(h,(sum(v for _,v in j[1:4])+3*r[1])/(2*a)-1.,None)
 if not(q:=next(((d,v)for d,v in reversed(f)if abs(_DO(d)-_DO(m[0]))<=7 or abs(_DO(d)-_DO(o[0]))<=7),None)):return None,None,None
 g,c=q;i=m[0]if abs(_DO(g)-_DO(m[0]))<=7 else o[0];e=sum(v for d,v in j if d<=i);a,b=c-e,[v for d,v in j[1:]if i<d<k[0]];return(None,None,_q0)if not.15*c<=e<=.92*c or a<=0 or not b or a<.08*c else(h,(sum(b)+len(b)*r[1])/(2*a)-1.,None)
_a6=_R,_aS,_bU,_ce,_bP;_MEND_CACHE:dict[tuple[str,int],str]={};_NEAR_BOUNDS:dict[tuple[str,int],tuple[str,str]]={}
def _ax(e,d,_c=_MEND_CACHE):
 k=e[:10],d
 if(r:=_c.get(k))is not None:return r
 n=int(k[0][:4])*12+int(k[0][5:7])-1+d;c,b=n//12,n%12+1
 if len(_c)>=65536:_c.clear()
 _c[k]=a=f"{c:04d}-{b:02d}-{cp.calendar.monthrange(c,b)[1]:02d}";return a
def _e(d,e,f=16,_b=_NEAR_BOUNDS):
 if not d:return None
 s=e[:10]if type(e)is str and len(e)>10 else e
 if _Aj(d,(list,tuple))and len(d)>3 and type(d[0])is str and type(d[-1])is str and d[0]<=d[-1]:
  b=s,f
  if(a:=_b.get(b))is None:
   c=_DO(s)
   if len(_b)>=65536:_b.clear()
   _b[b]=a=date.fromordinal(c-f).isoformat(),date.fromordinal(c+f).isoformat()
  i=bisect.bisect_left(d,a[0]);return d[i]if i<len(d)and d[i]<=a[1]else None
 t=_DO(s)
 for k in d:
  if abs(_DO(k)-t)<=f:return k
 return None
def _identity_fill(q,k,j,ok):
 f=q[_R];i=[_e(f,s)for s in j];c=[s for s,h in zip(j,i)if h is None];a=k.get(_R)
 if len(c)!=1 or not a or a<=0:return{}
 g={}
 for b,d in q.items():
  if b!=_R and _e(d,c[0])is not None:continue
  e=[_e(d,s)for s in j if s!=c[0]]
  if None in e or k.get(b)is None:return{}
  g[b]=k[b]-sum(d[h]for h in e)
 return{b:(c[0],v)for b,v in g.items()}if ok(g[_R],a)else{}
def _h2(rows,f):
 t=[_DO(d)for d,_ in rows];g=[0,*(b-a for a,b in zip(t,t[1:]))];c=set()
 if any(x<=150 for x in g[1:]):
  for(e,v),o,x in zip(rows,t,g):
   if(x>150 or not x)and(y:=next(((a,w)for d,w in f if 0<=(a:=_DO(d))-o<=290 and w>0),None))and v>=.4*y[1]:
    u=[z for(_,z),p in zip(rows,t)if y[0]-355<p<=y[0]and p!=o]
    if x and(not u or y[1]-v-sum(u)<(2.5-len(u))*sum(u)/len(u))or not x and o==y[0]and not u and v>=.45*y[1]and len(q:=[z for(_,z),p,k in zip(rows,t,g)if 0<p-o<=300 and k<=150])>1 and v>=1.75*statistics.median(q):c.add(e)
 return[r for r in rows if r[0]not in c]if c else rows
_fy_bad=lambda q,b:any(abs(sum(v for _,v in w)/a-1.)>.1 for d,a in b if a>0 for i in range(4,len(q)+1)if(w:=q[i-4:i])[3][0]==d and _DO(q[-1][0])-_DO(d)<=370 and _quarter_gap_ok([e for e,_ in w]))
def _rows_view(series,asof,market=None):
 m=_bb(series);m._rc={};f=_pit_rows(m,_A,asof)
 if not f:return m
 c=_pit_rows(m,_I,asof)
 if len(k:=_h2(f,c))<len(f):m._rc[_A]=[r for r in _a5(m,_A)if r in k or r not in f];f=k
 i=bool(series.get(Z_[496]))
 if not c and not i:return m
 k=dict(f);d=list(k);q:dict[str,dict[str,float]]|None=None;l:dict[str,dict[str,float]]={}
 def ensure_q():
  nonlocal q
  if q is None:q={_R:k,**{b:dict(_pit_rows(m,_T+b,asof))for b in _a6[1:]}}
  return q
 def run(key,members,slots,ok,rev_tots=None):
  a=rev_tots if rev_tots is not None else dict(_pit_rows(m,key(_R),asof))
  if not a:return
  j=[e for e in sorted(a)if a[e]>0 and sum(1 for s in slots(e)if _e(d,s)is None)==1]
  if not j:return
  c=ensure_q();u={_R:a,**{b:dict(_pit_rows(m,key(b),asof))for b in members if b!=_R}};p={b:sorted(t)for b,t in u.items()};x={b:c[b]for b in members if c[b]}
  for e in sorted(a):
   w={b:u[b][h]for b,a in p.items()if(h:=_e(a,e))is not None}
   for b,(r,v)in _identity_fill(x,w,slots(e),ok).items():
    c[b][r]=v
    if b==_R and r not in d:bisect.insort(d,r)
    l.setdefault(b,{})[r]=v
 if c:
  g=dict(c)
  if _semi_cadence(k,market,g):run(lambda b:_aO+b,_a6,lambda e:[e,_ax(e,-6)],lambda v,a:.15*a<v<=.85*a,g)
  else:run(lambda b:_aO+b,_a6,lambda e:[_ax(e,-3*j)for j in range(4)],lambda v,a:.03*a<=v<=.7*a,g)
 n=_a6[:4]
 if i and all(_pit_rows(m,f"ytd{b}_Q3",asof)for b in n):run(lambda b:f"ytd{b}_Q3",n,lambda e:[e,_ax(e,-3),_ax(e,-6)],lambda v,a:.03*a<=v<=.7*a)
 for b,o in l.items():m._rc[_T+b]=sorted({**dict(_a5(m,_T+b)),**o}.items())
 return m
def _wk_norm(y,o,t):
 if y is None or t<5:return y
 b,a=o[t]-o[t-1],o[t-4]-o[t-5];return(1.+y)*a/b-1. if 340<=o[t]-o[t-4]<=390 and 75<=b<=110 and 75<=a<=110 and abs(b-a)>=5 else y
def _bj(rows,end):t=_DO(end);a=[d for d,v in rows if v>0 and 330<=t-_DO(d)<=400];return a[-1]if a else None
def _ar(series,asof,key):
 b=[(d,v)for d,v in _pit_rows(series,_A,asof)if v>0];c=dict(_qr(series,key,asof))
 for e,_ in reversed(b[-3:]):
  a=_bj(b,e)
  if a and e in c and a in c:return e,a,c,dict(b)
 return None
def _paired_gm_chg(series,asof):
 m=_ar(series,asof,_aR)
 if not m:return None
 e,a,b,c=m;d=dict(_pit_rows(series,_cF,asof));return None if cp.is_synthetic_full_gm(b[e],c[e],(d.get(e)or 0)>0)or cp.is_synthetic_full_gm(b[a],c[a],(d.get(a)or 0)>0)else b[e]/c[e]-b[a]/c[a]
def _op_pair(series,asof,f,i,g,h,ex=None):
 m=None if not series or h and i is not None and(f is not None or _qr(series,_cA,asof)==_pit_rows(series,_cA,asof))else _ar(series,asof,_cA)
 if not m:return f,i,g,h
 e,a,c,d=m
 if ex is not None:b=dict(_pit_rows(series,_aR,asof));ex.update(gross_profit=b.get(e),gross_profit_prior=b.get(a))
 return c[e],c[a],d[e],d[a]
def _share_base(rows):f=_DO(rows[-1][0]);b=[(f-_DO(e),e,a)for e,a in rows if a>0];c=[r[1:]for r in b if 330<=r[0]<=470];d=[r[1:]for r in b if 150<=r[0]<330];return c[-1]if c else d[0]if d else None
def _parity_pack(series,asof,d,c,l,yoy):
 b=list(_nonsec_ttm_pack(series,asof,d,c,l))
 if not series:return tuple(b)
 g=_pit_rows(series,_a7,asof)
 if b[9]is None and g and g[-1][1]>0:k=_share_base(g);b[9]=g[-1][1]/k[1]-1. if k else None
 for i,f in(10,_bI),(11,_cR):
  m=None if b[i]is not None else _ar(series,asof,f)
  if m and m[2][m[0]]>0 and m[2][m[1]]>0:e,a,j,h=m;b[i]=j[e]/j[a]*((1.+yoy)/(h[e]/h[a])if yoy is not None else 1.)-1.
 for i in 10,11:b[i]=v if(v:=b[i])is not None and-.98<v<50. else None
 return tuple(b)
def _gw_pack(series,asof,end,j,k,pq,l,m):
 d=[]
 for b in Z_[583],Z_[463]:a=[q for q in(_pit_rows(series,_T+b,asof),_sane(_pit_rows(series,_aO+b,asof)))if q and end and abs(_DO(end)-_DO(q[-1][0]))<=_ML];d.append((a[0][-1][1]if a else None,next((q[-1][1]-f for q in a if(f:=_year_ago_val(q,q[-1][0]))is not None),None)))
 (i,e),(_,g)=d;c=pq[0]is not None and pq[1]is not None and pq[2]and pq[3]and pq[0]/pq[2]<pq[1]/pq[3];h=bool(i and i>0 and(j and j>0 and i/j>m or e is not None and l and l>0 and e/l>m));return e,g,h and(k is not None and k<0 or bool(c))
def _u(c,b):a=[i for i in range(1,len(b))if 340<=_DO(b[i][0])-_DO(b[i-1][0])<=390 and b[i][1]>0 and b[i-1][1]>0];return b[max((i for i in a if c and b[i][0]<=c[-1][0]),default=a[-1])][0]if a else None
def _audited_residual_bridge(w,m,s):
 j=[i for i in range(1,len(m))if 340<=_DO(m[i][0])-_DO(m[i-1][0])<=390 and m[i][1]>0 and m[i-1][1]>0]
 if not j:return _residual_1a(w,m,s)
 if len(w)<4 or not _quarter_gap_ok([d for d,_ in w[-4:]]):return None,None,"QUARTER_FEED_GAP"
 f=w[-4:];u=max((i for i in j if m[i][0]<=f[-1][0]),default=j[-1]);h,c=m[u];n=m[u-1][1];o,t=[q for q in f if q[0]>h],[q for q in f if q[0]<=h];k=len(o)
 if k==0:return None,None,"TTM_OVERLAP_DOUBLE_COUNT"
 if k==4 or abs(_DO(f[-1][0])-_DO(h)-round(91.25*k))>20:return None,None,"FISCAL_CALENDAR_MISMATCH"
 l,a=sum(v for _,v in t),sum(v for _,v in o);e,p=c-l,a+l
 if e<=0 or a<=0:return None,None,"YTD_NON_MONOTONE_OR_RESTATED"
 b=c/n-1.
 if k in(2,3):return a/e-1.,b,None
 if max(v for _,v in f)/p>.55:return None,None,"SEASONALITY_ALIENATION"
 r,g=a/e-1.,p/c-1.;return(g,b,None)if p>c>n and r>=s and g>=s and b>=s else(g,b,"YOY_NOT_CONFIRMED_2Q")
def deflate_fx_growth(yoy,g,i,h):
 if(y:=_FF(yoy))is None or g is None:return None
 f=g if type(g)is int else g.toordinal()if _Aj(g,date)else _DO(str(g)[:10]);e,d=h(f),h(f-int(i));c,b=e[0]if _Aj(e,tuple)else e,d[0]if _Aj(d,tuple)else d;a=max(0.,-math.log(max(1e-6,c/b)))if c and b and c/b>0 else 0.;return _FF((1.+y)*(c/b)**min(1.,(a-.2)/.2)-1.)if a>.2 else y
def _ccy_guard(series,asof=None):
 b=_A,_I,_cz,_cK;f=[[r for r in series.get(k)or()if _Aj(r,dict)and r.get(_n)and(not asof or str(r.get(_B))[:10]<=asof)]for k in b]if series else[];d={str(r[_n]).upper()for k in(b if series else())for r in series.get(k)or()if _Aj(r,dict)and r.get(_n)};a={str(r[_n]).upper()for e in f for r in e}
 if len(d)<2 or not a:return series,next(iter(a),None)or(nsf.currency(series)if series else None),False
 c=str(max(next(h for h in f if h),key=lambda r:str(r.get(_B)))[_n]).upper();g=lambda r:not(_Aj(r,dict)and r.get(_n))or str(r[_n]).upper()==c;return{k:[r for r in v if g(r)]if _Aj(v,list)else v for k,v in series.items()},c,len(a)>1
def _bc(series,asof):
 if not series:return None
 e=(date.fromisoformat(asof)-timedelta(days=90)).isoformat();h=[r for r in _pit_rows(series,_cz,e)or _pit_rows(series,_cK,e)if r[1]>0];c=[r for r in _pit_rows(series,_I,asof)if r[1]>0]
 if not h or not c:return None
 (b,t),(a,f)=h[-1],c[-1];g=next((v for d,v in reversed(c)if 330<=_DO(a)-_DO(d)<=400),None)
 if g is None or not 140<=_DO(b)-_DO(a)<=225:return None
 return b,t,t/f-1.,f/g-1.,a,f
def _prepay(series,asof,end=None,f=None):
 for p in(_T,_aO)if series else():
  c=dict(_pit_rows(series,p+Z_[529],asof)or _pit_rows(series,p+Z_[204],asof))
  if c:
   e=dict(_pit_rows(series,p+Z_[530],asof));a=sorted((d,v+e.get(d,0.))for d,v in c.items());b=_year_ago_val(a,a[-1][0])
   if end and abs(_DO(end)-_DO(a[-1][0]))>200 or f and f>0 and max(a[-1][1],b or 0.)<.01*f:return None,None
   return a[-1][1]/b-1. if b and b>0 and a[-1][1]>0 else None,a[-1][1]
 return None,None
_BONUS_RATIOS=1.1,1.15,1.2,1.25,1.3,2.5,.125,.05
def _px_ratio(inp,i,d0,d1):
 b=_TC(lambda:inp.bars(i),None)if hasattr(inp,_bF)else None
 if not b:return None
 g,h=int(str(d0).replace("-","")[:8]),int(str(d1).replace("-","")[:8]);s=[x for x in(b if _GA(b,_bq,False)else sorted(b,key=lambda x:x[0]))if len(x)>=3 and _PF(x[1])and _PF(x[2])];e=_fast_bisect_bars(s,g)-1 if s else-1;f=_fast_bisect_bars(s,h)-1 if s else-1
 if e<0 or f<=e:return None
 p,d=1.,False
 for a,c in zip(s[e:f],s[e+1:f+1]):
  r=c[1]/a[1]/(c[2]/a[2])
  if r<=.8+1e-9 or r>=1.25-1e-9:p*=r;d=True
 return p if d else None
def _split_relief(s,day,inp,series,asof,n,sh,sy):
 a=(_share_base(sh)or(None,))[0]if sh else None
 if sy is None or a is None:return sy,None
 k,r,m,l,i=1.+sy,1.,int(a.replace("-","")),int(sh[-1][0].replace("-","")),_GA(inp,Z_[102],None)
 try:c=i(s,asof)if callable(i)else()
 except TypeError:c=i(s)
 for g in c or():
  d=int(str(g[0]).replace("-","")[:8])
  if m<d<=l and d<=int(asof.replace("-","")):r*=g[1]/g[2]if len(g)>2 else g[1]
 if r>1. and abs(k/r-1.)<=min(.25,abs(k-1.)):return k/r-1.,_AP
 if r<1. and k<.84 and k/r>=.75:return k/r-1.,_AJ
 w=[v for d,v in sh if d>=a and v>0];o=[x for x in w if abs(w[-1]/x-1.)<=.04]
 if r==1. and w[0]not in o and any(abs(w[i+1]/w[i]-1.)>.06 and any(abs(x/w[i]-1.)<=.04 for x in w[i+2:])for i in range(len(w)-2)):return w[-1]/o[0]-1. if len(o)>1 else None,Z_[4]
 if.84<k<1.1:return sy,None
 b=_ttm_at(_pit_rows(series,Z_[20],asof),n)if n else None;j=_pit_rows(series,Z_[30],asof);b=b if b is not None or not j else j[-1][1];h=_pit_rows(series,_bJ,asof)or _pit_rows(series,_a9,asof);f=_year_ago_val(h,h[-1][0])if h else None;e=_px_ratio(inp,s,a,sh[-1][0])
 if e is not None and(e<=.8+1e-9 and k>=1.2 and not(.55<e and b is not None and f and b>.05*max(1.,f))or e>=1.25-1e-9 and k<=.84):return k*e-1.,_AP if e<1. else _AJ
 if not(k>=1.1 and any(abs(k*q/p-1.)<=.025 for p in range(2,21)for q in range(1,min(p,11)))or e is None and(k>=1.1 or k<=.84)and any(abs(k/x-1.)<=.025 for x in _BONUS_RATIOS)):return sy,None
 if b is not None and f and abs(b)<=.01*max(1.,f)and abs(h[-1][1]/f-1.)<=.35:return None,Z_[31]
 return sy,None
def evaluate_global_symbol(symbol,series,day,inp,*,tw_row=None,nonus_basis=None,m_out=None):
 import dynamic_pool as dp;b1,E,D,ar,W=inp.cfg,inp.cfg[_bw],day.isoformat(),day.year*10000+day.month*100+day.day,str(symbol).upper();q,m,_c,M,fb=market_code_of(W),_dattr(inp,_bW).get(W)or{},_dattr(inp,_bM).get(W),_dattr(inp,_b4).get(W),_dattr(inp,_b0);X=str((tw_row or{}).get(_aj)or"").strip();X=f"{X} {m['sector']}"if X in(Z_[378],"其他")and m.get(_aj)else X;aI,g,ag=_c[0]if _c else M[0]if M else None,_c[1]if _c else X or(M[1]if M else _localize_sector(q,m[_aj])if m.get(_aj)else f"{MARKET_ZH.get(q,q)}市場標的"),_dattr(inp,_cp).get(W);bw,b4,Z=Z_[143]if _c or X or aI else Z_[119],(tw_row or{}).get(_U5)or m.get(_U5)or fb.get(W)or"",nonus_basis.get(_J)if _Aj(nonus_basis,dict)else None;(Z:=am[0][0].get(_bG))if _Aj(nonus_basis,dict)and not Z and _Aj(am:=nonus_basis.get(Z_[267]),list)and am and _Aj(am[0],list)and am[0]and _Aj(am[0][0],dict)else None;series,aJ,bx=_ccy_guard(series,D);y=aJ or Z or m.get(_J)or MARKET_TO_CCY.get(q,_D);b2,b0=_dattr(inp,_aN,{_D:1.}),_GA(inp,"_conn",None)or(c if _Aj(c:=_GA(inp,_bp,None),sqlite3.Connection)else None)
 if(ah:=inp.fx_memo if _Aj(inp,_av)else _GA(inp,_aU,{}).setdefault(Z_[598],{}).setdefault(D,{})if hasattr(inp,_aU)else{},bm:=lambda ccy:1. if str(ccy).upper()==_D else ah[ccy]if ccy in ah else ah.setdefault(ccy,spot_fx_usd(b0,ccy,D,fallback=b2)[0]if b0 is not None else fx_usd(ccy,b2)),at:=lambda a:ah[k]if(k:=(y,a))in ah else ah.setdefault(k,_flow_fx(b0,y,a,day,D,_b,b2)),(_b:=bm(y),F:=_dattr(inp,_bf).get(W)or _af(_GA(inp,"root",None),W)or{_D:_D,"EUR":"EUR"}.get(str(m.get(_J)or"").strip().upper())or MARKET_QUOTE_CCY.get(q,str(y))),(aw:=bm(F),b3:=m.get("sic")or(tw_row or{}).get("sic")or _adr_sic(inp,W)),O:={_y:W,_k:None,_U5:str(b4).strip(),_aX:q,_J:str(y).upper(),Z_[229]:str(F),_cX:_b,_cL:_b,Z_[594]:_h,"sic":b3,Z_[197]:str(b3)[:2]if b3 else None,_M:aI,Z_[230]:bw,Z_[141]:g,_U9:0.,_N:_d,Z_[260]:False,_ah:None,_V:[],_bm:"NONE",_bB:ag,_ag:None,_aW:None,"ready":True,_db:None,_aD:None,_S:None,_at:None,_c0:None},_b is None)[-1]:return{**O,_ah:_b5}
 if q=="DE"and str(y).upper()!="EUR"and not re.search(Z_[625],str(m.get(_U5)or b4)):return{**O,_ah:Z_[26]}
 st=exchange_st_status(W,b4,*(m.get(k)for k in(_U5,Z_[630],Z_[332])))if abs((_today()-day).days)<=14 else None
 if st==Z_[368]:return{**O,_ah:Z_[41],_V:[Z_[77]]}
 aZ=([Z_[133]]if st else[])+([Z_[108]]if bx else[])
 if((aC:=f"{g} {aI or''}".strip()+(f" {b4}".rstrip()if not(_c or X or M or m.get(_aj))else"")+(f" {bp}"if(bp:=X or str(m.get(_aj)or""))and bp not in g else""),series:=_rows_view(series,D,q)if series else series),aV:={d:v for d,v in(_pit_rows(series,_A,D)if series else())if v>0},[aV.__setitem__(aY,float(c5))for a in nonus_basis.get(_cU)or()if cp.parse_iso_day(aY:=str(a.get(_W)or""))and aY<=D and _pos_finite(c5:=a.get(_aG))and aY not in aV]if _Aj(nonus_basis,dict)and(not aJ or not Z or str(Z).upper()==str(aJ).upper())else None,(n:=_pit_rows(series,_I,D)if series else[],h:=_h2(sorted(aV.items()),n)),len(h)<2 and not n)[-1]:return{**O,_ah:_Q,"ready":False,_db:_r}
 if(H:=[d for d,_ in h[-4:]]if len(h)>=4 else[],ac:=len(h)>=4 and _quarter_gap_ok(H),ai:=not ac and len(h)>=4 and _semi_gap_ok(H)and _semi_cadence(dict(h),q,dict(n)),sb:=None if ac else _bc(series,D),not ac and not ai and not sb)[-1]:P,an=h[-1][0]if h else n[-1][0]if n else None,h[-1][1]if h else None;aK=_year_ago_val(h,P)if h and P else None;s=an/aK-1. if an is not None and aK and aK>0 else None;s=n[-1][1]/bP-1. if s is None and len(n)>=2 and(bP:=_year_ago_val(n,n[-1][0]))and n[-1][1]>0 else s;bj,bk=cp.parse_iso_day(h[-1][0])if h else None,lambda r,qd:bool(r and(a:=cp.parse_iso_day(r[-1][0]))is not None and(day-a).days<=MAX_ANNUAL_PROXY_AGE_DAYS and(qd is None or(qd-a).days<=_ML));a6=bk(n,bj);j=n[-1][1]if a6 else None;by=cp.parse_iso_day(P)or(cp.parse_iso_day(n[-1][0])if n else None)or day;u,aL=at(by.toordinal());x=j*u if j is not None else None;ad,ay=_pit_rows(series,_aR,D)if series else[],_pit_rows(series,_bR,D)if series else[];a7=bk(ay,bj);a8=bool(ad and P and ad[-1][0]==P);az,aS=ad[-1][1]if a8 else ay[-1][1]if a7 else ad[-1][1]if ad else None,an if a8 and an else j if a7 else an;gm,l=az/aS if az is not None and aS and aS>0 else None,_series_yoy(series,_a7,D,a_key=_bK,min_q=2);l=None if(l or 0.)<=-.4 else l;t={_l:s,_Y:None,_S:gm,_P:None,_aD:l};af,aR=dp.equity_capture_severity(t,None,False,inp.limits,b1);bz=float(_dattr(inp,_co).get(b1[_ac][Z_[517]],20.));_,_,bl=_audited_residual_bridge(h,n,E[_bl]);a9=Z_[223]if l is not None and l*100>=bz else _X if x is not None and x<E[_bO]else _AC if az is not None and az*u<=float(E.get(_cM,0.))else bl if bl and h else _q1 if s is not None and s<E[_bl]else _Q if len(h)<4 else Z_[94];ba=_r if a9==_Q and len(h)<4 else None;B=[*aR,*((Z_[123],)if len(h)>=4 else(Z_[124],)),*((Z_[149],)if n and not a6 else(Z_[125],)if j is not None else()),_Ac];O.update(basis=_Ag if s is not None else _d,yoy=s,quarter=P,flags=B,equity_capture=af,exit_reason=a9,ready=ba is None,wait_reason=ba,flow_fx_usd_per_unit=u,fx_basis=aL,shares_yoy=None if l is None else round(l,4),gross_margin=None if gm is None else round(gm,4));O[_aa]=None if(aW:=sa.classify_archetype(W,b3,aC,t))[_N]==_AX else aW[_aa];_aind(O,q);finish_row(O,t,[*B,*aZ],b1,None,x);return O
 a0=lambda:inp.bars(W)if hasattr(inp,_bF)else[];aa,B,K,C=a0()if q in _ae else None,[_w]if ai else[],False,None
 if ai:N,A,P,j,i=H[-2:],H[-4:-2],H[-1],h[-1][1]+h[-2][1],_w;J=h[-3][1]if h[-3][1]>0 else None;s,f=h[-1][1]/J-1. if J else None,h[-2][1]/h[-4][1]-1. if h[-4][1]>0 else None
 elif ac:p4=[d for d,_ in h[-8:-4]]if len(h)>=8 else[];N,A,P,j,i=H,p4 if len(p4)==4 and _quarter_gap_ok(p4)else[],H[-1],sum(v for _,v in h[-4:]),Z_[199];J,aX=_year_ago_val(h,P),_year_ago_val(h,h[-2][0]);s,f=h[-1][1]/J-1. if J and J>0 else None,h[-2][1]/aX-1. if aX and aX>0 else None;o=[_DO(d)for d,_ in h];s,f=_wk_norm(s,o,len(o)-1),_wk_norm(f,o,len(o)-2)
 else:N,A,(P,j),s,f,J,i=[],[],sb[:2],None,None,None,_U
 if q=="TW"and s is not None and(bO:=_ak(W,day,P,h,tw_row,inp,rev_ccy=y))is not None:f,s,K,i=s,.7*bO+.3*s,True,_Z;B+=[_8,Z_[120]]
 elif q=="TW"and s is not None and(bn:=_bg(_ad(W,day,tw_row,inp),P)):w=.7*bn[1]/3.;f,s,K,i=s,w*bn[0]+(1.-w)*s,True,_Z;B+=[_8,Z_[109]]
 ap=yb=None
 if ac and(s is None or f is None):
  bg,aA,ao=_five_q_annual_bridge(h,n)
  if(bg,aA,ao)!=(None,None,None):ap=h[-2][0]if len(h)>=2 else None
  else:bg,aA,ao=_audited_residual_bridge(h,n,E[_bl]);ap=_u(h,n);yb="TTM"if n and sum(d>n[-1][0]for d,_ in h[-4:])==1 else"YTD"
  if ao in(Z_[69],Z_[70],_q0,Z_[88]):C=ao
  elif bg is not None and aA is not None:
   if f is None:f,i,C=aA,_3,ao
   else:ap=None
   if s is None:s,i=bg,_3
   else:yb=None
   B.append(Z_[27])
 if ac and _fy_bad(h,n):C=_q0
 if sb and(s is None or f is None):s,f,P=sb[2]if s is None else s,sb[3]if f is None else f,max(P,sb[0]);B.append(_U)
 V=_DO(P);u,aL=at(V)
 if str(y).upper()!=_D and b0 is not None and(s is not None or f is not None):
  bA=_DO(ap)if i==_3 and ap else V if K else _DO(sb[4])if i==_U and sb else _DO(h[-2][0])if len(h)>=2 else V-(182 if ai or i==_U else 365);y0,bG=s,f;s=deflate_fx_growth(s,V,365,at);f=deflate_fx_growth(f,bA,365,at)
  if s!=y0 or f!=bG:B.append(Z_[78])
 bb,x,au,aM=day.toordinal()-V>FRESH_QUARTER_DAYS,j*u,h[-1][1]if h else j,j/4.;aN,bB,U=statutory_freshness(sorted({P,*(d for d,_ in h)}),q,day,basis=_w if ai or i==_U else _Z if K else None,annual_age=V-_DO(n[-1][0])if n else None);ad,L,bC,I,T,z,G,bc,Y,l,aO,av,p=_parity_pack(series,D,N,A,h,s)
 if i==_U:tr=lambda k,v:v if v is not None else dict(_pit_rows(series,Z_[599]+k,D)).get(P);L,I,T,z,G=tr(_aS,L),tr(_bU,I),tr(_ce,T),tr(_bP,z),tr(_c7,G)
 aD=lambda k:_ttm_at(_pit_rows(series,_T+k,D),N)if series and N else None;aj=aD(_q3)
 if aj is None and T is not None and(bH:=aD(Z_[518]))is not None:aj=T-bH
 if aj and aj>0 and T is not None:bd=aD(Z_[497]);T,z=T-aj,z if bd is None or _q2 in p else bd;B.append(Z_[51])
 ae=_pit_rows(series,_a7,D)or _pit_rows(series,_bK,D)if series else[];l,be=_split_relief(W,day,inp,series,D,N,ae,l);B+=[be]if be else[]
 if(l or 0.)<=-.4:l=None;B.append(Z_[4])
 gm,ak,bf=L/j if L is not None and j>0 else None,dict(ad).get(P),_year_ago_val(ad,P);a1=dict(_pit_rows(series,_cF,D))if series else{};bq=dict(_pit_rows(series,Z_[134],D))if series else{};nc=sum((a1.get(e)or 0)>0 for e in N);br=nc>2 or not(nc and len(N)==4)and bool((bq.get(P)or 0)>0 or(a1.get(P)or 0)>0);S=cp.is_synthetic_full_gm(L,j,br);gm=None if S else gm
 if S:ak=p[_c6]=p[_cQ]=p[Z_[369]]=p[Z_[22]]=None
 Q=ak/au-bf/J if not S and ak is not None and bf is not None and au>0 and J and J>0 else None if S else _paired_gm_chg(series,D)
 if Q is None and gm is not None and i==_U and(ay:=dict(_pit_rows(series,_bR,D)).get(sb[4]))is not None:Q=gm-ay/sb[5]
 aw,a3,R=_lse_scale_check(q,F,aw,aa,ar,P,j,x,L,n,ae[-1][1]if ae else None,series);bt=sum(v for k,v in h if k in set(A))if A else None;pq=_op_pair(series,D,I,_ttm_at(bC,A)if A else None,j,bt,None if S else p);aE=_gw_pack(series,D,P,bc,Q,pq,None if p.get(_bQ)is None else j-p[_bQ],float(E.get(Z_[501],.45)));bh,(bI,bJ,bK,bL)=E[_bl],E.get(Z_[502])or(9.,9.,9.,9.);a2=s is None or f is None or s<bh or f<bh;bu=Q if Q is not None else pq[0]/pq[2]-pq[1]/pq[3]if pq[0]is not None and pq[1]is not None and pq[2]and pq[3]and pq[2]>0 and pq[3]>0 else 0.;aF=a2 and i in(Z_[199],_3,_Z)and s is not None and f is not None and bu>=bL and((G or 0.)>0 or(I or 0.)>0 or(z or 0.)>0)and(s>=bI and f>=bJ and s-f>=bK or s>=.75 and f>=-.35 and s-f>=.6 and gm is not None and gm>=.35)and sa.classify_archetype(W,b3,aC,{_S:gm,_bS:p.get(_bS),_c3:av})[_aa]!=_AA;bD,(aT,bM)=f"{g} {m.get('sector')or''} {b4 if'金融'in g or not(_c or X or M or m.get(_aj))else''}",_prepay(series,D,P,j);B.extend(b for a,b in((S,Z_[61]),(aF,_do),(R,_AB),(not R and str(a3)!=str(F),Z_[110]),(any(a[1]>0 and b[1]/a[1]-1.>=E[Z_[566]]for a,b in zip(h[-5:],h[-4:])),_AS),(Q is not None and Q<=float(E.get(Z_[560],-.03)),_0),(I is not None and I>0 and j>0 and(s or 0.)>=.2 and pq[2]and pq[3]and pq[1]is not None and(pq[1]<=0 or pq[0]/pq[2]-pq[1]/pq[3]>=.01),_H),(I is not None and I>0 and z is not None and z<0,_s),(G is not None and 0<G<=j and G-abs(p.get(_aF)or 0.)>0,_f),(p.get(_b2)is not None and p[_b2]>=.2,_1),(aE[2],Z_[91]),(s is not None and aO is not None and _mat(p.get(_dw),j)and sa._wcr(aO,s)>float(E.get(Z_[561],.25)),_F),(s is not None and av is not None and _mat(p.get(Z_[196]),j)and sa.inv_gap({**p,Z_[318]:z,_K:j},av,s)>float(E.get(Z_[562],.25)),_C),(p.get(_cC),_6),(aT is not None and s is not None and aT>=.2 and aT-s>=.1 and(bM or 0.)>=.02*j,_AO))if a);F=a3;Yl=None if Y is None else Y+(p.get(_cE)or 0.);aG=_dn if non_operating_financial(b3,bD,E)else _AB if R else _du if U>90 else C if C is not None and not(aF and C==_q1)else _q1 if a2 and not aF else Z_[80]if L is not None and L>E[Z_[569]]*j or T is not None and T>float(E.get(Z_[570],1.5))*j else _AC if L is not None and L*u<=float(E.get(_cM,0.))else Z_[96]if Q is not None and Q<=float(E.get(Z_[571],-.1))else Z_[82]if I is not None and I<0 and z is not None and z<0 and Y is not None and Y>=0 and 4.*Yl/abs(z)<float(E.get(Z_[572],4.))else Z_[74]if p.get(_dm,0)is not None and fcf_burn_unfunded(G,j,Yl,p.get(_dm))else _X if x<E[_bO]else None;aa=lb if aa is None and callable(bQ:=_GA(inp,Z_[386],None))and(lb:=bQ(W))is not None and(aG not in((None,_X)if(b1.get(_bX)or{}).get(_ck)else(None,))or(lq:=dp.liquidity(lb,day,b1,fx_rate=aw))["dv"]is not None and(lq["dv"]<.5*radar_dv_floor(b1)or lq[_by]<.5*float(b1[_ac][_c4])))else aa if aa is not None else a0();a4=is_halted_5d(aa,day,max_bad_days=int((b1.get(_ac)or{}).get(_bk,b1.get(_bk,2))));cs=top20.capture_score({_l:s,_Y:f,_P:Q,_U17:None})[0]if s is not None else 0.;ax,c4,aP,al=dp.liquidity(aa,day,b1,fx_rate=aw),{Z_[286]:bool(non_operating_financial(b3,bD,E)or sa.classify_archetype(W,b3,aC,{_S:gm})[_aa]==Z_[5]),"roic":(I*.79/ic if ic>0 else cp.operating_roic_fallback(ic,cp.resolve_total_debt(p.get(Z_[7]),p.get(_bV),p.get(_bZ),p.get(Z_[24]),p.get(Z_[284]),bc,bM),p.get(Z_[284]),Yl,I,j))if I is not None and(ic:=p.get(_cT))is not None else None,Z_[375]:z/n0 if z is not None and(n0:=p.get(_q2,T))and n0>0 else None},ae[-1][1]if ae and abs(_DO(P)-_DO(ae[-1][0]))<=400 else None,None if L is None or S else L*u;bv=max(p[_bo],default=1.);p[_bo]=p.pop("_gmh");c4[_di]=(min(4.*ak*u,2.*al)if ak is not None and al>0 else al)if al is not None else x*bv if x>0 else None
 if c4[Z_[286]]:p["iroic"]=p[Z_[22]]=None;p.pop(Z_[0],None)
 if q!="US"and ax.get(_by)and aP and aP>0:
  sf=1.;b7=ae[-1][0]if ae else None
  if b7 and b7<D:
   b6=_GA(inp,Z_[102],None)
   try:b5=b6(W,D)if callable(b6)else()
   except TypeError:b5=b6(W)
   sf=cp.split_mult(b5,b7,ar)
   if sf==1. and(c1:=_px_ratio(inp,W,b7,D))and c1>0:sf=1./c1
  b9=(_pit_rows(series,Z_[15],D)or _pit_rows(series,Z_[35],D))if series else[];b8=b9[-1][1]if b9 and abs(_DO(P)-_DO(b9[-1][0]))<=400 else None
  if b8 is not None and p.get(Z_[7])is None:c4[Z_[7]]=b8
  bs,c0=p.get(_bV),p.get(_bZ);bE=b8 if bs is None and c0 is None and b8 is not None else(bs or 0.)+(c0 or 0.);aQ=ax[_by]*aP*sf;B+=[Z_[71]]if al is None and c4[_di]else[];c4.update(mcap_usd=aQ,ev_usd=max(aQ+(bE-(Yl or 0.))*_b,.5*aQ));c2,c3=cp.calc_yields(p.get(_cb),p.get(_b6),p.get(_aF),aQ,u,R,l)
  if c2 is not None:c4[Z_[160]]=c2
  if c3 is not None:c4[Z_[161]]=c3
 c4[Z_[13]]=None if G is None or p.get(_aF)is None else G-abs(p[_aF]);t={_an:D,_E:P,_l:s,_Y:f,_ba:None if s is None or f is None else s-f,_S:gm,_P:Q,_U17:None,_aD:l,_b3:None,_bd:None,_aB:round(cs,4),_K:j,_at:x,_a2:bb,Z_[317]:aM,"ebit":pq[0],Z_[353]:pq[1],_aG:pq[2],Z_[251]:pq[3],Z_[221]:aE[0],Z_[464]:aE[1],_q2:T,"ni_ttm":T,"oi_ttm":I,"cfo":z,Z_[318]:z,Z_[101]:bc,_dm:_div(G,j),_bv:G,Z_[584]:365.*bo/(4.*(au if ac else aM))if series and(bo:=dict(_qr(series,_bI,D)).get(P))is not None and bo>=0 and(au if ac else aM)>0 else None,"cash":Y,"ar_yoy":aO,_c3:av,**p,**c4,Z_[222]:_div(J*len(N),p[_bQ])if J else None,Z_[157]:Z_[224]if q=="TW"else Z_[131],Z_[252]:i,_V:B};af,aR=dp.equity_capture_severity(t,None,False,inp.limits,b1);B.extend(aR);t[_bm]=af;a5=not bb and U<=90 and aG in(None,_X)and af not in(Z_[376],Z_[79])and ag not in b1[_ac][Z_[59]]and not a4;aq=bN(W,day,t)if callable(bN:=_GA(inp,_cP,None))else _FF(_dattr(inp,_bT).get(W))
 if s is None:bi,aU,aB=0.,_d,{}
 else:bi,aU,aB=score_v5(t,sic=b3,text=aC,symbol=W,lead_confidence=aq,freshness=aN,tier1_eligible=a5);bF=ag;O[_bB]=ag=dp.cyclical_peak_phase(aB,t,B,ag)
 B.extend(erosion_flags(t,B,E)+([_Ac]if aU not in("FULL",_Ad)else[]));aH=_pend(inp,day);ab=dp.gate_reason(t,W in aH or q!='US'and offer_holds(aa or(),ar),ag,ax,None,inp.limits,b1,aG,eq_severity=af,actions_corrupt=bool(_Aj(aH,dict)and aH.get(_cu)));ab=_du if U>90 and ab in(None,Z_[331])else ab;ab=Z_[14]if a4 and ab in(None,_AE,_5,Z_[200])else ab;O.update(**{k:v*u for k,v in((_bv,G),(_aF,p.get(_aF)),(_cb,p.get(_cb)),(_b6,p.get(_b6)))if v is not None},**dp._buffett_fields(t,u,x,_b),**({Z_[0]:True}if t.get(Z_[0])is True and not c4[Z_[286]]else{}),lead_confidence=None if aq is None else round(aq,4),score=bi,basis=aU,yoy=s,quarter=P,flags=B,equity_capture=af,liquidity=ax,eligible=ab is None,quote_currency=str(F),flow_fx_usd_per_unit=u,fx_basis=aL,freshness=round(aN,6),cadence=bB,overdue_days=U,revenue_basis=i,yoy_basis=yb if i==_3 else i if i in(_w,_Z,_U)else None,shares_yoy=None if l is None else round(l,4),gross_margin=None if gm is None else round(gm,4),exit_reason=ab);O.update(ready=False,wait_reason=Z_[147])if(_GA(aa,_aV,None)or(_fast_bisect_bars(aa,ar)if _GA(aa,_bq,False)else sum(1 for b in aa if b[0]<=ar)))<b1[_dj][Z_[592]]else O.update(ready=False,wait_reason=Z_[148])if b1[_dj].get(Z_[293])and not O[_U5]else O.update(ready=False,wait_reason=_r)if not K and ab==_q1 and len(h)<6 and x>=E[_bO]else None;O[_aa]=None if aB.get(Z_[237])==_AX else aB.get(_aa)or(None if(aW:=sa.classify_archetype(W,b3,aC,t))[_N]==_AX else aW[_aa]);_aind(O,q);finish_row(O,t,[*B,*aZ],b1,lambda:acute_drawdown_break(aa,ar),t.get(_at))
 if not b3 and s is not None and ab in dp.RADAR_EXITS:O["_m"]=t,aq,aN,a5,bF
 if m_out is not None:m_out.update(t)
 return O
def adopt_sic(c,o):
 import dynamic_pool as dp;(t,l,f,ok,ph),a=c["_m"],o.get("sic");x=(c if a else o)[Z_[141]];s,b,r=score_v5(t,sic=a,text=x,symbol=c[_y],lead_confidence=l,freshness=f,tier1_eligible=ok);T=Z_[11];B=[y for y in c[_V]if y!=T or r[_aa]==_AA];c={**c,"sic":a,Z_[197]:str(a)[:2]if a else None,_U9:s,_N:b,_bB:dp.cyclical_peak_phase(r,t,B,ph)or(c[_bB]if T in B else None),_aa:None if r[Z_[237]]==_AX else r[_aa]};_aind(c,c[_aX]);g=dp.load_config();e=c[_ah]
 if non_operating_financial(a,f"{x} {c[_U5]}",g[_bw]):e=_dn
 if c[_aa]==_AA and(y:=_do)in B:B.remove(y);e=_q1 if e in dp.RADAR_EXITS else e
 if c[_bB]in g[_ac][Z_[59]]and e in dp.RADAR_EXITS:e=Z_[287]
 c.update(eligible=e is None,exit_reason=e);return finish_row(c,dict(t),list(dict.fromkeys(B)),g,None,c[_at])
def fpi_overlay(E,F,day,inp):
 s,d=F or{},day if _Aj(day,date)else date.fromisoformat(str(day)[:10]);g,E,r=d.isoformat(),str(E).upper(),c if _Aj(c:=_GA(inp,_bp,None),sqlite3.Connection)else None;l=_GA(inp,_aU,{});t=inp.nonsec_for_market("US").get(E)if callable(_GA(inp,Z_[165],None))and _az not in l else _dattr(inp,_az).get(E);x=inp.nonsec_fetched_at(E)if callable(_GA(inp,Z_[166],None))and _aA not in l else _dattr(inp,_aA).get(E);w=_pit_merge(pit_series(r,g,[E]).get(E,{})if r else{},t,g,x)or{};C=n if _Aj(n:=_dattr(inp,_bh).get(E),dict)else None;u=[e for e,v in _pit_rows(w,_A,g)if v>0]+[e for q in(C or{}).get(_cU)or()if(e:=str(q.get(_W)or"")[:10])and e<=g];f=str(s.get(_E)or"")
 if not u or max(u)<=f and not(s.get(_c8)==_Ai and s.get(_Y)is None):return None
 m={};h=evaluate_global_symbol(E,w,d,inp,nonus_basis=C,m_out=m)
 if m.get(_l)is None:return None
 b=_PF(s.get(_at)or s.get(_K))
 if b and f:
  o=_ccy_guard(w,g)[0];a=next((v for e,v in _pit_rows(o,_I,g)if abs(_DO(e)-_DO(f))<=10),None);A=[(e,v)for e,v in _pit_rows(o,_A,g)if e<=f][-4:]
  if a is None and len(A)==4 and _quarter_gap_ok([e for e,_ in A])and abs(_DO(A[-1][0])-_DO(f))<=10:a=sum(v for _,v in A)
  i,D=str(s.get(_bG)or"").upper(),_dattr(inp,_aN,{_D:1.});p=lambda ccy:flow_avg_fx_usd(r,ccy,date.fromordinal(_DO(f)-364).isoformat(),f,g,fallback=D)[0]
  if i==h[_J]and _PF(s.get(_K)):b,B=float(s[_K]),1.
  else:B=p(h[_J]);b=float(s[_K])*(p(i)or 0.)if i not in("",_D)and _PF(s.get(_K))else b if s.get(_at)or i in("",_D)else b*(p(i)or 0.)
  if a and B and b and abs(a*B/b-1.)>(.05 if h[_J]==_D else.1):
   G=next((v for e,v in _pit_rows(o,_I,g)if v>0 and 330<=_DO(f)-_DO(e)<=400),None);H=s.get(_l)if s.get(_c8)==_Ai else None
   if not G or not _Aj(H,(int,float))or abs(a/G-1.-H)>.05:return{Z_[595]:True,_V:[Z_[62]]}
 y=lambda k,v:type(v)in(int,float)and not re.search(_PC['sm_no_fx'],k);j={k:v*h[_cX if re.search(Z_[536],k)else _cL]if y(k,v)else v for k,v in m.items()};j[Z_[13]]=None if j.get(_bv)is None or j.get(_aF)is None else j[_bv]-abs(j[_aF]);j[Z_[585]]=None if j.get(_q2)is None else"TTM";j[_E]=h[_aW];z=None if h.get(_ah)in(_5,_AE,_dg,Z_[200],Z_[14])else h.get(_ah);return{_E:h[_aW],Z_[621]:j,_bw:z,_V:[Z_[103],*h[_V]]}
_ASOF_LAG_CACHE:dict[str,tuple[str,str]]={}
def _a0(asof):
 if(b:=_ASOF_LAG_CACHE.get(asof))is not None:return b
 d=date.fromisoformat(asof[:10])
 if len(_ASOF_LAG_CACHE)>=4096:_ASOF_LAG_CACHE.clear()
 _ASOF_LAG_CACHE[asof]=a=(d-timedelta(days=NONSEC_LAG_DAYS[_T])).isoformat(),(d-timedelta(days=NONSEC_LAG_DAYS[_aO])).isoformat();return a
def _pit_lag_filter(ns,asof,fday):
 if not ns:return ns
 c=str(fday)if fday else"";j=bool(c)and c<=asof;i,l=_a0(asof);g,n,h=cp._DAY_CACHE,cp._cache_day,cp._MISSING;f=None
 for k,d in ns.items():
  if not _Aj(d,list)or not d:continue
  o=i if k[:9]==_T else l;b=None
  for p,r in enumerate(d):
   a=r.get(_B)if type(r)is dict else r.get(_B)if _Aj(r,dict)else None;e=a if type(a)is str and len(a)==10 else str(a)[:10]if a is not None else"";q=bool(e)and(n(e)if(m:=g.get(e,h))is h else m)is not None and(j and e<c or e<=o)
   if not q:
    if b is None:b=d[:p]
   elif b is not None:b.append(r)
  if b is not None:
   if f is None:f=dict(ns)
   f[k]=b
 return ns if f is None else f
def _pit_merge(d,ns,asof,fday=None):return d or _pit_lag_filter(ns,asof,fday)if not d or not(ns:=_pit_lag_filter(ns,asof,fday))else(a:=lambda a,k:{str(r.get(_B))[:10]for r in a.get(k)or()if _Aj(r,dict)},d if all(a(ns,k)<=a(d,k)for k in(_A,_I))else{**d,**{k:sorted([*(d.get(k)or()),*(r for r in b if _Aj(r,dict)and str(r.get(_B))[:10]not in c)],key=lambda r:str(r.get(_B)))for k,b in ns.items()if _Aj(b,list)and(c:=a(d,k))is not None}})[-1]
def _v(inp,pc,conn,m,p):
 a=_GA(inp,_aU,{});f=any(n in a and a[n]is not a.get("_nsl",{}).get(n)for n in(_az,_aA));b=["OVR",a.get(_az),a.get(_aA)]if f else["ST",j]if(j:=_TC(lambda:nonsec_store_stat(inp.root),None,OSError))is not None else None
 if b is None:return None
 o=_dattr(inp,_bW);h=next((["F",k]for k,v in _ROSTER_FILE_CACHE.items()if v[0]is o),None)or["D",o];l=inp.bar_stats()if callable(_GA(inp,Z_[201],None))else{};g=a[_cl]if l is a.get("_bst")and _cl in a else hashlib.blake2b(marshal.dumps(sorted((k,int(v[0]),int(v[1]))for k,v in l.items()if"."in k[:-5]),4)).hexdigest()
 if l is a.get("_bst"):a[_cl]=g
 i=_dattr(inp,_bf);e=_TC(lambda:hashlib.blake2b(marshal.dumps(i,4)).hexdigest(),None,(ValueError,TypeError))or i;c=[_dattr(inp,_bh),_dattr(inp,_aN,{_D:1.}),_dattr(inp,_co),_dattr(inp,_cp),_dattr(inp,_bM),_dattr(inp,_b4),_dattr(inp,_bT),_GA(inp,_cm,None),_dattr(inp,_cf)];d=_TC(lambda:hashlib.blake2b(marshal.dumps(c,4)).hexdigest(),None,(ValueError,TypeError));return hashlib.sha256(json.dumps([pc["e"],_xs(inp),m,b,h,g,d if d is not None else c,e,sorted(p),_GA(inp,_dc,None),_GA(inp,Z_[272],None),len(_dattr(inp,_b0))],sort_keys=True,default=str).encode()).hexdigest()
def _a1(inp,days,pinned_symbols=()):
 n=inp.pec()if callable(_GA(inp,"pec",None))else None;y=inp.cfg.get(_cc)or{};p=_GA(inp,_bp,None)
 if not(n and y.get(_c1,True)and y.get(_cH)and int(y.get(_cB,0))<=0 and _Aj(p,sqlite3.Connection)):return None
 K=lambda a:v if _Aj(v:=_GA(inp,a,None),(set,frozenset,list,tuple))else();D={str(x).upper()for x in(*K(_b8),*pinned_symbols)};l=(score_v5,build_serenity_audit,_today,evaluate_global_symbol,run_global_funnel)==_ai;u=_db_stat(p)if l else None;i=_v(inp,n,p,u,D)if u is not None else None;z,e,h={},[],{}
 if i is not None:
  o=bool(_GA(inp,_dc,None))
  for d in days:
   g=d.isoformat();j=_pend(inp,d);Q=_TC(lambda:inp._fs_sig(n,g))if o and callable(_GA(inp,Z_[631],None))else None;t=hashlib.sha256(json.dumps([i,g,j,abs((_today()-d).days)<=14,Q],sort_keys=True,default=str).encode()).hexdigest();h[d]=t;C=_TC(lambda:n["c"].execute(_cs,(f"gl_day|{g}",)).fetchone(),None,sqlite3.Error)
   if C and C[0]==t and(I:=_TC(lambda:[_day_pu(f"gl_day|{g}",t,C[1])],None,_PEC_ERR)):z[d]=I[0]
   else:e.append(d)
  if not e:return{d:z[d]for d in days}
 else:e=list(days)
 E={d:_be(inp,n,p,d.isoformat())for d in e};F,r,H=_ns_meta(inp,n),_dattr(inp,_bh),_tw_by(inp);A=[_dattr(inp,a)for a in(_bW,_bM,_b4,_b0,_cp,_bf,_cf,_bT)];P=inp.bar_stats()if callable(_GA(inp,Z_[201],None))else{};k=_GA(inp,_cP,None);J=sorted({str(s).upper()for s in(*F,*r,*(s for m in E.values()for s in m[_bA]))if market_code_of(s)!="US"});f=[];S=_dattr(inp,_az);X={};pn=_pn(inp)
 for c,v in _dattr(inp,_aN,{_D:1.}).items():X.setdefault((_norm_ccy(c)or(c,))[0],[]).append((c,v))
 X={c:sorted(v)for c,v in X.items()}
 def U(s,mf,lc,fm):
  mk=market_code_of(s);cs={MARKET_TO_CCY.get(mk),MARKET_QUOTE_CCY.get(mk),lc,pn.get(s)};nb=r.get(s)
  if mf and mf[5]:cs.update(mf[5].split(","))
  if _Aj(gi:=A[0].get(s),dict):cs.add(gi.get(_J))
  if _Aj(nb,dict):cs.add(nb.get(_J));_Aj(op:=nb.get(Z_[267]),list)and op and _Aj(op[0],list)and op[0]and _Aj(op[0][0],dict)and cs.add(op[0][0].get(_bG))
  if _Aj(v:=S.get(s),dict):cs.update(x.get(_n)for w in v.values()if _Aj(w,list)for x in w if _Aj(x,dict))
  if H.get(s):cs.add("TWD")
  return[(c,fm.get(c),X.get(c))for c in sorted({(_norm_ccy(x)or(x,))[0]for x in cs if x and _Aj(x,str)})]
 for d in e:
  m=E[d];g=d.isoformat();j=_pend(inp,d);fm={x[0]:x for x in m["fx"]};R=json.dumps([n["e"],g,_dattr(inp,_co),bool(_Aj(j,dict)and j.get(_cu)),abs((_today()-d).days)<=14],default=str);L,O={**m[_as],**A[5]},set(m[_bA]);q={s:hashlib.sha1((R+json.dumps([pn.get(s),m["f"].get(s),m["p"].get(s),(m.get("rev")or{}).get(s),U(s,m["f"].get(s),L.get(s),fm),F.get(s),P.get(cp.bar_cache_name(s).upper()),*(a.get(s)for a in A[:5]),L.get(s),A[6].get(s),H.get(s),_q(inp,s),A[7].get(s),r.get(s),k(s,d,None)if callable(k)else A[8].get(s),s in j,s in D,s in O,_adr_sic(inp,s),_TC(lambda:inp.split_events(s,g))],default=str)).encode()).hexdigest()[:24]for s in J};B={s:v[0]for s,b in n["c"].execute(Z_[537],(n["e"],json.dumps(q))).fetchall()if(v:=_TC(lambda b=b:[_pu(b)],None,_PEC_ERR))};M=_evaluate_global(inp,[d],pinned_symbols,only={s for s in q if s not in B},sink=lambda p,q=q:_gl_store(n,q,p))[d]if len(B)<len(q)else{};M and len(M)%_CK<1 and _pec_w(n["c"],lambda c:c.execute(_PEC_PRUNE.format(_da)));z[d]=w={s:B[s]if s in B else M[s]for s in q}
  if d in h and(N:=_TC(lambda v=w:_pz(v),None,(TypeError,ValueError)))is not None:f.append((f"gl_day|{g}",h[d],N))
 if f:G=max(8,len(days));_pec_w(n["c"],lambda c:(c.executemany(_cr,f),c.execute(f"DELETE FROM run_memo WHERE k LIKE 'gl_day|%' AND k NOT IN (SELECT k FROM run_memo WHERE k LIKE 'gl_day|%' ORDER BY k DESC LIMIT {G})")))
 return{d:z[d]for d in days}
_CK=1000
def _ck_eval(a,fn,sink=None):
 o,p={},{}
 for s in a:
  o[s]=p[s]=fn(s)
  if sink and len(p)>=_CK:sink(p);p={}
 if sink and p:sink(p)
 return o
PIT_DAMAGED=[]
def evaluate_global(inp,days,pinned_symbols=()):
 try:a=_a1(inp,days,pinned_symbols)
 except _PEC_ERR as e:a=None;type(e)is sqlite3.DatabaseError and not pec_damaged(inp.root)and PIT_DAMAGED.append(str(e))
 return a or _evaluate_global(inp,days,pinned_symbols)
_evaluate_global=lambda inp,days,pinned_symbols=(),only=None,sink=None:((y:=inp.cfg,e:=inp.cfg.get(_cc)or{}),{d:{}for d in days}if not e.get(_c1,True)else((h:=_dattr(inp,_az),a:=_dattr(inp,_bh),k:=_tw_by(inp),b:=bool(e.get(_cH))),(q:=int(e.get(_cB,0)if b else e.get(Z_[567],300)),l:=c if b and _Aj(c:=_GA(inp,_bp,None),sqlite3.Connection)else None,A:=_dattr(inp,_aN,{_D:1.})),g:={d:run_global_funnel(l,d.isoformat(),y,A,only)for d in days}if l is not None else{},(n:={d:f[Z_[392]]for d,f in g.items()},i:={str(s).upper()for s in(*h,*a,*(s for f in g.values()for s in f[Z_[391]]))if market_code_of(s)!="US"}),t:=lambda a,b:v if _Aj(v:=_GA(inp,a,None),b)else(),m:=i&{str(s).upper()for s in(*t(_b8,(set,frozenset,list,tuple)),*a,*k,*pinned_symbols)if market_code_of(s)!="US"},z:=_dattr(inp,_aA),j:=lambda s,d:_pit_merge((n.get(d)or{}).get(s),h.get(s),d.isoformat(),z.get(s)),w:=lambda c,d:(0,-(a[-1][1]/b-1.),c)if len(a:=_pit_rows(j(c,d)or{},_A,d.isoformat()))>=5 and a[-1][1]>0 and(b:=_year_ago_val(a,a[-1][0]))and b>0 else(1,0.,c),o:={d:sorted(only)if only is not None else sorted(i if b and q<=0 else m|set(sorted(i-m,key=lambda s:w(s,d))[:max(0,q-len(m))]))for d in days},u:={d:_av(inp,l,d.isoformat(),{s:r[5]for s,a in g[d][_cq].items()for r in a[-1:]if r[5]},g[d][_cq],{str(x).upper()for x in(*t(_b8,(set,frozenset,list,tuple)),*pinned_symbols)})for d in days}if l is not None else{},{d:_ck_eval(o[d],lambda s,d=d:evaluate_global_symbol(s,j(s,d),d,u.get(d,inp),tw_row=k.get(s),nonus_basis=a.get(s)),sink)for d in days})[-1])[-1];_seq_attr,_tw_by=lambda o,a:v if _Aj(v:=_GA(o,a,None),(list,tuple))else(),lambda inp:{str(r[_y]).upper():r for r in _seq_attr(inp,_cm)if _Aj(r,dict)and r.get(_y)};NAME,TAX=_cO,.21;_rows=lambda series,key:sorted({d.isoformat():float(v)for r in(series or{}).get(key)or[]if _Aj(r,dict)and _Aj(v:=(r.get(_aC)or{}).get(_aQ)if _Aj(r.get(_aC),dict)else None,(int,float))and not _Aj(v,bool)and math.isfinite(v)and(d:=cp.parse_iso_day(a:=r.get(_B))or cp.try_do(lambda a=a:date.fromisoformat(str(a)),None,(TypeError,ValueError)))is not None}.items());currency,quarters=lambda series:next((r[_n].upper()for a in(series or{}).values()for r in a or[]if _Aj(r,dict)and _Aj(r.get(_n),str)and len(r[_n])==3),None),lambda series:[{_W:e,_aG:v}for e,v in _rows(series,_A)if v>0];_ttm=lambda series,key:(lambda rev,rows:(lambda ends:(sum(rows[e]for e in ends),ends[-1])if len(ends)==4 and all(e in rows for e in ends)and all(75<=(date.fromisoformat(y)-date.fromisoformat(x)).days<=110 for x,y in zip(ends,ends[1:]))else None)([e for e,_ in rev][-4:]))(_rows(series,_A),dict(_rows(series,key)));annual=lambda series,b=True:{_W:a[0][0],_aG:a[0][1]}if len(a:=[(e,v)for e,v in _rows(series,_I)if v>0])==1 and not b else{_W:a[-1][0],_aG:a[-1][1],'prior':a[-2][1]}if len(a)>=2 and 330<=(date.fromisoformat(a[-1][0])-date.fromisoformat(a[-2][0])).days<=400 else None;_i=lambda series,key:(a[-1][1],a[-1][0])if(a:=_rows(series,key))else None
def _net_debt(series):
 for a,e in((Z_[183],_ttm),(Z_[360],_i)):
  at=lambda b,day:dict(_rows(series,a+b)).get(day)
  if b:=e(series,a+"EBITDA"):
   day=b[1];d=at(Z_[107],day);c=at(Z_[137],day)
   if c is None:c=at(Z_[136],day)
   if d is not None and c is not None:return d-c,b[0],day
 return None
def metrics(series,today):
 if not series:return{k:Z_[121]for k in(_ag,"nim","gm","roic","fcf","fm","nde")}|{"pc":Z_[319]}
 j=Z_[248];b=lambda v,end:[v,end,end];o={"pc":Z_[319]};n=lambda x,y:b(round(x[0]/y[0]*100,1),x[1])if y and x and y[0]>0 else j;f,q=_ttm(series,_A),_rows(series,_A);o[_ag]=b(round((q[-1][1]/q[-5][1]-1)*100,1),q[-1][0])if len(q)>=5 and q[-5][1]>0 and 330<=_DO(q[-1][0])-_DO(q[-5][0])<=400 else j
 if o[_ag]==j and(a:=annual(series)):o[_ag],o["yb"]=b(round((a[_aG]/a["prior"]-1)*100,1),a[_W]),b(1,a[_W])
 if o[_ag]==j and _rows(series,_I):o[_ag]=Z_[130]
 r=f is not None;i=lambda k:_ttm(series,_T+k)if r else _i(series,_aO+k)
 if not r and(f:=_i(series,_I)):o["tb"]=b(1,f[1])
 h,l,sb=i(_c7),i(_bU),i(_dr)
 if h and sb and sb[1]==h[1]:h=(h[0]-abs(sb[0]),h[1])
 o["nim"],o["gm"],o["fcf"],o["fm"]=n(i(_ce),f),n(i(_aS),f),b(round(h[0]),h[1])if h else j,n(h,f);d=_net_debt(series);o["nde"]=j if d is None else b(round(d[0]/d[1],2),d[2])if d[1]>0 else Z_[144];p=l[1]if l else None;d,c,e=(g if(g:=dict(_rows(series,q)).get(p))is not None else a[0]if(a:=_i(series,k))and a[1]==p else None for q,k in((Z_[15],_cY),(Z_[21],_cw),(_bJ,_a9)));m=None if None in(d,c,e)else d+e-c;o["roic"]=b(round(l[0]*(1-TAX)/m*100,1),l[1])if l and m is not None and m>0 else j;return o
nsf=sys.modules[__name__];import json;ROOT=Path(__file__).resolve().parents[1];MAPPING,LAYERS=ROOT/_G/Z_[49],ROOT/_G/_cx;TEXT_LIMIT,FRESH_QUARTER_DAYS=400000,400;SCORE_RULES=Z_[17],Z_[12],Z_[155],Z_[18],Z_[118];RD_TAGS=[(_aE,Z_[465]),(_aE,Z_[466])];T11_ttm,load_mapping=cp.ttm_sum,lambda path=MAPPING:json.loads(path.read_text(_al));candidate_layers=lambda sic,c:[a for a,b in c[_aI].items()if sic and str(sic)in b["sic"]];item1_text=lambda e:(c:=re.sub("\\s+"," ",re.sub(Z_[269]," ",e.decode(errors=Z_[635]))).lower(),(b:=a[1]if len(a)>1 else a[0],d:=c.find(Z_[632],b+20),c[b:d if d>0 else b+TEXT_LIMIT][:TEXT_LIMIT])[-1]if(a:=[m.start()for m in re.finditer(Z_[550],c)])else c[:TEXT_LIMIT])[-1];keyword_hits=lambda text,a:[w for w in a if re.search(Z_[231]+re.escape(w)+Z_[265],text)]
def _known_rows(rows,asof):b=[r for r in rows if str(r.get("filed","9999"))<=asof];a=lambda r:"14A"in str(r.get("form"));c={(r.get("start"),r.get("end"))for r in b if not a(r)};return[r for r in b if not a(r)or(r.get("start"),r.get("end"))not in c]
def pit_facts_for(facts,asof,tags):
 e={}
 for a,f in tags:
  c=(((facts.get("facts")or{}).get(a)or{}).get(f)or{}).get("units")or{}
  if d:={u:b for u,g in c.items()if(b:=_known_rows(g,asof))}:e.setdefault(a,{})[f]={"units":d}
 return{"cik":facts.get("cik"),"facts":e}
def facts_metrics_bundle(facts,cik,today):
 if not facts or not facts.get(_L):return None,{}
 k=today.isoformat();h=pit_facts_for(facts,k,tuple(FACT_TAXONOMIES)+tuple(RD_TAGS));e,a=top20._quarter_series(h,cp.REVENUE_TAGS);c=False;([(e:=p,a:=o)for p,o in[fpi_annual_revenue(h,cp.REVENUE_TAGS)]],c:=bool(a))if not a else None;return(None,{})if not a else(None,a)if(b:=top20.sec_fundamentals("",cik,h,revenue_series=(e,a)))is None else(g:=b.get(_Y),l:=b[_U17]if b.get(_bx)and _DO(b[_E])-_DO(b[_bx])<=RPO_MAX_STALE_DAYS else None,j:={_an:k,_E:b[_E],_O:b[_O],_aq:b.get(_aq),_l:b[_l],_Y:g,_ba:None if g is None else b[_l]-g,_P:b[_P],_U17:l,_aD:b[_aD],_b3:None,_bd:None,_aB:round(top20.capture_score({**b,_U17:l})[0],4)},[(_:=r,m:=q)for r,q in[top20._quarter_series(h,RD_TAGS)]],(d:=a[max(a)][_aL]if c else n if(n:=T11_ttm(a))is not None else cp.ltm_from_ytd(h,e,a),f:=T11_ttm(m)if m else None),i:=ANNUAL_FRESH_DAYS if c else FRESH_QUARTER_DAYS,({**j,_K:d,_cj:None if not d or f is None else round(f/d,4),_S:b.get(_S),_a2:today.toordinal()-_DO(j[_E])>i,**({_c8:_Ai,Z_[358]:i}if c else{})},a))[-1]
ANNUAL_FRESH_DAYS=550
def fpi_annual_revenue(i,tags):
 a,g=(None,{}),()
 for d,e in tags:
  for b,f in(((i.get(_L)or{}).get(d)or{}).get(e,{}).get(_am)or{}).items():
   c={r[_W]:{**r,_bG:b}for r in cp.scan_unit_quarter_buckets(f,b)[3]if str(r.get(_aq)or"").split("/")[0]in("20-F","40-F")}
   if len(c)>=2 and(h:=(max(c),b!=_D,c[max(c)][_aL]*(2. if e in(Z_[601],Z_[638])else 1.)))>g:a,g=(f"{d}:{e}",c),h
 return a
facts_metrics=lambda facts,cik,today:facts_metrics_bundle(facts,cik,today)[0];gate_ok=lambda gate,metrics:False if metrics is None or(metrics.get(_K)or 0)<gate.get(_bY,0)else True if not(a:=gate.get("any"))else any(_c9 in t and metrics.get(_cj)is not None and metrics[_cj]>=t[_c9]or _cV in t and metrics.get(_S)is not None and metrics[_S]>=t[_cV]or _bY in t and(metrics.get(_K)or 0)>=t[_bY]for t in a);_GENERIC_SICS:list[frozenset[str]]=[];needs_text=lambda sic,metrics,a:str(sic or"").strip()in(_GENERIC_SICS or(_GENERIC_SICS.append(frozenset(((cp.safe_read_json(ROOT/_G/_bN)or{}).get(_bw)or{}).get(_cI)or()))or _GENERIC_SICS))[0]or any(gate_ok(a[_ac][a[_aI][l]["gate"]],metrics)for l in candidate_layers(sic,a));classify=lambda sic,text,metrics,d:{_M:None,_aJ:_AV,_N:"SIC",_aP:0}if not(b:=candidate_layers(sic,d))else{_M:None,_aJ:_AF if metrics is None else _4,_N:Z_[261],_aP:0}if not(a:=[l for l in b if gate_ok(d[_ac][d[_aI][l]["gate"]],metrics)])else({_M:a[0],_aJ:_AM,_N:Z_[268],_aP:0}if len(a)==1 else{_M:None,_aJ:_7,_N:Z_[261],_aP:0})if text is None else(h:=max((len(keyword_hits(text,d[_aI][l][Z_[602]])),-list(d[_aI]).index(l),l)for l in a),c:=h[0]>=d.get(Z_[182],2),{_M:h[2]if c else None,_aJ:_AM if c else _4,_N:Z_[232],_aP:h[0]})[-1];score=lambda metrics:(0.,_d,{})if metrics is None else(b:={a:b for a,b in evaluate(metrics)[_bC].items()if a in SCORE_RULES},a:=[s for s in b.values()if s in("PASS","FAIL")],c:=sum(1 for s in a if s=="PASS")/len(a)if a else 0.,(round(100*(.6*min(max(metrics[_aB],0.),30.)/30+.4*c),2),"FULL"if len(a)==len(SCORE_RULES)else _Ag,b))[-1];score_v5=lambda metrics,*,sic=None,text="",symbol="",lead_confidence=None,freshness=1.,tier1_eligible=True:(a:=sa.precision_score_v5(symbol,sic,text,metrics,lead_confidence=lead_confidence,freshness=freshness,tier1_eligible=tier1_eligible),(a[_U9],_Ad if metrics else _d,a))[-1];build_record=lambda cik,ticker,name,sic,metrics,text,c,day:(lambda b,sc:{"c":cik,"t":ticker,"n":name[:40],"s":sic,"l":b[_M],"st":b[_aJ],"b":b[_N],"h":b[_aP],"sc":sc[0],"sb":sc[1],"q":None if metrics is None else metrics[_E],"y":None if metrics is None or metrics[_l]is None else round(metrics[_l],4),_a2:bool(metrics and metrics[_a2]),"u":day,**({"fk":a}if(a:=lending_hits(text))else{})})(classify(sic,text,metrics,c),score(metrics));ranked=lambda records,layered_only=False:sorted((r for r in records.values()if r["sb"]!=_d and not r[_a2]and(r["l"]is not None or not layered_only)),key=lambda r:(-r["sc"],r["c"]));TOP_N,BUFFER,MIN_DELTA=20,10,3.;REASONS={_Af:(Z_[288],Z_[198]),_AY:(Z_[467],Z_[468]),_Ae:(Z_[469],Z_[470]),_AZ:(Z_[471],Z_[472]),_Aa:(Z_[473],Z_[474]),_Ab:(Z_[475],Z_[476]),_AU:(Z_[477],Z_[478])};quarter_label=lambda day:f"{(d:=date.fromisoformat(day)).year}Q{(d.month-1)//3+1}"
def sticky_rank(m,s,*,top_n=TOP_N,buffer=BUFFER,min_delta=MIN_DELTA):
 s={i:float(v)for i,v in s.items()if _Aj(v,(int,float))and not _Aj(v,bool)and math.isfinite(v)};g=sorted(s,key=lambda i:(-s[i],i));p={i:n for n,i in enumerate(g,1)};c,d={},set(m);b=[i for i in m if i in p and p[i]<=top_n+buffer];q={i:"UNAVAILABLE"if i not in p else"FELL_OUT_OF_BUFFER"for i in m if i not in b};b=b[:top_n]
 for h in(i for i in g if i not in b):
  if len(b)<top_n:b.append(h);c[h]=_Ae if m else _Af;continue
  f=min(b,key=lambda i:(s[i],i))
  if round(s[h]-s[f],6)<min_delta:break
  b[b.index(f)]=h;c[h]=_AY;q[f]="OUTSCORED"
 l=set(b);a=[i for i in m if i in l]
 for u in(i for i in g if i in l and i not in d):a.insert(next((r for r,y in enumerate(a)if s[u]>s[y]),len(a)),u)
 for o in range(1,len(a)):
  if(r:=next((k for k in range(o)if round(s[a[o]]-s[a[k]],6)>=min_delta),None))is not None:a.insert(r,a.pop(o))
 for n,i in enumerate(a,1):
  if i not in c:e=m.index(i)+1 if i in d else None;c[i]=_Af if e is None else(_AZ if any(j in d and m.index(j)+1<e for j in a[n:])else _Ab)if n<e else _Aa if n>e else _AU
 return{"order":a,Z_[320]:c,"exits":q}
advance=lambda prev,candidates,quarter,*,top_n=TOP_N,min_delta=MIN_DELTA,force=False:{**prev,Z_[254]:False}if prev and prev.get(_aW)==quarter and not force else((e:={c[_U6]:c for c in candidates},a:={r[_U6]:r for r in(prev or{}).get(_a4,[])}),h:=sticky_rank([r[_U6]for r in(prev or{}).get(_a4,[])],{i:c[_U9]for i,c in e.items()},top_n=top_n,min_delta=min_delta),j:=[{_U6:i,_U36:c[_U36],"rank":d,Z_[208]:g,"move":"NEW"if g is None else f"+{g-d}"if d<g else f"-{d-g}"if d>g else"=",_U9:c[_U9],"base":c.get("base"),"adj":c.get("adj"),_M:c.get(_M),"y":c.get("y"),Z_[295]:None if not b else round(c[_U9]-b[_U9],2),_bz:f,Z_[388]:REASONS[f][0],Z_[389]:REASONS[f][1]}for d,i in enumerate(h["order"],1)for c,b,f in((e[i],a.get(i),h[Z_[320]][i]),)for g in(b["rank"]if b else None,)],g:=[{_U6:i,_U36:(a.get(i)or{}).get(_U36),"why":b,Z_[208]:(a.get(i)or{}).get("rank")}for i,b in sorted(h["exits"].items())],{Z_[627]:1,_aW:quarter,Z_[254]:True,"top_n":top_n,Z_[379]:min_delta,_a4:j,"exits":g})[-1];advance_from_records=lambda records,prev,macro,now:(b:=ranked(records,layered_only=True),a:=[quarter_label(r["q"])for r in b if r["q"]],c:=max(max(set(a),key=lambda q:(a.count(q),q))if a else quarter_label(now.date().isoformat()),((prev or{}).get(_aM)or{}).get(_aW)or""),d:=[{_U6:str(r[_dh]),_U36:r.get(Z_[633])or str(r[_dh]),_U9:float(r[_bt]),_M:None,"y":None}for r in(macro or{}).get(_aM,[])if _Aj(r.get(_bt),(int,float))],f:=prev or{},{_aM:advance(f.get(_aM),d,c,top_n=10)if d else f.get(_aM)})[-1];POLICY,TERMINAL_FORMS=ROOT/_G/Z_[39],{"25":Z_[321],"25-NSE":Z_[321],"15-12B":_AW,"15-12G":_AW,"15-15D":_AW};KILLER_ITEMS,KILLER_WINDOW_DAYS={"3.01":Z_[142],"4.02":Z_[50],"1.03":Z_[354],"2.04":Z_[158]},365;_AMOUNT,_ATM=re.compile(Z_[479],re.I),re.compile(Z_[480],re.I);TOXIC_TERMS={Z_[127]:re.compile(Z_[481],re.I),Z_[140]:re.compile(Z_[482],re.I),Z_[38]:re.compile(Z_[483],re.I),Z_[193]:re.compile(Z_[484],re.I)};load_thresholds=lambda path=POLICY:json.loads(path.read_text(_al))[Z_[355]];parse_offering_text=lambda text,d:(b:=re.sub("\\s+"," ",re.sub(Z_[269]," ",text)),c:=_ATM.search(b),a:=[float(m.group(1).replace(",",""))*{Z_[636]:1e6,Z_[637]:1e9}.get((m.group(2)or"").lower(),1.)for m in _AMOUNT.finditer(b[max(0,c.start()-600):c.end()+1200])]if c else[],{_aq:d,"atm":bool(c),_b7:max(a)if a else None,_dd:sorted(n for n,a in TOXIC_TERMS.items()if a.search(b))})[-1];dilution_flags=lambda e,market_cap_usd,shares_yoy,f=None:((c:=f or load_thresholds(),d:=max((x[_b7]for x in e if x.get("atm")and x.get(_b7)),default=None)),(a:=d/market_cap_usd*100 if d and market_cap_usd else None,b:=[]),b.append(Z_[380])if a is not None and a>=c[Z_[538]]else b.append(Z_[294])if a is not None and a>=c[Z_[551]]else b.append(_AN)if any(x.get("atm")for x in e)and a is None else None,b.append(Z_[266])if shares_yoy is not None and shares_yoy*100>=c[Z_[539]]else None,b.append(Z_[203])if any(x.get(_dd)for x in e)else None,{_V:b,Z_[180]:d,Z_[503]:None if a is None else round(a,2)})[-1]
def _ay(b):a=str(b)[3:].strip();return a[:-2].strip()if a.endswith("/A")else a
def nt_key(a,period,filed):return _ay(a),str(period or"")or str(filed)[:7]
def nt_cured_on(rows,c,filed,b=None):a=_ay(c);b=b if b and b<filed else"";return min((r[1]for r in rows if r[0]==a and r[1]>=filed and(not b or len(r)<3 or not r[2]or r[2]>=b)),default=None)
import public_options_provider_gate as core;bs=rules=core;_ai=score_v5,build_serenity_audit,_today,evaluate_global_symbol,run_global_funnel;_ORIG_US_GU_HOOKS=score_v5,build_serenity_audit,facts_metrics_bundle,fpi_overlay
