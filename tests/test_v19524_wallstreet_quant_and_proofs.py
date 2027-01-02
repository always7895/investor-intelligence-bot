"""v19.5.24 Formal SymPy Proofs (T13..T18 & I1..I10) and Randomized Historical-Bug Property Tests."""
from __future__ import annotations

import copy
import json
import math
import random
import re
import sqlite3
import sys
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

import pytest
import sympy as sp

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import build_price_shards as bp
import card_extras as ce
import core_primitives as cp
import dynamic_pool as dp
import option_ideas as oi
import public_options_provider_gate as pg
import publish_sealed_snapshot as pub
import qlib_quant as qq
import track_record as tr
import v342_sec_seal as seal
import v345_collect as vc

_ISOLATED_DOC_WT = ROOT.name == "proof-doc-arch"


def _last(seq):
    return seq[len(seq) - 1]


def _acerbi_tasche_es(values, alpha=0.05):
    xs = sorted(float(v) for v in values)
    n = len(xs)
    an = alpha * n
    k = int(math.floor(an))
    if k >= n:
        return sum(xs) / n
    rem = an - k
    total = math.fsum(xs[:k]) + (rem * xs[k] if rem > 0.0 else 0.0)
    return total / an


def _ref_tail_risk(returns, n_trials=12):
    rs = [fv for v in returns if (fv := cp.finite_float(v)) is not None and fv > -1.0]
    n = len(rs)
    if n < 10:
        return None
    cvar95 = _acerbi_tasche_es(rs, 0.05)
    nav, peak, dds = 1.0, 1.0, []
    for r in rs:
        nav *= 1.0 + r
        if nav > peak:
            peak = nav
        dds.append(nav / peak - 1.0)
    cdar95 = _acerbi_tasche_es(dds, 0.05)
    mu = math.fsum(rs) / n
    m2 = math.fsum((r - mu) ** 2 for r in rs) / n
    if m2 <= 1e-24:
        return {"cvar95": round(cvar95, 4) + 0.0, "cdar95": round(cdar95, 4) + 0.0, "sortino": None, "dsr": None}
    sd = math.sqrt(m2)
    m3 = math.fsum((r - mu) ** 3 for r in rs) / n
    m4 = math.fsum((r - mu) ** 4 for r in rs) / n
    g3 = m3 / (m2 ** 1.5)
    g4 = m4 / (m2 * m2)
    sr_hat = mu / sd
    denom_var = 1.0 - g3 * sr_hat + ((g4 - 1.0) / 4.0) * (sr_hat * sr_hat)
    if denom_var <= 1e-12:
        dsr = None
    else:
        if n_trials <= 1:
            sr_0 = 0.0
        else:
            from statistics import NormalDist
            nd = NormalDist()
            gamma_e = 0.5772156649015329
            z = (1.0 - gamma_e) * nd.inv_cdf(1.0 - 1.0 / n_trials) + gamma_e * nd.inv_cdf(1.0 - 1.0 / (n_trials * math.e))
            sr_0 = z / math.sqrt(n - 1.0)
        z_dsr = (sr_hat - sr_0) * math.sqrt(n - 1.0) / math.sqrt(denom_var)
        dsr = 0.5 * (1.0 + math.erf(z_dsr / math.sqrt(2.0)))
    down_sq = math.fsum(min(r, 0.0) ** 2 for r in rs) / n
    down_vol = math.sqrt(down_sq * 252.0)
    sortino = None if down_vol <= 1e-12 else (mu * 252.0) / down_vol
    return {
        "cvar95": round(cvar95, 4) + 0.0,
        "cdar95": round(cdar95, 4) + 0.0,
        "sortino": None if sortino is None else round(sortino, 4),
        "dsr": None if dsr is None else round(dsr, 4),
    }


# ---------------------------------------------------------------------------
# T13 + I1 + I2: iROIC Zero-Degree Homogeneity, IC=0 Continuity & 4Q-1Q Proof
# ---------------------------------------------------------------------------


