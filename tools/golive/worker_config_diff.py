import argparse,sys,tomllib;from pathlib import Path
def flatten(n,p,o):
 if isinstance(n,dict):
  for k,v in n.items():flatten(v,f"{p}.{k}"if p else str(k),o)
 elif isinstance(n,list)and n and all(isinstance(x,dict)for x in n):
  for i,a in enumerate(n):flatten(a,f"{p}[{next((str(a[k])for k in('binding','name','tag')if k in a),i)}]",o)
 else:o[p]=tuple(map(repr,n))if isinstance(n,list)else n
def load(p):o={};flatten(tomllib.loads(Path(p).read_text("utf-8")),"",o);return o
def main(argv=None):
 p=argparse.ArgumentParser();p.add_argument("--a",required=True);p.add_argument("--b",required=True);d=p.parse_args(argv)
 try:a,b=load(d.a),load(d.b)
 except Exception as e:print("ERROR unreadable config: "+type(e).__name__);return 2
 c=[f"{'removed'if k not in b else'added'if k not in a else'changed'} {k}"for k in sorted(set(a)|set(b))if k not in b or k not in a or type(a[k])is not type(b[k])or a[k]!=b[k]]
 for l in c:print(l)
 return int(bool(c))
if __name__=="__main__":sys.exit(main())
