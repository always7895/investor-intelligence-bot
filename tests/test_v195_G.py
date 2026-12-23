"""v19.5.0 seal and publication: lookup by listing, nothing dropped silently, one process per bulk write."""
import json
import random
import subprocess
import sys
from datetime import date, datetime, timedelta, timezone
from pathlib import Path
from types import SimpleNamespace

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / "scripts"), str(ROOT / "tests")]
import core_primitives as cp
import industry_rotation as rotation
import publish_sealed_snapshot as pub
import ranking_write_policy as policy
import sync_sealed_snapshot_kv as sync
import v342_cycle as cycle
import v342_put_ledger as put_ledger
import v342_sec_seal as seal

NOW = datetime(2026, 12, 23, 9, tzinfo=timezone.utc)
MARKET = "market"


def identity(rows):
    return {"symbol_shards": {"X": {"rows": rows}}}


def listing(ticker, venue, market, name, currency="EUR"):
    return [ticker, venue, market, "", name, None, "COMMON_STOCK", currency]


# --- lookup ---------------------------------------------------------------

def test_every_symbol_resolves_to_its_own_exchange_and_never_shadows_a_us_ticker():
    rng = random.Random(195)
    venues = [("NASDAQ COPENHAGEN", "EUROPE", ".CO"), ("OSLO BORS", "NORWAY", ".OL"), ("XETRA", "EUROPE", ".DE"),
              ("EURONEXT PARIS", "EUROPE", ".PA"), ("LSE", "UK", ".L"), ("TSX", "CANADA", ".TO"),
              ("TSX VENTURE EXCHANGE", "CANADA", ".V"), ("NSE", "INDIA", ".NS"), ("BSE", "INDIA", ".BO")]
    for _ in range(40):
        tickers = ["".join(rng.choice("ABCDEFGH") for _ in range(rng.randint(2, 4))) for _ in range(6)]
        rows, want = [], {}
        for ticker in tickers:
            for venue, market, suffix in rng.sample(venues, 3):
                share = rng.choice(["", " B", "."])
                symbol = ticker + ("-B" if share == " B" else "") + suffix
                if symbol not in want:
                    want[symbol] = (venue, f"{ticker} on {venue}")
                    rows.append(listing(ticker + share, venue, market, f"{ticker} on {venue}"))
        us = set(rng.sample(tickers, 3))
        rows += [listing(t, "NASDAQ", "US", f"{t} Inc", "USD") for t in us]
        rng.shuffle(rows)
        found = seal.build([], identity(rows), {}, extra_symbols=list(want))["rows"]
        assert {r["s"]: (r["x"], r["n"]) for r in found} == want
        assert not us & {alias for r in found for alias in r["a"]}


def test_known_collisions():
    rows = [listing("PRU", "LSE", "UK", "Prudential plc", "GBX"), listing("PRU", "NYSE", "US", "Prudential Financial", "USD"),
            listing("NG.", "LSE", "UK", "National Grid", "GBX"), listing("NOVO B", "NASDAQ COPENHAGEN", "EUROPE", "Novo Nordisk B", "DKK")]
    found = {r["s"]: r for r in seal.build([], identity(rows), {}, extra_symbols=["PRU.L", "NG.L", "NOVO-B.CO"])["rows"]}
    assert found["PRU.L"]["a"] == [] and found["NG.L"]["a"] == ["NG"]
    assert (found["NOVO-B.CO"]["x"], found["NOVO-B.CO"]["c"]) == ("NASDAQ COPENHAGEN", "DKK")


def test_long_sec_title_is_cut_not_dropped():
    title = "MADISON SQUARE GARDEN ENTERTAINMENT CORP."
    assert len(title) == 41
    got = pub.english_name_fallback({}, ["MSGE", "KEEP"], identity([]), None, sec_titles={"MSGE": title, "KEEP": "Short Co"})
    assert got == {"MSGE": ["Madison Square Garden Entertainment Corp", "EN"], "KEEP": ["Short Co", "EN"]}


# --- blocks ---------------------------------------------------------------

def test_bottleneck_list_keeps_every_admitted_name(tmp_path):
    names = [{"symbol": f"Q{i:03d}", "score": 60.0, "yoy": 0.5, "industry_id": "x", "auto": True, "sic": "3674"} for i in range(150)]
    pool = tmp_path / "pool.json"
    pool.write_text(json.dumps({"asof": "2026-12-22", "bottleneck_watchlist": names}), "utf-8")
    block = seal.bottleneck_search_block(tmp_path, NOW, path=pool)
    assert len(block["items"]) == 150


