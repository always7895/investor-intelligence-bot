"""v19.5.17 Qlib quantitative engine SymPy formal proofs, generative property tests, and live regression tests."""
import json
import math
import random
import sys
from datetime import date, datetime, timezone
from pathlib import Path

import pytest
import sympy as sp

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import dynamic_pool as dp
import qlib_quant as qq
import track_record as tr
import v342_sec_seal as seal


def test_sympy_formal_proofs_qlib_invariants():
    """Item 8: Formal SymPy proofs for Qlib RobustZScoreNorm, CSRankNorm, OLS R^2, and Product MaxDD."""
    # P1: Affine shift & positive scale invariance of RobustZScoreNorm: (a*x+b - (a*m+b)) / (a*mad) == (x - m) / mad
    x, m, mad, a, b = sp.symbols("x m mad a b", real=True)
    z_orig = (x - m) / mad
    z_aff = ((a * x + b) - (a * m + b)) / (a * mad)
    assert sp.simplify(z_aff - z_orig) == 0

    # P2: CSRankNorm boundary proof: for n >= 2 and rank r in [0, n - 1], f(r) = 2*r/(n - 1) - 1 maps 0 -> -1 and n-1 -> +1
    r, n = sp.symbols("r n", real=True)
    f_rank = 2 * r / (n - 1) - 1
    assert sp.simplify(f_rank.subs(r, 0)) == -1
    assert sp.simplify(f_rank.subs(r, n - 1)) == 1
    assert sp.simplify(sp.diff(f_rank, r) - 2 / (n - 1)) == 0

    # P3: Cauchy-Schwarz identity for 3-point OLS R^2: sxx*syy - sxy^2 >= 0 => R^2 in [0, 1]
    y0, y1, y2 = sp.symbols("y0 y1 y2", real=True)
    ys = [y0, y1, y2]
    my = sum(ys) / 3
    sxx = sp.Integer(2)  # (-1)^2 + 0^2 + 1^2
    syy = sum((y - my) ** 2 for y in ys)
    sxy = (-1) * (y0 - my) + 0 * (y1 - my) + 1 * (y2 - my)
    diff_cs = sp.factor(sxx * syy - sxy ** 2)
    # Must factor to a non-negative square: (1/3) * (y0 - 2*y1 + y2)^2 >= 0
    assert sp.simplify(diff_cs - sp.Rational(1, 3) * (y0 - 2 * y1 + y2) ** 2) == 0

    # P4: Product equity drawdown bounded in [-1, 0] for any eq > 0 and peak >= eq
    eq, pk = sp.symbols("eq pk", positive=True)
    dd = eq / pk - 1
    assert sp.simplify(dd.subs(eq, pk)) == 0
    assert sp.limit(dd, eq, 0, dir="+") == -1


