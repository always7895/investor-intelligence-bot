"""v19.5.0 owner D1: prices, collection order, scheduling and the collector's own time limit."""
import json
import os
import random
import subprocess
import sys
import time
import types
import urllib.error
from datetime import date, datetime, timedelta, timezone

import pytest

import build_price_shards as bp
import core_primitives as cp
import global_universe as gu
import track_record
import v345_collect as vc

UTC = timezone.utc


def pit(root, rows):
    path = root / "data/cache/global_pit.sqlite"
    path.parent.mkdir(parents=True, exist_ok=True)
    db = gu.connect(path)
    db.executemany(
        "INSERT OR REPLACE INTO prices_daily(symbol,trade_date,close,adj_close,volume,ccy)VALUES(?,?,?,?,?,?)", rows
    )
    db.commit()
    return db


def test_price_date_and_prices_must_move_together():
    rng = random.Random(1951)
    keys = [f"S{i}" for i in range(400)]
    for _ in range(40):
        old = {k: [rng.uniform(1, 500), 0.0, "2026-12-21", "USD", 0] for k in keys}
        # a real session leaves at most half of the closes unchanged, even in thin markets
        same = rng.uniform(0, 0.45)
        moved = {k: (v[0] if rng.random() < same else v[0] * rng.uniform(1.01, 1.1)) for k, v in old.items()}
        feed = lambda prices, day: {k: [p, None, day, "USD"] for k, p in prices.items()}
        before = {k: v[0] for k, v in old.items()}
        assert not bp._misdated(feed(moved, "2026-12-22"), old)
        assert not bp._misdated(feed(before, "2026-12-21"), old)
        assert bp._misdated(feed(moved, "2026-12-21"), old)
        assert bp._misdated(feed(before, "2026-12-20"), old)
        assert bp._misdated(feed(before, "2026-12-22"), old)
        for k in rng.sample(keys, 16):  # the live case: 4% of the rows did move
            before[k] *= 1.02
        assert bp._misdated(feed(before, "2026-12-22"), old)


def test_split_factor_is_bounded():
    for ratio in (2, 10, 100, 200):
        for after in (1000.0 * ratio, 1000.0 / ratio):
            split = [("d6", 1, ratio)] if after > 1000 else [("d6", ratio, 1)]
            assert bp._sane([(f"d{i}", 1000.0) for i in range(6)] + [("d6", after)], split)[-1][1] == after
    squeeze_out = [(f"d{i}", 2434.0) for i in range(6)] + [("d6", 24349999104.0)]
    assert bp._sane(squeeze_out, [("d6", 1, 10_000_000)])[-1] == ("d5", 2434.0)


def shard_root(tmp_path, rows, prices):
    """rows: PIT history. prices: {market: {key: [price, change, date, currency]}}."""
    pit(tmp_path, rows).close()
    at = "2026-12-23T09:00:00Z"
    source = [{"id": "x", "retrieved_at": at}]
    shards = {m: {"sources": source, "rows": {k: [*r, 0] for k, r in p.items()}} for m, p in prices.items()}
    (tmp_path / "data/cache/price_shards_latest.json").write_text(json.dumps({"generated_at": at, "shards": shards}))
    vc.sync_price_shards_to_pit(tmp_path, now=datetime(2026, 12, 23, 9, tzinfo=UTC))
    db = gu.connect(tmp_path / "data/cache/global_pit.sqlite")
    try:
        return {(s, d): (c, y) for s, d, c, y in db.execute("SELECT symbol,trade_date,close,ccy FROM prices_daily")}
    finally:
        db.close()


