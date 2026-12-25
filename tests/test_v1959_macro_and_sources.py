"""v19.5.9 regression tests: Serenity macro dual-track scoring, 1:1 chokepoints, KR DART zh, non-US yields & profiles."""
import json
import sys
from datetime import date, datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import card_extras as ce
import company_profile as prof
import earnings_dates as ed
import industry_rotation as ir
import nonus_events as ne

TODAY = date(2026, 12, 25)
NOW = datetime(2026, 12, 25, 13, 0, tzinfo=timezone.utc)


def test_phase_knowledge_withheld_emitted_and_exact():
    sig_ok = {
        "signal_id": "s1", "kind": "PRICE", "as_of": "2026-12-01",
        "evidence_family": "bls_ppi", "source_url": "https://data.bls.gov/timeseries/PCU334413334413",
        "direction": "UP", "value": 8.0,
    }
    sig_future = {**sig_ok, "signal_id": "s_future", "as_of": "2027-01-15"}
    ph_clean = ir.assess_phase([sig_ok], TODAY, scope="industry")
    assert ph_clean["withheld_signal_ids"] == []
    assert ir.phase_knowledge_withheld([{"industry_id": "a", "phase": ph_clean}]) == {"affected_industries": 0, "signals": 0}

    ph_future = ir.assess_phase([sig_ok, sig_future], TODAY, scope="industry")
    assert ph_future["withheld_signal_ids"] == ["s_future"]
    assert ir.phase_knowledge_withheld([{"industry_id": "a", "phase": ph_future}]) == {"affected_industries": 1, "signals": 1}


def test_macro_config_chokepoints_and_quantum_purity():
    cfg = ir.load_config()
    cat = json.loads((ROOT / "config/bottleneck-search-catalog-v1.json").read_text("utf-8"))
    mc = cat["macro_chokepoints"]
    for ind in cfg["industries"]:
        iid = ind["industry_id"]
        assert iid in mc and len(mc[iid]) >= 20
        assert ind.get("chokepoint_zh") == mc[iid]
    q = next(i for i in cfg["industries"] if i["industry_id"] == "quantum_computing_cryo_sensing")
    assert "KEYS" not in q["tickers"]
    assert "6857.T" not in q.get("global_peers", []) and "7735.T" not in q.get("global_peers", [])
    assert q.get("pre_commercial_watch") is True
    assert "MLCC" not in mc["strategic_metals_copper_rare_earth"]
    assert "製程檢測點" not in mc["advanced_packaging_hbm"]
    assert "RPO" not in mc["ai_pcb_ccl_abf_substrates"]


def test_serenity_macro_overlay_rewards_quality_and_penalizes_pre_commercial():
    cfg = ir.load_config()
    fml = cfg["strength_formula"]
    hbm = next(i for i in cfg["industries"] if i["industry_id"] == "advanced_packaging_hbm")
    qtm = next(i for i in cfg["industries"] if i["industry_id"] == "quantum_computing_cryo_sensing")

    frames_prof = {"operating_income_now": {1: {"val": 5e9}, 2: {"val": 2e9}, 3: {"val": 1e9}}}
    frames_loss = {"operating_income_now": {1: {"val": -5e7}, 2: {"val": -3e7}, 3: {"val": -2e7}}}

    d_hbm, m_hbm = ir._serenity_overlay(
        hbm, frames_prof, [1, 2, 3], fml, gm_med=4.1, om_med=20.2, dil_med=0.8,
        peer_yoy={"000660.KS": 327.9, "6857.T": 58.2, "BESI.AS": 45.0},
        top20_set={"MU", "000660.KS", "6857.T", "BESI.AS"},
    )
    d_qtm, m_qtm = ir._serenity_overlay(
        qtm, frames_loss, [1, 2, 3], fml, gm_med=-18.5, om_med=-40.0, dil_med=9.3,
        peer_yoy={}, top20_set={"MU", "000660.KS"},
    )
    assert d_hbm >= 35.0 and m_hbm["profitable_ratio"] == 1.0 and "serenity_caution" not in m_hbm
    assert m_hbm["global_peers_yoy"]["count"] == 3 and len(m_hbm["serenity_top20_hits"]) == 4
    assert d_qtm <= -50.0 and m_qtm["profitable_ratio"] == 0.0 and "商化前" in m_qtm["serenity_caution"]


