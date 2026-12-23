"""v19.5.0 owner F: macro rotation, SEC growth list and consensus."""
from __future__ import annotations

import copy
import json
import os
import random
import sys
import time
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import core_primitives as cp  # noqa: E402
import industry_rotation as ir  # noqa: E402
import revenue_consensus_quarterly as rcq  # noqa: E402
import sec_core_b33 as b33  # noqa: E402

TODAY = date(2026, 12, 23)


# --- 13F is optional display data -------------------------------------------------

def _book(**change):
    doc = {
        "schema_version": 2, "refresh_status": "COMPLETE", "positions": [{"ticker": "MU"}], "long_book_usd": 5e8, "prior_filing": {"x": 1},
        "filing": {"accession": "a", "period": "2026-09-30", "filed": "2026-11-16", "reconciliation": {"status": "RECON_OK"}},
    }
    return {**doc, **change}


@pytest.mark.parametrize("doc,now,reason", [
    (_book(), "2027-04-18", None),
    (_book(), "2027-04-19", "ORIGINAL_13F_LATEST_QUARTER_STALE"),
    (_book(positions=[], long_book_usd=0.0), "2026-12-23", "ORIGINAL_13F_REQUIRED_HOLDINGS_UNVERIFIED"),
    (_book(filing={**_book()["filing"], "reconciliation": {"status": "CONFIDENTIAL_OMITTED"}}), "2026-12-23", "ORIGINAL_13F_REQUIRED_HOLDINGS_UNVERIFIED"),
    (_book(filing="broken"), "2026-12-23", "UNEXPECTED_EXCEPTION"),
])
def test_13f_never_stops_a_publication(tmp_path, monkeypatch, capsys, doc, now, reason):
    path = tmp_path / "13f.json"
    path.write_text(json.dumps(doc), "utf-8")
    os.utime(path, (time.time() - 60,) * 2)
    monkeypatch.setattr(b33, "OFFSLOT_13F", path)
    monkeypatch.setattr(b33, "log", lambda text: None)
    run = b33.Run()
    run.now = datetime.fromisoformat(now + "T09:00:00+00:00")
    assert b33.run_step("leopold_13f", run) == 0
    line = capsys.readouterr().out.splitlines()[0]
    book = run.mem["leopold"]
    if reason is None:
        assert line.startswith("B32_STEP leopold_13f OK") and book["positions"]
    else:
        assert line == f"B32_STEP leopold_13f DEGRADED_OPTIONAL {reason}"
        assert book["positions"] == [] and book["filing"] is None


# --- consensus: next four quarters from the analysts' fiscal-year totals -----------

def _quarter_ends(anchor, n):
    return [anchor + timedelta(days=round(91.3 * i)) for i in range(1, n + 1)]


def _consensus(base, anchor, quarters, years):
    row = lambda end, revenue: {"period": "x", "end": end.isoformat(), "revenue": revenue, "analysts": 9, "currency": "USD", "scope": "CONSOLIDATED"}
    return {"symbol": "T", "captured_at": "2026-12-23T01:00:00Z", "currency": "USD",
            "quarters": [row(*q) for q in quarters], "years": [row(*y) for y in years]}


def test_consensus_reproduces_analyst_year_totals():
    rng = random.Random(1951)
    for _ in range(400):
        anchor = date(2026, 10, 25)
        base = [rng.uniform(80, 120) for _ in range(4)]
        growth = rng.uniform(-0.3, 0.6)
        truth = [v * (1 + growth) * rng.uniform(0.85, 1.15) for v in base]
        truth += [v * (1 + rng.uniform(-0.2, 0.6)) for v in truth]
        ends = _quarter_ends(anchor, 8)
        left = rng.randint(1, 4)  # quarters still open in the current fiscal year
        timeline = base + truth
        years = [(ends[left - 1], sum(timeline[left:left + 4])), (ends[left + 3], sum(timeline[left + 4:left + 8]))]
        known = rng.randint(1, 2)
        out = rcq._l2({"consensus": _consensus(base, anchor, list(zip(ends[:known], truth)), years)}, base, anchor, "USD", TODAY)
        assert "label" not in out and out["f"][:known] == pytest.approx(truth[:known])
        # the current fiscal year always adds up to what the analysts say
        assert sum(base[left:]) + sum(out["f"][:left]) == pytest.approx(years[0][1])
        # and one flat growth rate is recovered exactly
        flat = [v * (1 + growth) for v in base] + [v * (1 + growth) ** 2 for v in base]
        years = [(ends[left - 1], sum((base + flat)[left:left + 4])), (ends[left + 3], sum((base + flat)[left + 4:left + 8]))]
        out = rcq._l2({"consensus": _consensus(base, anchor, list(zip(ends[:known], flat)), years)}, base, anchor, "USD", TODAY)
        assert out["f"] == pytest.approx(flat[:4])


