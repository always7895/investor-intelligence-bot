"""Gap audit G8: who may stand in the Top20 must not depend on the order of a list, on an old price or on a deal nobody edited."""
import json
import os
import sys
from datetime import date, datetime, timedelta, timezone
from pathlib import Path
from types import SimpleNamespace

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT), str(ROOT / "scripts")]
import bottleneck_top20_v3 as top  # noqa: E402
import build_price_shards as prices  # noqa: E402
import core_primitives as cp  # noqa: E402
import dynamic_pool as dp  # noqa: E402
import global_universe as gu  # noqa: E402
import source_health as health  # noqa: E402
import v342_sec_seal as seal  # noqa: E402
import v345_collect as collect  # noqa: E402
from tests.conftest import mk_facts, mk_pool  # noqa: E402

UTC = timezone.utc
NOW = datetime(2026, 12, 24, 7, 20, tzinfo=UTC)
REGISTRY = json.loads((ROOT / "config/corporate-actions-v1.json").read_text("utf-8"))


def put(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value), "utf-8")


def limiter():
    return collect.SecRateLimiter(max_rps=8.0, clock_fn=lambda: 0.0, sleep_fn=lambda s: None)


# --- one ticker per company --------------------------------------------------------------------------------------

DAILY = ("2026-12-22", "2026-12-23")    # last bar, last fetch


@pytest.mark.parametrize("lines,prices,used,want", [       # volumes and orders of 2026-12-23
    (["ASMLF", "ASML"], {"ASML": (2e9, *DAILY)}, "ASML", "ASML"),                                             # one day the OTC line comes first
    (["ZG", "Z"], {"ZG": (2.8e7, *DAILY), "Z": (1.1e8, *DAILY)}, "ZG", "Z"),                                  # the small class comes first
    (["GOOG", "GOOGL"], {"GOOG": (5.7e9, *DAILY), "GOOGL": (9.2e9, *DAILY)}, "GOOGL", "GOOGL"),               # like volumes: no change
    (["BMO", "GDXU"], {"BMO": (8.2e7, *DAILY), "GDXU": (1.55e8, *DAILY)}, "AIQD", "BMO"),                     # a note of the bank is not the bank
    (["SLTE", "FULC"], {"SLTE": (5e6, *DAILY), "FULC": (5.2e6, "2026-12-14", "2026-12-22")}, "FULC", "SLTE"),  # renamed: the old ticker stopped trading
    (["AATD", "BOLD"], {"BOLD": (1.9e7, *DAILY)}, "BOLD", "BOLD"),                                            # renamed, no prices under the new ticker yet
    (["BEPH", "BEPI"], {"BEP": (2.4e7, *DAILY), "BEPH": (1e5, *DAILY)}, "BEP", "BEP"),                          # the share was missing from the list of 2026-12-24
    (["FISV"], {"FI": (5e8, "2026-12-10", "2026-12-22"), "FISV": (4e8, *DAILY)}, "FI", "FISV"),               # renamed: no bar in the week before the last fetch
    (["FISV"], {"FI": (5e8, "2026-12-10", "2026-12-11")}, "FI", "FISV"),                                      # renamed: the old ticker is not fetched any more
    (["NTTYY", "NPPXF"], {}, "NPPXF", "NTTYY"),                                                               # no prices at all: the order of SEC
])
def test_the_traded_line_stands_for_its_company(tmp_path, lines, prices, used, want):
    root, book = tmp_path / "rt", tmp_path / "Cache"
    put(book / "company_tickers.json", {str(i): {"cik_str": 7, "ticker": t, "title": "N"} for i, t in enumerate(lines)})
    collect.write_stamped_cache(root, "sec_universe", {"records": {"0000000007": {"c": 7, "t": used, "u": "2026-12-01", "st": "UNCLASSIFIED", "sb": "NO_REVENUE_BASIS", "l": None}}}, now=NOW - timedelta(days=1), max_age_hours=96.0)
    collect.write_stamped_cache(root, "universe_prices", {"names": {t: {"dv60": dv, "last": last, "u": u} for t, (dv, last, u) in prices.items()}}, now=NOW, max_age_hours=72.0)
    (root / "config").mkdir(parents=True)

    def fetch(url):
        raise OSError("offline")
    os.utime(book / "company_tickers.json", (NOW.timestamp(), NOW.timestamp()))
    collect._g2(root, NOW, V=fetch, L=limiter(), B=book)
    assert collect._old_payload(root, "sec_universe", NOW)["records"]["0000000007"]["t"] == want


