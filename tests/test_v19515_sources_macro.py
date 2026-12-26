"""v19.5.15 Wave 1 Track B tests: global sources expansion, macro rotation, and collector concurrency."""
from __future__ import annotations

import json
import sys
from datetime import date, datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import company_profile as cp_prof  # noqa: E402
import industry_rotation as ir  # noqa: E402
import nonus_events as ne  # noqa: E402
import public_options_provider_gate as gate  # noqa: E402
import source_silence as ss  # noqa: E402
import v345_collect as vc  # noqa: E402


def test_fred_macro_28_series_parallel_and_derived_ratios():
    as_of = date(2026, 12, 26)
    cfg = ir.load_config()
    assert len(cfg["fred_series"]) >= 28

    fake_csvs = {
        "BAMLH0A0HYM2": b"observation_date,BAMLH0A0HYM2\n2026-12-23,3.15\n",
        "IPG3344S": b"observation_date,IPG3344S\n2025-11-01,120.0\n2026-11-01,138.0\n",
        "DFII10": b"observation_date,DFII10\n2026-12-22,2.86\n",
        "STLFSI4": b"observation_date,STLFSI4\n2026-12-18,-0.24\n",
        "NEWORDER": b"observation_date,NEWORDER\n2025-11-01,80000\n2026-11-01,88000\n",
        "CAPUTLG3344S": b"observation_date,CAPUTLG3344S\n2026-11-01,80.03\n",
        "PCOPPUSDM": b"observation_date,PCOPPUSDM\n2025-11-01,10000\n2026-11-01,13100\n",
        "VIXCLS": b"observation_date,VIXCLS\n2026-12-23,15.68\n",
        "VXVCLS": b"observation_date,VXVCLS\n2026-12-23,19.16\n",
        "VXNCLS": b"observation_date,VXNCLS\n2026-12-23,21.07\n",
        "WALCL": b"observation_date,WALCL\n2026-12-16,6750000\n",
        "WTREGEN": b"observation_date,WTREGEN\n2026-12-16,850000\n",
        "RRPONTSYD": b"observation_date,RRPONTSYD\n2026-12-24,1.0\n",
    }

    seen_urls = []
    def fake_fetch(url: str) -> bytes:
        seen_urls.append(url)
        sid = url.split("id=")[1].split("&")[0]
        if sid not in fake_csvs:
            raise OSError("skip")
        return fake_csvs[sid]

    res = ir.fetch_fred_macro(as_of, config=cfg, fetch_fn=fake_fetch)
    assert res is not None
    assert all("&cosd=" in u for u in seen_urls)
    assert res["hy_oas"] == 3.15 and res["hy_date"] == "2026-12-23"
    assert res["semi_ip_yoy"] == 15.0 and res["semi_ip_date"] == "2026-11-01"
    assert res["dfii10"] == 2.86 and res["stlfsi4"] == -0.24
    assert res["new_orders_yoy"] == 10.0 and res["semi_cap_util"] == 80.0 and res["copper_yoy"] == 31.0
    assert res["vix"] == 15.68 and res["vix3m"] == 19.16 and res["vxn"] == 21.07
    assert res["vix_ratio"] == round(15.68 / 19.16, 3)
    assert res["net_liquidity_b"] == 5899.0


def test_load_config_mtime_size_cache_invalidates_on_change(tmp_path):
    src = ROOT / "config/industry-rotation-v1.json"
    p = tmp_path / "ir.json"
    p.write_bytes(src.read_bytes())
    c1 = ir.load_config(p)
    c2 = ir.load_config(p)
    assert c1 is c2
    doc = json.loads(p.read_text("utf-8"))
    doc["description"] = doc["description"] + " updated"
    p.write_text(json.dumps(doc), "utf-8")
    c3 = ir.load_config(p)
    assert c3 is not c1 and c3["description"].endswith(" updated")


