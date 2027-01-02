import argparse,os,re,subprocess,sys,tomllib;from pathlib import Path
ROOT=Path(__file__).resolve().parents[1];_2,_F,_Q=re.compile,2*1024*1024,'utf-8';_T=set('.git .venv venv _work _diag'.split());_TU=_T|{'data','reports','node_modules'}
_S='(?:to'+'ken|se'+'cret|pass'+'word|api[_-]?key|client[_-]?secret|access[_-]?token|channel[_-]?secret|channel[_-]?access[_-]?token|app[_-]?password)';_g=r'(?:\\+|/)'
_i=_2(f"""(?i)C:{_g}Users{_g}(?!Public(?:{_g}|$)|Default(?: User)?(?:{_g}|$)|All Users(?:{_g}|$)|\\*(?:{_g}|$)|<[^>]+>{_g}|%USERNAME%{_g})[^\\\\/\\s"']+{_g}""")
PATTERNS=[('private key',_2('-----BEGIN '+'(?:RSA |EC |OPENSSH )?PRIVATE KEY-----'),False),('GitHub token',_2(r'\bg(?:h[pousr]|ithub_pat)_[A-Za-z0-9_]{30,}\b'),False),('AWS access key',_2(r'\bAKIA[0-9A-Z]{16}\b'),False),('bearer credential',_2(r'Bearer\s+[A-Za-z0-9+/_.=-]{32,}',re.I),False),('assigned sensitive value',_2(f"""(?i)(?<![A-Za-z0-9]){_S}\\b[ \\t]*["']?[ \\t]*(?:(?<![=!<>])=(?!=)[ \\t]*["']?([^"'\\r\\n]{{12,}})["']?|:[ \\t]*["']([^"'\\r\\n]{{12,}})["'])"""),True),('raw LINE user identifier',_2(r'\bU[0-9a-fA-F]{32}\b'),False),('user-specific Windows profile path',_i,False),('cloud API key',_2(r'\b(?:sk-ant-|AIza|xox[abeprs]-)[A-Za-z0-9_-]{30,}'),False)]
WORKERS_DEV_ACCOUNT_PATTERN=_2(r'(?i)\b[a-z0-9-]+\.(?!(?:synthetic|example|test|invalid|placeholder)\.workers\.dev\b)[a-z0-9-]+\.workers\.dev\b');CURRENT_TREE_PATTERNS=[('workers.dev account subdomain',WORKERS_DEV_ACCOUNT_PATTERN,False)]
_w=[_2(p,f)for p,f in((r'^(?:YOUR_|REPLACE_|EXAMPLE_|TEST_|SYNTHETIC_|FAKE_|DUMMY_|CHANGEME|RENDER_CHECK)',re.I),(r'^\$\{[A-Z][A-Z0-9_]+\}$',0),(r'^(?:os\.)?(?:getenv|environ\.get)\($',re.I),(r'^required_secret\($',re.I),(r'^[A-Za-z_]\w*\.get\($',0),(r'^env\.',re.I),(r'^\[string\]\(Get-PropertyValue\b',re.I),(r'^String\(body\.token\b',0),(r'^crypto\.randomUUID\(\)',0),(r'^Random-Secret\b',re.I),(r'^str\(os\.getenv\(',re.I),(r'^<redacted>',re.I),(r'^(?:[A-Z_]*=?%s\\n)+$',0))]
_b={Path(p)for p in('config/delivery.json','config/portfolio.local.json','config/users.local.json','config/tenants.local.json','config/line_user_id.txt','line_user_id.txt')}
_a3=_2(r'(?i)-----BEGIN|\bg(?:h[pousr]|ithub_pat)_|sk-ant-|AIza|xox|\bAKIA|Bearer\s|\bU[0-9a-f]{32}\b|C:(?:\\+|/)Users(?:\\+|/)|\.workers\.dev\b|token|secret|password|api[_-]?key');_n={}
def _ls():
 try:return[ROOT/e.decode()for e in subprocess.check_output(['git','-C',str(ROOT),'ls-files','-z'],stderr=subprocess.DEVNULL).split(b'\0')if e]
 except(OSError,subprocess.CalledProcessError,UnicodeDecodeError):return[p for p in ROOT.rglob('*')if p.is_file()and not _TU&set(p.relative_to(ROOT).parts)]
def _ok(m):
 b=[v for v in m.groups()if v is not None]if m.lastindex else()
 return bool(b)and(not(c:=b[len(b)-1].strip())or any(p.match(c)for p in _w))
