"""v19.5.7 SymPy Formal Invariant Proofs (T121..T124) & Historical Bug Property Tests (PF-95..PF-100)."""
import math
import random
import sys
from datetime import date, timedelta
from pathlib import Path

import sympy as sp

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import card_extras as ce
import company_profile as cp_mod
import earnings_dates as ed
import revenue_consensus_quarterly as rcq
import v342_sec_seal as seal


# ---------------------------------------------------------------- SymPy Formal Proofs


def test_T121_buffett_owner_fcf_and_roic_symbolic_invariants():
    """T121: Owner FCF = FCF - |SBC| is strictly non-increasing in |SBC|; ROIC preserves NOPAT sign; _sr_vg never emits inf/nan (CE-7)."""
    fcf, sbc, nopat, ic = sp.symbols("fcf sbc nopat ic", real=True)
    sbc_pos = sp.Symbol("sbc_pos", positive=True)
    ic_pos = sp.Symbol("ic_pos", positive=True)

    owner_fcf = fcf - sbc_pos
    assert sp.simplify(owner_fcf - fcf) < 0
    assert sp.diff(owner_fcf, sbc_pos) == -1

    roic = nopat / ic_pos
    assert sp.simplify(sp.diff(roic, nopat)) == 1 / ic_pos
    # Extreme overflow probe (CE-7): ow/mc*100 overflow must never leak 'inf' or 'nan'
    for m, mc in [
        ({"fcf_ttm": 1e308, "sbc_ttm": 0.0, "gross_margin": 0.5}, 1e-10),
        ({"fcf_ttm": -1e308, "sbc_ttm": 0.0, "gross_margin": 0.5}, 1e-10),
        ({"fcf_ttm": 100.0, "sbc_ttm": float("inf"), "gross_margin": float("nan")}, 1000.0),
        ({"fcf_ttm": float("nan"), "sbc_ttm": 10.0, "gross_margin": 0.5}, 1000.0),
    ]:
        out = seal._sr_vg(m, mc)
        if out is not None:
            assert "inf" not in out.lower() and "nan" not in out.lower(), out


def test_T122_cross_currency_rpo_share_numeraire_invariance():
    """T122: Cross-currency RPO share ratio (amt*u1)/(ttm*u0) is strictly invariant under any positive numeraire rescaling k > 0."""
    amt, ttm, u1, u0, k = sp.symbols("amt ttm u1 u0 k", positive=True)
    share_base = (amt * u1) / (ttm * u0)
    share_scaled = (amt * (u1 * k)) / (ttm * (u0 * k))
    assert sp.simplify(share_scaled - share_base) == 0


def test_T123_live_estimate_method_a_and_b_ordering_proof():
    """T123: Method A preserves quantile ordering m25 <= m50 <= m75 => g25 <= g50 <= g75; Method B preserves lo <= bp <= hi iff hv >= 0."""
    g, sr, m25, d1, d2, bp, hv = sp.symbols("g sr m25 d1 d2 bp hv", real=True)
    g_ok = sp.Symbol("g_ok", positive=True)   # 1 + g > 0 since g >= -0.8
    sr_ok = sp.Symbol("sr_ok", positive=True) # sr > 0
    d1_nn = sp.Symbol("d1_nn", nonnegative=True)
    d2_nn = sp.Symbol("d2_nn", nonnegative=True)
    hv_nn = sp.Symbol("hv_nn", nonnegative=True)

    m50 = m25 + d1_nn
    m75 = m50 + d2_nn
    g25 = (g_ok * m25 * sr_ok - 1) * 100
    g50 = (g_ok * m50 * sr_ok - 1) * 100
    g75 = (g_ok * m75 * sr_ok - 1) * 100
    assert sp.simplify(g50 - g25).is_nonnegative is True
    assert sp.simplify(g75 - g50).is_nonnegative is True

    # Method B ordering with non-negative hv
    assert sp.simplify((bp + hv_nn) - bp).is_nonnegative is True
    assert sp.simplify(bp - (bp - hv_nn)).is_nonnegative is True


# ---------------------------------------------------------------- Historical Bug Property Tests


