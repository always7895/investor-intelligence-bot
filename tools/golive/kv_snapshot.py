#!/usr/bin/env python3
from __future__ import annotations;import argparse,hashlib,json,os,re,shutil,subprocess,sys,time,urllib.error,urllib.parse,urllib.request,uuid;from pathlib import Path;DEFAULT_BASE,DEFAULT_NS,POINTER,RUN_ID,MAX_PUTS,SCHEMA="https://api.cloudflare.com/client/v4","96142af40b5d4213862d5483fe3a66da","snapshot:current",re.compile(r"^\d{8}T\d{6}Z-[0-9a-f]{12}$"),16,"V342_KV_SNAPSHOT_V1"
class SnapshotError(RuntimeError):pass
fail,sha,q=SnapshotError,lambda b:hashlib.sha256(b).hexdigest(),lambda s:urllib.parse.quote(s,safe="")
def check_base(base):
 u=urllib.parse.urlparse(base)
 if u.scheme=="https"and u.hostname or u.scheme=="http"and u.hostname in("127.0.0.1","localhost","::1"):return base.rstrip("/")
 raise fail("KV_SNAPSHOT_BASE_URL_REFUSED")
def refresh_token(cloud_dir,base):
 if base.rstrip("/")!=DEFAULT_BASE or cloud_dir is None or os.environ.get("CLOUDFLARE_API_TOKEN","").strip():return "SKIPPED"
 n=shutil.which("node")
 if not n or not(w:=Path(cloud_dir)/"node_modules/wrangler/bin/wrangler.js").is_file():return "REFRESH_FAILED"
 try:return "REFRESH_RAN"if subprocess.run([n,str(w),"whoami"],cwd=str(cloud_dir),stdin=subprocess.DEVNULL,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL,timeout=120).returncode==0 else "REFRESH_FAILED"
 except(OSError,subprocess.TimeoutExpired):return "REFRESH_FAILED"
def token():
 if t:=os.environ.get("CLOUDFLARE_API_TOKEN","").strip():return t
 w=".wrangler/config/default.toml"
 for p in[Path(os.environ[a])/b for a,b in(("XDG_CONFIG_HOME",w),("USERPROFILE",w),("APPDATA","xdg.config/"+w),("HOME",w))if os.environ.get(a)]:
  try:
   if m:=re.search(r'^\s*(?:oauth_token|api_token)\s*=\s*"([^"]+)"',p.read_text(encoding="utf-8"),re.M):return m.group(1)
  except OSError:pass
 raise fail("KV_SNAPSHOT_CREDENTIAL_MISSING")
class Client:
 def __init__(self,base,account,ns):
  self.base=check_base(base)
  if not account:raise fail("KV_SNAPSHOT_ACCOUNT_MISSING")
  self.token,self.puts,self.non_get,self.root=token(),0,0,"%s/accounts/%s/storage/kv/namespaces/%s"%(self.base,q(account),q(ns))
 def _req(self,method,url,body=None,ctype=None):
  if method!="GET":self.non_get+=1
  try:
   with urllib.request.urlopen(urllib.request.Request(url,data=body,method=method,headers={"Authorization":"Bearer "+self.token,**({"Content-Type":ctype}if ctype else{})}),timeout=30)as r:return r.status,r.read()
  except urllib.error.HTTPError as e:return e.code,e.read()
  except(urllib.error.URLError,OSError,TimeoutError):raise fail("KV_SNAPSHOT_NETWORK_FAILURE")from None
 def get(self,key):
  s,b=self._req("GET",self.root+"/values/"+q(key))
  if s==200:return b
  if s!=404:raise fail("KV_SNAPSHOT_GET_HTTP_%d"%s)
 def list(self,prefix):
  c,a=[],""
  while True:
   s,b=self._req("GET",self.root+"/keys?"+urllib.parse.urlencode({"prefix":prefix,"limit":"1000",**({"cursor":a}if a else{})}))
   if s!=200:raise fail("KV_SNAPSHOT_LIST_HTTP_%d"%s)
   d=json.loads(b.decode("utf-8"));c+=d.get("result")or[]
   if not(a:=(d.get("result_info")or{}).get("cursor")or ""):return c
 def put(self,key,value,expiration,metadata):
  if self.puts>=MAX_PUTS:raise fail("KV_SNAPSHOT_PUT_BUDGET")
  self.puts+=1;u,t=self.root+"/values/"+q(key)+("?expiration=%d"%int(expiration)if expiration else ""),"application/octet-stream"
  if metadata is not None:bd="----kvsnap"+uuid.uuid4().hex;f='--%s\r\nContent-Disposition: form-data; name="%s"\r\n\r\n';value,t=(f%(bd,"value")).encode()+value+("\r\n"+f%(bd,"metadata")).encode()+json.dumps(metadata).encode()+("\r\n--%s--\r\n"%bd).encode(),"multipart/form-data; boundary="+bd
  if(s:=self._req("PUT",u,value,t)[0])!=200:raise fail("KV_SNAPSHOT_PUT_HTTP_%d"%s)
def pointer_run(raw):
 try:a=json.loads(raw.decode("utf-8")).get("run_id")
 except(ValueError,UnicodeError,AttributeError):raise fail("KV_SNAPSHOT_POINTER_INVALID")from None
 if not isinstance(a,str)or not RUN_ID.match(a):raise fail("KV_SNAPSHOT_POINTER_INVALID")
 return a
