"""v19.5.8 JPM institutional audit, Neon x Carbon converged math fixes & Serenity-first 12M potential ranking tests."""
import copy
import json
import random
import sys
from datetime import date, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import card_extras as ce
import revenue_consensus_quarterly as li
import v342_sec_seal as seal


def test_rank_gt20_serenity_first_p12_descending_and_bnk_sync():
    """Serenity-selected Top 20 membership is preserved verbatim; ranks follow displayed p12 desc, clean > held tie-break, Serenity score desc."""
    top20 = {
        "gt20": {
            "rows": [
                [1, "AMAT", "US", 0.53, "BOTTLENECK_THESIS", "NONE", None, "半導體設備"],
                [2, "IESC", "US", 0.55, "BOTTLENECK_THESIS", "NONE", None, "電力工程"],
                [3, "PLTR", "US", 0.96, "PLATFORM_THESIS", "NONE", None, "軟體"],
                [4, "6857.T", "JP", 0.82, "BOTTLENECK_THESIS", "NONE", None, "測試設備"],
                [5, "ASML", "NL", 0.55, "BOTTLENECK_THESIS", "NONE", None, "微影設備"],
                [6, "NOP12", "US", 0.40, "BOTTLENECK_THESIS", "NONE", None, "其他"],
            ]
        },
        "bnk": {
            "items": {
                "AMAT": ["T", 1, 86.2, 0.53, 0.48, "C"],
                "IESC": ["T", 2, 78.3, 0.55, 0.25, "電力"],
                "6857.T": ["T", 4, 77.3, 0.82, 0.55, "C"],
                "ASML.AS": ["T", 5, 74.2, 0.55, 0.52, "C"],  # .AS key syncs with bare ASML in gt20
                "RADAR1": ["R", 1, 80.0, 1.20, 0.40, "雷達"],
                "POOL1": ["P", 3, 70.0, 0.50, 0.45, "C"],
            }
        },
    }
    before = copy.deepcopy(top20)
    extras = {
        "AMAT": {"p12": 37.8},
        "IESC": {"p12": 82.4},
        "PLTR": {"p12": 52.4},
        "6857.T": {"p12": 52.4},  # tie with PLTR -> broken by held tie-break (PLTR clean beats 6857.T if held; else score)
        "ASML": {"p12": 60.0},
        "NOP12": {"p12": None},
        "OUTSIDER": {"p12": 299.0},
    }
    scores = {"AMAT": 86.2, "IESC": 78.3, "PLTR": 77.1, "6857.T": 77.3, "ASML": 74.2, "NOP12": 79.0}
    out = ce.rank_gt20_by_potential(top20, extras, scores, held={"6857.T"})
    assert top20 == before
    rows = out["gt20"]["rows"]
    assert [r[0] for r in rows] == [1, 2, 3, 4, 5, 6]
    assert [r[1] for r in rows] == ["IESC", "ASML", "PLTR", "6857.T", "AMAT", "NOP12"]
    assert "OUTSIDER" not in {r[1] for r in rows}
    assert out["bnk"]["items"]["IESC"][1] == 1
    assert out["bnk"]["items"]["ASML.AS"][1] == 2
    assert out["bnk"]["items"]["6857.T"][1] == 4
    assert out["bnk"]["items"]["AMAT"][1] == 5
    assert out["bnk"]["items"]["RADAR1"] == ["R", 1, 80.0, 1.20, 0.40, "雷達"]
    assert out["bnk"]["items"]["POOL1"] == ["P", 3, 70.0, 0.50, 0.45, "C"]

    same = ce.rank_gt20_by_potential(top20, {"OUTSIDER": {"p12": 99.0}}, scores)
    assert [r[1] for r in same["gt20"]["rows"]] == [r[1] for r in before["gt20"]["rows"]]


def test_rank_gt20_permutation_invariance_property():
    rng = random.Random(1958)
    for _ in range(150):
        syms = [f"S{i:02d}" for i in range(20)]
        extras = {s: {"p12": None if rng.random() < 0.2 else round(rng.uniform(-40, 180), 1)} for s in syms}
        scores = {s: round(rng.uniform(60, 92), 3) for s in syms}
        rows = [[i + 1, s, "US", round(rng.uniform(-0.2, 4.0), 4), "BOTTLENECK_THESIS", "NONE", None, "AI"] for i, s in enumerate(syms)]
        out = ce.rank_gt20_by_potential({"gt20": {"rows": rows}}, extras, scores)["gt20"]["rows"]
        assert {r[1] for r in out} == set(syms)
        assert [r[0] for r in out] == list(range(1, 21))
        p12s = [extras[r[1]]["p12"] for r in out]
        finite_part = [p for p in p12s if p is not None]
        assert p12s[:len(finite_part)] == sorted(finite_part, reverse=True)
        assert all(p is None for p in p12s[len(finite_part):])


