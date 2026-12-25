"""v19.5.4 regression tests: Serenity logic parity, data coverage zero blind spots, and structural slimming."""
import json
import sys
import urllib.error
from datetime import date, datetime, timedelta, timezone
from pathlib import Path
from types import SimpleNamespace

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / "scripts")]

import company_profile as cp_prof
import core_primitives as cp
import dynamic_pool as dp
import global_universe as gu
import serenity_archetypes as sa
import source_health as sh
import source_silence as ss
import state_backup as sb
import v345_collect as vc

UTC = timezone.utc
NOW = datetime(2026, 12, 25, 10, 0, tzinfo=UTC)


def test_serenity_archetypes_2hop_cap_zero_div_and_semi_annual_scale():
    # 1. _prior_organic does not raise ZeroDivisionError when growth <= -1.0
    assert sa._prior_organic({}, -1.0, 0.2, 100.0, 0.0) == 0.2
    assert sa._prior_organic({}, -1.5, 0.2, 100.0, 0.0) == 0.2

    # 2. 2-hop synthetic lead_days is capped at lead_days_max
    cfg = sa.load_config()
    cap = float(cfg["lead_graph"]["lead_days_max"])
    half = cap * 0.75
    links = [
        {"upstream": "A", "downstream": "B", "weight": 0.9, "lead_days": half},
        {"upstream": "B", "downstream": "C", "weight": 0.9, "lead_days": half},
    ]
    g = sa.SupplyChainLeadGraph(links, cfg=cfg)
    hop2 = [ln for ln in g.links if ln["upstream"] == "A" and ln["downstream"] == "C"]
    assert len(hop2) == 1 and hop2[0]["lead_days"] == cap
    res = g.propagate({"A": [("2026-06-30", 0.6)]}, "2026-12-25")
    assert "C" in res and res["C"]["lead_confidence"] > 0

    # 3. Semi-annual basis uses 2x instead of 4x when extrapolating single-period EBIT for interest coverage
    m_semi = {
        "revenue_yoy": 1.0, "revenue_yoy_prev": 0.5, "revenue_ttm": 200.0, "revenue_ttm_prior": 100.0,
        "revenue": 100.0, "revenue_prior": 50.0, "revenue_basis": "SEMI_ANNUAL_2H_BASIS",
        "gross_margin": 0.4, "ebit": 10.0, "interest_expense": 15.0, "total_debt": 80.0, "cash": 10.0,
    }
    m_q = {**m_semi, "revenue_basis": "QUARTERLY"}
    s_semi = sa.precision_score_v5("TEST.L", "3674", "semiconductor", m_semi)
    s_q = sa.precision_score_v5("TEST.L", "3674", "semiconductor", m_q)
    # 2x EBIT = 20 -> cov=1.33 < 2.0 (distressed); 4x EBIT = 40 -> cov=2.67 >= 2.0 (not distressed)
    assert "INTEREST_COVERAGE_DISTRESS" in s_semi["flags"]
    assert "INTEREST_COVERAGE_DISTRESS" not in s_q["flags"]
    assert s_semi["score"] < s_q["score"]


