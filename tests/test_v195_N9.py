"""v19.5.0 owner N9 (REQ-09): revenue split, customer concentration and CapEx change are proven or null with a reason."""
import json
import random
import re
import sys
import urllib.error
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import company_profile as profile  # noqa: E402

TODAY = date(2026, 12, 24)
NOW = datetime(2026, 12, 24, 3, tzinfo=timezone.utc)
SALES = "us-gaap:RevenueFromContractWithCustomerExcludingAssessedTax"
P, S, C = "srt:ProductOrServiceAxis", "us-gaap:StatementBusinessSegmentsAxis", "srt:ConsolidationItemsAxis"
CUSTOMER = {"us-gaap:ConcentrationRiskByBenchmarkAxis": "us-gaap:SalesRevenueNetMember", "us-gaap:ConcentrationRiskByTypeAxis": "us-gaap:CustomerConcentrationRiskMember"}


def document(facts, text="", end="2025-12-31", year="2025", unit="usd", contexts_only=False, body_only=False):
    """A minimal inline-XBRL annual report. facts: (concept, {axis: member}, value[, unit]); {{pct|member|period}} in text is a tagged percentage."""
    contexts, body = {}, []

    def context(dims, period=0):
        key = (tuple(sorted(dims.items())), period)
        return contexts.setdefault(key, f"c-{len(contexts)}")

    for concept, dims, value, *rest in facts:
        body.append(f'<tr><td>{rest[1] if len(rest) > 1 else "Net sales"}</td><td><ix:nonFraction unitRef="{(rest or [unit])[0]}" contextRef="{context(dims)}" name="{concept}" scale="3" format="ixt:num-dot-decimal">{value:,}</ix:nonFraction></td></tr>')
    parts = text.split("{{")
    for part in parts[1:]:
        spec, tail = part.split("}}", 1)
        share, member, period = spec.split("|")
        ref = context({**CUSTOMER, "srt:MajorCustomersAxis": member}, int(period))
        parts[0] += f'<ix:nonFraction unitRef="number" contextRef="{ref}" name="us-gaap:ConcentrationRiskPercentage1" scale="-2">{share}</ix:nonFraction>' + tail
    ends = {i: f"{int(end[:4]) - i}{end[4:]}" for i in range(4)}
    starts = {i: date.fromordinal(date.fromisoformat(ends[i]).toordinal() - 364).isoformat() for i in ends}
    xml = "".join(
        f'<xbrli:context id="{ref}"><xbrli:entity>' + "".join(f'<xbrldi:explicitMember dimension="{a}">{m}</xbrldi:explicitMember>' for a, m in dims)
        + f"</xbrli:entity><xbrli:period><xbrli:startDate>{starts[period]}</xbrli:startDate><xbrli:endDate>{ends[period]}</xbrli:endDate></xbrli:period></xbrli:context>"
        for (dims, period), ref in contexts.items())
    header = f'<ix:header><ix:hidden><ix:nonNumeric contextRef="c-0" name="dei:DocumentFiscalYearFocus">{year}</ix:nonNumeric></ix:hidden>{xml}</ix:header>'
    return ((header if not body_only else "") + ("<table>" + "".join(body) + "</table><p>" + parts[0] + "</p>" if not contexts_only else "")).encode()


def split(axis, total, rows, extra=(), concept=SALES):
    return [(concept, {}, total), *((concept, {axis: m, **dict(extra)}, v) for m, v in rows)]


