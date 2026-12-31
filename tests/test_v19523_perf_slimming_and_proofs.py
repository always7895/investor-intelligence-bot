"""v19.5.23 Formal SymPy Proofs, Historical/Adversarial Bug Properties & Slimming Invariants."""
from __future__ import annotations

import copy
import gzip
import json
import math
import random
import re
import sqlite3
import sys
import unicodedata
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

import pytest
import sympy as sp

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import card_extras as ce
import company_profile as cprof
import core_primitives as cp
import dynamic_pool as dp
import earnings_dates as ed
import nonus_events as ne
import publish_sealed_snapshot as pub
import retention


def test_t8_sympy_operating_roic_homogeneity_bounds_and_distress_exclusion():
    D, E, C, R, EBIT, lam, tax = sp.symbols("D E C R EBIT lam tax", positive=True)
    raw_ic = D + E - C
    ic_op = sp.Min(D + E, sp.Max(raw_ic + sp.Min(C, sp.Rational(5, 100) * R), sp.Rational(8, 100) * R))
    roic_raw = tax * EBIT / ic_op

    # 1. Exact zero-degree currency scale homogeneity: every linear constituent b_k of Min/Max
    # satisfies b_k(lam * x) == lam * b_k(x), and positive homogeneous Min/Max gives
    # roic(lam * x) == (lam * tax * EBIT) / (lam * ic_op(x)) == roic(x) for all lam > 0.
    subs_lam = {D: lam * D, E: lam * E, C: lam * C, R: lam * R, EBIT: lam * EBIT}
    branches = (
        D + E,
        sp.Rational(8, 100) * R,
        raw_ic + C,
        raw_ic + sp.Rational(5, 100) * R,
    )
    for b_expr in branches:
        assert sp.simplify(b_expr.subs(subs_lam) - lam * b_expr) == 0
        r_branch = tax * EBIT / b_expr
        assert sp.simplify(r_branch.subs(subs_lam) - r_branch) == 0

    # 2. Strict denominator positivity when D + E >= 0.05 * R: ic_op >= min(D + E, 0.08 * R) >= 0.05 * R > 0
    K = sp.Symbol("K", nonnegative=True)
    ic_op_sub = ic_op.subs(E, sp.Rational(5, 100) * R - D + K)
    for k_val, c_val, r_val in ((0, 60, 100), (50, 200, 100), (5, 10, 100)):
        v = float(ic_op_sub.subs({D: 0, K: k_val, C: c_val, R: r_val}))
        assert v >= 0.05 * r_val - 1e-12

    # 3. Adversarial Counterexample [B-06]: Negative-equity leveraged buyback stock MUST return None
    assert cp.operating_roic_fallback(-100.0, 6000.0, -4900.0, 1200.0, 1500.0, 10000.0) is None
    bf_distress = dp._buffett_fields(
        {
            "ebit_ttm": 1500.0,
            "invested_capital": -100.0,
            "equity": -4900.0,
            "total_debt": 6000.0,
            "cash": 1200.0,
            "revenue_ttm": 10000.0,
        },
        1.0,
        10000.0,
    )
    assert "roic" not in bf_distress

    # 4. Cash-pile / customer-advance fortress (POWL / 323350.KQ profile) scale invariance across USD/TWD/JPY/KRW
    base = cp.operating_roic_fallback(-24e6, 0.0, 520e6, 544e6, 185e6, 1010e6)
    assert base is not None and 0.20 < base <= 2.0
    for fx_mult in (1.0, 32.5, 157.2, 1450.0, 1e-3):
        got = cp.operating_roic_fallback(
            -24e6 * fx_mult, 0.0, 520e6 * fx_mult, 544e6 * fx_mult, 185e6 * fx_mult, 1010e6 * fx_mult
        )
        assert got is not None and math.isclose(got, base, rel_tol=1e-12, abs_tol=1e-12)

    # 5. Randomized property tests (150 trials)
    rng = random.Random(1952308)
    for _ in range(150):
        rev = rng.uniform(1e6, 1e11)
        eq = rng.choice([rng.uniform(-5e9, 0.0), rng.uniform(1e4, 5e10)])
        dbt = rng.choice([None, 0.0, rng.uniform(0.0, 2e10)])
        c_sti = rng.uniform(0.0, 6e10)
        d0 = dbt or 0.0
        ic = d0 + eq - c_sti
        ebit = rng.uniform(-5e9, 1e10)
        res = cp.operating_roic_fallback(ic, dbt, eq, c_sti, ebit, rev)
        if ic > 0 or eq <= 0 or c_sti <= d0 or d0 + eq < 0.05 * rev:
            assert res is None
        else:
            assert res is not None and -2.0 <= res <= 2.0
            res_krw = cp.operating_roic_fallback(ic * 1400, None if dbt is None else dbt * 1400, eq * 1400, c_sti * 1400, ebit * 1400, rev * 1400)
            assert res_krw is not None and math.isclose(res, res_krw, rel_tol=1e-12, abs_tol=1e-12)


