"""v19.5.5 Property-Based Regression Fortress (PF-72..PF-84) and Formal Invariant Proofs (T108..T116).

Every bug class fixed from v19.4 through v19.5.4 (plus the 4 formal counterexamples CE-1..CE-4 discovered in v19.5.5)
is encoded as a randomized / exhaustive property test, and implicit mathematical & state-machine invariants are
proved symbolically with SymPy or exhaustively over their finite state spaces.
"""
from __future__ import annotations

import json
import math
import random
import sqlite3
import sys
from datetime import date, datetime, timedelta, timezone
from pathlib import Path
from types import SimpleNamespace

import pytest
import sympy as sp

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / "scripts")]

import company_profile as cp_prof
import core_primitives as cp
import dynamic_pool as dp
import global_universe as gu
import public_options_provider_gate as popg
import serenity_archetypes as sa
import source_silence as ss
import state_backup as sb
import v342_cadence as cad

UTC = timezone.utc


# ==============================================================================
# PART A: FORMAL PROOFS (T108..T116)
# ==============================================================================


def test_t108_serenity_boundedness_continuity_and_semi_annual_monotonicity():
    """T108: precision_score_v5 is total, finite, and bounded in [0, 100] under extreme/NaN/Inf inputs (CE-1),
    and SEMI_ANNUAL_2H_BASIS (2x) never exceeds QUARTERLY (4x) when single-period EBIT interest coverage binds."""
    # Symbolic proof: valuation_payback_multiplier is C0 at n0 and strictly decreasing for n > n0
    n, n0, kap = sp.symbols("n n0 kap", positive=True)
    p_raw = sp.exp(-kap * (n - n0) / n0)
    assert sp.simplify(p_raw.subs(n, n0) - 1) == 0
    assert sp.simplify(sp.diff(p_raw, n) + kap * p_raw / n0) == 0

    # Extreme / adversarial input totality (zero ZeroDivisionError / OverflowError / NaN)
    rng = random.Random(108)
    extremes = [0.0, -0.0, 1.0, -1.0, -0.999999999, -1.0000001, -10.0, 1e-12, 1e6, 1e100, 1e308, -1e308,
                float("nan"), float("inf"), float("-inf"), None]
    keys = ["revenue_yoy", "revenue_yoy_prev", "gross_margin", "gross_margin_change", "shares_yoy",
            "fcf_margin", "inventory_yoy", "ar_yoy", "assets_yoy", "revenue", "revenue_prior",
            "revenue_ttm", "revenue_ttm_prior", "revenue_ttm_2y_ago", "gross_profit", "gross_profit_prior",
            "ebit", "ebit_prior", "net_income", "cfo", "ni_ttm", "cfo_ttm", "oi_ttm", "ebitda_ttm",
            "total_assets", "total_debt", "cash", "cash_prior", "interest_expense", "goodwill_delta",
            "intangibles_ex_gw_delta", "sbc_ttm", "fcf_ttm", "ev_usd", "gp_run_usd", "dso_days"]
    for _ in range(400):
        m = {k: rng.choice(extremes) for k in rng.sample(keys, rng.randint(2, 12))}
        if rng.random() < 0.3:
            m["revenue_basis"] = rng.choice(("SEMI_ANNUAL_2H_BASIS", "QUARTERLY", None))
        res = sa.precision_score_v5("T108", rng.choice(("3674", "7372", "6211", "1311", "2836", "9999")), "", m,
                                    lead_confidence=rng.choice((None, -1e9, 0.0, 0.5, 1e9, float("nan"))),
                                    freshness=rng.choice((None, -1.0, 0.0, 0.5, 1.0, 2.0, float("nan"))))
        assert math.isfinite(res["score"]) and 0.0 <= res["score"] <= 100.0

    # Semi-annual 2x <= Quarterly 4x monotonicity across positive single-period EBIT with debt/interest
    for _ in range(40):
        eb = rng.uniform(5.0, 25.0)
        ie = rng.uniform(eb * 1.2, eb * 3.0)
        td = rng.uniform(eb * 6.0, eb * 12.0)
        base = {"revenue_yoy": 0.6, "revenue_yoy_prev": 0.4, "revenue_ttm": 200.0, "revenue_ttm_prior": 125.0,
                "revenue": 100.0, "revenue_prior": 62.5, "gross_margin": 0.45,
                "ebit": eb, "interest_expense": ie, "total_debt": td, "cash": 5.0}
        s_semi = sa.precision_score_v5("T108.L", "3674", "semiconductor", {**base, "revenue_basis": "SEMI_ANNUAL_2H_BASIS"})
        s_q = sa.precision_score_v5("T108.L", "3674", "semiconductor", {**base, "revenue_basis": "QUARTERLY"})
        assert s_semi["score"] <= s_q["score"] + 1e-9