def test_pit_heals_repeated_session_and_impossible_jump(tmp_path):
    day = "2026-12-18 2026-12-21 2026-12-22".split()
    rows = []
    for i in range(100):
        us, jp = f"AA{chr(65 + i // 26)}{chr(65 + i % 26)}", f"{1300 + i}.T"
        rows += [(us, day[0], 9.0, 9.0, 5, "USD"), (us, day[1], 10.0 + i, 10.0 + i, None, "USD")]
        rows += [(jp, day[1], 100.0 + i, 100.0 + i, None, "JPY")]
        # the old price under the new date; three names traded with a volume and stay untouched
        # (bar files carry Yahoo's float noise, the exchange feed does not)
        rows += [(us, day[2], 10.0 + i + 2e-6 * (i % 2), 10.0 + i, 7 if i < 3 else None, "USD")]
        # a real session where a third of the names did not move
        rows += [(jp, day[2], 100.0 + i + (i % 3 > 0), 100.0 + i, None, "JPY")]
        # untraded names repeat their close while the rest of the market moves
        hk = f"{1000 + i}.HK"
        rows += [(hk, day[1], 5.0, 5.0, None if i < 60 else 9, "HKD")]
        rows += [(hk, day[2], 5.0 if i < 60 else 6.0, 5.0, None if i < 60 else 9, "HKD")]
    rows += [("4722.T", day[1], 2434.0, 2434.0, None, "JPY"), ("4722.T", day[2], 24349999104.0, 1.0, None, "JPY")]
    kept = [r for r in rows if r[1] == day[1]]
    prices = {
        "US": {r[0]: [r[2], 0.0, day[1], "USD"] for r in kept if r[5] == "USD"},
        "HK": {r[0][:4]: [r[2], 0.0, day[1], "HKD"] for r in kept if r[5] == "HKD"},
        "JAPAN": {r[0][:4]: [r[2], 0.0, day[1], "JPY"] for r in kept if r[5] == "JPY"},
    }
    got = shard_root(tmp_path, rows, prices)
    assert sum(d == day[2] and c == "USD" for (_, d), (_, c) in got.items()) == 3
    assert sum(d == day[2] and c == "JPY" for (_, d), (_, c) in got.items()) == 100
    assert sum(d == day[2] and c == "HKD" for (_, d), (_, c) in got.items()) == 100
    assert ("4722.T", day[2]) not in got and got["4722.T", day[1]][0] == 2434.0
    assert sum(d == day[1] for _, d in got) == 301


def test_shard_close_uses_the_currency_of_the_symbols_own_bars(tmp_path):
    rows = [("AXB.L", "2026-12-21", 77.6, 77.6, 10, "USD"), ("BARC.L", "2026-12-21", 480.0, 480.0, 10, "GBX")]
    prices = {"UK": {k: [v, 0.0, "2026-12-22", "GBX"] for k, v in (("AXB", 75.8), ("BARC", 481.0), ("NEW", 5.0))}}
    got = shard_root(tmp_path, rows, prices)
    assert {k[0]: v[1] for k, v in got.items() if k[1] == "2026-12-22"} == {"AXB.L": "USD", "BARC.L": "GBX", "NEW.L": "GBX"}


def test_bar_queue_order(tmp_path, monkeypatch):
    now = datetime(2026, 12, 23, 9, 20, tzinfo=UTC)
    rng = random.Random(1952)
    bars = tmp_path / "data/cache/universe_prices/bars"
    bars.mkdir(parents=True)
    end = lambda day: int(datetime.fromisoformat(day + "T06:30:00+00:00").timestamp())
    names = {}
    for i in range(120):
        for suffix in (".NS", ".AX", ".ST", ".T", ".KS", ".PA"):
            used = str(now.date() - timedelta(rng.randint(0, 20)))
            names[f"A{i}{suffix}"] = {"u": used, "last": used, "k": end(used) + 1300, "re": end(used)}
    early = rng.sample(sorted(names), 20)
    for s in early:  # fetched during the session or its 20 minute delay: the last bar is not a close
        names[s]["k"] -= rng.randint(101, 9000)
    for s in names:
        (bars / cp.bar_cache_name(s)).write_text("[]")
    monkeypatch.setattr(gu, "nonsec_priority_anchors", lambda root: ["ANCHOR.T"])
    monkeypatch.setattr(vc, "_old_payload", lambda root, name, now: {"symbols": dict.fromkeys([*names, "NOBARS.T"])})
    monkeypatch.setattr(gu, "load_global_identity_roster_file", lambda path: (["SEED.NS"], {}))
    queue = vc._global_price_targets(tmp_path, now, names)
    assert set(queue) == {*names, "ANCHOR.T", "NOBARS.T", "SEED.NS", "ACWI", "SPY"} and len(queue) == len(set(queue))
    assert queue[:3] == ["ACWI", "SPY", "ANCHOR.T"] and set(queue[3:23]) == set(early)  # benchmark funds of the track record first
    seed = queue.index("SEED.NS")
    age = lambda s: (now.date() - date.fromisoformat(names[s]["u"])).days
    undated = lambda s: s.endswith((".NS", ".AX", ".ST"))
    for s in set(names) - set(early):
        assert (queue.index(s) < seed) == (age(s) > (7 if undated(s) else 14)), (s, age(s))
    for kind in (True, False):
        ages = [age(s) for s in queue[23:] if s in names and undated(s) == kind]
        assert ages == sorted(ages, reverse=True)


