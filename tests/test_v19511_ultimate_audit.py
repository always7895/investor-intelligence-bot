"""v19.5.11 full-stack adversarial audit tests across all 5 converged domains."""
from __future__ import annotations

import json
import sys
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import build_market_quotes_options as bmqo  # noqa: E402
import company_profile as cprof  # noqa: E402
import core_primitives as cp  # noqa: E402
import industry_rotation as ir  # noqa: E402
import revenue_consensus_quarterly as rcq  # noqa: E402
import source_health as sh  # noqa: E402
import v342_sec_seal as seal  # noqa: E402


def test_phase0_source_health_checks_strict_tuple_and_xbrl_tags_intact():
    assert isinstance(sh.CHECKS, tuple) and len(sh.CHECKS) == 26
    assert all(isinstance(c.logs, tuple) for c in sh.CHECKS)
    nonus = next(c for c in sh.CHECKS if c.part == "海外公告")
    assert nonus.logs == ("nonus_events",)
    assert ("us-gaap", "Revenues") in cp.REVENUE_TAGS
    assert ("us-gaap", "PaymentsToAcquirePropertyPlantAndEquipment") in cp.CAPEX_TAGS
    assert ("us-gaap", "RevenueRemainingPerformanceObligation") in cp.RPO_TAGS
    assert "CREATE TABLE IF NOT EXISTS fundamentals_pit" in __import__("global_universe").SCHEMA


def test_domain1_company_profile_two_tier_customers_and_quarterly_capex():
    # Two-tier customer distinction: CONFIRMED vs CHANGED
    f_conf = cprof.nonus_profile_fields("000660.KS", None, None, "HBM 龍頭", ["輝達(NVDA)"], ["台積電(2330.TW)"])
    assert f_conf is not None and "供應鏈文件佐證客戶" in f_conf["cu"] and "NVDA" in f_conf["cu"]
    f_part = cprof.nonus_profile_fields("BESI.AS", None, None, "混合鍵合", None, ["台積電(2330.TW)"])
    assert f_part is not None and "公開文件技術合作／生態系夥伴" in f_part["cu"] and "非具名占比客戶" in f_part["cu"]
    f_id = cprof.nonus_profile_fields("073490.KQ", None, None, None, None, None, id_ind="高速互連晶片、交換器與主動銅纜")
    assert f_id is not None and "宏觀產業分類" in f_id["pr"] and "COMMON_STOCK" not in f_id["pr"]
    m_inds = cprof._load_macro_industries(ROOT)
    assert m_inds.get("440110.KQ") and "COMMON_STOCK" not in m_inds.values()

    # Quarterly CapEx beats stale annual when 5..7 quarters exist and latest is > 180d newer than annual
    today = date(2026, 12, 25)
    series = {
        "quarterlyCapitalExpenditure": [
            {"asOfDate": d, "reportedValue": {"raw": v}}
            for d, v in [
                ("2025-03-31", -1e6), ("2025-06-30", -1e6), ("2025-09-30", -1e6),
                ("2025-12-31", -1e6), ("2026-03-31", -2e6), ("2026-06-30", -2e6), ("2026-09-30", -3e6),
            ]
        ],
        "quarterlyTotalRevenue": [
            {"asOfDate": "2026-09-30", "reportedValue": {"raw": 20e6}},
        ],
        "annualCapitalExpenditure": [
            {"asOfDate": "2024-12-31", "reportedValue": {"raw": -10e6}},
            {"asOfDate": "2025-12-31", "reportedValue": {"raw": -5.7e6}},
        ],
        "annualTotalRevenue": [
            {"asOfDate": "2025-12-31", "reportedValue": {"raw": 50e6}},
        ],
    }
    cx = cprof.statement_capex(series, today)
    assert cx["cxP"] == "單季至 2026-09" and cx["cx"] == 200.0


