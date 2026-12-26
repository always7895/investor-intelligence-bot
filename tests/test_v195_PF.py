"""Speed patches of PF: each shortcut must give exactly what the slow path gave."""
import json
import os
import random
import sqlite3
import sys
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import build_identity_shards as ids
import build_price_shards as bp
import core_primitives as cp
import dynamic_pool as dp
import global_universe as gu
import industry_rotation as ir
import v345_collect as vc


def random_bars(rng):
    if rng.random() < 0.1:
        return []
    return [[20260801 + i, rng.choice([1.0, 5.5, 80.0]), rng.choice([None, 4.0]), rng.choice([None, 0, 1000, 90000, 4e6])] for i in range(rng.randint(1, 40))]


def test_bar_screens_match_the_direct_read_and_open_only_changed_files(tmp_path, monkeypatch):
    rng = random.Random(195)
    bars = tmp_path / "data/cache/universe_prices/bars"
    bars.mkdir(parents=True)
    symbols = [f"{i}.HK" for i in range(120)]
    for s in symbols[:-5]:  # the last five have no bar file
        cp.atomic_write_json(bars / f"{s}.json", random_bars(rng))
    meta, fx = {"market": "HK", "currency": "HKD"}, {"HKD": 0.128}
    direct = [gu._stage0_tier(tmp_path, s, meta, fx, 5e6, 2, 3e5) for s in symbols]
    assert len({t and t[0] for t in direct}) >= 3

    def tiers():
        screens = gu.bar_screens(tmp_path, symbols, 2)
        return [gu._stage0_tier(tmp_path, s, meta, fx, 5e6, 2, 3e5, screens) for s in symbols]

    assert tiers() == direct
    opened, real = [], gu._read_json
    monkeypatch.setattr(gu, "_read_json", lambda p, **k: (opened.append(Path(p).name), real(p, **k))[1])
    assert tiers() == direct
    assert not [n for n in opened if n.endswith(".HK.json")]
    cp.atomic_write_json(bars / "7.HK.json", [[20260801 + i, 80.0, 80.0, 9e6, 1, 2, 3, 4] for i in range(30)])
    monkeypatch.undo()
    changed = tiers()
    assert changed[7] == gu._stage0_tier(tmp_path, "7.HK", meta, fx, 5e6, 2, 3e5)
    assert changed[:7] + changed[8:] == direct[:7] + direct[8:]


def test_pit_digests_of_changed_symbols_equal_a_full_recompute(tmp_path):
    rng = random.Random(195)
    db = gu.connect(tmp_path / "pit.sqlite")
    pc = gu.pec_open(tmp_path / "fast", tmp_path / "root", "a" * 28)
    asof, stamp = "2026-12-23", "2026-12-01T00:00:00Z"

    def write():
        for _ in range(60):
            s, d = f"S{rng.randint(1, 9)}.T", f"2026-{rng.randint(1, 12):02d}-{rng.randint(1, 28):02d}"
            with db:
                if (k := rng.random()) < 0.45:
                    gu.upsert_prices(db, [{"symbol": s, "trade_date": d, "close": rng.randint(1, 5), "volume": rng.choice([None, 7]), "ccy": "JPY"}])
                elif k < 0.9:
                    gu.upsert_fundamentals(db, [{"symbol": s, "metric": "m", "period_end": "2026-01-31", "filed_date": d, "observed_at_utc": stamp, "value": rng.randint(1, 5), "ccy": "JPY", "tier": 2, "source_id": "x"}])
                else:
                    db.execute(f"DELETE FROM {rng.choice(['prices_daily', 'fundamentals_pit'])} WHERE symbol = ?", (s,))

    read = []
    db.set_trace_callback(read.append)
    for _ in range(12):
        write()
        got = gu._pit_digests(pc, db, asof)
        full = gu._pit_digests({**pc, "e": "other"}, db, asof)  # another engine never reuses the stored digests
        assert (got["f"], got["p"]) == (full["f"], full["p"])
        with pc["c"]:
            pc["c"].execute("INSERT OR REPLACE INTO run_memo VALUES(?,?,?)", (f"gl|{asof}", "sig", gu._pz(got)))
    del read[:]
    assert gu._pit_digests(pc, db, asof)["p"] == got["p"]
    assert all("symbol IN(SELECT value FROM json_each('[]'))" in q for q in read if "GROUP BY" in q)
    db.close()
    pc["c"].close()


def test_price_targets_need_only_the_index_of_the_statement_store(tmp_path):
    now = datetime(2026, 12, 23, 10, tzinfo=timezone.utc)
    (tmp_path / "data/cache/universe_prices/bars").mkdir(parents=True)
    names = ["9984.T", "2330.TW", "0700.HK", "6758.T", "NVDA", "1.HK"]
    cp.atomic_write_json(tmp_path / "data/cache/universe_prices/bars/6758.T.json", [])
    out = []
    for payload in ({"symbols": {s: {} for s in sorted(names, key=lambda s: (gu.market_code_of(s), s))}}, {"sharded": True, "shards": {}, "fetched_at": dict.fromkeys(names, "x")}):
        vc.write_stamped_cache(tmp_path, "nonsec_fundamentals", payload, now=now, max_age_hours=99, source_meta={})
        out.append(vc._global_price_targets(tmp_path, now, {}))
    assert out[0] == out[1] and "0700.HK" in out[0]


def test_a_split_ratio_always_moves_more_than_48_percent():
    for i in range(1, 200_000):
        r = i / 10_000
        assert not bp._S(r) or abs(r - 1.0) > 0.48


