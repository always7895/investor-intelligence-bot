#!/usr/bin/env python3
from __future__ import annotations;import sys as _sys_p,pathlib as _pl_p;_sd_p=str(_pl_p.Path(__file__).resolve().parent);_sd_p in _sys_p.path or _sys_p.path.insert(0,_sd_p);import marshal,math,re,statistics,sys,unicodedata;from datetime import date,timedelta;from pathlib import Path;from typing import Any,Iterable,Sequence;import bottleneck_top20_v3 as top20;import core_primitives as cp;from typing import Callable;from collections import Counter;from typing import Mapping;from statistics import NormalDist;import bisect;import copy;from itertools import groupby;import hashlib;import itertools;import operator;import os;from urllib.parse import quote;import revenue_consensus_quarterly as sc;import sqlite3;import threading;import time;from datetime import timezone;import urllib.parse,urllib.request;ROOT=Path(__file__).resolve().parents[1];CIK_FILE=re.compile(r"CIK\d{10}\.json");DEFAULT_REL,WAL_BATCH_SIZE,WAL_CHECKPOINT_BYTES=Path("data")/"cache"/"global_pit.sqlite",5_000,64*1024*1024;SCHEMA="CREATE TABLE IF NOT EXISTS prices_daily(symbol TEXT NOT NULL, trade_date TEXT NOT NULL, open REAL, high REAL, low REAL, close REAL, adj_close REAL, volume REAL, ccy TEXT, PRIMARY KEY(symbol, trade_date)) WITHOUT ROWID;CREATE INDEX IF NOT EXISTS ix_prices_day ON prices_daily(trade_date);CREATE TABLE IF NOT EXISTS fundamentals_pit(symbol TEXT NOT NULL, metric TEXT NOT NULL, period_end TEXT NOT NULL, filed_date TEXT NOT NULL, observed_at_utc TEXT NOT NULL DEFAULT '', value REAL NOT NULL, ccy TEXT, tier INTEGER, source_id TEXT NOT NULL, PRIMARY KEY(symbol, metric, period_end, filed_date, observed_at_utc, source_id)) WITHOUT ROWID;CREATE INDEX IF NOT EXISTS ix_fund_filed ON fundamentals_pit(filed_date);DROP INDEX IF EXISTS ix_fund_lookup;CREATE INDEX IF NOT EXISTS ix_fund_pit_scan ON fundamentals_pit(metric, filed_date, tier);CREATE TABLE IF NOT EXISTS filings_cursor(symbol TEXT NOT NULL, source_id TEXT NOT NULL, last_filed_date TEXT, last_checked_utc TEXT, etag TEXT, PRIMARY KEY(symbol, source_id)) WITHOUT ROWID;CREATE TABLE IF NOT EXISTS fx_daily(ccy TEXT NOT NULL, rate_date TEXT NOT NULL, usd_per_unit REAL NOT NULL, source_id TEXT NOT NULL, PRIMARY KEY(ccy, rate_date)) WITHOUT ROWID;CREATE TABLE IF NOT EXISTS symbol_terminal(symbol TEXT NOT NULL PRIMARY KEY, terminal_status TEXT NOT NULL, terminal_date TEXT NOT NULL, observed_at_utc TEXT NOT NULL, source_id TEXT NOT NULL) WITHOUT ROWID;CREATE TRIGGER IF NOT EXISTS tr_terminal_no_update BEFORE UPDATE ON symbol_terminal BEGIN SELECT RAISE(ABORT, 'TERMINAL_STATUS_IMMUTABLE'); END;CREATE TRIGGER IF NOT EXISTS tr_terminal_no_delete BEFORE DELETE ON symbol_terminal BEGIN SELECT RAISE(ABORT, 'TERMINAL_STATUS_IMMUTABLE'); END;";JURISDICTIONS:dict[str,tuple[str,int]]={"US":("sec-edgar",1),"TW":("tw-mops",30),"JP":("jp-edinet",1),"KR":("kr-opendart",1),"HK":("hkex-news",7),"OTHER":("issuer-quarterly",91)};_SUFFIX_JUR,QUARTER_FILING_DUE_DAYS,NONSEC_LAG_DAYS={".TW":"TW",".TWO":"TW",".T":"JP",".KS":"KR",".KQ":"KR",".HK":"HK"},100,{"quarterly":60,"annual":90};jurisdiction_of=lambda symbol:"US"if "."not in(up:=str(symbol or "").strip().upper())else _SUFFIX_JUR.get("."+up.rsplit(".",1)[1],"OTHER");_z=lambda r:{"symbol":r[0],"terminal_status":r[1],"terminal_date":r[2],"observed_at_utc":r[3],"source_id":r[4]};_asof_cutoffs=lambda asof:(str(asof)[:10],str(asof)if "T"in str(asof)else f"{str(asof)[:10]}T23:59:59Z");
_o={"GBp":"GBP","GBX":"GBP","GBx":"GBP","ZAc":"ZAR","ZAC":"ZAR","ILA":"ILS"}
def _norm_ccy(raw):
 s=str(raw or "").strip()
 if not s:
  return None
 if s in _o:
  return _o[s],0.01
 return("CNY"if s.upper()=="CNH"else s.upper()),1.0
def fx_usd(raw_ccy,fx_rates):
 a=_norm_ccy(raw_ccy)
 if a is None:
  return None
 if a[0]=="USD":
  return 1.0
 b=cp.pos_float((fx_rates or{}).get(a[0]));return b*a[1]if b is not None else None
def connect(path=":memory:",*,readonly=False):
 if(((a:=sqlite3.connect(":memory:"))if(str(path)==":memory:")else((p:=Path(path)),[cp.assert_no_reparse(s,err="GLOBAL_PIT_UNSAFE_PATH")for s in(p,p.with_name(p.name+"-wal"),p.with_name(p.name+"-shm"))],(a:=(sqlite3.connect("file://"+(""if(b:=p.resolve().as_posix()).startswith("/")else "/")+quote(b,safe="/:")+"?mode=ro",uri=True)if readonly else(p.parent.mkdir(parents=True,exist_ok=True),c:=sqlite3.connect(str(p)),c.execute("PRAGMA journal_mode=WAL"),c.execute("PRAGMA synchronous=NORMAL"))[1])))),a.execute("PRAGMA busy_timeout=5000"),(not readonly))[-1]:
  if(e:={r[1]for r in a.execute("PRAGMA table_info(fundamentals_pit)")})and "observed_at_utc"not in e:
   with a:a.execute("ALTER TABLE fundamentals_pit RENAME TO _fundamentals_pit_old");a.executescript(SCHEMA);a.execute("INSERT INTO fundamentals_pit SELECT symbol, metric, period_end, filed_date, '', value, ccy, tier, source_id FROM _fundamentals_pit_old");a.execute("DROP TABLE _fundamentals_pit_old")
  else:a.executescript(SCHEMA)
  d={r[1]for r in a.execute("PRAGMA table_info(prices_daily)")};[a.execute(f"ALTER TABLE prices_daily ADD COLUMN {f} REAL")for f in("open","high","low")if f not in d]
 return a
def _a(conn,max_wal_bytes=WAL_CHECKPOINT_BYTES):
 try:
  if((a:=next((r[2]for r in conn.execute("PRAGMA database_list").fetchall()if r[1]=="main"and r[2]),"")),(a and(b:=Path(a+"-wal")).is_file()and b.stat().st_size>max_wal_bytes and not conn.in_transaction))[-1]:conn.execute("PRAGMA wal_checkpoint(TRUNCATE)");return True
 except(sqlite3.Error,OSError):pass
 return False
def close_safely(conn):
 if conn is None:return
 try:(conn.execute("PRAGMA wal_checkpoint(PASSIVE)")if not conn.in_transaction else None)
 except sqlite3.Error:pass
 finally:conn.close()
def upsert_fx_daily(conn,rows):
 a=[(c,rd,b,str(r.get("source_id")or r.get("source")or "unknown"))for r in rows if(c:=str(r.get("ccy")or r.get("currency")or "").strip().upper())and cp.canonical_day(rd:=r.get("rate_date")or r.get("date")or r.get("as_of"))and(b:=cp.pos_float(r.get("usd_per_unit")if "usd_per_unit"in r else r.get("rate")))is not None]
 with conn:conn.executemany("INSERT OR REPLACE INTO fx_daily VALUES (?,?,?,?)",a)
 return len(a)
spot_fx_usd=lambda conn,ccy,asof_iso,fallback=None:((None,"NO_FX_RATE")if((norm:=_norm_ccy(ccy))is None)else((1.0,"FX_SPOT_USD")if((code:=norm[0])=="USD")else((val*norm[1],"FX_SPOT_DAILY")if(conn is not None and cp.canonical_day(day:=str(asof_iso or "")[:10])and(row:=conn.execute("SELECT usd_per_unit FROM fx_daily WHERE ccy=? AND rate_date<=? ORDER BY rate_date DESC LIMIT 1",(code,day)).fetchone())and(val:=cp.pos_float(row[0]))is not None)else((fb,"FX_SPOT_FALLBACK")if(fb:=fx_usd(ccy,fallback))is not None else(None,"NO_FX_RATE")))))
def flow_avg_fx_usd(conn,ccy,start_iso,end_iso,asof_iso,fallback=None):
 if(e:=_norm_ccy(ccy))is None:return None,"NO_FX_RATE"
 (b,c),lo,hi=e,str(start_iso or "")[:10],min(str(end_iso or "")[:10],str(asof_iso or "")[:10])
 if b=="USD":return 1.0,"FX_PERIOD_AVERAGE"
 if conn is not None and cp.canonical_day(lo)and cp.canonical_day(hi)and lo<=hi and(d:=conn.execute("SELECT AVG(usd_per_unit), COUNT(*) FROM fx_daily WHERE ccy=? AND rate_date>=? AND rate_date<=?",(b,lo,hi)).fetchone())and d[1]and(f:=cp.pos_float(d[0]))is not None:
  return f*c,"FX_PERIOD_AVERAGE"
 a,_=spot_fx_usd(conn,ccy,asof_iso,fallback);return(a,"FX_SPOT_FALLBACK")if a is not None else(None,"NO_FX_RATE")
terminals_asof=lambda conn,asof,symbols=None:(lambda keep:{r[0]:_z(r)for r in conn.execute("SELECT symbol, terminal_status, terminal_date, observed_at_utc, source_id FROM symbol_terminal WHERE terminal_date<=? ORDER BY symbol",(str(asof)[:10],)).fetchall()if keep is None or r[0]in keep})(None if symbols is None else{str(s).upper()for s in symbols})
def upsert_prices(conn,rows):
 for i in((a:=[(str(r["symbol"]).upper(),r["trade_date"],o,h,lo,c,d,b,r.get("ccy"))for r in rows if cp.canonical_day(r.get("trade_date"))and(c:=cp.pos_float(r.get("close")))is not None and((o:=cp.finite_float(r.get("open")))is None or o>0)and((h:=cp.finite_float(r.get("high")))is None or h>0)and((lo:=cp.finite_float(r.get("low")))is None or lo>0)and((d:=cp.finite_float(r.get("adj_close")))is None or d>0)and((b:=cp.finite_float(r.get("volume")))is None or b>=0)and(lo is None or h is None or lo<=h)]),range(0,len(a),WAL_BATCH_SIZE))[-1]:
  with conn:conn.executemany("INSERT OR REPLACE INTO prices_daily VALUES (?,?,?,?,?,?,?,?,?)",a[i:i+WAL_BATCH_SIZE])
 _a(conn);return len(a)
_bi=lambda t:(cp.req(t is None or(isinstance(t,int)and not isinstance(t,bool)and t in(1,2,3)),f"INVALID_TIER:{t!r}"),t)[-1]
def upsert_fundamentals(conn,rows,cursors=()):
 for k,(g,j)in(((b:=[]),(a:=[])),[(((l:=_bi(r.get("tier"))),(d:=str(r.get("metric")or r.get("concept")or "").strip()),(h:=str(r.get("observed_at_utc")or "").strip())),(c:=(r.get("filed_date")or(h[:10]if cp.canonical_day(h[:10])else None))),((b if h else a).append((str(r["symbol"]).upper(),d,r["period_end"],c,h,float(r["value"]),r.get("ccy"),l,str(r.get("source_id")or "unknown")))if(d and cp.canonical_day(r.get("period_end"))and cp.canonical_day(c)and c>=r["period_end"]and cp.finite_float(r.get("value"))is not None)else None),None)[-1]for r in rows],(e:=([(g,f[i:i+WAL_BATCH_SIZE])for g,f in(("INSERT OR IGNORE INTO fundamentals_pit VALUES (?,?,?,?,?,?,?,?,?)",b),("INSERT OR REPLACE INTO fundamentals_pit VALUES (?,?,?,?,?,?,?,?,?)",a))for i in range(0,len(f),WAL_BATCH_SIZE)]or[("",[])])),enumerate(e))[-1]:
  with conn:(conn.executemany(g,j)if g else None);(conn.executemany("INSERT OR REPLACE INTO filings_cursor VALUES (?,?,?,?,?)",list(cursors))if cursors and k==len(e)-1 else None)
 _a(conn);return len(b)+len(a)
prices_asof=lambda conn,symbol,asof,limit=60:conn.execute("SELECT trade_date, close, adj_close, volume, ccy FROM prices_daily WHERE symbol=? AND trade_date<=? ORDER BY trade_date DESC LIMIT ?",(str(symbol).upper(),asof,int(limit))).fetchall()[::-1]
def pit_rows(conn,asof,symbols=None):
 a=_asof_cutoffs(asof)
 if symbols is None:
  c=conn.execute("SELECT f.symbol, f.metric, f.period_end, f.value, f.ccy, f.tier FROM fundamentals_pit f WHERE f.filed_date <= ? AND f.period_end <= ? AND f.observed_at_utc <= ? ORDER BY f.symbol, f.metric, f.period_end, COALESCE(f.tier, 99), f.filed_date DESC, f.observed_at_utc DESC, f.source_id",(a[0],a[0],a[1]))
 else:
  b=sorted({str(s).upper()for s in symbols if str(s or "").strip()})
  if not b:return[]
  c=conn.execute("SELECT f.symbol, f.metric, f.period_end, f.value, f.ccy, f.tier FROM fundamentals_pit f WHERE f.symbol IN (SELECT value FROM json_each(?)) AND +f.filed_date <= ? AND f.period_end <= ? AND f.observed_at_utc <= ? ORDER BY f.symbol, f.metric, f.period_end, COALESCE(f.tier, 99), f.filed_date DESC, f.observed_at_utc DESC, f.source_id",(json.dumps(b),a[0],a[0],a[1]))
 return[next(g)for _,g in groupby(c,key=lambda r:r[:3])]
pit_series=lambda conn,asof,symbols=None:((out:={}),[out.setdefault(sym,{}).setdefault(metric,[]).append({"asOfDate":end,"currencyCode":ccy,"reportedValue":{"raw":float(val)}})for sym,metric,end,val,ccy,_ in pit_rows(conn,asof,symbols)],out)[-1]
def radar_dv_floor(cfg):
 a,rc=float((cfg.get("gates")or{}).get("min_median_dollar_volume_usd",5e6)),cfg.get("discovery_radar")or{};return min(a,float(rc.get("min_adv_usd",a)))if rc.get("enabled")else a
def _last_bars(conn,asof,lo,n,symbols=None):
 """Latest n bars per symbol inside [lo, asof] via WITHOUT ROWID PK skip-scan, oldest first."""
 if n<=0 or(symbols is not None and not(b:=sorted({str(s).upper()for s in symbols if str(s or "").strip()}))):return{}
 cte,p=("WITH RECURSIVE sk(s) AS (SELECT MIN(symbol) FROM prices_daily UNION ALL SELECT (SELECT MIN(symbol) FROM prices_daily WHERE symbol > sk.s) FROM sk WHERE sk.s IS NOT NULL)",())if symbols is None else("WITH sk(s) AS (SELECT value FROM json_each(?))",(json.dumps(b),));d={}
 for r in conn.execute(f"{cte} SELECT p.symbol, p.trade_date, p.close, p.adj_close, p.volume, p.ccy FROM sk JOIN prices_daily p ON p.symbol = sk.s AND p.trade_date <= ? AND p.trade_date >= COALESCE((SELECT p2.trade_date FROM prices_daily p2 WHERE p2.symbol = sk.s AND p2.trade_date <= ? AND p2.trade_date >= ? ORDER BY p2.trade_date DESC LIMIT 1 OFFSET ?), ?) WHERE sk.s IS NOT NULL ORDER BY p.symbol, p.trade_date",(*p,asof,asof,lo,n-1,lo)):d.setdefault(r[0],[]).append(r)
 return d
def liquidity_screen(conn,asof,cfg,fx_rates,out=None,symbols=None):
 t=cfg.get("gates")or{};c,o,p,i=int(t.get("liquidity_window",20)),float(t.get("min_price_usd",1.0)),radar_dv_floor(cfg),date.fromisoformat(asof);l,j=(i-timedelta(days=c*3+10)).isoformat(),(i-timedelta(days=10)).isoformat();d=_last_bars(conn,asof,l,c,symbols)
 if out is not None:out.update(d)
 k,g,b=set(terminals_asof(conn,asof)),{},{};a={"NO_PRICE_DATA":0,"NO_FX_RATE":0,"STALE_PRICE":0,"PRICE_BELOW_MIN":0,"ILLIQUID":0}
 for u in sorted(d):
  if u in k:a["DELISTED"]=a.get("DELISTED",0)+1;continue
  e=d[u]
  if len(e)<c:a["NO_PRICE_DATA"]+=1;continue
  n=e[-1][5];fx=b[n]if n in b else b.setdefault(n,spot_fx_usd(conn,n,asof,fallback=fx_rates)[0])
  if fx is None:a["NO_FX_RATE"]+=1;continue
  q=e[-1][1]
  if q<j:a["STALE_PRICE"]+=1;continue
  f=float(e[-1][2])*fx;h=statistics.median(float(r[3]if r[3]is not None else r[2])*float(r[4]or 0.0)for r in e)*fx
  if f<o:a["PRICE_BELOW_MIN"]+=1
  elif h<p:a["ILLIQUID"]+=1
  else:g[u]={"px_usd":round(f,4),"dv_usd":round(h,2),"last":q,"ccy":n}
 return g,a
_x=lambda asof,checked:checked is None or checked<(asof.replace(day=10)if asof.day>=10 else(asof.replace(day=1)-timedelta(days=1)).replace(day=10))
def build_refresh_queue(conn,asof,symbols=(),*,limit=None):
 h,g=date.fromisoformat(asof),set(terminals_asof(conn,asof));d={(r[0],r[1]):r for r in conn.execute("SELECT symbol, source_id, last_filed_date, last_checked_utc FROM filings_cursor ORDER BY symbol, source_id")};j=[]
 for i in sorted({str(s).upper()for s in symbols}|{k[0]for k in d}):
  if i in g:continue
  n=jurisdiction_of(i);f,e=JURISDICTIONS[n];l=d.get((i,f));a=(dt.date()if(dt:=cp.parse_utc_iso(l[3]))else None)if l else None;c=cp.parse_iso_day(l[2])if l else None
  if a is not None and a>h:a=None
  if c is not None and c>h:c=None
  if a is None:b,reason = 100.0+1.0/e,"NEVER_CHECKED"
  else:
   b,reason = (h-a).days/e,"STALE_CADENCE"
   if n=="TW"and _x(h,a):b,reason = max(b,1.0)+0.5,"TW_MONTHLY_DUE"
   if c is None or(h-c).days>QUARTER_FILING_DUE_DAYS:b,reason = b+2.0,"QUARTERLY_FILING_DUE"
   if b<1.0:continue
  j.append({"symbol":i,"source_id":f,"jurisdiction":n,"reason":reason,"priority":round(b,4)})
 j.sort(key=lambda r:(-r["priority"],r["symbol"]));return j[:limit]if limit else j
_feature=lambda series:((valid:=[r for r in series.get("quarterlyTotalRevenue",[])if r["reportedValue"]["raw"]>0]),(ccy:=(valid[-1].get("currencyCode")if valid else None)),(rev:=[(r["asOfDate"],r["reportedValue"]["raw"])for r in valid if r.get("currencyCode")==ccy]),({"revenue_yoy":None,"currency":ccy,"reason":"INSUFFICIENT_QUARTER_HISTORY"}if(len(rev)<5)else((ago:=(lambda i:hits[-1]if(hits:=[v for d,v in rev[:i]if 330<=(cp._day_ord(rev[i][0])-cp._day_ord(d))<=400])else None)),((yoy:=cp.yoy_ratio(rev[-1][1],ago(len(rev)-1))),(prev:=cp.yoy_ratio(rev[-2][1],ago(len(rev)-2)))),(gp:={r["asOfDate"]:r["reportedValue"]["raw"]for r in series.get("quarterlyGrossProfit",[])if r.get("currencyCode")==ccy}),{"quarter_end":rev[-1][0],"revenue_yoy":yoy,"revenue_yoy_prev":prev,"revenue_ttm":sum(v for _,v in rev[-4:]),"gross_margin":cp.gross_margin_from(rev[-1][1],gp.get(rev[-1][0])),"currency":ccy or None,"reason":None if yoy is not None else "NO_YEAR_AGO_QUARTER"})[-1]))[-1];run_global_funnel=lambda conn,asof,cfg,fx_rates=None,*,queue_limit=None:(lambda passed,rejected:(lambda queue,series:(lambda features:{"slices":sl,"asof":asof,"stage0":{"scanned":len(passed)+sum(rejected.values()),"passed":len(passed),"rejected":rejected},"refresh_queue":queue,"features":features,"ranked":sorted(features,key=lambda s:(features[s]["revenue_yoy"]is None,-(features[s]["revenue_yoy"]or 0.0),-features[s]["dv_usd"],s)),"series":series,"terminals":terminals_asof(conn,asof)})({s:{**_feature(series.get(s,{})),**passed[s]}for s in passed}))(build_refresh_queue(conn,asof,passed,limit=queue_limit),pit_series(conn,asof,passed)))(*liquidity_screen(conn,asof,cfg,fx_rates,(sl:={})));open_runtime_store=lambda root:(None if(not(path:=Path(root)/DEFAULT_REL).is_file())else cp.try_call((lambda:connect(path,readonly=True)),None,((sqlite3.Error,ValueError,OSError))))
CONFIG=ROOT/"config"/"serenity-rules-r4-v1.json";RPO_MAX_STALE_DAYS,OPS=200,{">=":operator.ge,"<=":operator.le,">":operator.gt};FACT_TAXONOMIES={*cp.REVENUE_TAGS,("us-gaap","GrossProfit"),("ifrs-full","GrossProfit"),("us-gaap","CostOfRevenue"),("us-gaap","CostOfGoodsAndServicesSold"),("ifrs-full","CostOfSales"),("us-gaap","RevenueRemainingPerformanceObligation"),("dei","EntityCommonStockSharesOutstanding"),("us-gaap","WeightedAverageNumberOfDilutedSharesOutstanding")};load_config,config_sha256=(lambda path=CONFIG:json.loads(path.read_text(encoding="utf-8"))),(lambda path=CONFIG:hashlib.sha256(path.read_bytes()).hexdigest());ANNUAL_QUARTERLY,FPI_FORMS=frozenset(("10-K","10-K405","10-KT","10-Q","20-F","40-F")),frozenset(("20-F","40-F"));US_EXCHANGES,SPAC_SIC,FUND_SIC,TRUST_SIC=frozenset(("nasdaq","nyse","nyse american","nyse arca","cboe","bats")),frozenset(("6770",)),frozenset(("6722","6726","6221")),frozenset(("6792",))
SPAC_NAME,FUND_NAME,TRUST_NAME,DERIVATIVE_SUFFIX=re.compile(r"\b(acquisition|merger)\s+(corp(oration)?|co|company|ltd|limited|inc|holdings|partners|[ivx]{1,4}|\d)\b|\bcapital\s+acquisition\b|\bspac\b|\bblank[ \-]check\b",re.I),re.compile(r"\b(etf|etn|fund)\b",re.I),re.compile(r"\b(royalty|grantor|liquidating|bitcoin|ether(eum)?|gold|silver)\s+trust\b",re.I),re.compile(r"[-.](P[A-Z]?|WS[A-Z]?|W[A-Z]?|U|R|RT)$");WINDOW_DAYS,_DAY=1096,re.compile(r"\d{4}-\d{2}-\d{2}");LEGACY_BUCKETS=("SPAC_SHELL","FUND","TRUST","NO_LISTING_IN_WINDOW","OUTSIDE_WINDOW");BUCKETS=("NOT_US_LISTED","OTC_EXCLUDED","NO_COMMON_LINE","SPAC_SHELL","FUND","TRUST","NO_COMPANYFACTS","NOT_YET_FILED_AT_ASOF");base_form=lambda form:form[:-2]if form.endswith("/A")else form
def usable_day(filed):
 a=filed+timedelta(days=1)
 while a.weekday()>=5:a+=timedelta(days=1)
 return a