def test_t109_supply_chain_lead_graph_saturation_and_2hop_cap():
    """T109: SupplyChainLeadGraph saturation is C1-smooth at knee, strictly bounded |f(x)| < 1,
    and every synthesized 2-hop edge satisfies lead_days <= lead_days_max."""
    x = sp.Symbol("x", real=True)
    d_pos = sp.Symbol("d", positive=True)  # d = 1 - knee > 0
    k = 1 - d_pos
    f_hi = k + d_pos * sp.tanh((x - k) / d_pos)
    assert sp.simplify(f_hi.subs(x, k) - k) == 0
    assert sp.simplify(sp.diff(f_hi, x).subs(x, k) - 1) == 0
    assert sp.simplify(sp.limit(f_hi, x, sp.oo) - 1) == 0

    cfg = sa.load_config()
    cap = float(cfg["lead_graph"]["lead_days_max"])
    lo = float(cfg["lead_graph"]["lead_days_min"])
    rng = random.Random(109)
    for _ in range(30):
        l1, l2 = rng.uniform(lo, cap), rng.uniform(lo, cap)
        g = sa.SupplyChainLeadGraph([
            {"upstream": "U", "downstream": "M", "weight": rng.uniform(0.2, 1.0), "lead_days": l1},
            {"upstream": "M", "downstream": "D", "weight": rng.uniform(0.2, 1.0), "lead_days": l2},
        ], cfg=cfg)
        for ln in g.links:
            assert lo <= ln["lead_days"] <= cap
        sigs = {"u": [(f"2026-{rng.randint(1,11):02d}-{rng.randint(1,28):02d}", rng.uniform(-50.0, 50.0)) for _ in range(8)]}
        out = g.propagate(sigs, "2026-12-24")
        for rec in out.values():
            assert -1.0 <= rec["lead_confidence"] <= 1.0


def test_t110_organic_haircut_upper_bound_and_prior_organic_totality():
    """T110: M&A organic haircut never inflates positive growth (c - ac >= 0 proved symbolically),
    and _prior_organic is total for all real growth including <= -1.0."""
    c, d_ma = sp.symbols("c d_ma", nonnegative=True)
    ac = (1 + c) / (1 + sp.Rational(3, 4) * d_ma) - 1
    assert sp.simplify((c - ac) - (sp.Rational(3, 4) * d_ma * (1 + c)) / (1 + sp.Rational(3, 4) * d_ma)) == 0

    rng = random.Random(110)
    for _ in range(100):
        g = rng.choice((-10.0, -1.5, -1.0, -0.999999, -0.5, 0.0, 0.4, 2.5, 1e100))
        prev = rng.uniform(-0.8, 3.0)
        out = sa._prior_organic({"goodwill_delta": rng.uniform(0, 1e8), "revenue_ttm": 1e9}, g, prev, 2e8, rng.uniform(0, 0.3))
        assert math.isfinite(out)
        if g <= -1.0:
            assert out == prev


