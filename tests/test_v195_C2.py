"""v19.5.0, owner C2: engine follow-ups found on the 2026-12-22 production data."""
import io
import random
import sys
from datetime import date, timedelta
from pathlib import Path
from types import SimpleNamespace

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import bottleneck_top20_v3 as top
import core_primitives as cp
import dynamic_pool as dp
import global_universe as gu
import revenue_consensus_quarterly as consensus
import sec_core_b33 as sec
import serenity_archetypes as sa

QUARTERS = ["2025-03-31", "2025-06-30", "2025-09-30", "2025-12-31", "2026-03-31", "2026-06-30", "2026-09-30"]


def series(**metrics):
    return {key: [{"asOfDate": day, "currencyCode": "INR", "reportedValue": {"raw": value}} for day, value in rows] for key, rows in metrics.items()}


def fact(start, end, value, filed, form="10-Q", **more):
    return {**({"start": start} if start else {}), "end": end, "val": value, "filed": filed, "form": form, "fy": 2026, "fp": "Q3", **more}


def days_back(end, days):
    return (date.fromisoformat(end) - timedelta(days=days)).isoformat()


# --- dilution gate ---------------------------------------------------------------------------------------------


def dilution(rows):
    return gu._parity_pack(series(quarterlyOrdinarySharesNumber=rows), "2026-12-22", [], [], [], None)[9]


def test_half_yearly_share_counts_still_reach_the_dilution_gate():
    # ASTERDM.NS: 518.1M shares before the all-stock merger of 2026-07-01, 871.7M after it (BSE filing).
    assert dilution([("2025-03-31", 498.2e6), ("2026-03-31", 518.1e6), ("2026-09-30", 871.7e6)]) == pytest.approx(0.6825, abs=1e-3)
    rng = random.Random(1950)
    for _ in range(300):
        ages = sorted(rng.sample(range(20, 700), rng.randint(1, 5)), reverse=True)
        rows = [(days_back("2026-09-30", age), rng.uniform(1, 9)) for age in ages] + [("2026-09-30", 5.0)]
        full = [v for age, (_, v) in zip(ages, rows) if 330 <= age <= 470]
        part = [v for age, (_, v) in zip(ages, rows) if 150 <= age < 330]
        base = full[-1] if full else part[0] if part else None
        assert dilution(rows) == (None if base is None else pytest.approx(5.0 / base - 1))


def test_a_split_inside_the_shorter_window_is_not_dilution():
    rows = [("2026-03-31", 100e6), ("2026-09-30", 200e6)]
    inputs = SimpleNamespace(split_events=lambda symbol, asof=None: [("2026-07-15", 2.0, 1.0)], bars=lambda symbol: [])
    raw = dilution(rows)
    assert raw == pytest.approx(1.0)
    assert gu._split_relief("BEML.NS", date(2026, 12, 22), inputs, {}, "2026-12-22", [], rows, raw)[0] == pytest.approx(0.0)


# --- gross-margin percentile -----------------------------------------------------------------------------------


def test_gross_margin_percentile_moves_smoothly():
    pct = lambda gm, history: sa._DERIVED["_gm_pct"]({"gross_margin": gm, "gm_history": history}, {"min_gm_history": 3})
    rng = random.Random(3044)
    for _ in range(200):
        history = [rng.uniform(0.1, 0.6) for _ in range(rng.randint(8, 20))]
        gm = rng.uniform(0.1, 0.6)
        near = sum(abs(gm - h) < 0.006 for h in history)
        step = pct(gm + 0.0002, history) - pct(gm, history)
        assert 0 <= step + 1e-12 and step <= 0.02 * near / len(history) + 1e-9
        # Beyond half a margin point the figure is the plain rank.
        if not near:
            assert pct(gm, history) == pytest.approx(sum(h < gm for h in history) / len(history))
    assert pct(0.2, [0.1, 0.2, 0.3, 0.2]) == pytest.approx(0.5)


# --- investment gains ------------------------------------------------------------------------------------------


