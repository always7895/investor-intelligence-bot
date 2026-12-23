"""v19.5.0 owner B: pool gates, rotation, deals and per-company figures."""
import copy
import json
import random
import sys
from datetime import date, timedelta
from pathlib import Path
from types import SimpleNamespace

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT), str(ROOT / "scripts")]
import bottleneck_top20_v3 as top  # noqa: E402
import build_price_shards as prices  # noqa: E402
import dynamic_pool as dp  # noqa: E402
import global_universe as gu  # noqa: E402
import v345_collect as collect  # noqa: E402
from tests.conftest import mk_facts, mk_pool  # noqa: E402
from tests.test_security_and_invariants import _v51_min_rt  # noqa: E402

DAY = date(2026, 12, 22)
CFG = dp.load_config()


def bars(n=30, last=DAY, close=50.0, volume=2e6, fields=7):
    out = []
    for i in range(n):
        day = int((last - timedelta(n - 1 - i)).strftime("%Y%m%d"))
        out.append([day, close, close, volume, close - 1, close + 2, close - 2][:fields])
    return out


# --- filings -----------------------------------------------------------------------------------------------------

LISTING = "Item 3.01 Notice of Delisting or Failure to Satisfy a Continued Listing Rule or Standard; Transfer of Listing. "


@pytest.mark.parametrize("text,harmless", [
    # ROAD 2026-08-10, INV 2026-04-30, MXCT 2026-06-16
    ("due to the death of an independent director the Company is not compliant with Nasdaq Listing Rule 5605(c)(2)(A). Pursuant to Rule 5605(c)(4)(B) it relies on the cure period.", True),
    ("the Company was rendered noncompliant with Nasdaq Listing Rule 5605(c)(2)(A). Under Rule 5606(c)(4)(B) it has a cure period to regain compliance.", True),
    ("the Company failed to comply with NYSE Section 303A.07 after a director resigned.", True),
    ("the bid price has been $1.00 or greater. The Company has regained compliance with Listing Rule 5450(a)(1), and the matter is now closed.", True),
    # a vacancy next to a late report, a price deficiency, a second open rule, a delisting determination
    ("non-compliance with Rule 5250(c)(1) (periodic reports) and Rule 5605(c)(2)(A) (audit committee).", False),
    ("the bid price no longer meets Rule 5550(a)(2).", False),
    ("The matter is now closed for Rule 5550(a)(2). The Company remains below Rule 5550(b)(1).", False),
    ("staff issued a delisting determination because of Rule 5605(c)(2)(A).", False),
    ("the Company fell below NYSE Section 802.01C and lacks a committee member under 303A.07.", False),
])
def test_a_vacant_seat_or_closed_matter_is_no_listing_deficiency(text, harmless):
    assert collect.false_killer("3.01", ["3.01"], (LISTING + text).encode()) is harmless


# --- deals -------------------------------------------------------------------------------------------------------

def recent(rows):
    keys = "form filingDate accessionNumber primaryDocument".split()
    return {k: [r[i] for r in rows] for i, k in enumerate(keys)}


PROXY = {
    "cash target": ("each share will be converted into the right to receive $47.50 in cash", 1),
    "stock target": ("you will be entitled to receive 1.135 shares of Parent Class A common stock", 1),
    "buyer": ("To approve the issuance of shares. Target holders will receive 0.8138 shares", 0),
    "joint proxy": ("each share converts into the right to receive 4.5 shares. Share Issuance Proposal", 0),
    "par value": ("holders of common stock, $0.001 par value per share, will receive notice of the meeting", 0),
}


