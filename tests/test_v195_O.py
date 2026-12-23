"""v19.5.0 operations: task registration and Verify, collector stop, early contact check, release script, security rules."""
import itertools
import json
import os
import random
import re
import shutil
import subprocess
import sys
import time
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / "scripts"), str(ROOT / "tests" / "golive")]
import security_check as sc

WRAPPER = (ROOT / "tools/golive/v342.ps1").read_text(encoding="utf-8")
INSTALLER = (ROOT / "install-v342-runtime.ps1").read_text(encoding="utf-8")
RELEASE = ROOT / "tools/golive/release.ps1"
PS51 = Path(os.environ.get("SystemRoot", "C:/Windows")) / "System32/WindowsPowerShell/v1.0/powershell.exe"
windows = pytest.mark.skipif(os.name != "nt", reason="Windows PowerShell")


def powershell(folder, body):
    script = folder / "t.ps1"
    script.write_text(body, encoding="utf-8-sig")
    done = subprocess.run([str(PS51), "-NoProfile", "-ExecutionPolicy", "Bypass", "-File", str(script)], capture_output=True, text=True, stdin=subprocess.DEVNULL, timeout=300)
    return done.stdout.splitlines(), done.stderr


def function(name):
    """The one-line function `name` of v342.ps1."""
    return re.search(rf"(?m)^function {name}\b.*", WRAPPER)[0]


# ---------------------------------------------------------------- scheduled tasks


def test_every_task_is_registered_with_priority_3():
    calls = [line for text in (WRAPPER, INSTALLER) for line in re.findall(r"New-ScheduledTaskSettingsSet [^;]*", text)]
    assert len(calls) == 3 and all("-Priority 3" in call for call in calls)


@windows
def test_verify_sees_every_damaged_task_field(tmp_path):
    block = WRAPPER[WRAPPER.index("$t=_gt $TaskName;Chk 'task_registered'"):WRAPPER.index("$st=$null;if(_tl (_rt 'scripts\\v342_put_ledger.py'))")]
    faults = {
        "$p.Settings.Priority=7": "task_settings", "$p.Settings.StartWhenAvailable=$false": "task_settings",
        "$p.Settings.ExecutionTimeLimit='PT1M'": "task_settings", "$p.Settings.MultipleInstances='Parallel'": "task_settings",
        "$c.Settings.Priority=7": "collector_task_settings", "$c.Settings.StartWhenAvailable=$false": "collector_task_settings",
        "$c.Settings.ExecutionTimeLimit='PT1M'": "collector_task_settings", "$c.Settings.MultipleInstances='Queue'": "collector_task_settings",
        "$c.Actions[0].Execute='calc.exe'": "collector_task_action", "$c.Triggers=@()": "collector_task_trigger",
        "$c.Triggers+=$c.Triggers[0]": "collector_task_trigger", "$c.Triggers[0].Repetition.Interval='P1D'": "collector_task_trigger",
        "$c.Triggers[0].StartBoundary='2026-01-01T00:50:00+00:00'": "collector_task_trigger", "$null=1": "",
    }
    cases = "\n".join(f"reset;{change};verify" for change in faults)
    out, err = powershell(tmp_path, rf"""
$RuntimeRoot='{tmp_path}';$TaskName='p';$CollectorTaskName='c';$LogonType='Interactive';$ExpectContained=$false;$EnableCollectorTask=$true
$TRIGGER_START='2026-01-01T00:00:00+00:00';$COLLECTOR_TRIGGER_START='2026-01-01T00:20:00+00:00';$RecordFile='{tmp_path}\none'
function _tl($p){{$true}};function _rt($p){{Join-Path $RuntimeRoot $p}};function _rj($p){{[pscustomobject]@{{}}}};function _gt($n){{if($n -eq 'p'){{$p}}else{{$c}}}}
{function('_tset')}
{re.search(r"function _ra\(.*", WRAPPER)[0]}
function Chk($n,$ok){{if(!$ok){{$script:bad+=$n}}}}
function trigger($class,$at,$every){{[pscustomobject]@{{CimClass=@{{CimClassName=$class}};StartBoundary=$at;Repetition=[pscustomobject]@{{Interval=$every}};Delay='PT2M'}}}}
function task($file,$tail,$limit,$triggers){{[pscustomobject]@{{State='Ready';Triggers=$triggers;Principal=@{{LogonType='Interactive';RunLevel='Limited'}}
 Actions=@([pscustomobject]@{{Execute='C:\x\powershell.exe';WorkingDirectory=$RuntimeRoot;Arguments=(_ra $file)+$tail}})
 Settings=[pscustomobject]@{{Priority=3;StartWhenAvailable=$true;MultipleInstances='IgnoreNew';ExecutionTimeLimit=$limit}}}}}}
function reset{{$script:bad=@()
 $script:p=task 'run_v342_scheduled_publication.ps1' ' -Mode Scheduled' 'PT55M' @((trigger 'MSFT_TaskTimeTrigger' $TRIGGER_START 'PT1H'),(trigger 'MSFT_TaskLogonTrigger' '' ''))
 $script:c=task 'run_v345_offslot_collect.ps1' '' 'PT45M' @(trigger 'MSFT_TaskTimeTrigger' '2026-01-01T08:20:00+08:00' 'PT1H')}}
function verify{{
{block}
'='+($script:bad -join ',')}}
{cases}
""")
    assert dict(zip(faults, out)) == {k: "=" + v for k, v in faults.items()}, err


