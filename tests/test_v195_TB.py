"""Time travel: the date rules of the product, run day by day over 2026-12-24 .. 2028-03-31 against exchange calendars."""
import io
import json
import re
from datetime import date, datetime, time, timedelta, timezone
from pathlib import Path

import pytest

import bottleneck_top20_v3 as top
import build_identity_shards as identity
import build_market_quotes_options as options
import build_price_shards as prices
import core_primitives as cp
import dynamic_pool as pool
import global_universe as gu
import industry_rotation as rotation
import public_options_provider_gate as gate
import v342_cadence as cadence
import v342_put_ledger as put_ledger
import v342_sec_seal as seal
import v345_collect as collect

ROOT = Path(__file__).resolve().parents[1]
FIRST, LAST = date(2026, 12, 24), date(2028, 3, 31)
DAYS = [FIRST + timedelta(n) for n in range((LAST - FIRST).days + 1)]
UTC = timezone.utc


def dates(text, year):
    return {date(year, *map(int, x.split("-"))) for x in text.split()}


# nyse.com/trade/hours-calendars, read 2026-12-23. 2028-01-01 is a Saturday and is not moved.
US_CLOSED = dates("12-25", 2026) | dates("1-1 1-18 2-15 3-26 5-31 6-18 7-5 9-6 11-25 12-24", 2027) | dates("1-17 2-21", 2028)
US_HALF = dates("12-24", 2026) | dates("11-26", 2027)
# twse.com.tw holidaySchedule for 2027. The 2028 New Year week is the 2027 rule applied to 2028-01-26.
TW_CLOSED = (
    dates("12-25", 2026)
    | dates("1-1 2-2 2-3 2-4 2-5 2-8 2-9 2-10 3-1 4-5 4-6 4-30 6-9 9-15 9-28 10-11 10-25 12-24 12-31", 2027)
    | dates("1-20 1-21 1-24 1-25 1-26 1-27 1-28 2-28", 2028)
)
STOCKHOLM_CLOSED = dates("12-24 12-25 12-31", 2026) | dates("1-1 1-6 3-26 3-29 5-6 6-25 12-24 12-31", 2027) | dates("1-6", 2028)


def is_open(day, closed):
    return day.weekday() < 5 and day not in closed


def sessions(closed, first=FIRST, last=LAST):
    return [first + timedelta(n) for n in range((last - first).days + 1) if is_open(first + timedelta(n), closed)]


def session_on_or_before(day, closed):
    while not is_open(day, closed):
        day -= timedelta(1)
    return day


def at(day, hour=0, minute=0):
    return datetime.combine(day, time(hour, minute), UTC)


def test_us_calendar_and_half_days():
    for day in DAYS:
        want = 0 if not is_open(day, US_CLOSED) else 780 if day in US_HALF else 960
        assert gate._close(day, "US") == want, day


def test_clock_changes_in_new_york_and_stockholm():
    # first UTC minute of summer and winter time, 2026-2028
    changes = {
        "US": [(datetime(2026, 11, 1, 6), -5), (datetime(2027, 3, 14, 7), -4), (datetime(2027, 11, 7, 6), -5), (datetime(2028, 3, 12, 7), -4)],
        "STOCKHOLM": [(datetime(2026, 10, 25, 1), 1), (datetime(2027, 3, 28, 1), 2), (datetime(2027, 10, 31, 1), 1), (datetime(2028, 3, 26, 1), 2)],
        "TAIFEX": [(datetime(2026, 1, 1), 8)],
    }
    for venue, table in changes.items():
        for hour in range(24 * len(DAYS)):
            now = datetime(2026, 12, 24) + timedelta(hours=hour)
            offset = [o for start, o in table if start <= now][-1]
            assert gate._b0(now.replace(tzinfo=UTC), venue) == now + timedelta(hours=offset), (venue, now)
        for start, offset in table[1:]:
            minute_before = (start - timedelta(minutes=1)).replace(tzinfo=UTC)
            assert gate._b0(minute_before, venue) != start - timedelta(minutes=1) + timedelta(hours=offset)


def test_weekly_and_monthly_expiries_move_with_holidays():
    fridays = [d for d in (FIRST + timedelta(n) for n in range(len(DAYS) + 90)) if d.weekday() == 4]
    weekly = {f: session_on_or_before(f, US_CLOSED) for f in fridays}
    monthly = [weekly[f] for f in fridays if 15 <= f.day <= 21]
    assert {date(2026, 12, 24), date(2026, 12, 31), date(2027, 3, 25), date(2027, 6, 17), date(2027, 12, 23), date(2027, 12, 31)} <= set(weekly.values())
    for day in DAYS:
        listed = [e for e in weekly.values() if e >= day]
        for open_now in (True, False):
            live = [e for e in listed if e > day or open_now]
            sunday = day + timedelta(6 - day.weekday())
            this_week, next_week = (max((e for e in live if e <= sunday + timedelta(n)), default=None) for n in (0, 7))
            got = gate.select_weekly_expiry(listed, day, expiry_day_open_now=open_now)
            assert (got.expiry, got.week) == ((this_week, "CURRENT") if this_week else (next_week, "NEXT")), day
            got = gate.select_monthly(listed, day, expiry_day_open_now=open_now)
            assert got.expiry == next(e for e in monthly if e in live), day
            assert got.rule == ("THIRD_FRIDAY" if got.expiry.weekday() == 4 else "HOLIDAY_SHIFT")
        stamp = at(day, 15).strftime("%Y-%m-%dT%H:%M:%SZ")
        [(named, dte)] = options._g(day, stamp, "US")
        assert date.fromisoformat(named) == next(e for e in monthly if e >= day) and dte == (date.fromisoformat(named) - day).days


