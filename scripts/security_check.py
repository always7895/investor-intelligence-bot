#!/usr/bin/env python3
from __future__ import annotations;import argparse,os,re,struct,subprocess,sys,tomllib;from pathlib import Path;ROOT=Path(__file__).resolve().parents[1];_2=re.compile;_F=2*1024*1024;_T=set('.git .venv venv _work _diag'.split());_T_UNTRACKED=_T|{'data','reports','node_modules'};_S='(?:to'+'ken|se'+'cret|pass'+'word|api[_-]?key|client[_-]?secret|access[_-]?token|channel[_-]?secret|channel[_-]?access[_-]?token|app[_-]?password)';_g='(?:\\\\{1,}|/)';_i=_2(f"""(?i)C:{_g}Users{_g}(?!Public(?:{_g}|$)|Default(?: User)?(?:{_g}|$)|All Users(?:{_g}|$)|\\*(?:{_g}|$)|<[^>]+>{_g}|%USERNAME%{_g})[^\\\\/\\s\\"']+{_g}""");PATTERNS=[('private key',_2('-----BEGIN '+'(?:RSA |EC |OPENSSH )?PRIVATE KEY-----'),False),('GitHub token',_2('\\bg(?:h[pousr]|ithub_pat)_[A-Za-z0-9_]{30,}\\b'),False),('AWS access key',_2('\\bAKIA[0-9A-Z]{16}\\b'),False),('bearer credential',_2('Bearer\\s+[A-Za-z0-9+/_.=-]{32,}',re.IGNORECASE),False),('assigned sensitive value',_2(f"""(?i)(?<![A-Za-z0-9]){_S}\\b[ \\t]*[\\"']?[ \\t]*(?:(?<![=!<>])=(?!=)[ \\t]*[\\"']?([^\\"'\\r\\n]{{12,}})[\\"']?|:[ \\t]*[\\"']([^\\"'\\r\\n]{{12,}})[\\"'])"""),True),('raw LINE user identifier',_2('\\bU[0-9a-fA-F]{32}\\b'),False),('user-specific Windows profile path',_i,False),('cloud API key',_2('\\b(?:sk-ant-|AIza|xox[abeprs]-)[A-Za-z0-9_-]{30,}'),False)];WORKERS_DEV_ACCOUNT_PATTERN=_2('(?i)\\b[a-z0-9-]+\\.(?!(?:synthetic|example|test|invalid|placeholder)\\.workers\\.dev\\b)[a-z0-9-]+\\.workers\\.dev\\b');CURRENT_TREE_PATTERNS=[('workers.dev account subdomain',WORKERS_DEV_ACCOUNT_PATTERN,False)];_w=[_2(p,f)for p,f in(('^(?:YOUR_|REPLACE_|EXAMPLE_|TEST_|SYNTHETIC_|FAKE_|DUMMY_|CHANGEME|RENDER_CHECK)',re.I),('^\\$\\{[A-Z][A-Z0-9_]+\\}$',0),('^(?:os\\.)?getenv\\($',re.I),('^os\\.environ\\.get\\($',re.I),('^required_secret\\($',re.I),('^[A-Za-z_][A-Za-z0-9_]*\\.get\\($',0),('^env\\.',re.I),('^\\[string\\]\\(Get-PropertyValue\\b',re.I),('^String\\(body\\.token\\b',0),('^crypto\\.randomUUID\\(\\)',0),('^Random-Secret\\b',re.I),('^str\\(os\\.getenv\\(',re.I),('^<redacted>',re.I),('^(?:[A-Z_]*=?%s\\\\n)+$',0))];_b={Path(p)for p in('config/delivery.json','config/portfolio.local.json','config/users.local.json','config/tenants.local.json','config/line_user_id.txt','line_user_id.txt')};_a3=_2('(?i)-----BEGIN|\\bg(?:h[pousr]|ithub_pat)_|sk-ant-|AIza|xox|\\bAKIA|Bearer\\s|\\bU[0-9a-f]{32}\\b|C:(?:\\\\+|/)Users(?:\\\\+|/)|\\.workers\\.dev\\b|token|secret|password|api[_-]?key');_c3=_2(b'g(?:h[pousr]|ithub_pat)_[A-Za-z0-9_]{30,}');_c1=_2(b'U[0-9a-fA-F]{32}');_a1=tuple(id(x)for x in(*PATTERNS,*CURRENT_TREE_PATTERNS));_y=[None,[]];_n={}
_Q,_d,_t,_u='utf-8','all','index','code-boundary'
def _O(c):
 try:
  d=c/'.git'
  if d.is_file():
   k=d.read_text(_Q).strip()
   if not k.startswith('gitdir:'):return
   d=(c/k[7:].strip()).resolve()
   if not(d/_t).is_file()and(d/'commondir').is_file():
    o=(d/(d/'commondir').read_text(_Q).strip()).resolve()
    if(d/_t).is_file()is False and(o/_t).is_file():d=o
  h=d/_t;q=h.stat();i=str(c),q.st_mtime_ns,q.st_size
  if _y[0]==i:return list(_y[1])
  a=h.read_bytes()
  if len(a)<12:return
  n,l,m=struct.unpack('>4sII',a[:12])
  if n!=b'DIRC'or l not in(2,3):return
  b=12;f=[]
  for _ in range(m):
   p=b;j=struct.unpack_from('>I',a,b+24)[0];e=struct.unpack_from('>H',a,b+60)[0];b+=62+(2 if l==3 and e&16384 else 0);g=a.index(b'\x00',b)
   if j&61440!=57344:f.append(c/a[b:g].decode())
   b=p+(g-p+8&~7)
  _y[0],_y[1]=i,f;return list(f)
 except(OSError,ValueError,UnicodeDecodeError,struct.error):return
