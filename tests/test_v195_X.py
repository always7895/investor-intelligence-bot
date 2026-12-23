"""v19.5.0 card extras: the map `x` of the sealed Top20 body."""
import json
import random
import sys
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import card_extras as x
import dynamic_pool as dp
import publish_sealed_snapshot as pub

NOW = datetime(2026, 12, 23, 9, tzinfo=timezone.utc)
TODAY = NOW.date()
QUARTERS = ("2025-12-31", "2026-03-31", "2026-06-30", "2026-09-30")


def block(rev=None, orders=None, **more):
    return {"rev": rev or {"lv": None, "reason": "ANCHOR_STALE"}, "ord": orders or {"lv": None, "reason": "ANCHOR_STALE"}, **more}


def sec_facts(**concepts):
    """Companyfacts with one 10-K row per fiscal year: {tag: (year 2024, year 2025)} in USD."""
    row = lambda year, val: {"start": f"{year}-01-01", "end": f"{year}-12-31", "val": val, "form": "10-K", "filed": f"{year + 1}-02-01"}
    tags = {t: {"units": {"USD": [row(2024, a), row(2025, b)]}} for t, (a, b) in concepts.items()}
    tags["Assets"] = {"units": {"USD": [{"end": "2025-12-31", "val": 9e9, "form": "10-K", "filed": "2026-02-01"}]}}
    return {"facts": {"us-gaap": tags}}


def series(currency, **rows):
    return {k: [{"asOfDate": d, "currencyCode": currency, "reportedValue": {"raw": v}} for d, v in zip(QUARTERS[-len(vals):], vals)]
            for k, vals in rows.items()}


def rpo(now, before):
    rows = [{"end": d, "val": v, "form": "10-Q", "filed": d} for d, v in (("2025-09-30", before), ("2026-09-30", now)) if v]
    return {"facts": {"us-gaap": {x.RPO_TAG: {"units": {"USD": rows}}}}}


def test_signed_orders_count_only_when_they_cover_a_fifth_of_revenue():
    grown = {"lv": 2, "g12": 50., "m12": 150., "ccy": "USD"}
    signed = block(grown, {"lv": 3, "m12": 40., "ccy": "USD"}, pg=["B", 47.4, 39.2, 55.6])
    row = x.estimates(signed, 100., rpo(188., 100.))
    assert (row["p12"], row["pB"], row["r12"], row["rB"]) == (47.4, "B", 50., 2)
    assert (row["o12"], row["oB"], row["oA"]) == (88., "R", [40., "USD"])
    small = x.estimates(block(grown, {"lv": 3, "m12": 4., "ccy": "USD"}), 1000., rpo(96., 100.))
    assert (small["o12"], small["oB"], small["oA"]) == (50., "V", [150., "USD"])  # not -4%, the change of a 0.4% slice
    first = x.estimates(block(grown, {"lv": 1, "m12": 40., "ccy": "USD"}), 100., rpo(188., None))
    assert first["o12"] is None and first["o12R"] and first["oA"] == [40., "USD"]


def test_every_missing_estimate_carries_a_chinese_reason():
    rng = random.Random(1950)
    for _ in range(400):
        rev = rng.choice([{"lv": None, "reason": rng.choice(["ANCHOR_STALE", "SOMETHING_NEW", "", "不外推：年增過高或屬週期性"])},
                          {"lv": rng.randint(1, 5), "g12": rng.uniform(-90, 300), "m12": 5., "ccy": "USD"}])
        orders = {"lv": rng.choice([None, 1, 2, 3, 4, 5]), "m12": rng.choice([None, 3., 90.]), "ccy": "USD"}
        extra = {k: v for k, v in (("pg", ["A", rng.uniform(-90, 300), None, None]), ("pe", {"g": 12., "sc": "S"})) if rng.random() < .5}
        row = x.estimates(block(rev, orders, **extra), rng.choice([None, 100.]), rng.choice([None, rpo(5., 4.), rpo(5., None)]))
        for key in ("p12", "r12", "o12"):
            assert key in row
            assert (row[key] is None) == bool(row.get(key + "R"))
            assert not row.get(key + "R") or x.HAN.search(row[key + "R"])


def test_pe_is_the_same_in_any_reporting_currency():
    rng = random.Random(195)
    for _ in range(200):
        profits, paid = [rng.uniform(-50, 200) for _ in range(4)], [rng.uniform(1, 9) for _ in range(4)]
        rate, cap = rng.uniform(.0005, 2), rng.uniform(100, 90000)
        local = series("KRW", quarterlyTotalRevenue=[999 / rate] * 4, quarterlyNetIncome=[p / rate for p in profits],
                       quarterlyCashDividendsPaid=[-d / rate for d in paid])
        row = x.valuation(None, local, cap, {"KRW": {"usd_per_unit": rate}}, TODAY)
        if sum(profits) <= 0:
            assert row["pe"] is None and row["peR"] == "近四季虧損"
        elif cap / sum(profits) <= x.PE_MAX:
            assert row["pe"] == pytest.approx(cap / sum(profits), abs=.051) and row["peP"] == "2026-09"
        assert row["dy"] == pytest.approx(sum(paid) / cap * 100, abs=.0051)


