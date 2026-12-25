"""Official company announcements outside the US, one short row each, for the company cards.

Sources: TWSE and TPEx daily material-information lists (all companies), Korea FSS DART company RSS and the Dutch AFM
inside-information register (pool companies only). Every other market has no free source that permits this use, and is
exported in `no_source` so that a card can say so.

Output data/cache/nonus_events_latest.json, `rows`: {"2330.TW": [["2026-12-22", "+|-|0", text, "TWSE", url], ...]}.
The tone comes only from the closed tables below; whatever they do not name is "0".
"""
from __future__ import annotations

import argparse
import csv
import html
import io
import json
import re
import sys
import time
import unicodedata
import urllib.parse
from datetime import timedelta
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import core_primitives as cp  # noqa: E402

SCHEMA = "nonus-events-v1"
OUTPUT = "data/cache/nonus_events_latest.json"
KEEP_DAYS, KEEP_ROWS, TEXT_MAX = 30, 5, 60
MAX_AGE_DAYS = 7
REQUESTS_PER_DAY, KR_STOP_AT, KR_PER_RUN = 30, 20, 2  # KR stops early so that Taiwan and AFM always keep their share
MAX_BYTES = 12_000_000
NO_SOURCE = "本市場未接公告來源"
AGENT = "Mozilla/5.0 (compatible; public-data-reader/1.0)"
HOSTS = ("openapi.twse.com.tw", "www.tpex.org.tw", "dart.fss.or.kr", "www.afm.nl")
_CATALOG_DOC = cp.safe_read_json(Path(__file__).resolve().parents[1] / "config/bottleneck-search-catalog-v1.json") or {}
_NE_CFG = _CATALOG_DOC.get("nonus_events_cfg") or {}
TW_URLS = {k: tuple(v) for k, v in (_NE_CFG.get("tw_urls") or {}).items()}
TW_LINK = "https://mops.twse.com.tw/mops/#/web/t146sb05?companyId="
DART_SEARCH, DART_RSS = "https://dart.fss.or.kr/dsae001/search.ax", "https://dart.fss.or.kr/api/companyRSS.xml?crpCd="
AFM_CSV = "https://www.afm.nl/export.aspx?type=fb94a1d1-ee14-4103-b6ca-02ad6ec9d8b6&format=csv"
AFM_LINK = "https://www.afm.nl/en/sector/registers/meldingenregisters/openbaarmaking-voorwetenschap"
SOURCE_OF = dict(_NE_CFG.get("source_of") or {})
RIGHTS = {k: tuple(v) for k, v in (_NE_CFG.get("rights") or {}).items()}
# Not in that file: one entry dated today makes the whole policy invalid for every earlier clock, tests included.
# "May only be copied and/or distributed ... with the explicit acknowledgement of the AFM as the source" (robots.txt: Allow /)
# https://www.afm.nl/en/over-de-afm/over-deze-website
AFM_REVIEWED, AFM_REVIEW_ENDS = "2026-12-23", "2027-12-23"

TW_NEVER = re.compile("更正|澄清|撤銷|取消|駁回|報導|傳聞")
TW_RULES = [(tone, rule, tuple(clauses) if clauses else None, re.compile(must), re.compile(never))
            for tone, rule, clauses, must, never in (_CATALOG_DOC.get("tw_rules") or ())]
TW_BUYBACK, TW_BUYBACK_GOAL = re.compile("董事會.*買回|買回.*董事會"), re.compile(r"買回股份目的[:：]\s*維護公司信用及股東權益")
KR_FORMS = {k: tuple(v) for k, v in (_CATALOG_DOC.get("kr_forms") or {}).items()}
KR_SUFFIXES = tuple(tuple(r) for r in (_NE_CFG.get("kr_suffixes") or ()))
KR_SUBSIDIARY = re.compile(r"\((자회사|종속회사)의주요경영사항\)")
AFM_BUYBACK = re.compile(r"(?i)\b(share|stock)\s+(repurchase|buy-?\s?back)|repurchase program")
LEGAL_FORMS = {"nv", "plc", "bv", "se", "sa", "ltd", "limited", "holding", "holdings", "group", "groep", "koninklijke"}


def cut(text, limit=TEXT_MAX):
    """Shorten to `limit` UTF-16 units (what the Worker counts), never inside a character."""
    text = " ".join(text.split())
    if len(text.encode("utf-16-le")) <= 2 * limit:
        return text
    while text and (len(text.encode("utf-16-le")) > 2 * (limit - 1) or unicodedata.combining(text[-1])):
        text = text[:-1]
    return text.rstrip() + "…"


