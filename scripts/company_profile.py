#!/usr/bin/env python3
"""Company profile for the cards: revenue by product or segment, customer concentration, CapEx change.

The first two come from the company's own annual report (one inline-XBRL document per fiscal year, read
once and kept by accession number); CapEx comes from data the project already has. A value that cannot be
proven is null and carries a reason. A failure here never stops a collection run.
"""
from __future__ import annotations

import argparse
import html
import json
import re
import sys
import time
import urllib.error
from datetime import date, datetime, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import core_primitives as cp  # noqa: E402
import ranking_write_policy as policy  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
SCHEMA = "company-profile-v1"
PARSER = 2
OUTPUT = "data/cache/company_profile_latest.json"
STORE = "data/cache/company_profile"
REPORT = "data/v342-sec-core/output/v342-sec-growth-report.json"
DAILY_SEC_REQUESTS = 60
RECHECK_DAYS = 7
RETRY_DAYS = 1
MAX_TEXT = 60
SUM_TOLERANCE = 0.02
ANNUAL_FORMS = ("10-K", "20-F", "40-F")
STALE_DAYS = 550  # an annual report older than this no longer describes the company

R_NO_FILING = "沒有美國證管會年報，也沒有可自動讀取的官方部門與客戶資料"
R_PENDING = "年報還沒讀取"
R_FETCH = "年報讀取失敗，下次再試"
R_OLD = "最近一份年報已超過 18 個月"
R_NO_TOTAL = "年報沒有可讀的總營收標記"
R_NO_SPLIT = "年報沒有加總等於總營收的產品或部門拆分"
R_LONG = "部門名稱太長，卡片放不下"
R_REGION = "公司只按地區劃分部門，沒有產品拆分"
R_NO_CUSTOMER = "年報沒有寫出單一客戶占營收的比例或客戶家數"
R_NO_CAPEX = "沒有兩個可比期間的資本支出"
R_SMALL_CAPEX = "資本支出不到營收 0.5%，年增率沒有意義"
R_RIGHTS = "資料來源的使用許可已過期"

REVENUE = tuple(dict.fromkeys(tag for _, tag in cp.REVENUE_TAGS))
CAPEX = (*(tag for _, tag in cp.CAPEX_TAGS), "PaymentsToAcquireProductiveAssets", "PaymentsForProceedsFromProductiveAssets", "PaymentsToAcquireOtherPropertyPlantAndEquipment", "PaymentsForCapitalImprovements")
AXES = ("EndMarketAxis", "ProductOrServiceAxis", "ProductsAndServicesAxis", "StatementBusinessSegmentsAxis", "SegmentsAxis")
CONSOLIDATION = ("ConsolidationItemsAxis", "SegmentConsolidationItemsAxis")
OTHER = "其他"
# Product and segment names seen in the filings of card companies. Unknown names stay in English.
ZH = {
    "product": "產品", "products": "產品", "service": "服務", "services": "服務", "subscriptions and services": "訂閱與服務",
    "data center": "資料中心", "datacenter": "資料中心", "edge": "終端裝置", "consumer": "消費性", "cloud": "雲端", "client devices": "用戶端裝置",
    "telecom": "電信", "industrial defense": "工業與國防", "industrial": "工業", "communications": "通訊", "automotive": "車用",
    "semiconductor systems": "半導體設備", "applied global services": "全球服務", "system": "設備", "systems": "系統",
    "customer support and other": "客戶支援與其他",
    "probe cards": "探針卡", "foundry logic": "晶圓代工與邏輯", "flash": "快閃記憶體", "commercial and industrial": "商業與工業", "infrastructure solutions": "基礎設施方案", "residential": "住宅",
    "product excluding spares": "設備產品", "services and spares": "服務與備品", "semiconductor solutions": "半導體方案",
    "infrastructure software": "基礎設施軟體", "wafer inspection": "晶圓檢測", "patterning": "圖案化量測",
    "specialty semiconductor process": "特殊製程", "pcb and component inspection": "電路板與元件檢測",
    "government": "政府", "government operating": "政府", "commercial": "商業", "advertising": "廣告", "software platform": "軟體平台", "apps": "應用程式",
    "data center and communications": "資料中心與通訊", "datacenter and communications": "資料中心與通訊", "communications infrastructure": "通訊基礎設施",
    "automotive industrial and others": "車用、工業與其他", "license": "授權", "license and other": "授權與其他", "product net": "產品",
    "aerospace and defense": "航太與國防", "refining": "煉油", "renewables": "再生燃料", "marketing": "行銷", "lubricants and specialties": "潤滑油與特用品", "lubricants and specialty": "潤滑油與特用品",
    "client": "用戶端裝置", "equipment": "設備", "industrial and defense": "工業與國防", "foundry and logic": "晶圓代工與邏輯", "customer support related revenue and other": "客戶支援與其他",
    "electrical americas": "美洲電氣", "electrical global": "全球電氣", "aerospace": "航太", "vehicle": "車輛", "raw materials and others": "原料與其他", "underground and infrastructure": "地下管線與基礎設施", "electric power": "電力",
    "client and gaming": "用戶端與遊戲", "embedded": "嵌入式", "compute": "運算", "networking": "網路", "gaming": "遊戲", "google services": "Google 服務", "google cloud": "Google 雲端",
    "substrates": "基板", "raw materials and other": "原料與其他", "installation": "安裝", "electricity": "售電", "materials": "材料", "magnetics": "磁材",
    "ball bonding equipment": "球焊設備", "wedge bonding equipment": "楔焊設備", "advanced solutions": "先進封裝方案", "aftermarket products and services aps": "售後產品與服務",
    "ticketing and venue license fee": "票務與場地授權", "sponsorship and signage suite and advertising commission": "贊助、看板與包廂", "food beverage and merchandise": "餐飲與商品",
    "arena licensing fees and other leasing": "場館授權與租賃", "aerospace and defense components": "航太與國防", "automotive components": "車用", "data center computing": "資料中心運算",
    "medical industrial instrumentation": "醫療與工業儀器", "networking communication": "網路通訊", "technology": "設備銷售", "technology rentals": "設備租賃",
    "image enhancement and maintenance services": "影像處理與維護", "finance income": "融資收入", "transportation fuels": "運輸燃料", "asphalt fuel oil and other": "瀝青與燃料油",
    "crude oil": "原油", "transportation and logistic services": "運輸物流服務", "work truck attachments": "工程車配件", "work truck solutions": "工程車改裝", "royalty": "權利金", "milestone": "里程碑金",
    "copper": "銅", "gold products and services": "金", "gold": "金", "nxe": "EUV", "exe": "High-NA EUV", "arf immersion": "ArF 浸潤式", "arf dry": "ArF 乾式", "metrology and inspection": "量測與檢測",
    "advanced": "先進封裝", "mainstream": "主流封裝", "semiconductor test": "半導體測試", "product test": "產品測試", "robotics": "機器人", "components": "元件",
    "systems and software": "系統與軟體", "parts": "零件", "communications and other": "通訊與其他", "service fees": "服務費", "sales of products": "產品",
    "enclosures": "機櫃與外殼", "electrical and fastening solutions": "電氣與緊固方案", "data centers": "資料中心", "on highway applications": "公路車輛",
    "heat transfer solutions": "熱傳方案", "heavy duty equipment": "重型設備", "hvac technologies": "空調技術",
    "advanced protection and sensing": "防護與感測", "io t systems and connectivity": "物聯網系統與連線", "signal integrity": "訊號完整性",
    "lubricants and specialty products": "潤滑油與特用品", "midstream": "中游運輸", "commercial aerospace": "民用航太",
}
REGION = re.compile(r"(?:(?:americas?|north|south|latin|central|emea|europe\w*|asia\w*|pacific|japan|greater|china|korea|taiwan|international|domestic|"
                    r"united|states|kingdom|canada|middle|east|west|africa|india|rest|of|world|the|and|u ?s|foreign|other)\s*)+", re.I)