def test_t13_sympy_iroic_homogeneity_operating_roic_continuity_and_4q_vs_1q_counterexample():
    ebit_t, ebit_p, rev_t, rev_p, lam, tau = sp.symbols("ebit_t ebit_p rev_t rev_p lam tau", positive=True)
    d_t, e_t, c_t, d_p, e_p, c_p, gp_t, a_t = sp.symbols("d_t e_t c_t d_p e_p c_p gp_t a_t", positive=True)
    ic_t, ic_p = sp.symbols("ic_t ic_p", real=True)

    # 1. Exact zero-degree currency scale homogeneity (T13 & I1):
    # iROIC = (ebit_ttm - ebit_ttm_prior) / max(ic - ic_prior, 0.05 * rev_ttm)
    scale_simple = {ebit_t: lam * ebit_t, ebit_p: lam * ebit_p, ic_t: lam * ic_t, ic_p: lam * ic_p, rev_t: lam * rev_t}
    for den_branch in (ic_t - ic_p, sp.Rational(5, 100) * rev_t):
        iroic_b = (ebit_t - ebit_p) / den_branch
        assert sp.simplify(iroic_b.subs(scale_simple) - iroic_b) == 0
    iroic_max = (ebit_t - ebit_p) / sp.Max(ic_t - ic_p, sp.Rational(5, 100) * rev_t)
    # Since lam > 0, Max(lam * u, lam * v) == lam * Max(u, v) identically
    for u_val, v_val in ((120, 50), (20, 50), (-30, 50)):
        sub_num = {ebit_t: 400, ebit_p: 250, ic_t: u_val + 100, ic_p: 100, rev_t: v_val * 20}
        assert sp.simplify(iroic_max.subs(scale_simple).subs(sub_num) - iroic_max.subs(sub_num)) == 0

    # Full operating invested capital piecewise branches: IC_s^op = D_s + E_s - max(0, C_s - 0.05 * R_s)
    scale_full = {
        ebit_t: lam * ebit_t, ebit_p: lam * ebit_p, rev_t: lam * rev_t, rev_p: lam * rev_p,
        d_t: lam * d_t, e_t: lam * e_t, c_t: lam * c_t,
        d_p: lam * d_p, e_p: lam * e_p, c_p: lam * c_p,
        gp_t: lam * gp_t, a_t: lam * a_t,
    }
    ic_t_branches = (d_t + e_t, d_t + e_t - c_t + sp.Rational(5, 100) * rev_t)
    ic_p_branches = (d_p + e_p, d_p + e_p - c_p + sp.Rational(5, 100) * rev_p)
    for bt in ic_t_branches:
        for bp_ic in ic_p_branches:
            iroic_op = (1 - tau) * (ebit_t - ebit_p) / (bt - bp_ic)
            assert sp.simplify(iroic_op.subs(scale_full) - iroic_op) == 0
    gpa_expr = gp_t / a_t
    assert sp.simplify(gpa_expr.subs(scale_full) - gpa_expr) == 0

    # 2. Counterexample 1 (T13): 4Q - 1Q produces spurious +300% phantom incremental profit on flat stationary business!
    c_q, delta_ic = sp.symbols("c_q delta_ic", positive=True)
    ebit_4q = 4 * c_q
    ebit_prior_4q = 4 * c_q
    op_1q = c_q
    phantom_pct = (ebit_4q - op_1q) / op_1q
    assert sp.simplify(phantom_pct - 3) == 0  # +300% phantom incremental profit!
    iroic_buggy_4q_1q = (ebit_4q - op_1q) / delta_ic
    iroic_true_4q_4q = (ebit_4q - ebit_prior_4q) / delta_ic
    assert iroic_buggy_4q_1q.is_positive is True
    assert sp.simplify(iroic_true_4q_4q) == 0

    # 3. Counterexample 2 (I1): Converting t and t-4 at distinct FX rates before subtraction fabricates non-zero iROIC!
    e0, i0, fx_t, fx_p = sp.symbols("e0 i0 fx_t fx_p", positive=True)
    fx_distorted = (fx_t * e0 - fx_p * e0) / (fx_t * i0 - fx_p * i0)
    assert sp.simplify(fx_distorted - e0 / i0) == 0  # Spurious e0/i0 != 0 on a zero-growth stationary firm!

    # 4. I2: Boundary continuity of Operating ROIC fallback as raw_ic -> 0 from both sides (D + E >= 0.08 * R)
    # Parameterize dimensionless u = raw_ic / rev_t so u -> 0+ and u -> 0- evaluate cleanly via Piecewise
    u_ic = sp.Symbol("u_ic", real=True)
    den_pos = sp.Piecewise((u_ic, u_ic >= sp.Rational(8, 100)), (sp.Rational(8, 100), True))
    den_neg = sp.Piecewise(
        (u_ic + sp.Rational(5, 100), u_ic + sp.Rational(5, 100) >= sp.Rational(8, 100)),
        (sp.Rational(8, 100), True),
    )
    roic_pos_branch = (1 - tau) * ebit_t / (rev_t * den_pos)
    roic_neg_branch = (1 - tau) * ebit_t / (rev_t * den_neg)
    lim_plus = sp.limit(roic_pos_branch, u_ic, 0, "+")
    lim_minus = sp.limit(roic_neg_branch, u_ic, 0, "-")
    assert sp.simplify(lim_plus - lim_minus) == 0

    # 5. Randomized currency-scale property tests (150 trials across JPY/KRW/TWD/GBX/EUR/USD)
    rng = random.Random(1952413)
    for _ in range(150):
        rev = rng.uniform(1e7, 1e11)
        ic_now = rng.uniform(5e6, 5e10)
        ic_pri = rng.uniform(5e6, 5e10)
        eb_now = rng.uniform(-2e9, 1.5e10)
        eb_pri = rng.uniform(-2e9, 1.5e10)
        den = max(ic_now - ic_pri, 0.05 * rev)
        val_base = (eb_now - eb_pri) / den
        k = rng.choice([0.01, 0.78, 1.08, 32.5, 100.0, 157.4, 1450.0, rng.uniform(1e-3, 1e4)])
        val_scaled = (eb_now * k - eb_pri * k) / max(ic_now * k - ic_pri * k, 0.05 * rev * k)
        assert math.isclose(val_base, val_scaled, rel_tol=1e-12, abs_tol=1e-12)

    if not _ISOLATED_DOC_WT:
        bf_grow = dp._buffett_fields(
            {
                "ebit_ttm": 250e6,
                "ebit_ttm_prior": 150e6,
                "invested_capital": 600e6,
                "invested_capital_prior": 400e6,
                "revenue_ttm": 1000e6,
                "revenue_ttm_prior": 800e6,
                "gross_profit_ttm": 550e6,
                "total_assets": 1100e6,
                "equity": 700e6,
                "equity_prior": 500e6,
            },
            1.0,
            2000e6,
        )
        bf_grow_jpy = dp._buffett_fields(
            {
                "ebit_ttm": 250e6 * 155.0,
                "ebit_ttm_prior": 150e6 * 155.0,
                "invested_capital": 600e6 * 155.0,
                "invested_capital_prior": 400e6 * 155.0,
                "revenue_ttm": 1000e6 * 155.0,
                "revenue_ttm_prior": 800e6 * 155.0,
                "gross_profit_ttm": 550e6 * 155.0,
                "total_assets": 1100e6 * 155.0,
                "equity": 700e6 * 155.0,
                "equity_prior": 500e6 * 155.0,
            },
            1.0 / 155.0,
            2000e6,
        )
        assert "iroic" in bf_grow and math.isclose(bf_grow["iroic"], bf_grow_jpy["iroic"], rel_tol=1e-6, abs_tol=1e-6)


