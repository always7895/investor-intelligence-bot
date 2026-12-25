"""Headlines of the RSS feeds in config/news-radar-v1.json, matched to listed companies.

Only the headline, its link and its time are kept. A company id is an SEC CIK (int) or, for a company without
one, its Yahoo symbol (str). Three rules decide which company a headline belongs to, one per kind of feed:
  issuer   a press release names its own issuer and ticker in the feed; companies named in the headline are ignored
  company  the feed is the company's own newsroom
  names    a news site: ticker after an exchange name, SEC company name, or official Chinese name in the headline
"""
import json
import re
import urllib.error
import urllib.request
from datetime import timedelta
from pathlib import Path

import core_primitives as cp

RULES = 2  # raise when a matching rule changes: cached rows of older rules are then fetched and matched again
HEADLINE_MAX = 60
EXCHANGE_TICKER = re.compile(r"\b(?i:NASDAQ|NYSE(?: American| Arca)?|CBOE|OTCQB|OTCQX|Other OTC|OTC Markets|OTC)\s*:\s*([A-Z][A-Z.\-]{0,7})(?![A-Za-z0-9])")
FOREIGN_TICKER = re.compile(r"\b(Amsterdam|Paris|Copenhagen|Stockholm|Helsinki|Oslo|TSX)\s*:\s*([A-Z][A-Z.\-]{0,9})(?![A-Za-z0-9])")
FOREIGN_SUFFIX = {"Amsterdam": ".AS", "Paris": ".PA", "Copenhagen": ".CO", "Stockholm": ".ST", "Helsinki": ".HE", "Oslo": ".OL", "TSX": ".TO"}
# https://www.nasdaqtrader.com/Trader.aspx?id=TradeHaltCodes; volatility pauses are left out
HALTS = {"T1": "等待公司發布重大消息", "T2": "公司重大消息發布中", "T12": "交易所要求公司補充說明", "H4": "未符合上市標準", "H9": "未按時申報財報", "H10": "SEC 下令暫停交易", "H11": "監管疑慮"}
HALTS_PAGE = "https://www.nasdaqtrader.com/trader.aspx?id=TradeHalts"
GENERIC = frozenset("inc corp corporation ltd limited plc holdings holding group company the and international technologies technology pharmaceuticals therapeutics platforms systems energy global capital financial".split())
ZH_SUFFIX = re.compile(r"(?:-KY|-創|\*|投控|科技|技術|半導體|公司|集團)+$")


def feed_root(text):
    """The root of an RSS or Atom document. A web page sent with status 200 is a failure, not a feed without news."""
    root = cp.safe_parse_xml(text, err="RADAR_XML_DTD_REFUSED")
    cp.req(root.tag.rsplit("}", 1)[-1] in ("rss", "feed", "RDF"), "RADAR_NOT_A_FEED")
    return root


def parse(text):
    """RSS or Atom items; the ticker tags and the issuer are only present on the press-release wires."""
    items = []
    text = re.sub("[\x00-\x08\x0b\x0c\x0e-\x1f]", "", text)  # seen in LTN feeds
    for node in feed_root(text).iter():
        if node.tag.rsplit("}", 1)[-1] not in ("item", "entry"):
            continue
        fields = {}
        for child in node:
            fields.setdefault(child.tag.rsplit("}", 1)[-1], (child.text or child.get("href") or "").strip())
        get = lambda *names: next((fields[name] for name in names if fields.get(name)), "")
        items.append({
            "title": " ".join(get("title").split()), "link": get("link"), "key": get("guid", "id", "link"), "language": get("language")[:2].lower(),
            "issuer": get("contributor"), "stocks": " ; ".join([get("contributor"), get("description"), *(c.text or "" for c in node if (c.get("domain") or "").endswith("/rss/stock"))]),
            "ts": cp.parse_utc_flex(get("pubDate", "date", "updated", "published")), "symbol": get("IssueSymbol"), "halt": get("ReasonCode"), "resumed": get("ResumptionTradeTime"),
        })
    return items


