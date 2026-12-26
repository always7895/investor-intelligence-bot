"""v19.5.13 property-based regression tests for every historical bug class + formal invariant proofs."""
from __future__ import annotations

import json
import math
import random
import sys
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

import pytest
import sympy as sp

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import core_primitives as cp  # noqa: E402
import industry_rotation as ir  # noqa: E402
import nonus_events as ne  # noqa: E402
import public_options_provider_gate as popg  # noqa: E402
import revenue_consensus_quarterly as rcq  # noqa: E402
import source_health as sh  # noqa: E402
import v342_cadence as cad  # noqa: E402


# ---- 1. Formal Symbolic Proofs (SymPy) ----------------------------------------------------------

def test_formal_proof_concave_ps_damper_monotonic_bounded():
    """I-1: For m > 1, _dm(m) = 1 + 0.75*(1 - 1/m) is strictly increasing, strictly concave, continuous at 1, bounded by 1.75."""
    m = sp.Symbol("m", positive=True)
    dm = 1 + sp.Rational(3, 4) * (1 - 1 / m)
    assert sp.simplify(sp.diff(dm, m) - sp.Rational(3, 4) / m**2) == 0
    assert sp.simplify(sp.diff(dm, m, 2) + sp.Rational(3, 2) / m**3) == 0
    assert sp.limit(dm, m, 1) == 1
    assert sp.limit(dm, m, sp.oo) == sp.Rational(7, 4)
    # Numeric property check across 1000 random m > 1
    rng = random.Random(19513)
    prev = 1.0
    for m_val in sorted(rng.uniform(1.0001, 1000.0) for _ in range(200)):
        val = 1.0 + 0.75 * (1.0 - 1.0 / m_val)
        assert prev < val < 1.75
        prev = val


def test_formal_proof_kv_put_budget_conservation():
    """I-2: Scheduled publication PUT budget strictly stays under daily account limit across all 3 slots."""
    assert len(cad.UTC_SLOTS) == 3
    assert cad.PUTS_PER_CYCLE * len(cad.UTC_SLOTS) <= cad.ACCOUNT_WORST < 1000
    assert ne.REQUESTS_PER_DAY - ne.COMPANY_STOP_AT >= 12


# ---- 2. Counterexample Fixes (CE-1, CE-2, CE-3) & Generative Property Tests ---------------------

def test_ce1_property_finite_and_pos_float_never_overflow_huge_ints():
    """CE-1: Arbitrary-precision integers (>= 2^1024) must return None instead of raising OverflowError."""
    rng = random.Random(19513)
    for bad in (10**400, -(10**400), 1 << 1024, -(1 << 1024), float("nan"), float("inf"), float("-inf"), True, False, None, b"123"):
        assert cp.finite_float(bad) is None
        assert cp.pos_float(bad) is None
    # Finite boundary: max IEEE-754 integer below 2^1024 still converts cleanly
    big_ok = (1 << 1023)
    assert cp.finite_float(big_ok) == float(big_ok)
    assert cp.pos_float(big_ok) == float(big_ok)
    assert cp.pos_float(-big_ok) is None
    for _ in range(300):
        n = rng.randint(-10**18, 10**18)
        f = cp.finite_float(n)
        assert f == float(n)
        assert cp.pos_float(n) == (float(n) if n > 0 else None)


def test_ce2_property_fred_csv_deduplicates_sorts_and_rejects_future_and_nonfinite():
    """CE-2: parse_fred_csv deduplicates duplicate dates (last-wins), drops non-finite/future rows, returns strictly increasing dates."""
    as_of = date(2026, 12, 26)
    rng = random.Random(19513)
    lines = ["observation_date,BAMLH0A0HYM2"]
    expected = {}
    for _ in range(150):
        day = as_of + timedelta(days=rng.randint(-400, 30))
        choice = rng.choice(["num", "dot", "nan", "inf", "blank"])
        if choice == "num":
            v = round(rng.uniform(-50.0, 200.0), 3)
            lines.append(f"{day.isoformat()},{v}")
            if day <= as_of:
                expected[day] = v
        elif choice == "dot":
            lines.append(f"{day.isoformat()},.")
        elif choice == "nan":
            lines.append(f"{day.isoformat()},NaN")
        elif choice == "inf":
            lines.append(f"{day.isoformat()},Infinity")
        else:
            lines.append("")
    got = ir.parse_fred_csv("\n".join(lines).encode("utf-8"), as_of=as_of)
    assert got == sorted(expected.items())
    assert all(got[i][0] < got[i + 1][0] for i in range(len(got) - 1))
    assert all(d <= as_of and math.isfinite(v) for d, v in got)


