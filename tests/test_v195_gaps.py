"""Date limits that no audit owner had taken over (found by the time-travel test of owner TB)."""
import json
import random
import threading
import types
import urllib.error
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

import pytest

import core_primitives as cp
import dynamic_pool as dp
import global_universe as gu
import public_options_provider_gate as gate
import v342_sec_seal as seal


# market, period ends, the last lawful day of the next report, days from the last annual period to the newest period
LAWFUL = [
    ("TW", ["2026-06-30", "2026-09-30"], "2027-03-31", 273),
    ("KR", ["2026-06-30", "2026-09-30"], "2027-03-31", 273),
    ("CN", ["2026-06-30", "2026-09-30"], "2027-04-30", 273),
    ("CN", ["2026-09-30", "2026-12-31", "2027-03-31"], "2027-08-29", 90),
    ("UK", ["2025-06-30", "2025-12-31", "2026-06-30"], "2027-04-30", 181),
    ("DE", ["2025-06-30", "2025-12-31", "2026-06-30"], "2027-04-30", 181),
    ("HK", ["2025-06-30", "2025-12-31", "2026-06-30"], "2027-03-31", 181),
    ("UK", ["2025-12-31", "2026-06-30", "2026-12-31"], "2027-09-30", 0),
    ("UK", ["2026-12-31", "2027-06-30", "2027-12-31"], "2028-09-30", 0),
]


@pytest.mark.parametrize("market, ends, day, age", LAWFUL)
def test_nobody_decays_before_the_lawful_filing_day_and_everybody_after_it(market, ends, day, age):
    fresh = lambda shift: gu.statutory_freshness(ends, market, date.fromisoformat(day) + timedelta(shift), annual_age=age)[0]
    assert fresh(0) == 1.0
    assert fresh(35) < 1.0  # at most a month of slack


def test_the_longer_limit_is_only_for_a_report_that_is_the_annual_one():
    for market in ("TW", "KR", "CN", "JP", "SE"):
        assert gu.statutory_freshness(["2026-03-31", "2026-06-30"], market, "2026-12-15", annual_age=181)[0] < 1.0
        assert gu.statutory_freshness(["2026-06-30", "2026-09-30"], market, "2027-03-15", annual_age=None)[0] < 1.0
    ages = [gu.statutory_freshness(["2026-06-30", "2026-09-30"], "CN", date(2027, 4, 1) + timedelta(i), annual_age=273)[0] for i in range(120)]
    assert ages == sorted(ages, reverse=True)


def chart(last, null_newest):
    import json
    from datetime import datetime, time, timezone

    days, day = [], last
    while len(days) < 70:
        if day.weekday() < 5:
            days.insert(0, day)
        day -= timedelta(1)
    closes = [100 + i % 3 for i in range(len(days))]
    if null_newest:
        closes[-1] = None
    stamps = [int(datetime.combine(d, time(15), timezone.utc).timestamp()) for d in days]
    meta = {"symbol": "AAPL", "currency": "USD", "instrumentType": "EQUITY", "dataGranularity": "1d"}
    result = [{"meta": meta, "timestamp": stamps, "indicators": {"adjclose": [{"adjclose": closes}]}}]
    return json.dumps({"chart": {"result": result, "error": None}}).encode()


def test_volatility_survives_a_long_weekend_even_when_the_newest_close_is_still_missing():
    url = "https://query1.finance.yahoo.com/v8/finance/chart/AAPL?range=1y"
    read = lambda last, today, null: gate.from_yahoo_chart(chart(last, null), "AAPL", "USD", today, url)
    # 2026-12-24 is the last session before Christmas; Monday the 28th is the next one
    assert read(date(2026, 12, 24), date(2026, 12, 28), True) is not None
    assert read(date(2026, 12, 24), date(2026, 12, 29), True) is not None
    assert read(date(2026, 12, 14), date(2026, 12, 28), False) is None  # two weeks old is not current


def test_taiwan_option_day_survives_the_lunar_new_year_closure():
    assert (date(2027, 2, 11) - date(2027, 1, 30)).days <= seal.TAIFEX_MAX_AGE_DAYS <= 14


def test_an_8k_headline_never_comes_from_another_filing_of_the_same_day(tmp_path):
    """IESC filed an 8-K (items 5.02, 9.01) and an 8-K/A (item 9.01) on 2026-12-17; the amendment is not a second change of officers."""
    from datetime import datetime, timezone

    link = lambda number: f"https://www.sec.gov/Archives/edgar/data/1048268/{number}/doc.htm"
    records = {"IESC": {"k8": [["2026-12-17", "5.02", "1048268/000104826826000219/doc.htm"]]}}
    event = lambda number, form: {"symbol": "IESC", "published_on": "2026-12-17", "source_url": link(number), "form": form}
    raw = [event("000104826826000219", "8-K"), event("000104826826000217", "8-K/A")]
    rows = seal.classify_filing_events(tmp_path, raw, datetime(2026, 12, 23, 9, tzinfo=timezone.utc), f_recs=records)
    assert [r[2] for r in rows] == ["8-K 項目 5.02｜董事或高管異動", "SEC 8-K/A 重大事項公開申報"]


def test_rotation_quarter_never_goes_back_in_a_reporting_season():
    """Late October 2026: filers are split between the two newest quarters, and 87 yearly filers at 2025Q4 would win the count."""
    record = lambda i, end: {"c": i, "t": f"T{i}", "n": "", "s": "3674", "l": "x", "st": "LAYERED", "sc": 50.0, "sb": "FULL", "q": end, "y": 0.1, "stale": False}
    macro = {"industries": [{"industry_id": "storage", "strength": 70.0}]}
    quarter = lambda ends, prev: gu.advance_from_records({i: record(i, e) for i, e in enumerate(ends)}, prev, macro, None)
    before = quarter(["2026-06-30"] * 130 + ["2025-12-31"] * 87, None)
    assert before["industries"]["quarter"] == "2026Q2"
    split = ["2026-09-30"] * 70 + ["2026-06-30"] * 65 + ["2025-12-31"] * 87
    assert quarter(split, before)["industries"]["quarter"] == "2026Q2"
    assert quarter(["2026-09-30"] * 140 + ["2025-12-31"] * 87, before)["industries"]["quarter"] == "2026Q3"


def test_old_13f_and_a_blocked_sec_are_visible_in_the_run_log(tmp_path):
    import company_profile
    import v342_cycle

    v342_cycle.refresh_step_log(tmp_path, b"B32_STEP leopold_13f DEGRADED_OPTIONAL ORIGINAL_13F_LATEST_QUARTER_STALE\nSTEP leopold_13f exit=0 seconds=0\n")
    lines = [x.split("\t")[1:] for x in (tmp_path / "data/v342-publication/run.log").read_text("utf-8").splitlines()]
    assert ["refresh", "leopold_13f_degraded", "ORIGINAL_13F_LATEST_QUARTER_STALE"] in lines and len(lines) == 2
    state = tmp_path / company_profile.STORE / "state.json"
    state.parent.mkdir(parents=True)
    import json

    for errors, blocked in ((["HTTPError", "HTTPError"], True), (["HTTPError", None], False), ([], False)):
        rows = {f"C{i}": {"checked": "2026-12-24", **({"error": e} if e else {})} for i, e in enumerate(errors)}
        state.write_text(json.dumps({"day": "2026-12-24", "rows": {**rows, "OLD": {"checked": "2026-12-20", "error": "HTTPError"}}}))
        assert company_profile.refused(tmp_path) is blocked