def _a2():
 a=_O(ROOT)
 if a is not None:return a
 try:return[ROOT/e.decode()for e in subprocess.check_output(['git','-C',str(ROOT),'ls-files','-z'],stderr=subprocess.DEVNULL).split(b'\x00')if e]
 except(OSError,subprocess.CalledProcessError,UnicodeDecodeError):return[p for p in ROOT.rglob('*')if p.is_file()and not _T_UNTRACKED&set(p.relative_to(ROOT).parts)]
def _h(a):
 if a.lastindex is None:return False
 b=[v for v in a.groups()if v is not None]
 if not b:return False
 c=b[-1].strip();return not c or any(p.match(c)for p in _w)
def scan_text(relative,text):
 if _a3.search(text)is None:return[]
 return[f"{relative}:{text.count('\n',0,m.start())+1}: possible {a}"for a,b,c in(*PATTERNS,*CURRENT_TREE_PATTERNS)for m in b.finditer(text)if not(c and _h(m))]
def _b3(a):
 m=(1 if b'-----BEGIN 'in a else 0)|(2 if _c3.search(a)else 0)|(4 if b'AKIA'in a else 0)|(32 if b'U'in a and _c1.search(a)else 0);b=a.lower();m|=(8 if b'bearer'in b else 0)|(64 if b'users'in b and b'c:'in b else 0)|(256 if b'.workers.dev'in b else 0)|(128 if b'sk-ant-'in a or b'AIza'in a or b'xox'in a else 0)
 if(b'='in a or b':'in a)and(b'token'in b or b'secret'in b or b'password'in b or b'api'in b and b'key'in b):m|=16
 return m
def scan_repository(files=None):
 b=[];d=*PATTERNS,*CURRENT_TREE_PATTERNS;a=tuple(id(x)for x in d);c=a==_a1
 for f in files if files is not None else _a2():
  try:h=f.relative_to(ROOT)
  except ValueError:continue
  if h in _b:b.append(f'{h}: forbidden tenant/private file is tracked');continue
  if h.suffix.lower()in{'.pyc','.pyo'}or'__pycache__'in h.parts:b.append(f'{h}: forbidden bytecode artifact is tracked');continue
  if any(n in _T for n in h.parts):continue
  l=str(f)
  try:
   j=os.stat(l)
   if j.st_size>_F:continue
   e=_n.get(l)
   if e is not None and e[0]==j.st_mtime_ns and e[1]==j.st_size and e[2]==a:
    if e[3]:b.extend(e[3])
    continue
   g=f.read_bytes()
   if len(g)>_F or b'\x00'in g[:4096]:_n[l]=j.st_mtime_ns,j.st_size,a,();continue
   if c and(g.isascii()or not any(u in g for u in(b'\xc4\xb0',b'\xc4\xb1',b'\xc5\xbf',b'\xe2\x84\xaa'))):
    k=_b3(g)
    if not k:_n[l]=j.st_mtime_ns,j.st_size,a,();continue
    o=g.decode();i=tuple(f"{h}:{o.count('\n',0,m.start())+1}: possible {q}"for p,(q,r,s)in enumerate(d)if k&1<<p for m in r.finditer(o)if not(s and _h(m)))
   else:i=tuple(scan_text(h,g.decode()))
   _n[l]=j.st_mtime_ns,j.st_size,a,i
   if i:b.extend(i)
  except(OSError,UnicodeDecodeError):pass
 return b
