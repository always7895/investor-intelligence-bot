"""v19.5.0 owner T1: old bugs become tests, part 1.

Each test states the rule an old bug broke, over random or exhaustive inputs. The version in the
docstring is where the bug was fixed; a mutation audit in v19.5.0 showed that no test caught it coming back.
"""
import calendar
import itertools
import json
import random
from datetime import date, datetime, timedelta, timezone
from types import SimpleNamespace

import pytest

import bottleneck_top20_v3 as top
import build_market_quotes_options as options
import build_price_shards as shards
import core_primitives as cp
import dynamic_pool as pool
import global_universe as universe
import industry_rotation as rotation
import revenue_consensus_quarterly as metrics
import sync_sealed_snapshot_kv as kv
import v342_cadence as cadence
import v345_collect as collect

UTC = timezone.utc
TODAY = date(2026, 12, 20)
MONTHS = [name.upper() for name in calendar.month_abbr[1:]]


def ago(days, today=TODAY):
    return str(today - timedelta(days))


def filings(rows):
    """SEC's column layout of a company's recent filings."""
    names = "form", "filingDate", "accessionNumber", "primaryDocument", "items"
    return {name: [row[i] for row in rows] for i, name in enumerate(names)}


# SEC facts


def test_sec_facts_latest_filing_wins_and_period_length_picks_the_bucket():
    """v5.4.0: a 14-week quarter and a 53-week year were dropped, and an amended value could lose to the original."""
    rng = random.Random(1)
    start = date(2025, 1, 1)
    for days in range(60, 420):
        end = start + timedelta(days)
        rows = [
            {"start": str(start), "end": str(end), "val": value, "filed": str(end + timedelta(30 + 90 * value))}
            for value in range(4)
        ]
        rng.shuffle(rows)
        quarters, _, _, years, _ = cp.scan_unit_quarter_buckets(rows, "USD")
        found = [*quarters.values()], years
        assert [len(rows) for rows in found] == [80 <= days <= 105, 350 <= days <= 385], days
        assert all(row["val"] == 3 for rows in found for row in rows), days


def test_share_count_uses_the_newest_filed_count_known_today():
    """v3.4.6, v14: a future-dated or older than 400-day count was used, and a restated count was ignored."""
    rng = random.Random(2)
    for _ in range(400):
        rows = []
        for value in range(1, rng.randint(2, 6)):
            end = TODAY + timedelta(rng.choice([-500, -401, -400, -90, -90, -1, 5]))
            rows.append({"end": str(end), "filed": str(end + timedelta(rng.randint(-20, 60))), "val": float(value)})
        rng.shuffle(rows)
        facts = {"facts": {"dei": {"EntityCommonStockSharesOutstanding": {"units": {"shares": rows}}}}}
        known = [row for row in rows if max(row["end"], row["filed"]) <= str(TODAY)]
        newest = max(known, key=lambda row: (row["end"], row["filed"], row["val"]), default=None)
        got = shards.extract_sec_dei_shares(facts, TODAY)
        if newest is None or newest["end"] < ago(400):
            assert got is None, rows
        else:
            assert (got["shares"], got["asof"], got["filed"]) == (newest["val"], newest["end"], newest["filed"]), rows


def test_market_cap_applies_only_splits_after_the_share_filing():
    """v3.4.6: a split after the share filing was not applied to the market cap."""
    filed = date(2026, 6, 1)
    for ratio, days in itertools.product((2, 3, 10, 0.1), range(-40, 60, 3)):
        split = {filed + timedelta(days): {"numerator": ratio, "denominator": 1}}
        asof = filed + timedelta(30)
        cap = shards.compute_market_cap(1.0, 1.0, {"shares": 1e6, "filed": str(filed)}, splits=split, asof=str(asof))
        assert cap["market_cap_usd"] == pytest.approx(1e6 * (ratio if 0 < days <= 30 else 1)), (ratio, days)


def test_pit_never_stores_a_fact_filed_before_its_period_end():
    """v5.4.0: a row filed before its own period end is a look-ahead and must be refused."""
    rng = random.Random(3)
    end = date(2026, 6, 30)
    rows = [
        {"symbol": "A", "metric": f"m{i}", "period_end": str(end), "value": 1.0, "tier": 1,
         "filed_date": str(end + timedelta(rng.randint(-5, 5)))}
        for i in range(200)
    ]
    db = universe.connect(":memory:")
    good = {row["metric"] for row in rows if row["filed_date"] >= row["period_end"]}
    assert universe.upsert_fundamentals(db, rows) == len(good)
    assert {metric for (metric,) in db.execute("SELECT metric FROM fundamentals_pit")} == good