# Values and member names copied from the annual reports (FY2025, KLIC and MSGE FY2026), in the order of the filing.
FILED = {
    "PLTR": (split(S, 4475446, [("pltr:GovernmentOperatingSegmentMember", 2402287), ("pltr:CommercialMember", 2073159)], {C: "us-gaap:OperatingSegmentsMember"}), "政府 54%、商業 46%"),
    "TGTX": (split(P, 616287, [("us-gaap:ProductMember", 606928), ("us-gaap:LicenseMember", 152), ("tgtx:MilestoneMember", 0), ("us-gaap:RoyaltyMember", 5615), ("tgtx:OtherRevenueMember", 3592)]), "產品 98%、權利金 1%、其他 1%"),
    "CORT": ([(SALES, {}, 761407)], profile.R_NO_SPLIT),
    "APP": (split(S, 5480717, [("app:ReportableSegmentMember", 5480717)]), profile.R_NO_SPLIT),
    "RDDT": (split(P, 2202506, [("us-gaap:AdvertisingMember", 2062480), ("rddt:OtherRevenueMember", 140026)]), "廣告 94%、其他 6%"),
    "KLIC": (split(S, 1182936, [("klic:BallBondingEquipmentSegmentMember", 767993), ("klic:WedgeBondingEquipmentSegmentMember", 102255), ("klic:AdvancedSolutionsSegmentMember", 112746), ("klic:AftermarketProductsandServicesAPSSegmentMember", 151008), ("klic:AllOthersSegmentMember", 48934)]), "球焊設備 65%、售後產品與服務 13%、先進封裝方案 10%、其他 13%"),
    "MSGE": (split(P, 1060784, [("msge:TicketingAndVenueLicenseFeeRevenuesMember", 528350), ("msge:SponsorshipAndSignageSuiteAndAdvertisingCommissionRevenuesMember", 275492), ("us-gaap:ProductAndServiceOtherMember", 6286), ("us-gaap:EntertainmentMember", 810128), ("msge:FoodBeverageAndMerchandiseRevenuesMember", 164410), ("msge:EntertainmentAndFoodBeverageAndMerchandiseRevenuesMember", 974538), ("msge:ArenaLicensingFeesAndOtherLeasingRevenueMember", 86246)]), "票務與場地授權 50%、贊助、看板與包廂 26%、餐飲與商品 15%、其他 9%"),
    "TTMI": (split(P, 2906345, [("ttmi:AerospaceAndDefenseComponentsMember", 1281536), ("ttmi:AutomotiveComponentsMember", 302194), ("ttmi:DataCenterComputingMember", 683393), ("ttmi:MedicalIndustrialInstrumentationMember", 409461), ("ttmi:NetworkingCommunicationMember", 229761)]), "航太與國防 44%、資料中心運算 24%、醫療與工業儀器 14%、其他 18%"),
    "IMAX": (split(P, 410212, [("imax:TechnologySalesMember", 98339), ("imax:ImageEnhancementAndMaintenanceServicesMember", 217926), ("imax:TechnologyRentalsMember", 82218), ("imax:FinanceIncomeMember", 11729)]), "影像處理與維護 53%、設備銷售 24%、設備租賃 20%、融資收入 3%"),
    "DINO": (split(P, 26869, [("dino:RefinedProductMember", 24667), ("dino:TransportationFuelsMember", 20934), ("dino:LubricantsAndSpecialtyProductsMember", 2307), ("dino:AsphaltFuelOilAndOtherProductsMember", 1426), ("srt:CrudeOilMember", 1335), ("dino:TransportationAndLogisticServicesMember", 121), ("us-gaap:ProductAndServiceOtherMember", 746)]), "運輸燃料 78%、潤滑油與特用品 9%、瀝青與燃料油 5%、其他 8%"),
    "PLOW": (split(S, 656053, [("plow:WorkTruckAttachmentsMember", 295726), ("plow:WorkTruckSolutionsMember", 360327)]), "工程車改裝 55%、工程車配件 45%"),
    "ASML": (split(P, 32667, [("us-gaap:ProductMember", 24474), ("us-gaap:ServiceMember", 8193), ("asml:EXEMember", 1157), ("asml:NXEMember", 10446), ("asml:ArfImmersionMember", 10311), ("asml:ArfDryMember", 427), ("asml:KrfMember", 1001), ("asml:IlineMember", 307), ("asml:MetrologyAndInspectionMember", 825)]), "EUV 32%、ArF 浸潤式 32%、服務 25%、其他 11%"),
    "ERO": (split("ifrs-full:ProductsAndServicesAxis", 785844, [("ero:CopperMember", 619736), ("ero:GoldProductsAndServicesMember", 166108)], concept="ifrs-full:RevenueFromContractsWithCustomers"), "銅 79%、金 21%"),
    # with sales between segments the rows give 101%, without them exactly 100%
    "IESC": ([*split(S, 4477915, [("iesc:CommunicationsMember", 1688453), ("iesc:InfrastructureSolutionsMember", 826626), ("iesc:ResidentialMember", 1216139), ("iesc:CommercialandIndustrialMember", 799450)]),
              *split(S, 4477915, [("iesc:CommunicationsMember", 1688453), ("iesc:InfrastructureSolutionsMember", 826626), ("iesc:ResidentialMember", 1216139), ("iesc:CommercialandIndustrialMember", 746697)], {C: "us-gaap:OperatingSegmentsMember"})[1:]], "通訊 38%、住宅 27%、基礎設施方案 18%、商業與工業 17%"),
    # segments are regions, the product split is used instead
    "VRT": ([*split(S, 10229, [("vrt:AmericasSegmentMember", 6386), ("vrt:AsiaPacificSegmentMember", 2019), ("vrt:EMEASegmentMember", 1824)]), *split(P, 10229, [("us-gaap:ProductMember", 8390), ("us-gaap:ServiceMember", 1839)])[1:]], "產品 82%、服務 18%"),
}


