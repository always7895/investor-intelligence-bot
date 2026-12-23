#!/usr/bin/env python3
import re,subprocess;from pathlib import Path;from urllib.parse import unquote,urlsplit;ROOT=Path(__file__).resolve().parents[1];_g='README.md';BUDGETS={'AGENTS.md':169,'CLAUDE.md':12,'state/STATUS.md':2000,_g:543,'RUNBOOK.md':1841,'SECURITY.md':825,'docs/PUBLIC_OPTIONS_PROVIDER_RIGHTS_REVIEW.md':606};REQUIRED=tuple('README.md RUNBOOK.md CHANGELOG.md AGENTS.md CLAUDE.md SECURITY.md state/STATUS.md'.split());RETIRED='RUNBOOK-V342.md','README.zh-TW.md','docs/CURRENT_STATUS_BILINGUAL.md','reports/V400-FORMAL-INVARIANTS-PROOF.md','skills/serenity-public-research/SKILL.md','skills/serenity-public-research/references/ASCHENBRENNER_CONTEXT.md','skills/serenity-public-research/references/CROSS_VALIDATION.md','skills/serenity-public-research/references/RESEARCH_METHOD.md','skills/serenity-public-research/references/SERENITY_LOGIC.md';_i=*REQUIRED[:2],*REQUIRED[5:];_b=re.compile('monopoly|2Y CAGR|(?<!非)目標價|成長分|機會分|評分|爆發力',re.I);_e={'_workspace','_archive','.git','node_modules'};_j=re.compile(r'!?\[[^\]\n]*\]\(\s*(<[^>\n]+>|[^\s)]+)(?:\s+"[^"\n]*")?\s*\)');_h=re.compile(r"^ {0,3}\[[^\]\n]+\]:\s*(<[^>\n]+>|\S+)",re.M)
def _l(d):
 b=[];a=None
 for c in d.splitlines():
  m=re.match('^ {0,3}(`{3,}|~{3,})(.*)$',c)
  if a:
   if m and m[1][0]==a[0]and len(m[1])>=len(a)and not m[2].strip():a=None
  elif m:a=m[1]
  else:b.append(re.sub('(`+).*?\\1','',c))
 return'\n'.join(b)
link_targets=lambda text:[m[1].strip('<>')for p in(_j,_h)for m in p.finditer(_l(text))]
def local_target(root,source,target):
 if target.startswith(('#','//')):return
 c=urlsplit(target)
 if c.scheme:
  if c.scheme not in{'http','https','mailto'}:raise ValueError('unsupported link scheme')
  return
 if not(a:=unquote(c.path)):return
 if'\\'in a:raise ValueError('backslash in file link')
 b=(root/a.lstrip('/')if a[0]=='/'else root/Path(source).parent/a).resolve()
 if not b.is_relative_to(root.resolve()):raise ValueError('file link escapes repository')
 if _e&set(b.relative_to(root.resolve()).parts):raise ValueError('file link enters excluded workspace')
 return b
def audit(root=ROOT):
 b=[];a={};e={};f={_g}
 if not(n:=sorted({p.decode()for p in subprocess.check_output(['git','-C',str(root),'ls-files','--cached','--others','--exclude-standard','-z','--','*.md'],stderr=subprocess.DEVNULL).split(b'\0')if p})):raise ValueError('Markdown inventory is empty')
 for c in n:
  if _e&set(Path(c).parts)or(d:=root/c).is_symlink()or not d.resolve().is_relative_to(root.resolve()):b.append(f'{c}: unsafe document path');continue
  try:j=d.read_bytes();a[c],e[c]=j.decode('utf-8-sig'),len(j)
  except(OSError,UnicodeError):b.append(f'{c}: missing/unreadable UTF-8 document')
 b+=[f'{n}: required entrypoint missing'if n not in a else f'{n}: {e[n]} bytes exceeds {m}'for n,m in BUDGETS.items()if n not in a or e[n]>m]
 for c,h in a.items():
  if not h.strip():b.append(f'{c}: empty document')
  for g in link_targets(h):
   try:
    if(d:=local_target(root,c,g))is None:continue
    if not d.exists():b.append(f'{c}: missing local file link {g}')
    if c==_g:f.add(d.relative_to(root.resolve()).as_posix())
   except ValueError:b.append(f'{c}: unsafe/malformed link')
 b+=[f'{n}: required document missing'for n in REQUIRED if n not in a]+[f'{n}: retired document present'for n in RETIRED if n in a or(root/n).exists()]+[f'{n}: legacy term {t!r}'for n in _i for t in sorted({m[0]for m in _b.finditer(a.get(n,''))})]
 if _g not in a:b.append(f'{_g}: documentation index missing')
 return[*b,*(f'{n}: not linked from {_g}'for n in sorted(set(a)-f)if not n.startswith('skills/'))],{'markdown_files':len(a),'markdown_bytes':sum(e.values())}
def main():
 try:a,b=audit()
 except(OSError,ValueError,subprocess.CalledProcessError):print('DOCUMENTATION STRUCTURE FAILED: Git inventory unavailable');return 1
 print(f"DOCUMENTATION STRUCTURE: {b['markdown_files']} Markdown files / {b['markdown_bytes']} bytes")
 for f in a:print(f'- {f}')
 print('DOCUMENTATION STRUCTURE '+('FAILED'if a else'PASSED (offline file targets; not semantic certification)'));return int(bool(a))
if __name__=='__main__':raise SystemExit(main())