def test_refetched_quarter_replaces_the_stored_one():
    """v3.5.7: after a refetch the old quarter value won over the new one."""
    rng = random.Random(4)
    dates = [f"{year}-{month:02d}-28" for year in (2025, 2026) for month in (3, 6, 9, 12)]
    for _ in range(300):
        old, new = ({day: rng.random() for day in rng.sample(dates, rng.randint(0, 8))} for _ in range(2))
        packed = [{"quarterlyTotalRevenue": [{"asOfDate": d, "v": v} for d, v in s.items()]} for s in (old, new)]
        merged = shards.merge_series(*packed).get("quarterlyTotalRevenue", [])
        assert [(row["asOfDate"], row["v"]) for row in merged] == sorted({**old, **new}.items())


# Gates of the candidate pool


def test_liquidity_gate_refuses_a_last_bar_older_than_10_days():
    """v3.5.9: a stock that stopped trading kept passing the price and dollar volume gates."""
    config = pool.load_config()
    bars = [[int(ago(60 - i).replace("-", "")), 50.0, 50.0, 1e6] for i in range(61)]
    for days in range(40):
        for rows in bars, shards.SortedBars(bars):
            got = pool.liquidity(rows, TODAY + timedelta(days), config)
            if days > 10:
                assert not got["price_ok"] and not got["dv_ok"], days
            elif days <= 3:
                assert got["price_ok"] and got["dv_ok"], days


def test_killer_events_block_for_the_whole_window_and_not_after_it():
    """v3.8: 8-K items are kept for 45 days only, so the older-event list must block for the full window."""
    config = pool.load_config()
    window = config["gates"]["killer_window_days"]
    events = "BANKRUPTCY", "DEBT_ACCELERATION", "LISTING_DEFICIENCY", "NON_RELIANCE_ON_FINANCIALS"
    for days in range(-3, window + 40):
        day, inside = ago(days), 0 <= days <= window
        cases = [([], {"kl": [[event, day, "x"]]}, "THESIS_KILLER_" + event) for event in events]
        cases += [
            ([[day, "9.01," + item]], {}, "THESIS_KILLER_8K_" + item.replace(".", "_"))
            for item in ("1.03", "2.04", "3.01", "4.02")
        ]
        cases.append(([], {"atm": {"tx": [day, "url", ["floating conversion price"]]}}, "TOXIC_FINANCING"))
        for items, record, reason in cases:
            blocked = pool.check_filing_killers(items, record, TODAY, config)[0]
            assert blocked == (reason if inside else None), (reason, days)


def test_atm_counts_only_when_flagged_and_already_filed():
    """v3.8.0: an ATM flag stored as 1 was ignored, a future 424B5 was used, and an ADR's market cap was wrong."""
    count = {"end": ago(90), "val": 1e6, "filed": ago(50)}
    facts = {"facts": {"dei": {"EntityCommonStockSharesOutstanding": {"units": {"shares": [count]}}}}}
    adr = shards.load_adr_map()["TSM"]["ratio"]
    assert adr > 1
    for symbol, flag, days in itertools.product(("PLAIN", "TSM"), (0, 1), range(-20, 21)):
        record = {symbol: {"atm": {"p": [ago(days), "url", flag, 5e6]}}}
        got = pool._ac(SimpleNamespace(filings=record), symbol, facts, 10.0, TODAY)
        active = flag == 1 and days >= 0
        assert got["has_atm"] is active, (symbol, flag, days)
        share = 50.0 * (adr if symbol == "TSM" else 1)  # 5m over 10 USD x 1m shares
        assert got["cap_pct"] == (pytest.approx(share) if active else None), (symbol, flag, days)


# Filings text