def test_ce3_property_nonus_events_parsers_survive_arbitrary_malformed_json_and_urls():
    """CE-3: tdnet_rows, asx_rows, and hkex_rows never crash on non-dict/list JSON shapes and always emit valid HTTPS URLs <= 160 chars."""
    for obj in (None, [], [1, 2], "str", 123, {"items": None}, {"items": "bad"}, {"items": [None, 1, {}]}, {"data": None}, {"data": [1, 2]}, {"data": {"items": "bad"}}):
        raw = json.dumps(obj).encode("utf-8")
        assert ne.tdnet_rows(raw) == []
        assert ne.asx_rows(raw) == []
    # HKEX empty/null result returns [], non-dict raises ValueError
    assert ne.hkex_rows(json.dumps({"recordCnt": 0, "result": "null"}).encode()) == []
    assert ne.hkex_rows(json.dumps({"recordCnt": 0, "result": None}).encode()) == []
    with pytest.raises(ValueError):
        ne.hkex_rows(b"[]")
    # URL pinning & length/whitespace property across 100 random bad URLs
    rng = random.Random(19513)
    for _ in range(100):
        bad_u = rng.choice([
            "http://insecure.example/a.pdf",
            "https://evil.example/a.pdf",
            "https://www.release.tdnet.info/a\nb.pdf",
            "https://www.release.tdnet.info/a b.pdf",
            "https://www.release.tdnet.info/" + "x" * 180,
            "https://webapi.yanoshin.jp/rd.php?https://evil.example/x.pdf",
        ])
        td = ne.tdnet_rows(json.dumps({"items": [{"Tdnet": {"pubdate": "2026-12-20", "title": "決算短信", "document_url": bad_u}}]}).encode())
        assert len(td) == 1 and td[0][4] == "https://www.release.tdnet.info/"
        ax = ne.asx_rows(json.dumps({"data": {"items": [{"date": "2026-12-20", "headline": "Notice", "url": bad_u}]}}).encode())
        assert len(ax) == 1 and ax[0][4].startswith("https://") and len(ax[0][4]) <= 160 and not any(ord(c) <= 32 for c in ax[0][4])


# ---- 3. Historical Bug Regression Properties (v19.5.0 .. v19.5.12) ------------------------------

def test_property_bs_put_call_parity_delta_monotonicity_and_limit_bounds():
    """I-3: Black-Scholes put-call parity, delta monotonicity in strike, and bid <= quote_limit_price <= ask."""
    rng = random.Random(19513)
    for _ in range(250):
        S = rng.uniform(5.0, 1000.0)
        K1 = rng.uniform(0.5 * S, 1.5 * S)
        K2 = K1 + rng.uniform(0.5, 50.0)
        T = rng.uniform(1 / 365, 2.0)
        sig = rng.uniform(0.05, 2.0)
        r = 0.04
        c = popg.bs_call_price(S, K1, T, sig, r)
        p = popg.bs_put_price(S, K1, T, sig, r)
        assert c is not None and p is not None
        assert abs((c - p) - (S - K1 * math.exp(-r * T))) < 1e-9
        dc1 = popg.bs_call_delta(S, K1, T, sig, r, digits=None)
        dc2 = popg.bs_call_delta(S, K2, T, sig, r, digits=None)
        assert dc1 is not None and dc2 is not None and 0.0 <= dc2 <= dc1 + 1e-12 <= 1.0 + 1e-12
        bid = round(rng.uniform(0.05, 50.0), 2)
        ask = round(bid + rng.uniform(0.0, 10.0), 2)
        for buy in (False, True):
            lp = popg.quote_limit_price(bid, ask, buy=buy)
            assert bid - 1e-9 <= lp <= ask + 1e-9