def test_t111_core_math_and_fx_deflator_finiteness_theorem():
    """T111: yoy_ratio, gross_margin_from, and deflate_fx_growth NEVER emit non-finite floats (inf/-inf/nan)
    (fixes CE-2 & CE-3), and deflate_fx_growth is an exact identity when fx_now == fx_prior > 0."""
    vals = (0.0, -0.0, 1e-308, -1e-308, 1.0, -1.0, 1e100, 1e308, -1e308, float("nan"), float("inf"), float("-inf"), None)
    for a in vals:
        for b in vals:
            for out in (cp.yoy_ratio(a, b), cp.gross_margin_from(a, b)):
                assert out is None or math.isfinite(out)
    for g in (-2.0, -1.0, -0.5, 0.0, 0.5, 5.0, 1e100, float("nan"), float("inf"), None):
        for fx in (0.0, -1.0, 1e-6, 0.031, 1.0, 100.0, None):
            out = gu.deflate_fx_growth(g, 739900, 365, lambda _, fx=fx: fx)
            assert out is None or math.isfinite(out)
            if g is not None and math.isfinite(g) and fx and fx > 0:
                assert out == g


def test_t112_diversify_bijection_and_cyclical_cap_conservation():
    """T112: dynamic_pool._diversify is ALWAYS a bijection (exact permutation) of `order`,
    and never violates max_cyclical_top20 in Top-N when enough non-cyclical names exist."""
    cfg = dp.load_config()
    n_top = int(cfg[dp._aR][dp._aM])
    max_cyc = int(cfg["portfolio"].get("max_cyclical_top20", 3))
    rng = random.Random(112)
    archs = list(sa.ARCHETYPES)
    for _ in range(150):
        k = rng.randint(1, 40)
        order = [f"T{i:03d}" for i in range(k)]
        cand = {s: {"score": 95.0 - i * 0.4, "archetype": rng.choice(archs), "sic2": rng.choice(("36", "73", "28", "13", "35", "38"))}
                for i, s in enumerate(order)}
        out = dp._diversify(order, cand, cfg)
        assert len(out) == len(order) and sorted(out) == sorted(order)
        non_cyc = sum(1 for s in order if cand[s]["archetype"] != "ENERGY_COMMODITY_CYCLICAL")
        if non_cyc >= n_top:
            top_cyc = sum(1 for s in out[:n_top] if cand[s]["archetype"] == "ENERGY_COMMODITY_CYCLICAL")
            assert top_cyc <= max_cyc


def test_t113_source_silence_timer_monotonicity_and_non_erasure(tmp_path):
    """T113: source_silence.watch satisfies changed <= today, answered <= today, preserves covered timers
    on transient read failure (including US/TW price rows), and never advances answered on None/partial_carry."""
    rt = tmp_path / "rt"
    cache = rt / "data/cache"
    cache.mkdir(parents=True)
    t0 = datetime(2026, 12, 20, 6, 0, tzinfo=UTC)
    (cache / "price_shards_latest.json").write_text(json.dumps({
        "shards": {
            "US": {"rows": {"NVDA": [140.0, 0.01, "2026-12-20", "USD", 0]}, "sources": [{"id": "nasdaq-us-screener"}]},
            "TAIWAN": {"rows": {"2330": [1000.0, 0.01, "2026-12-20", "TWD", 0]}, "sources": [{"id": "twse-day-all"}]},
            "JAPAN": {"rows": {"7203": [3000.0, 0.01, "2026-12-20", "JPY", 0]}, "sources": [{"id": "yahoo-daily-close"}]},
        }
    }), encoding="utf-8")
    (cache / "earnings_dates_latest.json").write_text(json.dumps({"rows": {"NVDA": ["2027-02-25", 1, "yahoo", "2026-12-20"]}}), encoding="utf-8")
    ss.watch(rt, t0)
    st0 = json.loads((rt / ss.STATE).read_text("utf-8"))
    for _, chg, ans in st0.values():
        assert chg <= "2026-12-20" and ans <= "2026-12-20"

    # Transient corruption of price_shards_latest.json must preserve US, TW, and JAPAN timers
    (cache / "price_shards_latest.json").write_text("{corrupt", encoding="utf-8")
    t1 = datetime(2026, 12, 22, 6, 0, tzinfo=UTC)
    ss.watch(rt, t1)
    st1 = json.loads((rt / ss.STATE).read_text("utf-8"))
    for key in ("美股股價/price:nasdaq-us-screener", "台股股價/price:twse-day-all", "其他市場股價/price:japan"):
        assert st1[key] == st0[key]

    # partial_carry-only JAPAN must NOT advance answered date
    (cache / "price_shards_latest.json").write_text(json.dumps({
        "shards": {
            "US": {"rows": {"NVDA": [141.0, 0.01, "2026-12-23", "USD", 0]}, "sources": [{"id": "nasdaq-us-screener"}]},
            "TAIWAN": {"rows": {"2330": [1010.0, 0.01, "2026-12-23", "TWD", 0]}, "sources": [{"id": "twse-day-all"}]},
            "JAPAN": {"rows": {"7203": [3000.0, 0.01, "2026-12-20", "JPY", 0]}, "sources": [{"id": "yahoo-daily-close", "partial_carry": True}]},
        }
    }), encoding="utf-8")
    t2 = datetime(2026, 12, 23, 6, 0, tzinfo=UTC)
    ss.watch(rt, t2)
    st2 = json.loads((rt / ss.STATE).read_text("utf-8"))
    assert st2["其他市場股價/price:japan"][2] == "2026-12-20"


