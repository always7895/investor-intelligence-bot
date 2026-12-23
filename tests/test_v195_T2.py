"""Old bugs that had no guard, part 2 (audit map bugs-a rows 19 to 36): each test fails when its old bug is put back."""
import calendar
import itertools
import json
import os
import random
import subprocess
import urllib.error
from datetime import date, datetime, timedelta, timezone
from types import SimpleNamespace

import pytest

import bottleneck_top20_v3 as top20
import build_identity_shards as identity
import build_market_quotes_options as options
import build_price_shards as prices
import core_primitives as cp
import dynamic_pool as dp
import fetch_public_source_observations as taifex
import global_universe as gu
import industry_rotation as rotation
import publish_sealed_snapshot as publisher
import retention
import sec_core_b33 as sec_core
import sync_sealed_snapshot_kv as kv
import v342_cycle as cycle
import v342_sec_seal as seal
import v345_collect as vc
from tests.conftest import mk_facts

UTC = timezone.utc
NOW = datetime(2026, 12, 18, 12, 0, tzinfo=UTC)
TODAY = NOW.date()


def http_error(code):
    return urllib.error.HTTPError("https://example.test", code, "error", None, None)


def days_ago(days):
    return str(TODAY - timedelta(days=days))


def write_json(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, ensure_ascii=False), "utf-8")


def write_sec_tickers(root, tickers):
    rows = {str(i): {"cik_str": cik, "ticker": t, "title": t} for i, (t, cik) in enumerate(tickers.items())}
    write_json(vc.companyfacts_cache_dir(root) / "company_tickers.json", rows)


def fast_limiter():
    return vc.SecRateLimiter(max_rps=8.0, clock_fn=lambda: 0.0, sleep_fn=lambda s: None)


# ---- row 19: option suggestions ----


def test_high_strike_needs_low_delta_and_a_live_expiry():
    chain = [
        {"strike": 100.0 + i, "bid": 1.0, "ask": 1.02, "oi": 900, "volume": 90, "delta": 0.41 - 0.02 * i, "delta_exact": 0.41 - 0.02 * i}
        for i in range(1, 20)
    ]
    for size in range(1, 20):
        rows = chain[:size]
        for dte in (-30, -1, 0, 1, 20):
            tiers, _ = options.covered_call_tiers(rows, 100.0, dte, prepared=rows)
            assert bool(tiers) == (rows[-1]["delta_exact"] <= 0.2 and dte >= 0), (size, dte)
            assert not tiers or tiers[0]["delta"] <= 0.2


# ---- row 20: TAIFEX end-of-day file ----


def test_taifex_file_with_mixed_dates_duplicates_or_partial_prices_is_refused():
    rng = random.Random(20)
    base = dict.fromkeys(taifex.FIELDS, "") | {
        "Date": "20261214", "Contract": "TXO", "ContractMonth(Week)": "202612", "StrikePrice": "1", "CallPut": "買權", "TradingSession": "一般",
    }
    retrieved = datetime(2026, 12, 14, 20, tzinfo=UTC)
    parse = lambda rows: taifex.parse(rows, retrieved, "")
    strikes = [base | {"StrikePrice": str(k), "CallPut": side} for k in range(1, 8) for side in ("買權", "賣權")]
    assert len(parse(strikes)) == 14
    for _ in range(60):
        at = rng.randrange(len(strikes))
        other_day = strikes[:at] + [strikes[at] | {"Date": rng.choice(["20261211", "20261210"])}] + strikes[at + 1 :]
        with pytest.raises(ValueError, match="MIXED_DATES"):
            parse(other_day)
        duplicate = strikes[at] | {"StrikePrice": strikes[at]["StrikePrice"] + rng.choice(["", ".0", ".00"])}
        with pytest.raises(ValueError, match="DUPLICATE"):
            parse([*strikes, duplicate])
        ohlc = {name: rng.choice(["", "1", "2", "3"]) for name in ("Open", "High", "Low", "Close")}
        values = [int(v) if v else None for v in ohlc.values()]
        o, h, l, c = values
        valid = values == [None] * 4 or (None not in values and l <= o <= h and l <= c <= h)
        if valid:
            assert parse([base | ohlc])[0]["high"] == h
        else:
            with pytest.raises(ValueError, match="OHLC"):
                parse([base | ohlc])


# ---- row 21: KV retry classes ----


@pytest.mark.parametrize(
    "stderr, retried",
    [("HTTP 503", True), ("HTTP 429", True), ("[code: 7009]", True), ("[code: 10000]", True), ("ECONNRESET", True),
     ("[code: 10048]", False), ("[code: 10048] HTTP 429", False), ("something else", False)],
)
def test_kv_retry_only_for_transient_and_auth_errors(monkeypatch, stderr, retried):
    calls = []
    monkeypatch.setattr(kv, "_run_cli", lambda args: calls.append(args) or subprocess.CompletedProcess(args, 1, "", stderr))
    monkeypatch.setattr(kv.time, "sleep", lambda seconds: None)
    assert kv._run_with_retry(["kv", "key", "get", "k"]).returncode == 1
    assert len(calls) == (kv.ATTEMPTS if retried else 1)


# ---- row 22: Taiwan monthly history ----


def test_older_monthly_filing_never_overwrites_a_newer_one():
    for stored, new in itertools.product(range(1, 29), repeat=2):
        old_row = {"2026-11": {"revenue_twd": 1, "filed": f"2026-12-{stored:02d}"}}
        new_row = {"2026-11": {"revenue_twd": 2, "filed": f"2026-12-{new:02d}"}}
        merged = vc.merge_monthly_history(old_row, new_row)["2026-11"]
        assert merged["revenue_twd"] == (2 if new >= stored else 1)


