# Live receipt / 正式線現況帳本

Facts only. Procedures: [RUNBOOK](../RUNBOOK.md). History: [CHANGELOG](../CHANGELOG.md) (history lives in Git; older status text: `git show 38860e7:state/STATUS.md` from the v3.4.2 era). A file in Git never proves a deployment.

## 繁體中文現況摘要

- **正式線現況**：正式線目前運行 **v15.0.0**（發行包 commit `b66f9aab`、`zip_sha256` `1f9bed31`、Worker `fecb1325`、`V342GOLIVE VERIFY PASS checks=40`、`/health` `product_version: "15.0.0"`、`kv_snapshot.py livecheck` 全部可讀；回滾基準為 **v14.5.3** commit `95c90a06`、Worker `58d60bf1`）。原始碼候選分支 **v16.0.0** 已完成雙 System One（`NVIDIA-Nemotron-3.5-Decision-8B-Q4_K_M` + `Piccolo-4B-VL` + 確定性回退）、全專案資料完整性修復（`CORT`、`FORM`、`6223.TWO`、`TPRO.MI` 等）、重灌零前置 `Bootstrap`、3x3 盲測消融精簡及 `PF-1..31`／`T1-82` 驗證，待維運者授權後部署。

| Field | Value |
|---|---|
| Live production | **v15.0.0**, release commit `b66f9aab` (tag `v15.0.0`), Worker `fecb1325` (`4ms` startup; prior rollback baseline `v14.5.3` / `95c90a06` / Worker `58d60bf1`) |
| Verified gates | `pytest` `627 passed, 74 subtests`; `security_check` & `documentation_structure_gate` PASS; `tsc` `0`, `vitest` `129 passed`; GoLive harness `26 passed` + L3 `13/13` PASS; live `VERIFY PASS checks=40`, `/health` `200 OK`, KV `livecheck` `15` run keys (`writes=0`); `188` tracked files (`<= 2,900,000 B`, `-56.05%` vs `v13.0.0`); `0` new KV keys, `PUTS_PER_CYCLE == 102`, `ACCOUNT_WORST == 870` |
| Measured speed | `sec_core_b33` `0.53s` warm (`<3.5s` subprocess, `6h` verified SEC cache + `12h` off-slot `companyfacts` & `24h` 13F reuse); `v342_sec_seal` `2.43s` full 30-object/45k-nonsec seal; `liquidity_screen` PK skip-scan `0.89s` on `1.91GB` SQLite; Halley IV `16x`; Worker `0.016ms` warm read / `1.4ms` Top20 Flex |
| Cadence & slots | Any-minute `ADMITTED_CATCHUP` (`missed_slot_catchup_start_minute_max = 59`) + `00:xxZ` stale `slot 1` advance + 15m-cooldown `ADMITTED_RECOVERY`; off-slot `:20` self-heals pool, TAIFEX EOD & Nordic option universe; `12h` option seal TTL |
| Flags & policy | push `"false"`, SEC-only `"true"`; slots UTC `01/09/17`; `rotation.model_version = "15.0.0"`; 35 immutable evidence/fixture files byte-identical to `95c90a06` |

## Owner decisions (D1-D5) & release gates / 擁有者決議與發布閘門

- D1: `R5_TOP20` research-only; D2: market partition cap `630`; D3: Yahoo rights-gated; D4/D5: global Serenity Top20 + 10 buffer (`active_pool.json`), non-target-price research only (非目標價公開研究)。
- GitHub `main`, remote tags, releases, and live changes require explicit operator authorization. / 公開分支、遠端標籤、Release 與正式線變更皆須維運者明確授權。
