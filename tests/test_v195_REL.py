"""v19.5.0 release rehearsal: what the first run of the release path against the real programs has shown."""
from __future__ import annotations

import json
import os
import re
import subprocess
import sys
from pathlib import Path
from types import SimpleNamespace

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / "scripts"), str(ROOT / "tests")]
import sync_sealed_snapshot_kv as sync
import test_publication_and_seal as old


class LossyWrangler:
    """A bulk put that prints Success! and exits 0 although KV did not keep one key (unsuccessful_keys)."""

    def __init__(self, lost):
        self.lost, self.store, self.puts = lost, {}, []

    def __call__(self, argv, **_):
        verb, key = argv[2:4], argv[4]
        if verb == ["bulk", "put"]:
            items = json.loads(Path(key).read_text("utf-8"))
            self.puts.append([item["key"] for item in items])
            self.store.update({item["key"]: item["value"] for item in items if item["key"] != self.lost})
            return subprocess.CompletedProcess(argv, 0, "\n wrangler\nResource location: remote \n\nSuccess!\n", "")
        if verb == ["bulk", "get"]:
            values = {k: self.store.get(k) for k in json.loads(Path(key).read_text("utf-8"))}
            return subprocess.CompletedProcess(argv, 0, json.dumps(values, indent=2) + "\n", "beta")
        if verb == ["key", "put"]:
            self.puts.append([key])
            self.store[key] = Path(argv[argv.index("--path") + 1]).read_text("utf-8")
            return subprocess.CompletedProcess(argv, 0, "Success!", "")
        if key in self.store:
            return subprocess.CompletedProcess(argv, 0, self.store[key] + "\n", "")
        return subprocess.CompletedProcess(argv, 1, "", f"Failed to fetch http://x/values/{key} - 404: Not Found")


FIXTURE = old.Fixture()


@pytest.mark.parametrize("lost", [None, *FIXTURE.objects])
def test_a_key_lost_by_a_successful_bulk_write_never_moves_the_pointer(lost, monkeypatch, tmp_path, capsys):
    kv, run = LossyWrangler(lost), tmp_path / "snapshots" / FIXTURE.run
    FIXTURE.write_to(run)
    monkeypatch.setattr(sync, "subprocess", SimpleNamespace(run=kv, CompletedProcess=subprocess.CompletedProcess,
                                                            TimeoutExpired=subprocess.TimeoutExpired, SubprocessError=subprocess.SubprocessError))
    monkeypatch.setattr(sync, "_cli_command", lambda: ["wrangler"])
    monkeypatch.setattr(sync, "LEDGER", tmp_path / "cache/kv-blob-ledger.json")
    monkeypatch.setattr(sync, "ACTIVE_PUT_GATE", SimpleNamespace(permit=lambda: True, now=lambda: sync.datetime.now(sync.timezone.utc)))
    monkeypatch.setattr(sync, "_discover_last_good", lambda root: (None, True))
    monkeypatch.setattr(sync.time, "sleep", lambda seconds: None)
    monkeypatch.setattr(sys, "argv", ["sync", "--run-dir", str(run)])
    code = sync.main()
    outcome = json.loads(capsys.readouterr().out.rsplit("SYNC_OUTCOME ", 1)[1].splitlines()[0])
    assert set(kv.puts[0]) == set(FIXTURE.objects)  # one process wrote everything
    if lost is None:
        assert (code, outcome["phase"], kv.puts[1:]) == (0, "COMPLETE", [["snapshot:current"]])
    else:
        assert (code, outcome["phase"], outcome["pointer_state"], kv.puts[1:]) == (1, "OBJECT_READBACK", "NOT_ATTEMPTED", [])
        assert "snapshot:current" not in kv.store and not sync.LEDGER.exists()


# ---------------------------------------------------------------- a computer on which nothing is installed yet

PS51 = Path(os.environ.get("SystemRoot", r"C:\Windows")) / "System32/WindowsPowerShell/v1.0/powershell.exe"
WRAPPER, INSTALLER = ROOT / "tools/golive/v342.ps1", ROOT / "install-v342-runtime.ps1"
windows = pytest.mark.skipif(not PS51.is_file(), reason="needs Windows PowerShell 5.1")


