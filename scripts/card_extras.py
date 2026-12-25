#!/usr/bin/env python3
"""Per-symbol facts for the list rows and cards: the map `x` in the sealed Top20 body (v19.5.0).

Fields and limits are listed in FIELDS. Every field is optional: a source that is missing or too old leaves
its field out, a value that cannot be shown is null with a short reason in `<field>R`. `attach` never stops a
publication: on any error the caller gets its own bodies back.
"""
import json
import re
import sys
from datetime import date, timedelta
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import core_primitives as cp
import earnings_dates
import global_universe as gu
import nonus_events
import publish_sealed_snapshot as pub
import revenue_consensus_quarterly as li

# field -> meaning and age limit (the reader of the sealed body is the card code)
FIELDS = {
    'p12': '12M share-price estimate %, same run as the card; pB = A (P/S range) or B (fixed P/S)',
    'r12': '12M revenue estimate %; rB = ladder level 1-5, or S/L/P (own growth, layer, pool)',
    'o12': '12M order estimate %; oB = R (signed orders against a year ago) or V (implied by revenue)',
    'oA': '[amount, currency] behind o12',
    'pe': 'market cap / net income of four quarters; peP = their last month; at most PROFIT_MAX_DAYS old',
    'dy': 'dividend yield of twelve months, %; dyP = their last month; provider value, else dividends paid / market cap',
    'cx': 'CapEx year on year %; cxP = period; PROFILE_MAX_DAYS',
    'pr': 'revenue by product, 60 characters; PROFILE_MAX_DAYS',
    'cu': 'customer concentration, 60 characters; PROFILE_MAX_DAYS',
    'ed': 'next earnings date, never in the past; es = 1 estimated, 0 confirmed (earnings_dates.fields)',
    'yB': 'how the shown revenue growth was measured when it is not the latest quarter (dynamic_pool.growth_basis)',
    'ev': '[[day, tone, text, source, url]] newest first, at most 2, EVENT_MAX_DAYS old; evN = why a non-US company has none',
}
PROFIT_MAX_DAYS, DIVIDEND_MAX_DAYS = 280, 400  # half-year reporters publish up to about 9 months after a period
PROFILE_MAX_DAYS, EVENT_MAX_DAYS = 45, 45
ORDER_SHARE_MIN = .2  # signed orders below 20% of yearly revenue say nothing about demand (AMAT 0.4%, LRCX 4%)
PE_MAX, TEXT_MAX, URL_MAX, EVENTS_SHOWN = 1000, 60, 160, 2
BODY_MARGIN = 2000

PROFILE_FILE = 'company_profile_latest.json'

RPO_TAG = 'RevenueRemainingPerformanceObligation'
# parent-only profit first: a market cap buys the parent's share, not the minorities' share
PROFIT_TAGS = (('us-gaap', 'NetIncomeLoss'), ('ifrs-full', 'ProfitLossAttributableToOwnersOfParent'),
               ('us-gaap', 'ProfitLoss'), ('ifrs-full', 'ProfitLoss'))
DIVIDEND_TAGS = (('us-gaap', 'PaymentsOfDividendsCommonStock'), ('us-gaap', 'PaymentsOfDividends'),
                 ('us-gaap', 'PaymentsOfOrdinaryDividends'),
                 ('ifrs-full', 'DividendsPaidToEquityHoldersOfParentClassifiedAsFinancingActivities'),
                 ('ifrs-full', 'DividendsPaidClassifiedAsFinancingActivities'))
REASONS = {'ANCHOR_STALE': '最新財報已逾期', 'NO_REVENUE_BASE': '四季營收資料不足', 'NO_COHORT': '可比資料不足'}
GROWTH_LABELS = {'YTD': '年度累計', 'TTM': '近四季', 'SEMI_ANNUAL_2H_BASIS': '半年', 'SEMI_TTM_BRIDGE': '近十二月',
                 'TW_MONTHLY_HYBRID': '含月營收'}
NO_DIVIDEND, DIVIDEND_UNKNOWN = '近一年財報查無股利支出', '股利資料未取得'
UNREAD_FILING = '重大事項公告，內容見原文（8-K）'
HAN = re.compile('[一-鿿]')