def test_t9_sympy_resolve_total_debt_leverage_ceiling_and_financial_exclusion():
    A, E, DR = sp.symbols("A E DR", nonnegative=True)
    # Balance-sheet identity: A = E + L => (A - E - DR) <= 0.5*A iff (L - DR) <= 0.5*A and E + DR >= 0.5*A
    lhs = (A - E - DR) - sp.Rational(1, 2) * A
    rhs = sp.Rational(1, 2) * A - (E + DR)
    assert sp.simplify(lhs - rhs) == 0

    # SMTC equity tag must be present in EQ_TAGS and PIT_CONCEPTS, and _at must fall back when tag[0] is stale at quarter_end
    smtc_tag = ("us-gaap", "StockholdersEquityIncludingPortionAttributableToNoncontrollingInterest")
    assert smtc_tag in cp.EQ_TAGS and smtc_tag in cp.PIT_CONCEPTS
    pit_switch = {
        "facts": {
            "us-gaap": {
                "StockholdersEquity": {
                    "units": {"USD": [{"end": "2026-01-25", "filed": "2026-03-15", "form": "10-K", "val": 549_718_000.0}]}
                },
                "StockholdersEquityIncludingPortionAttributableToNoncontrollingInterest": {
                    "units": {"USD": [{"end": "2026-10-25", "filed": "2026-12-04", "form": "10-Q", "val": 852_949_000.0}]}
                },
            }
        }
    }
    eq_rows = dp._at({}, pit_switch, "2026-10-25", "pq_eq", cp.EQ_TAGS, True, True)
    assert dp._a(eq_rows, "2026-10-25") == 852_949_000.0

    # 8697.T JPX clearinghouse (Assets=84.35T, Equity=335B, margin liabilities > 99% of assets): NEVER debt=0
    assert cp.resolve_total_debt(None, None, None, None, 335e9, 84.35e12, 0.0, False) is None
    assert cp.resolve_total_debt(None, None, None, 0.0, 335e9, 84.35e12, 0.0, False) is None
    assert cp.resolve_total_debt(None, None, None, None, 5e9, 6e9, 0.0, True) is None

    # Zero-coupon high-leverage convertible issuer (Assets=100B, Equity=20B, ie=0.0): NEVER debt=0
    assert cp.resolve_total_debt(None, None, None, 0.0, 20e9, 100e9, 0.0, False) is None

    # True zero-debt fortress (PLTR / ANET / POWL / 8035.T): debt == 0.0 and net_cash_usd populated
    assert cp.resolve_total_debt(None, None, None, None, 5.0e9, 6.3e9, 0.0, False) == 0.0
    assert cp.resolve_total_debt(None, None, None, None, 520e6, 1140e6, 280e6, False) == 0.0
    bf_pltr = dp._buffett_fields(
        {"cash": 1.2e9, "short_term_investments": 9.36e9, "equity": 5.0e9, "total_assets": 6.3e9},
        1.0,
        3.5e9,
    )
    assert math.isclose(bf_pltr["net_cash_usd"], 10.56e9, rel_tol=1e-9)

    # Bare NOFIELD dict must remain completely empty
    assert dp._buffett_fields({}, 1.0, None) == {}


