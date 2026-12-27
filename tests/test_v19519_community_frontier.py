"""v19.5.19 Community Frontier Absorption: SymPy proofs, property tests & self-audit guards."""
from __future__ import annotations

import math
import random
import sys
from datetime import datetime, timezone
from pathlib import Path

import sympy as sp

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT / "scripts") not in sys.path:
    sys.path.insert(0, str(ROOT / "scripts"))

import qlib_quant as qq  # noqa: E402
import track_record as tr  # noqa: E402
import v342_sec_seal as seal  # noqa: E402


def test_sympy_proof_p5_p6_reverse_dcf_monotonicity_and_gordon_fixed_point():
    """SymPy P5 & P6: prove dM/dg > 0 on (-1, inf) and M(g_term) == (1 + g_term) / (r - g_term)."""
    g = sp.Symbol("g", real=True)
    r = sp.Symbol("r", positive=True)
    gt = sp.Symbol("gt", positive=True)
    # Build 5-year 2-stage DCF multiple M(g)
    ratio = (1 + g) / (1 + r)
    M = sum(ratio**t for t in range(1, 6)) + (ratio**5) * (1 + gt) / (r - gt)

    # P6: Gordon Growth fixed point: when g == gt, M(gt) collapses identically to (1 + gt) / (r - gt)
    gordon_diff = sp.simplify(M.subs(g, gt) - (1 + gt) / (r - gt))
    assert gordon_diff == 0

    # P5: Strict monotonicity dM/dg > 0 for g > -1, r > gt > 0
    # Express dM/dg at (1+g) = u > 0 and (r - gt) = s > 0 -> every polynomial coefficient must be > 0
    u, s = sp.symbols("u s", positive=True)
    dM_dg = sp.diff(M, g).subs({g: u - 1, r: gt + s})
    num, den = sp.fraction(sp.together(dM_dg))
    expanded_num = sp.expand(num)
    # Every term in expanded numerator has strictly positive numeric coefficient for positive (u, s, gt)
    for term in sp.Add.make_args(expanded_num):
        coeff, _ = term.as_coeff_Mul()
        assert coeff > 0, f"Non-positive derivative term found: {term}"
    assert sp.simplify(den.subs({u: 1.1, s: 0.07, gt: 0.03})) > 0

    # Verify numerical solver matches exact Gordon fixed point across multiple (r, gt) pairs
    for rv, gtv in ((0.10, 0.03), (0.09, 0.025), (0.12, 0.04)):
        m_gordon = (1.0 + gtv) / (rv - gtv)
        solved = qq.reverse_dcf_implied_growth(m_gordon, wacc=rv, g_term=gtv, years=5)
        assert solved is not None and abs(solved - gtv) <= 1e-4


def test_property_reverse_dcf_roundtrip_monotonicity_and_bounds():
    rng = random.Random(1951901)
    r, gt, yrs = 0.10, 0.03, 5

    def mult(g: float) -> float:
        rt = (1.0 + g) / (1.0 + r)
        pv = sum(rt**t for t in range(1, yrs + 1))
        return pv + (rt**yrs) * (1.0 + gt) / (r - gt)

    ms = sorted(rng.uniform(3.0, 120.0) for _ in range(120))
    gs = [qq.reverse_dcf_implied_growth(m, wacc=r, g_term=gt, years=yrs) for m in ms]
    for m, g in zip(ms, gs):
        assert g is not None and -0.50 <= g <= 1.50
        assert abs(mult(g) - m) <= max(0.05, 0.002 * m)
    for i in range(1, len(gs)):
        assert gs[i] >= gs[i - 1] - 1e-4

    # Invalid / out-of-range rejections
    for bad in (None, True, False, 0, -5, 0.4, 501, float("nan"), float("inf"), "20"):
        assert qq.reverse_dcf_implied_growth(bad) is None
    assert qq.reverse_dcf_implied_growth(20.0, wacc=0.03, g_term=0.03) is None
    assert qq.reverse_dcf_implied_growth(20.0, wacc=0.05, g_term=0.06) is None
    assert qq.reverse_dcf_implied_growth(20.0, years=0) is None
    assert qq.reverse_dcf_implied_growth(20.0, years=True) is None  # type: ignore[arg-type]


