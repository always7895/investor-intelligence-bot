import argparse,json,os,re,shutil,subprocess,sys;from pathlib import Path
ROOT=Path(__file__).resolve().parents[2];SYNC_MJS=(Path(__file__).resolve().parent/"gemini_web_github_sync.mjs").resolve()
DEFAULT_REMOTE,DEFAULT_BASE,DEFAULT_HIGHEST_THINKING="https://github.com/always7895/investor-intelligence-bot.git","84e5310a7965e0366ecd803e3486915081187b48",r"高(?:\s|[（(])*詳盡|最高|Max|Deep\s*Think|High\s*\(?detailed\)?|\bHigh\b|^高$"
PRIVACY_RULES=(("workers_dev",re.compile(r"https?://(?!synthetic\.workers\.dev)[A-Za-z0-9.-]+\.workers\.dev",re.I)),("github_token",re.compile(r"\b(?:gh[pousr]_[A-Za-z0-9_]{30,}|github_pat_[A-Za-z0-9_]{22,})\b")),("private_key",re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH |ENCRYPTED )?PRIVATE KEY-----")),("workspace_path",re.compile(r"_workspace[\\/]+work[\\/]+scratch",re.I)),("personal_user_path",re.compile(r"(?i)(?:[A-Za-z]:[\\/]{1,2}Users[\\/]{1,2}(?!Public\b|<[^>]+>|%USERNAME%|\*[\\/])[^\\/\s\"'|)]+[\\/]{1,2}|(?<![A-Za-z0-9_:])(?:/Users/|/home/)(?!shared/|public/|Public\b|<[^>]+>|%USERNAME%|\*/)[^/\s\"'`|)]+/)")))
G=lambda*a,check=True:subprocess.run(["git","-C",str(ROOT),*a],capture_output=True,check=check,text=True,encoding="utf-8",errors="replace")
def scan_lines(lines,extra_forbidden=None,*,label="diff"):
 a={b:sum(bool(r.search(x))for x in lines)for b,r in PRIVACY_RULES}
 if extra_forbidden and(f:=sum(bool(d and d in x)for x in lines for d in extra_forbidden)):a["forbidden_literal"]=f
 if c:={k:v for k,v in a.items()if v>0}:raise RuntimeError(f"PRIVACY_SCAN_BLOCKED:{label}:{json.dumps(c)}")
 return{"scanned_lines":len(lines),**a}
diff_added=lambda b,r:[x[1:]for x in G("diff","-U0",f"{b}..{r}").stdout.splitlines()if x.startswith("+")and not x.startswith("+++")]
scan_diff=lambda b,r,e=None,lines=None:scan_lines(diff_added(b,r)if lines is None else lines,e,label=f"git_diff:{r}")
def triage_with_system_one(dl,sc,*,root=ROOT):
 pc,tc,n=("SAFE","REVIEW_REQUIRED"),("TRIVIAL","STANDARD","HIGH_IMPACT_ARCH"),len(dl);ft=tc[(n>=20)+(n>=400)];fb={"privacy_risk":{"choice":"SAFE"},"change_tier":{"choice":ft}}
 try:
  str(root/"scripts")in sys.path or sys.path.insert(0,str(root/"scripts"));import core_primitives as cp
  r=cp.system_one_decide({"added_lines":n,"scan":sc,"sample":[x[:80]for x in dl[:6]]},{"privacy_risk":{"type":"choice","question":"Secrets or personal paths?","criteria":pc},"change_tier":{"type":"choice","question":"Change tier?","criteria":tc}},root=root,fallback=fb,timeout=15.)
 except Exception as e:r={"status":"FALLBACK","mode":"standalone_deterministic","reason":type(e).__name__,"answers":fb}
 a=r.get("answers")or{};g=lambda q,cs,d:x if(x:=(a.get(q)or{}).get("choice"))in cs else d;pf=(a.get("privacy_risk")or{}).get("confidence")
 return{**{k:r.get(k)for k in("status","mode","engine","reason")},"privacy_risk":g("privacy_risk",pc,"SAFE"),"privacy_confidence":pf if isinstance(pf,(int,float))else 0.,"change_tier":g("change_tier",tc,ft)}
