# Investor Intelligence｜韭菜守護者

繁體中文｜[English](#english)

私人 LINE 研究機器人，只用免費公開資料。Windows 主機每小時收集，UTC 01、09、17 時（台北 09、17、01 時）發布快照，由 Cloudflare Worker 回答。

**僅供研究，非投資建議。** 資料可能延遲、缺漏或有誤。不連券商、不下單。篩選規則由本專案依公開文章整理，不是 Serenity 或 Leopold Aschenbrenner 的發言或推薦。

## LINE 指令 / Commands

| 輸入 / Send | 內容 / Answer |
|---|---|
| `Top20` | 全球動態前 20 檔 / global top 20 |
| `SEC Top20` | SEC 申報公司前 20 檔 / top 20 of SEC filers |
| `選股成績` | 過去選股的實際表現 / how earlier picks did |
| `NVDA`、`2330.TW`、`聯鈞` | 公司卡：代碼或名稱 / company card, by code or name |
| `期權`、`NVDA 每月期權` | 期權 / options |
| `搜尋瓶頸股`、`瓶頸 HBM` | 供給瓶頸主題 / supply bottlenecks |
| `小型潛力` | 全球小型股雷達 / small-cap radar |
| `宏觀產業分析` | 產業分析 / industries |
| `選單`、`說明`、`系統狀態` | 選單、全部指令、資料狀態 / menu, all commands, data status |

## 安裝

需要：64 位元 Windows（不支援其他系統）、Cloudflare 帳號、LINE Messaging API 頻道。`.ps1` 一律這樣執行：`powershell -NoProfile -ExecutionPolicy Bypass -File <腳本> <參數>`。

1. 從 [Releases](https://github.com/always7895/investor-intelligence-bot/releases/latest) 下載最新的 zip（含全部程式與腳本）與同名 `.manifest.json`，放在同一個資料夾；把 zip 解壓縮到旁邊的新資料夾，在裡面執行以下指令。
2. 設定使用者環境變數 `SEC_CONTACT_EMAIL`（SEC 要求聯絡信箱；其他變數見 `.env.example`）。
3. `tools\golive\v342.ps1 -Mode Bootstrap`：檢查並安裝 Python 3.12、Node.js 與套件；先加 `-DryRun` 只檢查。
4. 把 `cloud\wrangler.v342.production.template.toml` 複製到別處並填入三個 KV id；在 `cloud` 內執行 `npx wrangler login`，再用 `npx wrangler secret put <名稱> -c <設定檔>` 設定 `.dev.vars.example` 列出的密鑰。
5. `tools\golive\v342.ps1 -Mode Install`：先加 `-DryRun`；參數見 `Get-Help .\tools\golive\v342.ps1 -Full`。再執行它印出的 `worker_deploy` 指令。
6. LINE 的 webhook 設為 `https://<Worker 網址>/webhook`，再傳「配對 <代碼>」成為擁有者（代碼設定見 `cloud\.dev.vars.example`）。

發布的 zip 綁定維護者的 KV。用自己的帳號時，先換掉 `scripts\sync_sealed_snapshot_kv.py`、`tools\golive\kv_snapshot.py`、`tools\golive\v342.ps1` 裡的 namespace id，再用 `tools\golive\build_v342_package.py` 自行打包（需要 `git clone`，發布也是）。

## 發布、回復、檢查

正式環境須維護者授權。每支腳本都有 `Get-Help` 或 `--help`。

- 發布：`tools\golive\release.ps1`，加 `-DryRun` 只列出步驟；發布說明由 `tools\golive\release_notes.py` 產生。
- 回復：`tools\golive\rollback.ps1`，同樣先 `-DryRun`。不可只回復 Worker。
- 檢查：`python scripts\security_check.py`、`python -m pytest tests`（另裝 `pytest`、`sympy`）；`cloud` 內 `npm test`。
- `run.log` 出現 `V342_KV_AUTHENTICATION_ERROR`：在 `cloud` 執行 `npx wrangler login`。

## English

Private LINE research bot on free public data. A Windows PC collects hourly and publishes at 01, 09 and 17 UTC; a Cloudflare Worker answers. **Research only, not investment advice.** Data can be late, missing or wrong. No broker, no orders. The screening rules are this project's reading of public articles, not statements or recommendations by Serenity or Leopold Aschenbrenner.

**Install** (64-bit Windows only; Cloudflare account and LINE channel needed): download the zip (all code and scripts) and its `.manifest.json` from Releases into one folder and unpack the zip into a new folder beside them; set the user variable `SEC_CONTACT_EMAIL`; run `powershell -NoProfile -ExecutionPolicy Bypass -File tools\golive\v342.ps1 -Mode Bootstrap` (every `.ps1` this way); fill a copy of the Worker template and set the secrets named in `cloud/.dev.vars.example` with `npx wrangler secret put`; run `v342.ps1 -Mode Install -DryRun`, then without `-DryRun`, then the printed `worker_deploy` command; point the LINE webhook to `/webhook` of the Worker and send `配對 <code>`. The zip is bound to the maintainer's KV: for another account change the namespace id in the three files named above and build your own package.

**Release / roll back**: `release.ps1`, `rollback.ps1` in `tools\golive`, each with `-DryRun` first (`Get-Help <script> -Full`); production needs the maintainer's authorization. **Check**: `python scripts/security_check.py`.

## 安全回報 / Security

[私下回報漏洞 / Report a vulnerability privately](https://github.com/always7895/investor-intelligence-bot/security/advisories/new). 請勿在公開 issue 貼出密鑰、LINE ID 或持倉。Never post secrets, LINE ids or positions in an issue.

## 資料來源 / Data sources

- 臺灣證券交易所、證券櫃檯買賣中心、臺灣期貨交易所、經濟部開放資料（年度見各卡片的資料日期）：此開放資料依政府資料開放授權條款 (Open Government Data License) 進行公眾釋出，使用者於遵守本條款各項規定之前提下，得利用之。<https://data.gov.tw/license>
- U.S. Bureau of Labor Statistics (PPI), retrieved at most 35 days before the card date: BLS.gov cannot vouch for the data or analyses derived from these data after the data have been retrieved from BLS.gov.
- SEC EDGAR; FRED; Eurostat; U.S. Treasury; European Central Bank (FX); Wikidata (CC0); Wikipedia (CC BY-SA 4.0).
- 公告與新聞 / notices (source on card): DART, AFM, TDnet, HKEX, ASX, Google News, 中央社, 自由時報, GlobeNewswire, PR Newswire, CNBC, Nasdaq EU。
- Yahoo Finance、Nasdaq、ASX 等未授予轉載權：[審查 / rights review](docs/PUBLIC_OPTIONS_PROVIDER_RIGHTS_REVIEW.md)。
- 開發規則 / For agents: [AGENTS](AGENTS.md), [CLAUDE](CLAUDE.md).
