# Investor Intelligence

[Latest Release / 最新壓縮包下載][latest] · [RUNBOOK](RUNBOOK.md) (install / 安裝維運) · [STATUS](state/STATUS.md) (live receipt / 正式線現況) · [SECURITY](SECURITY.md) (boundaries / 安全邊界)

## 繁體中文說明（v15.0.0）

- **系統定位**：隱私優先、零推論費用的公開市場研究。依 Serenity 準則篩選 30+ 市場官方財報與 24/7 公開期權（美股／ADR、Nordic `.ST`、ASX、TAIFEX），UTC `01/09/17` 封存輪替，Worker 唯讀回覆雙語 LINE；`Theorem 1-75`、`PF-1..24`、`CE-V14-34..43`。
- **v15.0.0 加速**：`sec_core_b33.py` 單程序 `run-all`（暖 `0.53s`／子程序 `<3.5s`）、`v342_sec_seal.py` 單趟記憶體與按市場分片封存（完整實測 `2.43s`，舊版 `>180s`）、期權 12 工作緒 `curl_cffi` + Halley 6 步 IV（`16x` 加速）、`liquidity_screen` `WITHOUT ROWID` 主鍵遞迴跳躍掃描（`1.91GB` SQLite `0.89s`）、Worker isolate 快取（暖讀 `0.016ms`、零 `JSON.parse`、Top20 Flex `1.4ms`）。
- **全球自動化**：任一分鐘 `ADMITTED_CATCHUP` 與 `00:xxZ` 跨日 `slot 1`；台指 EOD 與 Nordic 期權離峰自癒；期權封存窗 `12h`；`HK`／`CANADA`／歐陸 `EUROPE` 價格分片；`PUTS_PER_CYCLE == 102`、`ACCOUNT_WORST == 870`、零新 KV 鍵。
- **硬紅線**：不自動下單、不暴露持倉、不預測股價（非目標價）、不付費回退；LINE 僅公開研究，IBKR 僅本機唯讀且與 Worker／KV 隔離；缺漏不填零；正式變更須當次授權。[Latest Release][latest] 提供 `.zip`、`.manifest.json` 與 `SHA256SUMS`。

## English Overview (v15.0.0)

- **What it is**: Privacy-first, zero-AI public-market research in LINE: Serenity screening of 30+ markets and 24/7 public options, sealed rotation at `01/09/17 UTC`, bilingual replies from sealed KV (`Theorems 1-75`, `PF-1..24`, `CE-V14-34..43`).
- **v15.0.0 speed**: single-process `run-all` (`0.53s` warm / `<3.5s` subprocess), single-pass memory & selective-shard seal (`2.43s` full live-replica seal vs `>180s`), 12-worker pooled options with Halley 6-step IV (`16x` faster), `WITHOUT ROWID` PK skip-scan `liquidity_screen` (`0.89s` on `1.91GB` SQLite) with formula-scoped `engine_sig`, Worker `WeakMap` + `caches.default` isolate cache (`0.016ms` warm read, `1.4ms` Top20 Flex).
- **Cleanup**: retired `workbench_cli.py`, X-post NLP, backtest/4-way options, v4 option ledger, unwired `global_free_sources` prototypes and `cloud/wrangler.toml`.
- **Boundaries & Checks**: Never trades, exposes portfolios, forecasts prices, or buys paid fallback data. LINE is public-only; IBKR is local read-only; live changes need authorization. Checks: `python -B scripts/security_check.py`, `python -B scripts/documentation_structure_gate.py`, `python -B -m pytest -q -p no:cacheprovider`, and in `cloud/` `npm run typecheck && npm test`.

[latest]: https://github.com/always7895/investor-intelligence/releases/latest

## Methodology & Documents

**Source view**: dated summary of published source material. **System operationalization**: project-authored rule labelled "not a verbatim rule or recommendation from Serenity or Leopold Aschenbrenner". **User preference overlay** (`>= 2y` hold): applied post-ranking only.

Every Markdown file is linked here (`scripts/documentation_structure_gate.py`): [AGENTS](AGENTS.md) · [CLAUDE](CLAUDE.md) · [CHANGELOG](CHANGELOG.md) · [formal proof](reports/V400-FORMAL-INVARIANTS-PROOF.md) · [status index](docs/CURRENT_STATUS_BILINGUAL.md) · [options rights](docs/PUBLIC_OPTIONS_PROVIDER_RIGHTS_REVIEW.md) · [TSEM note](docs/research/TSEM-20260909.md) · skills: [Serenity research](skills/serenity-public-research/SKILL.md) ([Aschenbrenner](skills/serenity-public-research/references/ASCHENBRENNER_CONTEXT.md), [cross validation](skills/serenity-public-research/references/CROSS_VALIDATION.md), [research method](skills/serenity-public-research/references/RESEARCH_METHOD.md), [Serenity logic](skills/serenity-public-research/references/SERENITY_LOGIC.md)).
