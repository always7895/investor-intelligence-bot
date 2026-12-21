from __future__ import annotations;_a,_b,_c,_d,_e,_f,_g,_h,_i,_j,_k,_l,_m,_n,_o,_p,_q,_r,_s,_t,_u,_v,_w='utf-8','%H:%M:%SZ',"User","lines","ok","out","run_id",'%Y-%m-%dT%H:%M:%SZ',"Install","Machine","Ready",'finished_observed_utc',"mode",'snapshot:current','CLOUDFLARE_API_BASE_URL',"V213Runtime","V342_CLOCK_UTC","data/v342-publication/cadence-state.json","data/v342-publication/outcomes","published","replace","scheduled_slots","utc_day";import argparse,datetime as dt,json,os,re,shutil,stat,sys,time,winreg;from pathlib import Path;HERE=Path(__file__).resolve().parent;sys.path.insert(0,str(HERE));from h_common import*;CLONE,OUT,CHECKS=HERE.parent.parent,[],[]
def check(label,cond,detail=""):CHECKS.append({"label":label,_e:bool(cond),"detail":""if cond else str(detail)[:300]});print(("  ok   "if cond else"  FAIL ")+label+(""if cond else" :: "+str(detail)[:200]),flush=True);return bool(cond)
def scope_env(name,scope):
 try:
  with winreg.OpenKey(winreg.HKEY_LOCAL_MACHINE if scope==_j else winreg.HKEY_CURRENT_USER,r"SYSTEM\CurrentControlSet\Control\Session Manager\Environment"if scope==_j else"Environment")as k:return winreg.QueryValueEx(k,name)[0]
 except OSError:return
utcnow,parse_z,in_window=lambda:dt.datetime.now(dt.timezone.utc),lambda s:dt.datetime.strptime(s,_h).replace(tzinfo=dt.timezone.utc),lambda now,lo,hi:lo[0]*60+lo[1]<=now.hour*60+now.minute<=hi[0]*60+hi[1]
def rm_tree(p):
 def a(fn,path,_exc):
  try:os.chmod(path,stat.S_IWRITE);fn(path)
  except OSError:pass
 shutil.rmtree(p,onerror=a)if p.exists()else None
