#!/usr/bin/env python3
from __future__ import annotations;import argparse,hashlib,json,re,shutil,subprocess,sys;from pathlib import Path;from zipfile import ZIP_DEFLATED,ZipFile,ZipInfo;SCHEMA,VERSION_FILE,EXCLUDE_PREFIXES,EXCLUDE_FILES,VENDORED_PREFIXES,VENDORED_FILES,MEMBER_RANGE,TRACKED_MIN,ZIP_DATE="B37_V342_WIRED_PACKAGE_V1","config/v342-publication-cadence.json",("tests/golive/","cloud/test/golive/","tools/"),("RUNBOOK.md","RUNBOOK-V342.md"),("cloud/node_modules/",),("InvestorIntelligence.exe",),(2500,4200),100,(2026,11,30,0,0,0);sha256,is_vendored,is_excluded=(lambda data:hashlib.sha256(data).hexdigest()),(lambda path:path in VENDORED_FILES or path.startswith(VENDORED_PREFIXES)),(lambda path:path in EXCLUDE_FILES or path.startswith(EXCLUDE_PREFIXES))
class BuildError(Exception):pass
def sha256_file(path):
 h=hashlib.sha256()
 with path.open("rb")as f:
  for a in iter(lambda:f.read(1<<20),b""):h.update(a)
 return h.hexdigest()
def git(repo,*args):
 if(a:=subprocess.run(["git","-C",str(repo),*args],capture_output=True)).returncode:raise BuildError("GIT_FAILED:"+args[0])
 return a.stdout
def tracked_members(repo,rev):
 d,h=[],{}
 for e in filter(None,git(repo,"ls-tree","-r","-z","--full-tree",rev).decode("utf-8").split("\0")):
  j,a=e.split("\t",1);i,k,_=j.split()
  if is_excluded(a):continue
  if k!="blob"or i not in("100644","100755"):raise BuildError("NOT_A_REGULAR_BLOB:"+a)
  if is_vendored(a):raise BuildError("VENDORED_PATH_IS_TRACKED:"+a)
  d.append(a)
 b=subprocess.Popen(["git","-C",str(repo),"cat-file","--batch"],stdin=subprocess.PIPE,stdout=subprocess.PIPE)
 try:
  for a in d:
   b.stdin.write((rev+":"+a+"\n").encode("utf-8"));b.stdin.flush();c=b.stdout.readline().split()
   if not(len(c)==3 and c[1]==b"blob"and len(l:=b.stdout.read(int(c[2])))==int(c[2])):raise BuildError("BLOB_UNREADABLE:"+a)
   h[a]=l;b.stdout.read(1)
 finally:b.stdin.close();b.wait()
 if b.returncode:raise BuildError("GIT_FAILED:cat-file")
 return h
def write_zip(dest,ordered,members,vendor):
 with ZipFile(dest,"w",compression=ZIP_DEFLATED,compresslevel=6,allowZip64=True)as z:
  for d in ordered:
   a=d["path"];c=members[a]if a in members else vendor.read(a);b=ZipInfo(a,ZIP_DATE);b.compress_type,b.external_attr,b.create_system=ZIP_DEFLATED,0o100644<<16,3
   if len(c)!=d["bytes"]or sha256(c)!=d["sha256"]:raise BuildError("MEMBER_DIGEST_MISMATCH:"+a)
   with z.open(b,"w",force_zip64=False)as s:s.write(c)
