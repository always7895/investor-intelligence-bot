#!/usr/bin/env python3
"""Regression tests for v19.5.3 6-domain audit & remediation."""
import hashlib
import json
import sys
import time
from datetime import date, datetime, timezone
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
for p in (str(ROOT / "scripts"), str(ROOT / "tools/golive")):
    if p not in sys.path:
        sys.path.insert(0, p)

import bottleneck_top20_v3 as top20
import core_primitives as cp
import global_universe as gu
import kv_snapshot
import sec_core_b33 as b33
import source_health as sh
import source_silence as ss
import track_record as tr
import v345_collect as vc


def test_s1_drain_skips_spawn_when_only_second_engine_wait_rows(tmp_path, monkeypatch):
    """When WAIT rows already have reasoner answers, s1_drain must not spin-spawn Nemotron."""
    rt = tmp_path / "rt"
    rt.mkdir()
    monkeypatch.setenv("II_FAST_CACHE", str(tmp_path / "fc"))
    monkeypatch.setenv("V342_FAST_CACHE_DIR", str(tmp_path / "fc"))
    monkeypatch.setattr(cp, "_S1_DB", [None, None])
    monkeypatch.setattr(
        cp,
        "detect_system_one",
        lambda *a, **k: {"available": False, "reasoner": None, "vision_vl": None, "engines": [], "hardware": {"free_ram_gb": 32.0}},
    )
    spawned = []
    monkeypatch.setattr(
        cp,
        "ensure_system_one_live",
        lambda role="any", **k: (spawned.append(role), {"available": False, "reasoner": None, "vision_vl": None, "engines": [], "hardware": {"free_ram_gb": 32.0}})[1],
    )
    now_ts = int(time.time())
    kind, cfg = next((k, c) for k, c in cp.s1_kinds().items() if c.get("enabled"))
    cp._s1_cache_db(
        rt,
        lambda c: (
            c.execute("DELETE FROM s1_questions"),
            c.execute(
                "INSERT INTO s1_questions(k,kind,version,state,priority,status,answers,added,seen,retry_at) VALUES(?,?,?,?,?,?,?,?,?,?)",
                ("k1", kind, cfg["version"], "{}", 5, "WAIT", json.dumps({"reasoner": {"YES": 0.9, "NO": 0.1}}), now_ts, now_ts, 0),
            ),
            c.commit(),
        ),
    )
    try:
        res = cp.s1_drain(rt, 600.0)
        assert spawned == []
        assert res["asked"] == 0
        assert res["queue"] == 1
        assert all(v is not None for v in res["engines"].values())
    finally:
        cp._s1_db_close()


def test_write_nonsec_store_ignores_unchanged_rebuilt_dicts(tmp_path):
    """Value equality (!=) avoids rewriting unchanged symbols into ~delta.json."""
    rt = tmp_path / "rt"
    (rt / "data/cache/nonsec_fundamentals/shards").mkdir(parents=True)
    now = datetime(2026, 12, 25, 1, 0, tzinfo=timezone.utc)
    sym_data = {"2330.TW": {"quarterlyTotalRevenue": [{"asOfDate": "2026-09-30", "reportedValue": {"raw": 100.0}}]}}
    vc._write_nonsec_store(rt, {"symbols": dict(sym_data)}, {}, now=now, max_age_hours=24, source_meta={})
    old = vc.load_fresh_cache(rt, "nonsec_fundamentals", now, ignore_age=True)["payload"]
    sym_copy = json.loads(json.dumps(sym_data))
    vc._write_nonsec_store(rt, {"symbols": sym_copy}, old, now=now, max_age_hours=24, source_meta={})
    delta_file = rt / "data/cache/nonsec_fundamentals/shards/~delta.json"
    assert not delta_file.exists()


def test_last_steps_full_copy_zero_budget_when_not_due(tmp_path, monkeypatch):
    """When full_copy is not due, its min-seconds budget is 0 so it does not emit SKIPPED_DEADLINE."""
    import state_backup
    monkeypatch.setattr(state_backup, "is_production", lambda root: True)
    monkeypatch.setattr(state_backup, "load_config", lambda root: {"target": str(tmp_path / "bak")})
    monkeypatch.setattr(state_backup, "full_copy_due", lambda target, now=None: False)
    steps = dict((name, secs) for name, secs, _ in vc.last_steps(tmp_path, lambda *a: 0, lambda: 1000.0))
    assert steps["full_copy"] == 0.0
    monkeypatch.setattr(state_backup, "full_copy_due", lambda target, now=None: True)
    steps2 = dict((name, secs) for name, secs, _ in vc.last_steps(tmp_path, lambda *a: 0, lambda: 1000.0))
    assert steps2["full_copy"] == 600.0


