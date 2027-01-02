import argparse,re,sys;from datetime import date,datetime,timedelta,timezone;from pathlib import Path
ROOT=Path(__file__).resolve().parents[1];sys.path[:0]=[str(ROOT/'scripts')]
import core_primitives as cp;_PC=cp.py_cat();_K=_PC['os_ed'].split('\t');_FM=tuple(_K[16].split(','))
SCHEMA,OUTPUT,QUOTE_URL,FIELDS=_K[0],_K[1],_PC['s9a'],_K[2];BATCH,MAX_NAMES,DAILY_CALLS,FRESH_HOURS,MAX_BYTES,SAME_REPORT_DAYS,UNSEEN_DAYS,HORIZON_DAYS,YIELD_DAYS=200,600,8,20,4000000,3,10,366,7
_day=lambda t:cp.try_call(lambda:date.fromisoformat(t),None,(TypeError,ValueError))
_read=lambda root,nm:d if isinstance(d:=cp.safe_read_json(Path(root)/nm),dict)else{}
_rows=lambda doc:{s:r for s,r in(doc.get('rows')if isinstance(doc.get('rows'),dict)else{}).items()if isinstance(r,list)and len(r)==4 and _day(r[0])and _day(r[3])}
_adr_of=lambda root:{k:r['adr']for k,r in(_read(root,_K[3]).get('listings')or{}).items()if r.get('adr')}
names=cp.card_universe_symbols;_co=lambda s,a:re.sub(r'-[A-Z](?=\.|$)','',a.get(s,s));_lr=lambda d,*rs:any(r and abs((d-r).days)<=SAME_REPORT_DAYS for r in rs)
def parse_quote(q,now):
 off,td=cp.finite_float(q.get(_PC['s9c']))or 0.,now.date()
 lc=lambda k:cp.try_call(lambda:datetime.fromtimestamp(st+off/1000,timezone.utc).date(),None,(OverflowError,OSError,ValueError))if(st:=cp.finite_float(q.get(k)))and st>0 else None
 st,sr,en=(lc(k)for k in FIELDS.split(',')[:3]);rp=st if st and(st<td or sr and sr>td and st<=td)else None
 ah=[d for d in(st,sr)if d and d!=rp and td<=d<=td+timedelta(HORIZON_DAYS)]
 return(min(ah),int(q.get(_PC['s9d'])is not False or sr!=en))if ah else None,rp
def merge(own,other):
 if not(own and other):return own or(other and(other[0],1,other[2]))
 return(f[0],1,f[2])if abs((own[0]-other[0]).days)>SAME_REPORT_DAYS and(f:=min(own,other,key=lambda r:r[0]))else own
def last_reports(root):
 return{s:max(ds)for s,r in((_read(root,_K[4]).get('payload')or{}).get('records')or{}).items()if(ds:=[d for row in r.get('k8')or[]if len(row)>1 and row[1]=='2.02'and(d:=_day(row[0]))])}
def update(old_rows,asked,quotes,filed,now,adr_of):
 td,pr,gp=now.date(),{q['symbol'].upper():parse_quote(q,now)for q in quotes if isinstance(q.get('symbol'),str)},{}
 for s in pr:gp.setdefault(_co(s,adr_of),[]).append(s)
 rows,us={s:r for s,r in old_rows.items()if _day(r[0])>=td},{s:(*fd,'yahoo')for s,(fd,rp)in pr.items()if fd and not _lr(fd[0],rp,filed.get(s))}
 for s in asked:
  b=us.get(s)
  for tw in gp.get(_co(s,adr_of),[]):
   if tw!=s and tw in us:b=merge(b,(*us[tw][:2],f'yahoo:{tw}'))
  rp=pr.get(s,(None,None))[1],filed.get(s)
  if b and not _lr(b[0],*rp):rows[s]=[b[0].isoformat(),b[1],b[2],td.isoformat()]
  elif s in rows and _lr(_day(rows[s][0]),*rp):del rows[s]
 return rows
