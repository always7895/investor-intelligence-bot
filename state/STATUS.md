# Live receipt / 正式線現況帳本

Facts only. Procedures: [RUNBOOK](../RUNBOOK.md). History: [CHANGELOG](../CHANGELOG.md) (history lives in Git; older status text: `git show 38860e7:state/STATUS.md` from the v3.4.2 era). A file in Git never proves a deployment.

## 繁體中文現況摘要

- **正式線現況**：正式線已於維運者授權後切換至 **v16.1.0**（發行包 commit `12577def`、tag `v16.1.0`、`zip_sha256` `bc7bcd2b`、Worker `5cda7c4e`、線上封存 `run_id` `20261221T025859Z-81305822c804`、`V342GOLIVE VERIFY PASS checks=40`、`/health` `product_version: "16.1.0"`、`kv_snapshot.py livecheck` 15 筆鍵值全部可讀；前序版本為 **v16.0.0** `59a1dd0c`／Worker `1b9bec8d` 與 **v15.0.0** `b66f9aab`／Worker `fecb1325`）。

| Field | Value |
|---|---|
| Live production | **v16.1.0**, release commit `12577def` (tag `v16.1.0`), Worker `5cda7c4e` (`5ms` startup; prior `v16.0.0` `59a1dd0c` / Worker `1b9bec8d`, `v15.0.0` `b66f9aab` / Worker `fecb1325`) |
| Verified gates | `pytest` `635 passed, 81 subtests`; `security_check` & `documentation_structure_gate` PASS; `tsc` `0`, `vitest` `131 passed`; GoLive harness `26 passed`; live `VERIFY PASS checks=40`, `/health` `200 OK`, KV `livecheck` `15` run keys (`writes=0`), `card_audit` `42` cards `CLEAN` (`0` `confidence6` gaps); `181` tracked files (`2,893,457 B <= 2,895,000 B`); `0` new KV keys, `PUTS_PER_CYCLE == 102`, `ACCOUNT_WORST == 870` |
| Measured speed | Dual System One (`Nemotron-3.5-Decision-8B` `~0.18s` zero-decode + `Piccolo-4B-VL` `640..768px` 28px-grid `4:4:4` JPEG single-pass `5.6s` cold / `1.46ms` SQLite / `0.59ms` RAM cache, zero-AI standalone `5.10s`); `sec_core_b33` `0.53s` warm; Worker `5ms` startup / `0.016ms` warm read |
| Cadence & slots | Any-minute `ADMITTED_CATCHUP` (`missed_slot_catchup_start_minute_max = 59`) + `00:xxZ` stale `slot 1` advance + 15m-cooldown `ADMITTED_RECOVERY`; off-slot `:20` self-heals pool, TAIFEX EOD & Nordic option universe; `12h` option seal TTL |
| Flags & policy | push `"false"`, SEC-only `"true"`; slots UTC `01/09/17`; `rotation.model_version = "16.1.0"`; 35 immutable evidence/fixture files byte-identical to `95c90a06` |

## Owner decisions (D1-D5) & release gates / 擁有者決議與發布閘門

- D1: `R5_TOP20` research-only; D2: market partition cap `630`; D3: Yahoo rights-gated; D4/D5: global Serenity Top20 + 10 buffer (`active_pool.json`), non-target-price research only (非目標價公開研究)。
- GitHub `main`, remote tags, releases, and live changes require explicit operator authorization. / 公開分支、遠端標籤、Release 與正式線變更皆須維運者明確授權。
