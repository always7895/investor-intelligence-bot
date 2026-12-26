"""The bot heals without a person: a damaged database or evaluation cache, and one run with a wrong clock."""
import json
import os
import random
import shutil
import sqlite3
import ssl
import subprocess
import sys
import urllib.error
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / "scripts"), str(ROOT / "tests")]
import dynamic_pool
import global_universe as store
import retention
import state_backup as sb
import v345_collect as collect
import test_v195_CH as chaos
import v342_cycle

NOW = datetime(2026, 12, 23, 14, 30, tzinfo=timezone.utc)
TABLES = ("fundamentals_pit", "fx_daily", "filings_cursor", "symbol_terminal", "prices_daily")
WINDOWS = pytest.mark.skipif(os.name != "nt", reason="Windows file locks")


def write(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value), "utf-8")


def rows(path):
    con = sqlite3.connect(f"file:{path.as_posix()}?mode=ro", uri=True)
    try:
        return {t: con.execute(f"SELECT * FROM {t} ORDER BY 1,2").fetchall() for t in TABLES}
    finally:
        con.close()


def fill(root, last_day, days, seed=195):
    """`days` days of prices for 60 companies up to last_day, and one filing a day for each."""
    rng = random.Random(seed)
    con = store.connect(root / sb.DB)
    names, price, filed, fx = [f"{n:06d}.KS" for n in range(60)], [], [], []
    for back in range(days, -1, -1):
        day = last_day - timedelta(days=back)
        price += [{"symbol": s, "trade_date": str(day), "open": 9.0, "high": 12.0, "low": 8.0, "close": rng.uniform(9, 11), "adj_close": 10.0, "volume": 5e5, "ccy": "KRW"} for s in names]
        filed += [{"symbol": s, "metric": "quarterlyTotalRevenue", "period_end": str(day), "filed_date": str(day), "observed_at_utc": f"{day}T01:00:00Z",
                   "value": rng.uniform(1e9, 1e12), "ccy": "KRW", "tier": 2, "source_id": "nonsec-timeseries-lag"} for s in names]
        fx.append({"ccy": "KRW", "rate_date": str(day), "usd_per_unit": rng.uniform(6e-4, 7e-4), "source": "ecb"})
    store.upsert_prices(con, price)
    store.upsert_fundamentals(con, filed, [(s, "kr", str(last_day), f"{last_day}T01:00:00Z", None) for s in names])
    store.upsert_fx_daily(con, fx)
    store.close_safely(con)


@pytest.fixture(scope="module")
def _seed_templates(tmp_path_factory):
    """Build the 60-company live DB and weekly+daily backup once per module; each test copies isolated files."""
    base = tmp_path_factory.mktemp("heal_seed")
    live_tpl = base / "live" / "InvestorIntelligence" / "V213Runtime"
    (live_tpl / "scripts").mkdir(parents=True)
    write(live_tpl / "data/cache/active_pool.json", {"members": []})
    fill(live_tpl, date(2026, 12, 16), 40)
    con = store.connect(live_tpl / sb.DB)
    with con:
        con.execute("DELETE FROM pit_rev WHERE symbol>'000010.KS'")
    con.close()
    live_bytes = (live_tpl / sb.DB).read_bytes()

    week_base = base / "week"
    week_tpl = week_base / "InvestorIntelligence" / "V213Runtime"
    shutil.copytree(live_tpl, week_tpl)
    write(week_tpl / sb.CONFIG, {"schema": "x", "target": str(week_base / "second"), "keep_newest": 3, "keep_months": 12, "max_total_mb": 2048, "min_free_mb": 1})
    prev_la = os.environ.get("LOCALAPPDATA")
    prev_mx = sb.OPERATION_MUTEXES
    os.environ["LOCALAPPDATA"] = str(week_base)
    sb.OPERATION_MUTEXES = ("Local\\II_HEAL_SEED_" + week_base.name,)
    try:
        assert sb.run_daily(week_tpl, 600, NOW - timedelta(days=7), full=True).startswith("OK_mb=")
        fill(week_tpl, date(2026, 12, 22), 5, seed=7)
        assert sb.run_daily(week_tpl, 600, NOW - timedelta(days=1)).startswith("OK_mb=")
    finally:
        sb.OPERATION_MUTEXES = prev_mx
        if prev_la is None:
            os.environ.pop("LOCALAPPDATA", None)
        else:
            os.environ["LOCALAPPDATA"] = prev_la
    return live_tpl, live_bytes, week_tpl, week_base / "second"


_WEEK_CACHE = {}


