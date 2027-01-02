# Investor Intelligence｜韭菜守護者

私人 LINE 公開資料研究機器人，UTC 01、09、17 時（台北 09、17、01 時）發布快照。**僅供研究，非投資建議**；資料可能延遲或缺漏；篩選規則依公開文章整理，非 Serenity 或 Leopold Aschenbrenner 發言或推薦。

## 指令

| 輸入 | 內容 |
|---|---|
| `Top20` | 全球動態前 20 |
| `SEC Top20` | SEC 申報前 20 |
| `選股成績` | 歷史選股表現 |
| `NVDA`、`2330.TW` | 公司卡 |
| `期權` | 期權策略 |
| `搜尋瓶頸股` | 供給瓶頸主題 |
| `小型潛力` | 小型股雷達 |
| `宏觀產業分析` | 產業分析 |
| `選單`、`說明`、`系統狀態` | 選單與狀態 |

## 安裝與維運

1. 由 [Releases](https://github.com/always7895/investor-intelligence-bot/releases/latest) 下載最新 zip 與同名 `.manifest.json` 解壓。
2. 設定 `SEC_CONTACT_EMAIL`（見 `.env.example`），執行 `tools\golive\v342.ps1 -Mode Bootstrap`。
3. 複製 `cloud\wrangler.v342.production.template.toml` 填入三個 KV id；於 `cloud` 執行 `npx wrangler login`，依 `cloud\.dev.vars.example` 寫入 secret。
4. 執行 `tools\golive\v342.ps1 -Mode Install` 與其輸出的 `worker_deploy`；LINE webhook 設 `https://<Worker>/webhook` 並傳「配對 <代碼>」。
5. 自建 KV 須先替換 `scripts\sync_sealed_snapshot_kv.py`、`tools\golive\kv_snapshot.py`、`tools\golive\v342.ps1` 的 namespace id，再以 `tools\golive\build_v342_package.py` 打包。
6. 發布：`tools\golive\release.ps1`（說明由 `tools\golive\release_notes.py` 產生）；回復：`tools\golive\rollback.ps1`；檢查：`python scripts\security_check.py`、`python -m pytest tests`、`npm test`。`V342_KV_AUTHENTICATION_ERROR`：於 `cloud` 執行 `npx wrangler login`。

## English

Private LINE research bot on free public data, publishing at 01, 09 and 17 UTC. **Research only, not investment advice.** Rules reflect public articles, not statements by Serenity or Leopold Aschenbrenner. [Report vulnerabilities privately](https://github.com/always7895/investor-intelligence-bot/security/advisories/new).

## 資料來源

- 臺灣證券交易所、證券櫃檯買賣中心、臺灣期貨交易所、經濟部：此開放資料依政府資料開放授權條款 (Open Government Data License) 進行公眾釋出，使用者於遵守本條款各項規定之前提下，得利用之。<https://data.gov.tw/license>
- U.S. Bureau of Labor Statistics: BLS.gov cannot vouch for the data or analyses derived from these data after the data have been retrieved from BLS.gov.
- SEC EDGAR; FRED; Eurostat; U.S. Treasury; European Central Bank; Wikidata (CC0); Wikipedia (CC BY-SA 4.0).
- 公告與新聞：DART, AFM, TDnet, HKEX, ASX, Nasdaq EU, Google News, 中央社, 自由時報, GlobeNewswire, PR Newswire, CNBC。未授權轉載[審查](docs/PUBLIC_OPTIONS_PROVIDER_RIGHTS_REVIEW.md)。
