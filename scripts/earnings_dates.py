#!/usr/bin/env python3
import argparse
import re
import sys
from datetime import date, datetime, timedelta, timezone
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / "scripts")]
import core_primitives as cp
_PC=cp.py_cat()
SCHEMA = "II_EARNINGS_DATES_V1"
OUTPUT = "data/cache/earnings_dates_latest.json"
QUOTE_URL = _PC['s9a']
FIELDS = "earningsTimestamp,earningsTimestampStart,earningsTimestampEnd,isEarningsDateEstimate,trailingAnnualDividendYield,dividendYield,trailingAnnualDividendRate,dividendRate,currency,financialCurrency,gmtOffSetMilliseconds"
BATCH, MAX_NAMES = 200, 600
DAILY_CALLS = 8
FRESH_HOURS = 20
MAX_BYTES = 4_000_000
SAME_REPORT_DAYS = 3
UNSEEN_DAYS = 10
HORIZON_DAYS = 366
YIELD_DAYS = 7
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
 return cp.card_universe_symbols(root)
def parse_quote(quote, now):
 offset = cp.finite_float(quote.get(_PC['s9c'])) or 0.0
 today = now.date()
 def local(key):
  stamp = cp.finite_float(quote.get(key))
  moment = lambda: datetime.fromtimestamp(stamp + offset / 1000, timezone.utc).date()
  return cp.try_call(moment, None, (OverflowError, OSError, ValueError)) if stamp and stamp > 0 else None
 stamp, start, end = (local(k) for k in FIELDS.split(",")[:3])
 rolled = start and start > today and stamp and stamp <= today
 reported = stamp if stamp and (stamp < today or rolled) else None
 ahead = [d for d in (stamp, start) if d and d != reported and today <= d <= today + timedelta(HORIZON_DAYS)]
 estimated = int(quote.get(_PC['s9d']) is not False or start != end)
 return (min(ahead), estimated) if ahead else None, reported
def merge(own, other):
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
  comparable = currency and currency == quote.get(_PC['s9e']) and not symbol.endswith(".L")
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
 cache_dir = Path(root) / _PC['s5m']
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
    code = next((str(row[k]).strip() for k in gfs.CFG[_PC['s6j']] if row.get(k)), "")
    raw = next((row[k] for x in gfs._g["valuation"]["yield_pct"] for k in row if str(k).strip().startswith(x)), None)
    val = gfs._b(raw)
    if code and val is not None and 0 <= val <= 25:
     out[code + suffix] = round(val, 2)
  return out
 except Exception:
  return {}
def dividend_yields(root, now):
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
   if not rows:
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
def _next_weekday(d):
 while d.weekday() >= 5:
  d += timedelta(1)
 return d
def _step_quarter(anchor, today):
 est = anchor
 for _ in range(12):
  if est >= today:
   break
  est += timedelta(91)
 est = _next_weekday(est)
 return {"ed": est.isoformat(), "es": 1} if 0 <= (est - today).days <= HORIZON_DAYS else None
def _pit_est_dates(root, today, missing):
 out = {}
 if not missing:
  return out
 tw_deadlines = ((3, 31), (5, 15), (8, 14), (11, 14))
 for s in missing:
  if s.endswith((".TW", ".TWO")):
   nxt = next((d for y in (today.year, today.year + 1) for m, dy in tw_deadlines if (d := _next_weekday(date(y, m, dy))) >= today), None)
   if nxt:
    out[s] = {"ed": nxt.isoformat(), "es": 1}
 rem = [s for s in missing if s not in out and "." in s]
 if not rem:
  return out
 try:
  import global_universe as gu
  conn = gu.open_runtime_store(Path(root))
  if conn is not None:
   try:
    ph = ",".join("?" * len(rem))
    for sym, fd, pe in conn.execute(f"SELECT symbol, MAX(filed_date), MAX(period_end) FROM fundamentals_pit WHERE symbol IN ({ph}) GROUP BY symbol", rem):
     anc = _day(fd) or (_day(pe) + timedelta(45) if _day(pe) else None)
     if anc and (hit := _step_quarter(anc, today)):
      out[str(sym).upper()] = hit
   finally:
    gu.close_safely(conn)
 except Exception:
  pass
 return out
