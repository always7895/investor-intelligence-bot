"""Owner N8: scripts/source_health.py, the health rows of the card 系統狀態."""
import hashlib
import json
import os
import random
import re
import sys
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

import pytest

REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO / "scripts"))
import source_health as health
import v345_collect as collect

NOW = datetime(2026, 12, 23, 9, 6, tzinfo=timezone.utc)  # Wednesday, the 17:00 Taipei edition
STAMPED = {
    "universe_prices": {}, "sec_filings": {}, "sec_universe": {}, "nonsec_fundamentals": {}, "public_events": {},
    "tw_regulatory": {}, "macro_industry": {}, "zh_names": {}, "identity_shards": {},
    "sec_companyfacts": {"last_run": {"failed": 0, "fetched": 250}},
    "news_radar": {"sources": {"cnbc": {"status": "OK"}, "google_news": {"status": "OFF"}}},
    "nonus_revenue": {"tw_months": {"2330.TW": {"2026-11": {}}}},
}


def iso(when):
    return f"{when:%Y-%m-%dT%H:%M:%SZ}"


def write(root, relative, doc):
    path = root / relative
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(doc, ensure_ascii=False), "utf-8")
    return path


def stamped(root, name, when, payload=None):
    payload = STAMPED[name] if payload is None else payload
    return write(root, f"data/cache/{name}/latest.json", {
        "schema": "V345_OFFSLOT_CACHE_V1", "collector": name, "collected_at": iso(when), "max_age_hours": 24.0,
        "payload": payload, "payload_sha256": hashlib.sha256(collect._canon_bytes(payload)).hexdigest()})


def shards(root, when, day, **changed):
    rows = {market: (when, day) for market in health.MARKET_ZH}
    rows.update(changed)
    lists = lambda market: [feed for feed, (place, _) in health.prices.FEEDS.items() if place == market] or ["yahoo-daily-close"]
    write(root, "data/cache/price_shards_latest.json", {"shards": {
        market: json.dumps({"generated_at": iso(at), "sources": [{"id": feed, "retrieved_at": iso(at)} for feed in lists(market)], "rows": {"A": [1.0, None, close and str(close), 0]}})
        for market, (at, close) in rows.items()}})


def runtime(root, now=NOW, ago=1.0):
    """A runtime in which every source succeeded `ago` hours before `now`; the last session was the day before."""
    when, day = now - timedelta(hours=ago), now.date() - timedelta(days=1)
    for name in STAMPED:
        stamped(root, name, when)
    shards(root, when, day)
    write(root, "data/cache/prices/latest.json", {"generated_at": iso(when), "fx": {"ecb_as_of": str(day)},
                                                  "summary": {"quoted": 342, "total_symbols": 343}})
    write(root, "data/v342-options/market_quotes_options.json", {
        "generated_at": iso(when), "options": {"MU": {}},
        "collection": {"chain_health": {"US": {"read": 512, "healthy": 453}}}})
    write(root, "data/cache/leopold_13f_t10_latest.json", {"generated_at": iso(when), "refresh_status": "COMPLETE"})
    write(root, "data/cache/active_pool.json", {"generated_at": iso(when)})
    write(root, "data/cache/nonus_events_latest.json", {"generated_at": iso(now), "sources": {"TWSE": {"status": "OK", "at": iso(when)}}})
    for name in ("earnings_dates", "company_profile"):
        write(root, f"data/cache/{name}_latest.json", {"generated_at": iso(when)})
    for path in (write(root, "data/cache/taifex-options-eod-latest.json", {"items": [{"trade_date": str(day)}]}),
                 write(root, "data/cache/revenue_consensus_quarterly.json", {})):
        os.utime(path, (when.timestamp(), when.timestamp()))
    return root


def log(root, *lines):
    path = root / "data/v342-publication/run.log"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("".join("\t".join([iso(at), *rest]) + "\n" for at, *rest in lines), "utf-8")


def row(root, source, now=NOW):
    return {r[0]: r[1:] for r in health.hs(root, now)}[source]


def test_all_sources_ok(tmp_path):
    rows = health.hs(runtime(tmp_path), NOW)
    assert [r[1:] for r in rows] == [["ok", "2026-12-23T08:06Z"]] * len(rows) and len(rows) <= 15