def update_yields(old,quotes,now):
 td=now.date();kp={s:r for s,r in old.items()if isinstance(r,list)and len(r)==3 and _day(r[1])and(td-_day(r[1])).days<=YIELD_DAYS}
 for q in quotes:
  s,tr,fw,cc=str(q.get('symbol')or'').upper(),cp.finite_float(q.get('trailingAnnualDividendYield')),cp.finite_float(q.get('dividendYield')),q.get('currency')
  p=(round(100*tr,2)if 0<tr<=.25 else round(fw,2)if tr==0. and fw is not None and 0<fw<=25 else None)if tr is not None else(round(fw,2)if fw is not None and 0<=fw<=25 else None)
  if not(cc and cc==q.get(_PC['s9e'])and not s.endswith('.L')):p=None
  if s and p is not None:kp[s]=[p,td.isoformat(),cc]
  else:kp.pop(s,None)
 return kp
def _tw_y(root,now):
 cd=Path(root)/_PC['s5m']
 if not cd.is_dir():return{}
 try:
  import hashlib,global_free_sources as g;out,cut={},now.timestamp()-YIELD_DAYS*86400
  for src in('twse','tpex'):
   fp=cd/(hashlib.sha256(g.SRC[src]['urls']['valuation'].encode()).hexdigest()[:32]+'.bin')
   if not fp.is_file()or fp.stat().st_mtime<cut:continue
   for r in g._rows(fp.read_bytes()):
    c,v=next((str(r[k]).strip()for k in g.CFG[_PC['s6j']]if r.get(k)),''),g._b(next((r[k]for x in g._g['valuation']['yield_pct']for k in r if str(k).strip().startswith(x)),None))
    if c and v is not None and 0<=v<=25:out[c+g.SRC[src]['suffix']]=round(v,2)
  return out
 except Exception:return{}
dividend_yields=lambda root,now:{**{s:r[0]for s,r in update_yields(_read(root,OUTPUT).get('dividends')or{},[],now).items()},**_tw_y(root,now)}
def _yahoo(syms):
 import yfinance as yf;r=yf.Ticker(syms[0])._data.get(QUOTE_URL,params={'symbols':','.join(syms),'fields':FIELDS});r.raise_for_status();cp.req(len(r.content)<=MAX_BYTES,_K[6]);return r.json()['quoteResponse']['result']
def run(root,now,fetch=_yahoo):
 import build_price_shards as pr;now=now.astimezone(timezone.utc);path,st,doc,td=Path(root)/OUTPUT,Path(root)/_K[5],_read(root,OUTPUT),now.date()
 if(md:=cp.parse_utc_iso(doc.get('generated_at')))and timedelta(0)<=now-md<timedelta(hours=FRESH_HOURS):return _K[7]
 if pr.yahoo_cooldown(path=st)>0:return _K[8]
 cl=doc.get('calls')or[];used,ak=cl[1]if cl[:1]==[td.isoformat()]else 0,names(root)[:MAX_NAMES];bs=[ak[i:i+BATCH]for i in range(0,len(ak),BATCH)]
 if not bs:return _K[9]
 if used+len(bs)>DAILY_CALLS:return _K[10]
 qs,an,er=[],[],None
 for b in bs:
  used+=1
  try:
   rs=[q for q in fetch(b)if isinstance(q,dict)and str(q.get('symbol')).upper()in b]
   if not rs:er='EMPTY';break
   qs+=rs;an+=b
  except Exception as e:
   er=type(e).__name__
   if'RateLimit'in er or'429'in str(e):pr.yahoo_mark(True,path=st)
   break
 if qs and not er:pr.yahoo_mark(False,path=st)
 old=_rows(doc);cp.atomic_write_json(path,{'schema':SCHEMA,'generated_at':doc.get('generated_at')if er else cp.utc_iso(now),'calls':[td.isoformat(),used],'rows':update(old,an,qs,last_reports(root),now,_adr_of(root))if qs else old,'dividends':update_yields(doc.get('dividends')or{},qs,now)});return f'FAILED:{er}'if er else'OK'
def _nw(d):
 while d.weekday()>=5:d+=timedelta(1)
 return d
def _sq(a,td):
 for _ in range(12):
  if a>=td:break
  a+=timedelta(91)
 a=_nw(a);return{'ed':a.isoformat(),'es':1}if 0<=(a-td).days<=HORIZON_DAYS else None