def test_a_ticker_belongs_to_the_company_that_sec_lists_now(tmp_path):
    """WQEY 2026-12: a company that left the list kept its ticker and was judged in the place of the listed one."""
    root, book = tmp_path / "rt", tmp_path / "Cache"
    put(book / "company_tickers.json", {"0": {"cik_str": 7, "ticker": "WQEY", "title": "N"}})
    os.utime(book / "company_tickers.json", (NOW.timestamp(), NOW.timestamp()))
    row = lambda cik, ticker: {"c": cik, "t": ticker, "u": "2026-12-01", "st": "UNCLASSIFIED", "sb": "NO_REVENUE_BASIS", "l": None}
    collect.write_stamped_cache(root, "sec_universe", {"records": {"0000000007": row(7, "WQEY"), "0000000009": row(9, "WQEY"), "0000000011": row(11, "GONE")}}, now=NOW - timedelta(days=1), max_age_hours=96.0)
    records = lambda: collect._old_payload(root, "sec_universe", NOW)["records"]
    (root / "config").mkdir(parents=True)

    def fetch(url):
        raise OSError("offline")
    collect._g2(root, NOW, V=fetch, L=limiter(), B=book)
    assert {int(k): (r["t"], r.get("to")) for k, r in records().items()} == {7: ("WQEY", None), 9: (None, 7), 11: ("GONE", None)}


@pytest.mark.parametrize("former,joined", [("SYSCO CORP", True), ("PERMIAN BASIN ROYALTY TRUST", False)])
def test_a_new_holding_company_keeps_the_reports_of_the_old_one(tmp_path, former, joined):
    """Sysco 2026-12: the ticker moved to a new SEC number without any report, and the company was judged as one without revenue."""
    root, day = tmp_path / "rt", date(2027, 3, 1)
    old, new = mk_facts({"Revenues": [1e9, 1.1e9, 1.2e9, 1.3e9, 1.8e9, 2e9, 2.2e9, 2.5e9]}, cik=5), {"cik": 9, "facts": {"us-gaap": {"Revenues": {"units": {"USD": [{"start": "2026-10-01", "end": "2026-12-31", "val": 2.9e9, "filed": "2027-02-01", "form": "10-Q"}]}}}}}
    for cik, facts in ((5, old), (9, new)):
        gu.write(tmp_path / "Cache/sec_pit", gu.record(facts, cik, day))
    put(root / "data/cache/sec_universe/latest.json", {"records": {"0000000005": {"c": 5, "t": None, "to": 9, "n": former}, "0000000009": {"c": 9, "t": "SYY", "n": "Sysco Holdings Corp"}}})
    with dp.Inputs(root) as inputs:
        before, after, alone = inputs.facts(5), inputs.facts(9), inputs._own_facts(9)
    assert after["cik"] == 9 and before["cik"] == 5
    rows = lambda facts: sum(len(r) for tags in facts["facts"].values() for body in tags.values() for r in body["units"].values())
    assert rows(after) == rows(alone) + rows(before) * joined > 0
    assert (gu.facts_metrics(after, 9, day) is not None) == joined