@windows
def test_quiesce_ends_an_orphaned_collector_tree(tmp_path):
    from test_golive_harness import FAKE
    scripts = tmp_path / "root/V213Runtime/scripts"
    scripts.mkdir(parents=True)
    child_pid = tmp_path / "child.pid"
    (scripts / "v345_collect.py").write_text(f"import subprocess,sys\nc=subprocess.Popen([sys.executable,'-c','import time;time.sleep(300)'])\nopen({str(child_pid)!r},'w').write(str(c.pid))\nc.wait()\n")
    collector = subprocess.Popen([sys.executable, "-B", str(scripts / "v345_collect.py")])
    try:
        for _ in range(300):
            if child_pid.exists() and child_pid.read_text():
                break
            time.sleep(0.1)
        out, err = powershell(tmp_path, FAKE + rf"""
$zT=@{{IIH='Ready';'IIH-collect'='Running'}}
& '{ROOT}\tools\golive\v342.ps1' -Mode Quiesce -InstallRoot '{tmp_path}\root' -BackupDir '{tmp_path}\bk' -TaskName IIH -LegacyTaskNames old -PackageLegacyTaskNames o2 -SwapGuardTaskNames o3""")
        text = "\n".join(out)
        assert f"COLLECTOR stopped pid={collector.pid}" in text and "QUIESCE PASS" in text, text + err
        collector.wait(timeout=20)  # ended; the exit code depends on which process of the tree ends first
        listed = subprocess.run(["tasklist", "/FI", f"PID eq {child_pid.read_text()}"], capture_output=True, text=True).stdout
        assert "python" not in listed.lower()
    finally:
        subprocess.run(["taskkill", "/F", "/T", "/PID", str(collector.pid)], capture_output=True)


@windows
def test_missing_sec_contact_stops_bootstrap_and_install_before_any_change(tmp_path):
    kit = tmp_path / "kit/tools/golive"
    kit.mkdir(parents=True)
    reader = function("Get-SecContact")
    (kit / "v342.ps1").write_text(WRAPPER.replace(reader, "function Get-SecContact{$null}"), encoding="utf-8")
    (tmp_path / "kit/install-v342-runtime.ps1").write_text("exit 0")
    (tmp_path / "w.toml").write_text("x=1")
    for arguments in (["-Mode", "Bootstrap", "-DryRun"], ["-Mode", "Install", "-DryRun", "-BackupDir", str(tmp_path / "bk"), "-WorkerConfig", str(tmp_path / "w.toml")]):
        done = subprocess.run([str(PS51), "-NoProfile", "-ExecutionPolicy", "Bypass", "-File", str(kit / "v342.ps1"), "-InstallRoot", str(tmp_path / "root"), *arguments], capture_output=True, text=True, stdin=subprocess.DEVNULL, timeout=300)
        assert done.returncode == 1 and "code=V342W_SEC_CONTACT_MISSING" in done.stdout, done.stdout + done.stderr
    assert not (tmp_path / "root").exists() and not (tmp_path / "bk").exists()