def test_consensus_amat_uses_fiscal_2027_and_labels_extrapolation():
    base, anchor = [8.4e9, 8.6e9, 8.7e9, 8.75e9], date(2026, 10, 25)
    quarters = [(date(2027, 1, 31), 11.12e9), (date(2027, 4, 30), 11.65e9)]
    entry = _consensus(base, anchor, quarters, [(date(2027, 10, 31), 48.17e9)])
    assert sum(rcq._l2({"consensus": entry}, base, anchor, "USD", TODAY)["f"]) == pytest.approx(48.17e9)
    for years in ([], [(date(2027, 10, 31), 20e9)], [(date(2027, 12, 15), 48.17e9)]):  # absent, below the two quarters, misaligned
        out = rcq._l2({"consensus": _consensus(base, anchor, quarters, years)}, base, anchor, "USD", TODAY)
        assert out["label"] == "分析師共識2季＋外推2季" and len(out["f"]) == 4
    one = rcq._l2({"consensus": _consensus(base, anchor, quarters[:1], [])}, base, anchor, "USD", TODAY)
    assert one["label"] == "分析師共識1季＋外推3季"


def test_consensus_collector_keeps_fiscal_years():
    trend = [{"period": p, "endDate": e, "revenueEstimate": {"avg": v, "numberOfAnalysts": n}}
             for p, e, v, n in (("0q", "2027-01-31", 11e9, 27), ("+1q", "2027-04-30", 12e9, 27), ("0y", "2027-10-31", 48e9, 35), ("+1y", "2028-10-31", 58e9, 2))]
    raw = {"quoteSummary": {"result": [{"earningsTrend": {"trend": trend}, "financialData": {"financialCurrency": "USD"}}]}}
    entry = rcq.extract_quarterly_consensus("AMAT", raw, datetime(2026, 12, 23, tzinfo=timezone.utc))
    assert [y["period"] for y in entry["years"]] == ["0y"]  # a year with two analysts is not a consensus
    assert rcq.validate_consensus_entry(entry, "AMAT")
    assert not rcq.validate_consensus_entry({**entry, "years": [{**entry["years"][0], "revenue": None}]}, "AMAT")


# --- card metrics: untagged debt is not zero debt ----------------------------------

def _facts(debt, interest=0.0, equity=1000.0):
    flow = lambda v: [{"form": "10-K", "start": "2025-10-01", "end": "2026-09-30", "val": v, "filed": "2026-11-01"}]
    stock = lambda v, end="2026-09-30": [{"form": "10-K", "end": end, "val": v, "filed": "2026-11-01"}]
    tags = {"Revenues": flow(2000.0), "OperatingIncomeLoss": flow(200.0), "DepreciationDepletionAndAmortization": flow(50.0), "InterestExpense": flow(interest),
            "Assets": stock(3000.0), "StockholdersEquity": stock(equity), "CashAndCashEquivalentsAtCarryingValue": stock(100.0)}
    for tag, value in debt.items():
        tags[tag] = stock(*value) if isinstance(value, tuple) else stock(value)
    return {"facts": {"us-gaap": {t: {"units": {"USD": rows}} for t, rows in tags.items()}}}


