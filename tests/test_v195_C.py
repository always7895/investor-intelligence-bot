"""v19.5.0, owner C: universe evaluation defects found on the 2026-12-22 production data."""
import random
import sys
from datetime import date, timedelta
from pathlib import Path
from types import SimpleNamespace

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import bottleneck_top20_v3 as top
import build_price_shards as shards
import core_primitives as cp
import dynamic_pool as dp
import global_universe as gu

DAY = date(2026, 12, 22)
CFG = dp.load_config()
QUARTERS = ["2025-06-30", "2025-09-30", "2025-12-31", "2026-03-31", "2026-06-30", "2026-09-30"]


def series(ccy="TWD", **metrics):
    return {key: [{"asOfDate": day, "currencyCode": ccy, "reportedValue": {"raw": value}} for day, value in rows] for key, rows in metrics.items()}


def quarters(*values):
    return [(day, value) for day, value in zip(QUARTERS, values) if value is not None]


def inputs(**over):
    bars = [[20261201 + i, 50.0, 50.0, 1e6] for i in range(10)]
    return SimpleNamespace(**{"cfg": CFG, "limits": {}, "fx_rates": {"USD": 1.0, "TWD": 0.03}, "bars": lambda symbol: bars, **over})


def evaluate(symbol, rows, **over):
    metrics = {}
    return gu.evaluate_global_symbol(symbol, rows, DAY, inputs(**over), m_out=metrics), metrics


def sessions(end, n):
    days = []
    while len(days) < n:
        if end.weekday() < 5:
            days.append(end)
        end -= timedelta(days=1)
    return days[::-1]


def view(file_rows, pit_rows, asof="2026-12-22"):
    conn = gu.connect()
    gu.upsert_prices(conn, [{"symbol": "5475.TWO", "trade_date": day.isoformat(), "close": close, "volume": 5e6, "ccy": ccy} for day, close, ccy in pit_rows])
    bars = shards.SortedBars([[int(f"{day:%Y%m%d}"), close, close, 5e6] for day, close in file_rows])
    return gu._av(SimpleNamespace(bars=lambda symbol: bars), conn, asof, {}), bars


def test_stale_bar_file_is_extended_with_newer_pit_closes():
    rng = random.Random(195)
    for _ in range(30):
        days = sessions(DAY, 280)
        cut = rng.randrange(240, 270)
        close = [100.0]
        for _ in days[1:]:
            close.append(close[-1] * rng.uniform(0.92, 1.08))
        av, bars = view(list(zip(days[:cut], close)), [(d, c, "TWD") for d, c in zip(days, close)][200:])
        merged = av.bars("5475.TWO")
        assert [b[0] for b in merged] == [int(f"{d:%Y%m%d}") for d in days] and [b[1] for b in merged] == close
        assert dp.liquidity(bars, DAY, CFG)["price_ok"] is not True and dp.liquidity(merged, DAY, CFG)["price_ok"] is True
        # Point in time: a replay of an earlier day never sees a later close.
        asof = days[cut + 2]
        assert view(list(zip(days[:cut], close)), [(d, c, "TWD") for d, c in zip(days, close)][200:], asof.isoformat())[0].bars("5475.TWO")[-1][0] == int(f"{asof:%Y%m%d}")


@pytest.mark.parametrize("case", ["split", "currency", "scale", "gap"])
def test_bar_file_is_kept_alone_when_the_two_sources_do_not_join(case):
    days = sessions(DAY, 280)
    pit = [[d, 100.0, "GBp"] for d in days[250:]]
    for row in pit[10:]:
        if case == "split":
            row[1] = 20.0
        if case == "currency":
            row[2] = "GBP"
    if case == "scale":
        for row in pit:
            row[1] = 1.0
    if case == "gap":
        pit = pit[12:]
    av, bars = view([(d, 100.0) for d in days[:255]], pit)
    assert list(av.bars("5475.TWO")) == list(bars)