def test_8k_items_show_bad_news_first_one_slot_each_with_the_newest_date():
    """v3.5.2: good news pushed bad news out of the few item slots, or one item took two of them."""
    rng = random.Random(5)
    config = collect._n7()
    known, slots, window = config["items"], config["max_per_name"], config["window_days"]
    bad = {item for item in known if known[item]["tag"] == "利空"}
    assert bad and set(known) - bad
    for _ in range(400):
        rows = [
            [rng.choice(["8-K", "8-K/A", "10-Q"]), ago(rng.randint(0, window + 15)), f"{i:010d}-26-{i:06d}", "a.htm",
             ",".join(rng.sample([*sorted(known), "9.01"], rng.randint(1, 3)))]
            for i in range(rng.randint(0, 9))
        ]
        newest = {}
        for form, day, _, _, items in rows:
            for item in set(items.split(",")) & set(known) if form != "10-Q" and day >= ago(window) else ():
                newest[item] = max(day, newest.get(item, ""))
        got = [(row[1], row[0]) for row in collect._s2(filings(rows), 1, TODAY)]
        shown = dict(got)
        assert len(got) == len(shown) == min(slots, len(newest)), rows
        assert len(bad & set(shown)) == min(slots, len(bad & set(newest))), rows
        assert all(newest[item] == day for item, day in got), rows


def test_order_news_excludes_financing_and_legal_sentences():
    """v3.4.9-r1 F01: stock awards, loans, forecasts and lawsuits were shown as customer orders."""
    order = "We won a purchase order worth $%d million from Beta Corp. for %s and many optical modules."
    excluded = (
        "restricted stock,RSUs,credit agreement,loan,notes,convertible debt,underwriting,prospectus,lease,litigation,"
        "settlement,merger,acquisition,dividend,guidance,outlook,terminated,non-binding,MOU,letter of intent,"
        "stock purchase,share repurchase"
    ).split(",")
    for millions in range(1, 200, 7):
        [(_, amount, *_)] = collect._l5(order % (millions, "lasers"))
        assert amount == millions * 1e6
        assert not [words for words in excluded if collect._l5(order % (millions, words))]


def test_atm_sale_amount_is_the_proceeds_never_the_program_size():
    """v3.4.9-r1 F02: the size of the ATM program was shown as the amount sold."""
    sold = "We sold shares under our at-the-market program of $%d million for gross proceeds of $%d million."
    unsold = "We may sell shares under our at-the-market program of up to $%d million from time to time."
    recent = filings([["10-Q", ago(20), "0000000001-26-000001", "q.htm", ""]])

    def stored(sentence):
        """The [filing date, sentence, amount, ...] row the pool gate reads, from a quarterly report without XBRL."""
        return collect._h4(recent, 1, TODAY, {}, lambda url: sentence.encode())

    for size, proceeds in itertools.product((75, 300, 500), range(1, 60, 9)):
        assert stored(sold % (size, proceeds))[2] == proceeds * 1e6
        assert (stored(unsold % size) or [None] * 3)[2] is None


# Company metrics and revenue outlook

QUARTER_ENDS = [date(2024, 12, 31) + timedelta(91 * i) for i in range(8)]
FLOWS = dict(rev=9.0, oi=2.0, cfo=3.0, capex=1.0, gp=4.0, ni=1.0, da=1.0)


def company_metrics(shifted=None, prepaid=None, years=(), **changes):
    """Eight equal quarters per flow; `shifted` moves one flow's periods 40 days back."""

    def fact(end, value, days=None):
        row = {"end": str(end), "val": value, "filed": "2026-11-01", "form": "10-Q"}
        return row if days is None else {**row, "start": str(end - timedelta(days))}

    tags = {}
    for name, value in (FLOWS | changes).items():
        back = timedelta(40 if name == shifted else 0)
        tags[metrics.TAGS[name][0]] = [fact(end - back, value, 90) for end in QUARTER_ENDS]
    tags[metrics.TAGS["rev"][0]] += [{**fact(end, value, 364), "form": "10-K"} for end, value in years]
    for name, value in dict(assets=90.0, eq=30.0, eq_nci=40.0, debt_lt=5.0).items():
        tags[metrics.TAGS[name][0]] = [fact(QUARTER_ENDS[-1], value)]
    facts = {"facts": {"us-gaap": {tag: {"units": {"USD": rows}} for tag, rows in tags.items()}}}
    return metrics.compute(facts, None, date(2026, 11, 28), prepaid)