def test_radar_warning_marks_exactly_the_flagged_rows(tmp_path):
    rng, warn = random.Random(7), sorted(seal._RADAR_WARN)
    neutral = ["REVENUE_STEP_CHANGE", "FCF_POSITIVE_CONFIRMED", "EQUITY_CAPTURE_OVERHANG"]
    for _ in range(20):
        rows = [{"symbol": f"S{i}", "market": "US", "revenue_ttm_usd": 9e8, "score": 60.0, "yoy": 0.3,
                 "flags": rng.sample(neutral, 1) + rng.sample(warn, rng.randint(0, 2))} for i in range(6)]
        pool = tmp_path / "pool.json"
        pool.write_text(json.dumps({"asof": "2026-12-22", "discovery_radar": rows}), "utf-8")
        block = seal.discovery_radar_block(None, NOW, pool)
        # the Worker that is live now accepts 8 fields and the letters SLEJF only, so the mark sits beside the rows
        assert all(len(r) == 8 for r in block["rows"])
        assert block.get("w", {}) == {r["symbol"]: 1 for r in rows if set(r["flags"]) & set(warn)}


def test_quarter_growth_reaches_every_card(monkeypatch, tmp_path):
    monkeypatch.setattr(seal, "SCRATCH", tmp_path)
    monkeypatch.setattr(seal, "_en", lambda symbols: {})
    monkeypatch.setattr(pub, "build_company_deep", lambda *a: "sealed")
    pool = {"members": [{"symbol": "ASML", "yoy": 0.552}, {"symbol": "KLIC", "yoy": 1.488}, {"symbol": "NONE", "yoy": None}],
            "bottleneck_watchlist": [{"symbol": "6407.T", "yoy": 0.62}, {"symbol": "BAD", "yoy": 1e9}]}
    monkeypatch.setattr(seal.cp, "load", lambda root: pool)
    report = {"revenue_trend_basis": {"APP": {"yoy": 0.555}, "KLIC": {"yoy": 1.31}, "NONE": {"yoy": 0.1}}}
    extras = {"gt20": {"rows": [[1, "6407.T", "JAPAN", 0.7, 50, 0, "", ""]]}}
    cards = seal.global_deep(report, {"APP": {"nm": "x"}}, ["6407.T"], extras, {}, {}, ["APP", "ASML", "KLIC", "NONE", "BAD", "GONE", "6407.T"])
    assert {k: v.get("yoy") for k, v in cards.items()} == {"APP": 0.555, "ASML": 0.552, "KLIC": 1.488, "NONE": 0.1, "6407.T": 0.7}
    assert cards["APP"]["nm"] == "x"


def test_expired_taifex_months_are_never_sealed():
    months = "202612 202612W1 202612W2 202612W4 202612F1 202612F2 202612F3 202612F4 202701 202701W1".split()
    for i in range(40):
        day = date(2026, 11, 25) + timedelta(i)
        live = [m for m in months if seal._wk(m) > day]
        chosen = seal._tx_exp(months, day)
        if not live:
            continue
        assert set(chosen) <= set(live) and len(chosen) == min(2, len(live)), day
        weekly = [seal._wk(m) for m in live if len(m) > 6]
        assert not weekly or min(weekly) in map(seal._wk, chosen), day


# --- cycle ----------------------------------------------------------------

def test_torn_enable_file_is_repaired_and_foreign_content_is_left(tmp_path):
    root = tmp_path / "runtime"
    path = put_ledger.enable_path(root)
    path.parent.mkdir(parents=True)
    whole = cp.canon_bytes({"schema": put_ledger.ENABLE_SCHEMA, put_ledger._E: put_ledger._e(root)})
    for cut in range(0, len(whole) + 1, 7):
        for nuls in (0, 1, 64):
            path.write_bytes(whole[:cut] + b"\0" * nuls)
            cycle._heal(root)
            assert path.read_bytes() == whole and put_ledger.enabled(root), (cut, nuls)
    path.write_bytes(b'{"x":0}')
    cycle._heal(root)
    assert path.read_bytes() == b'{"x":0}'


