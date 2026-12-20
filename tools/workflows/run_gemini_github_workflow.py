#!/usr/bin/env python3
from __future__ import annotations;import argparse,json,os,re,shutil,subprocess,sys;from pathlib import Path;ROOT,SYNC_MJS=Path(__file__).resolve().parents[2],(Path(__file__).resolve().parent/"gemini_web_github_sync.mjs").resolve();DEFAULT_REMOTE,DEFAULT_BASE,DEFAULT_HIGHEST_THINKING="https://github.com/always7895/investor-intelligence.git","548532560a7b18d3b28822b7ce8435af5f76fe2d",r"高(?:\s|[（(])*詳盡|最高|Max|Deep\s*Think|High\s*\(?detailed\)?|\bHigh\b|^高$";PRIVACY_RULES=(("workers_dev",re.compile(r"https?://(?!synthetic\.workers\.dev)[A-Za-z0-9.-]+\.workers\.dev",re.I)),("github_token",re.compile(r"\b(?:gh[pousr]_[A-Za-z0-9_]{30,}|github_pat_[A-Za-z0-9_]{22,})\b")),("private_key",re.compile("-----BEGIN "+r"(?:RSA |EC |OPENSSH |ENCRYPTED )?PRIVATE KEY-----")),("workspace_path",re.compile(r"_workspace[\\/]work[\\/]scratch",re.I)),("personal_user_path",re.compile(r"(?i)(?:[A-Za-z]:[\\/]{1,2}Us"+r"ers[\\/]{1,2}(?!Public\b|<[^>]+>|%USERNAME%|\*[\\/])[^\\/\s\"'|)]+[\\/]{1,2}|(?<![A-Za-z0-9_:])(?:/Us"+r"ers/|/ho"+r"me/)(?!shared/|public/|Public\b|<[^>]+>|%USERNAME%|\*/)[^/\s\"'`|)]+/)")));G=lambda*a,**k:subprocess.run(["git","-C",str(ROOT),*a],**k)
def scan_lines(lines,extra_forbidden=None,*,label="diff"):
 a={b:sum(bool(rx.search(ln))for ln in lines)for b,rx in PRIVACY_RULES}
 if extra_forbidden and(fl:=sum(bool(d and d in ln)for ln in lines for d in extra_forbidden)):a["forbidden_literal"]=fl
 if c:={k:v for k,v in a.items()if v>0}:raise RuntimeError(f"PRIVACY_SCAN_BLOCKED:{label}:{json.dumps(c)}")
 return{"scanned_lines":len(lines),**a}
scan_diff=lambda base_sha,branch,extra_forbidden=None:scan_lines([ln[1:]for ln in G("diff","-U0",f"{base_sha}..{branch}",stdout=subprocess.PIPE,check=True,text=True,encoding="utf-8",errors="replace").stdout.splitlines()if ln.startswith("+")and not ln.startswith("+++")],extra_forbidden,label=f"git_diff:{branch}")
scan_workflow_payload=lambda cfg,extra_forbidden=None:{**{f"file:{Path(p).name}":scan_lines(Path(p).read_text(encoding="utf-8",errors="replace").splitlines(),extra_forbidden,label=f"attachment:{Path(p).name}")for p in[*cfg.get("fallbackFiles",[]),*cfg.get("extraFiles",[])]},"prompts":scan_lines([ln for a in cfg.get("lanes",[])for ln in str(a.get("prompt")or "").splitlines()],extra_forbidden,label="prompts")}
def push_with_lease(remote_url,local_branch,remote_branch,expected_remote_sha=None):
 if(b:=expected_remote_sha)is None:
  a=G("rev-parse","--verify",f"refs/remotes/origin/{remote_branch}",capture_output=True,text=True,encoding="utf-8")
  if a.returncode!=0 or not(b:=a.stdout.strip()):raise RuntimeError(f"MISSING_EXPECTED_REMOTE_SHA:pass --expected-remote-sha for refs/heads/{remote_branch}")
 G("push",f"--force-with-lease=refs/heads/{remote_branch}:{b}",remote_url,f"{local_branch}:refs/heads/{remote_branch}",check=True);return G("rev-parse",local_branch,stdout=subprocess.PIPE,check=True,text=True).stdout.strip()
def normalize_workflow_config(cfg):
 """Default every chat & task lane to the highest Gemini reasoning level unless opted out."""
 a=cfg.get("defaultThinkingMatch")or DEFAULT_HIGHEST_THINKING;return{**cfg,"defaultThinkingMatch":a,"lanes":[{**b,**({"thinkingMatch":a}if b.get("thinkingMatch")in(None,"")else{})}for b in cfg.get("lanes",[])]}
def run_ego(cfg,out_dir):
 cfg=normalize_workflow_config(cfg);out_dir.mkdir(parents=True,exist_ok=True);e=cfg.get("roundTag","run");d,c=(out_dir/f"_wf_{e}_cfg.json").resolve(),(out_dir/f"_wf_{e}_entry.mjs").resolve();d.write_text(json.dumps(cfg,ensure_ascii=False,indent=2),encoding="utf-8");c.write_text(f'globalThis.__GEMINI_WF_CONFIG_PATH = {json.dumps(d.as_posix())};\nawait import({json.dumps(SYNC_MJS.as_uri())});\n',encoding="utf-8")
 b=subprocess.run([shutil.which("ego-browser")or shutil.which("ego-browser.cmd")or "ego-browser","nodejs","-e",f"await import({json.dumps(c.as_uri())})"],capture_output=True,text=True,encoding="utf-8",errors="replace",timeout=int(cfg.get("timeoutMs",360000))//1000+90);print(b.stdout)
 if b.stderr.strip():print(b.stderr,file=sys.stderr)
 a=next((json.loads(ln.strip().split("=",1)[1])for ln in(b.stdout+"\n"+b.stderr).splitlines()if ln.strip().startswith("WORKFLOW_SUMMARY=")),None)
 if b.returncode!=0:raise RuntimeError(f"EGO_WORKFLOW_FAILED:{b.returncode}")
 if not cfg.get("listModelsOnly")and(not a or not all(h.get("done")for h in a.get("lanes",[]))):raise RuntimeError(f"GEMINI_WORKFLOW_INCOMPLETE:{json.dumps(a)}")
 return a or{"raw_stdout_lines":len(b.stdout.splitlines())}
def main(argv=None):
 ap=argparse.ArgumentParser(description="GitHub-synced multi-model Gemini Web workflow");A=ap.add_argument;A("--config",type=Path,required=True);A("--push-branch",default="");A("--remote-branch",default="review/v4.0-ultra");A("--expected-remote-sha");A("--remote-url",default=DEFAULT_REMOTE);A("--base-sha",default=DEFAULT_BASE);a=ap.parse_args(argv);d=json.loads(a.config.read_text(encoding="utf-8"));b=[os.environ[k]for k in("CLOUDFLARE_ACCOUNT_ID",)if os.environ.get(k)];c={"scan_payload":scan_workflow_payload(d,b),"scan":scan_diff(a.base_sha,a.push_branch or "HEAD",b)}
 if a.push_branch:c["pushed_sha"]=push_with_lease(a.remote_url,a.push_branch,a.remote_branch,a.expected_remote_sha)
 c["workflow"]=run_ego(d,Path(d["outDir"]));print(json.dumps(c,ensure_ascii=False,indent=2));return 0
if __name__=="__main__":raise SystemExit(main())