def test_outlier_scan_still_reports_unannounced_split_ratios():
    bars = [(date(2026, 1, 1) + timedelta(i), p, p) for i, p in enumerate([10.0, 10.1, 5.05, 5.0, 10.2, 10.0])]
    assert [j.get("suspect_split") for j in bp._E(bars, {}, 0.6, True)[1]] == [True, True]


def test_rotation_reads_each_pit_record_once(tmp_path, monkeypatch):
    reads = []
    rows = [{"end": "2025-09-30", "filed": "2026-11-01", "val": 200.0}]
    monkeypatch.setattr(ir, "_pit_dir", lambda root: tmp_path)
    monkeypatch.setattr(gu, "read", lambda d, cik: (reads.append(cik), {"facts": {"us-gaap": {"CommonStockSharesOutstanding": {"units": {"shares": rows}}}}})[1])
    now = {c: {"val": 200.0, "end": "2026-09-30"} for c in (1, 2)}
    prior = {c: {"val": 100.0, "end": "2025-09-30"} for c in (1, 2)}
    memo = {}
    first = ir.load_split_factors(tmp_path, date(2026, 12, 23), now, prior, None, memo)
    assert first == ir.load_split_factors(tmp_path, date(2026, 12, 23), now, prior, None, memo) == {1: 2.0, 2: 2.0}
    assert sorted(reads) == [1, 2]


def test_xlsx_column_index_of_every_reference_form():
    letters = [a + b for a in ["", *"ABCDEFGHIJKLMNOPQRSTUVWXYZ"] for b in "ABCDEFGHIJKLMNOPQRSTUVWXYZ"]  # spreadsheet order: A..Z, AA..ZZ
    for i, col in enumerate(letters):
        assert ids._xl_col(f"{col}{i + 1}", 0) == i
    for odd in (None, "", "A", "7", "$B$2", "b2"):  # not a reference: the cell follows the previous one
        assert ids._xl_col(odd, 5) == 5
    assert ids._xl_col("B1C2", 0) == 1
    for bad in (("A1", 3), ("XFE1", 0)):  # goes backwards, beyond the last column
        try:
            ids._xl_col(*bad)
        except ValueError as e:
            assert "XLSX_COLUMN_RANGE" in str(e)
        else:
            raise AssertionError(bad)


def test_filing_index_keeps_valid_annual_and_quarterly_filings_only():
    rng = random.Random(195)
    forms = ["10-K", "10-K/A", "10-Q", "20-F", "8-K", "S-1", None, ""]
    days = ["2026-02-01", "2026-05-01", "20260501", None, 7]
    for _ in range(50):
        rows = [{"form": rng.choice(forms), "filed": rng.choice(days), "val": 1} for _ in range(rng.randint(0, 40))]
        want = sorted({(r["filed"], r["form"].removesuffix("/A")) for r in rows if r["form"] in ("10-K", "10-K/A", "10-Q", "20-F") and r["filed"] in days[:2]})
        assert gu.filing_index({"facts": {"us-gaap": {"Revenues": {"units": {"USD": rows[::2], "EUR": rows[1::2]}}}}}) == want


def test_delta_shard_reads_back_like_the_full_store(tmp_path):
    """Only with apply_pf.py --delta: random hourly changes, new and removed symbols."""
    if "~delta" not in Path(vc.__file__).read_text("utf-8"):
        return
    rng, now = random.Random(195), datetime(2026, 12, 23, 10, tzinfo=timezone.utc)
    series = lambda: {"quarterlyTotalRevenue": [{"asOfDate": "2026-09-30", "currencyCode": "JPY", "reportedValue": {"raw": rng.random()}}]}
    index = vc.cache_path(tmp_path, "nonsec_fundamentals")
    want = {f"{i}{s}": series() for i in range(40) for s in (".T", ".HK", ".TW")}
    vc._write_nonsec_store(tmp_path, {"symbols": dict(want)}, {}, now=now, max_age_hours=99, source_meta={})
    assert not (index.parent / "shards/~delta.json").exists()
    for hour in range(25):
        vc._MS.clear()
        old = vc._old_payload(tmp_path, "nonsec_fundamentals", now)
        assert old["symbols"] == want
        for p in (index.parent / "shards").glob("?*.json"):
            t = p.stat().st_mtime_ns - 2_000_000_000
            os.utime(p, ns=(t, t))
        sizes = {p.name: (p.stat().st_mtime_ns, p.read_bytes()) for p in (index.parent / "shards").glob("?*.json")}
        new = dict(old["symbols"])
        for s in rng.sample(sorted(new), 6):
            new[s] = series()
        if hour % 7 == 3:
            new[f"N{hour}.HK"] = series()
        removed = hour % 9 == 5 and new.pop(rng.choice(sorted(new)))
        want = dict(new)
        vc._write_nonsec_store(tmp_path, {"symbols": new}, old, now=now, max_age_hours=99, source_meta={})
        changed = {p.name for p in (index.parent / "shards").glob("?*.json") if sizes.get(p.name) != (p.stat().st_mtime_ns, p.read_bytes())}
        assert (changed == {"~delta.json"}) == (not removed)
        assert (index.parent / "shards/~delta.json").exists() == (not removed)
        payload = vc.load_fresh_cache(tmp_path, "nonsec_fundamentals", now, ignore_age=True, merge_shards=False)["payload"]
        inp = type("I", (), {"root": tmp_path, "_nonsec_meta": lambda self: payload, "nonsec_for_market": dp.Inputs.nonsec_for_market})()
        for m in ("JP", "HK", "TW"):
            assert inp.nonsec_for_market(m) == {s: v for s, v in want.items() if gu.market_code_of(s) == m}