def _num(value, digits=1):
    value = cp.finite_float(value)
    return None if value is None else round(value, digits) + 0.


def _reason(code):
    code = str(code or '')
    return REASONS.get(code) or (code[:40] if HAN.search(code) else '缺可驗證財報')


def _whole(amount):
    return int(amount) if float(amount).is_integer() else amount


def _usd(currency, fx):
    rate = ((fx or {}).get(currency) or {}).get('usd_per_unit')
    return 1. if currency == 'USD' else cp.pos_float(rate)


# ---- estimates -------------------------------------------------------------------------------------------

def rpo_yoy(facts):
    """Growth of signed, unfilled orders against the balance one year before, % (None without that balance)."""
    rows = li._instants(facts, RPO_TAG) if facts else []
    if not rows:
        return None
    last = date.fromisoformat(rows[-1]['end'])
    before = [r for r in rows if abs((last - date.fromisoformat(r['end'])).days - 365) <= 45]
    return (rows[-1]['val'] / before[-1]['val'] - 1) * 100 if before else None


def estimates(block, ttm, facts):
    """p12, r12 and o12 of one estimate ladder; a held or missing figure is null with its reason."""
    rev, orders, price, peer = (block.get(k) or {} for k in ('rev', 'ord', 'pg', 'pe'))
    out = {}
    if price and _num(price[1]) is not None:
        out.update(p12=_num(price[1]), pB=price[0])
    else:
        out.update(p12=None, p12R=_reason(rev.get('reason')))
    if rev.get('lv') and _num(rev.get('g12')) is not None:
        out.update(r12=_num(rev['g12']), rB=rev['lv'])
    elif peer and _num(peer.get('g')) is not None:
        out.update(r12=_num(peer['g']), rB=peer['sc'])
    else:
        out.update(r12=None, r12R=_reason(rev.get('reason')))
    level, amount = orders.get('lv'), cp.pos_float(orders.get('m12'))
    if level in (1, 3) and amount and ttm and amount / ttm >= ORDER_SHARE_MIN:
        growth = _num(rpo_yoy(facts))
        out.update(o12=growth, oB='R', oA=[_whole(amount), orders['ccy']])
        if growth is None:
            out['o12R'] = '去年同期無訂單數可比'
    elif level == 5 and amount and ttm:
        implied = _num(li.sig((amount / ttm - 1) * 100)) if out['r12'] is None else out['r12']
        out.update(o12=implied, oB='V', oA=[_whole(amount), orders['ccy']])
    elif out['r12'] is not None:
        out.update(o12=out['r12'], oB='V')
        if amount := cp.pos_float(rev.get('m12') or peer.get('m12')):
            out['oA'] = [_whole(amount), rev.get('ccy') or peer.get('ccy')]
    elif held := block.get('ph'):  # the held growth that the price estimate is made of; a contract liability (level 4) is a floor, no forecast
        out.update(o12=_num(held[1]), oB='V')
    else:
        out.update(o12=None, o12R=out['r12R'])
    return out


# ---- valuation -------------------------------------------------------------------------------------------

def _sec_flow(facts, tags, unit):
    """(sum of the last four quarters, period end) of the first concept with the newest period."""
    best = None
    for taxonomy, tag in tags:
        concept = ((facts.get('facts') or {}).get(taxonomy) or {}).get(tag)
        # li's TTM reader works on the concepts it knows, so present this one as net income
        rows = li._cands({'facts': {'us-gaap': {'NetIncomeLoss': concept}}}, 'ni', True, unit=unit) if concept else []
        ttm = li._ttm(rows[0]) if rows else None
        if ttm and (best is None or ttm[1] > best[1]):
            best = float(ttm[0]), ttm[1]
    return best


def _series_flow(series, name, asof):
    """Same for a non-US statement series: four quarters, else the provider's trailing sum, else the last year."""
    quarters = gu._pit_rows(series, 'quarterly' + name, asof)[-4:]
    found = []
    if len(quarters) == 4 and gu._quarter_gap_ok([d for d, _ in quarters]):
        found.append((sum(v for _, v in quarters), quarters[-1][0]))
    for prefix in ('trailing', 'annual'):
        if rows := gu._pit_rows(series, prefix + name, asof):
            found.append((rows[-1][1], rows[-1][0]))
    return max(found, key=lambda f: f[1]) if found else None  # max keeps the first of equal days


