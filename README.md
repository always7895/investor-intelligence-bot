# Investor Intelligence

[Latest Release][latest] | [RUNBOOK](RUNBOOK.md) | [STATUS](state/STATUS.md) | [SECURITY](SECURITY.md)

## Overview / 系統概覽

- **定位 / Scope**：隱私優先、零雲端推論費用的公開市場研究（非目標價公開研究）。篩選 30+ 市場官方財報與 24/7 公開期權（US/ADR, Nordic `.ST`, ASX, TAIFEX），UTC `01/09/17` 封存輪替，Cloudflare Worker 唯讀回覆雙語 LINE；本機管線自動偵測純 CPU 雙 System One 互補引擎（`NVIDIA-Nemotron-3.5-Decision-8B-Q4_K_M` 文字決策 + `Piccolo-4B-VL` 多模態視覺與 OCR 檢核），任何硬體（`2`／`1`／`0` 引擎）皆可無縫運行並回退確定性規則；重灌後執行 `powershell -ExecutionPolicy Bypass -File tools\golive\v342.ps1 -Mode Bootstrap` 自動補齊前置。
- **安全紅線 / Boundaries**：不自動下單、不暴露持倉、不付費回退；LINE 僅公開資料，IBKR 僅本機唯讀且與 Worker/KV 完全隔離；缺漏不填零；正式變更須當次明確授權。
- **驗證 / Checks**：`python -B scripts/security_check.py`、`python -B scripts/documentation_structure_gate.py`、`python -B -m pytest -q -p no:cacheprovider`，以及 `cloud/` 內 `npm run typecheck && npm test`。

[latest]: https://github.com/always7895/investor-intelligence/releases/latest

## Document Index

**Source view**: dated summary of published material. **System operationalization**: project rule ("not a verbatim rule or recommendation from Serenity or Leopold Aschenbrenner").

[AGENTS](AGENTS.md) | [CLAUDE](CLAUDE.md) | [CHANGELOG](CHANGELOG.md) | [options rights](docs/PUBLIC_OPTIONS_PROVIDER_RIGHTS_REVIEW.md) | [TSEM note](docs/research/TSEM-20260909.md)
