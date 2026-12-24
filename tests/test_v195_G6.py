"""The PC: runs that outlast their limit, a UPS, the two TAIFEX downloads, and leftovers nobody reads."""
import json
import os
import re
import shutil
import subprocess
import sys
import time
from datetime import datetime, timedelta, timezone
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import retention
import source_health as health
import v345_collect as collect

windows = pytest.mark.skipif(os.name != "nt", reason="Windows only")
NOW = datetime(2026, 12, 24, 6, 0, tzinfo=timezone.utc)


def put(path, days=0.0, text="{}"):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, "utf-8")
    os.utime(path, (NOW.timestamp() - days * 86400,) * 2)
    return path


@windows
def test_a_publication_that_outlasts_its_limit_ends_with_its_children_and_says_so(tmp_path):
    """Task Scheduler ends only the outer PowerShell. The rest kept the publication lock, and the next slots got LOCK_BUSY."""
    for folder in ("scripts", "config"):
        shutil.copytree(ROOT / folder, tmp_path / "rt" / folder, ignore=shutil.ignore_patterns("__pycache__"))
    entry = tmp_path / "rt/scripts/v342_cycle.py"
    hang = (
        f"import sys,runpy,subprocess,time,argparse;sys.path.insert(0,{str(entry.parent)!r});import v342_cadence as c;c.SLOT_TASK_LIMIT_MINUTES=61/60;"
        "argparse.ArgumentParser.parse_args=lambda *a:(print(subprocess.Popen([sys.executable,'-c','import time;time.sleep(300)']).pid,flush=True),time.sleep(300));"
        f"runpy.run_path({str(entry)!r},run_name='__main__')"
    )
    run = subprocess.Popen([sys.executable, "-B", "-c", hang], stdout=subprocess.PIPE, text=True)
    child = run.stdout.readline().strip()
    try:
        assert run.wait(timeout=60) == 1
        for _ in range(50):
            listed = subprocess.run(["tasklist", "/FI", f"PID eq {child}"], capture_output=True, text=True).stdout
            if "python" not in listed.lower():
                break
            time.sleep(0.2)
        assert "python" not in listed.lower()
    finally:
        subprocess.run(["taskkill", "/F", "/T", "/PID", str(run.pid)], capture_output=True)
        subprocess.run(["taskkill", "/F", "/PID", child], capture_output=True)
        run.stdout.close()
    log = (tmp_path / "rt/data/v342-publication/run.log").read_text().splitlines()
    assert log[-1].split("\t")[1:] == ["cycle", "FAILED", "TASK_LIMIT"]
    # the limit lives in the collector's file: when that one is damaged, the publication goes on without it
    (entry.parent / "v345_collect.py").write_bytes(bytes(999))
    done = subprocess.run([sys.executable, "-B", str(entry), "--preflight-only"], capture_output=True, text=True)
    assert "V342_INSTALLED_PREFLIGHT_OK" in done.stdout, done.stderr


@windows
def test_a_ups_neither_stops_nor_ends_a_task_and_verify_sees_the_windows_default(tmp_path):
    wrapper, installer = (p.read_text("utf-8") for p in (ROOT / "tools/golive/v342.ps1", ROOT / "install-v342-runtime.ps1"))
    calls = re.findall(r"New-ScheduledTaskSettingsSet (?:[^();]|\([^()]*\))*", wrapper + installer)
    assert len(calls) == 3
    script = tmp_path / "t.ps1"
    lines = [re.search(r"(?m)^function _tset\b.*", wrapper)[0], f"$x={calls[0]};_tset @{{Settings=$x}} 'PT45M'"]
    lines += [f"$x={call};[string]$x.DisallowStartIfOnBatteries+$x.StopIfGoingOnBatteries" for call in calls]
    lines += [f"$x={calls[0]};$x.{flag}=$true;_tset @{{Settings=$x}} 'PT45M'" for flag in ("DisallowStartIfOnBatteries", "StopIfGoingOnBatteries")]
    script.write_text("\n".join(lines), "utf-8-sig")
    done = subprocess.run(["powershell", "-NoProfile", "-ExecutionPolicy", "Bypass", "-File", str(script)], capture_output=True, text=True)
    assert done.stdout.split() == ["True", "FalseFalse", "FalseFalse", "FalseFalse", "False", "False"], done.stderr