def test_dynamic_pool_liquidity_fallback_and_sbc_abs():
    cfg = dp.load_config()
    day = date(2026, 12, 24)
    bars = [(20261201 + i, 50.0, None, 200_000.0) for i in range(20)]
    lq = dp.liquidity(bars, day, cfg, fx_rate=1.0)
    assert lq["dv"] == 10_000_000.0 and lq["dv_ok"] is True

    # Negative SBC tag value still produces positive sbc_to_revenue
    qs = [(f"{y}-{a}", f"{y}-{b}") for y in (2024, 2025, 2026)
          for a, b in (("01-01", "03-31"), ("04-01", "06-30"), ("07-01", "09-30"), ("10-01", "12-31"))][:11]
    rev, sbc = [], []
    for i, (s, e) in enumerate(qs):
        filed = str(date.fromisoformat(e) + timedelta(35))
        fm = "10-K" if e.endswith("12-31") else "10-Q"
        yr = [j for j, q in enumerate(qs[:i + 1]) if q[0][:4] == s[:4]]
        rev.append({"start": s, "end": e, "filed": filed, "form": fm, "val": 250e6})
        sbc.append({"start": qs[yr[0]][0], "end": e, "filed": filed, "form": fm, "val": -50e6 * len(yr)})
    facts = {"cik": 1, "facts": {"us-gaap": {
        "Revenues": {"units": {"USD": rev}},
        "ShareBasedCompensation": {"units": {"USD": sbc}},
    }}}
    rows = {r["end"]: {**r, "unit": "USD"} for r in rev}
    ex = dp._v5_extra_metrics(facts, {"quarter_end": "2026-09-30", "revenue_ttm": 1e9, "currency": "USD"}, "2026-12-24", rows)
    assert ex["sbc_to_revenue"] == 0.2


def test_global_universe_nonsec_sbc_interest_coverage_halted_and_ni_partial():
    ends = ["2025-12-31", "2026-03-31", "2026-06-30", "2026-09-30"]
    mk = lambda vals: [{"asOfDate": d, "currencyCode": "USD", "reportedValue": {"raw": v}} for d, v in zip(ends, vals)]
    series = {
        "quarterlyTotalRevenue": mk([100.0, 100.0, 100.0, 100.0]),
        "quarterlyOperatingIncome": mk([10.0, 10.0, 10.0, 10.0]),
        "quarterlyOperatingCashFlow": mk([25.0, 25.0, 25.0, 25.0]),
        "quarterlyInterestExpense": mk([10.0, 10.0, 10.0, 10.0]),
        "quarterlyStockBasedCompensation": mk([-10.0, -10.0, -10.0, -10.0]),
    }
    rev_q = gu._pit_rows(series, "quarterlyTotalRevenue", "2026-12-24")
    pack = gu._nonsec_ttm_pack(series, "2026-12-24", ends, [], rev_q)[12]
    assert pack["sbc_to_revenue"] == 0.1  # abs(-40) / 400
    assert pack["interest_coverage"] == 2.5  # max(ebit=40, cfo=100) / 40

    # liquidity_screen filters halted symbols (volume <= 0 for >= 2 of last 5 bars)
    db = gu.connect(":memory:")
    try:
        rows = []
        d0 = date(2026, 11, 20)
        for i in range(25):
            day_s = (d0 + timedelta(days=i)).isoformat()
            rows.append({"symbol": "LIVE.T", "trade_date": day_s, "close": 1000.0, "adj_close": 1000.0, "volume": 100_000.0, "ccy": "JPY"})
            vol = 0.0 if i >= 22 else 100_000.0
            rows.append({"symbol": "HALT.T", "trade_date": day_s, "close": 1000.0, "adj_close": 1000.0, "volume": vol, "ccy": "JPY"})
        gu.upsert_prices(db, rows)
        kept, counts = gu.liquidity_screen(db, (d0 + timedelta(days=24)).isoformat(), dp.load_config(), {"JPY": 0.007})
        assert "LIVE.T" in kept and "HALT.T" not in kept and counts.get("HALTED") == 1
    finally:
        gu.close_safely(db)


