"""Gap audit G3: an outside source that stops, or keeps sending the same old thing, is named; and a broken list does no harm."""
import json
import sys
import urllib.error
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

import pytest

REPO = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(REPO / "scripts"), str(REPO / "tests")]
import build_identity_shards as directory
import build_price_shards as prices
import company_news
import core_primitives as cp
import industry_rotation as events
import nonus_events
import source_health as health
import source_silence as silence
import v345_collect as collect

START = datetime(2026, 12, 24, 6, 40, tzinfo=timezone.utc)
NEWS = json.loads((REPO / "config/news-radar-v1.json").read_text("utf-8"))["rss"]["feeds"]


def write(root, name, doc):
    path = Path(root) / "data/cache" / name
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(doc, ensure_ascii=False), "utf-8")


def caches(root, say, write=write):
    """Every cache the marks are read from. say(feed) is what the feed brought last, None when it gave no answer."""
    (root / "config").mkdir(parents=True, exist_ok=True)
    (root / "config/news-radar-v1.json").write_bytes((REPO / "config/news-radar-v1.json").read_bytes())
    write(root, "identity_shards_latest.json", {"feeds": [
        {"id": f, "sha256": say(f) or "old", **({} if say(f) else {"carried_forward": True})} for f in directory.FEEDS if f != "hkex-zh"]})
    shards = {}
    for feed, (market, _) in prices.FEEDS.items():
        shard, new = shards.setdefault(market, {"sources": [], "rows": {}}), say("price:" + feed)
        shard["sources"].append({"id": feed, **({} if new else {"partial_carry": True})})
        for i in range(3):  # the Nordic lists have prices and no dates
            shard["rows"][f"{feed}{i}"] = [new or 1.0, None, None if market == "SWEDEN" else new, "X", len(shard["sources"]) - 1]
    write(root, "price_shards_latest.json", {"shards": shards})
    ecb = {c: {"as_of": "x", "source": "eu_ecb_fx_reference_cross"} for c in prices.TARGET_CURRENCIES if c not in ("TWD", "SAR")}
    write(root, "prices/latest.json", {"fx": {"ecb_as_of": say("ecb"), "rates": {**ecb, **{c: {"as_of": say("rate:" + c), "source": "yahoo_fx_fallback_unofficial"} for c in ("TWD", "SAR") if say("rate:" + c)}}}})
    write(root, "news_radar/latest.json", {"payload": {"sources": {
        f: {"status": "OK", "newest": say(("newsroom:" if NEWS.get(f, {}).get("kind") == "company" else "") + f) or ""} for f in [*NEWS, "sec_8k", "sec_form4", "sec_13d"]}}})
    entry = lambda url, feed: {"source": url, "status": "RETRIEVED_METADATA" if say(feed) else "UNAVAILABLE", **({"source_sha256": say(feed)} if say(feed) else {})}
    write(root, "public_event_research_latest.json", {"retrieved_at": (say("notices:SEC_SUBMISSIONS") or "") + "T01:20:40Z", "source_status": [
        {"source": "https://www.sec.gov/Archives/edgar/daily-index/today.idx", "status": "UNAVAILABLE"},
        {"source": "SEC_SUBMISSIONS", "status": "RETRIEVED_METADATA" if say("notices:SEC_SUBMISSIONS") else "UNAVAILABLE"},
        *(entry(f"https://{h}/list", "notices:" + h) for h in ("www.sec.gov", "openapi.twse.com.tw", "www.tpex.org.tw", "dart.fss.or.kr"))]})
    write(root, "nonus_events_latest.json", {"rows": {f: [[say(f) or "2026-12-01", "0", "text", f, "https://"]] for f in ("TWSE", "TPEx", "DART", "AFM")},
                                             "sources": {f: {"status": "OK" if say(f) else "FAIL"} for f in ("TWSE", "TPEx", "DART", "AFM")}})
    write(root, "tw_regulatory/latest.json", {"payload": {"notices": say("tw-warnings") and {"1101.TW": say("tw-warnings")}}})
    receipts = [{"source": "taiwan_monthly_revenue", "url": f"https://{h}/x", "sha256": say("revenue:" + h), "bytes": 611776} for h in ("openapi.twse.com.tw", "www.tpex.org.tw") if say("revenue:" + h)]
    write(root, "industry_rotation_latest.json", {"receipts": receipts + [{"source": "bls_ppi" if say("bls-ppi") else "bls_ppi_cache", "url": "https://api.bls.gov/", "sha256": "x", "bytes": 9000}],
                                                  **({"treasury_yields": {"date": say("treasury")}} if say("treasury") else {})})
    write(root, "v21/bls_ppi_series.json", {"series": {"PCU1": [["2026-01-01", 1.0], [say("bls-ppi") or "2026-10-01", 2.0]]}})
    write(root, "universe_prices/latest.json", {"payload": {"names": {"MU": {"s": "OK", "u": say("yahoo-history") or ""}, "X": {"s": "FETCH_FAILED"}}}})
    write(root, "nonsec_fundamentals/latest.json", {"payload": {"fetched_at": {"SAP.DE": say("yahoo-fundamentals") or ""}, "tw_ytd_state": {f"1101.{s}|2026|Q3": {"end": say("quarters:" + s)} for s in ("TW", "TWO") if say("quarters:" + s)}}})
    tickers = root.parent / "Cache/sec_companyfacts/company_tickers.json"
    tickers.parent.mkdir(parents=True, exist_ok=True)
    tickers.write_text(say("company-list") or "", "utf-8")
    write(root, "sec_filings/latest.json", {"payload": {"records": {"MU": {"k8": [[say("8-K"), "8.01"]] if say("8-K") else []}, "X": {"st": "NO_CIK"}}}})
    write(root, "universe_prices/fullindex/2026Q4.json", {"filers": {"1": [say("filing-index") or "", "10-K", "A"]}})
    write(root, "leopold_13f_t10_latest.json", {"filing": {"period": say("13f") or "2025-01-01"}})
    write(root, "../v342-options/market_quotes_options.json", {"generated_at": (say("options:US") or say("options:STOCKHOLM") or "2026-01-01") + "T00", "collection": {"chain_health": {
        m: {"read": 5, "healthy": 5 if say("options:" + m) else 0} for m in ("US", "STOCKHOLM")}}})
    write(root, "taifex_underlyings_latest.json", {"generated_at": say("taifex-contracts")})
    for feed, name in (("options-universe", "options_universe.json"), ("company-profile", "company_profile_latest.json")):
        write(root, name, {"generated_at": say(feed) or ""})
    write(root, "revenue_consensus_quarterly.json", {"MU": [{"captured_at": say("consensus") or ""}]})
    write(root, "earnings_dates_latest.json", {"rows": {"MU": ["2027-01-01", 1, "yahoo", say("earnings-dates") or ""]}})