def test_failed_step_is_logged_as_failed(monkeypatch, tmp_path):
    log = []
    monkeypatch.setattr(cycle.cadence, "append_run_log", lambda root, *cells: log.append(cells))
    assert cycle._step(tmp_path, "options", lambda: False) is False
    assert cycle._step(tmp_path, "macro", lambda: True) is True
    assert cycle._step(tmp_path, "refresh", lambda: None) is None
    with pytest.raises(ValueError):
        cycle._step(tmp_path, "upload", lambda: cp.throw(ValueError()))
    assert [(name, result.split(":")[0]) for _, name, result in log] == [
        ("options", "FAILED"), ("macro", "OK"), ("refresh", "OK"), ("upload", "FAILED")]


def test_macro_step_runs_in_every_slot_and_no_bare_fallback_is_published(monkeypatch, tmp_path):
    """Without a fallback seal a failed upload must stop the publication: the last good snapshot stays live."""
    run = tmp_path / "data/v342-snapshots/20261223T090611Z-0123456789ab"
    run.mkdir(parents=True)
    (run / "objects.json").write_text(json.dumps({f"k{i}": "" for i in range(30)}), "utf-8")
    called = []
    monkeypatch.setattr(cycle.cadence, "append_run_log", lambda *a: None)
    # a fresh collector result may still come from the previous release
    monkeypatch.setattr("v345_collect.load_fresh_cache", lambda *a, **k: {"payload": {}})
    monkeypatch.setattr(cycle, "real_refresh", lambda root: called.append("refresh"))
    monkeypatch.setattr(cycle, "real_macro", lambda root, **k: called.append("macro"))
    monkeypatch.setattr(cycle, "real_options", lambda root, **k: False)
    monkeypatch.setattr(cycle, "real_assemble", lambda root: run)
    monkeypatch.setattr(cycle, "_l", lambda path: 33)
    monkeypatch.setattr(cycle, "would_retain_no_change", lambda path: False)
    monkeypatch.setattr(cycle, "upload_option_blobs", lambda root, path: False)
    monkeypatch.setattr(cycle, "actual_sync", lambda *a: pytest.fail("published"))
    monkeypatch.setattr(cycle.clock, "now", lambda: NOW)
    with pytest.raises(cycle.CycleDenied, match="V342_OPTION_FALLBACK_UNAVAILABLE"):
        cycle._publish(tmp_path, NOW)
    assert called == ["refresh", "macro"]


def test_macro_result_of_another_code_version_is_rebuilt(monkeypatch, tmp_path, capsys):
    out = tmp_path / "out.json"
    monkeypatch.setattr(sys, "argv", ["industry_rotation.py", "--refresh", "--if-older-than-hours", "20", "--output", str(out)])
    monkeypatch.setattr(rotation.cp, "make_https_getter", lambda **k: cp.throw(ValueError("rebuild started")))
    for code, skipped in ((rotation.config_sha256(rotation.load_config()), True), ("0" * 64, False)):
        out.write_text(json.dumps({"config_sha256": code}), "utf-8")
        assert (rotation.main() == 0) is skipped
        assert ("SKIPPED_FRESH" in capsys.readouterr().out) is skipped


def test_gate_is_clean_without_price_blobs(monkeypatch, tmp_path):
    (tmp_path / "objects.json").write_text("{}", "utf-8")
    (tmp_path / "pointer.raw.json").write_text("{}", "utf-8")
    monkeypatch.setattr(cycle.products, "parts", lambda objects, pointer: {"lazy": {"v213:options:v2": "{}", "v213:vm:top20:v1": "{}"}})
    monkeypatch.setattr(cycle, "_s1_pit", lambda root, day: (0, 0))
    monkeypatch.setattr(cycle.core, "system_one_decide", lambda metrics, questions, fallback, **k: {
        "status": "OK", "mode": "fallback", "answers": fallback})
    result = cycle._s1_publish_gate(tmp_path, tmp_path)
    assert "CLEAN" in json.dumps(result) and result["option_blobs"] == 1


# --- one process per bulk write --------------------------------------------