@pytest.mark.parametrize("debt,total", [
    ({"LongTermDebtNoncurrent": 300.0, "LongTermDebtCurrent": 20.0, "ShortTermBorrowings": 80.0}, 400.0),
    ({"LongTermDebtNoncurrent": 300.0, "DebtCurrent": 100.0, "ShortTermBorrowings": 80.0, "LongTermDebtCurrent": 20.0}, 400.0),
    ({"ConvertibleNotesPayable": 250.0}, 250.0),
    ({"LongTermDebt": (400.0, "2026-06-30")}, 400.0),
    ({"LongTermDebt": (400.0, "2025-01-31")}, 0.0),
    ({}, 0.0),
])
def test_card_counts_every_tagged_debt(debt, total):
    row = rcq.compute(_facts(debt), None, TODAY)
    assert row["nde"][0] == round((total - 100.0) / 250.0, 2)
    assert row["roic"][0] == round(200.0 * 0.79 / (total + 1000.0 - 100.0) * 100, 1)


def test_card_withholds_when_interest_shows_untagged_debt():
    rng = random.Random(1952)
    for _ in range(200):
        debt, interest = rng.choice([0.0, rng.uniform(1, 500)]), rng.uniform(0, 60)
        row = rcq.compute(_facts({"LongTermDebtNoncurrent": debt} if debt else {}, interest), None, TODAY)
        hidden = interest > max(0.02 * 200.0, 0.2 * debt)
        assert (row["nde"] == row["roic"] == "NO_LIABILITIES") == hidden
        assert isinstance(row["roe"], str) is False or row["roe"] == "NO_NET_INCOME_TTM"


def test_facts_index_ignores_the_frozen_v3_cache(tmp_path, monkeypatch):
    import build_price_shards as ps
    import v345_collect as vc
    root, cache = tmp_path / "rt", tmp_path / "Cache"
    doc = lambda shares, end, filed: {"cik": 1045810, "facts": {"dei": {"EntityCommonStockSharesOutstanding": {"units": {"shares": [
        {"form": "10-Q", "end": end, "val": shares, "filed": filed}]}}}}}
    for path, body in ((root / "data/cache/v3/companyfacts", doc(24.1e9, "2026-08-21", "2026-08-26")), (cache / "sec_companyfacts/ciks", doc(24.0e9, "2026-12-07", "2026-12-09"))):
        path.mkdir(parents=True)
        (path / "CIK0001045810.json").write_text(json.dumps(body), "utf-8")
    (root / "data/cache/v21").mkdir(parents=True)
    (root / "data/cache/v21/company_tickers_exchange.json").write_text(json.dumps({"fields": ["cik", "name", "ticker", "exchange"], "data": [[1045810, "NVIDIA", "NVDA", "Nasdaq"]]}), "utf-8")
    monkeypatch.setattr(vc, "companyfacts_cache_dir", lambda rt: cache / "sec_companyfacts")
    assert rcq.facts_index(root, datetime(2026, 12, 23, tzinfo=timezone.utc))["NVDA"][1].parent.name == "ciks"
    got = ps._C(["NVDA"], a=root / "data/cache/v21/company_tickers_exchange.json", root=root, today=TODAY)
    assert got["NVDA"]["shares"] == 24.0e9


def test_registry_keeps_the_symbol_list_only(tmp_path):
    config = json.loads((ROOT / "config/revenue-guidance-v1.json").read_text("utf-8"))
    assert set(config) == {"schema", "consensus_enabled", "symbols"} and {"NVDA", "MU", "000660.KS"} <= set(config["symbols"])
    assert set(config["symbols"]) <= set(rcq.registry_symbols()) and rcq.registry_consensus_enabled()


# --- rotation ----------------------------------------------------------------------

def _split_factor(tmp_path, monkeypatch, now, prior, restated):
    import global_universe as gu
    monkeypatch.setattr(ir, "_pit_dir", lambda root: tmp_path)
    rows = [{"end": "2025-09-30", "val": prior, "filed": "2025-11-01"}, {"end": "2025-09-30", "val": restated, "filed": "2026-11-01"}]
    monkeypatch.setattr(gu, "read", lambda folder, cik: {"facts": {"us-gaap": {"WeightedAverageNumberOfDilutedSharesOutstanding": {"units": {"shares": rows}}}}})
    return ir.load_split_factors(tmp_path, TODAY, {7: {"val": now, "end": "2026-09-30"}}, {7: {"val": prior, "end": "2025-09-30"}}).get(7)


