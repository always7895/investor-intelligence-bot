"""Gap audit G7: what a card says must match what the runtime already knows (events, prices, growth, names)."""
import inspect
import json
import sys
from collections import defaultdict
from datetime import date, datetime, timedelta, timezone
from types import SimpleNamespace

import pandas as pd

import build_market_quotes_options as mq
import card_extras as x
import global_universe as gu
import nonus_events
import v342_sec_seal as seal

NOW = datetime(2026, 12, 24, 9, tzinfo=timezone.utc)


def rows_of(monkeypatch, root, filed):
    monkeypatch.setattr(x.li, "build_inputs", lambda *a, **k: defaultdict(dict))
    monkeypatch.setattr(x.li, "build_all", lambda *a: {"blocks": defaultdict(dict)})
    monkeypatch.setattr(x.li, "_base", lambda *a: (None,))
    monkeypatch.setattr(x.li, "_load_facts_with", lambda *a: None)
    monkeypatch.setattr(x, "estimates", lambda *a: {})
    monkeypatch.setattr(x, "valuation", lambda *a: {})
    top20 = {"gt20": {"rows": [[1, "MU"], [2, "6857.T"], [3, "SOI.PA"]]}, "bnk": {"items": {"AVGO": [], "ETN": []}}}
    deep = {"MU": {"k8": [["2026-12-17", "2.02", "723125/000072312526000042/mu.htm"]]}}
    return x.compose(top20, {}, deep, {"universe": []}, root, NOW, None, {}, index={}, filed=filed)


def test_a_filing_the_runtime_knows_is_on_every_card(monkeypatch, tmp_path):
    """Broadcom reported on 2026-12-09, was not in the pool, and its card said there had been no recent event."""
    filed = {"MU": {}, "AVGO": {"k8": [["2026-12-09", "2.02", "1730168/000173016826000089/avgo.htm"], ["2026-10-01", "5.02", "1730168/1/old.htm"]]}, "ETN": {}}
    rows = rows_of(monkeypatch, tmp_path, filed)
    assert [e[:3] for e in rows["AVGO"]["ev"]] == [["2026-12-09", "0", "財報發布（8-K）"]]
    assert [e[:3] for e in rows["MU"]["ev"]] == [["2026-12-17", "0", "財報發布（8-K）"]]
    assert "ev" not in rows["ETN"] and "evN" not in rows["ETN"]  # read and nothing there: the card may say so
    assert "filed=_try(lambda:filing_records(SCRATCH,W),dict)" in inspect.getsource(seal.main)


def test_filings_not_read_lately_are_not_called_no_event(monkeypatch, tmp_path):
    for filed in ({}, {"MU": {}}):
        rows = rows_of(monkeypatch, tmp_path, filed)
        assert rows["AVGO"]["evN"] == rows["ETN"]["evN"] == rows["6857.T"]["evN"] == "公告資料未更新"
        assert rows["SOI.PA"]["evN"] == "本市場未接公告來源"


def test_a_dead_pool_does_not_turn_yearly_growth_into_the_latest_quarter(tmp_path):
    """Pool older than 14 days: Micron showed +256% (the year) as "latest quarter" instead of +366%, and the score of another scale."""
    report = {"generated_at": "2026-12-24T09:00:00Z", "ranks": [{"ticker": "MU", "score": 12.1, "revenue_yoy": 2.563}, {"ticker": "AMAT", "score": 11.0, "revenue_yoy": 0.214}],
              "revenue_trend_basis": {"MU": {"yoy": 3.6627}}}
    pool = tmp_path / "pool.json"
    pool.write_text(json.dumps({"asof": "2026-12-01", "members": [{"symbol": "MU", "score": 80.0, "yoy": 1.0}]}), "utf-8")
    items = seal.bottleneck_search_block(tmp_path, NOW, report, path=pool)["items"]
    assert items == {"MU": ["P", None, None, 3.6627, None, "C"], "AMAT": ["P", None, None, None, None, "C"]}


def test_the_newest_close_is_shown_not_the_one_of_the_rotating_bar_file(monkeypatch, tmp_path):
    """SK (034730.KS): 572,000 of 2026-12-11 on the card, 535,000 of 2026-12-23 in the database."""
    monkeypatch.setattr(seal, "SCRATCH", tmp_path)
    monkeypatch.setattr(seal, "_en", lambda symbols: {})
    monkeypatch.setattr(seal.pub, "build_company_deep", lambda *a: "sealed")
    monkeypatch.setattr(seal.cp, "load", lambda root: {})
    folder = tmp_path / "data/cache/universe_prices/bars"
    folder.mkdir(parents=True)
    days = [datetime(2026, 10, 1) + timedelta(i) for i in range(72)]
    for symbol in ("034730.KS", "BP.L", "NEW.KS"):
        bars = [[int(f"{d:%Y%m%d}"), c := 572000.0 + 900 * (i % 5) * (i < 71), c] for i, d in enumerate(days)]
        (folder / f"{symbol}.json").write_text(json.dumps(bars), "utf-8")
    store = gu.connect(tmp_path / "data/cache/global_pit.sqlite")
    with store:
        store.executemany("INSERT INTO prices_daily(symbol,trade_date,close,adj_close,ccy) VALUES(?,?,?,?,?)",
                          [("034730.KS", "2026-12-23", 535000.0, 535000.0, "KRW"), ("034730.KS", "2026-12-25", 1.0, 1.0, "KRW"),
                           ("BP.L", "2026-12-23", 412.5, 412.5, "GBX"), ("NEW.KS", "2026-12-01", 9.0, 9.0, "KRW")])
    store.close()
    names, cache = ["034730.KS", "BP.L", "NEW.KS"], {}
    report = {"generated_at": "2026-12-24T09:00:00Z", "universe": [{"ticker": "MU"}]}
    hv = seal.hv_blocks(report, {}, bars_cache=cache, tickers=names)
    cards = seal.global_deep(report, {}, names, {}, {}, cache, names)
    assert cards["034730.KS"]["px"] == [535000.0, "KRW", "2026-12-23"] and hv["034730.KS"]["p"] == 535000.0
    assert cards["BP.L"]["px"] == [4.125, "GBP", "2026-12-23"] and (hv["BP.L"]["p"], hv["BP.L"]["c"]) == (4.125, "GBP")
    assert cards["NEW.KS"]["px"][2] == "2026-12-11" and hv["NEW.KS"]["p"] == 572000.0  # the bar file is the newer one