# ---------------------------------------------------------------------------
# T14 + I3..I7: Closed-Form Black-Scholes PDE & Greeks Symbolic Invariants
# ---------------------------------------------------------------------------


def test_t14_sympy_black_scholes_pde_and_greeks_invariants():
    S, K, T, sigma = sp.symbols("S K T sigma", positive=True)
    r, q = sp.symbols("r q", real=True)

    phi = lambda z: sp.exp(-z * z / 2) / sp.sqrt(2 * sp.pi)
    Phi = lambda z: sp.Rational(1, 2) * (1 + sp.erf(z / sp.sqrt(2)))

    vol_t = sigma * sp.sqrt(T)
    d1 = (sp.log(S / K) + (r - q + sp.Rational(1, 2) * sigma * sigma) * T) / vol_t
    d2 = d1 - vol_t

    C = S * sp.exp(-q * T) * Phi(d1) - K * sp.exp(-r * T) * Phi(d2)
    P = K * sp.exp(-r * T) * Phi(-d2) - S * sp.exp(-q * T) * Phi(-d1)

    # I3: Put-Call Parity & Delta Parity
    assert sp.simplify(C - P - (S * sp.exp(-q * T) - K * sp.exp(-r * T))) == 0
    Delta_C = sp.diff(C, S)
    Delta_P = sp.diff(P, S)
    assert sp.simplify(Delta_C - Delta_P - sp.exp(-q * T)) == 0
    C0, P0 = C.subs(q, 0), P.subs(q, 0)
    Delta_C0, Delta_P0 = sp.diff(C0, S), sp.diff(P0, S)
    assert sp.simplify(Delta_C0 - Delta_P0 - 1) == 0

    # I4: Gamma_C == Gamma_P > 0
    Gamma_C = sp.diff(C, S, 2)
    Gamma_P = sp.diff(P, S, 2)
    gamma_closed = sp.exp(-q * T) * phi(d1) / (S * vol_t)
    assert sp.simplify(Gamma_C - Gamma_P) == 0
    assert sp.simplify(Gamma_C - gamma_closed) == 0
    assert gamma_closed.is_positive is True

    # I5: Vega_C == Vega_P > 0 and exact Vega-Gamma coupling V / (Gamma * sigma * S^2 * T) == 1
    Vega_C = sp.diff(C, sigma)
    Vega_P = sp.diff(P, sigma)
    vega_closed = S * sp.exp(-q * T) * phi(d1) * sp.sqrt(T)
    assert sp.simplify(Vega_C - Vega_P) == 0
    assert sp.simplify(Vega_C - vega_closed) == 0
    assert vega_closed.is_positive is True
    assert sp.simplify(Vega_C / (Gamma_C * sigma * S * S * T) - 1) == 0

    # I6: Theta Parity (calendar time derivative Theta = -dV/dT)
    Theta_C = -sp.diff(C, T)
    Theta_P = -sp.diff(P, T)
    assert sp.simplify((Theta_C - Theta_P) + r * K * sp.exp(-r * T) - q * S * sp.exp(-q * T)) == 0

    # I7: Exact Black-Scholes PDE (both q == 0 and general q)
    Theta_C0 = -sp.diff(C0, T)
    Gamma_C0 = sp.diff(C0, S, 2)
    pde_c0 = Theta_C0 + sp.Rational(1, 2) * sigma * sigma * S * S * Gamma_C0 + r * S * Delta_C0 - r * C0
    assert sp.simplify(pde_c0) == 0
    pde_c = Theta_C + sp.Rational(1, 2) * sigma * sigma * S * S * Gamma_C + (r - q) * S * Delta_C - r * C
    pde_p = Theta_P + sp.Rational(1, 2) * sigma * sigma * S * S * Gamma_P + (r - q) * S * Delta_P - r * P
    assert sp.simplify(pde_c) == 0
    assert sp.simplify(pde_p) == 0

    # Live production cross-check when bs_greeks is available (mandatory post-integration)
    bs_fn = getattr(pg, "bs_greeks", None) or getattr(oi, "bs_greeks", None)
    if not _ISOLATED_DOC_WT:
        assert callable(bs_fn), "bs_greeks must be exported by public_options_provider_gate or option_ideas"
    if callable(bs_fn):
        for bad in ((0.0, 100.0, 0.25, 0.3), (100.0, -5.0, 0.25, 0.3), (100.0, 100.0, 0.0, 0.3), (100.0, 100.0, 0.25, -0.1)):
            assert bs_fn(*bad) is None
        rng = random.Random(1952414)
        for _ in range(50):
            s_v = rng.uniform(20.0, 800.0)
            k_v = s_v * rng.uniform(0.75, 1.30)
            t_v = rng.uniform(10.0 / 365.0, 1.5)
            iv_v = rng.uniform(0.12, 0.95)
            r_v = 0.042
            gc = bs_fn(s_v, k_v, t_v, iv_v, False, r_v)
            gp = bs_fn(s_v, k_v, t_v, iv_v, True, r_v)
            assert gc is not None and gp is not None
            assert math.isclose(gc["price"] - gp["price"], s_v - k_v * math.exp(-r_v * t_v), rel_tol=1e-5, abs_tol=1e-4)
            assert gc["gamma"] > 0.0 and math.isclose(gc["gamma"], gp["gamma"], rel_tol=1e-5, abs_tol=1e-7)
            assert gc["vega"] > 0.0 and math.isclose(gc["vega"], gp["vega"], rel_tol=1e-5, abs_tol=1e-7)
            pde_res = (gc["theta_day"] * 365.0) + 0.5 * iv_v * iv_v * s_v * s_v * gc["gamma"] + r_v * s_v * gc["delta"] - r_v * gc["price"]
            assert abs(pde_res) <= 1e-4 * s_v