@windows
def test_install_calls_retention_only_when_the_package_has_it(tmp_path):
    call = re.search(r"(?m)^\$rp=_rt 'scripts\\retention\.py'.*", WRAPPER)[0]
    (tmp_path / "scripts").mkdir()
    out, err = powershell(tmp_path, rf"""$ErrorActionPreference='Stop'
$RuntimeRoot='{tmp_path}';function _rt($p){{Join-Path $RuntimeRoot $p}};function _tl($p){{Test-Path -LiteralPath $p}};function _tc($p){{Test-Path -LiteralPath $p}};function _ol($t){{$t}};function Detail($t){{$t}};function Get-Python{{'py'}}
function _inv($exe,$list){{if($rc -lt 0){{throw 'boom'}};if(($list[2..4] -join ' ') -cne "--runtime-root $RuntimeRoot --apply"){{throw 'arguments'}};[pscustomobject]@{{Code=$rc;Err='why'}}}}
$NoRetention=$false;'absent';{call}
'x'|Set-Content (_rt 'scripts\retention.py')
'first install';{call}
[void](mkdir (_rt 'data\cache'))
foreach($rc in 0,3,-1){{{call}}}
$NoRetention=$true;{call}
'end'""")
    assert out == ["absent", "first install", "RETENTION PASS", "RETENTION FAILED rc=3 why", "RETENTION FAILED boom", "end"], err
    tool = ROOT / "scripts/retention.py"
    assert not tool.exists() or all(f"'{option}'" in tool.read_text(encoding="utf-8") for option in ("--runtime-root", "--apply"))


# ---------------------------------------------------------------- release.ps1


def clock_reason(minutes):
    return [m for m in minutes if m % 60 >= 57 or m % 60 < 3 or 18 <= m % 60 < 23 or any(-45 <= m - slot * 60 < 15 for slot in (1, 9, 17))]


@windows
def test_release_clock_guard_for_every_minute_of_the_day(tmp_path):
    guard = re.search(r"(?ms)^function Get-ClockReason.*?^}", RELEASE.read_text(encoding="utf-8"))[0]
    out, err = powershell(tmp_path, guard + "\n$d=[DateTime]'2026-12-23';(0..1439|?{Get-ClockReason $d.AddMinutes($_)}) -join ','")
    assert [int(m) for m in out[0].split(",")] == clock_reason(range(1440)), err


# functions shadow every program and every clock or process query: nothing leaves this PowerShell process
SHADOW = r"""
function run($name,$list){$text="$name $($list -join ' ')";$global:log+=$text;$global:LASTEXITCODE=[int][bool]($global:fail -and $text -match $global:fail)
 if($text -match 'build_v342_package'){$o=$list[[array]::IndexOf($list,'--out')+1];[void](mkdir $o);'{"zip_sha256":"SHA"}'|Set-Content "$o\build.json"}}
function python{run 'python' $args}
function node{run 'node' $args}
function git{run 'git' $args}
function powershell.exe{run 'wrapper' $args}
function Get-Date{$global:now}
function Start-Sleep($Seconds){$global:now=$global:now.AddSeconds($Seconds)}
function Get-CimInstance{if($global:busy-- -gt 0){[pscustomobject]@{CommandLine="python $BASE\V213Runtime/scripts/v345_collect.py"}}}
function Invoke-RestMethod($Uri){$global:log+="GET $Uri";[pscustomobject]@{product_version=$global:health}}
"""


