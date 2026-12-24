"""Track record: what the published Top20 did afterwards, next to a world index fund.

One JSON line per pool day in data/cache/track_record.jsonl. A line is written once and never changed: the 20
symbols in published order, the close and currency each had on that day, and the 12-month price estimate shown
with it. Returns are derived from the price database on every run and written to track_record_latest.json, the
"tr" part of the sealed Top20. Price returns without dividends, for the list and for the funds alike.

Show it for a data copy: python scripts/track_record.py --root <runtime> [--day 2026-12-22]
"""
import argparse
import bisect
import calendar
import json
import math
import os
from datetime import date, datetime, timedelta
from pathlib import Path

import build_price_shards as prices
import core_primitives as cp
import global_universe as store
import ranking_write_policy as carry

RECORDS = Path('data/cache/track_record.jsonl')
RESULT = Path('data/cache/track_record_latest.json')
SNAPSHOTS = Path('data/v342-snapshots')
SINCE = '2026-12-04'            # first day of the dynamic pool
TOP = 20
WORLD, US = 'ACWI', 'SPY'       # MSCI ACWI fund (developed and emerging markets, as our list), S&P 500 fund
HORIZONS = (1, 3, 6, 12)        # months
MIN_RECORDS = 20
GAP_DAYS = 14                   # longest exchange holiday; an older close means halted, delisted or no longer collected
SETTLE_DAYS = 2                 # US closes reach the database the next morning


def add_months(day, months):
    year, month = divmod(day.year * 12 + day.month - 1 + months, 12)
    return date(year, month + 1, min(day.day, calendar.monthrange(year, month + 1)[1]))


# ---- the record file

def valid(record):
    return (isinstance(record, dict) and cp.canonical_day(record.get('d')) and isinstance(record.get('rows'), list)
            and all(isinstance(r, dict) and isinstance(r.get('s'), str) for r in record['rows']))


def parse(line):
    record = cp.try_call(lambda: json.loads(line), None, (ValueError, RecursionError))
    return record if valid(record) else None


def load(path):
    """{day: record}. The first line of a day counts; unreadable lines are left out."""
    days = {}
    for line in cp.try_call(Path(path).read_bytes, b'', FileNotFoundError).split(b'\n'):
        record = parse(line)
        if record:
            days.setdefault(record['d'], record)
    return dict(sorted(days.items()))


def append(path, record):
    """Add one day; False when it exists. A last line cut short by a crash is dropped, a whole one is kept."""
    if not valid(record):
        raise ValueError('TRACK_RECORD_INVALID')
    path = Path(path)
    if record['d'] in load(path):
        return False
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, 'ab+') as f:
        f.seek(0)
        raw = f.read()
        end = raw.rfind(b'\n') + 1
        glue = b''
        if parse(raw[end:]):
            glue = b'\n'
        elif raw[end:]:
            f.truncate(end)
        f.write(glue + cp.compact_json(record).encode() + b'\n')
        f.flush()
        os.fsync(f.fileno())
    return True


# ---- prices

class Book:
    """Closes, splits and exchange rates of the runtime. Every lookup names the last day it may see."""

    def __init__(self, conn, splits=None):
        self.conn, self.splits, self.bars, self.rates = conn, splits or {}, {}, {}

    def close(self, symbol, day):
        """(day, close, currency) of the last session up to `day`, or None."""
        if symbol not in self.bars:
            rows = store.prices_asof(self.conn, symbol, '9999-12-31', 1000)
            self.bars[symbol] = [(d, c, ccy) for d, c, _, _, ccy in rows if cp.pos_float(c)]
        rows = self.bars[symbol]
        i = bisect.bisect_right(rows, day.isoformat(), key=lambda r: r[0])
        return rows[i - 1] if i else None

    def usd(self, ccy, day):
        """US dollars per unit of the main currency `ccy` on `day`, or None."""
        if ccy == 'USD':
            return 1.
        if ccy not in self.rates:
            self.rates[ccy] = self.conn.execute(
                'SELECT rate_date,usd_per_unit FROM fx_daily WHERE ccy=? ORDER BY rate_date', (ccy,)).fetchall()
        rows = self.rates[ccy]
        i = bisect.bisect_right(rows, day.isoformat(), key=lambda r: r[0])
        return rows[i - 1][1] if i and (day - date.fromisoformat(rows[i - 1][0])).days <= GAP_DAYS else None

    def split_factor(self, symbol, entry, end, seen=None, written=None):
        """New shares per old share between the `entry` bar and `end` that the stored closes do not contain yet.

        A split normally rebases the whole stored history. A name fed only by the daily bulk files keeps its old
        closes. `seen`, the close frozen in the record on the day `written`, tells which of the two happened.
        """
        events = [(f'{str(d)[:4]}-{str(d)[4:6]}-{str(d)[6:8]}', n / o) for d, n, o in self.splits.get(symbol, ())]
        events = [e for e in events if e[0] > entry[0]]
        later = [e for e in events if seen and e[0] > written]
        total = math.prod(f for _, f in later)
        rebased = later and nearer(seen / entry[1], total)
        factor = 1.
        for day, ratio in events:
            if day > end.isoformat():
                continue
            if (day, ratio) in later:
                factor *= 1. if rebased else ratio
                continue
            rows = self.bars[symbol]
            i = bisect.bisect_left(rows, day, key=lambda r: r[0])
            if 0 < i < len(rows) and nearer(rows[i - 1][1] / rows[i][1], ratio):
                factor *= ratio
        return factor