# ---------------------------------------------------------------------------
# T15 + I9 + I10: Acerbi-Tasche Continuous CVaR_alpha & CDaR_95 Coherence
# ---------------------------------------------------------------------------


def test_t15_sympy_acerbi_tasche_cvar_and_cdar_coherence():
    # 1. Continuous distribution symbolic integral proof (Exponential(rate) shifted by loc & scaled by lam)
    u, lam, rate = sp.symbols("u lam rate", positive=True)
    loc = sp.Symbol("loc", real=True)
    alpha = sp.Rational(95, 100)
    # Quantile VaR_p(L) for L = loc + lam * Exp(rate): Q(p) = loc - (lam / rate) * ln(1 - p)
    p = sp.Symbol("p", positive=True)
    q_loss = loc - (lam / rate) * sp.log(1 - p)
    var_a = q_loss.subs(p, alpha)
    cvar_a = sp.simplify(sp.integrate(q_loss, (p, alpha, 1)) / (1 - alpha))
    cvar_base = cvar_a.subs({loc: 0, lam: 1})
    # Positive homogeneity & translation equivariance on continuous tail integral:
    assert sp.simplify(cvar_a - (loc + lam * cvar_base)) == 0
    # Strict dominance CVaR_alpha - VaR_alpha == lam / rate > 0:
    assert sp.simplify(cvar_a - var_a - lam / rate) == 0

    # 2. Exact Acerbi-Tasche / Rockafellar-Uryasev continuous empirical estimator for arbitrary ordered sample
    # Loss convention: ordered losses L_1 <= ... <= L_n, tail mass eps = 1 - alpha in (0, 1), k = floor(eps * n)
    # Write worst losses in descending order W_0 >= W_1 >= ... >= W_k where W_k = VaR_alpha and W_0 = MaxLoss:
    var_s = sp.Symbol("var_s", real=True)
    d0, d1, d2 = sp.symbols("d0 d1 d2", nonnegative=True)
    rem = sp.Symbol("rem", nonnegative=True)  # rem = eps * n - k in [0, 1)
    # For k = 3: W_3 = var_s, W_2 = var_s + d2, W_1 = var_s + d2 + d1, W_0 = var_s + d2 + d1 + d0 = MaxLoss
    w3 = var_s
    w2 = var_s + d2
    w1 = var_s + d2 + d1
    w0 = var_s + d2 + d1 + d0
    en = 3 + rem
    cvar_emp = (w0 + w1 + w2 + rem * w3) / en
    cvar_emp_lam = (lam * w0 + lam * w1 + lam * w2 + rem * (lam * w3)) / en
    cvar_emp_shift = ((w0 + loc) + (w1 + loc) + (w2 + loc) + rem * (w3 + loc)) / en

    assert sp.simplify(cvar_emp_lam - lam * cvar_emp) == 0
    assert sp.simplify(cvar_emp_shift - (cvar_emp + loc)) == 0

    diff_above_var = sp.simplify(cvar_emp - var_s)
    diff_below_max = sp.simplify(w0 - cvar_emp)
    # Numerators are pure non-negative linear combinations of d0, d1, d2 >= 0 with en = 3 + rem > 0:
    assert sp.simplify(diff_above_var * en - (d0 + 2 * d1 + 3 * d2)) == 0
    assert sp.simplify(diff_below_max * en - ((2 + rem) * d0 + (1 + rem) * d1 + rem * d2)) == 0

    # 3. I9 & I10Randomized Coherence, Subadditivity & Drawdown Bound Property Tests (150 trials)
    rng = random.Random(1952415)
    for _ in range(150):
        n = rng.randint(12, 90)
        r_a = [rng.uniform(-0.25, 0.25) for _ in range(n)]
        r_b = [rng.uniform(-0.25, 0.25) for _ in range(n)]
        scale = rng.uniform(0.1, 4.0)
        shift = rng.uniform(-0.05, 0.05)

        es_a = _acerbi_tasche_es(r_a, 0.05)
        es_b = _acerbi_tasche_es(r_b, 0.05)
        es_scaled = _acerbi_tasche_es([scale * x for x in r_a], 0.05)
        es_shifted = _acerbi_tasche_es([x + shift for x in r_a], 0.05)
        es_sum = _acerbi_tasche_es([a + b for a, b in zip(r_a, r_b)], 0.05)

        assert math.isclose(es_scaled, scale * es_a, rel_tol=1e-12, abs_tol=1e-12)
        assert math.isclose(es_shifted, es_a + shift, rel_tol=1e-12, abs_tol=1e-12)
        # Superadditivity on return ES <=> Subadditivity on loss CVaR(-r):
        assert es_sum >= es_a + es_b - 1e-12

        sr_a = sorted(r_a)
        var95_ret = sr_a[min(n - 1, int(math.floor(0.05 * n)))]
        assert sr_a[0] - 1e-12 <= es_a <= var95_ret + 1e-12 <= (sum(r_a) / n) + 1e-12

        ref = _ref_tail_risk(r_a, 12)
        assert ref is not None
        assert -1.0 <= ref["cdar95"] <= 0.0

    # Live production qlib_quant.tail_risk_metrics verification
    tr_fn = getattr(qq, "tail_risk_metrics", None)
    if not _ISOLATED_DOC_WT:
        assert callable(tr_fn), "qlib_quant.tail_risk_metrics must be exported"
    if callable(tr_fn):
        assert tr_fn([0.01, -0.02]) is None
        sample = [math.sin(i * 0.7) * 0.04 - 0.002 for i in range(40)]
        m_base = tr_fn(sample, 12)
        m_2x = tr_fn([2.0 * x for x in sample], 12)
        m_sh = tr_fn([x + 0.01 for x in sample], 12)
        assert m_base is not None and m_2x is not None and m_sh is not None
        assert math.isclose(m_2x["cvar95"], 2.0 * m_base["cvar95"], abs_tol=5e-4)
        assert math.isclose(m_sh["cvar95"], m_base["cvar95"] + 0.01, abs_tol=5e-4)
        assert -1.0 <= m_base["cdar95"] <= 0.0


