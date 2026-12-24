"""Area G2: the rotating jobs. 30 simulated days with the queue sizes measured on the live files on 2026-12-24."""
import contextlib
import json
import math
import sys
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import build_price_shards as bps  # noqa: E402
import core_primitives as cp  # noqa: E402
import global_universe as gu  # noqa: E402
import source_health as health  # noqa: E402
import track_record  # noqa: E402
import v345_collect as collect  # noqa: E402

UTC = timezone.utc
START = datetime(2026, 12, 24, 0, 20, tzinfo=UTC)
# {full days an item may wait after the day of its fetch: {age in days: items}}
FOREIGN = {14: {0: 228, 1: 1420, 2: 1630, 3: 1068, 4: 885, 5: 96, 6: 514, 7: 321, 10: 1057, 11: 1740, 12: 1928, 13: 2462, 14: 1108, 15: 277, 16: 188, 17: 30},
           7: {0: 2118, 1: 1253, 2: 1841, 3: 1409, 4: 1387, 5: 167, 6: 535, 7: 435, 10: 312, 11: 642, 12: 230}}
US = {6: {0: 781, 1: 730, 2: 781, 3: 754, 4: 1105, 5: 351, 6: 799}, 0: {0: 471}}
REPORTS = {6: {0: 1846, 1: 2768, 2: 1971, 3: 2013, 4: 503, 5: 409, 6: 1471, 7: 45, 8: 358, 9: 325, 10: 374, 11: 531, 12: 218, 13: 59, 14: 2}}
FACTS = {6: {0: 3506, 1: 4498, 2: 1405, 3: 7, 4: 7, 6: 4, 7: 1625}}
LISTED = {7: {2: 5161, 3: 5, 5: 11, 6: 1293, 7: 1465}}


class Queue:
    """Items in groups of the same limit and day. `slice` items a run, `each` seconds an item, oldest first."""
    def __init__(self, sizes, part, each):
        self.rows = {(keep, START.toordinal() - age): n for keep, ages in sizes.items() for age, n in ages.items()}
        self.part, self.each, self.done, self.newest = part, each, 0, None

    def missed(self, row, day):
        return day - row[1] - row[0] - 1

    def late(self, now):
        days = [(self.missed(row, now.toordinal()), n) for row, n in self.rows.items()]
        return [sum(n for d, n in days if d > 0), sum(n for d, n in days if d > 1), sum(n for _, n in days), self.newest]

    def take(self, seconds, now, due_only=False):
        """Refresh the slice, or until the time is over as the real loops do: they look at the clock before each item. Returns the seconds used."""
        day, left = now.toordinal(), min(self.part, math.ceil(max(0, seconds) / self.each))
        start = left
        for row in sorted(self.rows, key=lambda r: -self.missed(r, day)):
            if left <= 0 or due_only and self.missed(row, day) < 0 or row[1] == day:
                break
            n = min(left, self.rows[row])
            left -= n
            self.rows[row] -= n
            if not self.rows[row]:
                del self.rows[row]
            self.rows[row[0], day] = self.rows.get((row[0], day), 0) + n
        if start > left:
            self.newest = collect._iso(now)
        self.done += start - left
        return (start - left) * self.each


