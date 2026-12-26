#!/usr/bin/env python3
"""Health of the data sources for the card 系統狀態."""
import argparse
import json
import pathlib
import re
import sys
from collections import Counter, namedtuple
from datetime import datetime, timedelta, timezone

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import build_price_shards as prices
import core_primitives as cp
_PC=cp.py_cat()
import global_universe as store
import nonus_events
import source_silence
import revenue_consensus_quarterly as consensus
import v345_collect as collect

MAX_BYTES = 1500
SOON_DAYS = 30
LATE_SHARE = 0.02
FAIL_RUNS = 3
CLOCK_SKEW = timedelta(minutes=5)
CLOSE_GRACE = timedelta(hours=8)
TAIFEX_GRACE = timedelta(hours=16)
_CAT = cp.safe_read_json(pathlib.Path(__file__).resolve().parents[1] / "config/bottleneck-search-catalog-v1.json") or {}
_CFG = _CAT.get("source_health_cfg") or {}
CLOSED_SESSIONS = dict(_CFG.get("closed") or {"US": 0, "TAIWAN": 8, "KOREA": 5, "JAPAN": 5})
CLOSED_SESSIONS_DEFAULT = 3
RANK = {"ok": 0, "soon": 1, "stale": 2, "fail": 3}
MARKET_ZH = dict(_CAT.get(_PC['so4']) or {})
CACHE = "data/cache/"
TAIFEX_FILES = tuple(_CFG.get("taifex") or (CACHE + "taifex-options-eod-latest.json", "../local-observations/taifex/taifex-options-eod-latest.json"))


class Problem(Exception):
    pass


def _time(value, now):
    when = cp.parse_utc_iso(value)
    if when is None or when.tzinfo is None:
        raise ValueError("NO_TIME")
    if when > now + CLOCK_SKEW:
        raise Problem("fail", _PC['so5'], None)
    return when


def _file_time(path, now):
    return _time(cp.utc_iso(datetime.fromtimestamp(path.stat().st_mtime, timezone.utc)), now)


def _weekdays_after(day, end):
    return sum((day + timedelta(n)).weekday() < 5 for n in range(1, (end - day).days + 1))


def _newest_day(rows):
    days = Counter(map(cp.parse_iso_day, rows))
    return days.most_common(1)[0][0] if days else None


def _parts(shard):
    parts = {}
    for key, row in shard["rows"].items():
        parts.setdefault((shard["sources"][row[-1]]["id"], key.rpartition("|")[0]), []).append(row[2])
    return [day for rows in parts.values() if len(rows) * 50 >= len(shard["rows"]) and (day := _newest_day(rows))]


_HS_CACHE = None


def _rjson_cached(path):
    if _HS_CACHE is None:
        return cp.rjson(path)
    k = ("r", str(path))
    if k not in _HS_CACHE:
        _HS_CACHE[k] = cp.rjson(path)
    return _HS_CACHE[k]


def _shard(root, market):
    s = _rjson_cached(root / CACHE / "price_shards_latest.json")["shards"].get(market)
    return json.loads(s) if isinstance(s, str) else s


def _taiwan_days(root):
    k = ("tw", str(root))
    if _HS_CACHE is not None and k in _HS_CACHE:
        return _HS_CACHE[k]
    days, conn = _parts(_shard(root, "TAIWAN")), store.open_runtime_store(root)
    try:
        for symbol in ("2330.TW", "6488.TWO") if conn else ():
            days += cp.try_do(lambda: [cp.parse_iso_day(r[0]) for r in store.prices_asof(conn, symbol, "9999", 20)], [])
    finally:
        store.close_safely(conn)
    if _HS_CACHE is not None:
        _HS_CACHE[k] = days
    return days


def _on_time(payload, group, when, now):
    late = (payload.get("late") or {}).get(group)
    if not late:
        return when
    _, missed, total, newest = late
    hours = 48 if group == "us" else 36
    if newest and now - _time(newest, now) > timedelta(hours=hours):
        raise Problem("stale", f"逾 {hours} 小時沒更新", _time(newest, now))
    if missed > max(5, total * LATE_SHARE):
        raise Problem("stale", f"{missed} 檔逾期", when)
    return when


def cached(name, check=None, group="all"):
    def read(root, now):
        k = ("cache", str(root), name)
        if _HS_CACHE is not None and k in _HS_CACHE:
            doc = _HS_CACHE[k]
        else:
            doc = collect.load_fresh_cache(root, name, now, ignore_age=True, merge_shards=False)
            if _HS_CACHE is not None:
                _HS_CACHE[k] = doc
        if doc is None:
            _time(_rjson_cached(collect.cache_path(root, name))["collected_at"], now)
            raise ValueError("CHECKSUM")
        when = _time(doc["collected_at"], now)
        if check and (reason := check(doc["payload"], now)):
            raise Problem("fail", reason, when)
        return _on_time(doc["payload"], group, when, now)
    return read


