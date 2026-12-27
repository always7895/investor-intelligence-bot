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
_PC=cp.py_cat()
import global_universe as store
import ranking_write_policy as carry

RECORDS = Path('data/cache/track_record.jsonl')
RESULT = Path('data/cache/track_record_latest.json')
SNAPSHOTS = Path(_PC['sp8'])
SINCE = '2026-12-04'
TOP = 20
WORLD, US = 'ACWI', 'SPY'
HORIZONS = (1, 3, 6, 12)
MIN_RECORDS = 20
GAP_DAYS = 14
SETTLE_DAYS = 2


def add_months(day, months):
    year, month = divmod(day.year * 12 + day.month - 1 + months, 12)
    return date(year, month + 1, min(day.day, calendar.monthrange(year, month + 1)[1]))


def valid(record):
    return (isinstance(record, dict) and cp.canonical_day(record.get('d')) and isinstance(record.get('rows'), list)
            and all(isinstance(r, dict) and isinstance(r.get('s'), str) for r in record['rows']))


def parse(line):
    record = cp.try_call(lambda: json.loads(line), None, (ValueError, RecursionError))
    return record if valid(record) else None


def load(path):
    days = {}
    for line in cp.try_call(Path(path).read_bytes, b'', FileNotFoundError).split(b'\n'):
        record = parse(line)
        if record:
            days.setdefault(record['d'], record)
    return dict(sorted(days.items()))


def append(path, record):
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


class Book:

    def __init__(self, conn, splits=None):
        self.conn, self.splits, self.bars, self.rates = conn, splits or {}, {}, {}

    def close(self, symbol, day):
        if symbol not in self.bars:
            rows = store.prices_asof(self.conn, symbol, '9999-12-31', 5000)
            self.bars[symbol] = [(d, c, ccy) for d, c, _, _, ccy in rows if cp.pos_float(c)]
        rows = self.bars[symbol]
        i = bisect.bisect_right(rows, day.isoformat(), key=lambda r: r[0])
        return rows[i - 1] if i else None

    def usd(self, ccy, day):
        if ccy == 'USD':
            return 1.
        if ccy not in self.rates:
            self.rates[ccy] = self.conn.execute(
                _PC['spw'], (ccy,)).fetchall()
        rows = self.rates[ccy]
        i = bisect.bisect_right(rows, day.isoformat(), key=lambda r: r[0])
        return rows[i - 1][1] if i and (day - date.fromisoformat(rows[i - 1][0])).days <= GAP_DAYS else None

    def split_factor(self, symbol, entry, end, seen=None, written=None):
        events = [(f'{str(d)[:4]}-{str(d)[4:6]}-{str(d)[6:8]}', n / o) for d, n, o in self.splits.get(symbol, ()) if n and o and n > 0 and o > 0]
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
    return abs(math.log(x / factor)) < abs(math.log(x))


def fresh(bar, day):
    return bar is not None and (day - date.fromisoformat(bar[0])).days <= GAP_DAYS


def growth(book, symbol, start, end, seen=None, written=None):
    first, last = book.close(symbol, start), book.close(symbol, end)
    if not fresh(first, start):
        return None
    norm = [store._norm_ccy(bar[2]) for bar in (first, last)]
    a, b = book.usd(norm[0][0], start), book.usd(norm[1][0], end)
    if a is None or b is None or norm[0][0] != norm[1][0]:
        return None
    local = (last[1] * norm[1][1]) / (first[1] * norm[0][1]) * book.split_factor(symbol, first, end, seen, written)
    return local - 1, local * b / a - 1, not fresh(last, end)


def weights(symbols):
    return {s: 1 / len(symbols) for s in symbols}


def outcome(record, end, book):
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


def published(root):
    run = str((cp.safe_read_json(root / SNAPSHOTS / carry.CONFIRMED_NAME) or {}).get('run_id') or '')
    objects = cp.safe_read_json(root / SNAPSHOTS / run / 'objects.json') if run else None
    top, shown = None, {}
    for text in (objects or {}).values():
        body = cp.try_call(lambda: json.loads(text), None, (ValueError, TypeError))
        if not isinstance(body, dict):
            continue
        top = body if isinstance(body.get('gt20'), dict) else top
        for symbol, card in (body.get('cards') or {}).items() if isinstance(body.get('cards'), dict) else ():
            estimate = (card.get(_PC['s4v']) or {}).get('pg') or []
            shown[symbol] = estimate[1] if len(estimate) > 1 else shown.get(symbol)
    if top is None:
        return None
    for symbol, facts in (top.get('x') or top['gt20'].get('x') or {}).items():
        shown[symbol] = facts.get('p12', shown.get(symbol))
    return run, str(top['gt20'].get('asof')), [str(r[1]) for r in top['gt20']['rows']][:TOP], shown