def nearer(x, factor):
    """x looks like `factor` rather than like no change."""
    return abs(math.log(x / factor)) < abs(math.log(x))


def fresh(bar, day):
    return bar is not None and (day - date.fromisoformat(bar[0])).days <= GAP_DAYS


def growth(book, symbol, start, end, seen=None, written=None):
    """(return in local currency, in US dollars, price is stale at the end) from `start` to `end`; None without a price."""
    first, last = book.close(symbol, start), book.close(symbol, end)
    if not fresh(first, start):
        return None
    # London, Johannesburg and Tel Aviv quote in hundredths; the unit can change between two days
    ccy = [prices.SUBUNIT_CCY.get(bar[2], bar[2]) for bar in (first, last)]
    a, b = book.usd(ccy[0], start), book.usd(ccy[1], end)
    if a is None or b is None or ccy[0] != ccy[1]:
        return None
    local = last[1] / first[1] * book.split_factor(symbol, first, end, seen, written)
    local *= {(True, False): 100., (False, True): .01}.get(tuple(bar[2] in prices.SUBUNIT_CCY for bar in (first, last)), 1.)
    return local - 1, local * b / a - 1, not fresh(last, end)


def weights(symbols):
    return {s: 1 / len(symbols) for s in symbols}


def outcome(record, end, book):
    """Equal-weight result of one record at `end`."""
    start, got, missing = date.fromisoformat(record['d']), {}, []
    for row in record['rows']:
        result = growth(book, row['s'], start, end, row.get('c'), record['at'][:10])
        if result:
            got[row['s']] = result
        else:
            missing.append(row['s'])
    share = weights(got)
    funds = {f: r[1] for f in (WORLD, US) if (r := growth(book, f, start, end)) and not r[2]}
    return {'local': sum(share[s] * r[0] for s, r in got.items()) if got else None,
            'usd': sum(share[s] * r[1] for s, r in got.items()) if got else None,
            'names': {s: r[0] for s, r in got.items()},
            'gone': [s for s, r in got.items() if r[2]], 'missing': missing, 'funds': funds}


# ---- one record per pool day

def published(root):
    """(run id, day, symbols, estimates) of the sealed run the phone shows, or None."""
    run = str((cp.safe_read_json(root / SNAPSHOTS / carry.CONFIRMED_NAME) or {}).get('run_id') or '')
    objects = cp.safe_read_json(root / SNAPSHOTS / run / 'objects.json') if run else None
    top, shown = None, {}
    for text in (objects or {}).values():
        body = cp.try_call(lambda: json.loads(text), None, (ValueError, TypeError))
        if not isinstance(body, dict):
            continue
        top = body if isinstance(body.get('gt20'), dict) else top
        for symbol, card in (body.get('cards') or {}).items() if isinstance(body.get('cards'), dict) else ():
            # "股價成長預估 12M" of the company card: [method, middle, low, high]
            estimate = (card.get('estimate_ladders') or {}).get('pg') or []
            shown[symbol] = estimate[1] if len(estimate) > 1 else shown.get(symbol)
    if top is None:
        return None
    for symbol, facts in (top.get('x') or top['gt20'].get('x') or {}).items():
        shown[symbol] = facts.get('p12', shown.get(symbol))
    return run, str(top['gt20'].get('asof')), [str(r[1]) for r in top['gt20']['rows']][:TOP], shown


def freeze(book, day, symbols, now, src, estimates=None):
    """The record of one pool day. Reads no price after that day."""
    rows = []
    for symbol in symbols:
        bar, estimate = book.close(symbol, date.fromisoformat(day)), cp.finite_float((estimates or {}).get(symbol))
        row = {'s': symbol, 'c': None, 'ccy': None}
        if fresh(bar, date.fromisoformat(day)):
            row.update(c=bar[1], ccy=bar[2], **({'cd': bar[0]} if bar[0] != day else {}))
        rows.append({**row, **({'p12': estimate} if estimate is not None else {})})
    return {'d': day, 'at': cp.utc_iso(now), 'src': src, 'rows': rows}


def record_days(root, book, now):
    """Append the published day, and from the pool ledger the past days that no publication carried."""
    path, added = root / RECORDS, []
    have, live = load(path), published(root)
    ledger = (cp.safe_read_json(root / 'data/cache/active_pool_ledger.json') or {}).get('days') or {}
    live = live if live and cp.canonical_day(live[1]) and live[1] < now.date().isoformat() and len(live[2]) == TOP else None
    # the newest ledger day may still be replaced or published
    limit = live[1] if live else (now.date() - timedelta(3)).isoformat()
    for day in sorted(ledger):
        order = [str(s) for s in ledger[day].get('order') or ()][:TOP]
        if SINCE <= day < limit and day not in have and order:
            added += [day] * append(path, freeze(book, day, order, now, 'ledger'))
    if live and live[1] not in have:
        added += [live[1]] * append(path, {**freeze(book, *live[1:3], now, 'seal', live[3]), 'run': live[0]})
    return added