def test_t10_sqlite_compact_wal_preservation_multi_watermark_and_sig_reset(tmp_path, monkeypatch):
    pit_eval_stmts = next(stmts for k, _, _, stmts in retention.DATABASES if k == "pit_eval")
    db = tmp_path / "pit_eval_cache.sqlite"
    con = sqlite3.connect(db)
    assert str(con.execute("PRAGMA journal_mode=WAL").fetchone()[0]).lower() == "wal"
    con.execute("CREATE TABLE run_memo(k TEXT PRIMARY KEY, sig TEXT, payload BLOB)")
    con.execute("CREATE TABLE gl_pit_eval(symbol TEXT, engine_sig TEXT, asof TEXT, payload BLOB)")
    con.execute("CREATE TABLE us_pit_eval(cik INT, filed_wm TEXT, engine_sig TEXT, payload BLOB)")

    active_gl = "a" * 28
    dead_gl = "b" * 28
    active_us = "c" * 28
    dead_us = "d" * 28

    # Simulate >3-day holiday: all date-suffixed run_memo entries are >3 days old, and code| has 12-char prefix!
    con.execute("INSERT INTO run_memo VALUES('code|', ?, ?)", (active_gl[:12], b"1"))
    con.execute("INSERT INTO run_memo VALUES('glt|2020-01-01', ?, ?)", (active_gl, b"1"))
    con.execute("INSERT INTO run_memo VALUES('us_day|2020-01-01', ?, ?)", (active_us, b"1"))

    for i in range(20):
        con.execute("INSERT INTO gl_pit_eval VALUES(?,?,?,?)", (f"S{i}", dead_gl, "2026-12-01", b"x" * 2048))
    for i in range(10):
        con.execute("INSERT INTO gl_pit_eval VALUES(?,?,?,?)", (f"S{i}", active_gl, "2026-12-20", b"y" * 512))
        con.execute("INSERT INTO gl_pit_eval VALUES(?,?,?,?)", (f"S{i}", active_gl, "2026-12-30", b"z" * 512))

    # us_pit_eval: 6 watermarks for active_us (must keep latest 4!) + 6 watermarks for dead_us (must drop all 6!)
    for wm_idx in range(6):
        wm = f"2026-{wm_idx + 1:02d}-15"
        con.execute("INSERT INTO us_pit_eval VALUES(?,?,?,?)", (1045810, wm, dead_us, b"x" * 2048))
        con.execute("INSERT INTO us_pit_eval VALUES(?,?,?,?)", (1045810, wm, active_us, b"y" * 512))
    con.commit()
    con.close()

    monkeypatch.setattr(retention, "COMPACT_MIN_BYTES", 0)
    freed, mb = retention.compact(db, pit_eval_stmts, 0, lambda: False)
    assert freed > 0 and mb >= 1

    chk = sqlite3.connect(db)
    try:
        assert str(chk.execute("PRAGMA journal_mode").fetchone()[0]).lower() == "wal"
        gl_rows = chk.execute("SELECT symbol, engine_sig, asof FROM gl_pit_eval").fetchall()
        assert len(gl_rows) == 10 and all(r[1] == active_gl and r[2] == "2026-12-30" for r in gl_rows)
        us_rows = chk.execute("SELECT filed_wm, engine_sig FROM us_pit_eval ORDER BY filed_wm").fetchall()
        assert [r[0] for r in us_rows] == ["2026-03-15", "2026-04-15", "2026-05-15", "2026-06-15"]
        assert all(r[1] == active_us for r in us_rows)
    finally:
        chk.close()

    # Idempotence: second call with last_mb == mb must return (0, mb) and keep WAL intact
    assert retention.compact(db, pit_eval_stmts, mb, lambda: False) == (0, mb)
    chk2 = sqlite3.connect(db)
    try:
        assert str(chk2.execute("PRAGMA journal_mode").fetchone()[0]).lower() == "wal"
    finally:
        chk2.close()


