"""v19.5.0 fix owner E: option chains (stale rows, adjusted roots, quote date), ADR map, TAIFEX cutoff, collection order."""
import json
import random
import sys
import types
from collections import Counter, namedtuple
from datetime import date, datetime, timedelta, timezone
from pathlib import Path
from zoneinfo import ZoneInfo

import pandas as pd
import pytest

import build_market_quotes_options as mq
import public_options_provider_gate as gate
import v342_sec_seal as seal

ROOT = Path(__file__).resolve().parents[1]
UTC = timezone.utc
NOW = datetime(2026, 12, 23, 9, 0, tzinfo=UTC)
STAMP = "2026-12-23T09:00:00Z"
Chain = namedtuple("Chain", "calls puts underlying")


def option_row(kind, strike, bid, ask, *, age_days=1, expiry="270115"):
    return {
        "contractSymbol": f"AAA{expiry}{kind}{int(strike * 1000):08d}", "lastTradeDate": pd.Timestamp(NOW - timedelta(days=age_days)),
        "strike": strike, "lastPrice": bid or 1.0, "bid": bid, "ask": ask, "volume": 9, "openInterest": 900,
        "impliedVolatility": 0.4, "contractSize": "REGULAR", "currency": "USD",
    }


def install_yahoo(monkeypatch, calls, puts, options=("2027-01-15",)):
    """Fake yfinance; returns the list of provider calls it receives."""
    seen = []

    class Ticker:
        def __init__(self, ticker):
            self.ticker = ticker

        @property
        def options(self):
            return options

        def option_chain(self, day=None):
            seen.append(("options", day))
            return Chain(pd.DataFrame(calls), pd.DataFrame(puts), {"regularMarketPrice": 101.0, "currency": "USD", "regularMarketTime": 1798000000})

        def get_history_metadata(self):
            seen.append(("chart", None))
            return {"regularMarketPrice": 7.0, "currency": "JPY"}

    monkeypatch.setitem(sys.modules, "yfinance", types.SimpleNamespace(Ticker=Ticker))
    monkeypatch.setattr(mq, "utc_now", lambda: NOW)
    monkeypatch.setattr(mq, "load_historical_volatility", lambda *a: None)
    return seen


def nasdaq_page(rows, as_of="DEC 23, 2026"):
    return lambda url: {"data": {"lastTrade": f"LAST TRADE: $101 (AS OF {as_of})", "table": {"rows": rows}}}


def nasdaq_row(strike, bid, ask, root="aaa"):
    return {
        "expirationDate": "Jan 15, 2027", "strike": str(strike), "c_Bid": str(bid), "c_Ask": str(ask), "p_Bid": "--", "p_Ask": "--",
        "c_Openinterest": "500", "c_Volume": "10", "drillDownURL": f"/market-activity/stocks/aaa/option-chain/call-put-options/{root}--270115c{int(strike * 1000):08d}",
    }


def test_rows_without_a_recent_trade_are_dropped(monkeypatch):
    monkeypatch.setattr(mq, "utc_now", lambda: NOW)
    rng = random.Random(195)
    for _ in range(50):
        ages = [rng.choice((0, 1, 5, 13, 14, 15, 16, 40, 400)) for _ in range(12)]
        table = pd.DataFrame([option_row("C", 100 + i, 1.0, 1.1, age_days=age) for i, age in enumerate(ages)])
        assert [r["strike"] for r in mq._d9(table)] == [100 + i for i, age in enumerate(ages) if age <= 14]
    table.loc[0, "lastTradeDate"] = pd.NaT  # unknown age is not evidence of a stale row
    assert mq._d9(table)[0]["strike"] == 100


def test_stale_yahoo_row_lets_nasdaq_answer(monkeypatch):
    live = [option_row("C", 105, 0.0, 0.0)]
    ghost = [option_row("C", 2540, 5.5, 7.1, age_days=300)]
    install_yahoo(monkeypatch, live + ghost, [option_row("P", 95, 0.0, 0.0)])
    monkeypatch.setattr(mq, "_M", nasdaq_page([nasdaq_row(110, 0.8, 0.9), nasdaq_row(107, 2.0, 2.1)]))
    monthly = mq.observe("AAA", date(2026, 12, 23), STAMP).cycles["monthly"]
    assert monthly["provider_id"] == "nasdaq_public_option_chain"
    assert max(s["strike"] for s in monthly["suggestions"]) == 110


