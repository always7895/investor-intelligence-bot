from __future__ import annotations;_c,_i,_j,_k,_l,_n,_u,_v,_x,_y,_z,_A,_B,_E,_G='status','expiration','metadata','value','ok','expiration_ttl','success','result','count','key','messages','errors','Content-Length','Content-Type','/values/';import argparse,base64,hashlib,json,re,sys,threading,time;from http.server import BaseHTTPRequestHandler,ThreadingHTTPServer;from pathlib import Path;from urllib.parse import parse_qs,unquote,urlparse;KV=re.compile(r"^/client/v4/accounts/([^/]+)/storage/kv/namespaces/([^/]+)(/.*)?$")
class State:
 def __init__(self,token):self.token,self.lock,self.kv,self.log,self.rules,self.put_count=token,threading.Lock(),{},[],[],0
 def seed(self,directory):
  a=json.loads((directory/"index.json").read_text(encoding="utf-8"))["keys"]
  for r in a:self.kv[r["name"]]={_k:(directory/r["file"]).read_bytes(),_i:r.get(_i),_j:r.get(_j)}
  return len(a)
 def rule(self,method,target):
  # first active injected failure for this target; the caller holds the lock
  for r in self.rules:
   if r["method"]in(method,"*")and re.search(r["key_re"],target):
    if r.get("skip",0)>0:r["skip"]-=1;continue
    if r[_x]!=0:
     if r[_x]>0:r[_x]-=1
     return dict(r)
def parse_multipart(raw:bytes,ctype:str):
 c,d,a=re.search(r"boundary=([^;]+)",ctype).group(1).strip('"').encode(),b"",None
 for e in raw.split(b"--"+c):
  if b"\r\n\r\n"not in e:continue
  f,b=e.split(b"\r\n\r\n",1);b=b[:-2]if b.endswith(b"\r\n")else b
  if b'name="value"'in f:d=b
  elif b'name="metadata"'in f:
   try:a=json.loads(b.decode())
   except ValueError:a=None
 return d,a
