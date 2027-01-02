import json,re;from datetime import date,timedelta;from pathlib import Path;from urllib.parse import urlsplit;import core_primitives as cp
_PC=cp.py_cat();_K=_PC['os_ss'].split('\t');_FS,_KS=_K[33].split(','),_K[34].split(',')
STATE,NO_ANSWER_DAYS,PAUSE_DAYS=_K[0],3,10
_SC=(cp.safe_read_json(Path(__file__).resolve().parents[1]/_K[1])or{}).get('silence_cfg')or{}
CLOSED_DAYS,OTHER,PRICE_ROW=dict(_SC.get('closed_days')or{}),tuple((int(d),p)for d,p in(_SC.get('other')or()))+((45,'NASDAQ_EU'),),{'US':_K[2],'TAIWAN':_K[3]}
def _directory(rd,rt,nw):
 import build_identity_shards as d;a={f['id']:f['sha256']for f in rd(_K[12])['feeds']if not f.get(_K[13])};return{f:a.get(f)for f in d.FEEDS if f!='hkex-zh'}
def _closes(rd,rt,nw):
 import build_price_shards as p;sh,fd=rd(_K[14])['shards'],{}
 for f,(m,_)in p.FEEDS.items():
  s=sh.get(m)or{};own={i for i,x in enumerate(s.get('sources')or())if x.get('id')==f and not x.get(_K[15])};rs=[r for r in(s.get('rows')or{}).values()if r[len(r)-1]in own]
  fd[(PRICE_ROW.get(m,_PC['soh']),'price:'+f)]=p._mode(rs)or[r[0]for r in rs]
 for m in _K[16].split():
  if m in sh:
   s=sh[m]or{};cy={i for i,x in enumerate(s.get('sources')or())if x.get(_K[15])}
   fd[(_PC['soh'],'price:'+m.lower())]=p._mode([r for r in(s.get('rows')or{}).values()if isinstance(r,list)and len(r)>2 and r[len(r)-1]not in cy])
 return fd
def _rates(rd,rt,nw):
 import build_price_shards as p;fx=rd(_K[17])['fx']
 return{'ecb':fx.get('ecb_as_of'),**{'rate:'+c:fx['rates'].get(c,{}).get('as_of')for c in p.TARGET_CURRENCIES if c!='USD'and not fx['rates'].get(c,{}).get('source','').startswith('eu_ecb')}}
def _news(rd,rt,nw):
 fs=json.loads((Path(rt)/_K[18]).read_text('utf-8'))['rss']['feeds']
 return{('newsroom:'if fs.get(n,{}).get('kind')=='company'else'')+n:s.get('newest')for n,s in rd(_K[19])['payload']['sources'].items()if s.get('reason')!='DISABLED'}
def _notices(rd,rt,nw):
 d,fd=rd(_K[20]),{}
 for s in d['source_status']:n='notices:'+(urlsplit(s['source']).hostname or s['source']);fd[n]=fd.get(n)or s.get('source_sha256')or(s['status']==_K[21]and d['retrieved_at'][:10])
 return fd
def _announcements(rd,rt,nw):
 d=rd(_K[22]);return{sr:(s['status']=='OK'or s.get('reason')==_K[23])and max((r[0]for rs in d['rows'].values()for r in rs if r[3]==sr),default='none')for sr,s in d['sources'].items()if(sr,s.get('n'))!=('AFM',0)}
_receipts=lambda rd,src:{urlsplit(r['url']).hostname:r['sha256']for r in rd(_K[24])['receipts']if r['source']==src and r['bytes']>100}
def _macro(rd,rt,nw):
 pr=_receipts(rd,'bls_ppi')and rd(_K[25])['series'];return{'treasury':(rd(_K[24]).get(_K[26])or{}).get('date'),'bls-ppi':pr and max(ps[len(ps)-1][0]for ps in pr.values())}
_filings=lambda rd,rt,nw:{'8-K':max((str(r[0])for v in rd(_K[27])['payload']['records'].values()for r in v.get('k8')or()),default=None)}
_full_index=lambda rd,rt,nw:{'filing-index':max(f[0]for f in rd(_PC['son']+max(p.name for p in(Path(rt)/_PC['sol']).glob('*.json')))['filers'].values())}
_options=lambda rd,rt,nw:(d:=rd(_K[28]))and{'options:'+m:h.get('healthy')and d['generated_at'][:10]for m,h in d['collection']['chain_health'].items()}
def _unless_overdue(end,now):
 y,m=divmod(int(end[:4])*12+int(end[5:7])+3,12);fl=date(y,m+1,1)-timedelta(1)
 return end if now.date()<=fl+timedelta((90 if fl.month==12 else 45)+14)else None