def test_valuation_uses_the_parents_profit_and_says_why_a_value_is_missing():
    spring = date(2026, 6, 1)
    facts = sec_facts(NetIncomeLoss=(80e6, 100e6), ProfitLoss=(150e6, 200e6), PaymentsOfDividends=(10e6, 20e6))
    row = x.valuation(facts, None, 2e9, {}, spring)
    assert row == {"pe": 20., "peP": "2025-12", "dy": 1., "dyP": "2025-12"}
    assert x.valuation(facts, None, None, {}, spring)["peR"] == "市值未取得"
    late = x.valuation(facts, None, 2e9, {}, TODAY)
    assert late["pe"] is late["dy"] is None and late["peR"] == late["dyR"] == "最新財報已逾期"
    assert x.valuation(sec_facts(NetIncomeLoss=(80e6, 100e6)), None, 2e9, {}, spring)["dyR"] == x.NO_DIVIDEND
    ended = sec_facts(NetIncomeLoss=(80e6, 100e6), PaymentsOfDividends=(10e6, 20e6))
    ended["facts"]["us-gaap"]["PaymentsOfDividends"]["units"]["USD"].pop()  # KLIC changed the concept, it still pays
    ended["facts"]["us-gaap"]["PaymentsOfDividends"]["units"]["USD"][0].update(start="2023-01-01", end="2023-12-31")
    assert x.valuation(ended, None, 2e9, {}, spring)["dyR"] == x.DIVIDEND_UNKNOWN
    assert x.valuation(None, series("SEK", quarterlyNetIncome=[1.] * 4), 5., {}, TODAY)["peR"] == "缺匯率"
    assert x.valuation(None, None, 5., {}, TODAY)["peR"]


def test_a_foreign_filer_uses_the_newer_quarterly_statements():
    yearly = sec_facts(NetIncomeLoss=(80e6, 100e6))
    newer = series("EUR", quarterlyTotalRevenue=[9e6] * 4, quarterlyNetIncome=[50e6] * 4)
    row = x.valuation(yearly, newer, 4.2e9, {"EUR": {"usd_per_unit": 1.05}}, TODAY)
    assert (row["pe"], row["peP"]) == (20., "2026-09")


def test_events_are_newest_first_one_line_per_event_and_never_old():
    labels = {"4.01": {"tag": "利空", "zh": "更換簽證會計師"}, "2.02": {"tag": "中性", "zh": "財報發布"}}
    sec = x.sec_events([["2026-12-17", "8-K 項目 4.01｜更換簽證會計師", None, 0], ["2026-12-10", "8-K 項目 2.02｜財報發布", None, 0],
                        ["2026-12-20", "官方監管機構重大訊息申報", "1/3/b.htm", 0], ["2026-12-19", "官方監管機構重大訊息申報", None, 0]],
                       [["2026-12-17", "4.01", "1/2/a.htm"]], labels)
    news = [["2026-12-17", "0", "Acme names new auditor", "GlobeNewswire", "https://a.example/1"],
            ["2026-12-10", "+", "Acme reports record quarter", "GlobeNewswire", "https://a.example/2"]]
    assert x.events(sec, news, TODAY) == [
        ["2026-12-17", "-", "更換簽證會計師（8-K）", "SEC", "https://www.sec.gov/Archives/edgar/data/1/2/a.htm"],
        ["2026-12-10", "+", "Acme reports record quarter", "GlobeNewswire", "https://a.example/2"]]
    unread = [r for r in sec if r[2] == x.UNREAD_FILING]
    assert [r[0] for r in unread] == ["2026-12-20"] and x.events(unread, [], TODAY) == unread  # better than nothing, with a link
    rng = random.Random(7)
    for _ in range(300):
        rows = [[(TODAY - timedelta(days=rng.choice((rng.randint(-3, 90), 1, 2)))).isoformat(), rng.choice("+-0?"), rng.choice(["甲", "乙", "字" * 90, ""]),
                 "TWSE", rng.choice(["", "http://x", "https://x/" + "y" * rng.choice([1, 400])])] for _ in range(rng.randint(0, 7))]
        out = x.events([], rows, TODAY)
        assert len(out) <= 2 and out == sorted(out, key=lambda r: r[0], reverse=True)
        assert len({(r[0], r[2]) for r in out}) == len(out)
        assert out == sorted(out, key=lambda r: (r[0], r[1] != "0"), reverse=True)  # good or bad news before a neutral line of the day
        for day, tone, text, _, url in out:
            assert 0 <= (TODAY - date.fromisoformat(day)).days <= x.EVENT_MAX_DAYS and tone in "+-0" and 0 < len(text) <= 60
            assert url == "" or url.startswith("https://") and len(url) <= x.URL_MAX


