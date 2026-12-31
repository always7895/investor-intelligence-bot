from __future__ import annotations
import math
from statistics import median
import core_primitives as cp
MAD_SCALE = 1.4826
_FF, _PF = cp.finite_float, cp.pos_float
_clean_map = lambda vs: {str(k): fv for k, v in vs.items() if (fv := _FF(v)) is not None} if isinstance(vs, dict) else {}
_ok_int = lambda v, lo=0: isinstance(v, int) and not isinstance(v, bool) and v >= lo
def cs_robust_zscore(values, clip=3.0):
 clean, c = _clean_map(values), _FF(clip)
 if not clean or c is None or c <= 0.: return {}
 if len(clean) < 3: return dict.fromkeys(clean, 0.)
 xs = list(clean.values()); med = float(median(xs))
 mad = float(median(abs(x - med) for x in xs)) * MAD_SCALE
 if not math.isfinite(mad) or mad <= 1e-12: return dict.fromkeys(clean, 0.)
 out = {}
 for k, x in clean.items():
  z = (x - med) / mad
  z = max(-c, min(c, z if math.isfinite(z) else (c if x > med else -c)))
  out[k] = 0. if abs(z) < 1e-12 else round(z, 4)
 return out
def _avg_ranks(xs):
 n = len(xs); order = sorted(range(n), key=xs.__getitem__); ranks = [0.] * n; i = 0
 while i < n:
  j = i + 1
  while j < n and xs[order[j]] == xs[order[i]]: j += 1
  avg = (i + j - 1) * .5
  for k in range(i, j): ranks[order[k]] = avg
  i = j
 return ranks
def cs_rank_norm(values):
 clean = _clean_map(values); n = len(clean)
 if not n: return {}
 if n == 1: return {next(iter(clean)): 0.}
 ks = list(clean); d = float(n - 1)
 return {k: round(2. * r / d - 1., 4) for k, r in zip(ks, _avg_ranks([clean[k] for k in ks]))}
_SB_SPECS = (("yoy", .24, False), ("gross_margin", .16, False), ("shares_yoy", .12, True), ("roic", .18, False), ("iroic", .08, False), ("owner_fcf_margin", .14, False), ("interest_coverage", .08, False))
def cs_serenity_buffett_composite(members):
 if not isinstance(members, list) or not members: return {}
 by_sym = {str(m["symbol"]).upper(): m for m in members if isinstance(m, dict) and m.get("symbol")}
 if len(by_sym) < 3: return {}
 z_tabs = []
 for f, w, inv in _SB_SPECS:
  raw = {s: (-v if inv else v) for s, m in by_sym.items() if (v := _FF(m.get(f))) is not None}
  if len(raw) >= 3: z_tabs.append((w, cs_robust_zscore(raw, 3.)))
 if not z_tabs: return {}
 comp = {}
 for s in by_sym:
  ws = sum(w for w, zt in z_tabs if s in zt)
  if ws >= .3:
   z = max(-3., min(3., sum(w * zt[s] for w, zt in z_tabs if s in zt) / ws))
   comp[s] = 0. if abs(z) < 1e-12 else round(z, 3)
 if not comp: return {}
 rnk = cs_rank_norm(comp)
 return {s: {"z": comp[s], "pct": round((rnk[s] + 1.) * 50., 1)} for s in comp}
def _ols_r2_beta(ys):
 n = len(ys)
 if n < 5 or ys[-1] <= 0.: return None, None, None
 mx, my, sxx = (n - 1) * .5, sum(ys) / n, n * (n * n - 1) / 12.
 if sxx <= 0.: return None, None, None
 syy = sum((y - my) ** 2 for y in ys)
 sxy = sum((i - mx) * (y - my) for i, y in enumerate(ys))
 if syy <= 1e-18: return 0., 0., 0.
 b = sxy / sxx
 return b / ys[-1], max(0., min(1., sxy * sxy / (sxx * syy))), (ys[-1] - (my + b * (n - 1 - mx))) / ys[-1]
def hv60_from_bars(bars, window=60):
 if not isinstance(bars, list) or len(bars) < 21: return None
 cs = [c for r in bars[-(window + 5):] if isinstance(r, (list, tuple)) and len(r) >= 2 and (c := (_PF(r[2]) or _PF(r[1])) if len(r) >= 4 else _PF(r[1])) is not None]
 if len(cs) < 21: return None
 seg = cs[-(window + 1):]; lrs = [math.log(b / a) for a, b in zip(seg, seg[1:])]; n = len(lrs)
 if n < 20: return None
 mu = sum(lrs) / n; hv = math.sqrt(sum((x - mu) ** 2 for x in lrs) / (n - 1) * 252.)
 return round(hv, 4) if math.isfinite(hv) and 0. < hv < 10. else None