@pytest.mark.parametrize("name", sorted(FILED))
def test_revenue_split_of_filed_reports(name):
    facts, expected = FILED[name]
    parts, reason = profile.revenue_parts(profile.parse_filing(document(facts)))
    assert (profile.split_text(parts, "") or reason) == expected
    assert not parts or abs(sum(v for _, v in parts) - 1) <= profile.SUM_TOLERANCE


def test_visible_row_name_beats_a_wrong_tag():
    # MACOM FY2026 tags the 'Industrial & Defense' row as TelecomMember and the other way round
    rows = [("mtsi:TelecomMember", 536367, "Industrial &amp; Defense"), ("mtsi:DataCenterMember", 509672, "Data Center"), ("mtsi:IndustrialDefenseMember", 281584, "Telecom")]
    facts = [(SALES, {}, 1327623), *((SALES, {"srt:EndMarketAxis": m}, v, "usd", text) for m, v, text in rows)]
    assert [(n, round(v * 100)) for n, v in profile.revenue_parts(profile.parse_filing(document(facts)))[0]] == [("工業與國防", 40), ("資料中心", 38), ("電信", 21)]
    for text in ("Net sales to external customers", "Total segment revenue", "Intersegment sales", "1,234", ""):
        assert profile.row_label(f"<table><tr><td>{text}</td><td>5", 999) == ""
    for text in ("Total Telecom", "Net sales - Telecom", "Sales of telecom", "Telecom revenue (1)", "Telecom segment sales"):
        assert profile.label(profile.row_label(f"<tr><td>{text}</td><td>5", 999)) == "電信"


def test_region_only_and_second_currency():
    regions = split(S, 100, [("x:AmericasSegmentMember", 60), ("x:EMEASegmentMember", 40)])
    assert profile.revenue_parts(profile.parse_filing(document(regions))) == ([], profile.R_REGION)
    twd = split(P, 3000, [("x:WaferMember", 2700), ("x:MaskMember", 300)])
    mixed = [(SALES, {}, 95, "usd2"), (SALES, {P: "x:WaferMember"}, 86, "usd2"), *twd]
    assert profile.revenue_parts(profile.parse_filing(document(mixed)))[0] == [("Wafer", 0.9), ("Mask", 0.1)]


def test_split_is_complete_or_empty_for_any_table():
    rng = random.Random(909)
    for _ in range(300):
        n = rng.randint(2, 9)
        values = [rng.randint(1, 5000) for _ in range(n)]
        missing = rng.choice([0, 0, rng.randint(1, 4000)])
        total = sum(values) + missing
        rows = [(f"x:Line{chr(65 + i)}Member", v) for i, v in enumerate(values)]
        parts, reason = profile.revenue_parts(profile.parse_filing(document(split(P, total, rows))))
        if missing <= 0.02 * total:
            assert parts and reason is None and abs(sum(v for _, v in parts) - 1) <= 0.0201
            text = profile.split_text(parts, "（10-K FY2025）")
            assert len(text) <= 60 and 1 <= text.count("%") <= 4
            shown = sum(int(x) for x in re.findall(r"(\d+)%", text))
            assert abs(shown - 100) <= 5  # four roundings and the 2% tolerance
        else:
            assert parts == [] and reason == profile.R_NO_SPLIT