# ---------------------------------------------------------------------------
# T16 + I8: Bailey-Lopez de Prado DSR Monotonicity & Moment Positivity Proof
# ---------------------------------------------------------------------------


def test_t16_sympy_deflated_sharpe_ratio_monotonicity_and_moment_positivity():
    sr, sr_0, g3, g4 = sp.symbols("sr sr_0 g3 g4", real=True)
    sigma_sr, K = sp.symbols("sigma_sr K", positive=True)

    # 1. I8: Pearson Moment Inequality & Variance Denominator Sum-of-Squares Positivity
    # For any zero-mean unit-variance standardized sample Z (E[1]=1, E[Z]=0, E[Z^2]=1, E[Z^3]=g3, E[Z^4]=g4):
    # E[(Z^2 - g3*Z - 1)^2] expands linearly in moments {1, Z, Z^2, Z^3, Z^4}:
    z = sp.Symbol("z", real=True)
    poly_sq = sp.expand((z * z - g3 * z - 1) ** 2)
    moment_expectation = (
        poly_sq.coeff(z, 4) * g4
        + poly_sq.coeff(z, 3) * g3
        + poly_sq.coeff(z, 2) * 1
        + poly_sq.coeff(z, 1) * 0
        + poly_sq.subs(z, 0) * 1
    )
    assert sp.simplify(moment_expectation - (g4 - g3 * g3 - 1)) == 0  # Hence g4 - 1 >= g3^2!

    # Quadratic variance numerator D(sr) = 1 - g3 * sr + ((g4 - 1) / 4) * sr^2:
    var_num = 1 - g3 * sr + sp.Rational(1, 4) * (g4 - 1) * sr * sr
    disc_sr = (-g3) ** 2 - 4 * 1 * (sp.Rational(1, 4) * (g4 - 1))
    assert sp.simplify(disc_sr - (g3 * g3 - (g4 - 1))) == 0
    sos_decomp = (1 - sp.Rational(1, 2) * g3 * sr) ** 2 + sp.Rational(1, 4) * (g4 - 1 - g3 * g3) * sr * sr
    assert sp.simplify(var_num - sos_decomp) == 0

    # 2. T16: Strict Monotonicity d(DSR)/d(sr_0) < 0 and Exact (0, 1) Bounds
    z_dsr = (sr - sr_0) / sigma_sr
    dsr_expr = sp.Rational(1, 2) * (1 + sp.erf(z_dsr / sp.sqrt(2)))
    d_dsr_dsr0 = sp.simplify(sp.diff(dsr_expr, sr_0))
    assert d_dsr_dsr0.is_negative is True
    assert sp.diff(z_dsr, sr_0).is_negative is True
    z_sym = sp.Symbol("z_sym", real=True)
    phi_cdf = sp.Rational(1, 2) * (1 + sp.erf(z_sym / sp.sqrt(2)))
    assert sp.diff(phi_cdf, z_sym).is_positive is True
    assert sp.limit(phi_cdf, z_sym, -sp.oo) == 0
    assert sp.limit(phi_cdf, z_sym, sp.oo) == 1

    # Multiple-testing hurdle sr_0(K) tail probabilities p1(K) = 1 - 1/K, p2(K) = 1 - 1/(K*e) strictly increase in K:
    p1 = 1 - 1 / K
    p2 = 1 - 1 / (K * sp.E)
    assert sp.diff(p1, K).is_positive is True
    assert sp.diff(p2, K).is_positive is True

    # 3. Randomized Property Verification (120 trials across fat-tailed / skewed returns & growing K)
    rng = random.Random(1952416)
    tr_fn = getattr(qq, "tail_risk_metrics", None)
    for _ in range(120):
        n = rng.randint(25, 120)
        rs = [rng.gauss(0.002, 0.025) + (rng.choice([-0.14, 0.16]) if rng.random() < 0.08 else 0.0) for _ in range(n)]
        mu = sum(rs) / n
        m2 = sum((x - mu) ** 2 for x in rs) / n
        if m2 <= 1e-18:
            continue
        m3 = sum((x - mu) ** 3 for x in rs) / n
        m4 = sum((x - mu) ** 4 for x in rs) / n
        g3_v = m3 / (m2 ** 1.5)
        g4_v = m4 / (m2 * m2)
        assert g4_v - 1.0 >= g3_v * g3_v - 1e-12

        ks = (1, 2, 5, 12, 50, 200)
        dsrs = [_ref_tail_risk(rs, k)["dsr"] for k in ks]
        assert all(d is not None and 0.0 <= d <= 1.0 for d in dsrs)
        assert all(a >= b - 1e-12 for a, b in zip(dsrs, dsrs[1:]))

        if callable(tr_fn):
            live_dsrs = [tr_fn(rs, k)["dsr"] for k in (1, 12, 100)]
            assert all(d is not None and 0.0 <= d <= 1.0 for d in live_dsrs)
            assert live_dsrs[0] >= live_dsrs[1] - 1e-4 >= live_dsrs[2] - 2e-4