@windows
def test_release_runs_the_runbook_order_and_stops_at_the_first_failure(tmp_path):
    version = json.loads((ROOT / "config/v342-publication-cadence.json").read_text(encoding="utf-8"))["version"]
    order = [" diff --quiet", "build_v342_package.py", "render_worker_config.py", "worker_config_diff.py", "kv_snapshot.py capture", "-Mode Quiesce", "-Mode Install -DryRun", "-Mode Install -NoRetention -Backup", "wrangler.js deploy", "GET https://w.example/health", "-Mode Verify", "kv_snapshot.py livecheck", "v342_put_ledger.py status", "retention.py"]
    stops = {"build_v342": 1, "Quiesce": 5, "Install -NoRetention": 7, "wrangler.js": 8, "livecheck": 11}
    # name, pattern of the failing program, version /health reports, switches
    scenarios = [("ok", "", version, ""), ("dry", "", version, "-DryRun"), ("health", "", "0.0.0", ""), *((f"stop{n}", fail, version, "") for fail, n in stops.items()), ("noid", "", version, ""), ("again", "", version, ""), ("same", "", version, "")]
    bases = {name: tmp_path / ("same_base" if name == "same" else "base") for name, *_ in scenarios}
    for folder, installed in ((bases["ok"], "0.0.1"), (bases["same"], version)):
        (folder / "V213Runtime/cloud").mkdir(parents=True)
        (folder / "V213Runtime/config").mkdir()
        (folder / "V213Runtime/config/v342-publication-cadence.json").write_text(json.dumps({"version": installed}))
    base = bases["ok"]
    (tmp_path / "base-Backups/again").mkdir(parents=True)
    out, err = powershell(tmp_path, f"$BASE='{base}'\n{SHADOW}\n" + "\n".join(
        f"$global:log=@();$global:now=([DateTime]'2026-12-23T08:50:00Z').ToUniversalTime();$global:busy=3;$env:CLOUDFLARE_ACCOUNT_ID='{'' if name == 'noid' else 'a'}';$global:fail='{fail}';$global:health='{health}'\n"
        f"& '{RELEASE}' -VendorZip v.zip -VendorZipSha256 V -WorkDir '{tmp_path}\\{name}' -WorkerUrl 'https://w.example' -Base '{bases[name]}' {switches}\n"
        "'LOG';$global:log;'NOW '+$global:now.ToString('HH:mm')" for name, fail, health, switches in scenarios))
    runs = {}
    for name, *_ in scenarios:
        cut, end = out.index("LOG"), next(i for i, line in enumerate(out) if line.startswith("NOW "))
        runs[name], out = (out[:cut], out[cut + 1:end], out[end]), out[end + 1:]
    text, log, now = runs["ok"]
    assert len(log) == len(order) and all(want in got for want, got in zip(order, log)), (log, err)
    assert text[-1] == f"RELEASE PASS version={version} dry_run=False" and "-ExpectedSha256 SHA" in log[7]
    # 08:50 is inside the slot; the guard opens at 09:15 and then waits three polls for the fake collector
    waits = [line.partition("waiting: ")[2] for line in text if "waiting: " in line]
    assert waits == ["publication slot 9 UTC", "a task starts now", "publication slot 9 UTC", "the collector or publisher is running"] and now == "NOW 09:15"
    text, log, _ = runs["dry"]
    assert log == [] and text[-1].endswith("dry_run=True") and not (tmp_path / "dry").exists()
    at = ["\n".join(text).index(step.replace("GET https://w.example", "GET ")) for step in order]
    assert at == sorted(at)
    for fail, count in stops.items():
        text, log, _ = runs[f"stop{count}"]
        assert len(log) == count + 1 and text[-1].startswith("RELEASE STOPPED"), (fail, log)
    text, log, _ = runs["noid"]
    assert log == [] and "CLOUDFLARE_ACCOUNT_ID is not set" in text[-1]
    # the backup of an older release under the same name, or the same version twice, would make the rollback go to the wrong copy
    for name, why in (("again", "exists already"), ("same", "is already installed")):
        text, log, _ = runs[name]
        assert log == [] and why in text[-1] and text[-1].endswith("nothing was changed")
    text, log, _ = runs["health"]
    assert len(log) == 9 + 12 and "/health reports 0.0.0" in text[-1]


# ---------------------------------------------------------------- repository rules


def worker_tree(folder):
    for name in ("cloud/src", "scripts"):
        shutil.copytree(ROOT / name, folder / name, ignore=shutil.ignore_patterns("__pycache__"))
    shutil.copy2(ROOT / "cloud/wrangler.v342.production.template.toml", folder / "cloud")