def test_property_cs_robust_zscore_and_rank_norm():
    """Generative property tests for Qlib RobustZScoreNorm and CSRankNorm."""
    rng = random.Random(19517)
    for _ in range(80):
        n = rng.randint(3, 40)
        vals = {f"S{i}": rng.uniform(-1e4, 1e4) for i in range(n)}
        # Inject poisoned values that must be rejected
        poisoned = {**vals, "NAN": float("nan"), "INF": float("inf"), "BOOL": True, "STR": "bad", "NONE": None}
        z = qq.cs_robust_zscore(poisoned, clip=3.0)
        assert set(z.keys()) == set(vals.keys())
        assert all(-3.0 <= v <= 3.0 and math.isfinite(v) for v in z.values())

        # Positive affine invariance (for non-clipped interior values)
        scale = rng.uniform(0.5, 50.0)
        shift = rng.uniform(-500.0, 500.0)
        z_aff = qq.cs_robust_zscore({k: scale * v + shift for k, v in vals.items()}, clip=3.0)
        for k in vals:
            assert abs(z[k] - z_aff[k]) <= 1e-3

        # CSRankNorm bounds and order preservation
        rnk = qq.cs_rank_norm(poisoned)
        assert set(rnk.keys()) == set(vals.keys())
        assert all(-1.0 <= v <= 1.0 and math.isfinite(v) for v in rnk.values())
        keys = list(vals.keys())
        for i in range(min(10, len(keys))):
            for j in range(i + 1, min(10, len(keys))):
                if vals[keys[i]] < vals[keys[j]]:
                    assert rnk[keys[i]] < rnk[keys[j]]
                elif vals[keys[i]] == vals[keys[j]]:
                    assert rnk[keys[i]] == rnk[keys[j]]

    # Degenerate inputs fail safely
    assert qq.cs_robust_zscore({"A": 5.0, "B": 5.0, "C": 5.0}) == {"A": 0.0, "B": 0.0, "C": 0.0}
    assert qq.cs_robust_zscore({"A": 1.0, "B": 2.0}) == {"A": 0.0, "B": 0.0}
    assert qq.cs_robust_zscore({"A": 1.0}, clip=0.0) == {}
    assert qq.cs_robust_zscore({"A": 1.0}, clip=True) == {}
    assert qq.cs_rank_norm({"A": 10.0}) == {"A": 0.0}
    assert qq.cs_rank_norm({"A": 5.0, "B": 5.0, "C": 5.0}) == {"A": 0.0, "B": 0.0, "C": 0.0}


def test_property_alpha158_snapshot_bounds_and_regimes():
    """Generative property tests for Qlib Alpha158 deterministic factors."""
    rng = random.Random(1951702)
    for _ in range(60):
        n = rng.randint(21, 70)
        p = rng.uniform(5.0, 500.0)
        bars = []
        for i in range(n):
            p = max(0.01, p * (1.0 + rng.uniform(-0.08, 0.08)))
            v = rng.uniform(0.0, 1e8)
            bars.append([20260101 + i, p, v])
        snap = qq.alpha158_snapshot(bars)
        assert snap is not None
        assert 0.0 <= snap["r2"] <= 1.0
        assert 0.0 <= snap["rsv"] <= 1.0
        assert -1.0 <= snap["sumd"] <= 1.0
        if "corr" in snap:
            assert -1.0 <= snap["corr"] <= 1.0
        assert isinstance(snap["tag"], str) and 1 <= len(snap["tag"]) <= 20

    # Pure linear institutional uptrend with rising volume -> 量價齊揚趨勢
    up_bars = [[20260101 + i, 100.0 + i * 2.0, 100000.0 + i * 5000.0] for i in range(30)]
    up_snap = qq.alpha158_snapshot(up_bars)
    assert up_snap is not None and up_snap["r2"] >= 0.99 and up_snap["tag"] == "量價齊揚趨勢"

    # Flat constant price -> no division by zero
    flat_bars = [[20260101 + i, 50.0, 1000.0] for i in range(25)]
    flat_snap = qq.alpha158_snapshot(flat_bars)
    assert flat_snap is not None and flat_snap["r2"] == 0.0 and flat_snap["rsv"] == 0.5

    # Short / malformed inputs fail closed
    assert qq.alpha158_snapshot([[20260101, 100.0]] * 10) is None
    assert qq.alpha158_snapshot(None) is None


