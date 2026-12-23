"""v19.5.0 T3: implicit invariants of the engine, the data layer and the publisher.

Every test runs the shipped function on random or exhaustive inputs. Each `check_*(rng, n)` takes its own generator
and a case count, so a longer search can call it with another seed; the tests below use counts that finish fast.
"""
import collections
import copy
import itertools
import json
import math
import random
import re
import sqlite3
import subprocess
import types
from contextlib import closing
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

import pytest
import sympy as sp

from tests.conftest import ENDS8, mk_pool

import build_market_quotes_options as bmq
import build_price_shards as bps
import core_primitives as cp
import dynamic_pool as dp
import global_universe as gu
import industry_rotation as industry
import public_options_provider_gate as popg
import ranking_write_policy as policy
import sec_core_b33 as b33
import serenity_archetypes as sa
import sync_sealed_snapshot_kv as sync
import v342_cadence as cadence
import v342_cycle as cycle
import v342_put_ledger as ledger

SCORE = sa.precision_score_v5
AS_OF = date(2026, 12, 11)
SICS = ("3674", "7372", "2834", "1311", "6200", "5961", None)
HARDWARE, CYCLICAL = "HARDWARE_SUPPLY_BOTTLENECK", "ENERGY_COMMODITY_CYCLICAL"


# --------------------------------------------------------------------------------------------------------------------
# scoring engine
# --------------------------------------------------------------------------------------------------------------------
MONEY_KEYS = set(
    "revenue revenue_prior revenue_ttm revenue_ttm_prior revenue_ttm_2y_ago ebit ebit_prior ebit_ttm ebitda_ttm ni_ttm "
    "net_income cfo cfo_ttm fcf_ttm owner_fcf_ttm sbc_ttm total_assets total_assets_avg cash cash_prior "
    "short_term_investments short_term_investments_prior short_term_debt long_term_debt interest_expense "
    "interest_income_ttm invested_capital goodwill_delta intangibles_ex_gw_delta gross_profit gross_profit_prior "
    "accounts_receivable inventory contract_liabilities buyback_ttm ev_usd gp_run_usd".split()
)


def random_company(rng):
    """One internally consistent set of metrics; about a quarter of the fields are then dropped."""
    u = rng.uniform
    ttm = 10 ** u(7.3, 11)
    growth = rng.choice([u(-0.3, 0.6), u(0, 3), u(-0.9, 8)])
    prior = ttm / (1 + growth * u(0.6, 1.2)) if growth > -0.7 else ttm * 2
    quarter = ttm / 4 * u(0.8, 1.4)
    quarter_prior = quarter / (1 + growth)
    margin, margin_change = u(0.02, 0.95), u(-0.12, 0.15)
    ebit, cfo, capex = u(-0.4, 0.5), u(-0.4, 0.6), u(0, 0.4)
    assets = ttm * u(0.3, 5)
    m = {
        "revenue_yoy": growth, "revenue_yoy_prev": u(-0.4, 2), "gross_margin": margin,
        "gross_margin_change": margin_change, "revenue_ttm": ttm, "revenue_ttm_prior": prior,
        "revenue_ttm_2y_ago": prior * u(0.5, 1.4), "revenue": quarter, "revenue_prior": quarter_prior,
        "ebit": quarter * ebit, "ebit_prior": quarter_prior * (ebit - u(-0.15, 0.2)), "ebit_ttm": ttm * ebit * u(0.8, 1.1),
        "ni_ttm": ttm * ebit * u(0.3, 1.3), "cfo_ttm": ttm * cfo, "capex_to_revenue": capex, "capex_yoy": u(-0.5, 1),
        "fcf_margin": cfo - capex, "fcf_ttm": ttm * (cfo - capex), "sbc_ttm": ttm * u(0, 0.3), "total_assets": assets,
        "assets_yoy": u(-0.2, 1.2), "cash": assets * u(0, 0.5), "short_term_investments": assets * u(0, 0.3),
        "cash_prior": assets * u(0, 0.4), "short_term_investments_prior": assets * u(0, 0.2),
        "short_term_debt": assets * u(0, 0.2), "long_term_debt": assets * u(0, 0.5),
        "interest_expense": assets * u(0, 0.03), "interest_income_ttm": assets * u(0, 0.02),
        "invested_capital": assets * u(0.05, 0.8), "goodwill_delta": assets * rng.choice([0, 0, u(0, 0.4)]),
        "intangibles_ex_gw_delta": assets * rng.choice([0, 0, u(-0.05, 0.1)]), "ar_yoy": u(-0.3, 2.5),
        "inventory_yoy": u(-0.3, 2.5), "accounts_receivable": ttm * u(0.01, 0.3), "inventory": ttm * u(0, 0.3),
        "shares_yoy": u(-0.08, 0.3), "rpo_yoy": u(-0.3, 1.5), "prepayment_yoy": u(-0.3, 2),
        "contract_liabilities": ttm * u(0, 0.15), "dso_days": u(10, 120), "roic": u(-0.3, 0.6),
        "ebitda_ttm": ttm * (ebit + u(0, 0.15)), "gross_profit": quarter * margin,
        "gross_profit_prior": quarter_prior * (margin - margin_change), "ev_usd": ttm * u(0.3, 40),
        "gp_run_usd": ttm * margin, "buyback_ttm": ttm * u(0, 0.1), "owner_fcf_ttm": ttm * (cfo - capex - 0.05),
        "gm_history": [max(0.01, min(0.97, margin + u(-0.15, 0.15))) for _ in range(rng.randint(0, 12))],
        "cfo_to_ni": u(-1, 3), "interest_coverage": u(-5, 30),
    }
    m.update(net_income=m["ni_ttm"], cfo=m["cfo_ttm"], ni_basis="TTM")
    if rng.random() < 0.2:
        m.update(ni_basis="1Q", net_income=m["ni_ttm"] / 4, cfo=m["cfo_ttm"] / 4)
    if rng.random() < 0.5:
        m["total_assets_avg"] = assets * u(0.6, 1)
    if rng.random() < 0.2:
        m["has_atm"] = True
    if rng.random() < 0.15:
        m["flags"] = [rng.choice(["ACQUISITION_UNQUANTIFIED", "ATM_SALES_OVERHANG", "IMPAIRMENT_8K_206"])]
    for key in list(m):
        if key not in ("revenue_yoy", "ni_basis", "flags") and rng.random() < 0.25:
            del m[key]
    return m


def check_score_bounds_and_symmetries(rng, n):
    """Score in [0, 100), base in [0, 1], every damper in [0, 1] (dilution up to 1.03 for net buybacks); the score does
    not depend on key order, symbol, currency unit or margin-history order, and does not write to its input."""
    for _ in range(n):
        m, sic = random_company(rng), rng.choice(SICS)
        kw = {
            "lead_confidence": rng.choice([None, rng.uniform(-1, 1)]),
            "freshness": rng.choice([1.0, rng.random()]),
            "tier1_eligible": rng.random() < 0.9,
        }
        before = copy.deepcopy(m)
        r = SCORE("X", sic, "", m, **kw)
        assert m == before
        assert 0 <= r["score"] < 100 and 0 <= r["base"] <= 1, m
        assert all(0 <= v <= (1.03 + 1e-9 if k == "dilution" else 1) for k, v in r["dampers"].items()), (r, m)
        assert all(0 <= v <= 1 for v in r["kernels"].values()), (r, m)
        keys = list(m)
        rng.shuffle(keys)
        shuffled = {k: m[k] for k in keys}
        if "gm_history" in m:
            shuffled["gm_history"] = rng.sample(m["gm_history"], len(m["gm_history"]))
        assert SCORE("OTHER", sic, "", shuffled, **kw)["score"] == pytest.approx(r["score"], abs=1e-5), m
        unit = 10 ** rng.uniform(-3, 3.2)
        scaled = SCORE("X", sic, "", {k: v * unit if k in MONEY_KEYS else v for k, v in m.items()}, **kw)
        assert scaled["score"] == pytest.approx(r["score"], abs=2e-5) and scaled["flags"] == r["flags"], (unit, sic, m)
        assert SCORE("X", sic, "", m, **{**kw, "freshness": 1.0})["score"] >= r["score"] - 1e-9
        if kw["tier1_eligible"] and kw["lead_confidence"] is not None:
            better = SCORE("X", sic, "", m, **{**kw, "lead_confidence": kw["lead_confidence"] + 0.2})
            assert better["score"] >= r["score"] - 1e-6, (sic, kw, m)


JUNK = (None, 0, 0.0, -0.0, 1, -1, 1e-300, 1e300, -1e300, float("nan"), float("inf"), -float("inf"), "x", "1", True, False,
        [], {}, -0.9, -1.0, -1.5)
JUNK_KEYS = sorted(MONEY_KEYS) + (
    "revenue_yoy_prev gross_margin gross_margin_change shares_yoy capex_to_revenue fcf_margin ar_yoy inventory_yoy rpo_yoy "
    "prepayment_yoy dso_days assets_yoy gm_history flags ma_flag ni_basis disclosure_regime sbc_to_revenue yoy_base_ratio "
    "roe roic operating_leverage interest_coverage capital_ratio revenue_yoy").split()


def check_score_survives_junk(rng, n):
    """No combination of nulls, NaN, infinities, wrong types or absurd magnitudes makes the scorer throw or leave
    [0, 100). One exception, not reachable from filings: a growth rate near 1e15 or more."""
    for _ in range(n):
        m = random_company(rng)
        for key in rng.sample(JUNK_KEYS, rng.randint(1, 6)):
            m[key] = rng.choice(JUNK)
            if "yoy" in key and isinstance(m[key], float) and 1e12 < abs(m[key]) < math.inf:
                m[key] = math.copysign(1e12, m[key])  # near 1e15 a ramp's two ends round to one number: division by zero
        r = SCORE("X", rng.choice(SICS), "", m, lead_confidence=rng.choice([None, 0.3, float("nan"), "x", -2, 5, True]),
                  freshness=rng.choice([1.0, None, "x", 2, -1, float("nan"), 0.5]))
        assert math.isfinite(r["score"]) and 0 <= r["score"] < 100, m