def test_t11_issuer_hash_index_and_card_extras_fit_homomorphism_properties():
    rng = random.Random(1952311)
    vocab = ["BE", "Semiconductor", "Industries", "Tools", "Holding", "ASML", "Nordic", "Power", "Systems", "Photonics"]
    suffixes = ["", " N.V.", " NV", " AB", " Abp", " A/S", " Oyj", " B.V."]

    for _ in range(80):
        raw_issuers = set()
        for _ in range(rng.randint(5, 45)):
            words = [rng.choice(vocab) for _ in range(rng.randint(1, 4))]
            raw_issuers.add(" ".join(words) + rng.choice(suffixes))
        iss_map = {n: ne.name_words(n) for n in raw_issuers}
        pick = ne._index_issuers(raw_issuers)
        for _ in range(25):
            q = " ".join(rng.choice(vocab) for _ in range(rng.randint(1, 4))) + rng.choice(suffixes)
            ref_hit = ne._match_issuer(iss_map, q)
            ref = next(iter(ref_hit)) if len(ref_hit) == 1 else None
            assert pick(q) == ref

    # Randomized homomorphism equivalence for card_extras.fit across all prune tiers & edge cases
    def ref_fit(t20_in, ex_in, lim):
        t20_c, ex_c = copy.deepcopy(t20_in), copy.deepcopy(ex_in)
        first = set(ce.listed_symbols({**t20_c, "bnk": None}, ()))
        rest = [s for s in ex_c if s not in first]
        steps = [
            (rest, ("prR", "cuR", "cxR")),
            (rest, ("ev",)),
            (rest, ("pr", "cu")),
            (rest, tuple(ce.FIELDS)),
            (first, ("prR", "cuR", "cxR")),
        ]
        for syms, ks in steps:
            if len(pub._jd({**t20_c, "x": ex_c}).encode()) <= lim:
                break
            for s in syms:
                if s in ex_c:
                    for k in ks:
                        ex_c[s].pop(k, None)
        txt = pub._jd({**t20_c, "x": ex_c})
        return txt if len(txt.encode()) <= lim else None

    for trial in range(80):
        t20 = (
            {}
            if trial == 0
            else {
                "schema": "v213-top20-view-v1",
                "note": 'nested "x":{} literal & 繁體中文',
                "rows": [{"ticker": "NVDA"}, {"ticker": "AVGO"}],
                "gt20": {"rows": [[1, "2330.TW"], [2, "000660.KS"]]},
                "bnk": {"items": {"042700.KS": ["T", 1], "REP.MC": ["B", 2], "SMTC": ["B", 3]}},
                **({"x": {"OLD": 1}} if trial == 1 else {}),
            }
        )
        syms = ["NVDA", "AVGO", "2330.TW", "000660.KS", "042700.KS", "REP.MC", "SMTC", "8697.T"]
        ex = {}
        for s in syms[: rng.randint(1, len(syms))]:
            row = {}
            for k in ("p12", "r12", "pe", "dy", "pr", "cu", "prR", "cuR", "cxR", "ev"):
                if rng.random() < 0.65:
                    row[k] = f"測試-{s}-{k}-" + ("甲" * rng.randint(1, 20)) if k.endswith(("R", "pr", "cu")) else [[f"2026-12-2{trial%9}", "+", "簽約", "DART", ""]] if k == "ev" else round(rng.uniform(1, 99), 1)
            ex[s] = row
        full_len = len(pub._jd({**t20, "x": ex}).encode())
        lim = rng.choice([full_len + 50, full_len - 20, full_len - 180, full_len - 500, 10])
        got = ce.fit(copy.deepcopy(t20), copy.deepcopy(ex), lim)
        want = ref_fit(t20, ex, lim)
        assert got == want


