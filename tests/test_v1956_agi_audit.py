"""v19.5.6 audit tests: multi-currency/IFRS signed RPO upgrade, Buffett sr.vg, and full pool rotation."""
import json
import re
import sys
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import card_extras as x
import company_profile as cp_prof
import earnings_dates as ed
import publish_sealed_snapshot as pub
import revenue_consensus_quarterly as rcq
import v342_sec_seal as seal

TODAY = date(2026, 12, 24)


def test_signed_rpo_auto_upgrades_level_4_and_5_across_us_gaap_and_ifrs_currencies():
    rev = {"lv": 2, "g12": 25.0, "m12": 1250.0, "ccy": "USD"}
    block_l5 = {"rev": rev, "ord": {"lv": 5, "m12": 1250.0, "ccy": "USD"}, "pg": ["B", 25.0, 10.0, 40.0]}
    us_facts = {
        "facts": {
            "us-gaap": {
                "Revenues": {"units": {"USD": [{"start": "2025-10-01", "end": "2026-09-30", "val": 1000.0, "form": "10-K", "filed": "2026-11-01"}]}},
                x.RPO_TAG: {"units": {"USD": [
                    {"end": "2025-09-30", "val": 400.0, "form": "10-Q", "filed": "2025-11-01"},
                    {"end": "2026-09-30", "val": 640.0, "form": "10-Q", "filed": "2026-11-01"},
                ]}},
            }
        }
    }
    got = x.estimates(block_l5, 1000.0, us_facts, TODAY)
    assert (got["o12"], got["oB"], got["oA"]) == (60.0, "R", [640, "USD"])

    # IFRS non-USD (EUR) 20-F filer with TransactionPriceAllocatedToTheRemainingPerformanceObligations
    eur_block = {"rev": {**rev, "ccy": "EUR"}, "ord": {"lv": 4, "m12": 120.0, "ccy": "EUR"}, "pg": ["B", 25.0, 10.0, 40.0]}
    ifrs_facts = {
        "facts": {
            "ifrs-full": {
                "Revenue": {"units": {"EUR": [{"start": "2025-01-01", "end": "2025-12-31", "val": 1000.0, "form": "20-F", "filed": "2026-03-01"}]}},
                "TransactionPriceAllocatedToTheRemainingPerformanceObligations": {"units": {"EUR": [
                    {"end": "2025-06-30", "val": 500.0, "form": "6-K", "filed": "2025-08-01"},
                    {"end": "2026-06-30", "val": 750.0, "form": "6-K", "filed": "2026-08-01"},
                ]}},
            }
        }
    }
    got_eur = x.estimates(eur_block, 1000.0, ifrs_facts, TODAY)
    assert (got_eur["o12"], got_eur["oB"], got_eur["oA"]) == (50.0, "R", [750, "EUR"])

    # Stale RPO (> ANCHOR_MAX_DAYS old) must NOT upgrade to signed 'R'
    stale_facts = json.loads(json.dumps(us_facts))
    for r in stale_facts["facts"]["us-gaap"][x.RPO_TAG]["units"]["USD"]:
        r["end"] = r["end"].replace("2026", "2024").replace("2025", "2023")
    got_stale = x.estimates(block_l5, 1000.0, stale_facts, TODAY)
    assert got_stale["oB"] == "V" and got_stale["o12"] == 25.0

    # Cross-currency guard: JPY RPO (5B JPY ~ $33M USD = 3.3% of $1B USD TTM) must NOT falsely upgrade to signed 'R'
    jpy_facts = {
        "facts": {
            "ifrs-full": {
                "Revenue": {"units": {"JPY": [{"start": "2025-01-01", "end": "2025-12-31", "val": 1.5e11, "form": "20-F", "filed": "2026-03-01"}]}},
                "TransactionPriceAllocatedToTheRemainingPerformanceObligations": {"units": {"JPY": [
                    {"end": "2025-09-30", "val": 4e9, "form": "6-K", "filed": "2025-11-01"},
                    {"end": "2026-09-30", "val": 5e9, "form": "6-K", "filed": "2026-11-01"},
                ]}},
            }
        }
    }
    got_jpy = x.estimates(block_l5, 1e9, jpy_facts, TODAY, ttm_ccy="USD", fx={"JPY": {"usd_per_unit": 0.0066}})
    assert got_jpy["oB"] == "V" and got_jpy["o12"] == 25.0
    # Conversely, 50B JPY RPO (~$330M USD = 33% of $1B USD TTM) DOES upgrade via FX normalization
    for r in jpy_facts["facts"]["ifrs-full"]["TransactionPriceAllocatedToTheRemainingPerformanceObligations"]["units"]["JPY"]:
        r["val"] *= 10
    got_jpy_big = x.estimates(block_l5, 1e9, jpy_facts, TODAY, ttm_ccy="USD", fx={"JPY": {"usd_per_unit": 0.0066}})
    assert (got_jpy_big["o12"], got_jpy_big["oB"], got_jpy_big["oA"]) == (25.0, "R", [50_000_000_000, "JPY"])