class ChineseNames:
    """Exact Chinese company names. A two-character name counts only where a clause starts, and not when it is a common word."""

    def __init__(self, names, common=()):
        ids = {}
        for company, name in names:
            for form in {name, ZH_SUFFIX.sub("", name)}:
                if len(form) >= 2 and re.search("[\u4e00-\u9fff]", form) and form not in common:
                    ids.setdefault(form, set()).add(company)
        self.ids = {form: next(iter(found)) for form, found in ids.items() if len(found) == 1}
        self.pattern = re.compile("|".join(map(re.escape, sorted(self.ids, key=len, reverse=True))) or r"(?!)")

    def find(self, title):
        found = set()
        for match in self.pattern.finditer(title):
            before, after = title[:match.start()][-1:], title[match.end():][:1]
            if match.group()[-1] + after != "晶片" and (len(match.group()) > 2 or not re.match(r"[\w%]", before)):
                found.add(self.ids[match.group()])
        return found


def taiwan_names(root):
    """(symbol, official short name) of every TWSE and TPEx company, from the monthly-revenue files the collector already keeps."""
    rows = []
    for market, suffix in (("twse", ".TW"), ("tpex", ".TWO")):
        try:
            table = json.loads((Path(root) / f"data/cache/tw_monthly_feeds/{market}.json").read_text(encoding="utf-8"))
            rows += [(row["公司代號"].strip() + suffix, row["公司名稱"].strip()) for row in table]
        except (OSError, ValueError, KeyError, TypeError, AttributeError):
            continue
    return rows


def add_short_names(matcher):
    """"Micron" for Micron Technology: one-word names of the card companies whose legal name only adds a generic word."""
    for cik in matcher.trusted:
        name = matcher.tokens(matcher.legal[cik])
        if len(name) == 2 and name[1] in GENERIC and len(name[0]) >= 5:
            matcher.names.setdefault(name[:1], set()).add(cik)


def watchlist(root):
    pool = cp.safe_read_json(Path(root) / "data/cache/active_pool.json") or {}
    return [row["symbol"] for row in pool.get("bottleneck_watchlist") or () if isinstance(row, dict) and row.get("symbol")]


def chinese_names(root, matcher, cards, common):
    """Every Taiwan company, and the card companies of the other markets."""
    import build_identity_shards
    root = Path(root)
    foreign = build_identity_shards.names_for([symbol for symbol in cards if not symbol.endswith((".TW", ".TWO"))], root / "data/cache/identity_shards_latest.json", root / "data/cache/zh_names_latest.json")
    return ChineseNames([*taiwan_names(root), *((matcher.cik_of(symbol) or symbol, name[0]) for symbol, name in foreign.items())], common)


def words(name):
    return {word for word in re.findall(r"[a-z0-9]{3,}", name.lower()) if word not in GENERIC}


def issuer_companies(item, matcher):
    """Tickers in the release's tags or first lines that belong to its sender (not to a law firm's target or a partner), else the sender's exact name."""
    found = set()
    for ticker in EXCHANGE_TICKER.findall(item["stocks"]):
        cik = matcher.cik_of(ticker)
        if cik is not None and words(item["issuer"]) & words(matcher.legal[cik]):
            found.add(cik)
    if not found and (cik := matcher.of_name(item["issuer"])) is not None:
        found.add(cik)
    return found or {ticker.replace(".", "-") + FOREIGN_SUFFIX[market] for market, ticker in FOREIGN_TICKER.findall(item["stocks"])}