def test_property_ic_risk_analysis_and_topk_dropout():
    """Generative property tests for Qlib SigAnaRecord IC, risk_analysis, and TopkDropoutStrategy."""
    rng = random.Random(1951703)
    # Perfect monotonic signal -> RankIC == 1.0
    preds = {f"S{i}": float(i) for i in range(20)}
    labels = {f"S{i}": float(i) ** 2 for i in range(20)}
    ic_res = qq.signal_ic_analysis(preds, labels)
    assert ic_res["n"] == 20 and ic_res["rank_ic"] == 1.0 and ic_res["ic"] > 0.9

    # Random risk_analysis bounds
    for _ in range(50):
        rs = [rng.uniform(-0.35, 0.35) for _ in range(rng.randint(3, 36))]
        ra = qq.risk_analysis(rs, n_periods=12, mode="product")
        assert ra["n"] == len(rs)
        assert -1.0 <= ra["max_dd"] <= 0.0
        assert 0.0 <= ra["win"] <= 1.0
        ra_sum = qq.risk_analysis(rs, n_periods=12, mode="sum")
        assert ra_sum["max_dd"] <= 0.0

    # Total wipeout (-100%) in product mode -> fail-closed ann_ret=None, max_dd=-1.0
    wipe = qq.risk_analysis([0.1, -1.0, 0.2], n_periods=12, mode="product")
    assert wipe["ann_ret"] is None and wipe["max_dd"] == -1.0

    # TopkDropoutStrategy invariants: cardinality, churn cap <= n_drop, hard_exit always removed
    for _ in range(60):
        u_n = rng.randint(5, 40)
        univ = [f"T{i}" for i in range(u_n)]
        rng.shuffle(univ)
        topk = rng.randint(3, 20)
        n_drop = rng.randint(0, 5)
        held = rng.sample(univ, k=min(topk, u_n))
        hard = set(rng.sample(held, k=rng.randint(0, min(2, len(held)))))
        days = {s: rng.randint(1, 20) for s in held}
        plan = qq.topk_dropout_plan(held, univ, topk=topk, n_drop=n_drop, hold_thresh=5, held_days=days, hard_exit=hard)
        expected_size = min(topk, len([s for s in univ if s not in hard]))
        assert len(plan["target"]) == expected_size
        assert len(set(plan["target"])) == expected_size
        assert not (set(plan["target"]) & hard)
        assert plan["voluntary_swaps"] <= n_drop
        # No holding with held_days < 5 should be voluntarily swapped out
        for d_sym in plan["dropped"]:
            if len([s for s in held if s not in hard]) <= expected_size:
                assert days.get(d_sym, 5) >= 5


