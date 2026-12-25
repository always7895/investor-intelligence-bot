#!/usr/bin/env python3
"""Next earnings date and 12M dividend yield per name: data/cache/earnings_dates_latest.json."""
import argparse
import re
import sys
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / "scripts")]
import core_primitives as cp

SCHEMA = "II_EARNINGS_DATES_V1"
OUTPUT = "data/cache/earnings_dates_latest.json"
QUOTE_URL = "https://query2.finance.yahoo.com/v7/finance/quote"
FIELDS = "earningsTimestamp,earningsTimestampStart,earningsTimestampEnd,isEarningsDateEstimate,trailingAnnualDividendYield,dividendYield,trailingAnnualDividendRate,dividendRate,currency,financialCurrency,gmtOffSetMilliseconds"
BATCH, MAX_NAMES = 200, 600
DAILY_CALLS = 8  # the cookie and the crumb of a run cost up to 2 more; the budget is 10 a day
FRESH_HOURS = 20
MAX_BYTES = 4_000_000
SAME_REPORT_DAYS = 3
UNSEEN_DAYS = 10  # a date the provider stopped confirming for this long is an estimate again
HORIZON_DAYS = 366
YIELD_DAYS = 7  # a yield moves with the price


def _day(text):
    return cp.try_call(lambda: date.fromisoformat(text), None, (TypeError, ValueError))


def _read(root, name):
    doc = cp.safe_read_json(Path(root) / name)
    return doc if isinstance(doc, dict) else {}


def _rows(doc):
    rows = doc.get("rows") if isinstance(doc.get("rows"), dict) else {}
    return {s: r for s, r in rows.items() if isinstance(r, list) and len(r) == 4 and _day(r[0]) and _day(r[3])}


def _adr_of(root):
    listings = _read(root, "config/option-adr-map-v1.json").get("listings") or {}
    return {local: row["adr"] for local, row in listings.items() if row.get("adr")}


def names(root):
    pool, options = _read(root, cp.POOL_REL), _read(root, "data/cache/options_universe.json")
    ranks = _read(root, "data/cache/bottleneck_top20_v3.json").get("ranks") or []
    topics = _read(root, "config/bottleneck-search-catalog-v1.json").get("topics") or []
    taifex = {
        **(_read(root, "config/taifex-stock-option-underlyings-v1.json").get("single_stock_options") or {}),
        **(_read(root, "data/cache/taifex_underlyings_latest.json").get("single_stock_options") or {}),
    }
    rows = [r for key in ("global_top20", "members", "discovery_radar") for r in pool.get(key) or []]
    rows += ranks + (pool.get("bottleneck_watchlist") or []) + (pool.get("sec_core_reserve") or [])
    rows += [c for layer in cp.layers_doc(root)["layers"] for c in layer.get("capturers") or []]
    found = [r.get("symbol") or r.get("ticker") for r in rows] + list(_adr_of(root).values())
    found += [it[0] for t in topics for it in t.get("leaders") or [] if isinstance(it, list) and it]
    found += [code if "." in code else code + ".TW" for code in taifex]
    found += list(options.get("us") or []) + list(options.get("sweden") or {})
    return list(dict.fromkeys(str(s).strip().upper() for s in found if s))


def parse_quote(quote, now):
    """(next date, estimated) or None, and the last report date or None, from one Yahoo quote row."""
    offset = cp.finite_float(quote.get("gmtOffSetMilliseconds")) or 0.0
    today = now.date()

    def local(key):
        stamp = cp.finite_float(quote.get(key))
        moment = lambda: datetime.fromtimestamp(stamp + offset / 1000, timezone.utc).date()
        return cp.try_call(moment, None, (OverflowError, OSError, ValueError)) if stamp and stamp > 0 else None

    stamp, start, end = (local(k) for k in FIELDS.split(",")[:3])
    # Start is the next report. earningsTimestamp is the last one until the provider confirms the next.
    rolled = start and start > today and stamp and stamp <= today
    reported = stamp if stamp and (stamp < today or rolled) else None
    ahead = [d for d in (stamp, start) if d and d != reported and today <= d <= today + timedelta(HORIZON_DAYS)]
    estimated = int(quote.get("isEarningsDateEstimate") is not False or start != end)
    return (min(ahead), estimated) if ahead else None, reported