def parse_exchange_lines(raw):
 g=json.loads(raw.decode("utf-8"));b,e=g.get("fields"),g.get("data");cp.req(isinstance(b,list)and isinstance(e,list)and{"cik","ticker","name","exchange"}<=set(b),"SEC_EXCHANGE_LIST_SCHEMA_INVALID");ci,ti,ni,ei=(b.index(k)for k in("cik","ticker","name","exchange"));c={}
 for d in e:
  try:f,a=int(d[ci]),str(d[ti]or "").strip().upper()
  except(TypeError,ValueError,IndexError):continue
  if f>0 and a:c[(f,a)]={"cik":f,"ticker":a,"name":str(d[ni]or "").strip(),"exchange":str(d[ei]or "").strip()}
 return[c[k]for k in sorted(c)]
filing_index=lambda facts:sorted({(filed,form)for tags in((facts or{}).get("facts")or{}).values()for tag in tags.values()for rows in(tag.get("units")or{}).values()for r in rows if(form:=base_form(str(r.get("form")or "")))in ANNUAL_QUARTERLY and isinstance(filed:=r.get("filed"),str)and _DAY.fullmatch(filed)});is_derivative,structural_bucket,_filer=(lambda ticker,siblings:bool(DERIVATIVE_SUFFIX.search(ticker))or(len(ticker)==5 and ticker[-1]in "WUR"and ticker[:-1]in set(siblings))),(lambda name,sic:"SPAC_SHELL"if sic in SPAC_SIC or(not sic and SPAC_NAME.search(name))else("FUND"if sic in FUND_SIC or FUND_NAME.search(name)else("TRUST"if sic in TRUST_SIC or TRUST_NAME.search(name)else None))),(lambda usable:(last:=max(f for f,_ in usable))and("FPI"if{form for f,form in usable if f==last}<=FPI_FORMS else "DOMESTIC"))
def legacy_members(asof,legacy,current_tickers,filings,sic,listing=None):
 j,e,h,c=[],Counter(),0,0;l,k,listing=sorted(legacy,key=lambda x:x["cik"]),(asof-timedelta(days=WINDOW_DAYS)).isoformat(),listing or{}
 for i in l:
  d,a=i["cik"],(i.get("ticker")or "").upper();b=structural_bucket(i.get("name")or "",sic.get(d))
  if b is None and d in listing and(listing[d]is None or listing[d]<k):b="NO_LISTING_IN_WINDOW"
  g=[(f,o)for f,o in filings.get(d)or[]if f>=k and usable_day(date.fromisoformat(f))<=asof]
  if b is None and not g:b="OUTSIDE_WINDOW"
  if b:
   e[b]+=1;c+=int(b=="SPAC_SHELL"and sic.get(d)not in SPAC_SIC)
  else:
   n=bool(i.get("own"));h+=int(a in current_tickers and not n);j.append({"cik":d,"name":i.get("name")or "","filer":_filer(g),"lines":[a]if a and(n or a not in current_tickers)else[],"bt":True,**({"own":True}if n else{}),**({"xd":listing[d]}if listing.get(d)else{})})
 return j,{"n_total":len(l),"n_members":len(j),"buckets":{b:e[b]for b in LEGACY_BUCKETS},"no_ticker":sum(not m["lines"]for m in j),"ticker_reused":h,"own_ticker_unlisted":sum(bool(m.get("own"))for m in j),"spac_name_only":c}
def build(asof,lines,filings,sic,legacy=(),listing=None):
 e:dict[int,list[dict[str,Any]]]={}
 for u in lines:e.setdefault(u["cik"],[]).append(u)
 d,a,g,c,i=[],Counter(),0,0,[]
 for p in sorted(e):
  j=sorted(e[p],key=lambda x:x["ticker"]);q=j[0]["name"];o=[x for x in j if x["exchange"].lower()in US_EXCHANGES]
  if not o:
   a["OTC_EXCLUDED"if any(x["exchange"].lower().startswith("otc")for x in j)else "NOT_US_LISTED"]+=1;n=[x["ticker"]for x in j];i.append({"cik":p,"ticker":([t for t in n if not is_derivative(t,n)]or n)[0],"name":q,"own":True});continue
  h=[x["ticker"]for x in o];k=[t for t in h if not is_derivative(t,h)];g+=len(h)-len(k)
  if not k:a["NO_COMMON_LINE"]+=1
  elif b:=structural_bucket(q,sic.get(p)):a[b]+=1;c+=int(b=="SPAC_SHELL"and sic.get(p)not in SPAC_SIC)
  elif(w:=filings.get(p))is None:a["NO_COMPANYFACTS"]+=1
  elif not(r:=[(f,y)for f,y in w if usable_day(date.fromisoformat(f))<=asof]):a["NOT_YET_FILED_AT_ASOF"if w else "NO_COMPANYFACTS"]+=1
  else:d.append({"cik":p,"name":q,"filer":_filer(r),"lines":k})
 l={"asof":asof.isoformat(),"n_total":len(e),"n_eligible":len(d),"buckets":{b:a[b]for b in BUCKETS},"lines_eligible":sum(len(m["lines"])for m in d),"multi_line_ciks":sum(len(m["lines"])>1 for m in d),"derivative_lines_dropped":g,"spac_name_only":c,"survivorship":"CURRENT_LIST_PLUS_FULL_INDEX_PLUS_UNLISTED_AS_BACKTEST_ONLY","sic_basis":"CURRENT_SUBMISSIONS"};bt,l["legacy"]=legacy_members(asof,[x for x in legacy if x["cik"]not in e]+i,{x["ticker"]for x in lines},filings,sic,listing);return{"asof":asof.isoformat(),"members":d+bt,"receipt":l}
pit_facts=lambda facts,asof:((out:={}),[(([out.setdefault(taxonomy,{}).__setitem__(tag,_u0)for _u0 in[{"units":units}]]if((node:=facts.get("facts",{}).get(taxonomy,{}).get(tag))and(units:={u:rows for u,raw in node.get("units",{}).items()if(rows:=[r for r in raw if str(r.get("filed","9999"))<=asof])}))else None),None)[-1]for taxonomy,tag in FACT_TAXONOMIES],{"cik":facts.get("cik"),"facts":out})[-1];features=lambda facts,cik,asof,*,offerings_12m=None,late_notices_12m=None:((top20:=__import__("bottleneck_top20_v3")),(None if((fund:=top20.sec_fundamentals("",cik,pit_facts(facts,asof)))is None)else(((prev:=fund.get("revenue_yoy_prev")),(rpo:=(fund["rpo_yoy"]if fund.get("rpo_end")and(date.fromisoformat(fund["quarter_end"])-date.fromisoformat(fund["rpo_end"])).days<=RPO_MAX_STALE_DAYS else None))),{"asof":asof,"quarter_end":fund["quarter_end"],"filed":fund["filed"],"revenue_yoy":fund["revenue_yoy"],"revenue_yoy_prev":prev,"revenue_acceleration":None if prev is None else fund["revenue_yoy"]-prev,"gross_margin_change":fund["gross_margin_change"],"rpo_yoy":rpo,"shares_yoy":fund["shares_yoy"],"offerings_12m":offerings_12m,"late_notices_12m":late_notices_12m,"capture_score":round(top20.capture_score({**fund,"rpo_yoy":rpo})[0],4)})[-1]))[-1];evaluate,run,output_sha256=(lambda feats,cfg=None:(lambda c:{"rules":{r["id"]:"UNKNOWN"if(v:=None if feats is None else feats.get(r["input"]))is None else("PASS"if OPS[r["op"]](v,r["threshold"])else "FAIL")for r in c["rules"]if r["status"]=="COMPUTABLE_SEC"},"capture_score":None if feats is None else feats["capture_score"],"killers":[]if feats is None or not feats.get("late_notices_12m")else["LATE_FILING_NOTICE"]})(cfg or load_config())),(lambda sec_inputs,cfg=None:(lambda c:[{"cik":row["cik"],"asof":row["asof"],**evaluate(row["features"],c)}for row in sec_inputs])(cfg or load_config())),(lambda result:hashlib.sha256(json.dumps(result,sort_keys=True,separators=(",",":")).encode("utf-8")).hexdigest());VERSION,WINDOW_YEARS,REFRESH_DAYS=2,6,7;SCAN_RULES,RECORD_FILE,CONCEPTS=("R01_REV_GROWTH_20","R02_REV_ACCEL_10PP","R04_RPO_GROWTH_20"),re.compile(r"CIK(\d{10})\.json\.gz"),cp.PIT_CONCEPTS
def compact_facts(facts,today):
 g,n=(today-timedelta(days=int(365.25*WINDOW_YEARS))).isoformat(),{}
 for i,j in sorted(CONCEPTS):
  a={}
  for h,l in((((facts.get("facts")or{}).get(i)or{}).get(j)or{}).get("units")or{}).items():
   by,d={},[]
   for r in l:
    e,b=r.get("end"),r.get("filed")
    if isinstance(e,str)and isinstance(b,str)and b>=e>=g and cp.finite_float(r.get("val"))is not None:
     by.setdefault((r.get("start")or "",e),[]).append({**({"start":r["start"]}if r.get("start")else{}),"end":e,"val":r["val"],"filed":b,"form":r.get("form")or ""})
   for k in sorted(by):
    c=None
    for f in sorted({x["filed"]for x in by[k]}):
     vs={}
     for x in sorted(by[k],key=lambda x:(float(x["val"]),str(x.get("form")or ""))):
      if x["filed"]==f:
       vs.setdefault(float(x["val"]),x)
     if len(vs)>1 or c is None or len(c)>1 or set(vs)!=set(c):
      d+=list(vs.values());c=vs
   if d:
    a[h]=d
  if a:
   n.setdefault(i,{})[j]={"units":a}
 return{"cik":facts.get("cik"),"facts":n}
def record(facts,cik,today,src_mtime_ns=None):
 if(((b:=compact_facts(facts,today)),(f:=(today-timedelta(days=int(365.25*WINDOW_YEARS))).isoformat())),((e:=[list(x)for i,x in enumerate(filing_index(facts))if i==0 or x[0]>=f]),(d:={}),(c:=None)),e)[-1]:
  try:a=evaluate(features(b,cik,today.isoformat()));d,c={k:v for k,v in a["rules"].items()if k in SCAN_RULES},a["capture_score"]
  except(KeyError,TypeError,ValueError,ArithmeticError):pass
 return{"v":VERSION,"cik":cik,"at":today.isoformat(),"m":src_mtime_ns,"i":e,"r":d,"c":c,"facts":b["facts"]}
path=lambda store_dir,cik:store_dir/f"CIK{cik:010d}.json.gz";write,read=(lambda store_dir,rec:(t:=path(store_dir,rec["cik"]),cp.atomic_write_gzip_json(t,rec),t.stat().st_size)[2]),(lambda store_dir,cik,*,min_version=1:rec if isinstance(rec:=cp.safe_read_gzip_json(path(store_dir,cik)),dict)and isinstance(v:=rec.get("v"),int)and not isinstance(v,bool)and min_version<=v<=VERSION else None)
def listing(store_dir):
 try:
  a=Path(store_dir)/".v13_compact_stamp"
  if not a.exists():
   b=a.parent.is_dir()and any(RECORD_FILE.fullmatch(n)for n in os.listdir(a.parent));a.parent.mkdir(parents=True,exist_ok=True);a.touch()
   if not b:
    os.utime(a,(0,0))
  c=a.stat().st_mtime;return{int(m.group(1)):(t if(t:=e.stat().st_mtime)>=c else 0.0)for e in os.scandir(store_dir)if e.is_file()and(m:=RECORD_FILE.fullmatch(e.name))}
 except OSError:return{}
def _db_stat(conn):
 try:
  if conn.in_transaction or not(f:=next((r[2]for r in conn.execute("PRAGMA database_list").fetchall()if r[1]=="main"and r[2]),"")):return None
  return[os.path.realpath(f),*([s.st_mtime_ns,s.st_size]if(s:=cp.try_call(lambda x=x:os.stat(x),None,OSError))and(x==f or s.st_size>0)else None for x in(f,f+"-wal")),conn.execute("PRAGMA data_version").fetchone()[0],conn.total_changes]
 except sqlite3.ProgrammingError:return None
def _au(conn,asof,cfg,fx):
 sl:dict={};b=liquidity_screen(conn,asof,cfg,fx,sl)[0];c={s:a[-1][5]for s,a in sl.items()if a and a[-1][5]};return b,c
_ap=frozenset(("GBp","GBx","ZAc","ILA"))
def _price_fx(pdoc):
 a={str(c):float(v["usd_per_unit"])for c,v in((pdoc.get("fx")or{}).get("rates")or{}).items()if isinstance(v,dict)and cp.pos_float(v.get("usd_per_unit"))is not None}if isinstance(pdoc,dict)else{};return{"USD":1.0,**{c.upper():v for c,v in a.items()if c not in _ap and c.upper()not in a},**a}
_DAY_MEMO:dict[tuple[str,str,bytes],bytes]={}
def _pz(v):
 mb=cp.try_call(lambda:marshal.dumps(v,4),None,(ValueError,TypeError));return cp.zlib.compress(b"M"+mb if mb is not None else json.dumps(v,separators=(",",":")).encode(),1)
def _pu(b):
 a=cp.zlib.decompress(b);return marshal.loads(a[1:])if a[:1]==b"M"else(cp.loads_quiet(a)if len(b)>65536 else json.loads(a))
def _day_pu(k,sig,b):
 mk=(k,sig,hashlib.blake2b(b,digest_size=16).digest())
 if(c:=_DAY_MEMO.get(mk))is not None:return marshal.loads(c)
 a=_pu(b)
 if(mb:=cp.try_call(lambda:marshal.dumps(a,4),None,(ValueError,TypeError)))is not None:
  if len(_DAY_MEMO)>=6:_DAY_MEMO.clear()
  _DAY_MEMO[mk]=mb
 return a
scan_all=lambda store_dir:{f"{cik:010d}":{"v":rec["v"],"i":rec["i"],"r":rec["r"],"c":rec["c"],"at":rec["at"]}for cik in listing(store_dir)if(rec:=read(store_dir,cik))};PEC_DB,_PEC_SQL="pit_eval_cache.sqlite","CREATE TABLE IF NOT EXISTS us_bars_tail(symbol TEXT PRIMARY KEY, mtime_ns INTEGER NOT NULL, fsize INTEGER NOT NULL, last_d INTEGER NOT NULL, n_total INTEGER NOT NULL, tail_json BLOB NOT NULL); CREATE TABLE IF NOT EXISTS us_cik_meta(cik INTEGER PRIMARY KEY, mtime_ns INTEGER NOT NULL, fsize INTEGER NOT NULL, filed_json TEXT NOT NULL); CREATE TABLE IF NOT EXISTS us_pit_eval(cik INTEGER NOT NULL, filed_wm TEXT NOT NULL, engine_sig TEXT NOT NULL, mtime_ns INTEGER NOT NULL, fsize INTEGER NOT NULL, payload BLOB NOT NULL, PRIMARY KEY(cik, filed_wm, engine_sig)); CREATE TABLE IF NOT EXISTS gl_pit_eval(symbol TEXT NOT NULL, pit_sig TEXT NOT NULL, engine_sig TEXT NOT NULL, payload BLOB NOT NULL, PRIMARY KEY(symbol, pit_sig, engine_sig)); CREATE TABLE IF NOT EXISTS run_memo(k TEXT PRIMARY KEY, sig TEXT NOT NULL, payload BLOB NOT NULL)";_PEC_TABLES,_PEC_ERR,_PEC_PRUNE=frozenset(("us_bars_tail","us_cik_meta","us_pit_eval","gl_pit_eval","run_memo")),(sqlite3.Error,cp.zlib.error,EOFError,ValueError,TypeError,KeyError,IndexError,AttributeError),"DELETE FROM {0} WHERE engine_sig NOT IN (SELECT engine_sig FROM {0} GROUP BY engine_sig ORDER BY MAX(rowid) DESC LIMIT 3)";_pec_w=lambda c,fn:cp.try_call(lambda:(cp.within(c,fn),_a(c,16<<20))[0],None,sqlite3.Error);_FSIG_SQL,_PSIG_SQL,_FXSIG_SQL="SELECT symbol, COUNT(*), MAX(filed_date), MAX(observed_at_utc), TOTAL(value), TOTAL(COALESCE(tier, 99)), group_concat(DISTINCT ccy) FROM fundamentals_pit WHERE filed_date <= ? AND period_end <= ? AND observed_at_utc <= ?{} GROUP BY symbol","SELECT symbol, COUNT(*), MAX(trade_date), TOTAL(close), TOTAL(adj_close), TOTAL(volume), TOTAL(julianday(trade_date) * (COALESCE(close, 0) + COALESCE(adj_close, 0) + COALESCE(volume, 0))) FROM prices_daily WHERE trade_date <= ? GROUP BY symbol","SELECT ccy, COUNT(*), MAX(rate_date), TOTAL(usd_per_unit), TOTAL(julianday(rate_date) * usd_per_unit) FROM fx_daily WHERE rate_date <= ? GROUP BY ccy ORDER BY ccy";pec_dir=lambda root,explicit=None:None if os.environ.get("II_FAST_CACHE_DISABLE")=="1"else Path(explicit or os.environ.get("II_FAST_CACHE_DIR")or Path(root).parent/"Cache");_a8=lambda c,eng:(c.execute("PRAGMA journal_mode=WAL").fetchall(),c.execute("PRAGMA synchronous=NORMAL"),None if{r[0]for r in c.execute("SELECT name FROM sqlite_master WHERE type = 'table'")}>=_PEC_TABLES and c.execute("SELECT sig FROM run_memo WHERE k = 'code|'").fetchall()==[(eng[:12],)]else cp.within(c,lambda cc:(cc.execute("BEGIN IMMEDIATE"),[cc.execute(f"DROP TABLE IF EXISTS {t}")for t in sorted(_PEC_TABLES)],[cc.execute(q)for q in _PEC_SQL.split("; ")],cc.execute("INSERT INTO run_memo VALUES ('code|', ?, x'')",(eng[:12],)))),{"c":c,"e":eng})[-1];pec_memo=lambda pc,k,sig,compute,restore=(lambda v:v):(hit[0]if(row:=cp.try_call(lambda:pc["c"].execute("SELECT sig, payload FROM run_memo WHERE k = ?",(k,)).fetchone(),None,sqlite3.Error))and row[0]==sig and(hit:=cp.try_call(lambda:[restore(_pu(row[1]))],None,_PEC_ERR))else((v:=compute()),(b:=cp.try_call(lambda:_pz(v),None,(TypeError,ValueError)))is not None and cp.try_call(lambda:restore(_pu(b))==v,False,_PEC_ERR)and _pec_w(pc["c"],lambda c:(c.execute("INSERT OR REPLACE INTO run_memo VALUES (?,?,?)",(k,sig,b)),c.execute("DELETE FROM run_memo WHERE k LIKE ? AND k NOT IN (SELECT k FROM run_memo WHERE k LIKE ? ORDER BY k DESC LIMIT 3)",((pre:=k.split("|")[0]+"|%"),pre)))),v)[-1]);_be=lambda inp,pc,conn,asof:((cut:=_asof_cutoffs(asof)),(fx:=_dattr(inp,"fx_rates",{"USD":1.0})),(comp:=lambda:(lambda passed,ccy:{"f":{r[0]:list(r[1:])for r in conn.execute(_FSIG_SQL.format(""),(cut[0],cut[0],cut[1]))},"p":{r[0]:list(r[1:])for r in conn.execute(_PSIG_SQL,(asof,))},"fx":[list(r)for r in conn.execute(_FXSIG_SQL,(asof,))],"passed":sorted(passed),"ccy":ccy})(*_au(conn,asof,inp.cfg,fx))),comp()if(st:=_db_stat(conn))is None else pec_memo(pc,f"gl|{asof}",json.dumps([st,asof,pc["e"],fx],default=str),comp))[-1];_ns_meta=lambda inp,pc:((comp:=lambda:(lambda ns,nfa:{s:hashlib.sha1(((v.get("row_sha1")if isinstance(v,dict)and isinstance(v.get("row_sha1"),str)else None)or json.dumps(v,sort_keys=True,separators=(",",":"),default=str)).encode()+b"|"+str(nfa.get(s)).encode()).hexdigest()[:20]for s,v in ns.items()})(_dattr(inp,"nonsec_symbols"),_dattr(inp,"nonsec_fetched"))),(st:=cp.try_call(lambda:nonsec_store_stat(inp.root),None,OSError)),(d:=getattr(inp,"__dict__",{})),comp()if st is None or any(n in d and d[n]is not d.get("_nsl",{}).get(n)for n in("nonsec_symbols","nonsec_fetched"))else pec_memo(pc,"ns|",json.dumps([st,pc["e"]]),comp))[-1];_gl_store=lambda pc,sig,new:_pec_w(pc["c"],lambda c:(c.executemany("INSERT OR REPLACE INTO gl_pit_eval VALUES (?,?,?,?)",[(s,sig[s],pc["e"],b)for s,v in new.items()if(b:=cp.try_call(lambda v=v:_pz(v),None,(TypeError,ValueError)))is not None and _pu(b)==v]),c.executemany("DELETE FROM gl_pit_eval WHERE symbol = ? AND engine_sig = ? AND rowid NOT IN (SELECT rowid FROM gl_pit_eval WHERE symbol = ? AND engine_sig = ? ORDER BY rowid DESC LIMIT 4)",[(s,pc["e"],s,pc["e"])for s in sorted(new)]),c.execute(_PEC_PRUNE.format("gl_pit_eval"))))if new else None
def pec_open(cdir,root,eng,heal=False):
 b,rt=Path(os.path.abspath(cdir)),Path(os.path.abspath(root));cp.assert_no_reparse(b,check_file=False,err="FAST_CACHE_UNSAFE_PATH");[cp.req(c!=r and r not in c.parents,"FAST_CACHE_INSIDE_RUNTIME")for c,r in((b,rt),(b.resolve(),rt.resolve()))];a,d=[b/(PEC_DB+x)for x in("","-wal","-shm")],[];[cp.assert_no_reparse(x,err="FAST_CACHE_UNSAFE_PATH")for x in a]
 try:return([x.unlink(missing_ok=True)for x in a]if heal else None,b.mkdir(parents=True,exist_ok=True),d.append(sqlite3.connect(a[0],timeout=30,check_same_thread=False)),_a8(d[0],eng))[-1]
 except(sqlite3.Error,OSError)as e:d.pop().close()if d else None;return pec_open(cdir,root,eng,True)if not heal and type(e)is sqlite3.DatabaseError else None
PIT_EVAL_SCHEMA_V="15.0.0"
_SIG_CONFIGS=("dynamic-pool-v1.json","serenity-industry-archetypes-v1.json","corporate-actions-v1.json","option-adr-map-v1.json","bottleneck-layers-v3.json","markets-v1.json")
_CODE_SIG=hashlib.sha256(b"".join((Path(__file__).resolve().parent/n).read_bytes()for n in("serenity_archetypes.py","dynamic_pool.py","global_universe.py","core_primitives.py"))).hexdigest()
def engine_sig(cfg,limits,root=None):
 """pit_eval_cache key: 12-char schema prefix gates DROP TABLE; 16-char suffix hashes scoring configs and core module bytes."""
 c=[cp.safe_read_json(Path(root or ROOT)/"config"/n)for n in _SIG_CONFIGS];a=hashlib.sha256(PIT_EVAL_SCHEMA_V.encode()).hexdigest()
 return a[:12]+hashlib.sha256(json.dumps([PIT_EVAL_SCHEMA_V,_CODE_SIG,c,cfg,limits],sort_keys=True,default=str).encode()).hexdigest()[:16]