# ---- row 23: options observations file ----


def test_options_file_is_used_only_from_0_to_12_hours_old():
    for minutes in range(-5 * 60, 20 * 60, 7):
        stamp = (NOW - timedelta(minutes=minutes)).strftime("%Y-%m-%dT%H:%M:%SZ")
        document = {"schema": "v213-market-observations-v2", "generated_at": stamp}
        assert bool(publisher.fresh_observations(document, NOW)) == (0 <= minutes <= 720), minutes


# ---- row 24: terminal reason and usable day ----


def test_terminal_reason_does_not_depend_on_filing_order():
    day = date(2026, 6, 1)
    for filings in itertools.permutations([("8-K", "1.03"), ("8-K", "2.01"), ("25", ""), ("6-K", "")], 3):
        recent = {
            "form": [form for form, _ in filings],
            "items": [items for _, items in filings],
            "filingDate": [str(day)] * 3,
            "primaryDocDescription": ["merger agreement"] * 3,
        }
        expected = "BANKRUPTCY" if ("8-K", "1.03") in filings else "MERGER"
        for sic in ("6770", "3674"):
            assert prices.terminal_reason(recent, day, day, sic) == expected, (filings, sic)


def test_filing_is_usable_on_the_next_weekday():
    for offset in range(400):
        filed = date(2026, 1, 1) + timedelta(days=offset)
        usable = gu.usable_day(filed)
        between = [filed + timedelta(days=n) for n in range(1, (usable - filed).days)]
        assert usable > filed and usable.weekday() < 5 and all(d.weekday() >= 5 for d in between)


# ---- row 25: EDGAR full index ----


def test_quarter_index_fetched_before_quarter_end_is_fetched_again(tmp_path):
    now = datetime(2027, 1, 20, tzinfo=UTC)
    for offset in range(-40, 15):
        fetched = date(2026, 12, 31) + timedelta(days=offset)
        write_json(tmp_path / "2026Q4.json", {"fetched": f"{fetched}T12:00:00Z", "filers": {}})
        urls = []
        identity.refresh(tmp_path, now.date(), now, lambda url: urls.append(url) or b"", n=2)
        assert any("2026/QTR4" in url for url in urls) == (offset < 2), offset


# ---- row 27: SEC filings collector ----


def filings_runtime(tmp_path, names):
    root = tmp_path / "rt"
    write_json(root / "data/cache/active_pool.json", {"members": [{"symbol": s, "rank": i} for i, s in enumerate(names, 1)], "evicted": []})
    write_sec_tickers(root, {s: 1000 + i for i, s in enumerate(names)})

    def run(now, failing=()):
        def fetch(url):
            cik = int(url.rsplit("CIK", 1)[1][:10])
            if names[cik - 1000] in failing:
                raise OSError("offline")
            recent = {"form": ["8-K"], "filingDate": [days_ago(5)], "accessionNumber": ["0000001000-26-000001"], "primaryDocument": ["a.htm"], "items": ["4.02"]}
            return json.dumps({"cik": cik, "name": "Co", "filings": {"recent": recent}}).encode()

        result = vc.collect_sec_filings(root, now, fetch=fetch, limiter=fast_limiter())
        return result["status"], vc.load_fresh_cache(root, "sec_filings", now)["payload"]

    return run


def test_sec_filings_failure_keeps_records_and_a_partial_run_is_resumed(tmp_path):
    rng = random.Random(27)
    names = [f"AB{c}" for c in "CDEFGHJK"]
    for trial in range(6):
        run = filings_runtime(tmp_path / str(trial), names)
        status, first = run(NOW)
        assert status == "OK" and first["complete"] and run(NOW + timedelta(minutes=5))[0] == "SKIPPED_FRESH"
        failing = set(rng.sample(names, rng.randint(1, 8)))
        later = NOW + timedelta(days=2)
        status, second = run(later, failing)
        assert status == "PARTIAL" and not second["complete"]
        for name in names:
            record = second["records"][name]
            assert record["k8"] == first["records"][name]["k8"], "a failed fetch must not drop the stored filings"
            assert record.get("f", 0) == (name in failing)
            assert (record["u"] == first["records"][name]["u"]) == (name in failing)
        status, third = run(later + timedelta(minutes=30))
        assert status == "OK" and third["complete"], "a PARTIAL cache is not fresh"


def test_sec_filings_budget_stop_charges_no_company(tmp_path, monkeypatch):
    names = [f"AB{c}" for c in "CDEFGHJK"]
    for budget in range(1, 9):
        run = filings_runtime(tmp_path / str(budget), names)
        _, first = run(NOW)
        with monkeypatch.context() as patch:
            patch.setattr(vc, "SEC_FILINGS_MAX_REQUESTS", budget)
            status, second = run(NOW + timedelta(days=2))
        assert status == ("OK" if budget == 8 else "PARTIAL")
        old = [s for s in names if second["records"][s] == first["records"][s]]
        assert len(old) == 8 - budget
        assert not any("f" in record or "st" in record for record in second["records"].values())


# ---- row 28: non-US collector breakers ----