def valuation(facts, series, cap_usd, fx, today):
    """P/E and dividend yield in USD, so that a foreign listing cannot mix currencies.

    A foreign company with a US listing has yearly SEC facts and quarterly provider statements: the newer wins.
    """
    asof = today.isoformat()
    sources = []
    if facts:
        unit = li.unit_of(facts)
        fmap = facts.get('facts') or {}
        listed = any((fmap.get(t) or {}).get(c) for t, c in DIVIDEND_TAGS)
        sources.append((unit, _sec_flow(facts, PROFIT_TAGS, unit), _sec_flow(facts, DIVIDEND_TAGS, unit), listed))
    if series:
        series, unit, _ = gu._ccy_guard(series, asof)
        sources.append((unit, *(_series_flow(series, n, asof) for n in ('NetIncome', 'CashDividendsPaid')), True))
    sources = [s for s in sources if s[1]]
    if not sources:
        return {'pe': None, 'peR': '近四季淨利未取得', 'dy': None, 'dyR': DIVIDEND_UNKNOWN}
    unit, profit, dividends, listed = max(sources, key=lambda s: s[1][1])
    age = lambda flow: (today - date.fromisoformat(flow[1])).days
    rate = _usd(unit, fx)
    blocked = '市值未取得' if not cap_usd else '缺匯率' if not rate else '最新財報已逾期' if age(profit) > PROFIT_MAX_DAYS else None
    if blocked:
        return {'pe': None, 'peR': blocked, 'dy': None, 'dyR': blocked}
    out = {'pe': None, 'peP': profit[1][:7]}
    if profit[0] <= 0:
        out['peR'] = '近四季虧損'
    elif (pe := cap_usd / (profit[0] * rate)) > PE_MAX:
        out['peR'] = '近四季獲利接近零'
    else:
        out['pe'] = _num(pe)
    paid = _num(abs(dividends[0]) * rate / cap_usd * 100, 2) if dividends and age(dividends) <= DIVIDEND_MAX_DAYS else None
    if paid:
        out.update(dy=paid, dyP=dividends[1][:7])
    else:  # a dividend line that ended or never came is not a proof that nothing was paid
        out.update(dy=None, dyR=DIVIDEND_UNKNOWN if paid is None and listed else NO_DIVIDEND)
    return out


def market_yield(paid, quoted):
    """The provider's twelve-month yield, unless it is four times off what the statements say (then a unit is wrong)."""
    return quoted if quoted and not (paid and not .25 <= quoted / paid <= 4) else None


# ---- files of the other collectors -----------------------------------------------------------------------

def cached_rows(root, name, now, max_days):
    """`rows` of data/cache/<name>, {} when the file is missing, malformed or older than max_days."""
    doc = cp.safe_read_json(Path(root) / 'data/cache' / name)
    made = cp.parse_utc_iso(str(doc.get('generated_at') or ''), strict_z=True) if isinstance(doc, dict) else None
    if made is None or not timedelta(minutes=-5) <= now - made <= timedelta(days=max_days):
        return {}
    return doc['rows'] if isinstance(doc.get('rows'), dict) else {}


def _text(value, limit=TEXT_MAX):
    value = re.sub(r'\s+', ' ', value).strip() if isinstance(value, str) else ''
    return value if len(value) <= limit else value[:limit - 1].rstrip() + '…'


def profile(row):
    if not isinstance(row, dict):
        return {}
    out = {k: v for k in ('pr', 'cu') if (v := _text(row.get(k)))}
    growth, period = _num(row.get('cx')), _text(row.get('cxP'), 16)
    if growth is not None and abs(growth) < 100000 and period:
        out.update(cx=growth, cxP=period)
    out.update({k + 'R': v for k in ('pr', 'cu', 'cx') if k not in out and (v := _text(row.get(k + 'R'), 40))})
    return out