@pytest.mark.parametrize("own, asked", [("2026-12-22", True), ("2026-12-23", False)])
def test_the_file_of_the_morning_task_does_not_keep_the_collector_from_its_own(tmp_path, monkeypatch, own, asked):
    """The standby seed carries only the collector's file, and that one stayed a session behind on every trading day."""
    root = tmp_path / "InvestorIntelligence/V213Runtime"
    put(root / "config/taifex-stock-option-underlyings-v1.json")
    mine = root / "data/cache/taifex-options-eod-latest.json"
    for path, day in ((mine, own), (root.parent / "local-observations/taifex/taifex-options-eod-latest.json", "2026-12-23")):
        put(path, 0.5, json.dumps({"items": [{"trade_date": day}]}))
    monkeypatch.setattr(collect, "rights_gate", lambda *a: ["off"])
    monkeypatch.setattr(collect, "sync_price_shards_to_pit", lambda *a, **k: {})
    monkeypatch.setattr(collect, "collect_taifex_underlyings", lambda *a, **k: "OK")
    ran = []
    collect.heal_stale_caches(root, NOW, runner=lambda cmd, *a: ran.append(cmd) or 0)
    assert [str(mine) in cmd for cmd in ran if "taifex_options_eod" in cmd] == [True] * asked


@windows
def test_the_backup_keeps_the_priority_of_the_job(tmp_path, monkeypatch):
    """Below normal it got 0.1 s of work in 25 s on a PC at 100 %: every run lost up to 15 minutes to it, and no backup was made."""
    import ctypes
    import state_backup
    kernel = ctypes.WinDLL("kernel32")
    kernel.GetCurrentProcess.restype = ctypes.c_void_p
    priority = lambda: kernel.GetPriorityClass(ctypes.c_void_p(kernel.GetCurrentProcess()))
    root, seen = tmp_path / "InvestorIntelligence/V213Runtime", []
    put(root / "config/state-backup-v1.json", text=json.dumps({"target": str(tmp_path / "b"), "keep_newest": 3, "keep_months": 12, "max_total_mb": 9, "min_free_mb": 1}))
    monkeypatch.setenv("LOCALAPPDATA", str(tmp_path))
    for job in ("backup", "full_copy"):
        monkeypatch.setattr(state_backup, job, lambda *a, **k: seen.append(priority()))
        state_backup.run_daily(root, 600, NOW, full=job == "full_copy")
    assert seen == [priority()] * 2


CA = """-----BEGIN CERTIFICATE-----
MIIBnDCCAUOgAwIBAgIUPf2TyzBX7NEauzVPWuRFiXevww8wCgYIKoZIzj0EAwIw
IzEhMB8GA1UEAwwYRzYgcm9vdCBvbmx5IGNlcnRpZmkgaGFzMCAXDTI2MTIyNDA3
MTAxMVoYDzIxMjYxMTMwMDcxMDExWjAjMSEwHwYDVQQDDBhHNiByb290IG9ubHkg
Y2VydGlmaSBoYXMwWTATBgcqhkjOPQIBBggqhkjOPQMBBwNCAAQvm0KpKI2K+ybp
6pwqpzZhKXqoS0DeqH6/WJIkPDm62nCcvk5NE1XzByqdfq1LIMCSy3MW69p7NHxg
39wDc4jJo1MwUTAdBgNVHQ4EFgQUh47hBIwVwMmFabO2ECM5T14MZJwwHwYDVR0j
BBgwFoAUh47hBIwVwMmFabO2ECM5T14MZJwwDwYDVR0TAQH/BAUwAwEB/zAKBggq
hkjOPQQDAgNHADBEAiAtPVEEwkbfOPC1XRRmmudToLg415lBolA16hdNK0emWwIg
aS5qbQZR3CPiQOd/5tOrm/8ivRYzrtlB7grIQN/XHyg=
-----END CERTIFICATE-----
"""


def test_every_download_trusts_the_roots_windows_has_not_installed_yet(tmp_path):
    """Python sees only the installed ones: on 2026-12-24 the Google R1 and R4, Amazon 2 to 4 and TWCA CYBER roots were not."""
    put(tmp_path / "ca.pem", text=CA)
    put(tmp_path / "certifi.py", text=f"def where(): return {str(tmp_path / 'ca.pem')!r}")
    code = (
        f"import sys;sys.path[:0]=[{str(tmp_path)!r},{str(ROOT / 'scripts')!r}];import core_primitives as cp,v345_collect as v,build_price_shards as y,sec_core_b33 as s;"
        "https=lambda o:next(h for h in o.handlers if type(h).__name__=='HTTPSHandler')._context;"
        "print(*['G6 root' in str(c.get_ca_certs()) and len(c.get_ca_certs())>1 for c in(https(cp._SAFE_OPENER),https(v._h2()),y._ctx(),https(s._OPENER))])"
    )
    done = subprocess.run([sys.executable, "-B", "-c", code], capture_output=True, text=True)
    assert done.stdout.split() == ["True"] * 4, done.stderr


