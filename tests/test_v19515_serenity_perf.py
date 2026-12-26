from __future__ import annotations
import json, os, random, re, sys, time
from datetime import date, datetime, timezone
from pathlib import Path
from types import SimpleNamespace

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import build_price_shards as yts
import core_primitives as cp
import dynamic_pool as dp
import global_universe as gu
import revenue_consensus_quarterly as rcq


def _mk_series(rev_q, gp_q, oi_q, cfo_q, fcf_q, sbc_q, cash=500.0, debt=100.0, eq=600.0, ie=10.0, sh=100.0, ccy="JPY"):
    def rows(vals, start_q=False):
        out = []
        for d, v in vals:
            out.append({"asOfDate": d, "currencyCode": ccy, "reportedValue": {"raw": float(v)}})
        return out
    dates = ["2024-03-31", "2024-06-30", "2024-09-30", "2024-12-31",
             "2025-03-31", "2025-06-30", "2025-09-30", "2025-12-31"]
    s = {
        "quarterlyTotalRevenue": rows(zip(dates, rev_q)),
        "quarterlyGrossProfit": rows(zip(dates, gp_q)),
        "quarterlyCostOfRevenue": rows([(d, r - g) for d, r, g in zip(dates, rev_q, gp_q)]),
        "quarterlyOperatingIncome": rows(zip(dates, oi_q)),
        "quarterlyNetIncome": rows([(d, v * 0.8) for d, v in zip(dates, oi_q)]),
        "quarterlyOperatingCashFlow": rows(zip(dates, cfo_q)),
        "quarterlyFreeCashFlow": rows(zip(dates, fcf_q)),
        "quarterlyCapitalExpenditure": rows([(d, -(c - f)) for d, c, f in zip(dates, cfo_q, fcf_q)]),
        "quarterlyCashAndCashEquivalents": rows([(dates[-1], cash)]),
        "quarterlyLongTermDebt": rows([(dates[-1], debt)]),
        "quarterlyStockholdersEquity": rows([(dates[-1], eq)]),
        "quarterlyTotalAssets": rows([(dates[-5], eq + debt), (dates[-1], eq + debt + 50.0)]),
        "quarterlyInterestExpense": rows([(d, ie / 4.0) for d in dates]),
        "quarterlyOrdinarySharesNumber": rows([(dates[-5], sh), (dates[-1], sh)]),
    }
    if sbc_q is not None:
        s["quarterlyStockBasedCompensation"] = rows(zip(dates, sbc_q))
    return s


def _mk_bars(n=80, px=100.0, vol=1_000_000, end_day=date(2026, 3, 20)):
    out = []
    d = end_day.toordinal() - n * 2
    while len(out) < n:
        dt = date.fromordinal(d)
        if dt.weekday() < 5:
            out.append([dt.year * 10000 + dt.month * 100 + dt.day, px, px, vol])
        d += 1
    return yts.SortedBars(out, sorted_ok=True)