def test_growth_that_is_not_one_quarter_carries_its_own_label():
    basis = {"005930.KS": "YTD", "2330.TW": "TW_MONTHLY_HYBRID", "6857.T": None, "MU": None, "HAV.PA": "SEMI_TTM_BRIDGE"}
    doc = {"members": [{"symbol": "005930.KS"}, {"symbol": "MU"}], "discovery_radar": [{"symbol": "2330.TW"}], "bottleneck_watchlist": [{"symbol": "6857.T"}]}
    shown = dp.growth_basis(doc, {s: {"yoy_basis": b} for s, b in basis.items()})
    assert shown == {"005930.KS": "YTD", "2330.TW": "TW_MONTHLY_HYBRID"}  # HAV.PA is on no list
    assert [x.GROWTH_LABELS.get(b) for b in basis.values()] == ["年度累計", "含月營收", None, None, "近十二月"]


def test_other_collectors_files_expire(tmp_path):
    path = tmp_path / "data/cache" / x.PROFILE_FILE
    path.parent.mkdir(parents=True)
    rows = {"MU": {"pr": "資料中心 76%", "cu": None, "cuR": "未揭露", "cx": 45.12, "cxP": "FY2026"}}
    for age, seen in ((0, True), (x.PROFILE_MAX_DAYS, True), (x.PROFILE_MAX_DAYS + 1, False), (-1, False)):
        stamp = (NOW - timedelta(days=age)).strftime("%Y-%m-%dT%H:%M:%SZ")
        path.write_text(json.dumps({"schema": "s", "generated_at": stamp, "rows": rows}), encoding="utf-8")
        assert bool(x.cached_rows(tmp_path, x.PROFILE_FILE, NOW, x.PROFILE_MAX_DAYS)) is seen
    path.write_text("{", encoding="utf-8")
    assert x.cached_rows(tmp_path, x.PROFILE_FILE, NOW, 9) == x.cached_rows(tmp_path, "none.json", NOW, 9) == {}
    assert x.profile(rows["MU"]) == {"pr": "資料中心 76%", "cuR": "未揭露", "cx": 45.1, "cxP": "FY2026"}


def top20(names=("MU", "2059.TW")):
    return {"rows": [{"ticker": names[0]}], "gt20": {"rows": [[1, n] for n in names]}, "bnk": {"items": {"AMD": [], "ETN": []}}}


def test_fit_keeps_the_limit_and_the_top20_names_longest():
    row = {"p12": 1., "pr": "字" * 60, "prR": "因", "ev": [["2026-12-22", "0", "字" * 60, "SEC", ""]], "pe": 9.}
    make = lambda: {s: dict(row) for s in ("MU", "2059.TW", "AMD", "ETN")}
    full = len(pub._jd({**top20(), "x": make()}).encode())
    seen = set()
    for limit in range(full, 100, -7):
        text = x.fit(top20(), make(), limit)
        if text is None:
            break
        assert len(text.encode()) <= limit
        got = json.loads(text)["x"]
        assert got["MU"]["pr"] == got["2059.TW"]["pr"] == row["pr"] and got["MU"]["ev"] == row["ev"]
        seen.add(json.dumps(got["AMD"], sort_keys=True))
    assert len(seen) >= 4


def test_attach_adds_x_to_the_existing_body_and_a_failure_changes_nothing(monkeypatch):
    bodies = {pub.VM_TOP20_KEY: pub._jd(top20()), pub.VM_COMPANY_KEY: pub._jd({"cards": {"MU": {}}}), "other": "kept"}
    monkeypatch.setattr(x, "compose", lambda *a, **k: {"MU": {"p12": 40.2}})
    out = x.attach(bodies)
    assert set(out) == set(bodies) and json.loads(out[pub.VM_TOP20_KEY]) == {**top20(), "x": {"MU": {"p12": 40.2}}}
    monkeypatch.setattr(x, "compose", lambda *a, **k: 1 / 0)
    assert x.attach(bodies) is bodies and x.attach({}) == {}


def test_quoted_dividend_yield_replaces_the_late_statement_value_but_never_a_wrong_unit():
    import earnings_dates as ed

    rng = random.Random(77)
    for _ in range(400):
        paid, quoted = rng.choice([None, round(rng.uniform(.05, 9), 2)]), rng.choice([None, round(rng.uniform(.01, 25), 2)])
        got = x.market_yield(paid, quoted)
        assert got in (quoted, None) and (got is None or not paid or max(got / paid, paid / got) <= 4)
        assert got == quoted or quoted is None or max(quoted / paid, paid / quoted) >= 4
    quotes = [{"symbol": s, "trailingAnnualDividendYield": y, "currency": c, "financialCurrency": c}
              for s, y, c in (("2059.TW", .0089, "TWD"), ("HSBA.L", .0005, "GBp"), ("AMZN", 0.0, "USD"), ("BAD", 3.1, "USD"), ("X", None, "USD"))]
    old = {"MU": [.3, "2026-12-20", "USD"], "OLD": [2.0, "2026-12-01", "USD"], "AMZN": [1.0, "2026-12-22", "USD"]}
    assert ed.update_yields(old, quotes, NOW) == {"MU": [.3, "2026-12-20", "USD"], "2059.TW": [.89, "2026-12-23", "TWD"]}