def test_pool_members_get_a_bar_every_day(monkeypatch):
    import tests.test_options_and_collectors as tc

    case = tc.CollectorJobTests("test_0")
    case.setUp()
    try:
        case.job()
        monkeypatch.setattr(cp, "symbols", lambda root: ["BBB"])  # joins the pool after the weekly rebuild
        for day in range(1, 7):
            case.yahoo.clear()
            case.job(now=tc.ai + timedelta(days=day))
            assert "/chart/BBB?" in case.yahoo[0], day
            assert len(case.yahoo) == len(set(case.yahoo))
    finally:
        case.doCleanups()


def test_unreadable_market_shard_is_fetched_again(tmp_path, monkeypatch):
    now = datetime(2026, 12, 23, 7, tzinfo=UTC)
    quarter = lambda c: {
        "quarterlyTotalRevenue": [{"asOfDate": "2026-09-30", "currencyCode": c, "reportedValue": {"raw": 1.0}}]
    }
    store = {**{f"{6000 + i}.T": quarter("JPY") for i in range(5)}, **{f"{2300 + i}.TW": quarter("TWD") for i in range(5)}}
    payload = {"symbols": dict(store), "fetched_at": dict.fromkeys(store, "2026-12-23T07:00:00Z")}
    vc._write_nonsec_store(tmp_path, payload, {}, now=now, max_age_hours=96.0, source_meta={})
    shard = tmp_path / "data/cache/nonsec_fundamentals/shards/JP.json"
    shard.write_bytes(b"\0" * shard.stat().st_size)  # a file after a power loss
    vc._MS.clear()

    def fetch(url):
        raise OSError("offline")

    monkeypatch.setattr(vc, "rights_gate", lambda *a: None)
    monkeypatch.setattr(gu, "select_nonsec_batch", lambda *a, **k: ([], 0, 0))
    later = now + timedelta(hours=2)
    vc.collect_nonsec_fundamentals(tmp_path, later, fetch=fetch, sleep_fn=lambda s: None)
    # the rotation skips names fetched within 7 days, so the lost names must lose their fetch time too
    kept = vc._old_payload(tmp_path, "nonsec_fundamentals", later)
    assert set(kept["fetched_at"]) == set(kept["symbols"]) == {s for s in store if s.endswith(".TW")}


def test_sec_ticker_order_and_rename(tmp_path):
    raw = {
        str(i): {"cik_str": c, "ticker": t, "title": n}
        for i, (c, t, n) in enumerate([(9, "TIGO", "M"), (8, "SHEL", "S"), (9, "MLCMF", "M"), (8, "RYDAF", "S")])
    }
    assert [r["tickers"] for r in vc.parse_sec_universe(json.dumps(raw).encode())] == [["SHEL", "RYDAF"], ["TIGO", "MLCMF"]]
    # stored records follow at once, not when their weekly re-read comes round
    now = datetime(2026, 12, 23, 7, tzinfo=UTC)
    root, cache = tmp_path / "V213Runtime", tmp_path / "Cache/sec_companyfacts"
    (root / "config").mkdir(parents=True)
    cache.mkdir(parents=True)
    records = {
        "0000000009": {"c": 9, "t": "MLCMF", "u": "2026-12-22", "st": "UNCLASSIFIED", "sb": "NO_REVENUE_BASIS", "l": None},
        "0000000008": {"c": 8, "t": "RYDAF", "u": "2026-12-01", "st": "UNCLASSIFIED", "sb": "NO_REVENUE_BASIS", "l": None},
    }
    vc.write_stamped_cache(root, "sec_universe", {"records": records}, now=now - timedelta(days=1), max_age_hours=96.0)

    def fetch(url):
        if url == vc.SEC_TICKERS_URL:
            return json.dumps(raw).encode()
        raise OSError("offline")

    vc._g2(root, now, V=fetch, L=vc.SecRateLimiter(max_rps=8.0, sleep_fn=lambda s: None), B=cache)
    kept = vc._old_payload(root, "sec_universe", now)["records"]
    assert {k: r["t"] for k, r in kept.items()} == {"0000000009": "TIGO", "0000000008": "SHEL"}