def test_domain2_ps_relative_annual_bridge_loss_cap_and_high_val_fallback():
    start = date(2024, 12, 27)
    closes = [[(start + timedelta(days=7 * i)).isoformat(), 100.0] for i in range(104)]
    # Only 6 quarters available (typical non-US Yahoo feed), plus audited FY2024 annual
    quarters = [
        {"end": "2025-03-31", "revenue": 25.0, "filed": "2025-05-15"},
        {"end": "2025-06-30", "revenue": 30.0, "filed": "2025-08-14"},
        {"end": "2025-09-30", "revenue": 35.0, "filed": "2025-11-14"},
        {"end": "2025-12-31", "revenue": 40.0, "filed": "2026-02-14"},
        {"end": "2026-03-31", "revenue": 45.0, "filed": "2026-05-15"},
        {"end": "2026-06-30", "revenue": 50.0, "filed": "2026-08-14"},
        {"end": "2026-09-30", "revenue": 55.0, "filed": "2026-11-14"},
    ]
    base_inp = {
        "symbol": "440110.KQ",
        "quarters": quarters,
        "ann_series": [["2024-12-31", 40.0], ["2025-12-31", 130.0]],
        "price": {"last": 100.0, "ccy": "KRW", "closes": closes, "shares": None, "is_ads": False, "fx": {"KRW": 0.0007}},
    }
    rel = rcq.ps_relative(base_inp, 190.0)
    assert rel is not None and len(rel) >= 90

    # Loss-making company must NOT receive multiple expansion above 1.0 (blocks +188% mirage)
    rev_block = {"_f": [60.0, 65.0, 70.0, 75.0], "_base": [40.0, 45.0, 50.0, 55.0], "band": {"pct": 15.0}}
    px_block = {"v": "QUOTED"}
    pg_loss = rcq.price_estimate({**base_inp, "loss_making": True}, rev_block, px_block)
    pg_prof = rcq.price_estimate({**base_inp, "loss_making": False}, rev_block, px_block)
    assert pg_loss is not None and pg_prof is not None
    # Revenue growth is (270/190 - 1) = +42.1%; loss-making cannot exceed pure revenue growth
    assert pg_loss[1] <= 42.2 and pg_prof[1] > pg_loss[1]

    # Expensive stock (current price 3x historical -> m50 < 1.0) gets compressed even on fallback
    exp_closes = [[(start + timedelta(days=7 * i)).isoformat(), 30.0 if i < 90 else 100.0] for i in range(104)]
    exp_inp = {**base_inp, "price": {**base_inp["price"], "closes": exp_closes}}
    pg_exp = rcq.price_estimate(exp_inp, rev_block, {"v": "無報價情境"})
    assert pg_exp is not None and pg_exp[0] == "A" and pg_exp[1] < 42.1


def test_domain3_macro_config_clean_and_tiebreak_and_capex():
    cfg = ir.load_config()
    by_id = {x["industry_id"]: x for x in cfg["industries"]}
    assert "000660.KS" not in by_id["enterprise_storage_hdd_nand"]["global_peers"]
    assert "440110.KQ" in by_id["enterprise_storage_hdd_nand"]["global_peers"]
    assert "ASM.AS" in by_id["semicap_euv_etch_materials"]["global_peers"]

    # _why explains Serenity overlay/tiebreak change honestly instead of claiming identical numbers
    before = {"s": 100.0, "c": {"rev": [50.0, 30.0]}, "tb": 10.0}
    after = {"s": 100.0, "c": {"rev": [50.0, 30.0]}, "tb": 22.5}
    assert seal._why(before, after) == "Serenity 品質疊加／潛力細分調整"

    # to_deep_analysis uses local supply_capex when present, falls back cleanly when absent
    sample = {
        "industry_id": "test_ind", "name_zh": "測試產業", "name_en": "Test", "sic": ["3674"],
        "member_count": 5, "quarter": "2026 Q3", "quarter_end": "2026-09-30",
        "price": {"yoy_pct": 5.0, "series": []},
        "revenue": {"matched": 5, "now": 5e9, "prior": 4e9, "yoy_pct": 25.0},
        "backlog": {"matched": 0, "now": 0.0, "prior": 0.0, "yoy_pct": None},
        "inventory": {"matched": 5, "now": 1e9, "prior": 1e9, "yoy_pct": 0.0},
        "inventory_minus_revenue_pp": -25.0, "leaders": [], "top5_revenue_share_pct": None,
        "phase": {"phase": "EARLY_VALIDATION", "constraint_families": ["bls_ppi"], "relief_families": []},
        "supply_capex": {"count": 6, "yoy_pct": 38.5, "expanding_ratio": 0.83},
    }
    da_with = ir.to_deep_analysis(sample, cfg)
    assert "供給端龍頭資本支出（6 家，本機財報）：年增中位數 +38.5%（擴產占比 83%）" in da_with["capex"]
    sample_no = {k: v for k, v in sample.items() if k != "supply_capex"}
    da_without = ir.to_deep_analysis(sample_no, cfg)
    assert da_without["capex"] == "本資料集未量測買方資本支出；不以推估代替"