def tw_subject(raw):
    # Filings carry character references and Kangxi radicals that look like, but are not, the normal characters.
    text = html.unescape(str(raw or "")).replace("\r", "").replace("\n", "")
    return "".join(unicodedata.normalize("NFKC", c) if "\u2e80" <= c <= "\u2fdf" else c for c in text).strip()


def tw_tone(subject, clause, detail=""):
    if TW_NEVER.search(subject):
        return "0"
    tones = {tone for tone, _, clauses, must, never in TW_RULES
             if (clauses is None or clause in clauses) and must.search(subject) and not never.search(subject)}
    if clause == 35 and TW_BUYBACK.search(subject) and TW_BUYBACK_GOAL.search(detail):
        tones.add("+")
    return tones.pop() if len(tones) == 1 else "0"


def tw_rows(raw, source):
    suffix, found, bad = TW_URLS[source][1], [], 0
    data = json.loads(raw.decode("utf-8-sig"))
    cp.req(isinstance(data, list) and data, "TW_LIST_EMPTY")
    for item in data:
        item = {str(k).strip(): v for k, v in item.items()}  # TWSE really names the column "主旨 "
        code, day = str(item.get("公司代號") or item.get("SecuritiesCompanyCode") or ""), str(item.get("發言日期") or "")
        subject = tw_subject(item.get("主旨"))
        date = cp.parse_iso_day(f"{int(day[:3]) + 1911}-{day[3:5]}-{day[5:]}") if re.fullmatch(r"\d{7}", day) else None
        if not (re.fullmatch(r"\d{4,6}[A-Z]?", code) and date and subject):
            bad += 1
            continue
        clause = re.search(r"\d+", str(item.get("符合條款") or ""))
        tone = tw_tone(subject, int(clause[0]) if clause else 0, str(item.get("說明") or ""))
        clock = str(item.get("發言時間") or "0").zfill(6)
        found.append((date.isoformat(), clock, code + suffix, [date.isoformat(), tone, cut(subject), source, TW_LINK + code]))
    cp.req(bad * 10 <= len(data), "TW_LIST_FORMAT_CHANGED")
    return [(symbol, row) for _, _, symbol, row in sorted(found, key=lambda x: x[:2], reverse=True)]


def kr_text(title):
    """(tone, Chinese text) of one DART form name."""
    fixed = "정정]" in title  # a correction can also shrink the contract, so it carries no tone
    form = re.sub(r"\s", "", re.sub(r"\[[^\]]*\]", "", title)).replace("·", "ㆍ")
    form = re.sub(r"^주요사항보고서\((.*?결정)\)", r"\1", form)
    subsidiary = bool(KR_SUBSIDIARY.search(form))
    form = KR_SUBSIDIARY.sub("", form).replace("(자율공시)", "")
    known, suffix_zh = KR_FORMS.get(form), ""
    if known is None and (known := KR_FORMS.get(form.split("(")[0])):
        # The bracket narrows the form; only the halt and the disclosure forms keep their meaning with one.
        known = known if form.startswith("불성실공시법인지정") else ("0", known[1])
        if form.startswith("주권매매거래정지(상장폐지"):
            known = ("-", "因下市事由停止交易")
    if known is None:
        for cand in (form, form.split("(")[0]):
            for suf, zh in KR_SUFFIXES:
                if cand.endswith(suf) and (hit := KR_FORMS.get(cand[:-len(suf)])):
                    known, suffix_zh = ("0", hit[1]), zh
                    break
            if known is not None:
                break
    if known is None:
        return "0", cut("韓文公告：" + form)
    return "0" if fixed else known[0], cut(("子公司" if subsidiary else "") + known[1] + suffix_zh + ("（更正）" if fixed else ""))


def kr_rows(raw, corp):
    feed = cp.safe_parse_xml(raw)
    cp.req(feed.tag == "rss" and feed.find("channel") is not None, "DART_RSS_INVALID")
    cp.req("존재하지" not in (feed.findtext("./channel/title") or ""), "DART_COMPANY_UNKNOWN")
    rows = []
    for item in feed.findall("./channel/item"):
        link, when = item.findtext("link", ""), cp.parse_utc_flex(item.findtext("pubDate", ""))
        form = item.findtext("title", "").partition(" - ")[2]
        cp.req(re.fullmatch(r"https://dart\.fss\.or\.kr/api/link\.jsp\?rcpNo=\d{14}", link) and when and form, "DART_ITEM_INVALID")
        rows.append([(when + timedelta(hours=9)).date().isoformat(), *kr_text(form), "DART", link])
    return sorted(rows, key=lambda r: r[0], reverse=True)


