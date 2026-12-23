"""v19.5.0 owner R: retention may only delete this project's own old files."""
import ctypes
import json
import os
import random
import re
import sqlite3
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import global_universe as gu
import ranking_write_policy as carry
import retention

NOW = datetime(2026, 12, 23, 12, 30, tzinfo=timezone.utc)
DAY = 86400
HEX = "%032x"


def put(path, age_days=0.0, text="{}"):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, "utf-8")
    age(path, age_days)
    return path


def age(path, days):
    when = NOW.timestamp() - days * DAY
    os.utime(path, (when, when))


def runtime_at(path, age_days):
    put(path / "scripts/v342_cycle.py", age_days)
    put(path / "config/v342-publication-cadence.json", age_days)
    put(path / "data/v342-publication/run.log", age_days)
    return path


@pytest.fixture
def rt(tmp_path, monkeypatch):
    root = runtime_at(tmp_path / "InvestorIntelligence/V213Runtime", 0)
    (root / "data/cache").mkdir()
    (root.parent / "V342State").mkdir()
    monkeypatch.setattr(retention, "busy", lambda *a: "")
    monkeypatch.setattr(retention, "LOW_DISK_BYTES", 0)
    return root


def sweep(rt, **kw):
    lines = []
    freed = retention.run(rt, now=NOW, echo=lines.append, **{"apply": True, **kw})
    return freed, lines


def log(rt):
    return (rt / "data/v342-publication/run.log").read_text("utf-8")


def test_wrong_or_missing_root_deletes_nothing(rt, tmp_path):
    old = put(rt.parent / ("V342.trash." + HEX % 1) / "x", 9)
    for bad in (tmp_path / "absent", tmp_path, rt.parent, rt / "data"):
        assert retention.main(["--runtime-root", str(bad), "--apply"]) == 2
    (rt.parent / "V342State").rmdir()
    assert retention.main(["--runtime-root", str(rt), "--apply"]) == 2
    assert old.exists()


def test_dry_run_lists_and_deletes_nothing(rt):
    old = put(rt / "data/cache/v212_top20_report_public_latest.json", 30, "x" * 1000)
    freed, lines = sweep(rt, apply=False)
    assert freed == {"legacy": 1000} and old.exists() and str(old) in lines[0]
    assert "retention" not in log(rt) and not (rt / retention.STATE).exists()
    assert sweep(rt)[0] == {"legacy": 1000} and not old.exists()
    assert "\tretention\tOK\tmb=0\n" in log(rt)


def test_newest_complete_previous_runtime_stays(rt):
    home = rt.parent
    base = runtime_at(home / ("V342.previous." + HEX % 1), 0.5)
    older = runtime_at(home / ("V342.previous." + HEX % 2), 0.6)
    # a copy that lost its files is newer, but it cannot be rolled back to
    broken = put(home / ("V342.previous." + HEX % 3) / "scripts/v342_cycle.py", 3).parents[1]
    age(broken, 3)
    aside = runtime_at(home / ("V342.previous.rbaside." + HEX % 4), 0.1)
    freed, _ = sweep(rt)
    assert base.exists() and aside.exists() and not older.exists() and not broken.exists()
    assert not list(home.glob("V342.trash.*")) and freed["previous"] > 0
    # only broken copies left: none goes
    (base / "scripts/v342_cycle.py").unlink()
    sweep(rt)
    assert base.exists()


