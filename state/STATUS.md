# Live Receipt / 正式線現況帳本

Facts only. Procedures: [RUNBOOK](../RUNBOOK.md). History: [CHANGELOG](../CHANGELOG.md) (history lives in Git; older v3.4.2 status: `git show 38860e7:state/STATUS.md`). A file in Git never proves a deployment.

- **Live production**: **v16.1.0**, release commit `12577def` (tag `v16.1.0`, `zip_sha256` `bc7bcd2b`), Worker `5cda7c4e` (`5ms` startup), sealed `run_id` `20261221T025859Z-81305822c804`, `VERIFY PASS checks=40`, `/health` `200 OK`, KV `livecheck` `15` run keys (`writes=0`), `0` new KV keys, `PUTS_PER_CYCLE == 102`, `ACCOUNT_WORST == 870`.
- **Owner decisions (D1-D5)**: D1 `R5_TOP20` research-only; D2 market cap `630`; D3 Yahoo rights-gated; D4/D5 global Serenity Top20 + 10 buffer (`active_pool.json`), non-target-price research only (非目標價公開研究).
- **Authorization**: GitHub `main`, remote tags, releases, and live mutations require explicit operator authorization.
