"""v19.5.0 owner D2: what a filing says decides, not its form or item code; fundamentals keep one basis."""
import json
import random
import sys
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import build_price_shards as prices  # noqa: E402
import v345_collect as collect  # noqa: E402

TODAY = date(2026, 12, 23)
HEADING = "Item 3.01 Notice of Delisting or Failure to Satisfy a Continued Listing Rule or Standard; Transfer of Listing. "
TRIGGER = "Item 2.04 Triggering Events That Accelerate or Increase a Direct Financial Obligation. "
FORM15 = "FORM 15 {} (Title of each class of securities covered by this Form) {} (Titles of all other classes of securities for which a duty to file reports under section 13(a) or 15(d) remains) {}"

# Shortened from the real filings: (code, all items of the 8-K, text)
OVERSTATED = {
    "SUNC": ("3.01", ["3.01", "7.01"], HEADING + "SunocoCorp LLC approved the voluntary withdrawal of the common units from listing on the New York Stock Exchange, and the transfer of the listing to the Texas Stock Exchange."),
    "NXH": ("3.01", ["2.02", "3.01"], HEADING + "the Company provided written notice to the NYSE of its determination to voluntarily withdraw the principal listing of its common stock from NYSE and transfer the listings to the Nasdaq Stock Market LLC."),
    "ECVT": ("2.04", ["2.01", "2.04"], TRIGGER + "The closing of the Transaction discussed in Item 2.01 above triggered the obligation to provide partial mandatory repayment under the Term Loan Credit Agreement."),
    "HL": ("2.04", ["1.02", "2.04"], TRIGGER + "The information set forth under Item 1.02 is incorporated by reference. This report does not constitute a notice of redemption of the Notes."),
    "GVA": ("1.03", ["1.01", "1.03", "3.02"], "Item 1.01 Entry into a Material Definitive Agreement. Item 1.02 Termination: unwind agreements for the capped call. Item 3.02 Unregistered Sales."),
    "OKE": ("15-12G", ["15-12G"], FORM15.format("ONEOK, Inc.", "Common Stock of ONEOK, Inc.*", "* a holding company reorganization; Falcon TopCo became the successor issuer to Legacy ONEOK")),
    "PR": ("15-12G", ["15-12G"], FORM15.format("Class A Common Stock of Permian Resources Holdings Inc.*", "None", "* completed a corporate reorganization; all stock was converted automatically, on a share-for-share basis")),
    "FTAI": ("15-12G", ["15-12G"], FORM15.format("8.25% Series C Preferred Shares", "Ordinary shares, $0.01 par value per share", "Holders of record: 0")),
}
REAL = {
    "ARAI": ("3.01", ["3.01"], HEADING + "the Company received a notification letter from Nasdaq that the Company is not in compliance with the minimum Market Value rule."),
    "MVIS": ("3.01", ["1.01", "3.01"], HEADING + "the Company voluntarily applied to transfer the listing from The Nasdaq Global Market to The Nasdaq Capital Market. It may receive 180 days to regain compliance with the Minimum Bid Price Requirement."),
    "OTC": ("3.01", ["3.01"], HEADING + "the board approved the voluntary withdrawal of its common stock from listing and registration."),
    "AXTI": ("2.04", ["2.04"], TRIGGER + "the withdrawal gives rise to a redemption right: each fund may require the Company to redeem its investment."),
    "NCRA": ("2.04", ["1.02", "2.04"], TRIGGER + "the Company received a notice of default from the holder; the note became subject to mandatory prepayment."),
    "INV": ("1.03", ["1.03", "2.04"], "Item 1.03 Bankruptcy or Receivership. the Debtors filed voluntary petitions under chapter 11."),
    "UNREADABLE": ("1.03", ["1.03"], "404"),
    "DREM": ("15-12G", ["15-12G"], "FORM 15 Common and Preferred Stock (Title of each class of securities covered by this Form) Holders of record: 462"),
    "DARK": ("15-12G", ["15-12G"], FORM15.format("Common Stock", "None", "Holders of record: 210")),
}