# +1: a higher value may never lower the score, -1: may never raise it. Only metrics where that is the stated design.
MONOTONE = {
    "inventory_yoy": -1, "ar_yoy": -1, "dso_days": -1, "shares_yoy": -1, "goodwill_delta": -1, "intangibles_ex_gw_delta": -1,
    "sbc_ttm": -1, "interest_expense": -1, "ev_usd": -1, "revenue_ttm_2y_ago": -1,
    "rpo_yoy": 1, "prepayment_yoy": 1, "contract_liabilities": 1, "roic": 1, "cfo_to_ni": 1, "ebitda_ttm": 1, "gp_run_usd": 1,
}


def check_score_monotone(rng, n):
    for _ in range(n):
        m, sic = random_company(rng), rng.choice(SICS)
        lead = rng.choice([None, rng.uniform(-1, 1)])
        base = SCORE("X", sic, "", m, lead_confidence=lead)["score"]
        for key in rng.sample(sorted(MONOTONE), 6):
            if m.get(key) is None:
                continue
            step = abs(m[key]) * rng.choice([0.02, 0.2, 1]) + (0 if key in MONEY_KEYS else 0.02)
            moved = SCORE("X", sic, "", {**m, key: m[key] + step}, lead_confidence=lead)["score"]
            assert (moved - base) * MONOTONE[key] >= -1e-5, (key, m[key], step, base, moved, sic, lead, m)


# Inputs whose rules are all ramps. The others have a known step: the interest-coverage and cash-burn flags (cash, debt,
# EBIT, cash flow), the margin percentile (gross margin) and the classifier (every input of a company without a SIC code).
SMOOTH = (
    "ar_yoy assets_yoy cash_prior contract_liabilities dso_days ev_usd fcf_margin goodwill_delta gp_run_usd gross_margin_change "
    "gross_profit_prior intangibles_ex_gw_delta interest_expense inventory_yoy prepayment_yoy revenue_prior revenue_ttm_2y_ago "
    "revenue_ttm_prior revenue_yoy revenue_yoy_prev roic rpo_yoy total_assets").split()


def largest_jump(f, low, high, grid=24):
    """Bisects the steepest of `grid` intervals: a ramp shrinks to nothing, a step keeps its height."""
    xs = [low + (high - low) * i / grid for i in range(grid + 1)]
    ys = [f(x) for x in xs]
    i = max(range(grid), key=lambda i: abs(ys[i + 1] - ys[i]))
    a, b, at_a, at_b = xs[i], xs[i + 1], ys[i], ys[i + 1]
    for _ in range(30):
        if abs(at_b - at_a) < 0.05:
            return 0
        middle = (a + b) / 2
        at_middle = f(middle)
        if abs(at_middle - at_a) >= abs(at_b - at_middle):
            b, at_b = middle, at_middle
        else:
            a, at_a = middle, at_middle
    return abs(at_b - at_a)


def check_score_has_no_cliffs(rng, n):
    for _ in range(n):
        m, sic = random_company(rng), rng.choice(SICS[:-1])
        key = rng.choice([k for k in SMOOTH if m.get(k) is not None])
        low, high = (0, 150) if key == "dso_days" else (m[key] * 0.3, m[key] * 2) if key in MONEY_KEYS else (m[key] - 0.4, m[key] + 0.4)
        if key == "revenue_yoy":
            low = max(low, -0.89)  # at -90% the M&A rule stops deriving last year's revenue: a step of up to 5 points
        jump = largest_jump(lambda x: SCORE("X", sic, "", {**m, key: x})["score"], low, high)
        assert not jump, (key, jump, sic, m)


def check_organic_and_payback(rng, n):
    """The M&A haircut only lowers growth, its multiplier stays in [0.65, 1]; the payback damper stays in [floor, 1],
    falls with EV and rises with gross profit."""
    cfg = sa.load_config()["precision_v5"]["valuation"]
    for _ in range(n):
        m = random_company(rng)
        growth, mult, _flags = sa.organic_growth_haircut(m)
        assert 0.65 - 1e-12 <= mult <= 1 and -1 < growth <= m["revenue_yoy"] + 1e-9, m
        q = {"ev_usd": 10 ** rng.uniform(6, 12), "gp_run_usd": 10 ** rng.uniform(6, 11),
             "revenue_yoy_prev": rng.choice([None, rng.uniform(-1.5, 2)])}
        g = rng.uniform(-0.5, 3)
        p = sa.valuation_payback_multiplier(q, g, cfg)[0]
        assert cfg["p_floor"] <= p <= 1
        assert sa.valuation_payback_multiplier({**q, "ev_usd": q["ev_usd"] * 1.3}, g, cfg)[0] <= p + 1e-12
        assert sa.valuation_payback_multiplier({**q, "gp_run_usd": q["gp_run_usd"] * 1.3}, g, cfg)[0] >= p - 1e-12


def test_score_bounds_and_symmetries():
    check_score_bounds_and_symmetries(random.Random(19501), 400)


def test_score_survives_junk():
    check_score_survives_junk(random.Random(19502), 600)


def test_score_monotone():
    check_score_monotone(random.Random(19503), 500)


def test_score_has_no_cliffs():
    check_score_has_no_cliffs(random.Random(19519), 250)


def test_organic_and_payback():
    check_organic_and_payback(random.Random(19504), 1500)


HOT_HARDWARE = {
    "revenue_yoy": 0.5, "revenue_yoy_prev": 0.3, "gross_margin": 0.6, "revenue_ttm": 1e9, "net_income": 1e7, "cfo": 9e7,
    "total_assets": 1e9, "fcf_margin": 0.2, "rpo_yoy": 0.5,
}


def test_resonance_bonus_is_the_quarter_power_of_the_weakest_link():
    """T100 on the shipped scorer: base minus the weighted kernels is 25% of the headroom times the product to the 1/4."""
    weights = sa.load_config()["precision_v5"]["core_weights"]
    kernels_only = lambda r: sum(w * r["kernels"][k] for k, w in weights.items())
    share = lambda **o: ((r := SCORE("X", "3674", "", {**HOT_HARDWARE, **o}))["base"] - kernels_only(r)) / (1 - kernels_only(r))
    full = share()
    assert 0.05 < full <= 0.25
    for fcf in (0.001, 0.01, 0.05, 0.1):
        assert share(fcf_margin=fcf) / full == pytest.approx((fcf / 0.2) ** 0.25, rel=1e-4)
    for off in ({"fcf_margin": 0.0}, {"rpo_yoy": 0.0}, {"gross_margin": 0.2}, {"revenue_yoy_prev": 0.5}):
        assert share(**off) == pytest.approx(0, abs=3e-6), off


def test_hardware_cycle_exemption_needs_acceleration_and_cash():
    """T93 on the shipped scorer: at a margin peak with stock building up, only accelerating cash-backed hardware is spared."""
    peak = {**HOT_HARDWARE, "gm_history": [0.3, 0.4, 0.5, 0.55], "inventory_yoy": 2.0}
    cycle_of = lambda sic="3674", **o: SCORE("X", sic, "", {**peak, **o})["dampers"]["cycle"]
    assert cycle_of() == 1.0
    assert cycle_of(revenue_yoy_prev=0.5) < 1 and cycle_of(net_income=2e8) < 1 and cycle_of("1311") < 1
    values = [cycle_of(revenue_yoy_prev=0.5 - a / 1000) for a in range(40, 111, 5)]
    assert values == sorted(values) and values[0] < 1 == values[-1]
    assert max(b - a for a, b in zip(values, values[1:])) < 0.25 * (1 - values[0])


# --------------------------------------------------------------------------------------------------------------------
# dilution gates, lead graph, one seat per issuer
# --------------------------------------------------------------------------------------------------------------------
SEVERITY = {"NONE": 0, "MATERIAL_OVERHANG": 1, "STRUCTURAL_DISQUALIFIER": 2, "DESTROYED": 3}


def check_dilution_gates(rng, n):
    """More dilution, a larger ATM or more ATM sales never improve the verdict; severity and gate agree; the owner's
    limits (ATM 50% of market cap, dilution 45% without exception) always block."""
    cfg, limits = dp.load_config(), gu.load_thresholds()
    for _ in range(n):
        m = {
            "shares_yoy": rng.choice([None, rng.uniform(-0.1, 0.6)]), "gross_margin_change": rng.choice([None, rng.uniform(-0.2, 0.2)]),
            "gross_margin": rng.random(), "revenue_yoy": rng.choice([0.2, rng.uniform(0, 2)]), "stale": False,
            "flags": rng.choice([[], ["FCF_POSITIVE_CONFIRMED"]]),
        }
        atm, sold = rng.choice([None, rng.uniform(0, 80)]), rng.choice([None, rng.uniform(0, 40)])
        kw = {"b5_12m": rng.randint(0, 3)}
        has_atm = rng.random() < 0.5
        judge = lambda mm=m, a=atm, s=sold: dp.equity_capture_severity(mm, a, has_atm, limits, cfg, atm_q_sales_pct=s, **kw)[0]
        now = judge()
        if atm is not None:
            assert SEVERITY[judge(a=atm + rng.uniform(0, 30))] >= SEVERITY[now], (m, atm, sold)
        if sold is not None:
            assert SEVERITY[judge(s=sold + rng.uniform(0, 20))] >= SEVERITY[now], (m, atm, sold)
        if m["shares_yoy"] is not None:
            assert SEVERITY[judge(mm={**m, "shares_yoy": m["shares_yoy"] + rng.uniform(0, 0.3)})] >= SEVERITY[now], (m, atm, sold)
        gate = dp.gate_reason(m, False, None, {"price_ok": True, "dv_ok": True}, atm, limits, cfg, None, eq_severity=now, atm_q_sales_pct=sold)
        assert (now in ("DESTROYED", "STRUCTURAL_DISQUALIFIER")) == (gate is not None), (m, atm, sold, now, gate)
        assert gate or not ((m["shares_yoy"] or 0) >= 0.45 or (atm or 0) >= 50)