def test_domain4_option_shard_contracts_and_stockholm_leaders(monkeypatch):
    assert seal.OPTION_SHARD_KEYS == ("v213:options:v2", "v213:options:v2:s1")
    assert bmqo._h3 == 22
    monkeypatch.setattr(bmqo, "_M", lambda _u: {"data": {"rows": [{"symbol": f"S{i}", "marketCap": str(i)} for i in range(1, 50)]}})
    broad = bmqo._j0(datetime(2026, 12, 25, 12, 0, tzinfo=timezone.utc))
    for st in ("ABB.ST", "ATCO-A.ST", "VOLV-B.ST", "ERIC-B.ST"):
        assert st in broad["se"]
    # Backward compatibility of 2-arg option_priority
    rep = {"ranks": [{"ticker": "NVDA"}, {"ticker": "MU"}]}
    assert seal.option_priority(rep, ["AAPL", "MU", "NVDA"])[:2] == ["NVDA", "MU"]
    # Old cache without 'se' and offline fallback _h0 both inject Swedish leaders
    tmp_cache = ROOT / "data/cache"
    assert set(bmqo._SE) <= set(bmqo._with_se({"us": ["AAPL"]})["se"])
    assert set(bmqo._SE) <= set(bmqo._h0(datetime(2026, 12, 25, 12, 0, tzinfo=timezone.utc), Path("/nonexistent/options_universe.json"))["se"])