def fresh(tmp_path, script, *arguments):
    """The script in a process that knows only Windows itself: no Python, Node, git, user folder or project variable."""
    system = os.environ["SystemRoot"]
    env = {"SystemRoot": system, "TEMP": str(tmp_path), "PATH": rf"{system}\System32"}
    done = subprocess.run([str(PS51), "-NoProfile", "-NonInteractive", "-ExecutionPolicy", "Bypass", "-File", str(script), *map(str, arguments)],
                          env=env, cwd=tmp_path, capture_output=True, text=True, errors="replace", stdin=subprocess.DEVNULL, timeout=600)
    text = done.stdout + done.stderr
    assert done.returncode == 1 and "FullyQualifiedErrorId" not in text and "detail=" not in text, text
    return text


@windows
def test_bootstrap_names_every_missing_program_and_the_way_to_get_it(tmp_path):
    text = fresh(tmp_path, WRAPPER, "-Mode", "Bootstrap", "-DryRun", "-InstallRoot", tmp_path / "root")
    assert "missing=python312_amd64,node20 dry_run=true mutation=false" in text
    assert re.search(r"NEED 64-bit Python 3\.12: winget install", text) and re.search(r"NEED Node\.js 20 or newer: winget install", text)
    assert "HELP follow the NEED lines" in text and not (tmp_path / "root").exists()


@windows
@pytest.mark.parametrize("script, arguments, code, words", [
    (WRAPPER, ["-Mode", "Bootstrap", "-DryRun"], "V342W_LOCALAPPDATA_MISSING", "HELP log on as the normal Windows user, or pass -InstallRoot"),
    (INSTALLER, ["-Bootstrap", "-DryRun"], "V342_LOCALAPPDATA_MISSING", "log on as the normal Windows user, or pass -RuntimeRoot"),
    (INSTALLER, ["-DryRun", "-RuntimeRoot", "root", "-ManifestPath", "none.json"], "V342_MANIFEST_MISSING", "put the release zip and its .manifest.json next to"),
    (WRAPPER, ["-Mode", "Verify", "-InstallRoot", "root", "-WorkerConfig", "w.toml"], "V342W_NOT_INSTALLED", "HELP there is no runtime in the install folder"),
    (WRAPPER, ["-Mode", "Install", "-DryRun", "-InstallRoot", "root"], "V342W_BACKUP_DIR_REQUIRED", "HELP pass -BackupDir"),
    (WRAPPER, ["-Mode", "Verify", "-InstallRoot", "root", "-TaskName", "bad name"], "V342W_TASK_NAME_INVALID", ""),
])
def test_every_early_failure_is_one_code_and_plain_words(tmp_path, script, arguments, code, words):
    (tmp_path / "w.toml").write_text("x=1")
    text = fresh(tmp_path, script, *arguments)
    assert code in text and words in text and not (tmp_path / "root").exists()


@windows
def test_installer_dry_run_never_installs(tmp_path):
    """-DryRun without -Bootstrap was accepted and then ignored: the script went on with the real installation."""
    source = INSTALLER.read_text("utf-8").replace("$manifest=_vpk;_anr $RuntimeRoot", "")
    (tmp_path / "config").mkdir()
    (tmp_path / "config/v342-publication-cadence.json").write_text('{"version":"9.9.9"}')
    (tmp_path / "i.ps1").write_text(source, "utf-8")
    done = subprocess.run([str(PS51), "-NoProfile", "-ExecutionPolicy", "Bypass", "-File", str(tmp_path / "i.ps1"), "-DryRun", "-RuntimeRoot", str(tmp_path / "root/V213Runtime")],
                          capture_output=True, text=True, stdin=subprocess.DEVNULL, timeout=600)
    assert done.returncode == 0 and "V342_INSTALL_VALIDATION = PASS" in done.stdout and "mutation=false" in done.stdout, done.stdout + done.stderr