scan_workflow_payload=lambda cfg,e=None:{**{f"file:{Path(p).name}":scan_lines(Path(p).read_text("utf-8","replace").splitlines(),e,label=f"attachment:{Path(p).name}")for p in[*cfg.get("fallbackFiles",[]),*cfg.get("extraFiles",[])]},"prompts":scan_lines([x for a in cfg.get("lanes",[])for x in str(a.get("prompt")or"").splitlines()],e,label="prompts")}
def push_with_lease(u,lb,rb,sha=None):
 if not(b:=sha):
  a=G("rev-parse","--verify",f"refs/remotes/origin/{rb}",check=False)
  if a.returncode or not(b:=a.stdout.strip()):raise RuntimeError("MISSING_EXPECTED_REMOTE_SHA:"+rb)
 G("push",f"--force-with-lease=refs/heads/{rb}:{b}",u,f"{lb}:refs/heads/{rb}");return G("rev-parse",lb).stdout.strip()
normalize_workflow_config=lambda cfg:(lambda a:{**cfg,"defaultThinkingMatch":a,"lanes":[{**b,**({"thinkingMatch":a}if not b.get("thinkingMatch")and b.get("thinkingMatch")is not False else{})}for b in cfg.get("lanes",[])]})(cfg.get("defaultThinkingMatch")or DEFAULT_HIGHEST_THINKING)
def run_ego(cfg,od):
 cfg=normalize_workflow_config(cfg);od.mkdir(parents=True,exist_ok=True);e=cfg.get("roundTag","run");d,c=(od/f"_wf_{e}_cfg.json").resolve(),(od/f"_wf_{e}_entry.mjs").resolve();d.write_text(json.dumps(cfg,ensure_ascii=False),"utf-8");c.write_text(f"globalThis.__GEMINI_WF_CONFIG_PATH={json.dumps(d.as_posix())};\nawait import({json.dumps(SYNC_MJS.as_uri())});\n","utf-8")
 b=subprocess.run([shutil.which("ego-browser")or shutil.which("ego-browser.cmd")or"ego-browser","nodejs","-e",f"await import({json.dumps(c.as_uri())})"],capture_output=True,text=True,encoding="utf-8",errors="replace",timeout=int(cfg.get("timeoutMs",360000))//1000+90);print(b.stdout)
 if b.stderr.strip():print(b.stderr,file=sys.stderr)
 a=next((json.loads(x.strip().split("=",1)[1])for x in(b.stdout+"\n"+b.stderr).splitlines()if x.strip().startswith("WORKFLOW_SUMMARY=")),None)
 if b.returncode:raise RuntimeError(f"EGO_WORKFLOW_FAILED:{b.returncode}")
 if not cfg.get("listModelsOnly")and(not a or not all(h.get("done")for h in a.get("lanes",[]))):raise RuntimeError(f"GEMINI_WORKFLOW_INCOMPLETE:{json.dumps(a)}")
 return a or{"raw_stdout_lines":len(b.stdout.splitlines())}
def main(argv=None):
 ap=argparse.ArgumentParser();A=ap.add_argument;A("--config",type=Path);A("--push-branch",default="");A("--remote-branch",default="review/v4.0-ultra");A("--expected-remote-sha");A("--remote-url",default=DEFAULT_REMOTE);A("--base-sha",default=DEFAULT_BASE);A("--local-triage-only",action="store_true");a=ap.parse_args(argv)
 if not(a.config or a.local_triage_only):ap.error("--config required")
 d=json.loads(a.config.read_text("utf-8"))if a.config else{};b=[os.environ[k]for k in("CLOUDFLARE_ACCOUNT_ID",)if os.environ.get(k)];r=a.push_branch or"HEAD";dl=diff_added(a.base_sha,r);c={"scan_payload":scan_workflow_payload(d,b),"scan":scan_diff(a.base_sha,r,b,lines=dl),"system_one_triage":(t:=triage_with_system_one(dl,{}))}
 if t["privacy_risk"]=="REVIEW_REQUIRED"and t["privacy_confidence"]>=.85:print(f"WARNING: System One REVIEW_REQUIRED ({t['privacy_confidence']:.2f})",file=sys.stderr)
 if a.local_triage_only:print(json.dumps(c,ensure_ascii=False,indent=2));return 0
 if a.push_branch:c["pushed_sha"]=push_with_lease(a.remote_url,a.push_branch,a.remote_branch,a.expected_remote_sha)
 c["workflow"]=run_ego(d,Path(d["outDir"]));print(json.dumps(c,ensure_ascii=False,indent=2));return 0
if __name__=="__main__":raise SystemExit(main())
