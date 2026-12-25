"""Which outside sources have stopped answering, or keep sending the same old thing.

London's price list was gone for eleven days in December 2026 and nobody noticed: a job reports OK as long as one of its
sources answers. So every feed has a mark that changes when it brings something new. The marks are read from the files the
jobs wrote, so a feed added to one of those files is watched without more code.
data/cache/source_marks_latest.json: {"row of the card/feed": [mark, day it last changed, day it last answered]}
"""
import json
import re
from datetime import date, timedelta
from pathlib import Path
from urllib.parse import urlsplit

import core_primitives as cp

STATE = "data/cache/source_marks_latest.json"  # the cloud standby gets every *_latest.json
NO_ANSWER_DAYS = 3
CLOSED_DAYS = {
    "options:STOCKHOLM": 5, "price:nasdaq-us-screener": 5,
    "price:nasdaq-stockholm-main": 5, "price:nasdaq-stockholm-first-north": 5,
}  # holiday closures can last 3-5 calendar days
PAUSE_DAYS = 10
# Feeds with another pause, by the start of their name. The Nordic prices have no date that source_health could check;
# Taiwan's lists stand still over the New Year holidays; 45 days: renewed once a month, and Shanghai and DART can be without news for weeks.
OTHER = ((7, "price:nasdaq-stockholm"),
         (20, "twse|tpex|price:t|notices:|TWSE|TPEx|tw-|prnewswire|nasdaq_halts|nse|taifex|filing-index"),
         (45, "jpx|lse|sse|szse|sgx|nzx|b3|bls|revenue:|DART"),
         (150, "six|13f|quarters:|newsroom:|AFM"))
PRICE_ROW = {"US": "美股股價", "TAIWAN": "台股股價"}


def _directory(read, root, now):
    import build_identity_shards as directory
    answered = {f["id"]: f["sha256"] for f in read("identity_shards_latest.json")["feeds"] if not f.get("carried_forward")}
    return {feed: answered.get(feed) for feed in directory.FEEDS if feed != "hkex-zh"}  # that one only adds names to hkex-listed


def _closes(read, root, now):
    import build_price_shards as prices
    shards, found = read("price_shards_latest.json")["shards"], {}
    for feed, (market, _) in prices.FEEDS.items():
        shard = shards.get(market) or {}
        own = {i for i, s in enumerate(shard.get("sources") or ()) if s.get("id") == feed and not s.get("partial_carry")}
        rows = [r for r in (shard.get("rows") or {}).values() if r[-1] in own]
        # the Nordic lists carry no date, only prices
        found[(PRICE_ROW.get(market, "其他市場股價"), "price:" + feed)] = prices._mode(rows) or [r[0] for r in rows]
    for market in ("JAPAN", "KOREA", "HK", "CANADA"):
        if market in shards:
            shard = shards[market] or {}
            carry = {i for i, s in enumerate(shard.get("sources") or ()) if s.get("partial_carry")}
            rows = [r for r in (shard.get("rows") or {}).values() if isinstance(r, list) and len(r) > 2 and r[-1] not in carry]
            found[("其他市場股價", "price:" + market.lower())] = prices._mode(rows)
    return found


def _rates(read, root, now):
    """The ECB has no Taiwan dollar; those rates come from Yahoo one by one, and an old one goes on being used without a word."""
    import build_price_shards as prices
    fx = read("prices/latest.json")["fx"]
    others = [c for c in prices.TARGET_CURRENCIES if c != "USD" and not fx["rates"].get(c, {}).get("source", "").startswith("eu_ecb")]
    return {"ecb": fx.get("ecb_as_of"), **{"rate:" + c: fx["rates"].get(c, {}).get("as_of") for c in others}}


def _news(read, root, now):
    feeds = json.loads((Path(root) / "config/news-radar-v1.json").read_text("utf-8"))["rss"]["feeds"]
    company = lambda name: feeds.get(name, {}).get("kind") == "company"
    return {("newsroom:" if company(name) else "") + name: s.get("newest")
            for name, s in read("news_radar/latest.json")["payload"]["sources"].items() if s.get("reason") != "DISABLED"}