OTHER_NAME = re.compile(r"(?:all )?others?\b.*|product and service other|corporate.*|.*reconciling.*|.*non ?segment.*|.*eliminations?", re.I)
NOT_A_NAME = set("revenue revenues net sales total segment segments reportable operating external from to of by the customer customers consolidated third party parties contracts with trade amount and".split())
GENERIC = {"product", "products", "service", "services", "subscriptions and services", "product net"}

NUMBER_WORDS = {w: i for i, w in enumerate("zero one two three four five six seven eight nine ten".split())} | {"fifteen": 15, "twenty": 20, "a single": 1, "single": 1}
ZH_COUNT = {2: "兩", 3: "三", 5: "五", 10: "十", 20: "二十"}
COUNT_WORD = r"(?:\d{1,2}|one|two|three|four|five|six|seven|eight|nine|ten|fifteen|twenty)"
VERB = r"(?:accounted for|accounting for|represented|representing|represents?|comprised|contributed|contributing|constituted|was|were|exceeded)"
OF_REVENUE = r"(?:of|in) (?:(?:our|its|the|company[’']s|total|net|consolidated|annual|worldwide|aggregate|fiscal|year|\d{4}) )*(?:revenues?|net sales|sales)\b(?! (?:in|to|from|of|for) (?:the )?(?:[A-Z][a-z]+ )?segment)"
PERCENT = r"(\d{1,3}(?:\.\d+)?)\s*(?:%|percent)"
NO_CUSTOMER = re.compile(r"\b(?:no|not have (?:any|a)|none of (?:our|its|the))\b(?! other)(?: [\w’'-]+){0,3} customers?\b[^.;]{0,90}?(?:" + PERCENT + r"|\b(ten) percent)[^.;]{0,30}? " + OF_REVENUE, re.I)
GROUP = re.compile(r"\b(?:(?:top|largest) (?P<a>" + COUNT_WORD + r")|(?P<b>" + COUNT_WORD + r")(?: \(\d+\))? largest)\b[^.;%]{0,40}? customers\b", re.I)
SINGLE = re.compile(r"\b(?:(?P<n>one|two|three|four|five|a single|single|a|an|another) (?:[\w’'-]+ ){0,4}?customers?|(?P<top>(?:our|its|the company[’']s) (?:single )?largest (?:end |direct )?customer))\b", re.I)
CUSTOMER_COUNT = re.compile(r"\b(?:we|company) (?:had|have|has|served?|serves) (?:approximately |over |more than |about )?(\d[\d,]{1,8}) (?:\w+ ){0,1}customers\b|\b(?:over|approximately|more than) (\d[\d,]{1,8}) customers (?:purchased|used)", re.I)
COMBINED = re.compile(r"\b(?:combined|aggregate|together|collectively|in total)\b", re.I)
NOT_REVENUE = re.compile(r"receivable|purchases|suppliers?\b|vendors?\b", re.I)


def words(member: str) -> str:
    """'amat:SemiconductorSystemsSegmentMember' -> 'Semiconductor Systems'"""
    name = re.sub(r"(?:Member)+$", "", member.split(":")[-1])
    short = re.sub(r"(?<=\w)(?:ReportableSegment|OperatingSegment|Segments?|ProductsGroup|ProductGroup|ProductSales|Products|Revenues?|Sales)$", "", name)
    name = name if short.endswith("Of") else short
    name = re.sub(r"(?<=[a-z0-9])(?=[A-Z][A-Za-z])|(?<=[A-Z])(?=[A-Z][a-z])", " ", name)
    return re.sub(r"(?<=[a-z]{4})and(?= )", " and", name).strip()  # 'Commercialand Industrial'


