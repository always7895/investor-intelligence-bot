# Changelog / 更新紀錄

Changes here describe source history, not installed or Production equivalence. [STATUS](state/STATUS.md) is the acceptance ledger.

## v16.1.0 & v16.0.0 (2026-12-21: 100x Piccolo-4B-VL Fast Visual QA, Dual System One, Data Completeness & Bootstrap)
- **繁中**：`v16.1.0` 新增 `Piccolo-4B-VL` 視覺審查加速（`640px..768px` 之 28px ViT 網格對齊雙線性縮放、`4:4:4` JPEG 編碼、單次四分類機率單純形推導 `card_complete` `T83`、解碼前雙層記憶體／SQLite SHA-256 快取與平行批次去重 `PF-32`）；`v16.0.0` 純 CPU 雙 System One 互補（`NVIDIA-Nemotron-3.5-Decision-8B-Q4_K_M` 0.6 + `Piccolo-4B-VL` 0.4，`2`/`1`/`0` 引擎回退 `T77-T78`）、`CORT` 股數連續包夾保留 2Y 年化（`T76`）、`FORM`/`6223.TWO`/`TPRO.MI` HBM 探針卡瓶頸與 UTC 午夜日期守恆（`T79`）、消除 `+/-0.0%`、中性標準中文 `SIC`（`T80`）、`.json.gz`/`global_pit.sqlite`/180d 事件去重（`T81`）、`Bootstrap` 零前置安裝（`T82`）與 3x3 盲測文件消融（`PUTS_PER_CYCLE == 102`、零新 KV 鍵）。
- **English**: `v16.1.0` 100x `Piccolo-4B-VL` visual QA (`640..768px` 28px-grid resize, `4:4:4` JPEG, single-pass Partition-of-Unity projection `T83`, pre-decode 2-tier SHA-256 cache & batch dedup `PF-32`); `v16.0.0` pure-CPU dual System One (`T77-T78`), `CORT`/`FORM` completeness (`T76,T79-T81`), clean-OS `Bootstrap` (`T82`), 3x3 blinded doc ablation.

## v15.0.0 .. v3.4.2 (2026-11-22 .. 2026-12-20)
- `v15.0.0` 百倍引擎與零缺口自動化（`PF-1..24`、`T1-75`）：`git show 9d59b0b6:CHANGELOG.md`。
- `v14.5.x` .. `v3.4.2`（`CE-1..149`、`CE-V14-01..33`）：`git show 95c90a06:CHANGELOG.md`、`git show a4803846:CHANGELOG.md`。
