# Live Receipt / 正式線現況帳本 (repo v17.1.0; live v17.0.0)

Facts only. Procedures: [RUNBOOK](../RUNBOOK.md). History: [CHANGELOG](../CHANGELOG.md) (history lives in Git; older v3.4.2 status: `git show 38860e7:state/STATUS.md`). A file in Git never proves a deployment.

- **Live production**: **v17.0.0**, release commit `a8a2dfc5` (tag `v17.0.0`, `zip_sha256` `6ce2ddd2`, prior `v16.1.0` `12577def` / Worker `5cda7c4e`), Worker `e1337d47` (`17ms` startup), live sealed `run_id` `20261221T073340Z-81305822c804` (`33` objects `READBACK_CONFIRMED`, `48,014` global / `2,381` TW names `0` leaks, `26,013` 9-market prices `<= 243,576 B`, dual System One gate `CLEAN`), `VERIFY PASS checks=40`, `/health` `200 OK` (`product_version: "17.0.0"`), KV `livecheck` `15` run keys (`writes=0`), `put-ledger` `95/600`, `0` new KV keys, `PUTS_PER_CYCLE == 102`, `ACCOUNT_WORST == 870`.
- **Repo candidate**: **v17.1.0** (branch `v17.1.0`, not deployed): MOPS 12-sector quarterly, TAIFEX dynamic underlyings, zero-stale caches, auto bottleneck pool, optional EDINET/OpenDART, Korean EN names. Live stays v17.0.0 until an authorized rollout receipt.
- **Owner decisions (D1-D5)**: D1 `R5_TOP20` research-only; D2 market cap `630`; D3 Yahoo rights-gated; D4/D5 global Serenity Top20 + 10 buffer (`active_pool.json`), non-target-price research only (非目標價公開研究).
- **Authorization**: GitHub `main`, remote tags, releases, and live mutations require explicit operator authorization.
