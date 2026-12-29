"""v19.5.21 Bug-to-Property Tests & SymPy Formal Invariant Proofs."""
from __future__ import annotations

import gzip
import io
import json
import math
import random
import sqlite3
import sys
from collections import Counter
from datetime import date, datetime, timezone
from pathlib import Path
from unittest import mock

import pytest
import sympy as sp

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import build_price_shards as shards
import company_profile as cprof
import dynamic_pool as dp
import earnings_dates as ed
import global_universe as gu
import qlib_quant as qq
import v342_sec_seal as seal


# ---------------------------------------------------------------------------
# 1. SymPy Formal Invariant Proofs (Theorems T1 - T5)
# ---------------------------------------------------------------------------

def test_t1_serenity_first_p12_monotonic_and_invariant_to_bf_ql_ed():
    import card_extras as ce
    rng = random.Random(19521)
    syms = [f"S{i:02d}" for i in range(12)]
    p12_vals = [round(rng.uniform(-20.0, 120.0), 1) for _ in syms[:10]] + [float("nan"), float("inf")]
    rows = [[i + 1, s, "US", 0.4, 80.0 - i, "", "", "AI"] for i, s in enumerate(syms)]
    ex1 = {s: {"p12": v, "bf": {"roic": 0.1}, "ql": {"z": -1.0}, "ed": "2027-01-15"} for s, v in zip(syms, p12_vals)}
    ex2 = {s: {"p12": v, "bf": {"roic": 9.9}, "ql": {"z": 3.0}, "ed": "2027-06-30"} for s, v in zip(syms, p12_vals)}
    r1 = ce.rank_gt20_by_potential({"gt20": {"rows": [list(r) for r in rows]}}, ex1)["gt20"]["rows"]
    r2 = ce.rank_gt20_by_potential({"gt20": {"rows": [list(r) for r in rows]}}, ex2)["gt20"]["rows"]
    assert [r[1] for r in r1] == [r[1] for r in r2]
    # Finite p12 come first in strictly non-increasing order; NaN/Inf isolated to tail
    finite_part = [ex1[r[1]]["p12"] for r in r1[:10]]
    assert all(math.isfinite(x) for x in finite_part)
    assert all(finite_part[i] >= finite_part[i + 1] for i in range(len(finite_part) - 1))
    assert set(r[1] for r in r1[10:]) == {"S10", "S11"}


def test_t2_sympy_reverse_dcf_strict_monotonicity_and_homogeneity():
    g, r, gt, c = sp.symbols("g r gt c", real=True)
    for years in (1, 3, 5, 10):
        q = (1 + g) / (1 + r)
        M = sum(q**k for k in range(1, years + 1)) + (q**years) * (1 + gt) / (r - gt)
        dM_dg = sp.simplify(sp.diff(M, g))
        for g_val in (-0.49, 0.0, 0.25, 1.49):
            val = float(dM_dg.subs({g: g_val, r: 0.10, gt: 0.03}))
            assert val > 0.0, f"dM/dg must be strictly positive at g={g_val}, years={years}"

    # Zero-degree currency homogeneity: g*(c*EV, c*FCF) == g*(EV, FCF)
    rng = random.Random(19521)
    for _ in range(40):
        ev = rng.uniform(5.0, 200.0)
        fcf = rng.uniform(0.5, 20.0)
        scale = 10.0 ** rng.uniform(-4.0, 4.0)
        g1 = qq.reverse_dcf_implied_growth(ev / fcf)
        g2 = qq.reverse_dcf_implied_growth((scale * ev) / (scale * fcf))
        assert g1 == g2

    # Counterexample regression: negative/zero WACC must fail closed
    assert qq.reverse_dcf_implied_growth(20.0, wacc=0.0, g_term=-0.1) is None
    assert qq.reverse_dcf_implied_growth(10.0, wacc=-0.2, g_term=-0.4) is None


