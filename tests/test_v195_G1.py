"""The calendar from 2026-12-24 to 2028-03-01, played forward against the real price job and the health monitor."""
import contextlib
import functools
import json
import os
import sys
import types
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import build_price_shards as prices
import core_primitives as cp
import global_universe as store
import source_health as health
import v345_collect as collect

UTC, DAY = timezone.utc, timedelta(1)
FIRST, LAST = date(2026, 12, 24), date(2028, 3, 1)


def days(text, year=2027):
    """The weekdays of "02-02..02-10 2028-01-03"; a date without a year is in 2027."""
    full = lambda part: date.fromisoformat(part if len(part) == 10 else f"{year}-{part}")
    spans = [[full(part) for part in word.split("..")] for word in text.split()]
    return {d for span in spans for n in range((span[-1] - span[0]).days + 1) if (d := span[0] + n * DAY).weekday() < 5}


# Weekdays without a session, read on 2026-12-24: nyse.com, twse.com.tw, tsx.com, euronext.com, cashmarket.deutsche-boerse.com, gov.uk,
# 1823.gov.hk and the Japanese Cabinet Office. Korea, Stockholm, Zurich, Copenhagen and Helsinki have no official list for 2027 that could be
# read; they and Taiwan, Hong Kong, Korea and Canada in 2028 follow the rule of the exchange.
EASTER, NEW_YEAR = "03-26 03-29", "2026-12-24 2026-12-25 2026-12-31 01-01 12-24 12-31"
CLOSED = {market: days(text) for market, text in {
    "US": "2026-12-25 01-01 01-18 02-15 03-26 05-31 06-18 07-05 09-06 11-25 12-24 2028-01-17 2028-02-21",
    "TAIWAN": "2026-12-25 01-01 02-02..02-10 03-01 04-05 04-06 04-30 06-09 09-15 09-28 10-11 10-25 12-24 12-31 2028-01-20..2028-01-28 2028-02-28",
    "JAPAN": "2026-12-31 01-01 01-11 02-11 02-23 03-22 04-29 05-03..05-05 07-19 08-11 09-20 09-23 10-11 11-03 11-23 12-31 2028-01-03 2028-01-10 2028-02-11 2028-02-23",
    "KOREA": "2026-12-25 2026-12-31 01-01 02-08 02-09 03-01 05-03 05-05 05-13 07-19 08-16 09-14..09-16 10-04 10-11 12-27 12-31 2028-01-26..2028-01-28 2028-03-01",
    "HK": "2026-12-25 01-01 02-08 02-09 03-26 03-29 04-05 05-13 06-09 07-01 09-16 10-01 10-08 12-27 2028-01-26..2028-01-28",
    "UK": f"2026-12-25 2026-12-28 01-01 {EASTER} 05-03 05-31 08-30 12-27 12-28 2028-01-03",
    "SWEDEN": f"{NEW_YEAR} 01-06 {EASTER} 05-06 06-25 2028-01-06",
    "CANADA": "2026-12-25 2026-12-28 01-01 02-15 03-26 05-24 07-01 08-02 09-06 10-11 12-27 12-28 2028-01-03 2028-02-21",
    "EURONEXT PARIS": f"2026-12-25 01-01 {EASTER}", "BORSA ITALIANA": f"2026-12-24 2026-12-25 2026-12-31 01-01 {EASTER}",
    "OSLO BORS": f"{NEW_YEAR} 03-25 {EASTER} 05-06 05-17", "XETRA": f"{NEW_YEAR} {EASTER}", "SIX": f"{NEW_YEAR} {EASTER} 05-06 05-17",
    "NASDAQ COPENHAGEN": f"{NEW_YEAR} 03-25 {EASTER} 05-06 05-07 05-17", "NASDAQ HELSINKI": f"{NEW_YEAR} 01-06 {EASTER} 05-06 06-25 12-06 2028-01-06",
    "ECB": f"2026-12-25 01-01 {EASTER}",
}.items()}


def last_day(calendar, moment):
    day = moment.date()
    while day.weekday() > 4 or day in CLOSED[calendar]:
        day -= DAY
    return day


