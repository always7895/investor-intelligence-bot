"""Deterministic Qlib-inspired quant primitives (stdlib math, strict PIT, fail-closed)."""
from __future__ import annotations

import math
from statistics import median
from typing import Any

import core_primitives as cp

MAD_SCALE = 1.4826
_FF = cp.finite_float


def _clean_map(values: dict[str, Any]) -> dict[str, float]:
    out: dict[str, float] = {}
    if not isinstance(values, dict):
        return out
    for k, v in values.items():
        fv = _FF(v)
        if fv is not None:
            out[str(k)] = fv
    return out


def cs_robust_zscore(values: dict[str, Any], clip: float = 3.0) -> dict[str, float]:
    """Qlib RobustZScoreNorm: median/MAD standardization clipped to [-clip, +clip]."""
    clean = _clean_map(values)
    c = _FF(clip)
    if not clean or c is None or c <= 0.0:
        return {}
    if len(clean) < 3:
        return {k: 0.0 for k in clean}
    xs = list(clean.values())
    med = float(median(xs))
    mad = float(median(abs(x - med) for x in xs)) * MAD_SCALE
    if not math.isfinite(mad) or mad <= 1e-12:
        return {k: 0.0 for k in clean}
    out: dict[str, float] = {}
    for k, x in clean.items():
        z = (x - med) / mad
        if not math.isfinite(z):
            z = c if x > med else -c
        z = max(-c, min(c, z))
        out[k] = 0.0 if abs(z) < 1e-12 else round(z, 4)
    return out


def _avg_ranks(xs: list[float]) -> list[float]:
    n = len(xs)
    order = sorted(range(n), key=lambda i: xs[i])
    ranks = [0.0] * n
    i = 0
    while i < n:
        j = i + 1
        while j < n and xs[order[j]] == xs[order[i]]:
            j += 1
        avg = (i + j - 1) * 0.5
        for k in range(i, j):
            ranks[order[k]] = avg
        i = j
    return ranks


def cs_rank_norm(values: dict[str, Any]) -> dict[str, float]:
    """Qlib CSRankNorm: average-tie percentile rank mapped to [-1.0, +1.0]."""
    clean = _clean_map(values)
    n = len(clean)
    if n == 0:
        return {}
    if n == 1:
        return {next(iter(clean)): 0.0}
    keys = list(clean.keys())
    ranks = _avg_ranks([clean[k] for k in keys])
    denom = float(n - 1)
    return {k: round((2.0 * r / denom) - 1.0, 4) for k, r in zip(keys, ranks)}


def cs_serenity_buffett_composite(members: list[dict[str, Any]]) -> dict[str, dict[str, float]]:
    """Cross-sectional Serenity-First + Buffett Moat robust Z-score & percentile (0..100)."""
    if not isinstance(members, list) or not members:
        return {}
    # (field, weight, invert) — Serenity growth/margin/dilution first, Buffett ROIC/iROIC/OwnerFCF/NetCash
    specs = (
        ("yoy", 0.24, False),
        ("gross_margin", 0.16, False),
        ("shares_yoy", 0.12, True),
        ("roic", 0.18, False),
        ("iroic", 0.08, False),
        ("owner_fcf_margin", 0.14, False),
        ("interest_coverage", 0.08, False),
    )
    by_sym: dict[str, dict[str, Any]] = {}
    for m in members:
        if isinstance(m, dict) and m.get("symbol"):
            by_sym[str(m["symbol"]).upper()] = m
    if len(by_sym) < 3:
        return {}
    z_tables: list[tuple[float, dict[str, float]]] = []
    for field, w, inv in specs:
        raw = {}
        for s, m in by_sym.items():
            v = _FF(m.get(field))
            if v is not None:
                raw[s] = -v if inv else v
        if len(raw) >= 3:
            z_tables.append((w, cs_robust_zscore(raw, clip=3.0)))
    if not z_tables:
        return {}
    comp: dict[str, float] = {}
    for s in by_sym:
        wsum = 0.0
        vsum = 0.0
        for w, zt in z_tables:
            if s in zt:
                vsum += w * zt[s]
                wsum += w
        if wsum >= 0.30:
            z = max(-3.0, min(3.0, vsum / wsum))
            comp[s] = 0.0 if abs(z) < 1e-12 else round(z, 3)
    if not comp:
        return {}
    rnk = cs_rank_norm(comp)
    return {s: {"z": comp[s], "pct": round((rnk[s] + 1.0) * 50.0, 1)} for s in comp}