def test_asian_close_is_in_the_0900_edition():
    """Every hourly run of three days: the last collection before 09:00Z is after 06:50Z, before 01:00Z after 21:30Z."""
    fresh = lambda now, at: all(
        at >= vc.us_close_boundary(now - timedelta(minutes=30), h) + timedelta(minutes=30) for h in (6, 21)
    )
    at, runs = None, []
    for hour in range(72):
        now = datetime(2026, 12, 21, 0, 20, tzinfo=UTC) + timedelta(hours=hour)
        if vc.cadence.overlaps_slot(now, 45):
            continue
        if at is None or (now - at).total_seconds() >= 6 * 3600 or not fresh(now, at):
            at = now
            runs.append(now)
    for day in (22, 23):
        last = max(r for r in runs if r < datetime(2026, 12, day, 9, tzinfo=UTC))
        assert last >= datetime(2026, 12, day, 6, 50, tzinfo=UTC)
        last = max(r for r in runs if r < datetime(2026, 12, day, 1, tzinfo=UTC))
        assert last >= datetime(2026, 12, day - 1, 21, 30, tzinfo=UTC)
    assert len(runs) <= 3 * 5


def test_prices_job_refetches_after_the_asian_close(tmp_path):
    path = tmp_path / "data/cache/prices/latest.json"
    path.parent.mkdir(parents=True)
    calls = []

    def collect(**kw):
        calls.append(kw["now"])
        return {"summary": {"quoted": 0, "no_quote": 0}}

    for hour in (4, 5, 7):
        path.write_text(json.dumps({"generated_at": "2026-12-23T04:20:00Z"}))
        calls.clear()
        now = datetime(2026, 12, 23, hour, 20, tzinfo=UTC)
        status = vc.collect_prices_fx_job(tmp_path, now, collect=collect)["status"]
        assert (status, len(calls)) == (("OK", 1) if hour == 7 else ("SKIPPED_FRESH", 0)), hour


def test_slot_hour_is_free_after_its_cycle(tmp_path):
    log = tmp_path / "data/v342-publication/run.log"
    log.parent.mkdir(parents=True)
    for hour in range(24):
        for minute in (0, 14, 16, 20, 55, 59):
            now = datetime(2026, 12, 23, hour, minute, tzinfo=UTC)
            before = vc.cadence.overlaps_slot(now, 45)
            start = now.replace(minute=0)
            for line, done in ((start - timedelta(seconds=1), False), (start + timedelta(seconds=5), True)):
                log.write_text(f"{line:%Y-%m-%dT%H:%M:%SZ}\tcycle\tOK\tX\n")
                assert vc._slot_busy(tmp_path, now, 45) == (before and not (done and hour in (1, 9, 17)))
    log.unlink()
    assert vc._slot_busy(tmp_path, datetime(2026, 12, 23, 9, 20, tzinfo=UTC), 45)


def test_run_all_survives_any_collector_error(tmp_path, monkeypatch):
    import sqlite3

    def broken(*a, **k):
        raise sqlite3.OperationalError("database is locked")

    monkeypatch.setattr(vc, "collect_nonsec_fundamentals", broken)
    monkeypatch.setattr(vc, "collect_tw_regulatory", lambda *a, **k: {"collector": "tw_regulatory", "status": "OK"})
    monkeypatch.setattr(vc, "rights_gate", lambda *a: None)
    out = vc.run_all(
        tmp_path, collectors=("nonsec_fundamentals", "tw_regulatory"), now=datetime(2026, 12, 23, 4, 20, tzinfo=UTC)
    )
    assert out["failed"] == 1 and [r["status"] for r in out["results"]] == ["FAILED", "OK"]
    assert out["results"][0]["error"] == "OperationalError"