def _us_pit_est_dates(root, today, missing):
 r, out = Path(root), {}
 us = [s for s in missing or () if "." not in s]
 if not us:
  return out
 pit_dir, v3_dir = r.parent / "Cache/sec_pit", r / "data/cache/v3/companyfacts"
 tk_p = next((p for p in (r / "data/cache/sec_filings/company_tickers.json", r.parent / "Cache/sec_companyfacts/company_tickers.json") if p.is_file()), None)
 if not tk_p or not (pit_dir.is_dir() or v3_dir.is_dir()):
  return out
 ciks = {str(v.get("ticker") or "").upper(): int(v["cik_str"]) for v in (cp.safe_read_json(tk_p) or {}).values() if isinstance(v, dict) and v.get("cik_str")}
 asof = today.isoformat()
 for s in us:
  cik = ciks.get(s)
  if not cik:
   continue
  p_gz = pit_dir / f"CIK{cik:010d}.json.gz"
  doc = cp.safe_read_gzip_json(p_gz) if p_gz.is_file() else cp.safe_read_json(v3_dir / f"CIK{cik:010d}.json")
  if not isinstance(doc, dict):
   continue
  fds = sorted({d for row in (doc.get("i") or ()) if isinstance(row, list) and len(row) >= 2 and str(row[1]).startswith(("10-Q", "10-K", "20-F", "40-F")) and (d := _day(str(row[0])[:10])) and str(row[0])[:10] <= asof})
  if len(fds) < 2:
   fmap = (doc.get("facts") or {}).get("us-gaap") or {}
   fds = sorted({d for _, tag in cp.REVENUE_TAGS for u in ((fmap.get(tag) or {}).get("units") or {}).values() for r in u or () if isinstance(r, dict) and str(r.get("form") or "").startswith(("10-Q", "10-K")) and (d := _day(str(r.get("filed") or "")[:10])) and str(r.get("filed") or "")[:10] <= asof})
  if len(fds) >= 2 and 75 <= (fds[-1] - fds[-2]).days <= 115 and (hit := _step_quarter(fds[-1] + timedelta(91), today)):
   out[s] = hit
 return out
def _valid_ed(entry, today):
 d = _day(ed_s) if isinstance(entry, dict) and isinstance(ed_s := entry.get("ed"), str) and len(ed_s) == 10 else None
 return ed_s if d is not None and d.isoformat() == ed_s and 0 <= (d - today).days <= HORIZON_DAYS else None
def merge_pit_ed(yahoo_rows, pit_rows, today):
 if type(today) is not date:
  return {}
 out = {}
 for rows, force_est in ((yahoo_rows, False), (pit_rows, True)):
  if not isinstance(rows, dict):
   continue
  for key, _, entry in sorted(((str(sym).strip().upper(), sym, e) for sym, e in rows.items() if isinstance(sym, str)), key=lambda t: (t[0], t[1] != t[0], t[1])):
   if key and key not in out and (ed_s := _valid_ed(entry, today)) is not None:
    out[key] = {"ed": ed_s, "es": 1 if force_est else int(bool(entry.get("es", 0)))}
 return {k: out[k] for k in sorted(out)}
def fields(root, now):
 today, filed, yahoo = now.astimezone(timezone.utc).date(), last_reports(root), {}
 for symbol, row in _rows(_read(root, OUTPUT)).items():
  day, seen = _day(row[0]), _day(row[3])
  if day >= today and not _is_last_report(day, filed.get(symbol)):
   yahoo[symbol] = {"ed": row[0], "es": int(row[1] != 0 or (today - seen).days > UNSEEN_DAYS)}
 yahoo = merge_pit_ed(yahoo, {}, today)
 asked = names(root)[:MAX_NAMES]
 pit = {**_pit_est_dates(root, today, [s for s in asked if "." in s and s not in yahoo]), **_us_pit_est_dates(root, today, [s for s in asked if "." not in s and s not in yahoo])}
 return merge_pit_ed(yahoo, pit, today)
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