class FakeWrangler:
    """Replaces subprocess.run; records how many permits were already booked when each process started."""

    def __init__(self, root, bulk_ok=True, broken=()):
        self.root, self.bulk_ok, self.broken = root, bulk_ok, set(broken)
        self.store, self.starts = {}, []

    def used(self):
        return put_ledger.read(put_ledger.ledger_path(self.root), NOW)["used"]

    def __call__(self, argv, **_):
        verb = " ".join(argv[1:4])
        self.starts.append((verb, self.used()))
        code, out = 0, ""
        if verb == "kv bulk put":
            code = 0 if self.bulk_ok else 1
            if self.bulk_ok:
                for item in json.loads(Path(argv[4]).read_text("utf-8")):
                    assert item["expiration_ttl"] > 0
                    self.store[item["key"]] = item["value"]
        elif verb == "kv bulk get":
            out = json.dumps({k: {"value": self.read(k)} for k in json.loads(Path(argv[4]).read_text("utf-8"))})
        elif verb == "kv key put":
            self.store[argv[4]] = Path(argv[argv.index("--path") + 1]).read_text("utf-8")
        elif verb == "kv key get":
            code, out = (0, self.read(argv[4])) if argv[4] in self.store else (1, "")
        return subprocess.CompletedProcess(argv, code, out, "")

    def read(self, key):
        return "tampered" if key in self.broken else self.store.get(key)


@pytest.fixture
def kv(monkeypatch, tmp_path):
    root = tmp_path / "runtime"
    root.mkdir()
    put_ledger.init(put_ledger.ledger_path(root), NOW)
    put_ledger.enable(root, NOW)
    fake = FakeWrangler(root)
    monkeypatch.setattr(put_ledger.clock, "now", staticmethod(lambda: NOW))
    monkeypatch.setattr(put_ledger.PutGate.__init__, "__defaults__", (lambda: NOW,))
    monkeypatch.setattr(cycle, "datetime", type("Frozen", (datetime,), {"now": classmethod(lambda cls, tz=None: NOW)}))
    monkeypatch.setattr(sync, "_cli_command", lambda: ["wrangler"])
    monkeypatch.setattr(sync.subprocess, "run", lambda *a, **k: fake(*a, **k))
    monkeypatch.setattr(sync, "LEDGER", tmp_path / "ledger/kv-blob-ledger.json")
    monkeypatch.setattr(sync.time, "sleep", lambda seconds: None)
    sync.LEDGER.parent.mkdir()
    sync.LAST_CALL.update(attempts=0, exit_code=None)
    return fake


def staged(root, bodies):
    run = root / "data/v342-snapshots/20261223T090611Z-0123456789ab"
    run.mkdir(parents=True, exist_ok=True)
    objects = {sync.BLOB_PREFIX + sync.sha(b): b for b in bodies}
    (run / "objects.json").write_text(json.dumps(objects), "utf-8")
    return run, objects


def test_blob_upload_books_every_permit_before_one_write_and_one_read(kv):
    rng = random.Random(3)
    bodies = [f"資料{i}:{rng.random()}" for i in range(12)]
    run, objects = staged(kv.root, bodies)
    assert cycle.upload_option_blobs(kv.root, run) is True
    assert kv.starts == [("kv bulk put", 12), ("kv bulk get", 12)]
    assert kv.store == objects and len(sync.load_ledger()) == 12
    # everything is in the ledger now: no process at all
    assert cycle.upload_option_blobs(kv.root, run) is True and len(kv.starts) == 2


def test_failed_bulk_write_falls_back_to_single_writes_that_are_counted_again(kv):
    kv.bulk_ok = False
    run, objects = staged(kv.root, ["a", "b", "c"])
    assert cycle.upload_option_blobs(kv.root, run) is True and kv.store == objects
    assert kv.starts == [("kv bulk put", 3), ("kv key put", 4), ("kv key put", 5), ("kv key put", 6), ("kv bulk get", 6)]


def test_wrong_readback_keeps_the_blobs_out_of_the_ledger(kv):
    run, objects = staged(kv.root, ["a", "b", "c"])
    kv.broken = {sorted(objects)[1]}
    assert cycle.upload_option_blobs(kv.root, run) is False and sync.load_ledger() == {}


@pytest.mark.parametrize("room", [0, 1, 4, 5])
def test_no_write_starts_without_a_permit_for_every_key(kv, room):
    path = put_ledger.ledger_path(kv.root)
    ledger = json.loads(path.read_text())
    path.write_text(json.dumps({**ledger, "used": put_ledger.DAY_LIMIT - room}))
    run, _ = staged(kv.root, list("abcde"))
    assert cycle.upload_option_blobs(kv.root, run) is (room == 5)
    assert [verb for verb, _ in kv.starts] == (["kv bulk put", "kv bulk get"] if room == 5 else [])
    assert kv.used() == put_ledger.DAY_LIMIT