def kr_corp(raw, code):
    """DART's own company number for one stock code; None unless the page shows exactly that code."""
    hits = re.findall(r"select\('(\d{8})'\)[\s\S]*?<td>\s*(\w{6})\s*</td>", raw.decode("utf-8", "replace"))
    match = {corp for corp, shown in hits if shown == code}
    return match.pop() if len(match) == 1 else None


def name_words(name):
    words = re.findall(r"[a-z0-9]+", unicodedata.normalize("NFKD", name.lower().replace(".", "")))
    return tuple(w for w in words if w not in LEGAL_FORMS)


def afm_rows(raw, names):
    """{symbol: rows}. The register gives legal names only, so an issuer must match one listed name and no other."""
    table = [[r[0], r[1], ";".join(r[2:])] for r in csv.reader(io.StringIO(raw.decode("cp1252", "replace")), delimiter=";") if len(r) >= 3]
    cp.req(len(table) > 1000 and table[0][0].lstrip("\ufeff") == "Publicatie datum", "AFM_FORMAT_CHANGED")
    issuers = {name: name_words(name) for _, name, _ in table[1:]}
    found = {}
    for symbol, name in names.items():
        want = name_words(name)
        same = {i for i, w in issuers.items() if want and w == want} or {
            i for i, w in issuers.items() if len(want) > 1 and w[:len(want)] == want}
        rows = []
        for stamp, issuer, title in table[1:]:
            if issuer in same and cp.parse_iso_day(stamp[:10]):
                title = re.sub(r"\?(?=\d)", "", title)  # the export writes every euro sign as "?"
                rows.append([stamp[:10], "0", "買回自家股票公告" if AFM_BUYBACK.search(title) else cut("英文公告：" + title), "AFM", AFM_LINK])
        found[symbol] = sorted(rows, key=lambda r: r[0], reverse=True) if len(same) == 1 else None
    return found


def shorten(rows, limit):
    """At most `limit` of these newest-first rows, in the same order; rows without a tone are dropped first."""
    kept = sorted(range(len(rows)), key=lambda i: rows[i][1] == "0")[:limit]
    return [rows[i] for i in sorted(kept)]


def merge(old, new, today):
    """Newest first, one row per day and text, at most KEEP_ROWS; upgrades cached raw KR titles on read."""
    first, rows = (today - timedelta(days=KEEP_DAYS)).isoformat(), {}
    for row in [*new, *old]:
        if first <= row[0] <= (today + timedelta(days=1)).isoformat():  # Asia is a day ahead of UTC
            if len(row) >= 4 and row[3] == "DART" and isinstance(row[2], str) and row[2].startswith("韓文公告："):
                row = [row[0], *kr_text(row[2][5:]), *row[3:]]
            rows.setdefault((row[0], row[2]), row)
    return shorten(sorted(rows.values(), key=lambda r: r[0], reverse=True), KEEP_ROWS)


CARDS, WAITING = ("global_top20", "members"), ("discovery_radar", "bottleneck_watchlist", "waiting_global")


def pool_symbols(root, suffixes, parts=CARDS + WAITING):
    pool = cp.safe_read_json(root / "data/cache/active_pool.json", {}) or {}
    symbols = [str(e.get("symbol") if isinstance(e, dict) else e).upper() for part in parts for e in pool.get(part) or ()]
    return [s for s in dict.fromkeys(symbols) if s.endswith(suffixes)]


def listed_names(root, symbols):
    """Exchange names from the identity directory that the project already keeps."""
    if not symbols:
        return {}
    shards = (cp.safe_read_json(root / "data/cache/identity_shards_latest.json", {}) or {}).get("symbol_shards") or {}
    codes = {s.rsplit(".", 1)[0]: s for s in symbols}
    return {codes[r[0]]: r[4] for shard in shards.values() for r in shard.get("rows") or ()
            if r[0] in codes and r[1] == "EURONEXT AMSTERDAM"}


def admitted(root, now):
    import public_options_provider_gate as gate
    policy = gate.load_public_data_policy(root, today=now.date())
    afm = {"AFM"} if AFM_REVIEWED <= now.date().isoformat() <= AFM_REVIEW_ENDS else set()
    return afm | {source for source, (provider, place, venue) in RIGHTS.items() if gate.public_data_source_admission(
        {"provider_id": provider, "jurisdiction": place, "venue": venue, "data_kind": "exchange_notice_metadata",
         "publication_scope": "public_line_display"}, policy) is None}


