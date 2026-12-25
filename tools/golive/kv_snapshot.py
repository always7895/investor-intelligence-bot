#!/usr/bin/env python3
from __future__ import annotations;import argparse,hashlib,json,os,re,shutil,subprocess,sys,time,urllib.error,urllib.parse,urllib.request,uuid;from pathlib import Path;DEFAULT_BASE,DEFAULT_NS,POINTER,RUN_ID,MAX_PUTS,SCHEMA="https://api.cloudflare.com/client/v4","96142af40b5d4213862d5483fe3a66da","snapshot:current",re.compile(r"^\d{8}T\d{6}Z-[0-9a-f]{12}$"),16,"V342_KV_SNAPSHOT_V1"
_A,_B,_C,_D,_E,_F,_G,_H,_I,_J,_K,_L,_M,_N,_O,_P='KV_SNAPSHOT_INDEX_INVALID','keys','REFRESH_FAILED','KV_SNAPSHOT_POINTER_INVALID','KV_SNAPSHOT_POINTER_ABSENT','name','expiration','run_id','metadata','utf-8','skipped_expired','snapshot:%s:','pointer','file','sha256','index.json'
class SnapshotError(RuntimeError):pass
fail,sha,q=SnapshotError,lambda b:hashlib.sha256(b).hexdigest(),lambda s:urllib.parse.quote(s,safe="")
def check_base(base):
 u=urllib.parse.urlparse(base)
 if u.scheme=="https"and u.hostname or u.scheme=="http"and u.hostname in("127.0.0.1","localhost","::1"):return base.rstrip("/")
 raise fail("KV_SNAPSHOT_BASE_URL_REFUSED")
def refresh_token(cloud_dir,base):
 if base.rstrip("/")!=DEFAULT_BASE or cloud_dir is None or os.environ.get("CLOUDFLARE_API_TOKEN","").strip():return "SKIPPED"
 n=shutil.which("node")
 if not n or not(w:=Path(cloud_dir)/"node_modules/wrangler/bin/wrangler.js").is_file():return _C
 try:return "REFRESH_RAN"if subprocess.run([n,str(w),"whoami"],cwd=str(cloud_dir),stdin=subprocess.DEVNULL,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL,timeout=120).returncode==0 else _C
 except(OSError,subprocess.TimeoutExpired):return _C
def token():
 if t:=os.environ.get("CLOUDFLARE_API_TOKEN","").strip():return t
 w=".wrangler/config/default.toml"
 found=[]
 for p in[Path(os.environ[a])/b for a,b in(("XDG_CONFIG_HOME",w),("APPDATA","xdg.config/"+w),("USERPROFILE",w),("HOME",w))if os.environ.get(a)]:
  try:
   if m:=re.search(r'^\s*(?:oauth_token|api_token)\s*=\s*"([^"]+)"',p.read_text(encoding=_J),re.M):found.append((p.stat().st_mtime,m.group(1)))
  except OSError:pass
 if found:return max(found,key=lambda x:x[0])[1]
 raise fail("KV_SNAPSHOT_CREDENTIAL_MISSING")
class Client:
 def __init__(self,base,account,ns):
  self.base=check_base(base)
  if not account:raise fail("KV_SNAPSHOT_ACCOUNT_MISSING")
  self.token,self.puts,self.non_get,self.root=token(),0,0,"%s/accounts/%s/storage/kv/namespaces/%s"%(self.base,q(account),q(ns))
 def _req(self,method,url,body=None,ctype=None):
  if method!="GET":self.non_get+=1
  for i in range(3):
   try:
    with urllib.request.urlopen(urllib.request.Request(url,data=body,method=method,headers={"Authorization":"Bearer "+self.token,**({"Content-Type":ctype}if ctype else{})}),timeout=30)as r:return r.status,r.read()
   except urllib.error.HTTPError as e:
    if e.code in(429,500,502,503,504)and i<2:time.sleep(.5*(i+1));continue
    return e.code,e.read()
   except(urllib.error.URLError,OSError,TimeoutError):
    if i<2:time.sleep(.5*(i+1));continue
    raise fail("KV_SNAPSHOT_NETWORK_FAILURE")from None
 def get(self,key):
  s,b=self._req("GET",self.root+"/values/"+q(key))
  if s==200:return b
  if s!=404:raise fail("KV_SNAPSHOT_GET_HTTP_%d"%s)
 def list(self,prefix):
  c,a=[],""
  while True:
   s,b=self._req("GET",self.root+"/keys?"+urllib.parse.urlencode({"prefix":prefix,"limit":"1000",**({"cursor":a}if a else{})}))
   if s!=200:raise fail("KV_SNAPSHOT_LIST_HTTP_%d"%s)
   d=json.loads(b.decode(_J));c+=d.get("result")or[]
   if not(a:=(d.get("result_info")or{}).get("cursor")or ""):return c
 def put(self,key,value,expiration,metadata):
  if self.puts>=MAX_PUTS:raise fail("KV_SNAPSHOT_PUT_BUDGET")
  self.puts+=1;u,t=self.root+"/values/"+q(key)+("?expiration=%d"%int(expiration)if expiration else ""),"application/octet-stream"
  if metadata is not None:bd="----kvsnap"+uuid.uuid4().hex;f='--%s\r\nContent-Disposition: form-data; name="%s"\r\n\r\n';value,t=(f%(bd,"value")).encode()+value+("\r\n"+f%(bd,_I)).encode()+json.dumps(metadata).encode()+("\r\n--%s--\r\n"%bd).encode(),"multipart/form-data; boundary="+bd
  if(s:=self._req("PUT",u,value,t)[0])!=200:raise fail("KV_SNAPSHOT_PUT_HTTP_%d"%s)
