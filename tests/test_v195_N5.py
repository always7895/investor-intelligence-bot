"""v19.5.0 REQ-07: next earnings date per name. No network."""
import json
import random
import sys
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / "scripts")]
import build_price_shards as prices
import earnings_dates as ed

NOW = datetime(2026, 12, 24, 2, tzinfo=timezone.utc)
TODAY = NOW.date()
EST = -18_000_000


def stamp(day, hour=21):
    return int(datetime(day.year, day.month, day.day, hour, tzinfo=timezone.utc).timestamp())


def quote(symbol, start, *, last=None, estimate=True, end=None):
    first = stamp(last) if last else stamp(start) if start and not estimate else None
    row = {"symbol": symbol, "gmtOffSetMilliseconds": EST, "isEarningsDateEstimate": estimate, "earningsTimestamp": first}
    if start:
        row |= {"earningsTimestampStart": stamp(start), "earningsTimestampEnd": stamp(end or start)}
    return row


def root_with(tmp_path, pool=("MU",), **files):
    cache = tmp_path / "data/cache"
    (cache / "sec_filings").mkdir(parents=True)
    (cache / "active_pool.json").write_text(
        json.dumps({"members": [{"symbol": s} for s in pool], "global_top20": [{"symbol": s} for s in pool]})
    )
    for name, doc in files.items():
        (cache / name).write_text(json.dumps(doc))
    return tmp_path


def filings(root, **days):
    records = {s: {"k8": [[d, "2.02", "x"], ["2026-12-23", "1.01", "x"]]} for s, d in days.items()}
    (root / "data/cache/sec_filings/latest.json").write_text(json.dumps({"payload": {"records": records}}))


def saved(root):
    return json.loads((root / ed.OUTPUT).read_text())


def test_parse_real_quote_rows_from_2026_12_23():
    micron = {
        "gmtOffSetMilliseconds": EST, "isEarningsDateEstimate": True,
        "earningsTimestamp": 1797541200, "earningsTimestampStart": 1805918400, "earningsTimestampEnd": 1805918400,
    }
    assert ed.parse_quote(micron, NOW) == ((date(2027, 3, 24), 1), date(2026, 12, 17))
    jpm = quote("JPM", date(2027, 1, 14), estimate=False)
    assert ed.parse_quote(jpm, NOW) == ((date(2027, 1, 14), 0), None)
    stale = quote("3450.TW", date(2025, 8, 6), end=date(2025, 8, 11))
    assert ed.parse_quote(stale, NOW)[0] is None
    reported_today = quote("ACN", date(2027, 3, 18), last=TODAY)
    assert ed.parse_quote(reported_today, NOW) == ((date(2027, 3, 18), 1), TODAY)
    window = quote("X", date(2027, 1, 14), estimate=False, end=date(2027, 1, 18))
    assert ed.parse_quote(window, NOW)[0][1] == 1
    assert ed.parse_quote(quote("X", date(2027, 1, 14), estimate=None), NOW)[0][1] == 1
    assert ed.parse_quote({}, NOW) == (None, None)
    assert ed.parse_quote({"earningsTimestampStart": 9e15, "earningsTimestamp": float("nan")}, NOW) == (None, None)


def test_a_date_that_vanished_is_kept_until_it_has_passed(tmp_path):
    root = root_with(tmp_path)
    assert ed.run(root, NOW, lambda s: [quote("MU", date(2027, 1, 5))]) == "OK"
    kept = ["2027-01-05", 1, "yahoo", "2026-12-24"]
    assert saved(root)["rows"]["MU"] == kept
    day = NOW + timedelta(days=12)
    assert ed.run(root, day, lambda s: [quote("MU", None)]) == "OK"
    assert saved(root)["rows"]["MU"] == kept and ed.fields(root, day)["MU"]["ed"] == "2027-01-05"
    assert ed.run(root, day + timedelta(days=1), lambda s: [quote("MU", None)]) == "OK"
    assert saved(root)["rows"] == {}


def test_a_next_date_that_is_the_last_report_is_rejected(tmp_path):
    root = root_with(tmp_path, ("MU", "PLTR"))
    filings(root, MU="2026-12-23")
    reply = [quote("MU", date(2026, 12, 24)), quote("PLTR", date(2026, 12, 24))]
    ed.run(root, NOW, lambda s: reply)
    assert set(saved(root)["rows"]) == {"PLTR"}
    # the 8-K can arrive after the last collection: the seal checks again
    filings(root, PLTR="2026-12-24")
    assert ed.fields(root, NOW) == {}
    # the kept old date goes too once the 8-K shows that it was the report
    filings(root, MU="2026-12-23")
    old = {"MU": ["2026-12-26", 1, "yahoo", "2026-12-20"]}
    assert ed.update(old, ["MU"], [quote("MU", None)], ed.last_reports(root), NOW, {}) == {}
    # the last report of the last quarter does not touch the next date
    filings(root, MU="2026-12-17")
    rows = ed.update({}, ["MU"], [quote("MU", date(2027, 3, 24))], ed.last_reports(root), NOW, {})
    assert rows["MU"][0] == "2027-03-24"