def test_dilution_gates():
    check_dilution_gates(random.Random(19505), 4000)


def check_lead_graph(rng, n):
    """Confidence in [-1, 1]; ignores dates after the as-of day; does not depend on link order; odd in the signal sign;
    raising one signal lowers nobody."""
    names, asof = "ABCDEFGHIJ", "2026-12-11"
    for _ in range(n):
        links = [
            {"upstream": rng.choice(names), "downstream": rng.choice(names), "weight": rng.choice([0.6, 1, 0, 1.2, rng.random()]),
             "lead_days": rng.choice([10, 15, 30, 60, 90, 95, rng.uniform(15, 90)])} for _ in range(rng.randint(1, 25))]
        links = list({(x["upstream"], x["downstream"]): x for x in links}.values())
        graph = sa.SupplyChainLeadGraph(links)
        assert all(0 < x["weight"] <= 1 and x["upstream"] != x["downstream"] for x in graph.links)
        signals = {
            u: [((AS_OF - timedelta(rng.randint(0, 200))).isoformat(), rng.uniform(-2, 2)) for _ in range(rng.randint(1, 3))]
            for u in names if rng.random() < 0.6}
        lead = lambda g=graph, s=signals: {k: v["lead_confidence"] for k, v in g.propagate(s, asof).items()}
        now = lead()
        assert all(-1 <= v <= 1 for v in now.values())
        assert lead(s={u: [*v, ("2026-12-12", 1.0), ("2027-01-05", -1.0)] for u, v in signals.items()}) == now
        rng.shuffle(links)
        assert lead(sa.SupplyChainLeadGraph(links)) == pytest.approx(now, abs=2e-6)
        assert lead(s={u: [(d, -x) for d, x in v] for u, v in signals.items()}) == pytest.approx({k: -v for k, v in now.items()}, abs=2e-6)
        for up in list(signals)[:1]:
            raised = lead(s={u: [(d, x + 0.5 if u == up else x) for d, x in v] for u, v in signals.items()})
            assert all(raised[k] >= now[k] - 2e-6 for k in now), (links, signals, up)


def test_lead_graph():
    check_lead_graph(random.Random(19506), 300)


LISTING_NAMES = ("Acme Semiconductor Inc", "Acme Semiconductor AG", "Beta Holdings Ltd", "Gamma Corp", "Delta First Bank",
                 "ASML Holding N.V.", "Epsilon ADR", "Zeta Class A", "Zeta Class B")
LISTING_MARKETS = (("US", "", "USD"), ("DE", ".DE", "EUR"), ("JP", ".T", "JPY"), ("HK", ".HK", "HKD"), ("CN", ".SS", "CNY"),
                   ("SE", ".ST", "SEK"), ("NL", ".AS", "EUR"))


def random_listings(rng):
    """Listings as the pool builds them: rows of one CIK carry that issuer's figures, and no row has an ISIN."""
    out, issuers, revenues = {}, {}, [10 ** rng.uniform(8.5, 10.5) for _ in range(4)]
    for _ in range(rng.randint(2, 14)):
        market, suffix, ccy = rng.choice(LISTING_MARKETS)
        symbol = rng.choice(["ACME", "ASML", "ZETA", "BETA", "GAM"]) + rng.choice(["", "", "-A", "-B"]) + suffix
        eligible = rng.random() < 0.7
        out[symbol] = {
            "symbol": symbol, "market": market, "currency": ccy, "name": rng.choice(LISTING_NAMES), "flags": [],
            "cik": rng.choice([1, 2, 3, 4, 937966]) if market == "US" else None, "eligible": eligible,
            "ready": rng.random() < 0.9, "exit_reason": None if eligible else rng.choice(["ILLIQUID", "DILUTION_BLOCK", "REVENUE_TTM_BELOW_MIN"]),
            "revenue_ttm_usd": rng.choice(revenues) * rng.choice([1, 1, 1.003, 1.015]), "yoy": rng.choice([0.3, 0.3, 0.301, 0.8]),
            "gross_margin": rng.choice([0.4, 0.4, 0.402, 0.42, None]), "quarter": rng.choice(["2026-09-30", "2026-09-30", "2026-10-03"]),
            "score": rng.choice([80.0, 80.0, 70 + rng.random()]), "liquidity": {"dv": rng.choice([1e6, 5e8, 5e8, None])}}
        if cik := out[symbol]["cik"]:
            out[symbol].update(issuers.setdefault(cik, {k: out[symbol][k] for k in ("revenue_ttm_usd", "yoy", "gross_margin", "quarter")}))
    return out


def seats_taken_twice(rows):
    ciks = collections.Counter(r["cik"] for r in dp.dedupe_listings(copy.deepcopy(rows)).values() if r["eligible"] and r["cik"])
    return [cik for cik, count in ciks.items() if count > 1]


def check_dedupe_listings(rng, n):
    """Order independent, never revives an ineligible row, one seat per CIK among US rows, and a duplicate always points
    at a row that is itself still shown somewhere."""
    for _ in range(n):
        rows = random_listings(rng)
        out = dp.dedupe_listings(copy.deepcopy(rows))
        keys = rng.sample(list(rows), len(rows))
        assert dp.dedupe_listings({k: copy.deepcopy(rows[k]) for k in keys}) == out, rows
        assert not any(out[k]["eligible"] and not rows[k]["eligible"] for k in rows)
        assert not seats_taken_twice({k: r for k, r in rows.items() if r["market"] == "US"}), rows
        for r in out.values():
            if r.get("duplicate_of"):
                winner = out[r["duplicate_of"]]
                assert winner["eligible"] or winner["exit_reason"] in dp.RADAR_EXITS, rows


def test_dedupe_listings():
    check_dedupe_listings(random.Random(19507), 300)


def test_one_seat_per_cik_beside_a_foreign_lookalike():
    """The German winner takes the Hong Kong row, which alone links it to the two US share classes of another issuer."""
    row = lambda symbol, market, name, cik, margin, score, **o: {
        "symbol": symbol, "market": market, "currency": {"US": "USD", "DE": "EUR", "HK": "HKD"}[market], "name": name, "flags": [], "cik": cik,
        "eligible": True, "ready": True, "exit_reason": None, "revenue_ttm_usd": 654e6, "yoy": 0.3, "gross_margin": margin,
        "quarter": "2026-09-30", "score": score, "liquidity": {"dv": 5e8}, **o}
    rows = [
        row("ZETA", "US", "Zeta Class A", 7, 0.400, 70.0), row("ZETB", "US", "Epsilon Inc", 7, 0.400, 69.0),
        row("BETA.DE", "DE", "Beta Holdings", None, 0.408, 80.0, liquidity={"dv": 9e8}),
        row("ACME.HK", "HK", "Delta Bank", None, 0.404, 60.0, eligible=False, exit_reason="REVENUE_TTM_BELOW_MIN")]
    assert not seats_taken_twice({r["symbol"]: r for r in rows})


# --------------------------------------------------------------------------------------------------------------------
# Top20 rotation
# --------------------------------------------------------------------------------------------------------------------
def random_candidate(rng, i, flags):
    eligible = rng.random() < 0.92
    return mk_pool(
        f"S{i:03d}", round(rng.gauss(65, 10), rng.choice([0, 1, 6])), i, eligible=eligible, ready=rng.random() < 0.95,
        exit_reason=None if eligible else "GATE", flags=rng.sample(flags, rng.choice([0, 0, 0, 1, 2, 3])),
        archetype=rng.choice([*sa.ARCHETYPES, None, HARDWARE, HARDWARE]), sic_group=rng.choice(["35", "36", "28", "73", None, "13"]))


def check_rotation(rng, n):
    """Many days of the real daily step: caps on changes per day and week hold, no ineligible name keeps or gets a seat,
    no name that is not ready enters, the day's result does not depend on candidate order, and frozen inputs settle."""
    cfg = dp.load_config()
    rot, flags, seats = cfg["rotation"], cfg["portfolio"]["early_erosion_fast_exit_flags"], cfg["size"]["top_n"] + cfg["size"]["buffer"]
    for _ in range(n):
        cand = {x["symbol"]: x for x in (random_candidate(rng, i, flags) for i in range(rng.randint(5, 90)))}
        prev, changes = None, []
        for day in range(1, 11):
            iso, recent = f"2026-12-{day:02d}", sum(changes[-4:])
            before = copy.deepcopy((prev, cand))
            now = dp.advance(prev, iso, cand, recent, cfg)
            assert (prev, cand) == before
            assert dp.advance(prev, iso, {k: cand[k] for k in rng.sample(list(cand), len(cand))}, recent, cfg) == now
            order = now["order"]
            assert len(order) == len(set(order)) <= seats and set(order) == set(now["sticky"])
            assert all(cand[s]["eligible"] for s in order)
            assert all(cand[s]["ready"] or (prev and s in prev["order"]) for s in order)
            # more cyclical names than the cap follow only when fewer than 20 other names exist
            if sum(cand[s]["archetype"] == CYCLICAL for s in order[:20]) <= cfg["portfolio"]["max_cyclical_top20"]:
                assert dp._diversify(order, cand, cfg) == order
            if prev:
                assert now["changes"] <= rot["max_changes_per_day"] and recent + now["changes"] <= rot["max_changes_per_week"]
                came, left = set(order) - set(prev["order"]), set(prev["order"]) - set(order)
                assert set(now["entered"]) == came and set(now["exited"]) == left
            changes.append(now["changes"])
            prev = now
            for s in list(cand):
                if rng.random() < 0.3:
                    cand[s] = {**cand[s], "score": max(0, cand[s]["score"] + rng.gauss(0, 2))}
                if rng.random() < 0.03:
                    up = not cand[s]["eligible"]
                    cand[s] = {**cand[s], "eligible": up, "exit_reason": None if up else "GATE"}
        seen = []
        for day in range(1, 29):
            prev = dp.advance(prev, f"2027-01-{day:02d}", cand, sum(changes[-4:]), cfg)
            changes.append(prev["changes"])
            seen.append((prev["order"], prev["sticky"]))
        assert seen[-1] == seen[-2] == seen[-3], "frozen inputs never settle"