def test_rank_gt20_edge_cases_none_score_stale_bnk_and_lowercase_keys():
    top20 = {
        "gt20": {"rows": [[5, "AAA", "US", 0.5, "BOTTLENECK_THESIS", "NONE", None, "AI"],
                          [2, "BBB", "US", 0.4, "BOTTLENECK_THESIS", "NONE", None, "AI"]]},
        "bnk": {"items": {"aaa": ["T", 9, 80.0, 0.5, 0.5, "C"], "BBB": ["T", 8, 70.0, 0.4, 0.5, "C"]}},
    }
    out = ce.rank_gt20_by_potential(top20, {"aaa": {"p12": 50.0}, "bbb": {"p12": 50.0}}, {"aaa": 0.0})
    assert [(r[0], r[1]) for r in out["gt20"]["rows"]] == [(1, "AAA"), (2, "BBB")]
    assert out["bnk"]["items"]["aaa"][1] == 1 and out["bnk"]["items"]["BBB"][1] == 2
    out2 = ce.rank_gt20_by_potential(
        {"gt20": {"rows": [[1, "NONE_SC", "US", 0.5, "T", "N", None, "AI"], [2, "NEG_SC", "US", 0.1, "T", "N", None, "AI"]]}},
        {"NONE_SC": {"p12": 20.0}, "NEG_SC": {"p12": 20.0}},
        {"NEG_SC": -1.0},
    )
    assert [r[1] for r in out2["gt20"]["rows"]] == ["NEG_SC", "NONE_SC"]


def test_sr_vg_no_negative_zero_or_minus_zero_dollars():
    vg_tgtx = seal._sr_vg({"fcf_ttm": -1e6, "sbc_ttm": 2e6, "gross_margin": 0.838}, mc=10e9)
    assert "FCF殖利率 0.0%" in vg_tgtx and "-0.0%" not in vg_tgtx and "+0.0%" not in vg_tgtx
    for ow in (-0.3, -0.5):
        vg_tiny = seal._sr_vg({"fcf_ttm": ow, "sbc_ttm": 0.0}, mc=1e9)
        assert "實質FCF $0" in vg_tiny and "-$0" not in vg_tiny and "-0.0%" not in vg_tiny
    assert "實質FCF -$1" in seal._sr_vg({"fcf_ttm": -0.51, "sbc_ttm": 0.0}, mc=1e9)
    vg_pos = seal._sr_vg({"fcf_ttm": 500e6, "sbc_ttm": 100e6, "gross_margin": 0.65}, mc=10e9)
    assert "實質FCF $400M｜FCF殖利率 +4.0%｜毛利 65.0%" == vg_pos


def test_serenity_blocks_populates_vg_from_sec_core_gm_when_bw_empty(tmp_path, monkeypatch):
    monkeypatch.setattr(seal, "SCRATCH", tmp_path)
    (tmp_path / "data/cache/sec_universe").mkdir(parents=True)
    (tmp_path / "data/cache/active_pool.json").write_text(json.dumps({
        "asof": "2026-12-25",
        "members": [{"symbol": "AAA", "archetype": "HARDWARE_SUPPLY_BOTTLENECK", "serenity_audit": {"thesis_type": "BOTTLENECK_THESIS"}}],
        "global_top20": [],
    }), encoding="utf-8")
    (tmp_path / "data/cache/sec_universe/latest.json").write_text(json.dumps({
        "payload": {"records": {"12345": {"t": "XYZ", "s": "3674", "gm": 0.725, "q": "2026-09-30"}}}
    }), encoding="utf-8")
    report = {
        "generated_at": "2026-12-25T10:00:00Z",
        "ranks": [{"ticker": "XYZ", "original_layer": "sic-3674", "filed": "2026-11-01", "period_end": "2026-09-30", "revenue_yoy": 0.4}],
        "universe": [],
    }
    blocks = seal.serenity_blocks(report, nonsec=({}, {}), mcaps={"XYZ": 5e9})
    assert blocks and "XYZ" in blocks and blocks["XYZ"].get("vg") == "毛利 72.5%"