@pytest.mark.parametrize("tag", ["EquitySecuritiesFvNiUnrealizedGainLoss", "GainLossOnInvestments"])
def test_investment_gains_leave_net_income_before_the_accrual_test(tag):
    assert ("us-gaap", tag) in cp.PIT_CONCEPTS
    # NVDA, twelve months to 2026-10-25 in USD M: net income 226,257, of which 30,966 are gains on investments.
    gains = dict(zip(QUARTERS[3:], (5492, 15936, 7771, 1767)))
    ser = lambda key, tags: {end: {"val": v} for end, v in gains.items()} if ("us-gaap", tag) in tags else {}
    out = dp._sloan_basis(ser, "2026-09-30", 226257.0, 158863.0, True)
    assert out["net_income"] == 226257.0 - 30966.0 and out["cfo"] == 158863.0


# --- foreign annual revenue ------------------------------------------------------------------------------------


def annual_facts(tags):
    units = lambda by_unit: {unit: [fact(f"{y}-01-01", f"{y}-12-31", v, f"{y + 1}-04-20", "20-F") for y, v in rows.items()] for unit, rows in by_unit.items()}
    return {"facts": {"us-gaap": {tag: {"units": units(by_unit)} for tag, by_unit in tags.items()}}}


def test_foreign_annual_revenue_is_the_newest_total():
    contract = "RevenueFromContractWithCustomerExcludingAssessedTax"
    pick = lambda **tags: gu.fpi_annual_revenue(annual_facts(tags), cp.REVENUE_TAGS)
    history = {2020: 4376, 2021: 9955, 2022: 11200, 2023: 11800, 2024: 14600, 2025: 19625}
    # SE: the contract line has the longer history, Revenues is the statement total.
    tag, rows = pick(**{contract: {"USD": history}, "Revenues": {"USD": {2023: 13064, 2024: 16820, 2025: 22938}}})
    assert tag == "us-gaap:Revenues" and rows["2025-12-31"]["val"] == 22938
    # A newer year beats a longer history (OR), and a mis-tagged fragment never stands for the total (FINV).
    assert max(pick(**{"Revenues": {"USD": {2021: 1, 2022: 2, 2023: 3}}, contract: {"USD": {2024: 4, 2025: 5}}})[1]) == "2025-12-31"
    assert pick(**{"Revenues": {"CNY": {2024: 13, 2025: 14}}, contract: {"CNY": {2024: 13066, 2025: 13569}}})[1]["2025-12-31"]["val"] == 13569
    # The USD column of a dual-currency report is a convenience translation.
    assert pick(Revenues={"USD": {2024: 100, 2025: 117}, "CNY": {2024: 710, 2025: 795}})[1]["2025-12-31"]["unit"] == "CNY"
    # Sales before excise tax (ABEV) lose to the net total.
    facts = {"facts": {"ifrs-full": annual_facts({"Revenue": {"BRL": {2024: 89453, 2025: 88242}}, "RevenueFromSaleOfGoods": {"BRL": {2024: 134131, 2025: 131353}}})["facts"]["us-gaap"]}}
    assert gu.fpi_annual_revenue(facts, cp.REVENUE_TAGS)[0] == "ifrs-full:Revenue"


# --- net debt / EBITDA -----------------------------------------------------------------------------------------


def balance(**over):
    last4 = QUARTERS[-4:]
    rows = {
        "quarterlyTotalRevenue": [(d, 100.0) for d in last4],
        "quarterlyEBITDA": [(d, 12.5) for d in last4],
        "quarterlyTotalDebt": [("2026-09-30", 18.0)],
        "quarterlyCashAndCashEquivalents": [("2026-09-30", 20.0)],
        "quarterlyCashCashEquivalentsAndShortTermInvestments": [("2026-09-30", 118.0)],
        "annualTotalRevenue": [("2024-12-31", 200.0), ("2025-12-31", 300.0)],
        "annualEBITDA": [("2025-12-31", 40.0)],
        "annualTotalDebt": [("2025-12-31", 26.0)],
        "annualCashAndCashEquivalents": [("2025-12-31", 20.0)],
    }
    rows.update(over)
    return gu.metrics(series(**{k: v for k, v in rows.items() if v}), date(2026, 12, 22))["nde"]