def load(root):
    doc = cp.safe_read_json(Path(root) / OUTPUT, None)
    return doc if isinstance(doc, dict) and doc.get("schema") == SCHEMA and isinstance(doc.get("rows"), dict) else {}


def collect(root, now, fetch, *, allowed, sleep=time.sleep):
    """One polite pass. Returns (document, number of requests, failed sources)."""
    doc, today, stamp = load(root), now.date(), cp.utc_iso(now)
    rows, sources = dict(doc.get("rows") or {}), dict(doc.get("sources") or {})
    companies, budget = dict(doc.get("companies") or {}), doc.get("budget") or {}
    used = start = budget.get("n", 0) if budget.get("d") == today.isoformat() else 0
    failed = []

    def old(value, hours):
        when = cp.parse_utc_iso(value)
        return when is None or not timedelta(0) <= now - when < timedelta(hours=hours)

    def get(url, **extra):
        nonlocal used
        cp.req(used < REQUESTS_PER_DAY, "DAILY_REQUEST_LIMIT")
        if used > start:
            sleep(1.0)
        used += 1
        return fetch(url, **extra)

    def attempt(source, work):
        entry = {**sources.get(source, {}), "tried": stamp}
        try:
            entry.update(status="OK", at=stamp, n=work())
            entry.pop("reason", None)
        except Exception as error:  # one broken source must not stop the others
            entry.update(status="FAIL", reason=str(error)[:80] or type(error).__name__)
            failed.append(source)
        sources[source] = entry

    def due(source, hours):
        entry = sources.get(source, {})
        return source in allowed and old(entry.get("at"), hours) and old(entry.get("tried"), min(hours, 2))

    def taiwan(source):
        found = {}
        for symbol, row in tw_rows(get(TW_URLS[source][0]), source):
            found.setdefault(symbol, []).append(row)
        for symbol, new in found.items():
            rows[symbol] = merge(rows.get(symbol, []), new, today)
        return sum(map(len, found.values()))

    def netherlands():
        names = listed_names(root, pool_symbols(root, (".AS",)))
        if not names:
            return 0
        found = afm_rows(get(AFM_CSV), names)
        for symbol, new in found.items():
            if new is not None:
                rows[symbol] = merge(rows.get(symbol, []), new, today)
                companies[symbol] = {"at": stamp}
        return sum(len(new or ()) for new in found.values())

    def korea(symbol):
        known = companies.get(symbol, {})
        corp = known.get("corp")
        companies[symbol] = {**known, "tried": stamp}
        if not corp:
            form = urllib.parse.urlencode({"textCrpNm": symbol[:6], "currentPage": 1, "maxResults": 15}).encode()
            corp = kr_corp(get(DART_SEARCH, data=form), symbol[:6])
            cp.req(corp, "DART_CODE_NOT_FOUND")
            companies[symbol]["corp"] = corp
        rows[symbol] = merge(rows.get(symbol, []), kr_rows(get(DART_RSS + corp), corp), today)
        companies[symbol]["at"] = stamp
        return len(rows[symbol])

    for source in TW_URLS:
        if due(source, 6):
            attempt(source, lambda: taiwan(source))
    if due("AFM", 20):
        attempt("AFM", netherlands)
    if "DART" in allowed:
        cards = pool_symbols(root, (".KS", ".KQ"), CARDS)
        last = {s: companies.get(s, {}).get("tried") or "" for s in pool_symbols(root, (".KS", ".KQ"))}
        if not last:
            sources.pop("DART", None)  # nothing to ask, so its last success may be old
        # Card companies daily, the others in turn: the feed holds five business days, so waiting a day or two loses nothing.
        wanted = sorted((s for s in last if old(last[s], 20)), key=lambda s: (s not in cards, last[s]))
        kr_ok = kr_n = 0
        kr_err = None
        for symbol in wanted[:KR_PER_RUN]:
            if used < KR_STOP_AT:
                try:
                    kr_n += korea(symbol)
                    kr_ok += 1
                except Exception as error:
                    kr_err = str(error)[:80] or type(error).__name__
                    failed.append("DART")
        if kr_ok or kr_err:
            entry = {**sources.get("DART", {}), "tried": stamp}
            if kr_ok:
                entry.update(status="OK", at=stamp, n=kr_n)
                entry.pop("reason", None)
            else:
                entry.update(status="FAIL", reason=kr_err)
            sources["DART"] = entry
    for source in set(SOURCE_OF.values()) - set(allowed):
        sources[source] = {"status": "OFF", "reason": "RIGHTS_NOT_ADMITTED"}
    rows = {s: kept for s, old_rows in rows.items() if (kept := merge(old_rows, [], today))}
    covered = {suffix for suffix, source in SOURCE_OF.items() if source in allowed}
    any_ok = any(s.get("at") == stamp for s in sources.values())
    gen_at = stamp if any_ok or not doc.get("generated_at") else doc["generated_at"]
    return {
        "schema": SCHEMA, "generated_at": gen_at, "rows": rows, "sources": sources,
        "companies": {s: v for s, v in companies.items() if not old(v.get("tried") or v.get("at"), 24 * 90)},
        "no_source": sorted(s for s in cp._markets() if s and s not in covered),
        "budget": {"d": today.isoformat(), "n": used},
    }, used - start, failed


