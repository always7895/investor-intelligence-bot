#!/usr/bin/env python3
"""Company profile for cards: revenue by product, customer concentration, and CapEx change."""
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

_CATALOG_FILE = ROOT / "config/bottleneck-search-catalog-v1.json"
_CATALOG_DOC = cp.safe_read_json(_CATALOG_FILE) or {}
_PR = _CATALOG_DOC.get("profile_reasons") or {}
R_NO_FILING, R_PENDING, R_FETCH, R_OLD, R_NO_TOTAL, R_NO_SPLIT, R_LONG, R_REGION, R_NO_CUSTOMER, R_NO_CAPEX, R_SMALL_CAPEX, R_RIGHTS = (
    _PR["R_NO_FILING"], _PR["R_PENDING"], _PR["R_FETCH"], _PR["R_OLD"], _PR["R_NO_TOTAL"], _PR["R_NO_SPLIT"],
    _PR["R_LONG"], _PR["R_REGION"], _PR["R_NO_CUSTOMER"], _PR["R_NO_CAPEX"], _PR["R_SMALL_CAPEX"], _PR["R_RIGHTS"],
)

_PRX = _CATALOG_DOC.get("profile_regex") or {}
REVENUE = tuple(dict.fromkeys(tag for _, tag in cp.REVENUE_TAGS))
CAPEX = (*(tag for _, tag in cp.CAPEX_TAGS), *(_PRX.get("capex_extra") or ()))
AXES = tuple(_PRX.get("axes") or ())
CONSOLIDATION = tuple(_PRX.get("consolidation") or ())
OTHER = "其他"
ZH = dict(_CATALOG_DOC.get("profile_zh") or {})
_PROFILE_RULES = _CATALOG_DOC.get("profile_rules") or {}
GLOBAL_PROFILE_TTL_DAYS, GLOBAL_PROFILE_BUDGET = 30, 40
_END_CUSTOMER_RULES = tuple(tuple(r) for r in _PROFILE_RULES.get("end_customer") or ())
_BIZ_KEYWORDS = tuple(tuple(r) for r in _PROFILE_RULES.get("biz_keywords") or ())
REGION = re.compile(_PRX["region"], re.I)
OTHER_NAME = re.compile(_PRX["other_name"], re.I)
NOT_A_NAME = set(_PRX["not_a_name"].split())
GENERIC = set(_PRX["generic"])

NUMBER_WORDS = {w: i for i, w in enumerate("zero one two three four five six seven eight nine ten".split())} | {"fifteen": 15, "twenty": 20, "a single": 1, "single": 1}
ZH_COUNT = {int(k): v for k, v in _PRX["zh_count"].items()}
COUNT_WORD, VERB, OF_REVENUE, PERCENT = _PRX["count_word"], _PRX["verb"], _PRX["of_rev"], _PRX["percent"]
NO_CUSTOMER = re.compile(r"\b(?:no|not have (?:any|a)|none of (?:our|its|the))\b(?! other)(?: [\w’'-]+){0,3} customers?\b[^.;]{0,90}?(?:" + PERCENT + r"|\b(ten) percent)[^.;]{0,30}? " + OF_REVENUE, re.I)
GROUP = re.compile(r"\b(?:(?:top|largest) (?P<a>" + COUNT_WORD + r")|(?P<b>" + COUNT_WORD + r")(?: \(\d+\))? largest)\b[^.;%]{0,40}? customers\b", re.I)
SINGLE = re.compile(r"\b(?:(?P<n>one|two|three|four|five|a single|single|a|an|another) (?:[\w’'-]+ ){0,4}?customers?|(?P<top>(?:our|its|the company[’']s) (?:single )?largest (?:end |direct )?customer))\b", re.I)
CUSTOMER_COUNT = re.compile(r"\b(?:we|company) (?:had|have|has|served?|serves) (?:approximately |over |more than |about )?(\d[\d,]{1,8}) (?:\w+ ){0,1}customers\b|\b(?:over|approximately|more than) (\d[\d,]{1,8}) customers (?:purchased|used)", re.I)
COMBINED = re.compile(_PRX["combined"], re.I)
NOT_REVENUE = re.compile(_PRX["not_rev"], re.I)


