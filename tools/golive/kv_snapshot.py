import argparse,hashlib,json,os,re,shutil,subprocess,sys,time,urllib.error,urllib.parse,urllib.request,uuid;from pathlib import Path
_PC=json.loads((Path(__file__).resolve().parents[2]/"config/py-catalog-v1.json").read_text("utf-8"))
_K=_PC["os_kv"].split("\t");DEFAULT_BASE,POINTER,_RX,SCHEMA,_WCFG,_WBIN=*_K[:6],;DEFAULT_NS,RUN_ID,MAX_PUTS="96142af40b5d4213862d5483fe3a66da",re.compile(_RX),16
class SnapshotError(RuntimeError):pass
fail,sha,q,E=SnapshotError,lambda b:hashlib.sha256(b).hexdigest(),lambda s:urllib.parse.quote(s,safe=""),lambda i:SnapshotError("KV_SNAPSHOT_"+_K[i])
def check_base(b):
 u=urllib.parse.urlparse(b)
 if u.scheme=="https"and u.hostname or u.scheme=="http"and u.hostname in("127.0.0.1","localhost","::1"):return b.rstrip("/")
 raise E(9)
def refresh_token(cd,b):
 if b.rstrip("/")!=DEFAULT_BASE or cd is None or os.environ.get("CLOUDFLARE_API_TOKEN","").strip():return"SKIPPED"
 if not(n:=shutil.which("node"))or not(w:=Path(cd)/_WBIN).is_file():return"REFRESH_FAILED"
 try:return"REFRESH_RAN"if subprocess.run([n,str(w),"whoami"],cwd=str(cd),stdin=subprocess.DEVNULL,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL,timeout=120).returncode==0 else"REFRESH_FAILED"
 except(OSError,subprocess.TimeoutExpired):return"REFRESH_FAILED"
def token():
 if t:=os.environ.get("CLOUDFLARE_API_TOKEN","").strip():return t
 f=[]
 for p in[Path(os.environ[a])/b for a,b in(("XDG_CONFIG_HOME",_WCFG),("APPDATA","xdg.config/"+_WCFG),("USERPROFILE",_WCFG),("HOME",_WCFG))if os.environ.get(a)]:
  try:
   if m:=re.search(r'^\s*(?:oauth_token|api_token)\s*=\s*"([^"]+)"',p.read_text("utf-8"),re.M):f.append((p.stat().st_mtime,m[1]))
  except OSError:pass
 if f:return max(f)[1]
 raise E(10)
class Client:
 def __init__(s,base,account,ns):
  s.base=check_base(base)
  if not account:raise E(11)
  s.token,s.puts,s.non_get,s.root=token(),0,0,f"{s.base}/accounts/{q(account)}/storage/kv/namespaces/{q(ns)}"
 def _req(s,m,u,body=None,ct=None):
  if m!="GET":s.non_get+=1
  for i in range(3):
   try:
    with urllib.request.urlopen(urllib.request.Request(u,data=body,method=m,headers={"Authorization":"Bearer "+s.token,**({"Content-Type":ct}if ct else{})}),timeout=30)as r:return r.status,r.read()
   except urllib.error.HTTPError as e:
    if e.code in(429,500,502,503,504)and i<2:time.sleep(.5*(i+1));continue
    return e.code,e.read()
   except(urllib.error.URLError,OSError,TimeoutError):
    if i<2:time.sleep(.5*(i+1));continue
    raise E(12)from None
 def get(s,k):
  c,b=s._req("GET",s.root+"/values/"+q(k))
  if c==200:return b
  if c!=404:raise fail(f"KV_SNAPSHOT_GET_HTTP_{c}")
 def list(s,pfx):
  o,a=[],""
  while 1:
   c,b=s._req("GET",s.root+"/keys?"+urllib.parse.urlencode({"prefix":pfx,"limit":"1000",**({"cursor":a}if a else{})}))
   if c!=200:raise fail(f"KV_SNAPSHOT_LIST_HTTP_{c}")
   d=json.loads(b);o+=d.get("result")or[]
   if not(a:=(d.get("result_info")or{}).get("cursor")or""):return o
 def put(s,k,v,exp,meta):
  if s.puts>=MAX_PUTS:raise E(13)
  s.puts+=1;u,t=s.root+"/values/"+q(k)+(f"?expiration={int(exp)}"if exp else""),"application/octet-stream"
  if meta is not None:bd="----kv"+uuid.uuid4().hex;f=_K[24];v,t=(f%(bd,"value")).encode()+v+("\r\n"+f%(bd,"metadata")).encode()+json.dumps(meta).encode()+(f"\r\n--{bd}--\r\n").encode(),"multipart/form-data; boundary="+bd
  if(c:=s._req("PUT",u,v,t)[0])!=200:raise fail(f"KV_SNAPSHOT_PUT_HTTP_{c}")