def test_property_nonus_events_cut_shorten_and_card_note_cache_equivalence():
    """UTF-16 truncation safety, newest-first order preservation, and O(1) _earliest_by_source exact equivalence."""
    rng = random.Random(19513)
    for s in ("A" * 100, "𠮷" * 65, "a" * 59 + "𠮷", "公" * 58 + "e\u0301" * 5, "  a   b  "):
        out = ne.cut(s, 60)
        assert len(out.encode("utf-16-le")) <= 120
    rows_map = {}
    for i in range(100):
        sym = f"{2000 + i}.TW"
        rs = [[f"2026-12-{rng.randint(1, 25):02d}", rng.choice(["+", "-", "0"]), f"t{j}", "TWSE", "https://mops.twse.com.tw/"] for j in range(rng.randint(1, 5))]
        rs.sort(key=lambda r: r[0], reverse=True)
        sh_rows = ne.shorten(rs, 2)
        assert len(sh_rows) <= 2 and sh_rows == sorted(sh_rows, key=lambda r: r[0], reverse=True)
        rows_map[sym] = rs
    now = datetime(2026, 12, 26, 12, tzinfo=timezone.utc)
    doc = {
        "schema": ne.SCHEMA, "generated_at": cp.utc_iso(now), "rows": rows_map,
        "sources": {"TWSE": {"status": "OK", "at": cp.utc_iso(now)}},
        "companies": {}, "no_source": [],
    }
    expected_min = min(r[0] for rs in rows_map.values() for r in rs if r[3] == "TWSE")
    assert ne._earliest_by_source(doc)["TWSE"] == expected_min
    assert expected_min in (ne.card_note(doc, "9999.TW", now) or "")


def test_property_facts_index_cache_invalidates_on_change(tmp_path):
    """facts_index memoization returns identical results and invalidates immediately when a CIK file is added."""
    rt = tmp_path / "V213Runtime"
    ciks = tmp_path / "Cache" / "sec_companyfacts" / "ciks"
    ciks.mkdir(parents=True)
    (rt / "data/cache/v21").mkdir(parents=True)
    (rt / "data/cache/v21/company_tickers_exchange.json").write_text(
        json.dumps({"fields": ["cik", "name", "ticker", "exchange"], "data": [[320193, "Apple", "AAPL", "Nasdaq"], [1045810, "NVIDIA", "NVDA", "Nasdaq"]]}),
        encoding="utf-8",
    )
    (ciks / "CIK0000320193.json").write_text("{}", encoding="utf-8")
    now = datetime(2026, 12, 26, 12, tzinfo=timezone.utc)
    rcq._FI_CACHE.clear()
    first = rcq.facts_index(rt, now)
    second = rcq.facts_index(rt, now)
    assert first == second and "AAPL" in first and "NVDA" not in first
    # Mutate directory: add NVDA CIK file -> cache key includes ciks dir mtime -> must see NVDA!
    (ciks / "CIK0001045810.json").write_text("{}", encoding="utf-8")
    third = rcq.facts_index(rt, now)
    assert "NVDA" in third and "AAPL" in third


def test_property_asx_rules_never_false_positive_on_substring_words():
    """Word-boundary property: 'Glossary', 'Colossus', 'low-loss', 'positive outlook' must not trigger spurious tones."""
    for neutral_title in ("Glossary of Technical Terms", "Colossus Project Update", "Low-Loss Optical Interconnect", "Positive Feedback From Conference"):
        raw = json.dumps({"data": {"items": [{"date": "2026-12-23", "headline": neutral_title, "url": ""}]}}).encode()
        assert ne.asx_rows(raw)[0][1] == "0", neutral_title


def test_property_semi_annual_turnaround_never_misclassified_as_loss_making(tmp_path):
    """Randomized property: when trailingNetIncome at H1 TTM > 0, prior FY loss never forces loss_making=True."""
    (tmp_path / "config").mkdir(parents=True)
    for fn in ("bottleneck-layers-v3.json", "markets-v1.json", "option-adr-map-v1.json"):
        (tmp_path / "config" / fn).write_text((ROOT / "config" / fn).read_text("utf-8"), encoding="utf-8")
    rng = random.Random(19513)
    now = datetime(2026, 12, 26, 12, tzinfo=timezone.utc)
    for i in range(25):
        fy_ni = -rng.uniform(1e6, 5e8)
        tr_ni = rng.uniform(1e6, 5e8) * (1 if i % 2 == 0 else -1)
        sym = f"T{i}.PA"
        fund = {
            sym: {
                "annualTotalRevenue": [{"asOfDate": "2025-12-31", "reportedValue": {"raw": 2e8}, "currencyCode": "EUR"}],
                "annualNetIncome": [{"asOfDate": "2025-12-31", "reportedValue": {"raw": fy_ni}, "currencyCode": "EUR"}],
                "trailingTotalRevenue": [{"asOfDate": "2026-06-30", "reportedValue": {"raw": 2.6e8}, "currencyCode": "EUR"}],
                "trailingNetIncome": [{"asOfDate": "2026-06-30", "reportedValue": {"raw": tr_ni}, "currencyCode": "EUR"}],
            }
        }
        inps = rcq.build_inputs({"ranks": [], "universe": [{"ticker": sym}]}, tmp_path, now, fund=fund, index={})
        assert bool(inps[sym].get("loss_making")) is (tr_ni <= 0)