@pytest.mark.parametrize("name", PROXY)
def test_merger_proxy_names_the_target_and_is_read_once(name):
    text, target = PROXY[name]
    rows = recent([("DEFM14A", "2026-12-10", "0000000001-26-000001", "a.htm"), ("8-K", "2026-12-11", "0000000001-26-000002", "b.htm")])
    reads = []

    def get(url):
        reads.append(url)
        return text.encode()
    first = collect.merger_target(rows, 7, DAY, get)
    assert first["mt"][0] == "DEFM14A" and first["mt"][3] == target
    assert collect.merger_target(rows, 7, DAY, get, first["mt"]) == first and len(reads) == 1

    def fail(url):
        raise OSError
    assert collect.merger_target(rows, 7, DAY, fail) == {}
    old = ["PREM14A", "2026-11-20", "7/x/old.htm", 1]
    assert collect.merger_target(rows, 7, DAY, fail, old) == {"mt": old}
    assert collect.merger_target(recent([]), 7, DAY, get) == {}


def test_filed_targets_need_no_registry_entry_and_the_registry_decides():
    proxy, letter, s4 = (["DEFM14A", "2026-12-10", "p"], ["425", "2026-12-10", "p"], ["S-4", "2026-12-10", "p"])
    filings = {
        "READ": {"mt": ["DEFM14A", "2026-12-10", "p", 1]},
        "BUYER": {"mt": ["DEFM14A", "2026-12-10", "p", 0], "ma": [proxy]},
        "UNREAD": {"ma": [proxy]},
        "ISSUER": {"ma": [proxy, s4]},
        "LETTER": {"ma": [letter]},
        "ENDED": {"mt": ["DEFM14A", "2026-12-10", "p", 1]},
        "BROKEN": None,
    }
    doc = {"entries": [{"target_symbol": "ENDED", "kind": "CASH", "status": "TERMINATED"}, {"target_symbol": "READ", "kind": "DISTRIBUTION"}]}
    assert sorted(dp.filed_targets(filings, doc, "2026-12-22")) == ["READ", "UNREAD"]
    assert dp.filed_targets(filings, doc, "2026-12-09") == {}  # no look-ahead


def test_shipped_registry_withholds_every_verified_target_and_names_open_questions():
    doc = top.load_actions(today=DAY)
    assert {"LITE", "ZS", "EROK", "D", "RXO", "MOD", "BRZE", "INSM"} <= set(top.pending_targets(doc))
    notes = top.public_notes(doc, asof=DAY)
    assert notes["MOD"]["kind"] == "CASH" and notes["THRM"]["kind"] == "DISTRIBUTION"
    letters = {"QQQ": {"ma": [["425", "2026-12-10", "p"]]}, "ZS": {"ma": [["425", "2026-12-10", "p"]]}}
    assert dp.deal_review(letters, doc) == "QQQ"
    # the day after the first review date in the file, whatever it is today
    first = min(e["review_by"] for e in doc["entries"] if e["review_by"])
    due = [e["target_symbol"] for e in doc["entries"] if e["review_by"] == first]
    late = lambda days: top.load_actions(today=date.fromisoformat(first) + timedelta(days=days))
    assert dp.deal_review({}, late(0)) == "" and dp.deal_review({}, late(1)) == "~".join(due)


# --- prices ------------------------------------------------------------------------------------------------------

def test_stale_price_is_missing_not_below_the_minimum():
    metrics = {"stale": False, "shares_yoy": None}

    def reason(rows):
        liq = dp.liquidity(rows, DAY, CFG)
        return dp.gate_reason(metrics, False, None, liq, None, {"dilution_broken_pct": 20, "atm_block_pct_of_market_cap": 50}, CFG)
    assert reason(bars()) is None
    assert reason(bars(last=DAY - timedelta(20))) == "NO_PRICE_DATA"
    assert reason(bars(close=0.5)) == "PRICE_BELOW_MIN"
    assert reason(bars(last=DAY - timedelta(10))) is None


def test_halt_gate_does_not_depend_on_the_bar_width():
    rng = random.Random(195)
    for _ in range(200):
        rows = bars(fields=7)
        for i in rng.sample(range(1, 9), rng.randint(0, 5)):
            rows[-i][3] = 0
        zero = sum(r[3] == 0 for r in rows[-5:])
        for width in (4, 7):
            assert gu.is_halted_5d([r[:width] for r in rows], DAY) is (zero >= 2)
        ohlcv = [[r[0], r[4], r[5], r[6], r[1], r[3]] for r in rows]
        assert gu.is_halted_5d(ohlcv, DAY) is (zero >= 2)