def words(member: str) -> str:
    """'amat:SemiconductorSystemsSegmentMember' -> 'Semiconductor Systems'"""
    name = re.sub(r"(?:Member)+$", "", member.split(":")[-1])
    short = re.sub(r"(?<=\w)(?:ReportableSegment|OperatingSegment|Segments?|ProductsGroup|ProductGroup|ProductSales|Products|Revenues?|Sales)$", "", name)
    name = name if short.endswith("Of") else short
    name = re.sub(r"(?<=[a-z0-9])(?=[A-Z][A-Za-z])|(?<=[A-Z])(?=[A-Z][a-z])", " ", name)
    return re.sub(r"(?<=[a-z]{4})and(?= )", " and", name).strip()  # 'Commercialand Industrial'


def row_label(doc: str, position: int) -> str:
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
    if set(dims) != {"ConcentrationRiskByBenchmarkAxis", "ConcentrationRiskByTypeAxis", "MajorCustomersAxis"}:
        return False
    member = words(dims["MajorCustomersAxis"])
    return (dims["ConcentrationRiskByTypeAxis"].endswith("CustomerConcentrationRiskMember")
            and re.search("Revenue|Sales", dims["ConcentrationRiskByBenchmarkAxis"]) is not None
            and re.search(r"Customers\b|Distributors\b|Resellers\b|Entities\b|Agencies\b|\bTop\b|\b(?:Two|Three|Four|Five|Six|Seven|Eight|Nine|Ten)\b.*Customer", member) is None and not is_region(member))


# ---------------------------------------------------------------- texts for the card

def _runs(items: list, total: float) -> list:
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
    ann_capex, ann_rev = rows("annualCapitalExpenditure"), rows("annualTotalRevenue")
    if len(ends) >= 5 and _is_recent(ends[-1], today, 200):
        latest = ends[-1]
        prev = next((e for e in reversed(ends[:-1]) if abs((date.fromisoformat(latest) - date.fromisoformat(e)).days - 365) <= 25), None)
        ann_end = max((e for e in ann_capex if _is_recent(e, today, STALE_DAYS)), default=None)
        if prev and (ann_end is None or (date.fromisoformat(latest) - date.fromisoformat(ann_end)).days > 180):
            return _change(capex[latest], capex[prev], revenue.get(latest), f"單季至 {latest[:7]}")
    return _annual_change(ann_capex, ann_rev, today) or {"cx": None, "cxP": None, "cxR": R_NO_CAPEX}


# ---------------------------------------------------------------- collection

def card_symbols(root: Path) -> list[str]:
    report, pool = cp.safe_read_json(root / REPORT) or {}, cp.safe_read_json(root / cp.POOL_REL) or {}
    names = [r.get("ticker") for k in ("ranks", "universe") for r in report.get(k) or ()]
    names += [r.get("symbol") for k in ("global_top20", "members", "discovery_radar") for r in pool.get(k) or ()]
    names += [r.get("symbol") for r in (pool.get("bottleneck_watchlist") or ())[:20]]
    return list(dict.fromkeys(u for n in names if n and (u := str(n).strip().upper())))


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


def load_statements(root: Path, symbols: list[str], asof: str | None = None) -> dict:
    import global_universe as gu
    index = root / gu.NONSEC_STORE_REL / "latest.json"
    payload = (cp.safe_read_json(index) or {}).get("payload") or {}
    markets, out = {}, {}
    for symbol in symbols:
        markets.setdefault((cp.market_record(symbol) or {}).get("code"), []).append(symbol)
    for market, wanted in markets.items():
        rows = gu.merge_nonsec_shards(index, payload, {market}).get("symbols") or {}
        out.update({s: rows[s] for s in wanted if s in rows})
    fmap = {str(k).upper(): str(v)[:10] for k, v in (payload.get("fetched_at") or {}).items()}
    day = asof or date.today().isoformat()
    conn = gu.open_runtime_store(root)
    if conn is not None:
        try:
            pit = gu.pit_series(conn, day, symbols)
            for s in symbols:
                if s in pit:
                    out[s] = gu._pit_merge(pit.get(s), out.get(s), day, fmap.get(s))
        except Exception:
            pass
        finally:
            gu.close_safely(conn)
    return out


