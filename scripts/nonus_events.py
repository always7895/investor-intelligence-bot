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
from datetime import datetime, timedelta, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import core_primitives as cp  # noqa: E402

SCHEMA = "nonus-events-v1"
OUTPUT = "data/cache/nonus_events_latest.json"
KEEP_DAYS, KEEP_ROWS, TEXT_MAX = 30, 5, 60
MAX_AGE_DAYS = 7
REQUESTS_PER_DAY, COMPANY_STOP_AT, KR_PER_RUN = 90, 78, 2  # reserve 12/day for TWSE/TPEx/AFM exchange lists
KR_STOP_AT = COMPANY_STOP_AT
MAX_BYTES = 12_000_000
NO_SOURCE = "本市場未接公告來源"
AGENT = "Mozilla/5.0 (compatible; public-data-reader/1.0)"
_CATALOG_DOC = cp.safe_read_json(Path(__file__).resolve().parents[1] / "config/bottleneck-search-catalog-v1.json") or {}
_NE_CFG = _CATALOG_DOC.get("nonus_events_cfg") or {}
HOSTS = tuple(_NE_CFG.get("hosts") or ())
TW_URLS = {k: tuple(v) for k, v in (_NE_CFG.get("tw_urls") or {}).items()}
_U = _NE_CFG.get("urls") or {}
TW_LINK, DART_SEARCH, DART_RSS, AFM_CSV, AFM_LINK = _U["tw_link"], _U["dart_search"], _U["dart_rss"], _U["afm_csv"], _U["afm_link"]
TDNET_URL, HKEX_STOCKS_URL, HKEX_SEARCH_URL, ASX_ANN_URL = _U["tdnet"], _U["hkex_stocks"], _U["hkex_search"], _U["asx"]
SOURCE_OF = dict(_NE_CFG.get("source_of") or {})
RIGHTS = {k: tuple(v) for k, v in (_NE_CFG.get("rights") or {}).items()}
AFM_REVIEWED, AFM_REVIEW_ENDS = "2026-12-23", "2027-12-23"
_compile_rules = lambda key: [(t, re.compile(m, re.I), re.compile(n, re.I)) for t, m, n in (_NE_CFG.get(key) or ())]
TDNET_RULES, HKEX_RULES, ASX_RULES = _compile_rules("tdnet_rules"), _compile_rules("hkex_rules"), _compile_rules("asx_rules")

TW_NEVER = re.compile("更正|澄清|撤銷|取消|駁回|報導|傳聞")
TW_RULES = [(tone, rule, tuple(clauses) if clauses else None, re.compile(must), re.compile(never))
            for tone, rule, clauses, must, never in (_CATALOG_DOC.get("tw_rules") or ())]
TW_BUYBACK, TW_BUYBACK_GOAL = re.compile("董事會.*買回|買回.*董事會"), re.compile(r"買回股份目的[:：]\s*維護公司信用及股東權益")
KR_FORMS = {k: tuple(v) for k, v in (_CATALOG_DOC.get("kr_forms") or {}).items()}
KR_SUFFIXES = tuple(tuple(r) for r in (_NE_CFG.get("kr_suffixes") or ()))
KR_SUBSIDIARY = re.compile(r"\((자회사|종속회사)의주요경영사항\)")
AFM_BUYBACK = re.compile(r"(?i)\b(share|stock)\s+(repurchase|buy-?\s?back)|repurchase program")
LEGAL_FORMS = set(_NE_CFG.get("legal_forms") or ())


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


def _rule_tone(title, rules):
    tones = {t for t, must, never in rules if must.search(title) and not never.search(title)}
    return tones.pop() if len(tones) == 1 else "0"


def _ok_url(u, prefix, fallback):
    return u if isinstance(u, str) and len(u) <= 160 and u.startswith(prefix) and not any(ord(c) <= 32 for c in u) else fallback