import serenity_archetypes as sa;import build_price_shards as yts;SUFFIX_TO_MARKET={s:m["code"]for s,m in cp.markets_registry().items()};MARKET_ZH={m["code"]:m["market_zh"]for m in cp.markets_registry().values()};VENUE_TO_SUFFIX={v:s for s,m in reversed(cp.markets_registry().items())if s==m["canonical_suffix"]for v in m["venues"]};SEMI_ANNUAL_MARKETS=frozenset({"UK","AU","CH","EU","DE","FI","DK","NO","IS","SG","HK","NZ"});MARKET_TO_CCY={m["code"]:m["ccy"]for m in cp.markets_registry().values()};MARKET_QUOTE_CCY={m["code"]:m.get("quote_ccy")or m["ccy"]for m in cp.markets_registry().values()};GLOBAL_SUFFIXES=yts.NON_SEC_SUFFIXES;ADVERSARIAL_RISK_FLAGS=frozenset(("GROSS_MARGIN_CONTRACTING","INVENTORY_OUTPACING_REVENUE","RECEIVABLES_OUTPACING_REVENUE","CASH_CONVERSION_WEAK","EQUITY_CAPTURE_OVERHANG","ATM_CAPACITY_UNKNOWN","ATM_SALES_OVERHANG","SERIAL_ATM_OVERHANG","NON_OPERATING_INTEREST_WINDFALL","FINANCE_LEASE_CAPEX_DEDUCTED","AUDITOR_CHANGE_8K_401","IMPAIRMENT_8K_206"));POSITIVE_SIGNAL_FLAGS=frozenset(("OPERATING_LEVERAGE_CONFIRMED","FCF_POSITIVE_CONFIRMED","PREPAYMENT_RPO_CONFIRMED","ORDER_PREPAY_LEADING"));_p=(({"INVENTORY_OUTPACING_REVENUE"},"庫存增速持續超前營收增速（瓶頸緩解或通路堆積）"),({"RECEIVABLES_OUTPACING_REVENUE"},"應收帳款增速持續大幅超前營收"),({"CASH_CONVERSION_WEAK"},"營業利益為正但營業現金流持續為負"),({"EQUITY_CAPTURE_OVERHANG","ATM_SALES_OVERHANG","SERIAL_ATM_OVERHANG"},"股權稀釋或 ATM 銷售比例擴大壓抑每股獲利"),({"AUDITOR_CHANGE_8K_401"},"更換簽證會計師後續申報異常"));_WHY_FLAGS=(("OPERATING_LEVERAGE_CONFIRMED","營業槓桿擴張"),("FCF_POSITIVE_CONFIRMED","自由現金流為正"),("EQUITY_CAPTURE_OVERHANG","稀釋潛在壓抑"),("GROSS_MARGIN_CONTRACTING","毛利率收斂須觀察"),("INVENTORY_OUTPACING_REVENUE","庫存增速高於營收須觀察"),("CASH_CONVERSION_WEAK","現金轉換待驗證"));MAX_ANNUAL_PROXY_AGE_DAYS,MAX_ANNUAL_TO_QUARTER_LAG_DAYS,_JSON_MTIME_CACHE,_ROSTER_FILE_CACHE=550,460,{},{};_Q_END_SUFFIX={"1":"03-31","2":"06-30","3":"09-30","4":"12-31"};_pos_finite,_read_json,_fx_for_ccy,_stat_memo=(lambda v:cp.pos_float(v)is not None),(lambda path,encoding="utf-8":cp.safe_read_json(path,encoding=encoding)),(lambda raw_ccy,fx_rates:fx_usd(raw_ccy,fx_rates)),cp.stat_memo;_pct,_div,_dattr=(lambda v:None if(x:=cp.finite_float(v))is None else x/100.0),(lambda a,b:a/b if a is not None and b else None),(lambda o,a,d=None:v if isinstance(v:=getattr(o,a,None),dict)else({}if d is None else d));_ROSTER_DOC_CACHE:dict[int,tuple[Any,Any]]={}
market_code_of=lambda symbol:SUFFIX_TO_MARKET.get("."+up.rsplit(".",1)[1],"GLOBAL")if "."in(up:=str(symbol).strip().upper())else "US"
def load_global_identity_roster(identity_doc):
 if isinstance(identity_doc,dict)and(p:=_ROSTER_DOC_CACHE.get(id(identity_doc)))is not None and p[0]is identity_doc:
  return p[1]
 b,c={},{};k=sd if isinstance(identity_doc,dict)and isinstance(sd:=identity_doc.get("sectors"),dict)else{};f=identity_doc["symbol_shards"].values()if isinstance(identity_doc,dict)and isinstance(identity_doc.get("symbol_shards"),dict)else();o,j,q=identity_to_yahoo_symbol,market_code_of,MARKET_TO_CCY
 for e in f:
  for a in(e.get("rows")if isinstance(e,dict)else None)or():
   if not(isinstance(a,list)and len(a)>=8):continue
   h,d=str(a[6]or "").upper(),str(a[1]or "")
   if h!="COMMON_STOCK"and not(h=="REVIEW_REQUIRED"and d.upper()in("HKEX","TSX","TSXV","SGX")):continue
   if not(ys:=o(str(a[0]),d,str(a[2]))):continue
   g=j(ys);zh=a[9][0]if len(a)>9 and isinstance(a[9],list)and a[9]and isinstance(a[9][0],str)else None
   if ys not in b:c[g]=c.get(g,0)+1
   i=k.get(ys);n={"symbol":ys,"name":(zh or str(a[4]or a[5]or ys).strip())[:40],"market":g,"venue":d,"currency":str(a[7]or q.get(g,"USD")).upper()}
   if isinstance(i,str)and i.strip():n["sector"]=i[:80]
   b[ys]=n
 l=(b,c)
 if isinstance(identity_doc,dict):
  if len(_ROSTER_DOC_CACHE)>=4:_ROSTER_DOC_CACHE.clear()
  _ROSTER_DOC_CACHE[id(identity_doc)]=(identity_doc,l)
 return l
load_global_identity_roster_file=lambda path:_stat_memo(path,_ROSTER_FILE_CACHE,8,lambda p:load_global_identity_roster(raw.get("payload",raw)if isinstance(raw:=cp.safe_read_json(p),dict)else{}),({},{}));cache_doc=lambda root,rel:load_nonsec_fundamentals(root)if rel=="cache/nonsec_fundamentals/latest.json"else _stat_memo(Path(root)/"data"/rel,_JSON_MTIME_CACHE,24,lambda p:merge_nonsec_shards(p,(doc["payload"]if isinstance(doc.get("payload"),dict)else doc))if isinstance(doc:=cp.safe_read_json(p,{},encoding="utf-8-sig"),dict)else{},{});_stage0_tier=lambda runtime,sym,meta,fx,min_dv_hi,max_halt,min_dv_lo=500_000.0:(((2,sym))if(not isinstance(raw:=(_read_json(bp)if(bp:=runtime/"data"/"cache"/"universe_prices"/"bars"/cp.bar_cache_name(sym)).is_file()else None),list)or not raw)else(None if is_halted_5d(raw,max_bad_days=max_halt)else((valid:=[b for b in raw if isinstance(b,list)and len(b)>=4 and _pos_finite(b[1])and cp.finite_float(b[3])is not None]),(((2,sym))if(len(valid)<20 or(rate:=_fx_for_ccy(_af(runtime,sym)or next((c for c in(str(meta.get("currency")or "").strip(),)if c.upper()in("USD","EUR")or c in _o),None)or MARKET_QUOTE_CCY.get(meta["market"],MARKET_TO_CCY.get(meta["market"],"USD")),fx))is None)else((dv_usd:=(statistics.median((cp.pos_float(b[2])or float(b[1]))*float(b[3])for b in valid[-20:])*rate)),((0,sym)if dv_usd>=min_dv_hi else((1,sym)if dv_usd>=min_dv_lo else None)))[-1]))[-1]))
_ADR_SIC_MEMO:dict[int,Any]={}
def _adr_sic(inp,sym):
 a=getattr(inp,"records",None);a=a if isinstance(a,dict)else{};b=_ADR_SIC_MEMO.get(id(a))
 if b is None or b[0]is not a:
  c=_read_json(Path(getattr(inp,"root",ROOT))/"config"/"option-adr-map-v1.json");c=c if isinstance(c,dict)else{};d={str(v.get("t")or "").upper():str(v["s"])for v in a.values()if isinstance(v,dict)and v.get("s")};f={str(k).upper():d.get(str(v.get("adr")or "").upper())for e in("listings",)for k,v in(c.get(e)or{}).items()if isinstance(v,dict)};_ADR_SIC_MEMO.clear();b=_ADR_SIC_MEMO[id(a)]=(a,f)
 return b[1].get(str(sym).upper())
def identity_to_yahoo_symbol(raw_symbol,venue,market):
 c=str(raw_symbol or "").strip().upper()
 if not c:
  return None
 if str(market or "").strip().upper()=="US":
  return c if "."not in c and " "not in c else None
 if "."in c and c.endswith(GLOBAL_SUFFIXES):
  return c
 b=VENUE_TO_SUFFIX.get(str(venue or "").strip().upper());a=re.sub(r"[\s./]+","-",c.rstrip("."))
 if b==".HK"and a.isdigit()and len(a)<4:a=a.zfill(4)
 return a+b if b and a else None
def _semi_cadence(rev,market,ann=None):
 c=sorted(cp._day_ord(str(e)[:10])for e in rev);d=[b-a for a,b in zip(c,c[1:])];return market in SEMI_ANNUAL_MARKETS and bool(d)and all(150<=g<=400 for g in d)and all(rev[h2]+rev[h1]>=0.80*t for e,t in(ann or{}).items()if(h2:=_e(rev,e))and(h1:=_e(rev,_ax(e,-6))))
def nonsec_needs_repair(series,fetched_at_ts=None,now=None,market=None):
 if not isinstance(series,dict):
  return True
 a=lambda key:[r for r in(series.get(key)or())if isinstance(r,dict)and cp.pos_float((r.get("reportedValue")or{}).get("raw"))and cp.parse_iso_day(str(r.get("asOfDate")or ""))];rq,ra=a("quarterlyTotalRevenue"),sorted({str(r["asOfDate"])for r in a("annualTotalRevenue")});b=30*86400 if len(ra)>=2 and len(rq)<=4 else 72*3600
 if fetched_at_ts and now is not None and(dt:=cp.parse_utc_iso(str(fetched_at_ts)))is not None and 0<=(now-dt).total_seconds()<b:
  return False
 if _semi_cadence({str(r["asOfDate"]):0.0 for r in rq},market):
  return False
 return len(rq)<5 or(len(ra)>=2 and cp._day_ord(ra[-1])-cp._day_ord(ra[-2])>400)
interleave_nonsec_markets=lambda symbols:((buckets:={}),(seen:=set()),[((up:=str(raw or "").strip().upper()),((seen.add(up),buckets.setdefault(market_code_of(up),[]).append(up))if(up and up.endswith(yts.NON_SEC_SUFFIXES)and up not in seen)else None),None)[-1]for raw in symbols],[b[i]for i in range(max((len(v)for v in buckets.values()),default=0))for b in buckets.values()if i<len(b)])[-1]
def nonsec_priority_anchors(runtime,roster=None):
 import core_primitives as active_pool
 if((a:=list(active_pool.global_symbols(runtime))),(b:=(roster or{})),(a.extend(str(s)for s in(j.get("global_anchor_symbols")or()))if isinstance(j:=_read_json(runtime/"config"/"global-free-sources-v1.json"),dict)else None),isinstance(l:=_read_json(runtime/"config"/"industry-rotation-v1.json"),dict))[-1]:
  for d in l.get("industries")or():(a.extend(str(x or "").strip().upper()for x in(d.get("global_peers")or())if str(x or "").strip()),[((u:=str(c or "").strip().upper()),(([((tw:=p),(e:=o))for(p,o)in[((u,u)if "."in u else(f"{u}.TW",f"{u}.TWO"))]],a.append(tw if tw in b and not tw.endswith(".TWO")else(e if e in b else tw)))if(not(not u))else None),None)[-1]for c in(d.get("tw_tickers")or())])if(not(not isinstance(d,dict)))else None
 a.extend(str(v.get("symbol")or "")for k in("cashtags","names")for v in(f.get(k).values()if isinstance(f.get(k),dict)else())if isinstance(v,dict))if isinstance(f:=_read_json(runtime/"config"/"serenity-ticker-map-v1.json"),dict)else None;a.extend(str(k)for q in("listings",)if isinstance(h:=n.get(q),dict)for k in h)if isinstance(n:=_read_json(runtime/"config"/"option-adr-map-v1.json"),dict)else None;a.extend((q if q in b and tw not in b else tw)for k in i for tw,q in((f"{str(k).strip().upper()}.TW",f"{str(k).strip().upper()}.TWO"),))if(isinstance(g:=_read_json(runtime/"config"/"taifex-stock-option-underlyings-v1.json"),dict)and isinstance(i:=g.get("single_stock_options"),dict))else None;return interleave_nonsec_markets(a)
NONSEC_STORE_REL=Path("data")/"cache"/"nonsec_fundamentals"
def merge_nonsec_shards(index_path,payload,only_markets=None):
 if not isinstance(payload,dict)or payload.get("sharded")is not True:
  return payload
 a:dict[str,Any]={}
 for c in sorted(payload.get("shards")or{}):
  if only_markets is not None and c not in only_markets:continue
  b=cp.safe_read_json(Path(index_path).parent/"shards"/f"{c}.json",{})
  if isinstance(b,dict)and isinstance(b.get("symbols"),dict):
   a.update(b["symbols"])
 return{**payload,"symbols":a}
def load_nonsec_fundamentals(root):
 try:c=repr(nonsec_store_stat(root))
 except OSError:return{}
 rp=os.path.realpath(Path(root)/NONSEC_STORE_REL)
 if(b:=_NONSEC_DOC_CACHE.get(rp))is None or b[0]!=c:
  p=Path(root)/NONSEC_STORE_REL/"latest.json";a=cp.safe_read_json(p,{},encoding="utf-8-sig");b=_NONSEC_DOC_CACHE[rp]=(c,merge_nonsec_shards(p,a["payload"]if isinstance(a.get("payload"),dict)else a)if isinstance(a,dict)else{})
 return{k:(dict(v)if isinstance(v,dict)else v)for k,v in b[1].items()}
_NONSEC_DOC_CACHE:dict[str,Any]={}
_NONSEC_MANIFEST_CACHE:dict[Any,Any]={}
def _t(p):
 a=cp.safe_read_json(p,{},encoding="utf-8-sig");a=a.get("payload")if isinstance(a,dict)and isinstance(a.get("payload"),dict)else a;return sorted(a["shards"])if isinstance(a,dict)and a.get("sharded")is True and isinstance(a.get("shards"),dict)else[]
def nonsec_store_stat(root):
 a=Path(root)/NONSEC_STORE_REL;st=(a/"latest.json").stat();b:list[Any]=[["latest.json",st.st_mtime_ns,st.st_size]]
 for c in cp.stat_memo(a/"latest.json",_NONSEC_MANIFEST_CACHE,8,_t,[]):
  try:s=(a/"shards"/f"{c}.json").stat();b.append([f"{c}.json",s.st_mtime_ns,s.st_size])
  except FileNotFoundError:b.append([f"{c}.json",None,None])
 return b
def fair_nonsec_schedule(queues,batch_size,*,skip=(),start=0):
 skip=set(skip);a=sorted(m for m,q in queues.items()if q)
 if not a or batch_size<=0:
  return[]
 a=a[start%len(a):]+a[:start%len(a)];c={m:math.sqrt(len(queues[m]))+2.0 for m in a};f=max(c.values());b={m:1.0 for m in a};d={m:0 for m in a};e:list[str]=[]
 while d and len(e)<batch_size:
  for m in[m for m in a if m in d]:
   if len(e)>=batch_size:
    break
   q,i=queues[m],d[m]
   if b[m]>=1.0:
    while i<len(q)and q[i]in skip:
     i+=1
    if i<len(q):
     e.append(q[i]);skip.add(q[i]);b[m]-=1.0;i+=1
   b[m]+=c[m]/f;d[m]=i
   if i>=len(q):
    del d[m]
 return e
def select_nonsec_batch(root,*,cursor=0,batch_size=40,cfg=None,store=None,now=None,fpi_symbols=(),fpi_batch_size=0):
 import core_primitives as active_pool;now=now or datetime.now(timezone.utc)
 if(((b:=Path(root)),(a:=(cfg or{}).get("candidates")or{}),(af:=(cfg or{}).get("gates")or{}),(e:=[]),(p:=set())),(ag:=(lambda sym:(p.add(up),e.append(up))if(up:=str(sym or "").strip().upper())and up.endswith(yts.NON_SEC_SUFFIXES)and up not in p else None)),[ag(c)for c in active_pool.global_symbols(b)],[((y:=aw),(_:=av))for(aw,av)in[load_global_identity_roster(_read_json(b/"data"/"cache"/"identity_shards_latest.json"))]],[ag(c)for c in nonsec_priority_anchors(b,y)],(f:=store if isinstance(store,dict)else load_nonsec_fundamentals(b)),(d:=f.get("symbols")),(ac:=interleave_nonsec_markets(s for s,h in sorted(d.items())if nonsec_needs_repair(h,(f.get("fetched_at")or{}).get(s),now,market_code_of(s)))[:int(a.get("nonsec_repair_cap")or 40)]if isinstance(d,dict)else[]),(ai:=b/"data"/"cache"/"tw_monthly_feeds").is_dir())[-1]:
  for ao,aj in(((ad:=float(a.get("tw_min_ytd_revenue_twd",6e9))),(q:=float(a.get("tw_min_yoy_pct",20.0))),(ah:=int(cv if(cv:=a.get("tw_fund_priority_top"))is not None else(a.get("tw_top")or 25))),(n:=[])),((("twse.json",".TW"),("tpex.json",".TWO"))))[-1]:
   for r in aq if isinstance(aq:=_read_json(ai/ao,encoding="utf-8-sig"),list)else():
    try:am,l,ab=(float(str(r[k]).replace(",",""))for k in("營業收入-去年同月增減(%)","累計營業收入-前期比較增減(%)","累計營業收入-當月累計營收"));n.append((am,str(r["公司代號"]).strip()+aj))if(all(math.isfinite(x)for x in(am,l,ab))and ab*1000.0>=ad and am>=q and l>=q)else None
    except(KeyError,TypeError,ValueError):pass
  [ag(c)for _,c in sorted(n,key=lambda item:(-item[0],item[1]))[:max(ah,0)]]
 ar=_read_json(b/"data"/"cache"/"prices"/"latest.json");fx=_price_fx(ar);w,aa,z=float(af.get("min_median_dollar_volume_usd",5e6)),int(af.get("halt_max_days_5d",(cfg or{}).get("halt_max_days_5d",2))),{};i={str(k).upper():str(v)for k,v in(f.get("fetched_at")or{}).items()};j={str(k).upper():str(v)for k,v in(f.get("failed_at")or{}).items()};ae=lambda ts:(now-dt).total_seconds()/3600.0 if ts and(dt:=cp.parse_utc_iso(ts))is not None else None;u,t=0,lambda sym:any(h is not None and 0<=h<ax for h,ax in((ae(i.get(sym)),168.0),(ae(j.get(sym)),24.0)))
 for c,al in y.items():
  if al["market"]=="US"or not c.endswith(yts.NON_SEC_SUFFIXES):
   continue
  o=_stage0_tier(b,c,al,fx,w,aa,float(rc.get("min_adv_usd",300_000.0))if(rc:=(cfg or{}).get("discovery_radar")or{}).get("enabled")else 500_000.0);u+=o is not None
  if o is not None and not t(c):
   at=max(i.get(c,""),j.get(c,""));z.setdefault("."+c.rsplit(".",1)[1],[]).append((at,o))
 ak={m:[o[1]for _,o in sorted(ts)]for m,ts in z.items()};an=fpi_batch_size or int(a.get("fpi_fund_batch_per_run",(cfg or{}).get("fpi_fund_batch_per_run",0)));au=sorted((len(s)==5 and s[-1]in "FY",max(i.get(s,""),j.get(s,"")),s)for s in{str(x).strip().upper()for x in fpi_symbols}-p if s and not t(s));g=[c for _,_,c in au[:max(an,0)]];p.update(g);e[35:35]=g
 for c in ac:
  ag(c)
 ap=fair_nonsec_schedule(ak,batch_size,skip=p,start=cursor)
 for c in ap:
  ag(c)
 return e,(cursor+1 if u else 0),u
archetype_of=lambda symbol,industry="",metrics=None,sic=None:None if(c:=sa.classify_archetype(symbol,sic,str(industry or ""),metrics))["basis"]=="DEFAULT"else c["archetype"]
class _LiteBars(yts.SortedBars):__slots__=("n_total",)
class _av:
 def __init__(self,inp,conn,asof,ccys,slices=None,counts=None,pinned=()):
  self._inp,self._conn,self._asof,self._bars,self.fx_memo,self.price_currencies,self._slices,self._counts,self._pinned=inp,conn,asof,{},{},{**ccys,**_dattr(inp,"price_currencies")},slices or{},counts or{},frozenset(pinned)
 lite_bars=lambda self,sym:(None if(sym in self._pinned or not(e:=self._slices.get(sym)))else((b:=_LiteBars([int(d.replace("-","")),c,a if a is not None else c,v or 0.0]for _,d,c,a,v,_ in e)),setattr(b,"n_total",int(self._counts.get(sym)or len(b))),b)[-1]);__getattr__=lambda self,key:getattr(self._inp,key);bars=lambda self,sym:(b if(b:=(self._inp.bars(sym)if hasattr(self._inp,"bars")else[]))else(self._bars[sym]if sym in self._bars else self._bars.setdefault(sym,[[int(d.replace("-","")),c,a if a is not None else c,v or 0.0]for d,c,a,v,_ in prices_asof(self._conn,sym,self._asof,400)])))
def _norm_ym(ym):
 if not(s:=str(ym or "").strip()):return None
 if "-"in s and(p:=s.split("-",1))and p[0].isdigit()and p[1].isdigit():yr,mo=(int(p[0])+1911 if len(p[0])<=3 else int(p[0])),int(p[1])
 elif len(s)==6 and s.isdigit():yr,mo=int(s[:4]),int(s[4:6])
 elif len(s)in(4,5)and s.isdigit():yr,mo=int(s[:-2])+1911,int(s[-2:])
 else:return None
 return f"{yr:04d}-{mo:02d}"if 1<=mo<=12 else None