def test_the_newest_copy_of_another_version_stays_after_a_repair_or_second_release(rt):
    home, backups = rt.parent, rt.parent.with_name("InvestorIntelligence-Backups")
    version = lambda path, value: (path / "config/v342-publication-cadence.json").write_text(json.dumps({"version": value}))
    version(rt, "19.5.0")
    kept = {}
    for n, (days, value) in enumerate([(1, "19.5.0"), (13, "19.5.0"), (15, "19.5.0"), (20, "19.4.0"), (21, "19.4.0"), (40, "19.3.0")], 1):
        previous = runtime_at(home / ("V342.previous." + HEX % n), days)
        saved = runtime_at(backups / f"v{n}/runtime", days)
        put(backups / f"v{n}/BACKUP-COMPLETE.json", days, json.dumps({"schema": "V342_WRAPPER_BACKUP_V1"}))
        version(previous, value), version(saved, value)
        kept[n] = previous, saved.parent
    sweep(rt)
    # the second copy of a runtime needs no history; of the backups the last two weeks stay, and always one of another version
    assert {n: tuple(p.exists() for p in pair) for n, pair in kept.items()} == {
        1: (True, True), 2: (False, True), 3: (False, False), 4: (False, True), 5: (False, False), 6: (False, False)}


def test_rollback_base_and_foreign_folders_in_backups_stay(rt):
    home = rt.parent.with_name("InvestorIntelligence-Backups")
    done = json.dumps({"schema": "V342_WRAPPER_BACKUP_V1"})

    def backup(name, days):
        runtime_at(home / name / "runtime", days)
        return put(home / name / "BACKUP-COMPLETE.json", days, done).parent

    base, old = backup("v2", 40), backup("v1", 50)
    writing = put(home / "v3/quiesce/PRE-COMPLETE.json").parents[1]
    stale = put(home / "v0/quiesce/PRE-COMPLETE.json").parents[1]
    foreign = put(home / "photos/a.jpg", 400).parent
    age(writing, 0), age(stale, 60), age(foreign, 400)
    sweep(rt)
    assert [p.exists() for p in (base, writing, foreign, old, stale)] == [True, True, True, False, False]


@pytest.mark.skipif(os.name != "nt", reason="junctions are a Windows feature")
def test_links_are_never_followed(rt, tmp_path):
    import _winapi

    outside = put(tmp_path / "outside/keep.json", 99)
    trash = rt.parent / ("V342.trash." + HEX % 1)
    put(trash / "a/x", 9)
    _winapi.CreateJunction(str(outside.parent), str(trash / "a/link"))
    # a link in place of a listed entry, and one in place of a listed folder
    _winapi.CreateJunction(str(outside.parent), str(rt.parent / ("V342.trash." + HEX % 2)))
    (rt / "data/cache/news_radar").mkdir()
    _winapi.CreateJunction(str(outside.parent), str(rt / "data/cache/news_radar/http"))
    sweep(rt)
    assert outside.exists() and not trash.exists()
    assert (rt.parent / ("V342.trash." + HEX % 2)).is_junction()


def test_snapshots_keep_confirmed_and_pending_runs(rt):
    home = rt / "data/v342-snapshots"
    ids = [f"202611{d:02d}T000000Z-0123456789{d:02x}" for d in range(1, 41)]
    for n, run in enumerate(ids):
        put(home / run / "objects.json", 0, json.dumps({f"snapshot:{ids[1]}:k": "x"} if n == 2 else {}))
        age(home / run, 40 - n)
    (home / "not-a-run").mkdir()
    # an unreadable pointer means the run to protect is unknown
    put(home / carry.CONFIRMED_NAME, 0, "{")
    sweep(rt)
    assert len(list(home.glob("2026*"))) == 40
    put(home / carry.CONFIRMED_NAME, 0, json.dumps({"run_id": ids[2]}))
    put(home / carry.AMBIGUOUS_NAME, 0, json.dumps({"run_id": ids[4]}))
    sweep(rt)
    assert sorted(p.name for p in home.iterdir() if p.is_dir()) == sorted([ids[1], ids[2], ids[4], *ids[-30:], "not-a-run"])


def test_old_companyfacts_copy_goes_only_when_the_cache_has_a_newer_one(rt):
    old, only = (put(rt / f"data/cache/v3/companyfacts/CIK{c:010d}.json", 28) for c in (1, 2))
    put(rt.parent / "Cache/sec_companyfacts/ciks/CIK0000000001.json", 1)
    sweep(rt)
    assert not old.exists() and only.exists()