def test_empty_runtime_every_source_never_ran(tmp_path):
    rows = health.hs(tmp_path, NOW)
    assert {tuple(r[1:3]) for r in rows} == {("fail", None)} and all("從未成功" in r[3] for r in rows)


@pytest.mark.parametrize("name,source", [(n, c.source) for c in health.CHECKS for n in c.logs if n in STAMPED])
def test_unreadable_changed_or_future_file_is_a_failure(tmp_path, name, source):
    path = runtime(tmp_path) / f"data/cache/{name}/latest.json"
    good = path.read_text("utf-8")
    log(tmp_path, *((NOW - timedelta(hours=h), "collector", "FAILED", name) for h in range(1, 6)))  # must not hide the reason
    for bad in ("\0" * 200, good[:-40], good.replace('"payload_sha256": "', '"payload_sha256": "0')):
        path.write_text(bad, "utf-8")
        assert row(tmp_path, source)[0] == "fail" and "檔案讀不到" in row(tmp_path, source)[2]
    stamped(tmp_path, name, NOW + timedelta(hours=1))
    assert row(tmp_path, source)[:2] == ["fail", None] and "時間異常" in row(tmp_path, source)[2]


def test_each_age_limit_is_exact(tmp_path):
    """Just inside and just beyond every hour limit, and random ages; a failure since then turns late into fail."""
    checks = [c for c in health.CHECKS if c.hours]
    edges = [hours + step for hours in sorted({c.hours for c in checks}) for step in (-0.02, 0.02)]
    for ago in edges + [random.Random(195).uniform(0.1, 130)]:
        runtime(tmp_path, ago=ago)
        for check in checks:
            assert health._judge(check, tmp_path, NOW, {})[0] == ("stale" if ago > check.hours else "ok"), (check, ago)
            lines = {check.logs[0]: [(NOW - timedelta(minutes=5), "FAILED", "HTTP_403")]}
            status, _, reason = health._judge(check, tmp_path, NOW, lines)
            assert status == ("fail" if ago > check.hours else "ok") and "HTTP 403" in reason


def test_failures_since_the_last_success_count_and_older_ones_do_not(tmp_path):
    runtime(tmp_path, ago=5)
    failed = [(NOW - timedelta(hours=h), "collector", "FAILED", "sec_filings:TimeoutExpired") for h in (9, 8, 7, 6, 4, 3)]
    log(tmp_path, *failed)
    assert row(tmp_path, "SEC 申報")[::2] == ["ok", "公告與增資：最近失敗 2 次（逾時），沿用上一版"]
    log(tmp_path, *failed, (NOW - timedelta(hours=2), "collector", "FAILED", "sec_filings:TimeoutExpired"))
    assert row(tmp_path, "SEC 申報")[::2] == ["fail", "公告與增資：連續失敗 3 次（逾時）"]
    assert row(tmp_path, "台股月營收")[0] == "ok"


def test_pool_lines_of_one_run_count_once(tmp_path):
    runtime(tmp_path, ago=4)
    base = NOW.replace(minute=0)
    log(tmp_path, *((base - timedelta(hours=h) + timedelta(minutes=m), "pool", "FAILED", code)
                    for h in (2, 1) for m, code in ((30, "pre:124"), (57, "124"))))
    assert row(tmp_path, "選股計算")[::2] == ["ok", "最近失敗 2 次（逾時），沿用上一版"]
    log(tmp_path, *((base - timedelta(hours=h), "pool", "FAILED", "124") for h in (3, 2, 1)))
    assert row(tmp_path, "選股計算")[0] == "fail"


def test_closed_market_is_not_late(tmp_path):
    friday = datetime(2026, 12, 18, 22, 0, tzinfo=timezone.utc)
    shards(tmp_path, friday, friday.date())
    for hours in range(0, 55):  # until Monday 04:00Z: no market has had a new close for CLOSE_GRACE
        assert health.closes(*health.MARKET_ZH)(tmp_path, friday + timedelta(hours=hours)) == friday
    # Christmas: New York is closed on Friday 2026-12-25; Monday's close is due on Tuesday 05:30Z
    christmas = datetime(2026, 12, 24, 22, 0, tzinfo=timezone.utc)
    shards(tmp_path, christmas, date(2026, 12, 24))
    assert health.closes("US")(tmp_path, datetime(2026, 12, 29, 5, 0, tzinfo=timezone.utc))
    with pytest.raises(health.Problem) as late:
        health.closes("US")(tmp_path, datetime(2026, 12, 29, 6, 0, tzinfo=timezone.utc))
    assert late.value.args == ("stale", "美股缺 12-28 收盤", christmas)