def _tw_ym_pit_ok(ym,day):
 a=_norm_ym(ym)
 if a is None or not 1990<=int(a[:4])<=2100:
  return False
 y,m=int(a[:4]),int(a[5:7]);return(day.year,day.month,day.day)>=(y+m//12,m%12+1,11)
def statutory_freshness(period_ends,market,asof,*,basis=None):g,e=(cp.parse_iso_day(asof)if isinstance(asof,str)else asof),sorted({cp._day_ord(str(s))for s in period_ends if cp.parse_iso_day(str(s))is not None});i,f=str(market or "").strip().upper(),[b-a for a,b in zip(e,e[1:])];h=(basis=="SEMI_ANNUAL_2H_BASIS")or(i in SEMI_ANNUAL_MARKETS and bool(f)and 165<=statistics.median(f)<=200);d,j=("SEMI_ANNUAL",272)if h else("QUARTERLY_SEC",136)if i=="US"else("TW_MONTHLY_HYBRID"if(i=="TW"or basis=="TW_MONTHLY_HYBRID")else "QUARTERLY_NON_SEC",151);return(0.0,d,999)if(not e or g is None)else((c:=max(0,(g.toordinal()-e[-1])-j)),(math.exp(-0.015*c),d,c))[-1]
_g=lambda val:None if val is None or isinstance(val,bool)else(val if 19000101<=val<=99991231 else None)if type(val)is int else(val.year*10000+val.month*100+val.day)if hasattr(val,"year")else(d.year*10000+d.month*100+d.day)if(d:=cp.parse_iso_day(s:=str(val).strip()))is not None else(int(s)if len(s)==8 and s.isdigit()else None)
def _fast_bisect_bars(bars,cut):
 lo,hi=0,len(bars)
 while lo<hi:a=(lo+hi)>>1;lo,hi=(a+1,hi)if bars[a][0]<=cut else(lo,a)
 return lo
_ao=lambda tail,max_bad_days:False if not tail else(lambda vols20:(lambda med:sum(1 for h,lo,v in tail[:5]if(v is not None and v<=0)or(h is not None and lo is not None and h==lo and v is not None and med>0 and v<0.1*med))>=max_bad_days)((lambda n:(vols20[n>>1]if n&1 else 0.5*(vols20[(n>>1)-1]+vols20[n>>1]))if n else 0.0)(len(vols20))))(sorted(v for _,_,v in tail if v is not None and v>=0))
def _j(bars,asof_int,max_bad_days):
 for b in((a:=[]),(bars or()))[-1]:
  if isinstance(b,dict):d,h,lo,c,v=_g(b.get("date")or b.get("trade_date")),cp.finite_float(b.get("high")),cp.finite_float(b.get("low")),cp.pos_float(b.get("close"))or cp.pos_float(b.get("adj_close")),cp.finite_float(b.get("volume"))
  elif isinstance(b,(list,tuple))and len(b)>=2:d=_g(b[0]);h,lo,c,v=(cp.finite_float(b[2]),cp.finite_float(b[3]),cp.pos_float(b[4])or cp.pos_float(b[1]),cp.finite_float(b[5]))if len(b)>=6 else(None,None,cp.pos_float(b[1])or(cp.pos_float(b[2])if len(b)>2 else None),cp.finite_float(b[3])if len(b)>3 else None)
  else:continue
  a.append((d,h,lo,c,v))if(c is not None and(d is None or asof_int is None or d<=asof_int))else None
 return False if(not a)else((a.sort(key=lambda x:x[0])if all(x[0]is not None for x in a)else None),_ao([(h,lo,v)for _,h,lo,_,v in reversed(a[-20:])],max_bad_days))[-1]
def acute_drawdown_break(bars,cut,window=252):a=bars[:_fast_bisect_bars(bars,cut)]if getattr(bars,"_sorted_ok",False)else[b for b in bars if b[0]<=cut];px=[p for b in a[-window-1:]if(p:=cp.pos_float(b[2]if len(b)>2 else b[1])or cp.pos_float(b[1]))is not None];return any(px[i]<=0.65*px[i-1]and max(px[i:])<0.85*px[i-1]for i in range(1,len(px)))
def finish_row(c,metrics,flags,cfg,acute,rev_usd,why=None):
 if c.get("exit_reason")in(None,"REVENUE_TTM_BELOW_MIN","ILLIQUID")and acute and acute():
  flags.append("ACUTE_DRAWDOWN_THESIS_BREAK") # flag only
 c["flags"],c["revenue_ttm_usd"]=flags,rev_usd
 if isinstance(metrics,dict):
  metrics["revenue_ttm_usd"]=rev_usd
  if "flags"in metrics:metrics["flags"]=flags
 if why is not None:c["why_zh"]=why(c["score"],flags)
 c["serenity_audit"]=build_serenity_audit(c,metrics,flags,cfg);return c
_today=date.today
def exchange_st_status(symbol,*names):
 if not str(symbol).upper().endswith((".SS",".SZ")):
  return None
 a=[unicodedata.normalize("NFKC",str(n)).strip()for n in names if n]
 if any(re.match(r"S?\*ST|退市",t)or re.search(r"^[\u4e00-\u9fff]{2,4}退$|退市\)?$",t)for t in a):
  return "DELIST"
 return "WARN"if any(re.match(r"S?ST\s*[\u4e00-\u9fff]",t)for t in a)else None
fcf_burn_unfunded=lambda fcf,rev,cash:fcf is not None and rev is not None and rev>0 and(fm:=fcf/rev)<=-0.35 and((4.0*cash/abs(fcf)<4.0)if cash is not None and cash>=0 else fm<=-0.50)
def is_halted_5d(bars,asof=None,*,max_bad_days=2):
 if not bars:return False
 if((a:=_g(asof)),getattr(bars,"_sorted_ok",False))[-1]:
  if(hi:=_fast_bisect_bars(bars,a)if a is not None else len(bars))==0:return False
  for i in((d:=[]),range(hi-1,-1,-1))[-1]:
   if(((b:=bars[i]),(lb:=len(bars[i]))),(lb>=6))[-1]:c,h,lo,v=(b[4]if type(b[4])in(int,float)and b[4]>0 and math.isfinite(b[4])else b[1]),b[2],b[3],b[5]
   elif lb>=2:c,h,lo,v=(b[1]if type(b[1])in(int,float)and b[1]>0 and math.isfinite(b[1])else(b[2]if lb>2 else None)),None,None,(b[3]if lb>3 else None)
   else:continue
   if type(c)not in(int,float)or c<=0 or not math.isfinite(c):continue
   if(((v:=(cp.finite_float(v)if v is not None and(type(v)not in(int,float)or not math.isfinite(v))else v)),(h:=(cp.finite_float(h)if h is not None and type(h)not in(int,float)else h)),(lo:=(cp.finite_float(lo)if lo is not None and type(lo)not in(int,float)else lo))),d.append((h,lo,v)),(len(d)==20))[-1]:break
  return _ao(d,max_bad_days)
 return _j(bars,a,max_bad_days)
class _bb(dict):pass
_a5=lambda series,key:(rc[key]if key in rc else rc.setdefault(key,nsf._rows(series,key)))if(rc:=getattr(series,"_rc",None))is not None else nsf._rows(series,key);_pit_rows=lambda series,key,asof:[(d,v)for d,v in _a5(series,key)if d<=asof];_quarter_gap_ok=lambda ends:False if len(ends)<2 else all(75<=cp._day_ord(b)-cp._day_ord(a)<=115 for a,b in zip(ends,ends[1:]));_semi_gap_ok,_year_ago_val,_ttm_at,_series_yoy=(lambda ends:False if len(ends)<4 else(lambda ds:all(165<=b-a<=200 for a,b in zip(ds,ds[1:]))and 330<=(ds[-1]-ds[-3])<=400 and 330<=(ds[-2]-ds[-4])<=400)([cp._day_ord(e)for e in ends])),(lambda rows,end:hits[-1]if(hits:=[v for d,v in rows if v>0 and 330<=cp._day_ord(end)-cp._day_ord(d)<=400])else None),(lambda rows,ends:(lambda by_day:sum(by_day[e]for e in ends)if ends and all(e in by_day for e in ends)else None)(dict(rows))),(lambda series,q_key,asof,*,a_key=None,min_q=1,end=None:None if not series else(lambda rows:(rows[-1][1]/ago-1.0)if rows and(end is None or abs(cp._day_ord(end)-cp._day_ord(rows[-1][0]))<=220)and(ago:=_year_ago_val(rows,rows[-1][0]))and ago>0 and rows[-1][1]>0 else None)(r0 if len(r0:=_pit_rows(series,q_key,asof))>=min_q or not a_key else _pit_rows(series,a_key,asof)));_LENDING_KEYS:list[tuple[str,...]]=[]
def lending_hits(text):return[]if(not text)else((c:=(_LENDING_KEYS[0]if _LENDING_KEYS else(_LENDING_KEYS.append(tuple(((cp.safe_read_json(ROOT/"config"/"dynamic-pool-v1.json")or{}).get("quality")or{}).get("bnpl_lending_keywords")or())),_LENDING_KEYS[0])[1])),(t:=re.sub(r"\s+"," ",re.sub(r"[,\-\u2013\u2014]"," ",str(text).lower()))),(a:=[(k,len(b.findall(t)))for k,b in sa._compiled_kw_pairs(c)if b is not None]),([k for k,n in a if n>0]if sum(n for _,n in a)>=2 else[]))[-1]
def non_operating_financial(sic,text,q_cfg):s,a=str(sic or "").strip(),re.sub(r"\s+"," ",re.sub(r"[,\-\u2013\u2014]"," ",str(text or "")));return(s in set(q_cfg.get("non_operating_financial_sics")or())or(s in set(q_cfg.get("generic_services_sics")or())and bool(sa._kw_hits(a,q_cfg.get("bnpl_lending_keywords")or()))))if s else(bool(sa._kw_hits(a,q_cfg.get("non_operating_financial_keywords")or()))and not sa._kw_hits(str(text or ""),q_cfg.get("financial_infra_keywords")or()))
build_serenity_audit=lambda cand,metrics,flags,cfg:(((flag_set:=set(flags)),(gm_chg:=(metrics or{}).get("gross_margin_change")),(gm:=(metrics or{}).get("gross_margin"))),(op_signals:=([f for f in flags if f in POSITIVE_SIGNAL_FLAGS]+(["GROSS_MARGIN_EXPANDING"]if gm_chg is not None and gm_chg>=0.02 else[]))),(b_sigs:=(set(op_signals)&{"GROSS_MARGIN_EXPANDING","OPERATING_LEVERAGE_CONFIRMED","PREPAYMENT_RPO_CONFIRMED"})),(th_arch:={"HARDWARE_SUPPLY_BOTTLENECK":"BOTTLENECK_THESIS","SOFTWARE_CLOUD_NETWORK":"PLATFORM_THESIS","BIOTECH_PHARMA_MEDTECH":"COMMERCIAL_RAMP_THESIS","CONSUMER_BRAND_PLATFORM":"COMPOUNDER_THESIS"}.get(cand.get("archetype"))if(len(b_sigs)>=2 or(b_sigs and gm is not None and gm>=0.40))else None),(thesis:=(th_arch or("HYBRID"if b_sigs or("FCF_POSITIVE_CONFIRMED"in op_signals and gm is not None and gm>=0.35 and(gm_chg or 0.0)>=0)else "EXPANSION_THESIS"))),{"standard":"serenity-100x-v1","thesis_type":thesis,"phase":cand.get("phase"),"equity_capture":cand.get("equity_capture","NONE"),"rules_basis":cand.get("basis","PARTIAL"),"gates_passed":bool(cand.get("eligible")),"operating_signals":op_signals,"risk_flags":[f for f in flags if f in ADVERSARIAL_RISK_FLAGS or f in("REVENUE_STEP_CHANGE","ACQUISITION_UNQUANTIFIED")],"falsifiers":["連續兩季營收年增低於 20%","毛利率年減達 10 個百分點以上或毛利轉負","股數年增達 20% 以上、ATM 達市值 50% 或出現有毒融資條款",*(msg for keys,msg in _p if keys&flag_set)]})[-1];_global_why_zh,_cision_yoy=(lambda market,currency,m,score,flags:"；".join([f"{MARKET_ZH.get(market, market)}（{currency}）",*(f"{lbl} {f'{{:+.{dec}f}}'.format(m[k] * mul)}{'%' if dec == 0 and k == 'revenue_yoy' else ' 個百分點'}" for k,lbl,mul,dec in(("revenue_yoy","營收年增",100,0),("revenue_acceleration","增速較前期",100,0),("gross_margin_change","毛利率變動",100,1))if m.get(k)is not None),*(msg for flag,msg in _WHY_FLAGS if flag in set(flags))])+f"（全球 Serenity v5 指標值 {score:.2f}）"),(lambda inp,sym,asof:cp.finite_float(chk.get("revenue_yoy"))if isinstance(rec:=_dattr(inp,"cision_revenue").get(sym),dict)and isinstance(chk:=rec.get("check"),dict)and cp.parse_iso_day(stamp:=str(rec.get("first_seen_at")or rec.get("rss_read_at")or "")[:10])is not None and stamp<=asof and(pm:=re.match(r"^(\d{4})-Q([1-4])$",str(chk.get("period")or "").strip()))and f"{pm.group(1)}-{_Q_END_SUFFIX[pm.group(2)]}"<=asof else None)
def _q(inp,sym,memo={}):
 if(b:=memo.get(id(a:=getattr(inp,"tw_rows",None)or[])))is None or b[0]is not a:memo.clear();b=memo[id(a)]=(a,{});[b[1].setdefault(str(r.get("symbol")or "").upper(),[]).append(r)for r in a if isinstance(r,dict)]
 return b[1].get(sym,[])+b[1].get("",[])
def _ad(sym,day,tw_row,inp):
 c:dict={}
 def put(ym,rec):
  if(k:=_norm_ym(ym))and _tw_ym_pit_ok(k,day):
   c[k]={**c.get(k,{}),**{a:b for a,b in rec.items()if b is not None}}
 for r in[*_q(inp,sym),*([tw_row]if isinstance(tw_row,dict)else())]:
  if isinstance(r,dict)and str(r.get("symbol")or sym).upper()==sym and r.get("ym"):
   put(r["ym"],r)
 for d in(tw_row.get("months")if isinstance(tw_row,dict)else None,_dattr(inp,"tw_months").get(sym)):
  for k,v in d.items()if isinstance(d,dict)else():
   put(k,v if isinstance(v,dict)else{"yoy":v})
 return c
def _ak(sym,day,latest_end,rev_q,tw_row,inp):
 a,g=_ad(sym,day,tw_row,inp),day.isoformat();b=lambda m:cp.pos_float(m.get("revenue_twd")or m.get("monthly_revenue_twd")or m.get("revenue")or m.get("val"))
 for yr in sorted({int(k[:4])for k in a},reverse=True):
  for qn in(4,3,2,1):
   qe,ks=f"{yr:04d}-{('03-31', '06-30', '09-30', '12-31')[qn - 1]}",[f"{yr:04d}-{3 * qn - 3 + m:02d}" for m in(1,2,3)]
   if qe<=latest_end or qe>g or not all(k in a for k in ks):
    continue
   c=[b(a[k])for k in ks]
   if None not in c:
    e=[b(a[k])if k in a else None for k in(f"{yr - 1:04d}-{3 * qn - 3 + m:02d}" for m in(1,2,3))]
    if None not in e:
     return sum(c)/sum(e)-1.0
    if f:=_year_ago_val(rev_q,qe):
     return sum(c)/f-1.0
   d=[cp.finite_float(a[k].get("monthly_yoy"))if a[k].get("monthly_yoy")is not None else(None if(v:=cp.finite_float(a[k].get("yoy")))is None else v/100.0)for k in ks]
   if None not in d:
    return statistics.fmean(d)
 return None
def _bg(months,end):
 n0=int(end[:4])*12+int(end[5:7])-1;ks=[k for k in(f"{(n0 + i) // 12:04d}-{(n0 + i) % 12 + 1:02d}" for i in(1,2,3))if k in months];a=[cp.pos_float(months[k].get("revenue_twd"))for k in ks];ly=[cp.pos_float(months[k].get("revenue_ly_twd"))or cp.pos_float((months.get(f"{int(k[:4]) - 1:04d}{k[4:]}")or{}).get("revenue_twd"))for k in ks];return(sum(a)/sum(ly)-1.0,len(ks))if len(ks)>=2 and None not in a+ly else None
_ae={"UK":("GBP","GBX"),"IL":("ILS","ILA"),"ZA":("ZAR","ZAC")}
_aw={"HARDWARE_SUPPLY_BOTTLENECK":"硬體與供應瓶頸","SOFTWARE_CLOUD_NETWORK":"企業軟體與雲端","BIOTECH_PHARMA_MEDTECH":"生技醫療與製藥","ENERGY_COMMODITY_CYCLICAL":"能源原物料週期","FINANCIAL_EXCHANGE_INFRA":"交易所與金融基建","CONSUMER_BRAND_PLATFORM":"消費品牌與平台"}
_m={}
def _localize_sector(market,raw_sector):
 a=str(raw_sector or "").strip()
 if not _m:
  _m.update((_read_json(LAYERS)or{}).get("sector_zh")or{"":""})
 return f"{MARKET_ZH.get(market, market)}・{_m.get(a.lower(), a)}"
def _af(root,sym):
 st=(cache_doc(root,"cache/universe_prices/latest.json").get("names")or{}).get(sym)if root else None;return(str(st.get("c")or "").strip()or None)if isinstance(st,dict)else None
def _lse_scale_check(market,raw_q_ccy,quote_fx,bars,cut,end,rev_ttm,rev_ttm_usd,gp_ttm,ann_rev,shares_latest,series):
 if market not in _ae:return quote_fx,str(raw_q_ccy),False
 h,j=_ae[market]
 if((e:=[c for b in bars if((d:=_g(b[0]if isinstance(b,(list,tuple))and b else(b.get("date")or b.get("trade_date")if isinstance(b,dict)else None)))is None or d<=cut)and(c:=cp.pos_float(b[4]if len(b)>=6 else b[1])if isinstance(b,(list,tuple))and len(b)>=2 else(cp.pos_float(b.get("close"))if isinstance(b,dict)else None))is not None]),any(b/a>=50.0 or b/a<=0.02 for a,b in zip(e,e[1:])))[-1]:return quote_fx,str(raw_q_ccy),True
 if((i:={str(r.get("currencyCode")or "").strip()for k in(series or{}).values()for r in(k or())if isinstance(r,dict)and r.get("currencyCode")}),((h in i and any(_o.get(c)==h for c in i))or(gp_ttm is not None and rev_ttm>0 and abs(gp_ttm)/rev_ttm>=50.0)or(ann_rev and rev_ttm>0 and abs(cp._day_ord(end)-cp._day_ord(ann_rev[-1][0]))<=400 and(ann_rev[-1][1]/rev_ttm>=50.0 or rev_ttm/ann_rev[-1][1]>=50.0))))[-1]:return quote_fx,str(raw_q_ccy),True
 g,f=str(raw_q_ccy),quote_fx
 if not shares_latest and f and g.upper()==h and e and statistics.median(e[-20:])>500 and 0<rev_ttm_usd<1e9:
  return f*0.01,j,False
 if e and shares_latest and f and rev_ttm_usd>0:
  if((ps:=((e[-1]*shares_latest*f)/rev_ttm_usd)),(((f:=(f*0.01)),(g:=j),(ps:=(ps*0.01)))if(g.upper()==h and ps>=50.0 and 0.05<=ps*0.01<=50.0)else None),(ps>=200.0 or ps<=0.02))[-1]:return f,g,True
 return f,g,False
_flow_fx=lambda pit_conn,report_ccy,end_ord,day,asof,report_fx,fx_rates:(report_fx,("FX_PERIOD_AVERAGE"if str(report_ccy).upper()=="USD"else "FX_SPOT_FALLBACK"))if pit_conn is None or str(report_ccy).upper()=="USD"else(lambda p_end:(fx_v if fx_v is not None else report_fx,basis)if(pair:=flow_avg_fx_usd(pit_conn,report_ccy,date.fromordinal(p_end.toordinal()-364).isoformat(),p_end.isoformat(),asof,fallback=fx_rates))and((fx_v:=pair[0]),(basis:=pair[1]))else(report_fx,"FX_SPOT_FALLBACK"))(date.fromordinal(min(end_ord,day.toordinal())))
def _nonsec_ttm_pack(series,asof,ttm_ends,prev_ends=(),rev_q=()):
 p,ag,an,ak,aj,ac,ao,ai=[_pit_rows(series,k,asof)if series else[]for k in("quarterlyGrossProfit","quarterlyOperatingIncome","quarterlyNetIncome","quarterlyOperatingCashFlow","quarterlyFreeCashFlow","quarterlyCapitalExpenditure","quarterlyInterestExpense","quarterlyStockBasedCompensation")];y,n,ad,h,o,b,l,i=(_ttm_at(q,ttm_ends)if ttm_ends else None for q in(p,ag,an,ak,aj,ac,ao,ai));ap=lambda k:g[-1][1]if series and ttm_ends and(g:=_pit_rows(series,f"annual{k}",asof))and abs(cp._day_ord(ttm_ends[-1])-cp._day_ord(g[-1][0]))<=MAX_ANNUAL_TO_QUARTER_LAG_DAYS else None;w=b;h,b,l,i=(q if q is not None else ap(k)for q,k in((h,"OperatingCashFlow"),(b,"CapitalExpenditure"),(l,"InterestExpense"),(i,"StockBasedCompensation")))
 if o is None and h is not None and b is not None:
  o=h-abs(b)
 c,e,cs,t,u=((_pit_rows(series,f"quarterly{k}",asof)or _pit_rows(series,f"annual{k}",asof))if series else[]for k in("TotalAssets","CashAndCashEquivalents","CashCashEquivalentsAndShortTermInvestments","CurrentDebt","LongTermDebt"));e=e or cs;am,r=dict(rev_q),(ttm_ends[-1]if ttm_ends else None);z=_ttm_at(ac,prev_ends);f=_ttm_at(rev_q,ttm_ends);x=[(d,abs(v))for d,v in(_pit_rows(series,"annualCapitalExpenditure",asof)if series and w is None and b is not None else())if v];z=_year_ago_val(x,x[-1][0])if x else z;ta=c[-1][1]if c else None;r2=next((rev_q[j-3:j+1]for j in range(3,len(rev_q))if len(ttm_ends)==4 and 700<=cp._day_ord(ttm_ends[-1])-cp._day_ord(rev_q[j][0])<=760 and _quarter_gap_ok([d for d,_ in rev_q[j-3:j+1]])),None);ab=_year_ago_val(c,c[-1][0])if c else None;al=_pit_rows(series,"annualTotalRevenue",asof)if series and len(ttm_ends)==4 else[];ah=(_pit_rows(series,"quarterlyStockholdersEquity",asof)or _pit_rows(series,"annualStockholdersEquity",asof))if series else[];aa=lambda back:next((v for d,v in reversed(al)if v>0 and abs(cp._day_ord(ttm_ends[-1])-back-cp._day_ord(d))<=100),None);af=(lambda ar:[g/ar[d]for d,g in _pit_rows(series,"annualGrossProfit",asof)if ar.get(d,0)>0 and(not p or d<p[0][0])])(dict(_pit_rows(series,"annualTotalRevenue",asof)))if series else[];ae={**{k:abs(v)if(v:=_ttm_at(_pit_rows(series,f"quarterly{s}",asof),ttm_ends)if series and ttm_ends else None)is not None else None if(a:=ap(s))is None else abs(a)for k,s in(("buyback_ttm","RepurchaseOfCapitalStock"),("dividends_ttm","CashDividendsPaid"))},"prepayment_yoy":_prepay(series,asof,r,f)[0],"cash_prior":_year_ago_val(e,e[-1][0])if e else None,"short_term_investments":max(0.0,csv-e[-1][1])if e and cs and(csv:=dict(cs).get(e[-1][0]))is not None else None,"revenue_ttm_prior":_ttm_at(rev_q,prev_ends)or aa(365),"revenue_ttm_2y_ago":sum(v for _,v in r2)if r2 else aa(730),"assets_yoy":ta/ab-1.0 if ta and ab and ab>0 else None,"invested_capital":ah[-1][1]+(t[-1][1]if t else 0.0)+(u[-1][1]if u else 0.0)-(e[-1][1]if e else 0.0)if ah else None,"total_assets_avg":0.5*(ta+ab)if ta and ab and ta>0 else ta,"ebit_ttm":n,"gross_profit":y,"gross_profit_prior":_ttm_at(p,prev_ends),"sbc_ttm":i,"sbc_to_revenue":_div(i,f),"interest_expense":l,"interest_income_ttm":qii if(qii:=_ttm_at(_pit_rows(series,"quarterlyInterestIncomeNonOperating",asof)or _pit_rows(series,"quarterlyInterestIncome",asof),ttm_ends)if series and ttm_ends else None)is not None else(aii if(aii:=ap("InterestIncomeNonOperating"))is not None else ap("InterestIncome")),"interest_coverage":None if n is None or not l else n/abs(l),"short_term_debt":t[-1][1]if t else None,"long_term_debt":u[-1][1]if u else None,"gm_history":[*af,*(g/am[d]for d,g in p if am.get(d,0)>0 and(not ttm_ends or d<ttm_ends[-1]))][-20:],"capex_yoy":abs(b)/abs(z)-1.0 if b is not None and z else None,"capex_to_revenue":None if b is None or not f or f<=0 else abs(b)/f};return(p,y,ag,n,ad,h,o,(c[-1][1]if c else None),(e[-1][1]if e else None),_series_yoy(series,"quarterlyOrdinarySharesNumber",asof,a_key="annualOrdinarySharesNumber",min_q=2,end=r),_series_yoy(series,"quarterlyAccountsReceivable",asof,end=r),_series_yoy(series,"quarterlyInventory",asof,end=r),ae)
def erosion_flags(m,flags,q_cfg):c,e,d,g,td,st,lt=(cp.finite_float(m.get(k))for k in("gross_margin_change","interest_coverage","cash","short_term_investments","total_debt","short_term_debt","long_term_debt"));b=td if td is not None else(None if st is None and lt is None else(st or 0.0)+(lt or 0.0));a=e is not None and b is not None and e<float(q_cfg.get("interest_coverage_weak_max",2.0))and(d is None or b>d+(g or 0.0));return[f for f,h in(("MARGIN_ANOMALY",c is not None and c>=float(q_cfg.get("margin_anomaly_gm_jump",0.10))and bool({"INVENTORY_OUTPACING_REVENUE","RECEIVABLES_OUTPACING_REVENUE"}&set(flags))),("INTEREST_COVERAGE_WEAK",a))if h and f not in flags]
_residual_1a=lambda rev_q,ann_rev,min_yoy:((last4:=rev_q[-4:]),((None,None,None)if(len(last4)<4 or not _quarter_gap_ok([d for d,_ in last4])or not(fy:=[a for a in ann_rev if last4[0][0]<=a[0]<last4[-1][0]and a[1]>0]))else(((after:=[v for d,v in last4 if d>fy[-1][0]]),(y_prior:=(fy[-1][1]-sum(v for d,v in last4 if d<=fy[-1][0])))),((None,None,None)if(y_prior<=0 or len(after)<2 or min(after)<=0 or abs(cp._day_ord(last4[-1][0])-cp._day_ord(fy[-1][0])-round(91.25*len(after)))>20)else(sum(after)/y_prior-1.0,None,None)))[-1]))[-1]
def _five_q_annual_bridge(rev_q,ann_rev):
 if len(rev_q)<5 or not _quarter_gap_ok([d for d,_ in rev_q[-5:]]):return None,None,None
 q0,q1,q2,q3,q4=(q5:=rev_q[-5:])
 if any(v<=0 for _,v in q5)or not 330<=cp._day_ord(q4[0])-cp._day_ord(q0[0])<=400:return None,None,None
 f=[(d,float(v))for d,v in ann_rev if v>0];h=q4[1]/q0[1]-1.0
 if ca:=next(((d,v)for d,v in reversed(f)if abs(cp._day_ord(d)-cp._day_ord(q4[0]))<=7),None):
  g,c=ca
  if ap:=next(((d,v)for d,v in reversed(f)if 330<=cp._day_ord(g)-cp._day_ord(d)<=400),None):
   if abs(sum(v for _,v in q5[1:])/c-1.0)>0.05:return None,None,"YTD_NON_MONOTONE_OR_RESTATED"
   a,b=ap[1]-q0[1],sum(v for _,v in q5[1:4]);return(None,None,"YTD_NON_MONOTONE_OR_RESTATED")if(a<=0 or a<0.05*ap[1])else(h,b/a-1.0,None)
 if not(cb:=next(((d,v)for d,v in reversed(f)if abs(cp._day_ord(d)-cp._day_ord(q1[0]))<=7 or abs(cp._day_ord(d)-cp._day_ord(q2[0]))<=7),None)):
  return None,None,None
 g,c=cb;i=q1[0]if abs(cp._day_ord(g)-cp._day_ord(q1[0]))<=7 else q2[0];e=sum(v for d,v in q5 if d<=i);a,b=c-e,sum(v for d,v in q5[1:]if i<d<q4[0]);return(None,None,"YTD_NON_MONOTONE_OR_RESTATED")if(not(0.15*c<=e<=0.92*c)or a<=0 or b<=0 or a<0.08*c)else(h,b/a-1.0,None)
_a6=("TotalRevenue","GrossProfit","OperatingIncome","NetIncome","OperatingCashFlow")
_MEND_CACHE:dict[tuple[str,int],str]={}
_NEAR_BOUNDS:dict[tuple[str,int],tuple[str,str]]={}
def _ax(iso,months,_c=_MEND_CACHE):
 k=(iso[:10],months)
 if(r:=_c.get(k))is not None:return r
 n=int(k[0][:4])*12+int(k[0][5:7])-1+months;y2,m2=n//12,n%12+1
 if len(_c)>=65536:_c.clear()
 _c[k]=a=f"{y2:04d}-{m2:02d}-{cp.calendar.monthrange(y2, m2)[1]:02d}";return a
def _e(have,iso,tol=16,_b=_NEAR_BOUNDS):
 if not have:return None
 s=iso[:10]if type(iso)is str and len(iso)>10 else iso
 if isinstance(have,(list,tuple))and len(have)>3 and type(have[0])is str and type(have[-1])is str and have[0]<=have[-1]:
  bk=(s,tol)
  if(lh:=_b.get(bk))is None:
   t0=cp._day_ord(s)
   if len(_b)>=65536:_b.clear()
   _b[bk]=lh=(date.fromordinal(t0-tol).isoformat(),date.fromordinal(t0+tol).isoformat())
  i=bisect.bisect_left(have,lh[0]);return have[i]if i<len(have)and have[i]<=lh[1]else None
 t=cp._day_ord(s)
 for k in have:
  if abs(cp._day_ord(k)-t)<=tol:return k
 return None
def _identity_fill(q,tot,slots,ok):
 f=q["TotalRevenue"];i=[_e(f,s)for s in slots];c=[s for s,h in zip(slots,i)if h is None];a=tot.get("TotalRevenue")
 if len(c)!=1 or not a or a<=0:
  return{}
 g={}
 for b,d in q.items():
  if b!="TotalRevenue"and _e(d,c[0])is not None:
   continue
  e=[_e(d,s)for s in slots if s!=c[0]]
  if None in e or tot.get(b)is None:
   return{}
  g[b]=tot[b]-sum(d[h]for h in e)
 return{b:(c[0],v)for b,v in g.items()}if ok(g["TotalRevenue"],a)else{}
def _rows_view(series,asof,market=None):
 rm=_bb(series);rm._rc={};f=_pit_rows(rm,"quarterlyTotalRevenue",asof)
 if not f:
  return rm
 c=_pit_rows(rm,"annualTotalRevenue",asof);i=bool(series.get("ytdTotalRevenue_Q3"))
 if not c and not i:
  return rm
 k=dict(f);d=list(k);q:dict[str,dict[str,float]]|None=None;l:dict[str,dict[str,float]]={}
 def ensure_q():
  nonlocal q
  if q is None:
   q={"TotalRevenue":k,**{b:dict(_pit_rows(rm,"quarterly"+b,asof))for b in _a6[1:]}}
  return q
 def run(key,members,slots,ok,rev_tots=None):
  a=rev_tots if rev_tots is not None else dict(_pit_rows(rm,key("TotalRevenue"),asof))
  if not a:return
  j=[e for e in sorted(a)if a[e]>0 and sum(1 for s in slots(e)if _e(d,s)is None)==1]
  if not j:return
  qm=ensure_q();u={"TotalRevenue":a,**{b:dict(_pit_rows(rm,key(b),asof))for b in members if b!="TotalRevenue"}};p={b:sorted(t)for b,t in u.items()};x={b:qm[b]for b in members if qm[b]}
  for e in sorted(a):
   w={b:u[b][h]for b,tk in p.items()if(h:=_e(tk,e))is not None}
   for b,(r,v)in _identity_fill(x,w,slots(e),ok).items():
    qm[b][r]=v
    if b=="TotalRevenue"and r not in d:bisect.insort(d,r)
    l.setdefault(b,{})[r]=v
 if c:
  g=dict(c)
  if _semi_cadence(k,market,g):
   run(lambda b:"annual"+b,_a6,lambda e:[e,_ax(e,-6)],lambda v,a:0.15*a<v<=0.85*a,g)
  else:
   run(lambda b:"annual"+b,_a6,lambda e:[_ax(e,-3*j)for j in range(4)],lambda v,a:0.03*a<=v<=0.70*a,g)
 n=_a6[:4]
 if i and all(_pit_rows(rm,f"ytd{b}_Q3",asof)for b in n):
  run(lambda b:f"ytd{b}_Q3",n,lambda e:[e,_ax(e,-3),_ax(e,-6)],lambda v,a:0.03*a<=v<=0.70*a)
 for b,o in l.items():
  rm._rc["quarterly"+b]=sorted({**dict(_a5(rm,"quarterly"+b)),**o}.items())
 return rm
def _wk_norm(y,o,t):
 if y is None or t<5:
  return y
 dt,da=o[t]-o[t-1],o[t-4]-o[t-5];return(1.0+y)*da/dt-1.0 if 340<=o[t]-o[t-4]<=390 and 75<=dt<=110 and 75<=da<=110 and abs(dt-da)>=5 else y
def _bj(rows,end):
 t=cp._day_ord(end);a=[d for d,v in rows if v>0 and 330<=t-cp._day_ord(d)<=400];return a[-1]if a else None
def _ar(series,asof,key):
 rq=[(d,v)for d,v in _pit_rows(series,"quarterlyTotalRevenue",asof)if v>0];xd=dict(_pit_rows(series,key,asof))
 for e,_ in reversed(rq[-3:]):
  a=_bj(rq,e)
  if a and e in xd and a in xd:
   return e,a,xd,dict(rq)
 return None
def _paired_gm_chg(series,asof):
 m=_ar(series,asof,"quarterlyGrossProfit")
 if not m:return None
 e,a,gd,rd=m;cd=dict(_pit_rows(series,"quarterlyCostOfRevenue",asof));return None if cp.is_synthetic_full_gm(gd[e],rd[e],(cd.get(e)or 0)>0)or cp.is_synthetic_full_gm(gd[a],rd[a],(cd.get(a)or 0)>0)else gd[e]/rd[e]-gd[a]/rd[a]
def _op_pair(series,asof,oi_ttm,p_oi,rev_ttm,p_rev,ex=None):
 m=None if(p_rev and p_oi is not None)or not series else _ar(series,asof,"quarterlyOperatingIncome")
 if not m:
  return oi_ttm,p_oi,rev_ttm,p_rev
 e,a,od,rd=m
 if ex is not None:
  gd=dict(_pit_rows(series,"quarterlyGrossProfit",asof));ex.update(gross_profit=gd.get(e),gross_profit_prior=gd.get(a))
 return od[e],od[a],rd[e],rd[a]
def _parity_pack(series,asof,ttm_ends,prev_ends,rev_q,yoy):
 b=list(_nonsec_ttm_pack(series,asof,ttm_ends,prev_ends,rev_q))
 if not series:
  return tuple(b)
 sh=_pit_rows(series,"quarterlyOrdinarySharesNumber",asof)
 if b[9]is None and sh and sh[-1][1]>0:
  t=cp._day_ord(sh[-1][0]);c=[v for d,v in sh if v>0 and 330<=t-cp._day_ord(d)<=470];b[9]=sh[-1][1]/c[-1]-1.0 if c else None
 for i,f in((10,"quarterlyAccountsReceivable"),(11,"quarterlyInventory")):
  m=None if b[i]is not None else _ar(series,asof,f)
  if m and m[2][m[0]]>0 and m[2][m[1]]>0:
   e,a,xd,rd=m;b[i]=xd[e]/xd[a]*((1.0+yoy)/(rd[e]/rd[a])if yoy is not None else 1.0)-1.0
 return tuple(b)
def _gw_pack(series,asof,end,total_assets,gm_chg,pq,inc,gwx):
 d=[]
 for b in("Goodwill","OtherIntangibleAssets"):
  a=(_pit_rows(series,"quarterly"+b,asof)or _pit_rows(series,"annual"+b,asof))if series else[];a=a if a and end and abs(cp._day_ord(end)-cp._day_ord(a[-1][0]))<=MAX_ANNUAL_TO_QUARTER_LAG_DAYS else[];f=_year_ago_val(a,a[-1][0])if a else None;d.append((a[-1][1]if a else None,a[-1][1]-f if f is not None else None))
 (gw,e),(_,g)=d;c=pq[0]is not None and pq[1]is not None and pq[2]and pq[3]and pq[0]/pq[2]<pq[1]/pq[3];h=bool(gw and gw>0 and((total_assets and total_assets>0 and gw/total_assets>gwx)or(e is not None and inc and inc>0 and e/inc>gwx)));return e,g,h and((gm_chg is not None and gm_chg<0)or bool(c))
def _u(rev_q,ann_rev):
 a=[i for i in range(1,len(ann_rev))if 340<=cp._day_ord(ann_rev[i][0])-cp._day_ord(ann_rev[i-1][0])<=390 and ann_rev[i][1]>0 and ann_rev[i-1][1]>0];return ann_rev[max((i for i in a if rev_q and ann_rev[i][0]<=rev_q[-1][0]),default=a[-1])][0]if a else None
def _audited_residual_bridge(rev_q,ann_rev,min_yoy):
 j=[i for i in range(1,len(ann_rev))if 340<=cp._day_ord(ann_rev[i][0])-cp._day_ord(ann_rev[i-1][0])<=390 and ann_rev[i][1]>0 and ann_rev[i-1][1]>0]
 if not j:return _residual_1a(rev_q,ann_rev,min_yoy)
 if len(rev_q)<4 or not _quarter_gap_ok([d for d,_ in rev_q[-4:]]):return None,None,"QUARTER_FEED_GAP"
 f=rev_q[-4:];u=max((i for i in j if ann_rev[i][0]<=f[-1][0]),default=j[-1]);h,c=ann_rev[u];n=ann_rev[u-1][1];o,t=[q for q in f if q[0]>h],[q for q in f if q[0]<=h];k=len(o)
 if k==0:return None,None,"TTM_OVERLAP_DOUBLE_COUNT"
 if k==4 or abs((cp._day_ord(f[-1][0])-cp._day_ord(h))-round(91.25*k))>20:return None,None,"FISCAL_CALENDAR_MISMATCH"
 l,a=sum(v for _,v in t),sum(v for _,v in o);e,p=c-l,a+l
 if e<=0 or a<=0:return None,None,"YTD_NON_MONOTONE_OR_RESTATED"
 b=c/n-1.0
 if k in(2,3):return a/e-1.0,b,None
 if max(v for _,v in f)/p>0.55:return None,None,"SEASONALITY_ALIENATION"
 r,g=a/e-1.0,p/c-1.0;return(g,b,None)if(p>c>n and r>=min_yoy and g>=min_yoy and b>=min_yoy)else(g,b,"YOY_NOT_CONFIRMED_2Q")
def deflate_fx_growth(yoy,end_ord,span_days,flow_fx_fn):
 if yoy is None or end_ord is None:return yoy
 eo=end_ord if type(end_ord)is int else end_ord.toordinal()if isinstance(end_ord,date)else cp._day_ord(str(end_ord)[:10]);r1,r0=flow_fx_fn(eo),flow_fx_fn(eo-int(span_days));f1,f0=(r1[0]if isinstance(r1,tuple)else r1),(r0[0]if isinstance(r0,tuple)else r0);a=max(0.0,-math.log(max(1e-6,f1/f0)))if(f1 and f0 and f1/f0>0)else 0.0;return(1.0+yoy)*(f1/f0)**min(1.0,(a-0.20)/0.20)-1.0 if a>0.20 else yoy
def _ccy_guard(series,asof=None):
 b=("quarterlyTotalRevenue","annualTotalRevenue","trailingOperatingRevenue","trailingTotalRevenue");f=[[r for r in series.get(k)or()if isinstance(r,dict)and r.get("currencyCode")and(not asof or str(r.get("asOfDate"))[:10]<=asof)]for k in b]if series else[];d={str(r["currencyCode"]).upper()for k in(b if series else())for r in series.get(k)or()if isinstance(r,dict)and r.get("currencyCode")};a={str(r["currencyCode"]).upper()for e in f for r in e}
 if len(d)<2 or not a:
  return series,(next(iter(a),None)or(nsf.currency(series)if series else None)),False
 c=str(max(next(h for h in f if h),key=lambda r:str(r.get("asOfDate")))["currencyCode"]).upper();g=lambda r:not(isinstance(r,dict)and r.get("currencyCode"))or str(r["currencyCode"]).upper()==c;return{k:[r for r in v if g(r)]if isinstance(v,list)else v for k,v in series.items()},c,len(a)>1
def _bc(series,asof):
 if not series:
  return None
 e=(date.fromisoformat(asof)-timedelta(days=90)).isoformat();tr=[r for r in _pit_rows(series,"trailingOperatingRevenue",e)or _pit_rows(series,"trailingTotalRevenue",e)if r[1]>0];c=[r for r in _pit_rows(series,"annualTotalRevenue",asof)if r[1]>0]
 if not tr or not c:
  return None
 (b,t),(a,a0)=tr[-1],c[-1];a1=next((v for d,v in reversed(c)if 330<=cp._day_ord(a)-cp._day_ord(d)<=400),None)
 if a1 is None or not 140<=cp._day_ord(b)-cp._day_ord(a)<=225:
  return None
 return b,t,t/a0-1.0,a0/a1-1.0,a,a0
def _prepay(series,asof,end=None,rev_ttm=None):
 for p in("quarterly","annual")if series else():
  c=dict(_pit_rows(series,p+"CurrentDeferredRevenue",asof)or _pit_rows(series,p+"DeferredRevenue",asof))
  if c:
   nc=dict(_pit_rows(series,p+"NonCurrentDeferredRevenue",asof));a=sorted((d,v+nc.get(d,0.0))for d,v in c.items());b=_year_ago_val(a,a[-1][0])
   if(end and abs(cp._day_ord(end)-cp._day_ord(a[-1][0]))>200)or(rev_ttm and rev_ttm>0 and max(a[-1][1],b or 0.0)<0.01*rev_ttm):
    return None,None
   return(a[-1][1]/b-1.0 if b and b>0 and a[-1][1]>0 else None),a[-1][1]
 return None,None
_BONUS_RATIOS=(1.1,1.15,1.2,1.25,1.3,2.5,0.125,0.05)
def _px_ratio(inp,sym,d0,d1):
 """Discrete split product kappa_px across consecutive bars in [at(d0)..at(d1)]; steps in (0.80, 1.25) are dividend-aliased and ignored."""
 b=cp.try_call(lambda:inp.bars(sym),None)if hasattr(inp,"bars")else None
 if not b:return None
 c0,c1=int(str(d0).replace("-","")[:8]),int(str(d1).replace("-","")[:8]);s=[x for x in(b if getattr(b,"_sorted_ok",False)else sorted(b,key=lambda x:x[0]))if len(x)>=3 and cp.pos_float(x[1])and cp.pos_float(x[2])]
 i0=(_fast_bisect_bars(s,c0)-1)if s else-1;i1=(_fast_bisect_bars(s,c1)-1)if s else-1
 if i0<0 or i1<=i0:return None
 p,hit=1.0,False
 for a,c in zip(s[i0:i1],s[i0+1:i1+1]):
  r=(c[1]/a[1])/(c[2]/a[2])
  if r<=0.80+1e-9 or r>=1.25-1e-9:p*=r;hit=True
 return p if hit else None
def _split_relief(sym,day,inp,series,asof,ttm_ends,sh,sy):
 t=cp._day_ord(sh[-1][0])if sh else 0;a=next((d for d,v in reversed(sh)if v>0 and 330<=t-cp._day_ord(d)<=470),None)
 if sy is None or a is None:
  return sy,None
 k,r,lo,hi,fn=1.0+sy,1.0,int(a.replace("-","")),int(sh[-1][0].replace("-","")),getattr(inp,"split_events",None)
 try:
  c=fn(sym,asof)if callable(fn)else()
 except TypeError:
  c=fn(sym)
 for ev in c or():
  d=int(str(ev[0]).replace("-","")[:8])
  if lo<d<=hi and d<=int(asof.replace("-","")):
   r*=ev[1]/ev[2]if len(ev)>2 else ev[1]
 if r>1.0 and abs(k/r-1.0)<=0.25:
  return k/r-1.0,"STOCK_SPLIT_ADJUSTED"
 if r<1.0 and k<1.0 and k/r>=0.75:
  return k/r-1.0,"REVERSE_SPLIT_ADJUSTED"
 b=_ttm_at(_pit_rows(series,"quarterlyIssuanceOfCapitalStock",asof),ttm_ends)if ttm_ends else None;ia=_pit_rows(series,"annualIssuanceOfCapitalStock",asof);b=b if b is not None or not ia else ia[-1][1];eq=_pit_rows(series,"quarterlyStockholdersEquity",asof)or _pit_rows(series,"annualStockholdersEquity",asof);e0=_year_ago_val(eq,eq[-1][0])if eq else None;px=_px_ratio(inp,sym,a,sh[-1][0])
 # Theorem 65: discrete split steps (px<=0.80 or px>=1.25) calibrate share growth without cash-dividend aliasing
 if px is not None and((px<=0.80+1e-9 and k>=1.20 and not(0.55<px and b is not None and e0 and b>0.05*max(1.0,e0)))or(px>=1.25-1e-9 and k<=0.84)):
  return k*px-1.0,"STOCK_SPLIT_ADJUSTED"if px<1.0 else "REVERSE_SPLIT_ADJUSTED"
 if not((k>=1.10 and any(abs(k*q/p-1.0)<=0.025 for p in range(2,21)for q in range(1,min(p,11))))or(px is None and(k>=1.10 or k<=0.84)and any(abs(k/x-1.0)<=0.025 for x in _BONUS_RATIOS))):
  return sy,None
 if b is not None and e0 and abs(b)<=0.01*max(1.0,e0)and abs(eq[-1][1]/e0-1.0)<=0.35:
  return None,"SHARE_COUNT_PRO_RATA_SUSPECT"
 return sy,None
def evaluate_global_symbol(symbol,series,day,inp,*,tw_row=None,nonus_basis=None,m_out=None):
 import dynamic_pool as dp;cfg,q_cfg,asof,cut,sym=inp.cfg,inp.cfg["quality"],day.isoformat(),day.year*10000+day.month*100+day.day,str(symbol).upper();market,roster_meta,rot_sub,layer_info,fb=market_code_of(sym),_dattr(inp,"global_identity").get(sym)or{},_dattr(inp,"rotation_subindustries").get(sym),_dattr(inp,"static_layers").get(sym),_dattr(inp,"fallback_names");tw_sec=str((tw_row or{}).get("sector")or "").strip();tw_sec=f"{tw_sec} {roster_meta['sector']}"if tw_sec in("其他業","其他")and roster_meta.get("sector")else tw_sec;layer,industry,phase=(rot_sub[0]if rot_sub else(layer_info[0]if layer_info else None)),(rot_sub[1]if rot_sub else(tw_sec or(layer_info[1]if layer_info else _localize_sector(market,roster_meta["sector"])if roster_meta.get("sector")else f"{MARKET_ZH.get(market, market)}市場標的"))),_dattr(inp,"phases").get(sym);layer_ev,name,basis_ccy=("SUBINDUSTRY_MAPPED"if(rot_sub or tw_sec or layer)else "FUNDAMENTAL_SCREENED"),(tw_row or{}).get("name")or roster_meta.get("name")or fb.get(sym)or "",(nonus_basis.get("currency")if isinstance(nonus_basis,dict)else None);(basis_ccy:=ops[0][0].get("unit"))if(isinstance(nonus_basis,dict)and not basis_ccy and isinstance(ops:=nonus_basis.get("operands"),list)and ops and isinstance(ops[0],list)and ops[0]and isinstance(ops[0][0],dict))else None;series,series_ccy,mixed=_ccy_guard(series,asof);report_ccy=series_ccy or basis_ccy or roster_meta.get("currency")or MARKET_TO_CCY.get(market,"USD");fx_rates,pit_conn=_dattr(inp,"fx_rates",{"USD":1.0}),getattr(inp,"_conn",None)or(c if isinstance(c:=getattr(inp,"global_pit",None),sqlite3.Connection)else None)
 if((memo:=(inp.fx_memo if isinstance(inp,_av)else getattr(inp,"__dict__",{}).setdefault("_fx_memo",{}).setdefault(asof,{})if hasattr(inp,"__dict__")else{})),(fx_get:=(lambda ccy:1.0 if str(ccy).upper()=="USD"else memo[ccy]if ccy in memo else memo.setdefault(ccy,spot_fx_usd(pit_conn,ccy,asof,fallback=fx_rates)[0]if pit_conn is not None else fx_usd(ccy,fx_rates)))),(flow_fx:=(lambda e_ord:memo[k]if(k:=(report_ccy,e_ord))in memo else memo.setdefault(k,_flow_fx(pit_conn,report_ccy,e_ord,day,asof,report_fx,fx_rates)))),((report_fx:=fx_get(report_ccy)),(raw_quote_ccy:=_dattr(inp,"price_currencies").get(sym)or _af(getattr(inp,"root",None),sym)or{"USD":"USD","EUR":"EUR"}.get(str(roster_meta.get("currency")or "").strip().upper())or MARKET_QUOTE_CCY.get(market,str(report_ccy)))),((quote_fx:=fx_get(raw_quote_ccy)),(sic:=(roster_meta.get("sic")or(tw_row or{}).get("sic")or _adr_sic(inp,sym)))),(base:={"symbol":sym,"cik":None,"name":str(name).strip(),"market":market,"currency":str(report_ccy).upper(),"quote_currency":str(raw_quote_ccy),"fx_usd_per_unit":report_fx,"flow_fx_usd_per_unit":report_fx,"fx_basis":"FX_SPOT_FALLBACK","sic":sic,"sic_group":str(sic)[:2]if sic else None,"layer":layer,"layer_evidence":layer_ev,"industry":industry,"score":0.0,"basis":"NO_REVENUE_BASIS","eligible":False,"exit_reason":None,"flags":[],"equity_capture":"NONE","phase":phase,"yoy":None,"quarter":None,"ready":True,"wait_reason":None,"why_zh":"","shares_yoy":None,"gross_margin":None,"revenue_ttm_usd":None,"serenity_audit":None}),(report_fx is None))[-1]:return{**base,"exit_reason":"NO_FX_RATE"}
 if market=="DE"and str(report_ccy).upper()!="EUR"and not re.search(r"\bEO\b",str(roster_meta.get("name")or name)):return{**base,"exit_reason":"UNSPONSORED_SECONDARY_LISTING"}
 st=exchange_st_status(sym,name,*(roster_meta.get(k)for k in("name","name_zh","native_name")))if abs((_today()-day).days)<=14 else None
 if st=="DELIST":return{**base,"exit_reason":"DELISTING_OR_DEREGISTRATION","flags":["EXCHANGE_ST_DELIST_RISK"]}
 st_warn=(["EXCHANGE_ST_WARNING"]if st else[])+(["CURRENCY_MIXED_SERIES"]if mixed else[])
 if(((a_txt:=(f"{industry} {layer or ''}".strip()+(f" {name}".rstrip()if not(rot_sub or tw_sec or layer_info or roster_meta.get("sector"))else "")+(f" {osec}"if(osec:=tw_sec or str(roster_meta.get("sector")or ""))and osec not in industry else ""))),(series:=(_rows_view(series,asof,market)if series else series))),(rev_map:={d:v for d,v in(_pit_rows(series,"quarterlyTotalRevenue",asof)if series else())if v>0}),([rev_map.__setitem__(end_s,float(val))for rq in nonus_basis.get("revenue_quarters")or()if cp.parse_iso_day(end_s:=str(rq.get("end")or ""))and end_s<=asof and _pos_finite(val:=rq.get("revenue"))and end_s not in rev_map]if isinstance(nonus_basis,dict)and(not series_ccy or not basis_ccy or str(basis_ccy).upper()==str(series_ccy).upper())else None),((rev_q:=sorted(rev_map.items())),(ann_rev:=_pit_rows(series,"annualTotalRevenue",asof)if series else[]),(cision_y:=_cision_yoy(inp,sym,asof))),(len(rev_q)<2 and not ann_rev and cision_y is None))[-1]:return{**base,"exit_reason":"INSUFFICIENT_QUARTER_HISTORY","ready":False,"wait_reason":"COLD_START_NO_GLOBAL_HISTORY"}
 if((last4_ends:=([d for d,_ in rev_q[-4:]]if len(rev_q)>=4 else[])),(q_ok:=(len(rev_q)>=4 and _quarter_gap_ok(last4_ends))),(semi_ok:=((not q_ok)and len(rev_q)>=4 and _semi_gap_ok(last4_ends)and _semi_cadence(dict(rev_q),market,dict(ann_rev)))),(sb:=None if q_ok else _bc(series,asof)),(not q_ok and not semi_ok and not sb))[-1]:end,cur_v=(rev_q[-1][0]if rev_q else(ann_rev[-1][0]if ann_rev else None)),(rev_q[-1][1]if rev_q else None);ago_v=_year_ago_val(rev_q,end)if rev_q and end else None;yoy=(cur_v/ago_v-1.0)if cur_v is not None and ago_v and ago_v>0 else cision_y;yoy=(ann_rev[-1][1]/a_prev-1.0)if yoy is None and len(ann_rev)>=2 and(a_prev:=_year_ago_val(ann_rev,ann_rev[-1][0]))and ann_rev[-1][1]>0 else yoy;q_last_d,afresh=(cp.parse_iso_day(rev_q[-1][0])if rev_q else None),lambda r,qd:bool(r and(ad:=cp.parse_iso_day(r[-1][0]))is not None and(day-ad).days<=MAX_ANNUAL_PROXY_AGE_DAYS and(qd is None or(qd-ad).days<=MAX_ANNUAL_TO_QUARTER_LAG_DAYS));ann_fresh=afresh(ann_rev,q_last_d);rev_ttm=ann_rev[-1][1]if ann_fresh else None;end_d=cp.parse_iso_day(end)or(cp.parse_iso_day(ann_rev[-1][0])if ann_rev else None)or day;eff_flow_fx,fx_basis=flow_fx(end_d.toordinal());rev_ttm_usd=rev_ttm*eff_flow_fx if rev_ttm is not None else None;gp_q,gp_a=(_pit_rows(series,"quarterlyGrossProfit",asof)if series else[]),(_pit_rows(series,"annualGrossProfit",asof)if series else[]);gp_a_fresh=afresh(gp_a,q_last_d);same_gp=bool(gp_q and end and gp_q[-1][0]==end);gp_latest,rev_den=(gp_q[-1][1]if same_gp else(gp_a[-1][1]if gp_a_fresh else(gp_q[-1][1]if gp_q else None))),(cur_v if same_gp and cur_v else(rev_ttm if gp_a_fresh else cur_v));gm,shares_yoy=((gp_latest/rev_den)if gp_latest is not None and rev_den and rev_den>0 else None),_series_yoy(series,"quarterlyOrdinarySharesNumber",asof,a_key="annualOrdinarySharesNumber",min_q=2);metrics={"revenue_yoy":yoy,"revenue_yoy_prev":None,"gross_margin":gm,"gross_margin_change":None,"shares_yoy":shares_yoy};eq_sev,eq_flags=dp.equity_capture_severity(metrics,None,False,inp.limits,cfg);dil_lim=float(_dattr(inp,"limits").get(cfg["gates"]["dilution_pct_policy_key"],20.0));_,_,b_partial_err=_audited_residual_bridge(rev_q,ann_rev,q_cfg["yoy_confirm_min"]);blocker=("DILUTION_BLOCK"if shares_yoy is not None and shares_yoy*100>=dil_lim else "REVENUE_TTM_BELOW_MIN"if rev_ttm_usd is not None and rev_ttm_usd<q_cfg["revenue_ttm_min_usd"]else "GROSS_PROFIT_NONPOSITIVE"if gp_latest is not None and gp_latest*eff_flow_fx<=float(q_cfg.get("gross_profit_min_usd",0.0))else b_partial_err if b_partial_err and rev_q else "YOY_NOT_CONFIRMED_2Q"if yoy is not None and yoy<q_cfg["yoy_confirm_min"]else "INSUFFICIENT_QUARTER_HISTORY"if len(rev_q)<4 else "PERIOD_LENGTH_MISMATCH");wait="COLD_START_NO_GLOBAL_HISTORY"if blocker=="INSUFFICIENT_QUARTER_HISTORY"and len(rev_q)<4 else None;flags=[*eq_flags,*(("QUARTER_GAP_DETECTED",)if len(rev_q)>=4 else("PARTIAL_QUARTER_FEED",)),*(("STALE_ANNUAL_PROXY",)if(ann_rev and not ann_fresh)else(("ANNUAL_REVENUE_PROXY",)if rev_ttm is not None else())),"PARTIAL_BASIS"];base.update(basis="PARTIAL"if yoy is not None else "NO_REVENUE_BASIS",yoy=yoy,quarter=end,flags=flags,equity_capture=eq_sev,exit_reason=blocker,ready=wait is None,wait_reason=wait,flow_fx_usd_per_unit=eff_flow_fx,fx_basis=fx_basis,shares_yoy=None if shares_yoy is None else round(shares_yoy,4),gross_margin=None if gm is None else round(gm,4),why_zh=_global_why_zh(market,str(report_ccy).upper(),metrics,0.0,flags)if yoy is not None else f"{MARKET_ZH.get(market, market)}（{report_ccy}）季度財報缺漏，未能通過 Serenity 連續檢核");base["archetype"]=None if(cls0:=sa.classify_archetype(sym,sic,a_txt,metrics))["basis"]=="DEFAULT"else cls0["archetype"];base["industry"]=f"{MARKET_ZH.get(market, market)}・{_aw[ar]}"if(ar:=base["archetype"])and base["industry"].endswith("市場標的")else base["industry"];finish_row(base,metrics,[*flags,*st_warn],cfg,None,rev_ttm_usd);return base
 load_bars=lambda:inp.bars(sym)if hasattr(inp,"bars")else[];bars,flags,tw_confirmed,bridge_blocker=(load_bars()if market in _ae else None),(["SEMI_ANNUAL_2H_BASIS"]if semi_ok else[]),False,None
 if semi_ok:
  ttm_ends,prev_ttm_ends,end,rev_ttm,rev_basis_tag=last4_ends[-2:],last4_ends[-4:-2],last4_ends[-1],rev_q[-1][1]+rev_q[-2][1],"SEMI_ANNUAL_2H_BASIS";ago_rev=rev_q[-3][1]if rev_q[-3][1]>0 else None;yoy,yoy_prev=(rev_q[-1][1]/ago_rev-1.0 if ago_rev else None),(rev_q[-2][1]/rev_q[-4][1]-1.0 if rev_q[-4][1]>0 else None)
 elif q_ok:
  p4=[d for d,_ in rev_q[-8:-4]]if len(rev_q)>=8 else[];ttm_ends,prev_ttm_ends,end,rev_ttm,rev_basis_tag=last4_ends,(p4 if len(p4)==4 and _quarter_gap_ok(p4)else[]),last4_ends[-1],sum(v for _,v in rev_q[-4:]),"QUARTERLY";ago_rev,prev_ago=_year_ago_val(rev_q,end),_year_ago_val(rev_q,rev_q[-2][0]);yoy,yoy_prev=(rev_q[-1][1]/ago_rev-1.0 if ago_rev and ago_rev>0 else None),(rev_q[-2][1]/prev_ago-1.0 if prev_ago and prev_ago>0 else None);o=[cp._day_ord(d)for d,_ in rev_q];yoy,yoy_prev=_wk_norm(yoy,o,len(o)-1),_wk_norm(yoy_prev,o,len(o)-2)
 else:
  ttm_ends,prev_ttm_ends,(end,rev_ttm),yoy,yoy_prev,ago_rev,rev_basis_tag=[],[],sb[:2],None,None,None,"SEMI_TTM_BRIDGE"
 if market=="TW"and yoy is not None and(g_tw_3m:=_ak(sym,day,end,rev_q,tw_row,inp))is not None:
  yoy_prev,yoy,tw_confirmed,rev_basis_tag=yoy,0.70*g_tw_3m+0.30*yoy,True,"TW_MONTHLY_HYBRID";flags+=["TW_OFFICIAL_MONTHLY_CONFIRM","TW_MONTHLY_3M_BRIDGE"]
 elif market=="TW"and yoy is not None and yoy_prev is None and(qtd:=_bg(_ad(sym,day,tw_row,inp),end)):
  w=0.70*qtd[1]/3.0;yoy_prev,yoy,tw_confirmed,rev_basis_tag=yoy,w*qtd[0]+(1.0-w)*yoy,True,"TW_MONTHLY_HYBRID";flags+=["TW_OFFICIAL_MONTHLY_CONFIRM","TW_MONTHLY_QTD_BRIDGE"]
 b_prev_end=None
 if q_ok and(yoy is None or yoy_prev is None):
  bg,bg_prev,b_err=_five_q_annual_bridge(rev_q,ann_rev)
  if(bg,bg_prev,b_err)!=(None,None,None):
   b_prev_end=rev_q[-2][0]if len(rev_q)>=2 else None
  else:
   bg,bg_prev,b_err=_audited_residual_bridge(rev_q,ann_rev,q_cfg["yoy_confirm_min"]);b_prev_end=_u(rev_q,ann_rev)
  if b_err in("TTM_OVERLAP_DOUBLE_COUNT","FISCAL_CALENDAR_MISMATCH","YTD_NON_MONOTONE_OR_RESTATED","SEASONALITY_ALIENATION"):
   bridge_blocker=b_err
  elif bg is not None and bg_prev is not None:
   if yoy_prev is None:
    yoy_prev,rev_basis_tag,bridge_blocker=bg_prev,"AUDITED_RESIDUAL_BRIDGE",b_err
   yoy=bg if yoy is None else yoy;flags.append("NONUS_AUDITED_RESIDUAL_BRIDGE")
 if sb and(yoy is None or yoy_prev is None):
  yoy,yoy_prev,end=(sb[2]if yoy is None else yoy),(sb[3]if yoy_prev is None else yoy_prev),max(end,sb[0]);flags.append("SEMI_TTM_BRIDGE")
 end_dt_ord=cp._day_ord(end);eff_flow_fx,fx_basis=flow_fx(end_dt_ord)
 if str(report_ccy).upper()!="USD"and pit_conn is not None and(yoy is not None or yoy_prev is not None):
  prev_end_ord=cp._day_ord(b_prev_end)if(rev_basis_tag=="AUDITED_RESIDUAL_BRIDGE"and b_prev_end)else(end_dt_ord if tw_confirmed else(cp._day_ord(sb[4])if(rev_basis_tag=="SEMI_TTM_BRIDGE"and sb)else(cp._day_ord(rev_q[-2][0])if len(rev_q)>=2 else end_dt_ord-(182 if semi_ok or rev_basis_tag=="SEMI_TTM_BRIDGE"else 365))));y0,yp0=yoy,yoy_prev;yoy=deflate_fx_growth(yoy,end_dt_ord,365,flow_fx);yoy_prev=deflate_fx_growth(yoy_prev,prev_end_ord,365,flow_fx)
  if yoy!=y0 or yoy_prev!=yp0:
   flags.append("FX_DEVALUATION_DEFLATED")
 stale,rev_ttm_usd,cur_rev,rev_q_equiv=day.toordinal()-end_dt_ord>FRESH_QUARTER_DAYS,rev_ttm*eff_flow_fx,(rev_q[-1][1]if rev_q else rev_ttm),rev_ttm/4.0;f_fresh,cadence_kind,overdue_days=statutory_freshness(sorted({end,*(d for d,_ in rev_q)}),market,day,basis="SEMI_ANNUAL_2H_BASIS"if semi_ok or rev_basis_tag=="SEMI_TTM_BRIDGE"else("TW_MONTHLY_HYBRID"if tw_confirmed else None));gp_q,gp_ttm,oi_q,oi_ttm,ni_ttm,cfo_ttm,fcf_ttm,total_assets,cash_val,shares_yoy,ar_yoy,inv_yoy,extras=_parity_pack(series,asof,ttm_ends,prev_ttm_ends,rev_q,yoy)
 if rev_basis_tag=="SEMI_TTM_BRIDGE":
  tr=lambda k,v:v if v is not None else dict(_pit_rows(series,"trailing"+k,asof)).get(end);gp_ttm,oi_ttm,ni_ttm,cfo_ttm,fcf_ttm=tr("GrossProfit",gp_ttm),tr("OperatingIncome",oi_ttm),tr("NetIncome",ni_ttm),tr("OperatingCashFlow",cfo_ttm),tr("FreeCashFlow",fcf_ttm)
 q_ttm=lambda k:_ttm_at(_pit_rows(series,"quarterly"+k,asof),ttm_ends)if series and ttm_ends else None;nid=q_ttm("NetIncomeDiscontinuousOperations")
 if nid is None and ni_ttm is not None and(nic:=q_ttm("NetIncomeContinuousOperations"))is not None:
  nid=ni_ttm-nic
 if nid and nid>0 and ni_ttm is not None:
  cfo_c=q_ttm("CashFlowFromContinuingOperatingActivities");ni_ttm,cfo_ttm=ni_ttm-nid,cfo_ttm if cfo_c is None else cfo_c;flags.append("SLOAN_CONTINUING_OPS_BASIS")
 sh_rows=(_pit_rows(series,"quarterlyOrdinarySharesNumber",asof)or _pit_rows(series,"annualOrdinarySharesNumber",asof))if series else[];shares_yoy,sy_flag=_split_relief(sym,day,inp,series,asof,ttm_ends,sh_rows,shares_yoy);flags+=[sy_flag]if sy_flag else[];gm,gp_cur,gp_ago=(gp_ttm/rev_ttm if gp_ttm is not None and rev_ttm>0 else None),dict(gp_q).get(end),_year_ago_val(gp_q,end);cor_q=dict(_pit_rows(series,"quarterlyCostOfRevenue",asof))if series else{};cor_a=dict(_pit_rows(series,"annualCostOfRevenue",asof))if series else{};has_cost_ttm=bool((ttm_ends and all((cor_q.get(e)or 0)>0 for e in ttm_ends))or(end in cor_a and cor_a[end]>0)or(cor_q.get(end)or 0)>0);cogs_gap=cp.is_synthetic_full_gm(gp_ttm,rev_ttm,has_cost_ttm);gm=None if cogs_gap else gm
 if cogs_gap:
  gp_cur=extras["gross_profit"]=extras["gross_profit_prior"]=None;extras["gm_history"]=[g for g in(extras.get("gm_history")or())if 0<g<0.985]
 gm_chg=((gp_cur/cur_rev-gp_ago/ago_rev)if not cogs_gap and gp_cur is not None and gp_ago is not None and cur_rev>0 and ago_rev and ago_rev>0 else(None if cogs_gap else _paired_gm_chg(series,asof)))
 if gm_chg is None and gm is not None and rev_basis_tag=="SEMI_TTM_BRIDGE"and(gp_a:=dict(_pit_rows(series,"annualGrossProfit",asof)).get(sb[4]))is not None:
  gm_chg=gm-gp_a/sb[5]
 quote_fx,adj_q_ccy,scale_quarantine=_lse_scale_check(market,raw_quote_ccy,quote_fx,bars,cut,end,rev_ttm,rev_ttm_usd,gp_ttm,ann_rev,sh_rows[-1][1]if sh_rows else None,series);p_rev=sum(v for k,v in rev_q if k in set(prev_ttm_ends))if prev_ttm_ends else None;pq=_op_pair(series,asof,oi_ttm,_ttm_at(oi_q,prev_ttm_ends)if prev_ttm_ends else None,rev_ttm,p_rev,None if cogs_gap else extras);gwp=_gw_pack(series,asof,end,total_assets,gm_chg,pq,None if extras.get("revenue_ttm_prior")is None else rev_ttm-extras["revenue_ttm_prior"],float(q_cfg.get("goodwill_bloat_ratio",0.45)));y_min,(i_y,i_p,i_acc,i_gm)=q_cfg["yoy_confirm_min"],q_cfg.get("inflection_bridge_min")or(9.0,9.0,9.0,9.0);y_fail=yoy is None or yoy_prev is None or yoy<y_min or yoy_prev<y_min;ml_v=gm_chg if gm_chg is not None else(pq[0]/pq[2]-pq[1]/pq[3]if pq[0]is not None and pq[1]is not None and pq[2]and pq[3]and pq[2]>0 and pq[3]>0 else 0.0);infl=y_fail and rev_basis_tag in("QUARTERLY","AUDITED_RESIDUAL_BRIDGE","TW_MONTHLY_HYBRID")and yoy is not None and yoy_prev is not None and ml_v>=i_gm and((fcf_ttm or 0.0)>0 or(oi_ttm or 0.0)>0 or(cfo_ttm or 0.0)>0)and((yoy>=i_y and yoy_prev>=i_p and yoy-yoy_prev>=i_acc)or(yoy>=0.75 and yoy_prev>=-0.35 and yoy-yoy_prev>=0.60 and gm is not None and gm>=0.35))and sa.classify_archetype(sym,sic,a_txt,{"gross_margin":gm,"capex_to_revenue":extras.get("capex_to_revenue"),"inventory_yoy":inv_yoy})["archetype"]!="ENERGY_COMMODITY_CYCLICAL";fin_txt,(pp_yoy,pp_bal)=f"{industry} {roster_meta.get('sector') or ''}"if(rot_sub or tw_sec or layer_info or roster_meta.get("sector"))else f"{industry} {name}",_prepay(series,asof,end,rev_ttm);flags.extend(fl for cond,fl in((cogs_gap,"GROSS_MARGIN_COGS_MISSING"),(infl,"INFLECTION_BRIDGE_CONFIRMED"),(scale_quarantine,"CURRENCY_SCALE_QUARANTINE"),(not scale_quarantine and str(adj_q_ccy)!=str(raw_quote_ccy),"GBX_TO_GBP_NORMALIZED"),(any(a[1]>0 and b[1]/a[1]-1.0>=q_cfg["step_change_qoq"]for a,b in zip(rev_q[-5:],rev_q[-4:])),"REVENUE_STEP_CHANGE"),(gm_chg is not None and gm_chg<=float(q_cfg.get("gross_margin_contract_flag",-0.03)),"GROSS_MARGIN_CONTRACTING"),(oi_ttm is not None and oi_ttm>0 and rev_ttm>0 and(yoy or 0.0)>=0.20 and pq[2]and pq[3]and pq[1]is not None and(pq[1]<=0 or(pq[0]/pq[2]-pq[1]/pq[3])>=0.01),"OPERATING_LEVERAGE_CONFIRMED"),(oi_ttm is not None and oi_ttm>0 and cfo_ttm is not None and cfo_ttm<0,"CASH_CONVERSION_WEAK"),(fcf_ttm is not None and 0<fcf_ttm<=rev_ttm,"FCF_POSITIVE_CONFIRMED"),(extras.get("prepayment_yoy")is not None and extras["prepayment_yoy"]>=0.20,"PREPAYMENT_RPO_CONFIRMED"),(gwp[2],"GOODWILL_ROLLUP_STRESS"),(yoy is not None and ar_yoy is not None and sa._wcr(ar_yoy,yoy)>float(q_cfg.get("receivables_outpacing_gap",0.25)),"RECEIVABLES_OUTPACING_REVENUE"),(yoy is not None and inv_yoy is not None and sa._wcr(inv_yoy,yoy)>float(q_cfg.get("inventory_outpacing_gap",0.25)),"INVENTORY_OUTPACING_REVENUE"),(pp_yoy is not None and yoy is not None and pp_yoy>=0.20 and pp_yoy-yoy>=0.10 and(pp_bal or 0.0)>=0.02*rev_ttm,"ORDER_PREPAY_LEADING"))if cond);raw_quote_ccy=adj_q_ccy;quality="NON_OPERATING_FINANCIAL_SIC"if non_operating_financial(sic,fin_txt,q_cfg)else "CURRENCY_SCALE_QUARANTINE"if scale_quarantine else "STALE_FILING_OVERDUE"if overdue_days>90 else bridge_blocker if bridge_blocker is not None and not(infl and bridge_blocker=="YOY_NOT_CONFIRMED_2Q")else "YOY_NOT_CONFIRMED_2Q"if y_fail and not infl else "REVENUE_CONCEPT_PARTIAL"if gp_ttm is not None and gp_ttm>q_cfg["gross_profit_to_revenue_max"]*rev_ttm else "GROSS_PROFIT_NONPOSITIVE"if gp_ttm is not None and gp_ttm*eff_flow_fx<=float(q_cfg.get("gross_profit_min_usd",0.0))else "SEVERE_MARGIN_COLLAPSE"if gm_chg is not None and gm_chg<=float(q_cfg.get("gross_margin_collapse_max",-0.10))else "FUNDING_RUNWAY_CRITICAL"if oi_ttm is not None and oi_ttm<0 and cfo_ttm is not None and cfo_ttm<0 and cash_val is not None and cash_val>=0 and 4.0*cash_val/abs(cfo_ttm)<float(q_cfg.get("funding_runway_min_quarters",4.0))else "SEVERE_FCF_BURN_UNFUNDED"if fcf_burn_unfunded(fcf_ttm,rev_ttm,cash_val)else "REVENUE_TTM_BELOW_MIN"if rev_ttm_usd<q_cfg["revenue_ttm_min_usd"]else None;bars=lb if bars is None and callable(lite:=getattr(inp,"lite_bars",None))and(lb:=lite(sym))is not None and(quality not in((None,"REVENUE_TTM_BELOW_MIN")if(cfg.get("discovery_radar")or{}).get("enabled")else(None,))or((lq:=dp.liquidity(lb,day,cfg,fx_rate=quote_fx))["dv"]is not None and(lq["dv"]<0.5*radar_dv_floor(cfg)or lq["px_usd"]<0.5*float(cfg["gates"]["min_price_usd"]))))else(bars if bars is not None else load_bars());halted=is_halted_5d(bars,day,max_bad_days=int((cfg.get("gates")or{}).get("halt_max_days_5d",cfg.get("halt_max_days_5d",2))));cs=top20.capture_score({"revenue_yoy":yoy,"revenue_yoy_prev":yoy_prev,"gross_margin_change":gm_chg,"rpo_yoy":None})[0]if yoy is not None else 0.0;liq,c4,sh_now,gp_t=dp.liquidity(bars,day,cfg,fx_rate=quote_fx),{"roic":oi_ttm*0.79/ic if oi_ttm is not None and(ic:=extras.get("invested_capital"))and ic>0 else None,"cfo_to_ni":cfo_ttm/ni_ttm if cfo_ttm is not None and ni_ttm and ni_ttm>0 else None},(sh_rows[-1][1]if sh_rows and abs(cp._day_ord(end)-cp._day_ord(sh_rows[-1][0]))<=400 else None),(None if gp_ttm is None or cogs_gap else gp_ttm*eff_flow_fx);gam=max((g for g in(extras.get("gm_history")or())if 0<g<0.985),default=1.0);c4["gp_run_usd"]=(min(4.0*gp_cur*eff_flow_fx,2.0*gp_t)if gp_cur is not None and gp_t>0 else gp_t)if gp_t is not None else(rev_ttm_usd*gam if rev_ttm_usd>0 else None)
 if market!="US"and liq.get("px_usd")and sh_now and sh_now>0:
  mcap=liq["px_usd"]*sh_now;debt=(extras.get("short_term_debt")or 0.0)+(extras.get("long_term_debt")or 0.0);flags+=["VALUATION_GP_PROXY_UPPER"]if gp_t is None and c4["gp_run_usd"]else[];c4.update(mcap_usd=mcap,ev_usd=max(mcap+(debt-(cash_val or 0.0))*report_fx,0.5*mcap),owner_fcf_ttm=None if fcf_ttm is None or extras.get("sbc_ttm")is None else fcf_ttm-abs(extras["sbc_ttm"]))
 metrics={"asof":asof,"quarter_end":end,"revenue_yoy":yoy,"revenue_yoy_prev":yoy_prev,"revenue_acceleration":None if yoy is None or yoy_prev is None else(yoy-yoy_prev),"gross_margin":gm,"gross_margin_change":gm_chg,"rpo_yoy":None,"shares_yoy":shares_yoy,"offerings_12m":None,"late_notices_12m":None,"capture_score":round(cs,4),"revenue_ttm":rev_ttm,"revenue_ttm_usd":rev_ttm_usd,"stale":stale,"rev_q_equiv":rev_q_equiv,"ebit":pq[0],"ebit_prior":pq[1],"revenue":pq[2],"revenue_prior":pq[3],"goodwill_delta":gwp[0],"intangibles_ex_gw_delta":gwp[1],"net_income":ni_ttm,"ni_ttm":ni_ttm,"oi_ttm":oi_ttm,"cfo":cfo_ttm,"cfo_ttm":cfo_ttm,"total_assets":total_assets,"fcf_margin":_div(fcf_ttm,rev_ttm),"fcf_ttm":fcf_ttm,"dso_days":(365.0*ar_end/(4.0*(cur_rev if q_ok else rev_q_equiv))if series and(ar_end:=dict(_pit_rows(series,"quarterlyAccountsReceivable",asof)).get(end))is not None and ar_end>=0 and(cur_rev if q_ok else rev_q_equiv)>0 else None),"cash":cash_val,"ar_yoy":ar_yoy,"inventory_yoy":inv_yoy,**extras,**c4,"disclosure_regime":"TW_MONTHLY_PIT"if market=="TW"else "NONUS_IFRS_OR_LOCAL","flags":flags};eq_sev,eq_flags=dp.equity_capture_severity(metrics,None,False,inp.limits,cfg);flags.extend(eq_flags);metrics["equity_capture"]=eq_sev;tier1_ok=((not stale)and(overdue_days<=90)and(quality in(None,"REVENUE_TTM_BELOW_MIN"))and(eq_sev not in("DESTROYED","STRUCTURAL_DISQUALIFIER"))and(phase not in cfg["gates"]["phase_excluded"])and(not halted));lead_conf=(lead_fn(sym,day,metrics)if callable(lead_fn:=getattr(inp,"lead_confidence_for",None))else cp.finite_float(_dattr(inp,"lead_confidences").get(sym)))
 if yoy is None:score,basis,res5=0.0,"NO_REVENUE_BASIS",{}
 else:score,basis,res5=score_v5(metrics,sic=sic,text=a_txt,symbol=sym,lead_confidence=lead_conf,freshness=f_fresh,tier1_eligible=tier1_ok);base["phase"]=phase=dp.cyclical_peak_phase(res5,metrics,flags,phase)
 flags.extend(erosion_flags(metrics,flags,q_cfg)+(["PARTIAL_BASIS"]if basis not in("FULL","V5_CONTINUOUS")else[]));pending=(inp.pending_for(day)if callable(getattr(inp,"pending_for",None))else getattr(inp,"pending",{}));reason = dp.gate_reason(metrics,sym in pending,phase,liq,None,inp.limits,cfg,quality,eq_severity=eq_sev,actions_corrupt=bool(isinstance(pending,dict)and pending.get("__CORPORATE_ACTIONS_CORRUPT__")));reason = "STALE_FILING_OVERDUE"if overdue_days>90 and reason in(None,"STALE_FACTS")else reason;reason = "HALTED_OR_ILLIQUID"if halted and reason in(None,"ILLIQUID","NO_PRICE_DATA","HALTED_5D")else reason;base.update(**{k:v*eff_flow_fx for k,v in(("fcf_ttm",fcf_ttm),("sbc_ttm",extras.get("sbc_ttm")),("buyback_ttm",extras.get("buyback_ttm")),("dividends_ttm",extras.get("dividends_ttm")))if v is not None},lead_confidence=None if lead_conf is None else round(lead_conf,4),score=score,basis=basis,yoy=yoy,quarter=end,flags=flags,equity_capture=eq_sev,liquidity=liq,eligible=reason is None,quote_currency=str(raw_quote_ccy),flow_fx_usd_per_unit=eff_flow_fx,fx_basis=fx_basis,freshness=round(f_fresh,6),cadence=cadence_kind,overdue_days=overdue_days,revenue_basis=rev_basis_tag,shares_yoy=None if shares_yoy is None else round(shares_yoy,4),gross_margin=None if gm is None else round(gm,4),exit_reason=reason,why_zh=_global_why_zh(market,str(report_ccy).upper(),metrics,score,flags)if yoy is not None else "");base.update(ready=False,wait_reason="COLD_START_NO_BARS")if((getattr(bars,"n_total",None)or(_fast_bisect_bars(bars,cut)if getattr(bars,"_sorted_ok",False)else sum(1 for b in bars if b[0]<=cut)))<cfg["cold_start"]["min_bars"])else(base.update(ready=False,wait_reason="COLD_START_NO_NAME")if(cfg["cold_start"].get("require_name")and not base["name"])else(base.update(ready=False,wait_reason="COLD_START_NO_GLOBAL_HISTORY")if(not tw_confirmed and reason=="YOY_NOT_CONFIRMED_2Q"and len(rev_q)<6 and rev_ttm_usd>=q_cfg["revenue_ttm_min_usd"])else None));base["archetype"]=None if res5.get("archetype_basis")=="DEFAULT"else(res5.get("archetype")or(None if(cls0:=sa.classify_archetype(sym,sic,a_txt,metrics))["basis"]=="DEFAULT"else cls0["archetype"]));base["industry"]=f"{MARKET_ZH.get(market, market)}・{_aw[ar]}"if(ar:=base["archetype"])and base["industry"].endswith("市場標的")else base["industry"];finish_row(base,metrics,[*flags,*st_warn],cfg,lambda:acute_drawdown_break(bars,cut),metrics.get("revenue_ttm_usd"),(lambda sc,fl:_global_why_zh(market,str(report_ccy).upper(),metrics,sc,fl))if yoy is not None else None)
 if m_out is not None:
  m_out.update(metrics)
 return base
def fpi_overlay(sym,sec_metrics,day,inp):
 sm,d=sec_metrics or{},day if isinstance(day,date)else date.fromisoformat(str(day)[:10]);g,sym,r=d.isoformat(),str(sym).upper(),c if isinstance(c:=getattr(inp,"global_pit",None),sqlite3.Connection)else None;l=getattr(inp,"__dict__",{});t=inp.nonsec_for_market("US").get(sym)if callable(getattr(inp,"nonsec_for_market",None))and "nonsec_symbols"not in l else _dattr(inp,"nonsec_symbols").get(sym);x=inp.nonsec_fetched_at(sym)if callable(getattr(inp,"nonsec_fetched_at",None))and "nonsec_fetched"not in l else _dattr(inp,"nonsec_fetched").get(sym);w=_pit_merge(pit_series(r,g,[sym]).get(sym,{})if r else{},t,g,x)or{};nb=n if isinstance(n:=_dattr(inp,"nonus_bases_full").get(sym),dict)else None;u=[e for e,v in _pit_rows(w,"quarterlyTotalRevenue",g)if v>0]+[e for q in(nb or{}).get("revenue_quarters")or()if(e:=str(q.get("end")or "")[:10])and e<=g];f=str(sm.get("quarter_end")or "")
 if not u or(max(u)<=f and not(sm.get("basis_period")=="FPI_ANNUAL"and sm.get("revenue_yoy_prev")is None)):
  return None
 m={};h=evaluate_global_symbol(sym,w,d,inp,nonus_basis=nb,m_out=m)
 if m.get("revenue_yoy")is None:
  return None
 b=cp.pos_float(sm.get("revenue_ttm_usd")or sm.get("revenue_ttm"))
 if b and f:
  o=_ccy_guard(w,g)[0];a=next((v for e,v in _pit_rows(o,"annualTotalRevenue",g)if abs(cp._day_ord(e)-cp._day_ord(f))<=10),None);q4=[(e,v)for e,v in _pit_rows(o,"quarterlyTotalRevenue",g)if e<=f][-4:]
  if a is None and len(q4)==4 and _quarter_gap_ok([e for e,_ in q4])and abs(cp._day_ord(q4[-1][0])-cp._day_ord(f))<=10:
   a=sum(v for _,v in q4)
  i,aa=str(sm.get("unit")or "").upper(),_dattr(inp,"fx_rates",{"USD":1.0});p=lambda ccy:flow_avg_fx_usd(r,ccy,date.fromordinal(cp._day_ord(f)-364).isoformat(),f,g,fallback=aa)[0]
  if i==h["currency"]and cp.pos_float(sm.get("revenue_ttm")):
   b,fx=float(sm["revenue_ttm"]),1.0
  else:
   fx=p(h["currency"]);b=float(sm["revenue_ttm"])*(p(i)or 0.0)if i not in("","USD")and cp.pos_float(sm.get("revenue_ttm"))else(b if sm.get("revenue_ttm_usd")or i in("","USD")else b*(p(i)or 0.0))
  if a and fx and b and abs(a*fx/b-1.0)>(0.05 if h["currency"]=="USD"else 0.10):
   return{"mismatch":True,"flags":["FPI_CROSS_SOURCE_MISMATCH"]}
 y=lambda k,v:type(v)in(int,float)and not re.search("yoy|margin|_change|accel|score|_days|_to_|coverage|roic|_usd",k);j={k:v*h["fx_usd_per_unit"if re.search("assets|cash|debt|invested",k)else "flow_fx_usd_per_unit"]if y(k,v)else v for k,v in m.items()};j["owner_fcf_ttm"]=None if j.get("fcf_ttm")is None or j.get("sbc_ttm")is None else j["fcf_ttm"]-abs(j["sbc_ttm"]);j["quarter_end"]=h["quarter"];z=None if h.get("exit_reason")in("NO_PRICE_DATA","ILLIQUID","PRICE_BELOW_MIN","HALTED_5D","HALTED_OR_ILLIQUID")else h.get("exit_reason");return{"quarter_end":h["quarter"],"metrics":j,"quality":z,"flags":["FPI_QUARTERLY_OVERLAY",*h["flags"]]}
_ASOF_LAG_CACHE:dict[str,tuple[str,str]]={}
def _a0(asof):
 if(b:=_ASOF_LAG_CACHE.get(asof))is not None:return b
 d=date.fromisoformat(asof[:10])
 if len(_ASOF_LAG_CACHE)>=4096:_ASOF_LAG_CACHE.clear()
 _ASOF_LAG_CACHE[asof]=a=((d-timedelta(days=NONSEC_LAG_DAYS["quarterly"])).isoformat(),(d-timedelta(days=NONSEC_LAG_DAYS["annual"])).isoformat());return a
def _pit_lag_filter(ns,asof,fday):
 if not ns:return ns
 c=str(fday)if fday else "";j=bool(c)and c<=asof;i,l=_a0(asof);g,n,h=cp._DAY_CACHE,cp._cache_day,cp._MISSING;f=None
 for k,d in ns.items():
  if not isinstance(d,list)or not d:continue
  o=i if k[:9]=="quarterly"else l;b=None
  for p,r in enumerate(d):
   a=r.get("asOfDate")if type(r)is dict else(r.get("asOfDate")if isinstance(r,dict)else None);e=a if type(a)is str and len(a)==10 else(str(a)[:10]if a is not None else "");ok=bool(e)and((n(e)if(dt:=g.get(e,h))is h else dt)is not None)and((j and e<c)or e<=o)
   if not ok:
    if b is None:b=d[:p]
   elif b is not None:
    b.append(r)
  if b is not None:
   if f is None:f=dict(ns)
   f[k]=b
 return ns if f is None else f
def _pit_merge(pit,ns,asof,fday):return(pit or _pit_lag_filter(ns,asof,fday))if(not pit or not(ns:=_pit_lag_filter(ns,asof,fday)))else((a:=(lambda ser,k:{str(r.get("asOfDate"))[:10]for r in ser.get(k)or()if isinstance(r,dict)})),(pit if all(a(ns,k)<=a(pit,k)for k in("quarterlyTotalRevenue","annualTotalRevenue"))else{**pit,**{k:sorted([*(pit.get(k)or()),*(r for r in b if isinstance(r,dict)and str(r.get("asOfDate"))[:10]not in c)],key=lambda r:str(r.get("asOfDate")))for k,b in ns.items()if isinstance(b,list)and(c:=a(pit,k))is not None}}))[-1]
def _v(inp,pc,conn,db_st,vpin):
 a=getattr(inp,"__dict__",{});f=any(n in a and a[n]is not a.get("_nsl",{}).get(n)for n in("nonsec_symbols","nonsec_fetched"));b=["OVR",a.get("nonsec_symbols"),a.get("nonsec_fetched")]if f else(["ST",j]if(j:=cp.try_call(lambda:nonsec_store_stat(inp.root),None,OSError))is not None else None)
 if b is None:return None
 o=_dattr(inp,"global_identity");h=next((["F",k]for k,v in _ROSTER_FILE_CACHE.items()if v[0]is o),None)or["D",o];l=inp.bar_stats()if callable(getattr(inp,"bar_stats",None))else{};g=a["_nb_bst"]if l is a.get("_bst")and "_nb_bst"in a else hashlib.blake2b(marshal.dumps(sorted((k,int(v[0]),int(v[1]))for k,v in l.items()if "."in k[:-5]),4)).hexdigest()
 if l is a.get("_bst"):a["_nb_bst"]=g
 i=_dattr(inp,"price_currencies");e=cp.try_call(lambda:hashlib.blake2b(marshal.dumps(i,4)).hexdigest(),None,(ValueError,TypeError))or i;c=[_dattr(inp,"nonus_bases_full"),_dattr(inp,"cision_revenue"),_dattr(inp,"fx_rates",{"USD":1.0}),_dattr(inp,"limits"),_dattr(inp,"phases"),_dattr(inp,"rotation_subindustries"),_dattr(inp,"static_layers"),_dattr(inp,"lead_confidences"),getattr(inp,"tw_rows",None),_dattr(inp,"tw_months")];d=cp.try_call(lambda:hashlib.blake2b(marshal.dumps(c,4)).hexdigest(),None,(ValueError,TypeError));return hashlib.sha256(json.dumps([pc["e"],db_st,b,h,g,d if d is not None else c,e,sorted(vpin),getattr(inp,"_lead_links",None),getattr(inp,"_lead_signals",None),len(_dattr(inp,"fallback_names"))],sort_keys=True,default=str).encode()).hexdigest()
def _a1(inp,days,pinned_symbols=()):
 pc=inp.pec()if callable(getattr(inp,"pec",None))else None;y=inp.cfg.get("candidates")or{};p=getattr(inp,"global_pit",None)
 if not(pc and y.get("global_enabled",True)and y.get("borderless_global_mode")and int(y.get("borderless_prefilter_top",0))<=0 and isinstance(p,sqlite3.Connection)):
  return None
 ai=lambda a:v if isinstance(v:=getattr(inp,a,None),(set,frozenset,list,tuple))else();ac={str(x).upper()for x in(*ai("active_nonus"),*pinned_symbols)};l=(score_v5,build_serenity_audit,_today,evaluate_global_symbol,run_global_funnel)==_ai;u=_db_stat(p)if l else None;i=_v(inp,pc,p,u,ac)if u is not None else None;z,e,h={},[],{}
 if i is not None:
  o=bool(getattr(inp,"_lead_links",None))
  for d in days:
   g=d.isoformat();j=inp.pending_for(d)if callable(getattr(inp,"pending_for",None))else getattr(inp,"pending",{});fs=cp.try_call(lambda:inp._fs_sig(pc,g))if o and callable(getattr(inp,"_fs_sig",None))else None;t=hashlib.sha256(json.dumps([i,g,j,abs((_today()-d).days)<=14,fs],sort_keys=True,default=str).encode()).hexdigest();h[d]=t;af=cp.try_call(lambda:pc["c"].execute("SELECT sig, payload FROM run_memo WHERE k = ?",(f"gl_day|{g}",)).fetchone(),None,sqlite3.Error)
   if af and af[0]==t and(ag:=cp.try_call(lambda:[_day_pu(f"gl_day|{g}",t,af[1])],None,_PEC_ERR)):
    z[d]=ag[0]
   else:
    e.append(d)
  if not e:
   return{d:z[d]for d in days}
 else:
  e=list(days)
 ad={d:_be(inp,pc,p,d.isoformat())for d in e};ns,r,ae=_ns_meta(inp,pc),_dattr(inp,"nonus_bases_full"),_tw_by(inp);at=[_dattr(inp,a)for a in("global_identity","rotation_subindustries","static_layers","fallback_names","phases","price_currencies","cision_revenue","tw_months","lead_confidences")];an=inp.bar_stats()if callable(getattr(inp,"bar_stats",None))else{};k=getattr(inp,"lead_confidence_for",None);ah=sorted({str(s).upper()for s in(*ns,*r,*(s for m in ad.values()for s in m["passed"]))if market_code_of(s)!="US"});f=[]
 for d in e:
  m=ad[d];g=d.isoformat();j=inp.pending_for(d)if callable(getattr(inp,"pending_for",None))else getattr(inp,"pending",{});rk=json.dumps([pc["e"],g,m["fx"],_dattr(inp,"fx_rates",{"USD":1.0}),_dattr(inp,"limits"),bool(isinstance(j,dict)and j.get("__CORPORATE_ACTIONS_CORRUPT__"))],default=str);aj,am={**m["ccy"],**at[5]},set(m["passed"]);q={s:hashlib.sha1((rk+json.dumps([m["f"].get(s),m["p"].get(s),ns.get(s),an.get(cp.bar_cache_name(s).upper()),*(a.get(s)for a in at[:5]),aj.get(s),at[6].get(s),ae.get(s),_q(inp,s),at[7].get(s),r.get(s),k(s,d,None)if callable(k)else at[8].get(s),s in j,s in ac,s in am],default=str)).encode()).hexdigest()[:24]for s in ah};ab={s:v[0]for s,b in pc["c"].execute("SELECT symbol, payload FROM gl_pit_eval WHERE engine_sig = ? AND (symbol, pit_sig) IN (SELECT key, value FROM json_each(?))",(pc["e"],json.dumps(q))).fetchall()if(v:=cp.try_call(lambda b=b:[_pu(b)],None,_PEC_ERR))};ak=_evaluate_global(inp,[d],pinned_symbols,only={s for s in q if s not in ab},sink=lambda p,q=q:_gl_store(pc,q,p))[d]if len(ab)<len(q)else{};z[d]=w={s:ab[s]if s in ab else ak[s]for s in q}
  if d in h and(al:=cp.try_call(lambda v=w:_pz(v),None,(TypeError,ValueError)))is not None:
   f.append((f"gl_day|{g}",h[d],al))
 if f:
  aa=max(8,len(days));_pec_w(pc["c"],lambda c:(c.executemany("INSERT OR REPLACE INTO run_memo VALUES (?,?,?)",f),c.execute(f"DELETE FROM run_memo WHERE k LIKE 'gl_day|%' AND k NOT IN (SELECT k FROM run_memo WHERE k LIKE 'gl_day|%' ORDER BY k DESC LIMIT {aa})")))
 return{d:z[d]for d in days}
_CK=1000
def _ck_eval(keys,fn,sink=None):
 # CE-V14-29 checkpoint
 o,p={},{}
 for s in keys:
  o[s]=p[s]=fn(s)
  if sink and len(p)>=_CK:sink(p);p={}
 if sink and p:sink(p)
 return o
evaluate_global=lambda inp,days,pinned_symbols=(()):cp.try_call(lambda:_a1(inp,days,pinned_symbols),None,_PEC_ERR)or _evaluate_global(inp,days,pinned_symbols);_evaluate_global=lambda inp,days,pinned_symbols=(()),only=None,sink=None:(((cfg:=inp.cfg),(cand_cfg:=(inp.cfg.get("candidates")or{}))),({d:{}for d in days}if(not cand_cfg.get("global_enabled",True))else(((nonsec_syms:=_dattr(inp,"nonsec_symbols")),(nonus_bases:=_dattr(inp,"nonus_bases_full")),(tw_by_sym:=_tw_by(inp)),(borderless:=bool(cand_cfg.get("borderless_global_mode")))),((cap:=int(cand_cfg.get("borderless_prefilter_top",0)if borderless else cand_cfg.get("global_prefilter_top",300))),(conn:=(c if borderless and isinstance(c:=getattr(inp,"global_pit",None),sqlite3.Connection)else None)),(fx:=_dattr(inp,"fx_rates",{"USD":1.0}))),(funnels:=({d:run_global_funnel(conn,d.isoformat(),cfg,fx)for d in days}if conn is not None else{})),((pit_series:={d:f["series"]for d,f in funnels.items()}),(all_syms:={str(s).upper()for s in(*nonsec_syms,*nonus_bases,*(s for f in funnels.values()for s in f["ranked"]))if market_code_of(s)!="US"})),(seq:=(lambda attr,typ:(v if isinstance(v:=getattr(inp,attr,None),typ)else()))),(pinned:=(all_syms&{str(s).upper()for s in(*seq("active_nonus",(set,frozenset,list,tuple)),*nonus_bases,*tw_by_sym,*pinned_symbols)if market_code_of(s)!="US"})),(counts:=({d:dict(conn.execute("SELECT symbol, COUNT(*) FROM prices_daily WHERE trade_date <= ? GROUP BY symbol",(d.isoformat(),)).fetchall())for d in days}if conn is not None else{})),(nfa:=_dattr(inp,"nonsec_fetched")),(series_for:=(lambda s,d:_pit_merge((pit_series.get(d)or{}).get(s),nonsec_syms.get(s),d.isoformat(),nfa.get(s)))),(_pk:=(lambda sym,d:(0,-(rows[-1][1]/ago-1.0),sym)if len(rows:=_pit_rows(series_for(sym,d)or{},"quarterlyTotalRevenue",d.isoformat()))>=5 and rows[-1][1]>0 and(ago:=_year_ago_val(rows,rows[-1][0]))and ago>0 else(1,0.0,sym))),(targets:={d:sorted(only)if only is not None else sorted(all_syms if borderless and cap<=0 else pinned|set(sorted(all_syms-pinned,key=lambda s:_pk(s,d))[:max(0,cap-len(pinned))]))for d in days}),(view:=({d:_av(inp,conn,d.isoformat(),{s:r[5]for s,rows in funnels[d]["slices"].items()for r in rows[-1:]if r[5]},funnels[d]["slices"],counts[d],{str(x).upper()for x in(*seq("active_nonus",(set,frozenset,list,tuple)),*pinned_symbols)})for d in days}if conn is not None else{})),{d:_ck_eval(targets[d],lambda s,d=d:evaluate_global_symbol(s,series_for(s,d),d,view.get(d,inp),tw_row=tw_by_sym.get(s),nonus_basis=nonus_bases.get(s)),sink)for d in days})[-1]))[-1]
_seq_attr,_tw_by=(lambda o,a:v if isinstance(v:=getattr(o,a,None),(list,tuple))else()),(lambda inp:{str(r["symbol"]).upper():r for r in _seq_attr(inp,"tw_rows")if isinstance(r,dict)and r.get("symbol")})
NAME,TAX="nonsec_fundamentals",0.21;_rows=lambda series,key:sorted({d.isoformat():float(v)for r in(series or{}).get(key)or[]if isinstance(r,dict)and isinstance((v:=(r.get("reportedValue")or{}).get("raw")if isinstance(r.get("reportedValue"),dict)else None),(int,float))and not isinstance(v,bool)and math.isfinite(v)and(d:=cp.parse_iso_day(a:=r.get("asOfDate"))or cp.try_do(lambda a=a:date.fromisoformat(str(a)),None,(TypeError,ValueError)))is not None}.items());currency,quarters=(lambda series:next((r["currencyCode"].upper()for rows in(series or{}).values()for r in rows or[]if isinstance(r,dict)and isinstance(r.get("currencyCode"),str)and len(r["currencyCode"])==3),None)),(lambda series:[{"end":e,"revenue":v}for e,v in _rows(series,"quarterlyTotalRevenue")if v>0]);_ttm=lambda series,key:(lambda rev,rows:(lambda ends:(sum(rows[e]for e in ends),ends[-1])if len(ends)==4 and all(e in rows for e in ends)and all(75<=(date.fromisoformat(y)-date.fromisoformat(x)).days<=110 for x,y in zip(ends,ends[1:]))else None)([e for e,_ in rev][-4:]))(_rows(series,"quarterlyTotalRevenue"),dict(_rows(series,key)));annual=lambda series,need_prior=True:{'end':rows[0][0],'revenue':rows[0][1]}if len(rows:=[(e,v)for e,v in _rows(series,"annualTotalRevenue")if v>0])==1 and(not need_prior)else{'end':rows[-1][0],'revenue':rows[-1][1],'prior':rows[-2][1]}if len(rows)>=2 and 330<=(date.fromisoformat(rows[-1][0])-date.fromisoformat(rows[-2][0])).days<=400 else None;_i=lambda series,key:(rows[-1][1],rows[-1][0])if(rows:=_rows(series,key))else None;metrics=lambda series,today:(({k:"NONSEC_CACHE_MISSING" for k in("yoy","nim","gm","roic","fcf","fm","nde")}|{"pc":"NON_SEC"})if(not series)else(((no:="YAHOO_NO_ITEM"),(ref:=(lambda v,end:[v,end,end])),(rev:=_ttm(series,"quarterlyTotalRevenue")),(out:={"pc":"NON_SEC"}),(q:=_rows(series,"quarterlyTotalRevenue"))),out.__setitem__("yoy",(ref(round((q[-1][1]/q[-5][1]-1)*100,1),q[-1][0])if len(q)>=5 and q[-5][1]>0 and 330<=(date.fromisoformat(q[-1][0])-date.fromisoformat(q[-5][0])).days<=400 else no)),([(out.__setitem__("yoy",_u0),out.__setitem__("yb",_u1))for(_u0,_u1)in[(ref(round((ann["revenue"]/ann["prior"]-1)*100,1),ann["end"]),ref(1,ann["end"]))]]if(out["yoy"]==no and(ann:=annual(series)))else None),(out.__setitem__("yoy","YAHOO_ONE_YEAR_ONLY")if(out["yoy"]==no and _rows(series,"annualTotalRevenue"))else None),(quarters_ok:=(rev is not None)),(ttm:=(lambda key:_ttm(series,"quarterly"+key)if quarters_ok else _i(series,"annual"+key))),(out.__setitem__("tb",ref(1,rev[1]))if(not quarters_ok and(rev:=_i(series,"annualTotalRevenue")))else None),((ni:=ttm("NetIncome")),(gp:=ttm("GrossProfit")),(fcf:=ttm("FreeCashFlow")),(oi:=ttm("OperatingIncome"))),out.__setitem__("nim",(ref(round(ni[0]/rev[0]*100,1),ni[1])if rev and ni and rev[0]>0 else no)),out.__setitem__("gm",(ref(round(gp[0]/rev[0]*100,1),gp[1])if rev and gp and rev[0]>0 else no)),[(out.__setitem__("fcf",_u0),out.__setitem__("fm",_u1))for(_u0,_u1)in[((ref(round(fcf[0]),fcf[1])if fcf else no),(ref(round(fcf[0]/rev[0]*100,1),fcf[1])if rev and fcf and rev[0]>0 else no))]],((debt:=_i(series,"annualTotalDebt")),(cash:=_i(series,"annualCashAndCashEquivalents")),(eq:=_i(series,"annualStockholdersEquity")),(ebitda:=_i(series,"annualEBITDA"))),out.__setitem__("nde",(ref(round((debt[0]-cash[0])/ebitda[0],2),debt[1])if debt and cash and ebitda and ebitda[0]>0 else no)),(at:=(oi[1]if oi else None)),(bal:=(lambda qk,ak:got if(got:=dict(_rows(series,qk)).get(at))is not None else(a[0]if(a:=_i(series,ak))and a[1]==at else None))),((d_:=bal("quarterlyTotalDebt","annualTotalDebt")),(c_:=bal("quarterlyCashAndCashEquivalents","annualCashAndCashEquivalents")),(e_:=bal("quarterlyStockholdersEquity","annualStockholdersEquity"))),(ic:=(None if None in(d_,c_,e_)else d_+e_-c_)),out.__setitem__("roic",(ref(round(oi[0]*(1-TAX)/ic*100,1),oi[1])if oi and ic is not None and ic>0 else no)),out)[-1]);nsf=sys.modules[__name__];from datetime import datetime;import gzip;import json;ROOT=Path(__file__).resolve().parents[1];MAPPING,LAYERS=ROOT/"config"/"universe-layer-map-v1.json",ROOT/"config"/"bottleneck-layers-v3.json";TEXT_LIMIT,FRESH_QUARTER_DAYS,SHARDS,ANCHOR_PASS_PCT=400_000,400,8,70.0;SCORE_RULES=("R01_REV_GROWTH_20","R02_REV_ACCEL_10PP","R03_GM_EXPAND_2PP","R04_RPO_GROWTH_20","R05_DILUTION_BELOW_5");RD_TAGS=[("us-gaap","ResearchAndDevelopmentExpense"),("us-gaap","ResearchAndDevelopmentExpenseExcludingAcquiredInProcessCost")];PROXY_LABEL="SEC 指標代理，未經人工層級驗證";CANDIDATE_STATES=frozenset(("LAYERED","CANDIDATE_NOT_ASSIGNED","CANDIDATE_AMBIGUOUS_NO_TEXT","CANDIDATE_NO_FINANCIALS"));CLASSIFIED_STATES=CANDIDATE_STATES|{"OUT_OF_SCOPE_SIC"};T11_ttm,load_mapping,mapping_sha256=cp.ttm_sum,(lambda path=MAPPING:json.loads(path.read_text(encoding="utf-8"))),(lambda path=MAPPING:cp.sha256_hex(path.read_bytes()));candidate_layers=lambda sic,mapping:[layer for layer,row in mapping["layers"].items()if sic and str(sic)in row["sic"]];item1_text=lambda raw:((text:=re.sub(r"\s+"," ",re.sub(r"<[^>]+>"," ",raw.decode("utf-8",errors="replace"))).lower()),(((begin:=(starts[1]if len(starts)>1 else starts[0])),(end:=text.find("item 1a",begin+20)),text[begin:end if end>0 else begin+TEXT_LIMIT][:TEXT_LIMIT])[-1]if(starts:=[m.start()for m in re.finditer(r"item\s*1\s*[\.\-:–—]?\s*business",text)])else text[:TEXT_LIMIT]))[-1];keyword_hits=lambda text,keywords:[w for w in keywords if re.search(r"(?<![a-z0-9])"+re.escape(w)+r"(?![a-z0-9])",text)];pit_facts_for=lambda facts,asof,tags:((out:={}),[out.setdefault(tax,{}).__setitem__(tag,{"units":units})for tax,tag in tags if(node:=(facts.get("facts")or{}).get(tax,{}).get(tag))and(units:={u:kept for u,rows in(node.get("units")or{}).items()if(kept:=[r for r in rows if str(r.get("filed","9999"))<=asof])})],{"cik":facts.get("cik"),"facts":out})[-1]
def facts_metrics_bundle(facts,cik,today):
 if not facts or not facts.get("facts"):return None,{}
 import bottleneck_top20_v3 as top20;k=today.isoformat();h=pit_facts_for(facts,k,tuple(FACT_TAXONOMIES)+tuple(RD_TAGS));e,a=top20._quarter_series(h,cp.REVENUE_TAGS);c=False;([((e:=p),(a:=o))for(p,o)in[fpi_annual_revenue(h,cp.REVENUE_TAGS)]],(c:=bool(a)))if(not a)else None;return(None,{})if(not a)else((None,a)if((b:=top20.sec_fundamentals("",cik,h,revenue_series=(e,a)))is None)else((g:=b.get("revenue_yoy_prev")),(l:=(b["rpo_yoy"]if b.get("rpo_end")and(cp._day_ord(b["quarter_end"])-cp._day_ord(b["rpo_end"]))<=RPO_MAX_STALE_DAYS else None)),(j:={"asof":k,"quarter_end":b["quarter_end"],"filed":b["filed"],"form":b.get("form"),"revenue_yoy":b["revenue_yoy"],"revenue_yoy_prev":g,"revenue_acceleration":None if g is None else b["revenue_yoy"]-g,"gross_margin_change":b["gross_margin_change"],"rpo_yoy":l,"shares_yoy":b["shares_yoy"],"offerings_12m":None,"late_notices_12m":None,"capture_score":round(top20.capture_score({**b,"rpo_yoy":l})[0],4)}),[((_:=r),(rd:=q))for(r,q)in[top20._quarter_series(h,RD_TAGS)]],((d:=(a[max(a)]["val"]if c else(n if(n:=T11_ttm(a))is not None else cp.ltm_from_ytd(h,e,a)))),(f:=(T11_ttm(rd)if rd else None))),(i:=(ANNUAL_FRESH_DAYS if c else FRESH_QUARTER_DAYS)),({**j,"revenue_ttm":d,"rd_ratio":None if not d or f is None else round(f/d,4),"gross_margin":b.get("gross_margin"),"stale":(today.toordinal()-cp._day_ord(j["quarter_end"]))>i,**({"basis_period":"FPI_ANNUAL","fresh_days":i}if c else{})},a))[-1])
ANNUAL_FRESH_DAYS=550
def fpi_annual_revenue(pit,tags):a=(None,{});[([((c:={r["end"]:{**r,"unit":b}for r in cp.scan_unit_quarter_buckets(f,b)[3]if str(r.get("form")or "").split("/")[0]in("20-F","40-F")}),((a:=((f"{d}:{e}",c)))if(len(c)>=2 and(not a[1]or(len(c),max(c),b=="USD")>(len(a[1]),max(a[1]),a[1][max(a[1])]["unit"]=="USD")))else None),None)[-1]for b,f in(((pit.get("facts")or{}).get(d)or{}).get(e,{}).get("units")or{}).items()],None)[-1]for d,e in tags];return a
facts_metrics=lambda facts,cik,today:facts_metrics_bundle(facts,cik,today)[0];gate_ok=lambda gate,metrics:False if metrics is None or(metrics.get("revenue_ttm")or 0)<gate.get("revenue_ttm_min",0)else True if not(tests:=gate.get("any"))else any("rd_ratio_min"in t and metrics.get("rd_ratio")is not None and metrics["rd_ratio"]>=t["rd_ratio_min"]or("gross_margin_min"in t and metrics.get("gross_margin")is not None and metrics["gross_margin"]>=t["gross_margin_min"])or("revenue_ttm_min"in t and(metrics.get("revenue_ttm")or 0)>=t["revenue_ttm_min"])for t in tests);_GENERIC_SICS:list[frozenset[str]]=[];needs_text=lambda sic,metrics,mapping:str(sic or "").strip()in(_GENERIC_SICS or(_GENERIC_SICS.append(frozenset(((cp.safe_read_json(ROOT/"config"/"dynamic-pool-v1.json")or{}).get("quality")or{}).get("generic_services_sics")or()))or _GENERIC_SICS))[0]or any(gate_ok(mapping["gates"][mapping["layers"][l]["gate"]],metrics)for l in candidate_layers(sic,mapping));classify=lambda sic,text,metrics,mapping:({"layer":None,"state":"OUT_OF_SCOPE_SIC","basis":"SIC","hits":0}if(not(cands:=candidate_layers(sic,mapping)))else({"layer":None,"state":"CANDIDATE_NO_FINANCIALS"if metrics is None else "CANDIDATE_NOT_ASSIGNED","basis":"SIC+GATE","hits":0}if(not(passing:=[l for l in cands if gate_ok(mapping["gates"][mapping["layers"][l]["gate"]],metrics)]))else(({"layer":passing[0],"state":"LAYERED","basis":"SIC_ONLY+GATE","hits":0}if len(passing)==1 else{"layer":None,"state":"CANDIDATE_AMBIGUOUS_NO_TEXT","basis":"SIC+GATE","hits":0})if(text is None)else([((hits:=_u0),(_:=_u1),(layer:=_u2))for(_u0,_u1,_u2)in[max((len(keyword_hits(text,mapping["layers"][l]["keywords"])),-list(mapping["layers"]).index(l),l)for l in passing)]],(ok:=(hits>=mapping.get("min_hits_default",2))),{"layer":layer if ok else None,"state":"LAYERED"if ok else "CANDIDATE_NOT_ASSIGNED","basis":"SIC+ITEM1+GATE","hits":hits})[-1])));score=lambda metrics:((0.0,"NO_REVENUE_BASIS",{})if(metrics is None)else((rules:={rid:st for rid,st in evaluate(metrics)["rules"].items()if rid in SCORE_RULES}),(known:=[s for s in rules.values()if s in("PASS","FAIL")]),(share:=(sum(1 for s in known if s=="PASS")/len(known)if known else 0.0)),(round(100*(0.6*min(max(metrics["capture_score"],0.0),30.0)/30+0.4*share),2),"FULL"if len(known)==len(SCORE_RULES)else "PARTIAL",rules))[-1]);score_v5=lambda metrics,*,sic=None,text="",symbol="",lead_confidence=None,freshness=1.0,tier1_eligible=True:((sa:=__import__("serenity_archetypes")),(res:=sa.precision_score_v5(symbol,sic,text,metrics,lead_confidence=lead_confidence,freshness=freshness,tier1_eligible=tier1_eligible)),((res["score"],"V5_CONTINUOUS"if metrics else "NO_REVENUE_BASIS",res)))[-1];build_record=lambda cik,ticker,name,sic,metrics,text,mapping,day:(lambda cls,sc:{"c":cik,"t":ticker,"n":name[:40],"s":sic,"l":cls["layer"],"st":cls["state"],"b":cls["basis"],"h":cls["hits"],"sc":sc[0],"sb":sc[1],"q":None if metrics is None else metrics["quarter_end"],"y":None if metrics is None or metrics["revenue_yoy"]is None else round(metrics["revenue_yoy"],4),"stale":bool(metrics and metrics["stale"]),"u":day,**({"fk":fk}if(fk:=lending_hits(text))else{})})(classify(sic,text,metrics,mapping),score(metrics));ranked=lambda records,layered_only=False:sorted((r for r in records.values()if r["sb"]!="NO_REVENUE_BASIS"and not r["stale"]and(r["l"]is not None or not layered_only)),key=lambda r:(-r["sc"],r["c"]))
def summary(records,universe_count):g=None if isinstance(universe_count,int)else{f"{int(c):010d}" for c in universe_count};universe_count=universe_count if g is None else len(g);a,e={},{};[a.__setitem__(f["st"],a.get(f["st"],0)+1)or(e.__setitem__(f["l"],e.get(f["l"],0)+1)if f["l"]else None)for f in records.values()];b,d=sum(n for s,n in a.items()if s in CLASSIFIED_STATES),sum(n for s,n in a.items()if s in CANDIDATE_STATES);return{"universe":universe_count,"records":len(records),"classified":b,"classified_pct":round(100*(min(b,universe_count)if g is None else sum(1 for k,r in records.items()if k in g and r["st"]in CLASSIFIED_STATES))/universe_count,2)if universe_count else 0.0,"layered":a.get("LAYERED",0),"layered_pct":round(100*a.get("LAYERED",0)/d,2)if d else 0.0,"states":dict(sorted(a.items())),"layers":dict(sorted(e.items())),"ranked_all":len(ranked(records)),"ranked_layered":len(ranked(records,layered_only=True))}
anchor_audit=lambda records,tickers,layers_path=LAYERS:(((doc:=json.loads(layers_path.read_text(encoding="utf-8"))),(rows:=[]),(hits:=0),(missing:=[])),[([((((rec:=records.get(f"{cik:010d}")),(got:=(rec["l"]if rec else None)),rows.append(cap["symbol"]),((hits:=hits+1)if got==layer["id"]else missing.append({"symbol":cap["symbol"],"expected":layer["id"],"got":got,"state":rec["st"]if rec else "NOT_CLASSIFIED"})))if(not((cik:=tickers.get(cap["symbol"].upper()))is None))else None),None)[-1]for cap in layer["capturers"]],None)[-1]for layer in doc["layers"]],{"anchors":len(rows),"same_layer":hits,"same_layer_pct":round(100*hits/len(rows),1)if rows else None,"misses":missing})[-1];gate=lambda summary_,audit:((pct:=audit.get("same_layer_pct")),(ok:=(pct is not None and pct>=ANCHOR_PASS_PCT)),{"pass":ok,"anchor_pct":pct,"anchors":audit.get("anchors"),"layered_pct":summary_.get("layered_pct"),"label":None if ok else PROXY_LABEL})[-1];shard_of=lambda ticker:int(cp.sha256_hex(ticker.upper()),16)%SHARDS;lookup_shards=lambda records:(((rank:={r["c"]:i for i,r in enumerate(ranked(records),1)}),(shards:={i:[]for i in range(SHARDS)})),[shards[shard_of(rec["t"])].append([rec["t"],rec["c"],rec["n"],rec["l"],rec["sc"],rank.get(rec["c"]),rec["st"]])for rec in records.values()if rec["t"]],{f"v213:universe:v1:s{i}":json.dumps({"schema":"v213-universe-lookup-v1","shard":i,"rows":sorted(rows)},ensure_ascii=False,separators=(",",":"))for i,rows in shards.items()})[-1];TOP_N,BUFFER,MIN_DELTA,INDUSTRY_POINTS=20,10,3.0,3.0;REASONS={"INITIAL":("首次排名","initial ranking"),"ENTER_OUTSCORED":("指標超越現有最低名次達門檻","outscored the weakest incumbent by the minimum delta"),"ENTER_VACANT":("遞補空缺名次","filled a vacant seat"),"UP_LEADS_ABOVE":("指標領先上一名次達門檻","now leads the name above by the minimum delta"),"DOWN_OVERTAKEN":("被下一名次超越達門檻","overtaken by the name below by the minimum delta"),"UP_SEAT_FREED":("上方名次離開而上移","moved up because a seat above was vacated"),"HELD_WITHIN_DELTA":("指標變動未達門檻，名次維持","score moved less than the minimum delta, rank kept")};quarter_label=lambda day:f"{(d := date.fromisoformat(day)).year}Q{(d.month - 1) // 3 + 1}"
def sticky_rank(prev_order,scores,*,top_n=TOP_N,buffer=BUFFER,min_delta=MIN_DELTA):
 scores={i:float(v)for i,v in scores.items()if isinstance(v,(int,float))and not isinstance(v,bool)and math.isfinite(v)};g=sorted(scores,key=lambda i:(-scores[i],i));p={i:n for n,i in enumerate(g,1)};c,d={},set(prev_order);b=[i for i in prev_order if i in p and p[i]<=top_n+buffer];q={i:("UNAVAILABLE"if i not in p else "FELL_OUT_OF_BUFFER")for i in prev_order if i not in b};b=b[:top_n]
 for ch in(i for i in g if i not in b):
  if len(b)<top_n:
   b.append(ch);c[ch]="ENTER_VACANT"if prev_order else "INITIAL";continue
  f=min(b,key=lambda i:(scores[i],i))
  if round(scores[ch]-scores[f],6)<min_delta:break
  b[b.index(f)]=ch;c[ch]="ENTER_OUTSCORED";q[f]="OUTSCORED"
 l=set(b);a=[i for i in prev_order if i in l]
 for u in(i for i in g if i in l and i not in d):a.insert(next((r for r,y in enumerate(a)if scores[u]>scores[y]),len(a)),u)
 # Theorem 63: no retained pair may stay inverted by >= min_delta; one ascending pass reaches the fixed point
 for o in range(1,len(a)):
  if(r:=next((k for k in range(o)if round(scores[a[o]]-scores[a[k]],6)>=min_delta),None))is not None:a.insert(r,a.pop(o))
 for n,i in enumerate(a,1):
  if i not in c:
   e=prev_order.index(i)+1 if i in d else None;c[i]="INITIAL"if e is None else(("UP_LEADS_ABOVE"if any(j in d and prev_order.index(j)+1<e for j in a[n:])else "UP_SEAT_FREED")if n<e else("DOWN_OVERTAKEN"if n>e else "HELD_WITHIN_DELTA"))
 return{"order":a,"reasons":c,"exits":q}
industry_adjustment=lambda sic,macro:None if not macro or not sic or not(s:=[r["strength"]for r in macro.get("industries",[])if sic in[str(x)for x in r.get("sic",[])]and isinstance(r.get("strength"),(int,float))])else round((max(s)-50)/50*INDUSTRY_POINTS,3);advance=lambda prev,candidates,quarter,*,top_n=TOP_N,min_delta=MIN_DELTA,force=False:({**prev,"reranked":False}if(prev and prev.get("quarter")==quarter and not force)else(((by_id:={c["id"]:c for c in candidates}),(prev_rows:={r["id"]:r for r in(prev or{}).get("rows",[])})),(res:=sticky_rank([r["id"]for r in(prev or{}).get("rows",[])],{i:c["score"]for i,c in by_id.items()},top_n=top_n,min_delta=min_delta)),(rows:=[{"id":i,"label":c["label"],"rank":rank,"prev_rank":pr,"move":"NEW"if pr is None else(f"+{pr - rank}"if rank<pr else f"-{rank - pr}"if rank>pr else "="),"score":c["score"],"base":c.get("base"),"adj":c.get("adj"),"layer":c.get("layer"),"y":c.get("y"),"score_change":None if not before else round(c["score"]-before["score"],2),"reason":code,"reason_zh":REASONS[code][0],"reason_en":REASONS[code][1]}for rank,i in enumerate(res["order"],1)for c,before,code in((by_id[i],prev_rows.get(i),res["reasons"][i]),)for pr in(before["rank"]if before else None,)]),(exits:=[{"id":i,"label":(prev_rows.get(i)or{}).get("label"),"why":why,"prev_rank":(prev_rows.get(i)or{}).get("rank")}for i,why in sorted(res["exits"].items())]),{"version":1,"quarter":quarter,"reranked":True,"top_n":top_n,"min_delta":min_delta,"rows":rows,"exits":exits})[-1]);advance_from_records=lambda records,prev,macro,now:((layered:=ranked(records,layered_only=True)),(quarters:=sorted(r["q"]for r in layered if r["q"])),(quarter:=(quarter_label(quarters[len(quarters)//2])if quarters else quarter_label(now.date().isoformat()))),(cands:=[{"id":f"{r['c']:010d}","label":r["t"]or r["n"],"score":round(r["sc"]+(adj or 0.0),2),"base":r["sc"],"adj":adj,"layer":r["l"],"y":r["y"]}for r in layered for adj in[industry_adjustment(r["s"],macro)]]),(inds:=[{"id":str(r["industry_id"]),"label":r.get("name_en")or str(r["industry_id"]),"score":float(r["strength"]),"layer":None,"y":None}for r in(macro or{}).get("industries",[])if isinstance(r.get("strength"),(int,float))]),(ps:=(prev or{})),{"companies":advance(ps.get("companies"),cands,quarter),"industries":advance(ps.get("industries"),inds,quarter,top_n=10)if inds else ps.get("industries")})[-1];POLICY,TERMINAL_FORMS=ROOT/"config"/"thesis-phase-policy-v1.json",{"25":"FORM_25","25-NSE":"FORM_25","15-12B":"FORM_15_12","15-12G":"FORM_15_12","15-15D":"FORM_15_12"};KILLER_ITEMS,KILLER_WINDOW_DAYS={"3.01":"LISTING_DEFICIENCY","4.02":"NON_RELIANCE_ON_FINANCIALS","1.03":"BANKRUPTCY","2.04":"DEBT_ACCELERATION"},365;_AMOUNT,_ATM=re.compile(r"(?:aggregate\s+offering\s+price|gross\s+proceeds|offering\s+price)\s+(?:of\s+)?(?:up\s+to\s+)?(?:approximately\s+)?\$\s?([\d,]+(?:\.\d+)?)\s*(million|billion)?",re.I),re.compile(r"at[\s-]the[\s-]market|equity\s+distribution\s+agreement|(?:controlled\s+equity\s+offering|sales\s+agreement)\s+(?:with|sm)|\"?atm\"?\s+(?:offering|program)",re.I);TOXIC_TERMS={"VARIABLE_CONVERSION":re.compile(r"(?:conversion|exercise)\s+price\s+(?:that\s+)?(?:will\s+)?(?:float|vary|reset|be\s+adjusted\s+based)|variable\s+(?:conversion|exercise)\s+price|floating\s+conversion",re.I),"DISCOUNT_TO_MARKET":re.compile(r"\d{2}(?:\.\d+)?\s?%\s+of\s+the\s+(?:lowest|average)\s+(?:daily\s+)?(?:vwap|volume[\s-]weighted|closing)",re.I),"PREFUNDED_OR_PENNY_WARRANTS":re.compile(r"pre[\s-]funded\s+warrants?",re.I),"RESET_PROVISION":re.compile(r"(?:full[\s-]ratchet|anti[\s-]dilution\s+(?:price\s+)?reset|ratchet\s+provision)",re.I)};load_thresholds=lambda path=POLICY:json.loads(path.read_text(encoding="utf-8"))["thresholds"];parse_offering_text=lambda text,form:((plain:=re.sub(r"\s+"," ",re.sub(r"<[^>]+>"," ",text))),(atm:=_ATM.search(plain)),(amounts:=([float(m.group(1).replace(",",""))*{"million":1e6,"billion":1e9}.get((m.group(2)or "").lower(),1.0)for m in _AMOUNT.finditer(plain[max(0,atm.start()-600):atm.end()+1200])]if atm else[])),{"form":form,"atm":bool(atm),"capacity_usd":max(amounts)if amounts else None,"toxic_terms":sorted(n for n,pat in TOXIC_TERMS.items()if pat.search(plain))})[-1];dilution_flags=lambda offerings,market_cap_usd,shares_yoy,thresholds=None:(((limits:=(thresholds or load_thresholds())),(cap:=max((x["capacity_usd"]for x in offerings if x.get("atm")and x.get("capacity_usd")),default=None))),((ratio:=(cap/market_cap_usd*100 if cap and market_cap_usd else None)),(flags:=[])),(flags.append("ATM_BLOCK")if(ratio is not None and ratio>=limits["atm_block_pct_of_market_cap"])else(flags.append("ATM_OVERHANG")if(ratio is not None and ratio>=limits["atm_overhang_pct_of_market_cap"])else(flags.append("ATM_CAPACITY_UNKNOWN")if(any(x.get("atm")for x in offerings)and ratio is None)else None))),(flags.append("SHARES_BROKEN")if(shares_yoy is not None and shares_yoy*100>=limits["dilution_broken_pct"])else None),(flags.append("TOXIC_FINANCING")if any(x.get("toxic_terms")for x in offerings)else None),{"flags":flags,"atm_capacity_usd":cap,"atm_pct_of_market_cap":None if ratio is None else round(ratio,2)})[-1]
def _ay(form):
 a=str(form)[3:].strip();return a[:-2].strip()if a.endswith("/A")else a
def nt_key(form,period,filed):
 return _ay(form),str(period or "")or str(filed)[:7]
def nt_cured_on(rows,form,filed,nt_period=None):
 a=_ay(form);nt_period=nt_period if nt_period and nt_period<filed else "";return min((r[1]for r in rows if r[0]==a and r[1]>=filed and(not nt_period or len(r)<3 or not r[2]or r[2]>=nt_period)),default=None)
import public_options_provider_gate as core;bs=rules=core
_ai=(score_v5,build_serenity_audit,_today,evaluate_global_symbol,run_global_funnel)
_ORIG_US_GU_HOOKS=(score_v5,build_serenity_audit,facts_metrics_bundle,fpi_overlay)