def _ols_r2_beta(ys: list[float]) -> tuple[float | None, float | None, float | None]:
    n = len(ys)
    if n < 5 or ys[-1] <= 0.0:
        return None, None, None
    mx = (n - 1) * 0.5
    my = sum(ys) / n
    sxx = n * (n * n - 1) / 12.0
    syy = 0.0
    sxy = 0.0
    for i, y in enumerate(ys):
        dy = y - my
        syy += dy * dy
        sxy += (i - mx) * dy
    if sxx <= 0.0:
        return None, None, None
    beta = sxy / sxx
    beta_norm = beta / ys[-1]
    if syy <= 1e-18:
        return 0.0, 0.0, 0.0
    r2 = max(0.0, min(1.0, (sxy * sxy) / (sxx * syy)))
    resi = (ys[-1] - (my + beta * (n - 1 - mx))) / ys[-1]
    return beta_norm, r2, resi


def hv60_from_bars(bars: list[Any], window: int = 60) -> float | None:
    """Annualized historical volatility (decimal) from PIT daily bars."""
    if not isinstance(bars, list) or len(bars) < 21:
        return None
    closes: list[float] = []
    for row in bars[-(window + 5):]:
        if isinstance(row, (list, tuple)) and len(row) >= 2:
            c = (cp.pos_float(row[2]) or cp.pos_float(row[1])) if len(row) >= 4 else cp.pos_float(row[1])
            if c is not None:
                closes.append(c)
    if len(closes) < 21:
        return None
    seg = closes[-(window + 1):]
    lrs = [math.log(b / a) for a, b in zip(seg, seg[1:])]
    n = len(lrs)
    if n < 20:
        return None
    mu = sum(lrs) / n
    var = sum((x - mu) ** 2 for x in lrs) / (n - 1)
    hv = math.sqrt(var * 252.0)
    return round(hv, 4) if (math.isfinite(hv) and 0.0 < hv < 10.0) else None


def _pearson(xs: list[float], ys: list[float]) -> float | None:
    n = len(xs)
    if n < 3 or n != len(ys):
        return None
    mx = sum(xs) / n
    my = sum(ys) / n
    sxx = sum((x - mx) ** 2 for x in xs)
    syy = sum((y - my) ** 2 for y in ys)
    if sxx <= 1e-18 or syy <= 1e-18:
        return None
    sxy = sum((x - mx) * (y - my) for x, y in zip(xs, ys))
    val = sxy / math.sqrt(sxx * syy)
    return max(-1.0, min(1.0, val)) if math.isfinite(val) else None