def test_u7_supply_capex_overheat_penalty_and_xbrl_lead_extras():
    cfg = ir.load_config()
    fml = cfg["strength_formula"]
    ind = cfg["industries"][0]
    frames = {"operating_income_now": {1: {"val": 100}, 2: {"val": 120}, 3: {"val": 90}}}

    d_bad, m_bad = ir._serenity_overlay(
        ind, frames, [1, 2, 3], fml, gm_med=0.0, om_med=0.0, dil_med=0.0,
        supply_capex={"count": 4, "yoy_pct": 55.0, "expanding_ratio": 0.75},
        rev_yoy=15.0, gm_breadth=0.33,
    )
    d_ok, m_ok = ir._serenity_overlay(
        ind, frames, [1, 2, 3], fml, gm_med=0.0, om_med=0.0, dil_med=0.0,
        supply_capex={"count": 4, "yoy_pct": 55.0, "expanding_ratio": 0.75},
        rev_yoy=15.0, gm_breadth=0.75,
    )
    assert round(d_ok - d_bad, 2) == 8.0
    assert "供給端擴產超前營收" in m_bad.get("serenity_caution", "")
    assert "供給端擴產超前營收" not in m_ok.get("serenity_caution", "")

    xframes = {
        "contract_liability_now": {1: {"val": 130}, 2: {"val": 260}, 3: {"val": 390}},
        "contract_liability_prior": {1: {"val": 100}, 2: {"val": 200}, 3: {"val": 300}},
        "rd_expense_now": {1: {"val": 20}, 2: {"val": 30}, 3: {"val": 40}},
        "inv_raw_now": {1: {"val": 140}, 2: {"val": 140}, 3: {"val": 140}},
        "inv_raw_prior": {1: {"val": 100}, 2: {"val": 100}, 3: {"val": 100}},
        "inv_fg_now": {1: {"val": 110}, 2: {"val": 110}, 3: {"val": 110}},
        "inv_fg_prior": {1: {"val": 100}, 2: {"val": 100}, 3: {"val": 100}},
    }
    rv = {1: (200.0, 180.0), 2: (200.0, 180.0), 3: (200.0, 180.0)}
    extras = ir._lead_xbrl_extras(xframes, [1, 2, 3], rv, 3)
    assert extras["contract_liab_yoy"] == 30.0
    assert extras["rd_intensity_pct"] == 15.0
    assert extras["inv_raw_vs_fg_pp"] == 30.0


def test_eurostat_and_efts_order_parsers():
    eu_raw = json.dumps({
        "dimension": {"time": {"category": {"index": {"2025-10": 0, "2026-10": 1}}}},
        "value": {"0": 100.0, "1": 104.5},
    }).encode()
    eu = ir.parse_eurostat_json(eu_raw, as_of=date(2026, 12, 26))
    assert eu == {"period": "2026-10", "value": 104.5, "yoy_pct": 4.5}

    efts_raw = json.dumps({
        "hits": {"hits": [{
            "_source": {"file_date": "2026-12-18", "adsh": "0001045810-26-000123", "form": "8-K", "ciks": ["0001045810"]}
        }]}
    }).encode()
    ev = ir.efts_order_events(efts_raw, cik_map={"NVDA": 1045810}, cutoff=date(2026, 12, 26))
    assert len(ev) == 1 and ev[0]["symbol"] == "NVDA" and ev[0]["form"] == "8-K"


def test_nasdaq_eu_nonus_events_and_source_silence_contract():
    for sfx in (".ST", ".CO", ".HE"):
        assert ne.SOURCE_OF[sfx] == "NASDAQ_EU"
    assert "api.news.eu.nasdaq.com" in ne.HOSTS
    pause45 = " ".join(p for d, p in ss.OTHER if d >= 45)
    assert "NASDAQ_EU" in pause45

    raw = json.dumps({
        "results": {"item": [
            {"company": "ABB Ltd", "headline": "ABB share buybacks - Dec 2026", "releaseTime": "2026-12-24 10:00:03 +0000", "messageUrl": "https://view.news.eu.nasdaq.com/1"},
            {"company": "ABB Ltd", "headline": "ABB issues profit warning for Q4", "releaseTime": "2026-12-20 08:00:00 +0000", "messageUrl": "https://view.news.eu.nasdaq.com/2"},
            {"company": "Novo Nordisk A/S", "headline": "Quarterly financial calendar", "releaseTime": "2026-12-19 07:00:00 +0000", "messageUrl": ""},
        ]}
    }).encode()
    parsed = ne.nasdaq_eu_rows(raw, {"ABB.ST": "ABB Ltd", "NOVO-B.CO": "Novo Nordisk A/S"})
    assert [r[1] for r in parsed["ABB.ST"]] == ["+", "-"]
    assert all(r[3] == "NASDAQ_EU" for r in parsed["ABB.ST"])
    assert len(parsed["NOVO-B.CO"]) == 1 and parsed["NOVO-B.CO"][0][1] == "0"


