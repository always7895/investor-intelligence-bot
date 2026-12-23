aa,_c,_i,_j,_k,_l,_n,_u,_v,_x,_y,_z,_A,_B,_E,_G,_I,_J,_K,_L,_M,_N,_O,_P,_R,_C,_D,_F,_H,_Q,_a,_b,_d,_e,_f,_g,_h,_m,_o,_p,_q,_r,_s,_t,_w='tools/golive/v342.ps1','cloud','CLOUDFLARE_API_TOKEN','V21_SCHEDULED_PUSH_ENABLED','V213_LINE_ACCESS_MODE','triggers','absent','acct','data/cache/sec_companyfacts/ciks/0000000001.json','aaaaaaaaaaaaaaaaaaaaaaaaaaaadummy1','bbbbbbbbbbbbbbbbbbbbbbbbbbbbdummy2','hourly_task_start_window','old_writer_hourly_window','MAX_WEBHOOK_AGE_SECONDS','dummy-live-worker-qq91','V213_BROADCAST_MODE','snapshot:current','REFRESH_FAILED','V213Runtime','migrations','scheduled','argv.txt','skipped','scripts','r3.toml','c99_fake_guarded','compatibility_date','different','durable_objects','tools/golive/kv_snapshot.py','utf-8','free','vars','-B','V352_UX','dummy','SKIPPED','summary','wrangler.v342.production.toml','96142af40b5d4213862d5483fe3a66da','Cache/sec_pit/1.json','FREE_RELAY_MAX_TTL_SECONDS','GENERAL_QA_ENABLED','LOCAL_LLM_BASE_URL','RENDER_VARS_DROPPED (\\S+)';import inspect,sys,unittest;from pathlib import Path;sys.path.insert(0,str(Path(__file__).resolve().parent));import run_l1 as m
def within(cm,fn):
 with cm as v:return fn(v)if fn.__code__.co_argcount else fn()
import json,os,subprocess,sys,tempfile,time,unittest,urllib.request;HERE=Path(__file__).resolve().parent;sys.path.insert(0,str(HERE));from h_common import free_port;TOOL=HERE.parent.parent/_Q;import importlib.util;REPO=Path(__file__).resolve().parents[2];spec=importlib.util.spec_from_file_location("kv_snapshot",REPO/_Q);kv=importlib.util.module_from_spec(spec);spec.loader.exec_module(kv);import datetime as dt;import re,tomllib;TOOL_render_worker_config,ENTRY,TEMPLATE,LIVE=REPO/"tools/golive/render_worker_config.py",REPO/"cloud/src/v213/v342-production-worker.ts",REPO/"tests/golive/fixtures/worker.template.toml",REPO/"tests/golive/fixtures/live-dummy.toml";SECRETS=[_E,_x,_y,"DUMMYCARRY","DUMMYLIVEONLY","96142af4"];run=lambda template=TEMPLATE,live=LIVE,out=None,entry=ENTRY:(lambda p:(p.returncode,p.stdout,p.stderr))(subprocess.run([sys.executable,"-I",_e,str(TOOL_render_worker_config),"--template",str(template),"--live",str(live),"--out",str(out),"--entry",str(entry)],capture_output=True,text=True,stdin=subprocess.DEVNULL));VERIFY_CODE="import sys;sys.dont_write_bytecode=True;from pathlib import Path;sys.path.insert(0,sys.argv[1]);import v342_cycle as c;c.verify_worker_binding(Path(sys.argv[2]))";from unittest import mock;import h_common as h;hourly=lambda m:m>=50 or m<=5;oracle_old=lambda m,hold_s:hourly(m)or 12-(hold_s/60+3)<=m<=27;oracle_v342=lambda m,hold_s:hourly(m%60)or any(s-30-hold_s/60<=m<=s+30 for s in(60,540,1020))
def setUpModule():
 global _td,_tdir;_tdir=tempfile.tempdir;_td=tempfile.TemporaryDirectory(prefix="sk-",ignore_cleanup_errors=True);tempfile.tempdir=_td.name