def _pit_est_dates(root,today,missing):
 out={}
 if not missing:return out
 for s in missing:
  if s.endswith(('.TW','.TWO'))and(nx:=next((d for y in(today.year,today.year+1)for m,dy in((3,31),(5,15),(8,14),(11,14))if(d:=_nw(date(y,m,dy)))>=today),None)):out[s]={'ed':nx.isoformat(),'es':1}
 if not(rem:=[s for s in missing if s not in out and'.'in s]):return out
 try:
  import global_universe as gu
  if(c:=gu.open_runtime_store(Path(root)))is not None:
   try:
    for sym,fd,pe in c.execute(_K[11].format(','.join('?'*len(rem))),rem):
     if(anc:=_day(fd)or(_day(pe)+timedelta(45)if _day(pe)else None))and(h:=_sq(anc,today)):out[str(sym).upper()]=h
   finally:gu.close_safely(c)
 except Exception:pass
 return out
def _us_pit_est_dates(root,today,missing):
 r,out,us=Path(root),{},[s for s in missing or()if'.'not in s]
 if not us:return out
 pd,vd=r.parent/_K[12],r/_K[13];tp=next((p for p in(r/_K[14],r.parent/_K[15])if p.is_file()),None)
 if not tp or not(pd.is_dir()or vd.is_dir()):return out
 ck,af={str(v.get('ticker')or'').upper():int(v['cik_str'])for v in(cp.safe_read_json(tp)or{}).values()if isinstance(v,dict)and v.get('cik_str')},today.isoformat()
 for s in us:
  if not(c:=ck.get(s)):continue
  pg=pd/f'CIK{c:010d}.json.gz';doc=cp.safe_read_gzip_json(pg)if pg.is_file()else cp.safe_read_json(vd/f'CIK{c:010d}.json')
  if not isinstance(doc,dict):continue
  fds=sorted({d for row in(doc.get('i')or())if isinstance(row,list)and len(row)>=2 and str(row[1]).startswith(_FM)and(d:=_day(str(row[0])[:10]))and str(row[0])[:10]<=af})
  if len(fds)<2:fm=(doc.get('facts')or{}).get('us-gaap')or{};fds=sorted({d for _,tg in cp.REVENUE_TAGS for u in((fm.get(tg)or{}).get('units')or{}).values()for rw in u or()if isinstance(rw,dict)and str(rw.get('form')or'').startswith(_FM[:2])and(d:=_day(str(rw.get('filed')or'')[:10]))and str(rw.get('filed')or'')[:10]<=af})
  if len(fds)>=2 and 75<=(fds[len(fds)-1]-fds[len(fds)-2]).days<=115 and(h:=_sq(fds[len(fds)-1]+timedelta(91),today)):out[s]=h
 return out
def merge_pit_ed(yr,pr,today):
 if type(today)is not date:return{}
 out={}
 for rs,fe in(yr,False),(pr,True):
  if not isinstance(rs,dict):continue
  for k,_,e in sorted(((str(s).strip().upper(),s,v)for s,v in rs.items()if isinstance(s,str)),key=lambda t:(t[0],t[1]!=t[0],t[1])):
   if k and k not in out and isinstance(e,dict)and isinstance(es:=e.get('ed'),str)and len(es)==10 and(d:=_day(es))is not None and d.isoformat()==es and 0<=(d-today).days<=HORIZON_DAYS:out[k]={'ed':es,'es':1 if fe else int(bool(e.get('es',0)))}
 return{k:out[k]for k in sorted(out)}
def fields(root,now):
 td,fl,yh=now.astimezone(timezone.utc).date(),last_reports(root),{}
 for s,r in _rows(_read(root,OUTPUT)).items():
  if(d:=_day(r[0]))>=td and not _lr(d,fl.get(s)):yh[s]={'ed':r[0],'es':int(r[1]!=0 or(td-_day(r[3])).days>UNSEEN_DAYS)}
 yh,ak=merge_pit_ed(yh,{},td),names(root)[:MAX_NAMES]
 return merge_pit_ed(yh,{**_pit_est_dates(root,td,[s for s in ak if'.'in s and s not in yh]),**_us_pit_est_dates(root,td,[s for s in ak if'.'not in s and s not in yh])},td)
def main():
 p=argparse.ArgumentParser();p.add_argument('--root',type=Path,default=ROOT);r=p.parse_args().root;st=run(r,cp.utc_now());print(f"EARNINGS_DATES {st} names={len(names(r))} dates={len(fields(r,cp.utc_now()))}");return int(st.startswith('FAILED'))
if __name__=='__main__':raise SystemExit(main())