def row_label(doc: str, position: int) -> str:
    """First cell of the table row around `position`: the name a reader sees. Empty when it only says 'net sales' or the like."""
    start = doc.rfind("<tr", max(0, position - 20000), position)
    if start < 0 or "</tr" in doc[start:position]:
        return ""
    cells = (re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]*>", "", c))).strip() for c in re.split(r"</t[dh]\s*>", doc[start:position], flags=re.I)[:-1])
    text = re.sub(r"\s*\([\w ]{1,3}\)\s*$|[:*]+$", "", next((c for c in cells if c), ""))
    text = re.sub(r"^(?:total|(?:net )?sales|revenues?)(?: of| from|\s*[-–:])?\s+|\s+(?:segment )?(?:total|(?:net )?sales|revenues?)$", "", text, flags=re.I)
    tokens = set(re.findall(r"[a-z]+", text.lower()))
    return "" if not tokens - NOT_A_NAME or len(text) > 70 or re.search(r"\d{3}|inter-?segment|eliminat", text, re.I) else text[:1].upper() + text[1:]


def label(name: str) -> str:
    """Card name of a member or of a visible row label."""
    if OTHER_NAME.fullmatch(name):
        return OTHER
    plain = re.sub(r"[^\w ]+", " ", name.lower().replace("&", " and ")).replace("  ", " ").strip()
    short = re.sub(r" (?:segments?|products?|(?:net )?(?:revenues?|sales))$", "", plain)
    return ZH.get(plain) or ZH.get(short) or name


def is_region(name: str) -> bool:
    return REGION.fullmatch(name) is not None


# ---------------------------------------------------------------- reading one filing

def _number(body: str, attrs: dict) -> float | None:
    text = re.sub(r"<[^>]+>", "", body).replace(",", "").strip()
    if text in ("—", "–", "-", "") or "zero" in attrs.get("format", ""):
        return 0.0
    value = cp.finite_float(text, allow_str=True)
    if value is None:
        return None
    scale = attrs.get("scale") or "0"
    return value * 10.0 ** int(scale) * (-1 if attrs.get("sign") == "-" else 1) if re.fullmatch(r"-?\d{1,2}", scale) else None


def _contexts(doc: str) -> dict:
    out = {}
    for m in re.finditer(r'<(?:\w+:)?context\b[^>]*\bid="([^"]+)"[^>]*>(.*?)</(?:\w+:)?context>', doc, re.S):
        dates = {k: v for k, v in re.findall(r"<(?:\w+:)?(startDate|endDate|instant)>\s*(\d{4}-\d\d-\d\d)", m[2])}
        dims = {a.split(":")[-1]: member for a, member in re.findall(r'<(?:\w+:)?explicitMember\b[^>]*\bdimension="([^"]+)"[^>]*>\s*([^<\s]+)', m[2])}
        out[m[1]] = (dates.get("startDate"), dates.get("endDate") or dates.get("instant"), dims, "typedMember" in m[2])
    return out


def _full_year(start: str | None, end: str | None) -> bool:
    ds, de = cp.parse_iso_day(start), cp.parse_iso_day(end)
    return ds is not None and de is not None and 350 <= (de - ds).days <= 380


def sentences(doc: str) -> list[str]:
    """Visible text cut into sentences; a table row stays one piece, a sentence broken by a page or line break is joined."""
    doc = re.sub(r"<ix:header\b.*?</ix:header>|<(?:script|style)\b.*?</(?:script|style)>", " ", doc, flags=re.S | re.I)
    doc = re.sub(r"</t[dh]\s*>", " | ", doc, flags=re.I)
    doc = re.sub(r"</tr\s*>", "\x03\n", doc, flags=re.I)
    doc = re.sub(r"</(?:p|div|li|h\d)\s*>|<br\b[^>]*>", "\n", doc, flags=re.I)
    doc = html.unescape(re.sub(r"<[^>]+>", "", doc))
    lines, buffer = [], ""
    for line in doc.split("\n"):
        line = re.sub(r"[\s\u200b]+", " ", line).strip(" |")
        if not line.strip("\x03 "):
            continue
        joins = buffer and not re.search(r"[.:;!?\x03][”\"')]*$", buffer) and re.match(r"[a-z\d%(,\x01]", line)
        if joins:
            buffer += " " + line
        else:
            lines.append(buffer)
            buffer = line
    lines.append(buffer)
    out = []
    for line in lines:
        out += re.split(r"(?<=[a-z\d)”\"%\]]\.)\s+(?=[A-Z“])", line.replace("\x03", "").strip())
    return [s for s in out if s]