def sec_events(items, notices, labels):
    """Sealed SEC lines [day, text, path, ...] and 8-K rows [day, item, path] in the `ev` form.

    The tone is the reviewed tag of the 8-K item (config/v352-8k-items-v1.json): it knows no good news.
    """
    link = lambda path: f'https://www.sec.gov/Archives/edgar/data/{path}' if path else ''
    known = [(n[0], n[1], n[2]) for n in notices or () if n[1] in labels]
    for day, text, path, *_ in items or ():
        code = re.search(r'8-K 項目 (\d\.\d\d)', str(text))
        if any(day == k[0] for k in known):
            continue
        if code and code[1] in labels:
            known.append((day, code[1], path))
        elif path:
            known.append((day, None, path))
    return [[day, '-' if code and labels[code]['tag'] == '利空' else '0',
             f"{labels[code]['zh']}（8-K）" if code else UNREAD_FILING, 'SEC', link(path)] for day, code, path in known]


def events(sec, others, today):
    """Newest first, one line per event: a news line about the filing of the same day replaces its bare label."""
    rows = []
    for source, items in (('news', others), ('sec', sec)):
        for item in items or ():
            if not isinstance(item, (list, tuple)) or len(item) != 5 or item[1] not in ('+', '-', '0'):
                continue
            day, text, url = cp.parse_iso_day(item[0]), _text(item[2]), str(item[4] or '')
            if day is None or not text or not 0 <= (today - day).days <= EVENT_MAX_DAYS:
                continue
            url = url if url.startswith('https://') and len(url) <= URL_MAX else ''
            rows.append((source, [day.isoformat(), item[1], text, _text(item[3], 16), url]))
    if any(r[2] != UNREAD_FILING for _, r in rows):
        rows = [(s, r) for s, r in rows if r[2] != UNREAD_FILING]
    kept = []
    for source, row in rows:
        same = next((k for s, k in kept if k[0] == row[0] and (k[2] == row[2] or s != source or k[4] == row[4] != '')), None)
        if same is None:
            kept.append((source, row))
        elif row[1] == '-' != same[1]:  # a red-flag filing keeps its own words
            same[:] = row
    return sorted((r for _, r in kept), key=lambda r: (r[0], r[1] != '0'), reverse=True)[:EVENTS_SHOWN]


# ---- composition -----------------------------------------------------------------------------------------

def listed_symbols(top20, cards):
    """Every symbol a card or list can show, the most visible first."""
    second = lambda part: [r[1] for r in (top20.get(part) or {}).get('rows') or ()]
    groups = (second('gt20'), [r['ticker'] for r in top20.get('rows') or ()], cards, (top20.get('bnk') or {}).get('items') or (), second('rdr'))
    return list(dict.fromkeys(str(s).upper() for g in groups for s in g))


def fit(top20, extras, limit):
    """Body text with `x` inside `limit` bytes. Drops detail of the names that are on neither Top20 list first."""
    first = set(listed_symbols({**top20, 'bnk': None}, ()))
    text = lambda: pub._jd({**top20, 'x': extras})
    size = lambda: len(text().encode())
    drop = lambda symbols, keys: [extras[s].pop(k, None) for s in symbols for k in keys]
    rest = [s for s in extras if s not in first]
    steps = [(rest, ('prR', 'cuR', 'cxR')), (rest, ('ev',)), (rest, ('pr', 'cu')), (rest, tuple(FIELDS)), (first, ('prR', 'cuR', 'cxR'))]
    for symbols, keys in steps:
        if size() <= limit:
            break
        drop([s for s in symbols if s in extras], keys)
    return text() if size() <= limit else None