def freeze(book, day, symbols, now, src, estimates=None):
    rows = []
    for symbol in symbols:
        bar, estimate = book.close(symbol, date.fromisoformat(day)), cp.finite_float((estimates or {}).get(symbol))
        row = {'s': symbol, 'c': None, 'ccy': None}
        if fresh(bar, date.fromisoformat(day)):
            row.update(c=bar[1], ccy=bar[2], **({'cd': bar[0]} if bar[0] != day else {}))
        rows.append({**row, **({'p12': estimate} if estimate is not None else {})})
    return {'d': day, 'at': cp.utc_iso(now), 'src': src, 'rows': rows}


def record_days(root, book, now):
    path, added = root / RECORDS, []
    have, live = load(path), published(root)
    ledger = (cp.safe_read_json(root / 'data/cache/active_pool_ledger.json') or {}).get('days') or {}
    live = live if live and cp.canonical_day(live[1]) and live[1] < now.date().isoformat() and len(live[2]) == TOP else None
    limit = live[1] if live else (now.date() - timedelta(3)).isoformat()
    for day in sorted(ledger):
        order = [str(s) for s in ledger[day].get('order') or ()][:TOP]
        if SINCE <= day < limit and day not in have and order:
            added += [day] * append(path, freeze(book, day, order, now, 'ledger'))
    if live and live[1] not in have:
        added += [live[1]] * append(path, {**freeze(book, *live[1:3], now, 'seal', live[3]), 'run': live[0]})
    return added


def tracked(root, now, every=False):
    since = add_months(now.date(), -HORIZONS[-1] - 1).isoformat()
    names = [r['s'] for d, record in load(Path(root) / RECORDS).items() if d >= since for r in record['rows']]
    return [WORLD, US, *dict.fromkeys(s for s in names if every or '.' in s)]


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
    import qlib_quant as qq
    ql = {'n': 0, 'ir': None, 'mdd': None, 'ic': None, 'ric': None, 'turn': None}
    if len(records) >= 2:
        turns = [1.0 - len({x['s'] for x in records[i]['rows']} & {x['s'] for x in records[i - 1]['rows']}) / max(1, len(records[i]['rows'])) for i in range(1, len(records))]
        ql['turn'] = round(sum(turns) / len(turns), 3)
    d1 = [(r, o) for r in records if (end := add_months(date.fromisoformat(r['d']), HORIZONS[0])) + timedelta(SETTLE_DAYS) <= today and (o := outcome(r, end, book))['usd'] is not None]
    if len(d1) >= 3:
        ra = qq.risk_analysis([o['usd'] for _, o in d1], n_periods=12, mode='product')
        ql.update(n=len(d1), ir=ra['ir'], mdd=None if ra['max_dd'] is None else round(100 * ra['max_dd'], 1))
        ics = [qq.signal_ic_analysis({x['s']: x['p12'] for x in r['rows'] if 'p12' in x}, o['names']) for r, o in d1]
        v_ic = [x['ic'] for x in ics if x['ic'] is not None]
        v_ric = [x['rank_ic'] for x in ics if x['rank_ic'] is not None]
        if v_ic:
            ql['ic'] = round(sum(v_ic) / len(v_ic), 3)
            ic_s = qq.icir_summary(v_ic)
            if ic_s is not None:
                ql['icir'] = ic_s['icir']
                ql['icp'] = ic_s['pos_ratio']
        if v_ric:
            ql['ric'] = round(sum(v_ric) / len(v_ric), 3)
    out = {'since': records[0]['d'] if records else None, 'd': today.isoformat(), 'rows': rows,
           'p12': {'n': len(flat), 'mae': pct([abs(e) for e in flat]), 'bias': pct(flat),
                   'status': '可參考' if sum(map(bool, errors)) >= MIN_RECORDS else '觀察中'}}
    if ql['n'] >= 3 or ql['turn'] is not None:
        out['qlib'] = ql
    return out


def open_book(root):
    names = cp.safe_read_json(root / 'data/cache/universe_prices/latest.json') or {}
    names = (names.get('payload') or {}).get('names') or {}
    return Book(store.connect(root / store.DEFAULT_REL, readonly=True),
                {s: v['sp'] for s, v in names.items() if isinstance(v, dict) and v.get('sp')})


def run(root, now):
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
    result = cp.safe_read_json(Path(root) / RESULT)
    age = cp.try_call(lambda: (now.date() - date.fromisoformat(result['d'])).days, None)
    return result if age is not None and 0 <= age <= 7 else None


def main():
    parser = argparse.ArgumentParser(description=_PC['spu'])
    parser.add_argument('--root', type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument('--day', type=date.fromisoformat, default=datetime.now().date(), help=_PC['spv'])
    args = parser.parse_args()
    book = open_book(args.root)
    records = list(load(args.root / RECORDS).values())
    print(_PC['spt'])
    show = lambda v: '    -' if v is None else f'{100 * v:+5.1f}'
    for r in records:
        if date.fromisoformat(r['d']) < args.day:
            o = outcome(r, args.day, book)
            print(r['d'], f"{r['src']:7}", show(o['usd']), '  ', show(o['local']), ' ', show(o['funds'].get(WORLD)), ' ', show(o['funds'].get(US)), ' ', *o['gone'], '/', *o['missing'])
    print(json.dumps(summarize(records, book, args.day), ensure_ascii=False))


if __name__ == '__main__':
    main()