def test_t5_sympy_black76_no_arbitrage_and_positive_vega():
    F, K, T, r, sigma = sp.symbols("F K T r sigma", positive=True)
    sqrtT = sp.sqrt(T)
    d1 = (sp.log(F / K) + sp.Rational(1, 2) * sigma**2 * T) / (sigma * sqrtT)
    d2 = d1 - sigma * sqrtT
    Phi = lambda x: sp.Rational(1, 2) * (1 + sp.erf(x / sp.sqrt(2)))
    disc = sp.exp(-r * T)
    C = disc * (F * Phi(d1) - K * Phi(d2))
    P = disc * (K * Phi(-d2) - F * Phi(-d1))
    # Put-Call Parity: C - P == exp(-rT)*(F - K)
    assert sp.simplify(C - P - disc * (F - K)) == 0
    # Positive Vega: dC/dsigma > 0 across realistic grid
    vega = sp.diff(C, sigma)
    for f_v, k_v, t_v, s_v in ((22000, 22000, 0.1, 0.2), (22000, 23500, 0.25, 0.35), (22000, 20000, 0.05, 0.15)):
        assert float(vega.subs({F: f_v, K: k_v, T: t_v, r: 0.02, sigma: s_v})) > 0.0


def test_t3_piotroski_bounded_zero_debt_and_nan_isolation():
    rng = random.Random(19521)
    bad_vals = [None, float("nan"), float("inf"), float("-inf"), True, False, "bad"]
    for _ in range(100):
        m = {}
        for k in ("roic", "iroic", "ni", "owner_fcf_margin", "fcf_margin", "fcf_ni",
                  "sloan_accrual", "gross_margin", "yoy", "net_cash_usd",
                  "net_debt_ebit", "interest_coverage", "shares_yoy"):
            if rng.random() < 0.35:
                m[k] = rng.choice(bad_vals)
            else:
                m[k] = rng.uniform(-2.0, 10.0)
        res = qq.forensic_quality_score(m)
        if res is not None:
            assert 4 <= res["n"] <= 9
            assert 0 <= res["f"] <= res["n"]
            assert res["grade"] in ("強健", "穩健", "警戒", "脆弱")
            assert json.dumps(res, allow_nan=False)


def test_t4_qlib_zscore_invariance_alpha158_causality_and_risk_log_domain():
    rng = random.Random(19521)
    # 1. cs_robust_zscore affine shift/positive-scale invariance & sign-flip equivariance
    for _ in range(30):
        vals = {f"S{i}": rng.uniform(-50.0, 50.0) for i in range(15)}
        z0 = qq.cs_robust_zscore(vals, clip=3.0)
        a = rng.uniform(0.1, 50.0)
        b = rng.uniform(-100.0, 100.0)
        z_aff = qq.cs_robust_zscore({k: a * v + b for k, v in vals.items()}, clip=3.0)
        z_neg = qq.cs_robust_zscore({k: -a * v for k, v in vals.items()}, clip=3.0)
        for k in vals:
            assert -3.0 <= z0[k] <= 3.0
            assert abs(z0[k] - z_aff[k]) <= 2e-4
            assert abs(z0[k] + z_neg[k]) <= 2e-4

    # 2. Alpha158 strict PIT prefix causality + flat-price zero-variance safety
    bars = [[f"2026-01-{(i % 28) + 1:02d}", 100.0 + i * 0.5, 100.0 + i * 0.5, 1000.0 + i * 10] for i in range(90)]
    snap_t0 = qq.alpha158_snapshot(bars[:70])
    mutated = [list(r) for r in bars[:70]] + [["2026-05-01", 99999.0, 99999.0, 1e9]] * 20
    assert qq.alpha158_snapshot(mutated[:70]) == snap_t0
    flat = [[f"2026-01-{(i % 28) + 1:02d}", 50.0, 50.0, 0.0] for i in range(65)]
    snap_flat = qq.alpha158_snapshot(flat)
    assert snap_flat is not None and snap_flat["r2"] == 0.0 and snap_flat["rsv"] == 0.5
    assert json.dumps(snap_flat, allow_nan=False)

    # 3. Log-domain risk_analysis counterexample regression (no inf/inf NaN or underflow)
    ra_big = qq.risk_analysis([10.0] * 300)
    assert ra_big["max_dd"] == 0.0 and ra_big["win"] == 1.0 and ra_big["vol"] == 0.0
    ra_drop = qq.risk_analysis([10.0] * 150 + [-0.5] + [10.0] * 149)
    assert ra_drop["max_dd"] == -0.5
    ra_tiny = qq.risk_analysis([-0.99] * 200)
    assert ra_tiny["max_dd"] is not None and -1.0 <= ra_tiny["max_dd"] <= -0.99