def capture(c,out):
 if out.exists():raise fail("KV_SNAPSHOT_DIR_EXISTS")
 if(g:=c.get(POINTER))is None:raise fail("KV_SNAPSHOT_POINTER_ABSENT")
 f=pointer_run(g);d={r["name"]:r for r in c.list("snapshot:%s:"%f)};out.mkdir(parents=True);e=[]
 for i,b in enumerate(sorted(d)+[POINTER]):
  if(a:=g if b==POINTER else c.get(b))is None:raise fail("KV_SNAPSHOT_KEY_VANISHED")
  n="k%03d.bin"%i;(out/n).write_bytes(a);r=d.get(b,{});e.append({"name":b,"file":n,"bytes":len(a),"sha256":sha(a),"expiration":r.get("expiration"),"metadata":r.get("metadata")})
 (out/"index.json").write_text(json.dumps({"schema":SCHEMA,"run_id":f,"captured_utc":time.strftime("%Y-%m-%dT%H:%M:%SZ",time.gmtime()),"keys":e},indent=1,sort_keys=True),encoding="utf-8");return{"keys":len(e),"run_id":f}
def livecheck(c):
 if(d:=c.get(POINTER))is None:raise fail("KV_SNAPSHOT_POINTER_ABSENT")
 b=pointer_run(d);a=[r["name"]for r in c.list("snapshot:%s:"%b)]
 if not a:raise fail("KV_SNAPSHOT_NO_RUN_KEYS")
 if sum(c.get(n)is None for n in a):raise fail("KV_SNAPSHOT_RUN_KEY_UNREADABLE")
 if c.non_get:raise fail("KV_SNAPSHOT_LIVECHECK_SENT_NON_GET")
 return{"pointer":"present","run_id":b,"run_keys":len(a),"all_readable":True,"writes":c.non_get}
compare=lambda c,doc,src:[a["name"]for a in doc["keys"]if c.get(a["name"])!=(src/a["file"]).read_bytes()]
def load(src):
 try:a=json.loads((src/"index.json").read_text(encoding="utf-8"))
 except(OSError,ValueError):raise fail("KV_SNAPSHOT_INDEX_INVALID")from None
 if a.get("schema")!=SCHEMA or not a.get("keys"):raise fail("KV_SNAPSHOT_INDEX_INVALID")
 if any(sha((src/b["file"]).read_bytes())!=b["sha256"]for b in a["keys"]):raise fail("KV_SNAPSHOT_FILE_CORRUPT")
 if len(a["keys"])>MAX_PUTS or a["keys"][-1]["name"]!=POINTER:raise fail("KV_SNAPSHOT_INDEX_INVALID")
 return a
def restore(c,src,dry):
 g,e,d,a=load(src),time.time(),0,0;x=lambda b:(f:=b.get("expiration"))and f<=e+60
 for b in g["keys"]:
  if x(b):
   if b["name"]==POINTER:raise fail("KV_SNAPSHOT_POINTER_EXPIRED")
   a+=1
  else:
   if not dry:c.put(b["name"],(src/b["file"]).read_bytes(),b.get("expiration"),b.get("metadata"))
   d+=1
 if dry:return{"would_put":d,"skipped_expired":a}
 if compare(c,{"keys":[r for r in g["keys"]if not x(r)]},src):raise fail("KV_SNAPSHOT_READBACK_MISMATCH")
 return{"put":d,"skipped_expired":a,"readback":"BYTE_EQUAL"}
def main(argv=None):
 ap=argparse.ArgumentParser();A=ap.add_argument;A("command",choices=["capture","restore","verify","pointer","livecheck"]);A("--dir",type=Path);A("--base-url",default=os.environ.get("CLOUDFLARE_API_BASE_URL",DEFAULT_BASE));A("--account-id",default=os.environ.get("CLOUDFLARE_ACCOUNT_ID",""));A("--namespace-id",default=DEFAULT_NS);A("--dry-run",action="store_true");A("--wrangler-cloud",type=Path);a=ap.parse_args(argv)
 try:
  if refresh_token(a.wrangler_cloud,a.base_url)=="REFRESH_FAILED":print("KV_SNAPSHOT_NOTE token refresh did not run cleanly; continuing with the stored token",file=sys.stderr)
  c,r=Client(a.base_url,a.account_id,a.namespace_id),0
  if a.command=="pointer":d=c.get(POINTER);b={"present":d is not None,**({"run_id":pointer_run(d),"sha256":sha(d)}if d is not None else{})}
  elif a.command=="livecheck":b=livecheck(c)
  elif a.dir is None:raise fail("KV_SNAPSHOT_DIR_REQUIRED")
  elif a.command=="capture":b=capture(c,a.dir)
  elif a.command=="restore":b=restore(c,a.dir,a.dry_run)
  else:f=load(a.dir);g=compare(c,f,a.dir);b,r={"keys":len(f["keys"]),"mismatched":len(g)},int(bool(g))
  print(json.dumps(b,sort_keys=True));return r
 except SnapshotError as e:print("KV_SNAPSHOT_FAILED "+str(e),file=sys.stderr);return 1
if __name__=="__main__":sys.exit(main())