def test_a_member_with_a_new_ticker_keeps_its_seat(tmp_path, monkeypatch):
    """It used to leave as UNAVAILABLE and had to beat the last member by 3 points to come back."""
    cfg = dp.load_config()
    pool = {s: mk_pool(s, 90 - i, i + 1) for i, s in enumerate([f"S{n:02d}" for n in range(29)] + ["FI"] + [f"X{n}" for n in range(5)])}
    ledger = dp.advance(None, "2026-12-21", pool, 0, cfg)
    ledger.update(model_version=cfg["rotation"]["model_version"], names={s: pool[s]["name"] for s in ledger["order"]}, last_scores={}, last_ranks={})
    put(tmp_path / "data/cache/active_pool_ledger.json", {"days": {"2026-12-21": ledger}})
    put(tmp_path / "data/cache/active_pool.json", {"members": [{"symbol": s, "cik": pool[s]["cik"], "rank": i} for i, s in enumerate(ledger["order"], 1)]})
    today = {**{s: c for s, c in pool.items() if s != "FI"}, "FISV": {**pool["FI"], "symbol": "FISV"}}
    monkeypatch.setattr(dp, "_cand_ids", lambda *a: [])
    monkeypatch.setattr(dp, "evaluate_us", lambda inp, ids, days, pinned=(): {d: dict(today) for d in days})
    monkeypatch.setattr(dp, "_eval_global", lambda gu, inp, days, pinned: {d: {} for d in days})
    monkeypatch.setattr(dp, "_eval_tw", lambda inp, day: {})
    monkeypatch.setattr(dp, "dedupe_listings", lambda c: c)
    [doc] = dp.run_days(SimpleNamespace(cfg=cfg, root=tmp_path, records={}), ["2026-12-22"], tmp_path)
    entry = json.loads((tmp_path / "data/cache/active_pool_ledger.json").read_text("utf-8"))["days"]
    assert entry["2026-12-22"]["exited"] == {} and entry["2026-12-22"]["changes"] == 0
    assert entry["2026-12-22"]["order"] == [{"FI": "FISV"}.get(s, s) for s in ledger["order"]]
    assert entry["2026-12-22"]["entered_on"]["FISV"] == "2026-12-21" and "FI" in entry["2026-12-21"]["order"], "history stays as it was"
    assert [m["symbol"] for m in doc["members"]].count("FISV") == 1


# --- prices ------------------------------------------------------------------------------------------------------

def test_waiting_foreign_names_get_their_price_before_older_files(tmp_path):
    """A name is out after 10 days without a price; the best ones wait in the pool file and must not queue behind thousands."""
    old = [f"A{i:03d}.NS" for i in range(50)]
    collect.write_stamped_cache(tmp_path, "nonsec_fundamentals", {"symbols": {s: {} for s in [*old, "BSE.NS"]}}, now=NOW, max_age_hours=96.0)
    for s in [*old, "BSE.NS"]:
        put(tmp_path / "data/cache/universe_prices/bars" / cp.bar_cache_name(s), [])
    put(tmp_path / "data/cache/active_pool.json", {"members": [{"symbol": "AMAT", "rank": 1}], "waiting_global": ["BSE.NS"]})
    names = {**{s: {"u": "2026-12-01"} for s in old}, "BSE.NS": {"u": "2026-12-13"}}
    order = [s for s in collect._global_price_targets(tmp_path, NOW, names) if s in names]
    assert order[0] == "BSE.NS" and len(order) == 51


@pytest.mark.parametrize("days,late", [(1, False), (6, False), (7, True), (14, True)])
def test_a_pool_that_stands_still_is_reported(tmp_path, monkeypatch, days, late):
    """No new US closes: the hourly run goes on with the old session and stamps the file anew, and after 14 days the Top20 is gone."""
    today = datetime.now(UTC).date()
    asof = str(today - timedelta(days))

    class Frozen:
        cfg, records, filings, root = dp.load_config(), {"1": {"t": "AMAT"}}, {"AMAT": {"u": asof}}, tmp_path
        trading_days = staticmethod(lambda: [asof])
        pending_for = staticmethod(lambda day: {})
        __enter__, __exit__ = (lambda s: s), (lambda s, *e: None)
    row = {"symbol": "AMAT", "rank": 1, "score": 86.0, "cik": 6951}
    put(tmp_path / "data/cache/active_pool.json", {"asof": asof, "generated_at": f"{asof}T22:00:00Z", "members": [row], "global_top20": [row], "top_n": 20})
    put(tmp_path / "data/cache/active_pool_ledger.json", {"days": {asof: {"model_version": Frozen.cfg["rotation"]["model_version"], "order": ["AMAT"], "exited": {}}}})
    monkeypatch.setattr(dp, "Inputs", lambda *a, **k: Frozen())
    monkeypatch.setattr(dp, "_cand_ids", lambda *a: [])
    monkeypatch.setattr(dp, "_eval_1d", lambda *a: {"AMAT": {**row, "eligible": True, "ready": True, "basis": "V5_CONTINUOUS", "name": "A", "market": "US", "flags": [], "liquidity": {}}})
    dp.seal_job(tmp_path, datetime.now(UTC))
    doc = json.loads((tmp_path / "data/cache/active_pool.json").read_text("utf-8"))
    now = datetime.now(UTC)
    assert doc["asof"] == asof and doc["generated_at"] > f"{now - timedelta(minutes=5):%Y-%m-%dT%H:%M:%SZ}", "written now, for an old session"
    assert cp.pool_stale(doc, now) == (f"{asof}T21:00" if late else None)
    assert collect.stale_lines(tmp_path, now) == [f"STALE active_pool: generated {asof}T21:00"] * late