def _notices(read, root, now):
    doc, found = read("public_event_research_latest.json"), {}
    for s in doc["source_status"]:  # the SEC index of today is always missing, the newest one that is there counts
        name = "notices:" + (urlsplit(s["source"]).hostname or s["source"])
        found[name] = found.get(name) or s.get("source_sha256") or (s["status"] == "RETRIEVED_METADATA" and doc["retrieved_at"][:10])
    return found


def _announcements(read, root, now):
    doc = read("nonus_events_latest.json")
    newest = lambda source: max((r[0] for rows in doc["rows"].values() for r in rows if r[3] == source), default="none")
    # an empty list is what Taiwan may send on a holiday; without a Dutch company in the pool the AFM is not asked
    answered = lambda s: s["status"] == "OK" or s.get("reason") == "TW_LIST_EMPTY"
    return {source: answered(s) and newest(source) for source, s in doc["sources"].items() if (source, s.get("n")) != ("AFM", 0)}


def _receipts(read, source):
    receipts = read("industry_rotation_latest.json")["receipts"]
    return {urlsplit(r["url"]).hostname: r["sha256"] for r in receipts if r["source"] == source and r["bytes"] > 100}  # "[]" is no answer


def _macro(read, root, now):
    prices = _receipts(read, "bls_ppi") and read("v21/bls_ppi_series.json")["series"]
    return {"treasury": (read("industry_rotation_latest.json").get("treasury_yields") or {}).get("date"),
            "bls-ppi": prices and max(points[-1][0] for points in prices.values())}


def _filings(read, root, now):
    records = read("sec_filings/latest.json")["payload"]["records"].values()
    return {"8-K": max((str(r[0]) for v in records for r in v.get("k8") or ()), default=None)}


def _full_index(read, root, now):
    newest = max(p.name for p in (Path(root) / "data/cache/universe_prices/fullindex").glob("*.json"))
    return {"filing-index": max(f[0] for f in read("universe_prices/fullindex/" + newest)["filers"].values())}


def _options(read, root, now):
    doc = read("../v342-options/market_quotes_options.json")
    return {"options:" + market: h.get("healthy") and doc["generated_at"][:10]
            for market, h in doc["collection"]["chain_health"].items()}


def _unless_overdue(end, now):
    """The period of the newest report, or None when the next one should have come two weeks ago: 45 days after a quarter, 90 after a year."""
    year, month = divmod(int(end[:4]) * 12 + int(end[5:7]) + 3, 12)
    following = date(year, month + 1, 1) - timedelta(1)
    return end if now.date() <= following + timedelta((90 if following.month == 12 else 45) + 14) else None


def _taiwan_quarters(read, root, now):
    state = read("nonsec_fundamentals/latest.json")["payload"]["tw_ytd_state"]
    newest = lambda suffix: max(v["end"] for k, v in state.items() if k.split("|")[0].endswith("." + suffix))
    return {"quarters:" + suffix: cp.try_do(lambda: _unless_overdue(newest(suffix), now)) for suffix in ("TW", "TWO")}


