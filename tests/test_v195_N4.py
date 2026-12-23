"""v19.5.0 owner N4: the track record is append-only, never looks ahead and never drops a name silently."""
import json
import random
import sys
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import global_universe as store  # noqa: E402
import track_record as tr  # noqa: E402

START = date(2026, 12, 4)
NOW = datetime(2026, 12, 5, 9, 20, tzinfo=timezone.utc)
FUNDS = {tr.WORLD: [("2026-12-04", 100., "USD"), ("2027-12-03", 110., "USD")], tr.US: [("2026-12-04", 100., "USD"), ("2027-12-03", 120., "USD")]}


def day(n):
    return (START + timedelta(n)).isoformat()


def book(bars, fx=(), splits=None):
    conn = store.connect(":memory:")
    conn.executemany("INSERT INTO prices_daily(symbol,trade_date,close,ccy) VALUES(?,?,?,?)", [(s, *bar) for s, rows in bars.items() for bar in rows])
    conn.executemany("INSERT INTO fx_daily VALUES(?,?,?,'test')", fx)
    return tr.Book(conn, splits)


def record(*symbols, d=START, **closes):
    return {"d": d.isoformat(), "at": f"{d + timedelta(1)}T09:20:00Z", "src": "seal", "rows": [{"s": s, "c": closes.get(s)} for s in symbols]}


def walk(rng, days=60, price=100.):
    out = []
    for n in range(days):
        price *= 1 + rng.uniform(-.03, .03)
        out.append((day(n), price, "USD"))
    return out


@pytest.mark.parametrize("seed", range(40))
def test_file_is_append_only_and_heals_a_torn_last_line(tmp_path, seed):
    rng, path, lines = random.Random(seed), tmp_path / "track_record.jsonl", {}
    for _ in range(25):
        d = START + timedelta(rng.randrange(12))
        new = record(f"S{rng.randrange(99)}", d=d)
        added = d.isoformat() not in lines
        assert tr.append(path, new) is added
        lines.setdefault(d.isoformat(), new)
        assert tr.load(path) == dict(sorted(lines.items()))
        raw = path.read_bytes()
        if added:
            assert raw.endswith(b"\n") and raw.count(b"\n") == len(lines)
        damage = rng.randrange(5) if added else None
        if damage == 0:
            path.write_bytes(raw + b'{"d":"2027-01-01","at":"20')
        elif damage == 1:
            path.write_bytes(raw + b"\0" * 40)
        elif damage == 2:
            path.write_bytes(raw[:-1])          # only the line end is missing: the record stays
        elif damage == 3:                       # the last record itself was cut: that day is free again
            last = raw[:-1].rfind(b"\n") + 1
            del lines[json.loads(raw[last:])["d"]]
            path.write_bytes(raw[:last + rng.randrange(1, len(raw) - last - 2)])


def test_file_keeps_the_bytes_of_old_days(tmp_path):
    path = tmp_path / "track_record.jsonl"
    tr.append(path, record("A"))
    first = path.read_bytes()
    assert not tr.append(path, record("B"))
    tr.append(path, record("B", d=START + timedelta(1)))
    assert path.read_bytes().startswith(first)
    path.write_bytes(path.read_bytes() + json.dumps(record("LATER")).encode() + b"\n")     # a second line of the same day never wins
    assert tr.load(path)["2026-12-04"] == record("A")
    with pytest.raises(ValueError):
        tr.append(path, {"d": "yesterday", "rows": []})


@pytest.mark.parametrize("seed", range(30))
def test_no_price_after_its_day_is_used(seed):
    rng = random.Random(seed)
    bars = {s: [b for b in walk(rng) if rng.random() > .2] for s in ("A", "B", tr.WORLD)}
    at, end = START + timedelta(rng.randrange(20, 30)), START + timedelta(rng.randrange(31, 50))
    until = lambda limit: book({s: [b for b in rows if b[0] <= limit.isoformat()] for s, rows in bars.items()})
    frozen = tr.freeze(book(bars), at.isoformat(), ["A", "B"], NOW, "ledger")
    assert frozen == tr.freeze(until(at), at.isoformat(), ["A", "B"], NOW, "ledger")
    for row in frozen["rows"]:
        assert row["c"] == max(b for b in bars[row["s"]] if b[0] <= at.isoformat())[1]
    assert tr.outcome(frozen, end, book(bars)) == tr.outcome(frozen, end, until(end))