def test_t12_card_universe_isolation_korean_dart_and_subunit_bar_mcap(tmp_path):
    # 1. Isolated tmp_path never leaks repo ROOT config symbols and obeys bnk_limit=20
    pool_doc = {
        "members": [{"symbol": "NVDA"}],
        "global_top20": [{"symbol": "2330.TW"}],
        "bottleneck_watchlist": [{"symbol": f"BNK{i}"} for i in range(25)],
        "evicted": [{"symbol": "EVIC1.KS"}],
    }
    p_pool = tmp_path / "data/cache/active_pool.json"
    p_pool.parent.mkdir(parents=True, exist_ok=True)
    p_pool.write_text(json.dumps(pool_doc), encoding="utf-8")
    cs_prof = cprof.card_symbols(tmp_path)
    assert "BNK19" in cs_prof and "BNK20" not in cs_prof and "EVIC1.KS" in cs_prof
    assert "ASML.AS" not in cs_prof and "042700.KS" not in cs_prof

    # 2. _us_pit_est_dates uses periodic 10-Q/10-K in local Cache/sec_pit, never 8-K or %LOCALAPPDATA%
    sub_rt = tmp_path / "install/V213Runtime"
    (sub_rt / "data/cache/sec_filings").mkdir(parents=True)
    (sub_rt / "data/cache/sec_filings/company_tickers.json").write_text(
        json.dumps({"0": {"ticker": "TESTUS", "cik_str": 999999}}), encoding="utf-8"
    )
    pit_dir = tmp_path / "install/Cache/sec_pit"
    pit_dir.mkdir(parents=True)
    pit_payload = {"i": [["2026-08-05", "10-Q"], ["2026-11-04", "10-Q"]], "facts": {}}
    (pit_dir / "CIK0000999999.json.gz").write_bytes(gzip.compress(json.dumps(pit_payload).encode("utf-8")))
    us_est = ed._us_pit_est_dates(sub_rt, date(2026, 12, 31), ["TESTUS", "2330.TW"])
    assert "TESTUS" in us_est and us_est["TESTUS"]["es"] == 1 and "2330.TW" not in us_est
    assert "2027-02-" in us_est["TESTUS"]["ed"]

    # 3. Korean DART normalization: middle-dot variants, NFC/NFD, new trading-plan form & [철회] withdrawal
    for dot in ("\u318d", "\u00b7", "\u2022", "\u2219", "\u30fb"):
        raw = unicodedata.normalize("NFD", f"임원{dot}주요주주특정증권등거래계획보고서")
        assert ne.kr_text(raw) == ("0", "董監事與大股東持股交易計畫申報")
    assert ne.kr_text("[기재정정]단일판매ㆍ공급계약체결") == ("0", "簽訂銷售或供貨合約（更正）")
    assert ne.kr_text("[철회]단일판매ㆍ공급계약체결") == ("0", "簽訂銷售或供貨合約（撤回）")

    # 4. _bar_mcap_usd: .KS normal currency, .L GBX 0.01 subunit scale, post-filing 1:5 split, and stale rejection
    today = date(2026, 12, 31)
    nd_shares = {"quarterlyOrdinarySharesNumber": [{"asOfDate": "2026-09-30", "currencyCode": "KRW", "periodType": "3M", "reportedValue": {"raw": 100_000_000.0}}]}
    nd_uk = {"quarterlyOrdinarySharesNumber": [{"asOfDate": "2026-09-30", "currencyCode": "GBP", "periodType": "3M", "reportedValue": {"raw": 10_000_000.0}}]}
    fx_f = {"KRW": 0.0007, "GBP": 1.25}
    bars_c = {
        "042700.KS": [[20261230, 80000.0, 79500.0, 1000]],
        "IQE.L": [[20261230, 200.0, 198.0, 1000]],
        "STALE.KS": [[20261101, 50000.0, 50000.0, 1000]],
    }
    mc_ks = ce._bar_mcap_usd("042700.KS", nd_shares, tmp_path, today, fx_f, {}, bars_c, {})
    assert mc_ks is not None and math.isclose(mc_ks, 80000.0 * 0.0007 * 100_000_000.0, rel_tol=1e-9)
    # IQE.L quoted in 200 GBX = 2.00 GBP * 1.25 USD/GBP * 10M shares = $25,000,000 (NOT $2.5B!)
    mc_uk = ce._bar_mcap_usd("IQE.L", nd_uk, tmp_path, today, fx_f, {}, bars_c, {})
    assert mc_uk is not None and math.isclose(mc_uk, 25_000_000.0, rel_tol=1e-9)
    # Post-filing 5-for-1 split on 2026-11-15 multiplies shares by 5
    mc_split = ce._bar_mcap_usd("IQE.L", nd_uk, tmp_path, today, fx_f, {}, bars_c, {"IQE.L": {"sp": [["2026-11-15", 5.0, 1.0]]}})
    assert mc_split is not None and math.isclose(mc_split, 125_000_000.0, rel_tol=1e-9)
    assert ce._bar_mcap_usd("STALE.KS", nd_shares, tmp_path, today, fx_f, {}, bars_c, {}) is None

    # 5. Progressive sr trim in publish_sealed_snapshot.build_company_deep prevents 100 KB cliff
    rep = {"generated_at": "2026-12-31T01:00:00Z", "universe": [{"ticker": "NVDA"}]}
    deep_big = {}
    extra_t = []
    for i in range(42):
        sym = f"SYM{i:02d}.TW"
        extra_t.append(sym)
        deep_big[sym] = {
            "mkt": "TW",
            "nm": "測試公司" * 4,
            "pad": "X" * 1650,
            "sr": {
                "ar": "HARDWARE_SUPPLY_BOTTLENECK",
                "th": "BOTTLENECK_THESIS",
                "ec": "NONE",
                "c6": ["MEDIUM", "MEDIUM", "HIGH", "ACTIVE", "HIGH", "MEDIUM"],
                "sv": "ACTIVE",
                "rt": "falsifier " * 7,
                "lc": "供應鏈領先確認" * 4,
                "fq": "毛利率穩定" * 6,
                "ue": "營業槓桿擴張" * 6,
                "fl": ["2027-03 test " * 5, "2027-06 test " * 5],
                "ord_now": ["預收/遞延 TWD 5.2B", "REPORTED"],
                "ord_est": ["分析師共識營收 +35%（推論，非已簽約訂單）", "INFERENCE"],
            },
        }
    raw_untrimmed = len(pub._jd({"schema": pub.VM_COMPANY_DEEP_SCHEMA, "as_of": "2026-12-31", "cards": deep_big}).encode())
    assert raw_untrimmed > pub.VM_BLOB_MAX_BYTES
    built = pub.build_company_deep(rep, deep_big, extra_tickers=extra_t)
    assert built != "" and len(built.encode()) <= pub.VM_BLOB_MAX_BYTES
    parsed = json.loads(built)
    assert len(parsed["cards"]) == 42 and all( parsed["cards"][s]["sr"]["ar"] == "HARDWARE_SUPPLY_BOTTLENECK" for s in extra_t)
