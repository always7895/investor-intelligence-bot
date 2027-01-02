import json,re,urllib.error,urllib.request;from datetime import timedelta;from pathlib import Path;import core_primitives as cp
_PC=cp.py_cat();_K=_PC['os_cn'].split('\t');_TS=tuple(_K[6].split(','))
RULES,HEADLINE_MAX,EXCHANGE_TICKER,FOREIGN_TICKER,HALTS_PAGE,ZH_SUFFIX,ADVICE=2,60,re.compile(_PC['s4z']),re.compile(_PC['s50']),_PC['s4y'],re.compile(_PC['s51']),re.compile(_PC['s52'],re.I)
_NC=(cp.safe_read_json(Path(__file__).resolve().parents[1]/_K[0])or{}).get('news_cfg')or{}
FOREIGN_SUFFIX,HALTS,GENERIC=dict(_NC.get(_K[1])or{}),dict(_NC.get('halts')or{}),frozenset(_NC.get('generic')or())
_tg=lambda n:n.tag.rpartition('}')[2]
def feed_root(text):
 r=cp.safe_parse_xml(text,err=_K[2]);cp.req(_tg(r)in('rss','feed','RDF'),_K[3]);return r
def parse(text):
 out=[]
 for n in feed_root(re.sub(_PC['s53'],'',text)).iter():
  if _tg(n)not in('item','entry'):continue
  f={}
  for c in n:f.setdefault(_tg(c),(c.text or c.get('href')or'').strip())
  g=lambda*ks:next((f[k]for k in ks if f.get(k)),'')
  out.append({'title':' '.join(g('title').split()),'link':g('link'),'key':g('guid','id','link'),'language':g('language')[:2].lower(),'issuer':g(_K[4]),'stocks':' ; '.join([g(_K[4]),g(_K[5]),*(c.text or''for c in n if(c.get('domain')or'').endswith('/rss/stock'))]),'ts':cp.parse_utc_flex(g(*_TS)),'symbol':g(_K[7]),'halt':g(_K[8]),'resumed':g(_PC['s56'])})
 return out
class ChineseNames:
 def __init__(s,names,common=()):
  ids={}
  for co,nm in names:
   for fm in{nm,ZH_SUFFIX.sub('',nm)}:
    if len(fm)>=2 and re.search(_PC['s57'],fm)and fm not in common:ids.setdefault(fm,set()).add(co)
  s.ids={k:next(iter(v))for k,v in ids.items()if len(v)==1};s.pattern=re.compile('|'.join(map(re.escape,sorted(s.ids,key=len,reverse=True)))or r'(?!)')
 def find(s,title):
  return{s.ids[g]for m in s.pattern.finditer(title)for g in(m.group(),)if g[len(g)-1:]+title[m.end():m.end()+1]!='晶片'and(len(g)>2 or not re.match(r'[\w%]',title[max(0,m.start()-1):m.start()]))}
def taiwan_names(root):
 out=[]
 for m,sf in('twse','.TW'),('tpex','.TWO'):
  try:out+=[(r['公司代號'].strip()+sf,r['公司名稱'].strip())for r in json.loads((Path(root)/f"{_K[9]}{m}.json").read_text('utf-8'))]
  except(OSError,ValueError,KeyError,TypeError,AttributeError):pass
 return out
def add_short_names(m):
 for c in m.trusted:
  n=m.tokens(m.legal[c])
  if len(n)==2 and n[1]in GENERIC and len(n[0])>=5:m.names.setdefault(n[:1],set()).add(c)
watchlist=lambda root:[r['symbol']for r in(cp.safe_read_json(Path(root)/_K[10])or{}).get(_PC['s2h'])or()if isinstance(r,dict)and r.get('symbol')]
def chinese_names(root,matcher,cards,common):
 import build_identity_shards as b;r=Path(root);fn=b.names_for([s for s in cards if not s.endswith(('.TW','.TWO'))],r/_K[11],r/_K[12])
 return ChineseNames([*taiwan_names(r),*((matcher.cik_of(s)or s,n[0])for s,n in fn.items())],common)