@pytest.mark.parametrize("seed", range(60))
def test_a_split_changes_nothing(seed):
    rng = random.Random(seed)
    raw = walk(rng)
    old, new = rng.choice([(1, 2), (1, 10), (2, 3), (10, 1), (100, 105)])
    n = rng.randrange(3, 50)                    # first session after the split
    split = {"A": [[int(day(n).replace("-", "")), float(new), float(old)]]}
    end = START + timedelta(rng.randrange(5, 60))
    want = tr.outcome(record("A", A=raw[0][1]), end, book({"A": raw}))["usd"]
    after = [(d, c * (old / new if i >= n else 1), ccy) for i, (d, c, ccy) in enumerate(raw)]
    rebased = [(d, c * old / new, ccy) for d, c, ccy in raw]
    for stored in (after, rebased):
        got = tr.outcome(record("A", A=raw[0][1]), end, book({"A": stored}, splits=split))["usd"]
        assert got == pytest.approx(want, abs=1e-9)
        if new / old > 1.3 or new < old:        # written after the split: the record itself holds what was stored then
            late = {**record("A", A=stored[0][1]), "at": f"{day(59)}T09:20:00Z"}
            assert tr.outcome(late, end, book({"A": stored}, splits=split))["usd"] == pytest.approx(want, abs=1e-9)


@pytest.mark.parametrize("seed", range(20))
def test_equal_weights_sum_to_one(seed):
    rng = random.Random(seed)
    names = [f"S{i}" for i in range(rng.randrange(1, 21))]
    assert sum(tr.weights(names).values()) == pytest.approx(1)
    assert len(set(tr.weights(names).values())) == 1
    result = tr.outcome(record(*names), START + timedelta(40), book({s: walk(rng) for s in names}))
    assert result["usd"] == pytest.approx(sum(result["names"].values()) / len(names))


def test_a_dead_name_keeps_its_last_price_and_is_named():
    bars = {"LIVE": [(day(0), 100., "USD"), (day(31), 120., "USD")], "DEAD": [(day(0), 100., "USD"), (day(5), 10., "USD")]}
    result = tr.outcome(record("LIVE", "DEAD", "NEVER"), START + timedelta(31), book(bars))
    assert result["usd"] == pytest.approx(-.35)
    assert (result["gone"], result["missing"]) == (["DEAD"], ["NEVER"])
    survivors = [r for s, r in result["names"].items() if s not in result["gone"]]
    assert sum(survivors) / len(survivors) == pytest.approx(.2)
    [month, *_] = tr.summarize([record("LIVE", "DEAD", "NEVER")], book(bars), START + timedelta(40))["rows"]
    assert (month["avg"], month["gone"], month["np"]) == (-35., ["DEAD"], ["NEVER"])


def test_dollar_return_adds_the_currency_and_pence_are_not_pounds():
    fx = [("TWD", day(0), .03), ("TWD", day(31), .033), ("GBP", day(0), 1.2), ("GBP", day(31), 1.2)]
    bars = {"2330.TW": [(day(0), 100., "TWD"), (day(31), 110., "TWD")], "BP.L": [(day(0), 500., "GBX"), (day(31), 5.5, "GBP")]}
    local, usd, stale = tr.growth(book(bars, fx), "2330.TW", START, START + timedelta(31))
    assert (local, usd, stale) == (pytest.approx(.1), pytest.approx(.21), False)
    assert tr.growth(book(bars, fx), "BP.L", START, START + timedelta(31))[:2] == (pytest.approx(.1), pytest.approx(.1))
    assert tr.outcome(record("2330.TW"), START + timedelta(31), book(bars))["missing"] == ["2330.TW"]      # no exchange rate


def test_result_rows_status_and_estimate_error():
    bars = {"A": [("2026-12-04", 100., "USD"), ("2027-12-03", 130., "USD")], "B": [("2026-12-04", 100., "USD"), ("2027-12-03", 90., "USD")], **FUNDS}
    one = record("A", "B")
    one["rows"][0]["p12"], one["rows"][1]["p12"] = 50., 10.
    result = tr.summarize([one], book(bars), date(2027, 12, 6))
    year = result["rows"][3]
    # A 30 %, B -10 %: the year is +10 % (not annualised, not compounded); errors are +20 and +20 points
    assert (year["h"], year["n"], year["avg"], year["bench"], year["spy"], year["win"], year["status"]) == ("12M", 1, 10., 10., 20., 0., "觀察中")
    assert result["p12"] == {"n": 2, "mae": 20., "bias": 20., "status": "觀察中"}
    assert tr.summarize([one], book(bars), date(2027, 12, 5))["rows"][3]["n"] == 0      # the last closes are not in yet
    assert result["since"] == "2026-12-04"
    many = tr.summarize([one] * 20, book(bars), date(2027, 12, 6))
    assert (many["rows"][3]["status"], many["p12"]["status"], many["p12"]["n"]) == ("可參考", "可參考", 40)
    assert tr.summarize([one] * 19, book(bars), date(2027, 12, 6))["rows"][3]["status"] == "觀察中"
    missing_fund = tr.summarize([one], book({k: v for k, v in bars.items() if k != tr.WORLD}), date(2027, 12, 6))["rows"][3]
    assert (missing_fund["avg"], missing_fund["bench"], missing_fund["win"]) == (10., None, None)