def recent(rows):
    keys = "form filingDate accessionNumber primaryDocument items".split()
    return {key: [row[i] for row in rows] for i, key in enumerate(keys)}


@pytest.mark.parametrize("name", [*OVERSTATED, *REAL])
def test_killer_code_is_checked_against_the_filing_text(name):
    code, items, text = {**OVERSTATED, **REAL}[name]
    assert collect.false_killer(code, items, text.encode()) is (name in OVERSTATED)


def test_only_disproved_killers_leave_the_record_and_each_filing_is_read_once():
    cases = {**OVERSTATED, **REAL}
    rng = random.Random(195)
    for _ in range(60):
        rows, texts, expected = [], {}, set()
        for i, name in enumerate(rng.sample(sorted(cases), rng.randint(1, 8))):
            code, items, text = cases[name]
            filed = (TODAY - timedelta(rng.randint(0, 40))).isoformat()
            accession = f"0000000001-26-{i:06d}"
            is_form15 = code.startswith("15-")
            rows.append((code if is_form15 else "8-K", filed, accession, "a.htm", "" if is_form15 else ",".join(items)))
            unread = rng.random() < 0.2
            texts[f"{accession.replace('-', '')}/a.htm"] = None if unread else text.encode()
            if unread or name in REAL:
                expected.add((filed, code))
        calls = []

        def get(url):
            calls.append(url)
            body = texts[url.split("/data/1/")[1]]
            if body is None:
                raise OSError("unavailable")
            return body

        data = recent(rows)
        cleaned, verdicts = collect.drop_false_killers(data, 1, TODAY, get)
        found = {(row[1], row[2]) for row in collect.killers_meta(cleaned, 1, TODAY)}
        assert {r for r in found if r[1] in collect.KILLER_TEXT_CODES} >= expected
        disproved = {(row[1], c) for row in rows for c in {row[0], *row[4].split(",")} if f"{row[2]}|{c}" in verdicts and verdicts[f"{row[2]}|{c}"]}
        assert not (disproved - expected) & found
        read_again = []
        again, same = collect.drop_false_killers(data, 1, TODAY, lambda url: read_again.append(url), verdicts)
        assert all(texts[url.split("/data/1/")[1]] is None for url in read_again)
        assert same == verdicts and again == cleaned


def test_a_disproved_code_leaves_the_card_row_too():
    code, items, text = OVERSTATED["SUNC"]
    data = recent([("8-K", "2026-12-20", "0000000001-26-000001", "a.htm", "3.01,1.01")])
    record = collect._m7(data, 1, TODAY, lambda url: text.encode())
    assert "kl" not in record and [row[1] for row in record["k8"]] == ["1.01"]
    kept = collect._m7(data, 1, TODAY, lambda url: REAL["ARAI"][2].encode())
    assert kept["kl"] == [["LISTING_DEFICIENCY", "2026-12-20", "3.01"]] and {row[1] for row in kept["k8"]} == {"3.01", "1.01"}


def test_an_atm_programme_survives_any_later_supplement():
    atm = b"Up to $125,000,000 Common Stock. We entered into a sales agreement with Jefferies for an at-the-market offering."
    other = b"$2,000,000,000 5.10% Senior Notes due 2036. Underwriting agreement."
    rng = random.Random(7)
    for _ in range(80):
        kinds = [rng.random() < 0.3 for _ in range(rng.randint(1, 12))]
        rows = [("424B5", (TODAY - timedelta(5 + 9 * i)).isoformat(), f"0000000001-26-{i:06d}", "p.htm", "") for i in range(len(kinds))]
        body = {row[2].replace("-", ""): atm if kind else other for row, kind in zip(rows, kinds)}
        shelf = collect.shelf_and_prospectus(recent(rows), 1, TODAY, lambda url: body[url.split("/")[-2]])
        first = next((i for i, kind in enumerate(kinds) if kind), None)
        assert shelf["p"][0] == rows[first or 0][1] and shelf["p"][2:] == ([0, None] if first is None else [1, 125e6])
        cached = {"pv": 2, "atm": shelf, "sp": shelf["sp"]}
        assert collect.shelf_and_prospectus(recent(rows), 1, TODAY, lambda url: pytest.fail(url), cached) == shelf