@windows
def test_a_warning_on_stderr_does_not_end_the_release(tmp_path):
    step = re.search(r"(?ms)^function Invoke-Step\b.*?^}", (ROOT / "tools/golive/release.ps1").read_text("utf-8"))[0]
    (tmp_path / "w.py").write_text("import sys;sys.stderr.write('a warning\\n');sys.exit(int(sys.argv[1]))")
    (tmp_path / "s.ps1").write_text(f"$ErrorActionPreference='Stop';$DryRun=$false\n{step}\ntry{{foreach($rc in 0,3){{Invoke-Step \"s$rc\" '{sys.executable}' @('w.py',\"$rc\");\"passed $rc\"}}}}catch{{\"stopped $($_.Exception.Message)\"}}")
    out = subprocess.run([str(PS51), "-NoProfile", "-ExecutionPolicy", "Bypass", "-Command", "& ./s.ps1 2>&1 | % { \"$_\" }"], cwd=tmp_path, capture_output=True, text=True, stdin=subprocess.DEVNULL, timeout=300).stdout
    assert "passed 0" in out and "stopped s3 exit code 3" in out, out


def test_the_zip_carries_the_scripts_a_new_computer_needs():
    sys.path.insert(0, str(ROOT / "tools/golive"))
    import build_v342_package as build

    needed = ["README.md", "install-v342-runtime.ps1", *(f"tools/golive/{n}" for n in ("v342.ps1", "rollback.ps1", "kv_snapshot.py", "render_worker_config.py"))]
    assert all((ROOT / name).is_file() for name in needed) and not [name for name in needed if build.is_excluded(name)]
    assert build.is_excluded("tests/golive/run_l1.py") and build.is_excluded("tools/workflows/run_gemini_github_workflow.py")


def test_a_vendor_zip_that_is_not_the_lock_file_is_refused(tmp_path):
    """The zip of an older release carries the package versions that a security update replaced."""
    import hashlib
    import zipfile

    sys.path.insert(0, str(ROOT / "tools/golive"))
    import build_v342_package as build

    lock = {p: e for p, e in json.loads((ROOT / "cloud/package-lock.json").read_text("utf-8"))["packages"].items() if p}
    needed = {p: e["version"] for p, e in lock.items() if not e.get("optional")}
    optional = next(p for p, e in lock.items() if e.get("optional"))
    first, second = sorted(needed)[:2]
    cases = {"": needed, first: {**needed, first: "0.0.1"}, second: {p: v for p, v in needed.items() if p != second}, optional: {**needed, optional: "0.0.1"}}
    for n, (wrong, versions) in enumerate(cases.items()):
        files = {f"cloud/{p}/package.json": json.dumps({"version": v}).encode() for p, v in versions.items()}
        files |= {f"cloud/node_modules/x/{i}.js": b"//" for i in range(2400)}
        vendor = tmp_path / f"v{n}.zip"
        with zipfile.ZipFile(vendor, "w") as z:
            for name, data in files.items():
                z.writestr(name, data)
        rows = [{"path": k, "bytes": len(v), "sha256": hashlib.sha256(v).hexdigest(), "mode": "0644"} for k, v in files.items()]
        (tmp_path / f"v{n}.manifest.json").write_text(json.dumps({"schema": build.SCHEMA, "product_version": "0.0.1", "files": rows}))
        make = lambda: build.build(ROOT, "HEAD", vendor, build.sha256_file(vendor), tmp_path / f"out{n}")
        if wrong:
            with pytest.raises(build.BuildError, match="VENDOR_IS_NOT_THE_LOCK_FILE:" + re.escape(wrong) + "$"):
                make()
        else:
            make()


def test_the_task_wrapper_prints_the_result_line_of_every_cycle():
    """The filter lists first keys of the sorted JSON; the key actual_puts came later and hid every published result."""
    import ast
    import v342_cycle as cycle

    shown = re.search(r"-match '(\^\\\{.*?)'", (ROOT / "scripts/run_production_sealed_refresh.ps1").read_text("utf-8"))[1]
    results = [{ast.literal_eval(k) if isinstance(k, ast.Constant) else getattr(cycle, k.id) for k in node.value.keys}
               for node in ast.walk(ast.parse((ROOT / "scripts/v342_cycle.py").read_text("utf-8")))
               if isinstance(node, ast.Return) and isinstance(node.value, ast.Dict) and all(isinstance(k, (ast.Constant, ast.Name)) for k in node.value.keys)]
    results = [keys for keys in results if "publication_attempted" in keys]
    assert len(results) >= 3
    assert not [keys for keys in results if not re.match(shown, json.dumps(dict.fromkeys(keys, 1), sort_keys=True, separators=(",", ":")))]
