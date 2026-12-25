#!/usr/bin/env python3
from __future__ import annotations;import argparse,hashlib,json,re,shutil,subprocess,sys;from pathlib import Path;from zipfile import ZIP_DEFLATED,ZipFile,ZipInfo;SCHEMA,VERSION_FILE,EXCLUDE_PREFIXES,VENDORED_PREFIXES,VENDORED_FILES,MEMBER_RANGE,TRACKED_MIN,ZIP_DATE="B37_V342_WIRED_PACKAGE_V1","config/v342-publication-cadence.json",("tests/golive/","cloud/test/golive/","tools/workflows/"),("cloud/node_modules/",),("InvestorIntelligence.exe",),(2500,4200),100,(2026,11,30,0,0,0);sha256,is_vendored,is_excluded=lambda data:hashlib.sha256(data).hexdigest(),lambda path:path in VENDORED_FILES or path.startswith(VENDORED_PREFIXES),lambda path:path.startswith(EXCLUDE_PREFIXES)
_A,_B,_C,_D,_E,_F='manifest_sha256','product_version','sha256','zip_sha256','utf-8','.manifest.json'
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
 for e in filter(None,git(repo,"ls-tree","-r","-z","--full-tree",rev).decode(_E).split("\0")):
  j,a=e.split("\t",1);i,k,_=j.split()
  if is_excluded(a):continue
  if k!="blob"or i not in("100644","100755"):raise BuildError("NOT_A_REGULAR_BLOB:"+a)
  if is_vendored(a):raise BuildError("VENDORED_PATH_IS_TRACKED:"+a)
  d.append(a)
 b=subprocess.Popen(["git","-C",str(repo),"cat-file","--batch"],stdin=subprocess.PIPE,stdout=subprocess.PIPE)
 try:
  for a in d:
   b.stdin.write((rev+":"+a+"\n").encode(_E));b.stdin.flush();c=b.stdout.readline().split()
   if not(len(c)==3 and c[1]==b"blob"and len(l:=b.stdout.read(int(c[2])))==int(c[2])):raise BuildError("BLOB_UNREADABLE:"+a)
   h[a]=l;b.stdout.read(1)
 finally:b.stdin.close();b.wait()
 if b.returncode:raise BuildError("GIT_FAILED:cat-file")
 return h
def write_zip(dest,ordered,members,vendor):
 with ZipFile(dest,"w",compression=ZIP_DEFLATED,compresslevel=6,allowZip64=True)as z:
  for d in ordered:
   a=d["path"];c=members[a]if a in members else vendor.read(a);b=ZipInfo(a,ZIP_DATE);b.compress_type,b.external_attr,b.create_system=ZIP_DEFLATED,0o100644<<16,3
   if len(c)!=d["bytes"]or sha256(c)!=d[_C]:raise BuildError("MEMBER_DIGEST_MISMATCH:"+a)
   with z.open(b,"w",force_zip64=False)as s:s.write(c)