def _fit60(text: str) -> str:
    text = re.sub(r"\s+", " ", str(text or "")).strip()
    return text if len(text) <= MAX_TEXT else text[:MAX_TEXT - 1].rstrip() + "…"


def _load_tw_business(root: Path) -> dict[str, tuple[str, str]]:
    """Cached TWSE/TPEx official company profile (主要經營業務) from global_free_sources."""
    cache_dir = root / "data/cache/free_sources"
    if not cache_dir.is_dir():
        return {}
    try:
        import hashlib, global_free_sources as gfs
        out = {}
        for src, src_zh in (("twse", "證交所資料"), ("tpex", "櫃買資料")):
            url = gfs.SRC[src]["urls"]["profile"]
            fp = cache_dir / (hashlib.sha256(url.encode()).hexdigest()[:32] + ".bin")
            if not fp.is_file():
                continue
            suffix = gfs.SRC[src]["suffix"]
            for row in gfs._rows(fp.read_bytes()):
                code = next((str(row[k]).strip() for k in gfs.CFG["taiwan_code_keys"] if row.get(k)), "")
                biz = str(row.get("主要經營業務") or row.get("MainBusiness") or "").strip()
                if code and biz:
                    out[code + suffix] = (biz, src_zh)
        return out
    except Exception:
        return {}


def _yahoo_asset_profile(symbol: str) -> dict | None:
    import yfinance as yf
    info = yf.Ticker(symbol).info or {}
    summary = str(info.get("longBusinessSummary") or "").strip()
    industry = str(info.get("industry") or "").strip()
    sector = str(info.get("sector") or "").strip()
    if not (summary or industry):
        return None
    return {"ind": industry[:80], "sec": sector[:40], "sum": summary[:420]}


def refresh_global_profiles(root: Path, symbols: list[str], now: datetime, fetch_info=_yahoo_asset_profile, budget: int = GLOBAL_PROFILE_BUDGET) -> dict:
    """Cache Yahoo assetProfile for non-US symbols without SEC filings (30-day TTL, bounded budget)."""
    path = root / STORE / "global_profiles.json"
    doc = cp.safe_read_json(path) if path.is_file() else {}
    rows = dict((doc or {}).get("rows") or {})
    today, day, used = now.date(), now.date().isoformat(), 0
    for sym in symbols:
        if used >= budget:
            break
        old = rows.get(sym) or {}
        chk = cp.parse_iso_day(old.get("d"))
        if chk and (today - chk).days < (RETRY_DAYS if old.get("err") else GLOBAL_PROFILE_TTL_DAYS):
            continue
        used += 1
        try:
            got = fetch_info(sym)
            rows[sym] = {"d": day, **(got or {"err": "empty"})}
        except Exception as exc:
            rows[sym] = {**old, "d": day, "err": type(exc).__name__}
    if used:
        path.parent.mkdir(parents=True, exist_ok=True)
        cp.atomic_write_json(path, {"schema": "global-profiles-v1", "updated_at": day, "rows": rows})
    return rows


def _load_macro_industries(root: Path) -> dict[str, str]:
    doc = cp.safe_read_json(root / "config/industry-rotation-v1.json") or cp.safe_read_json(ROOT / "config/industry-rotation-v1.json") or {}
    out = {}
    for ind in doc.get("industries") or ():
        nm = str(ind.get("name_zh") or "").strip() if isinstance(ind, dict) else ""
        if not nm:
            continue
        for s in ind.get("global_peers") or ():
            out.setdefault(str(s).upper(), nm)
        for t in ind.get("tw_tickers") or ():
            for sf in (".TW", ".TWO"):
                out.setdefault(f"{str(t).upper()}{sf}", nm)
    return out


