import argparse,hashlib,json,os,re,sys,tempfile,tomllib;from pathlib import Path
_PC=json.loads((Path(__file__).resolve().parents[2]/"config/py-catalog-v1.json").read_text("utf-8"))
_K=_PC["os_rwc"].split("\t");BINDINGS,CRONS,LIVE_WINS,CARRY=tuple(_K[0].split(",")),_K[1].split(","),tuple(_K[2].split(",")),(*_K[3].split(","),"V352_UX")
class Refuse(Exception):pass
E=lambda i,x="":Refuse("RENDER_"+_K[i]+x)
def load(p):
 try:return tomllib.loads(Path(p).read_text("utf-8"))
 except(OSError,UnicodeError,tomllib.TOMLDecodeError):raise E(8)from None
def toml_value(v):
 if isinstance(v,bool):return"true"if v else"false"
 if isinstance(v,(int,float)):return repr(v)
 if isinstance(v,str):return json.dumps(v,ensure_ascii=False)
 raise E(9)
def exported_classes(entry):
 try:a=entry.read_text("utf-8")
 except OSError:raise E(10)from None
 return{(p.rpartition(" as ")[2]if" as "in p else p).strip()for m in re.finditer(_K[5],a,re.M)for p in m[1].split(",")if p.strip()}|set(re.findall(_K[6],a,re.M))
inside_install_root,var_lines=lambda out:any(p.name in("V213Runtime","V342State")or(p/"V213Runtime").exists()or(p/"V342State").exists()for p in(out.parent,*out.parent.parents)),lambda d:[f"{k} = {toml_value(v)}"for k,v in d.items()]+[""]
def render(tpl,live,entry):
 t,lv,w=load(tpl),load(live),{};D=lambda x:x.get("durable_objects",{}).get("bindings",[])
 if t.get("triggers",{}).get("crons")!=CRONS:raise E(11)
 if not isinstance(f:=lv.get("name"),str)or not f:raise E(12)
 for b in BINDINGS:
  n=[x for x in lv.get("kv_namespaces",[])if isinstance(x,dict)and x.get("binding")==b]
  if len(n)!=1 or not isinstance(n[0].get("id"),str)or not n[0]["id"]:raise E(13,b)
  w[b]=n[0]["id"]
 q,i,o,g=dict(t.get("vars",{})),dict(lv.get("vars",{})),[m.get("tag")for m in t.get("migrations",[])],[m.get("tag")for m in lv.get("migrations",[])]
 if g and g[-1]not in o:raise E(14)
 p=exported_classes(entry)
 for d in D(lv):
  if d.get("class_name")not in p:raise E(15,str(d.get("name")))
 if i.get(LIVE_WINS[0])=="all_friends"and"V213_FRIEND_QA_GATE"not in[d.get("name")for d in D(t)]:raise E(16)
 j,r={**{k:v for k,v in q.items()if k not in LIVE_WINS},**{k:i[k]for k in(*LIVE_WINS,*CARRY)if k in i}},sorted(set(i)-set(q)-set(CARRY)-set(LIVE_WINS));l,c,a,e=[],"",None,False
 for h in tpl.read_text("utf-8").splitlines():
  if m:=re.match(_K[7],h):
   if c=="vars"and not e:l+=var_lines(j);e=True
   c,a=m[2].strip(),None;l.append(h)
  elif not c and re.match(r"^name\s*=",h):l.append("name = "+toml_value(f))
  elif c=="kv_namespaces":
   if mb:=re.match(r'^binding\s*=\s*"([^"]+)"',h):a=mb[1]
   if not re.match(r"^id\s*=",h):l.append(h)
   elif a in w:l.append("id = "+toml_value(w[a]))
   else:raise E(17)
  elif c!="vars":l.append(h)
 if c=="vars"and not e:l+=var_lines(j)
 u="\n".join(l).rstrip("\n")+"\n";s=tomllib.loads(u)
 if s.get("name")!=f or s.get("vars")!=j or{x.get("binding"):x.get("id")for x in s.get("kv_namespaces",[])}!=w:raise E(18)
 return u,r,sorted(j)
def write_atomic(out,data):
 out.parent.mkdir(parents=True,exist_ok=True);fd,a=tempfile.mkstemp(dir=str(out.parent),prefix=out.name+".",suffix=".tmp")
 try:
  with os.fdopen(fd,"wb")as f:f.write(data);f.flush();os.fsync(f.fileno())
  os.replace(a,out)
 except BaseException:
  try:os.unlink(a)
  except OSError:pass
  raise
def main(argv=None):
 ap=argparse.ArgumentParser();A=ap.add_argument;A("--template",type=Path,required=True);A("--live",type=Path,required=True);A("--out",type=Path,required=True);A("--entry",type=Path);a=ap.parse_args(argv)
 try:
  if inside_install_root(d:=a.out.resolve()):raise E(19)
  u,b,f=render(a.template,a.live,a.entry or a.template.resolve().parent/_K[4]);c=u.encode()
  if d.exists()and d.read_bytes()!=c:raise E(20)
  if not d.exists():write_atomic(d,c)
  print(f"RENDER_OK sha256={hashlib.sha256(c).hexdigest()}\nRENDER_VARS_KEPT {','.join(f)}\nRENDER_VARS_DROPPED {','.join(b)or'-'}\nRENDER_BINDINGS {','.join(BINDINGS)}");return 0
 except Refuse as e:print("RENDER_REFUSED "+str(e),file=sys.stderr);return 1
if __name__=="__main__":sys.exit(main())