def main():
 ap=argparse.ArgumentParser();ap.add_argument("--package-zip",type=Path,required=True);ap.add_argument("--sha",required=True);ap.add_argument("--sandbox",type=Path,required=True);ap.add_argument("--slot-utc",required=True);ap.add_argument("--no-wait",action="store_true");ap.add_argument("--result",type=Path,default=None);a=ap.parse_args();h,ak=parse_z(a.slot_utc),utcnow();an=re.sub(r"[^A-Za-z0-9]","",a.sandbox.name)[-12:]or"x";T="IIHarness-L2b-%s"%an;z,pk=[T+"-watchdog",T+"-freerelay"],[T+"-v21m",T+"-v21e"];af=[T]+z+pk;al=a.result or a.sandbox.parent/(a.sandbox.name+"-result.json");b={_m:"no-wait"if a.no_wait else"real-clock","slot_utc":a.slot_utc,"started_utc":ak.strftime(_h),"task":T}
 if a.no_wait:
  if any(in_window(ak,lo,hi)for lo,hi in(((0,25),(1,35)),((8,25),(9,35)),((16,25),(17,35)))):print("L2B REFUSED --no-wait inside a slot window (00:25-01:35, 08:25-09:35, 16:25-17:35 UTC)");return 2
 elif not h-dt.timedelta(minutes=40)<=ak<=h-dt.timedelta(minutes=8):print("L2B REFUSED start only between slot-40min and slot-8min (now %s, slot %s)"%(ak.strftime(_b),a.slot_utc));return 2
 for x in(_c,_j):
  if scope_env(_q,x)is not None or scope_env(_o,x)is not None:print("L2B REFUSED V342_CLOCK_UTC or CLOUDFLARE_API_BASE_URL present in %s scope"%x);return 2
 if os.environ.get('V342_CLOCK_UTC')is not None or os.environ.get('CLOUDFLARE_API_BASE_URL')is not None:print("L2B REFUSED V342_CLOCK_UTC or CLOUDFLARE_API_BASE_URL present in Process scope");return 2
 if production_mutex_state()=="held":print("L2B REFUSED production_operation_mutex_held");return 2
 ac=Sandbox(Path(os.environ.get("TEMP","."))/("l2b-guard-%d"%os.getpid()),CLONE)
 try:ae=other_v342_task_names(ac)
 finally:rm_tree(ac.root)
 if ae:print("L2B REFUSED a production task runs the v342 runner (%d registered); L2b is for the pre-cutover rehearsal only"%len(ae));return 2
 aq,az=production_window_safe((ai:=Sandbox(Path(os.environ.get("TEMP","."))/("l2b-guard2-%d"%os.getpid()),CLONE)),300,at=None if a.no_wait else h);rm_tree(ai.root)
 if not aq:print("L2B REFUSED production_window_guard:%s"%az);return 2
 if a.sandbox.exists()or sha_file(a.package_zip)!=a.sha:print("L2B REFUSED sandbox exists or package sha mismatch");return 2
 sb,at=Sandbox(a.sandbox,CLONE),free_port();kv,ab,t,y=FakeKV(sb,at,HERE/"fixtures/kv-prior",HERE/"fake_kv.py"),sb.root/"main",CLONE/"tools/golive/v342.ps1",sb.root/"worker.private.toml";private_worker_config(HERE/"fixtures/worker.template.toml",y);(sb.root/"kv.env").write_text(kv_env_text(kv.base),encoding=_a);w=[v for v in(scope_env("SEC_CONTACT_EMAIL",_c),scope_env("SEC_CORE_USER_AGENT",_c))if v and len(v)>=6];i=False
 def wr(mode,extra=None,install=False,timeout=3000):
  c=["-Mode",mode,"-InstallRoot",str(ab),"-TaskName",T,"-LogonType","Interactive","-KvBaseUrl",kv.base,"-LegacyTaskNames",",".join(z),"-PackageLegacyTaskNames",",".join(pk)]
  if mode in(_i,"Verify"):c+=["-PackageZip",str(a.package_zip),"-ExpectedSha256",a.sha,"-WorkerConfig",str(y)]
  if mode==_i:c+=["-BackupDir",str(sb.root/"bk"/"b1"),"-KvEnvFile",str(sb.root/"kv.env")]
  r=ps_file(sb,t,c+(extra or[]),None,timeout);OUT.append(r);r[_d]=[l for l in r[_f].splitlines()if l.startswith("V342GOLIVE")];return r
 def g():q=ps_text(sb,"$t=Get-ScheduledTask -TaskName '%s' -ErrorAction SilentlyContinue; if($t){$i=Get-ScheduledTaskInfo -TaskName '%s'; [Console]::Out.Write(([string]$t.State)+'|'+$i.LastTaskResult+'|'+$i.LastRunTime.ToString('o'))}"%(T,T),"ti.ps1");OUT.append(q);p=q[_f].strip().split("|");return p if len(p)==3 else["?","?","?"]
 try:
  print("L2B start %s mode=%s task=%s"%(utcnow().strftime(_b),b[_m],T),flush=True);kv.start();rt=ab/_p;(rt/"data").mkdir(parents=True);(rt/"data"/"state.json").write_text('{"old":true}',encoding=_a);mk="$a=New-ScheduledTaskAction -Execute 'cmd.exe' -Argument '/c exit 0'\n$t=New-ScheduledTaskTrigger -Once -At ([datetime]'2030-01-01T00:00:00')\n$p=New-ScheduledTaskPrincipal -UserId ([Security.Principal.WindowsIdentity]::GetCurrent().Name) -LogonType Interactive\n"+"".join("Register-ScheduledTask -TaskName '%s' -Action $a -Trigger $t -Principal $p -Force | Out-Null\n"%n for n in af)+"Disable-ScheduledTask -TaskName '%s' | Out-Null\n"%pk[1];OUT.append(ps_text(sb,mk,"mk.ps1"));ao=json.loads(kv.get(_n).decode())[_g];r=wr(_i);check("install_pass",r["rc"]==0 and any("INSTALL PASS"in l for l in r[_d]),r[_d][-2:])
  if r["rc"]!=0:raise RuntimeError("install failed")
  s=utcnow();b["install_done_utc"]=s.strftime(_b);v=wr("Verify");check("verify_pass",v["rc"]==0 and any("VERIFY PASS"in l for l in v[_d]),v[_d][-2:]);ag=g();check("task_registered_interactive_and_enabled",ag[0]in(_k,"Running"),ag)
  if a.no_wait:b["note"]="no-wait: installed, verified, cleaning up; the task was not started and no trigger was awaited"
  else:
   check("install_finished_before_slot",False,s.strftime(_b))if s>=h else None;kv.clear();ad,m=h+dt.timedelta(minutes=40),None
   while utcnow()<ad:
    st=g()
    try:j=dt.datetime.fromisoformat(st[2]).astimezone(dt.timezone.utc)
    except ValueError:j=None
    if j and j>=h-dt.timedelta(seconds=30):
     m=st,j
     if st[0]==_k:b[_l]=utcnow().strftime(_b);break
    time.sleep(10)
   check("natural_trigger_fired_and_finished",m is not None and m[0][0]==_k,m)
   if m:
    st,j=m;b.update(last_run_utc=j.strftime(_b),last_result=st[1]);aw=(j-h).total_seconds();check("last_run_within_slot_plus_0_to_5_min",-30<=aw<=300,"lag=%ds"%aw);check("last_task_result_zero",st[1]=="0",st[1])
    if _l in b:b["run_seconds_approx"]=int((parse_z(a.slot_utc[:11]+b[_l])-j).total_seconds())
   u=[e for e in kv.log()if e["method"]=="PUT"and e["sub"]=="values"];check("16_puts_all_200_pointer_last",len(u)==16 and all(e["status"]==200 for e in u)and u[-1]["key"]==_n,len(u));aj=json.loads(kv.get(_n).decode());check("pointer_run_id_new",aj[_g]!=ao,aj[_g]);av,cp=ab/"V342State"/"put-ledger.json",rt/_r;lj=json.loads(av.read_text(encoding="ascii"))if av.exists()else{};cj=json.loads(cp.read_text(encoding=_a))if cp.exists()else{};check("ledger_used_16_for_the_utc_day",lj.get("used")==16 and lj.get(_w)==a.slot_utc[:10],lj);check("cadence_slot_spent",cj.get(_v)==[h.hour]and cj.get(_w)==a.slot_utc[:10],cj);ar=kv.get("snapshot:%s:v213:top20-report:latest"%aj[_g]);ah=json.loads(ar.decode())if ar else{};ax=ah.get("generated_at");ay=(utcnow()-dt.datetime.strptime(ax,_h).replace(tzinfo=dt.timezone.utc)).total_seconds()if ax else 1e9;check("fresh_top20_present",ah.get(_t)is True and len(ah.get("ranks",[]))==20 and ay<3600,(ah.get(_t),len(ah.get("ranks",[])),int(ay)));b.update(puts=len(u),pointer_run=aj[_g],ledger_used=lj.get("used"),cadence=cj.get(_v))
  i=all(c[_e]for c in CHECKS)
 except Exception as e:check("no_exception",False,"%s: %s"%(type(e).__name__,str(e)[:200]))
 finally:
  if not all(c[_e]for c in CHECKS):
   d={}
   try:
    rt=ab/_p;pl=rt/"PROGRESS.log";cp=rt/_r;d["progress_tail"]=pl.read_text(encoding=_a,errors=_u).splitlines()[-6:]if pl.exists()else None;oc=sorted((rt/_s).glob("*.json"),key=lambda q:q.stat().st_mtime)if(rt/_s).exists()else[]
    if oc:o=json.loads(oc[-1].read_text(encoding=_a));d["outcome"]={k:o.get(k)for k in("status","phase","error_category","pointer_state","retention_reason")}
    d["cadence"]=json.loads(cp.read_text(encoding=_a))if cp.exists()else None;q=ps_text(sb,"$x=Export-ScheduledTask -TaskName '%s'; if($x -match '<MultipleInstancesPolicy>([A-Za-z]+)<'){$Matches[1]}; Get-ScheduledTask | Where-Object { $_.TaskName -like 'IIHarness-L2b-*' -and [string]$_.State -eq 'Running' } | ForEach-Object { 'RUNNING ' + $_.TaskName }"%T,"diag.ps1");d.update(task_xml_multiple_instances_and_running=q[_f].split()[:6],task_info=g(),kv_requests=len(kv.log()))
   except Exception as e:d["diag_error"]=type(e).__name__
   b["diagnostics"]=d
  for au in("Contain","Uninstall"):
   try:wr(au,timeout=600)
   except Exception:pass
  ps_text(sb,"\n".join("Unregister-ScheduledTask -TaskName '%s' -Confirm:$false -ErrorAction SilentlyContinue"%n for n in af if n.startswith("IIHarness-L2b-")),"rm.ps1")
  try:kv.stop()
  except Exception:pass
  am=ps_text(sb,"Get-ScheduledTask | Where-Object { $_.TaskName -like 'IIHarness-L2b*' } | ForEach-Object { $_.TaskName }","left.ps1")[_f].split();aa=sum(1 for o in OUT if any(c in(o.get(_f)or"")+(o.get("err")or"")for c in w))
  for dp,_,fn in os.walk(sb.root):
   for f in fn:
    if f.lower().endswith((".log",".out",".err",".txt",".json")):
     try:
      p=Path(dp)/f
      if p.stat().st_size<5_000_000 and any(c in p.read_text(encoding=_a,errors=_u)for c in w):aa+=1
     except OSError:pass
  rm_tree(sb.root);check("no_IIHarness_L2b_task_left",not am,am);check("no_user_clock_or_kv_override_env_left",scope_env(_q,_c)is None and scope_env(_o,_c)is None);check("sec_contact_never_in_any_output_or_log",aa==0,aa);check("sandbox_removed",not sb.root.exists());i=all(c[_e]for c in CHECKS);b.update(verdict="PASS"if i else"FAIL",checks=len(CHECKS),checks_pass=sum(1 for c in CHECKS if c[_e]),finished_utc=utcnow().strftime(_h),detail=CHECKS);al.write_text(json.dumps(b,indent=1),encoding=_a);print("L2B %s mode=%s checks=%d/%d last_run=%s result=%s puts=%s ledger=%s"%(b["verdict"],b[_m],b["checks_pass"],b["checks"],b.get("last_run_utc","-"),b.get("last_result","-"),b.get("puts","-"),b.get("ledger_used","-")),flush=True)
 return 0 if i else 1
if __name__=="__main__":sys.exit(main())