def test_source_silence_preserves_timers_monitors_yahoo_markets_and_stockholm_grace(tmp_path):
    assert ss.CLOSED_DAYS["price:nasdaq-stockholm-main"] == 5
    assert ss.CLOSED_DAYS["price:nasdaq-stockholm-first-north"] == 5
    cache = tmp_path / "data/cache"
    cache.mkdir(parents=True)
    # Seed price_shards_latest.json with JAPAN/KOREA/HK/CANADA rows
    (cache / "price_shards_latest.json").write_text(json.dumps({
        "shards": {
            "JAPAN": {"rows": {"7203": [3000.0, 0.5, "2026-12-24", "JPY", 0]}, "sources": []},
            "KOREA": {"rows": {"005930": [55000.0, 0.1, "2026-12-24", "KRW", 0]}, "sources": []},
            "HK": {"rows": {"0700": [400.0, 0.2, "2026-12-24", "HKD", 0]}, "sources": []},
            "CANADA": {"rows": {"SHOP": [150.0, 0.3, "2026-12-24", "CAD", 0]}, "sources": []},
        }
    }), encoding="utf-8")
    seen = ss.marks(tmp_path, NOW)
    for m in ("japan", "korea", "hk", "canada"):
        assert f"其他市場股價/price:{m}" in seen and seen[f"其他市場股價/price:{m}"] is not None

    # Transient read failure of price_shards_latest.json must NOT wipe existing timers (incl. US/TW rows)
    ss.watch(tmp_path, NOW)
    old_state = json.loads((tmp_path / ss.STATE).read_text("utf-8"))
    old_state["其他市場股價/price:japan"] = ["deadbeef1234", "2026-12-10", "2026-12-20"]
    old_state["美股股價/price:nasdaq-us-screener"] = ["aaaabbbbcccc", "2026-12-11", "2026-12-20"]
    old_state["台股股價/price:twse-day-all"] = ["ddddeeeeffff", "2026-12-12", "2026-12-20"]
    (tmp_path / ss.STATE).write_text(json.dumps(old_state), encoding="utf-8")
    (cache / "price_shards_latest.json").write_text("{corrupt", encoding="utf-8")
    # Write one valid file so watch() writes new state
    (cache / "earnings_dates_latest.json").write_text(json.dumps({"rows": {"NVDA": ["2027-02-25", 1, "yahoo", "2026-12-24"]}}), encoding="utf-8")
    ss.watch(tmp_path, NOW)
    after = json.loads((tmp_path / ss.STATE).read_text("utf-8"))
    assert after["其他市場股價/price:japan"] == ["deadbeef1234", "2026-12-10", "2026-12-20"]
    assert after["美股股價/price:nasdaq-us-screener"] == ["aaaabbbbcccc", "2026-12-11", "2026-12-20"]
    assert after["台股股價/price:twse-day-all"] == ["ddddeeeeffff", "2026-12-12", "2026-12-20"]

    # Empty or partial_carry-only Yahoo market still emits None so watch() can trigger no-answer
    (cache / "price_shards_latest.json").write_text(json.dumps({
        "shards": {
            "JAPAN": {"rows": {"7203": [3000.0, 0.5, "2026-12-20", "JPY", 0]}, "sources": [{"id": "yahoo", "partial_carry": True}]},
            "KOREA": {"rows": {}, "sources": []},
        }
    }), encoding="utf-8")
    seen2 = ss.marks(tmp_path, NOW)
    assert seen2["其他市場股價/price:japan"] is None
    assert seen2["其他市場股價/price:korea"] is None


def test_company_profile_refused_preserves_old_generated_at(tmp_path):
    cache = tmp_path / "Cache/sec_companyfacts"
    rt = tmp_path / "runtime"
    cache.mkdir(parents=True)
    (rt / "data/cache").mkdir(parents=True)
    (cache / "company_tickers.json").write_text(json.dumps({"0": {"ticker": "NVDA", "cik_str": 1045810}}), encoding="utf-8")
    (rt / cp_prof.OUTPUT).write_text(json.dumps({"schema": cp_prof.SCHEMA, "generated_at": "2026-12-20T01:00:00Z", "complete": True, "rows": {}}), encoding="utf-8")
    res = cp_prof.collect(rt, NOW, fetch=lambda u: (_ for _ in ()).throw(OSError("down")), cache_dir=cache, symbols=["NVDA"])
    assert cp_prof.refused(rt) is True
    assert res["generated_at"] == "2026-12-20T01:00:00Z" and res["complete"] is False


