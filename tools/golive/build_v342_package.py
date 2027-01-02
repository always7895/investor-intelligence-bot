import argparse,hashlib,json,re,shutil,subprocess,sys;from pathlib import Path;from zipfile import ZIP_DEFLATED,ZipFile,ZipInfo
_PC=json.loads((Path(__file__).resolve().parents[2]/"config/py-catalog-v1.json").read_text("utf-8"))
_K=_PC["os_pkg"].split("\t");SCHEMA,VERSION_FILE,_EX,_VP,_VF,_DESC,_RX=*_K[:7],;EXCLUDE_PREFIXES,VENDORED_PREFIXES,VENDORED_FILES,MEMBER_RANGE,TRACKED_MIN,ZIP_DATE=tuple(_EX.split(",")),tuple(_VP.split(",")),(  _VF,),(2500,4200),100,(2026,11,30,0,0,0)
sha256,is_vendored,is_excluded=lambda b:hashlib.sha256(b).hexdigest(),lambda p:p in VENDORED_FILES or p.startswith(VENDORED_PREFIXES),lambda p:p.startswith(EXCLUDE_PREFIXES)
class BuildError(Exception):pass
sha256_file=lambda p:hashlib.file_digest(p.open("rb"),"sha256").hexdigest()
def git(r,*a):
 if(x:=subprocess.run(["git","-C",str(r),*a],capture_output=True)).returncode:raise BuildError("GIT_FAILED:"+a[0])
 return x.stdout
def tracked_members(r,rev):
 d,h=[],{}
 for e in filter(None,git(r,"ls-tree","-r","-z","--full-tree",rev).decode().split("\0")):
  j,a=e.split("\t",1);i,k,_=j.split()
  if is_excluded(a):continue
  if k!="blob"or i not in("100644","100755"):raise BuildError(_K[17]+a)
  if is_vendored(a):raise BuildError(_K[18]+a)
  d.append(a)
 b=subprocess.Popen(["git","-C",str(r),"cat-file","--batch"],stdin=subprocess.PIPE,stdout=subprocess.PIPE)
 try:
  for a in d:
   b.stdin.write(f"{rev}:{a}\n".encode());b.stdin.flush();c=b.stdout.readline().split()
   if len(c)!=3 or c[1]!=b"blob"or len(l:=b.stdout.read(int(c[2])))!=int(c[2]):raise BuildError(_K[19]+a)
   h[a]=l;b.stdout.read(1)
 finally:b.stdin.close();b.wait()
 if b.returncode:raise BuildError("GIT_FAILED:cat-file")
 return h
def write_zip(dest,ord_m,mem,vz):
 with ZipFile(dest,"w",ZIP_DEFLATED,compresslevel=6,allowZip64=True)as z:
  for d in ord_m:
   a=d["path"];c=mem[a]if a in mem else vz.read(a);b=ZipInfo(a,ZIP_DATE);b.compress_type,b.external_attr,b.create_system=ZIP_DEFLATED,0o100644<<16,3
   if len(c)!=d["bytes"]or sha256(c)!=d["sha256"]:raise BuildError(_K[20]+a)
   with z.open(b,"w",force_zip64=False)as s:s.write(c)
