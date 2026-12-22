# Live Receipt / 正式線現況帳本 (repo v19.2.0; live v19.0.0)

Facts only. Procedures: [RUNBOOK](../RUNBOOK.md). History: [CHANGELOG](../CHANGELOG.md) (history lives in Git; older v3.4.2 status: `git show 38860e7:state/STATUS.md`). A file in Git never proves a deployment.

- **Live production**: **v19.0.0**, release commit `fe5ecf7f` (tag `v19.0.0`, `zip_sha256` `bf369d27`, `manifest_sha256` `4821eadf`, prior `v18.0.0` `18a527b4` / Worker `b2775011`), Worker `49f58253`, `/health` `200 OK` (`product_version: "19.0.0"`), `INSTALL PASS` & `VERIFY PASS checks=39 mode=active`, `0` NUL files, `43,409` legacy `.AX`/`.NZ` Sunday rows purged, live KV `run_id` `20261222T050127Z-ee763bda6622` (`33` objects, `PUBLISHED_READBACK_CONFIRMED`, `real_sync: true`, `used=93/549`), System One `CLEAN`, `gt20`/`rdr`/`bnk` `asof=2026-12-21` (`ma=亞 12/22`, `bnk=88`, `taifex=36`), `sic-other=0`, `SNDK` `自 2025-02 起約 22 月（股價歷史不足兩年）`, `_s1_pit=(0, 0)`, `0` TW leaks.
- **Standby failover**: private repo `always7895/ii-standby` (`bdb14d8`, `s1-seed.tar.gz` `3.29 MB`, `STANDBY_ENABLED=true`, probe run `50977487519` `success`; awaits operator `CLOUDFLARE_API_TOKEN` secret).
- **Verification**: `ce70`/`ce93` and docs gate PASS (`667` pytest / `139` vitest / `tsc` 0); dual-model Round-3 read-only `GO + GO` on `a3c60646`.
- **Owner decisions (D1-D5)**: D1 `R5_TOP20` research-only; D2 market cap `630`; D3 Yahoo rights-gated; D4/D5 global Serenity Top20 + 10 buffer (`active_pool.json`), non-target-price research only (非目標價公開研究).
- **Authorization**: GitHub `main`, remote tags, releases, and live mutations require explicit operator authorization.