def _tq(rd,rt,nw):
 st=rd(_K[29])['payload']['tw_ytd_state'];return{'quarters:'+sf:cp.try_do(lambda:_unless_overdue(max(v['end']for k,v in st.items()if k.split('|')[0].endswith('.'+sf)),nw))for sf in('TW','TWO')}
READERS=((_K[4],_directory),(_PC['soh'],_closes),(_K[2],lambda rd,rt,nw:{_KS[0]:max(v['u']for v in rd(_K[30])['payload']['names'].values()if v.get('s')=='OK')}),(_K[5],_rates),(_PC['soi'],_news),(_PC['soi'],_notices),(_PC['soi'],_announcements),(_PC['soi'],lambda rd,rt,nw:{_KS[1]:rd(_K[31])['payload']['notices']}),(_K[6],_macro),(_K[7],lambda rd,rt,nw:{'revenue:'+h:_receipts(rd,_PC['som']).get(h)for h in(_PC['se9'],_PC['sea'])}),(_K[8],_tq),(_K[8],lambda rd,rt,nw:{_PC['sok']:max(rd(_K[29])['payload']['fetched_at'].values())[:10]}),(_K[9],lambda rd,rt,nw:{_KS[2]:(Path(rt).parent/_K[32]).read_bytes()}),(_K[9],_filings),(_K[9],_full_index),(_K[9],lambda rd,rt,nw:{_KS[3]:rd(_FS[0])['generated_at'][:10]}),(_K[10],lambda rd,rt,nw:{'13f':_unless_overdue(rd(_FS[1])['filing']['period'],nw)}),(_K[11],_options),(_K[11],lambda rd,rt,nw:{_KS[4]:rd(_FS[2])['generated_at']}),(_K[11],lambda rd,rt,nw:{_KS[5]:rd(_FS[3])['generated_at'][:10]}),(_PC['soj'],lambda rd,rt,nw:{_KS[6]:max(rs[len(rs)-1]['captured_at'][:10]for rs in rd(_FS[4]).values()if rs)}),(_PC['soj'],lambda rd,rt,nw:{_KS[7]:max(r[3]for r in rd(_FS[5])['rows'].values())}))
def _scan(root,now):
 c,fd,fl={}, {},set()
 def rd(n):
  if n not in c:c[n]=cp.rjson(Path(root)/'data/cache'/n)
  return c[n]
 for rw,fn in READERS:
  try:it=fn(rd,root,now)
  except Exception:
   fl.add(rw)
   if fn is _closes:fl.update(PRICE_ROW.values())
   continue
  for f,mk in it.items():fd['/'.join(f if isinstance(f,tuple)else(rw,f))]=cp.sha256_hex(mk if isinstance(mk,bytes)else str(mk))[:12]if mk else None
 return fd,fl
marks=lambda root,now:_scan(root,now)[0]
def _state(root):
 st=cp.safe_read_json(Path(root)/STATE);return{k:v for k,v in st.items()if isinstance(v,list)and len(v)==3 and all(cp.parse_iso_day(d)for d in v[1:])}if isinstance(st,dict)else{}
def watch(root,now):
 old,td,nw=_state(root),str(now.date()),{};sn,fl=_scan(root,now)
 for f,mk in sn.items():bf,ch,an=old.get(f)or(None,td,td);ch=min(ch,td);nw[f]=[bf,ch,min(an,td)]if mk is None else[mk,ch if mk==bf else td,td]
 for f,e in old.items():
  if f not in nw and f.partition('/')[0]in fl:nw[f]=[e[0],min(e[1],td),min(e[2],td)]
 if nw:cp.atomic_write_json(Path(root)/STATE,nw)
def silent(root,now):
 fd,ago={},lambda d:(now.date()-date.fromisoformat(d)).days
 for k,(_,ch,an)in _state(root).items():
  nm=k.partition('/')[2];ps=next((d for d,ns in OTHER if re.match(ns,nm)),PAUSE_DAYS)
  if ago(an)>CLOSED_DAYS.get(nm,NO_ANSWER_DAYS):fd[k]=('no answer',an)
  elif ago(ch)>ps:fd[k]=('nothing new',ch)
 return fd