def _pearson(xs, ys):
 n = len(xs)
 if n < 3 or n != len(ys): return None
 mx, my = sum(xs) / n, sum(ys) / n
 sxx, syy = sum((x - mx) ** 2 for x in xs), sum((y - my) ** 2 for y in ys)
 if sxx <= 1e-18 or syy <= 1e-18: return None
 v = sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / math.sqrt(sxx * syy)
 return max(-1., min(1., v)) if math.isfinite(v) else None
def alpha158_snapshot(bars):
 if not isinstance(bars, list) or len(bars) < 21: return None
 cs, vs, has_v = [], [], True
 for r in bars[-65:]:
  if not isinstance(r, (list, tuple)) or len(r) < 2: continue
  c = (_PF(r[2]) or _PF(r[1])) if len(r) >= 4 else _PF(r[1])
  if c is None: continue
  v = _FF(r[3]) if len(r) >= 4 else (_FF(r[2]) if len(r) == 3 else None)
  cs.append(c)
  if v is None or v < 0.: has_v = False
  else: vs.append(v)
 n = len(cs)
 if n < 21: return None
 c20, c60 = cs[-20:], cs[-60:] if n >= 60 else cs
 roc20, roc60 = cs[-1] / cs[-21] - 1., (cs[-1] / cs[-61] - 1.) if n >= 61 else None
 b20, r2, res20 = _ols_r2_beta(c20)
 lo, hi = min(c60), max(c60)
 rsv = max(0., min(1., (cs[-1] - lo) / (hi - lo) if hi > lo else .5))
 g = sum(max(0., cs[i] - cs[i - 1]) for i in range(n - 20, n))
 l = sum(max(0., cs[i - 1] - cs[i]) for i in range(n - 20, n))
 sumd = (g - l) / (g + l) if g + l > 1e-18 else 0.
 corr = wvma = None
 if has_v and len(vs) == n:
  corr = _pearson(c20, [math.log1p(v) for v in vs[-20:]])
  rs = [abs(cs[i] / cs[i - 1] - 1.) * vs[i] for i in range(n - 20, n)]
  mr = sum(rs) / len(rs)
  if mr > 1e-18 and math.isfinite(wv := math.sqrt(sum((x - mr) ** 2 for x in rs) / len(rs)) / mr):
   wvma = round(min(10., wv), 3)
 tag = ("量價齊揚趨勢" if corr is not None and corr >= .2 else "高線性穩健推進") if b20 is not None and b20 > 0 and r2 is not None and r2 >= .7 else "量價背離警示" if rsv >= .9 and corr is not None and corr <= -.15 else "短線乖離過熱" if res20 is not None and res20 >= .08 and rsv >= .9 else "回檔築底觀察" if roc20 <= -.1 and rsv <= .25 else "中性整理"
 out = {"roc20": round(roc20, 4), "r2": round(r2, 3) if r2 is not None else None, "rsv": round(rsv, 3), "sumd": round(sumd, 3), "tag": tag, "roc60": round(roc60, 4) if roc60 is not None and math.isfinite(roc60) else None, "corr": round(corr, 3) if corr is not None else None, "wvma": wvma}
 return {k: v for k, v in out.items() if v is not None}
def signal_ic_analysis(preds, labels):
 p, y = _clean_map(preds), _clean_map(labels); ks = sorted(set(p) & set(y)); n = len(ks)
 if n < 3: return {"n": n, "ic": None, "rank_ic": None}
 px, yx = [p[k] for k in ks], [y[k] for k in ks]
 ic, ric = _pearson(px, yx), _pearson(_avg_ranks(px), _avg_ranks(yx))
 return {"n": n, "ic": None if ic is None else round(ic, 4), "rank_ic": None if ric is None else round(ric, 4)}
def icir_summary(ic_series):
 if not isinstance(ic_series, (list, tuple)): return None
 xs = [fv for x in ic_series if (fv := _FF(x)) is not None and -1. <= fv <= 1.]; n = len(xs)
 if n < 2: return None
 mu = sum(xs) / n; sd = math.sqrt(sum((x - mu) ** 2 for x in xs) / (n - 1))
 ri = (mu / sd) if sd > 1e-12 else None
 return {"n": n, "ic_mean": round(mu, 4) + 0., "ic_std": round(sd, 4), "icir": (round(ri, 4) + 0.) if ri is not None and math.isfinite(ri) else None, "pos_ratio": round(sum(1 for x in xs if x > 0.) / n, 4)}