def test_bulk_write_is_refused_without_products(kv, monkeypatch):
    monkeypatch.setattr(sync, "ACTIVE_PUT_GATE", SimpleNamespace(permit=lambda: True, now=lambda: NOW))
    with pytest.raises(sync.WriteBudgetUnavailable):
        sync._run_cli(["kv", "bulk", "put", "x.json"])
    assert kv.starts == []


def test_snapshot_objects_keep_their_own_budget_in_a_bulk_write(kv, monkeypatch, tmp_path):
    budget = policy.PublicationWriteBudget(tmp_path / "ranking-kv-write-budget.json")
    keys = {f"snapshot:x:{i}": ("ranking" if i % 3 else MARKET) for i in range(9)}
    reservation = policy.PublicationWriteReservation(budget, {p: sync.ATTEMPTS * list(keys.values()).count(p) for p in ("ranking", MARKET)})
    monkeypatch.setattr(sync, "ACTIVE_PUT_GATE", put_ledger.PutGate(kv.root))
    monkeypatch.setattr(sync, "ACTIVE_WRITE_RESERVATION", reservation)
    assert reservation.authorize(NOW)
    items = []
    for i, (key, product) in enumerate(keys.items()):
        (tmp_path / f"{i}.bin").write_bytes(key.encode())
        items.append((key, tmp_path / f"{i}.bin", 60, product))
    assert sync.put_all(items, tmp_path) == 9
    assert reservation.attempted == {"ranking": 6, MARKET: 3} and reservation.remaining == 0
    assert kv.starts == [("kv bulk put", 9)] and kv.store == {k: k for k in keys}


def test_blob_missing_from_kv_is_forgotten_and_uploaded_by_the_next_run():
    import test_publication_and_seal as old

    case = old.SyRows("test_0")
    case.setUp()
    try:
        fixture = case.fixture()
        assert case.sync(fixture).exit == 0
        blob = next(k for k in case.kv.store if k.startswith(sync.BLOB_PREFIX))
        del case.kv.store[blob]
        assert case.sync(fixture).exit == 1
        assert blob[len(sync.BLOB_PREFIX):] not in json.loads(case.ledger.read_text())
        assert case.sync(fixture).exit == 0 and blob in case.kv.store
    finally:
        case.doCleanups()


def test_golive_fake_kv_counts_a_bulk_write_per_key(tmp_path):
    """The release harness compares its PUT log with the put ledger, which counts keys, not requests."""
    import threading
    import urllib.error
    import urllib.request
    from http.server import ThreadingHTTPServer

    sys.path.insert(0, str(ROOT / "tests/golive"))
    import fake_kv

    state = fake_kv.State("token")
    server = ThreadingHTTPServer(("127.0.0.1", 0), fake_kv.make_handler(state))
    threading.Thread(target=server.serve_forever, daemon=True).start()

    def call(method, route, body):
        url = f"http://127.0.0.1:{server.server_address[1]}/client/v4/accounts/a/storage/kv/namespaces/n{route}"
        request = urllib.request.Request(url, json.dumps(body).encode(), {"Authorization": "Bearer token"}, method=method)
        try:
            with urllib.request.urlopen(request, timeout=10) as reply:
                return reply.status, json.loads(reply.read())
        except urllib.error.HTTPError as error:
            return error.code, None

    try:
        items = [{"key": k, "value": k * 2, "expiration_ttl": 60} for k in "abc"]
        state.rules = [{"method": "PUT", "key_re": "b", "status": 429, "count": 1}]
        assert call("PUT", "/bulk", items)[0] == 429 and state.kv == {}
        assert call("PUT", "/bulk", items)[0] == 200 and state.put_count == 3
        assert [(e["key"], e["status"]) for e in state.log if e["sub"] == "values"] == [
            ("a", 424), ("b", 429), ("c", 424), ("a", 200), ("b", 200), ("c", 200)]
        assert call("POST", "/bulk/get", {"keys": ["a", "x"]})[1]["result"] == {"values": {"a": "aa", "x": None}}
    finally:
        server.shutdown()
        server.server_close()