def test_market_value_counts_only_splits_after_the_filing():
    events = [(20261120, 8, 1), (20250101, 3, 1)]
    inp = SimpleNamespace(split_events=lambda sym, asof: events)
    assert dp._splits_after(inp, "SNDK", "2026-11-05", "2026-12-22") == 8
    assert dp._splits_after(inp, "SNDK", "2026-11-21", "2026-12-22") == 1
    assert dp._splits_after(inp, "SNDK", "2024-12-31", "2026-12-22") == 24
    assert dp._splits_after(inp, "SNDK", None, "2026-12-22") == dp._splits_after(SimpleNamespace(), "X", "2026-01-01", "x") == 1
    row = {"shares_eff": 154e6}
    assert dp._c4(row, 86.0, 1.0, {}, "SNDK", split=8)["mcap_usd"] == 8 * dp._c4(row, 86.0, 1.0, {}, "SNDK")["mcap_usd"]


def test_splits_yahoo_had_already_applied_are_read_once_over_the_full_history(tmp_path, monkeypatch):
    # SNDK split 8:1 on 2026-11-20, before the ledger existed: adjusted bars, no event, marked as done
    stored, asked = bars(300), []
    prices.write_cache_atomic(prices.bars_file(tmp_path, "SNDK"), stored)

    def fetch(ticker, fetch_fn, limiter, start, today, sleep_fn, *rest):
        asked.append(start)
        first = int(start.strftime("%Y%m%d"))
        return [b for b in stored if b[0] >= first], "USD", [[20261120, 8.0, 1.0]] if first <= 20261120 else []
    monkeypatch.setattr(prices, "_fetch_bars_with_meta", fetch)

    def refresh(state, budget):
        return prices.refresh("SNDK", state, tmp_path, None, None, DAY + timedelta(1), None, budget)
    waiting = refresh({"sp_ok": 1}, [0])
    assert "sp" not in waiting and waiting["sp_ok"] == 1
    done = refresh(waiting, [1])
    assert done["sp"] == [[20261120, 8.0, 1.0]] and done["sp_ok"] == 2
    assert refresh(done, [1])["sp"] == done["sp"]
    full = prices.request_start(DAY + timedelta(1), prices.HISTORY_YEARS)
    assert [s == full for s in asked] == [False, True, False]
    assert prices.load_bars(tmp_path, "SNDK") == stored


# --- rotation ----------------------------------------------------------------------------------------------------

def test_a_name_the_fast_exit_would_drop_cannot_enter():
    rng, flags = random.Random(7), CFG["portfolio"]["early_erosion_fast_exit_flags"]
    for case in range(40):
        pool = {f"M{i:02d}": mk_pool(f"M{i:02d}", 90.0 - i, i) for i in range(34)}
        bad = f"M{rng.randint(0, 25):02d}"
        state = dp.advance(None, "2026-12-01", pool, 0, CFG)
        assert bad in state["order"]
        pool[bad] = {**pool[bad], "flags": rng.sample(flags, 2)}
        pool["CLEAN"] = mk_pool("CLEAN", 95.0, 99)
        left = False
        for d in range(2, 8):
            state = dp.advance(state, f"2026-12-{d:02d}", pool, 0, CFG)
            assert not left or bad not in state["order"], case
            left = bad not in state["order"]
        assert left
        assert bad not in dp.advance(None, "2026-12-01", pool, 0, CFG)["order"]
        pool[bad] = {**pool[bad], "flags": []}  # clean again: the usual streak applies
        for d in range(8, 12):
            state = dp.advance(state, f"2026-12-{d:02d}", pool, 0, CFG)
        assert bad in state["order"]