class World:
    """The real run_all, order, catch_up and verdict; only the collectors and the clock are simulated."""
    # seconds of the jobs that refresh all their data at once, measured on 2026-12-24
    WHOLE = {"macro_industry": 20, "public_events": 38, "zh_names": 240, "identity_shards": 110, "news_radar": 12, "nonus_revenue": 20,
             "prices_fx": 400, "tw_regulatory": 2, "leopold_13f": 10, "sec_filings": 122}
    NEED = {"prices_fx": 300, "leopold_13f": 300, "sec_filings": 120}

    def __init__(self, monkeypatch):
        self.seconds, self.docs, self.turns, self.yahoo, self.hang, self.steps, self.early_pool, self.ran, self.extra = 0.0, {}, {}, True, (), 190, 0, [], []
        self.jobs = {"us": Queue(US, 400, 0.61), "foreign": Queue(FOREIGN, 400, 0.61), "reports": Queue(REPORTS, 210, 2.0),
                     "facts": Queue(FACTS, 250, 0.27), "listed": Queue(LISTED, 10**9, 0.2)}
        put = lambda name, value: monkeypatch.setattr(collect, name, value)
        put("load_fresh_cache", self.load)
        put("_B", lambda name, now, hours, allow_future=False: self.load(None, name, now, max_age_hours=hours) is not None)
        put("_e2", lambda root, name: name)
        put("rights_gate", lambda *a: [])
        put("_in_flight", lambda *a: False)
        put("_cycle_done_since", lambda *a: True)
        put("_turns", lambda root: "turns", ) if hasattr(collect, "_turns") else None
        put("_rj", lambda path: self.turns)
        put("atomic_write_json", lambda path, value: setattr(self, "turns", dict(value)))
        monkeypatch.setattr(collect.cadence, "append_run_log", lambda root, *line: self.ran.append((self.now(), *line)))
        monkeypatch.setattr(collect.sec_lock, "sec_fair_access", lambda *a, **k: contextlib.nullcontext())
        put("_g", self.child)
        for name in self.WHOLE:
            fake = lambda *a, n=name, runner=None, **k: self.whole(n, runner, k.get("deadline") or k.get("D") or math.inf)
            put({"macro_industry": "collect_macro_industry", "public_events": "_f1", "zh_names": "_k2", "identity_shards": "collect_identity_shards",
                 "news_radar": "_i5", "nonus_revenue": "_f0", "prices_fx": "collect_prices_fx_job", "tw_regulatory": "collect_tw_regulatory",
                 "leopold_13f": "collect_leopold_13f", "sec_filings": "collect_sec_filings"}[name], fake)
        put("collect_universe_prices", lambda root, now, deadline, **k: self.rotate("universe_prices", deadline, "us", "foreign"))
        put("collect_nonsec_fundamentals", lambda root, now, deadline, **k: self.rotate("nonsec_fundamentals", deadline, "reports"))
        put("collect_sec_companyfacts", lambda root, now, deadline, **k: self.rotate("sec_companyfacts", deadline, "facts"))
        put("_g2", lambda root, now, H, **k: self.rotate("sec_universe", H, "listed"))

    def now(self):
        return START + timedelta(seconds=self.seconds)

    def load(self, root, name, now=None, *, max_age_hours=None, ignore_age=False, merge_shards=True):
        when, payload = self.docs.get(name, (None, None))
        if when is None or not ignore_age and (self.now() - when).total_seconds() >= (max_age_hours or 1e9) * 3600 - 120:
            return None
        return {"collected_at": collect._iso(when), "payload": payload}

    def save(self, name, payload):
        self.docs[name] = (self.now(), payload)

    def child(self, name, cwd, timeout, env):
        self.seconds += timeout if name in self.hang else min(timeout, self.WHOLE[name])
        return 124 if name in self.hang else 0

    def whole(self, name, runner, deadline):
        hours = collect._a[name]["refresh_hours"]
        if name not in self.hang and self.load(None, name, max_age_hours=hours):
            return {"collector": name, "status": "SKIPPED_FRESH"}
        if runner is None:
            if deadline - self.seconds < self.NEED.get(name, 0):
                return {"collector": name, "status": "SKIPPED_DEADLINE"}
            self.seconds += min(self.WHOLE[name], max(0, deadline - self.seconds))
        elif runner(name, None, collect._a[name]["timeout_seconds"], None):
            return {"collector": name, "status": "FAILED"}
        self.save(name, {})
        return {"collector": name, "status": "OK"}

    def rotate(self, name, deadline, *groups):
        began = self.seconds
        end = min(deadline, began + 900) if name == "universe_prices" else deadline
        for group in groups:
            job = self.jobs[group]
            if self.yahoo or group in ("facts", "listed"):
                self.seconds += job.take(end - self.seconds, self.now(), due_only=group in ("us", "listed"))
        late = {g if len(groups) > 1 else "all": self.jobs[g].late(self.now()) for g in groups}
        if name == "sec_universe":  # as the real job: it knows no newest item, and with nothing due it writes once a day
            late["all"][3] = None
            if self.seconds == began and hasattr(collect, "catch_up") and self.load(None, name, max_age_hours=24):
                return {"collector": name, "status": "SKIPPED_FRESH"}
        self.save(name, {"late": late})
        return {"collector": name, "status": "OK"}

    def hour(self):
        """One hourly task: collectors, the later steps, the time that is left. Returns its minutes, or None when it was not allowed to run."""
        start = self.seconds
        left = lambda: start + collect.TASK_STOP_SECONDS - self.seconds
        run = lambda root, **k: collect.run_all(root, now=self.now(), clock_fn=lambda: self.seconds, **k)
        self.seconds += self.early_pool
        result = run(None, deadline_seconds=left() - collect.POST_STEP_MIN_SECONDS)
        if result.get("skipped"):
            return None
        self.seconds += min(self.steps, max(0, left()))
        self.results = {r["collector"]: r["status"] for r in result["results"]}
        skipped, lines = [c for c, s in self.results.items() if s == "SKIPPED_DEADLINE"], len(self.ran)
        if hasattr(collect, "catch_up"):
            collect.catch_up(None, left, skipped, run=run, now=self.now)
        self.extra += [] if skipped else self.ran[lines:]
        return (self.seconds - start) / 60

    def verdict(self, group):
        """The status in the row of the card, from the real check."""
        name = {"us": "universe_prices", "foreign": "universe_prices", "reports": "nonsec_fundamentals", "facts": "sec_companyfacts", "listed": "sec_universe"}[group]
        source = {"us": "美股股價", "foreign": "其他市場股價"}.get(group)
        check = next(c for c in health.CHECKS if c.logs == (name,) and source in (None, c.source))
        if name not in self.docs:  # the first simulated hours
            return "ok", ""
        when, payload = self.docs[name]
        payload = {"last_run": {"failed": 0, "fetched": 1}, **payload}
        docs, self.docs = self.docs, {**self.docs, name: (when, payload)}
        found = health._judge(check, Path("."), self.now(), {})
        self.docs = docs
        return found[0], found[2]

    def days(self, count, off=lambda now: False):
        """Runs `count` days; returns per hour (time, minutes, {group: items that missed a day}, {group: status})."""
        rows = []
        for _ in range(count * 24):
            start = self.seconds
            minutes = None if off(self.now()) else self.hour()
            late = {g: q.late(self.now())[0] for g, q in self.jobs.items()}
            rows.append((START + timedelta(seconds=start), minutes, late, {g: self.verdict(g)[0] for g in self.jobs} if self.docs and not off(self.now()) else {}))
            assert self.seconds - start <= collect.TASK_STOP_SECONDS, "a run must end before the next one"
            self.seconds = start + 3600
        return rows