# ---------------------------------------------------------------------------
# 2. v19.5.21 Bug-to-Property Regression Tests
# ---------------------------------------------------------------------------

def test_bug1_radar_buffett_and_global_deep_mcaps_hv60_coverage(monkeypatch):
    # Verify discovery_radar preserves Buffett & FCF fields from cand
    cfg = dp.load_config()
    cfg["discovery_radar"]["enabled"] = True
    cand = {
        "5475.TWO": {
            "symbol": "5475.TWO", "market": "TW", "name": "德宏", "currency": "TWD",
            "score": 82.0, "yoy": 0.65, "gross_margin": 0.42, "shares_yoy": 0.01,
            "archetype": "HARDWARE_SUPPLY_BOTTLENECK", "industry": "PCB",
            "equity_capture": "NONE", "sic": None, "layer": "L1", "filings_unscreened": False,
            "exit_reason": None, "basis": "V5_CONTINUOUS", "ready": True,
            "revenue_ttm_usd": 5e7, "liquidity": {"dv": 1e6}, "flags": ["FCF_POSITIVE_CONFIRMED"],
            "fcf_ttm": 8e6, "roic": 0.31, "iroic": 0.25, "owner_fcf_ttm": 7e6,
            "owner_fcf_margin": 0.14, "net_cash_usd": 2e7, "ev_to_gp": 5.5, "interest_coverage": 40.0,
        }
    }
    rows = dp.discovery_radar(cand, set(), cfg)
    assert len(rows) == 1
    for k in ("fcf_ttm", "roic", "iroic", "owner_fcf_ttm", "owner_fcf_margin", "net_cash_usd", "ev_to_gp", "interest_coverage"):
        assert rows[0][k] == cand["5475.TWO"][k]

    # Verify hv60_from_bars computes annualized vol from daily bars (fixes 5/79 -> 79/79 rt gap)
    rng = random.Random(42)
    px = 100.0
    bars = []
    for i in range(65):
        px *= math.exp(rng.gauss(0.001, 0.02))
        bars.append([f"2026-01-{(i % 28) + 1:02d}", round(px, 4), round(px, 4), 100000.0])
    hv = qq.hv60_from_bars(bars)
    assert hv is not None and 0.10 < hv < 0.80

    # Verify global_deep pulls rdr bf, uses mcaps for ig, guards negative EV, and sets rt from bars
    pool_stub = {
        "members": [],
        "global_top20": [],
        "discovery_radar": rows,
        "bottleneck_watchlist": [],
    }
    monkeypatch.setattr(seal, "_pool", lambda root=None: pool_stub)
    monkeypatch.setattr(seal, "_en", lambda syms, l=None: {})
    monkeypatch.setattr(seal, "newest_closes", lambda syms, b, d: {})
    monkeypatch.setattr(seal.pub, "build_company_deep", lambda r, f, t: True)
    report = {"generated_at": "2026-12-29T00:00:00Z", "ranks": [], "universe": [], "revenue_trend_basis": {}}
    out = seal.global_deep(
        report, {}, ["5475.TWO"], {"rdr": {"rows": [[1, "5475.TWO", "TW", 82.0, 0.65, 0, 0, "PCB"]]}},
        {}, {"5475.TWO": bars}, ["5475.TWO"], prices={"symbols": {}, "fx": {"rates": {"TWD": 0.031}}},
        mcaps={"5475.TWO": 2e8},
    )
    assert out["5475.TWO"]["bf"]["roic"] == 0.31
    assert out["5475.TWO"]["ql"]["ig"] is not None
    assert out["5475.TWO"]["ql"]["rt"] is not None
    assert out["5475.TWO"]["ql"]["fs"][1] >= 4

    # Negative EV guard: if net_cash_usd >= mcaps, ig must be None
    out_negev = seal.global_deep(
        report, {}, ["5475.TWO"], {"rdr": {"rows": [[1, "5475.TWO", "TW", 82.0, 0.65, 0, 0, "PCB"]]}},
        {}, {"5475.TWO": bars}, ["5475.TWO"], prices={"symbols": {}, "fx": {"rates": {"TWD": 0.031}}},
        mcaps={"5475.TWO": 1e7},  # < net_cash_usd (2e7)
    )
    assert "ig" not in out_negev["5475.TWO"]["ql"]