def build(repo,rev,vendor_zip,vendor_sha,out,tag=None):
 if sha256_file(vendor_zip)!=vendor_sha:raise BuildError("VENDOR_ZIP_SHA_MISMATCH")
 if(k:=json.loads(vendor_zip.with_name(vendor_zip.name[:-4]+_F).read_text(encoding=_E))).get("schema")!=SCHEMA:raise BuildError("VENDOR_MANIFEST_SCHEMA")
 f,l={x["path"]:x for x in k["files"]},git(repo,"rev-parse","--verify",rev+"^{commit}").decode().strip();d=tracked_members(repo,l);a=json.loads(d[VERSION_FILE].decode(_E))["version"]
 if not re.fullmatch(r"\d+\.\d+\.\d+",a)or tag is not None and tag!=a:raise BuildError("VERSION_INVALID")
 if a==k.get(_B):raise BuildError("VERSION_NOT_BUMPED")
 R=lambda p,n,s:{"path":p,"bytes":n,_C:s,"mode":"0644"};g,j={p:R(p,len(b),sha256(b))for p,b in d.items()},[p for p in f if is_vendored(p)]
 with ZipFile(vendor_zip)as vz:
  if set(j)!={n for n in vz.namelist()if is_vendored(n)}:raise BuildError("VENDOR_FILE_SET_MISMATCH")
  for p in j:g[p]=R(p,f[p]["bytes"],f[p][_C])
  # an old vendor zip would ship the versions that the lock file replaced; optional packages belong to other systems
  for p,e in json.loads(d["cloud/package-lock.json"])["packages"].items():
   m=f"cloud/{p}/package.json"
   if p and(json.loads(vz.read(m)).get("version")!=e["version"]if m in g else not e.get("optional")):raise BuildError("VENDOR_IS_NOT_THE_LOCK_FILE:"+p)
  c=[g[p]for p in sorted(g)]
  if not MEMBER_RANGE[0]<=len(c)<=MEMBER_RANGE[1]:raise BuildError("MEMBER_COUNT_OUT_OF_RANGE:%d"%len(c))
  if len(d)<min(TRACKED_MIN,MEMBER_RANGE[0]):raise BuildError("TRACKED_COUNT_TOO_LOW:%d"%len(d))
  o,q,m=sorted(p for p in g if p in f and g[p][_C]!=f[p][_C]),sorted(set(g)-set(f)),sorted(set(f)-set(g));out.mkdir(parents=True,exist_ok=True)
  if any(out.iterdir()):raise BuildError("OUT_NOT_EMPTY")
  r="investor-intelligence-"+a;e=out/(r+".zip");write_zip(e,c,d,vz)
 W=lambda n,t:(out/n).write_text(t,encoding=_E,newline="\n");pv,nv,h="V"+k[_B].replace(".",""),"V"+a.replace(".",""),out/(r+_F);k_clean={x:y for x,y in k.items()if not re.match(r"^V\d+_(?:base_|modified_vs_|added_vs_|removed_vs_|source_commit)",x)};W(h.name,json.dumps({**k_clean,"production_deploy_authorized":False,"files":c,"file_count":len(c),_B:a,"build_kind":f"REPO_BUILD_{nv}_REVIEW_REQUIRED",f"{nv}_base_{pv}_sha256":vendor_sha,f"{nv}_modified_vs_{pv}":o,f"{nv}_added_vs_{pv}":q,f"{nv}_removed_vs_{pv}":m,f"{nv}_source_commit":l},sort_keys=True,ensure_ascii=False,indent=2)+"\n");S=lambda p,s:f"- {p}  {s[p]['sha256'][:12]}"
 W("FILE-DIFF.md","\n".join([f"# FILE-DIFF vs {pv} ({vendor_sha[:8]})","",f"members {len(f)} -> {len(c)} (modified {len(o)}, added {len(q)}, removed {len(m)})","","## Modified",*[S(p,f)+f" -> {g[p]['sha256'][:12]}"for p in o],"","## Added",*[S(p,g)for p in q],"","## Removed",*[S(p,f)for p in m]])+"\n");i={_D:sha256_file(e),"members":len(c),"modified":len(o),"added":len(q),"removed":len(m),_A:sha256_file(h)};W("build.json",json.dumps(i));W("SHA256SUMS",f"{i['zip_sha256']} *{e.name}\n{i['manifest_sha256']} *{h.name}\n");return{**i,"version":a,"commit":l,"zip":str(e)}
def main(argv=None):
 ap=argparse.ArgumentParser(description="Builds the release zip and its .manifest.json from one commit. cloud/node_modules and the exe come from the vendor zip, an earlier release.");A=ap.add_argument;A("--repo",type=Path,required=True);A("--rev",default="HEAD");A("--vendor-zip",type=Path,required=True);A("--vendor-zip-sha256",required=True);A("--out",type=Path,required=True);A("--expect-version");A("--twice",action="store_true");a=ap.parse_args(argv);B=lambda o:build(a.repo.resolve(),a.rev,a.vendor_zip.resolve(),a.vendor_zip_sha256,o,a.expect_version)
 try:
  b=B(a.out.resolve())
  if a.twice:
   d=a.out.resolve().with_name(a.out.name+".twice")
   try:c=B(d)
   finally:shutil.rmtree(d,ignore_errors=True)
   if c[_D]!=b[_D]or c[_A]!=b[_A]:raise BuildError("NOT_DETERMINISTIC")
   b["twice_identical"]=True
 except BuildError as e:print("BUILD_REFUSED "+str(e),file=sys.stderr);return 1
 print(json.dumps(b,sort_keys=True));return 0
if __name__=="__main__":sys.exit(main())