def parse_filing(raw: bytes) -> dict:
    """Everything the card texts need from one inline-XBRL annual report, small enough to keep."""
    doc = raw.decode("utf-8", "replace")
    contexts = _contexts(doc)
    facts, marks = [], []

    def mark(m: re.Match) -> str:
        attrs = dict(re.findall(r'([\w:]+)="([^"]*)"', m[1]))
        concept, context = attrs.get("name", "").split(":")[-1], contexts.get(attrs.get("contextRef", ""))
        if context is None:
            return m[0]
        value = _number(m[2], attrs)
        if concept.startswith("ConcentrationRiskPercentage"):
            marks.append((value, context))
            return f"\x01{len(marks) - 1}\x02{m[2]}"
        if value is not None and (concept in REVENUE or concept in CAPEX) and _full_year(*context[:2]) and not context[3]:
            facts.append((concept, context[1], context[2], value, attrs.get("unitRef"), m.start()))
        return m[2]

    source, doc = doc, re.sub(r"<ix:nonFraction\b([^>]*)>(.*?)</ix:nonFraction>", mark, doc, flags=re.S)
    units = [unit for concept, _, _, _, unit, _ in facts if concept in REVENUE]
    unit = max(units, key=units.count, default=None)  # a 20-F may add a convenience column in dollars
    places, facts = [f[5] for f in facts if f[4] == unit], [f[:4] for f in facts if f[4] == unit]
    ends = [end for concept, end, dims, _ in facts if concept in REVENUE and not dims]
    end = max(ends, default=None)
    focus = re.search(r'name="dei:DocumentFiscalYearFocus"[^>]*>(?:<[^>]*>)*\s*(\d{4})', doc)
    year = int(focus[1]) if focus else None
    if end and year not in (int(end[:4]), int(end[:4]) - 1):
        year = None  # some filers tag last year's focus by mistake
    years = {str(y) for y in (year, end and int(end[:4])) if y}
    names = {}  # filers sometimes tag a row with the wrong member (MACOM FY2026), so the visible row name wins
    for (concept, e, dims, _), place in zip(facts, places):
        members = [m for a, m in dims.items() if a in AXES]
        if concept in REVENUE and e == end and len(members) == 1 and set(dims) <= {*AXES, *CONSOLIDATION} and members[0] not in names and (text := row_label(source, place)):
            names[members[0]] = text
    kept = []
    for s in dict.fromkeys(sentences(doc)):
        ids = [int(i) for i in re.findall("\x01(\\d+)\x02", s)]
        tagged = [[round(value * 100, 2), context[2].get("MajorCustomersAxis")] for value, context in (marks[i] for i in ids)
                  if value is not None and context[1] == end and _full_year(*context[:2]) and _single_customer_fact(context[2])]
        plain = re.sub(r"\x01\d+\x02", "", s)
        if tagged or (len(plain) <= 1200 and re.search("customer", plain, re.I) and re.search(PERCENT + "|ten percent|" + CUSTOMER_COUNT.pattern, plain, re.I)):
            kept.append({"s": plain[:1200], **({"t": tagged} if tagged else {})})
    return {
        "v": PARSER, "end": end, "fy": year, "years": sorted(years),
        "revenue": [[c, dims, v] for c, e, dims, v in facts if c in REVENUE and e == end][:400],
        "names": names,
        "capex": sorted({(c, e, v) for c, e, dims, v in facts if c in CAPEX and not dims}),
        "customers": kept[:80],
    }


def _single_customer_fact(dims: dict) -> bool:
    """One named or numbered customer's share of revenue: no geography, no 'top ten', no receivables."""
    if set(dims) != {"ConcentrationRiskByBenchmarkAxis", "ConcentrationRiskByTypeAxis", "MajorCustomersAxis"}:
        return False
    member = words(dims["MajorCustomersAxis"])
    return (dims["ConcentrationRiskByTypeAxis"].endswith("CustomerConcentrationRiskMember")
            and re.search("Revenue|Sales", dims["ConcentrationRiskByBenchmarkAxis"]) is not None
            and re.search(r"Customers\b|Distributors\b|Resellers\b|Entities\b|Agencies\b|\bTop\b|\b(?:Two|Three|Four|Five|Six|Seven|Eight|Nine|Ten)\b.*Customer", member) is None and not is_region(member))


# ---------------------------------------------------------------- texts for the card

def _runs(items: list, total: float) -> list:
    """Neighbouring rows that add up to the total: the finest such split, with subtotals left out."""
    values = [v for _, v in items]
    blocks = [(a, b, sum(values[a:b])) for a in range(len(items)) for b in range(a + 2, len(items) + 1)]
    subtotals = {i for i, v in enumerate(values) for a, b, block in blocks if not a <= i < b and abs(block - v) <= 0.001 * v}
    best, rank = [], (False, 0)  # a run that is exactly the total beats a longer one that is only close to it
    for rows in (items, [x for i, x in enumerate(items) if i not in subtotals]):
        for i in range(len(rows)):
            for j in range(i + 2, len(rows) + 1):
                run = rows[i:j]
                gap = abs(sum(v for _, v in run) - total)
                if gap <= SUM_TOLERANCE * total and (gap <= 0.001 * total, len(run)) > rank:
                    best, rank = run, (gap <= 0.001 * total, len(run))
    return best


def revenue_parts(filing: dict) -> tuple[list, str | None]:
    """([(name, share)], None) or ([], reason). Shares are of total revenue and add up to it within 2%."""
    totals = {c: v for c, dims, v in reversed(filing["revenue"]) if not dims}
    concept = next((c for c in REVENUE if totals.get(c, 0) > 0), None)
    if concept is None:
        return [], R_NO_TOTAL
    total, choices, regional = totals[concept], [], False
    name = lambda member: filing["names"].get(member) or words(member)
    for rank, axis in enumerate(AXES):
        for segments_only in (False, True):
            items = {}
            for c, dims, value in sorted(filing["revenue"], key=lambda f: f[0] != concept):
                level = next((dims[a] for a in CONSOLIDATION if a in dims), None)
                keys = set(dims) - set(CONSOLIDATION)
                if segments_only and level is not None and keys <= {axis} and (not keys) != level.endswith("OperatingSegmentsMember") or not segments_only and level is None and keys == {axis}:
                    items.setdefault(dims.get(axis, level), value)
            order = {dims.get(axis) or next((dims[a] for a in CONSOLIDATION if a in dims), None): i for i, (_, dims, _) in reversed(list(enumerate(filing["revenue"])))}
            run = _runs([(m, v) for m, v in sorted(items.items(), key=lambda x: order[x[0]]) if v > 0], total)
            if not run:
                continue
            if all(is_region(words(m)) or is_region(name(m)) or label(name(m)) == OTHER for m, _ in run):
                regional = True
                continue
            choices.append((all(words(m).lower() in GENERIC or label(name(m)) == OTHER for m, _ in run), rank, abs(sum(v for _, v in run) - total) > 0.001 * total, segments_only, run))
    if not choices:
        return [], R_REGION if regional else R_NO_SPLIT
    shares = {}
    for member, value in min(choices, key=lambda x: x[:4])[4]:
        shares[label(name(member))] = shares.get(label(name(member)), 0.0) + value / total
    return sorted(shares.items(), key=lambda x: (x[0] == OTHER, -x[1])), None