def short(title):
    if len(title) <= HEADLINE_MAX:
        return title
    cut = title[:HEADLINE_MAX - 1]
    return (cut.rsplit(" ", 1)[0] if " " in cut[HEADLINE_MAX // 2:] else cut).rstrip(" ,;:") + "…"


def _rows_from(items, feed, matcher, chinese, now, max_age_days, dropped):
    """[group, key, company, time, headline, source, link] for every matched headline."""
    out = []
    for item in items:
        title, link, at = item["title"], re.sub(r"^http:", "https:", item["link"]), item["ts"]
        # the site ignores the text after the language code; the cards drop links over 160 characters
        link = re.sub(r"(globenewswire\.com/news-release/[\d/]+/[a-z]{2})/.*", r"\1/release.html", link)
        if feed["kind"] == "halts":
            reason, link = HALTS.get(item["halt"]), HALTS_PAGE
            title = reason and (f"曾停牌（{reason}），已恢復交易" if item["resumed"] else f"公告停牌：{reason}")
            item["key"] = f"{item['symbol']}{item['halt']}{at}"
        if at is None or now - at > timedelta(days=max_age_days):
            dropped["NO_TIME" if at is None else "OLD_ITEM"] += 1
            continue
        if not title or not link.startswith("https://") or item["language"] not in ("", "en", "zh"):
            dropped["NOT_USED"] += 1
            continue
        if feed["kind"] == "issuer":
            found = issuer_companies(item, matcher)
        elif feed["kind"] in ("halts", "company"):
            company = matcher.cik_of(item["symbol"] or feed.get("company", ""))
            found = {company} if company is not None else {feed["company"]} if feed.get("company") else set()
        else:
            found = chinese.find(title) if re.search("[\u4e00-\u9fff]", title) else matcher.find(title)
        if not found:
            dropped["NO_COMPANY"] += 1
        # a release sent over two wires, or repeated on the company's site, is one item: its headline is the key
        key = re.sub(r"\W+", "", title.lower()) if feed["group"] == "wire" else item["key"]
        out += [[feed["group"], cp.sha256_hex(key)[:12], company, cp.utc_iso(min(at, now)), short(title), feed["label"], link] for company in sorted(found, key=str)]
    return out


def rows(text, feed, matcher, chinese, now, max_age_days, dropped):
    return _rows_from(parse(text), feed, matcher, chinese, now, max_age_days, dropped)


def fetch(url, user_agent, validators, max_bytes):
    """(body, validators); body is None when the server says that nothing changed since the last read."""
    headers = {"User-Agent": user_agent, "Accept": "application/rss+xml, application/atom+xml, application/xml, text/xml, text/plain;q=0.5"}
    try:
        with cp._SAFE_OPENER.open(urllib.request.Request(url, headers={**headers, **validators}), timeout=20) as response:
            body = cp.read_bounded_stream(response, max_bytes, err="RADAR_PAYLOAD_TOO_LARGE", exc_cls=ValueError)
            seen = {"If-None-Match": response.headers.get("ETag"), "If-Modified-Since": response.headers.get("Last-Modified")}
            return body, {name: value for name, value in seen.items() if value}
    except urllib.error.HTTPError as error:
        if error.code == 304 and validators:
            return None, validators
        raise


def read(get, url, cached, feed, matcher, chinese, now, max_age_days, dropped):
    """(rows, what the cache keeps next to them); the rows of the last read are used again when the feed did not change."""
    known = cached if cached.get("rules") == RULES else {}
    body, seen = get(url, known.get("seen") or {})
    if body is None:
        return list(known.get("obs") or ()), {"rules": RULES, "seen": seen, "newest": str(known.get("newest") or "")}
    items = parse(body.decode("utf-8-sig", "replace"))
    found = _rows_from(items, feed, matcher, chinese, now, max_age_days, dropped)
    newest = max((cp.utc_iso(i["ts"]) for i in items if i["ts"] and i["ts"] <= now), default="")
    return found, {"rules": RULES, "seen": seen, "newest": newest}


def for_heat(found, now, max_age_days):
    """The heat list counts SEC companies only, and only recent items; filings are rows of four without a headline."""
    first = cp.utc_iso(now - timedelta(days=max_age_days))
    return [row[:4] for row in found if len(row) == 4 or isinstance(row[2], int) and row[3] >= first]


def newest(found, previous, now, keep_days):
    """Newest headline of each company: {id: [time, headline, source, link]}; older ones are kept until keep_days."""
    first = cp.utc_iso(now - timedelta(days=keep_days))
    best = {company: list(row) for company, row in (previous or {}).items() if row[0] >= first}
    for row in found:
        if len(row) == 7 and row[3] >= max(first, best.get(str(row[2]), [""])[0]):
            best[str(row[2])] = list(row[3:])
    return best


ADVICE = re.compile("值得買|買什麼|必買|飆股|目標價|存股|抄底|price target|stocks? to buy|top pick", re.I)  # opinion, not an event


def event_rows(payload, companies):
    """{symbol: [date, "0", headline, source, link]} in the row form of the cards' "ev" field; companies = parse_sec_universe rows."""
    news = {company: row for company, row in (payload.get("news") or {}).items() if not ADVICE.search(row[1])}
    tickers = {str(company["cik"]): company["tickers"] for company in companies}
    return {symbol: [row[0][:10], "0", *row[1:]] for company, row in news.items() for symbol in tickers.get(company, [company] if not company.isdigit() else [])}