def test_bare_fingerprint_joins_twins_only():
    def row(sym, market, **kw):
        return {**mk_pool(sym, 50.0), "cik": None, "market": market, "name": sym, "revenue_ttm_usd": 3e8, "yoy": 0.3, "gross_margin": 0.4, **kw}

    def merged(**kw):
        rows = {"134380.KS": row("134380.KS", "KR"), "300077.SZ": row("300077.SZ", "CN", **kw)}
        return any(r.get("duplicate_of") for r in dp.dedupe_listings(rows).values())
    assert merged() and merged(gross_margin=0.4047)
    assert not merged(revenue_ttm_usd=3e8 * 1.0026, gross_margin=0.4042, yoy=0.3015)  # Miwon and Nsing


# --- figures -----------------------------------------------------------------------------------------------------

QUARTERS = [(f"{y}-{a}", f"{y}-{b}") for y in (2024, 2025, 2026) for a, b in (("01-01", "03-31"), ("04-01", "06-30"), ("07-01", "09-30"), ("10-01", "12-31"))][:11]


def filer(values, lost=None, tag="NetCashProvidedByUsedInOperatingActivities"):
    """Year-to-date rows as a 10-Q files them; `lost` is a quarter end whose whole 10-Q SEC left out."""
    revenue, flow = [], []
    for i, (start, end) in enumerate(QUARTERS):
        filed = str(date.fromisoformat(end) + timedelta(35))
        if end == lost:
            continue
        form = "10-K" if end.endswith("12-31") else "10-Q"
        year = [j for j, q in enumerate(QUARTERS[:i + 1]) if q[0][:4] == start[:4]]
        revenue.append({"start": start, "end": end, "val": 1e9, "filed": filed, "form": form})
        flow.append({"start": QUARTERS[year[0]][0], "end": end, "val": sum(values[j] for j in year), "filed": filed, "form": form})
    units = lambda rows: {"units": {"USD": rows}}  # noqa: E731
    return {"cik": 1, "facts": {"us-gaap": {"Revenues": units(revenue), tag: units(flow)}}}


def extra(facts):
    end = QUARTERS[-1][1]
    rows = {r["end"]: {**r, "unit": "USD"} for r in facts["facts"]["us-gaap"]["Revenues"]["units"]["USD"]}
    return dp._v5_extra_metrics(facts, {"quarter_end": end, "revenue_ttm": 4e9, "currency": "USD"}, str(DAY), rows)


def test_one_missing_10q_does_not_hide_the_last_twelve_months():
    rng = random.Random(3)
    for _ in range(25):
        values = [rng.uniform(-5e7, 3e8) for _ in QUARTERS]
        for lost in (None, "2026-03-31", "2026-06-30"):
            assert extra(filer(values, lost))["cfo_ttm"] == pytest.approx(sum(values[-4:]), abs=1)
    # no comparable year-to-date row last year: unknown stays unknown
    facts = filer([1e8] * 11, "2026-06-30")
    rows = facts["facts"]["us-gaap"]["NetCashProvidedByUsedInOperatingActivities"]["units"]["USD"]
    rows[:] = [r for r in rows if r["end"] != "2025-09-30"]
    assert extra(facts)["cfo_ttm"] is None


def test_profit_loss_is_used_only_when_net_income_is_absent():
    values = [1e8] * 11
    assert extra(filer(values, tag="ProfitLoss"))["ni_ttm"] == pytest.approx(4e8)
    both = filer(values, tag="ProfitLoss")
    both["facts"]["us-gaap"]["NetIncomeLoss"] = filer([5e7] * 11, tag="NetIncomeLoss")["facts"]["us-gaap"]["NetIncomeLoss"]
    assert extra(both)["ni_ttm"] == pytest.approx(2e8)


def test_goodwill_that_first_appears_this_year_is_all_new():
    facts = filer([1e8] * 11)
    base = facts["facts"]["us-gaap"]
    row = lambda end, val: {"end": end, "val": val, "filed": str(date.fromisoformat(end) + timedelta(35)), "form": "10-Q"}  # noqa: E731
    base["Assets"] = {"units": {"USD": [row(e, 5e9) for _, e in QUARTERS]}}
    base["Goodwill"] = {"units": {"USD": [row("2026-06-30", 3e8), row("2026-09-30", 3e8)]}}
    assert extra(facts)["goodwill_delta"] == 3e8
    base["Goodwill"]["units"]["USD"].insert(0, row("2025-09-30", 1e8))
    assert extra(facts)["goodwill_delta"] == pytest.approx(2e8)


