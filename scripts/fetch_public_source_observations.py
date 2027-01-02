import argparse,json,platform,re,ssl,sys;from datetime import datetime,timedelta,timezone;from decimal import Decimal;from pathlib import Path
_a=Path(__file__).resolve().parent;str(_a)in sys.path or sys.path.insert(0,str(_a))
import core_primitives as cp;_PC=cp.py_cat();_K=_PC['os_fpo'].split('\t');_4,_R=re.fullmatch,lambda c,i:cp.req(c,'TAIFEX_EOD_'+_K[i])
SOURCE,URL,MAX_BYTES,TAIPEI,FIELDS,PRICES=_K[0],_K[1],24000000,timezone(timedelta(hours=8)),frozenset(_K[2].split()),tuple(_K[3].split())
TEXT=('Date','Contract','ContractMonth(Week)','CallPut','TradingSession','TradingHalt');_e,_g,_j={'買權':'call','賣權':'put'},{'一般':'REGULAR','盤後':'AFTER_HOURS'},{'':'NOT_REPORTED','是':'HALTED','否':'NOT_HALTED'}
_T=(cp.safe_read_json(_a.parent/_K[4])or{}).get(_K[5])or{};_b,_i=dict(_T.get('attr')or{}),dict(_T.get('base')or{})
def number(raw,*,integer=False,positive=False):
 if(b:=raw.strip())in('','-','--','---'):_R(not positive,7);return
 _R(_4(_PC['s9g'],b)is not None,6);a=Decimal(b);_R(a<=2**53-1 and not(positive and a<=0)and not(integer and a!=a.to_integral_value()),6);return int(a)if integer else float(a)
def parse(rows,retrieved,content_sha256):
 _R(isinstance(rows,list)and 1<=len(rows)<=60000,8);i,h,o,l=retrieved.astimezone(TAIPEI).date(),[],set(),set()
 for a in rows:
  _R(isinstance(a,dict)and set(a)==FIELDS,9);_R(all(isinstance(v,str)and len(v)<=64 for v in a.values()),10);a={**a,**{k:a[k].strip()for k in TEXT}};c,g,d,k,s0,f0=*(a[x]for x in TEXT),;b=a['StrikePrice']
  _R(_4('[0-9]{8}',c)is not None and(f:=cp.parse_iso_day(f'{c[:4]}-{c[4:6]}-{c[6:]}'))is not None,11);l.add(f);_R(0<=(i-f).days<=14,12);_R(len(l)==1,13)
  _R(_4('[A-Z0-9]{1,12}',g)is not None and _4(_PC['s9n'],d)is not None and 1<=int(d[4:6])<=12,14);_R(k in _e and s0 in _g and f0 in _j,15)
  j,m,e,p=number(b,positive=True),_e[k],_g[s0],{x:number(a[x])for x in PRICES};_R((u:=(g,d,Decimal(b.strip()),m,e))not in o,16);o.add(u)
  hi,lo,rb,qa=p['High'],p['Low'],p['BestBid'],p['BestAsk'];n=p['Open'],hi,lo,p['Close'];_R(all(v is None for v in n)or None not in n and lo<=n[0]<=hi and lo<=n[3]<=hi,17)
  h.append({**_i,'contract_code':g,_PC['s9h']:d,'option_type':m,'strike':j,_PC['s9i']:b,'trade_date':f.isoformat(),_PC['s9j']:e,_PC['s9k']:_j[f0],'open':n[0],'high':hi,'low':lo,_K[26]:n[3],_PC['s9l']:p['SettlementPrice'],'last_best_bid':rb,'last_best_ask':qa,_K[25]:number(a['Volume'],integer=True),_PC['s9m']:number(a['OpenInterest'],integer=True),_K[24]:(i-f).days,'quote_status':_K[18]if not(rb and qa)else _K[19]if rb>qa else _K[20],'attribution':{**_b,'data_date':f.isoformat(),'source_year':f.year},'retrieved_at':retrieved.isoformat(),_K[27]:content_sha256})
 return h
def main(argv=None):
 f=argparse.ArgumentParser();A=f.add_argument;A('--fetch',action='store_true',required=True,help=_PC['s9f']);A('--source',choices=(SOURCE,),required=True);A('--output',type=Path,required=True);d=f.parse_args(argv)
 try:
  c=cp.https_fetch_retry(cp.make_https_getter(allowed_hosts={_PC['s9o']},headers={'User-Agent':_PC['s9p'],'Accept':_PC['s1h']},max_bytes=MAX_BYTES,use_certifi=True,exc_cls=ValueError),URL)
  a=parse(json.loads(c.decode('utf-8-sig'),object_pairs_hook=cp._no_dup_pairs),datetime.now(timezone.utc),cp.sha256_hex(c));b={'python':platform.python_version(),'openssl':ssl.OPENSSL_VERSION,'transport':'CERTIFI'if'certifi'in sys.modules else'SYSTEM'}
  cp.atomic_write_json(d.output,{'schema_version':1,'status':'OK','mode':_K[21],'runtime':b,_K[22]:False,'sources':[{'source_id':SOURCE,'status':'OK',_K[23]:len(a),'warnings':[]}],'items':a},indent=2,newline=True)
 except Exception as e:print(json.dumps({'status':'FAILED','source_id':SOURCE,'failure_code':g if _4('[A-Z][A-Z0-9_:]+',g:=str(e))else type(e).__name__}),file=sys.stderr);return 1
 print(json.dumps({'status':'OK','source_id':SOURCE,_K[23]:len(a),'trade_date':a[0]['trade_date'],'transport':b['transport']}));return 0
if __name__=='__main__':raise SystemExit(main())