def test_listed_symbols_and_attach_cover_deep_and_evicted_cards(monkeypatch):
    t20 = {"rows": [{"ticker": "MU"}], "gt20": {"rows": [[1, "2330.TW"]]}, "rdr": {"rows": [[1, "3363.TWO"]]}, "bnk": {"items": {"NVDA": []}}}
    syms = x.listed_symbols(t20, {"AVGO": {}}, deep={"6857.T": {}}, evicted={"OLDX"})
    assert syms == ["2330.TW", "MU", "AVGO", "NVDA", "3363.TWO", "6857.T", "OLDX"]

    seen = {}
    bodies = {
        pub.VM_TOP20_KEY: pub._jd(t20),
        pub.VM_COMPANY_KEY: pub._jd({"cards": {"AVGO": {}}, "evicted": {"OLDX": {"ev": "2026-12-20"}}}),
        pub.VM_COMPANY_DEEP_KEY: pub._jd({"cards": {"6857.T": {}}}),
    }
    monkeypatch.setattr(x, "compose", lambda top, cards, deep, *a, **kw: (seen.update(deep=set(deep), evicted=set(kw.get("evicted") or ())), {"MU": {"p12": 30.0}})[1])
    out = x.attach(bodies)
    assert seen == {"deep": {"6857.T"}, "evicted": {"OLDX"}}
    assert json.loads(out[pub.VM_TOP20_KEY])["x"] == {"MU": {"p12": 30.0}}


def test_serenity_vg_buffett_owner_fcf_and_yield_cleanliness():
    vg = seal._sr_vg({"fcf_ttm": 12.5e9, "sbc_ttm": 2.5e9, "gross_margin": 0.624}, mc=200e9)
    assert vg == "實質FCF $10.0B｜FCF殖利率 +5.0%｜毛利 62.4%"
    assert len(vg) <= 64 and not re.search(seal._SR_DENY_PAT, vg) and not re.search(r"\b[A-Z][A-Z0-9]*(?:_[A-Z0-9]+)+\b", vg)
    neg = seal._sr_vg({"fcf_ttm": 3e8, "sbc_ttm": 8e8, "market_cap_usd": 10e9})
    assert neg == "實質FCF -$500M｜FCF殖利率 -5.0%"
    assert seal._sr_vg({}) is None


def test_automatic_symbol_rotation_covers_pool_radar_bottleneck_and_topic_leaders(tmp_path):
    import shutil
    (tmp_path / "data/cache").mkdir(parents=True)
    (tmp_path / "data/v342-sec-core/output").mkdir(parents=True)
    shutil.copytree(ROOT / "config", tmp_path / "config")
    (tmp_path / "config/revenue-guidance-v1.json").write_text(json.dumps({"schema": "s", "consensus_enabled": True, "symbols": ["NVDA"]}), "utf-8")
    (tmp_path / cp_prof.REPORT).write_text(json.dumps({"ranks": [{"ticker": "MU"}], "universe": [{"ticker": "AVGO"}]}), "utf-8")
    pool = {
        "global_top20": [{"symbol": "2330.TW"}],
        "members": [{"symbol": "ANET"}, {"symbol": "CRDO"}],
        "discovery_radar": [{"symbol": "AAOI"}],
        "bottleneck_watchlist": [{"symbol": f"BNK{i}"} for i in range(30)],
    }
    (tmp_path / "data/cache/active_pool.json").write_text(json.dumps(pool), "utf-8")

    prof_syms = cp_prof.card_symbols(tmp_path)
    assert {"MU", "AVGO", "2330.TW", "ANET", "CRDO", "AAOI", "BNK0", "BNK19"} <= set(prof_syms)
    assert "BNK20" not in prof_syms

    reg_syms = rcq.registry_symbols(tmp_path / "config/revenue-guidance-v1.json")
    assert {"NVDA", "ANET", "CRDO", "2330.TW", "AAOI", "BNK0", "BNK24"} <= set(reg_syms)
    assert "BNK25" not in reg_syms

    ed_syms = set(ed.names(tmp_path))
    catalog = json.loads((ROOT / "config/bottleneck-search-catalog-v1.json").read_text("utf-8"))
    leaders = {it[0].upper() for t in catalog["topics"] for it in t["leaders"] if it}
    assert leaders <= ed_syms