def split_text(parts: list, source: str) -> str | None:
    """At most four parts and 60 characters; what does not fit goes into 'other'. None when the names cannot be told apart."""
    named, other = [p for p in parts if p[0] != OTHER], sum(v for n, v in parts if n == OTHER)
    for keep in (4, 3, 2):
        rest = other + sum(v for _, v in named[keep:])
        shown = [p for p in (*named[:keep], (OTHER, rest)) if p[1] >= 0.005]
        for width in (99, 12):
            text = "、".join(f"{n if len(n) <= width else n[:width].rstrip() + '…'} {v * 100:.0f}%" for n, v in shown) + source
            if len(shown) <= 4 and len(text) <= MAX_TEXT and len(set(re.findall(r"(?:^|、)(.*?) \d", text))) == len(shown):
                return text
    return None


def _first_period(text: str, years: set) -> str | None:
    """The part of a sentence that speaks about the latest fiscal year only, or None when that is not certain."""
    found = [(m.start(), m.end(), m[0]) for m in re.finditer(r"\b20\d\d\b", text)]
    if not any(y in years for _, _, y in found):
        return None
    if all(y in years for _, _, y in found):
        return text
    shares = [m.start() for m in re.finditer(PERCENT, text)]
    listed = [y for _, _, y in found]
    if listed[0] not in years or not shares:
        return None
    if len(shares) == len(listed) and (shares[0] > found[-1][0] or shares[-1] < found[0][0]):
        end = shares[0] + re.match(PERCENT, text[shares[0]:]).end()
        rest = re.search(OF_REVENUE, text, re.I)
        return text[:end] + " " + (rest[0] if rest else "")  # "in 2025, 2024 and 2023 ... 28%, 46% and 18% of revenue"
    cut = next(i for i, y in enumerate(listed) if y not in years)
    leading = [p for p in shares if p < found[0][0]]
    if len(leading) == 1 or leading and [p for p in shares if found[cut - 1][1] < p < found[cut][0]]:
        return text[:found[cut - 1][1]]  # "one customer 22.9% in fiscal 2025, two customers 33.5% in fiscal 2024"
    return None


def customer_text(filing: dict) -> tuple[str | None, str | None]:
    """(text without its source, sentence of the filing that states the number)"""
    years = set(filing["years"])
    singles, none, group, count = {}, None, None, None
    for item in filing["customers"]:
        s = item["s"]
        if NOT_REVENUE.search(s) and not re.search(OF_REVENUE, s, re.I):
            continue  # a receivables sentence tagged as revenue by mistake
        for share, member in item.get("t", ()):
            if 0 < share <= 100 and share > singles.get(member, (0,))[0] and re.search(rf"(?<![\d.]){share:g}(?:\.0)?(?!\d)", s):
                singles[member] = (share, False, s)
    found = []
    for item in filing["customers"]:
        s = item["s"]
        if NOT_REVENUE.search(s) and not re.search(OF_REVENUE, s, re.I):
            continue
        mentions = re.findall(r"\b20\d\d\b", s)
        m = NO_CUSTOMER.search(s)
        if m and (not mentions or years & set(mentions)) and not NOT_REVENUE.search(m[0]):
            limit = float(m[1] or 10)
            if none is None and (not mentions or _none_covers(s, m, years)):
                none = (limit, s)
            continue
        if CUSTOMER_COUNT.search(s) and count is None and (not mentions or set(mentions) <= years):
            c = CUSTOMER_COUNT.search(s)
            count = (c[1] or c[2], s)
        for piece in s.split(";"):
            own_years = re.search(r"\b20\d\d\b", piece)
            part = _first_period(piece, years) if own_years or not mentions else piece if set(mentions) <= years else None
            if part is None or NOT_REVENUE.search(part) or not re.search(OF_REVENUE, part, re.I):
                continue
            if g := GROUP.search(part):
                after = re.search(VERB + r"[^.;%]{0,60}?" + PERCENT, part[g.end():], re.I)
                size = (g["a"] or g["b"]).lower()
                size = NUMBER_WORDS.get(size) or cp.finite_float(size, allow_str=True)
                if after and size and size >= 2 and (group is None or size > group[0]):
                    group = (int(size), float(after[1]), s)
            elif rows := _single_shares(part):
                found.append([(share, above, s) for share, above in rows])
    best = max(found, key=lambda rows: (rows[0][0], len(rows)), default=[])
    tagged = sorted(singles.values(), key=lambda r: -r[0])
    rows = best if not tagged or best and best[0][0] > tagged[0][0] else tagged
    rows = sorted(rows, key=lambda r: -r[0])[:3]
    if rows:
        above = "超過" if rows[0][1] else ""
        if len(rows) == 1:
            return f"最大客戶占營收{above} {rows[0][0]:g}%", rows[0][2]
        if len({r[0] for r in rows}) == 1 and rows[0][1]:
            return f"{len(rows)} 家客戶各占營收超過 {rows[0][0]:g}%", rows[0][2]
        return f"最大的{ZH_COUNT[len(rows)]}家客戶占營收 {'、'.join(f'{r[0]:g}%' for r in rows)}", " / ".join(dict.fromkeys(r[2] for r in rows))
    also = f"；客戶約 {count[0]} 家" if count else ""
    size = group and (ZH_COUNT.get(group[0]) or f" {group[0]} ")
    if none and group:
        return f"沒有單一客戶達營收 {none[0]:g}%；前{size}大客戶合計 {group[1]:g}%", f"{none[1]} / {group[2]}"
    if none:
        return f"沒有單一客戶達營收 {none[0]:g}%{also}", " / ".join([none[1], *([count[1]] if count else [])])
    if group:
        return f"前{size}大客戶合計占營收 {group[1]:g}%{also}", " / ".join([group[2], *([count[1]] if count else [])])
    if count:
        return f"客戶約 {count[0]} 家", count[1]
    return None, None