def alpha158_snapshot(bars: list[Any]) -> dict[str, Any] | None:
    """Qlib Alpha158 deterministic price-volume regime factors from PIT daily bars."""
    if not isinstance(bars, list) or len(bars) < 21:
        return None
    closes: list[float] = []
    vols: list[float] = []
    has_vol = True
    for row in bars[-65:]:
        if not isinstance(row, (list, tuple)) or len(row) < 2:
            continue
        if len(row) >= 4:
            # bars_cache 7-col format: [date, close, adj_close, volume, open, high, low]
            c = cp.pos_float(row[2]) or cp.pos_float(row[1])
            v = _FF(row[3])
        else:
            c = cp.pos_float(row[1])
            v = _FF(row[2]) if len(row) == 3 else None
        if c is None:
            continue
        closes.append(c)
        if v is None or v < 0.0:
            has_vol = False
        else:
            vols.append(v)
    n = len(closes)
    if n < 21:
        return None
    c20 = closes[-20:]
    c60 = closes[-60:] if n >= 60 else closes
    roc20 = (closes[-1] / closes[-21]) - 1.0
    roc60 = ((closes[-1] / closes[-61]) - 1.0) if n >= 61 else None
    beta20, rsqr20, resi20 = _ols_r2_beta(c20)
    lo60, hi60 = min(c60), max(c60)
    rsv60 = ((closes[-1] - lo60) / (hi60 - lo60)) if hi60 > lo60 else 0.5
    rsv60 = max(0.0, min(1.0, rsv60))
    gains = sum(max(0.0, closes[i] - closes[i - 1]) for i in range(n - 20, n))
    losses = sum(max(0.0, closes[i - 1] - closes[i]) for i in range(n - 20, n))
    sumd20 = ((gains - losses) / (gains + losses)) if (gains + losses) > 1e-18 else 0.0
    corr20 = None
    wvma20 = None
    if has_vol and len(vols) == n:
        corr20 = _pearson(c20, [math.log1p(v) for v in vols[-20:]])
        rets = [abs(closes[i] / closes[i - 1] - 1.0) * vols[i] for i in range(n - 20, n)]
        m_r = sum(rets) / len(rets)
        if m_r > 1e-18:
            var_r = sum((x - m_r) ** 2 for x in rets) / len(rets)
            wv = math.sqrt(var_r) / m_r
            if math.isfinite(wv):
                wvma20 = round(min(10.0, wv), 3)
    if beta20 is not None and beta20 > 0 and rsqr20 is not None and rsqr20 >= 0.70:
        tag = "量價齊揚趨勢" if (corr20 is not None and corr20 >= 0.20) else "高線性穩健推進"
    elif rsv60 >= 0.90 and corr20 is not None and corr20 <= -0.15:
        tag = "量價背離警示"
    elif resi20 is not None and resi20 >= 0.08 and rsv60 >= 0.90:
        tag = "短線乖離過熱"
    elif roc20 <= -0.10 and rsv60 <= 0.25:
        tag = "回檔築底觀察"
    else:
        tag = "中性整理"
    out: dict[str, Any] = {
        "roc20": round(roc20, 4),
        "r2": round(rsqr20, 3) if rsqr20 is not None else None,
        "rsv": round(rsv60, 3),
        "sumd": round(sumd20, 3),
        "tag": tag,
    }
    if roc60 is not None and math.isfinite(roc60):
        out["roc60"] = round(roc60, 4)
    if corr20 is not None:
        out["corr"] = round(corr20, 3)
    if wvma20 is not None:
        out["wvma"] = wvma20
    return {k: v for k, v in out.items() if v is not None}


def signal_ic_analysis(preds: dict[str, Any], labels: dict[str, Any]) -> dict[str, float | int | None]:
    """Qlib SigAnaRecord: cross-sectional Pearson IC & Spearman Rank IC."""
    p = _clean_map(preds)
    y = _clean_map(labels)
    keys = sorted(set(p) & set(y))
    n = len(keys)
    if n < 3:
        return {"n": n, "ic": None, "rank_ic": None}
    px = [p[k] for k in keys]
    yx = [y[k] for k in keys]
    ic = _pearson(px, yx)
    ric = _pearson(_avg_ranks(px), _avg_ranks(yx))
    return {
        "n": n,
        "ic": None if ic is None else round(ic, 4),
        "rank_ic": None if ric is None else round(ric, 4),
    }


def icir_summary(ic_series: list[Any] | tuple[Any, ...]) -> dict[str, float | int | None] | None:
    """Qlib SigAnaRecord: time-series IC mean, sample std, ICIR, and positive ratio."""
    if not isinstance(ic_series, (list, tuple)):
        return None
    xs = [fv for x in ic_series if (fv := _FF(x)) is not None and -1.0 <= fv <= 1.0]
    n = len(xs)
    if n < 2:
        return None
    mean = sum(xs) / n
    std = math.sqrt(sum((x - mean) ** 2 for x in xs) / (n - 1))
    raw_icir = (mean / std) if std > 1e-12 else None
    icir = (round(raw_icir, 4) + 0.0) if (raw_icir is not None and math.isfinite(raw_icir)) else None
    return {
        "n": n,
        "ic_mean": round(mean, 4) + 0.0,
        "ic_std": round(std, 4),
        "icir": icir,
        "pos_ratio": round(sum(1 for x in xs if x > 0.0) / n, 4),
    }