def build(repo,rev,vzip,vsha,out,tag=None):
 if sha256_file(vzip)!=vsha:raise BuildError(_K[7])
 if(k:=json.loads(vzip.with_name(vzip.name[:-4]+".manifest.json").read_text("utf-8"))).get("schema")!=SCHEMA:raise BuildError(_K[8])
 f,l={x["path"]:x for x in k["files"]},git(repo,"rev-parse","--verify",rev+"^{commit}").decode().strip();d=tracked_members(repo,l);a=json.loads(d[VERSION_FILE])["version"]
 if not re.fullmatch(r"\d+\.\d+\.\d+",a)or tag is not None and tag!=a:raise BuildError(_K[9])
 if a==k.get("product_version"):raise BuildError(_K[10])
 R=lambda p,n,s:{"path":p,"bytes":n,"sha256":s,"mode":"0644"};g,j={p:R(p,len(b),sha256(b))for p,b in d.items()},[p for p in f if is_vendored(p)]
 with ZipFile(vzip)as vz:
  if set(j)!={n for n in vz.namelist()if is_vendored(n)}:raise BuildError(_K[11])
  for p in j:g[p]=R(p,f[p]["bytes"],f[p]["sha256"])
  for p,e in json.loads(d["cloud/package-lock.json"])["packages"].items():
   m=f"cloud/{p}/package.json"
   if p and(json.loads(vz.read(m)).get("version")!=e["version"]if m in g else not e.get("optional")):raise BuildError(_K[12]+p)
  c=[g[p]for p in sorted(g)]
  if not MEMBER_RANGE[0]<=len(c)<=MEMBER_RANGE[1]:raise BuildError(f"{_K[13]}{len(c)}")
  if len(d)<TRACKED_MIN:raise BuildError(f"{_K[14]}{len(d)}")
  o,q,m=sorted(p for p in g if p in f and g[p]["sha256"]!=f[p]["sha256"]),sorted(set(g)-set(f)),sorted(set(f)-set(g));out.mkdir(parents=True,exist_ok=True)
  if any(out.iterdir()):raise BuildError(_K[15])
  r="investor-intelligence-"+a;e=out/(r+".zip");write_zip(e,c,d,vz)
 W=lambda n,t:(out/n).write_text(t,"utf-8",newline="\n");pv,nv,h="V"+k["product_version"].replace(".",""),"V"+a.replace(".",""),out/(r+".manifest.json")
 W(h.name,json.dumps({**{x:y for x,y in k.items()if not re.match(_RX,x)},"production_deploy_authorized":False,"files":c,"file_count":len(c),"product_version":a,"build_kind":f"REPO_BUILD_{nv}_REVIEW_REQUIRED",f"{nv}_base_{pv}_sha256":vsha,f"{nv}_modified_vs_{pv}":o,f"{nv}_added_vs_{pv}":q,f"{nv}_removed_vs_{pv}":m,f"{nv}_source_commit":l},sort_keys=True,ensure_ascii=False,indent=2)+"\n")
 S=lambda p,s:f"- {p}  {s[p]['sha256'][:12]}"
 W("FILE-DIFF.md","\n".join([f"# FILE-DIFF vs {pv} ({vsha[:8]})","",f"members {len(f)} -> {len(c)} (modified {len(o)}, added {len(q)}, removed {len(m)})","","## Modified",*[S(p,f)+f" -> {g[p]['sha256'][:12]}"for p in o],"","## Added",*[S(p,g)for p in q],"","## Removed",*[S(p,f)for p in m]])+"\n")
 i={"zip_sha256":sha256_file(e),"members":len(c),"modified":len(o),"added":len(q),"removed":len(m),"manifest_sha256":sha256_file(h)};W("build.json",json.dumps(i));W("SHA256SUMS",f"{i['zip_sha256']} *{e.name}\n{i['manifest_sha256']} *{h.name}\n");return{**i,"version":a,"commit":l,"zip":str(e)}
def main(argv=None):
 ap=argparse.ArgumentParser(description=_DESC);A=ap.add_argument;A("--repo",type=Path,required=True);A("--rev",default="HEAD");A("--vendor-zip",type=Path,required=True);A("--vendor-zip-sha256",required=True);A("--out",type=Path,required=True);A("--expect-version");A("--twice",action="store_true");a=ap.parse_args(argv);B=lambda o:build(a.repo.resolve(),a.rev,a.vendor_zip.resolve(),a.vendor_zip_sha256,o,a.expect_version)
 try:
  b=B(a.out.resolve())
  if a.twice:
   d=a.out.resolve().with_name(a.out.name+".twice")
   try:c=B(d)
   finally:shutil.rmtree(d,ignore_errors=True)
   if c["zip_sha256"]!=b["zip_sha256"]or c["manifest_sha256"]!=b["manifest_sha256"]:raise BuildError(_K[16])
   b["twice_identical"]=True
 except BuildError as e:print("BUILD_REFUSED "+str(e),file=sys.stderr);return 1
 print(json.dumps(b,sort_keys=True));return 0
if __name__=="__main__":sys.exit(main())