def test_non_us_collector_stops_after_three_429_or_eight_network_errors(tmp_path, monkeypatch):
    rng = random.Random(28)
    symbols = [f"S{i:02d}.DE" for i in range(30)]
    document = {"timeseries": {"result": [{"meta": {"symbol": ["X"], "type": ["quarterlyTotalRevenue"]}, "quarterlyTotalRevenue": [
        {"asOfDate": f"{y}-{md}", "currencyCode": "EUR", "reportedValue": {"raw": 1e9}} for y in (2025, 2026) for md in ("03-31", "06-30", "09-30")]}]}}
    body = json.dumps(document).encode()
    monkeypatch.setattr(vc, "rights_gate", lambda root, name, now: [] if name == "nonsec_fundamentals" else ["closed in this test"])
    monkeypatch.setattr(gu, "select_nonsec_batch", lambda *a, **k: (list(symbols), 7, 30))
    plans = [["429"] * 30, ["net"] * 30, *([rng.choice(["ok", "429", "429", "net", "net", "net", "net"]) for _ in symbols] for _ in range(6))]
    for number, plan in enumerate(plans):
        limited = network = expected = 0
        for outcome in plan:  # the rule itself: a run of 429s or of network errors stops the loop, anything else resets it
            if limited >= 3 or network >= 8:
                break
            expected += 1
            limited = limited + 1 if outcome == "429" else 0
            network = network + 1 if outcome == "net" else 0
        asked = []

        def fetch(url):
            symbol = next(s for s in symbols if s in url)
            if symbol not in asked:
                asked.append(symbol)
            outcome = plan[symbols.index(symbol)]
            if outcome == "429":
                raise http_error(429)
            if outcome == "net":
                raise OSError("offline")
            return body

        vc.collect_nonsec_fundamentals(tmp_path / str(number) / "rt", NOW, fetch=fetch, force=True, sleep_fn=lambda s: None)
        assert asked == symbols[:expected], plan


# ---- row 29: SEC companyfacts collector ----


def companyfacts_run(root, bad, now=NOW, size=12, batch=None):
    def fetch(url):
        if url == vc.SEC_TICKERS_URL:
            return json.dumps({str(i): {"cik_str": 1000 + i, "ticker": f"T{i}", "title": "N"} for i in range(size)}).encode()
        cik = int(url.rsplit("CIK", 1)[1][:10])
        if cik - 1000 in bad:
            return bad[cik - 1000](cik)
        return json.dumps({"cik": cik, "facts": {"us-gaap": {}}}).encode()

    result = vc.collect_sec_companyfacts(root, now, fetch=fetch, limiter=fast_limiter(), batch_size=batch or size)
    return result, vc.load_fresh_cache(root, "sec_companyfacts", now)["payload"]


def offline(cik):
    raise OSError("offline")


def wrong_company(cik):
    return json.dumps({"cik": cik + 1, "facts": {"us-gaap": {}}}).encode()


def test_companyfacts_mass_outage_is_not_charged_to_companies(tmp_path):
    rng = random.Random(29)
    for failing in range(7):
        bad = dict.fromkeys(rng.sample(range(12), failing), offline)
        result, payload = companyfacts_run(tmp_path / str(failing) / "rt", bad)
        assert result["failed"] == failing and result["fetched"] == 12 - failing
        assert set(payload["fails"]) == (set() if failing >= 3 else {f"{1000 + i:010d}" for i in bad})


def test_companyfacts_body_of_another_company_is_never_stored(tmp_path):
    root = tmp_path / "rt"
    result, payload = companyfacts_run(root, {4: wrong_company})
    stored = {p.name for p in (vc.companyfacts_cache_dir(root) / "ciks").glob("CIK*.json")}
    assert stored == {f"CIK{1000 + i:010d}.json" for i in range(12) if i != 4}
    assert "0000001004" in payload["fails"] and "0000001004" not in payload["ciks"]


def test_companyfacts_quarantine_needs_a_run_that_worked(tmp_path):
    for others_work in (True, False):
        root = tmp_path / str(others_work) / "rt"
        for run in range(4):
            # one company in the universe is the "nothing worked" case: no other fetch proves that SEC itself is fine
            _, payload = companyfacts_run(root, {0: wrong_company}, now=NOW + timedelta(hours=2 * run), size=2 if others_work else 1)
        assert payload["quarantined"] == int(others_work)


# ---- row 30: publish step ----


def publish(monkeypatch, root, *, blobs=40, elapsed=0, retain=False, uploaded=True, finished=NOW):
    """Run the real _publish with fake steps; return the order of what happened and the answer."""
    run, fallback = root / "run", root / "fallback"
    write_json(run / "objects.json", {str(i): 0 for i in range(blobs)})
    fallback.mkdir()
    events, clock = [], [0.0]

    def option_step(*a, **k):
        clock[0] += elapsed

    monkeypatch.setattr(cycle, "real_refresh", lambda root: None)
    monkeypatch.setattr(cycle, "real_macro", lambda *a, **k: None)
    monkeypatch.setattr(cycle, "real_options", option_step)
    monkeypatch.setattr(cycle, "real_assemble", lambda root: run)
    monkeypatch.setattr(cycle, "valid_plan", lambda run: ({}, "x", 1))
    monkeypatch.setattr(cycle, "_s1_publish_gate", lambda *a: None)
    monkeypatch.setattr(cycle, "_s", lambda root, run: fallback)
    monkeypatch.setattr(cycle, "would_retain_no_change", lambda run: retain)
    monkeypatch.setattr(cycle, "upload_option_blobs", lambda *a: events.append("upload") or uploaded)
    monkeypatch.setattr(cycle, "time", SimpleNamespace(monotonic=lambda: clock[0]))
    monkeypatch.setattr(cycle.clock, "now", lambda: finished)
    answer = {"status": "PUBLISHED_READBACK_CONFIRMED", "pointer_state": "READBACK_CONFIRMED"}
    monkeypatch.setattr(cycle, "actual_sync", lambda root, target: events.append(target.name) or answer)
    return events, lambda: cycle._publish(root, NOW)