def run(root, now=None, fetch=None, sleep=time.sleep):
    """Collector entry: never raises; returns OK, SKIPPED_FRESH or FAILED:<why>."""
    root, now = Path(root), now or cp.utc_now()
    try:
        fetch = fetch or cp.make_https_getter(allowed_hosts=HOSTS, headers={"User-Agent": AGENT}, timeout=30.0, max_bytes=MAX_BYTES)
        allowed = admitted(root, now)
        if not allowed:
            return "FAILED:RIGHTS_NOT_ADMITTED"
        doc, requests, failed = collect(root, now, fetch, allowed=allowed, sleep=sleep)
        if not requests and load(root) and not failed:
            return "SKIPPED_FRESH"
        cp.atomic_write_json(root / OUTPUT, doc)
        return "FAILED:" + ",".join(dict.fromkeys(failed)) if failed else "OK"
    except Exception as error:
        return f"FAILED:{type(error).__name__}"


def fresh(doc, now):
    when = cp.parse_utc_iso((doc or {}).get("generated_at"))
    return when is not None and timedelta(minutes=-5) <= now - when <= timedelta(days=MAX_AGE_DAYS)


def card_events(doc, symbol, now, limit=2):
    """Rows for one card, newest first; good or bad news goes before neutral news when there is no room for both."""
    rows = merge(doc["rows"].get(symbol.upper(), []), [], now.date()) if fresh(doc, now) else []
    return shorten(rows, limit)


def card_note(doc, symbol, now):
    """Why the card shows no announcement: None = the source was read and had none (or the company files with the SEC)."""
    symbol = symbol.upper()
    suffix = symbol[symbol.rfind("."):] if "." in symbol else ""
    if suffix not in cp._markets() or not suffix:
        return None
    if not fresh(doc, now):
        return "公告資料未更新" if suffix in SOURCE_OF else NO_SOURCE
    if suffix in doc.get("no_source", ()):
        return NO_SOURCE
    source = SOURCE_OF[suffix]
    entry = doc["companies"].get(symbol, {}) if source in ("DART", "AFM") else doc["sources"].get(source, {})
    when = cp.parse_utc_iso(entry.get("at"))
    if when is None:
        return "尚未查詢本公司公告"
    if now - when > timedelta(days=4):
        return f"公告來源自 {when.date().isoformat()} 起未更新"
    # the Taiwan exchanges list one day at a time: the card may only speak for the days read so far
    first, exchange = min((r[0] for rows in doc["rows"].values() for r in rows if r[3] == source), default=""), {"TWSE": "證交所", "TPEx": "櫃買中心"}.get(source)
    if exchange and not doc["rows"].get(symbol) and first > (now.date() - timedelta(days=KEEP_DAYS - 2)).isoformat():
        return f"自 {first} 起未收到公告（來源：{exchange}）"
    return None


def seal_events(root, now, limit=2):
    """{symbol: [[date, text, None, 0], ...]} in the row form of v342_sec_seal.events()."""
    doc, label = load(root), {"+": "利多：", "-": "利空：", "0": ""}
    if not fresh(doc, now):
        return {}
    return {s: [[r[0], cut(label[r[1]] + r[2], 40), None, 0] for r in card_events(doc, s, now, limit)] for s in doc["rows"]}


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1])
    result = run(parser.parse_args(argv).root)
    print("NONUS_EVENTS=" + result)
    return 1 if result.startswith("FAILED") else 0


if __name__ == "__main__":
    raise SystemExit(main())