def test_the_reports_of_a_member_are_read_every_day(tmp_path, monkeypatch):
    """24 Dec 2026: PLTR and CORT stood in the Top20 with figures read 6.5 days before; a new quarter could wait a week."""
    root, book = tmp_path / "rt", tmp_path / "Cache/sec_companyfacts"
    put(root / "data/cache/active_pool.json", {"members": [{"symbol": "PLTR", "rank": 1}, {"symbol": "6857.T", "rank": 2}]})
    put(book / "company_tickers.json", {str(c): {"cik_str": c, "ticker": t, "title": t} for c, t in ((1, "PLTR"), (2, "OTHER"))})
    asked = []

    def sec(url):
        asked.append(int(url.rsplit("CIK", 1)[1][:10]))
        return json.dumps({"cik": asked[-1], "facts": {}}).encode()

    def run(days):
        now = NOW + timedelta(days)
        os.utime(book / "company_tickers.json", (now.timestamp(), now.timestamp()))
        asked.clear()
        collect.collect_sec_companyfacts(root, now, fetch=sec, limiter=limiter(), cache_dir=book)
        return list(asked)
    assert [run(0), run(.5), run(1.1), run(2.2)] == [[1, 2], [], [1], [1]]

    quarters = [{"asOfDate": d, "currencyCode": "JPY", "reportedValue": {"raw": 1e9}} for d in ("2025-06-30", "2025-09-30", "2025-12-31", "2026-03-31", "2026-06-30", "2026-09-30")]
    names = ["6857.T", "9999.T"]
    collect._write_nonsec_store(root, {"symbols": {s: {"quarterlyTotalRevenue": quarters} for s in names}, "fetched_at": dict.fromkeys(names, "2026-12-22T07:00:00Z")}, {}, now=NOW, max_age_hours=96.0, source_meta={})
    monkeypatch.setattr(collect, "rights_gate", lambda *a: None)
    monkeypatch.setattr(gu, "select_nonsec_batch", lambda *a, **k: (list(names), 0, 2))

    def yahoo(url):
        asked.extend(s for s in names if s in url)
        raise OSError("offline")
    asked.clear()
    collect.collect_nonsec_fundamentals(root, NOW + timedelta(hours=2), fetch=yahoo, sleep_fn=lambda s: None)
    assert asked == ["6857.T"]


@pytest.mark.parametrize("day,reason", [("2027-02-18", None), ("2027-02-27", None), ("2027-02-28", "13F 停在 2026-09-30"), ("2027-06-01", "13F 停在 2026-09-30")])
def test_a_fund_that_files_no_new_quarter_is_not_healthy(day, reason):
    """The job reads the old filing again every 20 hours and calls it complete; the lines on the cards vanish after 200 days."""
    now = datetime.fromisoformat(f"{day}T06:00:00+00:00")
    assert health._holdings({"refresh_status": "COMPLETE", "filing": {"period": "2026-09-30"}}, now) == reason


def test_a_tracked_stock_keeps_its_split_after_it_left_the_exchange(monkeypatch):
    """Stored closes 1000, 1100, split 10:1, 110, 120: +20 %, and -88 % once the split was thrown away 30 days after the delisting."""
    import tests.test_options_and_collectors as jobs
    case, kept = jobs.CollectorJobTests("test_0"), []
    case.setUp()
    try:
        put(case.root / "data/cache/track_record.jsonl", {"d": str(jobs.ai.date() - timedelta(200)), "rows": [{"s": "GONE"}, {"s": "2330.TW"}]})
        monkeypatch.setattr(prices, "prune_bars", lambda folder, live, *a: kept.append(live) or [])
        case.job()
    finally:
        case.doCleanups()
    assert {"GONE", "2330.TW", "BBB"} <= kept[0]
    assert "GONE" not in collect._global_price_targets(case.root, jobs.ai), "it is kept, not fetched every day"


# --- mergers -----------------------------------------------------------------------------------------------------

def recent(rows):
    keys = "form filingDate accessionNumber primaryDocument items".split()
    return {k: [r[i] for r in rows] for i, k in enumerate(keys)}