def walk(*parts):
    """Bars up to DAY from (sessions, daily move) parts; the moves alternate up and down, a single session goes up."""
    closes = [100.0]
    for count, move in parts:
        for i in range(count):
            closes.append(closes[-1] * (1 + (move if i % 2 == 0 else -move)))
    days = sessions(DAY, len(closes))
    return [[int(f"{day:%Y%m%d}"), close, close, 1e6] for day, close in zip(days, closes)]


@pytest.mark.parametrize("held,parts", [
    (True, [(60, .012), (1, .20), (15, .001)]),             # a bid, three weeks ago
    (True, [(60, .012), (1, .20), (190, .001)]),            # an authority that takes its time
    (False, [(60, .012), (1, .20), (14, .001)]),            # too early to tell
    (False, [(60, .012), (1, .20), (40, .012)]),            # good news: it goes on moving
    (False, [(60, .012), (1, .20), (20, .001), (1, -.05), (3, .001)]),  # the bid fell through
    (False, [(60, .012), (1, -.20), (20, .001)]),           # a fall is no bid
    (False, [(60, .002), (1, .20), (20, .001)]),            # a stock that never moves
    (False, [(76, .012)]),
])
def test_a_price_held_by_a_takeover_bid_keeps_a_foreign_stock_out(held, parts):
    """Capital Power jumped 19.7 % on 2026-12-03 and has stood 2 % under the bid since; no free source would have told the pool."""
    bars = walk(*parts)
    assert gu.offer_holds(bars, bars[-1][0]) is held
    rows = series(quarterlyTotalRevenue=quarters(5e9, 5e9, 5e9, 8e9, 9e9, 1e10), quarterlyGrossProfit=quarters(2e9, 2e9, 2e9, 4e9, 4.5e9, 5e9))
    assert (evaluate("2059.TW", rows, bars=lambda symbol: bars)[0]["exit_reason"] == "DEAL_PENDING_TARGET") is held


def test_annual_report_quarter_gets_the_annual_filing_deadline():
    fresh = lambda day, due: gu.statutory_freshness(["2026-06-30", "2026-09-30"], "TW", day, annual_age=273 if due else None)
    assert fresh("2027-03-31", True)[0] == 1.0 and fresh("2027-04-10", True)[2] == 10
    assert fresh("2027-03-31", False)[2] == 31
    rows = series(quarterlyTotalRevenue=quarters(100, 110, 120, 130, 160, 170), annualTotalRevenue=[("2024-12-31", 380), ("2025-12-31", 430)])
    metrics = {}
    assert gu.evaluate_global_symbol("2059.TW", rows, date(2027, 3, 31), inputs(), m_out=metrics)["freshness"] == 1.0


def fact(start, end, value, filed, form="10-Q"):
    return {"start": start, "end": end, "val": value, "filed": filed, "form": form}


def test_proxy_statement_facts_never_replace_the_annual_report():
    rows = [fact("2025-01-01", "2025-12-31", -196539000, "2026-02-26", "10-K"), fact("2025-01-01", "2025-12-31", -196539, "2026-04-29", "DEF 14A")]
    facts = {"cik": 1, "facts": {"us-gaap": {"NetIncomeLoss": {"units": {"USD": rows}}}}}
    kept = gu.pit_facts_for(facts, "2026-12-22", [("us-gaap", "NetIncomeLoss")])["facts"]["us-gaap"]["NetIncomeLoss"]["units"]["USD"]
    assert [r["form"] for r in kept] == ["10-K"]


SPANS = [("2025-01-01", "2025-03-31"), ("2025-04-01", "2025-06-30"), ("2025-07-01", "2025-09-30"), ("2025-10-01", "2025-12-31"), ("2026-01-01", "2026-03-31"), ("2026-04-01", "2026-06-30"), ("2026-07-01", "2026-09-30")]


def usd(**tags):
    filed = lambda end: (date.fromisoformat(end) + timedelta(days=35)).isoformat()
    return {"facts": {"us-gaap": {tag: {"units": {"USD": [fact(*span, value, filed(span[1])) for span, value in zip(SPANS, values) if value]}} for tag, values in tags.items()}}}