words=lambda nm:{w for w in re.findall(r'[a-z0-9]{3,}',nm.lower())if w not in GENERIC}
def issuer_companies(it,m):
 fd={c for t in EXCHANGE_TICKER.findall(it['stocks'])if(c:=m.cik_of(t))is not None and words(it['issuer'])&words(m.legal[c])}
 if not fd and(c:=m.of_name(it['issuer']))is not None:fd.add(c)
 return fd or{t.replace('.','-')+FOREIGN_SUFFIX[mk]for mk,t in FOREIGN_TICKER.findall(it['stocks'])}
def short(t):
 if len(t)<=HEADLINE_MAX:return t
 c=t[:HEADLINE_MAX-1];return(c.rsplit(' ',1)[0]if' 'in c[HEADLINE_MAX//2:]else c).rstrip(' ,;:')+'…'
def _rf(items,feed,m,zh,now,days,dr):
 out,kd=[],feed['kind']
 for it in items:
  t,lk,at=it['title'],re.sub(_PC['s55'],_K[13],re.sub(r'^http:','https:',it['link'])),it['ts']
  if kd=='halts':rs,lk=HALTS.get(it['halt']),HALTS_PAGE;t=rs and(_K[14]if it['resumed']else _K[15]).format(rs);it['key']=f"{it['symbol']}{it['halt']}{at}"
  if at is None or now-at>timedelta(days=days):dr['NO_TIME'if at is None else'OLD_ITEM']+=1;continue
  if not t or not lk.startswith('https://')or it['language']not in('','en','zh'):dr['NOT_USED']+=1;continue
  if kd=='issuer':fd=issuer_companies(it,m)
  elif kd in('halts','company'):c=m.cik_of(it['symbol']or feed.get('company',''));fd={c}if c is not None else{feed['company']}if feed.get('company')else set()
  else:fd=zh.find(t)if re.search(_PC['s57'],t)else m.find(t)
  if not fd:dr['NO_COMPANY']+=1
  k=re.sub(r'\W+','',t.lower())if feed['group']=='wire'else it['key']
  out+=[[feed['group'],cp.sha256_hex(k)[:12],co,cp.utc_iso(min(at,now)),short(t),feed['label'],lk]for co in sorted(fd,key=str)]
 return out
rows=lambda text,feed,m,zh,now,days,dr:_rf(parse(text),feed,m,zh,now,days,dr)
def fetch(url,ua,val,mb):
 try:
  with cp._SAFE_OPENER.open(urllib.request.Request(url,headers={'User-Agent':ua,'Accept':_PC['s54'],**val}),timeout=20)as r:
   b=cp.read_bounded_stream(r,mb,err=_K[16],exc_cls=ValueError);sn={_K[17]:r.headers.get('ETag'),_K[18]:r.headers.get('Last-Modified')};return b,{k:v for k,v in sn.items()if v}
 except urllib.error.HTTPError as e:
  if e.code==304 and val:return None,val
  raise
def read(get,url,cached,feed,m,zh,now,days,dr):
 kn=cached if cached.get('rules')==RULES else{};b,sn=get(url,kn.get('seen')or{})
 if b is None:return list(kn.get('obs')or()),{'rules':RULES,'seen':sn,'newest':str(kn.get('newest')or'')}
 it=parse(b.decode('utf-8-sig','replace'))
 return _rf(it,feed,m,zh,now,days,dr),{'rules':RULES,'seen':sn,'newest':max((cp.utc_iso(i['ts'])for i in it if i['ts']and i['ts']<=now),default='')}
for_heat=lambda fd,now,days:(f:=cp.utc_iso(now-timedelta(days=days)))and[r[:4]for r in fd if len(r)==4 or isinstance(r[2],int)and r[3]>=f]
def newest(fd,prev,now,days):
 f=cp.utc_iso(now-timedelta(days=days));b={c:list(r)for c,r in(prev or{}).items()if r[0]>=f}
 for r in fd:
  if len(r)==7 and r[3]>=max(f,b.get(str(r[2]),[''])[0]):b[str(r[2])]=list(r[3:])
 return b
def event_rows(pl,cos):
 tk={str(c['cik']):c['tickers']for c in cos}
 return{s:[r[0][:10],'0',*r[1:]]for c,r in(pl.get('news')or{}).items()if not ADVICE.search(r[1])for s in tk.get(c,[c]if not c.isdigit()else[])}