def test_main_logs_every_abnormal_step_and_runs_an_old_pool_first(tmp_path, monkeypatch):
    (tmp_path / "scripts").mkdir()
    (tmp_path / "scripts/v345_collect.py").write_text("")
    pool = tmp_path / "data/cache/active_pool.json"
    pool.parent.mkdir(parents=True)
    order = []
    results = [
        {"collector": "prices_fx", "status": "OK"},
        {"collector": "zh_names", "status": "SKIPPED_FRESH"},
        {"collector": "news_radar", "status": "FAILED_SOURCE", "error": "HTTPError"},
        {"collector": "identity_shards", "status": "DEGRADED_US_FALLBACK+DEGRADED_FEEDS", "reason": "a b,c"},
    ]
    monkeypatch.setattr(vc, "run_all", lambda *a, **k: (order.append("run"), {"results": results, "failed": 0})[1])
    monkeypatch.setattr(vc, "refresh_dynamic_pool", lambda *a, **k: (order.append("pool"), "OK")[1])
    monkeypatch.setattr(vc, "heal_stale_caches", lambda *a, **k: {"price_shards": "PARTIAL", "tw_prices": 5, "tw_bulk": "OK:9"})
    monkeypatch.setattr(vc, "refresh_revenue_consensus", lambda *a, **k: "FAILED:124")
    monkeypatch.setattr(vc, "stale_lines", lambda *a: [])
    monkeypatch.setattr(track_record, "run", lambda *a: "OK")
    monkeypatch.setattr(vc, "rights_gate", lambda *a: [])
    monkeypatch.setattr("earnings_dates.run", lambda *a: "SKIPPED_FRESH")
    monkeypatch.setattr(vc, "refresh_company_profile", lambda *a, **k: "OK")
    monkeypatch.setattr("nonus_events.run", lambda *a: "FAILED:TWSE,AFM")
    log = tmp_path / "data/v342-publication/run.log"
    for hours, first in ((2, "run"), (4, "pool")):
        pool.write_text(json.dumps({"generated_at": f"{vc._W() - timedelta(hours=hours):%Y-%m-%dT%H:%M:%SZ}"}))
        order.clear()
        log.unlink(missing_ok=True)
        assert vc.main(["--runtime-root", str(tmp_path)]) == 0
        assert order == [first, *({"run", "pool"} - {first})]
        lines = [x.split("\t")[1:] for x in log.read_text().splitlines()]
        assert [x[1:] for x in lines if x[0] == "collector"] == [
            ["FAILED_SOURCE", "news_radar:HTTPError"],
            ["DEGRADED_US_FALLBACK_DEGRADED_FEEDS", "identity_shards:a_b_c"],
            ["FAILED", "nonus_events:TWSE_AFM"],
            ["FAILED", "consensus:124"],
            ["PARTIAL", "price_shards"],
        ]


def test_the_script_starts_its_time_guard_and_the_last_steps_make_the_backup(monkeypatch, tmp_path):
    """Both could be removed without any other test noticing: orphan collectors would be back and no backup would be made."""
    import ast
    import state_backup

    entry = ast.parse((vc.ROOT / "scripts/v345_collect.py").read_text("utf-8")).body[-1]
    calls = [ast.unparse(n) for n in ast.walk(entry) if isinstance(n, ast.Call)]
    assert ast.unparse(entry.test) == "__name__ == '__main__'" and "_end_with_wrapper(ROOT)" in calls and "main()" in calls
    assert ast.unparse(entry).index("_end_with_wrapper(ROOT)") < ast.unparse(entry).index("main()")
    made = []
    monkeypatch.setattr(state_backup, "run_daily", lambda root, seconds, *a, **k: made.append((root, seconds, k)) or "OK")
    jobs = {name: job for name, _, job in vc.last_steps(tmp_path, None, lambda: 700.0)}
    jobs["backup"]()
    assert made[0][:2] == (tmp_path, 700.0) and not made[0][2].get("full")


