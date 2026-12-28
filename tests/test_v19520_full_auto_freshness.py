"""v19.5.20 Full Auto-Update, Auto-Rotation & Zero-Blind-Spot Freshness Tests."""
from __future__ import annotations

import json
import sys
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT / "scripts") not in sys.path:
    sys.path.insert(0, str(ROOT / "scripts"))

import industry_rotation as ir  # noqa: E402
import v342_sec_seal as seal  # noqa: E402
import v345_collect as vc  # noqa: E402


def test_ma_per_exchange_mode_surfaces_open_asia_market_on_holiday():
    """Holiday-closed TW/KR (12/24) must NOT outvote open JP/CN (12/25); single-ticker noise still rejected."""
    syms = {}
    for i in range(150):
        syms[f"{2000 + i}.TW"] = {"asof": "2026-12-24"}
    for i in range(30):
        syms[f"{100000 + i}.KS"] = {"asof": "2026-12-24"}
    for i in range(40):
        syms[f"{6000 + i}.T"] = {"asof": "2026-12-25"}
    # 1 noisy outlier in Japan should NOT override Japan's 40-stock mode (2026-12-25)
    syms["9999.T"] = {"asof": "2026-12-26"}
    mr = seal._ma({"symbols": syms})
    assert mr == {"亞": "2026-12-25"}
    assert seal._ma_txt(mr, "2026-12-24") == "亞 12/25"


def test_collect_taifex_pcr_inst_writes_valid_cache_and_flows_to_seal(tmp_path):
    now = datetime(2026, 12, 27, 19, 0, tzinfo=timezone.utc)
    pcr_json = json.dumps([
        {"Date": "20261224", "PutCallOIRatio%": "59.95", "PutCallVolumeRatio%": "125.24"},
        {"Date": "20261223", "PutCallOIRatio%": "45.46"},
    ]).encode("utf-8")
    inst_json = json.dumps([
        {"Date": "20261224", "ContractCode": "臺指選擇權", "Item": "自營商", "OpenInterest(Long)": "100", "OpenInterest(Short)": "50", "OpenInterest(Net)": "50"},
        {"Date": "20261224", "ContractCode": "臺指選擇權", "Item": "外資及陸資", "OpenInterest(Long)": "52952", "OpenInterest(Short)": "39449", "OpenInterest(Net)": "13503"},
    ]).encode("utf-8")

    def fake_fetch(url: str) -> bytes:
        if "PutCallRatio" in url:
            return pcr_json
        if "InstitutionalTraders" in url:
            return inst_json
        raise AssertionError(f"unexpected url: {url}")

    status = vc.collect_taifex_pcr_inst(tmp_path, fetch_fn=fake_fetch, now=now)
    assert status == "OK:2026-12-24"
    cache_file = tmp_path / "data/cache/taifex-pcr-inst-latest.json"
    doc = json.loads(cache_file.read_text(encoding="utf-8"))
    assert doc["pcr"] == 0.5995
    assert doc["inst"] == {"d": "2026-12-24", "f_net": 13503, "f_call": 52952, "f_put": 39449}

    # Second immediate call respects 6-hour freshness guard (zero redundant fetches)
    assert vc.collect_taifex_pcr_inst(tmp_path, fetch_fn=lambda u: (_ for _ in ()).throw(RuntimeError("should skip")), now=now) == "SKIPPED_FRESH"

    # Verify v342_sec_seal._tx_flow reads it cleanly
    flow = seal._tx_flow(tmp_path, {}, now.date())
    assert flow["pcr"] == 0.5995
    assert flow["inst"] == {"d": "2026-12-24", "f_net": 13503, "f_call": 52952, "f_put": 39449}


def test_industry_rotation_eliminates_rpo_and_inventory_blind_spots():
    cfg = ir.load_config()
    # Hardware industry with 0 RPO filers but strong PPI, gross margin, CapEx & Taiwan revenue
    hw_row = {
        "industry_id": "ai_pcb_ccl_abf_substrates",
        "name_zh": "AI 高階載板、銅箔基板與高速 PCB",
        "name_en": "AI PCB & ABF Substrates",
        "sic": ["3672"],
        "member_count": 10,
        "quarter": "2026 Q3",
        "quarter_end": "2026-09-30",
        "price": {"yoy_pct": 83.1, "series": [{"series": "PCU334412334412", "month": "2026-11", "prior": 100.0, "latest": 183.1, "yoy_pct": 83.1}]},
        "revenue": {"matched": 8, "prior": 1e9, "now": 1.41e9, "yoy_pct": 41.1},
        "backlog": {"matched": 0, "prior": 0.0, "now": 0.0, "yoy_pct": None},
        "inventory": {"matched": 5, "prior": 2e8, "now": 2.4e8, "yoy_pct": 20.0},
        "inventory_minus_revenue_pp": -21.1,
        "taiwan": {"categories": ["2383"], "tickers": ["2383"], "count": 4, "month": "2026-11", "yoy_pct": 48.5},
        "gross_margin_change_pp": 2.5,
        "gross_margin_expanding_share": 0.8,
        "dilution_yoy_pct": -0.5,
        "supply_capex": {"count": 5, "yoy_pct": 36.4, "expanding_ratio": 0.8},
        "leaders": [{"cik": 1, "name": "TTM Tech", "revenue": 5e8}],
        "phase": {"phase": "CONFIRMED", "constraint_families": ["PRICE", "MARGIN"], "relief_families": [], "next_review": "2027-01-15"},
        "strength": 82,
        "data_completeness_pct": 90,
        "top5_revenue_share_pct": 65.0,
    }
    card = ir.to_macro_card(hw_row, 6, cfg)
    deep = ir.to_deep_analysis(hw_row, cfg)
    assert "可比 RPO 申報不足" not in card["supply_constraint_chokepoint"]
    assert "供給端資本支出年增 +36.4%" in card["supply_constraint_chokepoint"]
    assert "BLS 生產者物價年增 +83.1%" in card["supply_constraint_chokepoint"]
    assert "可比 RPO 申報不足" not in deep["bottleneck"]

    # Cloud/SaaS industry with no physical inventory -> uses CapEx + RPO instead of "存貨與營收的可比資料不足"
    cloud_row = {
        **hw_row,
        "industry_id": "cloud_cybersecurity_ai_infra",
        "backlog": {"matched": 6, "prior": 5e9, "now": 6.68e9, "yoy_pct": 33.6},
        "inventory": {"matched": 0, "prior": 0.0, "now": 0.0, "yoy_pct": None},
        "inventory_minus_revenue_pp": None,
    }
    cloud_deep = ir.to_deep_analysis(cloud_row, cfg)
    assert "存貨與營收的可比資料不足" not in cloud_deep["supply"]
    assert "輕資產／服務模式無實體存貨" in cloud_deep["supply"]
    assert "6 家 RPO 年增 +33.6%" in cloud_deep["supply"]