def test_v345_collect_skips_phantom_tw_bulk_and_robots_403_not_cached_24h(tmp_path, monkeypatch):
    # 1. Production heal_stale_caches (tw_bulk=None) must NOT call global_free_sources.fetch_taiwan_full_market
    monkeypatch.setattr(vc, "rights_gate", lambda *a: [])
    monkeypatch.setattr(vc, "sync_price_shards_to_pit", lambda *a, **k: {"status": "OK", "rows": 0})
    monkeypatch.setattr(vc, "sync_tw_official_daily_prices", lambda *a, **k: {"status": "OK", "rows": 5})
    called = []
    monkeypatch.setattr("global_free_sources.fetch_taiwan_full_market", lambda *a, **k: called.append(1) or {"2330": 1})
    healed = vc.heal_stale_caches(tmp_path, NOW, runner=lambda *a: 0)
    assert called == [] and "tw_bulk" not in healed

    # 2. Explicit tw_bulk kwarg is still supported for tests
    healed2 = vc.heal_stale_caches(tmp_path, NOW, runner=lambda *a: 0, tw_bulk=lambda d: {"2330.TW": {}})
    assert healed2["tw_bulk"] == "OK:1"

    # 3. robots.txt 403 does not persist 24h Disallow cache to disk
    rt = tmp_path / "rt"
    (rt / "data/cache").mkdir(parents=True)
    tickers = tmp_path / "tickers.json"
    tickers.write_text(json.dumps({"fields": ["cik", "name", "ticker", "exchange"], "data": [[1045810, "NVIDIA", "NVDA", "Nasdaq"]]}), encoding="utf-8")
    cfg = json.loads((ROOT / "config/news-radar-v1.json").read_text("utf-8"))
    cfg["sec"]["feeds"] = {}
    cfg["rss"]["feeds"] = {"demo": {"enabled": True, "ttl_hours": 1, "requests_per_run": 1, "urls": ["https://example.test/feed.xml"]}}
    def fetch_403(url):
        if url.endswith("robots.txt"):
            raise urllib.error.HTTPError(url, 403, "Forbidden", {}, None)
        return b"<rss><channel></channel></rss>"
    res = vc.collect(rt, NOW, force=True, fetch=fetch_403, sec_fetch=lambda u: b"", sleep_fn=lambda _: None, tickers_file=tickers, config=cfg)
    assert res["sources"]["demo"] == "OFF:ROBOTS_DISALLOWED"
    assert not list((rt / "data/cache/news_radar/http").glob("*.json"))


def test_state_backup_keeps_critical_caches_and_dead_helpers_removed():
    patterns = {k.pattern for k in sb.KEEP}
    assert {
        "data/cache/nonus_events_latest.json",
        "data/cache/source_marks_latest.json",
        "data/cache/company_profile_latest.json",
    } <= patterns
    assert not hasattr(sh, "file_time")
    assert not (ROOT / "config/line-public-symbols.json").exists()
    assert "sec_bulk" not in vc._a and "asia_filings" not in vc._a

    # TW monthly _o() handles candidate absent from nonsec_symbols without UnboundLocalError or cross-stock bleed
    inp = SimpleNamespace(
        cfg=dp.load_config(),
        tw_rows=[
            {"symbol": "9999.TW", "yoy": 85.0, "ytd_yoy": 70.0, "ytd_twd": 1e10, "ym": "2026-11", "name": "NoFund"},
        ],
        nonsec_symbols={},
        fx_rates={"TWD": 0.031},
    )
    out = dp._o(inp, date(2026, 12, 24))
    assert "9999.TW" in out and out["9999.TW"]["symbol"] == "9999.TW"

    # Policy subclasses preserve __slots__ immutability (no __dict__, __delattr__ blocked)
    import public_options_provider_gate as popg
    pol = popg.PublicOptionPolicy({"demo": {"id": "demo"}})
    assert not hasattr(pol, "__dict__")
    try:
        del pol._providers
        assert False, "expected AttributeError"
    except AttributeError:
        pass