def test_nonus_fcf_flag_deducts_sbc_and_persists_buffett_fields():
    cfg = dp.load_config()
    day = date(2026, 3, 20)
    rev = [100, 110, 120, 130, 140, 155, 170, 190]
    gp = [60, 66, 72, 78, 88, 98, 108, 122]
    oi = [20, 22, 24, 26, 32, 36, 42, 48]
    cfo = [24, 26, 28, 30, 36, 40, 46, 52]
    fcf = [20, 22, 24, 26, 30, 34, 40, 46]
    bars = _mk_bars(80, px=20.0, vol=2_000_000, end_day=day)
    inp = SimpleNamespace(
        cfg=cfg,
        limits={"dilution_broken_pct": 20.0, "atm_block_pct_of_market_cap": 50.0},
        fx_rates={"USD": 1.0, "JPY": 1.0},
        bars=lambda s: bars,
        pending={},
        global_identity={"7777.T": {"symbol": "7777.T", "name": "TEST SEMI", "market": "JP", "currency": "JPY", "sector": "Technology"}},
    )
    # Case 1: SBC exceeds FCF -> FCF_POSITIVE_CONFIRMED must NOT be set
    s_masked = _mk_series(rev, gp, oi, cfo, fcf, [40] * 8, cash=500.0, debt=100.0, eq=600.0, ie=10.0, sh=100.0)
    r_masked = gu.evaluate_global_symbol("7777.T", s_masked, day, inp)
    assert "FCF_POSITIVE_CONFIRMED" not in r_masked["flags"]
    assert r_masked["owner_fcf_ttm"] < 0

    # Case 2: Low SBC -> FCF_POSITIVE_CONFIRMED set + all 6 Buffett fields persisted
    s_clean = _mk_series(rev, gp, oi, cfo, fcf, [5] * 8, cash=500.0, debt=100.0, eq=600.0, ie=10.0, sh=100.0)
    r_clean = gu.evaluate_global_symbol("7777.T", s_clean, day, inp)
    assert "FCF_POSITIVE_CONFIRMED" in r_clean["flags"]
    for k in ("roic", "owner_fcf_ttm", "owner_fcf_margin", "net_cash_usd", "ev_to_gp", "interest_coverage"):
        assert k in r_clean and r_clean[k] is not None, f"missing {k}"
    assert r_clean["net_cash_usd"] == 400.0
    assert r_clean["owner_fcf_ttm"] == 130.0
    assert abs(r_clean["owner_fcf_margin"] - 130.0 / 655.0) < 1e-3

    # member_rows emits the exact 6 fields when present, omits when absent
    entry = {"order": ["7777.T", "NOFIELD"], "entry_codes": {"7777.T": "INITIAL", "NOFIELD": "INITIAL"},
             "moves": {"7777.T": "INITIAL", "NOFIELD": "INITIAL"}, "entered_on": {"7777.T": "2026-03-20", "NOFIELD": "2026-03-20"}}
    minimal = {"symbol": "NOFIELD", "cik": None, "name": "Bare", "market": "US", "score": 70.0, "basis": "V5_CONTINUOUS",
               "flags": [], "layer": None, "industry": "Other", "sic": None, "sic_group": None}
    rows = dp.member_rows(entry, {"7777.T": r_clean, "NOFIELD": minimal})
    by_sym = {r["symbol"]: r for r in rows}
    for k in ("roic", "owner_fcf_ttm", "owner_fcf_margin", "net_cash_usd", "ev_to_gp", "interest_coverage"):
        assert k in by_sym["7777.T"]
        assert k not in by_sym["NOFIELD"]


def test_rcq_compute_and_gu_metrics_deduct_sbc():
    today = date(2026, 3, 20)
    def fact_row(val, start=None, end="2025-12-31"):
        r = {"val": val, "end": end, "filed": "2026-02-15", "form": "10-K"}
        if start:
            r["start"] = start
        return r
    gaap = {
        "Assets": {"units": {"USD": [fact_row(1000)]}},
        "StockholdersEquity": {"units": {"USD": [fact_row(600)]}},
        "CashAndCashEquivalentsAtCarryingValue": {"units": {"USD": [fact_row(200)]}},
        "Revenues": {"units": {"USD": [fact_row(500, "2025-01-01", "2025-12-31")]}},
        "OperatingIncomeLoss": {"units": {"USD": [fact_row(120, "2025-01-01", "2025-12-31")]}},
        "NetIncomeLoss": {"units": {"USD": [fact_row(100, "2025-01-01", "2025-12-31")]}},
        "GrossProfit": {"units": {"USD": [fact_row(300, "2025-01-01", "2025-12-31")]}},
        "NetCashProvidedByUsedInOperatingActivities": {"units": {"USD": [fact_row(150, "2025-01-01", "2025-12-31")]}},
        "PaymentsToAcquirePropertyPlantAndEquipment": {"units": {"USD": [fact_row(30, "2025-01-01", "2025-12-31")]}},
    }
    no_sbc = rcq.compute({"facts": {"us-gaap": gaap}}, None, today)
    assert no_sbc["fcf"][0] == 120 and no_sbc["fm"][0] == 24.0

    with_sbc = {"facts": {"us-gaap": {**gaap, "ShareBasedCompensation": {"units": {"USD": [fact_row(45, "2025-01-01", "2025-12-31")]}}}}}
    ded = rcq.compute(with_sbc, None, today)
    assert ded["fcf"][0] == 75 and ded["fm"][0] == 15.0

    # gu.metrics (non-SEC card metrics) also deducts aligned SBC
    rev = [100, 110, 120, 130, 140, 150, 160, 170]
    gp = [50] * 8
    oi = [20] * 8
    cfo = [30] * 8
    fcf = [25] * 8
    m_no = gu.metrics(_mk_series(rev, gp, oi, cfo, fcf, None), today)
    m_sb = gu.metrics(_mk_series(rev, gp, oi, cfo, fcf, [10] * 8), today)
    assert m_no["fcf"][0] == 100 and m_sb["fcf"][0] == 60
    assert m_sb["fm"][0] < m_no["fm"][0]