def drawdown_recovery_stats(nav_series):
 if not isinstance(nav_series, (list, tuple)): return None
 xs = [v for x in nav_series if (v := _PF(x)) is not None]; n = len(xs)
 if n < 2: return None
 pk = mdd = dd = sq = 0.; tuw = tmax = 0
 for x in xs:
  if x >= pk: pk, dd, tuw = x, 0., 0
  else:
   dd = x / pk - 1.; sq += dd * dd; tuw += 1
   if dd < mdd: mdd = dd
   if tuw > tmax: tmax = tuw
 return {"n": n, "max_dd": round(mdd, 4) + 0., "cur_dd": round(dd, 4) + 0., "tuw_max": tmax, "tuw_cur": tuw, "ulcer": round(math.sqrt(sq / n), 4) + 0.}
def risk_analysis(returns, n_periods=252, mode="product"):
 rs = [fv for x in (returns or ()) if (fv := _FF(x)) is not None]; n = len(rs)
 empty = {"n": n, "ann_ret": None, "vol": None, "ir": None, "max_dd": None, "calmar": None, "win": None}
 if n < 2 or not _ok_int(n_periods, 1): return empty
 if mode not in ("product", "sum"): raise ValueError(f"unsupported risk_analysis mode: {mode}")
 win = sum(1 for r in rs if r > 0.) / n
 if mode == "sum":
  mr = sum(rs) / n; sr = math.sqrt(sum((r - mr) ** 2 for r in rs) / (n - 1))
  ar, vol, cur, pk, mdd = mr * n_periods, sr * math.sqrt(n_periods), 0., 0., 0.
  for r in rs: cur += r; pk = max(pk, cur); mdd = min(mdd, cur - pk)
 else:
  if any(r <= -1. for r in rs): return {**empty, "max_dd": -1., "win": round(win, 4)}
  le = lp = mdd = 0.; lrs = []
  for r in rs: lr = math.log1p(r); lrs.append(lr); le += lr; lp = max(lp, le); mdd = min(mdd, math.expm1(le - lp))
  ml = le / n; mr = math.expm1(ml) if ml < 700. else math.inf
  sr = math.sqrt(sum((x - ml) ** 2 for x in lrs) / (n - 1))
  al = ml * n_periods; ar, vol = math.expm1(al) if al < 700. else math.inf, sr * math.sqrt(n_periods)
 ir = (mr / sr * math.sqrt(n_periods)) if sr > 1e-12 else None
 cal = (ar / abs(mdd)) if mdd < -1e-12 else None
 rf = lambda v, d: round(v, d) if v is not None and math.isfinite(v) else None
 return {"n": n, "ann_ret": rf(ar, 4), "vol": rf(vol, 4), "ir": rf(ir, 3), "max_dd": rf(mdd, 4), "calmar": rf(cal, 3), "win": round(win, 4)}
def topk_dropout_plan(current_held, scored_ranked, *, topk=20, n_drop=3, hold_thresh=5, held_days=None, hard_exit=None):
 for nm, v in (("topk", topk), ("n_drop", n_drop), ("hold_thresh", hold_thresh)):
  if not _ok_int(v): raise ValueError(f"{nm} must be non-negative int")
 hard = {str(s).upper() for s in (hard_exit or ())}
 univ = list(dict.fromkeys(u for s in (scored_ranked or ()) if (u := str(s).upper()) not in hard))
 rpos = {s: i for i, s in enumerate(univ)}
 held = list(dict.fromkeys(str(s).upper() for s in (current_held or ())))
 dmap = {str(k).upper(): int(v) for k, v in (held_days or {}).items() if isinstance(v, int) and not isinstance(v, bool)}
 forced = [s for s in held if s in hard or s not in rpos]
 surv = sorted((s for s in held if s in rpos), key=rpos.__getitem__)
 unheld = [s for s in univ if s not in set(surv)]
 tn, drops = min(topk, len(univ)), []
 if len(surv) > tn:
  ex = len(surv) - tn; drops.extend(surv[-ex:]); surv = surv[:-ex]
 elig = [s for s in reversed(surv) if dmap.get(s, hold_thresh) >= hold_thresh]
 sf = max(0, tn - len(surv))
 swaps, kept, bought, rem = 0, list(surv), list(unheld[:sf]), unheld[sf:]
 for sell in elig:
  if swaps >= n_drop or not rem or rpos[rem[0]] >= rpos[sell]: break
  kept.remove(sell); drops.append(sell); bought.append(rem[0]); rem = rem[1:]; swaps += 1
 return {"target": sorted(kept + bought, key=rpos.__getitem__)[:tn], "forced_exit": forced, "dropped": drops, "bought": bought, "voluntary_swaps": swaps, "turnover": round((len(forced) + len(drops)) / max(1, tn) if current_held else 0., 4)}