def test_property_forensic_quality_score_and_committee_synthesis():
    rng = random.Random(1951902)
    for _ in range(150):
        m = {
            "roic": rng.uniform(-0.3, 0.8),
            "iroic": rng.uniform(-0.3, 0.8),
            "owner_fcf_margin": rng.uniform(-0.2, 0.5),
            "fcf_ni": rng.uniform(0.0, 1.5),
            "gross_margin": rng.uniform(0.05, 0.85),
            "yoy": rng.uniform(-0.3, 1.2),
            "net_cash_usd": rng.uniform(-5e9, 1e10),
            "interest_coverage": rng.uniform(0.5, 50.0),
            "shares_yoy": rng.uniform(-0.08, 0.25),
        }
        res = qq.forensic_quality_score(m)
        assert res is not None
        assert 0 <= res["f"] <= res["n"] <= 9 and res["n"] == 9
        assert res["grade"] in {"強健", "穩健", "警戒", "脆弱"}

    # Sparse input (< 4 checks) returns None
    assert qq.forensic_quality_score({"roic": 0.3, "yoy": 0.4}) is None
    assert qq.forensic_quality_score(None) is None

    # Serenity Veto ALWAYS overrides every other lens and risk tier
    for s_ok in (True, False, None):
        for b_ok in (True, False, None):
            for q_ok in (True, False, None):
                for f_ok in (True, False, None):
                    v_res = qq.committee_synthesis(s_ok, b_ok, q_ok, f_ok, hv60=0.20, veto=True)
                    assert v_res == {"v": 0, "t": 4, "cv": "Serenity 否決", "rt": "觀察避開"}

    # 4/4 resonance & Serenity-first non-resonance guard
    assert qq.committee_synthesis(True, True, True, True, hv60=0.22) == {
        "v": 4, "t": 4, "cv": "四維共振 4/4", "rt": "低波核心",
    }
    no_sr = qq.committee_synthesis(False, True, True, True, hv60=0.55)
    assert no_sr is not None and no_sr["cv"] == "成長未達 3/4" and no_sr["rt"] == "高波控倉"
    assert qq.committee_synthesis(True, True, False, False, hv60=0.80)["rt"] == "極高波警戒"


def test_sealed_self_audit_catches_buffett_zero_and_degenerate_corr(tmp_path, monkeypatch):
    """Closed-loop self-audit must automatically catch v19.5.16 bf=0 and v19.5.17 corr=1.0 regressions."""
    logs: list[tuple[str, str, str]] = []
    monkeypatch.setattr(seal.cadence, "append_run_log", lambda root, step, st, msg: logs.append((step, st, msg)))
    monkeypatch.setattr(seal, "_pool", lambda: {"members": [{"symbol": f"S{i}"} for i in range(10)]})
    report = {"universe": [{"ticker": "NVDA"}]}
    now = datetime(2026, 12, 27, 18, 0, tzinfo=timezone.utc)

    # Case 1: bf_cov == 0 AND 5 cards with corr >= 0.995 -> BOTH warnings flagged!
    bad_deep = {f"S{i}": {"ql": {"corr": 1.0, "r2": 0.5}} for i in range(6)}
    res_bad = seal.audit_sealed_cards(tmp_path, report, {}, {}, {}, now, deep=bad_deep)
    issues = {x["issue"] for x in res_bad["flagged"]}
    assert "BUFFETT_COVERAGE_ZERO" in issues
    assert "ALPHA158_CORR_DEGENERATE" in issues
    assert res_bad["ql_audit"] == {"bf_cov": 0, "ql_cov": 6, "corr_deg": 6}
    assert len(logs) == 2

    # Case 2: healthy bf & diverse corr -> 0 flags!
    logs.clear()
    good_deep = {f"S{i}": {"bf": {"roic": 0.3}, "ql": {"corr": 0.1 * i - 0.2, "r2": 0.5}} for i in range(6)}
    res_good = seal.audit_sealed_cards(tmp_path, report, {}, {}, {}, now, deep=good_deep)
    assert res_good["flagged_count"] == 0
    assert res_good["ql_audit"] == {"bf_cov": 6, "ql_cov": 6, "corr_deg": 0}
    assert logs == []


def test_track_record_summarize_populates_qlib_icir_and_pos_ratio():
    class FakeBook:
        def __init__(self):
            self.px = {
                "AAA": {"2026-01-01": 100, "2026-02-01": 120, "2026-03-01": 140, "2026-04-01": 170},
                "BBB": {"2026-01-01": 100, "2026-02-01": 110, "2026-03-01": 115, "2026-04-01": 120},
                "CCC": {"2026-01-01": 100, "2026-02-01": 95, "2026-03-01": 90, "2026-04-01": 85},
                "ACWI": {"2026-01-01": 100, "2026-02-01": 102, "2026-03-01": 104, "2026-04-01": 106},
                "SPY": {"2026-01-01": 100, "2026-02-01": 103, "2026-03-01": 105, "2026-04-01": 108},
            }

        def close(self, sym, day):
            d = day.isoformat()
            return (d, float(self.px[sym][d]), "USD") if sym in self.px and d in self.px[sym] else None

        def usd(self, ccy, day):
            return 1.0

        def split_factor(self, *a, **k):
            return 1.0

    recs = [
        {"d": d, "at": f"{d}T00:00:00Z", "rows": [{"s": "AAA", "p12": 45.0}, {"s": "BBB", "p12": 20.0}, {"s": "CCC", "p12": -5.0}]}
        for d in ("2026-01-01", "2026-02-01", "2026-03-01")
    ]
    summary = tr.summarize(recs, FakeBook(), datetime(2026, 4, 15).date())
    ql = summary.get("qlib")
    assert ql is not None and ql["n"] == 3
    assert ql["ic"] is not None and ql["ic"] > 0.8
    assert ql["icp"] == 1.0
    assert "icir" in ql