@pytest.mark.parametrize("symbol,expected", [
    ("AAA", [("options", None)]),       # price, expiry list and nearest chain in one response
    ("8035.T", [("chart", None)]),
])
def test_observe_yahoo_call_budget(monkeypatch, symbol, expected):
    seen = install_yahoo(monkeypatch, [option_row("C", 110, 0.8, 0.9), option_row("C", 107, 2.0, 2.1)], [option_row("P", 95, 1.0, 1.1)])
    result = mq.observe(symbol, date(2026, 12, 23), STAMP)
    assert seen == expected
    assert (result.quote["price"], result.quote["currency"]) == ((101.0, "USD") if symbol == "AAA" else (7.0, "JPY"))
    if symbol == "AAA":
        assert result.quote["asof"] and result.cycles["monthly"]["suggestions"]


def test_observe_reads_another_expiry_separately(monkeypatch):
    seen = install_yahoo(monkeypatch, [option_row("C", 110, 0.8, 0.9, expiry="261224")], [], options=("2026-12-24", "2027-01-15"))
    monkeypatch.setattr(mq, "nasdaq_us_options", lambda *a, **k: mq.CyclesResult({c: {"unavailable": "x"} for c in mq._w}))
    mq.observe("AAA", date(2026, 12, 23), STAMP)
    assert seen == [("options", None), ("options", "2027-01-15")]


def test_observe_falls_back_to_the_chart_and_fails_closed(monkeypatch):
    seen = install_yahoo(monkeypatch, [], [])
    ticker = sys.modules["yfinance"].Ticker
    monkeypatch.setattr(ticker, "option_chain", lambda self, day=None: Chain(None, None, None))
    monkeypatch.setattr(mq, "nasdaq_us_options", lambda *a, **k: mq.CyclesResult({c: {"unavailable": "x"} for c in mq._w}))
    assert mq.observe("AAA", date(2026, 12, 23), STAMP).quote["price"] == 7.0 and seen == [("chart", None)]
    answers = iter([{}, {"regularMarketPrice": 8.0, "currency": "SEK"}])
    monkeypatch.setattr(ticker, "get_history_metadata", lambda self: next(answers))
    assert mq.observe("8035.T", date(2026, 12, 23), STAMP).quote["price"] == 8.0  # one lost request does not lose the symbol
    monkeypatch.setattr(ticker, "get_history_metadata", lambda self: 1 / 0)
    assert mq.observe("AAA", date(2026, 12, 23), STAMP) is None


def test_adjusted_nasdaq_roots_are_ignored(monkeypatch):
    good = [nasdaq_row(110, 0.8, 0.9), nasdaq_row(107, 2.0, 2.1)]
    adjusted = [nasdaq_row(140, 40.0, 41.0, root="aaa1"), nasdaq_row(130, 50.0, 51.0, root="aaa2-")]
    for rows in (good, adjusted + good, good + adjusted):
        monkeypatch.setattr(mq, "_M", nasdaq_page(rows))
        monthly = mq.nasdaq_us_options("AAA", 101.0, date(2026, 12, 23), STAMP)["monthly"]
        assert {s["strike"] for s in monthly["suggestions"]} == {110, 107}
    monkeypatch.setattr(mq, "_M", nasdaq_page(adjusted))
    assert "unavailable" in mq.nasdaq_us_options("AAA", 101.0, date(2026, 12, 23), STAMP)["monthly"]