def test_rank_key_buffett_tiebreaker_and_risk_penalties():
    cfg = dp.load_config()
    base = {"score": 80.0, "phase": "COMMERCIAL_VALIDATION", "equity_capture": "NONE",
            "flags": ["OPERATING_LEVERAGE_CONFIRMED"], "basis": "V5_CONTINUOUS", "yoy": 0.40}
    fortress = {**base, "symbol": "ZZZ", "roic": 0.25, "owner_fcf_margin": 0.18, "net_cash_usd": 5e8}
    weak = {**base, "symbol": "AAA", "yoy": 0.65, "roic": 0.08, "owner_fcf_margin": 0.02, "net_cash_usd": -2e8}
    higher_score = {**weak, "score": 81.0}
    assert dp.rank_key(higher_score, cfg) < dp.rank_key(fortress, cfg)
    assert dp.rank_key(fortress, cfg) < dp.rank_key(weak, cfg)

    sbc_masked = {**fortress, "flags": ["OPERATING_LEVERAGE_CONFIRMED", "SBC_MASKED_FCF"]}
    assert dp.rank_key(fortress, cfg) < dp.rank_key(sbc_masked, cfg)


def test_dynamic_falsifiers_order_and_denylist_clean():
    cfg = dp.load_config()
    # Preserve exact test_v195_C contract when metrics empty and only inventory flag
    a0 = gu.build_serenity_audit({}, {}, ["INVENTORY_OUTPACING_REVENUE"], cfg)["falsifiers"]
    assert a0[0].startswith("庫存增速") and a0[1] == "最近兩季任一季營收年增低於 20%"

    # Trigger all 5 dynamic Buffett/Serenity falsifiers
    a1 = gu.build_serenity_audit(
        {"ev_to_gp": 22.5, "interest_coverage": 1.8, "net_cash_usd": -1e8},
        {"owner_fcf_ttm": -5.0, "fcf_ttm": 10.0},
        ["SBC_MASKED_FCF", "CAPEX_BLOAT_LOW_IROIC", "CYCLICAL_PEAK_MARGIN_HIGH"],
        cfg,
    )["falsifiers"]
    joined = "\n".join(a1)
    assert "股權激勵" in joined
    assert "增量資本報酬" in joined
    assert "高檔區" in joined
    assert "企業價值對年化毛利" in joined
    assert "利息保障倍數偏低" in joined

    deny = json.loads((ROOT / "config/denylist-v1.json").read_text("utf-8"))
    for line in a1:
        assert not re.search(r"\b[A-Z]{2,}_[A-Z0-9_]{2,}\b", line), f"raw token in {line}"
        for pat in deny["words"]:
            assert not re.search(pat, line), f"denylist {pat} matched {line}"


def test_load_bars_tail_and_bar_screens_equivalence(tmp_path):
    rng = random.Random(19515)
    bars_dir = tmp_path / "data/cache/universe_prices/bars"
    bars_dir.mkdir(parents=True)
    syms = []
    for idx, length in enumerate((0, 5, 19, 30, 60, 400, 1500)):
        sym = f"T{idx}.T"
        syms.append(sym)
        rows = []
        d = date(2020, 1, 2).toordinal()
        for k in range(length):
            dt = date.fromordinal(d + k)
            px = round(10.0 + rng.random() * 50.0, 4)
            vol = rng.randint(100_000, 5_000_000)
            if idx % 2 == 0:
                rows.append([dt.year * 10000 + dt.month * 100 + dt.day, px, px, vol])
            else:
                rows.append([dt.year * 10000 + dt.month * 100 + dt.day, px, px, vol, px, px * 1.01, px * 0.99])
        p = bars_dir / cp.bar_cache_name(sym)
        p.write_text(json.dumps(rows, separators=(",", ":")), encoding="utf-8")
        full = yts.load_bars(bars_dir, sym)
        tail = yts.load_bars_tail(p, 30)
        assert tail == full[-30:], f"mismatch for {sym} len={length}"

    # Corrupt file falls back cleanly to []
    bad = bars_dir / "BAD.json"
    bad.write_text("{not-a-list", encoding="utf-8")
    assert yts.load_bars_tail(bad, 30) == []

    # bar_screens via tail equals direct _bar_screen on full JSON
    got = gu.bar_screens(tmp_path, syms, 2)
    for sym in syms:
        expected = gu._bar_screen(json.loads((bars_dir / cp.bar_cache_name(sym)).read_text("utf-8")), 2)
        assert got[sym] == expected