def test_every_class_spares_new_files_and_its_newest(tmp_path):
    rng = random.Random(195)
    for rule in retention.RULES:
        assert rule.keep or rule.days >= 1 or rule.key == "trash", rule
    for _ in range(300):
        keep, days, cap = rng.randrange(4), rng.choice([1, 2, 7]), rng.choice([2, 50, float("inf")])
        rule = retention.Rule("x", "r", "", r"f\d+", keep, days, cap, "")
        for p in tmp_path.iterdir():
            p.unlink()
        ages = {f"f{i}": rng.uniform(0, 12) for i in range(rng.randrange(9))}
        for name, days_old in ages.items():
            with (tmp_path / name).open("wb") as f:
                f.truncate(rng.randrange(3) * retention.MB)
            age(tmp_path / name, days_old)
        strict = rng.random() < 0.5
        gone = {p.name for p in retention.plan(rule, tmp_path, NOW.timestamp(), strict)}
        order = sorted(ages, key=ages.get)
        assert not gone & set(order[:keep])
        assert gone >= {n for n in order[keep:] if ages[n] > days}
        # a file under 24 hours old goes only for the size limit, and only behind a newer one
        assert all(ages[n] > 1 or (cap < 99 and n != order[0]) for n in gone)
        assert gone or not order or cap > 99 or sum((tmp_path / n).stat().st_size for n in order) <= cap * retention.MB or len(order) <= max(keep, 1)


def test_shared_user_folders_lose_only_our_names_and_only_for_the_real_install(rt, tmp_path, monkeypatch):
    user = tmp_path / "user"
    ours = [put(user / "tmp/rwc-ab12cd_x/f", 3), put(user / ".wrangler/logs/wrangler-2026-12-01.log", 9), put(user / "roaming/xdg.config/.wrangler/logs/wrangler-1.log", 9)]
    kept = [put(user / "tmp/tmpabcdefgh/f", 300), put(user / "tmp/sk-notes/f", 300), put(user / "tmp/kvr-ab12cd_y/f"), put(user / ".wrangler/config/default.toml", 300)]
    for p in ours + kept:
        age(p.parent, 0 if "kvr" in p.parent.name else 300)
    monkeypatch.setattr(retention.tempfile, "tempdir", str(user / "tmp"))
    monkeypatch.setattr(retention.Path, "home", classmethod(lambda cls: user))
    monkeypatch.setenv("APPDATA", str(user / "roaming"))
    monkeypatch.setenv("LOCALAPPDATA", str(user))
    sweep(rt)
    assert all(p.exists() for p in ours + kept)
    monkeypatch.setenv("LOCALAPPDATA", str(tmp_path))
    sweep(rt)
    assert not any(p.exists() for p in ours) and all(p.exists() for p in kept)


@pytest.mark.skipif(os.name != "nt", reason="NTFS compression")
def test_large_json_folders_are_marked_for_compression(rt):
    folder = rt / "data/cache/universe_prices/bars"
    folder.mkdir(parents=True)
    sweep(rt, apply=False)
    compressed = lambda p: bool(p.stat().st_file_attributes & 0x800)
    assert not compressed(folder)
    _, lines = sweep(rt)
    assert lines[-1].endswith("failed=0")
    # the collector's own atomic write lands compressed, and reads back the same
    retention.cp.atomic_write_json(folder / "A.json", {"bars": [1.5] * 50000})
    assert compressed(folder / "A.json") and json.loads((folder / "A.json").read_text("utf-8")) == {"bars": [1.5] * 50000}


def test_low_disk_space_is_stricter_and_warns(rt, monkeypatch):
    f = put(rt / "data/cache/free_sources" / (HEX % 5 + ".bin"), 5)
    sweep(rt)
    assert f.exists()
    monkeypatch.setattr(retention, "LOW_DISK_BYTES", 1 << 60)
    _, lines = sweep(rt, daily=True)
    assert not f.exists() and "WARNING low disk" in lines[0] and "\tretention\tLOW_DISK\t" in log(rt)


