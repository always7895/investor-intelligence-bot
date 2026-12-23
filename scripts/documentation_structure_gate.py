#!/usr/bin/env python3
"""The repository keeps exactly the Markdown files in BUDGETS, each with a byte limit. A new rule belongs in a check, a test or a script comment."""
import re,subprocess;from pathlib import Path;from urllib.parse import unquote,urlsplit;ROOT=Path(__file__).resolve().parents[1];BUDGETS={'AGENTS.md':169,'CLAUDE.md':12,'README.md':6144,'docs/PUBLIC_OPTIONS_PROVIDER_RIGHTS_REVIEW.md':606};_b=re.compile('monopoly|2Y CAGR|(?<!非)目標價|成長分|機會分|評分|爆發力',re.I);_e={'_workspace','_archive','.git','node_modules'};_j=re.compile(r'!?\[[^\]\n]*\]\(\s*(<[^>\n]+>|[^\s)]+)(?:\s+"[^"\n]*")?\s*\)');_h=re.compile(r"^ {0,3}\[[^\]\n]+\]:\s*(<[^>\n]+>|\S+)",re.M)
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
    root = Path(root)
    listing = subprocess.check_output(['git', '-C', str(root), 'ls-files', '--cached', '--others', '--exclude-standard', '-z', '--', '*.md'], stderr=subprocess.DEVNULL)
    names = sorted({name.decode() for name in listing.split(b'\0') if name})
    if not names:
        raise ValueError('Markdown inventory is empty')
    findings = [f'{name}: required document missing' for name in BUDGETS if name not in names]
    total = 0
    for name in names:
        path = root / name
        if name not in BUDGETS:
            findings.append(f'{name}: not an allowed document; put the rule into a check, a test or a script comment')
        if path.is_symlink() or not path.resolve().is_relative_to(root.resolve()):
            findings.append(f'{name}: unsafe document path')
            continue
        try:
            raw = path.read_bytes()
            text = raw.decode('utf-8-sig')
        except (OSError, UnicodeError):
            findings.append(f'{name}: missing/unreadable UTF-8 document')
            continue
        total += len(raw)
        if not text.strip():
            findings.append(f'{name}: empty document')
        if len(raw) > BUDGETS.get(name, len(raw)):
            findings.append(f'{name}: {len(raw)} bytes exceeds {BUDGETS[name]}')
        if name == 'README.md':
            findings += [f'{name}: legacy term {term!r}' for term in sorted({m[0] for m in _b.finditer(text)})]
        for target in link_targets(text):
            try:
                local = local_target(root, name, target)
            except ValueError:
                findings.append(f'{name}: unsafe/malformed link')
                continue
            if local and not local.exists():
                findings.append(f'{name}: missing local file link {target}')
    return findings, {'markdown_files': len(names), 'markdown_bytes': total}
def main():
 try:a,b=audit()
 except(OSError,ValueError,subprocess.CalledProcessError):print('DOCUMENTATION STRUCTURE FAILED: Git inventory unavailable');return 1
 print(f"DOCUMENTATION STRUCTURE: {b['markdown_files']} Markdown files / {b['markdown_bytes']} bytes")
 for f in a:print(f'- {f}')
 print('DOCUMENTATION STRUCTURE '+('FAILED'if a else'PASSED (offline file targets; not semantic certification)'));return int(bool(a))
if __name__=='__main__':raise SystemExit(main())