def test_r4_pit_merge_dual_sources_and_us_nonrank_loss_and_380d_bound(tmp_path):
    import global_universe as gu
    # 1. Dual SQLite global_pit.sqlite + nonsec_fundamentals triggers gu._pit_merge without TypeError
    (tmp_path / "config").mkdir(parents=True)
    for fn in ("bottleneck-layers-v3.json", "markets-v1.json", "option-adr-map-v1.json", "industry-rotation-v1.json"):
        (tmp_path / "config" / fn).write_text((ROOT / "config" / fn).read_text(encoding="utf-8"), encoding="utf-8")
    (tmp_path / "data/cache/nonsec_fundamentals").mkdir(parents=True)
    conn = gu.connect(tmp_path / gu.DEFAULT_REL)
    try:
        rows = [
            ("440110.KQ", "quarterlyTotalRevenue", "2025-06-30", "2025-08-14", 25.0, "KRW"),
            ("440110.KQ", "quarterlyTotalRevenue", "2025-09-30", "2025-11-14", 30.0, "KRW"),
            ("440110.KQ", "quarterlyTotalRevenue", "2025-12-31", "2026-02-14", 35.0, "KRW"),
            ("440110.KQ", "quarterlyTotalRevenue", "2026-03-31", "2026-05-15", 40.0, "KRW"),
            ("440110.KQ", "annualTotalRevenue", "2024-12-31", "2025-03-31", 40.0, "KRW"),
            ("440110.KQ", "quarterlyNetIncome", "2025-06-30", "2025-08-14", -5.0, "KRW"),
            ("440110.KQ", "quarterlyNetIncome", "2025-09-30", "2025-11-14", -4.0, "KRW"),
            ("440110.KQ", "quarterlyNetIncome", "2025-12-31", "2026-02-14", -3.0, "KRW"),
            ("440110.KQ", "quarterlyNetIncome", "2026-03-31", "2026-05-15", -2.0, "KRW"),
            ("440110.KQ", "annualCapitalExpenditure", "2024-12-31", "2025-03-31", -10.0, "KRW"),
            ("440110.KQ", "annualCapitalExpenditure", "2025-12-31", "2026-03-31", -15.0, "KRW"),
            ("8299.TWO", "annualCapitalExpenditure", "2024-12-31", "2025-03-31", -20.0, "TWD"),
            ("8299.TWO", "annualCapitalExpenditure", "2025-12-31", "2026-03-31", -30.0, "TWD"),
        ]
        conn.executemany(
            "INSERT OR REPLACE INTO fundamentals_pit(symbol,metric,period_end,filed_date,observed_at_utc,value,ccy,tier,source_id) VALUES (?,?,?,?,?,?,?,?,?)",
            [(s, m, pe, ka, f"{ka}T00:00:00Z", v, c, 1, "test") for s, m, pe, ka, v, c in rows],
        )
        conn.commit()
    finally:
        conn.close()
    ns_row = {
        "quarterlyTotalRevenue": [{"asOfDate": "2026-06-30", "reportedValue": {"raw": 45.0}, "currencyCode": "KRW"}],
        "annualTotalRevenue": [{"asOfDate": "2025-12-31", "reportedValue": {"raw": 130.0}, "currencyCode": "KRW"}],
    }
    ns_doc = {"fetched_at": "2026-12-25T00:00:00Z", "payload": {"symbols": {"440110.KQ": ns_row}, "fetched_at": {"440110.KQ": "2026-12-24"}, "tw": {}}}
    (tmp_path / "data/cache/nonsec_fundamentals/latest.json").write_text(json.dumps(ns_doc), encoding="utf-8")

    # Also test US non-ranks loss_making detection directly from SEC facts
    us_facts = {
        "facts": {
            "us-gaap": {
                "Revenues": {"units": {"USD": [
                    {"form": "10-Q", "start": "2025-10-01", "end": "2025-12-31", "filed": "2026-02-10", "val": 50e6},
                    {"form": "10-Q", "start": "2026-01-01", "end": "2026-03-31", "filed": "2026-05-10", "val": 55e6},
                    {"form": "10-Q", "start": "2026-04-01", "end": "2026-06-30", "filed": "2026-08-10", "val": 60e6},
                    {"form": "10-Q", "start": "2026-07-01", "end": "2026-09-30", "filed": "2026-11-10", "val": 65e6},
                ]}},
                "NetIncomeLoss": {"units": {"USD": [
                    {"form": "10-Q", "start": "2025-10-01", "end": "2025-12-31", "filed": "2026-02-10", "val": -10e6},
                    {"form": "10-Q", "start": "2026-01-01", "end": "2026-03-31", "filed": "2026-05-10", "val": -12e6},
                    {"form": "10-Q", "start": "2026-04-01", "end": "2026-06-30", "filed": "2026-08-10", "val": -8e6},
                    {"form": "10-Q", "start": "2026-07-01", "end": "2026-09-30", "filed": "2026-11-10", "val": -9e6},
                ]}},
            }
        }
    }
    us_fp = tmp_path / "CIK0001801368.json"
    us_fp.write_text(json.dumps(us_facts), encoding="utf-8")
    now = datetime(2026, 12, 25, 12, 0, tzinfo=timezone.utc)
    rep = {"ranks": [], "universe": [{"ticker": "440110.KQ"}, {"ticker": "MP"}]}
    inps = rcq.build_inputs(rep, tmp_path, now, fund={"440110.KQ": ns_row}, index={"MP": ("0001801368", us_fp)})
    assert "why_no_data" not in inps["440110.KQ"] or inps["440110.KQ"]["why_no_data"] != "INPUT_ERROR"
    assert len(inps["440110.KQ"].get("quarters") or []) == 5
    assert inps["440110.KQ"].get("loss_making") is True
    assert inps["MP"].get("loss_making") is True

    stmts = cprof.load_statements(tmp_path, ["440110.KQ"], "2026-12-25")
    assert len(stmts["440110.KQ"]["quarterlyTotalRevenue"]) == 5
    peer_yoy, _, cx_map = ir._load_serenity_macro_context(tmp_path, date(2026, 12, 25), ir.load_config())
    assert peer_yoy.get("440110.KQ") == 80.0 and cx_map.get("enterprise_storage_hdd_nand", {}).get("yoy_pct") == 50.0

    # 2. ps_relative enforces 0 < (e - ann_d).days <= 380 and preserves pre-gap quarters
    start = date(2024, 12, 27)
    closes = [[(start + timedelta(days=7 * i)).isoformat(), 100.0] for i in range(104)]
    gapped = {
        "symbol": "BESI.AS",
        "quarters": [
            {"end": "2025-03-31", "revenue": 25.0},
            {"end": "2025-06-30", "revenue": 30.0},
            {"end": "2026-06-30", "revenue": 50.0},  # gap skips 2025-09/12 & 2026-03
            {"end": "2026-09-30", "revenue": 55.0},
        ],
        "ann_series": [["2024-12-31", 100.0], ["2025-12-31", 140.0]],
        "price": {"last": 100.0, "ccy": "EUR", "closes": closes, "shares": None, "is_ads": False, "fx": {"EUR": 1.1}},
    }
    rel_gap = rcq.ps_relative(gapped, 180.0)
    assert rel_gap is not None and len(rel_gap) >= 60