@pytest.mark.parametrize("market,day,status", [("US", "2026-12-21", "stale"), ("CANADA", "2026-12-17", "ok"),
                                               ("CANADA", "2026-12-16", "stale"), ("TAIWAN", "2026-12-10", "ok"),
                                               ("TAIWAN", "2026-12-09", "stale"), ("SWEDEN", None, "ok")])
def test_feed_that_repeats_an_old_day_is_late_after_the_longest_closure(tmp_path, market, day, status):
    fetched = NOW - timedelta(hours=1)
    shards(tmp_path, fetched, "2026-12-22", **{market: (fetched, day)})
    check = next(c for c in health.CHECKS if c.part == "收盤價" and c.source == {
        "US": "美股股價", "TAIWAN": "台股股價"}.get(market, "其他市場股價"))
    assert health._judge(check, tmp_path, NOW, {})[0] == status


def test_taiwan_options_follow_the_taiwan_exchange(tmp_path):
    runtime(tmp_path, ago=10)
    file = write(tmp_path, "data/cache/taifex-options-eod-latest.json", {"items": [{"trade_date": "2026-12-21"}]})
    os.utime(file, (NOW.timestamp() - 36000,) * 2)
    assert row(tmp_path, "期權")[::2] == ["stale", "台灣期權：停在 12-21"]
    assert row(tmp_path, "期權", NOW.replace(hour=0, minute=20))[0] == "ok"  # the file of 12-22 is due at 00:30Z
    shards(tmp_path, NOW, "2026-12-22", TAIWAN=(NOW, "2026-12-21"))  # the exchange was closed on 12-22
    assert row(tmp_path, "期權")[0] == "ok"


@pytest.mark.parametrize("day,month,late", [("2026-12-20", "2026-10", False), ("2026-12-21", "2026-10", True),
                                            ("2027-01-21", "2026-12", False), ("2027-01-20", "2026-10", True)])
def test_revenue_month(day, month, late):
    now = datetime.fromisoformat(day + "T01:00:00+00:00")
    assert bool(health._revenue_month({"tw_months": {"2330.TW": {month: {}}}}, now)) == late


def test_bad_content_is_a_failure(tmp_path):
    runtime(tmp_path)
    stamped(tmp_path, "news_radar", NOW, {"sources": {"cnbc": {"status": "ERROR"}, "google_news": {"status": "OFF"}}})
    stamped(tmp_path, "sec_companyfacts", NOW, {"last_run": {"failed": 200, "fetched": 50}})
    write(tmp_path, "data/v342-options/market_quotes_options.json", {
        "generated_at": iso(NOW), "options": {"MU": {}}, "collection": {"chain_health": {"US": {"read": 500, "healthy": 100}}}})
    for source in ("新聞與公告", "SEC 申報", "期權"):
        assert row(tmp_path, source)[0] == "fail"
    stamped(tmp_path, "sec_companyfacts", NOW, {"last_run": {"failed": 12, "fetched": 0}})  # nothing new, only the hopeless filers
    assert row(tmp_path, "SEC 申報")[0] == "ok"


def test_the_option_file_of_a_friday_may_come_on_monday(tmp_path):
    """Nobody has seen yet whether the exchange renews its file on Saturday. A day of "停在" goes to the owner's phone, so the weekend must not say it."""
    thursday, friday = date(2026, 12, 17), date(2026, 12, 18)
    for when, day, status in (("2026-12-19T01:06", thursday, "ok"), ("2026-12-20T17:06", thursday, "ok"), ("2026-12-21T01:06", thursday, "stale"),
                              ("2026-12-21T01:06", friday, "ok"), ("2026-12-19T01:06", date(2026, 12, 16), "stale")):
        now = datetime.fromisoformat(when).replace(tzinfo=timezone.utc)
        runtime(tmp_path, now)
        shards(tmp_path, now - timedelta(hours=1), max(day, thursday) if status == "stale" and day < thursday else friday)  # the closes tell on which days Taiwan traded
        write(tmp_path, "data/cache/taifex-options-eod-latest.json", {"items": [{"trade_date": str(day)}]})
        os.utime(tmp_path / "data/cache/taifex-options-eod-latest.json", (now.timestamp() - 3600,) * 2)
        assert row(tmp_path, "期權", now)[0] == status, (when, day)