def test_publish_stops_when_the_utc_day_changed_before_sync(monkeypatch, tmp_path):
    for hours in range(-1, 30):
        root = (tmp_path / str(hours + 1)).resolve()
        root.mkdir()
        finished = NOW + timedelta(hours=hours)
        with monkeypatch.context() as patch:
            events, go = publish(patch, root, blobs=1, finished=finished)
            if finished.date() == TODAY:
                assert go()["pointer_state"] == "READBACK_CONFIRMED" and events == ["run"]
            else:
                with pytest.raises(cycle.CycleDenied, match="V342_SLOT_DAY_CHANGED"):
                    go()
                assert events == []


def test_option_blobs_are_uploaded_only_in_time_and_when_something_changed(monkeypatch, tmp_path):
    cases = itertools.product((0, 1900, 2299, 2301, 2900), (True, False), (True, False))
    for number, (elapsed, retain, uploaded) in enumerate(cases):
        root = (tmp_path / str(number)).resolve()
        root.mkdir()
        with monkeypatch.context() as patch:
            events, go = publish(patch, root, elapsed=elapsed, retain=retain, uploaded=uploaded)
            answer = go()
        in_time = elapsed <= 2300
        expected = ["run"] if retain else ["upload", "run" if uploaded else "fallback"] if in_time else ["fallback"]
        assert events == expected, (elapsed, retain, uploaded)
        assert answer["options_published"] == (in_time and uploaded and not retain)


def test_option_blob_is_reused_only_in_the_first_half_of_its_life(monkeypatch, tmp_path):
    ttl = kv.BLOB_TTL_SECONDS
    now = 2e9
    ages = {f"{i:064x}": age for i, age in enumerate([0, 60, 0.3 * ttl, 0.49 * ttl, 0.51 * ttl, 0.9 * ttl, 1.5 * ttl, 4 * ttl, -60, None])}
    write_json(tmp_path / "objects.json", {kv.BLOB_PREFIX + sha: "body" for sha in ages})
    ledger, store = {sha: now - age for sha, age in ages.items() if age is not None}, {}
    reservation = SimpleNamespace(authorize=lambda now: True, select=lambda name: None, remaining=99)
    policy = SimpleNamespace(PublicationWriteBudget=lambda path: None, PublicationWriteReservation=lambda *a: reservation)
    monkeypatch.setattr(cycle, "write_policy", policy)
    monkeypatch.setattr(cycle, "time", SimpleNamespace(time=lambda: now))
    monkeypatch.setattr(kv, "load_ledger", lambda: ledger)
    monkeypatch.setattr(kv, "save_ledger", lambda value: None)
    monkeypatch.setattr(kv, "client_put", lambda key, path, ttl: store.setdefault(key, path.read_text()) is not None)
    monkeypatch.setattr(kv, "client_get", store.get)
    # a bulk start that is not available falls back to one write and one read per key
    monkeypatch.setattr(kv, "_bulk_put", lambda items, stage: kv.ATTEMPTS, raising=False)
    monkeypatch.setattr(kv, "_bulk", lambda keys, path: {}, raising=False)
    assert cycle.upload_option_blobs(tmp_path, tmp_path)
    assert set(store) == {kv.BLOB_PREFIX + sha for sha, age in ages.items() if age is None or not 0 <= age < ttl / 2}


# ---- row 31: last-good snapshot in KV ----

RUN = "20261218T090000Z-0123456789ab"
CORE = "20261217T090000Z-0123456789ab"


def sealed_store():
    manifest = {"run_id": RUN, "core_run_id": CORE, "objects": {"blob": {"sha256": kv.sha("x"), "utf8_bytes": 1}}}
    key, body = f"snapshot:{RUN}:{kv.carry.SEALED_MANIFEST_KEY}", json.dumps(manifest)
    pointer = json.dumps({"run_id": RUN, "seal_sha256": kv.sha(body)})
    return key, {"snapshot:current": pointer, key: body, kv.BLOB_PREFIX + kv.sha("x"): "x"}


def test_any_changed_byte_in_the_sealed_manifest_is_refused(monkeypatch):
    key, store = sealed_store()
    monkeypatch.setattr(kv, "client_get", store.get)
    assert kv._e()[4]["run_id"] == RUN
    good = store[key]
    for at, new in itertools.product(range(len(good)), "0 "):
        store[key] = good[:at] + new + good[at + 1 :]
        if store[key] != good:
            with pytest.raises(ValueError):
                kv._e()


def test_last_good_is_not_confirmed_when_the_pointer_moved_meanwhile(monkeypatch, tmp_path):
    _, store = sealed_store()
    monkeypatch.setattr(kv.carry, "ranking_from_objects", lambda *a: {})
    monkeypatch.setattr(kv.carry, "confirm_snapshot", lambda path: None)
    monkeypatch.setattr(kv.carry, "confirmed_snapshot", lambda root: "CONFIRMED")
    for moved in (False, True):
        reads = []

        def get(key):
            reads.append(key)
            later = moved and reads.count("snapshot:current") > 1
            return json.dumps({"run_id": CORE}) if key == "snapshot:current" and later else store.get(key)

        monkeypatch.setattr(kv, "client_get", get)
        root = tmp_path / str(moved)
        assert kv._discover_last_good(root) == ((None, False) if moved else ("CONFIRMED", False))
        assert (root / RUN).exists() == (not moved)