def build(repo,rev,vendor_zip,vendor_sha,out,tag=None):
 if sha256_file(vendor_zip)!=vendor_sha:raise BuildError("VENDOR_ZIP_SHA_MISMATCH")
 if(k:=json.loads(vendor_zip.with_name(vendor_zip.name[:-4]+".manifest.json").read_text(encoding="utf-8"))).get("schema")!=SCHEMA:raise BuildError("VENDOR_MANIFEST_SCHEMA")
 f,l={x["path"]:x for x in k["files"]},git(repo,"rev-parse","--verify",rev+"^{commit}").decode().strip();d=tracked_members(repo,l);a=json.loads(d[VERSION_FILE].decode("utf-8"))["version"]
 if not re.fullmatch(r"\d+\.\d+\.\d+",a)or tag is not None and tag!=a:raise BuildError("VERSION_INVALID")
 if a==k.get("product_version"):raise BuildError("VERSION_NOT_BUMPED")
 R=lambda p,n,s:{"path":p,"bytes":n,"sha256":s,"mode":"0644"};g,j={p:R(p,len(b),sha256(b))for p,b in d.items()},[p for p in f if is_vendored(p)]
 with ZipFile(vendor_zip)as vz:
  if set(j)!={n for n in vz.namelist()if is_vendored(n)}:raise BuildError("VENDOR_FILE_SET_MISMATCH")
  for p in j:g[p]=R(p,f[p]["bytes"],f[p]["sha256"])
  c=[g[p]for p in sorted(g)]
  if not MEMBER_RANGE[0]<=len(c)<=MEMBER_RANGE[1]:raise BuildError("MEMBER_COUNT_OUT_OF_RANGE:%d"%len(c))
  if len(d)<min(TRACKED_MIN,MEMBER_RANGE[0]):raise BuildError("TRACKED_COUNT_TOO_LOW:%d"%len(d))
  o,q,m=sorted(p for p in g if p in f and g[p]["sha256"]!=f[p]["sha256"]),sorted(set(g)-set(f)),sorted(set(f)-set(g));out.mkdir(parents=True,exist_ok=True)
  if any(out.iterdir()):raise BuildError("OUT_NOT_EMPTY")
  r="investor-intelligence-"+a;e=out/(r+".zip");write_zip(e,c,d,vz)
 W=lambda n,t:(out/n).write_text(t,encoding="utf-8",newline="\n");pv,nv,h="V"+k["product_version"].replace(".",""),"V"+a.replace(".",""),out/(r+".manifest.json");W(h.name,json.dumps({**k,"files":c,"file_count":len(c),"product_version":a,"build_kind":f"REPO_BUILD_{nv}_REVIEW_REQUIRED",f"{nv}_base_{pv}_sha256":vendor_sha,f"{nv}_modified_vs_{pv}":o,f"{nv}_added_vs_{pv}":q,f"{nv}_removed_vs_{pv}":m,f"{nv}_source_commit":l},sort_keys=True,ensure_ascii=False,indent=2)+"\n");S=lambda p,s:f"- {p}  {s[p]['sha256'][:12]}"
 W("FILE-DIFF.md","\n".join([f"# FILE-DIFF vs {pv} ({vendor_sha[:8]})","",f"members {len(f)} -> {len(c)} (modified {len(o)}, added {len(q)}, removed {len(m)})","","## Modified",*[S(p,f)+f" -> {g[p]['sha256'][:12]}"for p in o],"","## Added",*[S(p,g)for p in q],"","## Removed",*[S(p,f)for p in m]])+"\n");i={"zip_sha256":sha256_file(e),"members":len(c),"modified":len(o),"added":len(q),"removed":len(m),"manifest_sha256":sha256_file(h)};W("build.json",json.dumps(i));W("SHA256SUMS",f"{i['zip_sha256']} *{e.name}\n{i['manifest_sha256']} *{h.name}\n");return{**i,"version":a,"commit":l,"zip":str(e)}
def main(argv=None):
 ap=argparse.ArgumentParser();A=ap.add_argument;A("--repo",type=Path,required=True);A("--rev",default="HEAD");A("--vendor-zip",type=Path,required=True);A("--vendor-zip-sha256",required=True);A("--out",type=Path,required=True);A("--expect-version");A("--twice",action="store_true");a=ap.parse_args(argv);B=lambda o:build(a.repo.resolve(),a.rev,a.vendor_zip.resolve(),a.vendor_zip_sha256,o,a.expect_version)
 try:
  b=B(a.out.resolve())
  if a.twice:
   c=B(d:=a.out.resolve().with_name(a.out.name+".twice"));shutil.rmtree(d)
   if c["zip_sha256"]!=b["zip_sha256"]or c["manifest_sha256"]!=b["manifest_sha256"]:raise BuildError("NOT_DETERMINISTIC")
   b["twice_identical"]=True
 except BuildError as e:print("BUILD_REFUSED "+str(e),file=sys.stderr);return 1
 print(json.dumps(b,sort_keys=True));return 0
if __name__=="__main__":sys.exit(main())