def compose(top20, cards, deep, report, root, now, prices, fund, *, index, tw=None, load=None, bars_cache=None,
            more_fund=None, classify=None, news=None, filed=None):
    """{symbol: fields}. classify = v342_sec_seal.classify_filing_events; news = {symbol: newest item as an `ev` row};
    filed = v342_sec_seal.filing_records, {symbol: record not older than a few days}."""
    today, fx = now.date(), ((prices or {}).get('fx') or {}).get('rates') or {}
    symbols = listed_symbols(top20, cards)
    extra = [s for s in symbols if s not in cards]
    fund = {**((more_fund(extra) if more_fund and extra else None) or {}), **(fund or {})}
    known = {str(r['ticker']).upper() for r in report['universe']}
    both = {**report, 'universe': [*report['universe'], *({'ticker': s} for s in symbols if s not in known)]}
    inputs = li.build_inputs(both, root, now, prices, fund, index=index, tw=tw, load=load, bars_cache=bars_cache)
    blocks = li.build_all(inputs, today)['blocks']
    quotes = pub.add_yahoo_caps(pub.quote_map(prices, symbols, now) or {}, prices, fund)
    labels = (cp.safe_read_json(Path(__file__).resolve().parents[1] / 'config/v352-8k-items-v1.json') or {}).get('items') or {}
    profiles = cached_rows(root, PROFILE_FILE, now, PROFILE_MAX_DAYS)
    dates = cp.try_do(lambda: earnings_dates.fields(root, now), {}, (OSError, ValueError, TypeError, KeyError))
    yields = cp.try_do(lambda: earnings_dates.dividend_yields(root, now), {}, (OSError, ValueError, TypeError, KeyError))
    notices = nonus_events.load(root)
    filings = {s: list((deep.get(s) or {}).get('ev') or ()) for s in symbols}
    if classify and (missing := {s for s in extra if '.' not in s and not filings[s]}):
        doc = cp.safe_read_json(Path(root) / 'data/cache/public_event_research_latest.json') or {}
        raw = [e for e in doc.get('events') or () if isinstance(e, dict) and str(e.get('symbol') or '').upper() in missing]
        for symbol, *item in classify(root, raw, now):
            filings[symbol].append(item)
    basis = (cp.safe_read_json(Path(root) / 'data/cache/active_pool.json') or {}).get('growth_basis') or {}
    out = {}
    for s in symbols:
        facts = cp.try_call(lambda fp=(index.get(s) or (None, None))[1]: li._load_facts_with(fp, load), None, (OSError, ValueError, TypeError))
        base = li._base(inputs[s], today)[0]
        row = estimates((cards.get(s) or {}).get('estimate_ladders') or blocks[s], sum(base) if base else None, facts)
        row.update(valuation(facts, fund.get(s), ((quotes.get(s) or {}).get('q') or {}).get('mc'), fx, today))
        if quoted := market_yield(row.get('dy'), yields.get(s)):
            row.update(dy=quoted, dyP=today.isoformat()[:7])
            row.pop('dyR', None)
        row.update(profile(profiles.get(s)))
        if label := GROWTH_LABELS.get(basis.get(s)):
            row['yB'] = label
        row.update(dates.get(s) or {})
        others = [*nonus_events.card_events(notices, s, now), *([news[s]] if news and news.get(s) else ())]
        if lines := events(sec_events(filings[s], (deep.get(s) or {}).get('k8') or ((filed or {}).get(s) or {}).get('k8'), labels), others, today):
            row['ev'] = lines
        elif note := nonus_events.card_note(notices, s, now):
            row['evN'] = note
        elif filed is not None and '.' not in s and s not in filed:  # not read lately: "no events" would be a guess
            row['evN'] = '公告資料未更新'
        out[s] = row
    return out


def attach(bodies, *args, **kwargs):
    """The view-model bodies with `x` in the Top20 body. Same key, so the seal needs no new object."""
    try:
        top20 = json.loads(bodies[pub.VM_TOP20_KEY])
        cards = {s: c for k in pub.VM_COMPANY_SHARD_KEYS if k in bodies for s, c in json.loads(bodies[k])['cards'].items()}
        deep = json.loads(bodies.get(pub.VM_COMPANY_DEEP_KEY) or '{}').get('cards') or {}
        extras = compose(top20, cards, deep, *args, **kwargs)
        text = fit(top20, extras, pub.VM_BLOB_MAX_BYTES - BODY_MARGIN)
        print(json.dumps({'card_extras': len(extras), 'bytes': len((text or '').encode())}))
        return {**bodies, pub.VM_TOP20_KEY: text} if text else bodies
    except Exception as error:  # the seal must go out without the extras rather than not at all
        print(json.dumps({'card_extras': 'FAILED', 'error': type(error).__name__}))
        return bodies