def test_a_narrower_yahoo_revenue_line_is_no_mismatch_when_growth_agrees():
    """NIO: Yahoo has vehicle sales only (76.9B CNY against 87.5B filed), growing like the filed total."""
    from types import SimpleNamespace

    rows = lambda values: [{"asOfDate": d, "currencyCode": "USD", "reportedValue": {"raw": float(v)}} for d, v in values]
    ends = ("2025-03-31", "2025-06-30", "2025-09-30", "2025-12-31", "2026-03-31", "2026-06-30")

    def overlay(yahoo_2024, filed_growth, yahoo_2025=7_688_000_000):
        yahoo = {"quarterlyTotalRevenue": rows(zip(ends, (12e8, 19e8, 21e8, 24.88e8, 25e8, 34e8))),
                 "annualTotalRevenue": rows([("2024-12-31", yahoo_2024), ("2025-12-31", yahoo_2025)])}
        inp = SimpleNamespace(cfg=dp.load_config(), nonsec_symbols={"NIO": yahoo}, fx_rates={"USD": 1.0}, limits={}, bars=lambda s: [],
                              global_identity={}, tw_rows=[], nonsec_fetched={}, nonus_bases_full={}, filings={})
        filed = {"quarter_end": "2025-12-31", "basis_period": "FPI_ANNUAL", "revenue_ttm": 8.7488e9, "revenue_ttm_usd": 8.7488e9,
                 "unit": "USD", "revenue_yoy": filed_growth, "revenue_yoy_prev": None}
        got = gu.fpi_overlay("NIO", filed, date(2026, 12, 22), inp)
        return None if got is None else bool(got.get("mismatch"))

    assert overlay(5.8234e9, 0.331) is False           # +32.0% against +33.1%: a narrower line of the same business
    assert overlay(5.8234e9, 0.60) is True             # growth disagrees: another company or another unit
    assert overlay(5.8234e9, None) is True             # nothing to compare


def test_an_exchange_needs_a_financial_word_not_only_the_shape():
    import serenity_archetypes as sa

    shape = {"revenue_ttm": 1e9, "operating_margin": 0.3, "gross_margin": None}
    name = lambda sector, industry: sa.classify_archetype("X", None, f"{sector} {industry}", {**shape, "sector": sector, "industry": industry})
    key = next(k for k, v in name("Financial Services", "Capital Markets").items() if v == "FINANCIAL_EXCHANGE_INFRA")
    assert name("", "")[key] != "FINANCIAL_EXCHANGE_INFRA"
    assert name("Healthcare", "Medical Care Facilities")[key] != "FINANCIAL_EXCHANGE_INFRA"


def test_a_real_fourth_quarter_after_a_tiny_nine_months_is_kept():
    slip = cp.unit_slip
    assert slip(2_974_600, 4_032_966_000) and slip(73_507_000, 103_536_000_000)  # PLXS and TYGO, as filed
    assert not slip(119_000, 85_209_000) and not slip(60_000, 34_264_000)         # FDMT and DTIL, as filed
    rng = random.Random(5)
    for _ in range(2000):
        year, share = rng.uniform(1e6, 1e11), rng.uniform(.55, .95)
        assert slip(year * share / 1e3, year) and slip(year * share / 1e6, year) and not slip(year * share, year)


def test_a_proxy_statement_counts_only_where_no_report_has_the_period():
    row = lambda form, value, filed: {"start": "2025-07-01", "end": "2026-06-30", "val": value, "filed": filed, "form": form}
    facts = lambda *rows: {"cik": 1, "facts": {"us-gaap": {"NetIncomeLoss": {"units": {"USD": list(rows)}}}}}
    values = lambda f, day="2026-12-22": [r["val"] for r in gu.pit_facts_for(f, day, [("us-gaap", "NetIncomeLoss")])["facts"].get("us-gaap", {}).get("NetIncomeLoss", {"units": {"USD": []}})["units"]["USD"]]
    assert values(facts(row("DEF 14A", 601, "2026-09-30"))) == [601]
    assert values(facts(row("DEF 14A", 601, "2026-09-30"), row("10-K", 598, "2026-08-10"))) == [598]
    assert values(facts(row("DEF 14A", 601, "2026-09-30")), "2026-09-01") == []


def test_a_tax_inclusive_series_wins_when_it_is_the_only_recent_one():
    import bottleneck_top20_v3 as top

    quarter = lambda start, end, value, filed: {"start": start, "end": end, "val": value, "filed": filed, "form": "10-Q"}
    ends = [("2025-07-01", "2025-09-30"), ("2025-10-01", "2025-12-31"), ("2026-01-01", "2026-03-31"), ("2026-04-01", "2026-06-30"), ("2026-07-01", "2026-09-30")]
    late = [quarter(a, b, 150e6 + i * 20e6, b) for i, (a, b) in enumerate(ends)]
    tags = {"RevenueFromContractWithCustomerIncludingAssessedTax": {"units": {"USD": late}}, "Revenues": {"units": {"USD": [dict(r, val=r["val"] * .97) for r in late[:4]]}}}
    name, series = top._quarter_series({"facts": {"us-gaap": tags}}, cp.REVENUE_TAGS)
    assert max(series) == "2026-09-30" and "Including" in name
    tags["Revenues"]["units"]["USD"] = [dict(r, val=r["val"] * .8) for r in late]
    assert "Including" not in top._quarter_series({"facts": {"us-gaap": tags}}, cp.REVENUE_TAGS)[0]


def test_cumulative_growth_is_labelled_and_a_single_quarter_is_not():
    """Samsung: only the previous quarter's growth is bridged, the shown one is a real quarter. Winbond: the shown one is year to date."""
    import sys as _sys

    _sys.path.insert(0, str(Path(__file__).resolve().parent))
    import test_v195_C as c

    annual = [("2024-12-31", 81610), ("2025-12-31", 89406)]
    q = lambda *v: c.series(quarterlyTotalRevenue=c.quarters(*v), annualTotalRevenue=annual)
    assert c.evaluate("2344.TW", q(21018, None, 26625, 38253, 59843, 82331))[0]["yoy_basis"] == "YTD"
    assert c.evaluate("2344.TW", q(21018, 23000, 26625, 38253, 59843, 82331))[0]["yoy_basis"] is None


def test_a_quarterly_report_cannot_replace_the_year_by_a_mistagged_quarter():
    """Comfort Systems tagged the first quarter of 2025 with the dates of the whole year in its 10-Q of 2026-04-23."""
    import bottleneck_top20_v3 as top

    row = lambda start, end, value, form, filed: {"start": start, "end": end, "val": value, "form": form, "filed": filed}
    q = [("2025-01-01", "2025-03-31", 1831, "2025-04-24"), ("2025-04-01", "2025-06-30", 2173, "2025-07-24"), ("2025-07-01", "2025-09-30", 2451, "2025-10-23"),
         ("2026-01-01", "2026-03-31", 2865, "2026-04-23"), ("2026-04-01", "2026-06-30", 3266, "2026-07-23"), ("2026-07-01", "2026-09-30", 3766, "2026-10-22")]
    rows = [row(a, b, v * 1e6, "10-Q", f) for a, b, v, f in q] + [row("2025-01-01", "2025-09-30", 6455e6, "10-Q", "2025-10-23"), row("2025-01-01", "2025-12-31", 9101e6, "10-K", "2026-02-19")]
    ttm = lambda extra: cp.ttm_sum(top._quarter_series({"facts": {"us-gaap": {"Revenues": {"units": {"USD": rows + extra}}}}}, cp.REVENUE_TAGS)[1])
    right = (9101 - 6455 + 2865 + 3266 + 3766) * 1e6
    assert ttm([]) == right == ttm([row("2025-01-01", "2025-12-31", 1831e6, "10-Q", "2026-04-23")])
    recast = 7500e6  # a real recast after a sale of a division stays the newest truth
    assert ttm([row("2025-01-01", "2025-12-31", recast, "10-Q", "2026-04-23")]) == right - 9101e6 + recast