def test_the_prospectus_is_read_when_sec_lists_the_fee_exhibit_as_primary():
    pages = {
        "index.json": json.dumps({"directory": {"item": [{"name": "d1dexfilingfees.htm"}, {"name": "d1d424b5.htm"}]}}).encode(),
        "d1d424b5.htm": b"Up to $200,000,000 Ordinary Shares, an at-the-market offering",
    }
    data = recent([("424B5", "2026-05-18", "0000000001-26-000001", "d1dexfilingfees.htm", "")])
    assert collect.shelf_and_prospectus(data, 1, TODAY, lambda url: pages[url.rsplit("/", 1)[1]])["p"][2:] == [1, 2e8]


@pytest.mark.parametrize("text, amount", [
    # GOOG: the note sale is not an at-the-market sale
    ("As of September 30, 2026, $27.6 billion remained available for issuance under the ATM Program. \u2022 In the third quarter of 2026, we issued senior unsecured notes for net proceeds of $28.7 billion.", None),
    # HYPD: last year's quarter first, then a two-year pair
    ("During the three months ended September 30, 2025, the Company received $21.8 million in proceeds from the sale of shares under its at-the-market program. During the nine months ended September 30, 2026 and 2025, the Company received approximately $ 8.5 million and $ 30.0 million in proceeds, respectively, from the sale of shares under its at-the-market program.", 8.5e6),
    # KROS: lifetime total
    ("As of September 30, 2026, we had sold a total of 4,290,096 shares pursuant to the ATM Offering for aggregate net proceeds of approximately $228.6 million.", None),
    # RKLB: unit only stated in the table heading
    ("(in thousands) For the nine months ended September 30, 2026, the Company sold shares, generating $ 474,009 in gross proceeds under the Equity Distribution Agreement.", None),
    # AUR: a plain current-quarter sale
    ("During the three months ended September 30, 2026, the Company sold 6 million shares through the ATM Program for net proceeds of $ 41 million.", 41e6),
])
def test_atm_sales_need_this_years_period_and_unit(text, amount):
    result = collect._i4(text.encode(), 2026)
    assert (result and result[1]) == amount


def test_order_excerpts_are_orders():
    wrong = [
        "(in millions) Six Months Ended September 25, 2026 Cost of sales $ 7 $ 27 Selling, general and administrative and the impact of cross supply agreements on results.",
        "Our total validated sales pipeline and backlog at the end of the quarter was approximately $215 million across every customer we serve.",
        "The Company has been awarded a $16.2 million Product Development Research grant from the Cancer Prevention and Research Institute of Texas.",
        "Our Chemistry segment revenue increased by $26 million from the year-ago quarter under our long term chemistry supply agreement with customers.",
    ]
    right = "Third quarter backlog was approximately $778.1 million, of which approximately half applies to the next twelve months of customer deliveries."
    assert [collect._l5(text) for text in wrong] == [[]] * 4
    assert collect._l5(right)[0][1] == 778.1e6


def test_news_radar_keeps_only_feeds_that_robots_txt_allows():
    feeds = json.loads((ROOT / "config/news-radar-v1.json").read_text(encoding="utf-8"))["rss"]["feeds"]
    urls = [url for feed in feeds.values() for url in feed["urls"]]
    assert urls and not [url for url in urls if any(host in url for host in ("google", "yahoo", "businesswire", "marketwatch", "dowjones", "www.nasdaq.com"))]