# Sentences of real filings; the expected text names only the latest fiscal year.
SENTENCES = [
    ("MU 2026", "2026-09-03", "No customer accounted for 10% or more of total revenue in 2026. Revenue from one customer was 17% (primarily included in the CMBU segment) of total revenue for 2025.", "沒有單一客戶達營收 10%"),
    ("AMAT 2026", "2026-10-25", "During fiscal 2026, three customers accounted for approximately 20%, 15% and 11%, respectively, of our revenue. During fiscal 2025, two customers accounted for approximately 19% and 15%, respectively, of our revenue.", "最大的三家客戶占營收 20%、15%、11%"),
    ("FORM 2025", "2025-12-27", "One customer represented 22.9% of total revenues in fiscal 2025, two customers represented a combined 33.5% of total revenues in fiscal 2024 and one customer represented 17.1% of total revenues in fiscal 2023.", "最大客戶占營收 22.9%"),
    ("PLTR 2025", "2025-12-31", "As of December 31, 2025, we had 954 customers. Our top three customers together accounted for 16% and 17% of our revenue for the years ended December 31, 2025 and 2024, respectively.", "前三大客戶合計占營收 16%；客戶約 954 家"),
    ("SNDK 2026", "2026-07-03", "For 2026, 2025 and 2024, no customer accounted for more than 10% of our net revenue. For 2026, 2025, and 2024, the Company’s top 10 customers accounted for 44%, 40% and 41% of the Company’s net revenue, respectively. As of July 3, 2026, the Company had net accounts receivable of $4.7 billion and three customers accounted for approximately 19%, 12% and {{10|x:CustomerThreeMember|0}}%, respectively, of the Company’s outstanding accounts receivable.", "沒有單一客戶達營收 10%；前十大客戶合計 44%"),
    ("ALAB 2025", "2025-12-31", "In 2025, one end customer represented more than 70% of our revenue; the top three end customers represented an aggregate of approximately 86% of our revenue.", "最大客戶占營收超過 70%"),
    ("NVDA 2026", "2026-01-25", "For fiscal year 2026, sales to one direct customer represented 22% of total revenue and sales to another direct customer represented 14% of total revenue.", "最大的兩家客戶占營收 22%、14%"),
    ("TGTX 2025", "2025-12-31", "Customer One was {{42|x:CustomerOneMember|0}}% and {{45|x:CustomerOneMember|1}}%, Customer Two {{26|x:CustomerTwoMember|0}}%.", "最大的兩家客戶占營收 42%、26%"),
    ("KLIC 2026", "2026-10-03", "Haoseng Industrial Co Ltd {{16.1|klic:HaosengIndustrialCoLtdMember|0}}%, Tianshui Huatian {{13.5|klic:TianshuiHuatianTechnologyCo.LtdMember|0}}%", "最大的兩家客戶占營收 16.1%、13.5%"),
    ("CORT 2025", "2025-12-31", "The specialty pharmacy collects payments from insurers representing more than 99 percent of our revenue.", None),
    ("old year", "2025-12-31", "In fiscal 2024, one customer accounted for 31% of our revenue.", None),
    ("older year first", "2025-12-31", "In fiscal 2024 and 2025, one customer accounted for 31% and 12% of our revenue.", None),
    ("geography", "2025-12-31", "Sales to customers outside the U.S. accounted for approximately 82% of net sales for fiscal year 2025.", None),
    ("combined", "2025-12-31", "In 2025, the Company had three significant customers that accounted for {{53|x:ThreeCustomerMember|0}}% of total revenue, respectively.", None),
    ("government", "2025-12-31", "During 2025, sales to government entities comprised {{90.2|x:GovernmentalEntitiesMember|0}}% of the Company’s total revenue.", None),
    ("receivables", "2025-12-31", "As of December 31, 2025, one customer accounted for 40% of accounts receivable.", None),
]


@pytest.mark.parametrize("name,end,text,expected", SENTENCES, ids=[s[0] for s in SENTENCES])
def test_customer_text_states_only_what_the_sentence_says(name, end, text, expected):
    filing = profile.parse_filing(document([(SALES, {}, 1000)], text, end=end, year=end[:4]))
    got, sentence = profile.customer_text(filing)
    assert got == expected
    if got:
        plain = re.sub(r"\{\{([\d.]+)\|[^}]*\}\}", r"\1", text)
        for number in re.findall(r"\d+(?:\.\d+)?", got):
            assert number in sentence
        for piece in sentence.split(" / "):
            assert piece in plain