def test_ordinary_share_growth_is_never_a_split(tmp_path, monkeypatch):
    rng = random.Random(1953)
    for _ in range(300):
        prior, growth = rng.uniform(1e7, 1e9), rng.uniform(-0.1, 0.12)
        factor = _split_factor(tmp_path, monkeypatch, prior * (1 + growth), prior, prior)
        assert factor is None
        assert ir._split_adj_ratio(prior * (1 + growth), prior, split_factor=factor) == pytest.approx(growth)
    for k in (1.05, 1.5, 2.0, 10.0, 0.1):  # a real split restates the prior quarter
        assert _split_factor(tmp_path, monkeypatch, 1e8 * k * 1.02, 1e8, 1e8 * k) == k


def test_total_revenues_win_over_the_partial_contract_tag():
    contract, total = "RevenueFromContractWithCustomerExcludingAssessedTax", "Revenues"
    frames = {
        (contract, "CY2026Q3"): {1: 200.0, 2: 90.0, 3: 50.0}, (total, "CY2026Q3"): {1: 228.0, 3: 60.0},
        (contract, "CY2025Q3"): {1: 7.0, 2: 80.0, 3: 40.0}, (total, "CY2025Q3"): {1: 240.0},
    }
    fetch = lambda url: json.dumps({"data": [{"cik": c, "val": v} for c, v in next(rows for (tag, period), rows in frames.items() if f"/{tag}/" in url and period in url).items()]}).encode()
    now, prior = ir._frames([contract, total], "CY2026Q3", "CY2025Q3", fetch, ir.load_config(), [], {})
    assert (now[1]["val"], prior[1]["val"]) == (228.0, 240.0)
    assert (now[2]["val"], prior[2]["val"]) == (90.0, 80.0)
    assert (now[3]["val"], prior[3]["val"]) == (50.0, 40.0)  # only the contract tag exists in both years


def test_taiwan_baskets_are_pure_play_or_absent():
    industries = {i["industry_id"]: i for i in ir.load_config()["industries"]}
    assert "tw_industry" not in industries["quantum_computing_cryo_sensing"]
    assert "2454" not in industries["autonomous_lidar_edge_ai"]["tw_tickers"]


def _rotation(gap=0.0, taiwan=None, today=TODAY):
    """One three-company industry, revenue and backlog up 30%, inventory `gap` points faster than revenue."""
    config = copy.deepcopy(ir.load_config())
    config["industries"] = [{**config["industries"][0], "tickers": ["AA", "BB", "CC"], "ppi": [], "tw_tickers": ["1", "2", "3"], "tw_industry": []}]
    config["thresholds"]["min_frame_rows"] = 1
    now = {"RevenueFrom": 1.3e9, "RevenueRemaining": 1.3e9, "InventoryNet": 1e9 * (1.3 + gap / 100)}

    def fetch(url):
        value = next((v for k, v in now.items() if k in url), None)
        if value is None:
            return b'{"data":[]}'
        return json.dumps({"data": [{"cik": c, "val": 1e9 if "2025" in url else value} for c in (1, 2, 3)]}).encode()
    return ir.build_rotation(config, fetch_sec=fetch, post_bls=lambda *a: '{"status":"REQUEST_SUCCEEDED"}', today=today, bls_cache=None, member_cache=None,
                             sic_map={}, fetch_twse=taiwan, tickers={1: "AA", 2: "BB", 3: "CC"})


@pytest.mark.parametrize("gap", [0.5, 4.8, 9.9, 10.1, 25.0])
def test_risk_line_and_independence_match_the_engine(gap):
    card = _rotation(gap)["macro_candidates"][0]
    relief = "緩解訊號來源：無" not in card["outlook_12_36m"]
    assert relief == ("緩解訊號：" in card["risks_lifecycle"]) == (gap >= 10)
    assert (card["phase"], card["confidence"]["source_independence"]) == ("DISCOVERY", 50)
    assert card["catalysts"]["m6"].startswith("訊號有效至 ") and "下次資料檢查" not in json.dumps(card, ensure_ascii=False)