def test_the_owner_hears_of_a_full_disk_and_of_a_backup_that_stopped(tmp_path, monkeypatch):
    """Both stood only in run.log: with 1 GB left and the backup drive gone every health row said ok."""
    root, target = tmp_path / "InvestorIntelligence/V213Runtime", tmp_path / "second drive"
    limits = {"keep_newest": 3, "keep_months": 12, "max_total_mb": 2048, "min_free_mb": 1}
    put(root / "config/state-backup-v1.json", text=json.dumps({"target": str(target), **limits}))
    free = [30 << 30]
    monkeypatch.setattr(shutil, "disk_usage", lambda path: shutil._ntuple_diskusage(1 << 40, 0, free[0]))
    row = lambda: next((r for r in health.hs(root, NOW) if r[0] == "主機"), None)
    assert row() is None  # the cloud standby has no second drive and little disk
    monkeypatch.setenv("LOCALAPPDATA", str(tmp_path))
    assert row() == ["主機", "fail", None, "超過 3 天沒有備份"]
    put(target / "state-20261220T014818Z.zip")
    assert row() == ["主機", "fail", "2026-12-20T01:48Z", "超過 3 天沒有備份"]
    put(target / "state-20261224T014818Z.zip")
    assert row() == ["主機", "ok", "2026-12-24T01:48Z"]
    free[0] = 12 << 30
    assert row() == ["主機", "fail", "2026-12-24T06:00Z", "磁碟只剩 12 GB"]
    (root / "config/state-backup-v1.json").write_bytes(bytes(99))
    free[0] = 30 << 30
    assert row() == ["主機", "fail", None, "檔案讀不到"]


LEFTOVERS = """bootstrap/v213-r15r-order-baseline.json sources/us-doe-oe-20240222/receipt.json cache/alphavantage-budget.json cache/cision_interim_revenue.json
 v342-sec-core/output/b36-sec-universe.json v342-sec-core/output/v342-options-filtered.json v342-sec-core/output/v345-macro-cached-rotation.json
 v342-sec-core/run-data/filings.json v342-sec-core/run-data/guidance-status.json v342-sec-core/run-data/leopold-original-proof.json
 v342-sec-core/run-data/leopold_original.json v342-sec-core/run-data/leopold_positions_latest.json v342-sec-core/run-data/market-disclosures.json
 v342-sec-core/run-data/original_bottleneck.json v342-sec-core/run-data/original_method-calls.json v342-sec-core/run-data/prices-no-quote.json
 v342-sec-core/run-data/serenity_original.json v342-sec-core/run-data/serenity_signals_latest.json v342-sec-core/run-data/verification.json
 v342-sec-core/run-data/steps/price_shards.json""".split()
READ = """v342-sec-core/run-data/identity.json v342-sec-core/run-data/fundamentals.json v342-sec-core/run-data/eligible.json v342-sec-core/run-data/top20-sec-core.json
 v342-sec-core/output/v342-seal-latest.json v342-sec-core/output/v342-sec-growth-report.json cache/v21/company_tickers_exchange.json
 cache/v21/company_tickers_exchange.acquisition.json cache/v21/order_timing/A.json cache/v21/sic_members/3674.json""".split()


def test_files_no_code_reads_go_after_two_weeks_and_the_others_stay(tmp_path, monkeypatch):
    root = tmp_path / "InvestorIntelligence/V213Runtime"
    put(root / "scripts/v342_cycle.py")
    (root.parent / "V342State").mkdir()
    old, kept = ([put(root / "data" / name, 20) for name in names] for names in (LEFTOVERS, READ))
    for folder in (root / "data/sources", *(path.parent for path in old)):
        os.utime(folder, (NOW.timestamp() - 20 * 86400,) * 2)
    seed, young = (put(tmp_path / f"tmp/s1-seed-2026122{d}T140610Z.tar.gz", days) for d, days in ((2, 1.5), (4, 0.1)))
    cut = put(root.parent / "local-observations/taifex/.taifex-options-eod-latest.json.1.2.x.tmp", 20)
    kept += [young, put(root.parent / "local-observations/taifex/taifex-options-eod-latest.json", 15)]
    monkeypatch.setattr(retention, "busy", lambda *a: "")
    monkeypatch.setattr(retention.tempfile, "tempdir", str(tmp_path / "tmp"))
    monkeypatch.setattr(retention.Path, "home", classmethod(lambda cls: tmp_path / "home"))
    monkeypatch.setenv("APPDATA", str(tmp_path / "roaming"))
    monkeypatch.setenv("LOCALAPPDATA", str(tmp_path))
    retention.run(root, apply=True, now=NOW, echo=lambda _: None)
    assert [p.name for p in [*old, seed, cut] if p.exists()] == [] and [p.name for p in kept if not p.exists()] == []
    code = [p for pattern in ("scripts/*.py", "scripts/*.ps1", "*.ps1", "tools/golive/*", "config/*", "cloud/src/**/*.ts") for p in ROOT.glob(pattern) if p.is_file() and p.name != "retention.py"]
    names = {Path(x).name for x in LEFTOVERS} - {"receipt.json", "price_shards.json", "filings.json", "leopold_positions_latest.json", "serenity_signals_latest.json"}
    assert len(code) > 60 and not [(p.name, n) for p in code for n in names if n in p.read_text("utf-8", "replace")]