LETTER = ("425", "2027-01-05", "0000000001-27-000001", "l.htm", "")
END = "Item 1.02 Termination of a Material Definitive Agreement. "
CASES = {  # 8-K items, text, a Form 25 beside it -> status; wording as in ANSYS 2025-07-17, Albertsons 2024-12-11, Spirit 2022-07-28
    "closed": ("1.02,2.01,3.01,5.01", END + "the Company terminated the Credit Agreement", True, "CLOSED"),
    "control changed, still listed": ("2.01,5.01", "", False, None),
    "called off": ("1.01,1.02", "Item 1.01 Entry. The disclosure under Item 1.02 is incorporated. " + END + "sent a notice terminating its Agreement and Plan of Merger", False, "TERMINATED"),
    "a new buyer the same day": ("1.01,1.02", "Item 1.01 Entry. Spirit entered into an Agreement and Plan of Merger with JetBlue. " + END + "terminated the Merger Agreement with Frontier. each share of Spirit’s common stock will be converted into the right to receive $33.50", False, "SIGNED"),
    "a new buyer in other words": ("1.01,1.02", "Item 1.01 Entry. Spirit entered into definitive agreements with Voyager Parent, LLC and Voyager Merger Sub, Inc. " + END + "terminated the Merger Agreement with Frontier", False, ""),  # Everi, 2024-07-26
    "a loan was repaid": ("1.02", END + "repaid all obligations under the Credit Agreement", False, ""),
}


@pytest.mark.parametrize("name", CASES)
def test_the_companys_own_filings_tell_how_a_merger_ended(name):
    items, text, form25, status = CASES[name]
    rows = [("8-K", "2027-04-15", "0000000001-27-000009", "e.htm", items), LETTER] + [("25-NSE", "2027-04-15", "0000000001-27-000010", "x.xml", "")] * form25
    reads = []

    def get(url):
        reads.append(url)
        return text.encode()
    today, who = date(2027, 6, 30), "Spirit Airlines, Inc."
    got = collect.merger_end(recent(rows), 1, today, get, None, who)
    assert got == ({} if status is None else {"me": [["2027-04-15", status, "1/000000000127000009/e.htm"]]})
    assert collect.merger_end(recent(rows), 1, today, get, got.get("me"), who) == got and len(reads) <= 1, "a text is read once"
    if "1.01" not in items:
        assert collect.merger_end(recent(rows[:1]), 1, today, get, None, who) == {}, "no merger on file: nothing to read"

    def fail(url):
        raise OSError
    assert collect.merger_end(recent(rows), 1, today, fail, None, who) == (got if status == "CLOSED" else {}), "an unread text is tried again"


SIGNED = "Item 1.01 Entry into a Material Definitive Agreement. "
PAID = " (each, a “Share”) outstanding at the Effective Time (other than Shares held in treasury) will be converted into the right to receive "