def test_the_option_file_before_a_holiday_is_not_missing_yet(tmp_path, monkeypatch):
    """12-25 is closed in Taiwan. If the exchange renews its file only on days of trading, the one of Thursday comes on Monday."""
    days = [date(2026, 12, n) for n in (21, 22, 23, 24)]
    monkeypatch.setattr(health, "_taiwan_days", lambda root: days)
    for when, newest, status in (("2026-12-25T01:06", 24, "ok"), ("2026-12-26T01:06", 24, "ok"), ("2026-12-28T01:06", 24, "ok"), ("2026-12-28T09:06", 28, "stale")):
        now = datetime.fromisoformat(when).replace(tzinfo=timezone.utc)
        days += [date(2026, 12, newest)]
        runtime(tmp_path, now)
        write(tmp_path, "data/cache/taifex-options-eod-latest.json", {"items": [{"trade_date": "2026-12-23"}]})
        os.utime(tmp_path / "data/cache/taifex-options-eod-latest.json", (now.timestamp() - 3600,) * 2)
        assert row(tmp_path, "期權", now)[0] == status, when


def test_a_changed_adr_ratio_is_noticed_and_a_premium_is_not(tmp_path):
    """TSM stands for five shares. When the company makes it ten, the ADR doubles overnight and the config still says five."""
    runtime(tmp_path)
    (tmp_path / "config").mkdir()
    (tmp_path / "config/option-adr-map-v1.json").write_bytes((REPO / "config/option-adr-map-v1.json").read_bytes())
    conn = health.store.connect(tmp_path / health.store.DEFAULT_REL)

    def trade(day, share, ccy, home, adr, price):
        conn.executemany("INSERT OR REPLACE INTO prices_daily(symbol,trade_date,close,ccy) VALUES(?,?,?,?)", ((home, day, share, ccy), (adr, day, price, "USD")))
        conn.commit()

    conn.executemany("INSERT INTO fx_daily VALUES(?,?,?,'x')", (("TWD", "2026-12-01", 9.0), ("TWD", "2026-12-22", 0.03), ("KRW", "2026-12-22", 0.0007), ("GBP", "2026-12-22", 1.3)))
    for n in range(10, 17):
        trade(f"2026-12-{n}", 1000.0, "TWD", "2330.TW", "TSM", 175.0)        # 5 shares are 150 USD, a premium of 17 %
        trade(f"2026-12-{n}", 500000.0, "KRW", "000660.KS", "SKHY", 51.0)     # a tenth of a share is 35 USD: 45 % above, as today
        trade(f"2026-12-{n}", 15000.0, "GBX", "AZN.L", "AZN", 97.5 * json.loads((tmp_path / "config/option-adr-map-v1.json").read_text("utf-8"))["listings"]["AZN.L"]["ratio"] * 2)  # pence
    assert row(tmp_path, "人工資料")[0] == "ok"
    trade("2026-12-17", 1000.0, "TWD", "2330.TW", "TSM", 300.0)
    trade("2026-12-18", 1000.0, "TWD", "2330.TW", "TSM", 302.0)
    assert row(tmp_path, "人工資料")[0] == "ok", "one side may split a day before the other"
    trade("2026-12-21", 1000.0, "TWD", "2330.TW", "TSM", 304.0)
    assert row(tmp_path, "人工資料")[::2] == ["fail", "ADR：TSM 換股比例可能已改：設定 5，市價看約 10"]
    conn.close()


def test_a_check_of_the_supply_links_is_not_called_a_merger(tmp_path):
    (tmp_path / "config").mkdir()
    for name in ("supply-chain-lead-graph-v1.json", "bottleneck-search-catalog-v1.json"):
        (tmp_path / "config" / name).write_bytes((REPO / "config" / name).read_bytes())
    status, reason = health.expiries(tmp_path, date(2028, 1, 20))["人工資料"]
    assert status == "soon" and re.fullmatch(r"(供應鏈連結|瓶頸主題名單)複查將於 2028-01-\d\d 到期", reason)