class World:
    """Every feed as its exchange would fill it at `now`. frozen: {feed: the day it goes on returning}; dead: feeds without an answer."""

    def __init__(self, monkeypatch, root):
        self.root, self.now, self.text, self.parsed, self.frozen, self.dead = root, None, None, (None, None), {}, set()
        self.symbols = {m: {f"{m[0]}{i}.{s}": (f"{m[0]}{i}", "X") for i in range(4)} for m, s in {"JAPAN": "T", "KOREA": "KS", "HK": "HK", "CANADA": "TO", "UK": "L"}.items()}
        self.symbols["EUROPE"] = {f"{x[:3]}{i}.EU".replace(" ", "-"): (f"{x}|{i}", "X") for x in ("XETRA", "SIX", "NASDAQ COPENHAGEN", "NASDAQ HELSINKI") for i in range(4)}
        world = self

        class Clock(datetime):
            @classmethod
            def now(cls, tz=None):
                return world.now
        (root / "data/cache").mkdir(parents=True)
        self.options = root / health.TAIFEX_FILES[0]
        self.options.write_text("{}")
        self.database = store.connect(":memory:")
        for name, value in {"datetime": Clock, "build": functools.partial(prices.build, self.feed), "_spark": self.spark, "yahoo_symbols": lambda *a: self.symbols,
                            "_rj": lambda path: json.loads(self.text), "write_cache_atomic": lambda path, doc: setattr(self, "text", json.dumps(doc)),
                            "MINIMUM_ROWS": dict.fromkeys(prices.MINIMUM_ROWS, 2), "_a5": dict.fromkeys(prices._a5, 2), "YAHOO_STATE": root / "rate.json",
                            "ThreadPoolExecutor": lambda n: contextlib.nullcontext(types.SimpleNamespace(map=map))}.items():
            monkeypatch.setattr(prices, name, value)
        monkeypatch.setattr(cp, "rjson", self.read)
        monkeypatch.setattr(store, "open_runtime_store", lambda path: self.database)
        monkeypatch.setattr(store, "close_safely", lambda conn: None)

    def read(self, path):
        if "taifex" in path.name:  # the option file of a day is out the next morning, at 07:30 in Taipei
            return {"items": [{"trade_date": str(last_day("TAIWAN", self.now - timedelta(hours=23.5)))}]}
        if self.parsed[0] is not self.text:
            self.parsed = self.text, json.loads(self.text)
        return self.parsed[1]

    def day(self, feed, calendar, minutes):
        """The last session `minutes` after midnight UTC, the time at which the feed has it."""
        if feed in self.dead:
            raise OSError(feed)
        return min(last_day(calendar, self.now - timedelta(minutes=minutes)), self.frozen.get(feed, LAST))

    def feed(self, url):
        name = "twse-day-all" if url == prices.TWSE_CSV else next((f for f, (_, u) in prices.FEEDS.items() if u == url), "nasdaq-us-screener")
        market = prices.FEEDS[name][0]
        price = lambda day, i: str(100 + (day.toordinal() + i) % 7)
        if market == "EUROPE":
            rows = [(x, i, self.day(name, x, 1050)) for x in ("EURONEXT PARIS", "BORSA ITALIANA", "OSLO BORS") for i in range(9 if "PARIS" in x else 3)]
            place = {v: k for k, v in prices._y.items()}
            head = ["Name", "ISIN", "Symbol", "Market", "Currency", "", "", "", "last Price", "last Trade MIC Time", "", "", "", "Closing Price", "Closing Price DateTime"]
            return "\n".join([";".join(head)] + [";".join(["n", "i", f"E{i}", place[x], "EUR", "", "", "", "", "", "", "", "", price(d, i), f"{d:%d/%m/%Y}"]) for x, i, d in rows]).encode()
        day = self.day(name, market, {"US": 1300, "TAIWAN": 420}.get(market, 1050))
        if market == "US":
            return json.dumps({"data": {"asof": f"{day:%b} {day.day}, {day.year}", "rows": [{"symbol": f"U{i}", "lastsale": price(day, i)} for i in range(4)]}}).encode()
        if market == "TAIWAN":  # TPEX has the more rows, as in life
            made = f"{day.year - 1911}{day:%m%d}"
            if name == "twse-day-all":
                return ("日期,證券代號,證券名稱,成交股數,成交金額,開盤價,最高價,最低價,收盤價,漲跌價差,成交筆數\n" + "\n".join(f"{made},{1101 + i},n,1,1,1,1,1,{price(day, i)},0,1" for i in range(50))).encode()
            return json.dumps([{"Date": made, "SecuritiesCompanyCode": str(3101 + i), "Close": price(day, i), "Change": "0"} for i in range(60)]).encode()
        if market == "SWEDEN":  # the list has no dates, but a few rows carry one that is days old
            return json.dumps({"data": {"instrumentListing": {"rows": [{"symbol": f"{name[-4:]}{i}", "lastSalePrice": price(day, i), **({"tradesUpdatedAt": str(day - 9 * DAY)} if i == 1 else {})} for i in range(6)]}}}).encode()
        return json.dumps([{"tidm": f"{'U' if 'main' in name else 'A'}{i}", "price": price(day, i), "tradesUpdatedAt": f"{day}T16:35:00"} for i in range(4)]).encode()

    def spark(self, batch, attempt=0):
        answer = {}
        for symbol in batch:
            market, (key, _) = next((m, s[symbol]) for m, s in self.symbols.items() if symbol in s)
            calendar = key.partition("|")[0] if market == "EUROPE" else market
            day = self.day("yahoo-" + market, calendar, prices.CLOSE_UTC[market] - 10)
            answer[symbol] = [(str(last_day(calendar, datetime.combine(day - DAY, datetime.min.time()))), 100.0), (str(day), 100.0 + day.toordinal() % 7)], 1.0
        return answer

    def step(self, now):
        """One collector run, then the health rows: {market: reason} and the option file."""
        self.now = now
        old = json.loads(self.text)["shards"] if self.text else {}
        if not old or any(prices.close_due(m, cp.parse_utc_iso(s["generated_at"]), now, s) for m, s in old.items()) or now - cp.parse_utc_iso(json.loads(self.text)["generated_at"]) >= timedelta(hours=8):
            prices.main([])
            taiwan = json.loads(self.text)["shards"].get("TAIWAN") or {"rows": {}}
            for symbol in ("2330.TW", "6488.TWO"):  # the job after this one puts the closes of both lists into the price database
                closes = [r[2] for r in taiwan["rows"].values() if ("twse" in taiwan["sources"][r[-1]]["id"]) == (symbol == "2330.TW")]
                if closes:
                    self.database.execute("INSERT OR IGNORE INTO prices_daily(symbol,trade_date,close,adj_close) VALUES(?,?,1,1)", (symbol, max(closes)))
        os.utime(self.options, (now.timestamp(),) * 2)
        said = {}
        for name, check in {**{m: health.closes(m) for m in health.MARKET_ZH}, "TAIFEX": health.taifex}.items():
            try:
                check(self.root, now)
            except health.Problem as problem:
                said[name] = problem.args[1]
        return said