def test_net_revenue_wins_over_revenue_before_excise_tax():
    net = [32.3, 33.5, 36.3, 44.5, 45.2, 53.0, 63.5]
    facts = usd(RevenueFromContractWithCustomerExcludingAssessedTax=net, RevenueFromContractWithCustomerIncludingAssessedTax=[v * 1.32 for v in net])
    assert top._quarter_series(facts, cp.REVENUE_TAGS)[0].endswith("ExcludingAssessedTax")
    # A net tag that covers only a small part of sales is not the company's revenue.
    facts = usd(RevenueFromContractWithCustomerExcludingAssessedTax=[v / 4 for v in net], RevenueFromContractWithCustomerIncludingAssessedTax=net)
    assert top._quarter_series(facts, cp.REVENUE_TAGS)[0].endswith("IncludingAssessedTax")


def test_a_partial_revenue_line_is_withheld():
    line = [52.9, 60.0, 80.9, 126.6, 126.6, 200.0, 262.8]
    assert top.sec_fundamentals("APLD", 1, usd(RevenueFromContractWithCustomerExcludingAssessedTax=line))["revenue_yoy"] == pytest.approx(262.8 / 80.9 - 1, abs=0.01)
    total = [None, None, 80.9, None, None, None, 341.9]
    assert top.sec_fundamentals("APLD", 1, usd(RevenueFromContractWithCustomerExcludingAssessedTax=line, Revenues=total)) is None


def test_cash_and_debt_fall_back_to_the_combined_tags():
    assert cp.CASH_TAGS[-1][1] == "CashCashEquivalentsRestrictedCashAndRestrictedCashEquivalents"
    assert cp.LTD_TAGS[-1][1] == "LongTermDebtAndCapitalLeaseObligations"
    assert {cp.CASH_TAGS[-1], cp.LTD_TAGS[-1]} <= cp.PIT_CONCEPTS


def test_unit_error_in_the_nine_month_row_does_not_create_a_fourth_quarter():
    rng = random.Random(256)
    for _ in range(200):
        year, share = rng.uniform(1e6, 1e11), rng.uniform(0.3, 0.95)
        scale = rng.choice([1, 1e-3, 1e-6])
        annual = fact("2025-10-01", "2026-09-30", year, "2026-11-20", "10-K")
        nine = fact("2025-10-01", "2026-06-30", year * share * scale, "2026-08-01")
        got = cp.derive_q4_candidates({}, [annual], {("x", "y"): nine}, set(), "USD")
        assert set(got) == ({"2026-09-30"} if scale == 1 else set())


def relief(counts, k, events=()):
    rows = [(day, value) for day, value in zip(QUARTERS[1:], counts)]
    return gu._split_relief("Y", DAY, inputs(split_events=lambda symbol, asof: list(events)), {}, DAY.isoformat(), [], rows, k)


def test_split_relief_leaves_restated_share_counts_alone():
    rng = random.Random(638)
    for _ in range(300):
        ratio = rng.choice([0.05, 0.1, 0.2, 8 / 9, 1.05, 1.3, 2, 5, 10])
        growth = rng.uniform(-0.02, 0.02)
        event = [[20260401, *(ratio, 1)]]
        assert relief([100, 100, 100, 100, 100 * (1 + growth)], growth, event)[0] == growth
        if ratio >= 1.3 or ratio <= 0.2:
            raw = ratio * (1 + growth) - 1
            assert relief([100, 100, 100, 100, 100 * (1 + raw)], raw, event)[0] == pytest.approx(growth)


def test_alternating_share_count_basis_is_compared_like_for_like():
    samsung = [5828.2, 6630.2, 5792.6, 6566.6, 6511.9]
    growth, flag = relief(samsung, samsung[-1] / samsung[0] - 1)
    assert growth == pytest.approx(6511.9 / 6630.2 - 1) and flag == "SHARE_COUNT_DISCONTINUITY"
    # The year-ago row already has the latest basis: nothing to correct.
    assert relief([100, 112, 100, 101, 102], 0.02) == (0.02, None)
    # Steady issuance, one real offering and one buyback stay untouched.
    for counts in ([100, 103, 106, 109, 112], [100, 100, 112, 112, 112], [112, 112, 100, 100, 100]):
        assert relief(counts, counts[-1] / counts[0] - 1) == (counts[-1] / counts[0] - 1, None)