def reverse_dcf_implied_growth(ev_to_fcf, wacc=0.10, g_term=0.03, years=5):
 m, r, gt = _PF(ev_to_fcf), _FF(wacc), _FF(g_term)
 if m is None or not (.5 <= m <= 500.) or r is None or gt is None or r <= 0. or r <= gt or gt <= -.5 or not _ok_int(years, 1) or years > 15: return None
 ir, tk = 1. / (1. + r), (1. + gt) / (r - gt)
 def fn(g):
  q, pv, dpv, cur = (1. + g) * ir, 0., 0., 1.
  for k in range(1, years + 1): dpv += k * cur; cur *= q; pv += cur
  return pv + cur * tk, (dpv + (years * (cur / q) * tk if q > 0. else 0.)) * ir
 lo, hi = -.5, 1.5
 if m < fn(lo)[0] or m > fn(hi)[0]: return None
 x = .5 * (lo + hi)
 for _ in range(24):
  fx, dfx = fn(x); df = fx - m
  if abs(df) <= 1e-11: break
  if df < 0.: lo = x
  else: hi = x
  nx = x - df / dfx if dfx > 1e-15 else .5 * (lo + hi)
  x = nx if lo < nx < hi else .5 * (lo + hi)
  if hi - lo <= 1e-10: break
 res = round(x, 4) + 0.
 return res if math.isfinite(res) else None
def forensic_quality_score(metrics):
 if not isinstance(metrics, dict) or not metrics: return None
 g = lambda *ks: next((v for k in ks if (v := _FF(metrics.get(k))) is not None), None)
 roic, iroic, ni, ebit, ofcf, fcfm = g("roic"), g("iroic"), g("ni", "ni_ttm"), g("ebit_ttm"), g("owner_fcf_margin"), g("fcf_margin")
 fni, sloan, gm, yoy, nc, nde, icov, sy = g("fcf_ni", "cfo_to_ni"), g("sloan_accrual"), g("gross_margin"), g("yoy"), g("net_cash_usd"), g("net_debt_ebit", "nde"), g("interest_coverage"), g("shares_yoy")
 cs = [v for ok, v in (
  (roic is not None, roic is not None and roic > 0.) if roic is not None else (ni is not None, ni is not None and ni > 0.),
  (ofcf is not None, ofcf is not None and ofcf > 0.) if ofcf is not None else (fcfm is not None, fcfm is not None and fcfm > 0.),
  (fni is not None, fni is not None and fni >= .8) if fni is not None else (sloan is not None, sloan is not None and sloan <= .05),
  (gm is not None, gm is not None and gm >= .35),
  (yoy is not None, yoy is not None and yoy >= .10),
  (nc is not None, nc is not None and nc >= 0.) if nc is not None else (nde is not None, nde is not None and nde <= 1.5),
  (icov is not None, icov is not None and (icov >= 5. or (nc is not None and nc > 0. and (ebit is None or ebit > 0.)))) if icov is not None else (nc is not None and nc >= 0., True),
  (sy is not None, sy is not None and sy <= .02),
  (roic is not None or iroic is not None, (roic is not None and roic >= .15) or (iroic is not None and iroic >= .15)),
  ) if ok]
 n = len(cs)
 if n < 4: return None
 f = sum(1 for c in cs if c); rt = f / n
 return {"f": f, "n": n, "grade": "強健" if rt >= .78 else "穩健" if rt >= .56 else "警戒" if rt >= .34 else "脆弱"}
def committee_synthesis(serenity_ok, buffett_ok, qlib_ok, forensic_ok, hv60=None, veto=False):
 hv = _PF(hv60); hv = None if hv is not None and hv >= 10. else hv
 rt = None if hv is None else ("低波核心" if hv < .25 else "標準波動" if hv < .45 else "高波控倉" if hv < .7 else "極高波警戒")
 if veto: return {"v": 0, "t": 4, "cv": "Serenity 否決", "rt": "觀察避開"}
 ls = [x for x in (serenity_ok, buffett_ok, qlib_ok, forensic_ok) if isinstance(x, bool)]; t = len(ls)
 if t < 2: return {"v": 0, "t": 0, "cv": None, "rt": rt} if rt else None
 v = sum(1 for x in ls if x)
 lbl = f"成長未達 {v}/{t}" if serenity_ok is False and v >= t - 1 else (f"四維共振 {v}/{t}" if t == 4 else f"多維共振 {v}/{t}") if v == t else f"多維偏多 {v}/{t}" if v >= t - 1 and v >= 2 else f"訊號分歧 {v}/{t}" if v * 2 >= t else f"防禦觀察 {v}/{t}"
 return {"v": v, "t": t, "cv": lbl, "rt": rt}