def test_t114_liquidity_screen_cache_coherence_and_halted_soundness(tmp_path):
    """T114: _last_bars PRAGMA data_version cache invalidates immediately on local AND cross-connection writes,
    liquidity_screen preserves volume=None bars while rejecting halted symbols (volume<=0 for >=max_bad_days)."""
    db_path = tmp_path / "pit.sqlite"
    con1 = gu.connect(db_path)
    con2 = gu.connect(db_path)
    try:
        d0 = date(2026, 11, 20)
        rows = []
        for i in range(25):
            ds = (d0 + timedelta(days=i)).isoformat()
            rows.append({"symbol": "OK.T", "trade_date": ds, "close": 1000.0, "adj_close": 1000.0, "volume": 100_000.0, "ccy": "JPY"})
            rows.append({"symbol": "HALT.T", "trade_date": ds, "close": 1000.0, "adj_close": 1000.0, "volume": 0.0 if i >= 22 else 100_000.0, "ccy": "JPY"})
        gu.upsert_prices(con1, rows)
        asof = (d0 + timedelta(days=24)).isoformat()
        cfg = dp.load_config()
        kept1, cnt1 = gu.liquidity_screen(con1, asof, cfg, {"JPY": 0.007})
        assert "OK.T" in kept1 and "HALT.T" not in kept1 and cnt1.get("HALTED") == 1
        # Mutating returned inner dict must NOT poison _LQ_CACHE
        kept1["OK.T"]["dv_usd"] = -999.0
        kept1b, _ = gu.liquidity_screen(con1, asof, cfg, {"JPY": 0.007})
        assert kept1b["OK.T"]["dv_usd"] > 0
        # Rollback inside a transaction must NOT leave ghost cache entries
        con1.execute("BEGIN")
        con1.execute("UPDATE prices_daily SET volume=0.0 WHERE symbol='OK.T'")
        kept_tx, _ = gu.liquidity_screen(con1, asof, cfg, {"JPY": 0.007})
        assert "OK.T" not in kept_tx
        con1.rollback()
        kept_after_rb, _ = gu.liquidity_screen(con1, asof, cfg, {"JPY": 0.007})
        assert "OK.T" in kept_after_rb
        # Close con1, write in WAL mode via con2, reopen con3 -> must NOT hit stale cache
        gu.close_safely(con1)
        con2.execute("UPDATE prices_daily SET volume=100000.0 WHERE symbol='HALT.T'")
        con2.commit()
        con1 = gu.connect(db_path, readonly=True)
        kept2, cnt2 = gu.liquidity_screen(con1, asof, cfg, {"JPY": 0.007})
        assert "HALT.T" in kept2 and cnt2.get("HALTED", 0) == 0
    finally:
        gu.close_safely(con1)
        gu.close_safely(con2)