def test_r4_macro_serenity_1hop_confirmed_and_2hop_hub_distinction(tmp_path, monkeypatch):
    (tmp_path / "config").mkdir(parents=True)
    (tmp_path / "data/cache").mkdir(parents=True)
    for fn in ("supply-chain-lead-graph-v1.json", "industry-rotation-v1.json", "option-adr-map-v1.json"):
        (tmp_path / "config" / fn).write_text((ROOT / "config" / fn).read_text(encoding="utf-8"), encoding="utf-8")
    pool = {
        "schema": "active-pool-v1",
        "members": [{"symbol": "NVDA", "cik": 1045810}],
        "lead_telemetry": {"asof": "2026-12-25", "edges": 55, "checked": "2026-12-20", "capex": {"MSFT": 1, "AMZN": 1, "GOOGL": 1, "META": 1}},
    }
    (tmp_path / "data/cache/active_pool.json").write_text(json.dumps(pool), encoding="utf-8")
    monkeypatch.setattr(seal, "SCRATCH", tmp_path)
    inds = [
        {"industry_id": "ai_compute_asic", "leaders": []},
        {"industry_id": "advanced_packaging_hbm", "leaders": []},
        {"industry_id": "semicap_euv_etch_materials", "leaders": []},
    ]
    deep = {x["industry_id"]: {"capex": seal._CAPEX_UNMEASURED} for x in inds}
    _, out_deep = seal.macro_serenity(inds, deep)
    assert out_deep["ai_compute_asic"]["capex"].startswith("下游需求節點資本支出（時點申報）：")
    assert out_deep["advanced_packaging_hbm"]["capex"].startswith("間接需求鏈資本支出（經核心樞紐傳導，時點申報）：")
    assert out_deep["semicap_euv_etch_materials"]["capex"].startswith("間接需求鏈資本支出（經核心樞紐傳導，時點申報）：")
