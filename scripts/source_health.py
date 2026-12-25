#!/usr/bin/env python3
"""Health of the data sources, one row per source a shareholder knows, for the card 系統狀態.

hs(root, now) -> [[source, status, last success or None, reason], ...]; the reason is left out when there is none.
status: ok | soon (a right or review ends within SOON_DAYS) | stale (late, no failure on record) | fail
Evidence: the time stamps inside the cache files, the pool/step/collector lines of run.log, and the expiry dates in config.
"""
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
import global_universe as store
import nonus_events
import source_silence
import revenue_consensus_quarterly as consensus
import v345_collect as collect

MAX_BYTES = 1500
SOON_DAYS = 30
LATE_SHARE = 0.02  # of the items of a rotating job; a few listings never answer again. Its rows wait 36 hours: a day off is no fault
FAIL_RUNS = 3  # this many failed hourly runs in a row are a failure even while the last data is still in date
CLOCK_SKEW = timedelta(minutes=5)
CLOSE_GRACE = timedelta(hours=8)  # one publication round to fetch a new close
TAIFEX_GRACE = timedelta(hours=16)  # the file of day D appears overnight; its task runs at 07:30 Taipei on D+1
# Weekday sessions a market can be closed in a row; only the US calendar is known exactly.
CLOSED_SESSIONS = {"US": 0, "TAIWAN": 8, "KOREA": 5, "JAPAN": 5}
CLOSED_SESSIONS_DEFAULT = 3
RANK = {"ok": 0, "soon": 1, "stale": 2, "fail": 3}
MARKET_ZH = {"US": "美股", "TAIWAN": "台股", "JAPAN": "日股", "KOREA": "韓股", "HK": "港股",
             "SWEDEN": "瑞典", "EUROPE": "歐股", "UK": "英股", "CANADA": "加股"}
CACHE = "data/cache/"
TAIFEX_FILES = CACHE + "taifex-options-eod-latest.json", "../local-observations/taifex/taifex-options-eod-latest.json"


class Problem(Exception):
    """A readable file with bad content: Problem(status, reason, time of the last success)."""


def _time(value, now):
    when = cp.parse_utc_iso(value)
    if when is None or when.tzinfo is None:
        raise ValueError("NO_TIME")
    if when > now + CLOCK_SKEW:
        raise Problem("fail", "時間異常（晚於現在）", None)
    return when


def _file_time(path, now):
    return _time(cp.utc_iso(datetime.fromtimestamp(path.stat().st_mtime, timezone.utc)), now)


def _weekdays_after(day, end):
    return sum((day + timedelta(n)).weekday() < 5 for n in range(1, (end - day).days + 1))


def _newest_day(rows):
    """The date most rows carry, None when most have none; a few thinly traded names do not count."""
    days = Counter(map(cp.parse_iso_day, rows))
    return days.most_common(1)[0][0] if days else None


def _parts(shard):
    """The newest day of every source and exchange with 2 % of the rows or more: the biggest one must not speak for the others."""
    parts = {}
    for key, row in shard["rows"].items():
        parts.setdefault((shard["sources"][row[-1]]["id"], key.rpartition("|")[0]), []).append(row[2])
    return [day for rows in parts.values() if len(rows) * 50 >= len(shard["rows"]) and (day := _newest_day(rows))]


def _shard(root, market):
    shard = cp.rjson(root / CACHE / "price_shards_latest.json")["shards"].get(market)
    return json.loads(shard) if isinstance(shard, str) else shard


def _taiwan_days(root):
    """The last days on which Taiwan traded, from its closes in the price list and in the price database; so no holiday table is needed."""
    days, conn = _parts(_shard(root, "TAIWAN")), store.open_runtime_store(root)
    try:
        for symbol in ("2330.TW", "6488.TWO") if conn else ():
            days += cp.try_do(lambda: [cp.parse_iso_day(r[0]) for r in store.prices_asof(conn, symbol, "9999", 20)], [])
    finally:
        store.close_safely(conn)
    return days


# Readers: the time of the last success, or Problem.
def _on_time(payload, group, when, now):
    """The file of a rotating job is new after every run, also when a group of its items got no turn. So the newest item
    must be new, and items that missed two full days make it late (one day is the normal catch-up after a day off)."""
    late = (payload.get("late") or {}).get(group)
    if not late:
        return when
    _, missed, total, newest = late
    hours = 48 if group == "us" else 36  # the US lines of a day are done early in that day
    if newest and now - _time(newest, now) > timedelta(hours=hours):
        raise Problem("stale", f"逾 {hours} 小時沒更新", _time(newest, now))
    if missed > max(5, total * LATE_SHARE):
        raise Problem("stale", f"{missed} 檔逾期", when)
    return when