def test_expiry_dates_reach_their_source(tmp_path):
    runtime(tmp_path)
    (tmp_path / "config").mkdir()
    for name in collect.EXPIRY_FILES:
        (tmp_path / "config" / name).write_bytes((REPO / "config" / name).read_bytes())
    actions = tmp_path / "config/corporate-actions-v1.json"
    actions.write_text('{"entries": [{"target_symbol": "LITE", "review_by": "2027-01-08"}]}', "utf-8")
    assert row(tmp_path, "人工資料")[::2] == ["soon", "LITE 併購資料將於 2027-01-08 到期"]
    write(tmp_path, "data/cache/active_pool.json", {"generated_at": iso(NOW - timedelta(hours=9))})
    assert row(tmp_path, "選股計算")[::2] == ["stale", "逾 8 小時沒更新"], "a review that ends must not hide a pool that stands still"
    assert health.expiries(tmp_path, date(2026, 12, 8)) == {}
    ended = health.expiries(tmp_path, date(2099, 1, 1))
    assert set(ended) == {s for names in health.RIGHTS.values() for s in names} and {v[0] for v in ended.values()} == {"fail"}
    (tmp_path / "config/public-options-provider-candidates.json").write_text("{", "utf-8")
    assert health.expiries(tmp_path, NOW.date())["期權"] == ("fail", "設定檔讀不到")


def test_every_dated_right_has_a_source():
    ids = set()
    for name in collect.EXPIRY_FILES[:3]:
        doc = json.loads((REPO / "config" / name).read_text("utf-8"))
        ids |= {p["id"] for p in doc["providers"] if p.get("review_valid_through")}
    assert ids <= set(health.RIGHTS)
    assert {s for names in health.RIGHTS.values() for s in names} <= {c.source for c in health.CHECKS}
    assert {"file:" + name for name in collect.EXPIRY_FILES} <= set(health.RIGHTS)


def test_log_names_exist_in_the_collector():
    known = set(collect.COLLECTOR_ORDER) | {"price_shards", "taifex_eod", "consensus", "pool", "options", "nonus_events", "earnings", "company_profile"}
    assert {n for c in health.CHECKS for n in c.logs} == known


def test_random_damage_keeps_shape_and_size(tmp_path):
    rng = random.Random(7)
    files = list(runtime(tmp_path).rglob("*.json"))
    codes = ["HTTP_403", "TimeoutExpired", "URLError", "X" * 60, ""]
    for _ in range(25):
        runtime(tmp_path, ago=rng.uniform(0, 200))
        for path in rng.sample(files, rng.randrange(len(files))):
            path.write_text(rng.choice(["", "[]", "{}", "null", "\0\0", '{"generated_at":"2099-01-01T00:00:00Z"}']), "utf-8")
        log(tmp_path, *((NOW - timedelta(hours=rng.uniform(0, 40)), "collector", "FAILED", f"{name}:{rng.choice(codes)}")
                        for check in health.CHECKS for name in check.logs for _ in range(rng.randrange(5))))
        rows = health.hs(tmp_path, NOW)
        assert len(json.dumps(rows, ensure_ascii=False, separators=(",", ":")).encode()) <= health.MAX_BYTES
        assert [r[0] for r in rows] == list(dict.fromkeys(c.source for c in health.CHECKS))
        for r in rows:
            assert r[1] in health.RANK and (r[2] is None or re.fullmatch(r"\d{4}-\d\d-\d\dT\d\d:\d\dZ", r[2]))
            assert r[1] == "ok" or len(r) == 4 and r[3]


def test_long_reasons_are_cut_to_the_byte_limit(tmp_path, monkeypatch):
    monkeypatch.setattr(health, "_judge", lambda *_: ("fail", NOW, "很長的原因" * 12))
    rows = health.hs(tmp_path, NOW)
    size = len(json.dumps(rows, ensure_ascii=False, separators=(",", ":")).encode())
    assert size <= health.MAX_BYTES and all(len(r) == 4 for r in rows)