def _nonus_catalog_tiers(root: Path, today: date | None = None) -> tuple[dict[str, str], dict[str, list[str]], dict[str, list[str]]]:
    cat = _CATALOG_DOC
    zh_raw = (cp.safe_read_json(ROOT / "config/company-zh-names-v1.json") or {}).get("names") or ()
    zh_names = {**(_PROFILE_RULES.get("zh_aliases") or {}), **{str(r.get("symbol") or "").upper(): str(r.get("name_zh") or "").strip() for r in zh_raw if isinstance(r, dict) and r.get("symbol")}}
    listings = (cp.safe_read_json(root / "config/option-adr-map-v1.json") or cp.safe_read_json(ROOT / "config/option-adr-map-v1.json") or {}).get("listings") or {}
    twin = {}
    for loc, info in listings.items():
        if isinstance(info, dict) and info.get("adr"):
            l_u, a_u = str(loc).upper(), str(info["adr"]).upper()
            twin[l_u], twin[a_u] = a_u, l_u
    roles = {}
    for topic in cat.get("topics") or ():
        for entry in topic.get("leaders") or ():
            if isinstance(entry, list) and len(entry) >= 3 and entry[0] and entry[2]:
                sym = str(entry[0]).upper()
                roles.setdefault(sym, str(entry[2]).strip())
                if sym in twin:
                    roles.setdefault(twin[sym], str(entry[2]).strip())
    links = (cp.safe_read_json(ROOT / "config/supply-chain-lead-graph-v1.json") or {}).get("links") or ()
    day_s = (today or date.today()).isoformat()
    confirmed, partners = {}, {}
    for lk in links:
        if not isinstance(lk, dict):
            continue
        st = lk.get("status")
        if st not in ("CONFIRMED", "CHANGED") or not cp.link_life(lk, day_s):
            continue
        dn, up = str(lk.get("downstream") or "").upper(), str(lk.get("upstream") or "").upper()
        if not (dn and up):
            continue
        up_zh = zh_names.get(up) or up
        label_u = f"{up_zh}({up})" if up_zh != up and len(up_zh) <= 6 else up
        bucket = confirmed if st == "CONFIRMED" else partners
        for k in (dn, twin.get(dn)):
            if k and label_u not in bucket.setdefault(k, []):
                bucket[k].append(label_u)
    return roles, confirmed, partners


def _nonus_catalog_and_customers(root: Path, today: date | None = None) -> tuple[dict[str, str], dict[str, list[str]]]:
    roles, confirmed, _ = _nonus_catalog_tiers(root, today)
    return roles, confirmed


def nonus_profile_fields(symbol: str, g_row: dict | None, tw_biz: tuple[str, str] | None, role_zh: str | None, verified_custs: list[str] | None, partner_custs: list[str] | None = None, id_ind: str | None = None) -> dict | None:
    """Build honest, source-labeled product & customer strings for non-US companies without SEC 10-K."""
    pr, cu = None, None
    summary = str((g_row or {}).get("sum") or "")
    ind = str((g_row or {}).get("ind") or "")
    if tw_biz:
        pr = _fit60(f"{tw_biz[0]}（{tw_biz[1]}）")
    elif role_zh:
        pr = _fit60(f"{role_zh}（瓶頸產業目錄）")
    elif summary:
        matched = next((zh for pat, zh in _BIZ_KEYWORDS if re.search(pat, summary, re.I)), None)
        if matched:
            pr = _fit60(f"{matched}（Yahoo 簡介）")
        elif ind:
            pr = _fit60(f"{label(ind)}（Yahoo 產業分類）")
    elif ind:
        pr = _fit60(f"{label(ind)}（Yahoo 產業分類）")
    elif id_ind:
        pr = _fit60(f"{id_ind}（宏觀產業分類）")
    if verified_custs:
        cu = _fit60(f"供應鏈文件佐證客戶：{'、'.join(verified_custs[:3])}（未揭露占比）")
    elif partner_custs:
        cu = _fit60(f"公開文件技術合作／生態系夥伴：{'、'.join(partner_custs[:3])}（非具名占比客戶）")
    elif summary:
        hits = [zh for pat, zh in _END_CUSTOMER_RULES if re.search(pat, summary, re.I)]
        if hits:
            cu = _fit60(f"主要服務{hits[0]}（Yahoo 簡介，未揭露占比）")
    if not (pr or cu):
        return None
    return {
        "pr": pr, "prR": None if pr else R_NO_FILING,
        "cu": cu, "cuR": None if cu else "非美股未申報單一客戶占比",
        "src": None,
    }