def document(relative, check=None, key="generated_at"):
    def read(root, now):
        doc = cp.rjson(root / relative)
        when = _time(doc[key], now)
        if check and (reason := check(doc, now)):
            raise Problem("fail", reason, when)
        return when
    return read


def estimates(root, now):
    path = root / CACHE / "revenue_consensus_quarterly.json"
    rows, when = cp.rjson(path), _file_time(path, now)
    kept = (consensus.history_of(rows, s) for s in consensus.registry_symbols(root / "config/revenue-guidance-v1.json"))
    times = sorted(t for h in kept if h and (t := cp.parse_utc_iso(h[-1].get("captured_at"))))
    return min(when, times[len(times) // 2]) if times else when


def closes(*markets):
    def read(root, now):
        times = []
        for market in markets:
            shard, zh = _shard(root, market), MARKET_ZH[market]
            if not shard or not shard.get("rows"):
                raise Problem("fail", zh + "沒有資料", None)
            when, close = _time(shard["generated_at"], now), prices.CLOSE_UTC[market]
            due = prices.last_session(close, now - CLOSE_GRACE, market)
            days = _parts(shard)
            if prices.last_session(close, when, market) < due:
                raise Problem("stale", f"{zh}缺 {due:%m-%d} 收盤", when)
            if days and (_weekdays_after(day := min(days), due) > CLOSED_SESSIONS.get(market, CLOSED_SESSIONS_DEFAULT)
                         or market == "TAIWAN" and any(day < d <= due for d in _taiwan_days(root))):
                raise Problem("stale", f"{zh}停在 {day:%m-%d} 收盤", when)
            lists = [max((s["retrieved_at"] for s in shard["sources"] if s["id"] == feed), default=None)
                     for feed, (place, _) in prices.FEEDS.items() if place == market]
            if any(at is None or prices.last_session(close, _time(at, now), market) < due for at in lists):
                raise Problem("stale", f"{zh}缺 {due:%m-%d} 官方清單", when)
            times.append(when)
        return min(times)
    return read


def taifex(root, now):
    path = max((p for p in (root / f for f in TAIFEX_FILES) if p.is_file()), key=lambda p: p.stat().st_mtime, default=None)
    if path is None:
        raise FileNotFoundError(TAIFEX_FILES[0])
    when = _file_time(path, now)
    day = _newest_day(item.get("trade_date") for item in cp.rjson(path)["items"])
    if day is None:
        raise Problem("fail", "沒有資料", when)
    asof = now if now.weekday() < 5 else now.replace(hour=23, minute=59) - timedelta(now.weekday() - 4)
    due = prices.last_session(510, asof - TAIFEX_GRACE)
    days = cp.try_do(lambda: _taiwan_days(root)) or [due]
    if any(day < d <= due and (d < max(days) or len(set(days)) < 2) for d in days):
        raise Problem("stale", f"停在 {day:%m-%d}", when)
    return when


def notices(root, now):
    sources = cp.rjson(root / nonus_events.OUTPUT)["sources"].values()
    if any(s["status"] == "OFF" for s in sources):
        raise Problem("fail", _PC['so1'], None)
    if not all(s.get("at") for s in sources):
        raise Problem("fail", "從未成功", None)
    days = cp.try_do(lambda: _taiwan_days(root))

    def answered(s):
        at = _time(s["at"], now)
        if days and s.get("reason") == "TW_LIST_EMPTY" and not any(at.date() < day <= now.date() - timedelta(2) for day in days):
            return _time(s["tried"], now)
        return at
    return min(map(answered, sources))


def _option_chains(doc, now):
    us = doc["collection"]["chain_health"]["US"]
    if not doc["options"] or not us["read"] or us["healthy"] * 2 < us["read"]:
        return f"美股只讀到 {us['healthy']}/{us['read']}"


def _quotes(doc, now):
    done, total = doc["summary"]["quoted"], doc["summary"]["total_symbols"]
    ecb = cp.parse_iso_day(doc["fx"]["ecb_as_of"])
    if ecb is None or _weekdays_after(ecb, now.date()) > 4:
        return f"匯率停在 {ecb or '無日期'}"
    if done * 2 < total:
        return f"報價只有 {done}/{total}"


def _company_facts(payload, now):
    run = payload["last_run"]
    if run["failed"] > max(run["fetched"], 20):
        return f"{run['failed']} 家讀取失敗"


def _news_feeds(payload, now):
    if not any(feed.get("status") == "OK" for feed in payload["sources"].values()):
        return _PC['so0']


def _revenue_month(payload, now):
    today = (now + timedelta(hours=8)).date()
    due = today.replace(day=1) - timedelta(days=1)
    if today.day <= 20:
        due = due.replace(day=1) - timedelta(days=1)
    months = Counter(max(rows) for rows in payload["tw_months"].values() if rows)
    newest = months.most_common(1)[0][0] if months else "無月份"
    if newest < f"{due:%Y-%m}" or not months:
        return f"停在 {newest}"


def _holdings(doc, now):
    if doc["refresh_status"] != "COMPLETE":
        return "13F 不完整"
    period = cp.parse_iso_day((doc.get("filing") or {}).get("period"))
    if period and (now.date() - period).days > 150:
        return f"13F 停在 {period}"


def ratios(root, now):
    when, conn, off = document(CACHE + "active_pool.json")(root, now), store.open_runtime_store(root), []
    try:
        listings = cp.rjson(root / "config/option-adr-map-v1.json")["listings"] if conn else {}
        usd = {"USD": 1.0, **{c: rate for c, _, rate in (conn.execute(_PC['sog']) if conn else ())}}
        closes = lambda symbol: {day: price * scale * usd.get(base, 0) for day, price, ccy in conn.execute(
            _PC['soc'], (symbol,)) for base, scale in (store._norm_ccy(ccy),)}
        for home, listing in listings.items():
            share, adr = closes(home), closes(listing["adr"])
            steps = [adr[day] / (share[day] * listing["ratio"]) for day in sorted(share.keys() & adr.keys())[-3:] if share[day] and adr[day]]
            lim = float(listing.get("max_premium") or 1.35)
            if len(steps) >= 2 and (min(steps) > lim or max(steps) < 1 / lim):
                off.append(f"{listing['adr']} 換股比例可能已改：設定 {listing['ratio']:g}，市價看約 {listing['ratio'] * steps[-1]:.2g}")
    finally:
        store.close_safely(conn)
    if off:
        raise Problem("fail", off[0] + (f"，另 {len(off) - 1} 檔" if off[1:] else ""), when)
    return when


Check = namedtuple("Check", _PC['snz'])
_SUB = {"quotes": _quotes, "option_chains": _option_chains, "company_facts": _company_facts, "revenue_month": _revenue_month, "news_feeds": _news_feeds, "holdings": _holdings}
_READERS = {
    "closes": lambda a: closes(*a),
    "cached": lambda a: cached(a[0], _SUB.get(a[1]), a[2]),
    "doc": lambda a: document(a[0], _SUB.get(a[1])),
    "taifex": lambda _: taifex,
    "estimates": lambda _: estimates,
    "notices": lambda _: notices,
    "ratios": lambda _: ratios,
}
CHECKS = tuple(Check(c["s"], c["p"], tuple(c["l"]), _READERS[c["r"]](c.get("a")), c["h"], c["sc"]) for c in _CAT.get(_PC['sob']) or ())
RIGHTS = {k: tuple(v) for k, v in (_CAT.get(_PC['sod']) or {}).items()}
REVIEWS = dict(_CFG.get("reviews") or {})


def run_lines(root, now):
    found = {}
    path = root / _PC['slp']
    for line in cp.try_do(lambda: path.read_text("utf-8", errors="replace"), "", OSError).splitlines():
        when, phase, status, code = (line.split("\t") + ["", "", "", ""])[:4]
        if phase == "collector":
            name, _, code = code.partition(":")
        elif phase == "step":
            name, (status, _, code) = status, code.partition(":")
        elif phase == "pool":
            name, code = phase, code.removeprefix("pre:")
        else:
            continue
        when = cp.parse_utc_iso(when)
        if when and when <= now + CLOCK_SKEW:
            found.setdefault(name, []).append((when, status, code))
    return found


def _why(status, code):
    text = f"{status}:{code}"
    if "RIGHTS" in text:
        return _PC['so1']
    if http := re.search(_PC['so6'], text):
        return "HTTP " + http[1]
    if re.search(_PC['so2'], text):
        return "逾時"
    if re.search(_PC['so3'], text):
        return "連線失敗"
    return "沒有完成"


def _judge(check, root, now, lines):
    status = reason = when = None
    try:
        when = check.read(root, now)
    except Problem as problem:
        status, reason, when = problem.args
    except FileNotFoundError:
        status, reason = "fail", "從未成功"
    except Exception:
        status, reason = "fail", _PC['so9']
    since = [line for name in check.logs for line in lines.get(name, ()) if when is None or line[0] > when]
    failed = sorted(line for line in since if "FAILED" in line[1] or "RIGHTS" in line[1])
    runs = len({f"{line[0]:%Y-%m-%dT%H}" for line in failed})
    if status is None and check.hours and now - when > timedelta(hours=check.hours):
        status, reason = "stale", f"逾 {check.hours} 小時沒更新"
    if failed and (status == "stale" or reason == "從未成功"):
        return "fail", when, f"{reason}，失敗 {runs} 次（{_why(*failed[-1][1:])}）"
    if status is None and runs >= FAIL_RUNS:
        return "fail", when, f"連續失敗 {runs} 次（{_why(*failed[-1][1:])}）"
    if status == "stale" and any(line[1].startswith("SKIPPED_DEADLINE") for line in since):
        reason += "，主機忙"
    if status is None and failed:
        return "ok", when, f"最近失敗 {runs} 次（{_why(*failed[-1][1:])}），沿用上一版"
    return status or "ok", when, reason or ""


def expiries(root, today):
    found, best_days = {}, {}
    for line in collect.expiry_lines(root, today, SOON_DAYS):
        if bad := re.fullmatch(_PC['soa'], line):
            left_i, rows = -999999, [("file:" + bad[1], "fail", _PC['soe'])]
        else:
            day, left, names = re.fullmatch(_PC['sof'], line).groups()
            left_i = int(left)
            status, word = ("fail", "已於") if left_i < 0 else ("soon", "將於")
            rows = [(name, status, f"使用權{word} {day} 到期" if name in RIGHTS else f"{REVIEWS.get(name) or name + ' 併購資料'}{word} {day} 到期")
                    for name in names.split()]
        for name, status, reason in rows:
            for source in RIGHTS.get(name, ("人工資料",)):
                if source not in found or (RANK[status], -left_i) > (RANK[found[source][0]], -best_days[source]):
                    found[source], best_days[source] = (status, reason), left_i
    return found


def computer(root, now):
    import retention, shutil, state_backup
    free = shutil.disk_usage(root).free
    if free < retention.LOW_DISK_BYTES:
        return "fail", now, f"磁碟只剩 {free >> 30} GB"
    found = state_backup.archives(pathlib.Path(state_backup.load_config(root)["target"]), now)
    when = datetime.strptime(found[0].name[6:21], "%Y%m%dT%H%M%S").replace(tzinfo=timezone.utc) if found else None
    return ("ok", when, "") if when and now - when < timedelta(3) else ("fail", when, _PC['so7'])


def quiet(root, now):
    found, rows = {}, {}
    asked = max((v[2] for v in source_silence._state(root).values()), default="")
    for key, (what, day) in source_silence.silent(root, min(now, cp.parse_utc_iso(asked + "T23:59:59Z") or now)).items():
        source, _, feed = key.partition("/")
        found.setdefault(source, []).append((what == "nothing new", day, feed))
    for source, feeds in found.items():
        old, day, feed = min(feeds)
        others = f"等 {len(feeds)} 個來源" if len(feeds) > 1 else ""
        when = cp.try_do(lambda: _time(day + "T00:00:00Z", now), now, Exception)
        rows[source] = "stale", f"{day[5:]} 起沒有{'新資料' if old else '回應'}：{feed} {others}".strip(), when
    return rows


def hs(root, now):
    global _HS_CACHE
    root = pathlib.Path(root)
    prev, _HS_CACHE = _HS_CACHE, {}
    try:
        lines, worst = run_lines(root, now), {}
        for check in CHECKS:
            status, when, reason = _judge(check, root, now, lines)
            if reason and check.part != check.source and not reason.startswith(tuple(MARKET_ZH.values())):
                reason = f"{check.part}：{reason}"
            key = -RANK[status], not reason, when or datetime.min.replace(tzinfo=timezone.utc)
            if check.source not in worst or key < worst[check.source][0]:
                worst[check.source] = key, status, when, reason
        if __import__("state_backup").is_production(root):
            worst["主機"] = None, *cp.try_do(lambda: computer(root, now), ("fail", None, _PC['so9']), Exception)
        ends = cp.try_do(lambda: expiries(root, now.date()), {}, Exception)
        silent = cp.try_do(lambda: quiet(root, now), {}, Exception)
    finally:
        _HS_CACHE = prev
    rows = []
    for source, (_, status, when, reason) in worst.items():
        for found in (ends, silent):
            if source in found and RANK[found[source][0]] > RANK[status]:
                status, reason, *day = found[source]
                when = day[0] if day else when
        rows.append([source, status, when and f"{when:%Y-%m-%dT%H:%MZ}", reason])
    for limit in (40, 24, 16, 10, 0):
        short = [row[:3] + ([row[3][:limit]] if row[3][:limit] else []) for row in rows]
        if len(cp.compact_json(short).encode()) <= MAX_BYTES:
            break
    return short


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=pathlib.Path, default=pathlib.Path(__file__).resolve().parents[1])
    parser.add_argument("--at", type=cp.parse_utc_iso, help=_PC['so8'])
    args = parser.parse_args()
    sys.stdout.reconfigure(encoding="utf-8")
    for row in hs(args.root, args.at or cp.utc_now()):
        print("\t".join(str(cell) for cell in row))


if __name__ == "__main__":
    main()