def tracked(root, now, every=False):
    """Names whose prices the collector must go on fetching after they left the pool: both funds, and the non-US
    names of the last 12 months (US filers are fetched as long as they file). `every`: these too; their splits must outlive a delisting."""
    since = add_months(now.date(), -HORIZONS[-1] - 1).isoformat()
    names = [r['s'] for d, record in load(Path(root) / RECORDS).items() if d >= since for r in record['rows']]
    return [WORLD, US, *dict.fromkeys(s for s in names if every or '.' in s)]


# ---- the "tr" part

def pct(values):
    return round(100 * sum(values) / len(values), 1) if values else None


def summarize(records, book, today):
    rows, errors = [], []
    for months in HORIZONS:
        done = [(r, outcome(r, end, book)) for r in records
                if (end := add_months(date.fromisoformat(r['d']), months)) + timedelta(SETTLE_DAYS) <= today]
        done = [(r, o) for r, o in done if o['usd'] is not None]
        results = [o for _, o in done]
        fund = lambda f: pct([o['funds'][f] for o in results]) if all(f in o['funds'] for o in results) else None
        world = fund(WORLD)
        rows.append({'h': f'{months}M', 'n': len(done), 'avg': pct([o['usd'] for o in results]), 'bench': world,
                     'win': pct([o['usd'] > o['funds'][WORLD] for o in results]) if world is not None else None,
                     'status': '可參考' if len(done) >= MIN_RECORDS else '觀察中',
                     'lc': pct([o['local'] for o in results]), 'spy': fund(US),
                     'gone': sorted({s for o in results for s in o['gone']}),
                     'np': sorted({s for o in results for s in o['missing']})})
        if months == 12:
            errors = [[x['p12'] / 100 - o['names'][x['s']] for x in r['rows'] if 'p12' in x and x['s'] in o['names']]
                      for r, o in done]
    flat = [e for es in errors for e in es]
    return {'since': records[0]['d'] if records else None, 'd': today.isoformat(), 'rows': rows,
            'p12': {'n': len(flat), 'mae': pct([abs(e) for e in flat]), 'bias': pct(flat),
                    'status': '可參考' if sum(map(bool, errors)) >= MIN_RECORDS else '觀察中'}}


def open_book(root):
    names = cp.safe_read_json(root / 'data/cache/universe_prices/latest.json') or {}
    names = (names.get('payload') or {}).get('names') or {}
    return Book(store.connect(root / store.DEFAULT_REL, readonly=True),
                {s: v['sp'] for s, v in names.items() if isinstance(v, dict) and v.get('sp')})


def run(root, now):
    """Once a day after the pool refresh; returns the status for run.log. Never raises: it must not stop a collection."""
    root = Path(root)
    try:
        old, live = cp.safe_read_json(root / RESULT) or {}, None
        if old.get('d') == now.date().isoformat() and ((live := published(root)) is None or live[1] in load(root / RECORDS)):
            return 'SKIPPED_FRESH'
        book = open_book(root)
        try:
            added = record_days(root, book, now)
            result = summarize(list(load(root / RECORDS).values()), book, now.date())
        finally:
            book.conn.close()
        cp.atomic_write_json(root / RESULT, result)
        return f'OK:added={len(added)}'
    except Exception as error:
        return 'FAILED:' + type(error).__name__


def sealed(root, now):
    """The "tr" part for the publication, or None when it is missing or a week old."""
    result = cp.safe_read_json(Path(root) / RESULT)
    age = cp.try_call(lambda: (now.date() - date.fromisoformat(result['d'])).days, None)
    return result if age is not None and 0 <= age <= 7 else None


def main():
    parser = argparse.ArgumentParser(description='Print the track record without writing anything.')
    parser.add_argument('--root', type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument('--day', type=date.fromisoformat, default=datetime.now().date(), help='value the lists on this day')
    args = parser.parse_args()
    book = open_book(args.root)
    records = list(load(args.root / RECORDS).values())
    print('list of    source  USD %  local %  ACWI %  SPY %  stale / no price')
    show = lambda v: '    -' if v is None else f'{100 * v:+5.1f}'
    for r in records:
        if date.fromisoformat(r['d']) < args.day:
            o = outcome(r, args.day, book)
            print(r['d'], f"{r['src']:7}", show(o['usd']), '  ', show(o['local']), ' ', show(o['funds'].get(WORLD)), ' ', show(o['funds'].get(US)), ' ', *o['gone'], '/', *o['missing'])
    print(json.dumps(summarize(records, book, args.day), ensure_ascii=False))


if __name__ == '__main__':
    main()