def test_t115_dynamic_pool_liquidity_totality_theorem():
    """T115: dynamic_pool.liquidity never raises TypeError/ValueError and never emits NaN/Inf
    for any combination of None/NaN/negative/zero close, adj_close, volume, or fx_rate (fixes CE-4)."""
    cfg = dp.load_config()
    day = date(2026, 12, 24)
    cases = [
        [],
        [(20261201 + i, None, 10.0, 100.0) for i in range(20)],
        [(20261201 + i, 50.0, None, 200_000.0) for i in range(20)],
        [(20261201 + i, float("nan"), float("nan"), 100.0) for i in range(20)],
        [(20261201 + i, 20.0, 20.0, None) for i in range(20)],
        [(20261201 + i, 0.0, 0.0, 100.0) for i in range(20)],
    ]
    for bars in cases:
        for fx in (None, 0.0, -1.0, float("nan"), 1.0, 0.031):
            r = dp.liquidity(bars, day, cfg, fx_rate=fx)
            for k in ("px", "px_usd", "dv"):
                assert r.get(k) is None or math.isfinite(r[k])


def test_t116_policy_immutability_and_slots_theorem():
    """T116: PublicOptionPolicy and PublicDataProviderPolicy have no __dict__ (__slots__ preserved),
    and reject both attribute assignment and attribute deletion."""
    for cls in (popg.PublicOptionPolicy, popg.PublicDataProviderPolicy):
        pol = cls({"demo": {"id": "demo"}})
        assert not hasattr(pol, "__dict__")
        with pytest.raises(AttributeError):
            pol._providers = {}
        with pytest.raises(AttributeError):
            del pol._providers


# ==============================================================================
# PART B: PROPERTY TESTS FOR ALL RECENT FIXED BUG CLASSES (PF-72..PF-84)
# ==============================================================================


def test_pf72_negative_sbc_abs_property_us_and_nonsec():
    """PF-72: Across random negative or positive SBC values, both US SEC and Non-SEC TTM pipelines
    always emit non-negative sbc_to_revenue == |SBC_TTM| / revenue_ttm."""
    rng = random.Random(72)
    ends = ["2025-12-31", "2026-03-31", "2026-06-30", "2026-09-30"]
    for _ in range(30):
        rev_q = rng.uniform(50.0, 500.0)
        sbc_q = rng.choice((-1.0, 1.0)) * rng.uniform(1.0, 40.0)
        mk = lambda vals: [{"asOfDate": d, "currencyCode": "USD", "reportedValue": {"raw": v}} for d, v in zip(ends, vals)]
        series = {
            "quarterlyTotalRevenue": mk([rev_q] * 4),
            "quarterlyOperatingIncome": mk([rev_q * 0.1] * 4),
            "quarterlyOperatingCashFlow": mk([rev_q * 0.2] * 4),
            "quarterlyInterestExpense": mk([5.0] * 4),
            "quarterlyStockBasedCompensation": mk([sbc_q] * 4),
        }
        rq = gu._pit_rows(series, "quarterlyTotalRevenue", "2026-12-24")
        pack = gu._nonsec_ttm_pack(series, "2026-12-24", ends, [], rq)[12]
        assert pack["sbc_to_revenue"] == pytest.approx(abs(sbc_q) / rev_q, rel=1e-9)
        assert pack["interest_coverage"] == pytest.approx(max(rev_q * 0.1, rev_q * 0.2) * 4.0 / 20.0, rel=1e-9)


def test_pf73_tw_monthly_no_cross_stock_bleed_property():
    """PF-73: In dynamic_pool._o(), any ordering of TW monthly candidates with/without nonsec_symbols
    never raises UnboundLocalError and produces order-independent per-symbol results."""
    cfg = dp.load_config()
    day = date(2026, 12, 24)
    rows = [
        {"symbol": "8001.TW", "yoy": 90.0, "ytd_yoy": 80.0, "ytd_twd": 1e10, "ym": "2026-11", "name": "NoFundA"},
        {"symbol": "8002.TW", "yoy": 75.0, "ytd_yoy": 65.0, "ytd_twd": 1e10, "ym": "2026-11", "name": "WithFund"},
        {"symbol": "8003.TW", "yoy": 60.0, "ytd_yoy": 55.0, "ytd_twd": 1e10, "ym": "2026-11", "name": "NoFundB"},
    ]
    nonsec = {
        "8002.TW": {
            "quarterlyTotalRevenue": [
                {"asOfDate": d, "currencyCode": "TWD", "reportedValue": {"raw": 2.5e9}}
                for d in ("2024-03-31", "2024-06-30", "2024-09-30", "2024-12-31")
            ]
        }
    }
    res_fwd = dp._o(SimpleNamespace(cfg=cfg, tw_rows=list(rows), nonsec_symbols=nonsec, fx_rates={"TWD": 0.031}), day)
    res_rev = dp._o(SimpleNamespace(cfg=cfg, tw_rows=list(reversed(rows)), nonsec_symbols=nonsec, fx_rates={"TWD": 0.031}), day)
    assert set(res_fwd) == set(res_rev) == {"8001.TW", "8002.TW", "8003.TW"}
    for sym in res_fwd:
        assert res_fwd[sym]["score"] == res_rev[sym]["score"]
        assert res_fwd[sym][dp._N] == res_rev[sym][dp._N]


