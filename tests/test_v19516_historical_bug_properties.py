"""v19.5.16 historical bug-mining generative property tests (PF-101..PF-119).

Deterministic-seed property tests turning every historically fixed bug class
and v19.5.14-v19.5.16 hardening invariant into permanent executable guards.
"""
from __future__ import annotations

import ast
import copy
import hashlib
import json
import math
import os
import random
import re
import sqlite3
import sys
import threading
import time
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = ROOT / "scripts"
TOOLS = ROOT / "tools"
for _p in (SCRIPTS, TOOLS / "golive"):
    if str(_p) not in sys.path:
        sys.path.insert(0, str(_p))

import bottleneck_top20_v3 as top20
import build_market_quotes_options as bmo
import build_price_shards as bps
import card_extras
import company_profile
import core_primitives as cp
import dynamic_pool as dp
import earnings_dates
import global_universe as gu
import industry_rotation as ir
import kv_snapshot
import nonus_events
import revenue_consensus_quarterly as rcq
import source_health
import track_record
import v342_cadence as cadence
import v342_sec_seal as seal
import v345_collect as vc


# ---------------------------------------------------------------------------
# Shared test helpers
# ---------------------------------------------------------------------------

def _mk_pit_series(
    q_ends: list[str],
    q_revs: list[float],
    ccy: str = "TWD",
    extra_q: dict[str, list[float]] | None = None,
    annual: dict[str, list[tuple[str, float]]] | None = None,
) -> dict[str, list[dict]]:
    out: dict[str, list[dict]] = {
        "quarterlyTotalRevenue": [
            {"asOfDate": d, "currencyCode": ccy, "reportedValue": {"raw": float(v)}}
            for d, v in zip(q_ends, q_revs)
        ]
    }
    for k, vals in (extra_q or {}).items():
        out[k] = [
            {"asOfDate": d, "currencyCode": ccy, "reportedValue": {"raw": float(v)}}
            for d, v in zip(q_ends, vals)
        ]
    for k, pairs in (annual or {}).items():
        out[k] = [
            {"asOfDate": d, "currencyCode": ccy, "reportedValue": {"raw": float(v)}}
            for d, v in pairs
        ]
    return out


def _mk_daily_bars(end_day: date, n: int, price: float, volume: float = 5_000_000.0) -> list[list]:
    bars: list[list] = []
    cur = end_day - timedelta(days=int(n * 1.6) + 15)
    while cur <= end_day:
        if cur.weekday() < 5:
            d_int = int(cur.strftime("%Y%m%d"))
            bars.append([d_int, float(price), float(price), float(volume)])
        cur += timedelta(days=1)
    return bars[-n:]


class _DummyInputs:
    """Minimal read-only stand-in for dynamic_pool.Inputs used by evaluate_global_symbol."""

    def __init__(
        self,
        *,
        bars_map: dict[str, list[list]],
        fx_rates: dict[str, float],
        cfg: dict,
        splits: dict[str, list[tuple[int, float, float]]] | None = None,
        names: dict[str, str] | None = None,
        quote_ccy: dict[str, str] | None = None,
    ) -> None:
        self.cfg = cfg
        self.fx_rates = dict(fx_rates)
        self.limits = gu.load_thresholds()
        self._bars = bars_map
        self._splits = splits or {}
        self.fallback_names = names or {}
        self.price_currencies = quote_ccy or {}
        self.global_identity = {}
        self.pending = {}
        self.phases = {}
        self.static_layers = {}
        self.rotation_subindustries = {}
        self.lead_confidences = {}
        self.nonus_bases_full = {}
        self.nonus_bases = set()
        self.tw_months = {}
        self.global_pit = None

    def bars(self, sym: str) -> list[list]:
        return self._bars.get(sym, [])

    def split_events(self, sym: str, asof: str | None = None) -> list[tuple[int, float, float]]:
        return list(self._splits.get(sym, ()))


# ---------------------------------------------------------------------------
# PF-101: Repo-wide AST walrus (:=) evaluation-order guard
# ---------------------------------------------------------------------------

def _walrus_defs(node: ast.AST) -> set[str]:
    return {
        n.target.id
        for n in ast.walk(node)
        if isinstance(n, ast.NamedExpr) and isinstance(n.target, ast.Name)
    }


def _loads(node: ast.AST) -> set[str]:
    """Collect immediately evaluated Name loads (skipping deferred Lambda bodies)."""
    out: set[str] = set()
    stack: list[ast.AST] = [node]
    while stack:
        cur = stack.pop()
        if isinstance(cur, ast.Lambda):
            # Default arg values evaluate immediately; body is deferred until call time.
            stack.extend(cur.args.defaults)
            stack.extend(d for d in cur.args.kw_defaults if d is not None)
            continue
        if isinstance(cur, ast.Name) and isinstance(cur.ctx, ast.Load):
            out.add(cur.id)
        stack.extend(ast.iter_child_nodes(cur))
    return out


def _scan_walrus_order_hazards(tree: ast.AST, *, bound_outer: set[str] | None = None) -> list[tuple[int, str]]:
    """Detect Python evaluation-order hazards involving := (NamedExpr).

    Tracks already-bound names in enclosing functions/modules so intentional
    reassignments of an existing local variable inside a conditional branch
    do not cause false positives, while genuine uninitialized cross-branch or
    right-to-left walrus reads are caught with 100% precision.
    """
    hazards: list[tuple[int, str]] = []

    def _assigned_targets(target: ast.AST) -> set[str]:
        return {
            n.id
            for n in ast.walk(target)
            if isinstance(n, ast.Name) and isinstance(n.ctx, ast.Store)
        }

    def _check_expr(node: ast.AST, bound: set[str]) -> None:
        if isinstance(node, ast.Lambda):
            args = {a.arg for a in (*node.args.posonlyargs, *node.args.args, *node.args.kwonlyargs)}
            if node.args.vararg:
                args.add(node.args.vararg.arg)
            if node.args.kwarg:
                args.add(node.args.kwarg.arg)
            _check_expr(node.body, bound | args)
            return

        if isinstance(node, ast.IfExp):
            t_defs = _walrus_defs(node.test)
            b_defs = _walrus_defs(node.body) - t_defs - bound
            o_defs = _walrus_defs(node.orelse) - t_defs - bound
            t_loads = _loads(node.test)
            b_loads = _loads(node.body)
            o_loads = _loads(node.orelse)
            for name in sorted(b_defs & t_loads):
                hazards.append((node.lineno, f"IfExp test reads body walrus `{name}`"))
            for name in sorted(o_defs & t_loads):
                hazards.append((node.lineno, f"IfExp test reads orelse walrus `{name}`"))
            for name in sorted((b_defs - o_defs) & o_loads):
                hazards.append((node.lineno, f"IfExp orelse reads body-only walrus `{name}`"))
            for name in sorted((o_defs - b_defs) & b_loads):
                hazards.append((node.lineno, f"IfExp body reads orelse-only walrus `{name}`"))
            _check_expr(node.test, bound)
            _check_expr(node.body, bound | t_defs)
            _check_expr(node.orelse, bound | t_defs)
            return

        if isinstance(node, (ast.ListComp, ast.SetComp, ast.GeneratorExp, ast.DictComp)):
            iter0 = node.generators[0].iter
            elt_nodes = [node.key, node.value] if isinstance(node, ast.DictComp) else [node.elt]
            elt_defs = set().union(*(_walrus_defs(e) for e in elt_nodes)) - bound
            iter0_defs = _walrus_defs(iter0)
            bad = (elt_defs - iter0_defs) & _loads(iter0)
            for name in sorted(bad):
                hazards.append((node.lineno, f"Comprehension iter0 reads elt walrus `{name}`"))
            inner_bound = set(bound) | iter0_defs
            for gen in node.generators:
                _check_expr(gen.iter, inner_bound)
                inner_bound |= _assigned_targets(gen.target) | _walrus_defs(gen.iter)
                for cond in gen.ifs:
                    _check_expr(cond, inner_bound)
                    inner_bound |= _walrus_defs(cond)
            for e in elt_nodes:
                _check_expr(e, inner_bound)
            return

        if isinstance(node, (ast.Call, ast.Tuple, ast.List, ast.Set)):
            if isinstance(node, ast.Call):
                parts: list[ast.AST] = [node.func, *node.args, *(kw.value for kw in node.keywords)]
            else:
                parts = list(node.elts)
            seen_defs = set(bound)
            later_defs: list[set[str]] = [_walrus_defs(p) for p in parts]
            for idx, p in enumerate(parts):
                p_loads = _loads(p)
                future_only = set().union(*later_defs[idx + 1 :]) - seen_defs - later_defs[idx]
                for name in sorted(p_loads & future_only):
                    hazards.append((node.lineno, f"Left operand reads right-sibling walrus `{name}`"))
                _check_expr(p, seen_defs)
                seen_defs |= later_defs[idx]
            return

        for child in ast.iter_child_nodes(node):
            _check_expr(child, bound)

    def _walk_stmts(stmts: list[ast.stmt], bound: set[str]) -> None:
        cur = set(bound)
        for stmt in stmts:
            if isinstance(stmt, (ast.FunctionDef, ast.AsyncFunctionDef)):
                cur.add(stmt.name)
                fn_args = {a.arg for a in (*stmt.args.posonlyargs, *stmt.args.args, *stmt.args.kwonlyargs)}
                if stmt.args.vararg:
                    fn_args.add(stmt.args.vararg.arg)
                if stmt.args.kwarg:
                    fn_args.add(stmt.args.kwarg.arg)
                _walk_stmts(stmt.body, cur | fn_args)
            elif isinstance(stmt, ast.ClassDef):
                cur.add(stmt.name)
                _walk_stmts(stmt.body, cur)
            elif isinstance(stmt, ast.Assign):
                _check_expr(stmt.value, cur)
                cur |= _walrus_defs(stmt.value)
                for tgt in stmt.targets:
                    cur |= _assigned_targets(tgt)
            elif isinstance(stmt, ast.AnnAssign):
                if stmt.value is not None:
                    _check_expr(stmt.value, cur)
                    cur |= _walrus_defs(stmt.value)
                cur |= _assigned_targets(stmt.target)
            elif isinstance(stmt, ast.AugAssign):
                _check_expr(stmt.value, cur)
                cur |= _walrus_defs(stmt.value) | _assigned_targets(stmt.target)
            elif isinstance(stmt, ast.Import):
                for alias in stmt.names:
                    cur.add(alias.asname or alias.name.split(".")[0])
            elif isinstance(stmt, ast.ImportFrom):
                for alias in stmt.names:
                    if alias.name != "*":
                        cur.add(alias.asname or alias.name)
            elif isinstance(stmt, ast.If):
                _check_expr(stmt.test, cur)
                cur |= _walrus_defs(stmt.test)
                _walk_stmts(stmt.body, cur)
                _walk_stmts(stmt.orelse, cur)
            elif isinstance(stmt, (ast.For, ast.AsyncFor)):
                _check_expr(stmt.iter, cur)
                cur |= _walrus_defs(stmt.iter) | _assigned_targets(stmt.target)
                _walk_stmts(stmt.body, cur)
                _walk_stmts(stmt.orelse, cur)
            elif isinstance(stmt, ast.While):
                _check_expr(stmt.test, cur)
                cur |= _walrus_defs(stmt.test)
                _walk_stmts(stmt.body, cur)
                _walk_stmts(stmt.orelse, cur)
            elif isinstance(stmt, (ast.With, ast.AsyncWith)):
                for item in stmt.items:
                    _check_expr(item.context_expr, cur)
                    cur |= _walrus_defs(item.context_expr)
                    if item.optional_vars is not None:
                        cur |= _assigned_targets(item.optional_vars)
                _walk_stmts(stmt.body, cur)
            elif isinstance(stmt, ast.Try):
                _walk_stmts(stmt.body, cur)
                for h in stmt.handlers:
                    hb = cur | ({h.name} if h.name else set())
                    _walk_stmts(h.body, hb)
                _walk_stmts(stmt.orelse, cur)
                _walk_stmts(stmt.finalbody, cur)
            else:
                for child in ast.iter_child_nodes(stmt):
                    _check_expr(child, cur)
                cur |= _walrus_defs(stmt)

    if isinstance(tree, ast.Module):
        _walk_stmts(tree.body, set(bound_outer or ()))
    else:
        _check_expr(tree, set(bound_outer or ()))
    return hazards


def test_pf101_ast_walrus_evaluation_order_repo_wide() -> None:
    rng = random.Random(1951601)

    # 1. Adversarial self-test on synthetic randomized snippets (40 trials)
    for i in range(40):
        v = f"v_{rng.randint(10, 999)}"
        c = f"c_{i}"
        # True-positive bugs MUST be caught
        bug_snippets = [
            f"res = ({v} := 1) if {c} else ({v} + 1)",
            f"res = ({v} + 1) if {c} else ({v} := 2)",
            f"res = 1 if {v} else ({v} := 3)",
            f"res = [({v} := x) for x in range({v})]",
            f"res = ({v}, ({v} := 5))",
            f"res = fn({v}, ({v} := 7))",
        ]
        for src in bug_snippets:
            found = _scan_walrus_order_hazards(ast.parse(src))
            assert found, f"missed walrus hazard in: {src}"

        # Valid Python idioms MUST produce 0 false positives
        safe_snippets = [
            f"res = ({v} + 1) if ({v} := get()) is not None else 0",
            f"res = [x + {v} for x in range({v} := 3)]",
            f"res = (({v} := 1), {v} + 2)",
            f"res = fn(({v} := 1), {v} + 2)",
        ]
        for src in safe_snippets:
            found = _scan_walrus_order_hazards(ast.parse(src))
            assert not found, f"false positive {found} in safe snippet: {src}"

    # 2. Scan all production and test Python files in repository
    py_files = sorted(
        p
        for base in (ROOT / "scripts", ROOT / "tools", ROOT / "tests")
        if base.is_dir()
        for p in base.rglob("*.py")
    )
    assert len(py_files) >= 30
    repo_hazards: list[str] = []
    for fp in py_files:
        src = fp.read_text(encoding="utf-8")
        tree = ast.parse(src, filename=str(fp))
        for ln, msg in _scan_walrus_order_hazards(tree):
            repo_hazards.append(f"{fp.relative_to(ROOT)}:{ln}: {msg}")
    assert not repo_hazards, "Walrus evaluation-order hazards found:\n" + "\n".join(repo_hazards)