def test_two_listings_of_one_company():
    near, far = date(2027, 2, 4), date(2027, 2, 11)
    adr = {"3711.TW": "ASX"}
    rows = ed.update({}, ["3711.TW", "ASX"], [quote("3711.TW", far), quote("ASX", near, estimate=False)], {}, NOW, adr)
    assert rows["3711.TW"][:3] == ["2027-02-04", 1, "yahoo:ASX"] and rows["ASX"][:3] == ["2027-02-04", 1, "yahoo"]
    pair = [quote("SSAB-B.ST", None), quote("SSAB-A.ST", date(2027, 1, 28), estimate=False)]
    rows = ed.update({}, ["SSAB-B.ST"], pair, {}, NOW, {})
    assert rows["SSAB-B.ST"][:3] == ["2027-01-28", 1, "yahoo:SSAB-A.ST"]
    close = [quote("BRK-A", date(2027, 3, 1), estimate=False), quote("BRK-B", date(2027, 3, 3))]
    rows = ed.update({}, ["BRK-A", "BRK-B"], close, {}, NOW, {})
    assert rows["BRK-A"][:2] == ["2027-03-01", 0] and rows["BRK-B"][:2] == ["2027-03-03", 1]


def test_budget_freshness_failure_and_rate_limit(tmp_path):
    root = root_with(tmp_path, tuple(f"A{i}" for i in range(450)))
    asked = []

    def broken(symbols):
        asked.append(len(symbols))
        if len(asked) % 3 == 2:
            raise OSError("down")
        return [quote(symbols[0], date(2027, 2, 1))]

    for hour in range(24):
        assert ed.run(root, NOW.replace(hour=0) + timedelta(hours=hour), broken).startswith(("FAILED", "SKIPPED", "OK"))
    assert len(asked) <= ed.DAILY_CALLS and max(asked) <= ed.BATCH
    assert "A0" in saved(root)["rows"]

    other = root_with(tmp_path / "b")
    good = lambda s: [quote("MU", date(2027, 2, 1))]
    assert ed.run(other, NOW, good) == "OK" and ed.run(other, NOW + timedelta(hours=1), good) == "SKIPPED_FRESH"

    def limited(symbols):
        raise RuntimeError("HTTP Error 429: Too Many Requests")

    later = NOW + timedelta(hours=21)
    assert ed.run(other, later, limited) == "FAILED:RuntimeError"
    assert prices.yahoo_cooldown(path=other / "data/cache/yahoo_rate_state.json") > 0
    assert ed.run(other, later, good) == "SKIPPED_YAHOO_COOLDOWN"
    assert saved(other)["rows"]["MU"][0] == "2027-02-01" and saved(other)["generated_at"] == "2026-12-24T02:00:00Z"


def test_names_cover_every_card(tmp_path):
    root = root_with(
        tmp_path,
        **{
            "bottleneck_top20_v3.json": {"ranks": [{"ticker": "SEC1"}]},
            "options_universe.json": {"us": ["BRK-B"], "sweden": {"ABB.ST": "1"}},
            "taifex_underlyings_latest.json": {"single_stock_options": {"2330": "CDO", "3105.TWO": "ZZO"}},
        },
    )
    assert ed.names(root) == ["MU", "SEC1", "2330.TW", "3105.TWO", "BRK-B", "ABB.ST"]


def test_property_every_row_is_ahead_and_the_earlier_of_two_sources():
    rng = random.Random(1950)
    pick = lambda low: rng.choice([None, TODAY + timedelta(days=rng.randint(low, 200))])
    for _ in range(2000):
        a, b, last, old = pick(-30), pick(-30), pick(-30), pick(-30)
        last = last if last and last <= TODAY else None
        quotes = [quote("X-A", a, estimate=rng.random() < 0.5), quote("X-B", b, estimate=rng.random() < 0.5)]
        before = {"X-A": [old.isoformat(), 0, "yahoo", "2026-12-20"]} if old else {}
        rows = ed.update(before, ["X-A"], quotes, {"X-A": last} if last else {}, NOW, {})
        good = [d for d in (a, b) if d and d >= TODAY and not (last and (d - last).days <= 3)]
        if "X-A" not in rows:
            assert not (a in good) and not (old and old >= TODAY and not (last and (old - last).days <= 3))
            continue
        got = date.fromisoformat(rows["X-A"][0])
        assert got >= TODAY and not (last and (got - last).days <= 3)
        if len(good) == 2 and abs((a - b).days) > 3:
            assert got == min(a, b) and rows["X-A"][1] == 1
        elif a in good:
            assert got == a
        elif not good:
            assert got == old


def test_an_unseen_date_becomes_an_estimate(tmp_path):
    root = root_with(tmp_path)
    ed.run(root, NOW, lambda s: [quote("MU", date(2027, 2, 1), estimate=False)])
    assert ed.fields(root, NOW + timedelta(days=10)) == {"MU": {"ed": "2027-02-01", "es": 0}}
    assert ed.fields(root, NOW + timedelta(days=11)) == {"MU": {"ed": "2027-02-01", "es": 1}}