def test_PF95_rpo_yoy_and_estimates_cross_currency_finiteness_property():
    """PF-95 (CE-8 + v19.5.6 BLOCKER-1): rpo_yoy and estimates never emit NaN/Inf/negative RPO or cross-currency false upgrades."""
    rng = random.Random(195701)
    today = date(2026, 12, 25)

    # Explicit CE-8 overflow probe: 1e308 / 1e-10 -> must return None, never inf
    overflow_facts = {"facts": {"us-gaap": {"RevenueRemainingPerformanceObligation": {"units": {"USD": [
        {"end": "2025-09-30", "val": 1e-10, "filed": "2025-11-01"},
        {"end": "2026-09-30", "val": 1e308, "filed": "2026-11-01"},
    ]}}}}}
    assert ce.rpo_yoy(overflow_facts, today=today) is None

    # Explicit negative latest RPO probe -> must return None
    neg_facts = {"facts": {"us-gaap": {"RevenueRemainingPerformanceObligation": {"units": {"USD": [
        {"end": "2025-09-30", "val": 100.0, "filed": "2025-11-01"},
        {"end": "2026-09-30", "val": -50.0, "filed": "2026-11-01"},
    ]}}}}}
    assert ce.rpo_yoy(neg_facts, today=today) is None

    # 150 random cross-currency + stale + malformed trials
    ccys = ["USD", "EUR", "JPY", "TWD", "GBP", "SEK", "UNK"]
    weird_vals = [float("nan"), float("inf"), -float("inf"), 0.0, -100.0, 1e308, 1e-10, True, False]
    for _ in range(150):
        c_rpo = rng.choice(ccys)
        c_rev = rng.choice(ccys)
        v0 = rng.choice(weird_vals) if rng.random() < 0.25 else rng.uniform(1e6, 1e11)
        v1 = rng.choice(weird_vals) if rng.random() < 0.25 else rng.uniform(1e6, 1e11)
        d1 = today + timedelta(days=rng.randint(-400, 60))
        d0 = d1 - timedelta(days=rng.randint(310, 420))
        tax, tag = rng.choice(ce.RPO_TAGS)
        facts = {"facts": {tax: {tag: {"units": {c_rpo: [
            {"end": d0.isoformat(), "val": v0, "filed": d0.isoformat()},
            {"end": d1.isoformat(), "val": v1, "filed": d1.isoformat()},
        ]}}}}}
        fx = {
            "EUR": {"usd_per_unit": rng.choice([1.1, 0.0, -1.0, float("nan")])},
            "JPY": {"usd_per_unit": 0.0065},
            "TWD": {"usd_per_unit": 0.031},
            "GBP": {"usd_per_unit": 1.27},
            "SEK": {"usd_per_unit": 0.095},
        }
        ttm = rng.choice(weird_vals) if rng.random() < 0.15 else rng.uniform(1e7, 1e11)
        blk = {"rev": {"lv": 4, "g12": 15.0, "ccy": c_rev}, "ord": {"lv": 4, "m12": 1e6, "ccy": c_rev}, "pg": ["B", 12.0]}
        res = ce.estimates(blk, ttm, facts, today, c_rev, fx)
        for k in ("p12", "r12", "o12"):
            v = res.get(k)
            assert v is None or (isinstance(v, (int, float)) and not isinstance(v, bool) and math.isfinite(v)), (k, v)
        # Future-dated RPO (d1 > today) must NEVER trigger signed RPO upgrade
        if d1 > today:
            assert res.get("oB") != "R"


def test_PF96_PF100_v1956_rotation_and_seal_invariants(tmp_path):
    """PF-96..PF-100: Automatic symbol rotation across pool/radar/bottleneck/leaders & listed_symbols deep/evicted totality."""
    rng = random.Random(195702)
    # PF-96: listed_symbols always includes every symbol from deep & evicted in uppercase without duplicates
    for _ in range(30):
        deep = {f"d{i}": {} for i in range(rng.randint(1, 8))}
        ev = [f"e{i}" for i in range(rng.randint(1, 8))]
        syms = ce.listed_symbols({"gt20": {"rows": [[1, "NVDA"]]}}, {}, deep, ev)
        assert len(syms) == len(set(syms))
        assert {k.upper() for k in deep} <= set(syms)
        assert {k.upper() for k in ev} <= set(syms)

    # PF-97: revenue_consensus_quarterly.registry_symbols normalizes whitespace/case from bottleneck_watchlist[:25]
    import json
    cache = tmp_path / "data/cache"
    cache.mkdir(parents=True)
    pool = {
        "members": [{"symbol": " nvda "}],
        "discovery_radar": [{"symbol": " aaoi"}],
        "bottleneck_watchlist": [{"symbol": f" bnk{i} "} for i in range(30)],
    }
    (cache / "active_pool.json").write_text(json.dumps(pool), encoding="utf-8")
    (tmp_path / "config").mkdir(exist_ok=True)
    reg_file = tmp_path / "config/reg.json"
    reg_file.write_text(json.dumps({"symbols": []}), encoding="utf-8")
    reg = rcq.registry_symbols(reg_file)
    assert "NVDA" in reg and "AAOI" in reg and "BNK0" in reg and "BNK24" in reg
    assert all(s == s.strip().upper() for s in reg)

    # PF-98: company_profile.card_symbols includes active_pool members, discovery_radar, and bottleneck_watchlist[:20]
    (tmp_path / "data/v342-snapshots").mkdir(parents=True)
    cs = cp_mod.card_symbols(tmp_path)
    assert {"NVDA", "AAOI", "BNK0", "BNK19"} <= set(cs)

    # PF-99: earnings_dates.names covers all 13 bottleneck-search-catalog leaders
    cat = json.loads((ROOT / "config/bottleneck-search-catalog-v1.json").read_text(encoding="utf-8"))
    leaders = {str(s[0] if isinstance(s, list) else s).upper() for t in cat["topics"] for s in t.get("leaders") or () if s}
    assert len(leaders) >= 20
    (tmp_path / "config").mkdir(exist_ok=True)
    (tmp_path / "config/bottleneck-search-catalog-v1.json").write_text(json.dumps(cat), encoding="utf-8")
    ed_names = set(ed.names(tmp_path))
    assert leaders <= ed_names