def test_no_estimate_carries_on_a_year_that_contradicts_the_newest_quarter():
    import revenue_consensus_quarterly as li

    cohorts = {k: {} for k in ("growth", "layers")}
    name = "FIX"
    inp = lambda year, quarter: {"annual": {"end": "2025-12-31", "revenue": year, "prior": 7027.0}, "pool_yoy": quarter, "rev_ccy": "USD"}
    import pytest as _p

    with _p.MonkeyPatch.context() as mp:
        mp.setattr(li, "_d", lambda *a: (None, None))
        assert li.peer_estimate(name, inp(1831.0, .537), _Any()) is None
        assert li.peer_estimate(name, inp(9101.0, .537), _Any())["g"] == 29.5
        assert li.peer_estimate(name, inp(5000.0, -.31), _Any())["g"] < 0


class _Any(dict):
    def __missing__(self, key):
        return {}


def test_held_growth_behind_the_price_estimate_is_the_order_estimate_too():
    import card_extras as x

    held = {"rev": {"lv": None, "reason": "不外推：年增過高或屬週期性"}, "ord": {"lv": 4, "m12": 9e8, "ccy": "USD"}, "pg": ["B", 87.5, None, None], "ph": ["CAP", 87.5]}
    row = x.estimates(held, 1e10, None)  # Micron: a contract liability is a floor and says nothing about growth
    assert (row["p12"], row["o12"], row["oB"], "o12R" in row) == (87.5, 87.5, "V", False)
    row = x.estimates({k: v for k, v in held.items() if k != "ph"}, 1e10, None)
    assert row["o12"] is None and row["o12R"]


def test_a_yearly_sec_filer_is_estimated_from_its_newer_quarters(tmp_path):
    """ASML: EUR 37.8B "for the next 12 months" stood beside EUR 39.5B of the last four quarters."""
    import revenue_consensus_quarterly as li

    year = lambda y, v: {"start": f"{y}-01-01", "end": f"{y}-12-31", "val": v, "form": "20-F", "filed": f"{y + 1}-02-10"}
    facts = {"facts": {"us-gaap": {"Revenues": {"units": {"EUR": [year(2024, 28e9), year(2025, 32.7e9)]}}, "Assets": {"units": {"EUR": [{"end": "2025-12-31", "val": 5e10, "form": "20-F", "filed": "2026-02-10"}]}}}}}
    ends = ["2025-06-30", "2025-09-30", "2025-12-31", "2026-03-31", "2026-06-30", "2026-09-30"]
    rows = lambda values, currency="EUR": {"quarterlyTotalRevenue": [{"asOfDate": d, "currencyCode": currency, "reportedValue": {"raw": v}} for d, v in zip(ends[-len(values):], values)]}
    (tmp_path / "facts.json").write_text(json.dumps(facts))
    now = datetime(2026, 12, 23, tzinfo=timezone.utc)
    inputs = lambda fund: li.build_inputs({"universe": [{"ticker": "ASML"}], "rows": []}, tmp_path, now, {}, {"ASML": fund}, index={"ASML": ("0000937966", tmp_path / "facts.json")}, tw={}, parents={})["ASML"]
    base = lambda got: li._base(got, now.date())[0]
    filed = {"end": "2025-12-31", "revenue": 32.7e9, "prior": 28e9}
    assert inputs(None)["annual"] == filed and base(inputs(None)) is None  # nothing newer: the filed year, too old for a forecast
    assert sum(base(inputs(rows([7.7e9, 7.5e9, 9.7e9, 9.8e9, 10e9, 10e9])))) == 39.5e9
    assert inputs(rows([9.8e9, 10e9, 10e9]))["annual"] == filed  # three quarters are no year
    old = rows([7.7e9, 7.5e9, 7.5e9, 9.7e9])
    for row, end in zip(old["quarterlyTotalRevenue"], ["2025-03-31", *ends[:3]]):
        row["asOfDate"] = end
    assert inputs(old)["annual"] == filed and "quarters" not in inputs(old)  # the same year: the filing counts


def test_strikes_from_before_a_split_are_no_proposal():
    import public_options_provider_gate as gate

    row = lambda strike, price: {"strike": strike, "bid": price * .98, "ask": price * 1.02, "oi": 500, "iv": None}
    calls = gate.calculate_side([row(95., 2.), row(2730., .8)], 86.34, 24, None)
    assert [r["strike"] for r in calls["computed"]] == [95.]
    puts = gate.calculate_side([row(80., 2.), row(20., .3)], 86.34, 24, None, put=True)
    assert [r["strike"] for r in puts["computed"]] == [80.]


def test_a_headline_with_advice_is_not_an_event():
    import company_news as news

    rows = {"1": ["2026-12-23T08:00:00Z", "2027年股票買什麼？外媒精選10檔值得買進", "自由時報", "https://a/1"], "2330.TW": ["2026-12-23T08:00:00Z", "台積電宣布在熊本擴產", "中央社", "https://a/2"],
            "2": ["2026-12-23T08:00:00Z", "3 Stocks to Buy Now", "Wire", "https://a/3"]}
    assert set(news.event_rows({"news": rows}, [{"cik": 1, "tickers": ["AVGO"]}, {"cik": 2, "tickers": ["MU"]}])) == {"2330.TW"}


def test_the_quarter_before_is_compared_with_a_quarter_not_with_a_half_year():
    """Samsung: +126.9% beside +98.7% of the whole half-year looked like an acceleration of 28 points; the real second quarter was +130%.
    The estimate is the middle of the half-year growth and of the quarter against last year's average quarter."""
    ends = ["2025-09-30", "2025-12-31", "2026-03-31", "2026-06-30", "2026-09-30"]
    quarters = [86.06, 93.84, 133.87, 171.5, 195.25]
    newest, before, fault = gu._five_q_annual_bridge(list(zip(ends, quarters)), [("2024-12-31", 300.9), ("2025-12-31", 333.61)])
    assert fault is None and round(newest, 3) == 1.269
    half = 333.61 - 86.06 - 93.84
    assert round(before, 4) == round(((133.87 + 171.5) / half + 171.5 / (half / 2)) / 2 - 1, 4) and .987 < before < 1.23
    # fiscal year ending with the newest quarter: three unknown quarters
    newest, before, fault = gu._five_q_annual_bridge(list(zip(ends, quarters)), [("2025-09-30", 300.0), ("2026-09-30", sum(quarters[1:]))])
    assert fault is None and round(before, 4) == round(((93.84 + 133.87 + 171.5) / (300.0 - 86.06) + 171.5 / ((300.0 - 86.06) / 3)) / 2 - 1, 4)
    rng = random.Random(195)
    for _ in range(300):  # a company that grows by one rate every year shows that rate, whatever its season-free level
        g, level = rng.uniform(.05, 1.5), rng.uniform(1, 1e6)
        old, new = [level] * 4, [level * (1 + g)] * 4
        rows = [*zip(ends[:2], old[2:]), *zip(ends[2:], new[:3])]
        newest, before, fault = gu._five_q_annual_bridge(rows, [("2025-12-31", sum(old))])
        assert fault is None and abs(newest - g) < 1e-9 and abs(before - g) < 1e-9


