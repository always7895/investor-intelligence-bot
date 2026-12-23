"""v19.5.0 owner N7: news feeds, the company a headline belongs to, its newest headline, and the heat count."""
import json
import random
import sys
import urllib.error
from collections import Counter
from datetime import datetime, timedelta, timezone
from email.message import Message
from email.utils import format_datetime
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import company_news as news  # noqa: E402
import v345_collect as collect  # noqa: E402

NOW = datetime(2026, 12, 24, 3, 20, tzinfo=timezone.utc)
CONFIG = json.loads((ROOT / "config/news-radar-v1.json").read_text(encoding="utf-8"))
FEEDS = CONFIG["rss"]["feeds"]
LISTED = {"MU": (723125, "MICRON TECHNOLOGY INC"), "NVDA": (1045810, "NVIDIA CORP"), "STI": (1, "Solidion Technology Inc."), "ENGY": (2, "Expion Energy Inc"), "AMAT": (6951, "APPLIED MATERIALS INC /DE"), "V": (3, "VISA INC.")}
RECORDS = [{"cik": cik, "name": name, "tickers": [ticker], "exchange": "Nasdaq"} for ticker, (cik, name) in LISTED.items()]
WIRE = "https://www.globenewswire.com/news-release/2026/12/17/3424043/14450/en/release.html"


def matcher():
    made = collect.Matcher(RECORDS, CONFIG)
    made.trusted = {723125, 1045810}
    news.add_short_names(made)
    return made


def item(title, link=WIRE, hours=1, issuer="", tags=(), lead="", extra=""):
    stock = "".join(f'<category domain="https://www.globenewswire.com/rss/stock">{tag}</category>' for tag in tags)
    when = format_datetime(NOW - timedelta(hours=hours))
    return f"<item><title><![CDATA[{title}]]></title><link>{link}</link>{stock}<description><![CDATA[{lead}]]></description><pubDate>{when}</pubDate><contributor><![CDATA[{issuer}]]></contributor>{extra}</item>"


def rss(*items):
    return f"<rss><channel>{''.join(items)}</channel></rss>"


def rows(feed, *items, chinese=None, days=30):
    return news.rows(rss(*items), FEEDS[feed], matcher(), chinese, NOW, days, Counter())


def companies(feed, *items, **more):
    return [row[2] for row in rows(feed, *items, **more)]


def test_every_feed_states_its_terms_and_reads_few_pages():
    for name, feed in FEEDS.items():
        assert "checked 20" in feed["terms"] and feed["label"] and feed["kind"] in ("issuer", "company", "names", "halts"), name
        assert feed["requests_per_run"] == len(feed["urls"]) and all(url.startswith("https://") for url in feed["urls"]), name
        assert (feed["kind"] == "company") == ("company" in feed), name
    assert sum(len(feed["urls"]) for feed in FEEDS.values()) <= 16 and CONFIG["rss"]["min_interval_seconds"] >= 1.5


def test_a_press_release_belongs_to_its_sender_only():
    lead = "DALLAS /PRNewswire/ -- Solidion Technology, Inc. (NASDAQ: STI) bought a business of Expion Energy (NASDAQ: ENGY)."
    assert companies("prnewswire", item("Solidion Technology Completes Acquisition", issuer="Solidion Technology, Inc.", lead=lead)) == [1]
    assert companies("prnewswire", item("Micron Technology Investors: Contact the Firm", issuer="Kessler Topaz, LLP", lead="Micron Technology (NASDAQ: MU)")) == []
    assert companies("globenewswire", item("Acme Works With NVIDIA", issuer="Acme Ltd.", tags=["TSX-V:ACM"])) == []
    assert companies("globenewswire", item("Micron Reports", issuer="Micron Technology, Inc.", tags=["Nasdaq:MU"])) == [723125]
    assert companies("globenewswire", item("Applied Materials Pays a Dividend", issuer="Applied Materials, Inc.")) == [6951]
    assert rows("globenewswire", item("Micron Reports", WIRE.replace("release.html", "micron-" * 30 + "reports.html"), issuer="Micron Technology, Inc."))[0][6] == WIRE
    assert companies("globenewswire", item("Besi Announces a Buyback", issuer="BE Semiconductor Industries N.V.", tags=["Amsterdam:BESI", "Copenhagen:BRF85"])) == ["BESI.AS"]
    assert companies("globenewswire", item("Micron publie ses résultats", issuer="Micron Technology, Inc.", tags=["Nasdaq:MU"], extra="<language>fr</language>")) == []