def test_company_ratios_never_mix_periods():
    """v3.5.1 R31: a ratio of two flows from different four-quarter windows was published as a number."""
    ratios = {
        "roic": ("oi",), "nde": ("oi", "da"), "roe": ("ni",), "fcf": ("cfo", "capex"),
        "fm": ("cfo", "capex", "rev"), "gm": ("gp", "rev"),
    }
    aligned = company_metrics()
    assert all(isinstance(aligned[name], list) for name in ratios), aligned
    for flow in FLOWS:
        got = company_metrics(shifted=flow)
        for name, inputs in ratios.items():
            assert (got[name] == "TTM_PERIOD_MISMATCH") == (flow in inputs), (flow, name, got[name])


def test_company_metrics_refuse_impossible_and_stale_inputs():
    """v3.5.1 R30, v3.5.8, v10: minority interest as debt, FCF above revenue, absurd margins, stale prepayments."""
    assert company_metrics()["dr"][0] == 55.6  # (90 - 40) / 90: equity including minorities is not a liability
    for cash in range(3, 40):
        assert (company_metrics(cfo=float(cash))["fcf"] == "FCF_EXCEEDS_REVENUE") == (cash - 1 > 9), cash
    for profit in (-200.0, -91.0, -80.0, 4.0, 80.0, 91.0, 200.0):
        assert (company_metrics(gp=profit)["gm"] == "GM_OUT_OF_RANGE") == (abs(profit) / 9 > 10), profit
    for days in range(0, 900, 20):
        prepaid = {"as_of": str(date(2026, 11, 28) - timedelta(days)), "amount": 9.0}
        stale = company_metrics(prepaid=prepaid)["pc"] == "PREPAY_STALE"
        assert stale == (days > metrics.PREPAY_TTL_DAYS), days


def test_two_year_growth_never_uses_an_old_fiscal_year():
    """v3.5.1 R30: a two-year revenue pair from years ago was shown as current growth."""
    for days in range(30, 1500, 45):
        end = date(2026, 11, 28) - timedelta(days)
        years = [(end - timedelta(364 * i), 90.0 / 2**i) for i in range(3)]
        got = company_metrics(years=years)["rc"]
        assert (got == "REVENUE_FY_STALE") == (days > metrics.STALE_DAYS), (days, got)
        assert got == "REVENUE_FY_STALE" or got[1] == str(end), (days, got)


def test_capped_or_cyclical_revenue_is_never_extrapolated():
    """v3.5.4: capped growth, inventory growing faster than sales, and memory makers still got a forecast."""
    ends = [f"{year}-{day}" for year in (2025, 2026) for day in ("03-31", "06-30", "09-30", "12-31")]
    ends = ["2024-12-31", *ends[:-1]]
    cohorts, backtest = {"growth": {}, "layer": {}}, {"own": {}, "pool": {"L3": [], "L4": [], "L5": []}}
    growths, stocks = (1.05, 1.3, 1.6, 1.9, 2.6, 4.0), (None, -0.2, 0.02, 0.5, 1.2, 9.0)
    for growth, stock, layer in itertools.product(growths, stocks, ("L1", "memory", None)):
        revenue = [1.0] * 4 + [growth] * 4
        company = {
            "symbol": "Z", "layer": layer, "inv_yoy": stock, "rev_ccy": "USD", "quarters_kind": "FILING",
            "quarters": [{"end": end, "revenue": value} for end, value in zip(ends, revenue)],
        }
        got = metrics.revenue_ladder("Z", company, date(2026, 11, 28), cohorts, backtest)
        held = growth > 2 or layer == "memory" or (stock is not None and stock > growth - 1)
        assert (got["lv"] is None) == ("m12" not in got) == held, (growth, stock, layer, got)


# Macro industry ranking