def test_a_destroyed_input_file_keeps_the_last_pool(tmp_path):
    for name in ("sec_universe", "sec_filings"):
        for content, stops in ((b"\0" * 4096, True), (None, False)):
            root = tmp_path / f"{name}{stops}"
            (root / "data/cache" / name).mkdir(parents=True)
            if content:
                (root / "data/cache" / name / "latest.json").write_bytes(content)
            with pytest.MonkeyPatch.context() as mp:
                mp.setattr(dp.Inputs, "trading_days", lambda self: ["2026-12-23"])
                mp.setattr(dp, "run_days", lambda *a: ["ran"])
                mp.setattr(dp, "deal_review", lambda *a: "")
                now = datetime(2026, 12, 24, 3, tzinfo=timezone.utc)
                if stops:
                    with pytest.raises(Exception, match="POOL_INPUT_DAMAGED:" + name):
                        dp._seal_job(root, now, None)
                else:
                    assert dp._seal_job(root, now, None) == "ran"


def test_a_form_15_of_another_security_does_not_delist_a_company_that_trades():
    bars = lambda volume: lambda: [[20260301 + n, 30.0, 30.0, volume] for n in range(20)]
    killers = lambda volume, form="15-12G": dp._live_kl({"kl": [["DELISTING_OR_DEREGISTRATION", "2026-01-20", form]]}, bars(volume), 20261222)["kl"]
    assert killers(1e6) == [] and len(killers(1e4)) == 1  # 30m USD a day; 0.3m USD a day is an over-the-counter remainder
    assert killers(1e4, "25-NSE") == []


def test_the_margin_percentile_has_no_step():
    import serenity_archetypes as sa

    pct = lambda gm: sa._DERIVED["_gm_pct"]({"gross_margin": gm, "gm_history": [.12, .125, .13, .1371, .149]}, {})
    steps = [pct(.10 + n * 1e-4) for n in range(1000)]
    assert max(abs(a - b) for a, b in zip(steps, steps[1:])) < .03 and steps[0] < .1 and steps[-1] > .9


def test_a_value_seen_later_than_the_day_is_not_used():
    con = gu.sqlite3.connect(":memory:")
    con.execute("CREATE TABLE fundamentals_pit(symbol TEXT NOT NULL, metric TEXT NOT NULL, period_end TEXT NOT NULL, filed_date TEXT NOT NULL, observed_at_utc TEXT NOT NULL DEFAULT '', value REAL NOT NULL, ccy TEXT, tier INTEGER, source_id TEXT NOT NULL, PRIMARY KEY(symbol, metric, period_end, filed_date, observed_at_utc, source_id)) WITHOUT ROWID")
    con.execute("INSERT INTO fundamentals_pit VALUES('005930.KS','quarterlyTotalRevenue','2026-09-30','2026-11-29','2026-12-16T03:20:02Z',1.0,'KRW',1,'x')")
    seen = lambda day: bool([r for r in gu.pit_rows(con, day, ["005930.KS"])])
    assert not seen("2026-12-10") and seen("2026-12-17")


def test_total_revenue_is_profit_plus_cost_when_the_provider_leaves_it_out():
    import build_price_shards as shards

    days = ["2024-12-31", "2025-12-31"]
    answer = lambda **rows: json.dumps({"timeseries": {"result": [{k: [{"asOfDate": d, "currencyCode": "DKK", "reportedValue": {"raw": v}} for d, v in zip(days, values)]} for k, values in rows.items()]}}).encode()
    total = lambda **rows: [r["reportedValue"]["raw"] for r in shards.parse(answer(**rows))["annualTotalRevenue"]]
    gross = {"annualOperatingRevenue": [650e9, 729e9]}
    split = {"annualGrossProfit": [246e9, 250e9], "annualCostOfRevenue": [44e9, 59e9]}
    assert total(**gross, **split) == [290e9, 309e9]
    assert total(**gross, **split, annualTotalRevenue=[1e9, 2e9]) == [1e9, 2e9]
    assert total(**gross) == total(**gross, annualGrossProfit=[246e9, 250e9]) == [650e9, 729e9]  # no split, or half of it: one basis for all years


# ---- second review before the release

def test_a_share_ratio_from_two_units_never_multiplies_an_estimate():
    import revenue_consensus_quarterly as li

    ratio = lambda basic, diluted: li._v({li._av: {"basic_now": basic, li._bx: diluted}})[2]
    assert ratio(29_278_401, 32_800) == 1.0 and ratio(1.86e9, 19.2e9) == 1.0  # Nova: shares against thousands; Alibaba: ADS against ordinary shares
    assert ratio(100., 103.) == 100 / 103 and ratio(None, 5.) == 1.0


def test_the_card_figures_ignore_a_mistagged_year_too():
    import revenue_consensus_quarterly as li

    row = lambda start, end, value, form, filed: {"start": start, "end": end, "val": value, "form": form, "filed": filed}
    rows = [row("2024-01-01", "2024-12-31", 7027e6, "10-K", "2025-02-20"), row("2025-01-01", "2025-12-31", 9101e6, "10-K", "2026-02-19"), row("2025-01-01", "2025-12-31", 1831e6, "10-Q", "2026-04-23")]
    facts = {"facts": {"us-gaap": {"Revenues": {"units": {"USD": rows}}}}}
    assert {r["end"]: r["val"] for r in li._cands(facts, li._G, True)[0]} == {"2024-12-31": 7027e6, "2025-12-31": 9101e6}


def test_newer_quarters_replace_scattered_old_sec_quarters(tmp_path):
    """Novartis: five scattered SEC quarters up to mid-2025, no yearly figure, newer quarters in the provider's statements."""
    import revenue_consensus_quarterly as li

    quarter = lambda start, end, v: {"start": start, "end": end, "val": v, "form": "6-K", "filed": "2025-08-01"}
    facts = {"facts": {"us-gaap": {"Revenues": {"units": {"USD": [quarter("2024-04-01", "2024-06-30", 12e9), quarter("2025-04-01", "2025-06-30", 14e9)]}}, "Assets": {"units": {"USD": [{"end": "2025-06-30", "val": 5e10, "form": "6-K", "filed": "2025-08-01"}]}}}}}
    ends = ["2025-12-31", "2026-03-31", "2026-06-30", "2026-09-30"]
    fund = {"quarterlyTotalRevenue": [{"asOfDate": d, "currencyCode": "USD", "reportedValue": {"raw": 13e9}} for d in ends]}
    (tmp_path / "facts.json").write_text(json.dumps(facts))
    now = datetime(2026, 12, 23, tzinfo=timezone.utc)
    # the growth of the old quarter goes with it
    growth = {"NVS": {"revenue_quarters": [{"end": "2025-06-30", "revenue": 14e9}], "operands": [[{"filed": "2025-08-01", "unit": "USD"}]], "yoy": 0.9, "yoy_prev": 0.8}}
    inputs = lambda fund: li.build_inputs({"universe": [{"ticker": "NVS"}], "rows": [], "revenue_trend_basis": growth}, tmp_path, now, {}, fund, index={"NVS": ("0001114448", tmp_path / "facts.json")}, tw={}, parents={})["NVS"]
    got = inputs({"NVS": fund})
    assert [q["end"] for q in got["quarters"]] == ends and sum(li._base(got, now.date())[0]) == 52e9
    assert inputs({})["yoy"] == 0.9 and "yoy" not in got and "yoy_prev" not in got