@pytest.mark.parametrize("name,text,sold", [    # wording of 2023 to 2026: RYTM (found only this way), CRWD, APP, Hess, EROK, a subsidiary, a loan
    ("RHYTHM PHARMACEUTICALS, INC.", "Rhythm Pharmaceuticals, Inc. (the “Company”) entered into an Agreement and Plan of Merger with AstraZeneca Finance and Holdings Inc., a Delaware corporation (“Parent”). each share of the common stock of the Company" + PAID + "$128.00 in cash", True),
    ("CrowdStrike Holdings, Inc.", "CrowdStrike Holdings, Inc., a Delaware corporation (“ Parent ”), entered into an Agreement and Plan of Merger with Zscaler, Inc. (the “ Company ”). each share of common stock of the Company" + PAID + "1.135 shares of Parent", False),
    ("AppLovin Corp", "AppLovin entered into a Merger Agreement with Criteo. each share of Criteo’s common stock" + PAID + "cash", False),
    ("HESS CORP", "Hess Corporation entered into an Agreement and Plan of Merger with Chevron. each share of common stock of Hess" + PAID + "1.0250 shares of Chevron", True),
    ("EagleRock Land, LLC", "EagleRock Land, LLC (the “Company”) entered into a Merger Agreement with Texas Pacific Land Corporation (“Parent”). each share of common stock of Parent" + PAID + "one Holdco share; each Class A share representing interests in the Company" + PAID + "0.0831 Holdco shares", True),
    ("Acme Inc.", "Acme Inc. (the “Company”) and its subsidiary Widget Corp. entered into a Merger Agreement with Bolt (“Buyer”). each share of Widget common stock" + PAID + "cash", False),
    ("Acme Inc.", "Acme Inc. entered into a Credit Agreement. each lender has the right to receive interest", False),
    # two of six real buyers that were read as sold: 2018-03-19 and 2019-11-29. They stand in the exception, or in the sentence about awards
    ("KLA CORP", "KLA-Tencor Corporation entered into an Agreement and Plan of Merger with Orbotech Ltd. each ordinary share of Orbotech (the “Orbotech Shares”) issued and outstanding immediately prior to the Effective Time (other than shares of Orbotech Common Stock owned by KLA-Tencor, Orbotech or their subsidiaries) will be deemed transferred in exchange for the right to receive $38.86 in cash and 0.25 of a share of KLA-Tencor", False),
    ("SCHWAB CHARLES CORP", "The Charles Schwab Corporation entered into an Agreement and Plan of Merger with TD Ameritrade Holding Corporation. each outstanding restricted stock unit award with respect to shares of TD Ameritrade Common Stock, whether vested or unvested, will be assumed by Schwab and become a restricted stock unit award with respect to shares of Schwab Common Stock. each share of TD Ameritrade Common Stock" + PAID + "1.0837 shares of Schwab", False),
])
def test_the_signing_day_tells_who_is_bought(name, text, sold):
    """The proxy that used to be the first sign comes one to three months later."""
    rows = recent([("8-K", "2026-12-15", "0000000001-26-000009", "s.htm", "1.01,8.01")])
    got = collect.merger_end(rows, 1, date(2026, 12, 24), lambda url: (SIGNED + text).encode(), None, name)
    assert [r[1] for r in got["me"]] == ["SIGNED" * sold]
    record = {"XYZ": got}
    assert dp.filed_targets(record, {"entries": []}, "2026-12-24") == ({"XYZ": {"announced_on": "2026-12-15"}} if sold else {})
    assert dp.filed_targets(record, {"entries": []}, "2026-12-14") == {}, "no look-ahead"
    assert dp.filed_targets(record, {"entries": []}, "2027-06-01") == {}, "a sale without a proxy or a letter after 150 days was read wrongly"
    record["XYZ"]["ml"] = ["425", "2026-12-16", "l", 0]
    assert dp.filed_targets(record, {"entries": []}, "2026-12-24") == {}, "its own letter says that another company is bought"
    del record["XYZ"]["ml"]
    record["XYZ"]["mt"] = ["DEFM14A", "2027-02-01", "p", 0]
    assert ("XYZ" in dp.filed_targets(record, {"entries": []}, "2027-06-01")) == sold


def runtime(tmp_path, *deals):
    root, book = tmp_path / "rt", tmp_path / "Cache/sec_companyfacts"
    put(root / "config/corporate-actions-v1.json", {"schema_version": 1, "entries": [e for e in REGISTRY["entries"] if e["target_symbol"] in deals]})
    put(root / "data/cache/active_pool.json", {"members": [{"symbol": "MU", "rank": 1}]})

    def run(now, rows, listed=True, text=""):
        put(book / "company_tickers.json", {str(i): {"cik_str": c, "ticker": t, "title": t} for i, (t, c) in enumerate([("MU", 723125), *[(d, 1) for d in deals if listed]])})
        os.utime(book / "company_tickers.json", (now.timestamp(), now.timestamp()))

        def fetch(url):
            if "/submissions/" not in url:
                return text.encode()
            cik = int(url.rsplit("CIK", 1)[1][:10])
            return json.dumps({"cik": cik, "name": "Co", "filings": {"recent": recent(rows if cik == 1 else [])}}).encode()
        collect.collect_sec_filings(root, now, fetch=fetch, limiter=limiter(), cache_dir=book, force=True)
        return seal.actions(root, now)
    return root, run