def risk_analysis(returns: list[Any], n_periods: int = 252, mode: str = "product") -> dict[str, float | int | None]:
    """Qlib risk_analysis: annualized return, volatility, IR, MaxDD, Calmar, win rate."""
    rs = [fv for x in (returns or ()) if (fv := _FF(x)) is not None]
    n = len(rs)
    if n < 2 or not isinstance(n_periods, int) or isinstance(n_periods, bool) or n_periods <= 0:
        return {"n": n, "ann_ret": None, "vol": None, "ir": None, "max_dd": None, "calmar": None, "win": None}
    if mode not in ("product", "sum"):
        raise ValueError(f"unsupported risk_analysis mode: {mode}")
    win = sum(1 for r in rs if r > 0.0) / n
    if mode == "sum":
        mean_r = sum(rs) / n
        var_r = sum((r - mean_r) ** 2 for r in rs) / (n - 1)
        std_r = math.sqrt(var_r)
        ann_ret = mean_r * n_periods
        vol = std_r * math.sqrt(n_periods)
        cur = 0.0
        peak = 0.0
        mdd = 0.0
        for r in rs:
            cur += r
            if cur > peak:
                peak = cur
            dd = cur - peak
            if dd < mdd:
                mdd = dd
    else:
        if any(r <= -1.0 for r in rs):
            return {"n": n, "ann_ret": None, "vol": None, "ir": None, "max_dd": -1.0, "calmar": None, "win": round(win, 4)}
        log_eq = 0.0
        log_peak = 0.0
        mdd = 0.0
        log_rs: list[float] = []
        for r in rs:
            lr = math.log1p(r)
            log_rs.append(lr)
            log_eq += lr
            if log_eq > log_peak:
                log_peak = log_eq
            dd = math.expm1(log_eq - log_peak)
            if dd < mdd:
                mdd = dd
        ml = log_eq / n
        mean_r = math.expm1(ml) if ml < 700.0 else math.inf
        std_r = math.sqrt(sum((x - ml) ** 2 for x in log_rs) / (n - 1))
        ann_log = ml * n_periods
        ann_ret = math.expm1(ann_log) if ann_log < 700.0 else math.inf
        vol = std_r * math.sqrt(n_periods)
    ir = (mean_r / std_r * math.sqrt(n_periods)) if std_r > 1e-12 else None
    calmar = (ann_ret / abs(mdd)) if mdd < -1e-12 else None
    return {
        "n": n,
        "ann_ret": round(ann_ret, 4) if math.isfinite(ann_ret) else None,
        "vol": round(vol, 4) if math.isfinite(vol) else None,
        "ir": round(ir, 3) if ir is not None and math.isfinite(ir) else None,
        "max_dd": round(mdd, 4) if math.isfinite(mdd) else None,
        "calmar": round(calmar, 3) if calmar is not None and math.isfinite(calmar) else None,
        "win": round(win, 4),
    }