def test_capex_periods_small_base_and_missing_history():
    row = lambda values, key="annualCapitalExpenditure": {key: [{"asOfDate": e, "currencyCode": "TWD", "reportedValue": {"raw": v}} for e, v in values]}
    got = profile.statement_capex(row([("2024-12-31", -100.0), ("2025-12-31", -145.1)]), TODAY)
    assert got == {"cx": 45.1, "cxP": "年度至 2025-12", "cxR": None}
    ends = ["2024-12-31", "2025-03-31", "2025-06-30", "2025-09-30", "2025-12-31", "2026-03-31", "2026-06-30", "2026-09-30"]
    quarters = row([(e, -10.0 - 10 * (i >= 4)) for i, e in enumerate(ends)], "quarterlyCapitalExpenditure")
    assert profile.statement_capex(quarters, TODAY) == {"cx": 100.0, "cxP": "近四季至 2026-09", "cxR": None}
    assert profile.statement_capex(row([("2023-12-31", -5.0), ("2025-12-31", -9.0)]), TODAY)["cxR"] == profile.R_NO_CAPEX
    assert profile.statement_capex(row([("2023-12-31", -5.0), ("2024-12-31", -9.0)]), TODAY)["cx"] is None  # too old
    small = row([("2024-12-31", -1.0), ("2025-12-31", -4.0)]) | row([("2025-12-31", 1000.0)], "annualTotalRevenue")
    assert profile.statement_capex(small, TODAY)["cxR"] == profile.R_SMALL_CAPEX
    assert profile.statement_capex(None, TODAY)["cx"] is None


def _submissions(cik, accn, form="10-K", doc="a.htm"):
    return json.dumps({"cik": cik, "filings": {"recent": {"form": ["8-K", form], "accessionNumber": ["0-0-0", accn], "primaryDocument": ["x.htm", doc], "filingDate": ["2026-12-01", "2026-02-20"], "reportDate": ["", "2025-12-31"]}}}).encode()


def test_each_filing_is_read_once_within_the_daily_budget(tmp_path, monkeypatch):
    calls, names = [], {f"T{i}": 1000 + i for i in range(7)}
    pages = document(FILED["PLTR"][0])

    def fetch(url):
        calls.append(url)
        cik = int(url.split("CIK")[1][:10]) if "CIK" in url else 0
        return _submissions(cik, f"{cik:010d}-26-000001") if cik else pages

    rows = profile.refresh_filings(tmp_path, names, NOW, fetch, 5)
    assert len(calls) == 5 and sum("accn" in r for r in rows.values()) == 2
    profile.refresh_filings(tmp_path, names, NOW, fetch, 5)
    assert len(calls) == 5  # the day's budget is spent, also in a second run
    later = NOW
    for _ in range(3):
        later = later.replace(day=later.day + 1)
        profile.refresh_filings(tmp_path, names, later, fetch, 5)
    documents = [c for c in calls if "Archives" in c]
    assert len(documents) == len(set(documents)) == 7
    before = len(calls)
    profile.refresh_filings(tmp_path, names, later, fetch, 60)
    assert len(calls) == before
    later += timedelta(days=8)
    profile.refresh_filings(tmp_path, names, later, fetch, 60)
    assert [c for c in calls[before:] if "Archives" in c] == [] and len(calls) == before + 7  # only asks whether a newer report exists
    monkeypatch.setattr(profile, "PARSER", profile.PARSER + 1)
    profile.refresh_filings(tmp_path, names, later + timedelta(days=1), fetch, 60)
    assert len([c for c in calls if "Archives" in c]) == 14  # a new parser reads each filing once more


def test_a_failed_read_keeps_the_last_report_and_40f_statements_come_from_the_exhibit(tmp_path):
    def broken(url):
        raise OSError("down")

    names = {"MU": 1}
    assert profile.refresh_filings(tmp_path, names, NOW, broken, 60)["MU"]["error"] == "OSError"
    assert profile.filing_fields(tmp_path, {"cik": 1, "error": "OSError"}, TODAY)[0]["prR"] == profile.R_FETCH
    facts = FILED["ERO"][0]
    files = {"a.htm": document(facts, contexts_only=False).split(b"<table>")[0], "fs.htm": document(facts, body_only=True)}
    # contexts live in the 40-F itself, the numbers in the exhibit
    files["index.json"] = json.dumps({"directory": {"item": [{"name": "a.htm", "size": "9"}, {"name": "fs.htm", "size": "99"}, {"name": "x.xml", "size": ""}]}}).encode()
    good = lambda url: _submissions(1, "0000000001-26-000001", "40-F") if "CIK" in url else files[url.rsplit("/", 1)[1]]
    rows = profile.refresh_filings(tmp_path, names, NOW.replace(day=25), good, 60)
    fields = profile.filing_fields(tmp_path, rows["MU"], TODAY)[0]
    assert fields["pr"] == "銅 79%、金 21%（40-F FY2025）" and fields["src"] == "0000000001-26-000001"
    rows = profile.refresh_filings(tmp_path, names, datetime(2027, 1, 5, tzinfo=timezone.utc), broken, 60)
    assert rows["MU"]["error"] and profile.filing_fields(tmp_path, rows["MU"], TODAY)[0]["pr"] == fields["pr"]