MONTHS = {"2026-10": {"revenue_twd": 124, "revenue_ly_twd": 100}, "2026-11": {"revenue_twd": 136, "revenue_ly_twd": 100}}


def test_taiwan_monthly_bridge_does_not_depend_on_feed_length():
    revenue = [100, 110, 120, 130, 160, 220]
    long, short = (evaluate("3450.TW", series(quarterlyTotalRevenue=quarters(*values)), tw_months={"3450.TW": MONTHS})[1] for values in (revenue, [None, *revenue[1:]]))
    assert long["revenue_yoy"] == short["revenue_yoy"] == pytest.approx(0.7 * 2 / 3 * 0.3 + (1 - 0.7 * 2 / 3) * 1.0)
    assert long["revenue_yoy_prev"] == short["revenue_yoy_prev"] == pytest.approx(1.0)


def test_growth_from_the_annual_bridge_is_labelled_cumulative():
    annual = [("2024-12-31", 81610), ("2025-12-31", 89406)]
    row, _ = evaluate("2344.TW", series(quarterlyTotalRevenue=quarters(21018, None, 26625, 38253, 59843, 82331), annualTotalRevenue=annual))
    assert row["revenue_basis"] == "AUDITED_RESIDUAL_BRIDGE"
    row, _ = evaluate("2344.TW", series(quarterlyTotalRevenue=quarters(21018, 23000, 26625, 38253, 59843, 82331), annualTotalRevenue=annual))
    assert row["revenue_basis"] == "QUARTERLY"


def test_fund_name_is_screened_even_with_a_sector_tag():
    rows = series("TWD", quarterlyTotalRevenue=quarters(100, 110, 120, 130, 160, 220))
    names = {"AAIF.L": {"name": "ABRDN ASIAN INCOME FUND LTD", "sector": "Financial Services", "currency": "TWD"},
             "4393.T": {"name": "Bank of Innovation,Inc.", "sector": "Information & Communication", "currency": "TWD"}}
    assert evaluate("AAIF.L", rows, global_identity=names)[0]["exit_reason"] == "NON_OPERATING_FINANCIAL_SIC"
    assert evaluate("4393.T", rows, global_identity=names)[0]["exit_reason"] != "NON_OPERATING_FINANCIAL_SIC"


def test_rotation_quarter_is_the_one_most_filers_reported():
    record = lambda cik, quarter: {"c": cik, "t": f"T{cik}", "n": "", "s": "3674", "l": "x", "st": "LAYERED", "sc": 50.0, "sb": "FULL", "q": quarter, "y": 0.1, "stale": False}
    ends = ["2026-09-30"] * 95 + ["2025-12-31"] * 86 + ["2026-10-31"] * 16 + ["2026-06-30"] * 31
    macro = {"industries": [{"industry_id": "storage", "strength": 70.0}]}
    got = gu.advance_from_records({i: record(i, end) for i, end in enumerate(ends)}, None, macro, None)
    assert got["industries"]["quarter"] == "2026Q3"


def test_company_specific_falsifiers_come_first():
    audit = gu.build_serenity_audit({}, {}, ["INVENTORY_OUTPACING_REVENUE"], CFG)["falsifiers"]
    assert audit[0].startswith("庫存增速") and audit[1] == "最近兩季任一季營收年增低於 20%"


def test_dual_currency_annual_filer_keeps_its_reporting_currency():
    rows = lambda *values: [fact(f"{y}-01-01", f"{y}-12-31", v, f"{y + 1}-04-20", "20-F") for y, v in zip((2024, 2025), values)]
    pit = {"facts": {"us-gaap": {"Revenues": {"units": {"USD": rows(100, 116.8), "CNY": rows(710, 794.5)}}}}}
    for units in (["USD", "CNY"], ["CNY", "USD"]):
        pit["facts"]["us-gaap"]["Revenues"]["units"] = {u: pit["facts"]["us-gaap"]["Revenues"]["units"][u] for u in units}
        annual = gu.fpi_annual_revenue(pit, cp.REVENUE_TAGS)[1]
        assert annual["2025-12-31"]["unit"] == "CNY"
