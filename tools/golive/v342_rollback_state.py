#!/usr/bin/env python3
from __future__ import annotations;import argparse,importlib.util,json,os,sys,tempfile;from datetime import datetime,timezone;from pathlib import Path;LEDGER_SCHEMA,CADENCE_SCHEMA,V344_CAP,V345_CAP,MAX_BYTES,UTC_SLOTS="V342_UTC_DAY_PUT_LEDGER_V1","V342_SEC_CADENCE_V1",240,600,1024,(1,9,17);V344_TRIES_PER_SLOT,V345_TRIES_PER_SLOT,V346_TRIES_PER_SLOT,V351_TRIES_PER_SLOT,V342_TRIES_PER_SLOT,V358_TRIES_PER_SLOT=60,66,93,96,48,102;KNOWN_TRIES_PER_SLOT=(V344_TRIES_PER_SLOT,V345_TRIES_PER_SLOT,V346_TRIES_PER_SLOT,V351_TRIES_PER_SLOT,V358_TRIES_PER_SLOT);J=lambda a:json.dumps(a,sort_keys=True,separators=(",",":"))
def _a(policy,path,raw):
 policy._safe_path(path);path.parent.mkdir(parents=True,exist_ok=True);a=None
 try:
  with tempfile.NamedTemporaryFile(mode="wb",dir=str(path.parent),prefix=path.name+".",suffix=".tmp",delete=False)as s:a=s.name;s.write(raw);s.flush();os.fsync(s.fileno())
  os.replace(a,str(path));a=None
 finally:
  if a is not None:
   try:os.unlink(a)
   except FileNotFoundError:pass
def _pairs(items):
 a={}
 for k,v in items:
  if k in a:raise ValueError("DUPLICATE_KEY")
  a[k]=v
 return a
def downgrade_ledger(policy,path):
 path=Path(path);policy._safe_path(path)
 if not path.exists():return "ABSENT"
 with policy._locked(path.with_name(path.name+".lock")):
  with path.open("rb")as s:b=s.read(MAX_BYTES+1)
  try:
   if len(b)>MAX_BYTES:raise ValueError
   a=json.loads(b.decode("utf-8"),object_pairs_hook=_pairs)
   if not isinstance(a,dict)or set(a)!={"schema","utc_day","used","cap"}or a["schema"]!=LEDGER_SCHEMA or not isinstance(a["utc_day"],str)or type(a["used"])is not int or type(a["cap"])is not int or a["cap"]not in(V344_CAP,V345_CAP)or not 0<=a["used"]<=a["cap"]or datetime.strptime(a["utc_day"],"%Y-%m-%d").strftime("%Y-%m-%d")!=a["utc_day"]:raise ValueError
  except(ValueError,TypeError,UnicodeError):return "INVALID"
  if a["cap"]==V344_CAP:return "ALREADY_LEGACY"
  _a(policy,path.with_name(f"{path.name}.cap-{a['cap']}.{a['utc_day']}.bak"),b);_a(policy,path,J({"schema":LEDGER_SCHEMA,"utc_day":a["utc_day"],"used":min(a["used"],V344_CAP),"cap":V344_CAP}).encode("ascii"));return "DOWNGRADED"
def normalize_cadence(policy,path,now,per_slot=V344_TRIES_PER_SLOT):
 path=Path(path);policy._safe_path(path);c=now.astimezone(timezone.utc).strftime("%Y-%m-%d")
 if not path.exists():return "ABSENT"
 with policy._locked(path.with_name(path.name+".lock")):
  try:
   if path.stat().st_size>2048:raise ValueError
   a=json.loads(path.read_text(encoding="utf-8"))
   if not isinstance(a,dict)or set(a)!={"schema","utc_day","scheduled_slots","recovery_count","reserved_tries"}or a["schema"]!=CADENCE_SCHEMA or not isinstance(a["utc_day"],str)or not isinstance(a["scheduled_slots"],list)or not all(type(i)is int and i in UTC_SLOTS for i in a["scheduled_slots"])or type(a["recovery_count"])is not int or type(a["reserved_tries"])is not int:raise ValueError
  except(OSError,ValueError,TypeError,KeyError,UnicodeError):return "INVALID"
  if a["utc_day"]!=c or not(b:=len(a["scheduled_slots"])+a["recovery_count"])or a["reserved_tries"]not in tuple(b*n for n in KNOWN_TRIES_PER_SLOT if n>per_slot):return "UNCHANGED"
  a["reserved_tries"]=b*per_slot;_a(policy,path,J(a).encode("utf-8"));return "REWRITTEN"
def target_runtime(scripts):
 c,b=Path(scripts)/"v342_put_ledger.py",Path(scripts)/"v342_cadence.py";e=c.is_file()and "LEGACY_CAPS"in c.read_text(encoding="utf-8")
 if not b.is_file():return e,V344_TRIES_PER_SLOT
 sys.path.insert(0,str(Path(scripts).resolve()));f=importlib.util.spec_from_file_location("restored_v342_cadence",b);d=importlib.util.module_from_spec(f);f.loader.exec_module(d);a=d.PUTS_PER_CYCLE
 if type(a)is not int or not V342_TRIES_PER_SLOT<=a<=V358_TRIES_PER_SLOT:raise ValueError("TARGET_CYCLE_UNKNOWN")
 return e,a
def main(argv=None):
 ap=argparse.ArgumentParser();A=ap.add_argument;A("command",choices=["rollback-state"]);A("--runtime-root",type=Path,required=True);A("--scripts-dir",type=Path);A("--target-scripts-dir",type=Path);a=ap.parse_args(argv);c=a.runtime_root.resolve()
 try:
  sys.path.insert(0,str(Path(a.scripts_dir if a.scripts_dir is not None else c/"scripts").resolve()));d=__import__("ranking_write_policy");f,e=target_runtime(a.target_scripts_dir)if a.target_scripts_dir else(False,V344_TRIES_PER_SLOT)
  print(json.dumps({"ledger":"KEPT_CAP600"if f else downgrade_ledger(d,c.parent/"V342State/put-ledger.json"),"cadence":normalize_cadence(d,c/"data/v342-publication/cadence-state.json",datetime.now(timezone.utc),e)},sort_keys=True));return 0
 except(OSError,ValueError,ImportError,AttributeError,AssertionError):print("V342_ROLLBACK_STATE_FAILED",file=sys.stderr);return 1
if __name__=="__main__":sys.exit(main())