def _single_shares(part: str) -> list:
    """[(percent, is a lower bound)] for 'one customer accounted for 17% of revenue' and its plural forms, else []."""
    shares = [float(x) for x in re.findall(PERCENT, part) if 0 < float(x) <= 100]
    named = list(SINGLE.finditer(part))
    if not named or not shares or COMBINED.search(part):
        return []
    n = sum(1 if m["top"] else NUMBER_WORDS.get(m["n"].lower(), 1) for m in named)  # "one ... 22% and another ... 14%"
    verb = re.search(VERB, part[named[0].end():], re.I)
    each = n > 1 and len(shares) == 1 and re.search(r"\beach\b", part)
    if len(shares) != n and not each or not verb or verb.start() > 60:
        return []
    above = re.search(r"(?:more than|over|greater than|at least|exceed\w*)\s+(?:approximately )?" + PERCENT + "|" + PERCENT + r" or (?:more|greater)", part, re.I) is not None
    return [(x, above) for x in (shares * n if each else shares)]


def _none_covers(s: str, m: re.Match, years: set) -> bool:
    """'no customer above 10% in 2024' must not be read as this year's fact."""
    near = re.findall(r"\b20\d\d\b", s)
    if set(near) <= years:
        return True
    before = re.findall(r"\b20\d\d\b", s[:m.start()])
    after = re.findall(r"\b20\d\d\b", s[m.start():])
    return bool(years & set(after or before)) and re.search(r"\b(?:one|two|three|four) (?:[\w-]+ ){0,4}customers?\b", s, re.I) is None


# ---------------------------------------------------------------- CapEx

def _change(now: float, before: float, revenue: float | None, period: str) -> dict:
    now, before = abs(now), abs(before)
    if before <= 0:
        return {"cx": None, "cxP": None, "cxR": R_NO_CAPEX}
    if revenue and max(now, before) < 0.005 * revenue:
        return {"cx": None, "cxP": None, "cxR": R_SMALL_CAPEX}
    return {"cx": round((now / before - 1) * 100, 1), "cxP": period, "cxR": None}


def _is_recent(end: str, today: date, days: int) -> bool:
    return 0 <= (today - date.fromisoformat(end)).days <= days


def _annual_change(rows: dict, revenue: dict, today: date) -> dict | None:
    """rows: {period end: value}; the newest year against the year before it."""
    end = max((e for e in rows if _is_recent(e, today, STALE_DAYS)), default=None)
    before = end and next((e for e in rows if 350 <= (date.fromisoformat(end) - date.fromisoformat(e)).days <= 380), None)
    return _change(rows[end], rows[before], revenue.get(end), f"年度至 {end[:7]}") if before else None


def sec_capex(facts: dict | None, filing: dict | None, today: date) -> dict:
    """Trailing four quarters from the company-facts record the pool already keeps, else the last fiscal year."""
    import bottleneck_top20_v3 as top
    import dynamic_pool as pool
    if facts:
        quarters = top._quarter_series(pool._capex_pit(facts), cp.CAPEX_TAGS)[1]
        end = max(quarters, default=None)
        before = top._near(quarters, end, 364) if end and _is_recent(end, today, 200) else None
        now, prior = cp.ttm_daily(quarters, end, before["end"]) if before else (None, None)
        if now is not None and prior is not None:
            revenue = cp.ttm_sum(top._quarter_series(facts, cp.REVENUE_TAGS)[1], end, 125)
            return _change(now, prior, revenue, f"近四季至 {end[:7]}")
        ann_rev = {}
        for rtax, rtag in cp.REVENUE_TAGS:
            for r in sorted(pool._j(facts, rtax, rtag), key=lambda r: str(r.get("filed"))):
                if _full_year(r.get("start"), r.get("end")) and cp.pos_float(r.get("val")):
                    ann_rev.setdefault(r["end"], float(r["val"]))
        for tax, tag in (*cp.CAPEX_TAGS, ("us-gaap", "PaymentsToAcquireProductiveAssets")):
            annual = {r["end"]: r["val"] for r in sorted(pool._j(facts, tax, tag), key=lambda r: str(r.get("filed"))) if _full_year(r.get("start"), r.get("end"))}
            if found := _annual_change(annual, ann_rev, today):
                return found
    if filing:
        revenue = {filing["end"]: max((v for _, dims, v in filing["revenue"] if not dims), default=None)}
        for tag in CAPEX:
            if found := _annual_change({e: v for c, e, v in filing["capex"] if c == tag}, revenue, today):
                return found
    return {"cx": None, "cxP": None, "cxR": R_NO_CAPEX}


def statement_capex(series: dict | None, today: date) -> dict:
    """Same for a non-US name from the collected statement series (outflows are negative there)."""
    import global_universe as gu
    asof = today.isoformat()
    rows = lambda key: dict(gu._pit_rows(series or {}, key, asof))
    capex, revenue = rows("quarterlyCapitalExpenditure"), rows("quarterlyTotalRevenue")
    ends = sorted(capex)
    if len(ends) >= 8 and _is_recent(ends[-1], today, 200) and all(75 <= (date.fromisoformat(b) - date.fromisoformat(a)).days <= 115 for a, b in zip(ends[-8:], ends[-7:])):
        sales = sum(revenue[e] for e in ends[-4:]) if all(e in revenue for e in ends[-4:]) else None
        return _change(sum(capex[e] for e in ends[-4:]), sum(capex[e] for e in ends[-8:-4]), sales, f"近四季至 {ends[-1][:7]}")
    return _annual_change(rows("annualCapitalExpenditure"), rows("annualTotalRevenue"), today) or {"cx": None, "cxP": None, "cxR": R_NO_CAPEX}


