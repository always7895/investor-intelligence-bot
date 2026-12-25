#!/usr/bin/env python3
from __future__ import annotations;import argparse,hashlib,json,os,re,sys,tempfile,tomllib;from pathlib import Path;BINDINGS,CRONS,LIVE_WINS=("PUBLIC_CACHE","TENANT_PRIVATE_CACHE","EPHEMERAL_SECURITY_CACHE"),["0 2 * * *","0 10 * * *","0 18 * * *","40 * * * *"],("V213_LINE_ACCESS_MODE","V21_SCHEDULED_PUSH_ENABLED");CARRY="V21_OWNER_PAIRING_ENABLED","MAX_WEBHOOK_AGE_SECONDS","MAX_REQUESTS_PER_MINUTE","V213_FRIEND_QA_GLOBAL_INFLIGHT","V213_FRIEND_QA_QUEUE_MAX","V213_FRIEND_QA_ACQUIRE_WAIT_MS","V213_FRIEND_JOB_WRITES_PER_DAY","PUBLIC_DATA_MAX_AGE_SECONDS","OPTION_DATA_MAX_AGE_SECONDS","V352_UX","V342_GLOBAL_LIVE_ENABLED","LINE_FREE_PUSH_POLICY"
_A,_B,_C,_D,_E='vars','kv_namespaces','V213Runtime','name','migrations'
class Refuse(Exception):pass
def load(path):
 try:
  with open(path,"rb")as f:return tomllib.load(f)
 except(OSError,tomllib.TOMLDecodeError):raise Refuse("RENDER_INPUT_UNREADABLE")from None
def toml_value(v):
 if isinstance(v,bool):return "true"if v else "false"
 if isinstance(v,(int,float)):return repr(v)
 if isinstance(v,str):return json.dumps(v,ensure_ascii=False)
 raise Refuse("RENDER_VAR_TYPE_UNSUPPORTED")
def exported_classes(entry):
 try:a=entry.read_text(encoding="utf-8")
 except OSError:raise Refuse("RENDER_ENTRY_UNREADABLE")from None
 return{p.strip().split(" as ")[-1].strip()for m in re.finditer(r"(?:^|;\s*)export\s*\{([^}]*)\}",a,re.M)for p in m.group(1).split(",")if p.strip()}|set(re.findall(r"(?:^|;\s*)export\s+(?:abstract\s+)?class\s+([A-Za-z0-9_]+)",a,re.M))
inside_install_root,var_lines=lambda out:any(p.name in(_C,"V342State")or(p/_C).exists()or(p/"V342State").exists()for p in(out.parent,*out.parent.parents)),lambda final:[f"{k} = {toml_value(v)}" for k,v in final.items()]+[""]
def render(template,live,entry):
 t,lv,w=load(template),load(live),{};D=lambda x:x.get("durable_objects",{}).get("bindings",[])
 if t.get("triggers",{}).get("crons")!=CRONS:raise Refuse("RENDER_TEMPLATE_CRONS_NOT_THE_FOUR")
 if not isinstance(f:=lv.get(_D),str)or not f:raise Refuse("RENDER_LIVE_NAME_MISSING")
 for b in BINDINGS:
  n=[x for x in lv.get(_B,[])if isinstance(x,dict)and x.get("binding")==b]
  if len(n)!=1 or not isinstance(n[0].get("id"),str)or not n[0]["id"]:raise Refuse("RENDER_LIVE_KV_BINDING_NOT_EXACTLY_ONCE:"+b)
  w[b]=n[0]["id"]
 q,i,o,g=dict(t.get(_A,{})),dict(lv.get(_A,{})),[m.get("tag")for m in t.get(_E,[])],[m.get("tag")for m in lv.get(_E,[])]
 if g and g[-1]not in o:raise Refuse("RENDER_LIVE_LAST_MIGRATION_NOT_IN_TEMPLATE")
 p=exported_classes(entry)
 for d in D(lv):
  if d.get("class_name")not in p:raise Refuse("RENDER_LIVE_DO_CLASS_NOT_EXPORTED:"+str(d.get(_D)))
 if i.get("V213_LINE_ACCESS_MODE")=="all_friends"and "V213_FRIEND_QA_GATE"not in[d.get(_D)for d in D(t)]:raise Refuse("RENDER_ALL_FRIENDS_WITHOUT_FRIEND_GATE")
 j,r={**{k:v for k,v in q.items()if k not in LIVE_WINS},**{k:i[k]for k in(*LIVE_WINS,*CARRY)if k in i}},sorted(k for k in i if k not in q and k not in CARRY and k not in LIVE_WINS);l,c,a,e=[],"",None,False
 for y in template.read_text(encoding="utf-8").splitlines(keepends=True):
  h=y.rstrip("\r\n")
  if m:=re.match(r"^\s*\[(\[?)([^\]]+)\]\]?\s*(#.*)?$",h):
   if c==_A and not e:l+=var_lines(j);e=True
   c,a=m.group(2).strip(),None;l.append(h)
  elif c==""and re.match(r"^name\s*=",h):l.append("name = "+toml_value(f))
  elif c==_B:
   if mb:=re.match(r'^binding\s*=\s*"([^"]+)"',h):a=mb.group(1)
   if not re.match(r"^id\s*=",h):l.append(h)
   elif a in w:l.append("id = "+toml_value(w[a]))
   else:raise Refuse("RENDER_TEMPLATE_UNKNOWN_BINDING")
  elif c!=_A:l.append(h)
 if c==_A and not e:l+=var_lines(j)
 u="\n".join(l).rstrip("\n")+"\n";s=tomllib.loads(u)
 if s.get(_D)!=f or s.get(_A)!=j or{x.get("binding"):x.get("id")for x in s.get(_B,[])}!=w:raise Refuse("RENDER_SELF_CHECK_FAILED")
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
  if inside_install_root(d:=a.out.resolve()):raise Refuse("RENDER_OUT_INSIDE_INSTALL_ROOT")
  u,b,f=render(a.template,a.live,a.entry or a.template.resolve().parent/"src/v213/v342-production-worker.ts");c=u.encode("utf-8")
  if d.exists()and d.read_bytes()!=c:raise Refuse("RENDER_OUT_EXISTS_DIFFERENT")
  if not d.exists():write_atomic(d,c)
  print("RENDER_OK sha256="+hashlib.sha256(c).hexdigest()+"\nRENDER_VARS_KEPT "+",".join(f)+"\nRENDER_VARS_DROPPED "+(",".join(b)if b else "-")+"\nRENDER_BINDINGS "+",".join(BINDINGS));return 0
 except Refuse as e:print("RENDER_REFUSED "+str(e),file=sys.stderr);return 1
if __name__=="__main__":sys.exit(main())