def test_sic_labels_name_the_industry_not_a_theme():
    labels = CFG["sic_specific_zh"]
    assert labels["3841"] == "外科與醫療器材" and labels["7374"] == "資料處理與網路服務"
    assert not [k for k, v in labels.items() if any(w in v for w in ("AI", "量子", "機器人", "先進", "核能", "液冷", "精準", "高速"))]


def test_every_engine_risk_flag_reaches_the_audit_with_a_chinese_label():
    zh = json.loads((ROOT / "config/bottleneck-search-catalog-v1.json").read_text("utf-8"))["sr_sig_zh"]
    source = (ROOT / "scripts/serenity_archetypes.py").read_text("utf-8")
    for flag in gu.ENGINE_RISK_FLAGS:
        assert flag in source and flag in zh
        assert flag in gu.build_serenity_audit({"archetype": "X"}, {}, [flag], CFG)["risk_flags"]


# --- freshness ---------------------------------------------------------------------------------------------------

ENDS = [e for _, e in QUARTERS]


def tw_score(root, ends):
    def series(f):
        return [{"asOfDate": d, "currencyCode": "TWD", "reportedValue": {"raw": 1e9 * f * (1 + 0.1 * i)}} for i, d in enumerate(ends)]
    shares = [{"asOfDate": d, "reportedValue": {"raw": 1e8}} for d in ends]
    rt = _v51_min_rt(root, nonsec={"9901.TW": {"quarterlyTotalRevenue": series(1), "quarterlyGrossProfit": series(0.4), "quarterlyOrdinarySharesNumber": shares}})
    inp = dp.Inputs(rt)
    inp.tw_rows = [{"symbol": "9901.TW", "name": "TWTest", "sector": "Semi", "ym": "2026-10", "yoy": 60.0, "ytd_yoy": 40.0, "ytd_twd": 8e9}]
    return dp._eval_tw(inp, DAY)["9901.TW"]["score"]


def us_score(root, ends):
    rt = _v51_min_rt(root / "V213Runtime")
    pit = root / "Cache/sec_pit"
    pit.mkdir(parents=True)

    def series(f):
        return {"units": {"USD": [{"start": str(date.fromisoformat(e) - timedelta(90)), "end": e, "val": 1e9 * f * (1 + 0.1 * i), "filed": str(date.fromisoformat(e) + timedelta(35)), "form": "10-Q"} for i, e in enumerate(ends)]}}
    gu.write(pit, {"v": 2, "cik": 1, "facts": {"us-gaap": {"Revenues": series(1), "GrossProfit": series(0.4)}}})
    cache = rt / "data/cache"
    (cache / "sec_universe/latest.json").write_text(json.dumps({"records": {"0000000001": {"t": "T1", "n": "Name 1", "s": "3674", "c": 1}}}), "utf-8")
    (cache / "universe_prices/bars/T1.json").write_text(json.dumps(bars(60)), "utf-8")
    with dp.Inputs(rt) as inp:
        row = dp.evaluate_us(inp, ["0000000001"], [DAY], pinned={"T1"})[DAY]["T1"]
    assert row["layer_evidence"] == "FUNDAMENTAL_SCREENED"  # an SIC code is no sub-industry mapping
    return row["score"]


@pytest.mark.parametrize("score", [tw_score, us_score])
def test_older_last_quarter_never_scores_higher(score, tmp_path):
    got = [score(tmp_path / str(k), ENDS[3 - k:11 - k]) for k in range(4)]
    assert got[0] >= got[1] > got[2] > got[3] > 0, got  # last quarters 2026-09 .. 2025-12; decay starts after 180 days