def merge(own, other):
    """Own listing first. Two dates more than three days apart: the earlier one, as an estimate."""
    if not (own and other):
        return own or (other and (other[0], 1, other[2]))
    if abs((own[0] - other[0]).days) > SAME_REPORT_DAYS:
        first = min(own, other, key=lambda row: row[0])
        return first[0], 1, first[2]
    return own


def _company(symbol, adr_of):
    symbol = adr_of.get(symbol, symbol)
    return re.sub(r"-[A-Z](?=\.|$)", "", symbol)


def last_reports(root):
    """US names: date of the newest 8-K with item 2.02 (results of operations)."""
    payload = _read(root, "data/cache/sec_filings/latest.json").get("payload") or {}
    found = {}
    for symbol, record in (payload.get("records") or {}).items():
        days = [_day(row[0]) for row in record.get("k8") or [] if len(row) > 1 and row[1] == "2.02"]
        if days := [d for d in days if d]:
            found[symbol] = max(days)
    return found


def _is_last_report(day, *reported):
    return any(r and abs((day - r).days) <= SAME_REPORT_DAYS for r in reported)


def update(old_rows, asked, quotes, filed, now, adr_of):
    """New rows. A name without a usable new date keeps its old row until that date has passed."""
    today = now.date()
    parsed = {q["symbol"].upper(): parse_quote(q, now) for q in quotes if isinstance(q.get("symbol"), str)}
    groups = {}
    for symbol in parsed:
        groups.setdefault(_company(symbol, adr_of), []).append(symbol)
    rows = {s: r for s, r in old_rows.items() if _day(r[0]) >= today}
    usable = {}
    for symbol, (found, reported) in parsed.items():
        if found and not _is_last_report(found[0], reported, filed.get(symbol)):
            usable[symbol] = (*found, "yahoo")
    for symbol in asked:
        best = usable.get(symbol)
        for twin in groups.get(_company(symbol, adr_of), []):
            if twin != symbol and twin in usable:
                best = merge(best, (*usable[twin][:2], f"yahoo:{twin}"))
        reported = parsed.get(symbol, (None, None))[1], filed.get(symbol)
        if best and not _is_last_report(best[0], *reported):
            rows[symbol] = [best[0].isoformat(), best[1], best[2], today.isoformat()]
        elif symbol in rows and _is_last_report(_day(rows[symbol][0]), *reported):
            del rows[symbol]
    return rows


def update_yields(old, quotes, now):
    today = now.date()
    kept = {s: r for s, r in old.items() if isinstance(r, list) and len(r) == 3 and _day(r[1]) and (today - _day(r[1])).days <= YIELD_DAYS}
    for quote in quotes:
        symbol = str(quote.get("symbol") or "").upper()
        trail = cp.finite_float(quote.get("trailingAnnualDividendYield"))
        fwd = cp.finite_float(quote.get("dividendYield"))
        currency = quote.get("currency")
        comparable = currency and currency == quote.get("financialCurrency") and not symbol.endswith(".L")
        pct = None
        if comparable:
            if trail is not None:
                pct = round(100 * trail, 2) if 0 < trail <= 0.25 else (round(fwd, 2) if trail == 0.0 and fwd is not None and 0 < fwd <= 25 else None)
            elif fwd is not None and 0 <= fwd <= 25:
                pct = round(fwd, 2)
        if symbol and pct is not None:
            kept[symbol] = [pct, today.isoformat(), currency]
        else:
            kept.pop(symbol, None)
    return kept


def _tw_official_yields(root, now):
    """Fresh cached TWSE/TPEx official dividend yields from global_free_sources (no network)."""
    cache_dir = Path(root) / "data/cache/free_sources"
    if not cache_dir.is_dir():
        return {}
    try:
        import hashlib, global_free_sources as gfs
        out, cutoff = {}, now.timestamp() - YIELD_DAYS * 86400
        for src in ("twse", "tpex"):
            url = gfs.SRC[src]["urls"]["valuation"]
            fp = cache_dir / (hashlib.sha256(url.encode()).hexdigest()[:32] + ".bin")
            if not fp.is_file() or fp.stat().st_mtime < cutoff:
                continue
            suffix = gfs.SRC[src]["suffix"]
            for row in gfs._rows(fp.read_bytes()):
                code = next((str(row[k]).strip() for k in gfs.CFG["taiwan_code_keys"] if row.get(k)), "")
                raw = next((row[k] for x in gfs._g["valuation"]["yield_pct"] for k in row if str(k).strip().startswith(x)), None)
                val = gfs._b(raw)
                if code and val is not None and 0 <= val <= 25:
                    out[code + suffix] = round(val, 2)
        return out
    except Exception:
        return {}


