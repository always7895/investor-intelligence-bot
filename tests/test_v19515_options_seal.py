"""Regression tests for Track C: Sell Call 3-tier delta discipline, TAIFEX flow, seal speed & Buffett alignment."""
import json
import math
import shutil
import sys
from datetime import date, datetime, timezone
from pathlib import Path
from unittest.mock import patch

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import build_market_quotes_options as mq
import v342_sec_seal as seal


def _leg(strike, bid, ask, delta, oi=500):
    return {
        "strike": strike,
        "bid": bid,
        "ask": ask,
        "delta": delta,
        "delta_exact": delta,
        "delta_basis": "QUOTE_IMPLIED",
        "oi": oi,
    }


def test_covered_call_balanced_caps_delta_at_040():
    # Rejects near-ATM 0.45 call so BALANCED never picks >0.40 sell-away trap
    rows_trap = [_leg(115.0, 1.0, 1.1, 0.15), _leg(101.0, 4.5, 4.6, 0.45)]
    tiers, mid = mq.covered_call_tiers([], 100.0, 14, prepared=rows_trap)
    assert [(t["role"], t["strike"]) for t in tiers] == [("HIGH_STRIKE", 115.0)]
    assert mid is None

    # Picks 3 clean tiers when 0.15 / 0.25 / 0.32 exist alongside >0.40 trap
    rows_full = [
        _leg(115.0, 1.0, 1.1, 0.15),
        _leg(110.0, 2.0, 2.1, 0.25),
        _leg(106.0, 3.0, 3.1, 0.32),
        _leg(101.0, 5.0, 5.1, 0.48),
    ]
    tiers, mid = mq.covered_call_tiers([], 100.0, 20, prepared=rows_full)
    assert [(t["role"], t["strike"]) for t in tiers] == [("HIGH_STRIKE", 115.0), ("BALANCED", 106.0)]
    assert mid is not None and (mid["role"], mid["strike"]) == ("MIDDLE", 110.0)
    assert all(t["delta"] <= 0.40 for t in [*tiers, mid])


def test_collect_threadpool_and_hv_preload(tmp_path):
    assert mq.collect([], lambda x: x, math.inf) == {}
    got = mq.collect(["A", "B", "C", "D"], lambda s: s.lower(), math.inf)
    assert got == {"A": "a", "B": "b", "C": "c", "D": "d"}

    # Preload reads local bars cache without network and build() clears _HVC
    bars_dir = tmp_path / "data/cache/universe_prices/bars"
    bars_dir.mkdir(parents=True)
    bars = []
    d = date(2026, 6, 1)
    px = 100.0
    while len(bars) < 80:
        if d.weekday() < 5:
            px = round(px * (1.01 if len(bars) % 2 == 0 else 0.992), 4)
            bars.append([int(d.strftime("%Y%m%d")), px, px, 100000])
        d = date.fromordinal(d.toordinal() + 1)
    (bars_dir / "TEST.json").write_text(json.dumps(bars), "utf-8")
    stamp = "2026-09-25T15:00:00Z"
    with patch.object(mq, "ROOT", tmp_path):
        mq._HVC.clear()
        mq._preload_hv(["TEST"], stamp)
        assert ("TEST", "USD", "2026-09-25") in mq._HVC
        with patch.object(mq, "_g2", side_effect=AssertionError("network must not be called")):
            hv = mq.load_historical_volatility("TEST", "USD", stamp)
        assert hv is not None and hv["hv20"] > 0 and hv["hv60"] > 0
        mq._HVC.clear()


def test_sr_vg_backward_compat_and_buffett_append():
    # Exact backward compatibility with test_v1958_jpm_audit.py:109 when no Buffett extras
    base = seal._sr_vg({"fcf_ttm": 500e6, "sbc_ttm": 100e6, "gross_margin": 0.65}, mc=10e9)
    assert base == "實質FCF $400M｜FCF殖利率 +4.0%｜毛利 65.0%"

    # Appends Buffett metrics when present, bounded <= 64 chars, no -0% or -$0
    rich = seal._sr_vg(
        {
            "fcf_ttm": 500e6,
            "sbc_ttm": 100e6,
            "gross_margin": 0.65,
            "roic": 0.28,
            "net_cash_usd": 4.2e9,
            "ev_to_gp": 12.3,
        },
        mc=10e9,
    )
    assert rich.startswith(base + "｜")
    assert "ROIC 28%" in rich
    assert "淨現金 $4.2B" in rich
    assert len(rich) <= 64
    assert "-0%" not in rich and "-$0" not in rich

    neg_debt = seal._sr_vg({"roic": -0.001, "net_cash_usd": -2.5e9, "ev_to_gp": 8.5})
    assert "ROIC 0%" in neg_debt and "淨負債 $2.5B" in neg_debt and "EV/毛利 8.5x" in neg_debt