def test_pruning_keeps_the_core_run_the_confirmed_snapshot_uses(tmp_path):
    names = [f"202612{day:02d}T090000Z-0123456789ab" for day in range(1, 11)]
    for number, (confirmed, core) in enumerate(itertools.product((2, 5), (0, 3, 6))):
        runtime = tmp_path / str(number)
        root = runtime / "data/v342-snapshots"
        for name in names:
            (root / name).mkdir(parents=True)
        key = f"snapshot:{names[confirmed]}:{kv.carry.SEALED_MANIFEST_KEY}"
        write_json(root / names[confirmed] / "objects.json", {key: json.dumps({"core_run_id": names[core]})})
        write_json(root / kv.carry.CONFIRMED_NAME, {"run_id": names[confirmed]})
        for age, name in enumerate(reversed(names)):
            os.utime(root / name, (NOW.timestamp() - age, NOW.timestamp() - age))
        rule = next(rule for rule in retention.RULES if rule.key == "snapshots")._replace(keep=2)
        gone = {path.name for path in retention.plan(rule, runtime, NOW.timestamp())}
        assert gone == set(names) - {names[confirmed], names[core], *names[-2:]}


# ---- row 32: unconfirmed last bar ----


def test_unconfirmed_jump_of_the_last_bar_is_not_the_published_price(monkeypatch, tmp_path):
    monkeypatch.setattr(prices.price_gate, "price_provider_admitted", lambda *a, **k: True)
    days = [d for d in (TODAY - timedelta(days=n) for n in range(60, 0, -1)) if d.weekday() < 5]
    stamps = [int(datetime(d.year, d.month, d.day, 14, 30, tzinfo=UTC).timestamp()) for d in days]
    for move in (-0.9, -0.7, -0.61, -0.55, -0.5, -0.1, 0.0, 0.3, 0.59, 0.61, 1.0, 4.0):
        closes = [100.0] * (len(days) - 1) + [100.0 * (1 + move)]
        chart = {"meta": {"currency": "USD"}, "timestamp": stamps, "indicators": {"quote": [{"close": closes}], "adjclose": [{"adjclose": closes}]}}
        body = json.dumps({"chart": {"result": [chart], "error": None}}).encode()
        result = prices.collect_prices_fx(
            now=NOW, symbols=["NVDA"], fetch_fn=lambda url, **k: (body, {}), shares_map={}, lineage_map={}, adr_map={},
            min_interval=0.0, sleep_fn=lambda s: None, root=tmp_path,
        )["symbols"]["NVDA"]
        jumped = abs(move) > 0.6 or move == -0.5  # a half price looks like an unrecorded 2:1 split
        assert result["price"] == pytest.approx(100.0 if jumped else closes[-1]), move
        assert result["asof"] == str(days[-2] if jumped else days[-1])
        assert ("最新報價跳動未確認" in (result.get("outlier_note") or "")) == jumped


# ---- row 33: company card inputs ----


def test_news_heat_needs_the_gate_and_a_recent_date(tmp_path):
    root = tmp_path / "rt"
    cases = [(gate, age) for gate in (True, False, None, "yes", 1) for age in range(-2, 12)]
    write_sec_tickers(root, {f"H{i}": i + 1 for i in range(len(cases))})
    heat = [{"cik": i + 1, "last_seen": days_ago(age), "mentions": 3, "n_sources": 2, "gate_ok": gate} for i, (gate, age) in enumerate(cases)]
    vc.write_stamped_cache(root, "news_radar", {"heat": heat}, now=NOW)
    assert set(seal.radar_heat(root, NOW)) == {f"H{i}" for i, (gate, age) in enumerate(cases) if gate is True and 0 <= age <= 7}


def test_public_events_older_than_a_week_are_not_shown(tmp_path):
    path = tmp_path / "events.json"
    event = {"symbol": "MU", "published_on": days_ago(1), "headline_zh": "重大訂單", "source_url": "https://www.sec.gov/x", "status": "PRIMARY_REVIEWED"}
    for hours in range(-3, 24 * 9, 3):
        write_json(path, {"retrieved_at": (NOW - timedelta(hours=hours)).strftime("%Y-%m-%dT%H:%M:%SZ"), "events": [event]})
        assert bool(seal.events(tmp_path, NOW, path)) == (0 <= hours <= 7 * 24), hours


def test_13f_exit_shows_the_value_before_the_exit(tmp_path):
    path = tmp_path / "13f.json"
    for action, before, after, calls in itertools.product(("EXIT", "ADD", "TRIM"), (5e6, 7e6), (0, 3e6), (0, 1e6)):
        row = {"ticker": "MU", "action": action, "shares_change_pct": None, "value_before_usd": before, "value_after_usd": after,
               "call_before_usd": calls, "call_after_usd": 2 * calls}
        document = {"refresh_status": "COMPLETE", "filing": {"period": "2026-09-30"}, "positions": [], "exits": [row]}
        write_json(path, document)
        assert seal.f13(tmp_path, NOW, path)["MU"][3] == (before + calls if action == "EXIT" else after + 2 * calls)


def test_adr_option_line_needs_a_real_bid_and_100_open_interest(tmp_path):
    write_json(tmp_path / "config/option-adr-map-v1.json", {"listings": {"2330.TW": {"adr": "TSM"}}})
    for bid, open_interest in itertools.product((None, 0, 0.5), (None, 0, 50, 99, 100, 500)):
        suggestion = {"role": "BALANCED", "bid": bid, "oi": open_interest, "iv": 0.4, "delta": 0.3}
        rows = {"TSM": {"weekly": {"expiry": "2026-12-24", "dte": 6, "suggestions": [suggestion]}}}
        shown = seal._adr_cycles(tmp_path, "2330.TW", rows)
        assert bool(shown) == (bid == 0.5 and (open_interest or 0) >= 100), (bid, open_interest)