def test_macro_companies_are_ordered_by_strength_without_pending_deal_targets(monkeypatch):
    """v14.5: companies were listed by ticker, and a company under a pending takeover was still listed."""
    monkeypatch.setattr(top, "pending_targets", lambda document: {"DEAL": {}})
    rng = random.Random(6)
    signal = {
        "signal_id": "P", "kind": "PRICE", "as_of": "2026-09-30", "direction": "UP", "value": 12.0,
        "evidence_family": "bls_ppi", "source_url": "https://example.gov",
    }
    industry = {
        "industry_id": "q", "name_zh": "Q", "phase": {"phase": "DISCOVERY"}, "strength": 80, "quarter": "2026 Q3",
        "signals": [signal], "member_ciks": [0, 1, 2, 3],
    }

    def column(values):
        return {cik: {"val": value, "name": "n"} for cik, value in enumerate(values)}

    config = rotation.load_config()
    seen = set()
    for _ in range(30):
        growth = rng.sample(range(20, 90), 4)
        frames = {
            "atm_caps": {},
            "revenue_now": column(2e8 * (1 + g / 100) for g in growth), "revenue_prior": column([2e8] * 4),
            "operating_income_now": column([4e7] * 4), "operating_income_prior": column([1e7] * 4),
        }
        tickers = dict(enumerate(["AA", "BB", "CC", "DEAL"]))
        got = rotation.rank_companies([industry], frames, config, date(2026, 11, 10), tickers, "2026-09-30")
        strengths = [row["strength"] for row in got]
        assert len(got) > 1 and strengths == sorted(strengths, reverse=True), growth
        seen |= {row["ticker"] for row in got}
    assert seen == {"AA", "BB", "CC"}


def test_split_factor_never_hides_real_dilution():
    """v14.0: any share increase was explained away as the split."""
    for split, extra in itertools.product((2.0, 10.0, 0.1), (i / 100 for i in range(-20, 80))):
        got = rotation._split_adj_ratio(split * (1 + extra), 1.0, split_factor=split)
        if abs(extra) < 0.0499:
            assert got == pytest.approx(extra), (split, extra)
        elif abs(extra) > 0.0501:
            assert got == pytest.approx(split * (1 + extra) - 1), (split, extra)


# Publication slots and the KV write gate


def test_collector_never_runs_into_a_publication_slot(tmp_path):
    """v3.4.5: an off-slot collector started shortly before 01, 09 or 17 UTC and collided with the publication."""
    for minute in range(24 * 60):
        now = datetime(2026, 12, 20, tzinfo=UTC) + timedelta(minutes=minute)
        end = minute + cadence.COLLECTOR_TASK_LIMIT_MINUTES
        busy = any(
            minute < hour * 60 + cadence.SLOT_TASK_LIMIT_MINUTES and end > hour * 60 - 5 for hour in (1, 9, 17, 25)
        )
        assert ("skipped" in collect.run_all(tmp_path, collectors=(), now=now)) == busy, now


def test_every_kv_write_needs_the_gate_and_the_reservation(monkeypatch):
    """v3.4.2: a KV write went out although the daily gate had said stop."""
    runs = []
    monkeypatch.setattr(kv, "_cli_command", lambda: ["cli"])
    monkeypatch.setattr(kv.subprocess, "run", lambda command, **options: runs.append(command))
    for gate, room in itertools.product((None, False, True), repeat=2):
        daily = None if gate is None else SimpleNamespace(permit=lambda: gate, now=lambda: 0)
        reservation = None if room is None else SimpleNamespace(launch=lambda now: room)
        monkeypatch.setattr(kv, "ACTIVE_PUT_GATE", daily)
        monkeypatch.setattr(kv, "ACTIVE_WRITE_RESERVATION", reservation)
        runs.clear()
        if gate and room:
            kv._run_cli(["kv", "key", "put", "k"])
            assert len(runs) == 1
        else:
            with pytest.raises(kv.WriteBudgetUnavailable):
                kv._run_cli(["kv", "key", "put", "k"])
            assert not runs, (gate, room)
        kv._run_cli(["kv", "key", "get", "k"])
        assert runs[-1][-2:] == ["get", "k"]


# Options


def nordic_row(expiry, strike, put, root="SIVE", suffix="", named=None, **changes):
    code = "ABCDEFGHIJKLMNOPQRSTUVWX"[expiry.month - 1 + 12 * put]
    named = named or expiry
    name = f"{root} {named:%d}{MONTHS[named.month - 1]}{named:%y} {strike:g}{'P' if put else 'C'}"
    return {
        "assetClass": "OPTIONS", "fullName": name, "symbol": f"{root}{expiry.year % 10}{code}{strike:g}{suffix}",
        "expirationDate": str(expiry), "strikePrice": f"{strike:g}", "contractSize": "100", "currency": "",
        "bidPrice": "1,25", "askPrice": "1,3", "openInterest": "500", "volume": "50", **changes,
    }


def nordic_chain(expiry, **changes):
    return [nordic_row(expiry, strike, put, **changes) for strike in range(90, 140, 5) for put in (0, 1)]