def test_non_us_net_debt_uses_the_latest_quarter_and_short_term_investments():
    # SK hynix shape: net debt at the last year end, net cash now.
    assert balance()[:2] == [-2.0, "2026-09-30"]
    assert balance(quarterlyCashCashEquivalentsAndShortTermInvestments=None)[0] == -0.04
    # Rows of different dates never mix; the year is the fallback.
    assert balance(quarterlyTotalDebt=[("2026-06-30", 18.0)])[:2] == [0.15, "2025-12-31"]
    assert balance(quarterlyEBITDA=[(d, -1.0) for d in QUARTERS[-4:]]) == "EBITDA_NONPOSITIVE"


# --- annual growth ---------------------------------------------------------------------------------------------


def bound_pair(old_total, comparative):
    last = (date.today() - timedelta(days=60)).year - 1  # the newest year whose annual report is out
    row = lambda year, value, filed, accession: {"accession": accession, "form": "10-K", "period_start": f"{year}-01-01", "period_end": f"{year}-12-31", "filed": filed, "revenue": value, "concept": "Revenues"}
    old, new = "0001751008-25-000018", "0001751008-26-000010"
    out, before = f"{last + 1}-02-19", f"{last}-02-27"
    rows = [row(last, 5480.717, out, new), row(last - 1, old_total, before, old)] + ([row(last - 1, comparative, out, new)] if comparative else [])
    recent = [{"accession": a, "form": "10-K", "filed": f, "reportDate": e} for a, f, e in ((new, out, f"{last}-12-31"), (old, before, f"{last - 1}-12-31"))]
    now, prior = sec.choose_bound_pair({"Revenues": rows}, {"cik": 1751008, "recent": recent, "history": []}, {})[0]
    return round((now["revenue"] / prior["revenue"] - 1) * 100, 1), prior["accession"] == now["accession"]


def test_annual_growth_uses_the_comparative_of_the_same_report():
    # APP sold its apps business: 2024 is 4,709.2M in the old 10-K and 3,224.1M in the new one.
    assert bound_pair(4709.248, 3224.058) == (70.0, True)
    assert bound_pair(4709.248, None) == (16.4, False)


# --- capital returns -------------------------------------------------------------------------------------------


def test_a_first_quarter_buyback_is_added_to_the_last_fiscal_year():
    # SNDK: 4,524M in fiscal 2026 and 5,000M in the first quarter of fiscal 2027, nothing a year earlier.
    tag = ("us-gaap", "PaymentsForRepurchaseOfCommonStock")
    rows = [fact("2025-06-28", "2025-10-03", 0, "2026-10-30"), fact("2025-06-28", "2026-07-03", 4524e6, "2026-08-17", "10-K"), fact("2026-07-04", "2026-10-02", 5000e6, "2026-10-30")]
    pit = {"facts": {"us-gaap": {tag[1]: {"units": {"USD": rows}}}}}
    revenue = {"2026-10-02": {"val": 1e10, "unit": "USD"}}
    assert dp._returned({}, "2026-10-02", pit, [tag], revenue) == 9524e6
    assert dp._returned({}, "2026-07-03", pit, [tag], revenue) is None
    four = {end: {"val": 1.0} for end in QUARTERS[-4:]}
    assert dp._returned(four, QUARTERS[-1], pit, [tag], revenue) == 4.0


# --- estimate cards --------------------------------------------------------------------------------------------


def quarterly(*values):
    return [{"end": d, "revenue": v} for d, v in zip(QUARTERS[-len(values):], values)]


def test_potential_grade_ranks_every_market_on_the_latest_quarter():
    names = {f"US{i}": {"quarters": quarterly(100, 100, 100, 100, 100 + 10 * i)} for i in range(1, 9)}
    # 319660.KQ shape: +15% last fiscal year, +97% in the latest quarter. BESI.AS shape: the quarter comes from the pool.
    names["KQ"] = {"quarters": quarterly(100, 100, 100, 100, 197), "annual": {"end": "2025-12-31", "revenue": 115.0, "prior": 100.0}}
    names["AS"] = {"annual": {"end": "2025-12-31", "revenue": 97.0, "prior": 100.0}, "pool_yoy": 1.135}
    grades = {k: v[0] for k, v in consensus.potentials(names).items()}
    assert grades["KQ"] == grades["AS"] == "高" and grades["US1"] == "低"
    assert consensus._latest_yoy({"annual": {"end": "2025-12-31", "revenue": 97.0, "prior": 100.0}}) == -3.0