def pointer_run(raw):
 try:a=json.loads(raw.decode()).get("run_id")
 except(ValueError,UnicodeError,AttributeError):raise E(7)from None
 if not isinstance(a,str)or not RUN_ID.match(a):raise E(7)
 return a
def capture(c,out):
 if out.exists():raise E(14)
 if(g:=c.get(POINTER))is None:raise E(8)
 f=pointer_run(g);d={r["name"]:r for r in c.list(f"snapshot:{f}:")}
 if len(d)>=MAX_PUTS:raise E(13)
 out.mkdir(parents=True);e=[]
 for i,b in enumerate(sorted(d)+[POINTER]):
  if(a:=g if b==POINTER else c.get(b))is None:raise E(15)
  n=f"k{i:03d}.bin";(out/n).write_bytes(a);r=d.get(b,{});e.append({"name":b,"file":n,"bytes":len(a),"sha256":sha(a),"expiration":r.get("expiration"),"metadata":r.get("metadata")})
 (out/"index.json").write_text(json.dumps({"schema":SCHEMA,"run_id":f,"captured_utc":time.strftime("%Y-%m-%dT%H:%M:%SZ",time.gmtime()),"keys":e},indent=1,sort_keys=True),"utf-8");return{"keys":len(e),"run_id":f}
def livecheck(c):
 if(d:=c.get(POINTER))is None:raise E(8)
 b=pointer_run(d);a=[r["name"]for r in c.list(f"snapshot:{b}:")]
 if not a:raise E(16)
 if any(c.get(n)is None for n in a):raise E(17)
 if c.non_get:raise E(18)
 return{"pointer":"present","run_id":b,"run_keys":len(a),"all_readable":True,"writes":c.non_get}
compare=lambda c,doc,src:[a["name"]for a in doc["keys"]if c.get(a["name"])!=(src/a["file"]).read_bytes()]
def load(src):
 try:a=json.loads((src/"index.json").read_text("utf-8"))
 except(OSError,ValueError):raise E(6)from None
 k=a.get("keys")
 if a.get("schema")!=SCHEMA or not k or len(k)>MAX_PUTS or k[-1]["name"]!=POINTER or any(not isinstance(b.get("file"),str)or not re.fullmatch(r"k\d{3}\.bin",b["file"])for b in k):raise E(6)
 if any(sha((src/b["file"]).read_bytes())!=b["sha256"]for b in k):raise E(19)
 return a
def restore(c,src,dry):
 g,e=load(src),time.time();x=lambda b:(f:=b.get("expiration"))and f<=e+60
 if any(map(x,g["keys"])):raise E(20 if x(g["keys"][-1])else 21)
 for b in g["keys"]:
  if not dry:c.put(b["name"],(src/b["file"]).read_bytes(),b.get("expiration"),b.get("metadata"))
 if dry:return{"would_put":len(g["keys"]),"skipped_expired":0}
 if compare(c,g,src):raise E(22)
 return{"put":len(g["keys"]),"skipped_expired":0,"readback":"BYTE_EQUAL"}
def main(argv=None):
 ap=argparse.ArgumentParser();A=ap.add_argument;A("command",choices=["capture","restore","verify","pointer","livecheck"]);A("--dir",type=Path);A("--base-url",default=os.environ.get("CLOUDFLARE_API_BASE_URL",DEFAULT_BASE));A("--account-id",default=os.environ.get("CLOUDFLARE_ACCOUNT_ID",""));A("--namespace-id",default=DEFAULT_NS);A("--dry-run",action="store_true");A("--wrangler-cloud",type=Path);a=ap.parse_args(argv)
 try:
  if refresh_token(a.wrangler_cloud,a.base_url)=="REFRESH_FAILED":print("KV_SNAPSHOT_NOTE refresh failed; using stored credential",file=sys.stderr)
  c,r=Client(a.base_url,a.account_id,a.namespace_id),0
  if a.command=="pointer":d=c.get(POINTER);b={"present":d is not None,**({"run_id":pointer_run(d),"sha256":sha(d)}if d is not None else{})}
  elif a.command=="livecheck":b=livecheck(c)
  elif a.dir is None:raise E(23)
  elif a.command=="capture":b=capture(c,a.dir)
  elif a.command=="restore":b=restore(c,a.dir,a.dry_run)
  else:f=load(a.dir);g=compare(c,f,a.dir);b,r={"keys":len(f["keys"]),"mismatched":len(g)},int(bool(g))
  print(json.dumps(b,sort_keys=True));return r
 except SnapshotError as e:print("KV_SNAPSHOT_FAILED "+str(e),file=sys.stderr);return 1
if __name__=="__main__":sys.exit(main())
