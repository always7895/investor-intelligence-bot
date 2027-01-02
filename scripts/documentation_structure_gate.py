import json,re,subprocess as S,urllib.parse as U;from pathlib import Path as P
C,V0=re.compile,ValueError;ROOT=P(__file__).resolve().parents[1];_PC=json.loads((ROOT/'config/py-catalog-v1.json').read_bytes());BUDGETS=_PC['pd_b'];A,B,D,E,F,G,H,I,J,K,L,M,N,O,Q,R,T,U0,V,W,X,Y,Z,k,d,e=_PC['pd_g'];_b,_e,_j,_h,_f,_i=C(A,2),{*B},C(D),C(E,8),C(F),C(G)
def link_targets(s):
 b,a=[],''
 for c in s.splitlines():
  m=_f.match(c)
  if a:a=a*(not(m and m[1].startswith(a)and not m[2].strip()))
  elif m:a=m[1]
  else:b.append(_i.sub('',c))
 return[m[1].strip('<>')for p in(_j,_h)for m in p.finditer('\n'.join(b))]
def local_target(r,s,t):
 if t[:1]!='#'and t[:2]!='//':
  c=U.urlsplit(t);a=U.unquote(c.path)
  if c.scheme:
   if c.scheme not in H:raise V0
  elif a:
   q=P(r).resolve();b=(q/a.lstrip('/')if a[0]=='/'else P(r,s).parent/a).resolve()
   if'\\'in a or _e&{*b.relative_to(q).parts}:raise V0
   return b
def audit(root=ROOT):
 r,B0=P(root),BUDGETS;q=r.resolve();ns=sorted({*S.check_output([*I[:2],r,*I[3:]],stderr=S.DEVNULL).decode().split('\0')}-{''})
 if not ns:raise V0
 f,t=[n+J for n in B0 if n not in ns],0
 for n in ns:
  p,u=r/n,f.append;n in B0 or u(n+K)
  if p.is_symlink()or q not in p.resolve().parents:u(n+L);continue
  try:w=p.read_bytes();x=w.decode(X)
  except Exception:u(n+M);continue
  l=len(w);t+=l;x.strip()or u(n+N);l>(m:=B0.get(n,l))and u(R.format(n,l,m));n==W and f.extend(T.format(n,y)for y in sorted({*_b.findall(x)}))
  for g in link_targets(x):
   try:z=local_target(r,n,g);z and not z.exists()and u(n+Q+g)
   except V0:u(n+O)
 return f,{U0:len(ns),V:t}
def main():
 try:a,b=audit()
 except Exception:return print(Y)or 1
 print(k.format(b[U0],b[V]),*('- '+x for x in a),Z+(d if a else e),sep='\n');return+bool(a)
if __name__=='__main__':raise SystemExit(main())