def walk(world, first, last, hours=(1, 7, 10, 15, 19, 23)):
    for n in range((last - first).days + 1):
        for hour in hours:
            yield (now := datetime.combine(first + n * DAY, datetime.min.time(), UTC) + timedelta(hours=hour, minutes=20)), world.step(now)


@pytest.mark.parametrize("first,last", [(FIRST - 2 * DAY, date(2027, 7, 31)), (date(2027, 7, 30), LAST)])
def test_every_day_until_march_2028(monkeypatch, tmp_path, first, last):
    world = World(monkeypatch, tmp_path)
    sizes = {}
    for now, said in walk(world, first, last):
        if now.date() < first + 2 * DAY:
            continue
        # nobody cries wolf: every feed is alive, so no closed day, half day or first day after a closure may look like a fault
        assert said == {}, now
        pool = last_day("US", now - DAY)  # the pool works on the last US session before today
        for market, shard in world.read(Path("x"))["shards"].items():
            assert sizes.setdefault(market, len(shard["rows"])) == len(shard["rows"]), (now, market)  # a long closure loses no row
            for key, row in shard["rows"].items():
                calendar = key.partition("|")[0] if market == "EUROPE" else market
                if market != "SWEDEN":
                    # the close of every session is there within three hours, and no closed day ever gets one
                    assert date.fromisoformat(row[2]) in {last_day(calendar, now - timedelta(minutes=prices.CLOSE_UTC[market] + late)) for late in (0, 180)}, (now, key, row)
                    # dynamic_pool.liquidity and liquidity_screen drop a price that is more than ten days older than the pool
                    assert (pool - date.fromisoformat(row[2])).days <= 10, (now, key)
        assert prices.last_session(0, now, "US") == last_day("US", now)
        # ECB rates come out at 15:00 UTC, the revenue of a month on the 17th or the next working day
        assert health._quotes({"summary": {"quoted": 1, "total_symbols": 1}, "fx": {"ecb_as_of": str(last_day("ECB", now - timedelta(hours=15)))}}, now) is None
        listed = date(now.year, now.month, 17)
        while listed.weekday() > 4 or listed in CLOSED["TAIWAN"]:
            listed += DAY
        month = now.date().replace(day=1) - DAY
        month = month if now.date() > listed else month.replace(day=1) - DAY
        assert health._revenue_month({"tw_months": {"2330.TW": {f"{month:%Y-%m}": {}}}}, now) is None, now