@pytest.fixture
def day_after_day(tmp_path, monkeypatch):
    """run(now, say): one collector run. The caches stay in memory, or a year of runs would take minutes."""
    root, docs = tmp_path / "rt", {}
    monkeypatch.setattr(silence.cp, "rjson", lambda path: docs[path.name if path.parent.name == "cache" else f"{path.parent.name}/{path.name}"])
    keep = lambda _, name, doc: docs.__setitem__("/".join(name.split("/")[-2:]), doc)
    (root / "data/cache/universe_prices/fullindex").mkdir(parents=True)
    (root / "data/cache/universe_prices/fullindex/2026Q4.json").write_text("")

    def run(now, say):
        caches(root, say, keep)
        silence.watch(root, now)
        return silence.silent(root, now)
    return root, run


def rhythm(feed, day):
    """The date of the newest record of a healthy feed, with the longest pauses it has in a year."""
    if feed == "13f" or feed.startswith("quarters:"):  # the last quarter whose reports are due by now
        year = 15 + 90 * (feed != "13f")  # days after 1 January at which the reports of the year are in
        due = [(date(y, 1, 1) + timedelta(year + 31 * (feed == "13f")), date(y - 1, 12, 31)) for y in (2027, 2028)]
        due += [(date(y, m + 2, 17), date(y, m, d)) for y in (2026, 2027) for m, d in ((3, 31), (6, 30), (9, 30))]
        return str(max(end for at, end in due if at <= day))
    if feed.startswith(("newsroom:", "AFM")):  # one release a quarter
        return str(date(day.year, (day.month - 1) // 3 * 3 + 1, 1))
    if feed.startswith(("jpx", "lse", "six", "sse", "bls", "revenue:")):  # once a month
        return str(max(d for d in (day.replace(day=17), (day.replace(day=1) - timedelta(1)).replace(day=17)) if d <= day))
    taiwan = feed.startswith(("twse", "tpex", "price:t", "TW", "TP", "notices:openapi", "notices:www.tpex", "tw-"))
    closed = {(12, 25), (1, 1)} | ({(12, 24), (12, 31), (1, 6), (3, 26), (3, 29), (5, 6), (6, 25)} if feed.startswith("price:nasdaq-stockholm") else set())
    while day.weekday() > 4 or (day.month, day.day) in closed or taiwan and date(2027, 2, 3) <= day <= date(2027, 2, 14):
        day -= timedelta(1)
    return str(day)


def test_the_marks_come_out_of_the_files_on_disk(tmp_path):
    root = tmp_path / "rt"
    caches(root, lambda feed: "2026-12-24")
    good = silence.marks(root, START)
    assert len(good) == 80 and all(good.values()) and {k.partition("/")[0] for k in good} <= {c.source for c in health.CHECKS}
    caches(root, lambda feed: None)
    assert not any(silence.marks(root, START).values())
    for path in (root / "data").rglob("*.json"):  # a damaged file is a case for source_health, and never stops the collector
        path.write_text("[" * 9, "utf-8")
    (root.parent / "Cache/sec_companyfacts/company_tickers.json").unlink()
    silence.watch(root, START)
    assert not (root / silence.STATE).exists()
    for text in ("[1]", '{"a": 1, "b": [1, 2, 3], "c": ["x", "2026-12-24", "nonsense"]}', "\0" * 40):
        (root / silence.STATE).write_text(text, "utf-8")
        assert silence.silent(root, START) == {}
        silence.watch(root, START)


def test_a_healthy_feed_is_not_named_once_in_a_year(day_after_day):
    _, run = day_after_day
    for n in range(365):
        now = START + timedelta(n)
        assert run(now, lambda feed: rhythm(feed, now.date())) == {}, now


def test_every_feed_that_stops_or_freezes_is_named_and_no_other(day_after_day):
    """Dead: four days later. Frozen, that is an answer that never changes: after the pause that is normal for this feed."""
    root, run = day_after_day
    fresh = lambda now: lambda feed: str(now.date())
    run(START, fresh(START))
    feeds = list(json.loads((root / silence.STATE).read_text("utf-8")))
    assert len(feeds) == 80
    for key in feeds:
        row, _, feed = key.partition("/")
        pause = next((days for days, names in silence.OTHER if silence.re.match(names, feed)), silence.PAUSE_DAYS)
        for what, answer, limit in (("no answer", None, silence.CLOSED_DAYS.get(feed, silence.NO_ANSWER_DAYS)), ("nothing new", "2026-12-24", pause)):
            if feed.startswith("options:") and answer:
                continue  # one file for all chains; build_market_quotes_options refuses an old chain itself
            (root / silence.STATE).unlink()
            run(START, fresh(START))
            say = lambda now: lambda f: answer if f == feed else str(now.date())
            last, late = START + timedelta(limit), START + timedelta(limit + 1)
            assert run(last, say(last)) == {} and run(late, say(late)) == {key: (what, "2026-12-24")}
            assert f"STALE {feed}: {what} since 2026-12-24" in collect.stale_lines(root, late)
            assert health.quiet(root, late) == {row: ("stale", "12-24 起" + ("沒有回應：" if answer is None else "沒有新資料：") + feed, datetime(2026, 12, 24, tzinfo=timezone.utc))}
        assert run(late + timedelta(1), fresh(late + timedelta(1))) == {}  # it is back


# ---- the same with what the jobs really write: their own functions, with a source that is dead, empty, cut off or old

def answers(changed):
    """The synthetic lists of the older tests, some feeds replaced by changed[feed](their usual bytes)."""
    import test_options_and_collectors as older

    names = {url: feed for feed, url in directory.FEEDS.items()}

    def fetch(url):
        feed = names.get(url)
        raw = b"" if feed == "hkex-zh" else older.fetch(url)
        return changed[feed](raw) if feed in changed else raw
    return fetch


def listings(doc, feed):
    at = next((i for i, f in enumerate(doc["feeds"]) if f["id"] == feed), None)
    return sorted(r[0] for shard in doc["symbol_shards"].values() for r in shard["rows"] if r[8] == at)


def dead(raw):
    raise urllib.error.HTTPError("https://example.org/", 503, "", {}, None)


def cut_off(raw):  # what arrives today is a fifth of what arrived yesterday
    return raw


@pytest.mark.parametrize("answer", [dead, lambda raw: b"<html>We have moved</html>", lambda raw: b"[]", cut_off], ids=["dead", "a web page", "empty", "cut off"])
@pytest.mark.parametrize("feed", ["twse-listed", "hkex-listed"])
def test_a_broken_list_keeps_its_listings_harms_no_other_and_is_named(tmp_path, feed, answer):
    build = lambda now, changed, prev: directory.build(answers(changed), now, ({}, None), sec_cache=None, prev=prev)
    path = tmp_path / "rt/data/cache/identity_shards_latest.json"
    path.parent.mkdir(parents=True)

    def mark(doc):
        path.write_text(json.dumps(doc), "utf-8")
        return silence.marks(tmp_path / "rt", START)["公司名稱/" + feed]
    good = build(START, {}, None)
    if answer is cut_off:
        next(f for f in good["feeds"] if f["id"] == feed)["rows"] *= 5
    assert mark(good) and len(listings(good, feed)) > 500
    later = START + timedelta(hours=24)
    doc = build(later, {feed: answer}, good)
    assert listings(doc, feed) == listings(good, feed) and mark(doc) is None
    assert {f["id"] for f in doc["feeds"] if f["retrieved_at"] == doc["generated_at"]} == {f["id"] for f in good["feeds"]} - {feed}
    much_later = build(START + timedelta(31), {feed: answer}, doc)
    assert listings(much_later, feed) == listings(good, feed)
    assert bool(mark(much_later)) == (answer is cut_off)  # a market that really shrank counts as it is after 30 days


def test_the_chinese_names_of_hong_kong_do_not_rebuild_the_directory_every_hour(tmp_path):
    from test_options_and_collectors import xlsx

    names = xlsx([["股份代號", "股份名稱"]] + [[f"{i:05d}", "長和"] for i in range(1, 600)])
    path = tmp_path / "doc.json"
    path.write_text(json.dumps(directory.build(answers({"hkex-zh": lambda raw: names}), START, ({}, None), sec_cache=None)), "utf-8")
    assert "hkex-zh" not in json.loads(path.read_text("utf-8"))["skipped_optional_feeds"] and collect._d5(path) == []


def test_a_price_list_cut_off_is_refused_but_a_quiet_day_in_taiwan_is_not():
    nordic = lambda n: json.dumps({"data": {"instrumentListing": {"rows": [{"symbol": f"S{i}", "lastSalePrice": "10", "assetClass": "SHARES"} for i in range(n)]}}}).encode()
    taiwan = lambda n: json.dumps([{"Code": f"{1000 + i}", "ClosingPrice": "10", "Change": "0", "Date": "1151223"} for i in range(n)]).encode()

    def build(rows, prev=None):
        lists = {prices.FEEDS["nasdaq-stockholm-main"][1]: nordic, prices.FEEDS["twse-day-all"][1]: taiwan}
        return prices.build(lambda url: lists[url](rows[lists[url]]), START, prev)
    first = build({nordic: 412, taiwan: 1376})
    second = build({nordic: 300, taiwan: 900}, first["shards"])
    assert "nasdaq-stockholm-main:TOO_SMALL:300" in second["failed"] and not [x for x in second["failed"] if x.startswith("twse")]
    assert "SWEDEN" in build({nordic: 380, taiwan: 900}, first["shards"])["shards"]


def test_the_facts_are_read_with_the_company_list_of_yesterday_when_one_sec_host_is_down(tmp_path):
    import os

    book = tmp_path / "Cache"
    book.mkdir()
    (book / "company_tickers.json").write_text(json.dumps({"0": {"cik_str": 2, "ticker": "CECO", "title": "CECO CORP"}}))
    os.utime(book / "company_tickers.json", (START.timestamp() - 30 * 3600,) * 2)
    fetch = lambda url: dead(url) if "www.sec.gov" in url else json.dumps({"cik": 2, "facts": {}}).encode()
    done = collect.collect_sec_companyfacts(tmp_path / "rt", START, fetch=fetch, limiter=collect.SecRateLimiter(sleep_fn=lambda s: None), batch_size=5, cache_dir=book)
    assert (done["status"], done["fetched"]) == ("OK", 1)


def test_the_small_markets_of_euronext_are_in_the_directory():
    import global_universe as universe

    lines = "Name;ISIN;Symbol;Market;Currency\n" + "\n".join(f"{n};X;{s};{m};EUR" for n, s, m in (
        ("UNIPHAR PLC", "UPR", "Euronext Growth Dublin"), ("SAMBA", "ALSMB", "Euronext Growth Lisbon"), ("HUNTER", "HUNT", "Euronext Expand Oslo"), ("FOREIGN", "XYZ", "Euronext Global Equity Market")))
    rows = directory.parse_feed("euronext-equities", lines.encode())
    assert [universe.identity_to_yahoo_symbol(r[0], r[1], r[2]) for r in rows] == ["UPR.IR", "ALSMB.LS", "HUNT.OL"]


def test_a_new_column_in_the_file_of_euronext_is_not_read_as_a_price():
    head = 'Name;ISIN;Symbol;Market;Currency;"Open Price";"High Price";"low Price";"last Price";"last Trade MIC Time";"Time Zone";Volume;Turnover;"Closing Price";"Closing Price DateTime"'
    row = 'LVMH;FR0000121014;MC;"Euronext Paris";EUR;370;375;369;372.3;"23/12/2026 17:35";CET;393979;146678633.35;372.3;23/12/2026'
    read = lambda *lines: prices.parse_feed("euronext-equities", "\n".join(lines).encode(), "x")
    assert read(head, row) == {"EURONEXT PARIS|MC": [372.3, None, "2026-12-23", "EUR"]}
    with pytest.raises(Exception, match="EURONEXT_CSV_HEADER"):
        read(head.replace("Currency;", "Currency;Segment;"), row.replace("EUR;", "EUR;A;"))


def test_event_sources_that_are_all_dead_do_not_wipe_the_events(tmp_path, monkeypatch):
    out, tickers = tmp_path / "events.json", tmp_path / "tickers.json"
    tickers.write_text(json.dumps({"fields": ["cik", "name", "ticker", "exchange"], "data": [[1045810, "NVIDIA CORP", "NVDA", "Nasdaq"]]}))
    notice = json.dumps([{"公司代號": "2330", "發言日期": "1151223", "主旨 ": "x"}]).encode()
    alive = {"openapi.twse.com.tw"}

    def notices(url):
        if not any(host in url for host in alive):
            raise OSError("down")
        return notice
    monkeypatch.setattr(events, "public_notice_fetcher", lambda: notices)
    monkeypatch.setattr(events, "sec_public_fetcher", lambda: dead)
    run = lambda: events.PE_main(["--refresh-sec", "--ticker-map", str(tickers), "--as-of", "2026-12-24", "--output", str(out)])
    assert run() == 0 and len(before := json.loads(out.read_text("utf-8"))["events"]) >= 1
    found = silence._notices(lambda name: json.loads(out.read_text("utf-8")), None, START)
    assert {k for k, v in found.items() if v} == {"notices:openapi.twse.com.tw"} and len(found) == 5
    alive.clear()
    assert run() == 1 and json.loads(out.read_text("utf-8"))["events"] == before


def test_a_news_feed_is_as_new_as_its_newest_item_also_when_it_names_no_listed_company(tmp_path):
    from test_v195_N7 import CONFIG, LISTED, NOW, item, rss

    table = tmp_path / "tickers.json"
    table.write_text(json.dumps({"fields": ["cik", "name", "ticker", "exchange"], "data": [[c, n, t, "Nasdaq"] for t, (c, n) in LISTED.items()]}))
    pages = {"globenewswire": rss(item("Nobody We Know Opens a Site", hours=5), item("From a clock that is a year fast", hours=-9000)), "sandisk": rss(item("Old", hours=24 * 40)), "prnewswire": rss(), "cnbc": "<html>moved</html>"}
    filing = ('<feed xmlns="http://www.w3.org/2005/Atom"><entry><title>8-K - MICRON TECHNOLOGY INC (0000723125) (Filer)</title><id>accession-number=1</id>'
              "<updated>2026-12-24T01:00:00Z</updated></entry></feed>")

    def fetch(url):
        return b"" if url.endswith("robots.txt") else next((page for host, page in pages.items() if host in url), rss()).encode()
    collect.collect(tmp_path, NOW, force=True, fetch=fetch, sec_fetch=lambda url: filing.encode(), sleep_fn=lambda s: None, tickers_file=table, config=CONFIG)
    newest = {k: s.get("newest") for k, s in json.loads((tmp_path / "data/cache/news_radar/latest.json").read_text("utf-8"))["payload"]["sources"].items()}
    assert {k: newest[k] for k in ("globenewswire", "sandisk", "prnewswire", "cnbc", "sec_8k")} == {
        "globenewswire": "2026-12-23T22:20:00Z", "sandisk": "2026-11-14T03:20:00Z", "prnewswire": "", "cnbc": None, "sec_8k": "2026-12-24T01:00:00Z"}
    same, asked = {"rules": company_news.RULES, "seen": {"If-None-Match": "v1"}, "obs": [], "newest": "2026-12-01T00:00:00Z"}, []
    read = lambda cached, get: company_news.read(get, "https://x/", cached, NEWS["cnbc"], None, None, NOW, 30, {})[1]["newest"]
    assert read(same, lambda url, seen: (None, seen)) == same["newest"]  # 304: nothing new
    # what v19.5.2 left in the cache has no newest item: the feed is read in full once, not asked whether it has changed
    assert read({"rules": 1, "seen": same["seen"], "obs": []}, lambda url, seen: (asked.append(seen), (b"<rss></rss>", {}))[1]) == "" and asked == [{}]


def test_an_announcement_list_that_repeats_itself_keeps_its_mark(tmp_path):
    notice = lambda day: json.dumps([{"公司代號": "2330", "發言日期": f"{day.year - 1911}{day:%m%d}", "發言時間": "80000", "主旨 ": "公告", "符合條款": "第51款"}]).encode()
    write(tmp_path, "active_pool.json", {"global_top20": [], "members": []})
    write(tmp_path, "nonus_events_latest.json", {"rows": {}, "sources": {"AFM": {"status": "OK", "n": 0}, "DART": {"status": "OK", "n": 0}}})
    assert silence.marks(tmp_path, START).keys() & {"新聞與公告/AFM", "新聞與公告/DART"} == {"新聞與公告/DART"}  # no Dutch company in the pool

    def mark(n, raw):
        doc, _, _ = nonus_events.collect(tmp_path, START + timedelta(n), lambda url, **_: raw or dead(url), allowed={"TWSE"}, sleep=lambda s: None)
        cp.atomic_write_json(tmp_path / nonus_events.OUTPUT, doc)
        return silence.marks(tmp_path, START)["新聞與公告/TWSE"]
    first = mark(0, notice(date(2026, 12, 23)))
    assert first and mark(6, notice(date(2026, 12, 23))) == first and mark(7, None) is None
    second = mark(8, notice(date(2026, 12, 31)))
    assert second not in (None, first) and mark(9, b"[]") == mark(15, b"[]") == second  # an empty list on a holiday is an answer without news


def test_an_empty_revenue_list_is_no_answer():
    lists = [{"source": "taiwan_monthly_revenue", "url": f"https://{host}/x", "sha256": "a", "bytes": size} for host, size in (("openapi.twse.com.tw", 611776), ("www.tpex.org.tw", 2))]
    assert silence._receipts(lambda name: {"receipts": lists}, "taiwan_monthly_revenue") == {"openapi.twse.com.tw": "a"}


def test_a_quarter_that_should_have_come_two_weeks_ago_counts_as_no_answer():
    """Taiwan's quarterly lists can turn into a web page without one error being counted; the figures then stay a quarter old."""
    late = lambda end: next(d for d in (date(2026, 10, 1) + timedelta(n) for n in range(700)) if silence._unless_overdue(end, datetime(d.year, d.month, d.day, 23, tzinfo=timezone.utc)) is None)
    assert [str(late(end)) for end in ("2026-09-30", "2026-12-31", "2027-03-31", "2027-06-30")] == ["2027-04-15", "2027-05-30", "2027-08-29", "2027-11-29"]


def test_the_collector_keeps_the_marks_and_writes_the_line(tmp_path, monkeypatch):
    (tmp_path / "scripts").mkdir()
    (tmp_path / "scripts/v345_collect.py").write_text("")
    old = str((collect._W() - timedelta(60)).date())
    cp.atomic_write_json(tmp_path / silence.STATE, {"公司名稱/jpx-listed": ["old", old, old]})
    write(tmp_path, "identity_shards_latest.json", {"feeds": [{"id": "jpx-listed", "sha256": "old"}]})
    mark = cp.sha256_hex("old")[:12]
    cp.atomic_write_json(tmp_path / silence.STATE, {"公司名稱/jpx-listed": [mark, old, old]})
    monkeypatch.setattr(collect, "run_all", lambda *a, **k: {"results": [], "failed": 0, "skipped": "SLOT_WINDOW_OVERLAP"})
    monkeypatch.setattr("retention.run", lambda *a, **k: "OK")
    assert collect.main(["--runtime-root", str(tmp_path)]) == 0
    today = str(collect._W().date())
    assert json.loads((tmp_path / silence.STATE).read_text("utf-8"))["公司名稱/jpx-listed"] == [mark, old, today]
    assert f"\tstale\tSTALE_jpx-listed:_nothing_new_since_{old}" in (tmp_path / "data/v342-publication/run.log").read_text("utf-8")


def test_a_silent_feed_shows_on_the_card_and_a_failure_still_speaks_first(tmp_path):
    from test_v195_N8 import NOW, runtime, stamped

    root = runtime(tmp_path)
    row = lambda source: {r[0]: r[1:] for r in health.hs(root, NOW)}[source]
    feeds = {"公司名稱/hkex-listed": "2026-12-12", "公司名稱/asx-listed": "2026-12-15", "新聞與公告/cna": "2026-12-23"}
    cp.atomic_write_json(root / silence.STATE, {"公司名稱/szse-listed": ["x", "2026-11-01", "2026-12-23"], **{k: ["x", d, d] for k, d in feeds.items()}})
    assert row("公司名稱") == ["stale", "2026-12-12T00:00Z", "12-12 起沒有回應：hkex-listed 等 3 個來源"], "the time of the list, not of the job beside it" and row("新聞與公告")[0] == "ok"
    stamped(root, "zh_names", NOW + timedelta(hours=1))
    assert row("公司名稱")[0] == "fail" and "時間異常" in row("公司名稱")[2]


# ---- smaller holes in the same place

def test_the_taifex_contract_list_is_read_every_week_whoever_downloads_the_prices(tmp_path, monkeypatch):
    now = datetime(2026, 12, 24, 6, 40, tzinfo=timezone.utc)
    (tmp_path / "config").mkdir()
    (tmp_path / "config/taifex-stock-option-underlyings-v1.json").write_text("{}")
    write(tmp_path, "taifex-options-eod-latest.json", {"items": [{"trade_date": "2026-12-23"}]})  # the 07:30 task was here
    write(tmp_path, "price_shards_latest.json", {"generated_at": "2026-12-24T06:00:00Z", "shards": {}})
    write(tmp_path, "taifex_underlyings_latest.json", {"generated_at": "2026-12-14T06:00:00Z", "single_stock_options": {}})
    old = now.timestamp() - 10 * 86400
    __import__("os").utime(tmp_path / "data/cache/taifex_underlyings_latest.json", (old, old))
    page = "".join(f"<tr><td>{chr(65 + i)}D</td><td>x</td><td>{2300 + i}</td><td></td><td>Stock Option</td></tr>" for i in range(24))
    monkeypatch.setattr(collect, "fetch_public_bytes", lambda url: (page.encode(), url))
    for name, result in (("sync_price_shards_to_pit", {}), ("sync_tw_official_daily_prices", {"status": "OK"})):
        monkeypatch.setattr(collect, name, lambda *a, result=result, **k: result)
    run = lambda: collect.heal_stale_caches(tmp_path, now, runner=lambda *a: 0, tw_bulk=lambda folder: {"1": 1})
    assert run()["taifex_eod"] == "SKIPPED_FRESH"
    assert json.loads((tmp_path / "data/cache/taifex_underlyings_latest.json").read_text())["single_stock_options"]["2300"] == "ADO"


def test_a_company_that_moves_to_a_new_exchange_stays_listed(tmp_path):
    """Ten companies moved to the Texas Stock Exchange from September 2026 on; the SEC writes TXSE for it."""
    import global_universe as universe

    lines = [{"cik": i, "ticker": t, "name": t + " CORP", "exchange": e} for i, (t, e) in enumerate((("CECO", "TXSE"), ("MU", "Nasdaq"), ("PINK", "OTC"), ("GONE", "")), 1)]
    built = universe.build(date(2026, 12, 24), lines, {i: [("2026-11-09", "10-Q")] for i in range(1, 5)}, {})
    assert [m["lines"] for m in built["members"] if not m.get("bt")] == [["CECO"], ["MU"]]
    assert (built["receipt"]["buckets"]["OTC_EXCLUDED"], built["receipt"]["buckets"]["NOT_US_LISTED"]) == (1, 1)
    # listed companies are read before the over-the-counter ones
    book, asked = tmp_path / "Cache", []
    book.mkdir()
    (book / "company_tickers_exchange.json").write_text(json.dumps({"fields": ["cik", "name", "ticker", "exchange"], "data": [[1, "PINK CORP", "PINK", "OTC"], [2, "CECO CORP", "CECO", "TXSE"]]}))
    names = {"0": {"cik_str": 1, "ticker": "PINK", "title": "PINK CORP"}, "1": {"cik_str": 2, "ticker": "CECO", "title": "CECO CORP"}}

    def fetch(url):
        asked.append(url)
        return json.dumps(names if url.endswith("company_tickers.json") else {"cik": int(url[-15:-5]), "facts": {}}).encode()
    done = collect.collect_sec_companyfacts(tmp_path / "rt", START, fetch=fetch, limiter=collect.SecRateLimiter(sleep_fn=lambda s: None), batch_size=1, cache_dir=book)
    assert done["fetched"] == 1 and "pit_error" not in done and asked[1:] == ["https://data.sec.gov/api/xbrl/companyfacts/CIK0000000002.json"]


def test_the_end_of_the_dutch_review_is_announced_like_the_others():
    ends = date.fromisoformat(nonus_events.AFM_REVIEW_ENDS)
    lines = lambda before: [x for x in collect.expiry_lines(REPO, ends - timedelta(before)) if "afm_public_register" in x]
    assert lines(61) == [] and lines(60) == [f"EXPIRES {ends}:d=60:n=1 afm_public_register"]
    card = lambda before: health.expiries(REPO, ends - timedelta(before)).get("新聞與公告")
    assert card(31) is None and card(30) == ("soon", f"使用權將於 {ends} 到期") and card(-1)[0] == "fail"


def test_nothing_reads_a_file_that_is_no_longer_written(tmp_path, monkeypatch):
    import bottleneck_top20_v3 as top
    import retention

    monkeypatch.setattr(top, "ROOT", tmp_path)
    write(tmp_path, "leopold_positions_latest.json", {"positions": []})
    assert not top._leopold_path().exists()
    goes = lambda name: any(r.folder == "data/cache" and silence.re.fullmatch(r.name, name) for r in retention.RULES)
    assert all(map(goes, ("leopold_positions_latest.json", "cision_interim_revenue.json", "alphavantage-budget.json", "sec_universe_shards")))
    assert not any(map(goes, ("leopold_13f_t10_latest.json", "sec_universe", "source_marks_latest.json", "taifex_underlyings_latest.json")))
