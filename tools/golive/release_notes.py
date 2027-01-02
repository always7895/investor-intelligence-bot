import argparse,json,re,subprocess,sys;from pathlib import Path
ROOT=Path(__file__).resolve().parents[2];sys.path.insert(0,str(ROOT/"scripts"))
from security_check import scan_text
_PC=json.loads((ROOT/"config/py-catalog-v1.json").read_text("utf-8"));_K=_PC["os_rn"].split("\n")
PRIVATE={"private path":re.compile(_K[0]),"e-mail address":re.compile(_K[1]),"workers.dev address":re.compile(r"(?i)\.workers\.dev\b")}
GROUPS=dict(zip(("feat","fix","perf","other"),_K[2:6]));UPKEEP=set(_K[6].split())
private=lambda t:[r for r,p in PRIVATE.items()if p.search(t)]+(["secret"]if scan_text("",t)else[])
bilingual=lambda s:(ls:=s.splitlines(),zh:=re.compile(r"[\u4e00-\u9fff]"))and any(map(zh.search,ls))and any(not zh.search(l)and len(re.findall(r"[A-Za-z]{2,}",l))>2 for l in ls)
def commits(repo,rev):
 g=lambda*a:subprocess.run(["git","-C",str(repo),*a],capture_output=True,check=True,encoding="utf-8").stdout
 t=g("describe","--tags","--abbrev=0","--match","v*",rev+"^").strip()
 return t,[l.split("\t",1)for l in g("log","--no-merges","--format=%h%x09%s",f"{t}..{rev}").splitlines()]
def notes(s,tag,log):
 f,u={g:[]for g in GROUPS},0
 for _,sub in log:
  m=re.fullmatch(_K[7],sub);k=m[1].lower()if m else"wip"
  if UPKEEP&set(k.split()):u+=1
  else:f[k if k in GROUPS else"other"].append(m[2]if k in GROUPS else sub)
 ps=[s.strip(),_K[8].format(tag,tag),*(f"### {t}\n\n"+"\n".join(f"- {x}"for x in f[g])for g,t in GROUPS.items()if f[g])]
 if u:ps.append(_K[9].format(u,u))
 return"\n\n".join(ps)+"\n"
def main(argv=None):
 p=argparse.ArgumentParser();A=p.add_argument;A("summary",type=Path);A("--out",type=Path,required=True);A("--rev",default="HEAD");A("--repo",type=Path,default=ROOT);a=p.parse_args(argv)
 try:s,(tag,log)=a.summary.read_text("utf-8-sig"),commits(a.repo,a.rev)
 except(OSError,UnicodeError)as e:print(f"RELEASE NOTES REFUSED {type(e).__name__}: {_K[10]}",file=sys.stderr);return 1
 except subprocess.CalledProcessError:print(_K[11],file=sys.stderr);return 1
 pr=[f"{w}: {r}"for w,t in[(f"summary line {i}",x)for i,x in enumerate(s.splitlines(),1)]+[(f"commit {c}",x)for c,x in log]for r in private(t)]+([_K[12]]if not bilingual(s)else[])
 if pr:print("RELEASE NOTES REFUSED\n"+"\n".join(pr),file=sys.stderr);return 1
 a.out.parent.mkdir(parents=True,exist_ok=True);a.out.write_text(notes(s,tag,log),"utf-8",newline="\n");print(f"RELEASE NOTES OK {a.out} commits={len(log)} since={tag}");return 0
if __name__=="__main__":sys.exit(main())