def test_regression_dynamic_pool_refresh_numbers_preserves_buffett_moat_fields(tmp_path, monkeypatch):
    """Live v19.5.16 P0 regression test: refresh_numbers() MUST persist all 7 Buffett moat fields."""
    pool_dir = tmp_path / "data" / "cache"
    pool_dir.mkdir(parents=True)
    initial_pool = {
        "schema": "test",
        "asof": "2026-12-24",
        "members": [{"symbol": "AMAT", "cik": 6951, "name": "Applied Materials", "market": "US", "rank": 1, "score": 80.0, "basis": "FULL", "eligible": True}],
        "global_top20": [],
    }
    (pool_dir / dp.POOL_FILE).write_text(json.dumps(initial_pool), encoding="utf-8")

    fake_cand = {
        "AMAT": {
            "symbol": "AMAT", "cik": 6951, "name": "Applied Materials", "market": "US", "currency": "USD",
            "score": 86.22, "basis": "FULL", "eligible": True, "ready": True, "flags": ["FCF_POSITIVE_CONFIRMED"],
            "equity_capture": "LOW", "industry": "Semiconductors", "layer": "WFE", "archetype": "HARDWARE_SUPPLY_BOTTLENECK",
            "phase": None, "yoy": 0.22, "gross_margin": 0.48, "shares_yoy": -0.02,
            "roic": 0.3775, "iroic": 0.412, "owner_fcf_ttm": 4.2e9, "owner_fcf_margin": 0.159,
            "net_cash_usd": 2.906e9, "ev_to_gp": 11.18, "interest_coverage": 42.55,
            "fcf_ttm": 5.0e9, "sbc_ttm": 0.8e9, "buyback_ttm": 2.0e9, "dividends_ttm": 1.0e9,
        }
    }

    class DummyInp:
        cfg = dp.load_config()
        records = None

    monkeypatch.setattr(dp, "_eval_1d", lambda gu, inp, ids, dt, ps: fake_cand)
    monkeypatch.setattr(dp, "_s1_label", lambda rows, inp: rows)
    monkeypatch.setattr(dp, "_diversify", lambda syms, g, cfg: syms)
    monkeypatch.setattr(dp, "discovery_radar", lambda g, ps, cfg: [])
    monkeypatch.setattr(dp, "_bw_rows", lambda g: [])

    out = dp.refresh_numbers(DummyInp(), "2026-12-24", tmp_path)
    m0 = out["members"][0]
    assert m0["roic"] == 0.3775
    assert m0["iroic"] == 0.412
    assert m0["owner_fcf_margin"] == 0.159
    assert m0["net_cash_usd"] == 2.906e9
    assert m0["ev_to_gp"] == 11.18
    assert m0["interest_coverage"] == 42.55
    assert m0["owner_fcf_ttm"] == 4.2e9

    # Also verify global_deep seals both bf and ql end-to-end
    members_cs = [
        {**m0, "symbol": "AMAT"},
        {**m0, "symbol": "NVDA", "yoy": 0.90, "roic": 0.85, "owner_fcf_margin": 0.45},
        {**m0, "symbol": "KLAC", "yoy": 0.30, "roic": 0.50, "owner_fcf_margin": 0.30},
        {**m0, "symbol": "LRCX", "yoy": 0.18, "roic": 0.32, "owner_fcf_margin": 0.19},
    ]
    monkeypatch.setattr(seal, "_pool", lambda: {"members": members_cs, "global_top20": members_cs})
    monkeypatch.setattr(seal, "_en", lambda syms: {})
    import re
    monkeypatch.setattr(seal, "_deny", lambda: re.compile(r"(?!)"))
    monkeypatch.setattr(seal, "newest_closes", lambda syms, bars, day: {})
    up_bars = [[20260101 + i, 100.0 + i * 2.0, 1e6 + i * 1e4] for i in range(30)]
    deep = seal.global_deep({"universe": [], "generated_at": "2026-12-27T00:00:00Z", "records": [], "ranks": []}, {}, ["AMAT", "NVDA"], {}, {}, {"AMAT": up_bars, "NVDA": up_bars}, ["AMAT", "NVDA"])
    assert deep["AMAT"]["bf"]["roic"] == 0.3775
    assert deep["AMAT"]["bf"]["iroic"] == 0.412
    assert "ql" in deep["AMAT"] and 0.0 <= deep["AMAT"]["ql"]["pct"] <= 100.0
    assert deep["AMAT"]["ql"]["tag"] == "量價齊揚趨勢"


def test_icir_summary_boundaries_and_precision():
    # Unrounded mean/std division: [0.01, 0.02, 0.04] -> mean=0.023333.., std=0.015275.., icir=1.5275 (not 1.5229)
    r = qq.icir_summary([0.01, 0.02, 0.04])
    assert r == {"n": 3, "ic_mean": 0.0233, "ic_std": 0.0153, "icir": 1.5275, "pos_ratio": 1.0}
    assert qq.icir_summary((0.01, 0.02, 0.04)) == r
    # Constant & sub-1e-12 jitter -> icir is None; tiny >1e-12 std -> finite icir
    assert qq.icir_summary([0.1, 0.1, 0.1]) == {"n": 3, "ic_mean": 0.1, "ic_std": 0.0, "icir": None, "pos_ratio": 1.0}
    assert qq.icir_summary([0.5, 0.5 + 1e-14])["icir"] is None
    assert qq.icir_summary((0.5, 0.5 + 1e-9))["icir"] is not None
    # Negative zero normalization & pos_ratio boundaries (strictly > 0.0)
    z0 = qq.icir_summary([-1e-9, -1e-9])
    assert z0["ic_mean"] == 0.0 and not math.copysign(1.0, z0["ic_mean"]) < 0
    assert qq.icir_summary([0.0, -0.0, 0]) == {"n": 3, "ic_mean": 0.0, "ic_std": 0.0, "icir": None, "pos_ratio": 0.0}
    assert qq.icir_summary([-0.2, 0.0, 0.2])["pos_ratio"] == 0.3333
    # Reject invalid containers, n < 2, and filter mixed poison values
    for bad in (None, [], [0.2], {0.1, 0.2}, "0.1", (x for x in (0.1, 0.2)), [True, False, 0.1]):
        assert qq.icir_summary(bad) is None
    mixed = qq.icir_summary([None, True, False, float("nan"), float("inf"), -float("inf"), 1.5, -1.5, "0.2", -1, 1])
    assert mixed == {"n": 2, "ic_mean": 0.0, "ic_std": 1.4142, "icir": 0.0, "pos_ratio": 0.5}