def test_a_live_member_is_never_also_shown_as_evicted(monkeypatch):
    row = {"evicted_on": days_ago(2), "last_rank": 9, "last_score": 50.0, "reason": "PHASE_BROKEN"}
    names = ["MU", "SEZL", "ALAB", "TSM"]
    monkeypatch.setattr(cp, "evicted", lambda root, today: {name: dict(row) for name in names})
    for size in range(5):
        for live in itertools.combinations(names, size):
            report = {"universe": [{"ticker": name.lower()} for name in live], "generated_at": f"{TODAY}T09:00:00Z"}
            assert set(seal.evicted_rows(report)) == set(names) - set(live)


# ---- row 34: corporate actions, fact binding, currency units ----


def test_corporate_action_dates_must_be_in_order():
    deal = {
        "target_market": "US", "target_symbol": "LITE", "acquirer_market": "US", "acquirer_symbol": "MRVL", "kind": "ALL_STOCK", "exchange_ratio": 4.5,
        "cash_per_share": None, "currency": None, "expected_close": "2027-06-30", "status": "PENDING",
        "source_url": "https://www.sec.gov/Archives/edgar/data/1633978/000119312526442758/d1.htm",
    }
    days = ["2026-11-02", "2026-11-03", "2026-11-04"]
    for announced, status_on, source_date, review_by in itertools.product(days, days, days, [None, *days]):
        entry = deal | {"announced_on": announced, "status_on": status_on, "source_date": source_date, "review_by": review_by}
        raw = json.dumps({"schema_version": 1, "entries": [entry]}).encode()
        if announced <= status_on <= source_date and (review_by is None or announced <= review_by):
            assert len(top20.load_actions_bytes(raw, today=TODAY)["entries"]) == 1
        else:
            with pytest.raises(ValueError, match="CORPORATE_ACTION_CHRONOLOGY"):
                top20.load_actions_bytes(raw, today=TODAY)


def test_a_fact_is_never_bound_to_another_company():
    for fact_cik, filer_cik in itertools.product((1, 2, 3), repeat=2):
        fact = {"cik": fact_cik, "accession": "0000000001-26-000001", "filed": "2026-11-01", "form": "10-Q"}
        submissions = {"cik": filer_cik, "recent": [dict(fact)], "history": []}
        reason = sec_core.bind_fact_to_submissions(fact, submissions, None)[1]
        assert reason == ("FULL_RECENT" if fact_cik == filer_cik else "CROSS_CIK_REFUSED")


def test_quality_facts_keep_only_the_reporting_currency():
    units = {"USD": [{"val": 1}], "EUR": [{"val": 2}], "JPY": [{"val": 3}]}
    for size in range(4):
        for present in itertools.combinations(units, size):
            facts = {"facts": {"us-gaap": {"Revenues": {"label": "R", "units": {u: units[u] for u in present}}, "Other": {"units": {"shares": []}}}}}
            for target in units:
                kept = dp._m(facts, target)["facts"]
                assert kept == ({"us-gaap": {"Revenues": {"label": "R", "units": {target: units[target]}}}} if target in present else {})


def test_foreign_currency_revenue_without_an_exchange_rate_fails_closed():
    config = dp.load_config()
    for unit in ("USD", "EUR", "JPY", "CNY"):
        facts = mk_facts({"Revenues": [1e9, 1.1e9, 1.2e9, 1.3e9, 1.8e9, 2e9, 2.2e9, 2.5e9]}, unit=unit)
        series = {"2026-09-30": {"unit": unit, "val": 2.5e9, "start": "2026-07-01", "end": "2026-09-30"}}
        metrics = {"quarter_end": "2026-09-30", "revenue_ttm": 8.5e9, "revenue_yoy": 0.9, "revenue_yoy_prev": 0.8}
        for rates in (None, {}, {unit: None}, {unit: 0.0}, {unit: float("nan")}, {unit: 1.0}):
            known = unit == "USD" or (rates or {}).get(unit) == 1.0
            reason = dp.check(facts, dict(metrics), None, TODAY, config, rev_series=series, fx_rates=rates)[0]
            assert (reason == "REVENUE_UNIT_NON_USD") == (not known), (unit, rates)


# ---- row 35: point in time, year to date ----


def test_terminal_status_is_visible_only_from_its_date():
    connection = gu.connect(":memory:")
    first = date(2026, 1, 1)
    rows = [(f"S{i:03d}", "DELISTED", str(first + timedelta(days=i)), "2026-12-18T00:00:00Z", "test") for i in range(200)]
    connection.executemany("INSERT INTO symbol_terminal VALUES (?,?,?,?,?)", rows)
    for asof in range(-3, 205, 4):
        visible = gu.terminals_asof(connection, first + timedelta(days=asof))
        assert set(visible) == {f"S{i:03d}" for i in range(200) if i <= asof}
    gu.close_safely(connection)


def test_year_to_date_below_its_own_quarter_gives_no_ltm():
    row = lambda start, end, value, filed: {"start": start, "end": end, "val": value, "filed": filed, "form": "10-Q"}
    facts = [row("2025-01-01", "2025-12-31", 100.0, "2026-02-15"), row("2025-01-01", "2025-06-30", 50.0, "2025-08-01"),
             row("2026-01-01", "2026-06-30", 60.0, "2026-08-01")]
    pit = {"facts": {"us-gaap": {"Revenues": {"units": {"USD": facts}}}}}
    for quarter in range(5, 100):
        ltm = cp.ltm_from_ytd(pit, "us-gaap:Revenues", {"2026-06-30": {"unit": "USD", "val": float(quarter)}})
        assert ltm == (110.0 if quarter <= 60 else None), quarter