def test_runs_once_a_day(rt):
    sweep(rt, daily=True)
    f = put(rt / "data/cache/v21_public_snapshot_upload.json", 30)
    assert sweep(rt, daily=True)[0] == {} and f.exists()
    retention.run(rt, now=NOW + timedelta(days=1), apply=True, daily=True, echo=lambda _: None)
    assert not f.exists()


def test_a_run_that_was_cut_short_goes_on_next_time(rt):
    old = put(rt / "data/cache/v21_public_snapshot_upload.json", 30)
    sweep(rt, daily=True, seconds=-1)
    assert old.exists()
    sweep(rt, daily=True)
    assert not old.exists()


@pytest.mark.parametrize("error", [None, OSError, AttributeError])
def test_the_collector_calls_it_and_survives_its_failure(rt, monkeypatch, error):
    import v345_collect as collect

    put(rt / "scripts/v345_collect.py")
    monkeypatch.setattr(collect, "run_all", lambda *a, **k: {"results": [], "failed": 0})
    monkeypatch.setattr(collect, "_in_flight", lambda *a: True)
    for name in ("refresh_dynamic_pool", "heal_stale_caches", "refresh_revenue_consensus"):
        monkeypatch.setattr(collect, name, lambda *a, **k: "OK")
    monkeypatch.setattr(collect, "stale_lines", lambda *a: [])
    calls = []

    def fake(root, **kw):
        calls.append(kw)
        if error:
            raise error("x")
        return {"legacy": 5}

    monkeypatch.setattr(retention, "run", fake)
    assert collect.main(["--runtime-root", str(rt)]) == 0
    assert len(calls) == 1 and calls[0]["apply"] and calls[0]["daily"] and calls[0]["in_collector"] and calls[0]["seconds"] <= 900
    assert ("\tretention\tFAILED\t" in log(rt)) == bool(error)
    assert "\toffslot\tOK\tfailed=0" in log(rt)


def test_nothing_goes_while_a_publication_or_collector_runs(rt, monkeypatch):
    monkeypatch.undo()
    monkeypatch.setattr(retention, "LOW_DISK_BYTES", 0)
    old = put(rt / "data/cache/v21_public_snapshot_upload.json", 30)
    monkeypatch.setattr(retention, "mutex_busy", lambda name: False)
    monkeypatch.setattr(retention.cadence, "overlaps_slot", lambda now, minutes: True)
    assert sweep(rt)[0] == {} and "SKIPPED\tBUSY_PUBLICATION" in log(rt)
    monkeypatch.setattr(retention.cadence, "overlaps_slot", lambda now, minutes: False)
    state = put(rt / "data/v342-publication/cadence-state.json", 0.01)
    assert sweep(rt)[0] == {} and old.exists()
    state.unlink()
    monkeypatch.setattr(retention, "mutex_busy", lambda name: "OffslotCollect" in name)
    assert sweep(rt)[0] == {} and "BUSY_COLLECTOR" in log(rt) and old.exists()
    assert sweep(rt, in_collector=True)[0] and not old.exists()


@pytest.mark.skipif(os.name != "nt", reason="named mutexes are a Windows feature")
def test_mutex_probe_sees_another_holder():
    import subprocess

    name = f"Local\\ii-retention-test-{os.getpid()}"
    assert not retention.mutex_busy(name)
    hold = f"import ctypes,sys;k=ctypes.windll.kernel32;h=k.CreateMutexW(None,True,{name!r});print(h,flush=True);sys.stdin.read()"
    p = subprocess.Popen([sys.executable, "-c", hold], stdin=subprocess.PIPE, stdout=subprocess.PIPE)
    try:
        p.stdout.readline()
        assert retention.mutex_busy(name)
    finally:
        p.communicate()
    assert not retention.mutex_busy(name)