def test_alpha158_7col_bars_cache_uses_adj_close_and_col3_volume():
    """Regression test (v19.5.18): 7-col bars_cache [dt, close, adj_close, vol, o, h, l] must read col[3] volume (not col[2] adj_close)."""
    # Rising prices with falling volume -> corr MUST be strongly negative (NOT +1.0 from adj_close!)
    bars_7col = [
        [20260101 + i, 100.0 + i * 2.0, 100.0 + i * 2.0, 5_000_000 - i * 120_000, 99.0 + i * 2.0, 101.0 + i * 2.0, 98.0 + i * 2.0]
        for i in range(30)
    ]
    snap = qq.alpha158_snapshot(bars_7col)
    assert snap is not None
    assert snap["corr"] is not None and snap["corr"] < -0.95
    assert snap["tag"] != "量價齊揚趨勢"
    # Verify split-adjusted adj_close (col[2]) is preferred over unadjusted close (col[1])
    split_bars = [
        [20260101 + i, (400.0 if i < 15 else 100.0), 100.0 + i * 0.5, 1_000_000, 100.0, 101.0, 99.0]
        for i in range(30)
    ]
    s_snap = qq.alpha158_snapshot(split_bars)
    assert s_snap is not None and s_snap["roc20"] > 0.0 and s_snap["r2"] > 0.99


def _no_neg_zero(val: float) -> bool:
    return not (val == 0.0 and math.copysign(1.0, val) < 0.0)


def test_drawdown_recovery_stats_exact_and_boundaries():
    nav1 = [100.0, 90.0, 80.0, 100.0, 75.0, 50.0, 60.0, 80.0]
    r1 = qq.drawdown_recovery_stats(nav1)
    assert r1 == {"n": 8, "max_dd": -0.5, "cur_dd": -0.2, "tuw_max": 4, "tuw_cur": 4, "ulcer": 0.2652}
    assert qq.drawdown_recovery_stats(tuple(nav1)) == r1

    nav2 = [100.0, 90.0, 85.0, 95.0, 110.0, 99.0]
    assert qq.drawdown_recovery_stats(nav2) == {
        "n": 6, "max_dd": -0.15, "cur_dd": -0.1, "tuw_max": 3, "tuw_cur": 1, "ulcer": 0.0866
    }

    for up in ([10, 20, 30, 40], (50.0, 50.0, 50.0), [100.0, 100.0, 125.0]):
        ru = qq.drawdown_recovery_stats(up)
        assert ru == {"n": len(up), "max_dd": 0.0, "cur_dd": 0.0, "tuw_max": 0, "tuw_cur": 0, "ulcer": 0.0}
        assert all(_no_neg_zero(ru[k]) for k in ("max_dd", "cur_dd", "ulcer"))

    assert qq.drawdown_recovery_stats([100.0, 80.0, 100.0]) == {
        "n": 3, "max_dd": -0.2, "cur_dd": 0.0, "tuw_max": 1, "tuw_cur": 0, "ulcer": 0.1155
    }
    assert qq.drawdown_recovery_stats([100.0, 80.0, 60.0, 40.0]) == {
        "n": 4, "max_dd": -0.6, "cur_dd": -0.6, "tuw_max": 3, "tuw_cur": 3, "ulcer": 0.3742
    }
    assert qq.drawdown_recovery_stats([1_000_000.0, 899_946.0]) == {
        "n": 2, "max_dd": -0.1001, "cur_dd": -0.1001, "tuw_max": 1, "tuw_cur": 1, "ulcer": 0.0707
    }

    tiny = qq.drawdown_recovery_stats([100.0, 99.999])
    assert tiny == {"n": 2, "max_dd": 0.0, "cur_dd": 0.0, "tuw_max": 1, "tuw_cur": 1, "ulcer": 0.0}
    assert all(_no_neg_zero(tiny[k]) for k in ("max_dd", "cur_dd", "ulcer"))