def test_code_boundaries_hold_and_every_violation_is_found(tmp_path):
    assert sc.audit_code_boundaries(ROOT) == [] and sc.audit_workflows(ROOT) == []
    worker_tree(tmp_path)
    assert sc.audit_code_boundaries(tmp_path) == []
    rng = random.Random(195)
    files = [p for p in tmp_path.rglob("*") if p.suffix in {".ts", ".py", ".ps1"} and p.name != "security_check.py"]
    violations = ["import ib_async", "from ibapi.client import EClient", "x('/v1/api/iserver/accounts')", "IBKR_CP_BASE_URL", "route('/internal/private-sync')",
                  "await env.AI.run('m')", "fetch('https://api.openai.com/v1')", "'https://api.polygon.io/v3'", "'https://generativelanguage.googleapis.com/v1'",
                  "`${base}/message/multicast`", "`${base}/message/broadcast`", "`${base}/message/push`"]
    for violation in violations * 3:
        path = rng.choice(files)
        original = path.read_text(encoding="utf-8")
        at = rng.choice([m.start() for m in re.finditer("\n", original)] or [len(original)])
        path.write_text(original[:at] + "\n" + violation + original[at:], encoding="utf-8")
        assert sc.audit_code_boundaries(tmp_path), (violation, path.name)
        path.write_text(original, encoding="utf-8")
    assert sc.audit_code_boundaries(tmp_path) == []
    owner = tmp_path / sc.OWNER_PUSH_FILE
    owner.write_text(owner.read_text(encoding="utf-8").replace("/message/push", "/message/reply"), encoding="utf-8")
    assert "exactly one sender" in sc.audit_code_boundaries(tmp_path)[0]
    template = tmp_path / "cloud/wrangler.v342.production.template.toml"
    template.write_text(template.read_text(encoding="utf-8") + '\n[ai]\nbinding = "AI"\n', encoding="utf-8")
    assert len(sc.audit_code_boundaries(tmp_path)) == 2


def test_a_workflow_may_exist_only_on_a_hosted_runner(tmp_path):
    folder = tmp_path / ".github/workflows"
    folder.mkdir(parents=True)
    assert sc.audit_workflows(tmp_path) == []
    good = ["runs-on: ubuntu-latest", "runs-on: windows-2025  # hosted", "'runs-on': macos-15"]
    bad = ["runs-on: self-hosted", "runs-on: [self-hosted, Windows]", "runs-on: [windows-latest, x64]", "runs-on:\n      - self-hosted", "runs-on: ${{ inputs.runner }}",
           "runs-on: {group: pc}", "runs-on: my-pc", "uses: other/repo/.github/workflows/x.yml@v1", "steps: []"]
    for suffix, (index, jobs) in itertools.product((".yml", ".yaml"), enumerate(itertools.product(good + bad, repeat=2))):
        path = folder / f"w{suffix}"
        path.write_text("on: push\njobs:\n" + "".join(f"  j{i}:\n    {job}\n" for i, job in enumerate(jobs)), encoding="utf-8")
        # a job without runs-on and without uses is rejected by GitHub itself, so one hosted neighbour is enough there
        allowed = all(job in good or job == "steps: []" for job in jobs) and any(job in good for job in jobs)
        assert (sc.audit_workflows(tmp_path) == []) is allowed, jobs
        path.unlink()


def test_cadence_flags_equal_the_flag_policy():
    cadence = json.loads((ROOT / "config/v342-publication-cadence.json").read_text(encoding="utf-8"))
    policy = json.loads((ROOT / "tests/golive/flag-policy.json").read_text(encoding="utf-8"))
    assert {k: v for k, v in cadence.items() if isinstance(v, bool)} == policy["cadence_bool_flags"]


def test_example_env_files_list_only_names_the_code_reads():
    code = "\n".join(p.read_text(encoding="utf-8") for folder in ("scripts", "tools", "cloud/src") for p in (ROOT / folder).rglob("*") if p.suffix in {".py", ".ts", ".ps1"} and p.name != "security_check.py")
    for example in (".env.example", "cloud/.dev.vars.example"):
        names = re.findall(r"(?m)^([A-Z0-9_]+)=", (ROOT / example).read_text(encoding="utf-8"))
        assert names and [n for n in names if not re.search(rf"\b{n}\b", code)] == []