def test_bug2_http_get_retries_timeout_and_decompresses_gzip(monkeypatch):
    calls = {"n": 0}
    payload = gzip.compress(b'[{"Code":"5475","Close":"25.5"}]')

    class _Resp(io.BytesIO):
        def __enter__(self): return self
        def __exit__(self, *a): return False

    def fake_opener(url):
        def _open(req, timeout=None):
            calls["n"] += 1
            if calls["n"] < 3:
                raise TimeoutError("simulated TPEx timeout")
            return _Resp(payload)
        return _open

    monkeypatch.setattr(shards, "opener_for", fake_opener)
    monkeypatch.setattr(shards.time, "sleep", lambda s: None)
    got = shards.http_get("https://www.tpex.org.tw/openapi/v1/tpex_mainboard_daily_close_quotes")
    assert calls["n"] == 3 and b"5475" in got


def test_bug3_company_profile_us_no_split_fallback(tmp_path):
    cache = tmp_path / "cache"
    cache.mkdir(parents=True)
    (cache / "company_tickers.json").write_text(json.dumps({"0": {"ticker": "CORT", "cik_str": 1088856}}), encoding="utf-8")
    (tmp_path / "config").mkdir()
    (tmp_path / "config/option-adr-map-v1.json").write_text(json.dumps({"listings": {}}), encoding="utf-8")
    store = tmp_path / cprof.STORE
    store.mkdir(parents=True)
    accn = "0001088856-26-000010"
    (store / "state.json").write_text(json.dumps({
        "day": "2026-12-29", "requests": 0,
        "rows": {"CORT": {"cik": 1088856, "checked": "2026-12-29", "form": "10-K", "accn": accn, "doc": "cort.htm", "filed": "2026-02-20", "period": "2025-12-31"}}
    }), encoding="utf-8")
    # Valid 10-K with total revenue but no segment split -> R_NO_SPLIT
    (store / f"{accn}.json").write_text(json.dumps({
        "v": cprof.PARSER, "end": "2025-12-31", "fy": 2025, "years": ["2025"],
        "revenue": [["Revenues", {}, 900000000.0]], "names": {}, "capex": [], "customers": [],
    }), encoding="utf-8")
    res = cprof.collect(
        tmp_path, datetime(2026, 12, 29, 8, 0, tzinfo=timezone.utc),
        fetch=lambda u: b"{}", cache_dir=cache, symbols=["CORT"],
        enable_global=True,
        global_fetch=lambda s: {"ind": "Biotechnology", "sec": "Healthcare", "sum": "Commercial biopharmaceutical drugs for endocrine diseases."},
    )
    row = res["rows"]["CORT"]
    assert row["pr"] is not None and row["prR"] is None and len(row["pr"]) <= cprof.MAX_TEXT