@pytest.mark.skipif(os.name != "nt", reason="Task Scheduler and job objects are Windows only")
def test_collector_and_its_children_end_with_the_wrapper(tmp_path):
    scripts = str(vc.ROOT / "scripts")
    collector = (
        f"import sys,subprocess,time;sys.path.insert(0,{scripts!r});import v345_collect as v;"
        "v._end_with_wrapper(sys.argv[1],float(sys.argv[2]));"
        "c=subprocess.Popen([sys.executable,'-c','import time;time.sleep(600)']);print(c.pid,flush=True);time.sleep(600)"
    )
    wrapper = (
        "import sys,subprocess;p=subprocess.Popen([sys.executable,'-c',*sys.argv[1:]]);print(p.pid,flush=True);p.wait()"
    )

    def alive(pid):
        import ctypes

        k = ctypes.WinDLL("kernel32")
        k.OpenProcess.restype = ctypes.c_void_p
        handle = k.OpenProcess(0x100000, False, pid)
        if not handle:
            return False
        try:
            return k.WaitForSingleObject(ctypes.c_void_p(handle), 0) != 0
        finally:
            k.CloseHandle(ctypes.c_void_p(handle))

    from concurrent.futures import ThreadPoolExecutor

    def run_case(seconds, code):
        sub = tmp_path / code
        sub.mkdir(parents=True, exist_ok=True)
        p = subprocess.Popen(
            [sys.executable, "-c", wrapper, collector, str(sub), str(seconds)], stdout=subprocess.PIPE, text=True
        )
        try:
            pids = [int(p.stdout.readline()), int(p.stdout.readline())]
            if code == "WRAPPER_GONE":
                assert all(map(alive, pids))
                p.kill()
            end = time.monotonic() + 60
            while any(map(alive, pids)) and time.monotonic() < end:
                time.sleep(0.05)
            assert not any(map(alive, pids))
        finally:
            p.kill()
            p.stdout.close()
            p.wait()
        log = (sub / "data/v342-publication/run.log").read_text().splitlines()
        assert log[-1].split("\t")[1:] == ["offslot", "FAILED", code]

    with ThreadPoolExecutor(2) as ex:
        futs = [ex.submit(run_case, seconds, code) for seconds, code in ((600, "WRAPPER_GONE"), (1, "TASK_LIMIT"))]
        for fut in futs:
            fut.result()


# ---- property tests for fixes of earlier versions that no test covered (bugs-b #0, #3, #4, #9)


def chart(days, closes, end, traded_at, price):
    stamps = [int(datetime(d.year, d.month, d.day, 14, 30, tzinfo=UTC).timestamp()) for d in days]
    meta = {
        "gmtoffset": -18000,
        "symbol": "X",
        "currency": "USD",
        "regularMarketPrice": price,
        "regularMarketTime": traded_at,
    }
    if end:
        meta["currentTradingPeriod"] = {"regular": {"end": end}}
    quote = {"quote": [{"close": closes}], "adjclose": [{"adjclose": closes}]}
    return json.dumps({"chart": {"result": [{"meta": meta, "timestamp": stamps, "indicators": quote}]}}).encode()


def parsed(raw, now):
    a = [(b[0], b[1]) for b in bp._s(raw, now)["bars"]]
    b = [(datetime.strptime(str(x[0]), "%Y%m%d").date(), x[1]) for x in bp.parse_bars_with_meta(raw, now)[0]]
    assert a == b
    return a


def test_last_bar_is_the_last_finished_session():
    days = [date(2026, 12, 14) + timedelta(i) for i in range(5)]
    for i in range(1, 5):
        end = int(datetime(2026, 12, 14 + i, 21, tzinfo=UTC).timestamp())
        for offset in (-23000, -3600, -1, 0, 1199, 1200, 9999):
            for today_close in (99.0, None):
                closes = [10.0 + k for k in range(i)] + [today_close]
                raw = chart(days[: i + 1], closes, end, min(end + offset, end), 77.0)
                today = [(days[i], today_close or 77.0)] if offset >= 1200 else []
                assert parsed(raw, end + offset) == [(days[k], 10.0 + k) for k in range(i)] + today
    # no trading period: today's bar waits for the market's fixed close (US 21:30Z)
    for hour, minute in ((15, 0), (21, 29), (21, 30), (23, 0)):
        now = int(datetime(2026, 12, 18, hour, minute, tzinfo=UTC).timestamp())
        raw = chart(days, [10.0, 11.0, 12.0, 13.0, 99.0], None, now, 99.0)
        assert len(parsed(raw, now)) == 4 + ((hour, minute) >= (21, 30))