def test_evaluate_tw_empty_early_exit_and_load_config_invalidation(tmp_path):
    # Empty tw_rows must not trigger nonsec_symbols load
    class TrapInputs:
        cfg = dp.load_config()
        tw_rows = []
        @property
        def nonsec_symbols(self):
            raise AssertionError("nonsec_symbols must not be loaded when tw_rows is empty")
    assert dp.evaluate_tw(TrapInputs(), date(2026, 3, 20)) == {}

    # load_config returns isolated deep copies and invalidates on file change
    cfg_p = tmp_path / "cfg.json"
    cfg_p.write_text(json.dumps({"a": {"b": 1}}), encoding="utf-8")
    c1 = dp.load_config(cfg_p)
    c1["a"]["b"] = 999
    assert dp.load_config(cfg_p)["a"]["b"] == 1
    g1 = gu.load_config(cfg_p)
    g1["a"]["b"] = 888
    assert gu.load_config(cfg_p)["a"]["b"] == 1

    cfg_p.write_text(json.dumps({"a": {"b": 2}, "extra": True}), encoding="utf-8")
    os.utime(cfg_p, (time.time() + 5, time.time() + 5))
    assert dp.load_config(cfg_p)["a"]["b"] == 2
    assert gu.load_config(cfg_p)["a"]["b"] == 2


def test_gl_bars_tail_incremental_matches_full_and_pragmas(tmp_path):
    db_path = tmp_path / "global_pit.sqlite"
    conn = gu.connect(db_path)
    try:
        assert conn.execute("PRAGMA cache_size").fetchone()[0] == -65536
        assert conn.execute("PRAGMA temp_store").fetchone()[0] == 2
        assert conn.execute("PRAGMA mmap_size").fetchone()[0] >= 0

        asof = "2026-03-20"
        cfg = dp.load_config()
        fx = {"USD": 1.0, "JPY": 0.01}
        days = [date.fromordinal(date(2026, 3, 20).toordinal() - i).isoformat() for i in range(30, -1, -1)]
        rows = [
            {"symbol": s, "trade_date": d, "close": 500.0, "adj_close": 500.0, "volume": 2_000_000.0, "ccy": "JPY"}
            for s in ("1111.T", "2222.T") for d in days
        ]
        gu.upsert_prices(conn, rows)
        cdir = tmp_path / "fast_cache"
        rt = tmp_path / "runtime"
        rt.mkdir()
        pc = gu.pec_open(cdir, rt, "test_eng_sig_000001")
        try:
            full1 = gu._au(conn, asof, cfg, fx)
            inc1 = gu._au_inc(pc, conn, asof, cfg, fx)
            assert inc1 == full1

            # Update one symbol -> illiquid
            gu.upsert_prices(conn, [{"symbol": "1111.T", "trade_date": d, "close": 1.0, "adj_close": 1.0, "volume": 10.0, "ccy": "JPY"} for d in days])
            assert gu._au_inc(pc, conn, asof, cfg, fx) == gu._au(conn, asof, cfg, fx)

            # Add a new liquid symbol
            gu.upsert_prices(conn, [{"symbol": "3333.T", "trade_date": d, "close": 600.0, "adj_close": 600.0, "volume": 3_000_000.0, "ccy": "JPY"} for d in days])
            assert gu._au_inc(pc, conn, asof, cfg, fx) == gu._au(conn, asof, cfg, fx)
            assert "3333.T" in gu._au_inc(pc, conn, asof, cfg, fx)[0]
        finally:
            pc["c"].close()
    finally:
        gu.close_safely(conn)


def test_facts_index_prefers_sec_pit_with_ciks_fallback(tmp_path):
    rt = tmp_path / "V213Runtime"
    ciks = tmp_path / "Cache" / "sec_companyfacts" / "ciks"
    pit = tmp_path / "Cache" / "sec_pit"
    ciks.mkdir(parents=True)
    pit.mkdir(parents=True)
    (rt / "data/cache/v21").mkdir(parents=True)
    (rt / "data/cache/v21/company_tickers_exchange.json").write_text(
        json.dumps({"fields": ["cik", "name", "ticker", "exchange"], "data": [[320193, "Apple", "AAPL", "Nasdaq"], [1045810, "NVIDIA", "NVDA", "Nasdaq"]]}),
        encoding="utf-8",
    )
    (ciks / "CIK0000320193.json").write_text("{}", encoding="utf-8")
    (pit / "CIK0000320193.json.gz").write_bytes(b"gz")
    (ciks / "CIK0001045810.json").write_text("{}", encoding="utf-8")
    now = datetime(2026, 12, 26, 12, tzinfo=timezone.utc)
    rcq._FI_CACHE.clear()
    idx = rcq.facts_index(rt, now)
    assert idx["AAPL"][1].parent.name == "sec_pit" and idx["AAPL"][1].name.endswith(".json.gz")
    assert idx["NVDA"][1].parent.name == "ciks" and idx["NVDA"][1].name.endswith(".json")