@pytest.mark.parametrize("market,since,frozen,dead,heard", [
    ("TAIWAN", "2027-03-09", "twse-day-all", "", 0), ("TAIWAN", "2027-03-09", "tpex-daily-close", "", 0),
    ("TAIWAN", "2027-02-02", "twse-day-all", "", 9),  # the last file before Lunar New Year: heard on the evening of the first session after it
    ("TAIWAN", "2027-03-09", "", "twse-day-all", 0), ("EUROPE", "2027-03-09", "yahoo-EUROPE", "", 4), ("EUROPE", "2027-03-09", "", "euronext-equities", 0),
    ("UK", "2027-03-09", "", "lse-main-market", 0), ("SWEDEN", "2027-03-09", "", "nasdaq-stockholm-main", 0), ("KOREA", "2027-09-14", "yahoo-KOREA", "", 8)])  # the day before Chuseok
def test_a_feed_that_stops_is_heard_and_stays_heard(monkeypatch, tmp_path, market, since, frozen, dead, heard):
    world, since = World(monkeypatch, tmp_path), date.fromisoformat(since)
    for now, said in walk(world, since - 4 * DAY, since + 16 * DAY, (1, 9, 15, 23)):
        if now.date() == since - DAY and now.hour == 23:
            assert market not in said, now
            world.frozen, world.dead = {frozen: last_day(market if market in CLOSED else "XETRA", now)} if frozen else {}, {dead}
        if now >= datetime.combine(since + heard * DAY, datetime.min.time(), UTC) + timedelta(hours=26):
            assert said.get(market), now


def test_two_dated_rows_do_not_reject_the_list_of_stockholm(monkeypatch):
    """2026-12-22: two of 739 rows carried a date, first 12-21 and an hour and a half later 12-18."""
    monkeypatch.setattr(prices, "MINIMUM_ROWS", dict.fromkeys(prices.MINIMUM_ROWS, 5))

    def feed(price, day):
        rows = [{"symbol": f"S{i}", "lastSalePrice": str(price), **({"tradesUpdatedAt": day} if i < 2 else {})} for i in range(99)]
        return lambda url: json.dumps({"data": {"instrumentListing": {"rows": rows}}}).encode() if "nordic" in url else 1 / 0
    old = prices.build(feed(100, "2026-12-21"), datetime(2026, 12, 22, 0, 49, tzinfo=UTC))["shards"]
    assert prices.build(feed(103, "2026-12-18"), datetime(2026, 12, 22, 22, 20, tzinfo=UTC), old)["shards"]["SWEDEN"]["rows"]["S50"][0] == 103


@pytest.mark.parametrize("minutes,closes", [(50, [("2027-11-17", 100.0), ("2027-11-18", 111.0)]), (20, [("2027-11-17", 100.0)])])
def test_a_price_of_the_last_half_hour_is_not_a_close(monkeypatch, minutes, closes):
    """Seoul at 07:20 UTC: on 2026-12-24 every last trade was 50 minutes old and stayed so during the after-hours trading; on exam day it is still open."""
    now = datetime(2027, 11, 18, 7, 20, tzinfo=UTC).timestamp()
    chart = {"meta": {"gmtoffset": 32400, "regularMarketTime": now - minutes * 60, "regularMarketPrice": 111.0}, "timestamp": [now - 86400, now - 7200],
             "indicators": {"quote": [{"close": [100.0, 110.0]}]}}
    monkeypatch.setattr(prices, "default_http_fetch", lambda url: (json.dumps({"spark": {"result": [{"symbol": "A.KS", "response": [chart]}]}}).encode(), ""))
    monkeypatch.setattr(prices, "time", types.SimpleNamespace(time=lambda: now))
    assert prices._spark(["A.KS"])["A.KS"][0] == closes


def test_a_13f_on_the_day_after_presidents_day_is_in_time():
    assert [collect.filing_lag("2026-12-31", day)["late_days"] for day in ("2027-02-16", "2027-02-17")] == [0, 1]