def collect(root: Path, now: datetime, *, fetch=None, cache_dir: Path | None = None, max_requests: int = DAILY_SEC_REQUESTS, stop=lambda: False, symbols: list[str] | None = None, enable_global: bool = False, global_fetch=None) -> dict:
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
    nonus_no_sec = [s for s in names if "." in s and (s not in filers or not (state.get(s) or {}).get("accn"))]
    g_path = root / STORE / "global_profiles.json"
    use_global = enable_global or global_fetch is not None or g_path.is_file() or (root / "data/cache/free_sources").is_dir()
    g_rows = refresh_global_profiles(root, nonus_no_sec, now, fetch_info=global_fetch or _yahoo_asset_profile) if (enable_global or global_fetch is not None) else (
        dict((cp.safe_read_json(g_path) or {}).get("rows") or {}) if g_path.is_file() else {}
    )
    tw_biz = _load_tw_business(root) if use_global else {}
    id_inds = _load_macro_industries(root) if use_global else {}
    roles, confirmed_custs, partner_custs = _nonus_catalog_tiers(root, now.date()) if use_global else ({}, {}, {})
    gated = offslot.rights_gate(root, "nonsec_fundamentals", now)
    statements = {} if gated else load_statements(root, [s for s in names if "." in s], now.date().isoformat())
    absent = R_NO_FILING if ciks else R_PENDING  # without the SEC ticker list nothing is known yet
    rows, evidence = {}, {}
    for symbol in names:
        if symbol in filers:
            fields, filing, proof = filing_fields(root, state.get(symbol), now.date())
            if use_global and (("." in symbol and fields["pr"] is None) or fields["cu"] is None):
                fb = nonus_profile_fields(symbol, g_rows.get(symbol) if "." in symbol else None, tw_biz.get(symbol) if "." in symbol else None, roles.get(symbol) if "." in symbol else None, confirmed_custs.get(symbol), partner_custs.get(symbol), id_inds.get(symbol) if "." in symbol else None)
                if fb:
                    if "." in symbol and fields["pr"] is None and fb["pr"]:
                        fields = {**fields, "pr": fb["pr"], "prR": None}
                    if fields["cu"] is None and fb["cu"]:
                        fields = {**fields, "cu": fb["cu"], "cuR": None}
        else:
            fallback = nonus_profile_fields(symbol, g_rows.get(symbol), tw_biz.get(symbol), roles.get(symbol), confirmed_custs.get(symbol), partner_custs.get(symbol), id_inds.get(symbol)) if (use_global and "." in symbol) else None
            fields, filing, proof = (fallback or {"pr": None, "prR": absent, "cu": None, "cuR": absent, "src": None}), None, {}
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
    result = collect(a.runtime_root, datetime.now(timezone.utc), max_requests=a.max_requests, stop=lambda: time.monotonic() >= end, enable_global=True)
    rows = result["rows"].values()
    print(json.dumps({"names": len(rows), **{k: sum(r[k] is not None for r in rows) for k in ("pr", "cu", "cx")}}))
    return 3 if refused(a.runtime_root) else 0  # the collector writes FAILED:3 to run.log


if __name__ == "__main__":
    raise SystemExit(main())