def test_form4_insider_xml_and_consensus_13f():
    xml_bytes = b"""<?xml version="1.0"?>
    <ownershipDocument>
      <issuer><issuerTradingSymbol>NVDA</issuerTradingSymbol><issuerName>NVIDIA CORP</issuerName></issuer>
      <reportingOwner><reportingOwnerId><rptOwnerCik>0001111111</rptOwnerCik></reportingOwnerId>
      <reportingOwnerRelationship><officerTitle>CFO</officerTitle></reportingOwnerRelationship></reportingOwner>
      <aff10b5One>0</aff10b5One>
      <nonDerivativeTable><nonDerivativeTransaction>
        <transactionDate><value>2026-12-15</value></transactionDate>
        <transactionCoding><transactionCode>P</transactionCode></transactionCoding>
        <transactionAmounts><transactionShares><value>10000</value></transactionShares>
        <transactionPricePerShare><value>130.5</value></transactionPricePerShare></transactionAmounts>
        <postTransactionAmounts><sharesOwnedFollowingTransaction><value>50000</value></sharesOwnedFollowingTransaction></postTransactionAmounts>
        <ownershipNature><directOrIndirectOwnership><value>D</value></directOrIndirectOwnership></ownershipNature>
      </nonDerivativeTransaction></nonDerivativeTable>
    </ownershipDocument>"""
    recent = {
        "form": ["4"], "filingDate": ["2026-12-16"],
        "accessionNumber": ["0001045810-26-000999"], "primaryDocument": ["form4.xml"], "items": [""],
    }
    rows, seen = vc.form4_insider(recent, 1045810, date(2026, 12, 26), lambda u: xml_bytes)
    assert len(rows) == 1 and rows[0][1] == "P" and rows[0][2] == 10000.0 and rows[0][3] == 1305000.0 and rows[0][4] == 0
    assert seen == ["000104581026000999"]

    # Consensus 13F overlap with 1 primary fund + 1 mocked peer fund
    info_xml = b"""<informationTable>
      <infoTable><nameOfIssuer>NVIDIA CORPORATION</nameOfIssuer><cusip>67066G104</cusip>
      <value>500000</value><shrsOrPrnAmt><sshPrnamt>4000</sshPrnamt><sshPrnamtType>SH</sshPrnamtType></shrsOrPrnAmt></infoTable>
    </informationTable>"""
    def fake_sec(url: str) -> bytes:
        if "CIK0001067983.json" in url:
            return json.dumps({"cik": "1067983", "filings": {"recent": {
                "form": ["13F-HR"], "accessionNumber": ["0001067983-26-000001"],
                "filingDate": ["2026-11-16"], "reportDate": ["2026-09-30"], "primaryDocument": ["primary_doc.xml"],
            }}}).encode()
        if "index.json" in url:
            return json.dumps({"directory": {"item": [{"name": "infotable.xml"}]}}).encode()
        if "infotable.xml" in url:
            return info_xml
        raise OSError("skip other funds")
    cs = vc.consensus_13f(fake_sec, {"nvidia": "NVDA"}, datetime(2026, 12, 26, tzinfo=timezone.utc), primary_positions=[{"ticker": "NVDA", "long_shares": 1000}])
    assert cs is not None and cs["overlap"]["NVDA"] == ["berkshire", "leopold"]


def test_company_profile_concurrent_global_profiles(tmp_path):
    calls = []
    def fake_fetch(sym: str):
        calls.append(sym)
        return {"ind": "Semiconductors", "sec": "Technology", "sum": f"Summary for {sym}"}
    rows = cp_prof.refresh_global_profiles(tmp_path, ["8035.T", "6857.T", "ASML.AS"], datetime(2026, 12, 26, tzinfo=timezone.utc), fetch_info=fake_fetch)
    assert set(calls) == {"8035.T", "6857.T", "ASML.AS"}
    assert all(rows[s]["ind"] == "Semiconductors" for s in calls)


def test_updated_configs_rights_news_and_system_one_invariants():
    findings, stats = gate._a4(ROOT, A=date(2026, 12, 26))
    assert findings == []
    for pid in ("fred_public_macro", "eurostat_public_macro", "nasdaq_eu_company_news"):
        assert pid in stats["fully_eligible_ids"]

    nr_doc = json.loads((ROOT / "config/news-radar-v1.json").read_text("utf-8"))
    nr = nr_doc["rss"]["feeds"]
    assert len(nr["prnewswire"]["urls"]) == 3
    ext = nr_doc["extended_feeds"]
    for k in ("nvidia", "amd", "ge_vernova", "quanta_services", "prn_extra", "fed_monetary", "ecb_press", "boj_whatsnew", "boe_news", "uk_ons", "jpx_news"):
        assert k in ext and ext[k]["enabled"] is True

    gfs = json.loads((ROOT / "config/global-free-sources-v1.json").read_text("utf-8"))["sources"]
    assert {"insider", "conferences", "dividends", "qfii_sector", "sbl"} <= set(gfs["twse"]["extra_urls"])
    assert {"insider", "rev_high", "qfii_sector", "sbl"} <= set(gfs["tpex"]["extra_urls"])

    s1 = json.loads((ROOT / "config/system-one-v1.json").read_text("utf-8"))["kinds"]
    for k in ("pricing_power_sentence", "capex_discipline_sentence"):
        assert k in s1 and s1[k]["enabled"] is False