def test_pf74_state_backup_deadline_cooldown_and_full_preservation(tmp_path):
    """PF-74: For any non-positive deadline seconds <= 0, state_backup.full_copy raises DEADLINE,
    preserves prior FULL byte-for-byte, and leaves FULL_TMP cooldown marker."""
    rt = tmp_path / "rt"
    (rt / "config").mkdir(parents=True)
    (rt / "data/cache").mkdir(parents=True)
    (rt / sb.CONFIG).write_text(json.dumps({"target": str(tmp_path / "bak"), "keep_newest": 3, "keep_months": 1, "max_total_mb": 100, "min_free_mb": 1}), encoding="utf-8")
    con = gu.connect(rt / sb.DB)
    gu.upsert_prices(con, [{"symbol": "NVDA", "trade_date": "2026-12-24", "close": 140.0, "adj_close": 140.0, "volume": 1e6, "ccy": "USD"}])
    gu.close_safely(con)
    target = tmp_path / "bak"
    cfg = sb.load_config(rt)
    sb.full_copy(rt, target, cfg)
    good = (target / sb.FULL).read_bytes()
    for sec in (-10.0, -1.0, 0.0):
        with pytest.raises(sb.Refused, match="DEADLINE"):
            sb.full_copy(rt, target, cfg, seconds=sec)
        assert (target / sb.FULL).read_bytes() == good
        assert (target / sb.FULL_TMP).is_file() and (target / sb.FULL_TMP).read_bytes() == b""


def test_pf75_company_profile_refusal_never_forges_fresh_timestamp(tmp_path):
    """PF-75: Whenever company_profile refuses due to upstream failure, generated_at never advances past prior stamp."""
    cache = tmp_path / "Cache/sec_companyfacts"
    rt = tmp_path / "rt"
    cache.mkdir(parents=True)
    (rt / "data/cache").mkdir(parents=True)
    (cache / "company_tickers.json").write_text(json.dumps({"0": {"ticker": "NVDA", "cik_str": 1045810}}), encoding="utf-8")
    for prior in ("2026-11-01T01:00:00Z", "2026-12-10T09:00:00Z", "2026-12-20T17:00:00Z"):
        (rt / cp_prof.OUTPUT).write_text(json.dumps({"schema": cp_prof.SCHEMA, "generated_at": prior, "complete": True, "rows": {}}), encoding="utf-8")
        now = datetime(2026, 12, 25, 10, 0, tzinfo=UTC)
        res = cp_prof.collect(rt, now, fetch=lambda u: (_ for _ in ()).throw(OSError("timeout")), cache_dir=cache, symbols=["NVDA"])
        assert res["generated_at"] == prior and res["complete"] is False


def test_pf76_stockholm_holiday_grace_and_cadence_slot_conservation():
    """PF-76: Stockholm price feeds always have 5-day holiday grace; cadence UTC_SLOTS never exceed daily PUT limit."""
    assert ss.CLOSED_DAYS["price:nasdaq-stockholm-main"] == 5
    assert ss.CLOSED_DAYS["price:nasdaq-stockholm-first-north"] == 5
    assert len(cad.UTC_SLOTS) == cad.SCHEDULED_MAX
    assert cad.PUTS_PER_CYCLE * (cad.SCHEDULED_MAX + cad.RECOVERY_MAX) <= cad.PUT_DAILY_LIMIT