def test_mops_share_count_excludes_treasury_stock():
    own = "母公司暨子公司所持有之母公司庫藏股股數（單位：股）"

    def shares(treasury):
        row = {"公司代號": "3006", "年度": "115", "季別": "3", "出表日期": "1151110", "普通股每股面額": "新台幣 10.0000元", "股本": "2981278.00", own: treasury}

        def fetch(url):
            if url.endswith(("07_L_ci", "14_L")):
                return json.dumps([row]).encode()
            raise OSError
        series = collect.collect_tw_quarterly(fetch, today=date(2026, 12, 1))[0]["3006.TW"]
        return [series[key][0]["reportedValue"]["raw"] for key in ("quarterlyOrdinarySharesNumber", "quarterlyActualShares") if key in series]

    assert shares("20215926.00") == [277911874.0] * 2
    assert shares("") == shares("0.00") == [298127800.0] * 2
    assert shares("400000000.00") == []


def test_operating_income_uses_the_reported_line_only_when_yahoo_contradicts_itself():
    def parsed(**quarter):
        result = [{f"quarterly{key}": [{"asOfDate": "2026-09-30", "currencyCode": "JPY", "reportedValue": {"raw": value}}]} for key, value in {"TotalRevenue": 1e12, **quarter}.items()]
        series = prices.parse(json.dumps({"timeseries": {"result": result}}).encode())
        assert not any("AsReported" in key for key in series)
        return series["quarterlyOperatingIncome"][0]["reportedValue"]["raw"]

    disco = parsed(OperatingIncome=102.1e9, TotalOperatingIncomeAsReported=67.6e9, PretaxIncome=65.3e9, GrossProfit=102.4e9)
    sign = parsed(OperatingIncome=-16.1e9, TotalOperatingIncomeAsReported=10.4e9, PretaxIncome=1.9e9, GrossProfit=21e9)
    hammond = parsed(OperatingIncome=23.0e6, TotalOperatingIncomeAsReported=79.3e6, PretaxIncome=15e6, GrossProfit=102e6)
    impairment = parsed(OperatingIncome=1.27e9, TotalOperatingIncomeAsReported=0.45e9, PretaxIncome=0.39e9, GrossProfit=1.45e9)
    assert (disco, sign, hammond, impairment) == (67.6e9, 10.4e9, 23.0e6, 1.27e9)
    assert {"quarterlyTotalOperatingIncomeAsReported", "annualTotalOperatingIncomeAsReported"} <= set(prices.TYPES)


def test_sec_top20_names_outside_the_pool_are_refreshed(tmp_path):
    root = tmp_path / "runtime"
    cache = root / "data/cache"
    cache.mkdir(parents=True)
    ciks = {"MU": 723125, "APP": 1751008}
    (cache / "active_pool.json").write_text(json.dumps({"members": [{"symbol": "MU", "rank": 1}], "sec_core_reserve": [{"symbol": "APP"}]}), encoding="utf-8")
    book = tmp_path / "Cache"
    book.mkdir()
    listing = {"fields": ["cik", "name", "ticker", "exchange"], "data": [[cik, symbol, symbol, "Nasdaq"] for symbol, cik in ciks.items()]}
    (book / "company_tickers_exchange.json").write_text(json.dumps(listing), encoding="utf-8")
    (book / "company_tickers.json").write_text(json.dumps({str(i): {"cik_str": cik, "ticker": symbol, "title": symbol} for i, (symbol, cik) in enumerate(ciks.items())}), encoding="utf-8")

    def fetch(url):
        return json.dumps({"cik": int(url.rsplit("CIK", 1)[1][:10]), "filings": {"recent": recent([])}}).encode()

    now = datetime(2026, 12, 23, 3, 20, tzinfo=timezone.utc)
    collect.collect_sec_filings(root, now, fetch=fetch, cache_dir=book, force=True)
    records = collect.load_fresh_cache(root, "sec_filings", now)["payload"]["records"]
    assert {symbol: record.get("u") for symbol, record in records.items()} == dict.fromkeys(ciks, "2026-12-23")