EPOCH = START.replace(hour=0, minute=0)
at_day = lambda now: (now - EPOCH).total_seconds() / 86400


def recovered(rows, day):
    """Hours after `day` until no item of any job is past its day any more, for good."""
    return max([(at_day(when) - day) * 24 + 1 for when, _, late, _ in rows if at_day(when) >= day and any(late.values())], default=0)


def test_a_normal_month_is_never_late_and_no_run_gets_longer(monkeypatch):
    world = World(monkeypatch)
    rows = world.days(30)
    assert 0 < recovered(rows, 0) <= 6, "the backlog of 2026-12-24"
    after = [r for r in rows if at_day(r[0]) >= 1]
    assert not any(any(late.values()) for _, _, late, _ in after) and all(set(s.values()) <= {"ok"} for *_, s in after if s)
    assert world.extra and all(at_day(line[0]) < 1 for line in world.extra), "no backlog and every collector had its turn: no extra pass"
    minutes = sorted(m for _, m, *_ in after if m)
    assert minutes[len(minutes) // 2] < 20 and sum(m > (collect.COLLECTOR_SAFE_STOP_SECONDS + world.steps) / 60 + 0.1 for m in minutes) <= 3


@pytest.mark.parametrize("days,hours,quiet", [(1, 4, 0), (3, 6, 6), (10, 36, 36)])
def test_the_pc_was_off(monkeypatch, days, hours, quiet):
    """Back within the limits after `hours`; the rows of the card report it for at most `quiet` hours, a single day not at all."""
    world = World(monkeypatch)
    rows = world.days(days + 7, off=lambda now: 2 <= at_day(now) < 2 + days)
    assert recovered(rows, 2 + days) <= hours
    bad = [(at_day(when) - 2 - days) * 24 for when, _, _, s in rows if set(s.values()) - {"ok"} and at_day(when) >= 2 + days]
    assert max(bad, default=0) <= quiet and bool(bad) == (days > 1)


@pytest.mark.parametrize("trouble,runs", [({"hang": ("macro_industry", "public_events", "zh_names")}, 3), ({"early_pool": 1800}, 8)])
def test_two_days_without_time_starve_nobody(monkeypatch, trouble, runs):
    """As on 2026-12-15 and 12-16: three child jobs without an answer, or a pool on a busy PC, use up every run. The rest takes turns."""
    world, hour, served = World(monkeypatch), World.hour, []

    def run(self):
        busy = 2 <= at_day(self.now()) < 4
        for name, value in trouble.items():
            setattr(self, name, value if busy else type(value)())
        start, minutes = collect._iso(self.now()), hour(self)
        if minutes and busy:
            served.append({c for c, turn in self.turns.items() if turn >= start})
        return minutes

    monkeypatch.setattr(World, "hour", run)
    rows = world.days(5)
    assert len(served) == 42 and all(set().union(*served[n:n + runs]) == set(collect.COLLECTOR_ORDER) for n in range(len(served) - runs + 1))
    assert not any(late[g] for when, _, late, _ in rows if at_day(when) >= 1 for g in ("us", "foreign", "reports", "facts"))
    assert all(set(s.values()) == {"ok"} for when, _, _, s in rows if s and at_day(when) >= 1)


@pytest.mark.parametrize("group", ["us", "foreign", "reports", "facts"])
def test_a_group_that_gets_nothing_is_stale_within_two_days_although_its_file_is_new(monkeypatch, group):
    world = World(monkeypatch)
    world.days(2)
    part, world.jobs[group].part = world.jobs[group].part, 0
    rows = world.days(2)
    first = next(at_day(when) for when, _, _, s in rows if s and s[group] == "stale")
    assert first <= 3.6 and all(world.now() - world.docs[n][0] < timedelta(hours=4) for n in collect._HV - {"sec_universe"})
    assert "沒更新" in world.verdict(group)[1] or "檔逾期" in world.verdict(group)[1]
    world.jobs[group].part = part
    assert all(s[group] == "ok" for *_, s in world.days(1)[6:] if s)


# --- the real collectors, small ------------------------------------------------------------------------------------
NOW = datetime(2026, 12, 21, 10, 20, tzinfo=UTC)  # Monday
ago = lambda days: (NOW.date() - timedelta(days)).isoformat()


@pytest.fixture
def runtime(tmp_path, monkeypatch):
    root = tmp_path / "rt"
    for name in ("config", "data/cache/universe_prices/bars"):
        (root / name).mkdir(parents=True)
    limits = json.loads((ROOT / "config/dynamic-pool-v1.json").read_text("utf-8"))
    limits["candidates"].update(global_price_batch_per_run=3, global_fund_batch_per_run=3)
    (root / "config/dynamic-pool-v1.json").write_text(json.dumps(limits), "utf-8")
    monkeypatch.setattr(collect, "rights_gate", lambda *a: [])
    monkeypatch.setattr(collect, "_in_flight", lambda *a: False)
    monkeypatch.setattr(collect, "_slot_busy", lambda *a: False)
    monkeypatch.setattr(collect, "_yc", lambda root: False)
    monkeypatch.setattr(collect, "_Q", lambda *a, **k: True)
    monkeypatch.setattr(gu, "nonsec_priority_anchors", lambda *a: [])
    return root


def pages(root, name):
    return collect.load_fresh_cache(root, name, NOW, ignore_age=True, merge_shards=False)["payload"]


def test_price_groups_are_counted_and_finished_in_the_time_that_is_left(runtime, monkeypatch):
    foreign = {f"{100000 + n}.KS": ago(age) for n, age in enumerate((3, 14, 15, 16, 17, 20))} | {f"A{n}.AX": ago(age) for n, age in enumerate((7, 8, 9, 10, 11, 12, 13))}
    lines = {"DAILY": ago(3), "WEEK": ago(8), "FINE": ago(2)}
    names = {s: {"s": "OK", "u": u, "last": u, "px": 5.0, "dv60": 1e7, "n60": 60, "first": "2020-01-02"} for s, u in {**foreign, **lines}.items()}
    names["GONE.AX"] = {"s": "NO_YAHOO_DATA", "u": ago(40), "f": 3}  # no data to be late with
    for s in foreign:
        (runtime / "data/cache/universe_prices/bars" / cp.bar_cache_name(s)).write_text("[]", "utf-8")
    members = [{"cik": 1, "filer": "ANNUAL", "lines": ["DAILY"], "cand": True}, {"cik": 2, "filer": "ANNUAL", "lines": ["WEEK", "FINE"]}]
    collect.write_stamped_cache(runtime, "universe_prices", {"names": names, "universe": {"asof": ago(1), "receipt": {}, "members": members}}, now=NOW)
    collect.write_stamped_cache(runtime, "nonsec_fundamentals", {"sharded": True, "shards": {}, "fetched_at": dict.fromkeys([*foreign, "GONE.AX"], ago(1))}, now=NOW)
    (runtime / "data/v342-options").mkdir()
    (runtime / "data/v342-options/market_quotes_options.json").write_text('{"options": {"FINE": {}, "SIVE.ST": {}}}', "utf-8")
    asked = []

    def refresh(symbol, state, *a, now_ts, **k):
        asked.append(symbol)
        return {**state, "s": "OK", "u": NOW.date().isoformat(), "k": now_ts}

    monkeypatch.setattr(bps, "refresh", refresh)
    monkeypatch.setattr(bps.price_gate, "price_provider_admitted", lambda *a, **k: True)
    monkeypatch.setattr(track_record, "tracked", lambda *a: [])
    assert [collect.bar_limit(s) for s in ("005930.KS", "BHP.AX", "VOLV-B.ST")] == [14, 7, 7]
    result = collect.collect_universe_prices(runtime, NOW, min_interval=0)
    assert result["status"] in ("OK", "PARTIAL"), result
    late = pages(runtime, "universe_prices")["late"]
    # overdue ones first, oldest day first: the three with the most days past their limit are new now
    left = {s: u for s, u in foreign.items() if s not in asked}
    missed = [(NOW.date() - date.fromisoformat(u)).days - collect.bar_limit(s) - 1 for s, u in left.items()]
    assert min(d for s, u in foreign.items() if s in asked for d in [(NOW.date() - date.fromisoformat(u)).days - collect.bar_limit(s) - 1]) >= max(missed)
    assert len(left) == len(foreign) - 3 and late["foreign"] == [sum(d > 0 for d in missed), sum(d > 1 for d in missed), len(foreign), collect._iso(NOW)]
    assert "FINE" in asked, "a card with options shows its volatility: a new close every day, not every week"
    assert late["us"] == [0, 0, 3, collect._iso(NOW)] and late["foreign"][0] == collect.behind(runtime, "universe_prices", NOW) > 3
    passes = []

    def run(root, **k):
        passes.append(k["collectors"])
        return collect.run_all(root, now=NOW, **k)

    collect.catch_up(runtime, lambda: 300, run=run, now=lambda: NOW)
    assert passes == [], "too little time"
    collect.catch_up(runtime, lambda: 1000, run=run, now=lambda: NOW)
    assert collect.behind(runtime, "universe_prices", NOW) == 0 and set(passes) == {("universe_prices",)} and len(passes) == 2
    monkeypatch.setattr(bps, "refresh", lambda symbol, state, *a, **k: state)  # Yahoo gives nothing: one try, then wait for the next run
    collect.write_stamped_cache(runtime, "universe_prices", {**pages(runtime, "universe_prices"), "names": names, "late": late}, now=NOW)
    passes.clear()
    collect.catch_up(runtime, lambda: 1000, run=run, now=lambda: NOW)
    assert len(passes) == 1


def test_foreign_reports_go_on_within_the_hour_only_while_some_missed_their_day(runtime, monkeypatch):
    symbols = [f"S{n}.DE" for n in range(9)]
    stamp = lambda hours: (NOW - timedelta(hours=hours)).strftime("%Y-%m-%dT%H:%M:%SZ")
    monkeypatch.setattr(gu, "load_global_identity_roster", lambda doc: ({s: {"market": "DE", "currency": "EUR"} for s in [*symbols, "THIN.DE"]}, {}))
    monkeypatch.setattr(gu, "bar_screens", lambda *a: {**dict.fromkeys(symbols, 1e9), "THIN.DE": "HALT"})
    monkeypatch.setattr(gu, "_price_fx", lambda doc: {"USD": 1.0, "EUR": 1.1})
    monkeypatch.setattr(gu, "nonsec_needs_repair", lambda *a, **k: False)
    body = {"timeseries": {"result": [{"meta": {"symbol": ["X"], "type": ["quarterlyTotalRevenue"]}, "quarterlyTotalRevenue": [
        {"asOfDate": f"{y}-{md}", "currencyCode": "EUR", "reportedValue": {"raw": 1e9}} for y in (2025, 2026) for md in ("03-31", "06-30", "09-30")]}]}}
    ages = dict(zip([*symbols, "THIN.DE"], (1, 167, 169, 191, 193, 217, 240, 241, 900, 900)))
    row = {"quarterlyTotalRevenue": body["timeseries"]["result"][0]["quarterlyTotalRevenue"]}
    collect._write_nonsec_store(runtime, {"symbols": {s: dict(row) for s in ages}, "fetched_at": {s: stamp(h) for s, h in ages.items()}, "failed_at": {"S8.DE": stamp(3)}},
                                {}, now=NOW - timedelta(hours=2), max_age_hours=96.0, source_meta=None)
    fetched = []
    run = lambda now: collect.collect_nonsec_fundamentals(runtime, now, fetch=lambda url: fetched.append(url) or json.dumps(body).encode(), sleep_fn=lambda s: None)
    run(NOW)
    # S8 failed three hours ago and the thin one is not wanted: nobody waits for them. Three oldest first, S4 (193 h) stays
    assert pages(runtime, "nonsec_fundamentals")["late"] == {"all": [1, 0, 8, stamp(0)]} and collect.behind(runtime, "nonsec_fundamentals", NOW) == 1
    count = len(fetched)
    assert run(NOW + timedelta(minutes=10))["status"] != "SKIPPED_FRESH" and len(fetched) > count
    assert collect.behind(runtime, "nonsec_fundamentals", NOW) == 0 and run(NOW + timedelta(minutes=20))["status"] == "SKIPPED_FRESH"
    monkeypatch.setattr(gu, "_price_fx", lambda doc: {"USD": 1.0})  # a run without network left no rates: nobody knows how big a listing is then
    late = NOW + timedelta(days=9)
    run(late)
    assert pages(runtime, "nonsec_fundamentals")["late"]["all"][:3] == [0, 0, 0]


def test_company_facts_are_counted_and_go_on(tmp_path):
    root = tmp_path / "rt"
    root.mkdir()

    def fetch(url):
        if url == collect.SEC_TICKERS_URL:
            return json.dumps({str(i): {"cik_str": 1000 + i, "ticker": f"T{i}", "title": "N"} for i in range(6)}).encode()
        return json.dumps({"cik": int(url.rsplit("CIK", 1)[1][:10]), "facts": {"us-gaap": {}}}).encode()

    limiter = lambda: collect.SecRateLimiter(max_rps=8.0, clock_fn=lambda: 0.0, sleep_fn=lambda s: None)
    run = lambda now, size, **k: collect.collect_sec_companyfacts(root, now, fetch=fetch, limiter=limiter(), batch_size=size, **k)
    now = datetime.now(UTC).replace(hour=12, minute=0, second=0, microsecond=0)  # the collector starts nothing in the 15 minutes before a publication
    run(now, 6)
    assert collect.behind(root, "sec_companyfacts", now) == 0 and run(now, 6, force=False)["status"] == "SKIPPED_FRESH"
    for n, day in enumerate((0, 7.5, 8.5, 9.5, 20, 30)):
        path = next((tmp_path / "Cache/sec_pit").glob(f"*{1000 + n}*"))
        at = (now - timedelta(days=day)).timestamp()
        __import__("os").utime(path, (at, at))
    __import__("os").utime(tmp_path / "Cache/sec_pit/.v13_compact_stamp", (0, 0))
    doc = pages_at(root, "sec_companyfacts", now)
    collect.write_stamped_cache(root, "sec_companyfacts", {**doc, "ciks": {}}, now=now - timedelta(hours=2))
    run(now, 2, force=False)
    assert pages_at(root, "sec_companyfacts", now)["late"] == {"all": [2, 1, 6, collect._iso(now)]}
    assert run(now, 2, force=False)["status"] != "SKIPPED_FRESH" and collect.behind(root, "sec_companyfacts", now) == 0


def pages_at(root, name, now):
    return collect.load_fresh_cache(root, name, now, ignore_age=True, merge_shards=False)["payload"]


def test_the_company_list_says_once_a_day_that_nothing_is_due(runtime, monkeypatch):
    cache = runtime.parent / "Cache/sec_companyfacts"
    cache.mkdir(parents=True)
    (cache / "company_tickers.json").write_text(json.dumps({str(i): {"cik_str": 1 + i, "ticker": f"T{i}", "title": "N"} for i in range(4)}), "utf-8")
    records = lambda *ages: {f"{1 + i:010d}": {"u": ago(a), "t": f"T{i}", "st": "OUT_OF_SCOPE_SIC"} for i, a in enumerate(ages)}
    write = lambda ages, hours: collect.write_stamped_cache(runtime, "sec_universe", {"records": records(*ages)}, now=NOW - timedelta(hours=hours))
    made = lambda: collect.load_fresh_cache(runtime, "sec_universe", NOW, ignore_age=True)["collected_at"]
    for hours, new in ((10, False), (80, True)):  # 80 hours without a new company looked like a dead job
        write((0, 3, 6, 7), hours)
        assert collect._g2(runtime, NOW)["status"] == "SKIPPED_FRESH" and (made() == collect._iso(NOW)) == new
    assert health._judge(next(c for c in health.CHECKS if c.logs == ("sec_universe",)), runtime, NOW, {})[0] == "ok"
    write((0, 9, 10, 40), 1)

    def broken(url):
        raise OSError("offline")

    collect._g2(runtime, NOW, V=broken, o=4)
    assert pages(runtime, "sec_universe")["late"] == {"all": [3, 2, 4, None]}


def test_the_longest_waiting_collector_goes_first(tmp_path, monkeypatch):
    seen = []
    monkeypatch.setattr(collect, "_slot_busy", lambda *a: False)
    monkeypatch.setattr(collect, "rights_gate", lambda *a: [])
    clock = [0.0]
    cost = {"news_radar": 400, "nonsec_fundamentals": 900}

    def job(name):
        def go(*a, **k):
            seen.append(name)
            clock[0] += cost.get(name, 1)
            return {"collector": name, "status": "OK"}
        return go

    for name, target in (("macro_industry", "collect_macro_industry"), ("public_events", "_f1"), ("zh_names", "_k2"), ("identity_shards", "collect_identity_shards"),
                         ("news_radar", "_i5"), ("sec_companyfacts", "collect_sec_companyfacts"), ("nonus_revenue", "_f0"), ("prices_fx", "collect_prices_fx_job"),
                         ("nonsec_fundamentals", "collect_nonsec_fundamentals"), ("tw_regulatory", "collect_tw_regulatory"), ("leopold_13f", "collect_leopold_13f"),
                         ("sec_filings", "collect_sec_filings"), ("universe_prices", "collect_universe_prices"), ("sec_universe", "_g2")):
        monkeypatch.setattr(collect, target, job(name))
    monkeypatch.setattr(collect, "overdue", lambda *a: False)

    def run(hour, seconds):
        seen.clear()
        return collect.run_all(tmp_path, now=NOW + timedelta(hours=hour), deadline_seconds=seconds, clock_fn=lambda: clock[0])["results"]

    order = list(collect.COLLECTOR_ORDER)
    run(0, 1650)
    assert seen == order
    result = run(1, 1000)  # the deadline cuts nonsec_fundamentals off and nobody after it gets a turn
    at = order.index("nonsec_fundamentals")
    assert seen == order[:at + 1] and [r["status"] for r in result[at + 1:]] == ["SKIPPED_DEADLINE"] * (len(order) - at - 1)
    run(2, 1650)
    assert seen == order[at:] + order[:at], "the one that was cut off and the ones without a turn"
    cost["nonsec_fundamentals"] = 5000  # it eats every run it is in
    turns = [run(hour, 1650) and list(seen) for hour in range(3, 9)]
    assert all(set(a) | set(b) | set(c) == set(order) for a, b, c in zip(turns, turns[1:], turns[2:])), turns
    collect._turns(tmp_path).write_text("[1]", "utf-8")  # a damaged file: the plain order again
    assert run(9, 60) and seen[0] == order[0]
    cost.update(dict.fromkeys(order, 500))  # the clock was a year ahead once; now a run has time for three jobs
    collect._turns(tmp_path).write_text(json.dumps(dict.fromkeys(order, "2027-12-25T10:20:00Z")), "utf-8")
    assert {name for hour in range(10, 18) if run(hour, 1400) for name in seen} == set(order)


def test_a_step_that_kills_the_run_does_not_keep_the_collectors_out(tmp_path, monkeypatch, capsys):
    """A backup drive that hangs, a crash in a database: the step may go first once, not every hour."""
    (tmp_path / "scripts").mkdir()
    (tmp_path / "scripts/v345_collect.py").write_text("", "utf-8")
    done = []

    class Killed(BaseException):
        pass

    def backup():
        raise Killed

    monkeypatch.setattr(collect, "_slot_busy", lambda *a: False)
    monkeypatch.setattr(collect, "run_all", lambda root, **k: done.append("collectors") or {"results": [], "failed": 0})
    monkeypatch.setattr(collect, "pool_step", lambda *a: "OK")
    monkeypatch.setattr(collect, "heal_stale_caches", lambda *a, **k: {})
    monkeypatch.setattr(collect, "last_steps", lambda *a: (("backup", 0, backup),))
    monkeypatch.setitem(sys.modules, "nonus_events", type("M", (), {"run": staticmethod(lambda *a: "OK"), "AFM_REVIEW_ENDS": "2099-01-01"}))
    collect._turns(tmp_path).parent.mkdir(parents=True)
    collect._turns(tmp_path).write_text("null", "utf-8")  # a damaged file must not end every run
    for _ in range(8):
        with pytest.raises(Killed):
            collect.main(["--runtime-root", str(tmp_path)])
    assert len(done) >= 4


def test_main_gives_the_left_over_time_to_the_jobs_it_did_not_reach(tmp_path, monkeypatch, capsys):
    (tmp_path / "scripts").mkdir()
    (tmp_path / "scripts/v345_collect.py").write_text("", "utf-8")
    done = []
    results = [{"collector": "macro_industry", "status": "OK"}, {"collector": "universe_prices", "status": "SKIPPED_DEADLINE"}]
    monkeypatch.setattr(collect, "run_all", lambda root, **k: {"results": results, "failed": 0})
    monkeypatch.setattr(collect, "pool_step", lambda *a: done.append("pool") or "OK")
    monkeypatch.setattr(collect, "heal_stale_caches", lambda *a, **k: done.append("heal"))
    monkeypatch.setattr(collect, "last_steps", lambda *a: (("backup", 0, lambda: done.append("backup")),))
    monkeypatch.setattr(collect, "drain_system_one", lambda *a: done.append("drain"))
    monkeypatch.setattr(collect, "catch_up", lambda root, left, skipped: done.append((skipped, 1800 < left() < 2281)))
    monkeypatch.setitem(sys.modules, "nonus_events", type("M", (), {"run": staticmethod(lambda *a: "OK")}))
    monkeypatch.setitem(sys.modules, "retention", type("M", (), {"run": staticmethod(lambda *a, **k: None)}))
    assert collect.main(["--runtime-root", str(tmp_path)]) == 0
    assert done == ["pool", "heal", "backup", "drain", (["universe_prices"], True)]


def test_the_steps_after_the_pool_go_first_when_the_last_run_had_no_time_for_them(tmp_path, monkeypatch, capsys):
    """A busy PC: the collectors and the pool use up every run for a day. Closes, notices, dates and the backup must still happen."""
    (tmp_path / "scripts").mkdir()
    (tmp_path / "scripts/v345_collect.py").write_text("", "utf-8")
    clock, start, done, crash = [0.0], [0.0], [], []

    def spend(seconds, *names):
        clock[0] = min(clock[0] + seconds, start[0] + collect.TASK_STOP_SECONDS)  # every child is cut off there
        done.extend(names)
        return "OK"

    def collectors(root, deadline_seconds, **k):
        if crash:
            raise crash.pop()
        spend(min(1650, deadline_seconds))
        return {"results": [], "failed": 0}

    monkeypatch.setattr(collect, "time", type("Clock", (), {"monotonic": staticmethod(lambda: clock[0])}))
    monkeypatch.setattr(collect, "_slot_busy", lambda *a: False)
    monkeypatch.setattr(collect, "run_all", collectors)
    monkeypatch.setattr(cp, "pool_stale", lambda *a: "")
    monkeypatch.setattr(collect, "pool_step", lambda *a: spend(600))
    monkeypatch.setattr(collect, "heal_stale_caches", lambda *a, seconds, **k: spend(min(200, seconds), "closes"))
    monkeypatch.setattr(collect, "last_steps", lambda *a: tuple((n, 180, lambda n=n: spend(60, n)) for n in ("earnings", "backup")))
    monkeypatch.setitem(sys.modules, "nonus_events", type("M", (), {"run": staticmethod(lambda *a: spend(5, "notices"))}))
    monkeypatch.setitem(sys.modules, "retention", type("M", (), {"run": staticmethod(lambda *a, **k: None)}))
    steps, hours = {"closes", "notices", "earnings", "backup"}, []

    def hour():
        done.clear()
        start[0] = clock[0] = start[0] + 3600
        collect.main(["--runtime-root", str(tmp_path)])
        hours.append(set(done))

    for _ in range(24):
        hour()
    assert all(a | b == steps for a, b in zip(hours, hours[1:])), hours
    monkeypatch.setattr(collect, "pool_step", lambda *a: spend(20))  # the load is gone: once more first, then after the pool as always
    hour()
    monkeypatch.setattr(collect, "pool_step", lambda *a: spend(20, "pool"))
    hour()
    assert done == ["pool", "notices", "closes", "earnings", "backup"]
    crash.append(RuntimeError("killed"))
    with pytest.raises(RuntimeError):
        hour()
    hour()
    assert done == ["notices", "closes", "earnings", "backup", "pool"], "a run that died had no time for them either"


def test_one_new_estimate_does_not_make_the_others_new(tmp_path):
    (tmp_path / "data/cache").mkdir(parents=True)
    pool = {"members": [{"symbol": s} for s in ("A", "B", "C", "NONE")]}
    (tmp_path / "data/cache/active_pool.json").write_text(json.dumps(pool), "utf-8")
    path = tmp_path / "data/cache/revenue_consensus_quarterly.json"
    check = next(c for c in health.CHECKS if c.logs == ("consensus",))
    for hours, status in (((1, 60, 70), "stale"), ((1, 2, 70), "ok"), ((1, 47, 47), "ok")):
        rows = {s: [{"captured_at": collect._iso(NOW - timedelta(hours=h))}] for s, h in zip("ABC", hours)}
        rows["LEFT"] = [{"captured_at": collect._iso(NOW - timedelta(days=90))}]  # no longer in the pool
        path.write_text(json.dumps(rows), "utf-8")
        __import__("os").utime(path, (NOW.timestamp(),) * 2)
        assert health._judge(check, tmp_path, NOW, {})[0] == status, hours


def test_failures_before_the_last_good_run_do_not_blame_a_quiet_group(tmp_path):
    """The US lines of a day are done by 05:00; three failed runs at noon and a good one after them are no failure of the US lines."""
    check = next(c for c in health.CHECKS if c.logs == ("universe_prices",) and c.source == "美股股價")
    lines = {"universe_prices": [(NOW - timedelta(hours=h), "FAILED", "") for h in (5, 4, 3)]}
    for quiet, missed, status in ((6, 0, "ok"), (44, 0, "ok"), (49, 0, "fail"), (6, 116, "stale"), (6, 115, "ok")):
        late = {"us": [missed, missed, 5790, collect._iso(NOW - timedelta(hours=quiet))]}
        collect.write_stamped_cache(tmp_path, "universe_prices", {"late": late}, now=NOW - timedelta(hours=1))
        assert health._judge(check, tmp_path, NOW, lines)[0] == status, (quiet, missed)
