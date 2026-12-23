# Live Receipt / 正式線現況帳本 (repo v19.2.1; live v19.2.1)

Facts only. Procedures: [RUNBOOK](../RUNBOOK.md). History: [CHANGELOG](../CHANGELOG.md) (history lives in Git; older v3.4.2 status: `git show 38860e7:state/STATUS.md`). A file in Git never proves a deployment.

- **Live production**: **v19.2.1**, release commit `ceb4eb2a` (tag `v19.2.1`, `zip_sha256` `ef53863e`, `manifest_sha256` `7f6be5ed`, prior `v19.2.0` `aaa8da31` / Worker `403f1382`), Worker `5d20fceb`, `/health` `200 OK` (`product_version: "19.2.1"`), `INSTALL PASS` & `VERIFY PASS checks=39 mode=active used=34` (collector enabled, `runtime_files=41990`).
- **Standby failover**: private repo `always7895/ii-standby` (`6505cc7`: Node 22, `led.init`+`led.enable`, 15h fail-closed, Worker tag pin, pre-publish `gt20>=15`/`rdr>=5` gate, `User-Agent` header, `s1-seed.tar.gz` `3.04 MB`, all 3 Secrets verified `HTTP 200` on run `51238469630`).
- **Verification**: `ce70`/`ce93` and docs gate PASS (`695` pytest / `161` vitest / `tsc` 0); dual-model Round-2 read-only `GO + GO` on `b610e301`.
- **Owner decisions (D1-D5)**: D1 `R5_TOP20` research-only; D2 market cap `630`; D3 Yahoo rights-gated; D4/D5 global Serenity Top20 + 10 buffer (`active_pool.json`), non-target-price research only (非目標價公開研究).
- **Authorization**: GitHub `main`, remote tags, releases, and live mutations require explicit operator authorization.