def test_radar_warn_expanded_and_slejf_preserved(tmp_path):
    for flag in ("SBC_MASKED_FCF", "CAPEX_BLOAT_LOW_IROIC", "CYCLICAL_PEAK_TRAP", "MA_INORGANIC_DISCOUNT"):
        assert flag in seal._RADAR_WARN

    (tmp_path / "data/cache").mkdir(parents=True)
    pool = {
        "asof": "2026-12-26",
        "discovery_radar": [
            {
                "symbol": "SMAL",
                "market": "US",
                "revenue_ttm_usd": 1.2e8,
                "score": 82.0,
                "adv_usd": 3e6,
                "revenue_yoy": 0.45,
                "risk_tags": ["SMALL_CAP_DISCOVERY", "LIQUIDITY_TIER_B"],
                "flags": ["SBC_MASKED_FCF", "FCF_POSITIVE_CONFIRMED"],
            }
        ],
    }
    (tmp_path / "data/cache/active_pool.json").write_text(json.dumps(pool), "utf-8")
    blk = seal.discovery_radar_block(tmp_path, datetime(2026, 12, 26, 12, tzinfo=timezone.utc))
    assert blk is not None
    assert blk["w"] == {"SMAL": 1}
    assert blk["rows"][0][6] == "SLF"


def test_macro_serenity_conditional_buffett_line(tmp_path):
    (tmp_path / "data/cache").mkdir(parents=True)
    (tmp_path / "config").mkdir(parents=True)
    base_pool = {
        "asof": "2026-12-26",
        "global_top20": [
            {"symbol": "AAA", "cik": 1, "archetype": "HARDWARE_SUPPLY_BOTTLENECK", "buyback_ttm": 1e9, "shares_yoy": -0.02},
            {"symbol": "BBB", "cik": 2, "archetype": "SOFTWARE_CLOUD_NETWORK", "buyback_ttm": 0.0, "shares_yoy": 0.01},
        ],
    }
    p = tmp_path / "data/cache/active_pool.json"
    p.write_text(json.dumps(base_pool), "utf-8")
    with patch.object(seal, "SCRATCH", tmp_path):
        ctx_no_bf, _ = seal.macro_serenity([], {})
        assert not any("巴菲特護城河" in ln for ln in ctx_no_bf["lines"])

        base_pool["global_top20"][0].update(roic=0.25, net_cash_usd=5e9, owner_fcf_margin=0.22)
        base_pool["global_top20"][1].update(roic=0.12, net_cash_usd=-1e9, owner_fcf_margin=-0.05)
        p.write_text(json.dumps(base_pool), "utf-8")
        ctx_bf, _ = seal.macro_serenity([], {})
        assert any(ln == "巴菲特護城河：淨現金 1 檔｜實質FCF正 1 檔｜高ROIC 1 檔" for ln in ctx_bf["lines"])
        assert all(len(ln) <= 90 for ln in ctx_bf["lines"])