# ---------------------------------------------------------------------------
# PF-102: track_record subunit invariance + source_health ADR ratio symmetry
# ---------------------------------------------------------------------------

def test_pf102_track_record_subunit_invariance_and_adr_ratio_symmetry(tmp_path: Path) -> None:
    rng = random.Random(1951602)
    db_path = tmp_path / "pit.sqlite"
    conn = gu.connect(db_path)
    try:
        subunits = [("GBX", "GBP", 100.0), ("ZAC", "ZAR", 100.0), ("ILA", "ILS", 100.0)]
        start_d = date(2026, 3, 2)
        end_d = date(2026, 9, 2)

        for trial in range(50):
            sub_ccy, maj_ccy, mult = rng.choice(subunits)
            p0 = rng.uniform(5.0, 200.0)
            p1 = p0 * rng.uniform(0.4, 2.5)
            fx0 = rng.uniform(0.05, 1.5)
            fx1 = fx0 * rng.uniform(0.8, 1.25)

            sym_maj = f"MAJ{trial}.L"
            sym_sub = f"SUB{trial}.L"
            sym_mix = f"MIX{trial}.L"
            sym_bad = f"BAD{trial}.L"

            gu.upsert_prices(conn, [
                {"symbol": sym_maj, "trade_date": start_d.isoformat(), "close": p0, "adj_close": p0, "volume": 1e5, "ccy": maj_ccy},
                {"symbol": sym_maj, "trade_date": end_d.isoformat(), "close": p1, "adj_close": p1, "volume": 1e5, "ccy": maj_ccy},
                {"symbol": sym_sub, "trade_date": start_d.isoformat(), "close": p0 * mult, "adj_close": p0 * mult, "volume": 1e5, "ccy": sub_ccy},
                {"symbol": sym_sub, "trade_date": end_d.isoformat(), "close": p1 * mult, "adj_close": p1 * mult, "volume": 1e5, "ccy": sub_ccy},
                {"symbol": sym_mix, "trade_date": start_d.isoformat(), "close": p0 * mult, "adj_close": p0 * mult, "volume": 1e5, "ccy": sub_ccy},
                {"symbol": sym_mix, "trade_date": end_d.isoformat(), "close": p1, "adj_close": p1, "volume": 1e5, "ccy": maj_ccy},
                {"symbol": sym_bad, "trade_date": start_d.isoformat(), "close": p0, "adj_close": p0, "volume": 1e5, "ccy": "EUR"},
                {"symbol": sym_bad, "trade_date": end_d.isoformat(), "close": p1, "adj_close": p1, "volume": 1e5, "ccy": "USD"},
            ])
            conn.executemany(
                "INSERT OR REPLACE INTO fx_daily (ccy, rate_date, usd_per_unit, source_id) VALUES (?,?,?,?)",
                [
                    (maj_ccy, start_d.isoformat(), fx0, "test"),
                    (maj_ccy, end_d.isoformat(), fx1, "test"),
                    ("EUR", start_d.isoformat(), 1.1, "test"),
                    ("EUR", end_d.isoformat(), 1.1, "test"),
                ],
            )
            conn.commit()

            book = track_record.Book(conn)
            r_maj = track_record.growth(book, sym_maj, start_d, end_d)
            r_sub = track_record.growth(book, sym_sub, start_d, end_d)
            r_mix = track_record.growth(book, sym_mix, start_d, end_d)
            r_bad = track_record.growth(book, sym_bad, start_d, end_d)

            assert r_maj is not None and r_sub is not None and r_mix is not None
            assert math.isclose(r_maj[0], r_sub[0], rel_tol=1e-9, abs_tol=1e-9)
            assert math.isclose(r_maj[1], r_sub[1], rel_tol=1e-9, abs_tol=1e-9)
            assert math.isclose(r_maj[0], r_mix[0], rel_tol=1e-9, abs_tol=1e-9)
            assert math.isclose(r_maj[1], r_mix[1], rel_tol=1e-9, abs_tol=1e-9)
            assert r_bad is None

        # Split rebasing invariance (20 trials)
        for trial in range(20):
            ratio_n = rng.choice([2, 3, 4, 5, 10])
            p0 = rng.uniform(50.0, 500.0)
            true_mult = rng.uniform(0.6, 2.2)
            sym_raw = f"SPLR{trial}"
            sym_adj = f"SPLA{trial}"
            split_day_int = 20260601
            gu.upsert_prices(conn, [
                {"symbol": sym_raw, "trade_date": "2026-03-02", "close": p0, "adj_close": p0, "volume": 1e5, "ccy": "USD"},
                {"symbol": sym_raw, "trade_date": "2026-05-29", "close": p0 * 1.1, "adj_close": p0 * 1.1, "volume": 1e5, "ccy": "USD"},
                {"symbol": sym_raw, "trade_date": "2026-06-01", "close": p0 * 1.1 / ratio_n, "adj_close": p0 * 1.1 / ratio_n, "volume": 1e5, "ccy": "USD"},
                {"symbol": sym_raw, "trade_date": "2026-09-02", "close": p0 * true_mult / ratio_n, "adj_close": p0 * true_mult / ratio_n, "volume": 1e5, "ccy": "USD"},
                {"symbol": sym_adj, "trade_date": "2026-03-02", "close": p0 / ratio_n, "adj_close": p0 / ratio_n, "volume": 1e5, "ccy": "USD"},
                {"symbol": sym_adj, "trade_date": "2026-06-01", "close": p0 * 1.1 / ratio_n, "adj_close": p0 * 1.1 / ratio_n, "volume": 1e5, "ccy": "USD"},
                {"symbol": sym_adj, "trade_date": "2026-09-02", "close": p0 * true_mult / ratio_n, "adj_close": p0 * true_mult / ratio_n, "volume": 1e5, "ccy": "USD"},
            ])
            book = track_record.Book(conn, splits={
                sym_raw: [(split_day_int, ratio_n, 1)],
                sym_adj: [(split_day_int, ratio_n, 1)],
            })
            gr_raw = track_record.growth(book, sym_raw, start_d, end_d, seen=p0, written="2026-03-03")
            gr_adj = track_record.growth(book, sym_adj, start_d, end_d, seen=p0, written="2026-03-03")
            assert gr_raw is not None and gr_adj is not None
            assert math.isclose(gr_raw[0], true_mult - 1.0, rel_tol=1e-9, abs_tol=1e-9)
            assert math.isclose(gr_adj[0], true_mult - 1.0, rel_tol=1e-9, abs_tol=1e-9)
    finally:
        gu.close_safely(conn)

    # source_health.ratios symmetry across 30 trials
    now = datetime(2026, 9, 10, 12, 0, tzinfo=timezone.utc)
    for trial in range(30):
        case_root = tmp_path / f"sh_{trial}"
        (case_root / "data/cache").mkdir(parents=True)
        (case_root / "config").mkdir(parents=True)
        cp.atomic_write_json(case_root / "data/cache/active_pool.json", {"generated_at": cp.utc_iso(now)})
        ratio = rng.choice([1.0, 2.0, 5.0, 10.0])
        lim = rng.uniform(1.2, 1.5)
        cp.atomic_write_json(
            case_root / "config/option-adr-map-v1.json",
            {"listings": {"2330.TW": {"adr": "TSM", "ratio": ratio, "max_premium": lim}}},
        )
        home_twd = rng.uniform(400.0, 1200.0)
        fx_twd = 0.031

        def _run_mult(mult_val: float) -> bool:
            c = gu.connect(case_root / gu.DEFAULT_REL)
            try:
                c.execute("DELETE FROM prices_daily")
                c.execute("DELETE FROM fx_daily")
                c.execute(
                    "INSERT INTO fx_daily (ccy, rate_date, usd_per_unit, source_id) VALUES (?,?,?,?)",
                    ("TWD", "2026-09-09", fx_twd, "test"),
                )
                for d_s in ("2026-09-07", "2026-09-08", "2026-09-09"):
                    adr_px = home_twd * fx_twd * ratio * mult_val
                    gu.upsert_prices(c, [
                        {"symbol": "2330.TW", "trade_date": d_s, "close": home_twd, "adj_close": home_twd, "volume": 1e6, "ccy": "TWD"},
                        {"symbol": "TSM", "trade_date": d_s, "close": adr_px, "adj_close": adr_px, "volume": 1e6, "ccy": "USD"},
                    ])
                c.commit()
            finally:
                gu.close_safely(c)
            try:
                source_health.ratios(case_root, now)
                return True
            except source_health.Problem:
                return False

        # Strictly inside band -> OK
        assert _run_mult(rng.uniform(1.0 / lim + 0.03, lim - 0.03)) is True
        # Symmetric upper and lower violations -> BOTH fail
        k = lim * rng.uniform(1.05, 1.5)
        assert _run_mult(k) is False
        assert _run_mult(1.0 / k) is False


# ---------------------------------------------------------------------------
# PF-103: TW QTD bridge + KY cross-currency guard + 52/53-week normalization
# ---------------------------------------------------------------------------