def tdnet_rows(raw):
    doc = json.loads(raw.decode("utf-8", "replace"))
    items = doc.get("items") if isinstance(doc, dict) else None
    out = []
    for it in items if isinstance(items, list) else ():
        td = it.get("Tdnet") if isinstance(it, dict) else None
        if not isinstance(td, dict):
            continue
        day, title, link = str(td.get("pubdate") or "")[:10], str(td.get("title") or "").strip(), str(td.get("document_url") or "")
        if link.startswith("https://webapi.yanoshin.jp/rd.php?https://www.release.tdnet.info/"):
            link = link.split("?", 1)[1]
        if cp.parse_iso_day(day) and title:
            out.append([day, _rule_tone(title, TDNET_RULES), cut("日文開示：" + title), "TDNET", _ok_url(link, "https://www.release.tdnet.info/", "https://www.release.tdnet.info/")])
    return sorted(out, key=lambda r: r[0], reverse=True)


def hkex_rows(raw):
    body = json.loads(raw.decode("utf-8", "replace"))
    cp.req(isinstance(body, dict) and "result" in body, "HKEX_FORMAT_CHANGED")
    parsed = json.loads(body["result"]) if isinstance(body.get("result"), str) else body.get("result")
    cp.req(parsed is None or isinstance(parsed, list), "HKEX_FORMAT_CHANGED")
    arr = parsed or []
    out = []
    for it in arr:
        if not isinstance(it, dict):
            continue
        m = re.match(r"(\d{2})/(\d{2})/(\d{4})", str(it.get("DATE_TIME") or ""))
        title = html.unescape(re.sub(r"<[^>]+>", " ", str(it.get("TITLE") or it.get("SHORT_TEXT") or ""))).strip()
        if not (m and title):
            continue
        day = f"{m[3]}-{m[2]}-{m[1]}"
        link = str(it.get("FILE_LINK") or "")
        url = _ok_url("https://www1.hkexnews.hk" + link if link.startswith("/") else "", "https://www1.hkexnews.hk/", "https://www1.hkexnews.hk/")
        if cp.parse_iso_day(day):
            out.append([day, _rule_tone(title, HKEX_RULES), cut(title), "HKEX", url])
    return sorted(out, key=lambda r: r[0], reverse=True)


def asx_rows(raw):
    doc = json.loads(raw.decode("utf-8", "replace"))
    data = doc.get("data") if isinstance(doc, dict) else None
    items = data.get("items") if isinstance(data, dict) else None
    out = []
    for it in items if isinstance(items, list) else ():
        if not isinstance(it, dict):
            continue
        day, title = str(it.get("date") or "")[:10], str(it.get("headline") or it.get("header") or "").strip()
        u = _ok_url(str(it.get("url") or ""), "https://", "https://www.asx.com.au/")
        if cp.parse_iso_day(day) and title:
            out.append([day, _rule_tone(title, ASX_RULES), cut(title), "ASX", u])
    return sorted(out, key=lambda r: r[0], reverse=True)


