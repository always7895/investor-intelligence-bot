# Investor Intelligence｜韭菜守護者

繁體中文｜[English](#english)

私人 LINE 研究機器人，只用免費公開資料。Windows 主機每小時收集，UTC 01、09、17 時（台北 09、17、01 時）發布快照，Cloudflare Worker 回答。

**僅供研究，非投資建議。** 資料可能延遲、缺漏或有誤。不連券商、不下單。篩選規則由本專案依公開文章整理，不是 Serenity 或 Leopold Aschenbrenner 的發言或推薦。

## LINE 指令 / Commands

| 輸入 / Send | 內容 / Answer |
|---|---|
| `Top20` | 全球動態前 20 檔 / global top 20 |
| `SEC Top20` | SEC 申報前 20 檔 / SEC filers top 20 |
| `選股成績` | 歷史選股表現 / track record |
| `NVDA`、`2330.TW`、`聯鈞` | 公司卡 / company card |
| `期權`、`NVDA 每月期權` | 期權 / options |
| `搜尋瓶頸股`、`瓶頸 HBM` | 供給瓶頸主題 / bottlenecks |
| `小型潛力` | 全球小型股雷達 / small-cap radar |
| `宏觀產業分析` | 產業分析 / industries |
| `選單`、`說明`、`系統狀態` | 選單、指令與資料狀態 / menu & status |

## 安裝

1. 從 [Releases](https://github.com/always7895/investor-intelligence-bot/releases/latest) 下載最新 zip 與同名 `.manifest.json` 同放一處，解壓後執行：
2. 設定環境變數 `SEC_CONTACT_EMAIL`（餘見 `.env.example`）。
3. `tools\golive\v342.ps1 -Mode Bootstrap`（先加 `-DryRun`）。
4. 複製 `cloud\wrangler.v342.production.template.toml` 填入三個 KV id；於 `cloud` 執行 `npx wrangler login`，並依 `cloud\.dev.vars.example` 執行 `npx wrangler secret put <名稱> -c <設定檔>`。
5. `tools\golive\v342.ps1 -Mode Install`（先加 `-DryRun`），再執行其輸出的 `worker_deploy`。
6. LINE webhook 設為 `https://<Worker>/webhook`，傳「配對 <代碼>」綁定擁有者。

自建 KV 時先替換 `scripts\sync_sealed_snapshot_kv.py`、`tools\golive\kv_snapshot.py`、`tools\golive\v342.ps1` 的 namespace id，再以 `tools\golive\build_v342_package.py` 打包（需 `git clone`）。

## 發布、回復、檢查

- 發布：`tools\golive\release.ps1`（`-DryRun` 預檢；說明由 `tools\golive\release_notes.py` 產生）。
- 回復：`tools\golive\rollback.ps1`（先 `-DryRun`）。
- 檢查：`python scripts\security_check.py`、`python -m pytest tests`；`cloud` 內 `npm test`。
- `V342_KV_AUTHENTICATION_ERROR`：於 `cloud` 執行 `npx wrangler login`。

## English

Private LINE research bot on free public data. A Windows PC collects hourly and publishes at 01, 09 and 17 UTC; a Cloudflare Worker answers. **Research only, not investment advice.** Data can be late, missing or wrong; no broker or orders. Screening rules reflect this project's reading of public articles, not statements or recommendations by Serenity or Leopold Aschenbrenner.

## 安全回報 / Security

[私下回報漏洞 / Report a vulnerability privately](https://github.com/always7895/investor-intelligence-bot/security/advisories/new). 請勿在公開 issue 貼出密鑰、LINE ID 或持倉。

## 資料來源 / Data sources

- 臺灣證券交易所、證券櫃檯買賣中心、臺灣期貨交易所、經濟部開放資料：此開放資料依政府資料開放授權條款 (Open Government Data License) 進行公眾釋出，使用者於遵守本條款各項規定之前提下，得利用之。<https://data.gov.tw/license>
- U.S. Bureau of Labor Statistics (PPI), retrieved at most 35 days before the card date: BLS.gov cannot vouch for the data or analyses derived from these data after the data have been retrieved from BLS.gov.
- SEC EDGAR; FRED; Eurostat; U.S. Treasury; European Central Bank (FX); Wikidata (CC0); Wikipedia (CC BY-SA 4.0).
- 公告與新聞 / notices: DART, AFM, TDnet, HKEX, ASX, Google News, 中央社, 自由時報, GlobeNewswire, PR Newswire, CNBC, Nasdaq EU。
- Yahoo Finance、Nasdaq、ASX 等未授予轉載權：[審查 / rights review](docs/PUBLIC_OPTIONS_PROVIDER_RIGHTS_REVIEW.md)。