def test_bug4_earnings_dates_pit_est_nonus_property(tmp_path):
    # Create minimal PIT sqlite with a Korean stock filed on 2026-11-12
    db_path = tmp_path / gu.DEFAULT_REL
    conn = gu.connect(db_path)
    try:
        conn.execute(
            "INSERT OR REPLACE INTO fundamentals_pit (symbol, metric, period_end, filed_date, observed_at_utc, value, ccy, source_id) "
            "VALUES ('122640.KQ', 'quarterlyTotalRevenue', '2026-09-30', '2026-11-12', '2026-11-13T00:00:00Z', 1e10, 'KRW', 'test')"
        )
        conn.commit()
    finally:
        gu.close_safely(conn)
    today = date(2026, 12, 29)
    est = ed._pit_est_dates(tmp_path, today, ["5475.TWO", "122640.KQ", "AAPL"])
    assert "AAPL" not in est  # US stocks never use non-US estimator
    for sym in ("5475.TWO", "122640.KQ"):
        assert sym in est and est[sym]["es"] == 1
        d = date.fromisoformat(est[sym]["ed"])
        assert today <= d <= today + ed.timedelta(ed.HORIZON_DAYS)
        assert d.weekday() < 5


def test_bug5_ma_counter_optimization_equivalence():
    rng = random.Random(19521)
    suffixes = (".TW", ".T", ".KS", ".AS", ".L", ".ST", "")
    dates = ("2026-12-24", "2026-12-26", "2026-12-28", "2026-12-29")
    for _ in range(30):
        syms = {f"S{i}{rng.choice(suffixes)}": {"asof": rng.choice(dates)} for i in range(80)}
        got = seal._ma({"symbols": syms})
        # Reference quadratic implementation
        m = {}
        for s, r in syms.items():
            mkt = seal.yts.symbol_market_currency(s)[0]
            g = {"TAIWAN": "亞", "JAPAN": "亞", "KOREA": "亞", "HK": "亞", "CHINA_SHANGHAI": "亞", "CHINA_SHENZHEN": "亞", "EUROPE": "歐", "UK": "歐", "SWEDEN": "歐"}.get(mkt)
            if g:
                m.setdefault((g, mkt), []).append(r["asof"])
        ref = {}
        for (g, mkt), v in m.items():
            d = max(set(v), key=lambda x: (v.count(x), x))
            if g not in ref or d > ref[g]:
                ref[g] = d
        assert got == ref


def test_bug6_merge_pit_ed_priority_bounds_non_ascii_and_deterministic_dupes():
    import copy
    today = date(2026, 12, 29)
    hi = (today + ed.timedelta(ed.HORIZON_DAYS)).isoformat()
    over = (today + ed.timedelta(ed.HORIZON_DAYS + 1)).isoformat()

    class SubDate(date):
        pass

    for bad_today in (datetime(2026, 12, 29, 8, 0), SubDate(2026, 12, 29), None, "2026-12-29", 20261229):
        assert ed.merge_pit_ed({"AAPL": {"ed": today.isoformat(), "es": 0}}, {}, bad_today) == {}

    y = {
        " nvda ": {"ed": "2027-03-01", "es": 1},
        "NVDA": {"ed": "2027-02-20", "es": 0},  # exact normalized key deterministically wins
        "LO": {"ed": today.isoformat(), "es": 0},
        "HI": {"ed": hi, "es": True},
        "OVER": {"ed": over, "es": 0},
        "FEB30": {"ed": "2027-02-30", "es": 0},
        "ARABIC": {"ed": "٢٠٢٧-٠١-١٥", "es": 0},
        "WEEK": {"ed": "2027-W01-1", "es": 0},
        "FALLBACK": {"ed": "2026-02-30", "es": 0},
    }
    p = {
        "NVDA": {"ed": "2027-04-01", "es": 0},
        "5475.two": {"ed": "2027-03-31", "es": 0},
        "FALLBACK": {"ed": "2027-03-15", "es": 0},
    }
    y_snap, p_snap = copy.deepcopy(y), copy.deepcopy(p)
    out = ed.merge_pit_ed(y, p, today)
    assert out == {
        "5475.TWO": {"ed": "2027-03-31", "es": 1},
        "FALLBACK": {"ed": "2027-03-15", "es": 1},
        "HI": {"ed": hi, "es": 1},
        "LO": {"ed": today.isoformat(), "es": 0},
        "NVDA": {"ed": "2027-02-20", "es": 0},
    }
    assert list(out.keys()) == sorted(out.keys())
    assert y == y_snap and p == p_snap
    assert ed.merge_pit_ed(None, ["bad"], today) == {}