def test_older_stored_totals_move_to_the_basis_of_the_new_ones():
    import build_price_shards as shards

    rows = lambda values, days: [{"asOfDate": d, "currencyCode": "TWD", "reportedValue": {"raw": v}} for d, v in zip(days, values)]
    old_days, new_days = ["2025-03-31", "2025-06-30"], ["2025-09-30", "2025-12-31", "2026-03-31", "2026-06-30", "2026-09-30"]
    old = {"quarterlyTotalRevenue": rows([57.0, 58.0], old_days), "quarterlyGrossProfit": rows([17.0, 18.0], old_days), "quarterlyCostOfRevenue": rows([42.0, 43.0], old_days)}
    new = lambda total: {"quarterlyTotalRevenue": rows(total, new_days), "quarterlyGrossProfit": rows([20.0] * 5, new_days), "quarterlyCostOfRevenue": rows([42.0] * 5, new_days)}
    series = lambda doc: [r["reportedValue"]["raw"] for r in shards.merge_series(old, shards.on_one_basis(old, doc))["quarterlyTotalRevenue"]]
    assert series(new([62.0] * 5)) == [59.0, 61.0] + [62.0] * 5
    assert series(new([60.0] * 5)) == [57.0, 58.0] + [60.0] * 5  # another basis: nothing is touched
    assert shards.on_one_basis(None, new([62.0] * 5))["quarterlyTotalRevenue"] == new([62.0] * 5)["quarterlyTotalRevenue"]


def test_a_young_company_shows_its_margin_collapse():
    """Cardinal Infrastructure: the first 10-Q holds the quarter and the one a year ago, 5.4% beside 15.9%; the gate saw no margin at all."""
    import bottleneck_top20_v3 as top

    fact = lambda start, end, v: {"start": start, "end": end, "val": v, "form": "10-Q", "filed": "2026-11-12"}
    pair = lambda now, before: [fact("2026-07-01", "2026-09-30", now), fact("2025-07-01", "2025-09-30", before)]
    facts = {"facts": {"us-gaap": {"GrossProfit": {"units": {"USD": pair(10.8e6, 19.4e6)}}, "Revenues": {"units": {"USD": pair(201.9e6, 122.3e6)}}}}}
    assert set(top._quarter_series(facts, cp.GROSS_TAGS)[1]) == {"2025-09-30", "2026-09-30"}
    assert top._quarter_series(facts, cp.REVENUE_TAGS)[1] == {}  # growth still needs five quarters


def test_a_missing_input_file_stops_the_run_once_a_pool_exists(tmp_path):
    (tmp_path / "data/cache").mkdir(parents=True)
    now = datetime(2026, 12, 24, 3, tzinfo=timezone.utc)
    with pytest.MonkeyPatch.context() as mp:
        mp.setattr(dp.Inputs, "trading_days", lambda self: ["2026-12-23"])
        mp.setattr(dp, "run_days", lambda *a: ["ran"])
        mp.setattr(dp, "deal_review", lambda *a: "")
        assert dp._seal_job(tmp_path, now, None) == "ran"  # a new computer
        (tmp_path / "data/cache/active_pool.json").write_text("{}")  # a restore brings the pool back, not the SEC files
        with pytest.raises(Exception, match="POOL_INPUT_DAMAGED:sec_universe"):
            dp._seal_job(tmp_path, now, None)


def test_a_margin_divides_figures_of_the_same_period():
    """JBS files one quarter of cost beside a full year of revenue for the same last day: 3.3% instead of about 12.4%."""
    import bottleneck_top20_v3 as top

    ends = ["2025-03-31", "2025-06-30", "2025-09-30", "2025-12-31", "2026-03-31", "2026-06-30", "2026-09-30"]
    starts = ["2025-01-01", "2025-04-01", "2025-07-01", "2025-10-01", "2026-01-01", "2026-04-01", "2026-07-01"]
    row = lambda s, e, v: {"start": s, "end": e, "val": v, "form": "10-Q", "filed": "2026-11-12"}
    usd = lambda rows: {"units": {"USD": rows}}
    revenue = [row(s, e, 100e6 + i * 1e6) for i, (s, e) in enumerate(zip(starts, ends))]
    margin = lambda profit: top.sec_fundamentals("JBS", 1, {"facts": {"us-gaap": {"Revenues": usd(revenue), "GrossProfit": usd(profit)}}})["gross_margin"]
    quarter = [row(starts[-1], ends[-1], 12.4e6), row(starts[2], ends[2], 12e6)]
    assert abs(margin(quarter) - 12.4 / 106) < 1e-3
    # a year of revenue for the same last day, as in a report that has no single quarter
    rows = lambda start: {ends[-1]: {"start": start, "end": ends[-1], "val": 400e6, "filed": "2026-11-12", "unit": "USD"}, ends[2]: {"start": starts[2], "end": ends[2], "val": 102e6, "filed": "2025-11-12", "unit": "USD"}}
    facts = {"facts": {"us-gaap": {"GrossProfit": usd(quarter)}}}
    got = {start: top.sec_fundamentals("JBS", 1, facts, revenue_series=("us-gaap:Revenues", rows(start)))["gross_margin"] for start in ("2025-10-01", starts[-1])}
    assert got["2025-10-01"] is None and abs(got[starts[-1]] - 12.4 / 400) < 1e-3


# ---- the first live run of v19.5.0: two jobs did not fit into their ten minutes and lost everything they had done

def price_job(tmp_path, monkeypatch, symbols, speed, session="2026-12-23", feeds=lambda stamp: {}):
    """build_price_shards.main with a fake clock and a fake Yahoo that needs `speed` seconds for 20 listings. Returns (run, document, limits)."""
    import build_price_shards as shards

    out, clock, asked, limits, at = tmp_path / "shards.json", [0.0], [], [], [None]
    sleep, lock = lambda s: clock.__setitem__(0, clock[0] + s), threading.Lock()
    monkeypatch.setattr(shards, "time", types.SimpleNamespace(monotonic=lambda: clock[0], time=lambda: clock[0], sleep=sleep))
    monkeypatch.setattr(shards, "YAHOO_STATE", tmp_path / "rate.json")
    monkeypatch.setattr(shards, "build", lambda **k: {"schema": shards.SCHEMA, "generated_at": k["now"].strftime("%Y-%m-%dT%H:%M:%SZ"), "failed": [], "skipped_optional_feeds": [], "shards": feeds(k["now"].strftime("%Y-%m-%dT%H:%M:%SZ"))})
    monkeypatch.setattr(shards, "yahoo_symbols", lambda *a: symbols)
    monkeypatch.setattr(shards, "last_session", lambda mins, at, m=None: date.fromisoformat(session if at >= datetime(2026, 12, 23, 22, tzinfo=timezone.utc) else "2026-12-22"))
    monkeypatch.setattr(shards, "_a5", {m: 5 for m in symbols})

    def fetch(batch, attempt):
        with lock:
            clock[0] += speed
            if limits and limits.pop(0):
                raise urllib.error.HTTPError("https://query1.finance.yahoo.com/", 429, "Too Many Requests", {}, None)
            asked.extend(batch)
        return {s: ([("2026-12-22", 10.0), (session, 11.0)], None) for s in batch}
    monkeypatch.setattr(shards, "_spark", fetch)

    class Now(datetime):
        @classmethod
        def now(cls, tz=None):
            return at[0]
    monkeypatch.setattr(shards, "datetime", Now)

    def run(hour, seconds):
        at[0], clock[0] = datetime(2026, 12, 23, hour, 20, tzinfo=timezone.utc), 0.0
        asked.clear()
        (tmp_path / "rate.json").unlink(missing_ok=True)
        return shards.main(["--output", str(out), "--seconds", str(seconds)]), list(asked)
    return run, lambda: json.loads(out.read_text())["shards"], limits