def test_expiry_lines_skips_disabled_sources(tmp_path):
    """runtime_enabled=False policies must not emit false expiry warnings."""
    (tmp_path / "config").mkdir(parents=True)
    (tmp_path / "config/public-data-provider-rights-v1.json").write_text(
        json.dumps({
            "providers": [
                {"id": "disabled-feed", "runtime_enabled": False, "review_valid_through": "2026-12-26"},
                {"id": "active-feed", "runtime_enabled": True, "review_valid_through": "2026-12-30"},
            ]
        }),
        encoding="utf-8",
    )
    lines = vc.expiry_lines(tmp_path, date(2026, 12, 25))
    joined = "\n".join(lines)
    assert "disabled-feed" not in joined
    assert "active-feed" in joined


def test_source_silence_options_and_nasdaq_us_holiday_grace(tmp_path):
    """Options venues with 0 reads stay monitored; nasdaq-us-screener allows 5 closed days."""
    doc = {
        "generated_at": "2026-12-25T01:00:00Z",
        "collection": {
            "chain_health": {
                "US": {"read": 0, "two_sided": 0, "read_error": 2, "healthy": False},
                "STOCKHOLM": {"read": 0, "two_sided": 0, "empty": 1, "healthy": False},
            }
        },
    }
    res = ss._options(lambda rel: doc, tmp_path, datetime(2026, 12, 25, 1, 0, tzinfo=timezone.utc))
    assert res == {"options:US": False, "options:STOCKHOLM": False}
    assert ss.CLOSED_DAYS.get("price:nasdaq-us-screener", 0) >= 5


def test_source_health_adr_ratio_ceiling_and_override(tmp_path):
    """Default ratio ceiling is 1.35; 000660.KS override allows up to 2.0 before flagging."""
    rt = tmp_path / "rt"
    (rt / "config").mkdir(parents=True)
    (rt / "data/cache").mkdir(parents=True)
    now = datetime(2026, 12, 25, 1, 0, tzinfo=timezone.utc)
    (rt / "data/cache/active_pool.json").write_text(json.dumps({"generated_at": "2026-12-25T00:30:00Z"}), encoding="utf-8")
    (rt / "config/option-adr-map-v1.json").write_text(
        json.dumps({
            "listings": {
                "2330.TW": {"adr": "TSM", "ratio": 5},
                "000660.KS": {"adr": "HXSCL", "ratio": 1, "max_premium": 2.0},
            }
        }),
        encoding="utf-8",
    )
    conn = gu.connect(rt / gu.DEFAULT_REL)
    try:
        gu.upsert_fx_daily(conn, [
            {"ccy": "TWD", "rate_date": "2026-12-24", "usd_per_unit": 1.0},
            {"ccy": "KRW", "rate_date": "2026-12-24", "usd_per_unit": 1.0},
        ])
        gu.upsert_prices(conn, [
            {"symbol": "2330.TW", "trade_date": "2026-12-23", "close": 20.0, "adj_close": 20.0, "ccy": "TWD"},
            {"symbol": "2330.TW", "trade_date": "2026-12-24", "close": 20.0, "adj_close": 20.0, "ccy": "TWD"},
            {"symbol": "TSM", "trade_date": "2026-12-23", "close": 125.0, "adj_close": 125.0, "ccy": "USD"},
            {"symbol": "TSM", "trade_date": "2026-12-24", "close": 125.0, "adj_close": 125.0, "ccy": "USD"},
            {"symbol": "000660.KS", "trade_date": "2026-12-23", "close": 100.0, "adj_close": 100.0, "ccy": "KRW"},
            {"symbol": "000660.KS", "trade_date": "2026-12-24", "close": 100.0, "adj_close": 100.0, "ccy": "KRW"},
            {"symbol": "HXSCL", "trade_date": "2026-12-23", "close": 180.0, "adj_close": 180.0, "ccy": "USD"},
            {"symbol": "HXSCL", "trade_date": "2026-12-24", "close": 180.0, "adj_close": 180.0, "ccy": "USD"},
        ])
    finally:
        gu.close_safely(conn)
    assert sh.ratios(rt, now) == datetime(2026, 12, 25, 0, 30, tzinfo=timezone.utc)
    # Push TSM to 140 (1.40x > 1.35 -> raises Problem)
    conn = gu.connect(rt / gu.DEFAULT_REL)
    try:
        gu.upsert_prices(conn, [
            {"symbol": "TSM", "trade_date": "2026-12-23", "close": 140.0, "adj_close": 140.0, "ccy": "USD"},
            {"symbol": "TSM", "trade_date": "2026-12-24", "close": 140.0, "adj_close": 140.0, "ccy": "USD"},
        ])
    finally:
        gu.close_safely(conn)
    with pytest.raises(sh.Problem, match="TSM"):
        sh.ratios(rt, now)