def test_quote_date_is_the_last_opened_us_session(monkeypatch):
    new_york = ZoneInfo("America/New_York")
    holidays = {date(2026, 7, 3), date(2026, 9, 7), date(2026, 11, 26), date(2026, 12, 25)}
    row = nasdaq_row(110, 0.8, 0.9)
    for day in (date(2026, 7, 6), date(2026, 9, 8), date(2026, 11, 2), date(2026, 11, 27), date(2026, 12, 23), date(2026, 12, 28)):
        monthly = max(e for e, _ in mq._g(day, f"{day}T12:00:00Z", "US"))
        row["expirationDate"] = f"{date.fromisoformat(monthly):%b %d, %Y}"
        monkeypatch.setattr(mq, "_M", nasdaq_page([row], f"{day:%b %d, %Y}".upper()))
        for minutes in range(8 * 60, 21 * 60, 10):
            at = datetime(day.year, day.month, day.day, tzinfo=UTC) + timedelta(minutes=minutes)
            local = at.astimezone(new_york)
            want = day if local.hour * 60 + local.minute >= 570 else day - timedelta(1)
            while want.weekday() > 4 or want in holidays:
                want -= timedelta(1)
            cycle = mq.nasdaq_us_options("AAA", 101.0, day, f"{at:%Y-%m-%dT%H:%M:%SZ}")["monthly"]
            assert cycle["source_quote_date"] == str(want), at


def yahoo_chart(closes, last_day):
    days = []
    day = last_day
    while len(days) < len(closes):
        if day.weekday() < 5:
            days.append(day)
        day -= timedelta(1)
    stamps = [int(datetime(d.year, d.month, d.day, 14, 30, tzinfo=UTC).timestamp()) for d in reversed(days)]
    meta = {"symbol": "AAA", "currency": "USD", "instrumentType": "EQUITY", "dataGranularity": "1d"}
    return json.dumps({"chart": {"error": None, "result": [{"meta": meta, "timestamp": stamps, "indicators": {"adjclose": [{"adjclose": closes}]}}]}}).encode()


def test_null_newest_close_keeps_historical_volatility():
    rng = random.Random(7)
    closes = [100.0]
    for _ in range(69):
        closes.append(closes[-1] * (1 + rng.uniform(-0.03, 0.03)))
    url = "https://query1.finance.yahoo.com/v8/finance/chart/AAA"
    read = lambda values, last: gate.from_yahoo_chart(yahoo_chart(values, last), "AAA", "USD", date(2026, 12, 23), url)
    full = read(closes, date(2026, 12, 21))
    pending = read(closes + [None], date(2026, 12, 22))
    assert full and {**pending, "source_sha256": 0} == {**full, "source_sha256": 0} and pending["asof_date"] == "2026-12-21"
    # Yahoo left the close of 2026-12-22 empty for every US name while 12-23 followed it
    for holes in range(4):
        values = closes[:-5] + [None] * holes + closes[-5:]
        assert (read(values, date(2026, 12, 22)) is not None) == (holes <= 2)
    assert read(closes + [None] * 6, date(2026, 12, 22)) is None  # older than 7 days still rejects


def test_adr_map_corrected_entries():
    listings = json.loads((ROOT / "config/option-adr-map-v1.json").read_text("utf-8"))["listings"]
    ratio = {k: (v["adr"], v["ratio"]) for k, v in listings.items()}
    assert "MGA.TO" not in ratio  # Mega Uranium
    # SMFG 6-K 2026-05-13, ORIX 20-F FY2026, SK hynix 424B4
    assert (ratio["MG.TO"], ratio["8316.T"], ratio["8591.T"], ratio["000660.KS"]) == (("MGA", 1), ("SMFG", 1.2), ("IX", 1), ("SKHY", 0.1))
    # these bare codes are also Taiwan companies, so they must not be aliases of a Japanese or Hong Kong listing
    assert not {"2015", "2423", "4502", "6758", "8411"} & {a for v in listings.values() for a in v["aliases"]}