def test_rotation():
    check_rotation(random.Random(19508), 25)


def test_only_real_changes_are_reported():
    """S29 has two erosion flags. NEW may take its seat at once; FLAGGED may not (one flag of its own) but has outscored the
    weakest seat long enough, so it takes the seat from NEW in the same step. One seat changed hands, NEW was never shown."""
    cfg = dp.load_config()
    flags = cfg["portfolio"]["early_erosion_fast_exit_flags"][:2]
    row = lambda symbol, score, cik, **o: mk_pool(symbol, score, cik, archetype=None, sic_group=None, **o)
    held = {f"S{i:02d}": row(f"S{i:02d}", 90 - i, i) for i in range(30)}
    first = dp.advance(None, "2026-12-01", held, 0, cfg)
    today = {**held, "S29": row("S29", 61, 29, flags=flags), "NEW": row("NEW", 61.5, 40), "FLAGGED": row("FLAGGED", 65, 41, flags=flags[:1])}
    now = dp.advance({**first, "streak": {"FLAGGED": 9}}, "2026-12-02", today, 0, cfg)
    assert set(now["order"]) - set(first["order"]) == {"FLAGGED"}
    assert (list(now["entered"]), list(now["exited"]), now["changes"]) == (["FLAGGED"], ["S29"], 1)


def test_portfolio_caps():
    """Archetype cap, cyclical cap, the score gap that overrides them, and the weekly change cap, on the shipped config."""
    cfg = dp.load_config()
    pf = cfg["portfolio"]

    def top20(archetypes, score):
        rows = {f"S{i:02d}": mk_pool(f"S{i:02d}", score(i), i, archetype=a, sic_group=None) for i, a in enumerate(archetypes)}
        return [rows[s]["archetype"] for s in dp._diversify(list(rows), rows, cfg)[:20]]

    close, far = lambda i: 90 - i * 0.01, lambda i: 90 - i * 0.01 if i < 20 else 90 - pf["diversify_max_score_gap"] - 6
    assert top20([HARDWARE] * 20 + [None] * 20, close).count(HARDWARE) == pf["max_archetype_top20"] < 20
    assert top20([HARDWARE] * 20 + [None] * 20, far).count(HARDWARE) == 20
    assert top20([CYCLICAL] * 9 + [None] * 31, close).count(CYCLICAL) == pf["max_cyclical_top20"] < 9
    rows = {f"S{i:02d}": mk_pool(f"S{i:02d}", 90 - i, i, archetype=None, sic_group=None) for i in range(30)}
    first = dp.advance(None, "2026-12-01", rows, 0, cfg)
    changed = {**rows, "S00": {**rows["S00"], "eligible": False}, "S40": mk_pool("S40", 70, 40, archetype=None, sic_group=None)}
    week = cfg["rotation"]["max_changes_per_week"]
    assert [dp.advance(first, "2026-12-02", changed, used, cfg)["changes"] for used in (0, week - 1, week)] == [1, 1, 0]


# --------------------------------------------------------------------------------------------------------------------
# SEC quarters
# --------------------------------------------------------------------------------------------------------------------
QUARTER_ENDS = ["2024-09-30", *ENDS8]


def random_filings(rng):
    """Eight true quarters reported the way companies do: 10-Q quarter and/or year-to-date, 10-K full year only."""
    ends = [date.fromisoformat(e) for e in QUARTER_ENDS]
    truth = [round(1e8 * (1 + 0.1 * i) * rng.uniform(0.9, 1.1)) for i in range(8)]
    rows = []
    for i in range(8):
        start, end, fiscal = ends[i] + timedelta(1), ends[i + 1], i % 4
        filed = min(end + timedelta(rng.randint(25, 45)), AS_OF)
        year_start, to_date = ends[i - fiscal] + timedelta(1), sum(truth[i - fiscal:i + 1])
        row = lambda s, v, form: {"start": str(s), "end": str(end), "val": v, "filed": str(filed), "form": form, "accn": f"{i:010d}-26-000001"}
        if fiscal == 3:
            rows.append(row(year_start, to_date, "10-K"))
        else:
            if fiscal == 0 or rng.random() < 0.8:
                rows.append(row(start, truth[i], "10-Q"))
            if fiscal:
                rows.append(row(year_start, to_date, "10-Q"))
        if i >= 4 and fiscal != 3 and rng.random() < 0.7:
            rows.append({**row(ends[i - 4] + timedelta(1), truth[i - 4], "10-Q"), "end": str(ends[i - 3])})
    return rows, truth


def check_sec_quarters(rng, n, monkeypatch):
    """TTM revenue is the sum of the last four true quarters and the year-on-year rate is the true one, whatever mix of
    quarter, year-to-date and annual rows was filed; row order, duplicates and the unit do not matter; a row filed after
    the as-of day changes nothing."""
    monkeypatch.setattr(b33, "utcnow", lambda: datetime(2026, 12, 11, tzinfo=timezone.utc))
    facts = lambda rows: {"cik": 1, "facts": {"us-gaap": {"Revenues": {"units": {"USD": rows}}}}}
    for _ in range(n):
        rows, truth = random_filings(rng)
        yoy = truth[7] / truth[3] - 1
        got = gu.facts_metrics_bundle(facts(rows), 1, AS_OF)[0]
        assert got["revenue_ttm"] == pytest.approx(sum(truth[4:]), abs=1) and got["revenue_yoy"] == pytest.approx(yoy, abs=1e-6), rows
        mixed = rng.sample(rows, len(rows)) + copy.deepcopy(rows)
        assert gu.facts_metrics_bundle(facts(mixed), 1, AS_OF)[0] == got, rows
        late = {"start": "2026-10-01", "end": "2026-12-31", "val": 9e11, "filed": str(AS_OF + timedelta(1)), "form": "10-Q"}
        restated = {**rows[-1], "val": 7e11, "filed": str(AS_OF + timedelta(rng.randint(1, 90)))}
        assert gu.facts_metrics_bundle(facts([*rows, late, restated]), 1, AS_OF)[0] == got, rows
        core = b33.derive_quarterly_revenue(facts(rows), "a" * 64, report_day=AS_OF)
        assert b33.derive_quarterly_revenue(facts(rng.sample(rows, len(rows))), "a" * 64, report_day=AS_OF) == core
        if core["status"] == "OK":
            trend, by_end = core["revenue_trend_basis"], dict(zip(QUARTER_ENDS[1:], truth))
            assert all(q["revenue"] == pytest.approx(by_end[q["end"]], abs=1e-3) for q in trend["revenue_quarters"]), rows
            assert trend["yoy"] == pytest.approx(yoy, abs=1e-6)
            scaled = b33.derive_quarterly_revenue(facts([{**r, "val": r["val"] * 1000} for r in rows]), "a" * 64, report_day=AS_OF)
            assert scaled["revenue_trend_basis"]["yoy"] == pytest.approx(trend["yoy"], abs=1e-9)


def test_sec_quarters(monkeypatch):
    check_sec_quarters(random.Random(19509), 120, monkeypatch)


def check_yahoo_ttm(rng, n):
    """A non-SEC TTM exists only for four quarters that are 75 to 110 days apart, and is then their exact sum."""
    for _ in range(n):
        end, revenue, income = rng.randint(0, 100), [], []
        for _ in range(rng.randint(3, 9)):
            iso = str(date(2024, 1, 1) + timedelta(end))
            revenue.append((iso, rng.uniform(1, 9)))
            if rng.random() < 0.9:
                income.append((iso, rng.uniform(1, 9)))
            end += rng.choice([90, 91, 92, 91, 91, 30, 182])
        series = {k: [{"asOfDate": d, "reportedValue": {"raw": v}} for d, v in rows]
                  for k, rows in (("quarterlyTotalRevenue", revenue), ("quarterlyNetIncome", income))}
        got = gu._ttm(series, "quarterlyNetIncome")
        last = [date.fromisoformat(d) for d, _ in revenue[-4:]]
        values = dict(income)
        disjoint = len(last) == 4 and all(75 <= (b - a).days <= 110 for a, b in zip(last, last[1:]))
        if disjoint and all(str(d) in values for d in last):
            assert got == (pytest.approx(sum(values[str(d)] for d in last)), str(last[-1]))
        else:
            assert got is None


def test_yahoo_ttm():
    check_yahoo_ttm(random.Random(19510), 1500)


# --------------------------------------------------------------------------------------------------------------------
# point-in-time store
# --------------------------------------------------------------------------------------------------------------------
DAY0 = date(2023, 1, 1)
iso = lambda n: (DAY0 + timedelta(n)).isoformat()