def dividend_yields(root, now):
    """For the seal: {symbol: dividend yield of the last twelve months in percent}."""
    out = {s: r[0] for s, r in update_yields(_read(root, OUTPUT).get("dividends") or {}, [], now).items()}
    out.update(_tw_official_yields(root, now))
    return out


def _yahoo(symbols):
    import yfinance as yf

    reply = yf.Ticker(symbols[0])._data.get(QUOTE_URL, params={"symbols": ",".join(symbols), "fields": FIELDS})
    reply.raise_for_status()
    cp.req(len(reply.content) <= MAX_BYTES, "EARNINGS_RESPONSE_TOO_LARGE")
    return reply.json()["quoteResponse"]["result"]


def run(root, now, fetch=_yahoo):
    """Refresh once a day. Returns a status word for the run log; never raises on a source failure."""
    import build_price_shards as prices

    now = now.astimezone(timezone.utc)
    path, state = Path(root) / OUTPUT, Path(root) / "data/cache/yahoo_rate_state.json"
    doc, today = _read(root, OUTPUT), now.date()
    made = cp.parse_utc_iso(doc.get("generated_at"))
    if made and timedelta(0) <= now - made < timedelta(hours=FRESH_HOURS):
        return "SKIPPED_FRESH"
    if prices.yahoo_cooldown(path=state) > 0:
        return "SKIPPED_YAHOO_COOLDOWN"
    calls = doc.get("calls") or []
    used = calls[1] if calls[:1] == [today.isoformat()] else 0
    asked = names(root)[:MAX_NAMES]
    batches = [asked[i : i + BATCH] for i in range(0, len(asked), BATCH)]
    if not batches:
        return "SKIPPED_NO_NAMES"
    if used + len(batches) > DAILY_CALLS:
        return "SKIPPED_BUDGET"
    quotes, answered, error = [], [], None
    for batch in batches:
        used += 1
        try:
            rows = [q for q in fetch(batch) if isinstance(q, dict) and str(q.get("symbol")).upper() in batch]
            if not rows:  # an answer about none of the names is a failure, not news
                error = "EMPTY"
                break
            quotes += rows
            answered += batch
        except Exception as exc:
            error = type(exc).__name__
            if "RateLimit" in error or "429" in str(exc):
                prices.yahoo_mark(True, path=state)
            break
    if quotes and not error:
        prices.yahoo_mark(False, path=state)
    old = _rows(doc)
    rows = update(old, answered, quotes, last_reports(root), now, _adr_of(root)) if quotes else old
    stamp = doc.get("generated_at") if error else cp.utc_iso(now)
    body = {"schema": SCHEMA, "generated_at": stamp, "calls": [today.isoformat(), used], "rows": rows,
            "dividends": update_yields(doc.get("dividends") or {}, quotes, now)}
    cp.atomic_write_json(path, body)
    return f"FAILED:{error}" if error else "OK"


def fields(root, now):
    """For the seal: {symbol: {"ed": date, "es": 0 or 1}}, checked again against today and the newest 8-K."""
    today, filed, out = now.astimezone(timezone.utc).date(), last_reports(root), {}
    for symbol, row in _rows(_read(root, OUTPUT)).items():
        day, seen = _day(row[0]), _day(row[3])
        if day >= today and not _is_last_report(day, filed.get(symbol)):
            out[symbol] = {"ed": row[0], "es": int(row[1] != 0 or (today - seen).days > UNSEEN_DAYS)}
    return out


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=ROOT)
    root = parser.parse_args().root
    status = run(root, cp.utc_now())
    known = fields(root, cp.utc_now())
    print(f"EARNINGS_DATES {status} names={len(names(root))} dates={len(known)}")
    return int(status.startswith("FAILED"))


if __name__ == "__main__":
    raise SystemExit(main())