def test_taiwan_feed_is_called_and_confirms_the_industry():
    """v15-v19.2 built the feed call before `receipts` existed; the NameError was swallowed and no snapshot carried the signal."""
    asked = []
    row = lambda code: {"資料年月": "11511", "公司代號": code, "產業別": "x", "營業收入-當月營收": "150", "營業收入-去年當月營收": "100"}
    doc = _rotation(taiwan=lambda url: (asked.append(url), json.dumps([row("1"), row("2"), row("3")]).encode())[1])
    assert asked == ir.load_config()["sources"]["taiwan_monthly_revenue"]["endpoints"] and doc["unavailable_sources"] == []
    assert sum(r["source"] == "taiwan_monthly_revenue" for r in doc["receipts"]) == 2
    card = doc["macro_candidates"][0]
    assert (card["phase"], card["confidence"]["source_independence"]) == ("EARLY_VALIDATION", 100)


def test_quarter_signals_live_until_the_next_quarter_is_due():
    policy = ir.load_policy()
    for year in range(2025, 2032):
        for month, day, due in ((3, 31, date(year, 8, 14)), (6, 30, date(year, 11, 14)), (9, 30, date(year + 1, 3, 2)), (12, 31, date(year + 1, 5, 15))):
            end = date(year, month, day)
            signal = {"kind": "BACKLOG", "as_of": end.isoformat(), "evidence_family": "sec", "source_url": "https://www.sec.gov/x", "direction": "UP", "value": 30.0}
            assert ir.assess_phase([signal], due, policy=policy, scope="industry")["phase"] == "DISCOVERY", (end, due)


def test_phase_policy_has_no_kind_without_a_producer():
    source = (ROOT / "scripts/industry_rotation.py").read_text("utf-8")
    assert all(f'"{kind}"' in source or f"'{kind}'" in source for kind in ir.load_policy()["signal_kinds"])
    assert not {"INSTITUTIONAL_VALIDATION", "CONSENSUS"} & {*ir.PHASES, *ir.load_policy()["phase_preference"]}


# --- filing events -----------------------------------------------------------------

def test_events_keep_form_items_and_the_document_link(tmp_path):
    import v342_sec_seal as seal
    raw = {"cik": "723125", "filings": {"recent": {
        "form": ["8-K", "425", "8-K"], "filingDate": ["2026-12-17", "2026-12-10", "2026-12-01"], "accessionNumber": ["0000723125-26-000090", "0000723125-26-000080", "0000723125-26-000070"],
        "primaryDocument": ["mu-20261217.htm", "d425.htm", "mu-20261201.htm"], "items": ["2.02,9.01", "", ""]}}}
    rows = ir.sec_submission_events("MU", raw, cutoff=TODAY)
    index = ("CIK|Company Name|Form Type|Date Filed|Filename\n"
             "723125|MICRON|8-K|20261217|edgar/data/723125/0000723125-26-000090.txt\n"
             "723125|MICRON|8-K|20261218|edgar/data/723125/0000723125-26-000099.txt\n").encode()
    rows += ir.sec_daily_index_events(index, cik_map={"MU": 723125}, cutoff=TODAY)
    events = ir.build(rows, cutoff=TODAY)["events"]
    assert [(e["published_on"], e["form"], e["source_url"].rsplit("/", 1)[1]) for e in events] == [
        ("2026-12-01", "8-K", "mu-20261201.htm"), ("2026-12-10", "425", "d425.htm"), ("2026-12-17", "8-K", "mu-20261217.htm"), ("2026-12-18", "8-K", "0000723125-26-000099.txt")]
    text = {pub: (headline, link) for _, pub, headline, link, _ in seal.classify_filing_events(tmp_path, events, datetime(2026, 12, 23, tzinfo=timezone.utc), {})}
    assert text["2026-12-17"][0].startswith("8-K 項目 2.02｜") and text["2026-12-17"][1]
    assert text["2026-12-10"][0] == "SEC 425 併購交易公開申報"