def topk_dropout_plan(
    current_held: list[str],
    scored_ranked: list[str],
    *,
    topk: int = 20,
    n_drop: int = 3,
    hold_thresh: int = 5,
    held_days: dict[str, int] | None = None,
    hard_exit: set[str] | None = None,
) -> dict[str, Any]:
    """Qlib TopkDropoutStrategy with Serenity hard-exit override and churn cap."""
    if not isinstance(topk, int) or isinstance(topk, bool) or topk < 0:
        raise ValueError("topk must be non-negative int")
    if not isinstance(n_drop, int) or isinstance(n_drop, bool) or n_drop < 0:
        raise ValueError("n_drop must be non-negative int")
    if not isinstance(hold_thresh, int) or isinstance(hold_thresh, bool) or hold_thresh < 0:
        raise ValueError("hold_thresh must be non-negative int")
    hard = {str(s).upper() for s in (hard_exit or ())}
    universe = list(dict.fromkeys(str(s).upper() for s in (scored_ranked or ()) if str(s).upper() not in hard))
    rank_pos = {s: i for i, s in enumerate(universe)}
    held_clean = list(dict.fromkeys(str(s).upper() for s in (current_held or ())))
    days_map = {str(k).upper(): int(v) for k, v in (held_days or {}).items() if isinstance(v, int) and not isinstance(v, bool)}
    forced = [s for s in held_clean if s in hard or s not in rank_pos]
    surviving = [s for s in held_clean if s in rank_pos]
    # Rank surviving holdings worst-first (descending rank_pos)
    surviving_sorted = sorted(surviving, key=lambda s: rank_pos[s])
    # Candidates not currently held
    unheld = [s for s in universe if s not in set(surviving)]
    # Eligible for voluntary drop: held >= hold_thresh days, and strictly worse than best unheld
    target_n = min(topk, len(universe))
    # First drop excess if surviving > target_n (worst first, obeying hold_thresh if possible, else worst)
    voluntary_drops: list[str] = []
    if len(surviving_sorted) > target_n:
        excess = len(surviving_sorted) - target_n
        voluntary_drops.extend(surviving_sorted[-excess:])
        surviving_sorted = surviving_sorted[:-excess]
    # Standard Qlib TopkDropout: replace at most n_drop worst eligible holdings that rank below incoming top buys
    elig_drop = [s for s in reversed(surviving_sorted) if days_map.get(s, hold_thresh) >= hold_thresh]
    # Incoming pool limited to top (n_drop + shortfall) unheld
    shortfall = max(0, target_n - len(surviving_sorted))
    swaps = 0
    kept = list(surviving_sorted)
    bought = list(unheld[:shortfall])
    rem_unheld = unheld[shortfall:]
    for cand_sell in elig_drop:
        if swaps >= n_drop or not rem_unheld:
            break
        best_buy = rem_unheld[0]
        if rank_pos[best_buy] < rank_pos[cand_sell]:
            kept.remove(cand_sell)
            voluntary_drops.append(cand_sell)
            bought.append(best_buy)
            rem_unheld = rem_unheld[1:]
            swaps += 1
        else:
            break
    final = sorted(kept + bought, key=lambda s: rank_pos[s])[:target_n]
    turnover = (len(forced) + len(voluntary_drops)) / max(1, target_n) if current_held else 0.0
    return {
        "target": final,
        "forced_exit": forced,
        "dropped": voluntary_drops,
        "bought": bought,
        "voluntary_swaps": swaps,
        "turnover": round(turnover, 4),
    }


def reverse_dcf_implied_growth(
    ev_to_fcf: Any,
    wacc: float = 0.10,
    g_term: float = 0.03,
    years: int = 5,
) -> float | None:
    """Solve 2-stage DCF multiple M(g) = ev_to_fcf for 5Y implied FCF CAGR in [-0.50, 1.50]."""
    m = cp.pos_float(ev_to_fcf)
    r = _FF(wacc)
    gt = _FF(g_term)
    if (
        m is None
        or not (0.5 <= m <= 500.0)
        or r is None
        or gt is None
        or r <= 0.0
        or r <= gt
        or gt <= -0.5
        or not isinstance(years, int)
        or isinstance(years, bool)
        or not (1 <= years <= 15)
    ):
        return None

    inv_r = 1.0 / (1.0 + r)
    tv_k = (1.0 + gt) / (r - gt)

    def _mult_and_deriv(g: float) -> tuple[float, float]:
        q = (1.0 + g) * inv_r
        pv = 0.0
        dpv = 0.0
        cur = 1.0
        for k in range(1, years + 1):
            dpv += k * cur
            cur *= q
            pv += cur
        tv = cur * tv_k
        dtv = (years * (cur / q) * tv_k) if q > 0.0 else 0.0
        return pv + tv, (dpv + dtv) * inv_r

    lo, hi = -0.50, 1.50
    f_lo, _ = _mult_and_deriv(lo)
    f_hi, _ = _mult_and_deriv(hi)
    if m < f_lo or m > f_hi:
        return None
    x = 0.5 * (lo + hi)
    for _ in range(24):
        fx, dfx = _mult_and_deriv(x)
        diff = fx - m
        if abs(diff) <= 1e-11:
            break
        if diff < 0.0:
            lo = x
        else:
            hi = x
        nx = x - diff / dfx if dfx > 1e-15 else 0.5 * (lo + hi)
        x = nx if lo < nx < hi else 0.5 * (lo + hi)
        if hi - lo <= 1e-10:
            break
    res = round(x, 4) + 0.0
    return res if math.isfinite(res) else None