# ---------------------------------------------------------------------------
# T17: Chained Rebalanced Net-of-Cost NAV Monotonicity & Zero-Lookahead Proof
# ---------------------------------------------------------------------------


def test_t17_sympy_chained_rebalanced_nav_friction_monotonicity_and_zero_lookahead():
    c = sp.Symbol("c", positive=True)
    g1, g2, g3, g4 = sp.symbols("g1 g2 g3 g4", positive=True)  # net growth factors (1 + r_t - c * turn_t) > 0
    r1, r2, r3, r4 = sp.symbols("r1 r2 r3 r4", real=True)
    t1, t2, t3, t4 = sp.symbols("t1 t2 t3 t4", positive=True)
    eps3, eps4 = sp.symbols("eps3 eps4", real=True)

    # Period growth factor f_t = 1 + r_t - c * t_t; represent active positive domain via 1 + r_t = g_t + c * t_t:
    pos_subs = {r1: g1 + c * t1 - 1, r2: g2 + c * t2 - 1, r3: g3 + c * t3 - 1, r4: g4 + c * t4 - 1}
    w2 = (1 + r1 - c * t1) * (1 + r2 - c * t2)
    w4 = w2 * (1 + r3 - c * t3) * (1 + r4 - c * t4)

    # 1. Strict monotonicity in cost rate c and period turnover t_k:
    dw4_dc = sp.simplify(sp.diff(w4, c).subs(pos_subs))
    assert dw4_dc.is_negative is True
    for tk in (t1, t2, t3, t4):
        dw4_dtk = sp.simplify(sp.diff(w4, tk).subs(pos_subs))
        assert dw4_dtk.is_negative is True

    # 2. Exact zero-lookahead causal invariance of W_2 under arbitrary future perturbations (r3, r4, t3, t4):
    assert sp.diff(w2, r3) == 0 and sp.diff(w2, r4) == 0
    assert sp.diff(w2, t3) == 0 and sp.diff(w2, t4) == 0
    assert sp.simplify(w2.subs({r3: r3 + eps3, r4: r4 + eps4}) - w2) == 0

    # 3. Randomized Chained Rebalance Portfolio Property Tests (150 trials)
    def chained_nav(ret_steps, turn_steps, cost_bps, upto):
        nav = 1.0
        for idx in range(upto):
            nav *= 1.0 + ret_steps[idx] - (cost_bps * 1e-4) * turn_steps[idx]
        return nav

    rng = random.Random(1952417)
    for _ in range(150):
        T_len = rng.randint(6, 40)
        rets = [rng.uniform(-0.12, 0.15) for _ in range(T_len)]
        turns = [rng.uniform(0.05, 1.8) for _ in range(T_len)]
        nav_gross = chained_nav(rets, turns, 0.0, T_len)
        nav_15bps = chained_nav(rets, turns, 15.0, T_len)
        nav_30bps = chained_nav(rets, turns, 30.0, T_len)
        assert nav_gross > nav_15bps > nav_30bps > 0.0

        eval_idx = rng.randint(1, T_len - 1)
        perturbed = list(rets[:eval_idx]) + [rng.uniform(-0.9, 5.0) for _ in range(T_len - eval_idx)]
        assert chained_nav(rets, turns, 15.0, eval_idx) == chained_nav(perturbed, turns, 15.0, eval_idx)