def make_handler(st:State):
 class H(BaseHTTPRequestHandler):
  protocol_version,server_version="HTTP/1.1","fakekv"
  def log_message(self,*a):pass
  def _send(self,status,body,ctype="application/json",extra=None):self.send_response(status);self.send_header(_E,ctype);self.send_header(_B,str(len(body)));[self.send_header(k,v)for k,v in(extra or{}).items()];self.end_headers();self.wfile.write(body)
  def _json(self,status,obj,extra=None):self._send(status,json.dumps(obj).encode(),extra=extra)
  def _err(self,status,code,msg,extra=None):self._json(status,{_u:False,_A:[{"code":code,"message":msg}],_z:[],_v:None},extra)
  def _ok(self,res=None):return self._json(200,{_u:True,_A:[],_z:[],_v:res})
  def _body(self):n=int(self.headers.get(_B)or 0);return self.rfile.read(n)if n else b""
  def _bulk_put(self,entry,items):
   # logged as one PUT per key, because the put ledger counts keys; an injected failure on one key refuses the whole request
   # a rule with "drop" loses that key while the answer stays success, as the real API may do (unsuccessful_keys)
   rows=[{**entry,"sub":"values",_y:it[_y],"bytes":len(it[_k]),_c:200 if entry["auth"]else 401}for it in items];hit=None;lost=[]
   with st.lock:
    st.log.extend(rows)
    for row in rows:
     if(r:=st.rule("PUT",row[_y]))and r.get("drop"):lost.append(row[_y])
     elif r:hit=r;[x.update({_c:424})for x in rows];row[_c]=hit[_c];break
    if hit is None and entry["auth"]:
     for it in items:
      if it[_y]not in lost:st.kv[it[_y]]={_k:base64.b64decode(it[_k])if it.get("base64")else it[_k].encode(),_i:it.get(_i)or(int(time.time())+it[_n]if it.get(_n)else None),_j:it.get(_j)}
     st.put_count+=len(items)-len(lost)
   if hit:time.sleep(hit.get("delay")or 0);return self._err(hit[_c],10000,"injected",{"Retry-After":"1"}if hit[_c]==429 else None)
   return self._ok({"successful_key_count":len(items)-len(lost),"unsuccessful_keys":lost})if entry["auth"]else self._err(401,10000,"Authentication error")
  def _handle(self,method:str):
   d=urlparse(self.path);q,h=parse_qs(d.query),self._body()
   if d.path.startswith("/__ctl"):return self._ctl(d.path,h)
   b,m=self.headers.get("Authorization")=="Bearer "+st.token,KV.match(d.path);e=m.group(3)or""if m else"";f=unquote(e[len(_G):])if e.startswith(_G)else"";a={"t":time.time(),"method":method,"kind":"kv"if m else"other","sub":"values"if f else e.strip("/").split("/")[0]if e else d.path,_y:f,"auth":b,_c:None,"bytes":len(h)};c=None
   if e=="/bulk"and method=="PUT":return self._bulk_put(a,json.loads(h.decode()))
   with st.lock:st.log.append(a);c=st.rule(method,f or d.path)
   if c:time.sleep(c["delay"])if c.get("delay")else None;a[_c]=c[_c];return self._err(c[_c],10000,"injected",{"Retry-After":"1"}if c[_c]==429 else None)
   if d.path.endswith("/user/tokens/verify"):a[_c]=200 if b else 401;return self._json(200,{_u:True,_v:{_c:"active"}})if b else self._err(401,10000,"auth")
   if not m:a[_c]=404;return self._err(404,7003,"unknown route")
   if not b:a[_c]=401;return self._err(401,10000,"Authentication error")
   if f:
    if method=="GET":
     with st.lock:s=st.kv.get(f)
     if s is None:a[_c]=404;return self._err(404,10009,"get: 'key not found'")
     a[_c]=200;return self._send(200,s[_k],"application/octet-stream")
    if method=="PUT":
     i=self.headers.get(_E,"");l,g=parse_multipart(h,i)if i.startswith("multipart/form-data")else(h,None);o=int(q[_i][0])if _i in q else int(time.time())+int(q[_n][0])if _n in q else None
     with st.lock:st.kv[f]={_k:l,_i:o,_j:g};st.put_count+=1
     a[_c]=200;return self._ok()
    if method=="DELETE":
     with st.lock:st.kv.pop(f,None)
     a[_c]=200;return self._ok()
   if e.startswith("/keys")and method=="GET":
    j=(q.get("prefix")or[""])[0]
    # the cycle counts today's runs by the hour in their id; the harness sets its own clock, but a run id has the real hour
    if re.fullmatch(r"snapshot:\d{8}",j):a[_c]=200;return self._json(200,{_u:True,_A:[],_z:[],_v:[],"result_info":{_x:0,"cursor":""}})
    with st.lock:p=[{"name":k,**({_i:st.kv[k][_i]}if st.kv[k][_i]else{}),**({_j:st.kv[k][_j]}if st.kv[k][_j]is not None else{})}for k in sorted(x for x in st.kv if x.startswith(j))]
    a[_c]=200;return self._json(200,{_u:True,_A:[],_z:[],_v:p,"result_info":{_x:len(p),"cursor":""}})
   if e=="/bulk/get"and method=="POST":
    with st.lock:v={k:st.kv[k][_k].decode()if k in st.kv else None for k in json.loads(h.decode())["keys"]}
    a["sub"],a[_c]="values",200;return self._ok({"values":v})
   if e=="/bulk/delete"and method in("PUT","POST"):
    with st.lock:[st.kv.pop(k,None)for k in json.loads(h.decode()or"[]")]
    a[_c]=200;return self._ok({})
   a[_c]=404;return self._err(404,7003,"unknown kv route")
  def _ctl(self,path,raw):
   if path=="/__ctl/ping":return self._json(200,{_l:True})
   if path=="/__ctl/log":
    with st.lock:b=list(st.log)
    return self._json(200,b)
   if path=="/__ctl/clear-log":
    with st.lock:st.log.clear()
    return self._json(200,{_l:True})
   if path=="/__ctl/rules":
    with st.lock:st.rules[:]=json.loads(raw.decode()or"[]")
    return self._json(200,{_l:True})
   if path=="/__ctl/dump":
    with st.lock:b,c={k:{"sha256":hashlib.sha256(v[_k]).hexdigest(),"bytes":len(v[_k]),_i:v[_i]}for k,v in st.kv.items()},st.put_count
    return self._json(200,{"keys":b,"put_count":c})
   if path=="/__ctl/put":
    d=json.loads(raw.decode())
    with st.lock:st.kv[d[_y]]={_k:base64.b64decode(d["b64"]),_i:d.get(_i),_j:d.get(_j)}
    return self._json(200,{_l:True})
   if path=="/__ctl/get":
    d=json.loads(raw.decode())
    with st.lock:a=st.kv.get(d[_y])
    return self._json(200,{"present":a is not None,"b64":base64.b64encode(a[_k]).decode()if a else None})
   if path=="/__ctl/shutdown":self._json(200,{_l:True});threading.Thread(target=self.server.shutdown,daemon=True).start();return
   return self._err(404,1,"ctl unknown")
  def do_GET(self):self._handle("GET")
  def do_PUT(self):self._handle("PUT")
  def do_POST(self):self._handle("POST")
  def do_DELETE(self):self._handle("DELETE")
 return H
def main(argv=None)->int:
 ap=argparse.ArgumentParser();ap.add_argument("--seed",type=Path);ap.add_argument("--port",type=int,default=0);ap.add_argument("--token",default="harness-dummy-token");ap.add_argument("--portfile",type=Path,required=True);a=ap.parse_args(argv);st=State(a.token);st.seed(a.seed)if a.seed else None;b=ThreadingHTTPServer(("127.0.0.1",a.port),make_handler(st));b.daemon_threads=True;a.portfile.write_text(str(b.server_address[1]),encoding="ascii")
 try:b.serve_forever()
 finally:b.server_close()
 return 0
if __name__=="__main__":sys.exit(main())