THREE = {m: {f"{i}.{m[0]}": (f"{i}", "X") for i in range(200)} for m in ("JAPAN", "KOREA", "HK")}


def test_a_price_run_that_is_cut_off_keeps_its_work_and_the_next_one_goes_on(tmp_path, monkeypatch):
    run, document, _ = price_job(tmp_path, monkeypatch, THREE, speed=10.0)
    assert run(2, 9999)[0] == 0 and all(len(s["rows"]) == 200 for s in document().values())
    assert {r[2] for s in document().values() for r in s["rows"].values()} == {"2026-12-22"}
    # after the close all three are due: 30 requests of 10 s do not fit into 130 s
    done, runs = [], 0
    while True:
        code, asked = run(22, 130)
        if runs == 1:
            assert {y[-1] for y in asked[:80]} == {"J", "K", "H"} - {y[-1] for y in done}  # the market that got nothing comes first
        done += asked
        runs += 1
        assert all(len(s["rows"]) == 200 for s in document().values()), "a market lost rows"
        if not code:
            break
        assert runs < 6
    assert runs == 3 and len(done) == len(set(done)) == 600  # nothing is asked twice
    assert all(r[2] == "2026-12-23" for s in document().values() for r in s["rows"].values())
    assert run(22, 130) == (0, []) and not any("more" in s for s in document().values())
    # a mark without a late row goes away by itself; an entry that is null is read again
    doc = json.loads((tmp_path / "shards.json").read_text())
    doc["shards"]["HK"]["more"], doc["shards"]["JAPAN"] = True, None
    (tmp_path / "shards.json").write_text(json.dumps(doc))
    code, asked = run(22, 999)
    assert code == 0 and {y[-1] for y in asked} == {"J"} and len(asked) == 200 and not any("more" in s for s in document().values())


def test_a_file_from_the_future_is_renewed(tmp_path, monkeypatch):
    run, document, _ = price_job(tmp_path, monkeypatch, THREE, speed=1.0)
    run(23, 9999)
    code, asked = run(2, 9999)
    assert code == 0 and asked == [] and {s["generated_at"][:13] for s in document().values()} == {"2026-12-23T23"}  # every row has the last session
    doc = json.loads((tmp_path / "shards.json").read_text())
    for s in doc["shards"].values():
        for r in s["rows"].values():
            r[2] = "2026-12-21"
    (tmp_path / "shards.json").write_text(json.dumps(doc))
    code, asked = run(2, 9999)
    assert code == 0 and len(asked) == 600 and {s["generated_at"][:13] for s in document().values()} == {"2026-12-23T02"}


def test_a_killed_run_leaves_its_mark_on_the_markets_it_did_not_reach(tmp_path, monkeypatch):
    import build_price_shards as shards

    run, document, _ = price_job(tmp_path, monkeypatch, THREE, speed=1.0)
    run(2, 9999)
    ask, order = shards.yahoo_shard, []

    def killed(market, *a, **k):
        order.append(market)
        return ask(market, *a, **k) if len(order) == 1 else 1 / 0
    monkeypatch.setattr(shards, "yahoo_shard", killed)
    with pytest.raises(ZeroDivisionError):
        run(22, 9999)
    assert {m for m, s in document().items() if s.get("more")} == THREE.keys() - {order[0]}


def test_a_rate_limit_costs_a_pause_and_no_rows(tmp_path, monkeypatch):
    run, document, limits = price_job(tmp_path, monkeypatch, THREE, speed=1.0)
    run(2, 9999)
    limits += [0, 0, 1, 0, 0, 0, 0, 1, 1]
    code, asked = run(22, 580)
    assert code == 0 and len(asked) == len(set(asked)) == 600 and {r[2] for s in document().values() for r in s["rows"].values()} == {"2026-12-23"}


def test_a_rate_limit_that_does_not_end_keeps_the_rows_that_came(tmp_path, monkeypatch):
    run, document, limits = price_job(tmp_path, monkeypatch, THREE, speed=1.0)
    run(2, 9999)
    limits += [0] * 7 + [1] * 99
    code, first = run(22, 580)
    assert len(limits) > 80  # Yahoo is left alone after three refusals in a row
    rows = [r for s in document().values() for r in s["rows"].values()]
    assert code == 2 and len(first) == 140 and len(rows) == 600 and sum(r[2] == "2026-12-23" for r in rows) == 140
    assert all("more" in s for s in document().values())
    limits.clear()
    code, rest = run(23, 580)  # one hour later, not after the two hours of a late market
    assert code == 0 and sorted(first + rest) == sorted(y for m in THREE.values() for y in m)


def test_the_answer_for_many_listings_is_read_by_the_day_of_the_exchange(monkeypatch):
    """Answers of 2026-12-23 23:15 UTC: for hours after the close the daily bar is empty, and Toronto lacked a whole day."""
    import build_price_shards as shards

    stamp = lambda *a: int(datetime(2026, 12, *a, tzinfo=timezone.utc).timestamp())
    listing = lambda name, times, closes, **meta: {"symbol": name, "response": [{"meta": meta, "timestamp": times, "indicators": {"quote": [{"close": closes}]}}]}
    answer = {"spark": {"error": None, "result": [
        listing("0700.HK", [stamp(22, 1, 30), stamp(23, 8, 8)], [344.6, 360.6], gmtoffset=28800, regularMarketTime=stamp(23, 8, 8), regularMarketPrice=360.6, regularMarketChangePercent=4.643),
        listing("SAP.DE", [stamp(21, 8), stamp(22, 8), stamp(23, 8)], [190.16, 187.48, None], gmtoffset=3600, regularMarketTime=stamp(23, 16, 35), regularMarketPrice=189.72, regularMarketChangePercent=1.195),
        listing("RY.TO", [stamp(21, 14, 30), stamp(22, 14, 30), stamp(23, 14, 30)], [259.02, None, 262.02], gmtoffset=-18000, regularMarketTime=stamp(23, 21), regularMarketPrice=262.02, regularMarketChangePercent=0.4),
        listing("GONE.V", [], [], gmtoffset=-18000, regularMarketTime=stamp(1, 21), regularMarketPrice=0.01, regularMarketChangePercent=0.0),
        listing("HALT.V", [stamp(21, 14, 30), stamp(22, 14, 30)], [1.5, 1.5], gmtoffset=-18000, regularMarketTime=stamp(1, 21), regularMarketPrice=9.0, regularMarketChangePercent=3.0),
        {"symbol": "NONE.V", "response": [{"meta": {}, "indicators": {"quote": [{}]}}]},
        {"symbol": "VOID.V", "response": []}]}}
    urls = []
    monkeypatch.setattr(shards, "default_http_fetch", lambda url: (urls.append(url), (json.dumps(answer).encode(), "application/json"))[1])
    assert shards._spark(["0700.HK", "SAP.DE"], 1) == {
        "0700.HK": ([("2026-12-22", 344.6), ("2026-12-23", 360.6)], 4.643),
        "SAP.DE": ([("2026-12-21", 190.16), ("2026-12-22", 187.48), ("2026-12-23", 189.72)], 1.195),
        "RY.TO": ([("2026-12-21", 259.02), ("2026-12-23", 262.02)], 0.4),
        "GONE.V": ([], None), "HALT.V": ([("2026-12-21", 1.5), ("2026-12-22", 1.5)], None), "NONE.V": ([], None)}
    assert urls[0].startswith("https://query2.finance.yahoo.com/v7/finance/spark?") and "0700.HK%2CSAP.DE" in urls[0]
    def unknown(url):
        raise urllib.error.HTTPError(url, 404, "Not Found", {}, None)
    answered = shards.default_http_fetch
    monkeypatch.setattr(shards, "default_http_fetch", unknown)
    assert shards._spark(["ZZZQ1.HK"]) == {}  # the answer when Yahoo knows none of them; an error would be asked again every hour
    monkeypatch.setattr(shards, "default_http_fetch", answered)
    monkeypatch.setattr(shards, "yahoo_mark", lambda hit: None)
    rows = lambda market, listing, *at: shards.yahoo_shard(market, {listing: ("K", "X")}, datetime(2026, 12, *at, tzinfo=timezone.utc))["rows"].get("K")
    assert rows("EUROPE", "SAP.DE", 23, 23) == [189.72, 1.195, "2026-12-23", "X", 0]
    assert rows("EUROPE", "SAP.DE", 23, 16) == [187.48, round((187.48 / 190.16 - 1) * 100, 3), "2026-12-22", "X", 0]  # the session is not over