def cached(name, check=None, group="all"):
    """A collector cache of v345_collect; its loader verifies the checksum."""
    def read(root, now):
        path = collect.cache_path(root, name)
        doc = collect.load_fresh_cache(root, name, now, ignore_age=True, merge_shards=False)
        if doc is None:
            _time(cp.rjson(path)["collected_at"], now)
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


def file_time(relative):
    def read(root, now):
        cp.rjson(root / relative)
        return _file_time(root / relative, now)
    return read


def estimates(root, now):
    """The middle one of the captures: one answer makes the file new, also when Yahoo refused all the others."""
    path = root / CACHE / "revenue_consensus_quarterly.json"
    rows, when = cp.rjson(path), _file_time(path, now)
    kept = (consensus.history_of(rows, s) for s in consensus.registry_symbols(root / "config/revenue-guidance-v1.json"))
    times = sorted(t for h in kept if h and (t := cp.parse_utc_iso(h[-1].get("captured_at"))))
    return min(when, times[len(times) // 2]) if times else when


def closes(*markets):
    """Late only when the exchange has closed since the last fetch, so weekends and holidays stay ok."""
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
            # Yahoo or old rows stand in for an official list that is out, so only its own last answer can show it.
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
    asof = now if now.weekday() < 5 else now.replace(hour=23, minute=59) - timedelta(now.weekday() - 4)  # the file of a Friday may come on Monday
    due = prices.last_session(510, asof - TAIFEX_GRACE)
    days = cp.try_do(lambda: _taiwan_days(root)) or [due]
    if any(day < d <= due and (d < max(days) or len(set(days)) < 2) for d in days):  # nor before a holiday is over: the next day of trading must have come
        raise Problem("stale", f"停在 {day:%m-%d}", when)
    return when


def notices(root, now):
    """The source that has waited longest speaks: the file itself is new after every run, also after a failed one."""
    sources = cp.rjson(root / nonus_events.OUTPUT)["sources"].values()
    if any(s["status"] == "OFF" for s in sources):
        raise Problem("fail", "使用權過期", None)
    if not all(s.get("at") for s in sources):
        raise Problem("fail", "從未成功", None)
    days = cp.try_do(lambda: _taiwan_days(root))

    def answered(s):
        """The Taiwan lists hold the announcements of the day before. Empty is an answer after a closed day, not after a day of trading."""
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
    if ecb is None or _weekdays_after(ecb, now.date()) > 4:  # Easter: Friday and Monday closed
        return f"匯率停在 {ecb or '無日期'}"
    if done * 2 < total:
        return f"報價只有 {done}/{total}"


def _company_facts(payload, now):
    run = payload["last_run"]
    if run["failed"] > max(run["fetched"], 20):  # about 12 filers fail for good
        return f"{run['failed']} 家讀取失敗"


def _news_feeds(payload, now):
    if not any(feed.get("status") == "OK" for feed in payload["sources"].values()):
        return "所有新聞來源都失敗"


def _revenue_month(payload, now):
    """The exchanges list the revenue of month M about the 17th of month M+1."""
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
    if period and (now.date() - period).days > 150:  # the next quarter is due after 141 days at most
        return f"13F 停在 {period}"


def ratios(root, now):
    """A company that changes how many shares one ADR stands for makes its market value and score wrong by that factor. No source we
    read announces it, but the two prices do: no premium is as large as the smallest step, one ADR for two."""
    when, conn, off = document(CACHE + "active_pool.json")(root, now), store.open_runtime_store(root), []
    try:
        listings = cp.rjson(root / "config/option-adr-map-v1.json")["listings"] if conn else {}
        usd = {"USD": 1.0, **{c: rate for c, _, rate in (conn.execute("SELECT ccy,MAX(rate_date),usd_per_unit FROM fx_daily GROUP BY ccy") if conn else ())}}
        closes = lambda symbol: {day: price * scale * usd.get(base, 0) for day, price, ccy in conn.execute(
            "SELECT trade_date,close,ccy FROM prices_daily WHERE symbol=? AND close>0 ORDER BY trade_date DESC LIMIT 60", (symbol,)) for base, scale in (store._norm_ccy(ccy),)}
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


# logs = names in the run.log lines "collector", "pool" and "step"; hours = None: the reader decides by market session.
Check = namedtuple("Check", "source part logs read hours schedule")
CHECKS = (
    Check("美股股價", "收盤價", ("price_shards",), closes("US"), None, "紐約收盤後 8 小時內"),
    Check("美股股價", "歷史股價", ("universe_prices",), cached("universe_prices", group="us"), 36, "每小時一批"),
    Check("台股股價", "收盤價", ("price_shards",), closes("TAIWAN"), None, "台北收盤後 8 小時內"),
    Check("其他市場股價", "收盤價", ("price_shards",), closes("JAPAN", "KOREA", "HK", "SWEDEN", "EUROPE", "UK", "CANADA"),
          None, "當地收盤後 8 小時內"),
    Check("其他市場股價", "歷史股價", ("universe_prices",), cached("universe_prices", group="foreign"), 36, "每小時一批"),
    Check("匯率", "匯率與報價", ("prices_fx",), document(CACHE + "prices/latest.json", _quotes), 24, "每 6 小時"),
    Check("期權", "美股與瑞典期權", ("options",),
          document("data/v342-options/market_quotes_options.json", _option_chains), 12, "每次發布前，一天 3 次"),
    Check("期權", "台灣期權", ("taifex_eod",), taifex, None, "交易日隔天早上 07:30"),
    Check("SEC 申報", "財報數字", ("sec_companyfacts",), cached("sec_companyfacts", _company_facts), 36, "每小時一批"),
    Check("SEC 申報", "公告與增資", ("sec_filings",), cached("sec_filings"), 24, "每 4 小時"),
    Check("SEC 申報", "公司名單", ("sec_universe",), cached("sec_universe"), 72, "主機有空時，至少 3 天一次"),
    Check("台股月營收", "月營收", ("nonus_revenue",), cached("nonus_revenue", _revenue_month), 24, "每 8 小時"),
    Check("海外財報", "海外財報", ("nonsec_fundamentals",), cached("nonsec_fundamentals"), 36, "每小時一批"),
    Check("分析師預估", "分析師預估", ("consensus",), estimates, 48, "每 12 小時"),
    Check("分析師預估", "財報日期", ("earnings",), document(CACHE + "earnings_dates_latest.json"), 48, "每天"),
    Check("SEC 申報", "公司資料", ("company_profile",), document(CACHE + "company_profile_latest.json"), 48, "每天"),
    Check("新聞與公告", "新聞", ("news_radar",), cached("news_radar", _news_feeds), 12, "每小時"),
    Check("新聞與公告", "交易所公告", ("public_events",), cached("public_events"), 24, "每 6 小時"),
    Check("新聞與公告", "海外公告", ("nonus_events",), notices, 48, "台灣每 6 小時，韓國與荷蘭每天"),
    Check("新聞與公告", "台股警示", ("tw_regulatory",), cached("tw_regulatory"), 24, "每 6 小時"),
    Check("產業與總經", "產業與總經", ("macro_industry",), cached("macro_industry"), 24, "每 8 小時"),
    Check("機構持股", "機構持股", ("leopold_13f",), document(CACHE + "leopold_13f_t10_latest.json", _holdings), 48, "每 20 小時"),
    Check("公司名稱", "中文名稱", ("zh_names",), cached("zh_names"), 120, "每 2 天"),
    Check("公司名稱", "代號清單", ("identity_shards",), cached("identity_shards"), 72, "每天"),
    Check("選股計算", "選股計算", ("pool",), document(CACHE + "active_pool.json"), 8, "每小時"),
    Check("人工資料", "ADR", (), ratios, None, "每次發布前比對兩邊股價"),  # its own row: a review that ended must not hide a pool that stands still
)
# Which sources stop when a right in config runs out. "file:" covers a catalogue that cannot be read.
RIGHTS = {
    "yahoo_finance_daily_quotes": ("美股股價", "其他市場股價"),
    "yahoo_finance_daily_prices": ("美股股價", "其他市場股價"),
    "eu_ecb_fx_reference": ("匯率",),
    "frankfurter_ecb_fx": ("匯率",),
    "yahoo_finance_option_chain": ("期權",),
    "nasdaq_public_option_chain": ("期權",),
    "nasdaq_nordic_option_chain": ("期權",),
    "asx_markitdigital_options": ("期權",),
    "taifex_openapi_eod": ("期權",),
    "yahoo_finance_earnings_trend": ("分析師預估",),
    "yahoo_finance_fundamentals_timeseries": ("海外財報",),
    "fss_dart_public_filings": ("海外財報",),
    "fsa_edinet_public_filings": ("海外財報",),
    "twse_openapi_public": ("台股月營收", "台股股價"),
    "tpex_openapi_public": ("台股月營收", "台股股價"),
    "wikidata_zh_labels": ("公司名稱",),
    "bls_public_data_ppi": ("產業與總經",),
    "afm_public_register": ("新聞與公告",),
    "file:public-options-provider-candidates.json": ("期權",),
    "file:public-prices-provider-candidates.json": ("美股股價", "其他市場股價"),
    "file:public-data-provider-rights-v1.json": ("台股月營收", "海外財報", "分析師預估"),
    "file:corporate-actions-v1.json": ("人工資料",),
    "file:supply-chain-lead-graph-v1.json": ("人工資料",),
    "file:bottleneck-search-catalog-v1.json": ("人工資料",),
}


REVIEWS = {"supply_chain_links": "供應鏈連結複查", "bottleneck_leaders": "瓶頸主題名單複查"}


def run_lines(root, now):
    """{log name: [(time, status, code), ...]} from the run.log lines pool, step and collector, oldest first."""
    found = {}
    path = root / "data/v342-publication/run.log"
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
        return "使用權過期"
    if http := re.search(r"HTTP\D{0,8}(\d{3})", text):
        return "HTTP " + http[1]
    if re.search(r"(?i)timeout|\b124\b|TASK_LIMIT", text):
        return "逾時"
    if re.search(r"(?i)URLError|Connection|gaierror|SSL|RemoteDisconnected", text):
        return "連線失敗"
    return "沒有完成"


def _judge(check, root, now, lines):
    """(status, last success or None, reason) of one check."""
    status = reason = when = None
    try:
        when = check.read(root, now)
    except Problem as problem:
        status, reason, when = problem.args
    except FileNotFoundError:
        status, reason = "fail", "從未成功"
    except Exception:  # any bad file is a failure of that source, never of the seal
        status, reason = "fail", "檔案讀不到"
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
    """{source: (status, reason)} from the EXPIRES lines that run.log gets too."""
    found, best_days = {}, {}
    for line in collect.expiry_lines(root, today, SOON_DAYS):
        if bad := re.fullmatch(r"EXPIRES unreadable (\S+)", line):
            left_i, rows = -999999, [("file:" + bad[1], "fail", "設定檔讀不到")]
        else:
            day, left, names = re.fullmatch(r"EXPIRES (\S+):d=(-?\d+):n=\d+ (.*)", line).groups()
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
    """(status, time, reason) of the PC. Other programs can fill its disk: the daily cleaning finds little to delete then, and
    at 0 bytes every job stops. Without the second drive the backup is only skipped."""
    import retention, shutil, state_backup
    free = shutil.disk_usage(root).free
    if free < retention.LOW_DISK_BYTES:
        return "fail", now, f"磁碟只剩 {free >> 30} GB"
    found = state_backup.archives(pathlib.Path(state_backup.load_config(root)["target"]), now)
    when = datetime.strptime(found[0].name[6:21], "%Y%m%dT%H%M%S").replace(tzinfo=timezone.utc) if found else None
    return ("ok", when, "") if when and now - when < timedelta(3) else ("fail", when, "超過 3 天沒有備份")


def quiet(root, now):
    """{source: (status, reason)} of the feeds that stopped or send the same old thing, also when the job itself is fine."""
    found, rows = {}, {}
    asked = max((v[2] for v in source_silence._state(root).values()), default="")  # while the PC was off nobody asked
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
    """The rows for the seal, at most MAX_BYTES as compact UTF-8 JSON. The worst part of a source speaks for it."""
    root = pathlib.Path(root)
    lines, worst = run_lines(root, now), {}
    for check in CHECKS:
        status, when, reason = _judge(check, root, now, lines)
        if reason and check.part != check.source and not reason.startswith(tuple(MARKET_ZH.values())):
            reason = f"{check.part}：{reason}"
        # equal status: the row with a reason, then the oldest success
        key = -RANK[status], not reason, when or datetime.min.replace(tzinfo=timezone.utc)
        if check.source not in worst or key < worst[check.source][0]:
            worst[check.source] = key, status, when, reason
    if __import__("state_backup").is_production(root):  # the cloud standby has no second drive
        worst["主機"] = None, *cp.try_do(lambda: computer(root, now), ("fail", None, "檔案讀不到"), Exception)
    ends = cp.try_do(lambda: expiries(root, now.date()), {}, Exception)
    silent = cp.try_do(lambda: quiet(root, now), {}, Exception)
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
    parser.add_argument("--at", type=cp.parse_utc_iso, help="judge the files as of this UTC time")
    args = parser.parse_args()
    sys.stdout.reconfigure(encoding="utf-8")
    for row in hs(args.root, args.at or cp.utc_now()):
        print("\t".join(str(cell) for cell in row))


if __name__ == "__main__":
    main()
