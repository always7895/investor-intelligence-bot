# Live Receipt / 正式線現況帳本 (repo v19.0.0; live v18.0.0)

Facts only. Procedures: [RUNBOOK](../RUNBOOK.md). History: [CHANGELOG](../CHANGELOG.md) (history lives in Git; older v3.4.2 status: `git show 38860e7:state/STATUS.md`). A file in Git never proves a deployment.

- **Live production**: **v18.0.0**, release commit `18a527b4` (tag `v18.0.0`, `zip_sha256` `f1c6550e`, prior `v17.1.1` `fb18ec08` / Worker `b6f96bba`), Worker `b2775011`, `/health` `200 OK` (`product_version: "18.0.0"`), `VERIFY PASS checks=40 mode=active`, live KV `run_id` `20261222T011932Z-ee52b8767fa8` (`33` objects, `PUBLISHED_READBACK_CONFIRMED`, `real_sync: true`, livecheck `writes=0`), System One `CLEAN` (`standalone_deterministic` fallback), `gt20`/`rdr`/`bnk` `asof=2026-12-21` (`ma` none: no later close), `SNDK` `自 2025-02 起約 22 月（股價歷史不足兩年）`, `_s1_pit=(0, 0)`, `0` TW leaks.
- **Verification**: `ce70`/`ce93` and docs gate PASS; dual-model Round-3 read-only `GO + GO` on `49389b7f`. Power loss after install zeroed 461 files; restored byte-exact.
- **Owner decisions (D1-D5)**: D1 `R5_TOP20` research-only; D2 market cap `630`; D3 Yahoo rights-gated; D4/D5 global Serenity Top20 + 10 buffer (`active_pool.json`), non-target-price research only (非目標價公開研究).
- **Authorization**: GitHub `main`, remote tags, releases, and live mutations require explicit operator authorization.