# (row of the card, reader): a reader gives {feed: mark}, or {(row, feed): mark}; no mark = no usable answer
READERS = (
    ("公司名稱", _directory),
    ("其他市場股價", _closes),
    ("美股股價", lambda read, root, now: {"yahoo-history": max(v["u"] for v in read("universe_prices/latest.json")["payload"]["names"].values() if v.get("s") == "OK")}),
    ("匯率", _rates),
    ("新聞與公告", _news),
    ("新聞與公告", _notices),
    ("新聞與公告", _announcements),
    ("新聞與公告", lambda read, root, now: {"tw-warnings": read("tw_regulatory/latest.json")["payload"]["notices"]}),
    ("產業與總經", _macro),
    ("台股月營收", lambda read, root, now: {"revenue:" + h: _receipts(read, "taiwan_monthly_revenue").get(h) for h in ("openapi.twse.com.tw", "www.tpex.org.tw")}),
    ("海外財報", _taiwan_quarters),
    ("海外財報", lambda read, root, now: {"yahoo-fundamentals": max(read("nonsec_fundamentals/latest.json")["payload"]["fetched_at"].values())[:10]}),
    ("SEC 申報", lambda read, root, now: {"company-list": (Path(root).parent / "Cache/sec_companyfacts/company_tickers.json").read_bytes()}),
    ("SEC 申報", _filings),
    ("SEC 申報", _full_index),
    ("SEC 申報", lambda read, root, now: {"company-profile": read("company_profile_latest.json")["generated_at"][:10]}),
    ("機構持股", lambda read, root, now: {"13f": _unless_overdue(read("leopold_13f_t10_latest.json")["filing"]["period"], now)}),
    ("期權", _options),
    ("期權", lambda read, root, now: {"taifex-contracts": read("taifex_underlyings_latest.json")["generated_at"]}),
    ("期權", lambda read, root, now: {"options-universe": read("options_universe.json")["generated_at"][:10]}),
    ("分析師預估", lambda read, root, now: {"consensus": max(rows[-1]["captured_at"][:10] for rows in read("revenue_consensus_quarterly.json").values() if rows)}),
    ("分析師預估", lambda read, root, now: {"earnings-dates": max(r[3] for r in read("earnings_dates_latest.json")["rows"].values())}),
)


def _scan(root, now):
    cache = {}
    def read(name):
        if name not in cache:
            cache[name] = cp.rjson(Path(root) / "data/cache" / name)
        return cache[name]
    found, failed_rows = {}, set()
    for row, reader in READERS:
        try:
            items = reader(read, root, now)
        except Exception:
            failed_rows.add(row)
            if reader is _closes:
                failed_rows.update(PRICE_ROW.values())
            continue
        for feed, mark in items.items():
            key = "/".join(feed if isinstance(feed, tuple) else (row, feed))
            found[key] = cp.sha256_hex(mark if isinstance(mark, bytes) else str(mark))[:12] if mark else None
    return found, failed_rows


def marks(root, now):
    """{"row/feed": mark or None} of every feed in use. A file that is missing or damaged is the business of source_health."""
    return _scan(root, now)[0]


def _state(root):
    state = cp.safe_read_json(Path(root) / STATE)
    good = lambda v: isinstance(v, list) and len(v) == 3 and all(cp.parse_iso_day(d) for d in v[1:])
    return {k: v for k, v in state.items() if good(v)} if isinstance(state, dict) else {}


def watch(root, now):
    """Once per collector run. A feed that is no longer in use drops out; a transient read failure keeps prior silence timers."""
    old, today, new = _state(root), str(now.date()), {}
    seen, failed_rows = _scan(root, now)
    for feed, mark in seen.items():
        before, changed, answered = old.get(feed) or (None, today, today)
        changed = min(changed, today)
        # min: a clock that once ran ahead must not hide a dead feed until that day comes
        new[feed] = [before, changed, min(answered, today)] if mark is None else [mark, changed if mark == before else today, today]
    for feed, entry in old.items():
        if feed not in new and feed.partition("/")[0] in failed_rows:
            new[feed] = [entry[0], min(entry[1], today), min(entry[2], today)]
    if new:  # nothing at all: no job has run here, or no file can be read
        cp.atomic_write_json(Path(root) / STATE, new)


def silent(root, now):
    """{"row/feed": ("no answer" | "nothing new", since)} of the feeds that are quiet for clearly longer than usual."""
    found, ago = {}, lambda day: (now.date() - date.fromisoformat(day)).days
    for key, (_, changed, answered) in _state(root).items():
        pause = next((days for days, names in OTHER if re.match(names, key.partition("/")[2])), PAUSE_DAYS)
        if ago(answered) > CLOSED_DAYS.get(key.partition("/")[2], NO_ANSWER_DAYS):
            found[key] = ("no answer", answered)
        elif ago(changed) > pause:
            found[key] = ("nothing new", changed)
    return found