def test_track_record_subunit_gbp_and_yoy_nonpositive_guards():
    """track_record normalizes GBp/GBP across days; top20/b33 guard <=0 YoY denominators."""
    class Book:
        def close(self, sym, day):
            return ("2026-12-01", 1000.0, "GBp") if day == date(2026, 12, 1) else ("2026-12-24", 20.0, "GBP")
        def usd(self, ccy, day):
            return 1.25 if ccy == "GBP" else None
        def split_factor(self, *a):
            return 1.0

    local_ret, usd_ret, stale = tr.growth(Book(), "AZN.L", date(2026, 12, 1), date(2026, 12, 24))
    assert local_ret == pytest.approx(1.0)
    assert usd_ret == pytest.approx(1.0)
    assert stale is False
    # Negative prior-year quarter revenue must NOT produce inverted YoY in sec_fundamentals
    rev_series = (
        "Revenues",
        {
            "2025-09-30": {"end": "2025-09-30", "start": "2025-07-01", "val": -100.0, "unit": "USD"},
            "2026-09-30": {"end": "2026-09-30", "start": "2026-07-01", "val": 200.0, "unit": "USD"},
        },
    )
    assert top20.sec_fundamentals("TEST", 1, {"facts": {}}, revenue_series=rev_series) is None


def test_kv_snapshot_restore_fails_closed_on_expired_run_key(tmp_path):
    """restore must abort before writing any key if any snapshot run key expired."""
    snap_dir = tmp_path / "snap"
    snap_dir.mkdir()
    run_id = "20261224T090000Z-abcdef123456"
    b0 = b"{}"
    b1 = json.dumps({"run_id": run_id}).encode()
    (snap_dir / "k000.bin").write_bytes(b0)
    (snap_dir / "k001.bin").write_bytes(b1)
    now = int(time.time())
    (snap_dir / "index.json").write_text(
        json.dumps({
            "schema": kv_snapshot.SCHEMA,
            "run_id": run_id,
            "keys": [
                {"name": f"snapshot:{run_id}:k1", "file": "k000.bin", "sha256": hashlib.sha256(b0).hexdigest(), "expiration": now - 10},
                {"name": kv_snapshot.POINTER, "file": "k001.bin", "sha256": hashlib.sha256(b1).hexdigest(), "expiration": now + 86400},
            ],
        }),
        encoding="utf-8",
    )
    puts = []
    class FakeClient:
        def put(self, k, *a):
            puts.append(k)
        def get(self, k):
            return None

    with pytest.raises(kv_snapshot.SnapshotError, match="KV_SNAPSHOT_RUN_KEY_EXPIRED"):
        kv_snapshot.restore(FakeClient(), snap_dir, dry=False)
    assert puts == []


def test_global_universe_tw_monthly_qtd_bridge_and_ky_usd_guard():
    """_bg computes 2-month QTD YoY bridge; _ak refuses to divide TWD monthly sum by USD quarterly revenue."""
    months = {
        "2026-10": {"monthly_revenue_twd": 150.0, "revenue_ly_twd": 100.0},
        "2026-11": {"monthly_revenue_twd": 170.0, "revenue_ly_twd": 100.0},
    }
    res = gu._bg(months, "2026-09-30")
    assert res == (pytest.approx(0.6), 2)
    # _ak with USD quarterly revenue and TWD monthly revenue lacking revenue_ly_twd must NOT cross-currency divide
    m_only = {
        "2026-10": {"monthly_revenue_twd": 3000.0},
        "2026-11": {"monthly_revenue_twd": 3000.0},
        "2026-12": {"monthly_revenue_twd": 3000.0},
    }
    rev_q = [("2025-12-31", 300.0)]  # USD
    assert gu._ak("3661.TW", date(2027, 1, 15), "2026-09-30", rev_q, {"months": m_only}, None, rev_ccy="USD") is None
    assert gu._ak("3661.TW", date(2027, 1, 15), "2026-09-30", rev_q, {"months": m_only}, None, rev_ccy="TWD") == pytest.approx(29.0)
