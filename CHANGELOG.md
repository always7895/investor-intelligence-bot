# Changelog / 更新紀錄

Changes here describe source history, not installed or Production equivalence. [STATUS](state/STATUS.md) is the acceptance ledger.

## v16.0.0 (2026-12-21: Dual System One Vision+Reasoner, Data Completeness & Clean-OS Bootstrap)
- **繁中**：純 CPU 雙 System One 互補（`NVIDIA-Nemotron-3.5-Decision-8B-Q4_K_M` 0.6 + `Piccolo-4B-VL` 0.4，六節點含 `<image:1>`/`PP-OCRv5` 視覺 QA，自動偵測 `2`/`1`/`0` 引擎並支援確定性獨立回退）。補齊 42 張公司卡與 70 張深度卡：`CORT` 股數連續跳動保留 2Y 年化（`T76`）與 `DISTRIBUTION_IN_WINDOW`；`FORM`/`6223.TWO`（旺矽）/`TPRO.MI`（Technoprobe）納入 HBM 探針卡瓶頸與供應鏈圖、修復 UTC 午夜負 `gmtoffset` 日期偏移（`T79`）與移出池封存深度卡並呈；消除 `+/-0.0%`、中文化 `sic-XXXX`（`T80`）、去重 `非已簽約`、補齊 `confidence6` 135d/270d 新鮮度、`.json.gz` `facts_index` + `global_pit.sqlite` 回填與 180d 事件去重（`T81`）。新增 `v342.ps1 -Mode Bootstrap` 零前置安裝（`T82`）、完成 3x3 盲測文件消融、新增 `PF-25..31` 與 `T76-T82`（`PUTS_PER_CYCLE == 102`、零新 KV 鍵）。
- **English**: Pure-CPU dual System One (`Nemotron-3.5-Decision-8B` + `Piccolo-4B-VL` vision/OCR across 6 nodes with `2`/`1`/`0`-engine fallback `T77-T78`), full card completeness (`CORT` share-continuity `T76`, `FORM`/`6223.TWO`/`TPRO.MI` bottleneck wiring, UTC-midnight `gmtoffset` `T79`, zero-sign & `sic-` localization `T80`, `.json.gz`/`price_lazy`/180d events `T81`), clean-OS `Bootstrap` (`T82`), 3x3 blinded doc ablation, `PF-1..31`, `Theorems 1-82`.

## v15.0.0 .. v3.4.2 (2026-11-22 .. 2026-12-20)
- `v15.0.0` 百倍引擎與零缺口自動化（`PF-1..24`、`T1-75`）：`git show 9d59b0b6:CHANGELOG.md`。
- `v14.5.x` .. `v3.4.2`（`CE-1..149`、`CE-V14-01..33`）：`git show 95c90a06:CHANGELOG.md`、`git show a4803846:CHANGELOG.md`。