def test_sealed_lookup_gives_a_bare_code_to_the_taiwan_company():
    def row(symbol, venue, market):
        return [symbol, venue, market, "XX", f"{symbol} {market}", None, "COMMON_STOCK", "XXX", None]

    rows = [row("4502", "TSE", "JAPAN"), row("4502", "TPEX", "TAIWAN"), row("9984", "TSE", "JAPAN"), row("2330", "TWSE", "TAIWAN"), row("000660", "KRX", "KOREA")]
    wanted = ["4502.T", "9984.T", "2330.TW", "000660.KS"]
    table = seal.build([], {"symbol_shards": {"0": {"rows": rows}}}, {}, extra_symbols=wanted, numeric_aliases=True)
    assert {r["s"]: r["a"] for r in table["rows"]} == {"4502.T": [], "9984.T": ["9984"], "2330.TW": ["2330"], "000660.KS": ["000660"]}


def test_taifex_expired_series_leave_at_1330_taipei(tmp_path, monkeypatch):
    monkeypatch.setattr(seal, "worker_lazy_key_ok", lambda *a: True)
    (tmp_path / "config").mkdir()
    (tmp_path / "config/taifex-stock-option-underlyings-v1.json").write_text('{"single_stock_options":{}}')
    (tmp_path / "data/cache").mkdir(parents=True)
    rows = [{"trade_date": "2026-12-22", "trading_session": "REGULAR", "contract_code": "TXO", "contract_month_week": series, "option_type": "call",
             "strike": 23000, "settlement_price": 1.5, "open_interest_contracts": 7, "volume_contracts": 1} for series in ("202612W4", "202612F4", "202701")]
    (tmp_path / "data/cache/taifex-options-eod-latest.json").write_text(json.dumps({"items": rows}))
    for minutes in range(0, 48 * 60, 30):
        at = datetime(2026, 12, 22, 12, tzinfo=UTC) + timedelta(minutes=minutes)
        body = json.loads(seal.taifex_eod_lazy(tmp_path, at)[seal.TAIFEX_KEY])
        weekly = body["symbols"]["TAIEX"]["expiries"][0]["e"]
        assert weekly == ("202612W4" if at < datetime(2026, 12, 23, 5, 30, tzinfo=UTC) else "202612F4"), at


def test_option_priority_keeps_collection_order_after_both_top20(monkeypatch):
    monkeypatch.setattr(seal, "global_top20_symbols", lambda: ["000660.KS", "AAA"])
    collected = ["CAPTURER", "SIVE.ST", "AAA", "SKHY", "BBB", "MSFT", "AMZN", "VOLV-B.ST"]
    assert seal.option_priority({"ranks": [{"ticker": "BBB"}]}, collected) == ["BBB", "SKHY", "AAA", "CAPTURER", "SIVE.ST", "MSFT", "AMZN", "VOLV-B.ST"]


def test_only_collectable_names_and_the_largest_us_companies_are_read(monkeypatch):
    rows = [{"symbol": f"S{i}", "marketCap": str(i)} for i in range(1, 200)]
    monkeypatch.setattr(mq, "_M", lambda url: {"data": {"rows": rows}})
    broad = mq._j0(NOW)["us"]
    assert broad == [f"S{i}" for i in range(199, 199 - mq._h3, -1)]
    asked = Counter()
    monkeypatch.setattr(mq, "_h9", lambda now: {"us": broad})
    monkeypatch.setattr(mq, "_g9", lambda symbol, *a: asked.update([symbol]))
    mq.build(NOW, 10)
    assert set(broad) <= set(asked) and max(asked.values()) == 1
    assert {s for s in asked if "." in s} == {"SIVE.ST"}


def test_a_venue_with_one_unreadable_chain_does_not_reject_the_file():
    assert not mq._b0(1, 0) and mq._b0(200, 5) and not mq._b0(200, 100)


@pytest.mark.parametrize("venue,zone", [("US", "America/New_York"), ("STOCKHOLM", "Europe/Stockholm"), ("TAIFEX", "Asia/Taipei")])
def test_exchange_clock_matches_the_time_zone_database(venue, zone):
    zone = ZoneInfo(zone)
    at = datetime(2026, 1, 1, tzinfo=UTC)
    while at.year < 2030:
        assert gate._b0(at, venue) == at.astimezone(zone).replace(tzinfo=None), at
        at += timedelta(hours=1)