def test_a_news_headline_needs_the_company_name():
    found = lambda title: companies("cnbc", item(title, "https://www.cnbc.com/a.html"))
    assert found("Micron beats on earnings") == found("Micron's big memory deal") == [723125]
    assert found("Applied Materials and NVIDIA (NASDAQ: NVDA) sign a deal") == [6951, 1045810][::-1]
    assert found("Visa rules change for students") == found("The micron-scale world of dust") == []


def test_chinese_names_are_matched_exactly():
    names = news.ChineseNames([("2330.TW", "台積電"), ("1303.TW", "南亞"), ("5347.TWO", "鴻海"), ("5483.TWO", "中美晶"), ("8906.TWO", "花王"), ("4958.TW", "臻鼎-KY"), (723125, "美光科技"), ("1.TW", "同名"), ("2.TW", "同名"), ("8299.TWO", "群聯")], CONFIG["confusable_zh"])
    cases = {
        "外資連三日賣超台積電": {"2330.TW"},
        "鴻海、群聯領漲": {"5347.TWO", "8299.TWO"},
        "市場傳鴻海增資": set(),  # two characters inside a clause may be part of another word
        "東南亞訂單回升": set(),
        "花王推出新品": set(),
        "中美晶片戰升溫": set(),
        "中美晶擴產": {"5483.TWO"},
        "臻鼎股價創高": {"4958.TW"},
        "關稅衝擊 美光可能被錯殺": {723125},
        "同名公司大漲": set(),
    }
    assert {title: names.find(title) for title in cases} == cases


def test_one_release_over_two_wires_counts_once(tmp_path):
    rng = random.Random(195)
    vocabulary = "Micron Reports Record Results Opens New York Site Expands Memory Output Names Chief Officer".split()
    for trial in range(40):
        titles = {" ".join(rng.sample(vocabulary, rng.randint(4, 9))) for _ in range(rng.randint(1, 6))}
        found = []
        for title in titles:
            for wire in rng.sample(["globenewswire", "prnewswire"], rng.randint(1, 2)):
                sent = title.replace(" ", rng.choice([" ", "  ", ", ", "® "]))
                sent = rng.choice([sent, sent.upper()])
                found += rows(wire, item(sent, f"https://{wire}.example/{rng.random()}", rng.randint(1, 20), "Micron Technology, Inc.", ["Nasdaq:MU"]))
        heat, _ = collect.heat_rows(collect._r4(tmp_path / str(trial), NOW.date(), 7, news.for_heat(found, NOW, 3)), 10)
        assert [(row["cik"], row["mentions"], row["n_sources"], row["gate_ok"]) for row in heat] == [(723125, len(titles), 1, False)]


def test_the_newest_headline_of_each_company_is_kept_and_short():
    rng = random.Random(7)
    for _ in range(60):
        sent = [(rng.choice(["Micron", "Applied Materials"]), rng.randint(1, 60) * 24, " ".join("word" * rng.randint(1, 5) for _ in range(rng.randint(1, 14)))) for _ in range(rng.randint(1, 12))]
        half = rng.randint(0, len(sent))
        store = {}
        for part in (sent[:half], sent[half:]):
            store = news.newest(rows("globenewswire", *(item(f"{name} {text}", hours=hours, issuer=f"{name} Technology" if name == "Micron" else name) for name, hours, text in part), days=99), store, NOW, 30)
        for name, cik in (("Micron", "723125"), ("Applied Materials", "6951")):
            ages = [hours for who, hours, _ in sent if who == name and hours <= 30 * 24]
            assert (cik in store) == bool(ages)
            if ages:
                assert store[cik][0] == collect._iso(NOW - timedelta(hours=min(ages))) and 0 < len(store[cik][1]) <= 60
    assert [len(news.short("台" * n)) for n in (59, 60, 61, 200)] == [59, 60, 60, 60]
    cards = news.event_rows({"news": {**store, "723125": ["2026-12-23T08:00:00Z", "Micron opens a site", "GlobeNewswire", WIRE], "2330.TW": ["2026-12-22T08:00:00Z", "台積電擴廠", "中央社", WIRE]}}, RECORDS)
    assert cards["MU"] == ["2026-12-23", "0", "Micron opens a site", "GlobeNewswire", WIRE] and cards["2330.TW"][2] == "台積電擴廠"


def test_halts_say_whether_trading_is_back():
    halt = lambda code, resumed="": item("MU", "", extra=f"<IssueSymbol>MU</IssueSymbol><ReasonCode>{code}</ReasonCode><ResumptionTradeTime>{resumed}</ResumptionTradeTime>")
    assert [row[4] for row in rows("nasdaq_halts", halt("T1"), halt("T12", "11:16:32"), halt("LUDP"))] == ["公告停牌：等待公司發布重大消息", "曾停牌（交易所要求公司補充說明），已恢復交易"]