# ---- row 36: smaller source guards ----


def test_backtest_member_without_a_listing_in_the_window_is_left_out():
    asof = date(2026, 6, 1)
    window = str(asof - timedelta(days=gu.WINDOW_DAYS))
    filings = {1: [("2026-05-01", "10-Q")]}
    for listing, expected in (({}, 1), ({1: None}, 0), ({1: "2000-01-01"}, 0), ({1: str(date.fromisoformat(window) - timedelta(days=1))}, 0), ({1: window}, 1), ({1: "2026-05-29"}, 1)):
        members, counts = gu.legacy_members(asof, [{"cik": 1, "name": "Acme Corp", "ticker": "ACME"}], set(), filings, {1: "3674"}, listing)
        assert len(members) == expected and counts["buckets"]["NO_LISTING_IN_WINDOW"] == 1 - expected, listing


def test_terminal_answer_without_the_301_day_field_is_asked_again():
    for term, old in itertools.product(("MERGER", "BANKRUPTCY", "NO_TERMINAL_FORM"), (True, False)):
        answer = {"term": term, "tu": str(TODAY), **({} if old else {"x301d": None})}
        assert prices.needs_terminal({"bt": True, "cik": 7, "lines": []}, {}, TODAY, {"0000000007": answer}) == old


def test_zero_or_missing_bid_is_not_a_quote():
    assert [options._y(v) for v in (None, "", " ", "-", "--", "N/A", 0, 0.0, "0", "0.00")] == [None] * 10
    for cents in range(1, 300):
        assert options._y(cents / 100) == options._y(f"{cents / 100}") == cents / 100


def test_nasdaq_response_above_the_size_limit_is_refused(monkeypatch):
    monkeypatch.setattr(cp, "NASDAQ_MAX_BYTES", 100)
    for size in (0, 1, 99, 100, 101, 500):
        for step in (7, 100, 1000):
            body = b"x" * size
            response = SimpleNamespace(status_code=200, close=lambda: None, iter_content=lambda chunk_size: (body[i : i + step] for i in range(0, size, step)))
            monkeypatch.setattr(options._j1, "nq", SimpleNamespace(get=lambda *a, **k: response), raising=False)
            request = SimpleNamespace(full_url="https://api.nasdaq.com/x", header_items=lambda: [])
            if size <= 100:
                assert options._nq0(request).read() == body
            else:
                with pytest.raises(ValueError, match="PUBLIC_RESPONSE_SIZE_LIMIT"):
                    options._nq0(request)


def test_bls_cache_is_used_for_35_days_at_most(tmp_path):
    cache, config = tmp_path / "bls.json", rotation.load_config()

    def offline_post(*a, **k):
        raise OSError("offline")

    for age in range(0, 60):
        write_json(cache, {"retrieved_on": days_ago(age), "series": {"PCU1": [["2026-10-01", 1.5]]}})
        read = lambda: rotation.bls_series(["PCU1"], offline_post, config, start_year=2025, end_year=2026, receipts=[], cache=cache, today=TODAY)
        if age <= 35:
            assert read() == {"PCU1": [(date(2026, 10, 1), 1.5)]}
        else:
            with pytest.raises(rotation.RotationError, match="CACHE_STALE"):
                read()


def test_nasdaq_directory_drops_test_issues_and_etfs(monkeypatch):
    monkeypatch.setattr(sec_core, "MIN_SOURCE_LISTINGS", 1)
    header = "Symbol|Security Name|Market Category|Test Issue|Financial Status|Round Lot Size|ETF|NextShares"
    cases = list(itertools.product("QGS", "NY", "NY"))
    lines = [f"A{chr(65 + i)}|Acme Common Stock|{market}|{test}|N|100|{etf}|N" for i, (market, test, etf) in enumerate(cases)]
    listed, total = sec_core.parse_nasdaq_directory("\n".join([header, *lines, "File Creation Time: 1218202621:30|||||||"]).encode())
    assert total == 12 and set(listed) == {f"A{chr(65 + i)}" for i, (m, test, etf) in enumerate(cases) if m in "QG" and test == etf == "N"}


def test_6k_fourth_quarter_belongs_to_the_year_before_the_filing():
    ends = {"first": "03-31", "second": "06-30", "third": "09-30", "fourth": "12-31"}
    for year, (word, end) in itertools.product((2026, 2027), ends.items()):
        filed = f"{year + 1}-01-15" if word == "fourth" else f"{year}-{int(end[:2]) + 1:02d}-16"
        text = f"<p>HSINCHU, Taiwan, R.O.C., {filed[:4]} - TSMC today announced consolidated revenue of NT$1,046.09 billion for the {word} quarter.</p>"
        rows = vc.parse_sec_6k_exhibit(text.encode(), filed=filed, source_url="https://www.sec.gov/Archives/edgar/data/1046179/x.htm")
        assert [(r["end"], r["val"], r["unit"]) for r in rows] == [(f"{year}-{end}", 1046.09e9, "TWD")]


def tw_month(code, month, filed, value="1,000"):
    roc = lambda day, size: f"{int(day[:4]) - 1911}{day[4:].replace('-', '')}"[:size]
    return {
        "公司代號": code, "公司名稱": "測試", "產業別": "半導體業", "資料年月": roc(month, 5), "出表日期": roc(filed, 7), "營業收入-當月營收": value,
        "營業收入-去年同月增減(%)": "10", "累計營業收入-前期比較增減(%)": "12", "累計營業收入-當月累計營收": "9,000",
    }