def check_pit_rows(rng, n):
    """pit_rows equals its definition (best tier, then latest filing visible that day), never stores filed < end, and
    deleting everything from the future changes nothing."""
    for _ in range(n):
        conn, rows = gu.connect(), []
        for _ in range(rng.randint(1, 40)):
            end = rng.randint(0, 600)
            filed = max(0, end + rng.randint(-20, 120))
            seen = rng.choice(["", f"{iso(max(0, filed + rng.randint(-10, 60)))}T0{rng.randint(0, 9)}:00:00Z"])
            rows.append({"symbol": rng.choice("AB"), "metric": rng.choice("mn"), "period_end": iso(end // 90 * 90), "filed_date": iso(filed),
                         "observed_at_utc": seen, "value": rng.random(), "ccy": "USD", "tier": rng.choice([None, 1, 2, 3]), "source_id": rng.choice("xy")})
        gu.upsert_fundamentals(conn, rows)
        assert conn.execute("SELECT COUNT(*) FROM fundamentals_pit WHERE filed_date < period_end").fetchone() == (0,)
        asof = iso(rng.randint(100, 800))
        got = gu.pit_rows(conn, asof)
        stored = conn.execute("SELECT symbol,metric,period_end,value,ccy,tier,filed_date,observed_at_utc,source_id FROM fundamentals_pit").fetchall()
        best = {}
        for r in sorted((r for r in stored if r[6] <= asof and r[2] <= asof and r[7] <= asof + "T23:59:59Z"), key=lambda r: r[6:]):
            tier = lambda x: 99 if x[5] is None else x[5]
            old = best.get(r[:3])
            if old is None or tier(r) < tier(old) or (tier(r) == tier(old) and r[6:8] > old[6:8]):
                best[r[:3]] = r
        assert sorted(got) == sorted(r[:6] for r in best.values()), (asof, stored)
        assert gu.pit_rows(conn, asof, ["A"]) == [r for r in got if r[0] == "A"]
        conn.execute("DELETE FROM fundamentals_pit WHERE filed_date > ? OR period_end > ? OR observed_at_utc > ?", (asof, asof, asof + "T23:59:59Z"))
        assert gu.pit_rows(conn, asof) == got
        gu.close_safely(conn)


def check_last_bars_and_fx(rng, n):
    """The skip-scan for the latest bars equals brute force, and no FX average or spot rate uses a later day."""
    for _ in range(n):
        conn = gu.connect()
        rows = [(s, iso(d), None, None, None, rng.random() + 1, rng.random() + 1, rng.random(), "USD")
                for s in "ABCD" for d in rng.sample(range(200), rng.randint(0, 60))]
        conn.executemany("INSERT INTO prices_daily VALUES(?,?,?,?,?,?,?,?,?)", rows)
        asof, low, count, want = iso(rng.randint(0, 220)), iso(rng.randint(0, 200)), rng.randint(1, 25), {}
        for r in sorted(rows):
            if low <= r[1] <= asof:
                want.setdefault(r[0], []).append((r[0], r[1], *r[5:]))
        want = {k: v[-count:] for k, v in want.items()}
        assert gu._last_bars(conn, asof, low, count) == want
        assert gu._last_bars(conn, asof, low, count, ["A", "C"]) == {k: v for k, v in want.items() if k in "AC"}
        rates = {iso(d): 1 + rng.random() for d in rng.sample(range(900), rng.randint(1, 700))}
        gu.upsert_fx_daily(conn, [{"ccy": "EUR", "rate_date": d, "usd_per_unit": v, "source_id": "z"} for d, v in rates.items()])
        day, start = rng.randint(300, 900), rng.randint(0, 400)
        end = rng.randint(start, 900)
        ask = lambda: (gu.flow_avg_fx_usd(conn, "EUR", iso(start), iso(end), iso(day)), gu.spot_fx_usd(conn, "EUR", iso(day)))
        average, _spot = now = ask()
        window = [v for d, v in rates.items() if iso(start) <= d <= iso(min(end, day))]
        if average[1] == "FX_PERIOD_AVERAGE":
            assert average[0] == pytest.approx(sum(window) / len(window))
        conn.execute("DELETE FROM fx_daily WHERE rate_date > ?", (iso(day),))
        assert ask() == now
        gu.close_safely(conn)


def check_yahoo_lag_filter(rng, n):
    """A Yahoo row without a filing date is visible 60 (quarter) or 90 (annual, trailing) days after its period end, or
    once the collector had fetched it on or before the as-of day."""
    for _ in range(n):
        series = {k: [{"asOfDate": iso(rng.randint(0, 600)), "reportedValue": {"raw": 1.0}} for _ in range(5)]
                  for k in ("quarterlyTotalRevenue", "annualTotalRevenue", "trailingTotalRevenue")}
        asof, fetched = iso(rng.randint(100, 700)), rng.choice([None, iso(rng.randint(0, 800))])
        out = gu._pit_lag_filter(series, asof, fetched)
        for key, rows in series.items():
            lag = 60 if key.startswith("quarterly") else 90
            public = lambda d: str(date.fromisoformat(d) + timedelta(lag)) <= asof or bool(fetched and fetched <= asof and d < fetched)
            assert out[key] == [r for r in rows if public(r["asOfDate"])], (asof, fetched, rows)


def test_pit_rows():
    check_pit_rows(random.Random(19511), 120)


def test_last_bars_and_fx():
    check_last_bars_and_fx(random.Random(19512), 120)


def test_yahoo_lag_filter():
    check_yahoo_lag_filter(random.Random(19513), 800)


def check_fx_deflation(rng, n):
    """T57 on the shipped function: a currency loss (log) up to 20% leaves growth alone, from 40% on growth is measured in
    dollars, between the two it moves without a step, and a larger loss never raises growth."""
    today = AS_OF.toordinal()
    for _ in range(n):
        growth, span = rng.uniform(-0.6, 9), rng.randint(300, 400)
        deflated = lambda loss: gu.deflate_fx_growth(growth, AS_OF, span, lambda day: 3.0 if day < today else 3.0 * math.exp(-loss))
        dollars = lambda loss: (1 + growth) * math.exp(-loss) - 1
        small, large, middle = rng.uniform(-1, 0.2), rng.uniform(0.4, 3), rng.uniform(0.2, 0.4)
        assert deflated(small) == growth and deflated(large) == pytest.approx(dollars(large))
        assert dollars(middle) - 1e-9 <= deflated(middle) <= growth
        assert deflated(middle + 0.001) <= deflated(middle)
        for edge in (0.2, 0.4):
            assert deflated(edge + 1e-9) == pytest.approx(deflated(edge - 1e-9), abs=1e-6)


def test_fx_deflation():
    check_fx_deflation(random.Random(19520), 1000)


def test_currency_subunits():
    """One hundred pence, cents or agorot are exactly one main unit, everywhere a raw quote currency is read."""
    fx = {"GBP": 1.3, "ZAR": 0.055, "ILS": 0.27, "EUR": 1.1}
    for minor, main in (("GBp", "GBP"), ("GBX", "GBP"), ("GBx", "GBP"), ("ZAc", "ZAR"), ("ZAC", "ZAR"), ("ILA", "ILS")):
        assert gu.fx_usd(minor, fx) * 100 == pytest.approx(gu.fx_usd(main, fx))
        assert gu._norm_ccy(minor) == (main, 0.01) and bps.SUBUNIT_CCY[bps.normalize_quote_currency(minor)] == main
    assert gu.fx_usd("USD", {}) == 1.0 and gu.fx_usd("", fx) is gu.fx_usd("XXX", fx) is gu.fx_usd(None, fx) is None


# --------------------------------------------------------------------------------------------------------------------
# split adjustment and the evaluation cache
# --------------------------------------------------------------------------------------------------------------------
SPLITS = ((2, 1), (3, 2), (4, 1), (10, 1), (1, 10), (1, 5), (11, 10), (5, 4), (1, 2))


def check_split_rebase(rng, n):
    """Stored bars rebased with a new window equal a full refetch: close and volume within 1%, adjusted close within the
    coded 2% tolerance (1/0.98). Otherwise _rebase asks for the full refetch."""
    day = lambda i: 20230000 + 100 * (1 + i // 28) + 1 + i % 28
    kept = 0
    for _ in range(n):
        splits = [(d, *rng.choice(SPLITS)) for d in sorted(rng.sample(range(5, 60), rng.randint(0, 2)))]
        dividends = {d: rng.uniform(0.002, 0.05) for d in rng.sample(range(1, 60), rng.randint(0, 3))}
        prices = [rng.uniform(5, 200)]
        for i in range(1, 60):
            factor = next((new / old for d, new, old in splits if d == i), 1.0)
            prices.append(prices[-1] / factor * math.exp(rng.gauss(0, 0.02)))
        volumes = [rng.randint(10 ** 6, 10 ** 7) for _ in range(60)]

        def yahoo(upto):
            out = []
            for i in range(upto + 1):
                factor = math.prod(new / old for d, new, old in splits if i < d <= upto)
                paid = math.prod(1 - q for d, q in dividends.items() if i < d <= upto)
                close = prices[i] / factor
                out.append([day(i), close, close * paid, int(round(volumes[i] * factor)), close * 0.99, close * 1.01, close * 0.98])
            return out

        first = rng.randint(10, 58)
        last = rng.randint(first + 1, 59)
        events = lambda upto: [[day(d), float(new), float(old)] for d, new, old in splits if d <= upto]
        full, window = yahoo(last), yahoo(last)[first - 5:]
        stored = [list(b) for b in yahoo(first)]
        if bps._rebase(stored, window, [e for e in events(last) if e[0] >= window[0][0]], events(first)):
            continue
        kept += 1
        merged = {b[0]: b for b in stored} | {b[0]: b for b in window}
        for got, want in zip((merged[d] for d in sorted(merged)), full, strict=True):
            assert got[1] == pytest.approx(want[1], rel=0.01) and got[2] == pytest.approx(want[2], rel=0.0205), (splits, dividends, first, last)
            assert got[3] == pytest.approx(want[3], rel=0.01, abs=1), (splits, first, last)
    assert kept > n * 0.8


def check_merged_bars(rng, n):
    """The stored history has one bar per session in date order, the new window wins, and nothing is dated after today."""
    today = date(2026, 12, 11)
    for _ in range(n):
        bar = lambda d, source: [int((today - timedelta(d)).strftime("%Y%m%d")), 10.0 + source, 10.0, 100]
        old = [bar(d, 0) for d in sorted(rng.sample(range(1, 90), rng.randint(0, 30)), reverse=True)]
        new = [bar(d, 1) for d in sorted(rng.sample(range(0, 40), rng.randint(1, 20)), reverse=True)]
        merged = bps._c7(copy.deepcopy(old), copy.deepcopy(new), today)
        days = [b[0] for b in merged]
        assert days == sorted(set(days)) and days[-1] <= 20261211
        assert {b[0] for b in new} <= set(days) <= {b[0] for b in (*old, *new)}
        assert all(b in new for b in merged if b[0] in {x[0] for x in new})


def test_merged_bars():
    check_merged_bars(random.Random(19521), 500)


def check_industry_growth(rng, n):
    """Industry growth compares the same companies in both periods, whoever reports late or is new, and ignores order."""
    for _ in range(n):
        names = range(rng.randint(1, 12))
        frame = lambda: {c: {"val": rng.choice([0, -5.0, rng.uniform(1, 100)])} for c in names if rng.random() < 0.8}
        now, prior = frame(), frame()
        both = [c for c in names if c in now and c in prior and prior[c]["val"] > 0]
        got = industry._h(list(names), now, prior)
        assert got["matched"] == len(both) and got["ciks"] == both
        total = sum(prior[c]["val"] for c in both)
        assert got["yoy_pct"] == (pytest.approx((sum(now[c]["val"] for c in both) / total - 1) * 100, abs=0.006) if both else None)
        assert industry._h(rng.sample(list(names), len(names)), now, prior)["yoy_pct"] == pytest.approx(got["yoy_pct"], abs=0.011)


def test_industry_growth():
    check_industry_growth(random.Random(19522), 500)


def test_split_rebase():
    check_split_rebase(random.Random(19514), 400)


def write_runtime(root):
    for folder in ("config", "data/cache/universe_prices/bars", "data/cache/sec_universe", "data/cache/sec_filings", "data/cache/nonsec_fundamentals"):
        (root / folder).mkdir(parents=True, exist_ok=True)
    for name in ("bottleneck-layers-v3.json", "serenity-ticker-map-v1.json"):
        (root / "config" / name).write_text('{"layers":[],"cashtags":{}}', "utf-8")
    conn = gu.connect(root / gu.DEFAULT_REL)
    symbols, days = ("7203.T", "9901.TW", "AAA.L", "BBB.DE"), [AS_OF - timedelta(d) for d in range(0, 90)]
    ccy = {"7203.T": "JPY", "9901.TW": "TWD", "AAA.L": "GBp", "BBB.DE": "EUR"}
    gu.upsert_prices(conn, [{"symbol": s, "trade_date": str(d), "close": 3000.0, "adj_close": 3000.0, "volume": 4e6, "ccy": ccy[s]}
                            for s in symbols for d in days if d.weekday() < 5])
    gu.upsert_fx_daily(conn, [{"ccy": c, "rate_date": str(AS_OF - timedelta(3)), "usd_per_unit": v, "source_id": "t"}
                              for c, v in (("JPY", 0.0067), ("TWD", 0.031), ("GBP", 1.3), ("EUR", 1.1))])
    gu.upsert_fundamentals(conn, [
        {"symbol": s, "metric": "quarterlyTotalRevenue", "period_end": e, "filed_date": str(date.fromisoformat(e) + timedelta(40)),
         "value": 1e11 * (1 + 0.08 * i), "ccy": ccy[s].upper(), "tier": 1, "source_id": "t"}
        for s in symbols if s != "BBB.DE" for i, e in enumerate(ENDS8)])
    gu.close_safely(conn)
    write_store(root, 2e11)
    write_bars(root, 3000.0)


def bars_file(root):
    return root / "data/cache/universe_prices/bars/7203.T.json"


def write_bars(root, close):
    days = [AS_OF - timedelta(d) for d in range(60, -1, -1)]
    bars_file(root).write_text(json.dumps([[int(d.strftime("%Y%m%d")), close, close, 4e6] for d in days if d.weekday() < 5]), "utf-8")


def write_store(root, latest):
    """The Yahoo statement cache, the only source for BBB.DE; without this file the per-day result cache stays off."""
    rows = [(e, 1e11 * (1 + 0.08 * i)) for i, e in enumerate(ENDS8[:-1])] + [(ENDS8[-1], latest)]
    series = {"quarterlyTotalRevenue": [{"asOfDate": d, "currencyCode": "EUR", "reportedValue": {"raw": v}} for d, v in rows]}
    (root / "data/cache/nonsec_fundamentals/latest.json").write_text(
        json.dumps({"symbols": {"BBB.DE": series}, "fetched_at": {"BBB.DE": "2026-12-10"}}), "utf-8")


WRITES = ("price", "volume", "revenue", "fx", "new", "bars", "statements")


def mutate_store(rng, root, kind, future):
    """One random write of the kind the collectors do; `future` writes only what is not public on AS_OF."""
    symbol = rng.choice(["7203.T", "9901.TW", "AAA.L", "BBB.DE"])
    day = str(AS_OF + timedelta(rng.randint(1, 30)) if future else AS_OF - timedelta(rng.randint(0, 60)))
    if kind == "statements" and future:
        path = root / "data/cache/nonsec_fundamentals/latest.json"
        store = json.loads(path.read_text("utf-8"))
        rows = store["symbols"]["BBB.DE"]["quarterlyTotalRevenue"]
        path.write_text(json.dumps({**store, "symbols": {"BBB.DE": {"quarterlyTotalRevenue": [*rows, {**rows[0], "asOfDate": day}]}}}), "utf-8")
    elif kind == "statements":
        write_store(root, rng.uniform(1e10, 9e11))
    elif kind == "bars" and future:
        bars = json.loads(bars_file(root).read_text("utf-8"))
        close = rng.uniform(1, 9000)
        bars_file(root).write_text(json.dumps([*(b for b in bars if b[0] <= 20261211), [int(day.replace("-", "")), close, close, 4e6]]), "utf-8")
    elif kind == "bars":
        write_bars(root, rng.uniform(1, 9000))
    else:
        with closing(gu.connect(root / gu.DEFAULT_REL)) as conn:  # opened only here: opening alone changes the file's stamp
            mutate_database(rng, conn, kind, symbol, day, future)


def mutate_database(rng, conn, kind, symbol, day, future):
    if kind == "fx":
        gu.upsert_fx_daily(conn, [{"ccy": rng.choice(["JPY", "TWD", "GBP", "EUR"]), "rate_date": day, "usd_per_unit": rng.uniform(0.01, 2), "source_id": "t"}])
    elif kind == "revenue":
        gu.upsert_fundamentals(conn, [{"symbol": symbol, "metric": rng.choice(["quarterlyTotalRevenue", "quarterlyGrossProfit", "quarterlyNetIncome"]),
                                       "period_end": "2026-09-30", "filed_date": day if future or day > "2026-09-30" else "2026-11-20",
                                       "value": rng.uniform(1e10, 9e11), "ccy": "EUR", "tier": 1, "source_id": rng.choice("ab")}])
    else:
        gu.upsert_prices(conn, [{"symbol": "NEW.T" if kind == "new" else symbol, "trade_date": day, "ccy": "JPY",
                                 "close": rng.uniform(1, 9000) if kind != "volume" else 3000.0, "volume": rng.choice([0.0, 1e3, 9e6])}])


def check_cached_evaluation(rng, n, root):
    """After any write the cached evaluation equals a fresh one (so the cache key covers every stored input), and writes
    that become public later leave the as-of day's evaluation unchanged."""
    write_runtime(root)

    def evaluate(cache):
        with pytest.MonkeyPatch.context() as mp:
            if not cache:
                mp.setenv("II_FAST_CACHE_DISABLE", "1")
            inputs = dp.Inputs(root, fast_cache_dir=root.parent / "fast" if cache else None)
            try:
                assert bool(inputs.pec()) == cache
                return json.dumps(gu.evaluate_global(inputs, [AS_OF])[AS_OF], sort_keys=True, default=str)
            finally:
                inputs.close()

    now, changed = evaluate(True), 0
    assert now == evaluate(False) and json.loads(now)
    with closing(sqlite3.connect(root.parent / "fast/pit_eval_cache.sqlite")) as cache:
        assert cache.execute("SELECT COUNT(*) FROM run_memo WHERE k LIKE 'gl_day|%'").fetchone() == (1,), "the day cache is off"
    for i in range(n):
        future = i % 2 == 1  # fourteen steps cover every kind of write, public and not yet public
        mutate_store(rng, root, WRITES[i % 7], future)
        after = evaluate(True)
        assert after == evaluate(False)
        assert not future or after == now
        changed += after != now
        now = after
    assert changed


def test_cached_evaluation(tmp_path):
    check_cached_evaluation(random.Random(19515), 14, tmp_path / "V213Runtime")


# --------------------------------------------------------------------------------------------------------------------
# options
# --------------------------------------------------------------------------------------------------------------------
def symbolic(module, **replace):
    """The module's functions, same byte code, with some globals replaced: lets SymPy run the shipped formula."""
    scope = {**vars(module), **replace}
    for name, value in vars(module).items():
        if isinstance(value, types.FunctionType) and value.__globals__ is vars(module) and name not in replace:
            scope[name] = types.FunctionType(value.__code__, scope, name, value.__defaults__, value.__closure__)
            scope[name].__kwdefaults__ = value.__kwdefaults__
    return types.SimpleNamespace(**{k: v for k, v in scope.items() if k.isidentifier()})


def test_black_scholes_identities_hold_for_the_shipped_code():
    """Put-call parity, delta = dC/dS, dC/dK = -exp(-rT) N(d2) < 0 and vega > 0, proved on the shipped functions."""
    spot, strike, years, vol, rate = sp.symbols("S K T sigma r", positive=True)
    math_ = types.SimpleNamespace(log=sp.log, exp=sp.exp, sqrt=sp.sqrt, erfc=sp.erfc, isnan=lambda x: False, inf=sp.oo, pi=sp.pi)
    # the guards (finite, positive, not below zero) are the only parts SymPy cannot run; they are checked numerically below
    m = symbolic(popg, math=math_, _M=lambda x: True, _r=lambda x: True, _dt=lambda fn, *a: fn(), max=lambda a, b: a)
    call, put = m.bs_call_price(spot, strike, years, vol, rate), m.bs_put_price(spot, strike, years, vol, rate)
    delta = m.bs_call_delta(spot, strike, years, vol, rate, digits=None)
    d2 = (sp.log(spot / strike) + (rate - vol ** 2 / 2) * years) / (vol * sp.sqrt(years))
    zero = lambda e: sp.simplify(e.rewrite(sp.erf)) == 0
    assert zero(call - put - spot + strike * sp.exp(-rate * years))
    assert zero(sp.diff(call, spot) - delta)
    assert zero(sp.diff(call, strike) + sp.exp(-rate * years) * sp.erfc(-d2 / sp.sqrt(2)) / 2)
    vega = spot * sp.sqrt(years) * sp.exp(-(d2 + vol * sp.sqrt(years)) ** 2 / 2) / sp.sqrt(2 * sp.pi)
    assert vega.is_positive and zero(sp.simplify(sp.diff(call, vol) / vega) - 1)


def check_option_prices(rng, n):
    """Static bounds, monotone and convex in strike, implied volatility inverts the price, a sell limit stays inside the
    quote; zero, negative and non-finite inputs give no price."""
    for _ in range(n):
        s, t, v = rng.uniform(1, 500), rng.uniform(1, 400) / 365, rng.uniform(0.05, 2)
        k = s * rng.uniform(0.5, 1.8)
        discount = math.exp(-0.04 * t)
        call = lambda x: popg.bs_call_price(s, x, t, v)
        c, p = call(k), popg.bs_put_price(s, k, t, v)
        assert max(0, s - k * discount) - 1e-9 <= c <= s and max(0, k * discount - s) - 1e-9 <= p <= k * discount
        assert c - p == pytest.approx(s - k * discount, abs=1e-9 * s)
        assert call(k * 1.01) <= c <= call(k * 0.99) and call(k * 1.01) + call(k * 0.99) >= 2 * c - 1e-9 * s
        if min(c - max(0, s - k * discount), s - c) > 1e-4 * s:
            assert popg.implied_vol(c, s, k, t) == pytest.approx(v, rel=1e-5)
        bid = round(rng.uniform(0.01, 40), 2)
        ask = round(bid * rng.uniform(1, 3) + 0.01, 2)
        limit = bmq._sell_limit(bid, ask)
        assert bid - 1e-9 <= limit <= ask + 1e-9
    for bad in (0, -1, float("nan"), float("inf"), None):
        assert popg.bs_call_price(bad, 100, 0.1, 0.3) is popg.bs_call_price(100, bad, 0.1, 0.3) is None


def option_chain(rng, spot, dte):
    vol, spread = rng.uniform(0.25, 0.8), rng.uniform(0.01, 0.06)
    step = rng.choice([0.01, 0.02, 0.025])
    rows = lambda price, sign: [
        {"strike": k, "bid": round(m * (1 - spread), 2), "ask": round(m * (1 + spread), 2), "oi": 500}
        for i in range(1, 24) for k in [round(spot * (1 + sign * i * step), 2)] for m in [price(spot, k, dte / 365, vol)] if m > 0.5]
    return rows(popg.bs_call_price, 1), rows(popg.bs_put_price, -1)


def check_option_cards(rng, n):
    """The collar's stated maximum loss, maximum gain and break-even are those of the actual legs at expiry, for every
    final price; the cash-secured put and covered-call figures follow from their strike and limit price."""
    collars = 0
    for _ in range(n):
        spot, dte = round(rng.uniform(60, 400), 2), rng.randint(5, 60)
        calls, puts = option_chain(rng, spot, dte)
        collar, reason = bmq._i7(calls, puts, spot, dte)
        assert (collar is None) == bool(reason)
        for item in collar["items"] if collar else ():
            collars += 1
            put, call = collar["put"], item["call"]
            premium = call["limit_price"] - put["limit_price"]
            payoff = lambda x: x - spot + max(put["strike"] - x, 0) - max(x - call["strike"], 0) + premium
            grid = [0, put["strike"], spot, call["strike"], spot * 3, *(rng.uniform(0, 2 * spot) for _ in range(20))]
            assert put["strike"] < spot < call["strike"]
            assert min(map(payoff, grid)) == pytest.approx(-item["max_loss_per_share"], abs=1e-3)
            assert max(map(payoff, grid)) == pytest.approx(item["max_gain_per_share"], abs=1e-3)
            if put["strike"] <= item["break_even"] <= call["strike"]:
                assert payoff(item["break_even"]) == pytest.approx(0, abs=1e-3)
        for s in bmq._c6(puts, spot, dte)[0]:
            assert s["strike"] < spot and s["bid"] <= s["limit_price"] <= s["ask"]
            assert s["breakeven"] == pytest.approx(s["strike"] - s["limit_price"], abs=1e-3)
            assert s["annualized_yield"] == pytest.approx(s["limit_price"] / s["strike"] * 365 / dte, abs=1e-5)
        tiers = bmq.covered_call_tiers(calls, spot, dte)[0]
        for s in tiers:
            assert s["strike"] > spot and s["premium_per_contract"] == pytest.approx(100 * s["limit_price"], abs=0.01)
        assert [s["strike"] for s in tiers] == sorted((s["strike"] for s in tiers), reverse=True)
    assert collars > n / 2


def test_option_prices():
    check_option_prices(random.Random(19516), 1200)


def test_option_cards():
    check_option_cards(random.Random(19517), 150)


# --------------------------------------------------------------------------------------------------------------------
# publication: a pointer never leads to missing data, the ledger never undercounts
# --------------------------------------------------------------------------------------------------------------------
RUNS = ("20261223T010000Z-aaaaaaaaaaaa", "20261223T090000Z-bbbbbbbbbbbb", "20261223T170000Z-cccccccccccc")
CORE_KEYS = ("v21:top20:latest", "v213:top20-report:latest", policy.PIPELINE_KEY)
POINTER = "snapshot:current"


class Crash(BaseException):
    """The process dies here."""


def sealed_run(run_id, variant):
    when = datetime.strptime(run_id[:16], "%Y%m%dT%H%M%SZ").strftime("%Y-%m-%dT%H:%M:%SZ")
    top = [f"T{(i + variant) % 11}" for i in range(10)]
    bodies = {
        "v21:top20:latest": "{}", "v213:top20-report:latest": json.dumps({"generated_at": when, "top": top}), policy.PIPELINE_KEY: when,
        "v213:options:v2": json.dumps({"run": variant}), "v213:prices:v1:US": json.dumps({"run": variant}), "v213:prices:v1:UK": "{}"}
    size = lambda text: {"sha256": policy.digest(text), "utf8_bytes": len(text.encode())}
    seal = json.dumps({"run_id": run_id, "generated_at": when, "objects": {k: size(v) for k, v in bodies.items()}})
    objects = {f"snapshot:{run_id}:{k}" if k in CORE_KEYS else f"blob:v1:{policy.digest(v)}": v for k, v in bodies.items()}
    objects[f"snapshot:{run_id}:{policy.SEAL_KEY}"] = seal
    return objects, json.dumps({"run_id": run_id, "seal_sha256": policy.digest(seal)})


class World:
    """The real sync_run, put gate and ledgers over an in-memory KV. `at(name)` is called before and after every put and
    before every local replace or delete, so a test can crash or run something else at any of these points."""

    def __init__(self, tmp_path, monkeypatch):
        self.tmp, self.kv, self.puts, self.now = tmp_path, {}, 0, datetime(2026, 12, 23, 17, 5, tzinfo=timezone.utc)
        self.at, self.fault = lambda name: None, lambda args: None
        for i, run in enumerate(RUNS):
            objects, pointer = sealed_run(run, i)
            folder = tmp_path / "snapshots" / run
            folder.mkdir(parents=True)
            (folder / "objects.json").write_text(json.dumps(objects), "utf-8")
            (folder / "pointer.raw.json").write_text(pointer, "utf-8")
        monkeypatch.setattr(policy, "_A", lambda: CORE_KEYS)
        monkeypatch.setattr(sync, "subprocess", types.SimpleNamespace(
            run=self.wrangler, CompletedProcess=subprocess.CompletedProcess, TimeoutExpired=subprocess.TimeoutExpired, SubprocessError=subprocess.SubprocessError))
        monkeypatch.setattr(sync, "_cli_command", lambda: ["wrangler"])
        monkeypatch.setattr(sync.time, "sleep", lambda s: None)
        monkeypatch.setattr(sync, "datetime", type("Clock", (datetime,), {"now": classmethod(lambda c, tz=None: self.now)}))
        monkeypatch.setattr("os.fsync", lambda fd: None)
        for name in ("replace", "unlink"):
            real = getattr(cp.os, name)
            monkeypatch.setattr(cp.os, name, lambda *a, real=real, name=name, **k: (self.at(f"{name} {Path(a[0]).name}"), real(*a, **k))[1])

    def wrangler(self, cmd, **_):
        args = cmd[1:]
        done = lambda code, out="", err="": subprocess.CompletedProcess(cmd, code, out, err)
        if args[:3] == ["kv", "key", "put"]:
            self.at(f"before put {args[3]}")
            self.puts += 1
            fault = self.fault(args)
            if fault not in ("LOST", "SILENT"):
                self.kv[args[3]] = Path(args[args.index("--path") + 1]).read_text("utf-8")
            self.at(f"after put {args[3]}")
            return done(1, "", "fetch failed") if fault in ("LOST", "LANDED") else done(0)
        if args[1] == "bulk":
            keys = json.loads(Path(args[3]).read_text("utf-8"))
            return done(0, json.dumps({k: {"value": self.kv.get(k)} for k in keys}))
        if self.fault(args):
            return done(1, "", "fetch failed")
        value = self.kv.get(args[3])
        return done(0, value + "\n") if value is not None else done(1, "", "Failed to fetch /x - 404: not found")

    def host(self, name):
        root = self.tmp / name / "rt"
        for file in (self.tmp / "snapshots").glob("*/*"):
            copy_ = root / "data/v342-snapshots" / file.parent.name / file.name
            copy_.parent.mkdir(parents=True, exist_ok=True)
            copy_.hardlink_to(file)  # read only, and a link is much faster than a write here
        ledger.init(ledger.ledger_path(root), self.now)
        ledger.enable(root, self.now)
        return root

    def sync(self, root, run):
        """One sync process: fresh module globals, restored afterwards so that two hosts can overlap."""
        names = "TOTAL_ATTEMPTS PUT_ATTEMPTS ACTIVE_WRITE_BUDGET ACTIVE_WRITE_RESERVATION ACTIVE_PUT_GATE LEDGER".split()
        saved = {n: getattr(sync, n) for n in names}, dict(sync.LAST_CALL), dict(sync.LAST_CALL_DETAIL), list(sync.LAST_ERROR), list(sync._RB_SPENT)
        sync.TOTAL_ATTEMPTS = sync.PUT_ATTEMPTS = 0
        sync.ACTIVE_WRITE_BUDGET = sync.ACTIVE_WRITE_RESERVATION = None
        sync.ACTIVE_PUT_GATE = ledger.PutGate(root, lambda: self.now)
        sync.LEDGER = root / "data/cache/kv-blob-ledger.json"
        sync.LEDGER.parent.mkdir(parents=True, exist_ok=True)
        outcome = sync._o("SYNC")
        try:
            return sync.sync_run(root / "data/v342-snapshots" / run, outcome), outcome
        finally:
            for name, value in saved[0].items():
                setattr(sync, name, value)
            sync.LAST_CALL.update(saved[1])
            sync.LAST_CALL_DETAIL.update(saved[2])
            sync.LAST_ERROR[:], sync._RB_SPENT[:] = saved[3], saved[4]

    def used(self, root):
        return ledger.peek(ledger.ledger_path(root), self.now)["used"]

    def published(self):
        """The run a reader sees; fails if any object behind the pointer is missing or has the wrong bytes."""
        if POINTER not in self.kv:
            return None
        pointer = json.loads(self.kv[POINTER])
        run = pointer["run_id"]
        seal = self.kv[f"snapshot:{run}:{policy.SEAL_KEY}"]
        keys = {k: f"snapshot:{run}:{k}" if k in CORE_KEYS else f"blob:v1:{v['sha256']}" for k, v in json.loads(seal)["objects"].items()}
        policy.parts({f"snapshot:{run}:{policy.SEAL_KEY}": seal, **{q: self.kv[q] for q in keys.values()}}, pointer)
        return run


def sync_points(world, seeded, run, every, only=""):
    """The steps of one undisturbed sync at which a test interrupts it: all of them, or the first and last of each kind."""
    world.at, world.kv, world.puts, names = lambda name: None, {}, 0, []
    root = world.host(f"points{seeded}{run}")
    if seeded:
        world.sync(root, RUNS[0])
    world.at = names.append
    assert world.sync(root, RUNS[run])[0] == 0
    world.at = lambda name: None
    kinds = ["unlink" if ".bin" in name else name if POINTER in name else re.split(r":|\.\d", name)[0] for name in names]
    assert {f"{when} put {kind}" for when in ("before", "after") for kind in ("blob", "snapshot", POINTER)} <= set(kinds)
    assert {"replace .put-ledger.json", "replace .kv-blob-ledger.json"} <= set(kinds), kinds
    return [i for i, k in enumerate(kinds) if re.match(only, k) and (every or k not in kinds[:i] or k not in kinds[i + 1:])]


def crash_at_points(world, seeded, every=False):
    """Kill the sync of a new run at each point in turn. At once and after the next run of the same sync: the pointer is
    complete, the ledger covers every put, and the retry converges."""
    for step in sync_points(world, seeded, 1, every):
        world.kv, world.puts = {}, 0
        root = world.host(f"crash{seeded}-{step}")
        if seeded:
            assert world.sync(root, RUNS[0])[0] == 0
        counter = itertools.count()

        def die(name):
            if next(counter) == step:
                raise Crash(name)

        world.at = die
        with pytest.raises(Crash):
            world.sync(root, RUNS[1])
        world.at = lambda name: None
        assert world.published() in ({RUNS[0], RUNS[1]} if seeded else {None, RUNS[1]})
        assert world.used(root) >= world.puts
        code, outcome = world.sync(root, RUNS[1])
        assert (code, world.published()) == (0, RUNS[1]), (step, outcome)
        assert world.used(root) >= world.puts
        before = dict(world.kv)
        assert world.sync(root, RUNS[1])[1]["retention_reason"] == "NO_CHANGE" and world.kv == before


def test_pointer_is_complete_after_a_crash(tmp_path, monkeypatch):
    world = World(tmp_path, monkeypatch)
    world.now = datetime(2026, 12, 23, 9, 5, tzinfo=timezone.utc)  # under 6 h after the run, so a repeat is no heartbeat
    crash_at_points(world, True)


def check_kv_faults(rng, n, world):
    """Lost writes, reported or not, writes that land but report failure, and failing reads: the pointer stays complete, the ledger covers
    every put, a success is never reported for a run that readers cannot see, and a healthy KV recovers."""
    for case in range(n):
        world.kv, world.puts, world.fault = {}, 0, lambda args: None
        root = world.host(f"fault{case}")
        rate = rng.choice([0.05, 0.2, 0.5])
        world.fault = lambda args: rng.choice(["LOST", "LANDED", "SILENT"]) if rng.random() < rate else None
        for run in RUNS:
            code, outcome = world.sync(root, run)
            visible = world.published()
            assert world.used(root) >= world.puts
            assert not (code == 0 and outcome["status"] == "SUCCEEDED") or visible == run
        world.fault = lambda args: None
        assert world.sync(root, RUNS[2])[0] == 0 and world.published() == RUNS[2]


def test_kv_faults(tmp_path, monkeypatch):
    check_kv_faults(random.Random(19518), 6, World(tmp_path, monkeypatch))


def overlap_at_points(world, slow, fast, every=False):
    """The standby writer finishes a whole sync inside another writer's sync. The two share only the KV, so it is enough
    to interrupt before each put and after the pointer."""
    for step in sync_points(world, True, slow, every, f"before put|after put {POINTER}"):
        world.kv, world.puts = {}, 0
        a, b = world.host(f"a{slow}{fast}-{step}"), world.host(f"b{slow}{fast}-{step}")
        assert world.sync(a, RUNS[0])[0] == 0
        counter, ran = itertools.count(), []

        def other(name):
            if not ran and next(counter) == step:
                ran.append(name)
                world.sync(b, RUNS[fast])
            world.published()

        world.at = other
        world.sync(a, RUNS[slow])
        world.at = lambda name: None
        assert ran and world.published() in (RUNS[slow], RUNS[fast]), ran
        assert world.used(a) + world.used(b) >= world.puts
        for root in (a, b):
            assert world.sync(root, RUNS[2])[0] == 0 and world.published() == RUNS[2]


def test_two_writers_never_break_the_pointer(tmp_path, monkeypatch):
    world = World(tmp_path, monkeypatch)
    overlap_at_points(world, 1, 2)
    overlap_at_points(world, 2, 1)


def day_of_cycles(monkeypatch, root, minutes=(20,)):
    """Every reachable state of one UTC day of hourly cycle() calls where a publication may succeed, fail or crash."""
    path, retry = root / "data/v342-publication/cadence-state.json", cycle._rt(root)
    path.parent.mkdir(parents=True)
    outcome, hits = [None], []

    def publish(_root, now):
        hits.append(now)
        if outcome[0] == "crash":
            raise Crash
        cp.req(outcome[0] == "ok", "V342_X", cycle.CycleDenied)
        return {"status": "PUB"}

    for name, value in (("_publish", publish), ("_kv_calibrate", lambda *a: False), ("config", lambda r: {}), ("runtime_root", lambda r: root),
                        ("_snapshot_age", lambda r, now: 9 if now.hour == 0 else 1)):
        monkeypatch.setattr(cycle, name, value)
    monkeypatch.setattr(cadence, "append_run_log", lambda *a: True)
    monkeypatch.setattr("os.fsync", lambda fd: None)
    day = datetime(2026, 12, 23, tzinfo=timezone.utc)
    ledger.init(ledger.ledger_path(root), day)
    ledger.enable(root, day)

    def load(state):
        for file, text in ((path, state[0]), (retry, state[1])):
            file.unlink(missing_ok=True) if text is None else file.write_text(text, "utf-8")
        if state[2]:
            cp.os.utime(retry, (state[2], state[2]))

    def step(state, now, result):
        load(state)
        outcome[0] = result
        hits.clear()
        try:
            cycle.cycle(root, now=now)
        except (cycle.CycleDenied, Crash):
            pass
        texts = [f.read_text("utf-8") if f.exists() else None for f in (path, retry)]
        stamp = None if texts[1] is None else now.timestamp() if texts[1] != state[1] or hits else state[2]
        return (*texts, stamp), bool(hits)

    memo, front = {}, {((None, None, None), 0, ())}
    for hour, minute in itertools.product(range(24), minutes):
        now, after = day.replace(hour=hour, minute=minute), set()
        for state, tries, done in front:
            for result in ("ok", "fail", "crash"):
                key = state, now, result
                if key not in memo:
                    memo[key] = step(*key)
                new, hit = memo[key]
                slot = max((s for s in cadence.UTC_SLOTS if s <= hour), default=1)
                assert not (hit and result == "ok" and slot in done), (now, state, done)
                after.add((new, tries + hit, tuple(sorted({*done, slot})) if hit and result == "ok" else done))
                if not hit:
                    break
        front = after
    return front


def test_publications_per_day_are_bounded(tmp_path, monkeypatch):
    """At most three scheduled publications and two retries in a UTC day, and never twice for the same slot."""
    root = tmp_path / "V213Runtime"
    front = day_of_cycles(monkeypatch, root)
    limit = cadence.SCHEDULED_MAX + cadence.RECOVERY_MAX
    assert max(tries for _, tries, _ in front) <= limit and max(len(done) for _, _, done in front) == cadence.SCHEDULED_MAX
    assert limit * cadence.PUTS_PER_CYCLE <= cadence.PUT_DAILY_LIMIT


def test_put_ledger_denies_after_the_limit(tmp_path):
    """The gate counts before it permits: at the daily limit it denies, and the next UTC day starts at zero."""
    now = datetime(2026, 12, 23, 9, tzinfo=timezone.utc)
    path = tmp_path / "V342State" / "put-ledger.json"
    ledger.init(path, now, ledger.DAY_LIMIT - 2)
    assert [ledger.reserve(path, now) for _ in range(4)] == [True, True, False, False]
    assert ledger.peek(path, now)["used"] == ledger.DAY_LIMIT and ledger.reserve(path, now + timedelta(1))
    assert ledger.peek(path, now + timedelta(1))["used"] == 1 and not ledger.reserve(path, now)