def test_months_end_on_the_last_day():
    assert tr.add_months(date(2027, 1, 31), 1) == date(2027, 2, 28)
    assert tr.add_months(date(2026, 12, 4), 1) == date(2027, 1, 4)
    assert tr.add_months(date(2026, 12, 31), 12) == date(2027, 12, 31)
    assert tr.add_months(date(2026, 12, 4), -13) == date(2025, 11, 4)


def runtime(tmp_path, asof="2026-12-10"):
    names = [f"S{i}" for i in range(20)]
    conn = store.connect(tmp_path / store.DEFAULT_REL)
    conn.executemany("INSERT INTO prices_daily(symbol,trade_date,close,ccy) VALUES(?,?,100,'USD')", [(s, day(n)) for s in [*names, "OLD"] for n in range(8)])
    conn.commit()
    conn.close()
    days = {day(-1): {"order": ["TOOEARLY"]}, day(0): {"order": ["OLD", *names]}, day(6): {"order": ["OLD"]}, day(7): {"order": ["OLD"]}}
    write(tmp_path / "data/cache/active_pool_ledger.json", {"days": days})
    top = {"gt20": {"asof": asof, "rows": [[i + 1, s] for i, s in enumerate(names)]}, "x": {"S1": {"p12": 7.5}}}
    cards = {"cards": {"S0": {"estimate_ladders": {"pg": ["B", 12.5, 1, 20]}}, "S1": {"estimate_ladders": {"pg": ["B", 99, 1, 200]}}, "S2": {}}}
    write(tmp_path / tr.SNAPSHOTS / "RUN/objects.json", {"a": json.dumps(cards), "b": json.dumps(top), "c": "plain text"})
    write(tmp_path / tr.SNAPSHOTS / ".ranking-last-good.json", {"run_id": "RUN"})
    return tmp_path


def write(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value), encoding="utf-8")


def test_run_records_the_published_day_and_backfills_the_ledger(tmp_path):
    root, now = runtime(tmp_path), datetime(2026, 12, 11, 9, 20, tzinfo=timezone.utc)
    assert tr.run(root, now) == "OK:added=2"
    assert list(tr.load(root / tr.RECORDS)) == ["2026-12-04", "2026-12-10"]
    first, live = tr.load(root / tr.RECORDS).values()
    # the past days come from the ledger without estimates; the published day has the list and estimates of the sealed run
    assert (first["src"], len(first["rows"]), first["rows"][0]) == ("ledger", 20, {"s": "OLD", "c": 100., "ccy": "USD"})
    assert (live["src"], live["run"], [r.get("p12") for r in live["rows"][:3]]) == ("seal", "RUN", [12.5, 7.5, None])
    before = (root / tr.RECORDS).read_bytes()
    assert tr.run(root, now) == "SKIPPED_FRESH"
    assert tr.run(root, now + timedelta(1)) == "OK:added=0"
    assert (root / tr.RECORDS).read_bytes() == before
    assert tr.sealed(root, now + timedelta(1))["since"] == "2026-12-04"
    assert tr.sealed(root, now + timedelta(9)) is None
    assert tr.sealed(tmp_path / "nowhere", now) is None


def test_run_reports_a_failure_and_does_not_raise(tmp_path):
    assert tr.run(tmp_path, NOW).startswith("FAILED:")
    assert not (tmp_path / tr.RECORDS).exists()


def test_an_unpublished_day_waits_until_it_is_final(tmp_path):
    root = runtime(tmp_path)
    (root / tr.SNAPSHOTS / ".ranking-last-good.json").unlink()
    for today, days in (12, ["2026-12-04"]), (14, ["2026-12-04", "2026-12-10"]):
        assert tr.run(root, datetime(2026, 12, today, 9, 20, tzinfo=timezone.utc)) == "OK:added=1"
        assert list(tr.load(root / tr.RECORDS)) == days


def test_collector_keeps_fetching_the_names_that_left(tmp_path):
    tr.append(tmp_path / tr.RECORDS, record("MU", "2330.TW", "MTE.DE"))
    tr.append(tmp_path / tr.RECORDS, record("6857.T", "2330.TW", d=date(2028, 2, 1)))
    assert tr.tracked(tmp_path, NOW) == [tr.WORLD, tr.US, "2330.TW", "MTE.DE", "6857.T"]
    assert tr.tracked(tmp_path, datetime(2028, 2, 2, tzinfo=timezone.utc)) == [tr.WORLD, tr.US, "6857.T", "2330.TW"]


def test_retention_never_touches_the_record():
    retention = pytest.importorskip("retention", reason="branch fix/R is not merged here")
    import re
    for rule in retention.RULES:
        if rule.root == "runtime" and rule.folder in ("data/cache", "data/**"):
            assert not any(re.fullmatch(rule.name, p.name) for p in (tr.RECORDS, tr.RESULT)), rule
