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
TW_URLS = {
    "TWSE": ("https://openapi.twse.com.tw/v1/opendata/t187ap04_L", ".TW"),
    "TPEx": ("https://www.tpex.org.tw/openapi/v1/mopsfin_t187ap04_O", ".TWO"),
}
TW_LINK = "https://mops.twse.com.tw/mops/#/web/t146sb05?companyId="
DART_SEARCH, DART_RSS = "https://dart.fss.or.kr/dsae001/search.ax", "https://dart.fss.or.kr/api/companyRSS.xml?crpCd="
AFM_CSV = "https://www.afm.nl/export.aspx?type=fb94a1d1-ee14-4103-b6ca-02ad6ec9d8b6&format=csv"
AFM_LINK = "https://www.afm.nl/en/sector/registers/meldingenregisters/openbaarmaking-voorwetenschap"
SOURCE_OF = {".TW": "TWSE", ".TWO": "TPEx", ".KS": "DART", ".KQ": "DART", ".AS": "AFM"}
RIGHTS = {  # config/public-data-provider-rights-v1.json
    "TWSE": ("twse_openapi_public", "TW", "TWSE_OPENAPI"),
    "TPEx": ("tpex_openapi_public", "TW", "TPEX_OPENAPI"),
    "DART": ("fss_dart_public_filings", "KR", "FSS_DART"),
}
# Not in that file: one entry dated today makes the whole policy invalid for every earlier clock, tests included.
# "May only be copied and/or distributed ... with the explicit acknowledgement of the AFM as the source" (robots.txt: Allow /)
# https://www.afm.nl/en/over-de-afm/over-deze-website
AFM_REVIEWED, AFM_REVIEW_ENDS = "2026-12-23", "2027-12-23"

# Taiwan: (tone, rule, official clause numbers or None, subject must match, subject must not match).
# Clause numbers: TWSE material-information procedure, article 4 (read 2026-12-24); TPEx uses the same for those named.
TW_NEVER = re.compile("更正|澄清|撤銷|取消|駁回|報導|傳聞")
TW_RULES = [(tone, rule, clauses, re.compile(must), re.compile(never)) for tone, rule, clauses, must, never in (
    ("-", "cyber", None, "資(訊|通)?安(全)?事件|網路攻擊|駭客|勒索", "演練|防護|保險|理賠"),
    ("-", "fire", None, "火災|火警|爆炸|氣爆", "理賠|保險|復工|恢復|演練"),
    ("-", "stopped", None, "停工|停產|減產", "復工|恢復|停班"),
    ("-", "penalty", None, "裁罰|罰鍰", "免罰|免予|退還"),
    ("-", "restricted", None, "變更交易方法|股票停止買賣", "恢復|回復|停止變更|減資|換發|換股|面額|更名|合併|轉換|公司債|特別股"),
    ("-", "restated", (30, 31), "重編.*財務報", "無須|毋須|無需"),
    ("-", "seized", (2,), "(收到|接獲|遭).*(執行命令|扣押)", "解除"),
    ("-", "insolvent", None, "退票|拒絕往來|聲請(重整|破產)|無法(如期)?(償還|償付|兌付)", "清償|註記"),
    ("-", "guide_down", None, "(調降|下修|調減).*(財務預測|財測)|(財務預測|財測).*(調降|下修|調減)", "調升|上修"),
    ("+", "guide_up", None, "(調升|上修|調增).*(財務預測|財測)|(財務預測|財測).*(調升|上修|調增)", "調降|下修"),
    ("+", "order", None, "(取得|接獲|獲得|承接).*訂單|本公司得標", "減少|終止|土地|不動產|房地|地上權|標售|處分|出售"),
    ("+", "best_bid", None, "獲選.*最優申請人", "$^"),
    ("+", "drug", None, "^(?=.*(新藥|藥品|藥證|臨床試驗|生物相似藥|學名藥|醫療器材)).*(獲|取得).*(核准|許可|藥證)",
     "終止|中止|暫停|撤回|補件|未獲|不予|展延|(核准|許可|藥證)申請|申請(核准|許可)"),
    ("+", "won_case", None, "勝訴", "敗訴|部分|對造|原告"),
)]
# A buy-back counts only when the filing itself says the shares are bought to protect holders, not to pay staff.
TW_BUYBACK, TW_BUYBACK_GOAL = re.compile("董事會.*買回|買回.*董事會"), re.compile(r"買回股份目的[:：]\s*維護公司信用及股東權益")