scan_text=lambda rel,txt:[]if _a3.search(txt)is None else[f"{rel}:{txt.count(chr(10),0,m.start())+1}: possible {a}"for a,b,c in(*PATTERNS,*CURRENT_TREE_PATTERNS)for m in b.finditer(txt)if not(c and _ok(m))]
def scan_repository(files=None):
 out,sg=[],tuple(id(x)for x in(*PATTERNS,*CURRENT_TREE_PATTERNS))
 for f in files if files is not None else _ls():
  try:h=f.relative_to(ROOT)
  except ValueError:continue
  if h in _b:out.append(f'{h}: forbidden tenant/private file is tracked');continue
  if h.suffix.lower()in{'.pyc','.pyo'}or'__pycache__'in h.parts:out.append(f'{h}: forbidden bytecode artifact is tracked');continue
  if any(n in _T for n in h.parts):continue
  k=str(f)
  try:
   j=os.stat(k)
   if j.st_size>_F:continue
   if(e:=_n.get(k))and e[:3]==(j.st_mtime_ns,j.st_size,sg):out.extend(e[3]);continue
   g=f.read_bytes();r=()if len(g)>_F or b'\0'in g[:4096]else tuple(scan_text(h,g.decode()));_n[k]=j.st_mtime_ns,j.st_size,sg,r;out.extend(r)
  except(OSError,UnicodeDecodeError):pass
 return out
CODE_RULES=(('broker or private-position access',_2(r'(?i)\b(?:ib_insync|ib_async|ibapi|interactivebrokers|clientportal)\b|/iserver/|\bIBKR_(?:CP|READONLY)|private[-_]sync')),('paid or cloud-inference provider',_2(r'(?i)\benv\.AI\b|https?://(?:[\w-]+\.)*(?:openai\.com|anthropic\.com|generativelanguage\.googleapis\.com|openrouter\.ai|groq\.com|mistral\.ai|cohere\.com|together\.xyz|deepseek\.com|polygon\.io|massive\.com|finnhub\.io|twelvedata\.com|financialmodelingprep\.com|eodhd\.com|tiingo\.com|intrinio\.com|tradier\.com|marketdata\.app|orats\.io|alpaca\.markets)\b')),('LINE bulk send',_2(r'/message/(?:multicast|broadcast|narrowcast)\b')))
OWNER_PUSH_FILE='cloud/src/v213/v342-line.ts';_CA=_2('|'.join(f"(?:{p.pattern.removeprefix('(?i)')})"for _,p in CODE_RULES)+'|/message/push',re.I)
def audit_code_boundaries(root=ROOT):
 r,fd,ps=Path(root),[],[]
 for d in('cloud/src','scripts'):
  for p in sorted((r/d).rglob('*')):
   nm=p.relative_to(r).as_posix()
   if p.suffix not in{'.ts','.js','.mjs','.py','.ps1'}or nm=='scripts/security_check.py':continue
   t=p.read_text(_Q)
   if _CA.search(t):fd+=[f'{nm}: {rl} forbidden'for rl,rx in CODE_RULES if rx.search(t)];ps+=[nm]*t.count('/message/push')
 if ps!=[OWNER_PUSH_FILE]:fd.append(f'LINE push must have exactly one sender, the owner alert in {OWNER_PUSH_FILE}; found {ps}')
 if'ai'in tomllib.loads((r/'cloud/wrangler.v342.production.template.toml').read_text(_Q)):fd.append('Worker template: Workers AI binding forbidden')
 return fd
_RO,_HO=_2(r'''(?m)runs-on["']?[ \t]*:[ \t]*(.*?)[ \t]*(?:#.*)?$'''),_2(r'(?:ubuntu|windows|macos)-[a-z0-9.-]+')
def audit_workflows(root=ROOT):
 return[f'{p.relative_to(root).as_posix()}: every runs-on must be a literal GitHub-hosted label'for p in sorted((Path(root)/'.github/workflows').glob('*.y*ml'))for t in(p.read_text(_Q),)for rs in(_RO.findall(t),)if'self-hosted'in t.lower()or'.github/workflows/'in t or not rs or not all(_HO.fullmatch(x)for x in rs)]
def _run(m='all'):
 a=(scan_repository()if m in('all','secrets')else[])+(audit_code_boundaries()if m in('all','code-boundary')else[])+(audit_workflows()if m in('all','workflow')else[])
 if a:print('SECURITY CHECK FAILED\n'+'\n'.join(f'- {x}'for x in a));return 1
 print('SECURITY CHECK PASSED: no likely current-tree credentials or direct user identifiers detected (code boundaries and workflow runners verified)');return 0
def main(argv=None):
 if argv is None:return _run()
 p=argparse.ArgumentParser();p.add_argument('--mode',choices=('all','secrets','code-boundary','workflow'),default='all');return _run(p.parse_args(argv).mode)
if __name__=='__main__':raise SystemExit(main(sys.argv[1:]if len(sys.argv)>1 else None))