def test_an_unchanged_feed_is_not_sent_again(monkeypatch):
    asked = []

    class Response:
        headers = Message()

        def __enter__(self):
            return self

        def __exit__(self, *_):
            return False

        def read(self, size):
            return rss(item("Micron Reports", issuer="Micron Technology, Inc.")).encode()

    Response.headers["ETag"] = '"v1"'

    def respond(request, timeout):
        asked.append(request.get_header("If-none-match"))
        if asked[-1] == '"v1"':
            raise urllib.error.HTTPError(request.full_url, 304, "Not Modified", Message(), None)
        return Response()

    monkeypatch.setattr(news.cp._SAFE_OPENER, "open", respond)
    read = lambda cached: news.read(lambda url, seen: news.fetch(url, "test", seen, 10**6), WIRE, cached, FEEDS["globenewswire"], matcher(), None, NOW, 30, Counter())
    first, state = read({})
    again, same = read({"obs": first, **state})
    assert asked == [None, '"v1"'] and first == again and len(first) == 1 and same == state
    read({"obs": first, **state, "rules": 0})
    assert asked[-1] is None
    monkeypatch.setattr(news.cp._SAFE_OPENER, "open", lambda request, timeout: (_ for _ in ()).throw(urllib.error.HTTPError(WIRE, 503, "", Message(), None)))
    with pytest.raises(urllib.error.HTTPError):
        read({"obs": first, **state})


def test_a_run_exports_headlines_and_survives_a_dead_feed(tmp_path):
    root = tmp_path / "runtime"
    cache = root / "data/cache"
    (cache / "tw_monthly_feeds").mkdir(parents=True)
    (cache / "tw_monthly_feeds/twse.json").write_text(json.dumps([{"公司代號": "2330", "公司名稱": "台積電"}]), encoding="utf-8")
    (cache / "active_pool.json").write_text(json.dumps({"bottleneck_watchlist": [{"symbol": "NVDA"}, {"symbol": "2330.TW"}]}), encoding="utf-8")
    table = tmp_path / "tickers.json"
    table.write_text(json.dumps({"fields": ["cik", "name", "ticker", "exchange"], "data": [[cik, name, ticker, "Nasdaq"] for ticker, (cik, name) in LISTED.items()]}), encoding="utf-8")
    pages = {
        "globenewswire": rss(item("Micron Opens a Site", issuer="Micron Technology, Inc.", tags=["Nasdaq:MU"])),
        "prnewswire": rss(item("MICRON OPENS A SITE", issuer="Micron Technology, Inc.")),
        "ltn.com.tw": rss(item("法人看好台積電\x08", "https://ec.ltn.com.tw/article/1", hours=2)),
        "rsscna": rss(item("Nvidia adds suppliers", "https://www.cna.com.tw/news/1", hours=2), item("Applied Materials hires", "https://www.cna.com.tw/news/2", hours=100)),
    }

    def fetch(url):
        if url.endswith("robots.txt"):
            return b"User-agent: *\nAllow: /\n"
        if "cnbc" in url:
            raise OSError("down")
        return next((page for host, page in pages.items() if host in url), rss()).encode()

    def no_sec(url):
        raise OSError("down")

    def run(now):
        result = collect.collect(root, now, force=True, fetch=fetch, sec_fetch=no_sec, sleep_fn=lambda seconds: None, tickers_file=table, config=CONFIG)
        return result, collect._old_payload(root, "news_radar", now)

    result, payload = run(NOW)
    assert result["status"] == "OK" and payload["sources"]["cnbc"]["status"] == "FAILED"
    assert [(row["cik"], row["mentions"]) for row in payload["heat"]] == [(723125, 1), (1045810, 1)] and "6951" in payload["news"]
    kept = [json.loads(path.read_text(encoding="utf-8")) for path in (cache / "news_radar/http").glob("*.json")]
    assert kept and all(entry["rules"] == news.RULES and "seen" in entry for entry in kept if "obs" in entry)
    assert payload["news"]["723125"][1].lower() == "micron opens a site"
    assert payload["news"]["2330.TW"][1:] == ["法人看好台積電", "自由時報", "https://ec.ltn.com.tw/article/1"]
    pages.clear()
    _, later = run(NOW + timedelta(hours=30))
    assert later["news"] == payload["news"]
    assert run(NOW + timedelta(days=31))[1]["news"] == {}