def test_drawdown_recovery_stats_filtering_containers_and_properties():
    bad_containers = (
        None, 100, 100.0, True, "100,90", b"12",
        {100.0, 90.0}, {0: 100.0, 1: 90.0}, range(1, 5), (x for x in (100.0, 90.0)),
        [], (), [100.0], (42,), [True, True, 100.0], [False, 0, -1, 50.0],
    )
    for bad in bad_containers:
        assert qq.drawdown_recovery_stats(bad) is None

    huge_hi = 1 << 1024
    huge_dec = 10 ** 400
    poison = [
        None, True, False, 0, 0.0, -0.0, -25, -0.0001,
        float("nan"), float("inf"), float("-inf"),
        "100", "1.5", "", huge_hi, huge_hi - 1, huge_dec, -huge_hi,
        [100.0], {"nav": 100.0},
    ]
    only_one_valid = [100.0, *poison]
    snap_one = list(only_one_valid)
    assert qq.drawdown_recovery_stats(only_one_valid) is None
    assert only_one_valid == snap_one

    mixed = [100, *poison, 80.0]
    snap_mixed = list(mixed)
    res_mixed = qq.drawdown_recovery_stats(mixed)
    assert mixed == snap_mixed
    assert res_mixed == {"n": 2, "max_dd": -0.2, "cur_dd": -0.2, "tuw_max": 1, "tuw_cur": 1, "ulcer": 0.1414}

    assert qq.drawdown_recovery_stats([1e308, 5e-324]) == {
        "n": 2, "max_dd": -1.0, "cur_dd": -1.0, "tuw_max": 1, "tuw_cur": 1, "ulcer": 0.7071
    }
    assert qq.drawdown_recovery_stats([5e-324, 1e308]) == {
        "n": 2, "max_dd": 0.0, "cur_dd": 0.0, "tuw_max": 0, "tuw_cur": 0, "ulcer": 0.0
    }

    rng = random.Random(19523)
    for _ in range(80):
        k = rng.randint(2, 50)
        nav = [rng.uniform(0.5, 500.0) for _ in range(k)]
        out = qq.drawdown_recovery_stats(nav)
        assert out is not None and out["n"] == k
        assert all(isinstance(out[f], int) and not isinstance(out[f], bool) for f in ("n", "tuw_max", "tuw_cur"))
        assert all(isinstance(out[f], float) and _no_neg_zero(out[f]) for f in ("max_dd", "cur_dd", "ulcer"))
        assert -1.0 <= out["max_dd"] <= out["cur_dd"] <= 0.0
        assert 0 <= out["tuw_cur"] <= out["tuw_max"] <= k - 1
        assert 0.0 <= out["ulcer"] <= -out["max_dd"]
        last_val = nav[k - 1]
        assert (out["tuw_cur"] == 0) == (last_val >= max(nav))
        assert qq.drawdown_recovery_stats([x * 8.0 for x in nav]) == out