def test_order_line_never_uses_another_companys_timing():
    quarters = quarterly(100, 110, 120, 130, 140, 150, 160)
    names = {f"T{i}": {"symbol": f"T{i}", "layer": "x", "rev_ccy": "USD", "quarters": quarters, "quarters_kind": "FILING", "orders": {"kind": "RPO", "amount": 900.0, "as_of": "2026-09-30", "share12": 0.3}} for i in range(6)}
    block = consensus.build_all(names, date(2026, 12, 22))["blocks"]
    assert {b["ord"]["lv"] for b in block.values()} == {5}
    names["T1"][consensus._br] = {"amount": 60.0, "as_of": "2026-09-30"}
    got = consensus.build_all(names, date(2026, 12, 22))["blocks"]["T1"]["ord"]
    assert (got["lv"], got["m12"], got["m6"]) == (4, 60.0, 30.0)


# --- guards for fixes that had no test ---------------------------------------------------------------------------


def test_restated_year_check_fires_only_beyond_ten_percent():
    rng = random.Random(7)
    ends = ["2025-03-31", "2025-06-30", "2025-09-30", "2025-12-31", "2026-03-31"]
    for _ in range(300):
        values = [rng.uniform(50, 150) for _ in ends]
        factor = rng.uniform(0.5, 2)
        if abs(abs(1 / factor - 1) - 0.1) < 1e-6:
            continue
        rows = list(zip(ends, values))
        assert gu._fy_bad(rows, [("2025-12-31", sum(values[:4]) * factor)]) == (abs(1 / factor - 1) > 0.1)
        assert not gu._fy_bad(rows, [("2024-12-31", 1.0)])


def test_backlog_growth_needs_backlog_of_three_percent_of_revenue():
    spans = [("2025-01-01", "2025-03-31"), ("2025-04-01", "2025-06-30"), ("2025-07-01", "2025-09-30"), ("2025-10-01", "2025-12-31"), ("2026-01-01", "2026-03-31"), ("2026-04-01", "2026-06-30"), ("2026-07-01", "2026-09-30")]
    revenue = [fact(a, b, 100.0, days_back(b, -35)) for a, b in spans]
    rng = random.Random(13)
    for share in [0.001, 0.029, 0.0301, 0.5, 3.0] + [rng.uniform(0.001, 0.06) for _ in range(40)]:
        backlog = [fact(None, "2025-09-30", 400 * share / 6, "2025-11-01"), fact(None, "2026-09-30", 400 * share, "2026-11-01")]
        facts = {"facts": {"us-gaap": {"Revenues": {"units": {"USD": revenue}}, "RevenueRemainingPerformanceObligation": {"units": {"USD": backlog}}}}}
        growth = top.sec_fundamentals("X", 1, facts)["rpo_yoy"]
        assert growth is None if share < 0.03 else growth == pytest.approx(5)


def test_a_cut_off_sec_body_is_fetched_again(tmp_path, monkeypatch):
    class Response(io.BytesIO):
        headers = {}
        length = 0

        def getcode(self):
            return 200

    monkeypatch.setattr(sec, "CACHE", tmp_path)
    monkeypatch.setattr(sec, "assert_scratch", lambda path: path)
    monkeypatch.setattr(sec, "LIMITER", SimpleNamespace(wait=lambda: 0))
    monkeypatch.setattr(sec, "declared_agent", lambda: "x")
    monkeypatch.setattr(sec.time, "sleep", lambda seconds: None)
    for missing in (1, 5, 900):
        short = Response(b'{"a":')
        short.length = missing
        answers = [short, Response(b'{"a":1}')]
        monkeypatch.setattr(sec, "_OPENER", SimpleNamespace(open=lambda *a, **k: answers.pop(0)))
        assert sec.source_get("https://www.sec.gov/files/company_tickers.json", a=0)[0] == b'{"a":1}'