def test_pf103_tw_qtd_bridge_and_ky_cross_currency_guard() -> None:
    rng = random.Random(1951603)
    cfg = dp.load_config()

    # 1. 52/53-week YoY normalization in bottleneck_top20_v3._wk_yoy (50 trials)
    for _ in range(50):
        cur_days = rng.randint(84, 98)
        ago_days = rng.randint(84, 98)
        daily_rate = rng.uniform(1e6, 5e8)
        end_cur = date(2026, 6, 28)
        start_cur = end_cur - timedelta(days=cur_days - 1)
        end_ago = date(2025, 6, 29)
        start_ago = end_ago - timedelta(days=ago_days - 1)
        cur = {"start": start_cur.isoformat(), "end": end_cur.isoformat(), "val": daily_rate * cur_days}
        ago = {"start": start_ago.isoformat(), "end": end_ago.isoformat(), "val": daily_rate * ago_days}
        yoy = top20._wk_yoy(cur, ago)
        if abs(cur_days - ago_days) >= 5:
            assert math.isclose(yoy, 0.0, abs_tol=1e-9)
        else:
            assert math.isclose(yoy, (cur_days / ago_days) - 1.0, abs_tol=1e-9)

    # 2. KY cross-currency guard: USD statements + TWD tw_row MUST NOT inflate YoY by ~32x
    asof = date(2026, 8, 20)
    q_ends = ["2024-09-30", "2024-12-31", "2025-03-31", "2025-06-30", "2025-09-30", "2025-12-31", "2026-03-31", "2026-06-30"]
    for trial in range(25):
        base_usd = rng.uniform(5e7, 2e8)
        growth = rng.uniform(0.15, 0.45)
        fx_twd = rng.uniform(0.029, 0.033)
        q_revs_usd = [base_usd * (1.0 + growth) ** (i // 4) for i in range(8)]
        series = _mk_pit_series(
            q_ends,
            q_revs_usd,
            ccy="USD",
            extra_q={
                "quarterlyGrossProfit": [v * 0.45 for v in q_revs_usd],
                "quarterlyCostOfRevenue": [v * 0.55 for v in q_revs_usd],
                "quarterlyOperatingIncome": [v * 0.20 for v in q_revs_usd],
                "quarterlyNetIncome": [v * 0.16 for v in q_revs_usd],
                "quarterlyFreeCashFlow": [v * 0.15 for v in q_revs_usd],
                "quarterlyCashAndCashEquivalents": [base_usd * 0.5] * 8,
            },
        )
        # Monthly TWD revenue (~32x larger numerically than USD) with same YoY growth
        m_twd_now = (q_revs_usd[-1] / 3.0) / fx_twd * (1.0 + growth)
        tw_months = {
            f"3661.TW": {
                "months": {
                    "2025-07": {"revenue_twd": m_twd_now / (1.0 + growth), "filed": "2025-08-10"},
                    "2026-07": {"revenue_twd": m_twd_now, "filed": "2026-08-10"},
                }
            }
        }
        inp = _DummyInputs(
            bars_map={"3661.TW": _mk_daily_bars(asof, 120, 2000.0)},
            fx_rates={"USD": 1.0, "TWD": fx_twd},
            cfg=cfg,
            names={"3661.TW": "Alchip-KY"},
            quote_ccy={"3661.TW": "TWD"},
        )
        inp.tw_months = tw_months
        tw_row = {"symbol": "3661.TW", "ym": "2026-07", "yoy": growth * 100.0, "ytd_yoy": growth * 100.0, "ytd_twd": m_twd_now * 7}
        res = gu.evaluate_global_symbol("3661.TW", series, asof, inp, tw_row=tw_row)
        yoy_val = res.get("yoy")
        assert yoy_val is not None and math.isfinite(yoy_val)
        # Must stay close to true growth, NEVER inflated to ~3000% (32x)
        assert abs(yoy_val - growth) < 0.25, f"KY cross-currency inflation detected: got {yoy_val} vs {growth}"

        # Also test _ccy_guard isolates single canonical currency when mixed USD/TWD rows appear
        mixed = copy.deepcopy(series)
        mixed["quarterlyTotalRevenue"].append(
            {"asOfDate": "2026-06-30", "currencyCode": "TWD", "reportedValue": {"raw": q_revs_usd[-1] / fx_twd}}
        )
        guarded, ccy_out, _ = gu._ccy_guard(mixed, asof.isoformat())
        kept_ccys = {r["currencyCode"] for r in guarded.get("quarterlyTotalRevenue", [])}
        assert len(kept_ccys) <= 1 and ccy_out in ("USD", "TWD")


# ---------------------------------------------------------------------------
# PF-104: kv_snapshot atomic expiry precheck + nonsec delta value equality
# ---------------------------------------------------------------------------

def test_pf104_kv_restore_atomic_expiry_and_nonsec_delta_value_eq(tmp_path: Path) -> None:
    rng = random.Random(1951604)

    class _FakeKV:
        def __init__(self) -> None:
            self.store: dict[str, bytes] = {}
            self.puts = 0

        def put(self, key: str, value: bytes, expiration, metadata) -> None:
            self.puts += 1
            self.store[key] = value

        def get(self, key: str) -> bytes | None:
            return self.store.get(key)

    # 1. kv_snapshot.restore strict all-or-nothing pre-check (30 trials)
    now_ts = time.time()
    for trial in range(30):
        src = tmp_path / f"kv_{trial}"
        src.mkdir()
        n_run = rng.randint(2, 8)
        run_id = f"20260901T000000Z-{trial:012x}"
        mode = rng.choice(["run_expired", "ptr_expired", "valid"])
        bad_idx = rng.randrange(n_run)
        entries = []
        for i in range(n_run):
            raw = f"payload-{trial}-{i}-{rng.randint(1, 9999)}".encode()
            fn = f"k{i:03d}.bin"
            (src / fn).write_bytes(raw)
            exp = int(now_ts + rng.randint(-600, 50)) if (mode == "run_expired" and i == bad_idx) else int(now_ts + 86400)
            entries.append({
                "name": f"snapshot:{run_id}:k{i}",
                "file": fn,
                "bytes": len(raw),
                "sha256": hashlib.sha256(raw).hexdigest(),
                "expiration": exp,
                "metadata": None,
            })
        ptr_raw = json.dumps({"run_id": run_id}).encode()
        ptr_fn = f"k{n_run:03d}.bin"
        (src / ptr_fn).write_bytes(ptr_raw)
        ptr_exp = int(now_ts + rng.randint(-600, 50)) if mode == "ptr_expired" else int(now_ts + 86400)
        entries.append({
            "name": kv_snapshot.POINTER,
            "file": ptr_fn,
            "bytes": len(ptr_raw),
            "sha256": hashlib.sha256(ptr_raw).hexdigest(),
            "expiration": ptr_exp,
            "metadata": None,
        })
        (src / "index.json").write_text(
            json.dumps({"schema": kv_snapshot.SCHEMA, "run_id": run_id, "captured_utc": "2026-09-01T00:00:00Z", "keys": entries}),
            encoding="utf-8",
        )
        client = _FakeKV()
        if mode == "run_expired":
            with pytest.raises(kv_snapshot.SnapshotError, match="KV_SNAPSHOT_RUN_KEY_EXPIRED"):
                kv_snapshot.restore(client, src, False)
            assert client.puts == 0
        elif mode == "ptr_expired":
            with pytest.raises(kv_snapshot.SnapshotError, match="KV_SNAPSHOT_POINTER_EXPIRED"):
                kv_snapshot.restore(client, src, False)
            assert client.puts == 0
        else:
            dry_res = kv_snapshot.restore(client, src, True)
            assert dry_res["would_put"] == len(entries) and client.puts == 0
            real_res = kv_snapshot.restore(client, src, False)
            assert real_res["put"] == len(entries) and real_res["readback"] == "BYTE_EQUAL"
            assert client.puts == len(entries)

    # 2. _write_nonsec_store value equality ignores dict key ordering (20 trials)
    now = datetime(2026, 9, 10, 12, 0, tzinfo=timezone.utc)
    ns_root = tmp_path / "ns_root"
    (ns_root / "data/cache/nonsec_fundamentals").mkdir(parents=True)
    base_syms = {
        "2330.TW": {"quarterlyTotalRevenue": [{"asOfDate": "2026-06-30", "currencyCode": "TWD", "reportedValue": {"raw": 100.0}}], "b": 2, "a": 1},
        "6857.T": {"quarterlyTotalRevenue": [{"asOfDate": "2026-06-30", "currencyCode": "JPY", "reportedValue": {"raw": 200.0}}], "z": 9, "y": 8},
        "ASML.AS": {"quarterlyTotalRevenue": [{"asOfDate": "2026-06-30", "currencyCode": "EUR", "reportedValue": {"raw": 300.0}}], "m": 3, "n": 4},
    }
    vc._write_nonsec_store(ns_root, {"symbols": copy.deepcopy(base_syms)}, {}, now=now, max_age_hours=336.0, source_meta={})
    latest_path = vc.cache_path(ns_root, "nonsec_fundamentals")
    shards_dir = latest_path.parent / "shards"
    old_doc = cp.rjson(latest_path)["payload"]
    old_doc["symbols"] = copy.deepcopy(base_syms)

    for _ in range(20):
        reordered = {}
        for sym, body in base_syms.items():
            ks = list(body.keys())
            rng.shuffle(ks)
            reordered[sym] = {k: copy.deepcopy(body[k]) for k in ks}
        vc._write_nonsec_store(ns_root, {"symbols": reordered}, old_doc, now=now, max_age_hours=336.0, source_meta={})
        new_payload = cp.rjson(latest_path)["payload"]
        assert not new_payload.get("delta"), f"spurious delta on key-reordered identical dicts: {new_payload.get('delta')}"
        assert not (shards_dir / "~delta.json").exists()

    # Now mutate exactly 1 symbol and verify ~delta.json contains ONLY that symbol
    mutated = copy.deepcopy(base_syms)
    mutated["2330.TW"]["a"] = 999
    vc._write_nonsec_store(ns_root, {"symbols": mutated}, old_doc, now=now, max_age_hours=336.0, source_meta={})
    new_payload = cp.rjson(latest_path)["payload"]
    assert new_payload.get("delta") == ["2330.TW"]
    delta_doc = cp.rjson(shards_dir / "~delta.json")
    assert list(delta_doc["symbols"].keys()) == ["2330.TW"]


# ---------------------------------------------------------------------------
# PF-105: RCQ P12 dilution ratio, L2 consensus gate, loss-making cap & bridge
# ---------------------------------------------------------------------------

def test_pf105_rcq_p12_engine_dilution_consensus_loss_cap_and_bridge() -> None:
    rng = random.Random(1951605)
    as_of = date(2026, 8, 15)

    # 1. _v dilution ratio bounds (60 trials)
    for _ in range(60):
        basic = rng.uniform(1e6, 1e9)
        ratio = rng.uniform(0.2, 1.5)
        diluted = basic / ratio
        _, _, sr = rcq._v({"shares": {"basic_now": basic, "diluted_latest": diluted}})
        if 0.5 < ratio <= 1.0:
            assert math.isclose(sr, ratio, rel_tol=1e-9)
        else:
            assert sr == 1.0
    for bad in ({}, {"shares": None}, {"shares": {"basic_now": -5, "diluted_latest": 10}}, {"shares": {"basic_now": float("nan"), "diluted_latest": 10}}):
        assert rcq._v(bad)[2] == 1.0

    # 2. _l2 consensus gate (40 trials)
    base = [100.0, 110.0, 120.0, 130.0]
    anchor = date(2026, 6, 30)
    for _ in range(40):
        analysts = rng.randint(1, 12)
        age_days = rng.randint(-1, 5)
        q0_rev = rng.uniform(10.0, 500.0)
        ccy = rng.choice(["USD", "EUR"])
        cap_dt = datetime.combine(as_of - timedelta(days=age_days), datetime.min.time(), tzinfo=timezone.utc)
        entry = {
            "symbol": "TEST",
            "captured_at": cp.utc_iso(cap_dt),
            "currency": ccy,
            "scope": "CONSOLIDATED",
            "quarters": [{"period": "0q", "end": "2026-09-30", "revenue": q0_rev, "analysts": analysts}],
            "years": [],
        }
        res = rcq._l2({"consensus": entry}, base, anchor, "USD", as_of)
        mean_q = sum(base) / 4.0
        expected_ok = (
            analysts >= rcq.MIN_ANALYSTS
            and 0 <= age_days <= 2
            and ccy == "USD"
            and rcq.SANITY[0] <= q0_rev / mean_q <= rcq.SANITY[1]
        )
        if expected_ok:
            assert isinstance(res, dict) and len(res["f"]) == 4 and all(v > 0 and math.isfinite(v) for v in res["f"])
        else:
            assert isinstance(res, str)

    # 3. price_estimate loss-making P/S multiple cap + ps_relative annual+interim bridge (30 trials)
    for _ in range(30):
        # 80 weekly closes rising toward current price so historical P/S rel > 1.0 when current px is low vs past
        start_w = date(2024, 12, 1)
        closes_w = []
        # Make historical closes higher than current close so historical P/S relative > 1.3
        for w in range(80):
            d = start_w + timedelta(days=7 * w)
            px = 200.0 if w < 70 else 100.0
            closes_w.append([d.isoformat(), px])
        # Use annual + 1 interim quarter to also exercise ps_relative annual bridge!
        ann_v = rng.uniform(400.0, 800.0)
        inp_base = {
            "symbol": "LOSSX",
            "price": {"price": 100.0, "ccy": "USD", "closes": closes_w, "fx": {"USD": 1.0}},
            "all_quarters": [{"end": "2026-03-31", "revenue": ann_v * 0.27}],
            "ann_series": [["2024-12-31", ann_v * 0.85], ["2025-12-31", ann_v]],
            "shares": {"basic_now": 100.0, "diluted_latest": 100.0},
        }
        rel = rcq.ps_relative(inp_base, ann_v)
        assert rel is not None and len(rel) >= rcq.PS_MIN_SAMPLES
        assert all(math.isfinite(x) and x > 0 for x in rel)

        rev = {"_base": [ann_v / 4] * 4, "_f": [ann_v * 0.30] * 4, "band": {"pct": 10.0}}
        est_prof = rcq.price_estimate({**inp_base, "loss_making": False}, rev, {"v": "QUOTED"})
        est_loss = rcq.price_estimate({**inp_base, "loss_making": True}, rev, {"v": "QUOTED"})
        assert est_prof is not None and est_loss is not None
        assert est_loss[1] <= est_prof[1] + 1e-9


# ---------------------------------------------------------------------------
# PF-106: Serenity macro overlay totality + U7 smooth capex damping + gap check
# ---------------------------------------------------------------------------

def test_pf106_serenity_macro_overlay_and_u7_capex_overheat_totality() -> None:
    rng = random.Random(1951606)
    cfg = ir.load_config()
    fml = cfg["strength_formula"]
    pen_max = float(fml.get("supply_capex_overheat_penalty", 8.0))
    ind = {"id": "semiconductors", "tickers": ["NVDA", "AVGO"], "global_peers": ["ASML.AS", "2330.TW"], "tw_tickers": ["2330"]}

    # 1. Smooth U7 capex overheat damping (no 8-point cliff!)
    def _u7_delta(gb: float | None) -> float:
        delta, _ = ir._serenity_overlay(
            ind, {}, [], fml, gm_med=0.0, om_med=0.0, dil_med=None,
            supply_capex={"count": 4, "yoy_pct": 65.0}, rev_yoy=10.0, gm_breadth=gb,
        )
        return float(delta)

    assert _u7_delta(None) == 0.0
    assert _u7_delta(0.50) == 0.0
    assert _u7_delta(0.75) == 0.0
    assert math.isclose(_u7_delta(0.35), -pen_max, abs_tol=1e-6)
    assert math.isclose(_u7_delta(0.10), -pen_max, abs_tol=1e-6)
    assert math.isclose(_u7_delta(0.425), -pen_max / 2.0, abs_tol=1e-6)

    # Monotonicity + Lipschitz continuity across 80 random pairs in [0.35, 0.50]
    for _ in range(80):
        g1 = rng.uniform(0.35, 0.50)
        g2 = rng.uniform(0.35, 0.50)
        if g1 > g2:
            g1, g2 = g2, g1
        d1, d2 = _u7_delta(g1), _u7_delta(g2)
        assert d1 <= d2 + 1e-9
        assert abs(d2 - d1) <= (pen_max / 0.15) * (g2 - g1) + 0.02

    # 2. Adversarial totality across 80 random inputs
    for _ in range(80):
        gb = rng.choice([None, float("nan"), float("inf"), -0.5, 0.0, 0.35, 0.42, 0.5, 1.0])
        sc = rng.choice([None, {}, {"count": 2, "yoy_pct": 90.0}, {"count": 5, "yoy_pct": rng.uniform(-50, 200)}])
        d_val, reasons = ir._serenity_overlay(
            ind, {}, [], fml,
            gm_med=rng.choice([None, float("nan"), rng.uniform(-20, 20)]),
            om_med=rng.choice([None, float("nan"), rng.uniform(-20, 20)]),
            dil_med=rng.choice([None, rng.uniform(-5, 30)]),
            peer_yoy={"ASML.AS": rng.uniform(-30, 80), "2330.TW": rng.uniform(-30, 80)},
            top20_set={"NVDA"} if rng.random() < 0.5 else set(),
            supply_capex=sc,
            rev_yoy=rng.choice([None, float("nan"), rng.uniform(-30, 80)]),
            gm_breadth=gb,
        )
        assert math.isfinite(d_val) and isinstance(reasons, dict)

    # 3. global_universe._quarter_gap_ok randomized date sequences
    base_d = date(2025, 3, 31)
    for _ in range(50):
        gaps = [rng.randint(40, 140) for _ in range(3)]
        ds = [base_d]
        for g in gaps:
            ds.append(ds[-1] + timedelta(days=g))
        iso_ds = [d.isoformat() for d in ds]
        ok = gu._quarter_gap_ok(iso_ds)
        assert ok is all(75 <= g <= 115 for g in gaps)


# ---------------------------------------------------------------------------
# PF-107: DART kr_text + merge idempotence + dividend yield 0.0 vs None
# ---------------------------------------------------------------------------

def test_pf107_dart_translation_merge_idempotence_and_yield_zero_distinction() -> None:
    rng = random.Random(1951607)
    now = datetime(2026, 9, 10, 12, 0, tzinfo=timezone.utc)

    # 1. kr_text boundedness & totality (40 trials)
    samples = [
        "단일판매ㆍ공급계약체결",
        "유상증자결정",
        "전환사채권발행결정",
        "자기주식취득결정",
        "매출액또는손익구조30%(대규모법인은15%)이상변경",
        "임의의공시제목테스트" * 10,
        "",
    ]
    for _ in range(40):
        title = rng.choice(samples) + (f" ({rng.randint(1, 999)})" if rng.random() < 0.5 else "")
        tone, text = nonus_events.kr_text(title)
        assert tone in ("+", "-", "0")
        assert isinstance(text, str) and len(text) <= 60

    # 2. nonus_events.merge idempotence & stale pruning (30 trials)
    today = now.date()
    for _ in range(30):
        old_rows = [
            [(today - timedelta(days=rng.randint(0, 60))).isoformat(), rng.choice(["+", "-", "0"]), f"Event {i}", "DART", f"https://dart.fss.or.kr/{i}"]
            for i in range(rng.randint(0, 6))
        ]
        fresh_rows = [
            [(today - timedelta(days=rng.randint(0, 20))).isoformat(), rng.choice(["+", "-", "0"]), f"Fresh {i}", "DART", f"https://dart.fss.or.kr/f{i}"]
            for i in range(rng.randint(0, 4))
        ]
        m1 = nonus_events.merge(old_rows, fresh_rows, today)
        m2 = nonus_events.merge(m1, fresh_rows, today)
        assert m1 == m2, "nonus_events.merge must be idempotent"
        for row in m1:
            assert -1 <= (today - date.fromisoformat(row[0])).days <= nonus_events.KEEP_DAYS

    # 3. earnings_dates.update_yields + card_extras.market_yield 0.0 vs None (50 trials)
    for trial in range(50):
        sym = rng.choice([f"S{trial}", f"U{trial}.L", f"T{trial}.TW"])
        ccy = rng.choice(["USD", "TWD", "GBP"])
        fin_ccy = ccy if rng.random() < 0.7 else "EUR"
        trail = rng.choice([None, 0.0, rng.uniform(0.005, 0.12), 0.50])
        fwd = rng.choice([None, 0.0, rng.uniform(0.5, 12.0), 40.0])
        out = earnings_dates.update_yields({}, [{
            "symbol": sym,
            "currency": ccy,
            "financialCurrency": fin_ccy,
            "trailingAnnualDividendYield": trail,
            "dividendYield": fwd,
        }], now)
        if sym.endswith(".L") or ccy != fin_ccy:
            assert sym not in out
        elif trail is not None:
            if 0 < trail <= 0.25:
                assert out[sym][0] == round(100 * trail, 2)
            elif trail == 0.0 and fwd is not None and 0 < fwd <= 25:
                assert out[sym][0] == round(fwd, 2)
            else:
                assert sym not in out
        elif fwd is not None and 0 <= fwd <= 25:
            assert out[sym][0] == round(fwd, 2)
        else:
            assert sym not in out

    # Explicit 0.0 vs None distinction in card_extras.market_yield
    assert card_extras.market_yield(None, 0.0) == 0.0
    assert card_extras.market_yield(None, None) is None
    assert card_extras.market_yield(2.0, 0.0) is None
    for _ in range(30):
        paid = rng.uniform(0.5, 10.0)
        ok_q = paid * rng.uniform(0.3, 3.5)
        bad_hi = paid * rng.uniform(4.2, 10.0)
        bad_lo = paid * rng.uniform(0.01, 0.2)
        assert card_extras.market_yield(paid, ok_q) == ok_q
        assert card_extras.market_yield(paid, bad_hi) is None
        assert card_extras.market_yield(paid, bad_lo) is None


# ---------------------------------------------------------------------------
# PF-108: company_profile bounds, capex recency, customer tiers & _pit_merge
# ---------------------------------------------------------------------------

def test_pf108_company_profile_bounds_capex_recency_and_pit_merge() -> None:
    rng = random.Random(1951608)
    today = date(2026, 9, 10)

    # 1. nonus_profile_fields length <= 60 & customer tier precedence (50 trials)
    for i in range(50):
        long_biz = ("先進半導體晶圓代工與封裝測試設備製造" * rng.randint(1, 5), "證交所資料") if rng.random() < 0.5 else None
        role_zh = ("高頻寬記憶體封測關鍵瓶頸供應商" * rng.randint(1, 3)) if rng.random() < 0.5 else None
        g_row = {"ind": "Semiconductors", "sum": "Designs hyperscale data center AI networking switches for cloud providers."} if rng.random() < 0.6 else None
        v_cust = [f"輝達(NVDA)", f"台積電(2330.TW)", f"超微(AMD)"] if rng.random() < 0.4 else None
        p_cust = [f"微軟(MSFT)", f"亞馬遜(AMZN)"] if rng.random() < 0.5 else None
        res = company_profile.nonus_profile_fields(f"23{i:02d}.TW", g_row, long_biz, role_zh, v_cust, p_cust, "AI 伺服器")
        if res is not None:
            if res["pr"] is not None:
                assert len(res["pr"]) <= company_profile.MAX_TEXT
            if res["cu"] is not None:
                assert len(res["cu"]) <= company_profile.MAX_TEXT
            if v_cust:
                assert "供應鏈文件佐證客戶" in (res["cu"] or "")
            elif p_cust:
                assert "技術合作／生態系夥伴" in (res["cu"] or "")

    # 2. statement_capex recency & small-capex threshold (30 trials)
    q8 = ["2024-09-30", "2024-12-31", "2025-03-31", "2025-06-30", "2025-09-30", "2025-12-31", "2026-03-31", "2026-06-30"]
    for _ in range(30):
        rev = rng.uniform(1e9, 1e10)
        prev_cx = rev * rng.uniform(0.02, 0.10)
        now_cx = prev_cx * rng.uniform(0.5, 2.5)
        ser_ok = _mk_pit_series(
            q8, [rev / 4] * 8, "USD",
            extra_q={"quarterlyCapitalExpenditure": [prev_cx / 4] * 4 + [now_cx / 4] * 4},
        )
        cx_ok = company_profile.statement_capex(ser_ok, today)
        assert cx_ok["cx"] is not None and cx_ok["cxP"].startswith("近四季至 ")
        assert math.isclose(cx_ok["cx"], round((now_cx / prev_cx - 1) * 100, 1), abs_tol=0.2)

        # Stale series (> 200d ago) MUST return None
        ser_stale = _mk_pit_series(
            ["2023-03-31", "2023-06-30", "2023-09-30", "2023-12-31", "2024-03-31", "2024-06-30", "2024-09-30", "2024-12-31"],
            [rev / 4] * 8, "USD",
            extra_q={"quarterlyCapitalExpenditure": [prev_cx / 4] * 4 + [now_cx / 4] * 4},
        )
        assert company_profile.statement_capex(ser_stale, today)["cx"] is None

        # Tiny capex (< 0.5% of revenue) -> R_SMALL_CAPEX
        tiny = rev * 0.001
        ser_tiny = _mk_pit_series(
            q8, [rev / 4] * 8, "USD",
            extra_q={"quarterlyCapitalExpenditure": [tiny / 4] * 8},
        )
        cx_tiny = company_profile.statement_capex(ser_tiny, today)
        assert cx_tiny["cx"] is None and cx_tiny["cxR"] == company_profile.R_SMALL_CAPEX

    # 3. _pit_merge lookahead prevention across 40 random asof/fday combos
    asof_s = "2026-08-01"
    lag_q = (date.fromisoformat(asof_s) - timedelta(days=gu.NONSEC_LAG_DAYS["quarterly"])).isoformat()
    for _ in range(40):
        future_d = (date.fromisoformat(asof_s) + timedelta(days=rng.randint(1, 90))).isoformat()
        unlagged_d = (date.fromisoformat(asof_s) - timedelta(days=rng.randint(1, gu.NONSEC_LAG_DAYS["quarterly"] - 1))).isoformat()
        safe_d = (date.fromisoformat(lag_q) - timedelta(days=rng.randint(1, 60))).isoformat()
        pit = _mk_pit_series(["2025-12-31"], [100.0], "TWD")
        ns = _mk_pit_series([safe_d, unlagged_d, future_d], [110.0, 120.0, 130.0], "TWD")
        merged = gu._pit_merge(pit, ns, asof_s, fday=None)
        dates_out = [r["asOfDate"] for r in merged["quarterlyTotalRevenue"]]
        assert future_d not in dates_out
        assert unlagged_d not in dates_out
        assert safe_d in dates_out
        assert dates_out == sorted(dates_out)


# ---------------------------------------------------------------------------
# PF-109: nonus_events arbitrary JSON, domain pinning, Nordic dual-class & batch_feed
# ---------------------------------------------------------------------------

def test_pf109_nonus_events_arbitrary_json_domain_pinning_and_nordic_dual_class(tmp_path: Path) -> None:
    rng = random.Random(1951609)
    now = datetime(2026, 9, 10, 12, 0, tzinfo=timezone.utc)

    # 1. Arbitrary JSON payloads NEVER throw TypeError/AttributeError (60 trials)
    weird_values = [None, True, False, 0, 123, -4.5, "hello", [], {}, {"items": 123}, {"items": True}, {"data": "bad"}, {"result": 99}, {"list": None}, {"items": [None, 42, "x", {"title": 99}]}]
    for _ in range(60):
        payload = rng.choice(weird_values)
        raw = json.dumps(payload).encode("utf-8")
        for fn, args in (
            (nonus_events.tdnet_rows, (raw,)),
            (nonus_events.asx_rows, (raw,)),
            (nonus_events.hkex_rows, (raw,)),
            (nonus_events.nasdaq_eu_rows, (raw, {"VOLV-B.ST": "Volvo AB"})),
        ):
            try:
                res = fn(*args)
                assert isinstance(res, (list, dict))
            except ValueError:
                pass
            except (TypeError, AttributeError) as exc:
                pytest.fail(f"{fn.__name__} raised {type(exc).__name__} on {payload!r}: {exc}")

    # 2. nasdaq_eu_rows strict domain pinning to NASDAQ_EU_LINK (40 trials)
    evil_urls = [
        "https://evil.example.com/view?id=1",
        "http://view.news.eu.nasdaq.com/view?id=1",
        "https://view.news.eu.nasdaq.com.evil.com/view?id=1",
        "javascript:alert(1)",
        "//view.news.eu.nasdaq.com/view?id=1",
        "https://view.news.eu.nasdaq.com/view?id=99999",
    ]
    for trial in range(40):
        u = rng.choice(evil_urls)
        doc = {
            "results": {
                "item": [{
                    "company": "Volvo AB",
                    "headline": f"Major customer contract order signed {trial}",
                    "releaseTime": "2026-09-08 08:00:00",
                    "messageUrl": u,
                    "cnsCategory": "Company Announcement",
                }]
            }
        }
        rows_map = nonus_events.nasdaq_eu_rows(json.dumps(doc).encode("utf-8"), {"VOLV-B.ST": "Volvo AB"})
        rows = rows_map.get("VOLV-B.ST") or []
        assert len(rows) == 1
        url_out = rows[0][4]
        assert url_out.startswith(nonus_events.NASDAQ_EU_LINK), f"domain pin broken: {url_out}"
        if u.startswith(nonus_events.NASDAQ_EU_LINK):
            assert url_out == u
        else:
            assert url_out == nonus_events.NASDAQ_EU_LINK

    # 3. Nordic dual-class & venue normalization in listed_names
    ev_root = tmp_path / "ne_root"
    (ev_root / "data/cache").mkdir(parents=True)
    cp.atomic_write_json(
        ev_root / "data/cache/identity_shards_latest.json",
        {
            "symbol_shards": {
                "EUROPE": {
                    "rows": [
                        ["VOLV B", "NASDAQ STOCKHOLM", "SE", "SEK", "Volvo AB"],
                        ["NOVO B", "NASDAQ COPENHAGEN", "DK", "DKK", "Novo Nordisk A/S"],
                        ["KNEBV", "NASDAQ HELSINKI", "FI", "EUR", "KONE Oyj"],
                        ["ASML", "EURONEXT AMSTERDAM", "NL", "EUR", "ASML Holding NV"],
                    ]
                }
            }
        },
    )
    nordic_venues = ("NASDAQ STOCKHOLM", "NASDAQ COPENHAGEN", "NASDAQ HELSINKI", "EURONEXT AMSTERDAM")
    norm = nonus_events.listed_names(ev_root, ["VOLV-B.ST", "NOVO-B.CO", "KNEBV.HE", "ASML.AS"], venues=nordic_venues)
    assert norm.get("VOLV-B.ST") == "Volvo AB"
    assert norm.get("NOVO-B.CO") == "Novo Nordisk A/S"
    assert norm.get("KNEBV.HE") == "KONE Oyj"
    assert norm.get("ASML.AS") == "ASML Holding NV"

    # 4. collect() records companies[s]["at"] even when Nasdaq EU returns empty items []
    cp.atomic_write_json(
        ev_root / "data/cache/active_pool.json",
        {"global_top20": [{"symbol": "VOLV-B.ST"}, {"symbol": "NOVO-B.CO"}]},
    )
    empty_neu = json.dumps({"results": {"item": []}}).encode("utf-8")
    doc_out = nonus_events.collect(
        ev_root,
        now,
        lambda _url: empty_neu,
        allowed={"NASDAQ_EU"},
        sleep=lambda _s: None,
    )[0]
    for s in ("VOLV-B.ST", "NOVO-B.CO"):
        assert s in doc_out["companies"] and doc_out["companies"][s].get("at")


# ---------------------------------------------------------------------------
# PF-110: Eurostat multidim fail-closed & PCH_ + FRED RRP==0 + EFTS + RO config
# ---------------------------------------------------------------------------

def test_pf110_eurostat_multidim_pch_fred_zero_rrp_efts_and_ro_config() -> None:
    rng = random.Random(1951610)
    as_of = date(2026, 9, 10)

    # 1. parse_eurostat_json multidim fail-closed & PCH_ no double-YoY (40 trials)
    months = [f"{y}-{m:02d}" for y in (2025, 2026) for m in range(1, 13)][:18]
    for trial in range(40):
        use_dict = rng.random() < 0.5
        is_pch = rng.random() < 0.5
        vals = [round(rng.uniform(90.0, 120.0), 2) if not is_pch else round(rng.uniform(-8.0, 12.0), 2) for _ in months]
        val_field = {str(i): v for i, v in enumerate(vals)} if use_dict else list(vals)
        unit_code = rng.choice(["PCH_SM", "PCH_PRE"]) if is_pch else "I21"

        # Multi-element non-time dimension MUST fail-closed (return None)
        bad_multi = {
            "id": ["geo", "unit", "time"],
            "size": [2, 1, len(months)],
            "dimension": {
                "unit": {"category": {"index": {unit_code: 0}}},
                "time": {"category": {"index": {m: i for i, m in enumerate(months)}}},
            },
            "value": val_field,
        }
        assert ir.parse_eurostat_json(json.dumps(bad_multi), as_of) is None

        # Valid 1-size non-time dimensions
        good = {
            "id": ["geo", "unit", "time"],
            "size": [1, 1, len(months)],
            "dimension": {
                "unit": {"category": {"index": {unit_code: 0}}},
                "time": {"category": {"index": {m: i for i, m in enumerate(months)}}},
            },
            "value": val_field,
        }
        parsed = ir.parse_eurostat_json(json.dumps(good), as_of)
        assert parsed is not None
        if is_pch:
            # MUST NOT double-YoY! Direct latest percentage value preserved, no yoy_pct added
            assert math.isclose(parsed["value"], vals[-1], abs_tol=1e-2)
            assert "yoy_pct" not in parsed
        else:
            expected_yoy = (vals[-1] / vals[-13] - 1.0) * 100.0
            assert math.isclose(parsed["yoy_pct"], expected_yoy, abs_tol=0.1)

    # 2. fetch_fred_macro RRPONTSYD == 0.0 closed lower bound + VIX date skew guard (25 trials)
    dates_20w = [(as_of - timedelta(days=7 * (19 - i))).isoformat() for i in range(20)]
    for _ in range(25):
        walcl = rng.uniform(6_500_000.0, 7_500_000.0)  # millions -> ~7000B
        wtregen = rng.uniform(400_000.0, 900_000.0)    # millions -> ~600B
        skew_days = rng.choice([0, 2, 5, 6, 12])
        d_vix = as_of.isoformat()
        d_vix3m = (as_of - timedelta(days=skew_days)).isoformat()
        vix_val = rng.uniform(12.0, 35.0)
        vix3m_val = rng.uniform(14.0, 35.0)

        def _mk_csv(rows: list[tuple[str, float]]) -> bytes:
            return ("observation_date,VALUE\n" + "\n".join(f"{d},{v}" for d, v in rows) + "\n").encode()

        series_map = {
            "WALCL": _mk_csv([(d, walcl * (0.98 + 0.001 * i)) for i, d in enumerate(dates_20w)]),
            "WTREGEN": _mk_csv([(d, wtregen) for d in dates_20w]),
            "RRPONTSYD": _mk_csv([(d, 0.0) for d in dates_20w]),  # Exact zero!
            "VIXCLS": _mk_csv([(d_vix, vix_val)]),
            "VXVCLS": _mk_csv([(d_vix3m, vix3m_val)]),
        }

        def _fetch(url: str) -> bytes:
            sid = url.split("id=")[-1].split("&")[0]
            if sid in series_map:
                return series_map[sid]
            raise OSError("skip")

        res = ir.fetch_fred_macro(as_of, fetch_fn=_fetch)
        assert res is not None and "net_liquidity_b" in res
        latest_walcl = walcl * (0.98 + 0.001 * 19)
        expected_nl = round((latest_walcl - wtregen) / 1000.0, 2)
        assert math.isclose(res["net_liquidity_b"], expected_nl, abs_tol=0.1)
        assert "net_liq_4w_pct" in res and "net_liq_13w_pct" in res
        if skew_days <= 5:
            assert "vix_ratio" in res and math.isclose(res["vix_ratio"], vix_val / vix3m_val, abs_tol=1e-3)
        else:
            assert "vix_ratio" not in res

    # Negative RRPONTSYD must be rejected
    neg_csv = ("observation_date,VALUE\n" + "\n".join(f"{d},-5.0" for d in dates_20w) + "\n").encode()
    res_neg = ir.fetch_fred_macro(
        as_of,
        fetch_fn=lambda u: neg_csv if "RRPONTSYD" in u else series_map.get(u.split("id=")[-1].split("&")[0], b"observation_date,VALUE\n"),
    )
    assert res_neg is None or "net_liquidity_b" not in res_neg

    # 3. efts_order_events adversarial JSON & ASCII-only CIKs
    for bad in (None, [], "str", {"hits": 123}, {"hits": {"hits": "notlist"}}, {"hits": {"hits": [{"_source": {"ciks": "notlist"}}]}}):
        assert ir.efts_order_events(json.dumps(bad).encode("utf-8"), cik_map={"NVDA": 1045810}, cutoff=as_of) == []
    fullwidth_raw = json.dumps({
        "hits": {"hits": [
            {"_source": {"adsh": "0001045810-26-000001", "ciks": ["０００１０４５８１０"], "form": "8-K", "file_date": "2026-08-10"}},
            {"_source": {"adsh": "0001045810-26-000002", "ciks": ["0001045810"], "form": "8-K", "file_date": "2026-08-10"}},
            {"_source": {"adsh": "0001045810-26-000002", "ciks": ["0001045810"], "form": "8-K", "file_date": "2026-08-10"}},
        ]}
    }).encode("utf-8")
    evs = ir.efts_order_events(fullwidth_raw, cik_map={"NVDA": 1045810}, cutoff=as_of)
    assert len(evs) == 1 and evs[0]["symbol"] == "NVDA"

    # 4. industry_rotation.load_config() deep _FrozenDict/_FrozenList immutability + deepcopy mutability
    cfg = ir.load_config()
    assert isinstance(cfg, dict) and isinstance(cfg, ir._FrozenDict)
    assert isinstance(json.dumps(cfg), str)
    cfg_mut = copy.deepcopy(cfg)
    assert type(cfg_mut) is dict and type(cfg_mut["industries"]) is list
    cfg_mut["__scratch__"] = 1
    assert "__scratch__" not in cfg
    with pytest.raises(TypeError):
        cfg["__poison__"] = 1
    with pytest.raises(TypeError):
        del cfg["industries"]
    with pytest.raises(TypeError):
        cfg.pop("industries")
    with pytest.raises(TypeError):
        cfg.popitem()
    with pytest.raises(TypeError):
        cfg.clear()
    with pytest.raises(TypeError):
        cfg.update({"__poison__": 1})
    with pytest.raises(TypeError):
        cfg.setdefault("__poison__", 1)
    with pytest.raises(TypeError):
        cfg |= {"__poison__": 1}

    inds = cfg["industries"]
    assert isinstance(inds, list) and isinstance(inds, ir._FrozenList)
    for op in (
        lambda: inds.__setitem__(0, {}),
        lambda: inds.__delitem__(0),
        lambda: inds.append({}),
        lambda: inds.extend([{}]),
        lambda: inds.insert(0, {}),
        lambda: inds.pop(),
        lambda: inds.remove(inds[0]),
        lambda: inds.clear(),
        lambda: inds.sort(),
        lambda: inds.reverse(),
        lambda: inds.__iadd__([{}]),
        lambda: inds.__imul__(2),
    ):
        with pytest.raises(TypeError):
            op()


# ---------------------------------------------------------------------------
# PF-111: TAIFEX flow fail-closed, .agg.json sidecar invalidation & _rjc frozen
# ---------------------------------------------------------------------------

def test_pf111_taifex_flow_fail_closed_sidecar_invalidation_and_rjc_frozen(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    rng = random.Random(1951611)

    # 1. _rjc returns deeply frozen _FrozenDict/_FrozenList for >= 64KB files aged > 2s
    big_path = tmp_path / "big_cached.json"
    big_doc = {
        "meta": {"version": 1, "tags": ["a", "b", "c"]},
        "pad": ["x" * 120 for _ in range(700)],
    }
    big_path.write_text(json.dumps(big_doc), encoding="utf-8")
    assert big_path.stat().st_size >= 65536
    old_t = time.time() - 30.0
    os.utime(big_path, (old_t, old_t))

    c1 = seal._rjc(big_path)
    c2 = seal._rjc(big_path)
    assert c1 is c2
    assert isinstance(c1, dict) and isinstance(c1, seal._FrozenDict)
    assert isinstance(c1["meta"]["tags"], list) and isinstance(c1["meta"]["tags"], seal._FrozenList)
    assert isinstance(json.dumps(c1), str)
    c_mut = copy.deepcopy(c1)
    assert type(c_mut) is dict and type(c_mut["meta"]["tags"]) is list
    c_mut["meta"]["tags"].append("mutable_ok")
    assert "mutable_ok" not in c1["meta"]["tags"]

    for op in (
        lambda: c1.__setitem__("k", 1),
        lambda: c1.__delitem__("meta"),
        lambda: c1.pop("meta"),
        lambda: c1.popitem(),
        lambda: c1.clear(),
        lambda: c1.update({"k": 1}),
        lambda: c1.setdefault("k", 1),
        lambda: c1.__ior__({"k": 1}),
        lambda: c1["meta"]["tags"].__setitem__(0, "z"),
        lambda: c1["meta"]["tags"].__delitem__(0),
        lambda: c1["meta"]["tags"].append("z"),
        lambda: c1["meta"]["tags"].extend(["z"]),
        lambda: c1["meta"]["tags"].insert(0, "z"),
        lambda: c1["meta"]["tags"].pop(),
        lambda: c1["meta"]["tags"].remove("a"),
        lambda: c1["meta"]["tags"].clear(),
        lambda: c1["meta"]["tags"].sort(),
        lambda: c1["meta"]["tags"].reverse(),
        lambda: c1["meta"]["tags"].__iadd__(["z"]),
        lambda: c1["meta"]["tags"].__imul__(2),
    ):
        with pytest.raises(TypeError):
            op()

    # 2. _tx_flow fail-closed on missing/invalid/future/stale dates (40 trials)
    today = date(2026, 9, 10)
    empty_root = tmp_path / "empty_tx"
    empty_root.mkdir()
    for _ in range(40):
        mode = rng.choice(["missing", "malformed", "future", "stale", "bad_pcr", "valid"])
        if mode == "missing":
            doc = {"pcr": 1.15, "inst": {"f_net": 100, "f_call": 500, "f_put": 400}}
        elif mode == "malformed":
            doc = {"trade_date": "2026-99-45", "pcr": 1.15, "inst": {"d": "not-a-date", "f_net": 100, "f_call": 500, "f_put": 400}}
        elif mode == "future":
            fd = (today + timedelta(days=rng.randint(1, 30))).isoformat()
            doc = {"trade_date": fd, "pcr": 1.15, "inst": {"d": fd, "f_net": 100, "f_call": 500, "f_put": 400}}
        elif mode == "stale":
            sd = (today - timedelta(days=seal.TAIFEX_MAX_AGE_DAYS + rng.randint(1, 30))).isoformat()
            doc = {"trade_date": sd, "pcr": 1.15, "inst": {"d": sd, "f_net": 100, "f_call": 500, "f_put": 400}}
        elif mode == "bad_pcr":
            vd = (today - timedelta(days=1)).isoformat()
            doc = {"trade_date": vd, "pcr": rng.choice([0.0, -1.2, 100.0, float("nan")]), "inst": {"d": vd, "f_net": None, "f_call": 1, "f_put": 2}}
        else:
            vd = (today - timedelta(days=rng.randint(0, seal.TAIFEX_MAX_AGE_DAYS))).isoformat()
            doc = {"trade_date": vd, "pcr": round(rng.uniform(0.5, 2.5), 3), "inst": {"d": vd, "f_net": 120, "f_call": 520, "f_put": 400}}
        out = seal._tx_flow(empty_root, doc, today)
        if mode == "valid":
            assert "pcr" in out and "inst" in out and out["inst"]["f_net"] == 120
        else:
            assert out == {}, f"fail-closed violated on mode={mode}: {out}"

    # 3. taifex_eod_lazy .agg.json sidecar invalidation on (mtime_ns, size) change
    tx_root = tmp_path / "tx_root"
    (tx_root / "config").mkdir(parents=True)
    (tx_root / "data/cache").mkdir(parents=True)
    (tx_root / "cloud/src/v213").mkdir(parents=True)
    (tx_root / "cloud/src/v213/snapshot-seal.ts").write_text(
        (ROOT / "cloud/src/v213/snapshot-seal.ts").read_text(encoding="utf-8"),
        encoding="utf-8",
    )
    cp.atomic_write_json(tx_root / "config/taifex-stock-option-underlyings-v1.json", {"underlyings": {"2330": "CDO"}})
    monkeypatch.setattr(cadence, "v346_flag", lambda name: True)

    now = datetime(2026, 9, 10, 10, 0, tzinfo=timezone.utc)
    eod_path = tx_root / "data/cache/taifex-options-eod-latest.json"

    def _write_eod(oi_val: int, pad: str = "") -> None:
        cp.atomic_write_json(eod_path, {
            "trade_date": "2026-09-09",
            "pcr": 1.12,
            "items": [
                {
                    "trade_date": "2026-09-09",
                    "trading_session": "REGULAR",
                    "contract_code": "TXO",
                    "contract_month_week": "202610",
                    "option_type": "call",
                    "strike": 22000,
                    "settlement_price": 350.0,
                    "open_interest_contracts": oi_val,
                    "volume_contracts": 500,
                    "attribution": {"provider": "TAIFEX", "dataset": "EOD" + pad},
                }
            ],
        })

    _write_eod(1111)
    r1 = seal.taifex_eod_lazy(tx_root, now)
    assert seal.TAIFEX_KEY in r1
    b1 = json.loads(r1[seal.TAIFEX_KEY])
    assert b1["symbols"]["TAIEX"]["expiries"][0]["oi"][0] == 1111
    sc_path = eod_path.with_suffix(".agg.json")
    assert sc_path.is_file()

    # Change source file content/size/mtime -> sidecar MUST invalidate and reflect 9999
    _write_eod(9999, pad="_updated_size")
    st_now = eod_path.stat()
    os.utime(eod_path, ns=(st_now.st_atime_ns, st_now.st_mtime_ns + 5_000_000))
    r2 = seal.taifex_eod_lazy(tx_root, now)
    b2 = json.loads(r2[seal.TAIFEX_KEY])
    assert b2["symbols"]["TAIEX"]["expiries"][0]["oi"][0] == 9999


# ---------------------------------------------------------------------------
# PF-112: build_price_shards.load_bars_tail exact equivalence & fallback
# ---------------------------------------------------------------------------

def test_pf112_load_bars_tail_exact_equivalence_nested_and_unsorted(tmp_path: Path) -> None:
    rng = random.Random(1951612)
    base_d = date(2020, 1, 2)

    for trial in range(45):
        kind = rng.choice(["empty", "small", "large", "unsorted", "nested_bracket"])
        if kind == "empty":
            rows = []
        elif kind == "small":
            rows = [[int((base_d + timedelta(days=i)).strftime("%Y%m%d")), round(10.0 + i * 0.1, 2), round(10.0 + i * 0.1, 2), 1000] for i in range(rng.randint(1, 25))]
        elif kind == "large":
            # > 32KB file to exercise tail-seek fast path
            rows = [[int((base_d + timedelta(days=i)).strftime("%Y%m%d")), round(100.0 + i * 0.05, 4), round(100.0 + i * 0.05, 4), 1_000_000 + i] for i in range(1300)]
        elif kind == "unsorted":
            rows = [[int((base_d + timedelta(days=i)).strftime("%Y%m%d")), round(50.0 + i, 2), round(50.0 + i, 2), 5000] for i in range(90)]
            rng.shuffle(rows)
        else:
            # Nested list inside row -> triggers tail-seek ValueError fallback cleanly
            rows = [[int((base_d + timedelta(days=i)).strftime("%Y%m%d")), round(20.0 + i, 2), round(20.0 + i, 2), 2000, [i, i + 1]] for i in range(900)]

        fp = tmp_path / f"bars_{trial}.json"
        fp.write_text(json.dumps(rows), encoding="utf-8")
        expected_sorted = sorted(rows, key=lambda r: r[0])

        for n in (-5, 0, 1, 10, 30, 60, 500):
            got = bps.load_bars_tail(fp, n)
            if n <= 0:
                assert got == []
            else:
                assert got == expected_sorted[-n:], f"mismatch on kind={kind} n={n}"


# ---------------------------------------------------------------------------
# PF-113: _buffett_fields + member_rows iroic + _sr_vg + build_serenity_audit
# ---------------------------------------------------------------------------

def test_pf113_buffett_fields_sr_vg_and_dynamic_falsifiers_invariants() -> None:
    rng = random.Random(1951613)
    deny_doc = cp.rjson(ROOT / "config/denylist-v1.json")
    deny_words = [w for w in (deny_doc.get("forbidden_substrings") or deny_doc.get("words") or []) if isinstance(w, str) and w]
    upper_snake_re = re.compile(r"\b[A-Z]{3,}_[A-Z0-9_]+\b")

    # 1. _buffett_fields invariants (60 trials)
    for _ in range(60):
        fx = rng.choice([1.0, 0.031, -1.0, 0.0, float("nan"), True])
        icp = rng.uniform(1e8, 5e8)
        ic = icp * rng.uniform(0.95, 1.8)
        ep = rng.uniform(1e7, 5e7)
        ebit = ep * rng.uniform(0.5, 3.0)
        sd = rng.choice([None, rng.uniform(1e6, 5e7)])
        ld = rng.choice([None, rng.uniform(1e7, 2e8)])
        td = rng.choice([None, rng.uniform(2e7, 3e8)])
        ie = rng.choice([None, 0.0, rng.uniform(1e5, 1e7)])
        cash = rng.uniform(1e7, 4e8)
        m = {
            "ebit_ttm": ebit,
            "ebit_prior": ep,
            "invested_capital": ic,
            "invested_capital_prior": icp,
            "owner_fcf_ttm": rng.uniform(-1e8, 2e8),
            "cash": cash,
            "short_term_debt": sd,
            "long_term_debt": ld,
            "total_debt": td,
            "interest_expense": ie,
            "ev_usd": rng.choice([None, rng.uniform(1e8, 1e10), float("inf")]),
            "gp_run_usd": rng.choice([None, rng.uniform(1e7, 1e9), 0.0]),
            "interest_coverage": rng.choice([None, rng.uniform(1.0, 50.0), True]),
        }
        bf = dp._buffett_fields(m, fx, rng.uniform(1e8, 5e9))
        for k, v in bf.items():
            assert isinstance(v, (int, float)) and not isinstance(v, bool) and math.isfinite(v), f"bad {k}={v!r}"
        if (ic - icp) > 0.05 * icp:
            assert "iroic" in bf and math.isclose(bf["iroic"], round(0.79 * (ebit - ep) / (ic - icp), 4), abs_tol=1e-9)
        else:
            assert "iroic" not in bf
        if td is None and sd is None and ld is None and ie is not None and ie > 0:
            assert "net_cash_usd" not in bf

    # member_rows MUST preserve iroic alongside roic/owner_fcf_margin/net_cash_usd/ev_to_gp
    cand_map = {
        "NVDA": {
            "symbol": "NVDA", "cik": 1045810, "name": "NVIDIA", "market": "US",
            "score": 92.0, "basis": "V5_CONTINUOUS", "flags": [], "layer": "compute",
            "industry": "Semiconductors", "sic": "3674", "sic_group": "36", "phase": "COMMERCIAL_VALIDATION",
            "equity_capture": "NONE", "yoy": 0.65, "roic": 0.45, "iroic": 0.62,
            "owner_fcf_ttm": 5e10, "owner_fcf_margin": 0.35, "net_cash_usd": 3e10,
            "ev_to_gp": 18.5, "interest_coverage": 80.0,
        }
    }
    entry = {"order": ["NVDA"], "entry_codes": {"NVDA": "INITIAL"}, "moves": {}, "entered_on": {"NVDA": "2026-09-01"}}
    mrows = dp.member_rows(entry, cand_map)
    assert len(mrows) == 1 and mrows[0].get("iroic") == 0.62, f"member_rows dropped iroic: {mrows[0].keys()}"

    # 2. _sr_vg bounds, zero -0%/-$0, and FCF vs 實質FCF label (80 trials)
    for _ in range(80):
        has_sbc = rng.random() < 0.5
        m_vg: dict = {
            "fcf_ttm": rng.choice([0.0, -0.1, 0.1, rng.uniform(-5e9, 1e10)]),
            "gross_margin": rng.choice([None, 0.001, 0.45, 0.82]),
            "roic": rng.choice([None, -0.001, 0.0, 0.25, 1.2]),
            "net_cash_usd": rng.choice([None, -0.1, 0.0, -5e8, 8e9]),
            "ev_to_gp": rng.choice([None, 5.2, 22.8, 600.0]),
        }
        if has_sbc:
            m_vg["sbc_ttm"] = rng.uniform(0.0, 5e8)
        mc = rng.choice([None, rng.uniform(1e9, 5e11)])
        s = seal._sr_vg(m_vg, mc)
        if s is not None:
            assert len(s) <= 64, f"_sr_vg exceeded 64 chars ({len(s)}): {s}"
            assert "-0%" not in s and "-0.0%" not in s and "-$0" not in s, f"negative zero in _sr_vg: {s}"
            if has_sbc:
                assert "實質FCF" in s
            else:
                assert "實質FCF" not in s and "FCF " in s

    # 3. build_serenity_audit falsifiers: zero UPPER_SNAKE tokens, zero denylist words (40 trials)
    all_flags = [
        "OPERATING_LEVERAGE_CONFIRMED", "FCF_POSITIVE_CONFIRMED", "GROSS_MARGIN_CONTRACTING",
        "RECEIVABLES_OUTPACING_REVENUE", "INVENTORY_OUTPACING_REVENUE", "CASH_CONVERSION_WEAK",
        "SBC_MASKED_FCF", "CAPEX_BLOAT_LOW_IROIC", "GOODWILL_ROLLUP_STRESS",
    ]
    cfg = dp.load_config()
    for _ in range(40):
        fls = rng.sample(all_flags, k=rng.randint(0, 5))
        cand = {
            "archetype": rng.choice(["HARDWARE_SUPPLY_BOTTLENECK", "SOFTWARE_PLATFORM", "BIOTECH_PHARMA_MEDTECH", None]),
            "phase": rng.choice(["COMMERCIAL_VALIDATION", "EARLY_VALIDATION", None]),
            "equity_capture": rng.choice(["NONE", "MATERIAL_OVERHANG"]),
            "eligible": rng.choice([True, False]),
            "basis": "V5_CONTINUOUS",
        }
        metrics = {
            "gross_margin": rng.uniform(0.1, 0.85),
            "gross_margin_change": rng.uniform(-0.08, 0.08),
            "revenue_yoy": rng.uniform(-0.1, 1.2),
            "roic": rng.uniform(-0.2, 0.5),
            "iroic": rng.uniform(-0.2, 0.5),
            "sbc_ttm": rng.uniform(0, 2e8),
            "fcf_ttm": rng.uniform(-1e8, 3e8),
        }
        audit = gu.build_serenity_audit(cand, metrics, fls, cfg)
        assert audit["falsifiers"]
        for f_txt in audit["falsifiers"]:
            assert isinstance(f_txt, str) and f_txt.strip()
            assert not upper_snake_re.search(f_txt), f"raw UPPER_SNAKE token in falsifier: {f_txt}"
            for dw in deny_words:
                assert dw not in f_txt, f"denylist word {dw!r} in falsifier: {f_txt}"


# ---------------------------------------------------------------------------
# PF-114: Options 3-tier strict bidirectional monotonicity, deadline & _YS<=4
# ---------------------------------------------------------------------------

def test_pf114_options_3tier_strict_bimono_collect_deadline_and_yf_semaphore() -> None:
    rng = random.Random(1951614)

    # 1. _YS bounded semaphore <= 4
    assert isinstance(bmo._YS, threading.BoundedSemaphore)
    assert getattr(bmo._YS, "_initial_value", None) == 4

    # 2. covered_call_tiers strict bidirectional monotonicity across 60 synthetic chains
    def _bs_call(s: float, k: float, t: float, r: float, sig: float) -> float:
        st = sig * math.sqrt(t)
        d1 = (math.log(s / k) + (r + 0.5 * sig * sig) * t) / st
        d2 = d1 - st
        nd1 = 0.5 * (1.0 + math.erf(d1 / math.sqrt(2.0)))
        nd2 = 0.5 * (1.0 + math.erf(d2 / math.sqrt(2.0)))
        return max(0.05, s * nd1 - k * math.exp(-r * t) * nd2)

    valid_3tier_hits = 0
    for _ in range(60):
        spot = rng.uniform(50.0, 500.0)
        dte = rng.randint(14, 45)
        t_yr = dte / 365.0
        sig = rng.uniform(0.25, 0.70)
        r_rate = 0.045
        step = max(1.0, round(spot * 0.02))
        chain = []
        for idx in range(1, 22):
            strike = round(spot + idx * step, 2)
            theo = _bs_call(spot, strike, t_yr, r_rate, sig)
            if theo < 0.10 or theo >= spot * 0.9:
                continue
            bid = round(theo * 0.96, 2)
            ask = round(theo * 1.04, 2)
            chain.append({
                "strike": strike,
                "bid": bid,
                "ask": ask,
                "impliedVolatility": sig,
                "openInterest": rng.randint(500, 5000),
                "volume": rng.randint(100, 2000),
            })
        tiers_list, mid_tier = bmo.covered_call_tiers(chain, spot, dte)
        all_tiers = [*tiers_list, *([mid_tier] if mid_tier is not None else [])]
        by_id = {t["role"]: t for t in all_tiers}
        for t in all_tiers:
            assert 0.0 < t["delta"] <= 0.40
            assert 0.0 < t["limit_price"] < spot
            if t["role"] == "HIGH_STRIKE":
                assert t["delta"] <= 0.20
        if {"BALANCED", "MIDDLE", "HIGH_STRIKE"} <= by_id.keys():
            valid_3tier_hits += 1
            b, m, h = by_id["BALANCED"], by_id["MIDDLE"], by_id["HIGH_STRIKE"]
            assert b["strike"] < m["strike"] < h["strike"]
            assert h["limit_price"] < m["limit_price"] < b["limit_price"]
    assert valid_3tier_hits >= 25

    # 3. collect() deadline handling: preserves fast completed results without blocking/raising
    def _work(sym: str) -> str:
        if sym.startswith("SLOW"):
            time.sleep(0.5)
        else:
            time.sleep(0.005)
        return f"ok:{sym}"

    t0 = time.monotonic()
    res = bmo.collect(["FAST1", "FAST2", "SLOW1", "SLOW2"], _work, deadline=t0 + 0.08)
    elapsed = time.monotonic() - t0
    assert elapsed < 0.35, f"collect blocked on slow futures: {elapsed:.3f}s"
    assert res.get("FAST1") == "ok:FAST1" and res.get("FAST2") == "ok:FAST2"


# ---------------------------------------------------------------------------
# PF-115: _au_inc overwrite coherence, close_safely RO, rank_key & |SBC| mono
# ---------------------------------------------------------------------------

def test_pf115_au_inc_overwrite_coherence_rank_key_zero_safe_and_sbc_mono(tmp_path: Path) -> None:
    rng = random.Random(1951615)
    cfg = dp.load_config()

    # 1. _au_inc in-place SQLite overwrite with SAME pit_rev MUST invalidate PEC cache
    rt_dir = tmp_path / "rt"
    rt_dir.mkdir()
    db_path = rt_dir / "global_pit.sqlite"
    pec_dir = tmp_path / "pec"
    asof = "2026-09-01"

    def _build_db(path: Path, close_px: float, pad_rows: int) -> None:
        if path.exists():
            path.unlink()
        c = gu.connect(path)
        try:
            bars = _mk_daily_bars(date.fromisoformat(asof), 30, close_px, volume=2_000_000.0)
            p_rows = [
                {
                    "symbol": "2330.TW",
                    "trade_date": f"{b[0]//10000:04d}-{b[0]//100%100:02d}-{b[0]%100:02d}",
                    "close": b[1],
                    "adj_close": b[2],
                    "volume": b[3],
                    "ccy": "TWD",
                }
                for b in bars
            ]
            gu.upsert_prices(c, p_rows)
            # Keep pit_rev identical across both DB builds to test _db_stat invalidation!
            c.execute("DELETE FROM pit_rev")
            c.execute("INSERT INTO pit_rev (symbol, n) VALUES ('2330.TW', 1)")
            if pad_rows:
                c.executemany(
                    "INSERT OR REPLACE INTO fundamentals_pit (symbol, metric, period_end, filed_date, observed_at_utc, value, ccy, tier, source_id) VALUES (?,?,?,?,?,?,?,?,?)",
                    [(f"99{j:02d}.TW", "quarterlyTotalRevenue", "2026-06-30", "2026-06-30", "2026-09-01T00:00:00Z", 100.0 + j, "TWD", 1, "yahoo") for j in range(pad_rows)],
                )
            c.commit()
        finally:
            gu.close_safely(c)

    _build_db(db_path, close_px=1000.0, pad_rows=0)
    pc = gu.pec_open(pec_dir, rt_dir, "pf115_eng")
    c1 = gu.connect(db_path)
    try:
        out1 = gu._au_inc(pc, c1, asof, cfg, {"USD": 1.0, "TWD": 0.031})
    finally:
        gu.close_safely(c1)

    # Overwrite DB in-place with SAME pit_rev ('2330.TW' -> 1) but different price & size/mtime
    _build_db(db_path, close_px=2500.0, pad_rows=20)
    st = db_path.stat()
    os.utime(db_path, ns=(st.st_atime_ns, st.st_mtime_ns + 5_000_000))
    c2 = gu.connect(db_path)
    try:
        out2 = gu._au_inc(pc, c2, asof, cfg, {"USD": 1.0, "TWD": 0.031})
        assert out1[0] and out2[0] and out2[0]["2330.TW"] != out1[0]["2330.TW"], "_au_inc served stale cache after in-place DB overwrite"
    finally:
        gu.close_safely(c2)
        pc["c"].close()

    # 2. close_safely zero writes on read-only connection
    ro_uri = f"file:{db_path.as_posix()}?mode=ro"
    mtime_before = db_path.stat().st_mtime_ns
    ro_conn = sqlite3.connect(ro_uri, uri=True)
    assert ro_conn.execute("SELECT COUNT(*) FROM fundamentals_pit").fetchone()[0] > 0
    assert ro_conn.total_changes == 0
    gu.close_safely(ro_conn)
    assert db_path.stat().st_mtime_ns == mtime_before

    # 3. dynamic_pool.rank_key: net_cash_usd == 0.0 zero-safe AND US vs non-US missing owner_fcf_margin
    for _ in range(30):
        base = {
            "symbol": "ACME", "name": "Acme Robotics Corp", "market": "US",
            "score": 82.0, "phase": "COMMERCIAL_VALIDATION", "basis": "V5_CONTINUOUS",
            "flags": ["OPERATING_LEVERAGE_CONFIRMED"], "roic": rng.uniform(0.16, 0.40),
            "owner_fcf_margin": rng.uniform(0.12, 0.35), "yoy": 0.4,
        }
        k_zero = dp.rank_key({**base, "net_cash_usd": 0.0}, cfg)
        k_neg = dp.rank_key({**base, "net_cash_usd": -1.0}, cfg)
        k_none = dp.rank_key({**base, "net_cash_usd": None}, cfg)
        assert k_zero[7] == 0, f"net_cash_usd == 0.0 failed moat check: {k_zero}"
        assert k_neg[7] == 1 and k_none[7] == 1
        assert k_zero < k_neg

        # US stock missing owner_fcf_margin MUST NOT receive non-US neutral exemption!
        k_us_miss = dp.rank_key({**base, "market": "US", "name": "NVIDIA Corp", "net_cash_usd": 1e9, "owner_fcf_margin": None}, cfg)
        assert k_us_miss[7] == 1, f"US stock with missing owner_fcf_margin erroneously received moat bonus: {k_us_miss}"
        # Non-US stock missing owner_fcf_margin DOES receive neutral exemption
        k_nonus_miss = dp.rank_key({**base, "market": "TW", "name": "TSMC", "net_cash_usd": 1e9, "owner_fcf_margin": None}, cfg)
        assert k_nonus_miss[7] == 0, f"Non-US stock missing owner_fcf_margin did not receive neutral exemption: {k_nonus_miss}"

    # 4. |SBC| monotonicity & sign invariance in gu.metrics and rcq.compute (30 trials)
    today = date(2026, 9, 10)
    q4 = ["2025-09-30", "2025-12-31", "2026-03-31", "2026-06-30"]
    for _ in range(30):
        fcf = rng.uniform(5e8, 2e9)
        s1 = rng.uniform(1e7, 1e8)
        s2 = s1 + rng.uniform(1e7, 1e8)
        m_pos = gu.metrics(_mk_pit_series(q4, [5e9] * 4, "USD", extra_q={"quarterlyFreeCashFlow": [fcf / 4] * 4, "quarterlyStockBasedCompensation": [s1 / 4] * 4}), today)
        m_neg = gu.metrics(_mk_pit_series(q4, [5e9] * 4, "USD", extra_q={"quarterlyFreeCashFlow": [fcf / 4] * 4, "quarterlyStockBasedCompensation": [-s1 / 4] * 4}), today)
        m_big = gu.metrics(_mk_pit_series(q4, [5e9] * 4, "USD", extra_q={"quarterlyFreeCashFlow": [fcf / 4] * 4, "quarterlyStockBasedCompensation": [s2 / 4] * 4}), today)
        assert m_pos["fcf"][0] == m_neg["fcf"][0]
        assert m_big["fcf"][0] < m_pos["fcf"][0]


# ---------------------------------------------------------------------------
# PF-116: _nonsec_subset dotless FPI + PIT merge + AST catalog key integrity
# ---------------------------------------------------------------------------

def test_pf116_nonsec_subset_fpi_pit_merge_and_copy_keys_ast(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    now = datetime(2026, 9, 10, 12, 0, tzinfo=timezone.utc)
    ns_root = tmp_path / "subset_root"
    (ns_root / "data/cache/nonsec_fundamentals/shards").mkdir(parents=True)

    # Sharded nonsec store containing a TW stock (with FCF + future unlagged row) AND a dotless US-listed FPI ("TSM")
    tw_shard_data = {
        "2330.TW": {
            "quarterlyTotalRevenue": [
                {"asOfDate": "2026-03-31", "currencyCode": "TWD", "reportedValue": {"raw": 1000.0}},
            ],
            "quarterlyFreeCashFlow": [
                {"asOfDate": "2026-03-31", "currencyCode": "TWD", "reportedValue": {"raw": 350.0}},
                {"asOfDate": "2026-09-05", "currencyCode": "TWD", "reportedValue": {"raw": 999999.0}},  # unlagged!
            ],
        }
    }
    us_shard_data = {
        "TSM": {
            "quarterlyTotalRevenue": [
                {"asOfDate": "2026-03-31", "currencyCode": "TWD", "reportedValue": {"raw": 1000.0}},
            ],
        }
    }
    tw_bytes = cp.canon_bytes({"market": "TW", "symbols": tw_shard_data})
    us_bytes = cp.canon_bytes({"market": "US", "symbols": us_shard_data})
    (ns_root / "data/cache/nonsec_fundamentals/shards/TW.json").write_bytes(tw_bytes)
    (ns_root / "data/cache/nonsec_fundamentals/shards/US.json").write_bytes(us_bytes)

    vc.write_stamped_cache(
        ns_root,
        "nonsec_fundamentals",
        {
            "sharded": True,
            "shards": {
                "TW": {"count": 1, "sha256": cp.sha256_hex(tw_bytes)},
                "US": {"count": 1, "sha256": cp.sha256_hex(us_bytes)},
            },
            "fetched_at": {"2330.TW": "2026-09-01T00:00:00Z", "TSM": "2026-09-01T00:00:00Z"},
            "tw": {},
        },
        now=now,
        max_age_hours=336.0,
        source_meta={},
    )

    # SQLite PIT has ONLY quarterlyTotalRevenue for 2330.TW (missing _CORE_NS metrics)
    conn = gu.connect(ns_root / gu.DEFAULT_REL)
    try:
        conn.execute(
            "INSERT INTO fundamentals_pit (symbol, metric, period_end, filed_date, observed_at_utc, value, ccy, tier, source_id) VALUES (?,?,?,?,?,?,?,?,?)",
            ("2330.TW", "quarterlyTotalRevenue", "2026-03-31", "2026-05-01", "2026-09-01T00:00:00Z", 1000.0, "TWD", 1, "yahoo"),
        )
        conn.commit()
        monkeypatch.setattr(seal, "SCRATCH", ns_root)
        out, _, ft = seal._nonsec_subset(now, ["2330.TW", "TSM", "ABSENT_US"], conn=conn)
    finally:
        gu.close_safely(conn)

    # Dotless FPI "TSM" MUST be retained; absent symbol skipped
    assert "TSM" in out and "TSM" in ft
    assert "ABSENT_US" not in out
    # 2330.TW MUST have merged lagged FCF from shard, AND excluded unlagged 2026-09-05 row
    fcf_dates = [r["asOfDate"] for r in out["2330.TW"].get("quarterlyFreeCashFlow", [])]
    assert "2026-03-31" in fcf_dates
    assert "2026-09-05" not in fcf_dates

    # AST check: every _PC['...'] key in scripts/ & tools/ exists in config/py-catalog-v1.json
    pycat = cp.rjson(ROOT / "config/py-catalog-v1.json")
    missing_pc = []
    for base in (ROOT / "scripts", ROOT / "tools"):
        for fp in base.rglob("*.py"):
            tree = ast.parse(fp.read_text(encoding="utf-8"), filename=str(fp))
            for n in ast.walk(tree):
                if (
                    isinstance(n, ast.Subscript)
                    and isinstance(n.value, ast.Name)
                    and n.value.id == "_PC"
                    and isinstance(n.slice, ast.Constant)
                    and isinstance(n.slice.value, str)
                    and n.slice.value not in pycat
                ):
                    missing_pc.append(f"{fp.relative_to(ROOT)}:{n.lineno}:{n.slice.value}")
    assert not missing_pc, f"Missing py-catalog keys: {missing_pc}"

    # Static check: every bnkCatalog.<k1>[.<k2>] reference in cloud/src/**/*.ts exists in bottleneck-search-catalog-v1.json
    bnk = cp.rjson(ROOT / "config/bottleneck-search-catalog-v1.json")
    missing_bnk = []
    for fp in (ROOT / "cloud/src").rglob("*.ts"):
        txt = fp.read_text(encoding="utf-8")
        for m in re.finditer(r"\bbnkCatalog\.([A-Za-z0-9_]+)(?:\.([A-Za-z0-9_]+))?", txt):
            k1, k2 = m.group(1), m.group(2)
            if k1 not in bnk:
                missing_bnk.append(f"{fp.relative_to(ROOT)}:{k1}")
            elif k2 and isinstance(bnk[k1], dict) and k2 not in bnk[k1]:
                missing_bnk.append(f"{fp.relative_to(ROOT)}:{k1}.{k2}")
    assert not missing_bnk, f"Missing bottleneck-search-catalog keys: {missing_bnk}"


# ---------------------------------------------------------------------------
# PF-117: Sealed macro_body FRED/Eurostat passthrough + global_deep bf/iroic
# ---------------------------------------------------------------------------

def test_pf117_sealed_macro_fred_eurostat_and_deep_bf_passthrough(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    rng = random.Random(1951617)
    now_s = "2026-09-10T12:00:00Z"
    s_root = tmp_path / "seal_root"
    (s_root / "data/v342-macro").mkdir(parents=True)
    monkeypatch.setattr(seal, "SCRATCH", s_root)
    monkeypatch.setattr(seal, "_pool", lambda root=None: None)
    monkeypatch.setattr(seal.offslot, "load_fresh_cache", lambda *a, **kw: None)

    # 1. macro_body preserves finite FRED + Eurostat fields and strips NaN/Inf/disallowed keys (15 trials)
    for _ in range(15):
        hy_oas = round(rng.uniform(2.5, 6.5), 2)
        nl_b = round(rng.uniform(5500.0, 6800.0), 2)
        vix_r = round(rng.uniform(0.8, 1.25), 4)
        ea_ip = {"period": "2026-07", "val": round(rng.uniform(-4.0, 6.0), 2)}
        ea_ppi = {"period": "2026-07", "val": round(rng.uniform(-5.0, 5.0), 2)}
        fake_rot = {
            "as_of": "2026-09-10",
            "industries": [],
            "fred_macro": {
                "hy_date": "2026-09-09",
                "hy_oas": hy_oas,
                "vix": 18.5,
                "vix3m": float("nan"),       # must be stripped!
                "vix_ratio": vix_r,
                "net_liquidity_b": nl_b,
                "t10y3m": float("inf"),      # must be stripped!
                "secret_unlisted": 12345,    # must be stripped!
            },
            "eurostat_macro": {
                "ea_ind_prod": ea_ip,
                "ea_ppi_yoy": ea_ppi,
                "bad_non_dict": "ignored",
            },
        }
        monkeypatch.setattr(seal.pub.macro_builder, "load_rotation_candidates", lambda *a, **kw: ([], {}, fake_rot))
        monkeypatch.setattr(seal.pub.macro_builder, "evaluate_candidates", lambda j: ([], []))
        monkeypatch.setattr(
            seal.pub.macro_builder,
            "build_macro_overview_output",
            lambda x, y, **kw: {"schema": "test-macro", "generated_at": kw["generated_at"], "top5": []},
        )
        raw = seal.macro_body(now_s)
        assert raw is not None and len(raw.encode("utf-8")) <= seal.MACRO_BODY_MAX_BYTES
        doc = json.loads(raw)
        assert doc["fr"]["hy_oas"] == hy_oas
        assert doc["fr"]["net_liquidity_b"] == nl_b
        assert doc["fr"]["vix_ratio"] == vix_r
        assert "vix3m" not in doc["fr"] and "t10y3m" not in doc["fr"] and "secret_unlisted" not in doc["fr"]
        assert doc["eu"] == {"ea_ind_prod": ea_ip, "ea_ppi_yoy": ea_ppi}

    # 2. global_deep attaches finite bf fields (including iroic!) and strips non-finite poisons (15 trials)
    monkeypatch.setattr(seal, "_en", lambda syms: {})
    monkeypatch.setattr(seal, "newest_closes", lambda syms, bars, day: {})
    monkeypatch.setattr(seal.pub, "build_company_deep", lambda report, f, tickers: True)
    for trial in range(15):
        roic_v = round(rng.uniform(0.1, 0.6), 4)
        iroic_v = round(rng.uniform(0.05, 0.9), 4)
        om_v = round(rng.uniform(0.05, 0.4), 4)
        nc_v = round(rng.uniform(-1e9, 5e10), 2)
        fake_pool = {
            "global_top20": [{
                "symbol": "NVDA",
                "roic": roic_v,
                "iroic": iroic_v,
                "owner_fcf_margin": om_v,
                "net_cash_usd": nc_v,
                "ev_to_gp": float("nan"),
                "interest_coverage": float("inf"),
            }]
        }
        monkeypatch.setattr(seal, "_pool", lambda root=None, fp=fake_pool: fp)
        res = seal.global_deep(
            {"generated_at": now_s, "universe": [{"ticker": "NVDA"}]},
            {},
            ["NVDA"],
            {},
            {},
            {"NVDA": [[20260909, 130.0, 130.0, 1e7]]},
            ["NVDA"],
            prices=None,
        )
        bf = res["NVDA"]["bf"]
        assert bf["roic"] == roic_v
        assert bf["iroic"] == iroic_v
        assert bf["owner_fcf_margin"] == om_v
        assert bf["net_cash_usd"] == nc_v
        assert "ev_to_gp" not in bf and "interest_coverage" not in bf


# ---------------------------------------------------------------------------
# PF-118: Form 4 <rptOwnerCik> + PIT window + 13F consensus 200d freshness
# ---------------------------------------------------------------------------

def test_pf118_form4_rptOwnerCik_pit_and_consensus_13f_freshness(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    rng = random.Random(1951618)
    today = date(2026, 9, 10)

    # 1. _c7 extracts <rptOwnerCik> and form4_insider enforces 0<=age<=30 + dedupe (40 trials)
    for trial in range(40):
        cik_str = f"{rng.randint(100000, 9999999):010d}"
        code = rng.choice(["P", "S", "A", "M"])
        age = rng.choice([-5, 0, 10, 30, 31, 90])
        tx_day = (today - timedelta(days=age)).isoformat()
        shares = rng.choice([1000.0, 2500.5, 0.0, -50.0])
        px = rng.choice([50.0, 125.25, 0.0])
        xml = f"""<?xml version="1.0"?>
        <ownershipDocument>
          <issuer><issuerTradingSymbol>NVDA</issuerTradingSymbol><issuerName>NVIDIA Corp</issuerName></issuer>
          <reportingOwner><reportingOwnerId><rptOwnerCik>{cik_str}</rptOwnerCik></reportingOwnerId>
            <reportingOwnerRelationship><officerTitle>CEO</officerTitle></reportingOwnerRelationship>
          </reportingOwner>
          <aff10b5One>1</aff10b5One>
          <nonDerivativeTable><nonDerivativeTransaction>
            <transactionDate><value>{tx_day}</value></transactionDate>
            <transactionCoding><transactionCode>{code}</transactionCode></transactionCoding>
            <transactionAmounts>
              <transactionShares><value>{shares}</value></transactionShares>
              <transactionPricePerShare><value>{px}</value></transactionPricePerShare>
              <transactionAcquiredDisposedCode><value>A</value></transactionAcquiredDisposedCode>
            </transactionAmounts>
          </nonDerivativeTransaction></nonDerivativeTable>
        </ownershipDocument>""".encode("utf-8")

        parsed = vc._c7(xml)
        assert parsed["owners"] == [cik_str], f"_c7 missed rptOwnerCik: {parsed}"
        assert parsed["t10b5"] is True

        recent = {
            "form": ["4", "4"],
            "filingDate": ["2026-09-09", "2026-09-09"],
            "accessionNumber": ["0001045810-26-000001", "0001045810-26-000001"],
            "primaryDocument": ["f4.xml", "f4.xml"],
        }
        rows, done = vc.form4_insider(recent, 1045810, today, lambda _u, b=xml: b)
        valid_tx = code in ("P", "S") and shares > 0 and 0 <= age <= 30
        if valid_tx:
            assert len(rows) == 1
            assert rows[0][0] == tx_day and rows[0][1] == code
            assert rows[0][3] == (round(shares * px, 0) if px > 0 else None)
        else:
            assert rows == []

    # 2. consensus_13f 200-day freshness gate (20 trials)
    now = datetime(2026, 9, 10, 12, 0, tzinfo=timezone.utc)
    monkeypatch.setattr(vc, "_i2", lambda _p: {
        "consensus_funds": [
            {"id": "fund_fresh", "name": "Fresh Fund", "style": "growth", "cik": "0001111111"},
            {"id": "fund_stale", "name": "Stale Fund", "style": "value", "cik": "0002222222"},
        ]
    })
    fresh_qends = ["2026-06-30", "2026-03-31"]
    stale_qends = ["2025-12-31", "2025-09-30", "2025-06-30"]
    for trial in range(20):
        fresh_per = rng.choice(fresh_qends)
        stale_per = rng.choice(stale_qends)
        assert (now.date() - date.fromisoformat(fresh_per)).days <= vc.STALE_13F_DAYS
        assert (now.date() - date.fromisoformat(stale_per)).days > vc.STALE_13F_DAYS

        def _mk_sub(per: str, filed: str, acc: str) -> bytes:
            return json.dumps({
                "filings": {
                    "recent": {
                        "form": ["13F-HR"],
                        "filingDate": [filed],
                        "reportDate": [per],
                        "accessionNumber": [acc],
                        "primaryDocument": ["primary_doc.xml"],
                        "acceptanceDateTime": [filed + "T20:00:00Z"],
                    }
                }
            }).encode()

        info_xml = b"""<informationTable>
          <infoTable><nameOfIssuer>NVIDIA CORP</nameOfIssuer><cusip>67066G104</cusip>
            <value>50000</value><shrsOrPrnAmt><sshPrnamt>500000</sshPrnamt><sshPrnamtType>SH</sshPrnamtType></shrsOrPrnAmt>
          </infoTable></informationTable>"""
        idx_json = json.dumps({"directory": {"item": [{"name": "infotable.xml"}]}}).encode()

        def _fetch_13f(url: str) -> bytes:
            if "CIK0001111111.json" in url:
                return _mk_sub(fresh_per, (date.fromisoformat(fresh_per) + timedelta(days=30)).isoformat(), "0001111111-26-000001")
            if "CIK0002222222.json" in url:
                return _mk_sub(stale_per, (date.fromisoformat(stale_per) + timedelta(days=30)).isoformat(), "0002222222-25-000001")
            if url.endswith("index.json"):
                return idx_json
            if url.endswith("infotable.xml"):
                return info_xml
            if url.endswith("primary_doc.xml"):
                return b"<edgarSubmission/>"
            raise OSError(f"unexpected {url}")

        res = vc.consensus_13f(
            _fetch_13f,
            {"NVIDIA CORP": "NVDA"},
            now,
            cusip_map={"67066G104": {"ticker": "NVDA"}},
            primary_positions=[{"ticker": "NVDA", "long_shares": 1000}],
        )
        assert res is not None
        fund_ids = [f["id"] for f in res["funds"]]
        assert "fund_fresh" in fund_ids
        assert "fund_stale" not in fund_ids
        assert res["overlap"].get("NVDA") == ["fund_fresh", "leopold"]


# ---------------------------------------------------------------------------
# PF-119: Non-US split-adjusted shares scale invariance + TotalDebt EV/GP
# ---------------------------------------------------------------------------

def test_pf119_nonus_split_adjusted_shares_and_total_debt_ev_gp() -> None:
    rng = random.Random(1951619)
    cfg = dp.load_config()
    asof = date(2026, 9, 10)
    q8 = ["2024-09-30", "2024-12-31", "2025-03-31", "2025-06-30", "2025-09-30", "2025-12-31", "2026-03-31", "2026-06-30"]

    for trial in range(30):
        sym = f"68{trial:02d}.T"
        fx_jpy = 0.0067
        base_rev = rng.uniform(5e10, 2e11)
        q_revs = [base_rev * (1.25 ** (i // 4)) for i in range(8)]
        shares_pre = rng.uniform(5e7, 3e8)
        px_pre = rng.uniform(5000.0, 25000.0)
        split_k = rng.choice([2, 3, 4, 5, 10])
        cash_jpy = rng.uniform(2e10, 1e11)
        total_debt_jpy = rng.uniform(1e10, 1.5e11)

        # Shares reported on 2026-06-30; split occurs on 2026-08-01 (between sh_d and asof!)
        series_td = _mk_pit_series(
            q8,
            q_revs,
            ccy="JPY",
            extra_q={
                "quarterlyGrossProfit": [v * 0.50 for v in q_revs],
                "quarterlyCostOfRevenue": [v * 0.50 for v in q_revs],
                "quarterlyOperatingIncome": [v * 0.25 for v in q_revs],
                "quarterlyNetIncome": [v * 0.20 for v in q_revs],
                "quarterlyFreeCashFlow": [v * 0.18 for v in q_revs],
                "quarterlyOrdinarySharesNumber": [shares_pre] * 8,
                "quarterlyCashAndCashEquivalents": [cash_jpy] * 8,
                "quarterlyTotalDebt": [total_debt_jpy] * 8,
            },
        )

        # 1. Baseline (no split) vs Split-adjusted (price / k + split_events (20260801, k, 1))
        inp_base = _DummyInputs(
            bars_map={sym: _mk_daily_bars(asof, 120, px_pre)},
            fx_rates={"USD": 1.0, "JPY": fx_jpy},
            cfg=cfg,
            names={sym: f"JapanSemi {trial}"},
            quote_ccy={sym: "JPY"},
        )
        inp_split = _DummyInputs(
            bars_map={sym: _mk_daily_bars(asof, 120, px_pre / split_k)},
            fx_rates={"USD": 1.0, "JPY": fx_jpy},
            cfg=cfg,
            splits={sym: [(20260801, split_k, 1)]},
            names={sym: f"JapanSemi {trial}"},
            quote_ccy={sym: "JPY"},
        )
        m_base, m_split = {}, {}
        r_base = gu.evaluate_global_symbol(sym, series_td, asof, inp_base, m_out=m_base)
        r_split = gu.evaluate_global_symbol(sym, series_td, asof, inp_split, m_out=m_split)

        assert math.isclose(m_base["mcap_usd"], m_split["mcap_usd"], rel_tol=1e-4)
        assert math.isclose(m_base["ev_usd"], m_split["ev_usd"], rel_tol=1e-4)
        assert math.isclose(r_base["ev_to_gp"], r_split["ev_to_gp"], rel_tol=1e-3)

        # 2. TotalDebt fallback MUST populate total_debt, affect ev_usd & net_cash_usd
        expected_nc = round((cash_jpy - total_debt_jpy) * fx_jpy, 2)
        assert m_base.get("total_debt") == total_debt_jpy
        assert math.isclose(r_base["net_cash_usd"], expected_nc, abs_tol=1.0)
        expected_ev = max(m_base["mcap_usd"] + (total_debt_jpy - cash_jpy) * fx_jpy, 0.5 * m_base["mcap_usd"])
        assert math.isclose(m_base["ev_usd"], expected_ev, rel_tol=1e-6)