def test_taiwan_month_filed_before_the_month_ended_is_dropped():
    for month in range(1, 13):
        last = calendar.monthrange(2026, month)[1]
        for offset in (-3, -1, 0, 1, 10):
            filed = date(2026, month, last) + timedelta(days=offset)
            body = json.dumps([tw_month("2330", f"2026-{month:02d}", str(filed))]).encode()
            assert bool(vc.parse_tw_monthly_feed(body, source_id="TWSE", source_url=vc.TWSE_MONTHLY_URL)) == (offset >= 0), filed


def test_taiwan_row_with_a_non_finite_number_is_dropped(tmp_path):
    fields = ("營業收入-去年同月增減(%)", "累計營業收入-前期比較增減(%)", "累計營業收入-當月累計營收")
    rows = [tw_month("1000", "2026-11", "2026-12-10")]
    rows += [tw_month(str(1001 + i), "2026-11", "2026-12-10") | {field: bad} for i, (field, bad) in enumerate(itertools.product(fields, ("nan", "inf", "-inf", "", "x")))]
    write_json(tmp_path / "twse.json", rows)
    assert [r["symbol"] for r in dp.Inputs._tw_rows(tmp_path)] == ["1000.TW"]


def test_older_toxic_prospectus_is_found_when_the_newest_is_cached():
    count = 7
    for toxic_at in (1, 2, 3, 4, 5, None):
        accessions = [f"0000000001-26-{i:06d}" for i in range(count)]
        recent = {"form": ["424B5"] * count, "filingDate": [days_ago(10 * (i + 1)) for i in range(count)], "accessionNumber": accessions, "primaryDocument": ["p.htm"] * count}

        def get(url):
            clean = "We offer common stock at a fixed price."
            return ("Each unit has pre-funded warrants." if toxic_at and accessions[toxic_at].replace("-", "") in url else clean).encode()

        newest = f"1/{accessions[0].replace('-', '')}/p.htm"
        previous = {"pv": 1, "atm": {"p": [days_ago(10), newest, 0, None], "sp": [[days_ago(10), newest, 0, None, []]]}}
        found = vc.shelf_and_prospectus(recent, 1, TODAY, get, previous).get("tx")
        assert (found and found[0]) == (days_ago(10 * (toxic_at + 1)) if toxic_at else None), toxic_at


def test_order_news_exhibit_that_failed_is_read_again_next_time():
    accessions = [f"0000000001-26-{i:06d}" for i in range(3)]
    recent = {"form": ["8-K"] * 3, "filingDate": [days_ago(i + 1) for i in range(3)], "accessionNumber": accessions, "primaryDocument": ["d8k.htm"] * 3, "items": ["8.01"] * 3}
    index = json.dumps({"directory": {"item": [{"name": "ex99-1.htm"}]}}).encode()
    order = b"We won a purchase order worth $25 million from Beta Corp. for lasers and many optical modules."
    pages = [f"{a.replace('-', '')}/{name}" for a in accessions for name in ("d8k.htm", "index.json", "ex99-1.htm")]
    for size in (0, 1, 2):
        for failing in itertools.combinations(pages, size):

            def get(url):
                if url.endswith(failing):
                    raise OSError("offline")
                return index if url.endswith("index.json") else order if url.endswith("ex99-1.htm") else b"See exhibit."

            _, done = vc._r5(recent, 1, TODAY, get)
            assert done == [a.replace("-", "") for a in accessions if not any(a.replace("-", "") in page for page in failing)], failing


def test_partial_13f_never_replaces_the_good_file(monkeypatch, tmp_path):
    monkeypatch.setattr(vc, "ticker_index", lambda path: {})
    monkeypatch.setattr(vc, "_o6", lambda *a, **k: None, raising=False)  # optional extras step
    target = tmp_path / "rt/data/cache/leopold_13f_t10_latest.json"
    for status in ("COMPLETE", "PARTIAL", "NO_FILING", None):
        write_json(target, {"generated_at": "2026-01-01T00:00:00Z", "old": True})
        monkeypatch.setattr(vc, "build", lambda *a: {"refresh_status": status, "filing": {"period": "2026-09-30"}})
        result = vc.collect_leopold_13f(tmp_path / "rt", NOW, fetch=lambda url: b"{}", force=True, sleep_fn=lambda s: None)
        assert result["status"] == ("OK" if status == "COMPLETE" else "PARTIAL_KEPT_PREVIOUS")
        assert ("old" in json.loads(target.read_text())) == (status != "COMPLETE")


def test_degraded_identity_is_retried_sooner(monkeypatch, tmp_path):
    """The retry delay for degraded data is its own setting; today both are 24 h, so the test sets them apart."""
    monkeypatch.setattr(vc, "DEGRADED_RETRY_HOURS", 6.0)
    normal = vc._a["identity_shards"]["refresh_hours"]
    for degraded in (True, False):
        root = (tmp_path / str(degraded)).resolve()
        document = {"feeds": [{"id": name} for name in identity.FEEDS], "degraded_feeds": ["nzx-nzsx"] if degraded else []}
        write_json(root / "data/cache/identity_shards_latest.json", document)
        for hours in range(1, 40, 3):
            calls = []
            vc.collect_identity_shards(root, NOW, runner=lambda *a: 0, force=True)
            vc.collect_identity_shards(root, NOW + timedelta(hours=hours), runner=lambda *a: calls.append(1) or 0)
            assert bool(calls) == (hours >= (6 if degraded else normal)), (degraded, hours)
