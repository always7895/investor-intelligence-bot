# v15.0.0 形式化不變量證明 / Formal Invariants Proof

結論：`Theorem 1-75` 與 `PF-1..24` 由 [test_v1400_properties_and_proofs.py](../tests/test_v1400_properties_and_proofs.py) 以 SymPy 符號證明、有限狀態窮舉與隨機性質測試機械驗證；`PROPERTY_FAMILIES` 串聯 [test_security_and_invariants.py](../tests/test_security_and_invariants.py) 與 [v1400-properties-and-bottleneck.test.ts](../cloud/test/v1400-properties-and-bottleneck.test.ts)。`T1-60` 逐條陳述見 `git show a4803846:reports/V400-FORMAL-INVARIANTS-PROOF.md`。

## T61-T75 (v15.0.0)

T61 interest-windfall cut bounded (`<= 0.06*cash - 0.04*rev`) and 1-homogeneous across Py/TS (`max(II, NI - max(EBIT, 0), 0)`); T62 backed inventory gap `_wcr(g_inv, g_backed)` $C^0$ at `0` and monotone non-increasing in demand backing across all `g`; T63 `sticky_rank` bounded inversion and idempotence; T64 mirage clamp $C^0$ over `(c >= 2, e < 0.05)` with `e >= -0.9` floor; T65 discrete split-step (`kappa_px <= 0.80` or `>= 1.25`) dilution calibration equals `delta` without `<20%` cash-dividend aliasing (sub-25% bonus issues require `|IssuanceOfCapitalStock| <= 0.01*Equity`); T66 4Q TTM daily-rate invariance; T67 pending M&A targets never leak; T68 dedupe closure (exact ISIN/CIK/ADR/root) and permutation invariance; T69 synthetic GM truth table; T70 PIT zero lookahead; T71 BS bounds, put-call parity, butterfly convexity; T72 off-slot convergence and 64 KiB log tail; T73 quota gate before claim; T74 `ACCOUNT_WORST == 870 <= 950`; T75 retired-field projection idempotent.

## PF-1..24

PF-1..12：PIT 因果、幣別齊次、v5 連續、Serenity 歸類與去重、遲滯、拆股免疫、否決格、期權隔離、102-PUT 原子發布、公平排程、跨層同構、超集掃描。PF-13..24 對應 CE-V14-34..43、A15 與 v14.5.x 歷史缺陷家族。