def forensic_quality_score(metrics: dict[str, Any] | None) -> dict[str, Any] | None:
    """Deterministic Piotroski-inspired 9-point financial health & accrual quality check."""
    if not isinstance(metrics, dict) or not metrics:
        return None
    checks: list[bool] = []
    roic = _FF(metrics.get("roic"))
    iroic = _FF(metrics.get("iroic"))
    ni = _FF(metrics.get("ni"))
    if ni is None:
        ni = _FF(metrics.get("ni_ttm"))
    ebit = _FF(metrics.get("ebit_ttm"))
    ofcf = _FF(metrics.get("owner_fcf_margin"))
    fcfm = _FF(metrics.get("fcf_margin"))
    fcf_ni = _FF(metrics.get("fcf_ni"))
    if fcf_ni is None:
        fcf_ni = _FF(metrics.get("cfo_to_ni"))
    sloan = _FF(metrics.get("sloan_accrual"))
    gm = _FF(metrics.get("gross_margin"))
    yoy = _FF(metrics.get("yoy"))
    nc = _FF(metrics.get("net_cash_usd"))
    nd_ebit = _FF(metrics.get("net_debt_ebit"))
    if nd_ebit is None:
        nd_ebit = _FF(metrics.get("nde"))
    icov = _FF(metrics.get("interest_coverage"))
    sy = _FF(metrics.get("shares_yoy"))

    if roic is not None:
        checks.append(roic > 0.0)
    elif ni is not None:
        checks.append(ni > 0.0)
    if ofcf is not None:
        checks.append(ofcf > 0.0)
    elif fcfm is not None:
        checks.append(fcfm > 0.0)
    if fcf_ni is not None:
        checks.append(fcf_ni >= 0.80)
    elif sloan is not None:
        checks.append(sloan <= 0.05)
    if gm is not None:
        checks.append(gm >= 0.35)
    if yoy is not None:
        checks.append(yoy >= 0.10)
    if nc is not None:
        checks.append(nc >= 0.0)
    elif nd_ebit is not None:
        checks.append(nd_ebit <= 1.5)
    if icov is not None:
        checks.append(icov >= 5.0 or (nc is not None and nc > 0.0 and (ebit is None or ebit > 0.0)))
    elif nc is not None and nc >= 0.0:
        checks.append(True)
    if sy is not None:
        checks.append(sy <= 0.02)
    if roic is not None or iroic is not None:
        checks.append((roic is not None and roic >= 0.15) or (iroic is not None and iroic >= 0.15))

    n = len(checks)
    if n < 4:
        return None
    f = sum(1 for c in checks if c)
    ratio = f / n
    grade = "強健" if ratio >= 0.78 else ("穩健" if ratio >= 0.56 else ("警戒" if ratio >= 0.34 else "脆弱"))
    return {"f": f, "n": n, "grade": grade}


def committee_synthesis(
    serenity_ok: bool | None,
    buffett_ok: bool | None,
    qlib_ok: bool | None,
    forensic_ok: bool | None,
    hv60: Any = None,
    veto: bool = False,
) -> dict[str, Any] | None:
    """TradingAgents-style 4-lens synthesis (Serenity-first) + volatility-targeted risk tier."""
    hv = cp.pos_float(hv60)
    if hv is not None and hv >= 10.0:
        hv = None
    risk_tier = (
        None
        if hv is None
        else ("低波核心" if hv < 0.25 else ("標準波動" if hv < 0.45 else ("高波控倉" if hv < 0.70 else "極高波警戒")))
    )
    if veto:
        return {"v": 0, "t": 4, "cv": "Serenity 否決", "rt": "觀察避開"}
    lenses = [x for x in (serenity_ok, buffett_ok, qlib_ok, forensic_ok) if isinstance(x, bool)]
    t = len(lenses)
    if t < 2:
        return {"v": 0, "t": 0, "cv": None, "rt": risk_tier} if risk_tier else None
    v = sum(1 for x in lenses if x)
    if serenity_ok is False and v >= t - 1:
        lbl = f"成長未達 {v}/{t}"
    elif v == t:
        lbl = f"四維共振 {v}/{t}" if t == 4 else f"多維共振 {v}/{t}"
    elif v >= t - 1 and v >= 2:
        lbl = f"多維偏多 {v}/{t}"
    elif v * 2 >= t:
        lbl = f"訊號分歧 {v}/{t}"
    else:
        lbl = f"防禦觀察 {v}/{t}"
    return {"v": v, "t": t, "cv": lbl, "rt": risk_tier}