def test_p12_engine_math_guards_dilution_sanity_method_b_range_overheated_hold_and_damping():
    # (2c) Dilution (basic_now > diluted_latest) must NEVER inflate sr > 1.0
    assert li._v({li._av: {"basic_now": 140e6, li._bx: 100e6}})[2] == 1.0
    assert li._v({li._av: {"basic_now": 95e6, li._bx: 100e6}})[2] == 0.95

    # (2a) _l2 rejects absurd +1q consensus (>= 2.5x avg quarter) and ignores <3-analyst trailing quarter
    anchor, as_of = date(2026, 9, 30), date(2026, 12, 25)
    base = [10., 10., 10., 10.]
    bad_q1 = {"consensus": {"symbol": "X", "currency": "USD", "captured_at": "2026-12-24T00:00:00Z",
                            "quarters": [{"end": "2026-12-31", "revenue": 24., "analysts": 5},
                                         {"end": "2027-03-31", "revenue": 500., "analysts": 5}]}}
    assert li._l2(bad_q1, base, anchor, "USD", as_of) == "CONSENSUS_OUT_OF_RANGE"
    sparse_q1 = {"consensus": {"symbol": "X", "currency": "USD", "captured_at": "2026-12-24T00:00:00Z",
                               "quarters": [{"end": "2026-12-31", "revenue": 12., "analysts": 10},
                                            {"end": "2027-03-31", "revenue": 500., "analysts": 1}]}}
    assert isinstance(li._l2(sparse_q1, base, anchor, "USD", as_of), dict)

    # (2a) Method B enforces PX_BASE_RANGE (-80% to +300%)
    rev_huge = {"_f": [200., 200., 200., 200.], "_base": [10., 10., 10., 10.]}
    assert li.price_estimate({}, rev_huge, {"v": None}) is None

    # (2b) Overheated MEM/INV held stock (trading 3.125x median P/S -> m50 = 0.32) gets penalized instead of escaping at m = 1.0,
    # AND ph[1] keeps true revenue growth (+85%) so order estimate o12 is not polluted by P/S compression!
    q_dates = ["2024-03-31", "2024-06-30", "2024-09-30", "2024-12-31",
               "2025-03-31", "2025-06-30", "2025-09-30", "2025-12-31",
               "2026-03-31", "2026-06-30", "2026-09-30"]
    quarters = [{"end": d, "revenue": 100. if i < 7 else 185.} for i, d in enumerate(q_dates)]
    closes = [[(date(2026, 12, 20) - timedelta(days=7 * (104 - i))).isoformat(), 100. if i < 100 else 580.] for i in range(105)]
    inp = {
        "symbol": "OVH", "layer": "memory", "rev_ccy": "USD", "quarters": quarters, "quarters_kind": "FILING",
        "price": {"close": 580., "currency": "USD", "closes": closes, "shares": 1e9, "fx": {}},
    }
    blk = li.build_all({"OVH": inp}, date(2026, 12, 25))["blocks"]["OVH"]
    assert blk["px"]["v"] is None  # preserves test_publication_and_seal contract
    assert blk["pg"][0] == "A" and blk["pg"][1] < 0  # overheated P/S penalized!
    assert blk["ph"][0] == "MEM" and blk["ph"][1] > 50  # true revenue growth preserved, never negative P/S!

    # (2d) Rational concave damping is strictly monotonic (no zero-width collapse at m25 >= 2.0)
    assert li._dm(0.5) == 0.5 and li._dm(1.0) == 1.0
    assert li._dm(2.0) < li._dm(3.5) < li._dm(4.5) < li._dm(5.5) < 1.75


def test_global_deep_fallback_price_and_us_default_mkt_no_name_error(tmp_path, monkeypatch):
    monkeypatch.setattr(seal, "SCRATCH", tmp_path)
    monkeypatch.setattr(seal, "_en", lambda symbols: {})
    monkeypatch.setattr(seal.pub, "build_company_deep", lambda *a: "sealed")
    monkeypatch.setattr(seal.cp, "load", lambda root: {})
    report = {"generated_at": "2026-12-25T10:00:00Z", "universe": []}
    sr = {"IESC": {"ar": "HARDWARE_SUPPLY_BOTTLENECK", "th": "BOTTLENECK_THESIS", "ec": "NONE"}}
    prices = {"symbols": {"IESC": {"price_state": "QUOTED", "price": 250.0, "currency": "USD", "asof": "2026-12-24"}}}
    res = seal.global_deep(report, {}, ["IESC"], {}, sr, {}, ["IESC"], prices=prices)
    assert res["IESC"]["px"] == [250.0, "USD", "2026-12-24"]
    assert res["IESC"]["mkt"] == "US"
    assert res["IESC"]["sr"] == sr["IESC"]


def test_compose_collects_held_out_for_non_card_global_symbols(tmp_path, monkeypatch):
    from collections import defaultdict
    from datetime import datetime, timezone
    monkeypatch.setattr(ce.li, "build_inputs", lambda *a, **k: defaultdict(dict))
    monkeypatch.setattr(ce.li, "build_all", lambda *a: {"blocks": {"000660.KS": {"ph": ["MEM", 93.9], "rev": {}, "ord": {}},
                                                                   "IESC": {"rev": {"lv": 3}, "ord": {}}}})
    monkeypatch.setattr(ce.li, "_base", lambda *a: (None,))
    monkeypatch.setattr(ce.li, "_load_facts_with", lambda *a: None)
    monkeypatch.setattr(ce, "estimates", lambda *a: {"p12": 50.0})
    monkeypatch.setattr(ce, "valuation", lambda *a: {})
    held = set()
    top20 = {"gt20": {"rows": [[1, "000660.KS"], [2, "IESC"]]}}
    ce.compose(top20, {}, {}, {"universe": []}, tmp_path, datetime(2026, 12, 25, 9, tzinfo=timezone.utc), None, {}, index={}, held_out=held)
    assert held == {"000660.KS"}