def test_europe_keeps_its_official_rows_while_its_yahoo_part_takes_two_runs(tmp_path, monkeypatch):
    import build_price_shards as shards

    symbols = {"EUROPE": {f"{i}.PA": (f"EURONEXT|{i}", "EUR") for i in range(200)}}
    feed = lambda stamp: {"EUROPE": {"schema": shards.SCHEMA, "market": "EUROPE", "generated_at": stamp, "sources": [{"id": "official", "retrieved_at": stamp, "fetched_at": stamp}],
                                     "rows": {"EURONEXT|0": [9.0, 0.0, stamp[:10], "EUR", 0], "NGM|X": [5.0, 0.0, stamp[:10], "SEK", 0]}}}
    run, document, _ = price_job(tmp_path, monkeypatch, symbols, speed=20.0, feeds=feed)
    assert run(2, 9999)[0] == 0 and len(document()["EUROPE"]["rows"]) == 201
    code, first = run(22, 130)
    europe = document()["EUROPE"]
    assert code == 2 and europe["more"] and 0 < len(first) < 199 and len(europe["rows"]) == 201 and europe["rows"]["NGM|X"][0] == 5.0
    code, rest = run(23, 9999)
    europe = document()["EUROPE"]
    assert code == 0 and "more" not in europe and len(set(first) & set(rest)) == 0
    assert {r[2] for r in europe["rows"].values()} == {"2026-12-23"} and all(europe["sources"][r[4]]["id"] for r in europe["rows"].values())
    # killed while it reads another market: the rows from Yahoo are in every file it saved before
    symbols["JAPAN"], shards._a5["JAPAN"] = {f"{i}.T": (f"{i}", "JPY") for i in range(200)}, 5
    ask = shards.yahoo_shard

    def killed(market, *a, **k):
        return ask(market, *a, **k) if market == "JAPAN" else 1 / 0
    monkeypatch.setattr(shards, "yahoo_shard", killed)
    monkeypatch.setattr(shards, "last_session", lambda *a: date(2026, 12, 24))
    (tmp_path / "shards.json").write_text(json.dumps({"generated_at": europe["generated_at"], "shards": {"EUROPE": {**europe, "more": True}}}))
    with pytest.raises(ZeroDivisionError):
        run(23, 9999)
    assert document()["JAPAN"]["generated_at"].startswith("2026-12-23T23") and document()["EUROPE"]["rows"].keys() == europe["rows"].keys()
    monkeypatch.setattr(shards, "yahoo_shard", ask)
    # without the identity file nobody knows what to ask for; what is there stays, and the run says so
    monkeypatch.setattr(shards, "yahoo_symbols", lambda *a: 1 / 0)
    assert run(23, 9999)[0] == 2 and document()["EUROPE"]["rows"].keys() == europe["rows"].keys()


def test_europe_counts_as_read_when_only_yahoo_answers(tmp_path, monkeypatch):
    """With the official list out, the old time of that list made every hour start the job for nothing."""
    symbols = {"EUROPE": {f"{i}.PA": (f"EURONEXT|{i}", "EUR") for i in range(40)}}
    run, document, _ = price_job(tmp_path, monkeypatch, symbols, speed=1.0)
    run(2, 9999)
    doc = json.loads((tmp_path / "shards.json").read_text())
    old = {"id": "official", "retrieved_at": "2026-12-23T01:00:00Z", "fetched_at": "2026-12-23T01:00:00Z"}
    doc["shards"]["EUROPE"] |= {"generated_at": old["retrieved_at"], "sources": [*doc["shards"]["EUROPE"]["sources"], old]}
    doc["shards"]["EUROPE"]["rows"]["NGM|X"] = [5.0, 0.0, "2026-12-22", "SEK", len(doc["shards"]["EUROPE"]["sources"]) - 1]
    (tmp_path / "shards.json").write_text(json.dumps(doc))
    code, asked = run(22, 9999)
    europe = document()["EUROPE"]
    assert code == 0 and len(asked) == 40 and europe["generated_at"] == "2026-12-23T22:20:00Z" and len(europe["rows"]) == 41


def test_late_rows_are_asked_again_without_the_whole_market(monkeypatch):
    import build_price_shards as shards

    symbols = {f"{i}.T": (f"{i}", "JPY") for i in range(100)}
    close = datetime(2026, 12, 23, 20, tzinfo=timezone.utc)
    monkeypatch.setattr(shards, "last_session", lambda mins, at, m=None: date(2026, 12, 23 if at >= close else 22))
    row = lambda current: [1.0, 0.0, "2026-12-23" if current else "2026-12-22", "JPY", 0]
    rows = {f"{i}": row(i % 10) for i in range(99)}
    old = {"generated_at": "2026-12-23T19:00:00Z", "rows": rows, "sources": [{"id": "yahoo-daily-close"}]}
    ask = lambda read, now=26, **more: shards.wanted("JAPAN", symbols, {**old, **more}, (close + timedelta(hours=read)).isoformat(), close + timedelta(hours=now), 20)
    late = {f"{i}.T" for i in range(0, 99, 10)} | {"99.T"}
    assert set(ask(-1)) == late  # a new session
    assert ask(7) == {} and set(ask(7, more=True)) == late  # the last run was cut off
    # nothing new until the next close: a weekend needs no second read, a long holiday does, or the rows would expire after 7 days
    full = dict(rows={f"{i}": row(True) for i in range(100)})
    assert ask(1, 72, **full) == {} and ask(1, 81, **full) == symbols
    assert set(ask(1, 72)) == late  # a few late ones do not wait for the next session
    # Yahoo had most closes too late for the three retries: once more after 20 hours, only for those
    behind = dict(rows={f"{i}": row(i < 9) for i in range(99)}, retry=["2026-12-23", 3, close.isoformat()])
    assert ask(7, **behind) == {} and set(ask(5, **behind)) == {f"{i}.T" for i in range(9, 100)}


def test_the_name_job_stops_in_time_and_keeps_what_it_has(monkeypatch):
    import build_identity_shards as identity

    clock = [0.0]
    monkeypatch.setattr(identity.time, "monotonic", lambda: clock[0])
    monkeypatch.setattr(identity.time, "sleep", lambda s: None)

    def fetch(url):
        clock[0] += 0.8
        return json.dumps({"parse": {"displaytitle": "名"}}).encode()
    kept = {}
    assert identity._a1([f"T{i}" for i in range(800)], kept, fetch, 1e9, 800) == len(kept) and 500 < len(kept) < 540