def test_taifex_eod_lazy_optional_pcr_and_inst_and_strikes_locked(tmp_path):
    assert seal.TAIFEX_STRIKES == 3
    rt = tmp_path / "rt"
    for d in ("cloud/src/v213", "config", "data/cache"):
        (rt / d).mkdir(parents=True)
    shutil.copy(ROOT / "cloud/src/v213/snapshot-seal.ts", rt / "cloud/src/v213/snapshot-seal.ts")
    shutil.copy(ROOT / "config/taifex-stock-option-underlyings-v1.json", rt / "config/taifex-stock-option-underlyings-v1.json")
    now = datetime(2026, 12, 26, 10, tzinfo=timezone.utc)
    items = [
        {
            "trade_date": "2026-12-24",
            "trading_session": "REGULAR",
            "contract_code": "CDO",
            "contract_month_week": "202701",
            "option_type": "call",
            "strike": k,
            "settlement_price": 2.0,
            "open_interest_contracts": oi,
            "volume_contracts": 10,
            "attribution": {"provider": "TAIFEX", "license": "OGDL-1.0"},
        }
        for k, oi in ((1000, 10), (1050, 90), (1100, 50), (1150, 5))
    ]
    (rt / "data/cache/taifex-options-eod-latest.json").write_text(json.dumps({"items": items}), "utf-8")

    # Without flow cache: no pcr/inst keys emitted, top 3 strikes preserved
    body0 = json.loads(seal.taifex_eod_lazy(rt, now)[seal.TAIFEX_KEY])
    assert "pcr" not in body0 and "inst" not in body0
    assert len(body0["symbols"]["2330.TW"]["expiries"][0]["c"]) == 3

    # With valid pcr/inst cache: emitted cleanly
    flow_path = rt / "data/cache/taifex-pcr-inst-latest.json"
    flow_path.write_text(
        json.dumps({"trade_date": "2026-12-24", "pcr": 1.1456, "inst": {"d": "2026-12-24", "f_net": 12345, "f_call": 40000, "f_put": 27655}}),
        "utf-8",
    )
    body1 = json.loads(seal.taifex_eod_lazy(rt, now)[seal.TAIFEX_KEY])
    assert body1["pcr"] == 1.1456
    assert body1["inst"] == {"d": "2026-12-24", "f_net": 12345, "f_call": 40000, "f_put": 27655}

    # Stale or malformed flow cache: fail-closed, omitted
    flow_path.write_text(
        json.dumps({"trade_date": "2026-11-01", "pcr": -1.0, "inst": {"d": "2026-11-01", "f_net": "bad", "f_call": 1, "f_put": 1}}),
        "utf-8",
    )
    body2 = json.loads(seal.taifex_eod_lazy(rt, now)[seal.TAIFEX_KEY])
    assert "pcr" not in body2 and "inst" not in body2


def test_rjc_invalidates_on_file_update(tmp_path):
    import os, time
    p = tmp_path / "sample.json"
    p.write_text(json.dumps({"v": 1, "pad": "x" * 70000}), "utf-8")
    old = time.time() - 10
    os.utime(p, (old, old))
    seal._JC.clear()
    assert seal._rjc(p)["v"] == 1
    assert len(seal._JC) == 1
    p.write_text(json.dumps({"v": 222, "pad": "y" * 70000}), "utf-8")
    assert seal._rjc(p)["v"] == 222
    # Monkeypatching cp.load must not be bypassed by _pool()
    with patch.object(seal.cp, "load", return_value={"mocked": True}):
        assert seal._pool(tmp_path) == {"mocked": True}


def test_option_adr_map_new_verified_crosslistings():
    doc = json.loads((ROOT / "config/option-adr-map-v1.json").read_text("utf-8"))["listings"]
    for local, adr, src in (("RACE.MI", "RACE", "20-F"), ("STMPA.PA", "STM", "20-F"), ("CLS.TO", "CLS", "20-F"), ("FNV.TO", "FNV", "40-F")):
        assert local in doc
        assert doc[local]["adr"] == adr
        assert doc[local]["ratio"] == 1
        assert doc[local]["source"] == src


def test_nonsec_subset_prefers_sqlite_over_shard_merge(tmp_path):
    import global_universe as gu
    import v345_collect as offslot

    now = datetime(2026, 12, 26, 12, tzinfo=timezone.utc)
    fake_doc = {
        "payload": {
            "sharded": True,
            "tw": {"2330.TW": {"monthly_yoy": 0.3}},
            "fetched_at": {"2330.TW": "2026-12-25T00:00:00Z"},
            "symbols": {},
        }
    }
    with patch.object(seal, "SCRATCH", tmp_path), \
         patch.object(offslot, "load_fresh_cache", return_value=fake_doc), \
         patch.object(gu, "open_runtime_store", return_value="CONN"), \
         patch.object(gu, "close_safely"), \
         patch.object(gu, "pit_series", return_value={"2330.TW": {"quarterlyTotalRevenue": []}}), \
         patch.object(gu, "merge_nonsec_shards", side_effect=AssertionError("must not merge shards when sqlite hit")):
        out, tw, ft = seal._nonsec_subset(now, ["2330.TW"])
    assert out == {"2330.TW": {"quarterlyTotalRevenue": []}}
    assert tw == {"2330.TW": {"monthly_yoy": 0.3}}
    assert ft == {"2330.TW": "2026-12-25"}