@pytest.fixture
def live(tmp_path, monkeypatch, _seed_templates):
    """A production install as far as state_backup can tell, with its backup folder in tmp_path/second."""
    live_tpl, live_bytes, week_tpl, week_second = _seed_templates
    root = tmp_path / "InvestorIntelligence" / "V213Runtime"
    shutil.copytree(live_tpl, root)
    write(root / sb.CONFIG, {"schema": "x", "target": str(tmp_path / "second"), "keep_newest": 3, "keep_months": 12, "max_total_mb": 2048, "min_free_mb": 1})
    monkeypatch.setenv("LOCALAPPDATA", str(tmp_path))
    monkeypatch.setattr(sb, "OPERATION_MUTEXES", ("Local\\II_HEAL_" + tmp_path.name,))
    _WEEK_CACHE[str(root)] = (live_bytes, week_tpl, week_second)
    return root


def log(root, phase="pit_repair"):
    path = root / "data/v342-publication/run.log"
    return [line.split("\t")[2:] for line in path.read_text("utf-8").splitlines() if line.split("\t")[1] == phase] if path.is_file() else []


def week(root):
    """Weekly copy of the 16th, six more days, daily backup of the 22nd, and prices of the 23rd that only the live database has."""
    cached = _WEEK_CACHE.get(str(root))
    if cached and (root / sb.DB).is_file() and (root / sb.DB).read_bytes() == cached[0]:
        _, week_tpl, week_second = cached
        shutil.copy2(week_tpl / sb.DB, root / sb.DB)
        for tail in ("-wal", "-shm"):
            p_src = Path(str(week_tpl / sb.DB) + tail)
            p_dst = Path(str(root / sb.DB) + tail)
            if p_src.is_file():
                shutil.copy2(p_src, p_dst)
            else:
                p_dst.unlink(missing_ok=True)
        dst_second = root.parents[1] / "second"
        if dst_second.exists():
            shutil.rmtree(dst_second)
        shutil.copytree(week_second, dst_second)
        log_src = week_tpl / "data/v342-publication/run.log"
        if log_src.is_file():
            log_dst = root / "data/v342-publication/run.log"
            log_dst.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(log_src, log_dst)
        return
    assert sb.run_daily(root, 600, NOW - timedelta(days=7), full=True).startswith("OK_mb=")
    fill(root, date(2026, 12, 22), 5, seed=7)
    assert sb.run_daily(root, 600, NOW - timedelta(days=1)).startswith("OK_mb=")