def test_pool_rows_that_only_a_topic_card_lists_get_a_name(monkeypatch):
    known = {"CIEN": ["Ciena Corporation Common Stock", "EN"], "4979.TWO": ["華星光", "TPEX"], "FORM": ["FormFactor", "EN"]}
    asked = []
    monkeypatch.setattr(seal, "_nf", lambda symbols: {})
    monkeypatch.setattr(seal, "_en", lambda symbols: asked.extend(symbols) or {s: known[s] for s in symbols if s in known})
    body = {"gt20": {"rows": [], "names": {"440110.KQ": "FADU"}}, "rdr": {"rows": [], "names": {}},
            "bnk": {"items": {"CIEN": [], "4979.TWO": [], "440110.KQ": [], "MU": [], "GUER": []}}}
    seal.zh_blocks(body)
    assert body["rdr"]["names"] == {"CIEN": "Ciena Corporation", "4979.TWO": "華星光"}
    assert asked == ["CIEN", "4979.TWO", "GUER"]  # a topic leader has its name in the catalog


def test_no_announcement_is_only_said_for_the_days_that_were_read():
    """The Taiwan lists hold one day each; the first evening the cards already spoke of 30 days."""
    row = lambda day, source: [day, "0", "x", source, ""]
    doc = {"generated_at": "2026-12-24T05:00:00Z", "schema": "nonus-events-v1", "no_source": [], "companies": {}, "sources": {"TWSE": {"at": "2026-12-24T04:00:00Z"}, "TPEx": {"at": "2026-12-24T04:00:00Z"}},
           "rows": {"2330.TW": [row("2026-12-23", "TWSE")], "3680.TWO": [row("2026-11-24", "TPEx")]}}
    note = lambda symbol: nonus_events.card_note(doc, symbol, NOW)
    assert note("6446.TW") == "自 2026-12-23 起未收到公告（來源：證交所）"
    assert note("2330.TW") is None and note("6223.TWO") is None  # it has one; the other list has been read for a month
    doc["rows"] = {}
    assert note("6446.TW") is None


def test_the_rule_test_carries_the_day_it_was_run(tmp_path):
    shown = seal.display(seal._REPO)
    assert len(shown["oos"]) == 2 and shown["on"] == json.loads((seal._REPO / "config/serenity-r4-receipt-v1.json").read_text("utf-8"))["run_on"]


def test_an_option_card_carries_the_day_of_its_quotes(monkeypatch):
    def leg(kind, strike, bid):
        return {"contractSymbol": f"AAA270115{kind}{strike * 1000:08d}", "lastTradeDate": pd.Timestamp(NOW - timedelta(days=1)), "strike": float(strike), "lastPrice": bid, "bid": bid,
                "ask": bid + 0.1, "volume": 9, "openInterest": 900, "impliedVolatility": 0.4, "contractSize": "REGULAR", "currency": "USD"}
    # evening of the 23rd in New York, already the 24th in UTC; read on the Saturday after
    quote = {"regularMarketPrice": 101.0, "currency": "USD", "regularMarketTime": int(datetime(2026, 12, 24, 1, tzinfo=timezone.utc).timestamp())}
    chain = SimpleNamespace(calls=pd.DataFrame([leg("C", 110, 0.8), leg("C", 107, 2.0)]), puts=pd.DataFrame([leg("P", 95, 1.0)]), underlying=quote)
    share = SimpleNamespace(ticker="AAA", options=("2027-01-15",), option_chain=lambda day=None: chain)
    monkeypatch.setitem(sys.modules, "yfinance", SimpleNamespace(Ticker=lambda symbol: share))
    monkeypatch.setattr(mq, "utc_now", lambda: NOW)
    monkeypatch.setattr(mq, "load_historical_volatility", lambda *a: None)
    monthly = mq.observe("AAA", date(2026, 12, 26), "2026-12-26T09:00:00Z").cycles["monthly"]
    assert monthly["provider_id"] == "yahoo_finance_option_chain" and monthly["suggestions"]
    assert monthly["source_quote_date"] == "2026-12-23"