def _j(b=_d):
 a=[]
 if b in(_d,'secrets'):a.extend(scan_repository())
 if b in(_d,_u):a.extend(audit_code_boundaries())
 if b in(_d,'workflow'):a.extend(audit_workflows())
 if a:
  print('SECURITY CHECK FAILED')
  for f in a:print(f'- {f}')
  print('Remove current-tree private data, fix boundary/workflow violations, and retry.');return 1
 print('SECURITY CHECK PASSED: no likely current-tree credentials or direct user identifiers detected (code boundaries and workflow runners verified)');return 0
def main(argv=None):
 if argv is None:return _j(_d)
 a=argparse.ArgumentParser(description='Fails when a tracked file holds a credential, a LINE id, an account host or a user profile path, when code reaches a broker, a paid or AI host or a bulk LINE send, or when a workflow could run on a self-hosted runner.');a.add_argument('--mode',choices=(_d,'secrets',_u,'workflow'),default=_d);return _j(a.parse_args(argv).mode)
# Rules that the code itself can prove; the regexes only match a real import, route, host or binding
CODE_RULES = (
    ('broker or private-position access', _2(r'(?i)\b(?:ib_insync|ib_async|ibapi|interactivebrokers|clientportal)\b|/iserver/|\bIBKR_(?:CP|READONLY)|private[-_]sync')),
    ('paid or cloud-inference provider', _2(r'(?i)\benv\.AI\b|https?://(?:[\w-]+\.)*(?:openai\.com|anthropic\.com|generativelanguage\.googleapis\.com|openrouter\.ai|groq\.com|mistral\.ai|cohere\.com|together\.xyz|deepseek\.com|polygon\.io|massive\.com|finnhub\.io|twelvedata\.com|financialmodelingprep\.com|eodhd\.com|tiingo\.com|intrinio\.com|tradier\.com|marketdata\.app|orats\.io|alpaca\.markets)\b')),
    ('LINE bulk send', _2(r'/message/(?:multicast|broadcast|narrowcast)\b')),
)
OWNER_PUSH_FILE = 'cloud/src/v213/v342-line.ts'
_CODE_ANY = _2('|'.join(f"(?:{p.pattern.removeprefix('(?i)')})" for _, p in CODE_RULES) + '|/message/push', re.I)
_BCACHE = {}
def audit_code_boundaries(root=ROOT):
    root = Path(root)
    findings, pushes = [], []
    for folder in ('cloud/src', 'scripts'):
        for path in sorted((root / folder).rglob('*')):
            name = path.relative_to(root).as_posix()
            if path.suffix not in {'.ts', '.js', '.mjs', '.py', '.ps1'} or name == 'scripts/security_check.py':
                continue
            key = str(path)
            try:
                st = os.stat(key)
                sig = (st.st_mtime_ns, st.st_size)
            except OSError:
                sig = None
            hit = _BCACHE.get(key) if sig is not None else None
            if hit is not None and hit[0] == sig:
                f_hits, n_push = hit[1], hit[2]
            else:
                text = path.read_text(_Q)
                if _CODE_ANY.search(text) is None:
                    f_hits, n_push = (), 0
                else:
                    f_hits = tuple(f'{name}: {rule} forbidden' for rule, pattern in CODE_RULES if pattern.search(text))
                    n_push = text.count('/message/push')
                if sig is not None:
                    if len(_BCACHE) >= 2048:
                        _BCACHE.clear()
                    _BCACHE[key] = (sig, f_hits, n_push)
            if f_hits:
                findings.extend(f_hits)
            if n_push:
                pushes.extend([name] * n_push)
    if pushes != [OWNER_PUSH_FILE]:
        findings.append(f'LINE push must have exactly one sender, the owner alert in {OWNER_PUSH_FILE}; found {pushes}')
    if 'ai' in tomllib.loads((root / 'cloud/wrangler.v342.production.template.toml').read_text(_Q)):
        findings.append('Worker template: Workers AI binding forbidden')
    return findings
_RUNS_ON = _2(r'''(?m)runs-on["']?[ \t]*:[ \t]*(.*?)[ \t]*(?:#.*)?$''')
_HOSTED = _2(r'(?:ubuntu|windows|macos)-[a-z0-9.-]+')
def audit_workflows(root=ROOT):
    """A workflow may exist only if every job names a GitHub-hosted runner: a public repository must never reach this PC, not even through a reusable workflow."""
    findings = []
    for path in sorted((Path(root) / '.github/workflows').glob('*.y*ml')):
        text = path.read_text(_Q)
        runners = _RUNS_ON.findall(text)
        if 'self-hosted' in text.lower() or '.github/workflows/' in text or not runners or not all(_HOSTED.fullmatch(r) for r in runners):
            findings.append(f'{path.relative_to(root).as_posix()}: every runs-on must be a literal GitHub-hosted label')
    return findings
if __name__=='__main__':
 raise SystemExit(main(sys.argv[1:]if len(sys.argv)>1 else None))
