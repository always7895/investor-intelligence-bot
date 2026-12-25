#!/usr/bin/env python3
from __future__ import annotations;import argparse,sys,tomllib;from pathlib import Path
def flatten(node,path,out):
 if isinstance(node,dict):
  for k,v in node.items():flatten(v,f"{path}.{k}"if path else str(k),out)
 elif isinstance(node,list)and node and all(isinstance(x,dict)for x in node):
  for i,a in enumerate(node):flatten(a,f"{path}[{next((str(a[n])for n in('binding','name','tag')if n in a),str(i))}]",out)
 else:out[path]=tuple(map(repr,node))if isinstance(node,list)else node
def load(p):out={};flatten(tomllib.loads(Path(p).read_text(encoding="utf-8")),"",out);return out
def main(argv=None):
 ap=argparse.ArgumentParser();ap.add_argument("--a",required=True);ap.add_argument("--b",required=True);d=ap.parse_args(argv)
 try:a,b=load(d.a),load(d.b)
 except Exception as exc:print("ERROR unreadable config: "+type(exc).__name__);return 2
 c=[f"{'removed'if k not in b else'added'if k not in a else'changed'} {k}"for k in sorted(set(a)|set(b))if k not in b or k not in a or type(a[k])is not type(b[k])or a[k]!=b[k]]
 for l in c:print(l)
 return 1 if c else 0
if __name__=="__main__":sys.exit(main())
