import argparse,re,sys,time;from pathlib import Path;_b=re.compile('(?:freshness-read|sealed-sync)-[0-9a-f]{32}\\.json|sealed-sync-retry-\\d{8}T\\d{6}Z-[0-9a-f]{12}\\.json')
def sweep(runtime_root,now=None):
 e=Path(runtime_root).resolve();b=(e/'data/cache').resolve()
 if e not in b.parents or b.name!='cache'or(e/'data/cache').is_symlink():raise ValueError('CACHE_OUTSIDE_RUNTIME_ROOT')
 if not b.is_dir():return 0,0
 now=now or time.time();c=d=0
 for a in b.iterdir():
  if _b.fullmatch(a.name)and a.is_file()and not a.is_symlink():
   if now-a.stat().st_mtime<=86400:d+=1;continue
   try:a.unlink();c+=1
   except OSError:d+=1
 return c,d
def main():
 c=argparse.ArgumentParser();c.add_argument('--runtime-root',type=Path,required=True)
 try:a,b=sweep(c.parse_args().runtime_root)
 except ValueError as e:print('SWEEP_REFUSED',e,file=sys.stderr);return 2
 print('SWEEP_CACHE_TMP deleted=%d kept=%d'%(a,b));return 0
if __name__=='__main__':sys.exit(main())