@pytest.fixture
def nordic(monkeypatch):
    """Monthly cycle and its health status for the given Nasdaq Nordic responses, seen 23 days before expiry."""

    def ask(expiry, *responses, listed_currency=None):
        queue = [{"data": {"instrumentListing": {"rows": rows}}} for rows in responses]
        if listed_currency:
            share = {"assetClass": "SHARES", "symbol": "SIVE", "orderbookId": "OB1", "currency": listed_currency}
            queue.insert(0, {"data": [{"instruments": [share]}]})
        monkeypatch.setattr(options, "_M", lambda url: queue.pop(0) if len(queue) > 1 else queue[0])
        now = datetime(expiry.year, expiry.month, expiry.day, 13, tzinfo=UTC) - timedelta(23)
        book = None if listed_currency else "OB1"
        got = options.nordic_options(
            "SIVE.ST", "SIVE", 100.0, now.date(), options.iso(now), book, spot_currency="SEK"
        )
        return got["monthly"], next(row["status"] for row in got.health if row["cycle"] == "monthly")

    return ask


def recommendations(cycle):
    calls = cycle.get("suggestions") or []
    puts = ((cycle.get("strategies") or {}).get("csp") or {}).get("suggestions") or []
    return calls, puts


THIRD_FRIDAYS = [options.rules.third_friday(2027, month) for month in range(1, 13)]


def test_nordic_chain_reads_every_month_with_comma_decimals_and_blank_currency(nordic):
    """2026-10 (38889cd5): bids like 1,25 were lost and a blank contract currency refused the whole chain."""
    for expiry in THIRD_FRIDAYS:
        cycle, status = nordic(expiry, nordic_chain(expiry))
        assert (status, cycle["expiry"], cycle["currency"]) == ("READ", str(expiry), "SEK")
        for found in recommendations(cycle):
            assert found
            assert all((tier["bid"], tier["ask"]) == (1.25, 1.3) and tier["strike"] % 5 == 0 for tier in found)


def test_nordic_contract_that_is_not_the_plain_100_share_sek_option_is_never_recommended(nordic):
    """2026-10/11 (69957179, b6c38cf0): odd sizes, other currencies, adjusted series and mismatched names passed."""
    for expiry in THIRD_FRIDAYS:
        other_day = expiry + timedelta(1)
        broken = {
            **{f"size {size!r}": nordic_chain(expiry, contractSize=size) for size in ("10", 10, 10.0, 1000, 0, None)},
            "currency": nordic_chain(expiry, currency="USD"),
            "adjusted series": nordic_chain(expiry, suffix="X"),
            "expiry differs from name": nordic_chain(expiry, named=other_day),
            "strike differs from name": nordic_chain(expiry, strikePrice="9"),
            "two contract roots": nordic_chain(expiry)[::2] + nordic_chain(expiry, root="ABB")[1::2],
        }
        for reason, rows in broken.items():
            cycle, _ = nordic(expiry, rows)
            assert recommendations(cycle) == ([], []), (expiry, reason)
        assert "帶X之系列" in nordic(expiry, broken["adjusted series"])[0]["unavailable"]


def test_nordic_futures_conflicts_and_mixed_responses_are_told_apart(nordic):
    """2026-11 (b6c38cf0, 38889cd5): futures counted as broken options; conflicting currency or root was accepted."""
    for expiry in THIRD_FRIDAYS:
        futures = nordic_chain(expiry)
        for row in futures:
            row["fullName"] = row["fullName"][:-1] + "FUT" + row["fullName"][-1]
        assert nordic(expiry, futures)[1] == "NO_EXPIRY"
        assert nordic(expiry, nordic_chain(expiry), listed_currency="SEK")[1] == "READ"
        assert nordic(expiry, nordic_chain(expiry), listed_currency="USD")[1] == "UNDERLYING_CURRENCY_CONFLICT"
        # the first response lacks the standard month, so the collector asks again
        later = nordic_chain(expiry + timedelta(91))
        assert nordic(expiry, later, nordic_chain(expiry))[1] == "READ"
        cycle, status = nordic(expiry, later, nordic_chain(expiry, root="ABB"))
        assert (status, recommendations(cycle)) == ("MALFORMED_ROWS", ([], []))