def test_korean_dart_filings_translated_including_suffixes():
    assert ne.kr_text("임원ㆍ주요주주특정증권등소유상황보고서") == ("0", "高層／大股東持股異動申報")
    assert ne.kr_text("동일인등출자계열회사와의상품ㆍ용역거래변경") == ("0", "集團內部交易（變更）")
    assert ne.kr_text("단일판매ㆍ공급계약체결취소") == ("0", "簽訂銷售或供貨合約（撤銷）")
    assert ne.kr_text("중간(분기)배당결정") == ("0", "決議發放季／期中股利")
    assert ne.kr_text("중간(분기)배당결정취소") == ("0", "決議發放季／期中股利（撤銷）")
    # Cached raw Korean rows automatically upgrade & deduplicate in merge()
    old_raw = [["2026-12-23", "0", "韓文公告：임원ㆍ주요주주특정증권등소유상황보고서", "DART", "https://dart.fss.or.kr/api/link.jsp?rcpNo=20261223000681"]]
    merged = ne.merge(old_raw, [], TODAY)
    assert len(merged) == 1 and merged[0][2] == "高層／大股東持股異動申報"


def test_nonus_dividend_yield_fallback_and_zero_distinction():
    quotes = [
        {"symbol": "000660.KS", "currency": "KRW", "financialCurrency": "KRW", "dividendYield": 1.92},
        {"symbol": "005930.KS", "currency": "KRW", "financialCurrency": "KRW", "dividendYield": 10.02},
        {"symbol": "440110.KQ", "currency": "KRW", "financialCurrency": "KRW", "dividendYield": 0.0},
        {"symbol": "6857.T", "currency": "JPY", "financialCurrency": "JPY", "trailingAnnualDividendYield": 0.0029, "dividendYield": 0.36},
        {"symbol": "AMZN", "currency": "USD", "financialCurrency": "USD", "trailingAnnualDividendYield": 0.0},
        {"symbol": "BAD", "currency": "USD", "financialCurrency": "USD", "trailingAnnualDividendYield": 0.30, "dividendYield": 0.0},
    ]
    got = ed.update_yields({}, quotes, NOW)
    assert got["000660.KS"][0] == 1.92
    assert got["005930.KS"][0] == 10.02
    assert got["440110.KQ"][0] == 0.0
    assert got["6857.T"][0] == 0.29  # trailingAnnualDividendYield takes precedence
    assert "AMZN" not in got and "BAD" not in got
    assert ce.market_yield(None, 0.0) == 0.0
    assert ce.market_yield(1.5, 0.0) is None  # never override real paid dividend with 0


def test_serenity_overlay_defends_against_nonfinite_inputs():
    cfg = ir.load_config()
    hbm = next(i for i in cfg["industries"] if i["industry_id"] == "advanced_packaging_hbm")
    delta, meta = ir._serenity_overlay(
        hbm, None, ["1", "2"], cfg["strength_formula"],
        gm_med=float("-inf"), om_med=float("-inf"), dil_med=float("nan"),
        peer_yoy={"000660.KS": float("nan"), "6857.T": None},
        top20_set=["MU"],
    )
    assert delta == 4.0 and "global_peers_yoy" not in meta and "serenity_caution" not in meta


def test_nonus_company_profile_sources_honest_and_bounded():
    # FADU from Yahoo summary
    fadu = prof.nonus_profile_fields(
        "440110.KQ",
        {"ind": "Semiconductors", "sum": "FADU Inc., a fabless semiconductor company, develops flash controller architecture for solid-state drives (SSD) for data center customers."},
        None, None, None,
    )
    assert fadu and "SSD" in fadu["pr"] and "Yahoo" in fadu["pr"] and len(fadu["pr"]) <= 60
    assert fadu["cu"] and "資料中心" in fadu["cu"] and len(fadu["cu"]) <= 60

    # SK Hynix with verified catalog role + supply chain customer
    roles, custs = prof._nonus_catalog_and_customers(ROOT)
    hynix = prof.nonus_profile_fields("000660.KS", None, None, roles.get("000660.KS"), custs.get("000660.KS"))
    assert hynix and hynix["pr"] and "NVDA" in (hynix["cu"] or "")

    # Taiwan stock from TWSE OpenAPI
    tw = prof.nonus_profile_fields("6446.TW", None, ("生物製劑與創新藥物研發製造", "證交所資料"), None, None)
    assert tw and "證交所資料" in tw["pr"] and len(tw["pr"]) <= 60