def pit(path, days=(1, 100, 1200), symbols=2000):
    con = gu.connect(path)
    con.execute("CREATE INDEX ix_fund_pit_scan ON fundamentals_pit(metric,filed_date,tier)")
    con.execute("CREATE INDEX ix_prices_day ON prices_daily(trade_date)")
    today = datetime.now(timezone.utc).date()
    con.executemany("INSERT INTO prices_daily(symbol,trade_date,close) VALUES(?,?,1)", [(f"S{s}", str(today - timedelta(days=d)), ) for d in days for s in range(symbols)])
    con.commit()
    con.close()
    return path


def test_compaction_keeps_every_row_that_can_be_read(tmp_path, monkeypatch):
    monkeypatch.setattr(retention, "COMPACT_MIN_BYTES", 0)
    db = pit(tmp_path / "global_pit.sqlite")
    statements = retention.DATABASES[0][3]
    want = sqlite3.connect(db).execute("SELECT * FROM prices_daily WHERE trade_date>date('now','-1110 days') ORDER BY 1,2").fetchall()
    freed, size = retention.compact(db, statements, 0, lambda: False)
    con = sqlite3.connect(db)
    assert freed > 0 and size == -(-db.stat().st_size // retention.MB) and len(want) == 4000
    assert con.execute("SELECT * FROM prices_daily ORDER BY 1,2").fetchall() == want
    assert con.execute("SELECT COUNT(*) FROM sqlite_master WHERE name IN('ix_fund_pit_scan','ix_prices_day')").fetchone() == (0,)
    con.close()
    assert [p.name for p in tmp_path.iterdir()] == ["global_pit.sqlite"]
    # not grown since: the file is left alone
    assert retention.compact(db, statements, size, lambda: False) == (0, size)


def test_compaction_never_loses_a_concurrent_write(tmp_path, monkeypatch):
    monkeypatch.setattr(retention, "COMPACT_MIN_BYTES", 0)
    db = pit(tmp_path / "global_pit.sqlite")
    fsync = os.fsync

    def write_then_sync(fd):
        with sqlite3.connect(db) as con:
            con.execute("INSERT INTO prices_daily(symbol,trade_date,close) VALUES('LATE','2026-12-23',7)")
        con.close()
        fsync(fd)

    monkeypatch.setattr(retention.os, "fsync", write_then_sync)
    assert retention.compact(db, (), 0, lambda: False) == (0, 0)
    con = sqlite3.connect(db)
    assert con.execute("SELECT close FROM prices_daily WHERE symbol='LATE'").fetchone() == (7,)
    con.close()
    # the deadline stops a rewrite without touching the original
    before = db.read_bytes()
    monkeypatch.setattr(retention.os, "fsync", fsync)
    with pytest.raises(sqlite3.OperationalError):
        big = pit(tmp_path / "big.sqlite", symbols=60000)
        retention.compact(big, (), 0, lambda: True)
    assert db.read_bytes() == before and sorted(p.name for p in tmp_path.iterdir()) == ["big.sqlite", "global_pit.sqlite"]


def test_no_code_reads_a_name_listed_as_unread():
    names = """v212_top20_report_public_latest v213_activation_bundle_upload v213_order_evidence v213_source_federation_latest
        v213_source_independence_latest v213_source_observation_cache v213_top20_report_public_latest v21_public_snapshot_upload
        top20_public_latest source_plan_public_latest revenue_guidance_release_checks freshness-watch taifex_options_eod_latest
        candidate_seed business_profiles .source-v1.json""".split()
    code = [p for pattern in ("scripts/*.py", "scripts/*.ps1", "*.ps1", "tools/golive/*", "cloud/src/**/*.ts") for p in ROOT.glob(pattern) if p.is_file() and p.name != "retention.py"]
    assert len(code) > 30
    for p in code:
        text = p.read_text("utf-8", "replace")
        assert not [n for n in names if n in text], p.name
        assert not re.search(r"""v21['"]?\s*[/,]\s*['"]?companyfacts""", text), p.name