def tearDownModule():tempfile.tempdir=_tdir;_td.cleanup()
class T(unittest.TestCase):
 def test_0(s):a=next(inspect.getsource(f)for f in m.CASES if"Contain"in inspect.getsource(f)and"ExpectContained"in inspect.getsource(f));s.assertIn("-collect' -ErrorAction SilentlyContinue){ Enable-ScheduledTask",a)
class T_kv_livecheck(unittest.TestCase):
 def setUp(s):
  s.d,s.port=Path(tempfile.mkdtemp(prefix="klc-")),free_port();s.srv=subprocess.Popen([sys.executable,"-I",_e,str(HERE/"fake_kv.py"),"--seed",str(HERE/"fixtures/kv-prior"),"--port",str(s.port),"--token",_g,"--portfile",str(s.d/"p")],stdin=subprocess.DEVNULL,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
  for _ in range(100):
   if(s.d/"p").exists():break
   time.sleep(.1)
  s.base="http://127.0.0.1:%d/client/v4"%s.port
 def tearDown(s):s.srv.kill()
 run_tool=lambda s,*extra:subprocess.run([sys.executable,"-I",_e,str(TOOL),"livecheck","--base-url",s.base,"--account-id",_u,*extra],capture_output=True,text=True,env={**os.environ,_i:_g},stdin=subprocess.DEVNULL);ctl=lambda s,name,body=None:json.loads(urllib.request.urlopen(urllib.request.Request("http://127.0.0.1:%d/__ctl/%s"%(s.port,name),data=json.dumps(body or{}).encode(),method="POST"),timeout=10).read().decode())
 def test_0(s):r=s.run_tool();s.assertEqual(r.returncode,0,r.stderr);a=json.loads(r.stdout);s.assertEqual((a["pointer"],a["all_readable"],a["writes"]),("present",True,0));s.assertEqual(a["run_keys"],15);s.assertFalse([e for e in s.ctl("log")if e["method"]!="GET"]);s.assertNotIn("snapshot:",r.stdout.replace(_I,""))
 def test_1(s):s.ctl("put",{"key":_I,"b64":"e30="});r=s.run_tool();s.assertEqual(r.returncode,1);s.assertIn("KV_SNAPSHOT_POINTER_INVALID",r.stderr)
 def test_2(self):
  sys.path.insert(0,str(TOOL.parent));import kv_snapshot as k
  class Sneaky(k.Client):
   def get(self,key):self._req("PUT",self.root+"/values/zz",b"x");return super().get(key)
  os.environ[_i]=_g
  with(cm:=self.assertRaises(k.SnapshotError)):k.livecheck(Sneaky(self.base,_u,k.DEFAULT_NS))
  self.assertIn("KV_SNAPSHOT_LIVECHECK_SENT_NON_GET",str(cm.exception));self.assertEqual(k.livecheck(k.Client(self.base,_u,k.DEFAULT_NS))["writes"],0)
class T_kv_snapshot_refresh(unittest.TestCase):
 def stub(s,body):d=Path(tempfile.mkdtemp(prefix="kvr-"));a=d/"node_modules"/"wrangler"/"bin";a.mkdir(parents=True);(a/"wrangler.js").write_text(body,encoding=_a);return d
 def test_0(s):a=Path(tempfile.mkdtemp(prefix="kvm-"))/_N;d=s.stub("require('fs').writeFileSync(%r, process.argv.slice(2).join(' ')); console.log('SECRET-OUTPUT'); console.error('SECRET-ERR');"%str(a).replace("\\","/"));os.environ.pop(_i,None);s.assertEqual(kv.refresh_token(d,kv.DEFAULT_BASE),"REFRESH_RAN");s.assertEqual(a.read_text(),"whoami")
 def test_1(s):a=Path(tempfile.mkdtemp(prefix="kvm-"))/_N;s.assertEqual(kv.refresh_token(s.stub("require('fs').writeFileSync(%r, 'ran');"%str(a).replace("\\","/")),"http://127.0.0.1:1/client/v4"),_h);s.assertFalse(a.exists())
 def test_2(s):
  d=s.stub("process.exit(0)");os.environ[_i]=_g
  try:s.assertEqual(kv.refresh_token(d,kv.DEFAULT_BASE),_h)
  finally:os.environ.pop(_i,None)
 def test_3(s):d=s.stub("console.error('SECRET-ERR'); process.exit(3)");os.environ.pop(_i,None);s.assertEqual(kv.refresh_token(d,kv.DEFAULT_BASE),_J);s.assertEqual(kv.refresh_token(None,kv.DEFAULT_BASE),_h);s.assertEqual(kv.refresh_token(Path(tempfile.mkdtemp())/"nope",kv.DEFAULT_BASE),_J)
class T_l1_collector_guard(unittest.TestCase):
 def test_0(s):at=lambda minute:dt.datetime(2026,11,30,5,minute,tzinfo=dt.timezone.utc);s.assertEqual([k for k in range(60)if m.start_time_refusal(at(k),False)is None],[20,21,22,23,24,25]);s.assertIsNone(m.start_time_refusal(at(40),True))
 def test_1(s):
  with tempfile.TemporaryDirectory()as d:r=Path(d);(r/"data/cache/prices").mkdir(parents=True);(r/"data/cache/prices/latest.json").write_text("{}");s.assertEqual(m.collector_fetch_files(r),[]);(r/"data/cache/sec_companyfacts/ciks").mkdir(parents=True);(r/_v).write_text("{}");(r/"Cache/sec_pit").mkdir(parents=True);(r/_q).write_text("{}");s.assertEqual(m.collector_fetch_files(r),[_q,_v])
 def test_2(s):
  sys.path.insert(0,str(REPO/_P));import v342_cadence as cad
  with tempfile.TemporaryDirectory()as d:
   b=Path(d);p=b/"V213Runtime/data/v342-publication/cadence-state.json";p.parent.mkdir(parents=True)
   for hr in range(24):
    for mi in 15,49:
     now=dt.datetime(2026,12,20,hr,mi,tzinfo=dt.timezone.utc);s.assertEqual(m.spend_passed_slots(b,now),[x for x in(1,9,17)if x<=max(hr,1)])
     for age in None,.5,9.,13.,float("inf"):s.assertEqual(cad.evaluate(cad.read_state(p,now),now,_M,snapshot_age_hours=age)[0],"OUTSIDE_PUBLICATION_WINDOW",(hr,mi,age))
   p.unlink();now=dt.datetime(2026,12,20,10,30,tzinfo=dt.timezone.utc);s.assertEqual(cad.evaluate(cad.read_state(p,now),now,_M)[0],"ADMITTED_CATCHUP")
class T_render_worker_config(unittest.TestCase):
 def setUp(s):s.d=Path(tempfile.mkdtemp(prefix="rwc-"));s.out=s.d/"out"/"rendered.toml"
 def live_variant(s,mutate):p=s.d/"live-variant.toml";p.write_text(mutate(LIVE.read_text(encoding=_a)),encoding=_a);return p
 def assertNoValues(u,*streams):[[u.assertNotIn(v,s)for v in SECRETS]for s in streams]
 verify_binding=lambda s,root:subprocess.run([sys.executable,_e,"-c",VERIFY_CODE,str(REPO/_P),str(root)],capture_output=True,text=True,stdin=subprocess.DEVNULL)
 def test_0(s):rc,so,se=run(out=s.out);s.assertEqual(rc,0,se);c,t=tomllib.loads(s.out.read_text(encoding=_a)),tomllib.loads(TEMPLATE.read_text(encoding=_a));s.assertEqual(c["name"],_E);a={x["binding"]:x["id"]for x in c["kv_namespaces"]};s.assertEqual(a["TENANT_PRIVATE_CACHE"],_x);s.assertEqual(a["EPHEMERAL_SECURITY_CACHE"],_y);s.assertEqual(a["PUBLIC_CACHE"],_p);s.assertEqual(c["main"],t["main"]);s.assertEqual(c[_D],t[_D]);s.assertEqual(c[_l],t[_l]);s.assertEqual(c[_H],t[_H]);s.assertEqual(c[_L],t[_L]);v=c[_d];s.assertEqual(v[_k],"all_friends");s.assertEqual(v[_j],"true");s.assertEqual(v[_s],t[_d][_s]);s.assertEqual(v["V342_SEC_ONLY_MODE"],"true");[s.assertIn(k,v)for k in("V21_OWNER_PAIRING_ENABLED",_B,"MAX_REQUESTS_PER_MINUTE","V213_FRIEND_QA_GLOBAL_INFLIGHT","V213_FRIEND_QA_QUEUE_MAX","V213_FRIEND_QA_ACQUIRE_WAIT_MS","V213_FRIEND_JOB_WRITES_PER_DAY","PUBLIC_DATA_MAX_AGE_SECONDS","OPTION_DATA_MAX_AGE_SECONDS")];s.assertEqual(v[_B],"777");[(s.assertNotIn(k,v),s.assertIn(k,so))for k in(_t,_r,_G)];s.assertEqual(sorted(re.search(_w,so).group(1).split(",")),[_r,_t,_G]);s.assertTrue(re.search(r"RENDER_OK sha256=[0-9a-f]{64}",so));s.assertNoValues(so,se)
 def test_1(u):b=u.live_variant(lambda s:s.replace("[vars]\n",'[vars]\nV352_UX = "1"\n',1));u.assertIn('V352_UX = "1"',b.read_text(encoding=_a));rc,so,se=run(live=b,out=u.out);u.assertEqual(rc,0,se);u.assertEqual(tomllib.loads(u.out.read_text(encoding=_a))[_d][_f],"1");u.assertIn(_f,re.search(r"RENDER_VARS_KEPT (\S+)",so).group(1).split(","));u.assertNotIn(_f,re.search(_w,so).group(1).split(","));a=u.d/"o2.toml";rc,so,se=run(out=a);u.assertEqual(rc,0,se);u.assertNotIn(_f,tomllib.loads(a.read_text(encoding=_a))[_d])
 def test_2(u):rc,so,se=run(live=u.live_variant(lambda s:s.replace('V213_LINE_ACCESS_MODE = "all_friends"\n',"").replace('V21_SCHEDULED_PUSH_ENABLED = "true"\n',"")),out=u.out);u.assertEqual(rc,0,se);v=tomllib.loads(u.out.read_text(encoding=_a))[_d];u.assertNotIn(_k,v);u.assertNotIn(_j,v)
 def test_3(u):rc,so,se=run(live=u.live_variant(lambda s:s.replace('"all_friends"','"owner_only"').replace('V21_SCHEDULED_PUSH_ENABLED = "true"','V21_SCHEDULED_PUSH_ENABLED = "false"')),out=u.out);u.assertEqual(rc,0,se);v=tomllib.loads(u.out.read_text(encoding=_a))[_d];u.assertEqual((v[_k],v[_j]),("owner_only","false"))
 def refuse(s,live=None,template=TEMPLATE,entry=ENTRY,code=""):rc,so,se=run(template=template,live=live or LIVE,out=s.out,entry=entry);s.assertEqual(rc,1);s.assertIn("RENDER_REFUSED "+code,se);s.assertFalse(s.out.exists());s.assertNoValues(so,se)
 def test_4(u):u.refuse(u.live_variant(lambda s:s+'\n[[kv_namespaces]]\nbinding = "PUBLIC_CACHE"\nid = "cccccccccccccccccccccccccccdummy3"\n'),code="RENDER_LIVE_KV_BINDING_NOT_EXACTLY_ONCE:PUBLIC_CACHE");u.refuse(u.live_variant(lambda s:s.replace('binding = "EPHEMERAL_SECURITY_CACHE"','binding = "SOMETHING_ELSE"')),code="RENDER_LIVE_KV_BINDING_NOT_EXACTLY_ONCE:EPHEMERAL_SECURITY_CACHE");u.refuse(u.live_variant(lambda s:s+'\n[[migrations]]\ntag = "v999-unknown"\nnew_sqlite_classes = ["X"]\n'),code="RENDER_LIVE_LAST_MIGRATION_NOT_IN_TEMPLATE");u.refuse(u.live_variant(lambda s:s.replace('class_name = "V213FreeRelayRoute"','class_name = "V213GoneClass"')),code="RENDER_LIVE_DO_CLASS_NOT_EXPORTED:");a=u.d/"template-nogate.toml";a.write_text(TEMPLATE.read_text(encoding=_a).replace('name = "V213_FRIEND_QA_GATE"','name = "V213_OTHER_GATE"'),encoding=_a);u.refuse(template=a,code="RENDER_ALL_FRIENDS_WITHOUT_FRIEND_GATE");u.refuse(u.live_variant(lambda s:s.replace('name = "dummy-live-worker-qq91"\n',"",1)),code="RENDER_LIVE_NAME_MISSING")
 def test_5(s):rc,_,se=run(out=s.out);s.assertEqual(rc,0,se);i,_,d=run(out=s.out);s.assertEqual(i,0,d);s.out.write_text(_F,encoding=_a);g,_,c=run(out=s.out);s.assertEqual(g,1);s.assertIn("RENDER_OUT_EXISTS_DIFFERENT",c);s.assertEqual(s.out.read_text(encoding=_a),_F);a=s.d/"InvestorIntelligence";(a/_K).mkdir(parents=True);f,_,b=run(out=a/"worker.toml");s.assertEqual(f,1);s.assertIn("RENDER_OUT_INSIDE_INSTALL_ROOT",b);e,_,_=run(out=a/_K/_c/"x.toml");s.assertEqual(e,1);s.assertEqual([p.name for p in(s.d/"out").glob("*.tmp")],[])
 def test_6(s):rc,_,se=run(out=s.out);s.assertEqual(rc,0,se);a=s.d/"root";(a/_c).mkdir(parents=True);(a/_c/_o).write_bytes(s.out.read_bytes());p=s.verify_binding(a);s.assertEqual(p.returncode,0,p.stderr[-300:]);(a/_c/_o).write_text(s.out.read_text(encoding=_a).replace(_p,"0"*32),encoding=_a);s.assertNotEqual(s.verify_binding(a).returncode,0)
 def test_7(s):a=s.d/"three.toml";a.write_text(TEMPLATE.read_text(encoding=_a).replace(', "40 * * * *"',""),encoding=_a);e,_,d=run(template=a,out=s.d/_R);s.assertEqual(e,1);s.assertIn("RENDER_TEMPLATE_CRONS_NOT_THE_FOUR",d);s.assertFalse((s.d/_R).exists());c=s.d/"real.toml";rc,_,se=run(template=REPO/"cloud/wrangler.v342.production.template.toml",out=c);s.assertEqual(rc,0,se);s.assertEqual(len(tomllib.loads(c.read_text(encoding=_a))[_l]["crons"]),4);b=s.d/"root-real";(b/_c).mkdir(parents=True);(b/_c/_o).write_bytes(c.read_bytes());p=s.verify_binding(b);s.assertEqual(p.returncode,0,"real"+p.stderr[-300:])
 def test_8(u):
  for a in LIVE,u.live_variant(lambda s:s+"\n[[migrations]]\ntag = 'zzz'\n"):_,so,se=run(live=a,out=u.d/("o%d.toml"%abs(hash(str(a))%1000)));u.assertNoValues(so,se)
class T_skipcase(unittest.TestCase):
 def test_0(s):
  d=Path(tempfile.mkdtemp(prefix="sk-"));sb=d/"run-sk";ps=[]
  def b():m.guard_or_skip("unit",150,0)
  b.__name__=_C
  with mock.patch.multiple(m,CASES=[b],RESULTS=[],X={},wait_window_safe=lambda*a,**k:(False,_A),ps_text=lambda sb,text,name="h.ps1",*a,**k:ps.append((name,text))or{"rc":0,"out":"","err":""}):rc=within(mock.patch.object(sys,"argv",["run_l1","--package-zip",str(d/"x.zip"),"--sha","0"*64,"--sandbox",str(sb),"--force-time"]),m.main)
  e=json.loads((sb/"l1-results.json").read_text(encoding=_a));s.assertEqual(rc,0);s.assertEqual([n for n,f in ps if"Unregister-ScheduledTask"in f and"'IIHarness-run-sk-*'"in f],["fin.ps1"]);s.assertEqual(e[_m]["cases"],1);s.assertTrue(any(_C in x and _A in x for x in e[_m][_O]),e[_m][_O]);s.assertTrue(any(c["label"].startswith("SKIPPED:")for c in e["results"][0]["checks"]))
class T_window_guard(unittest.TestCase):
 def sweep(s,old,v342,oracle,hold):
  a=[]
  for m in range(1440):b=h.window_unsafe_reason(m,old,v342,_b,False,hold);s.assertEqual(b is not None,oracle(m),(m,b,old,v342,hold));a.append(m)if b else None
  return a
 def test_0(s):[s.assertEqual(len(s.sweep(True,False,lambda m:oracle_old(m%60,a),a)),24*len([k for k in range(60)if oracle_old(k,a)]))for a in(0,150,330)];s.assertIsNotNone(h.window_unsafe_reason(12,True,False,_b,False,150));s.assertIsNone(h.window_unsafe_reason(28,True,False,_b,False,150));s.assertIsNone(h.window_unsafe_reason(6,True,False,_b,False,150));s.assertIsNotNone(h.window_unsafe_reason(7,True,False,_b,False,150))
 def test_1(s):[s.assertGreater(len(s.sweep(False,True,lambda m:oracle_v342(m,a),a)),0)for a in(0,150,330)];s.assertIsNotNone(h.window_unsafe_reason(60,False,True,_b,False,150));s.assertIsNone(h.window_unsafe_reason(130,False,True,_b,False,150));s.assertIsNotNone(h.window_unsafe_reason(1020-33,False,True,_b,False,330))
 def test_2(s):[s.assertEqual(h.window_unsafe_reason(m,False,False,_b,False,330),_z if hourly(m%60)else None,m)for m in range(1440)];s.assertEqual(h.window_unsafe_reason(300,False,False,"held",False,0),"production_operation_mutex_held");s.assertEqual(h.window_unsafe_reason(310,False,False,_b,True,0),"user_V342_CLOCK_UTC_set");s.assertIsNone(h.window_unsafe_reason(310,False,False,_n,False,0));[s.assertEqual(h.window_unsafe_reason(600+m,False,False,_b,False,0),_z)for m in(50,55,59,0,3,5)];[s.assertIsNone(h.window_unsafe_reason(600+m,False,False,_b,False,0))for m in(6,30,49)]
 def test_3(s):[s.assertEqual(h.window_unsafe_reason(m,True,True,_b,False,150)is not None,oracle_old(m%60,150)or oracle_v342(m,150))for m in range(1440)]
 def test_4(s):
  a=r"Local\IIHarness_test_window_guard_%d"%os.getpid();s.assertEqual(h.production_mutex_state(a),_n)
  with h.HoldMutex(a)as m:s.assertTrue(m.owned);r=subprocess.run([sys.executable,"-I",_e,"-c","import sys;sys.path.insert(0,%r);import h_common as h;print(h.production_mutex_state(%r))"%(str(Path(__file__).resolve().parent),a)],capture_output=True,text=True);s.assertEqual(r.stdout.strip(),"held")
  s.assertIn(h.production_mutex_state(a),(_n,_b))
_td=_tdir=None # set by setUpModule
W,I,L=((REPO/p).read_text(_a)for p in(aa,"install-v342-runtime.ps1","scripts/run_production_sealed_refresh.ps1"))
# caller-scope functions shadow the ScheduledTasks module: no real task is ever touched
FAKE=r"""$zL=[Collections.ArrayList]@();$zS=@{}
function Get-ScheduledTask($TaskName){foreach($zk in @($zT.Keys)){if(!$TaskName -or $zk -eq $TaskName){[pscustomobject]@{TaskName=$zk;State=$zT[$zk];Actions=@();Settings=$zS[$zk]}}}}
function zz($zo,$zn,$zv){if($zv){$zT[$zn]=$zv};[void]$zL.Add("$zo $zn")}
function Disable-ScheduledTask($TaskName){zz D $TaskName Disabled}
function Enable-ScheduledTask($TaskName){zz E $TaskName Ready}
function Set-ScheduledTask($TaskName,$Settings){zz "S$($Settings.StartWhenAvailable)" $TaskName}
function Export-ScheduledTask($TaskName){"<$TaskName/>"}
function Register-ScheduledTask($TaskName){zz R $TaskName Ready}
"""
@unittest.skipUnless(os.name=="nt","Windows")
class T_ps_tasks(unittest.TestCase):
 def ps(s,body):
  with tempfile.TemporaryDirectory()as d:p=Path(d)/"t.ps1";p.write_text(FAKE+body.replace("~",d),"utf-8-sig");r=subprocess.run([h.PS51,"-NoProfile","-ExecutionPolicy","Bypass","-File",str(p)],capture_output=True,text=True,stdin=subprocess.DEVNULL);return r.stdout.splitlines()or r.stderr
 def test_start_when_available(s):s.assertEqual(s.ps("$zT=@{a='Ready';b='Ready'};$zS=@{a=@{StartWhenAvailable=$false};b=@{StartWhenAvailable=$true}};$SwapGuardTasks='a','b','gone';function _ol{}\n"+re.search(r"function _gt.*?\}",W)[0]+"\n"+re.search(r"foreach\(\$n in \$SwapGuardTasks\)\{\$x=_gt \$n;if\(\$x -and -not \$x\.Settings.*",W)[0]+"\n$zL"),["STrue a"])
 def test_quiesce(s):s.assertEqual([l for l in s.ps("$zT=@{IIH='Ready';'IIH-collect'='Ready';old='Disabled'}\nforeach($zm in 'Quiesce','Rollback'){& '%s' -Mode $zm -InstallRoot '~\\r' -BackupDir '~\\b' -TaskName IIH -LegacyTaskNames old -PackageLegacyTaskNames o2 -SwapGuardTaskNames o3;$zL -join ',';$zL.Clear();($zT.Keys|sort|%%{$zT[$_]}) -join ','}"%(REPO/aa))if"V342GOLIVE"not in l],["D old,D IIH,D IIH-collect","Disabled,Disabled,Disabled","R IIH,E IIH,R IIH-collect,E IIH-collect,R old,D old","Ready,Ready,Disabled"])
 def test_install_rollback(s):s.assertEqual(s.ps("$zT=@{m='Disabled';c='Ready'};$TaskName='m';$CollectorTaskName='c';$parent='~';$RuntimeRoot='~\\r';$enableFile='~\\e';'x'>$enableFile\n"+I.split("\n")[1]+"\nfunction _cvp{$zL -join ',';Test-Path $enableFile;throw 'x'};$manifest=1\ntry{"+I[I.index("$tag=[Guid]"):I.index("# production only")]+"}catch{\"$_\"}\n$zL -join ',';Test-Path $enableFile"),["D c","False","V342_INSTALL_FAILED_WITH_ROLLBACK_ATTEMPT","D c,E c","True"])
 def test_operation_lock(s):
  n="IIH%d"%os.getpid();b=re.search("(?m)^function Enter-V213.*",L)[0].replace("InvestorIntelligence_V213_R75_OPERATION",n)+"\nfunction t{try{Enter-V213OperationLock t;\"ok$($Lock.Count)\";Exit-V213OperationLock}catch{\"busy=$($_ -like '*LOCK_BUSY*')\"}}\n";s.assertEqual(s.ps(b+"$zs=New-Object Security.AccessControl.MutexSecurity;$zc=0;t;foreach($zp in 'Global','Local'){$zm=New-Object Threading.Mutex($false,\"$zp\\%s\",[ref]$zc,$zs);t}"%n),["ok2","ok1","busy=False"])
  for p in"Global","Local":
   with h.HoldMutex(p+"\\"+n):s.assertEqual(s.ps(b+"t"),["busy=True"])
if __name__=="__main__":unittest.main()