def test_nasdaq_quote_date_is_read_only_when_it_is_unambiguous():
    """2026-10/11 (69957179, f912fe02, 5724485e): a five-digit year or two different dates still gave a date."""

    def read(text, table=None):
        return options._g8({"data": {"lastTrade": f"LAST TRADE: $1 (AS OF {text})", "table": {"asOf": table}}})

    for month in range(1, 13):
        for day in (date(2026, month, number) for number in (1, 9, 20, 28)):
            text = f"{MONTHS[month - 1]} {day.day}, 2026"
            assert read(text) == read(text, str(day)) == day
            wrong = [text + "1", "Q" + text, text.replace(" ", "Q ", 1), text.replace("2026", "26")]
            assert [read(bad) for bad in wrong] == [None] * 4, text
            assert read(text, str(day + timedelta(1))) is None, text


def test_a_bad_options_run_keeps_the_last_good_file(tmp_path, monkeypatch, capsys):
    """2026-09/12 (c7059d68): a half-finished, nearly empty or one-sided run replaced the last good options file."""
    output = tmp_path / "options.json"

    def run(unfinished=0, quotes=50, healthy=40, venue="US", error=None):
        def build(now):
            if error:
                raise error
            health = {venue: {"read": 40, "healthy": healthy}}
            collection = {"underlyings": 50, "unfinished": unfinished, "chain_health": health}
            return {"collection": collection, "quotes": dict.fromkeys(map(str, range(quotes)), 1), "options": {}}

        monkeypatch.setattr(options, "build", build)
        output.write_text("last good")
        code = options.main(["--output", str(output), "--no-carry"])
        assert (code == 0) == (output.read_text() != "last good")
        return code == 0

    assert run()
    assert not run(error=OSError("network"))
    for number in range(51):
        assert run(unfinished=number) == (number <= 25), number
        assert run(quotes=number) == (number >= 10), number
    for number, venue in itertools.product(range(41), ("US", "STOCKHOLM")):
        assert run(healthy=number, venue=venue) == (number >= 4), (number, venue)


def us_cycles(now):
    """Real validated weekly and monthly cycles for the Friday after `now`."""
    expiry = now.date() + timedelta(4 - now.weekday())
    rows = [
        dict(expiry=str(expiry), dte=(expiry - now.date()).days, strike=float(strike), bid=max(1.0, 104.0 - strike),
             ask=round(max(1.0, 104.0 - strike) * 1.02, 2), oi=900, volume=90, iv=0.4, size=100, last=1.5)
        for strike in range(80, 140, 5)
    ]
    return options._B(
        rows, "NVDA", 100.0, options.iso(now), l="USD", B="Yahoo Finance option chain (unofficial, delayed)",
        k="https://finance.yahoo.com/quote/NVDA/options", A="operator_accepted_unlicensed", G="", D="NVDA",
        g=now.date(), s=options._F,
    )


def test_carried_option_quotes_keep_their_expiry_session_and_age():
    """v6.1.0: a carried quote was shown for another expiry, captured outside the session, or kept after expiry."""
    seen = datetime(2026, 12, 16, 15, tzinfo=UTC)  # a Wednesday, one hour into the US session
    cycles = us_cycles(seen)
    expiry = date(2026, 12, 18)
    failed = {"unavailable": "所選到期無有效雙邊報價"}
    for hours in range(24 * 7):
        now = seen + timedelta(hours=hours)
        in_session = now.weekday() < 5 and 14 < now.hour < 21
        state = options.CarryForward()
        state._loaded = True
        captured = state.capture({"NVDA": cycles}, now)
        assert captured == (2 if in_session and now.date() <= expiry else 0), now

        state.cycles = {"NVDA": dict(cycles)}
        for asked, period in itertools.product((expiry, expiry + timedelta(7)), ("weekly", "monthly")):
            document = {"NVDA": {period: dict(failed)}}
            health = {
                "venue": "US", "underlying": "NVDA", "cycle": period, "status": "READ", "read": True,
                "two_sided": False, "expiry": str(asked),
            }
            carried = state.apply(document, [health], now)
            shown = document["NVDA"][period]
            assert carried == (shown.get("quote_basis") == options.CARRIED_QUOTE_BASIS) == (shown != failed)
            if asked != expiry or now.date() > expiry:
                assert not carried, (now, asked, period)
            elif now.date() < expiry:
                assert carried and shown["expiry"] == str(expiry), (now, period)
        state.capture({}, now)
        assert now.date() <= expiry or not state.cycles, now