def test_a_40f_cover_page_without_any_xbrl_leads_to_the_exhibit(tmp_path):
    """Ero Copper: the main document is a plain page, contexts and numbers are both in the exhibit."""
    files = {"a.htm": b"<html>Annual report of Ero Copper</html>", "fs.htm": document(FILED["ERO"][0]),
             "index.json": json.dumps({"directory": {"item": [{"name": "a.htm", "size": "9"}, {"name": "fs.htm", "size": "99"}]}}).encode()}
    good = lambda url: _submissions(1, "0000000001-26-000001", "40-F") if "CIK" in url else files[url.rsplit("/", 1)[1]]
    row = profile.refresh_filings(tmp_path, {"ERO": 1}, NOW, good, 60)["ERO"]
    assert "error" not in row and profile.filing_fields(tmp_path, row, TODAY)[0]["pr"] == "銅 79%、金 21%（40-F FY2025）"


def test_contract_of_the_output(tmp_path, monkeypatch):
    cache = tmp_path / "Cache/sec_companyfacts"
    cache.mkdir(parents=True)
    (cache / "company_tickers.json").write_text(json.dumps({"0": {"ticker": "PLTR", "cik_str": 1, "title": "x"}}))
    root = tmp_path / "runtime"
    (root / "data/cache").mkdir(parents=True)
    fetch = lambda url: _submissions(1, "0000000001-26-000001") if "CIK" in url else document(FILED["PLTR"][0], SENTENCES[3][2])
    monkeypatch.setattr(__import__("v345_collect"), "rights_gate", lambda *a: [])
    result = profile.collect(root, NOW, fetch=fetch, cache_dir=cache, symbols=["PLTR", "BESI.AS"])
    assert result == json.loads((root / profile.OUTPUT).read_text("utf-8")) and result["schema"] == profile.SCHEMA
    row = result["rows"]["PLTR"]
    assert row["pr"] == "政府 54%、商業 46%（10-K FY2025）" and row["cu"] == "前三大客戶合計占營收 16%；客戶約 954 家（10-K FY2025）"
    for row in result["rows"].values():
        assert set(row) == {"pr", "prR", "cu", "cuR", "cx", "cxP", "cxR", "src"}
        for key in ("pr", "cu", "cx"):
            assert (row[key] is None) == bool(row[key + "R"])  # a value or a reason, never both or neither
        assert all(len(row[k] or "") <= 60 for k in ("pr", "cu"))
    assert result["rows"]["BESI.AS"]["prR"] == profile.R_NO_FILING and result["complete"]
    (cache / "company_tickers.json").unlink()
    unknown = profile.collect(root, NOW, fetch=fetch, cache_dir=cache, symbols=["PLTR"])
    assert unknown["rows"]["PLTR"]["prR"] == profile.R_PENDING and not unknown["complete"]


def test_a_busy_lock_or_a_refusal_stops_the_run_without_marking_the_other_names(tmp_path):
    for error in (profile.policy.SecLockBusy("busy"), urllib.error.HTTPError("https://data.sec.gov", 403, "no", {}, None)):
        calls = []

        def fetch(url):
            calls.append(url)
            raise error

        root = tmp_path / type(error).__name__
        rows = profile.refresh_filings(root, {"A": 1, "B": 2, "C": 3}, NOW, fetch, 60)
        assert len(calls) == 1 and sum("checked" in r for r in rows.values()) == (0 if isinstance(error, ValueError) else 1)


def test_a_fresh_complete_file_is_not_rebuilt():
    good = {"schema": profile.SCHEMA, "generated_at": "2026-12-24T00:00:00Z", "complete": True, "rows": {"MU": {}}}
    assert profile.is_fresh(good, ["MU"], NOW, 20)
    for change in ({"complete": False}, {"generated_at": "2026-12-22T00:00:00Z"}, {"generated_at": "bad"}, {"rows": {}}, {"schema": "old"}):
        assert not profile.is_fresh({**good, **change}, ["MU"], NOW, 20)
    assert not profile.is_fresh({}, [], NOW, 20)