def test_new_york_quotes_survive_every_long_weekend():
    # the longest US closure must stay inside the carried-quote and volatility limits
    opens = sessions(US_CLOSED, FIRST - timedelta(5))
    for before, after in zip(opens, opens[1:]):
        close = at(before, 0) + timedelta(minutes=gate._close(before, "US") + 300 - 1)
        assert at(after, 14, 30) - close <= timedelta(seconds=gate.CARRIED_MAX_AGE_SECONDS), (before, after)
        assert (after - before).days <= 4


def test_taiwan_new_year_does_not_make_every_price_stale():
    cfg = json.loads((ROOT / "config/dynamic-pool-v1.json").read_text("utf-8"))
    tw = sessions(TW_CLOSED, FIRST - timedelta(60))
    bars = [[int(d.strftime("%Y%m%d")), 100.0, 100.0, 1e9] for d in tw]
    for day in sessions(US_CLOSED):  # the pool day is the last New York session
        got = pool.liquidity([b for b in bars if b[0] <= int(day.strftime("%Y%m%d"))], day, cfg)
        assert got["price_ok"] and got["dv_ok"], (day, got["last"])


def test_taiwan_monthly_revenue_months_use_the_right_year():
    for day in DAYS:
        month = (day.replace(day=1) - timedelta(1)).strftime("%Y-%m")
        minguo = f"{int(month[:4]) - 1911}{month[5:]}"
        assert gu._norm_ym(minguo) == gu._norm_ym(month) == gu._norm_ym(month.replace("-", "")) == month
        assert gu._tw_ym_pit_ok(month, day) == (day.day >= 11), day


def test_quarter_year_and_leap_day_boundaries():
    for day in DAYS:
        q = (day.month - 1) // 3 + 1
        assert identity.quarters(day)[0] == (day.year, q) and len(set(identity.quarters(day))) == identity.QUARTERS
        assert all(a > b for a, b in zip(identity.quarters(day), identity.quarters(day)[1:]))
        assert (identity.quarter_end(day.year, q) + timedelta(1)).day == 1 and identity.quarter_end(day.year, q) >= day
        assert rotation._month_end(day).month == day.month and (rotation._month_end(day) + timedelta(1)).day == 1
        start = prices.request_start(day)
        assert (start.year, start.month) == (day.year - 3, day.month) and abs((day - start).days - 1096) <= 1
        assert (gu.usable_day(day) - day).days in (1, 2, 3) and gu.usable_day(day).weekday() < 5
        assert top.load_actions(today=day)
        put_ledger._day(at(day))