def test_a_closed_deal_never_comes_back_to_the_buyers_card(tmp_path):
    root, run = runtime(tmp_path, "RXO")
    assert run(NOW, [LETTER[:1] + ("2026-12-02",) + LETTER[2:]])["CHRW"][1] == "PENDING"
    closed = [("8-K", "2027-04-15", "0000000001-27-000009", "e.htm", "2.01,3.01,5.01"), ("25-NSE", "2027-04-15", "0000000001-27-000010", "x.xml", "")]
    day = datetime(2027, 4, 16, 7, 20, tzinfo=UTC)
    for days, listed in ((0, True), (60, True), (90, False), (300, False)):     # the 8-K leaves the 45-day list, then RXO leaves the SEC list
        notes = run(day + timedelta(days), closed, listed)
        assert not {"CHRW", "RXO"} & set(notes), f"{days} days later the card says the deal is pending: {notes}"
    assert top.pending_targets(top.load_actions(root / "config/corporate-actions-v1.json", today=date(2027, 4, 15))) == {}
    assert "RXO" in top.pending_targets(top.load_actions(root / "config/corporate-actions-v1.json", today=date(2027, 4, 14))), "no look-ahead"


def test_a_target_whose_deal_was_called_off_is_free_everywhere(tmp_path):
    root, run = runtime(tmp_path, "LITE")
    rows = [("8-K", "2027-06-01", "0000000001-27-000020", "t.htm", "1.02"), LETTER]
    assert run(datetime(2027, 5, 30, 7, 20, tzinfo=UTC), rows)["LITE"][1] == "PENDING"
    now = datetime(2027, 6, 2, 7, 20, tzinfo=UTC)
    assert run(now, rows, text=END + "Lumentum and Marvell agreed to terminate the Merger Agreement") == {}
    assert top.pending_targets(top.load_actions(root / "config/corporate-actions-v1.json", today=now.date())) == {}
    with dp.Inputs(root) as inputs:
        assert inputs.pending_for(now.date()) == {} and "LITE" in inputs.pending_for(date(2027, 5, 31))


def test_a_proxy_target_is_free_after_the_end_and_bound_again_by_a_new_deal():
    """Spirit 2022: Frontier called off and JetBlue signed within hours; older signs of the first deal must not count for or against the second."""
    first = {"mt": ["DEFM14A", "2026-10-01", "p", 1], "ml": ["425", "2026-10-05", "l", 1]}
    ends = [["2027-01-10", "TERMINATED", "q"], ["2027-01-05", "", "r"]]
    pending = lambda record, day: list(dp.filed_targets({"SAVE": record}, {"entries": []}, day)) == ["SAVE"]
    assert pending({**first, "me": ends}, "2027-01-09") and not pending({**first, "me": ends}, "2027-01-10")
    again = {**first, "me": [["2027-02-01", "SIGNED", "s"], *ends]}
    assert not pending(again, "2027-01-31") and pending(again, "2027-02-01")
    assert pending({"ma": [["PREM14A", "2027-03-01", "n"]], "me": ends}, "2027-03-02") and not pending({"ma": [["PREM14A", "2027-01-02", "n"]], "me": ends}, "2027-03-02")


@pytest.mark.parametrize("name,legend,target", [      # the legends of 2026-12: LITE, MRVL, AA, D; DJT has none
    ("Lumentum Holdings Inc.", "Subject Company: Lumentum Holdings Inc. Commission File No.: 001-36861", 1),
    ("Marvell Technology, Inc.", "Subject Company: Lumentum Holdings Inc. Commission File No.: 333-300349", 0),
    ("Alcoa Corp", "Subject Company: South32 Limited (Commission File No. 333-298679)", 0),
    ("DOMINION ENERGY, INC", "Subject Company: Dominion Energy, Inc. File No. of Related Registration Statement (Form S-4): 333-297351", 1),
    ("Trump Media & Technology Group Corp.", "filed by TMTG with the SEC", None),
])
def test_a_merger_letter_names_who_is_bought(name, legend, target):
    rows = recent([LETTER])
    got = collect.merger_role(rows, 1, date(2027, 1, 6), lambda url: legend.encode(), name)
    assert got.get("ml", [None])[-1] == target
    record = {"XYZ": {"ma": [["425", "2027-01-05", "p"]], **got}}
    doc = {"entries": []}
    assert list(dp.filed_targets(record, doc, "2027-01-06")) == ["XYZ"] * (target == 1)
    assert dp.deal_review(record, doc) == ("XYZ" if target is None else ""), "only an unknown role needs a person"
    kept = ["425", "2026-12-20", "old", 1]
    assert collect.merger_role(rows, 1, date(2027, 1, 6), lambda url: b"no legend here", name, kept) == {"ml": kept}