def test_pit_history_is_rewritten_after_a_split(tmp_path):
    rng = random.Random(1953)
    db = pit(tmp_path, [])
    try:
        for i, ratio in enumerate([1, 0.05, 0.1, 0.5, 2 / 3, 2, 5, 10, 1, 3, 4, 0.2]):
            n = rng.randint(130, 400)
            closes = [10 + rng.random() * 5 for _ in range(n)]
            days = [date(2025, 1, 1) + timedelta(k) for k in range(n)]
            db.executemany(
                "INSERT INTO prices_daily(symbol,trade_date,close,adj_close,volume,ccy)VALUES(?,?,?,?,1,'USD')",
                [(f"S{i}", str(d), x, x) for d, x in zip(days, closes)],
            )
            bars = [[int(f"{d:%Y%m%d}"), x * ratio, x * ratio, 1] for d, x in zip(days, closes)]
            assert vc._pit_bars(db, f"S{i}", bars, 120) == (bars[-120:] if ratio == 1 else bars)
    finally:
        db.close()


def test_bulk_download_stops_at_the_first_429(monkeypatch):
    asked, marks, wait = [], [], [0.0]

    def fetch(symbols, attempt):
        asked.append(symbols)
        if len(asked) > 4:
            raise urllib.error.HTTPError("https://query1.finance.yahoo.com/", 429, "Too Many Requests", {}, None)
        return {s: ([("2026-12-17", 1.0), ("2026-12-18", 1.0)], 0.0) for s in symbols}

    def mark(hit, **kw):
        marks.append(bool(hit))
        wait[0] = 900.0 if hit else 0.0

    monkeypatch.setattr(bp, "yahoo_mark", mark)
    monkeypatch.setattr(bp, "yahoo_cooldown", lambda *a, **k: wait[0])
    symbols = {f"{i}.T": (str(i), "JPY") for i in range(200)}
    shard = bp.yahoo_shard("JAPAN", symbols, datetime(2026, 12, 20, tzinfo=UTC), fetch)
    assert len(asked) == 8 and marks == [False, True] and shard["more"] and len(shard["rows"]) == 80


def test_fallback_ages(tmp_path):
    for age in (0, 1, 9, 10, 11, 40):
        for asked, stored in (("AAA", "AAA"), ("2330.TW", "2330.TW"), ("2330.TW", "2330.TWO")):
            root = tmp_path / f"{age}{asked}{stored}"
            old = [(stored, str(date(2026, 12, 20) - timedelta(age + i)), 50.0 + i, 50.0 + i, None, "USD") for i in range(3)]
            pit(root, [*old, (stored, "2026-12-21", 9.0, 9.0, 1, "USD")]).close()
            got = bp._pit_fb(root, asked, "USD", "2026-12-20")
            assert (got is None) == (age > 10)
            assert got is None or got[1]["bars"][-1][1] == 50.0
    db = pit(tmp_path, [])
    try:
        db.execute("INSERT INTO fx_daily VALUES('JPY','2026-12-01',.5,'x')")
        for age in range(31):
            got = gu.spot_fx_usd(db, "JPY", str(date(2026, 12, 1) + timedelta(age)), {"JPY": 0.0065})
            assert got == ((0.5, "FX_SPOT_DAILY") if age <= 10 else (0.0065, "FX_SPOT_FALLBACK"))
    finally:
        db.close()
    for failures in (0, 1, 3):
        for seconds in (-5, 0, 1, 7199, 7200, 90000):
            held = bp._hold({"f": failures, "ak": 1000}, 1000 + seconds)
            assert held == (failures > 0 and 0 <= seconds < 7200)