DAMAGE = {
    "middle": lambda raw: raw[: len(raw) // 2 // 4096 * 4096] + b"\xa5" * 40960 + raw[len(raw) // 2 // 4096 * 4096 + 40960:],
    "cut": lambda raw: raw[: len(raw) // 2],
    "header": lambda raw: bytes(4096) + raw[4096:],
    "nul": lambda raw: bytes(len(raw)),
    "no text": lambda raw: raw[: (i := raw.index(b"CREATE TABLE") + 8)] + b"\xff\xfe" * 8 + raw[i + 16:],
}


@WINDOWS
@pytest.mark.parametrize("how", DAMAGE)
def test_a_damaged_database_comes_back_whole(live, how):
    week(live)
    path = live / sb.DB
    want = rows(path)
    path.write_bytes(bad := DAMAGE[how](path.read_bytes()))
    assert sb.probe(live) or how == "middle"
    assert sb.repair(live, "test", 900, NOW)
    assert rows(path) == want and sb.probe(live) == ""
    assert (live / sb.DAMAGED / "20261223T143000Z/global_pit.sqlite").read_bytes() == bad
    con = store.connect(path)
    assert con.execute("PRAGMA journal_mode").fetchone() == ("wal",) and con.execute("SELECT min(n) FROM pit_rev").fetchone()[0] > 1.7e9
    con.close()
    assert [s for s, *_ in log(live)] == ["SUSPECT", "CONFIRMED", "COPY", "BARS", "OK"] and log(live)[-1][1].endswith(".old_file=20261223T143000Z")
    path.write_bytes(bad)
    assert not sb.repair(live, "test", 900, NOW + timedelta(hours=3)) and log(live)[-1] == ["REFUSED", "DONE_TODAY"]
    assert sb.repair(live, "test", 900, NOW + timedelta(days=1)) and rows(path) == want


@WINDOWS
@pytest.mark.parametrize("how", [*DAMAGE, "other file"])
def test_a_damaged_full_copy_gives_way_to_the_daily_backup(live, how):
    """No database and a copy that cannot even be opened: the collectors would start an empty database, and nothing would repair it later."""
    week(live)
    full, path = live.parents[1] / "second" / sb.FULL, live / sb.DB
    raw, want = full.read_bytes(), rows(path)["fundamentals_pit"]
    full.write_bytes(DAMAGE[how](raw) if how in DAMAGE else b"this is no database. " * 999)
    path.unlink()
    assert sb.repair(live, "MISSING", 900, NOW), log(live)
    assert rows(path)["fundamentals_pit"] == want and not full.exists() and sb.probe(live) == ""


def test_the_damaged_file_stays_for_seven_days(live):
    rule, = [r for r in retention.RULES if r.folder == sb.DAMAGED]
    for days in (8, 6):
        (folder := live / sb.DAMAGED / (NOW - timedelta(days=days)).strftime("%Y%m%dT%H%M%SZ")).mkdir(parents=True)
        os.utime(folder, ((NOW - timedelta(days=days)).timestamp(),) * 2)
    assert [p.name for p in retention.plan(rule, live, NOW.timestamp())] == ["20261215T143000Z"]


@WINDOWS
def test_without_a_full_copy_the_daily_backup_rebuilds_it(live):
    week(live)
    want = rows(live / sb.DB)
    full = live.parents[1] / "second" / sb.FULL
    full.write_bytes(DAMAGE["middle"](full.read_bytes()))  # the copy on the other disk is damaged too
    (live / sb.DB).unlink()
    assert sb.probe(live) == "MISSING" and sb.repair(live, "test", 900, NOW)
    (live / sb.DB).unlink()  # and once more, now without any copy
    assert sb.repair(live, "test", 900, NOW + timedelta(days=1))
    got = rows(live / sb.DB)
    assert all(got[t] == want[t] for t in TABLES[:4]) and got["prices_daily"] == [r for r in want["prices_daily"] if r[1] >= "2026-12-08"]
    assert not full.exists() and ["COPY_FAILED", "COPY_DAMAGED"] in log(live)
    for backup in sb.archives(full.parent):
        backup.write_bytes(b"x")
    (live / sb.DB).write_bytes(b"\0" * 9000)
    assert not sb.repair(live, "test", 900, NOW + timedelta(days=2)) and log(live)[-1] == ["REFUSED", "NO_USABLE_COPY"]


@WINDOWS
def test_a_healthy_database_is_never_replaced(live, monkeypatch):
    """Whatever the hint says: healthy, locked, unreadable for lack of time, or healthy again before the swap."""
    week(live)
    path = live / sb.DB
    raw = path.read_bytes()
    kept = lambda: path.read_bytes() == raw and not (live / sb.DAMAGED).exists()
    assert not sb.repair(live, "wrong hint", 900, NOW) and kept() and log(live)[-1] == ["REFUSED", "HEALTHY"]
    orig_connect = store.connect
    def fast_ro_connect(p, *, readonly=False):
        if not readonly:
            return orig_connect(p, readonly=False)
        c = sqlite3.connect(f"file:{Path(p).resolve().as_posix()}?mode=ro", uri=True, timeout=0.05)
        c.execute("PRAGMA busy_timeout=50")
        return c
    monkeypatch.setattr(store, "connect", fast_ro_connect)
    holder = sqlite3.connect(path, isolation_level=None)
    holder.execute("PRAGMA locking_mode=EXCLUSIVE")
    holder.execute("BEGIN EXCLUSIVE")
    holder.execute("DELETE FROM fx_daily")
    assert sb.probe(live) == ""
    assert not sb.repair(live, "locked", 900, NOW) and log(live)[-1] == ["REFUSED", "UNREADABLE"]
    holder.execute("ROLLBACK")
    holder.close()
    monkeypatch.setattr(store, "connect", orig_connect)
    monkeypatch.setattr(sb, "REPAIR_SECONDS", -1)
    assert not sb.repair(live, "no time", -1, NOW) and log(live)[-1] == ["REFUSED", "UNREADABLE"] and kept()

    path.write_bytes(DAMAGE["cut"](raw))
    build = sb.build_database
    monkeypatch.setattr(sb, "build_database", lambda *a, **k: [build(*a, **k), path.write_bytes(raw)][0])
    assert not sb.repair(live, "somebody else repaired it", 900, NOW) and kept() and log(live)[-1] == ["REFUSED", "CHANGED_MEANWHILE"]


def test_a_missing_database_comes_back_in_the_hour_of_a_slot_once_the_publication_is_done(live):
    """Refused there, the collectors would start an empty database, and no later run would see that it is missing."""
    week(live)
    want = rows(live / sb.DB)
    (live / sb.DB).unlink()
    at = NOW.replace(hour=17, minute=20)
    assert not sb.repair(live, "MISSING", 1500, at) and log(live)[-1] == ["REFUSED", "PUBLICATION"]
    with (live / "data/v342-publication/run.log").open("a", encoding="utf-8") as f:
        f.write("2026-12-23T17:04:59Z\tcycle\tOK\tPUBLISHED_READBACK_CONFIRMED\n")
    assert sb.repair(live, "MISSING", 1500, at) and rows(live / sb.DB) == want


@pytest.mark.parametrize("where", ["database", "full copy"])
def test_an_index_that_no_longer_fits_its_table_is_built_again(live, where):
    week(live)
    path = live / sb.DB if where == "database" else live.parents[1] / "second" / sb.FULL
    want, age = rows(live / sb.DB), path.stat().st_mtime_ns
    def edit(*statements):
        con = sqlite3.connect(path)
        con.execute("PRAGMA writable_schema=ON")
        for sql, values in statements:
            con.execute(sql, values)
        con.commit()
        con.close()
    con = sqlite3.connect(path)
    saved = con.execute("SELECT * FROM sqlite_master WHERE name='ix_fund_filed'").fetchone()
    con.close()
    edit(("DELETE FROM sqlite_master WHERE name='ix_fund_filed'", ()))
    edit(("UPDATE fundamentals_pit SET filed_date='2026-01-02' WHERE symbol='000003.KS'", ()))
    edit(("INSERT INTO sqlite_master VALUES(?,?,?,?,?)", saved))
    os.utime(path, ns=(age, age))
    sound = lambda check: sqlite3.connect(path).execute(f"PRAGMA {check}").fetchone()[0] == "ok"
    assert sound("quick_check") and not sound("integrity_check") and sb.probe(live) == ""
    if where == "full copy":  # it was made before anybody knew of the damage, and is needed now
        path = live / sb.DB
        path.unlink()
        assert sb.repair(live, "MISSING", 900, NOW) and not [x for x in log(live) if x[0] == "COPY_FAILED"]
    else:
        for old in live.parents[1].glob("second/*"):
            old.unlink()  # this repair needs no copy
        assert not sb.repair(live, "step", 900, NOW) and log(live)[-1] == ["REFUSED", "REINDEXED"]
    assert sound("integrity_check") and {k: v for k, v in rows(path).items() if k != "fundamentals_pit"} == {k: v for k, v in want.items() if k != "fundamentals_pit"}


@pytest.mark.parametrize("error", [sb.Refused("BUILD_OperationalError"), PermissionError("another program holds the copy"), OSError("bad sector")])
def test_one_disk_error_does_not_give_up_the_full_copy(live, monkeypatch, error):
    week(live)
    full, path = live.parents[1] / "second" / sb.FULL, live / sb.DB
    path.write_bytes(bad := DAMAGE["nul"](path.read_bytes()))
    good, build = full.read_bytes(), sb.build_database

    def flaky(path, doc, archive, base=None, **k):
        if base:
            raise error
        return build(path, doc, archive, base, **k)

    monkeypatch.setattr(sb, "build_database", flaky)
    assert not sb.repair(live, "test", 900, NOW) and log(live)[-1] == ["REFUSED", "COPY_NOT_READ"]
    assert path.read_bytes() == bad and full.read_bytes() == good
    # a second hour with the same error, or no database at all: the daily backup is better than nothing
    assert sb.repair(live, "test", 900, NOW + timedelta(hours=1)) and full.read_bytes() == good
    (live / "data/v342-publication/run.log").unlink()
    path.unlink()
    assert sb.repair(live, "MISSING", 900, NOW + timedelta(days=1))
    # one passing error: the second try in the same run uses the full copy
    calls = []
    monkeypatch.setattr(sb, "build_database", lambda *a, **k: [calls.append(1), flaky if len(calls) == 1 else build][1](*a, **k))
    path.unlink()
    assert sb.repair(live, "MISSING", 900, NOW + timedelta(days=2)) and len(calls) == 2


@WINDOWS
@pytest.mark.parametrize("sql", ["BEGIN IMMEDIATE", "SELECT count(*) FROM fx_daily"])
def test_no_repair_while_another_process_has_the_database_open(live, monkeypatch, sql):
    """A second process writes (or reads) the damaged database: refused before the build, and also when it comes later."""
    week(live)
    path = live / sb.DB
    path.write_bytes(bad := DAMAGE["middle"](path.read_bytes()))
    code = f"import sqlite3,sys;c=sqlite3.connect({str(path)!r},isolation_level=None);print(c.execute({sql!r}).fetchone(),flush=True);sys.stdin.read()"
    start = lambda: subprocess.Popen([sys.executable, "-c", code], stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True)
    child = start()
    try:
        assert child.stdout.readline()
        assert not sb.repair(live, "test", 900, NOW) and log(live)[-1] == ["REFUSED", "IN_USE"]
    finally:
        child.communicate("")
    late = []
    swap = sb.swap_in
    monkeypatch.setattr(sb, "swap_in", lambda *a: [late.append(c := start()), c.stdout.readline(), swap(*a)][-1])
    try:
        assert not sb.repair(live, "test", 900, NOW) and log(live)[-1] == ["REFUSED", "IN_USE"]
        assert path.read_bytes() == bad and not list((live / sb.DAMAGED).glob("*"))
        assert not list(path.parent.glob("*.tmp"))
    finally:
        late[0].communicate("")
    monkeypatch.setattr(sb, "swap_in", swap)
    assert sb.repair(live, "test", 900, NOW)


def test_the_repair_keeps_away_from_a_publication_and_from_other_installs(live, tmp_path, monkeypatch):
    week(live)
    (live / sb.DB).write_bytes(bad := b"\0" * 9000)
    for hour, minute, seconds, code in ((16, 45, 900, "PUBLICATION"), (14, 30, 300, "NO_TIME"), (0, 30, 1800, "PUBLICATION")):
        assert not sb.repair(live, "test", seconds, NOW.replace(hour=hour, minute=minute)) and log(live)[-1] == ["REFUSED", code]
    write(live / "data/v342-publication/cadence-state.json", {})  # a publication started by hand
    assert not sb.repair(live, "test", 900, datetime.now(timezone.utc)) and log(live)[-1] == ["REFUSED", "PUBLICATION"]
    monkeypatch.setenv("LOCALAPPDATA", str(tmp_path / "elsewhere"))
    before = len(log(live))
    assert not sb.repair(live, "test", 900, NOW) and len(log(live)) == before and (live / sb.DB).read_bytes() == bad


def test_the_weekly_copy_is_made_once_a_week_and_only_from_a_whole_database(live):
    target = live.parents[1] / "second"
    run = lambda now: sb.run_daily(live, 600, now, full=True)
    assert run(NOW.replace(hour=16, minute=50)) == "SKIPPED_PUBLICATION" and not target.exists()
    assert run(NOW).startswith("OK_mb=") and rows(target / sb.FULL) == rows(live / sb.DB)
    assert [p.name for p in target.iterdir()] == [sb.FULL]
    assert run(NOW + timedelta(days=6, hours=23)) == "SKIPPED_NOT_DUE"
    good = (target / sb.FULL).read_bytes()
    later = NOW + timedelta(days=8)

    path = live / sb.DB
    raw = path.read_bytes()
    path.write_bytes(DAMAGE["middle"](raw))
    assert run(later) == "FAILED_DATABASE_DAMAGED" and (target / sb.FULL).read_bytes() == good
    os.utime(target / sb.FULL_TMP, (later.timestamp(),) * 2)
    assert run(later + timedelta(hours=1)) == "SKIPPED_NOT_DUE"  # one try a day
    path.unlink()
    store.connect(path).close()  # somebody started an empty database
    assert run(later + timedelta(days=1)) == f"FAILED_SHRUNK_{sb.FULL}" and (target / sb.FULL).read_bytes() == good
    path.write_bytes(raw)
    assert run(later + timedelta(days=2)).startswith("OK_mb=") and not (target / sb.FULL_TMP).exists()
    assert [s for s, *_ in log(live, "full_copy")] == ["SKIPPED", "OK", "FAILED", "FAILED", "OK"]


def test_a_copy_that_runs_out_of_time_or_space_leaves_the_old_one(live):
    target = live.parents[1] / "second"
    cfg = sb.load_config(live)
    sb.full_copy(live, target, cfg)
    good = (target / sb.FULL).read_bytes()
    with pytest.raises(sb.Refused, match="LOW_DISK"):
        sb.full_copy(live, target, {**cfg, "min_free_mb": 1 << 40})
    with pytest.raises(sb.Refused, match="DEADLINE"):
        sb.full_copy(live, target, cfg, seconds=-1)
    assert (target / sb.FULL).read_bytes() == good and (target / sb.FULL_TMP).read_bytes() == b""


# ---------------------------------------------------------------- the hourly collector

@pytest.fixture
def hourly(live, monkeypatch):
    """main() of the collector with 24 companies, the real pool step in this process and nothing that needs the network."""
    monkeypatch.setenv("II_FAST_CACHE_DIR", str(live.parent / "fast"))
    (live.parent / "fast").mkdir()
    (live / "scripts/v345_collect.py").write_text("")
    day = date.today() - timedelta(days=1)
    while day.weekday() > 4:
        day -= timedelta(days=1)
    chaos.seed_pool(live, day)
    (live / "data/cache/active_pool.json").unlink()
    monkeypatch.setattr(sb, "publication_near", lambda *a: False)
    monkeypatch.setattr(collect, "_g", lambda cmd, *a: (store.PIT_DAMAGED.clear(), dynamic_pool.main([str(x) for x in cmd[3:]]))[1])
    for name, value in (("_in_flight", False), ("_slot_busy", False), ("heal_stale_caches", {}), ("last_steps", ()), ("stale_lines", []), ("drain_system_one", None)):
        monkeypatch.setattr(collect, name, lambda *a, _v=value, **k: _v)
    monkeypatch.setattr(collect, "run_all", lambda *a, **k: {"results": [], "failed": 0})
    monkeypatch.setattr("nonus_events.run", lambda *a: "OK")
    monkeypatch.setattr("retention.run", lambda *a, **k: {})
    return live


@WINDOWS
@pytest.mark.parametrize("how", ["middle", "header"])
def test_one_collector_pass_repairs_and_ranks_again(hourly, monkeypatch, how):
    # a second pool run of the same day only refreshes numbers, so compare what both kinds of run write
    read = lambda: {k: [(m["symbol"], m["rank"], m["score"]) for m in v] for k, v in json.loads((hourly / "data/cache/active_pool.json").read_text("utf-8")).items() if k in ("global_top20", "members")}
    week(hourly)
    assert collect.main(["--runtime-root", str(hourly)]) == 0 and not log(hourly)
    want, data = read(), rows(hourly / sb.DB)
    assert len(want["members"]) == 24 and len(want["global_top20"]) == 20
    for name in ("active_pool.json", "active_pool_ledger.json"):
        (hourly / "data/cache" / name).unlink()
    (hourly.parent / "fast" / store.PEC_DB).unlink()
    (hourly / sb.DB).write_bytes(DAMAGE[how]((hourly / sb.DB).read_bytes()))
    if how == "middle":
        monkeypatch.setattr(sb, "probe", lambda *a: "")  # in a small file the first pages may be hit: the pool step must find it, too
    assert collect.main(["--runtime-root", str(hourly)]) == 0
    assert read() == want
    assert rows(hourly / sb.DB) == data
    assert log(hourly)[-1][0] == "OK" and log(hourly)[0] == ["SUSPECT", "pool" if how == "middle" else "file_is_not_a_database"]


@WINDOWS
def test_damage_seen_by_a_collector_or_a_backup_starts_the_repair(hourly, monkeypatch):
    week(hourly)
    monkeypatch.setattr(collect, "pool_step", lambda *a: "OK")
    seen = []
    monkeypatch.setattr(sb, "repair", lambda root, why, seconds: seen.append(why))
    for results, steps, want in (([{"collector": "x", "status": "FAILED", "error": "DatabaseError"}], (), ["step"]), ([], (("full_copy", 0, lambda: "FAILED_DATABASE_DAMAGED"),), ["step"]),
                                 ([{"collector": "x", "status": "FAILED", "error": "OperationalError"}], (), [])):
        seen.clear()
        monkeypatch.setattr(collect, "run_all", lambda *a, _r=results, **k: {"results": _r, "failed": len(_r)})
        monkeypatch.setattr(collect, "last_steps", lambda *a, _s=steps: _s)
        collect.main(["--runtime-root", str(hourly)])
        assert seen == want


def test_a_lost_database_write_is_not_reported_as_ok(live, monkeypatch):
    prices = {"symbols": {"000001.KS": {"price_state": "QUOTED", "currency": "KRW"}}, "fx": {"rates": {"KRW": {"usd_per_unit": 7e-4, "rate_date": "2026-12-22"}}},
              "summary": {"quoted": 1, "no_quote": 0}, "generated_at": "2026-12-23T14:30:00Z"}
    write(live / "data/cache/universe_prices/bars/000001.KS.json", [[20261222, 10.0, 10.0, 5000.0]])
    monkeypatch.setattr(collect, "rights_gate", lambda *a: [])
    monkeypatch.setattr("build_price_shards.bars_file", lambda folder, ticker: Path(folder) / f"{ticker}.json")
    run = {"nonsec_fundamentals": lambda: collect.collect_nonsec_fundamentals(live, NOW, fetch=lambda url: b"", force=True, sleep_fn=lambda _: None),
           "prices_fx": lambda: collect.collect_prices_fx_job(live, NOW, force=True, collect=lambda **k: prices)}
    assert {name: job()["status"] for name, job in run.items()} == {"nonsec_fundamentals": "PARTIAL", "prices_fx": "OK"}  # partial: the feeds answered nothing
    raw = (live / sb.DB).read_bytes()
    (live / sb.DB).write_bytes(DAMAGE["header"](raw))
    assert {name: (r := job())["status"] + ":" + r["error"] for name, job in run.items()} == {"nonsec_fundamentals": "FAILED:DatabaseError", "prices_fx": "FAILED:DatabaseError"}
    assert sum(r["status"] == "FAILED" for r in collect.run_all(live, collectors=("nonsec_fundamentals",), now=NOW, force=True)["results"]) <= 1
    monkeypatch.setattr(collect, "sync_tw_official_daily_prices", lambda *a, **k: collect._pit_write(live, len))
    monkeypatch.setattr(collect, "sync_price_shards_to_pit", lambda *a, **k: collect._pit_write(live, len))
    healed = collect.heal_stale_caches(live, NOW, runner=lambda *a: 0)
    assert healed["shards_to_pit"] == healed["tw_prices"] == "FAILED:DatabaseError"

# ---------------------------------------------------------------- pit_eval_cache.sqlite

@pytest.fixture
def pool(tmp_path, monkeypatch):
    """seal() ranks 24 companies from nothing and returns the pool without its time stamp."""
    root, fast = tmp_path / "V213Runtime", tmp_path / "fast"
    (root / "data/cache").mkdir(parents=True)
    fast.mkdir()
    monkeypatch.setenv("II_FAST_CACHE_DIR", str(fast))
    day = date.today() - timedelta(days=1)
    while day.weekday() > 4:
        day -= timedelta(days=1)
    chaos.seed_pool(root, day)

    def seal():
        for name in ("active_pool.json", "active_pool_ledger.json"):
            (root / "data/cache" / name).unlink(missing_ok=True)
        dynamic_pool.seal_job(root, datetime.now(timezone.utc))
        doc = json.loads((root / "data/cache/active_pool.json").read_text("utf-8"))
        doc.pop("generated_at")
        return doc
    return seal, fast / store.PEC_DB, root


def whole(path):
    con = sqlite3.connect(path)
    try:
        return con.execute("PRAGMA quick_check").fetchall() == [("ok",)]
    except sqlite3.DatabaseError:
        return False
    finally:
        con.close()


def test_a_damaged_page_in_the_evaluation_cache_is_rebuilt_by_the_next_run(pool):
    seal, path, root = pool
    want = seal()
    assert len(want["members"]) == 24 and seal() == want
    good, marked = path.read_bytes(), 0
    for page in range(1, len(good) // 4096):
        path.write_bytes(good[:page * 4096] + b"\xa5" * 4096 + good[page * 4096 + 4096:])
        assert seal() == want, page
        mark = path.with_name(path.name + ".damaged")
        if mark.exists():
            marked += 1
            assert seal() == want and not mark.exists() and whole(path), page
        for tail in ("-wal", "-shm"):
            path.with_name(path.name + tail).unlink(missing_ok=True)
    assert marked and ["REBUILD", store.PEC_DB] in log(root, "heal")


def test_a_cache_error_at_any_moment_does_not_change_the_pool(pool, monkeypatch):
    seal, path, _ = pool
    want, real, calls = seal(), sqlite3.Cursor, [0, None]

    class Faulty:
        def __getattr__(self, name):  # Cursor.execute and the other calls that _PecCursor passes on
            def call(cursor, *args):
                calls[0] += 1
                if calls[0] == calls[1]:
                    raise sqlite3.DatabaseError("database disk image is malformed")
                return getattr(real, name)(cursor, *args)
            return call

    def run(at, warm):
        calls[:] = 0, None
        for tail in ("", "-wal", "-shm", ".damaged"):
            path.with_name(path.name + tail).unlink(missing_ok=True)
        if warm:
            seal()
        monkeypatch.setattr(sqlite3, "Cursor", type("Cursor", (), {n: Faulty().__getattr__(n) for n in ("execute", "executemany", "fetchone", "fetchmany", "fetchall", "__next__")}))
        calls[:] = 0, at
        try:
            return seal(), calls[0]
        finally:
            monkeypatch.setattr(sqlite3, "Cursor", real)

    rng = random.Random(11)
    for warm in (False, True):
        total = run(None, warm)[1]
        assert total > 8
        for at in sorted({1, total, *rng.sample(range(1, total + 1), 4)}):
            assert run(at, warm)[0] == want, (warm, at, total)
            assert seal() == want and whole(path) and not path.with_name(path.name + ".damaged").exists()


# ---------------------------------------------------------------- wrong clock (own process: chaos.Clock moves the clock of every module)

OK, WRONG = "PUBLISHED_READBACK_CONFIRMED", "V342_SCHEDULED_CYCLE_FAILED code=V342_CLOCK_WRONG"


def publisher(work):
    root = chaos.make_runtime(work)
    os.environ.update(LOCALAPPDATA=str(work / "local"), II_FAST_CACHE_DIR=str(work / "fast"), II_S1_CACHE_ONLY="1")
    sys.dont_write_bytecode = True
    for name in [n for n, m in sys.modules.items() if str(getattr(m, "__file__", "")).startswith(str(ROOT / "scripts"))]:
        del sys.modules[name]  # the simulated clock only reaches modules of the copy
    sys.path[0] = str(root / "scripts")
    pub = chaos.Publisher(root, chaos.Chaos(), chaos.Clock(root))
    day = datetime(2026, 12, 23, 1, 1, tzinfo=timezone.utc)
    pub.enable(day)
    assert (end := pub.run(day)) == OK, end
    pub.save(work / "keep")
    return pub, day, dict(pub.kv.store)


def clock_wrong(work):
    """An HTTPS answer that disagrees by more than 10 minutes: refused, and not one file or key has changed."""
    pub, day, kv = publisher(work)
    files = lambda: {f: f.read_bytes() for top in (pub.root / "data", pub.state) for f in top.rglob("*") if f.is_file() and f.name != "run.log"}
    rng, before = random.Random(9), files()
    real = day.replace(hour=9)
    for minutes in [11, -11, 1440, -1440, 4320, *(rng.choice((1, -1)) * round(10 ** rng.uniform(1.1, 5.7)) for _ in range(12))]:
        pub.answer = real
        assert (end := pub.run(real + timedelta(minutes=minutes))) == WRONG, (minutes, end)
        assert files() == before and pub.kv.store == kv, minutes
    pub.answer = real + timedelta(minutes=9)
    assert (end := pub.run(real)) == OK, end


def clock_recovery(work):
    """Publications ran while the clock was ahead and no server answered. The first slot with a proven clock publishes under the real
    date, and the ledger of that day counts at least every write of that real day."""
    pub, day, kv = publisher(work)
    rng = random.Random(4)
    for case in range(8):
        pub.reset(work / "keep")
        pub.kv.store = dict(kv)
        ahead = timedelta(days=[1, 3][case] if case < 2 else rng.uniform(1, 60))
        real, puts, wrong = day.replace(hour=9), {str(day.date()): pub.kv.puts}, 0
        first = pub.kv.puts
        slots = [day + timedelta(hours=8 * n) for n in range(1, 2 + rng.randrange(4))]
        written = {}
        for at in slots:
            pub.answer, start = None, pub.kv.puts
            wrong += pub.run(at + ahead) == OK
            written[at.date()] = written.get(at.date(), 0) + pub.kv.puts - start
        assert wrong, "the wrong clock published nothing: the case proves nothing"
        future = pub.kv.current()
        at = slots[-1] + timedelta(hours=1)
        pub.answer = at
        ledger, start = pub.ledger.ledger_path(pub.root), pub.kv.puts
        end = pub.run(at)
        spent = written.get(at.date(), 0) + pub.kv.puts - start
        used = json.loads(ledger.read_text())
        assert used["utc_day"] == str(at.date()) and used["used"] >= min(spent, 600), (case, used, spent)
        slot = at.replace(minute=1) if end == OK else slots[-1] + timedelta(hours=8)
        if end != OK:  # the slots of the day may be spent; the next one publishes
            pub.answer = slot
            assert (end := pub.run(slot)) == OK, (case, str(ahead), end)
        assert pub.kv.current()[:8] == slot.strftime("%Y%m%d") < future[:8]
        for state in [ledger, *(pub.root / "data/cache").glob("*-kv-write-budget.json"), pub.root / "data/v342-publication/cadence-state.json"]:
            doc = json.loads(state.read_text())
            assert (doc.get("utc_day") or doc["day"]) == str(slot.date()), state.name
        assert "FUTURE_LEDGER" in (pub.root / "data/v342-publication/run.log").read_text()


@pytest.mark.parametrize("code, end", [(9, "V342_CLOCK_WRONG"), (10, "V342_CLOCK_WRONG"), (20, None)])  # not yet valid, expired, unknown issuer
def test_a_certificate_outside_its_dates_means_a_wrong_clock(monkeypatch, code, end):
    """A clock that is years off never gets as far as a Date header."""
    refused = ssl.SSLCertVerificationError(1, "certificate verify failed")
    refused.verify_code = code

    def open_url(*a, **k):
        raise urllib.error.URLError(refused)
    monkeypatch.setattr("urllib.request.urlopen", open_url)
    if end:
        with pytest.raises(v342_cycle.CycleDenied, match=end):
            v342_cycle._server_time()
    else:
        assert v342_cycle._server_time() is None


@pytest.fixture(scope="module")
def _wrong_clock_runs(tmp_path_factory):
    from concurrent.futures import ThreadPoolExecutor

    def run_one(scenario):
        work = tmp_path_factory.mktemp(scenario)
        return subprocess.run([sys.executable, "-B", __file__, scenario, str(work)], capture_output=True, encoding="utf-8", errors="replace", timeout=900)

    with ThreadPoolExecutor(2) as ex:
        futs = {sc: ex.submit(run_one, sc) for sc in ("clock_wrong", "clock_recovery")}
        return {sc: f.result() for sc, f in futs.items()}


@pytest.mark.parametrize("scenario", ["clock_wrong", "clock_recovery"])
def test_one_run_with_a_wrong_clock_never_stops_the_bot(_wrong_clock_runs, scenario):
    done = _wrong_clock_runs[scenario]
    assert done.returncode == 0, done.stderr[-3000:]


if __name__ == "__main__":
    globals()[sys.argv[1]](Path(sys.argv[2]))