def test_the_london_exchange_list_gives_every_share_once_with_the_day_of_its_price(monkeypatch):
    """The exchange rebuilt its site on 2026-12-12; until then every UK close came from Yahoo, 73 of them 100 times too small."""
    import io

    import build_price_shards as shards

    docs = [{"type": "instrument", "tidm": f"A{i:03d}", "typology": "Equity", "marketCode": "MAIN", "currency": "GBX", "price": "1,494.4", "changePercentage": "+1.16%", "tradesUpdatedAt": "2026-12-23T16:37:53"} for i in range(700)]
    docs[0] |= {"tidm": "BP.", "price": "564.1", "changePercentage": "-0.41%"}
    docs[1] |= {"price": None}
    docs[2] |= {"currency": "USD", "tradesUpdatedAt": None, "changePercentage": "-"}
    docs += [{**d, "type": "issuer"} for d in docs]
    asked = []

    def answer(request, timeout):
        asked.append(json.loads(request.data))
        return io.BytesIO(json.dumps({"Data": docs[asked[-1]["startRow"]:asked[-1]["endRow"]]}).encode())
    monkeypatch.setattr(cp, "_SAFE_OPENER", types.SimpleNamespace(open=answer))
    rows = shards.parse_feed("lse-main-market", shards.http_get(shards.FEEDS["lse-main-market"][1]), "2026-12-23T18:00:00Z")
    assert [b["startRow"] for b in asked] == [0, 500] and all(b["filterModel"]["marketCode"]["values"] == ["MAIN"] for b in asked)
    assert len(rows) == 699 and rows["BP."] == [564.1, -0.41, "2026-12-23", "GBX"] and rows["A003"] == [1494.4, 1.16, "2026-12-23", "GBX"] and rows["A002"] == [1494.4, None, None, "USD"]
    # during the session its price is not a close
    assert not shards.row_final("UK", [*rows["BP."], 0], {"sources": [{"retrieved_at": "2026-12-23T15:00:00Z", "fetched_at": "2026-12-23T15:00:00Z"}]})


def test_a_london_price_in_pounds_is_turned_into_pence(tmp_path, monkeypatch):
    import build_price_shards as shards

    symbols = {"UK": {f"{i}.L": (f"{i}", "GBX") for i in range(40)}}
    official = lambda stamp: {"UK": {"schema": shards.SCHEMA, "market": "UK", "generated_at": stamp, "sources": [{"id": "official", "retrieved_at": stamp, "fetched_at": stamp}],
                                     "rows": {f"{i}": [1050.0 if i % 2 else 10.5, 0.0, "2026-12-22", "GBX", 0] for i in range(40)}}} if stamp < "2026-12-23T12" else {}
    run, document, _ = price_job(tmp_path, monkeypatch, symbols, speed=1.0, feeds=official)
    run(2, 9999)
    assert run(22, 9999)[0] == 0
    assert {k: r[0] for k, r in document()["UK"]["rows"].items()} == {f"{i}": 1100.0 if i % 2 else 11.0 for i in range(40)}  # Yahoo said 11.0 for all
    # a run that was cut off left its mark; the exchange answers again, and the mark goes, also when a wrong clock had dated the file 19 hours ahead
    doc = json.loads((tmp_path / "shards.json").read_text())
    doc["shards"]["UK"]["more"] = True
    (tmp_path / "shards.json").write_text(json.dumps(doc))
    assert run(3, 9999) == (0, []) and "more" not in document()["UK"]


def test_a_london_price_in_pounds_is_stored_in_the_unit_of_its_own_history(tmp_path):
    import v345_collect as collect

    db = gu.connect(tmp_path / "pit.sqlite")
    db.execute("INSERT INTO prices_daily(symbol,trade_date,close,adj_close,volume,ccy)VALUES('LTI.L','2026-12-22',690,690,5,'GBX')")
    collect._pit_shard_rows(db, [("LTI.L", "2026-12-23", 6.94, "GBP"), ("NBS.L", "2026-12-23", 1.5, "GBP")], "2026-12-13")
    assert db.execute("SELECT symbol,close,ccy FROM prices_daily WHERE trade_date='2026-12-23' ORDER BY symbol").fetchall() == [("LTI.L", 694.0, "GBX"), ("NBS.L", 1.5, "GBP")]
    db.close()


def test_an_official_list_that_stays_silent_is_named_in_the_log(tmp_path, monkeypatch):
    import build_price_shards as shards
    import source_silence
    import v345_collect as collect

    run, _, _ = price_job(tmp_path, monkeypatch, {"JAPAN": {f"{i}.T": (f"{i}", "JPY") for i in range(9)}}, speed=1.0)
    built = shards.build
    skipped = ["lse-aim:URLError"]
    monkeypatch.setattr(shards, "build", lambda **k: {**built(**k), "skipped_optional_feeds": list(skipped)})
    run(2, 99), run(3, 99)
    path = tmp_path / "rt/data/cache/price_shards_latest.json"
    path.parent.mkdir(parents=True)
    path.write_bytes((tmp_path / "shards.json").read_bytes())
    at = lambda day: datetime(2026, 12, day, 12, tzinfo=timezone.utc)
    source_silence.watch(tmp_path / "rt", at(23))
    lines = lambda day: [x for x in collect.stale_lines(tmp_path / "rt", at(day)) if "lse-aim" in x]
    assert lines(26) == [] and lines(27) == ["STALE price:lse-aim: no answer since 2026-12-23"]


def test_a_market_that_got_nothing_is_due_again_although_the_file_is_new(tmp_path, monkeypatch):
    """2026-12-23 23:35 UTC: Hong Kong had got nothing since the day before, and the hour skipped it because the file was 57 minutes old."""
    import v345_collect as collect

    monkeypatch.setattr(collect, "sync_price_shards_to_pit", lambda *a, **k: {})
    monkeypatch.setattr(collect, "sync_tw_official_daily_prices", lambda *a, **k: {"status": "OK"})
    path = tmp_path / "data/cache/price_shards_latest.json"
    path.parent.mkdir(parents=True)
    shard = lambda stamp, day: {"generated_at": stamp, "sources": [{"id": "x"}], "rows": {"1": [1.0, 0.0, day, "X", 0]}}

    def price_step(hong_kong):
        path.write_text(json.dumps({"generated_at": "2026-12-23T22:38:20Z", "shards": {"JAPAN": shard("2026-12-23T22:38:20Z", "2026-12-23"), "HK": hong_kong}}))
        calls = []
        collect.heal_stale_caches(tmp_path, datetime(2026, 12, 23, 23, 35, tzinfo=timezone.utc), runner=lambda argv, *a: calls.append(argv) or 0, tw_bulk=lambda p: {"1": 1}, seconds=300)
        return [argv[3:] for argv in calls if argv[2].endswith("build_price_shards.py")]
    assert price_step(shard("2026-12-23T22:38:20Z", "2026-12-23")) == []
    assert price_step(shard("2026-12-22T10:49:16Z", "2026-12-22")) == [["--if-older-than-hours", "0", "--seconds", "280", "--output", str(path)]]
    assert len(price_step({**shard("2026-12-23T22:38:20Z", "2026-12-23"), "more": True})) == 1
    assert price_step(None) == []  # an empty entry must not stop the whole step