# ---------------------------------------------------------------------------
# T18: Historical Bugs (a) Empty-Bars Convergence, (b) Form 4 Dedup, (c) Anti-Golf
# ---------------------------------------------------------------------------


def _model_refresh_empty_bars(state, bars, now_ts, today_iso, limit_n=3, terminal_code="NO_YAHOO_DATA"):
    f = dict(state or {})
    if bars:
        f["f"] = 0
        f["s"] = "OK"
        f["u"] = today_iso
    else:
        f["f"] = int(f.get("f", 0)) + 1
        f["ak"] = int(now_ts)
        f["s"] = terminal_code if f["f"] >= limit_n else "FETCH_FAILED"
        f["u" if f["s"] == terminal_code else "a"] = today_iso
    return f


def _model_form4_dedup(filings):
    passive_re = re.compile(r"(?i)(?:10b5-1|sell[- ]to[- ]cover|tax withholding)")
    buyers, buy_usd, sell_usd = set(), 0.0, 0.0
    for row in filings:
        owner = str(row.get("cik") or "").strip() or " ".join(str(row.get("name") or "").upper().split())
        code = row["code"]
        usd = float(row["usd"])
        passive = bool(row.get("t10b5")) or bool(passive_re.search(str(row.get("footnote") or "")))
        if passive or usd <= 0.0:
            continue
        if code == "P":
            buyers.add(owner)
            buy_usd += usd
        elif code == "S":
            sell_usd += usd
    return len(buyers), round(buy_usd), round(sell_usd)