def test_sec_daily_index_and_treasury_urls_roll_over(monkeypatch):
    seen = []

    def index(url):
        seen.append(url)
        raise OSError

    for day in DAYS:
        rotation.refresh_public_discovery(cutoff=day, cik_map={}, fetch=index)
    urls = [re.search(r"daily-index/(\d{4})/QTR(\d)/master\.(\d{8})\.idx", u) for u in seen if "daily-index" in u]
    assert {datetime.strptime(m[3], "%Y%m%d").date() for m in urls} >= {d for d in DAYS if d.weekday() < 5}
    assert all(m[1] == m[3][:4] and int(m[2]) == (int(m[3][4:6]) + 2) // 3 for m in urls)

    def treasury(day):
        def reply(request, timeout):
            year = int(re.search(r"\.csv/(\d{4})/", request.full_url)[1])
            rows = [d for d in sessions(US_CLOSED, date(year, 1, 1), min(day - timedelta(1), date(year, 12, 31)))]
            return io.BytesIO(("Date,2 Yr,10 Yr,30 Yr\n" + "".join(f"{d:%m/%d/%Y},4,4.5,5\n" for d in reversed(rows[-3:]))).encode())
        return reply

    for day in DAYS:
        monkeypatch.setattr(cp, "opener_for", lambda url: treasury(day))
        got = rotation.fetch_treasury_yields(day)
        assert got and date.fromisoformat(got["date"]) == session_on_or_before(day - timedelta(1), US_CLOSED), day


def test_every_day_publishes_three_slots_once(tmp_path):
    state = None
    for day in DAYS:
        admitted = []
        for hour in range(24):
            now = at(day, hour)
            state = cadence.empty(day.isoformat()) if state is None or state["utc_day"] < day.isoformat() else state
            verdict, state = cadence.evaluate(state, now, "scheduled", snapshot_age_hours=7)
            if verdict in cadence.ADMITTED:
                admitted.append(hour)
        assert admitted == [1, 9, 17], day
    ledger = tmp_path / "ledger.json"
    put_ledger.init(ledger, at(FIRST, 1))
    for day in DAYS:
        if (day + timedelta(1)).day in (1, 2) or day.day in (28, 29):
            assert put_ledger.reserve(ledger, at(day, 23, 59))
            assert put_ledger.read(ledger, at(day, 23, 59))["used"] == 1
            assert put_ledger.read(ledger, at(day + timedelta(1)))["used"] == 0


def test_taifex_contracts_roll_every_week():
    monthly = lambda y, m: f"{y}{m:02d}"
    for day in DAYS:
        months = [divmod(day.year * 12 + day.month - 1 + n, 12) for n in range(4)]
        codes = [monthly(y, m + 1) + s for y, m in months for s in ("", "W1", "W2", "W4", "F1", "F2", "F3", "F4")]
        week, month = sorted(seal._tx_exp(codes, day), key=len, reverse=True)
        assert day < seal._wk(week) <= day + timedelta(12) and seal._wk(week).weekday() in (2, 4)
        third = [seal._wk(monthly(y, m + 1)) for y, m in months]
        assert all(d.weekday() == 2 and 15 <= d.day <= 21 for d in third) and seal._wk(month) == min(d for d in third if d > day)


FORWARD_KEYS = re.compile(r"valid_through|valid_until|expires|expiry|review_by|next_review")


def forward_dates():
    """Every date in config whose key says that something ends or is due then."""
    def walk(node, key):
        if isinstance(node, dict):
            for k, v in node.items():
                yield from walk(v, k)
        elif isinstance(node, list):
            for v in node:
                yield from walk(v, key)
        elif FORWARD_KEYS.search(key) and isinstance(node, str) and cp.parse_iso_day(node):
            yield date.fromisoformat(node)

    return {f.name: found for f in sorted((ROOT / "config").glob("*.json")) if (found := sorted(set(walk(json.loads(f.read_text("utf-8")), ""))))}


def test_rights_close_on_time_and_are_announced_60_days_before():
    loaders = {
        "public-options-provider-candidates.json": lambda d: set(gate.load_public_option_policy(ROOT, today=d).provider_ids()),
        "public-prices-provider-candidates.json": lambda d: set(gate._c1(ROOT, m=d)["admitted"]),
        "public-data-provider-rights-v1.json": lambda d: set(gate.load_public_data_policy(ROOT, today=d).provider_ids()),
    }
    for name, admitted in loaders.items():
        until = {p["id"]: date.fromisoformat(p["review_valid_through"]) for p in json.loads((ROOT / "config" / name).read_text("utf-8"))["providers"] if p.get("runtime_enabled") is True}
        assert until
        for end in sorted(set(until.values())):
            assert admitted(end) == {p for p, last in until.items() if last >= end}
            assert admitted(end + timedelta(1)) == {p for p, last in until.items() if last > end}
            for before in (60, 31, 1, 0, -1, -30):
                lines = " ".join(collect.expiry_lines(ROOT, end - timedelta(before)))
                assert all(p in lines for p, last in until.items() if last == end) and f"{end}:d={before}" in lines, (end, before)
            assert str(end) not in " ".join(collect.expiry_lines(ROOT, end - timedelta(61)))


def test_no_config_expiry_escapes_the_warning():
    # leopold-regime-events: a review_by next to its own `resolved_on` is settled history
    assert set(forward_dates()) - {"leopold-regime-events-v1.json"} == set(collect.EXPIRY_FILES)
    for name, found in forward_dates().items():
        if name in collect.EXPIRY_FILES:
            assert all(str(d) in " ".join(collect.expiry_lines(ROOT, d - timedelta(60))) for d in found), name


@pytest.mark.parametrize("body", ["{", "[]", '{"providers": [1]}', '{"providers": [{"review_valid_through": "soon"}]}'])
def test_expiry_warning_never_breaks_the_collector_run(tmp_path, body):
    (tmp_path / "config").mkdir()
    (tmp_path / "config" / collect.EXPIRY_FILES[0]).write_text(body, "utf-8")
    want = [] if "soon" in body else [f"EXPIRES unreadable {collect.EXPIRY_FILES[0]}"]
    assert collect.expiry_lines(tmp_path, FIRST) == want


def test_expiry_warning_reaches_the_run_log(tmp_path):
    config = tmp_path / "config"
    config.mkdir()
    for name in collect.EXPIRY_FILES:
        (config / name).write_bytes((ROOT / "config" / name).read_bytes())
    lines = collect.stale_lines(tmp_path, at(date(2027, 10, 1)))
    assert any("yahoo_finance_option_chain" in x and "2027-10-13:d=12" in x for x in lines)
    safe = [re.sub("[^A-Za-z0-9_=.:~-]+", "_", x)[:80] for x in lines]
    assert any(x.startswith("EXPIRES_2027-10-13:d=12:n=1_yahoo_finance_option_chain") for x in safe)