# ---------------------------------------------------------------- collection

def card_symbols(root: Path) -> list[str]:
    """The sealed report's names plus the global Top20."""
    report, pool = cp.safe_read_json(root / REPORT) or {}, cp.safe_read_json(root / cp.POOL_REL) or {}
    names = [r.get("ticker") for k in ("ranks", "universe") for r in report.get(k) or ()] + [r.get("symbol") for r in pool.get("global_top20") or ()]
    return list(dict.fromkeys(str(n).upper() for n in names if n))


def latest_annual(submissions: dict) -> dict | None:
    recent = (submissions.get("filings") or {}).get("recent") or {}
    rows = zip(*(recent.get(k) or [] for k in ("form", "accessionNumber", "primaryDocument", "filingDate", "reportDate")))
    best = max((r for r in rows if r[0] in ANNUAL_FORMS and r[2]), key=lambda r: r[3], default=None)
    return dict(zip(("form", "accn", "doc", "filed", "period"), best)) if best else None


def read_filing(cik: int, filing: dict, fetch) -> dict:
    base = f"https://www.sec.gov/Archives/edgar/data/{cik}/{filing['accn'].replace('-', '')}/"
    main = fetch(base + filing["doc"])
    parsed = parse_filing(main)
    if parsed["end"] is None:  # a 40-F keeps its statements in an exhibit
        items = json.loads(fetch(base + "index.json"))["directory"]["item"]
        names = sorted(((int(i.get("size") or 0), i["name"]) for i in items if str(i.get("name", "")).lower().endswith((".htm", ".html")) and i["name"] != filing["doc"]), reverse=True)
        for _, name in names[:3]:
            exhibit = parse_filing(main + fetch(base + _file_name(name)))  # the parts of one filing share their contexts
            if exhibit["end"]:
                return exhibit
        cp.req(re.search(rb"<(?:\w+:)?context\b", main), "SEC_FILING_WITHOUT_XBRL")  # a notice page would be kept for good
    return parsed


def _file_name(name: str) -> str:
    cp.req(re.fullmatch(r"[A-Za-z0-9._-]+", name) is not None, "SEC_FILE_NAME_INVALID")
    return name


def stored(root: Path, accession: str) -> dict | None:
    """The kept extract of one filing; one made by an older parser is read again."""
    filing = cp.safe_read_json(root / STORE / f"{accession}.json")
    return filing if isinstance(filing, dict) and filing.get("v") == PARSER else None


def refresh_filings(root: Path, symbols: dict, now: datetime, fetch, budget: int, stop=lambda: False) -> dict:
    """symbols: {card symbol: CIK}. Returns the state {symbol: {cik, checked, form, accn, ...}}; at most `budget` requests a day."""
    store = root / STORE
    state = cp.safe_read_json(store / "state.json") or {}
    day, today = now.date().isoformat(), now.date()
    if state.get("day") != day:
        state = {**state, "day": day, "requests": 0}
    rows = state.setdefault("rows", {})

    def spend(url: str) -> bytes:
        if state["requests"] >= budget or stop():
            raise TimeoutError("SEC_BUDGET")
        state["requests"] += 1
        body = fetch(url)
        cp.req(body.strip(), "SEC_EMPTY_ANSWER")
        return body

    due = lambda row: not row.get("checked") or (today - date.fromisoformat(row["checked"])).days >= (RETRY_DAYS if row.get("error") else RECHECK_DAYS) or bool(row.get("accn")) and not row.get("error") and stored(root, row["accn"]) is None
    for symbol, cik in sorted(symbols.items(), key=lambda x: (rows.get(x[0]) or {}).get("checked") or ""):
        row = rows.get(symbol) or {}
        if row.get("cik") != cik:
            row = {"cik": cik}
        if not due(row):
            continue
        try:
            answer = json.loads(spend(f"https://data.sec.gov/submissions/CIK{cik:010d}.json"))
            cp.req(int(answer.get("cik", -1)) == cik and "recent" in answer.get("filings", {}), "SEC_SUBMISSIONS_CIK_MISMATCH")
            filing = latest_annual(answer)
            if filing and stored(root, filing["accn"]) is None:
                cp.atomic_write_json(store / f"{filing['accn']}.json", read_filing(cik, filing, spend))
            rows[symbol] = {"cik": cik, "checked": day, **(filing or {})}
        except TimeoutError as error:
            if str(error) == "SEC_BUDGET":
                break
            rows[symbol] = {**row, "checked": day, "error": "TimeoutError"}
        except policy.SecLockBusy:
            break  # a publication is reading the SEC now
        except (OSError, ValueError, KeyError, TypeError, AttributeError) as error:
            rows[symbol] = {**row, "checked": day, "error": type(error).__name__}
            if isinstance(error, urllib.error.HTTPError) and error.code in (403, 429):
                break
        finally:
            store.mkdir(parents=True, exist_ok=True)
            cp.atomic_write_json(store / "state.json", state)
    return rows


def refused(root: Path) -> bool:
    """Every company tried today failed: the SEC blocks us or is down."""
    state = cp.safe_read_json(root / STORE / "state.json") or {}
    today = [r for r in (state.get("rows") or {}).values() if r.get("checked") == state.get("day")]
    return bool(today) and all(r.get("error") for r in today)