def test_t18_randomized_historical_bugs_empty_bars_form4_dedup_and_antigolf(tmp_path, monkeypatch):
    rng = random.Random(1952418)
    today = date(2027, 1, 2)
    today_iso = today.isoformat()

    # --- T18(a): universe_prices empty-bars convergence after _N = 3 HTTP-200 [] responses ---
    term_code = getattr(bp, "_bK", "NO_YAHOO_DATA")
    for trial in range(100):
        sym = f"OTC{trial:03d}"
        st = {}
        ts = 1_798_800_000
        for step in range(1, 6):
            ts += 86_400 * 8  # past backoff hold
            st = _model_refresh_empty_bars(st, [], ts, today_iso, limit_n=3, terminal_code=term_code)
            if step < 3:
                assert st["s"] == "FETCH_FAILED" and st["f"] == step
            else:
                assert st["s"] == term_code and st["f"] >= 3 and st["u"] == today_iso

        # Live production build_price_shards verification (mandatory once merged)
        if not _ISOLATED_DOC_WT and trial < 20:
            bars_dir = tmp_path / f"bars_{trial}"
            bars_dir.mkdir(parents=True, exist_ok=True)
            monkeypatch.setattr(bp, "fetch_bars", lambda *a, **k: [])
            live_st = {}
            live_ts = 1_798_800_000
            cik_num = 900000 + trial
            member = {"cik": cik_num, "filer": sym, "tickers": [sym], "lines": [sym], "bt": True, "own": True}
            terms = {f"{cik_num:010d}": {"term": "DELISTED", "tu": today_iso}}
            for step in range(1, 4):
                live_ts += 86_400 * 10
                live_st = bp.refresh(sym, live_st, bars_dir, lambda *a: b"", None, today, lambda *_: None, None, live_ts)
            assert live_st.get("s") == term_code and live_st.get("f", 0) >= 3
            assert live_st.get("u") == today_iso
            settled = bp.settle([member], {sym: live_st}, today, terms)
            assert settled["backtest_only"]["outcome"].get("PENDING", 0) == 0
            assert settled["complete"] is True

    # --- T18(b): Form 4 executive deduplication across m in [1, 10] split XML filings ---
    footnotes_passive = [
        "Transaction effected pursuant to a Rule 10b5-1 trading plan.",
        "Shares sold in a sell-to-cover transaction to satisfy tax obligations.",
        "Mandatory tax withholding upon RSU vesting.",
    ]
    for trial in range(120):
        m = rng.randint(1, 10)
        total_buy = float(rng.randint(50_000, 5_000_000))
        cuts = sorted(rng.random() for _ in range(m - 1))
        pts = [0.0, *cuts, 1.0]
        chunks = [round(total_buy * (pts[i + 1] - pts[i]), 2) for i in range(m)]
        chunks[0] = round(chunks[0] + (total_buy - sum(chunks)), 2)
        chunks = [max(100.0, c) for c in chunks]
        expected_sum = round(sum(chunks))

        filings = [
            {
                "cik": "0001234567",
                "name": rng.choice(["Jane   Doe", "JANE DOE", "jane doe "]),
                "code": "P",
                "usd": u,
                "acc": f"0001234567-26-{i:06d}.xml",
                "footnote": "",
            }
            for i, u in enumerate(chunks)
        ]
        # Add passive sales that MUST be ignored
        for j in range(rng.randint(0, 3)):
            filings.append(
                {
                    "cik": "0001234567",
                    "name": "Jane Doe",
                    "code": "S",
                    "usd": float(rng.randint(10_000, 400_000)),
                    "acc": f"0001234567-26-9{j:05d}.xml",
                    "footnote": rng.choice(footnotes_passive),
                }
            )
        buyers_n, buy_tot, sell_tot = _model_form4_dedup(filings)
        assert buyers_n == 1 and buy_tot == expected_sum and sell_tot == 0

    if not _ISOLATED_DOC_WT:
        # Verify live v342_sec_seal.ins_blocks counts 1 distinct buyer when 1 executive files m XMLs
        rt_f4 = tmp_path / "rt_f4"
        (rt_f4 / "data/cache/sec_filings").mkdir(parents=True, exist_ok=True)
        now_utc = datetime(2027, 1, 2, 1, 0, tzinfo=timezone.utc)
        split_rows = [
            ["2026-12-20", "P", 1000.0, 100_000.0, 0, f"1045810/00010458102600000{i}/doc{i}.xml", "0009998887", "CEO"]
            for i in range(1, 6)
        ]
        vc.write_stamped_cache(
            rt_f4,
            "sec_filings",
            {"records": {"NVDA": {"f4": split_rows, "pv": 1}}},
            now=now_utc,
            max_age_hours=99,
            source_meta={},
        )
        ins = seal.ins_blocks(rt_f4, now_utc)
        assert ins.get("NVDA") == [1, 500_000, 0]

    # --- T18(c): card_extras byte bounds & Strict Anti-Golf +0 Invariant ---
    for trial in range(60):
        t20 = {
            "schema": "v213-top20-view-v1",
            "rows": [{"ticker": "NVDA"}],
            "gt20": {"rows": [[1, "2330.TW"]]},
            "bnk": {"items": {"SMTC": ["B", 1], "000660.KS": ["T", 2]}},
        }
        ex = {
            s: {
                "p12": round(rng.uniform(5.0, 90.0), 1),
                "pr": "高頻寬記憶體與先進封裝" * rng.randint(1, 3),
                "prR": "財報附註揭露" * rng.randint(1, 3),
                "ev": [[f"2026-12-2{trial % 9}", "+", "簽訂長期供貨協議", "TWSE", ""]],
            }
            for s in ("NVDA", "2330.TW", "SMTC", "000660.KS")
        }
        full_b = len(pub._jd({**t20, "x": ex}).encode("utf-8"))
        lim = rng.choice([full_b + 32, max(120, full_b - 90), 32])
        fitted = ce.fit(copy.deepcopy(t20), copy.deepcopy(ex), lim)
        assert fitted is None or len(fitted.encode("utf-8")) <= lim

    # Zero anti-golf in this new proof file & slimmed documentation_structure_gate.py, plus repo +0 ceilings
    neg_idx_pat = re.compile(r"\)\s*\[-\d+\]")
    b85_tok = "b85" + "decode"
    setitem_tok = "." + "__setitem__("
    call_last_tok = ")[" + "-1]"

    self_txt = Path(__file__).read_text(encoding="utf-8")
    gate_txt = (ROOT / "scripts/documentation_structure_gate.py").read_text(encoding="utf-8")
    for label, txt in (("self", self_txt), ("doc_gate", gate_txt)):
        assert call_last_tok not in txt, label
        assert not neg_idx_pat.search(txt), label
        assert setitem_tok not in txt, label
        assert b85_tok not in txt, label

    py_files = [
        p
        for folder in ("scripts", "tools")
        for p in (ROOT / folder).rglob("*.py")
        if "__pycache__" not in p.parts
    ]
    scripts_blob = "".join(p.read_text(encoding="utf-8") for p in py_files if p.parent.name == "scripts")
    assert scripts_blob.count(call_last_tok) <= 186
    assert scripts_blob.count(setitem_tok) <= 61
    assert sum(len(neg_idx_pat.findall(p.read_text(encoding="utf-8"))) for p in py_files) <= 327