def admitted(root, now):
    import public_options_provider_gate as gate
    policy = gate.load_public_data_policy(root, today=now.date())
    day_s = now.date().isoformat()
    rev = {"AFM", "TDNET", "HKEX", "ASX"} if AFM_REVIEWED <= day_s <= AFM_REVIEW_ENDS else set()
    return rev | {source for source, (provider, place, venue) in RIGHTS.items() if gate.public_data_source_admission(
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
    def poll_exchange(src, suffixes, per_run, fn):
        if src not in allowed:
            return
        cards = pool_symbols(root, suffixes, CARDS)
        last = {s: companies.get(s, {}).get("tried") or "" for s in pool_symbols(root, suffixes)}
        if not last:
            sources.pop(src, None)
            return
        wanted = sorted((s for s in last if old(last[s], 20)), key=lambda s: (s not in cards, last[s]))
        ok_n = tot_n = 0
        err_s = None
        for sym in wanted[:per_run]:
            if used >= COMPANY_STOP_AT:
                break
            companies[sym] = {**companies.get(sym, {}), "tried": stamp}
            try:
                got = fn(sym)
                rows[sym] = merge(rows.get(sym, []), got, today)
                companies[sym]["at"] = stamp
                tot_n += len(rows[sym])
                ok_n += 1
            except Exception as error:
                err_s = str(error)[:80] or type(error).__name__
                failed.append(src)
        if ok_n or err_s:
            entry = {**sources.get(src, {}), "tried": stamp}
            if ok_n:
                entry.update(status="OK", at=stamp, n=tot_n)
                entry.pop("reason", None)
            else:
                entry.update(status="FAIL", reason=err_s)
            sources[src] = entry

    poll_exchange("TDNET", (".T",), 3, lambda s: tdnet_rows(get(TDNET_URL.format(code=s[:-2]))))
    poll_exchange("ASX", (".AX",), 2, lambda s: asx_rows(get(ASX_ANN_URL.format(code=s[:-3]))))
    if "HKEX" in allowed and pool_symbols(root, (".HK",)):
        hk_c = root / "data/cache/hkex_stocklist.json"
        _parse_hk = lambda b: {str(r.get("c") or "").lstrip("0").zfill(4) + ".HK": int(r["i"]) for r in json.loads(b.decode("utf-8", "replace")) if isinstance(r, dict) and r.get("c") and r.get("i")}
        hk_map, hk_err = {}, None
        if hk_c.is_file() and not old(cp.utc_iso(datetime.fromtimestamp(hk_c.stat().st_mtime, timezone.utc)), 24):
            hk_map = cp.try_call(lambda: _parse_hk(hk_c.read_bytes()), {}, Exception)
        if len(hk_map) < 500 and used < COMPANY_STOP_AT:
            try:
                hk_raw = get(HKEX_STOCKS_URL)
                m_new = _parse_hk(hk_raw)
                cp.req(len(m_new) >= 500, "HKEX_STOCKLIST_SMALL")
                cp.atomic_write_bytes(hk_c, hk_raw)
                hk_map = m_new
            except Exception as error:
                hk_err = str(error)[:80] or type(error).__name__
                hk_map = cp.try_call(lambda: _parse_hk(hk_c.read_bytes()), {}, Exception) if hk_c.is_file() else {}
        if len(hk_map) >= 500:
            f_d, t_d = (today - timedelta(days=KEEP_DAYS)).strftime("%Y%m%d"), today.strftime("%Y%m%d")
            poll_exchange("HKEX", (".HK",), 2, lambda s: (cp.req(s in hk_map, "HKEX_CODE_NOT_FOUND"), hkex_rows(get(HKEX_SEARCH_URL.format(sid=hk_map[s], f=f_d, t=t_d))))[1])
        elif hk_err:
            sources["HKEX"] = {**sources.get("HKEX", {}), "tried": stamp, "status": "FAIL", "reason": hk_err}
            failed.append("HKEX")

    for source in (set(RIGHTS) | {"AFM"} | (set(sources) & set(SOURCE_OF.values()))) - set(allowed):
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
    entry = doc["companies"].get(symbol, {}) if source in ("DART", "AFM", "TDNET", "HKEX", "ASX") else doc["sources"].get(source, {})
    when = cp.parse_utc_iso(entry.get("at"))
    if when is None:
        return "尚未查詢本公司公告"
    if now - when > timedelta(days=4):
        return f"公告來源自 {when.date().isoformat()} 起未更新"
    # the Taiwan exchanges list one day at a time: the card may only speak for the days read so far
    exchange = {"TWSE": "證交所", "TPEx": "櫃買中心"}.get(source)
    if exchange and not doc["rows"].get(symbol):
        first = _earliest_by_source(doc).get(source, "")
        if first > (now.date() - timedelta(days=KEEP_DAYS - 2)).isoformat():
            return f"自 {first} 起未收到公告（來源：{exchange}）"
    return None


_FIRST_CACHE = [None, 0, {}]


def _earliest_by_source(doc):
    rd = doc.get("rows") or {}
    if _FIRST_CACHE[0] is rd and _FIRST_CACHE[1] == len(rd):
        return _FIRST_CACHE[2]
    out = {}
    for rs in rd.values():
        for r in rs:
            if len(r) >= 4 and (r[3] not in out or r[0] < out[r[3]]):
                out[r[3]] = r[0]
    _FIRST_CACHE[:] = [rd, len(rd), out]
    return out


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