# Korea: DART form names are a fixed official list, so the form name alone decides. Counted on 500 filings of 2026-12-21..23.
KR_FORMS = {form: (tone, text) for tone, form, text in (
    ("+", "단일판매ㆍ공급계약체결", "簽訂銷售或供貨合約"),
    ("+", "주식소각결정", "決定註銷自家股票"),
    ("-", "단일판매ㆍ공급계약해지", "銷售或供貨合約終止"),
    ("-", "횡령ㆍ배임사실확인", "確認侵占或背信"),
    ("-", "횡령ㆍ배임혐의발생", "發生侵占或背信嫌疑"),
    ("-", "사채원리금미지급발생", "公司債本息未能支付"),
    ("-", "거래처와의거래중단", "與客戶或供應商停止往來"),
    ("-", "중대재해발생", "發生重大工安事故"),
    ("-", "불성실공시법인지정예고", "交易所預告列為揭露不實公司"),
    ("-", "불성실공시법인지정", "交易所列為揭露不實公司"),
    ("0", "유상증자결정", "決定現金增資"),
    ("0", "전환사채권발행결정", "決定發行可轉換公司債"),
    ("0", "교환사채권발행결정", "決定發行可交換公司債"),
    ("0", "신주인수권부사채권발행결정", "決定發行附認股權公司債"),
    ("0", "자기주식취득결정", "決定買回自家股票"),
    ("0", "자기주식처분결정", "決定處分自家股票"),
    ("0", "자기주식취득결과보고서", "買回自家股票結果"),
    ("0", "자기주식처분결과보고서", "處分自家股票結果"),
    ("0", "타법인주식및출자증권취득결정", "決定取得其他公司股權"),
    ("0", "타법인주식및출자증권처분결정", "決定處分其他公司股權"),
    ("0", "신규시설투자등", "新設備或廠房投資"),
    ("0", "유형자산취득결정", "決定取得不動產或設備"),
    ("0", "유형자산양수결정", "決定取得不動產或設備"),
    ("0", "유형자산처분결정", "決定處分不動產或設備"),
    ("0", "회사합병결정", "決定合併"),
    ("0", "회사분할결정", "決定分割"),
    ("0", "주식교환ㆍ이전결정", "決定股份交換"),
    ("0", "현금ㆍ현물배당결정", "決定配發股利"),
    ("0", "영업(잠정)실적(공정공시)", "公布初步業績"),
    ("0", "연결재무제표기준영업(잠정)실적(공정공시)", "公布初步業績"),
    ("0", "기업설명회(IR)개최", "舉行法人說明會"),
    ("0", "주주총회소집결의", "召開股東會"),
    ("0", "주주총회소집공고", "召開股東會"),
    ("0", "임시주주총회결과", "股東臨時會結果"),
    ("0", "정기주주총회결과", "股東常會結果"),
    ("0", "최대주주변경", "最大股東變更"),
    ("0", "대표이사변경", "執行長變更"),
    ("0", "상호변경안내", "公司更名"),
    ("0", "주권매매거래정지", "股票暫停交易"),
    ("0", "주식등의대량보유상황보고서", "大股東持股申報"),
    ("0", "최대주주등소유주식변동신고서", "大股東持股變動"),
    ("0", "소송등의제기ㆍ신청", "訴訟提起"),
    ("0", "소송등의판결ㆍ결정", "訴訟判決"),
    ("0", "주주명부폐쇄기간또는기준일설정", "訂定股東名冊基準日"),
    ("0", "타인에대한채무보증결정", "決定為他人保證債務"),
    ("0", "타인에대한담보제공결정", "決定為他人提供擔保"),
    ("0", "금전대여결정", "決定資金貸與"),
    ("0", "최대주주변경을수반하는주식담보제공계약체결", "大股東質押股票"),
    ("0", "전환가액의조정", "調整可轉換公司債轉換價"),
    ("0", "자기전환사채만기전취득결정", "決定提前買回可轉換公司債"),
    ("0", "주식매수선택권부여에관한신고", "授予員工認股權"),
    ("0", "매출액또는손익구조30%(대규모법인은15%)이상변동", "營收或獲利大幅變動"),
    ("0", "장래사업ㆍ경영계획", "公布未來營運計畫"),
    ("0", "투자판단관련주요경영사항", "重要經營事項"),
    ("0", "기타경영사항", "其他經營事項"),
    ("0", "증권신고서", "發行證券申報"),
    ("0", "투자설명서", "發行證券說明書"),
    ("0", "증권발행결과", "證券發行結果"),
    ("0", "사업보고서", "年度報告"),
    ("0", "반기보고서", "半年報"),
    ("0", "분기보고서", "季報"),
    ("0", "동일인등출자계열회사와의상품ㆍ용역거래", "集團內部交易"),
    ("0", "특수관계인과의내부거래", "集團內部交易"),
    ("0", "특수관계인에대한부동산임대", "集團內部交易"),
    ("0", "특수관계인에대한증여", "對關係人捐贈"),
)}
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
    known = KR_FORMS.get(form)
    if known is None and (known := KR_FORMS.get(form.split("(")[0])):
        # The bracket narrows the form; only the halt and the disclosure forms keep their meaning with one.
        known = known if form.startswith("불성실공시법인지정") else ("0", known[1])
        if form.startswith("주권매매거래정지(상장폐지"):
            known = ("-", "因下市事由停止交易")
    if known is None:
        return "0", cut("韓文公告：" + form)
    return "0" if fixed else known[0], cut(("子公司" if subsidiary else "") + known[1] + ("（更正）" if fixed else ""))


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
    """Newest first, one row per day and text, at most KEEP_ROWS."""
    first, rows = (today - timedelta(days=KEEP_DAYS)).isoformat(), {}
    for row in [*new, *old]:
        if first <= row[0] <= (today + timedelta(days=1)).isoformat():  # Asia is a day ahead of UTC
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