def filing_fields(root: Path, row: dict | None, today: date) -> tuple[dict, dict | None, dict]:
    """(card fields, parsed filing, evidence)"""
    empty = lambda reason: ({"pr": None, "prR": reason, "cu": None, "cuR": reason, "src": None}, None, {})
    if not row:
        return empty(R_PENDING)
    if not row.get("accn"):
        return empty(R_FETCH if row.get("error") else R_NO_FILING)
    filing = stored(root, row["accn"])
    if not filing:
        return empty(R_FETCH if row.get("error") else R_PENDING)
    if not filing["end"]:
        return empty(R_NO_TOTAL)
    if not _is_recent(filing["end"], today, STALE_DAYS):
        return empty(R_OLD)
    source = f"（{row['form']} {'FY' + str(filing['fy']) if filing['fy'] else '年度至 ' + filing['end'][:7]}）"
    parts, reason = revenue_parts(filing)
    split = split_text(parts, source) if parts else None
    customer, sentence = customer_text(filing)
    fields = {
        "pr": split, "prR": None if split else reason or R_LONG,
        "cu": customer + source if customer and len(customer + source) <= MAX_TEXT else customer, "cuR": None if customer else R_NO_CUSTOMER,
        "src": row["accn"],
    }
    return fields, filing, {"cu": sentence, "pr": [[n, round(v * 100, 2)] for n, v in parts], "url": f"https://www.sec.gov/Archives/edgar/data/{row['cik']}/{row['accn'].replace('-', '')}/{row['doc']}"}


def load_statements(root: Path, symbols: list[str]) -> dict:
    """Collected statement series of a few names; one market shard at a time, because all of them fill gigabytes."""
    import global_universe as gu
    index = root / gu.NONSEC_STORE_REL / "latest.json"
    payload = (cp.safe_read_json(index) or {}).get("payload") or {}
    markets, out = {}, {}
    for symbol in symbols:
        markets.setdefault((cp.market_record(symbol) or {}).get("code"), []).append(symbol)
    for market, wanted in markets.items():
        rows = gu.merge_nonsec_shards(index, payload, {market}).get("symbols") or {}
        out.update({s: rows[s] for s in wanted if s in rows})
    return out


def collect(root: Path, now: datetime, *, fetch=None, cache_dir: Path | None = None, max_requests: int = DAILY_SEC_REQUESTS, stop=lambda: False, symbols: list[str] | None = None) -> dict:
    import global_universe as gu
    import v345_collect as offslot
    root = Path(root).resolve()
    cache = Path(cache_dir) if cache_dir else offslot.companyfacts_cache_dir(root)
    names = symbols or card_symbols(root)
    directory = cp.safe_read_json(cache / "company_tickers.json") or {}
    ciks = {str(r.get("ticker")).upper(): int(r["cik_str"]) for r in directory.values() if isinstance(r, dict) and r.get("cik_str")}
    listings = (cp.safe_read_json(root / "config/option-adr-map-v1.json") or {}).get("listings") or {}
    filers = {s: ciks[t] for s in names if (t := s if "." not in s else str((listings.get(s) or {}).get("adr") or "")) in ciks}
    if fetch is None:
        fetch = offslot._j(root, offslot.SecRateLimiter(), offslot._r(), offslot.SEC_LOCK_WAIT_SECONDS)
    state = refresh_filings(root, filers, now, fetch, max_requests, stop)
    gated = offslot.rights_gate(root, "nonsec_fundamentals", now)
    statements = {} if gated else load_statements(root, [s for s in names if "." in s])
    absent = R_NO_FILING if ciks else R_PENDING  # without the SEC ticker list nothing is known yet
    rows, evidence = {}, {}
    for symbol in names:
        fields, filing, proof = filing_fields(root, state.get(symbol), now.date()) if symbol in filers else ({"pr": None, "prR": absent, "cu": None, "cuR": absent, "src": None}, None, {})
        if "." not in symbol:
            capex = sec_capex(gu.read(cache.parent / "sec_pit", filers[symbol]) if symbol in filers else None, filing, now.date())
        else:
            capex = {"cx": None, "cxP": None, "cxR": R_RIGHTS} if gated else statement_capex(statements.get(symbol), now.date())
        rows[symbol] = {**fields, **capex}
        if proof:
            evidence[symbol] = proof
    old = cp.safe_read_json(root / OUTPUT) or {}
    blocked = refused(root)
    gen_at = old["generated_at"] if blocked and isinstance(old.get("generated_at"), str) else now.astimezone(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    result = {"schema": SCHEMA, "generated_at": gen_at, "complete": bool(ciks) and not blocked and all((state.get(s) or {}).get("checked") for s in filers), "rows": rows, "evidence": evidence}
    cp.atomic_write_json(root / OUTPUT, result)
    return result


def is_fresh(old: dict, names: list[str], now: datetime, hours: float) -> bool:
    made = cp.try_do(lambda: datetime.fromisoformat(old["generated_at"].replace("Z", "+00:00")), None, (KeyError, ValueError, AttributeError))
    return made is not None and old.get("schema") == SCHEMA and bool(old.get("complete")) and 0 <= (now - made).total_seconds() < hours * 3600 and set(names) <= set(old.get("rows") or {})


def main(argv=None) -> int:
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--runtime-root", type=Path, default=ROOT)
    p.add_argument("--max-requests", type=int, default=DAILY_SEC_REQUESTS, help="SEC requests per UTC day")
    p.add_argument("--max-seconds", type=float, default=600.0)
    p.add_argument("--max-age-hours", type=float, default=0.0, help="do nothing when the output is complete, younger than this and has every card name")
    a = p.parse_args(argv)
    old = cp.safe_read_json(a.runtime_root / OUTPUT) or {}
    if is_fresh(old, card_symbols(a.runtime_root), datetime.now(timezone.utc), a.max_age_hours):
        print("SKIPPED_FRESH")
        return 0
    end = time.monotonic() + a.max_seconds
    result = collect(a.runtime_root, datetime.now(timezone.utc), max_requests=a.max_requests, stop=lambda: time.monotonic() >= end)
    rows = result["rows"].values()
    print(json.dumps({"names": len(rows), **{k: sum(r[k] is not None for r in rows) for k in ("pr", "cu", "cx")}}))
    return 3 if refused(a.runtime_root) else 0  # the collector writes FAILED:3 to run.log


if __name__ == "__main__":
    raise SystemExit(main())
