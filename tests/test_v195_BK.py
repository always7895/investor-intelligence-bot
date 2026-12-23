"""scripts/state_backup.py: a daily copy of what cannot be fetched again, and the way back."""
import json
import lzma
import os
import random
import re
import shutil
import sqlite3
import subprocess
import sys
import zipfile
from datetime import datetime, timedelta, timezone
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import global_universe as store
import state_backup as sb

NOW = datetime(2026, 12, 23, 14, 30, tzinfo=timezone.utc)
RUN = "20261223T090611Z-f226ccc12adf"
CFG = {"target": "unused", "keep_newest": 3, "keep_months": 12, "max_total_mb": 2048, "min_free_mb": 1}


def write(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(value if isinstance(value, str) else json.dumps(value), encoding="utf-8")


@pytest.fixture
def runtime(tmp_path):
    """A small install with every kind of state, plus files a backup must leave out."""
    root = tmp_path / "InvestorIntelligence" / "V213Runtime"
    write(root / "scripts/v342_cycle.py", "")
    shutil.copy2(ROOT / sb.CONFIG, (root / "config").mkdir() or root / sb.CONFIG)
    cache = root / "data/cache"
    write(cache / "active_pool.json", {"members": ["AXTI", "3081.TWO"]})
    write(cache / "active_pool_ledger.json", {"days": {"2026-12-22": {"members": ["AXTI"]}}})
    write(cache / "estimate_scorecard/ledger.jsonl", '{"t":"AMD","v":1.5}\n' * 50)
    write(cache / "nonsec_fundamentals/latest.json", {"payload": {"shards": {"KR": {}}}})
    write(cache / "nonsec_fundamentals/shards/KR.json", {"symbols": {"005930.KS": {"annualTotalRevenue": [1, 2]}}})
    write(cache / "kv-blob-ledger.json", {"a": 1.0})
    write(cache / "alphavantage-key.local.txt", "SECRET")
    write(cache / "universe_prices/bars/AXTI.json", [1])
    write(cache / "ranking-kv-write-budget.json.lock", "0")
    snaps = root / "data/v342-snapshots"
    write(snaps / ".ranking-last-good.json", {"run_id": RUN})
    write(snaps / RUN / "objects.json", {f"snapshot:{RUN}:v213:top20-report:latest": "{}"})
    write(snaps / "20261201T010000Z-000000000000/objects.json", {})
    write(root.parent / "V342State/put-ledger.json", {"day": "2026-12-23"})
    write(root.parent / "V342State/publication-enabled.json", {"enabled": True})
    rng = random.Random(195)
    con = store.connect(cache / "global_pit.sqlite")
    with con:
        con.executemany(
            "INSERT INTO fundamentals_pit VALUES(?,?,?,?,?,?,?,?,?)",
            [(f"S{n:05d}.KS", "annualTotalRevenue", "2025-12-31", "2026-03-31", f"2026-12-0{n % 9 + 1}T00:00:00Z",
              rng.uniform(-1e12, 1e12) * 10 ** rng.randint(-12, 0), rng.choice(["KRW", None, "幣"]), 2, "nonsec-timeseries-lag")
             for n in range(12_001)])
        con.execute("INSERT INTO fx_daily VALUES('KRW','2026-12-23',0.000681234567,'ecb')")
        con.execute("INSERT INTO filings_cursor VALUES('S00001.KS','kr-opendart',NULL,'2026-12-23T07:20:36Z',NULL)")
        con.executemany("INSERT INTO prices_daily(symbol,trade_date,close) VALUES('AXTI',?,10.5)", [("2026-12-08",), ("2026-12-09",), ("2026-12-22",)])
    store.close_safely(con)
    return root


def rows(root, table):
    con = sqlite3.connect(root / sb.DB)
    try:
        return con.execute(f"SELECT * FROM {table}").fetchall()
    finally:
        con.close()


def state(root):
    """Every byte a backup promises to bring back."""
    files = {str(p.relative_to(root.parent)): (p.read_bytes(), p.stat().st_mtime_ns) for k in sb.KEEP for p in sb.find(root, k)}
    return files, {t: rows(root, t) for t in ("fundamentals_pit", "fx_daily", "filings_cursor", "symbol_terminal")}


def test_backup_and_restore_after_total_loss_is_identical(runtime, tmp_path):
    before = state(runtime)
    path, doc = sb.backup(runtime, tmp_path / "second", CFG, now=NOW)
    assert path.name == "state-20261223T143000Z.zip" and doc["rows"]["fundamentals_pit"] == 12_001
    assert [p.name for p in path.parent.iterdir()] == [path.name]
    names = zipfile.ZipFile(path).namelist()
    for left_out in ("alphavantage", "bars", ".lock", "publication-enabled", "20261201T010000Z"):
        assert not [n for n in names if left_out in n]

    shutil.rmtree(runtime / "data")
    shutil.rmtree(runtime.parent / "V342State")
    dry = sb.restore(runtime, path, echo=lambda _: None)
    assert set(dry.values()) == {"MISSING RESTORE", "MISSING REBUILD"}
    assert not (runtime / "data").exists() and not (runtime.parent / "V342State").exists()

    sb.restore(runtime, path, apply=True, echo=lambda _: None)
    assert state(runtime) == before
    assert [r[1] for r in rows(runtime, "prices_daily")] == ["2026-12-09", "2026-12-22"]  # the last two weeks; the rest is in the weekly copy
    con = store.connect(runtime / sb.DB)
    assert con.execute("PRAGMA journal_mode").fetchone() == ("wal",) and con.execute("PRAGMA integrity_check").fetchone() == ("ok",)
    store.close_safely(con)
    again = sb.restore(runtime, path, apply=True, echo=lambda _: None)
    assert set(again.values()) == {"SAME KEEP", "PRESENT ADD_MISSING_ROWS"} and state(runtime) == before


def test_restore_keeps_newer_state_and_replaces_only_damage(runtime, tmp_path):
    path, _ = sb.backup(runtime, tmp_path / "second", CFG, now=NOW)
    ledger, shard = runtime / "data/cache/active_pool_ledger.json", runtime / "data/cache/nonsec_fundamentals/shards/KR.json"
    good, newer = shard.read_bytes(), {"days": {"2026-12-22": {}, "2026-12-23": {}}}
    write(ledger, newer)
    shard.write_bytes(b"\0" * len(good))  # what a power cut leaves behind
    con = store.connect(runtime / sb.DB)
    with con:
        con.execute("DELETE FROM fundamentals_pit WHERE symbol<'S00100.KS'")
        con.execute("UPDATE filings_cursor SET last_checked_utc='2026-12-24T00:00:00Z'")
    store.close_safely(con)

    sb.restore(runtime, path, apply=True, now=NOW, echo=lambda _: None)
    assert json.loads(ledger.read_text()) == newer and shard.read_bytes() == good
    assert (runtime / sb.ASIDE / "20261223T143000Z/data/cache/nonsec_fundamentals/shards/KR.json").read_bytes() == b"\0" * len(good)
    assert len(rows(runtime, "fundamentals_pit")) == 12_001 and len(rows(runtime, "prices_daily")) == 3
    assert rows(runtime, "filings_cursor")[0][3] == "2026-12-24T00:00:00Z"
    sb.restore(runtime, path, apply=True, overwrite=True, now=NOW + timedelta(seconds=1), echo=lambda _: None)
    assert json.loads(ledger.read_text()) == {"days": {"2026-12-22": {"members": ["AXTI"]}}}


def test_damaged_database_is_set_aside_with_its_log_and_rebuilt(runtime, tmp_path):
    before = state(runtime)
    path, _ = sb.backup(runtime, tmp_path / "second", CFG, now=NOW)
    db = runtime / sb.DB
    raw = bytearray(db.read_bytes())
    raw[4096:40960] = bytes(36864)
    db.write_bytes(raw)
    Path(f"{db}-wal").write_bytes(b"old log")
    sb.restore(runtime, path, apply=True, now=NOW, echo=lambda _: None)
    assert state(runtime) == before
    aside = runtime / sb.ASIDE / "20261223T143000Z/data/cache"
    assert (aside / "global_pit.sqlite").read_bytes() == raw and (aside / "global_pit.sqlite-wal").exists()


@pytest.mark.parametrize("step", [1, 4, 5, 6, 7])  # second member, fsync, verify, rename, prune
def test_power_cut_at_any_step_leaves_a_whole_backup_and_no_false_one(runtime, tmp_path, step):
    """Kill the process at each file operation in turn: every state-*.zip that exists still verifies."""
    target = tmp_path / "second"
    first, _ = sb.backup(runtime, target, CFG, now=NOW - timedelta(days=1))
    code = f"""
import os, sys
sys.path.insert(0, {str(ROOT / 'scripts')!r})
import state_backup as sb, lzma
from datetime import datetime, timezone
from pathlib import Path
left = [{step}]
def cut(fn):
    def wrapped(*a, **k):
        if left[0] == 0: os._exit(9)
        left[0] -= 1
        return fn(*a, **k)
    return wrapped
sb.Writer.add = cut(sb.Writer.add) if {step} < 4 else sb.Writer.add
if {step} >= 4:
    left[0] -= 4
    os.fsync, sb.verify, os.replace, sb.prune = map(cut, (os.fsync, sb.verify, os.replace, sb.prune))
sb.backup(Path({str(runtime)!r}), Path({str(target)!r}), {CFG!r}, now=datetime(2026, 12, 23, 14, 30, tzinfo=timezone.utc))
"""
    assert subprocess.run([sys.executable, "-B", "-c", code], check=False).returncode == 9
    found = sb.archives(target)
    assert first in found and len(found) == (2 if step == 7 else 1)
    assert all(sb.verify(p)["schema"] == sb.SCHEMA for p in found)
    path, _ = sb.backup(runtime, target, CFG, now=NOW + timedelta(minutes=1))
    assert {p.name for p in target.iterdir()} == {p.name for p in [*found, path]}


def test_any_changed_or_cut_byte_is_found(runtime, tmp_path):
    path, _ = sb.backup(runtime, tmp_path / "second", CFG, now=NOW)
    raw = path.read_bytes()
    rng = random.Random(5)
    with zipfile.ZipFile(path) as z:  # payload bytes; the zip's own unused header fields prove nothing
        spans = [(i.header_offset + 30 + len(i.filename.encode()) + 40, i.compress_size - 40) for i in z.infolist() if i.compress_size > 400]
    for _ in range(25):
        start, size = rng.choice(spans)
        at = start + rng.randrange(size)
        path.write_bytes(raw[:at] + bytes([raw[at] ^ (1 << rng.randrange(8))]) + raw[at + 1:])
        with pytest.raises(sb.Refused):
            sb.verify(path)
        path.write_bytes(raw[:rng.randrange(len(raw))])
        with pytest.raises(sb.Refused):
            sb.restore(runtime, path, apply=True, echo=lambda _: None)


@pytest.mark.parametrize("harm,code", [
    (lambda r: (r / "data/cache/nonsec_fundamentals/shards/KR.json").write_bytes(b"\0" * 80), "DAMAGED_KR.json"),
    (lambda r: (r / "data/cache/estimate_scorecard/ledger.jsonl").unlink(), "SHRUNK_*.json*"),
    (lambda r: (r / "data/cache/global_pit.sqlite").unlink(), "NO_DATABASE"),
    (lambda r: (r / "data/cache/global_pit.sqlite").write_bytes(b"\0" * 9000), None),
    (lambda r: [(c := store.connect(r / sb.DB)), c.execute("DELETE FROM fundamentals_pit WHERE symbol>'S05'"), c.commit(), c.close()], "SHRUNK_fundamentals_pit"),
])
def test_a_damaged_runtime_never_pushes_out_good_backups(runtime, tmp_path, harm, code):
    path, _ = sb.backup(runtime, tmp_path / "second", CFG, now=NOW - timedelta(days=1))
    harm(runtime)
    with pytest.raises((sb.Refused, sqlite3.Error), match=re.escape(code) if code else None):
        sb.backup(runtime, path.parent, CFG, now=NOW)
    assert [p.name for p in path.parent.iterdir()] == [path.name]


def test_shrink_can_be_accepted_and_a_writer_or_deadline_discards_the_copy(runtime, tmp_path, monkeypatch):
    target = tmp_path / "second"
    sb.backup(runtime, target, CFG, now=NOW - timedelta(days=2))
    (runtime / "data/cache/estimate_scorecard/ledger.jsonl").unlink()
    sb.backup(runtime, target, CFG, now=NOW - timedelta(days=1), accept_shrink=True)

    real = sb.table_chunks
    def writes_meanwhile(con, table, seen, since):
        other = store.connect(runtime / sb.DB)
        with other:
            other.execute("INSERT OR REPLACE INTO fx_daily VALUES('JPY','2026-12-23',0.0064,'ecb')")
        other.close()
        yield from real(con, table, seen, since)
    monkeypatch.setattr(sb, "table_chunks", writes_meanwhile)
    with pytest.raises(sb.Refused, match="CHANGED_MEANWHILE"):
        sb.backup(runtime, target, CFG, now=NOW)
    monkeypatch.setattr(sb, "table_chunks", real)
    with pytest.raises(sb.Refused, match="DEADLINE"):
        sb.backup(runtime, target, CFG, now=NOW, seconds=0)
    with pytest.raises(sb.Refused, match="LOW_DISK"):
        sb.backup(runtime, target, {**CFG, "min_free_mb": 1 << 40}, now=NOW)
    assert len(list(target.iterdir())) == 2


def test_pruning_keeps_newest_three_and_one_per_month_within_the_size_limit(tmp_path):
    (tmp_path / "holiday.zip").write_bytes(b"mine")
    day = datetime(2025, 9, 1, 14, 30, tzinfo=timezone.utc)
    while day <= NOW:
        (tmp_path / day.strftime("state-%Y%m%dT%H%M%SZ.zip")).write_bytes(b"x" * 1000)
        sb.prune(tmp_path, CFG)
        day += timedelta(days=1)
    dates = [p.name[6:14] for p in sb.archives(tmp_path)]
    assert dates[:3] == ["20261223", "20261222", "20261221"]
    assert dates[3:] == ["20261130", "20261031", "20260930", "20260831", "20260731", "20260630", "20260531", "20260430", "20260331", "20260228", "20260131"]
    big = tmp_path / "state-20261224T143000Z.zip"
    big.write_bytes(b"x" * (2 << 20))
    sb.prune(tmp_path, {**CFG, "max_total_mb": 1})
    assert sb.archives(tmp_path) == [big] and (tmp_path / "holiday.zip").exists()


@pytest.mark.parametrize("name", [
    "runtime/../../evil.json", "runtime/scripts/v342_cycle.py", "runtime/data/cache/estimate_scorecard/a/b.json", "other/x.json",
    "runtime/C:/x.json", "install/V342State/publication-enabled.json", "runtime/data\\cache\\active_pool.json",
    "runtime/data/v342-snapshots/../objects.json"])
def test_a_forged_member_name_cannot_leave_its_place(runtime, name):
    with pytest.raises((sb.Refused, ValueError)):
        sb.destination(runtime, name)


def test_every_saved_file_has_an_allowed_way_back(runtime):
    for keep in sb.KEEP:
        base = runtime if keep.root == "runtime" else runtime.parent
        for path in sb.find(runtime, keep):
            assert sb.destination(runtime, f"{keep.root}/{path.relative_to(base).as_posix()}") == path


def test_daily_run_once_a_day_only_for_production_and_logs(runtime, tmp_path, monkeypatch):
    log = lambda: [l.split("\t")[1:] for l in (runtime / "data/v342-publication/run.log").read_text().splitlines()]
    target = tmp_path / "second"
    cfg = {**json.loads((ROOT / sb.CONFIG).read_text()), "target": str(target), "min_free_mb": 1}
    write(runtime / sb.CONFIG, cfg)
    assert sb.run_daily(runtime, 600, NOW) == "SKIPPED_NOT_PRODUCTION" and not target.exists()
    monkeypatch.setenv("LOCALAPPDATA", str(tmp_path))
    assert sb.run_daily(runtime, 600, NOW.replace(hour=16, minute=58)) == "SKIPPED_PUBLICATION"
    assert sb.run_daily(runtime, 600, NOW).startswith("OK_mb=0")
    assert sb.run_daily(runtime, 600, NOW) == "SKIPPED_NOT_DUE"
    (runtime / sb.DB).unlink()
    assert sb.run_daily(runtime, 600, NOW + timedelta(days=1)) == "FAILED_NO_DATABASE"
    assert [l[:2] for l in log()] == [["backup", "SKIPPED"], ["backup", "OK"], ["backup", "FAILED"]]
    write(runtime / sb.CONFIG, {**cfg, "target": "Q:\\nowhere"})
    if os.name == "nt" and not Path("Q:/").exists():
        assert sb.run_daily(runtime, 600, NOW) == "SKIPPED_NO_SECOND_DRIVE"


@pytest.mark.skipif(os.name != "nt", reason="named mutexes")
def test_a_held_mutex_refuses(tmp_path):
    name = "Local\\II_state_backup_test_" + tmp_path.name
    code = f"import sys;sys.path.insert(0,{str(ROOT / 'scripts')!r});import state_backup as s\nwith s.hold([{name!r}]):print('held',flush=True);input()"
    child = subprocess.Popen([sys.executable, "-B", "-c", code], stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True)
    try:
        assert child.stdout.readline().strip() == "held"
        with pytest.raises(sb.Refused, match="BUSY"), sb.hold([name]):
            pass
    finally:
        child.communicate("\n")
    with sb.hold([name]):
        pass


def test_command_line_round_trip(runtime, tmp_path, capsys):
    write(runtime / sb.CONFIG, {**CFG, "target": str(tmp_path / "second")})
    base = ["--runtime-root", str(runtime)]
    assert sb.main(["restore", *base]) == 2 and "NO_BACKUP" in capsys.readouterr().err
    assert [sb.main([job, *base]) for job in ("backup", "list", "verify", "restore")] == [0, 0, 0, 0]
    assert "Dry run" in capsys.readouterr().out
    member = zipfile.ZipFile(sb.archives(tmp_path / "second")[0]).read("runtime/data/cache/active_pool.json.xz")
    assert json.loads(lzma.decompress(member)) == {"members": ["AXTI", "3081.TWO"]}


def test_a_backup_from_the_future_is_never_the_newest_and_a_log_line_discards_nothing(runtime, tmp_path, monkeypatch):
    target = tmp_path / "second"
    ahead, _ = sb.backup(runtime, target, CFG, now=NOW + timedelta(days=366))
    real = sb.table_chunks

    def publisher_logs(con, table, seen, since):
        with (runtime / "data/v342-publication/run.log").open("a") as f:
            f.write("line\n")
        yield from real(con, table, seen, since)

    write(runtime / "data/v342-publication/run.log", "first\n")
    monkeypatch.setattr(sb, "table_chunks", publisher_logs)
    today, _ = sb.backup(runtime, target, CFG, now=NOW)
    assert ahead.exists() and sb.archives(target, NOW) == [today]
    assert sb.archives(target, NOW + timedelta(days=366)) == [ahead, today]