def pointer_run(raw):
 try:a=json.loads(raw.decode(_J)).get(_H)
 except(ValueError,UnicodeError,AttributeError):raise fail(_D)from None
 if not isinstance(a,str)or not RUN_ID.match(a):raise fail(_D)
 return a
def capture(c,out):
 if out.exists():raise fail("KV_SNAPSHOT_DIR_EXISTS")
 if(g:=c.get(POINTER))is None:raise fail(_E)
 f=pointer_run(g);d={r[_F]:r for r in c.list(_L%f)}
 if len(d)>=MAX_PUTS:raise fail("KV_SNAPSHOT_PUT_BUDGET")
 out.mkdir(parents=True);e=[]
 for i,b in enumerate(sorted(d)+[POINTER]):
  if(a:=g if b==POINTER else c.get(b))is None:raise fail("KV_SNAPSHOT_KEY_VANISHED")
  n="k%03d.bin"%i;(out/n).write_bytes(a);r=d.get(b,{});e.append({_F:b,_N:n,"bytes":len(a),_O:sha(a),_G:r.get(_G),_I:r.get(_I)})
 (out/_P).write_text(json.dumps({"schema":SCHEMA,_H:f,"captured_utc":time.strftime("%Y-%m-%dT%H:%M:%SZ",time.gmtime()),_B:e},indent=1,sort_keys=True),encoding=_J);return{_B:len(e),_H:f}
def livecheck(c):
 if(d:=c.get(POINTER))is None:raise fail(_E)
 b=pointer_run(d);a=[r[_F]for r in c.list(_L%b)]
 if not a:raise fail("KV_SNAPSHOT_NO_RUN_KEYS")
 if sum(c.get(n)is None for n in a):raise fail("KV_SNAPSHOT_RUN_KEY_UNREADABLE")
 if c.non_get:raise fail("KV_SNAPSHOT_LIVECHECK_SENT_NON_GET")
 return{_M:"present",_H:b,"run_keys":len(a),"all_readable":True,"writes":c.non_get}
compare=lambda c,doc,src:[a[_F]for a in doc[_B]if c.get(a[_F])!=(src/a[_N]).read_bytes()]
def load(src):
 try:a=json.loads((src/_P).read_text(encoding=_J))
 except(OSError,ValueError):raise fail(_A)from None
 if a.get("schema")!=SCHEMA or not a.get(_B):raise fail(_A)
 if any(not isinstance(b.get(_N),str)or not re.fullmatch(r"k\d{3}\.bin",b[_N])for b in a[_B]):raise fail(_A)
 if any(sha((src/b[_N]).read_bytes())!=b[_O]for b in a[_B]):raise fail("KV_SNAPSHOT_FILE_CORRUPT")
 if len(a[_B])>MAX_PUTS or a[_B][-1][_F]!=POINTER:raise fail(_A)
 return a
def restore(c,src,dry):
 g,e,d,a=load(src),time.time(),0,0;x=lambda b:(f:=b.get(_G))and f<=e+60
 if any(x(b)for b in g[_B]):
  if x(g[_B][-1]):raise fail("KV_SNAPSHOT_POINTER_EXPIRED")
  raise fail("KV_SNAPSHOT_RUN_KEY_EXPIRED")
 for b in g[_B]:
  if not dry:c.put(b[_F],(src/b[_N]).read_bytes(),b.get(_G),b.get(_I))
  d+=1
 if dry:return{"would_put":d,_K:a}
 if compare(c,g,src):raise fail("KV_SNAPSHOT_READBACK_MISMATCH")
 return{"put":d,_K:a,"readback":"BYTE_EQUAL"}
def main(argv=None):
 ap=argparse.ArgumentParser();A=ap.add_argument;A("command",choices=["capture","restore","verify",_M,"livecheck"]);A("--dir",type=Path);A("--base-url",default=os.environ.get("CLOUDFLARE_API_BASE_URL",DEFAULT_BASE));A("--account-id",default=os.environ.get("CLOUDFLARE_ACCOUNT_ID",""));A("--namespace-id",default=DEFAULT_NS);A("--dry-run",action="store_true");A("--wrangler-cloud",type=Path);a=ap.parse_args(argv)
 try:
  if refresh_token(a.wrangler_cloud,a.base_url)==_C:print("KV_SNAPSHOT_NOTE token refresh did not run cleanly; continuing with the stored token",file=sys.stderr)
  c,r=Client(a.base_url,a.account_id,a.namespace_id),0
  if a.command==_M:d=c.get(POINTER);b={"present":d is not None,**({_H:pointer_run(d),_O:sha(d)}if d is not None else{})}
  elif a.command=="livecheck":b=livecheck(c)
  elif a.dir is None:raise fail("KV_SNAPSHOT_DIR_REQUIRED")
  elif a.command=="capture":b=capture(c,a.dir)
  elif a.command=="restore":b=restore(c,a.dir,a.dry_run)
  else:f=load(a.dir);g=compare(c,f,a.dir);b,r={_B:len(f[_B]),"mismatched":len(g)},int(bool(g))
  print(json.dumps(b,sort_keys=True));return r
 except SnapshotError as e:print("KV_SNAPSHOT_FAILED "+str(e),file=sys.stderr);return 1
if __name__=="__main__":sys.exit(main())
