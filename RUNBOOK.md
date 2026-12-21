# RUNBOOK / 安裝與維運手冊（v16.1.0）

## 繁體中文快速摘要（v16.1.0）

- **重灌零前置自動安裝（Bootstrap）**：全新環境下載程式碼後執行 `powershell.exe -NoProfile -ExecutionPolicy Bypass -File tools\golive\v342.ps1 -Mode Bootstrap`（或根目錄 `.\install-v342-runtime.ps1 -Bootstrap`；預檢加 `-DryRun`），自動探測 CPU／RAM 硬體分級（`14GB`／`7GB`／`5GB`）、依 `requirements-ci.txt` 與 `cloud\package-lock.json` 補齊 Python 3.12 與 Node 20+ 相依套件，並自動偵測本機純 CPU `NVIDIA-Nemotron-3.5-Decision-8B-Q4_K_M` 與 `Piccolo-4B-VL`（雙引擎互補／單引擎／零模型確定性獨立運行）。
- **發行包與前提**：自 [GitHub Latest Release](https://github.com/always7895/investor-intelligence/releases/latest) 下載 `.zip`、`.manifest.json` 與 `SHA256SUMS`（或 `build_v342_package.py --twice`）；需 PowerShell 5.1（`powershell.exe`）、Python 3.12、Node 20+、`SEC_CONTACT_EMAIL` 且停用睡眠。
- **切換與回滾**：於 `$Base` 外依序執行 `kv_snapshot.py capture` -> `Quiesce` -> `Install -DryRun` -> `Install` -> `wrangler deploy` -> `/health` -> `Verify`；回滾必先還原 KV（`7.2`）再回滾 Worker（`7.3`）。
- **v16.1.0 / v16.0.0 重點**：`Piccolo-4B-VL` 視覺審查 `640px..768px`（28px 網格對齊 `4:4:4` JPEG + 單次前向推導 + 解碼前雙層 SHA-256 快取）百倍加速；雙 System One 六節點互補；`CORT` 股數連續跳動保留 2Y 年化與 `FORM`／`6223.TWO`／`TPRO.MI` HBM 探針卡瓶頸覆蓋；UTC 午夜 `gmtoffset` 日期守恆、零符號正規化與 `SIC` 產業中文化；任一分鐘 `ADMITTED_CATCHUP`，`00:xxZ` 跨日推進 `slot 1`；期權封存窗 `12h`；歐陸後綴併入 `v213:prices:v1:EUROPE`（零新 KV 鍵）；Worker 設定一律由 `wrangler.v342.production.template.toml` 渲染。
- **v14.5.x 沿用 / carried over**：Install 對台指 EOD 排程開 `StartWhenAvailable`（開機補跑）；觀察池逾 `8h` 時離峰先封存觀察池再收集，一次最多補 5 個交易日；不抓 Serenity 貼文（`data/cache/serenity_*` 不再讀取，可刪）；時段只封存，失敗於下一整點 `:00-:14` 重試一次；`V21_HEARTBEAT_ALERT_ENABLED = "true"` 僅 owner：封存指標逾 `9h` 或觀察池逾 `8h` 各一則（需設定一次 `LINE_FREE_PUSH_POLICY`）。維運：重開機須自動登入。

```powershell
$Base = Join-Path $env:LOCALAPPDATA 'InvestorIntelligence'
$W    = '<clone>\tools\golive\v342.ps1'
$Bk   = 'D:\golive-backup\<UTC stamp>'
$Snap = 'D:\golive-backup\<UTC stamp>-kv'
$Pkg  = '<release dir>\investor-intelligence-<version>.zip'
$Cfg  = '<private dir outside $Base>\wrangler.rendered.toml'
```

## A. Install (zero to running)

### A1 Host prerequisites & zero-prerequisite Bootstrap
```powershell
powershell.exe -NoProfile -ExecutionPolicy Bypass -File $W -Mode Bootstrap -InstallRoot $Base -DryRun
powershell.exe -NoProfile -ExecutionPolicy Bypass -File $W -Mode Bootstrap -InstallRoot $Base
git --version; python --version; node --version
powercfg /query SCHEME_CURRENT SUB_SLEEP STANDBYIDLE
Get-ExecutionPolicy -List; [Environment]::GetEnvironmentVariable('SEC_CONTACT_EMAIL','User')
Get-Content Env:CLOUDFLARE_API_BASE_URL -ErrorAction SilentlyContinue; [Environment]::GetEnvironmentVariable('V342_CLOCK_UTC','User')
```
Check: `V342_BOOTSTRAP_V1` `standalone_ready: true`, Python 3.12.x, Node 20+, AC standby `0x00000000`, `SEC_CONTACT_EMAIL` set, overrides empty.

### A2 Code and package
```powershell
git clone <repo url> <clone>; Set-Location <clone>; git checkout <release branch or tag>
python -B scripts/security_check.py; python -B scripts/documentation_structure_gate.py
python -B tools/golive/build_v342_package.py --repo <clone> --rev HEAD --vendor-zip <prior zip> --vendor-zip-sha256 <prior sha> --out <release dir> --twice
Get-FileHash -Algorithm SHA256 <release dir>\investor-intelligence-<version>.zip
```
Check: gates exit 0, `twice_identical: true`, SHA-256 matches `SHA256SUMS` (`$Sha`).

### A3 Cloudflare account, wrangler, KV
```powershell
Set-Location <clone>\cloud; npm ci --ignore-scripts --no-audit --no-fund
node node_modules\wrangler\bin\wrangler.js login
foreach ($n in 'PUBLIC_CACHE','TENANT_PRIVATE_CACHE','EPHEMERAL_SECURITY_CACHE') { node node_modules\wrangler\bin\wrangler.js kv namespace create $n }
$Live = '<private dir>\wrangler.live.toml'
python -B <clone>\tools\golive\render_worker_config.py --template <clone>\cloud\wrangler.v342.production.template.toml --live $Live --out $Cfg
python -B <clone>\tools\golive\worker_config_diff.py --a $Live --b $Cfg
```
Check: 3 distinct KV IDs, `RENDER_OK`, diff exits 0 (`0 2`, `0 10`, `0 18`, `40 * * * *`).

### A4 Quiesce (existing install) & A5 Install, KV capture, Worker deploy
```powershell
powershell.exe -NoProfile -ExecutionPolicy Bypass -File $W -Mode Quiesce -LogonType Interactive -InstallRoot $Base -BackupDir $Bk
powershell.exe -NoProfile -ExecutionPolicy Bypass -File $W -Mode Install -LogonType Interactive -InstallRoot $Base -BackupDir $Bk -PackageZip $Pkg -ExpectedSha256 $Sha -WorkerConfig $Cfg -DryRun
powershell.exe -NoProfile -ExecutionPolicy Bypass -File $W -Mode Install -LogonType Interactive -InstallRoot $Base -BackupDir $Bk -PackageZip $Pkg -ExpectedSha256 $Sha -WorkerConfig $Cfg
$env:CLOUDFLARE_ACCOUNT_ID = '<ACCOUNT_ID>'
python -B <clone>\tools\golive\kv_snapshot.py capture --dir $Snap --wrangler-cloud $Base\V213Runtime\cloud
Push-Location $Base\V213Runtime\cloud
try { node node_modules\wrangler\bin\wrangler.js deploy -c wrangler.v342.production.toml } finally { Pop-Location }
```
Check: `$Bk\quiesce\QUIESCE-COMPLETE.json` exists; Install exits 0; deploy `>= 3m` before UTC `01/09/17` slot (never `:00-:09`).

### A6 LINE secrets & A7 Verify
Set `LINE_CHANNEL_SECRET`, `LINE_CHANNEL_ACCESS_TOKEN`, `TENANT_HASH_SECRET`, `V21_OWNER_PAIRING_CODE_HASH` via `wrangler secret put`, disable LINE auto-reply, verify `/health` (`ok: True`, `ai_required: False`, `product_version: "16.1.0"`), pair via `pair <code>`, then run:
```powershell
powershell.exe -NoProfile -ExecutionPolicy Bypass -File $W -Mode Verify -LogonType Interactive -InstallRoot $Base -PackageZip $Pkg -ExpectedSha256 $Sha -WorkerConfig $Cfg
python -B <clone>\tools\golive\kv_snapshot.py livecheck --wrangler-cloud $Base\V213Runtime\cloud
python -B $Base\V213Runtime\scripts\v342_put_ledger.py status --runtime-root $Base\V213Runtime
```

## B. Operations

### B1 Daily & B2 Release loop
```powershell
powershell.exe -NoProfile -ExecutionPolicy Bypass -File $W -Mode Verify -LogonType Interactive -InstallRoot $Base -WorkerConfig $Cfg
python -B $Base\V213Runtime\scripts\v342_put_ledger.py status --runtime-root $Base\V213Runtime
```
Check: `VERIFY PASS`; `used <= 549` (cap 600; market cap 630 under D2). Per-cycle PUT budget is 102 retry-inclusive tries (48 ranking + 4 options + 3 view models (up to 5 across up to 3 company shards <= 60 KB each) + 9 price shards, each x3); clean cycle ~16-21 launches. Release loop: `--twice` build -> config diff -> KV capture -> Quiesce + DryRun + Install -> Worker deploy -> `/health` + `Verify` (only on explicit operator authorization).

### B3 Contain and rollback (order matters)
Run in order from `<clone>` (outside `$Base`):
```powershell
# 7.1 Contain
powershell.exe -NoProfile -ExecutionPolicy Bypass -File $W -Mode Contain -InstallRoot $Base
powershell.exe -NoProfile -ExecutionPolicy Bypass -File $W -Mode Verify -LogonType Interactive -InstallRoot $Base -WorkerConfig $Cfg -ExpectContained
# 7.1b Stop slot task & confirm 0 runtime processes
Stop-ScheduledTask -TaskName InvestorIntelligenceSealedFreshness
Get-CimInstance Win32_Process | Where-Object { $_.CommandLine -like "*$Base\V213Runtime\*" } | Measure-Object | ForEach-Object Count
# 7.2 KV restore FIRST
python -B <clone>\tools\golive\kv_snapshot.py restore --dir $Snap --wrangler-cloud $Base\V213Runtime\cloud
python -B <clone>\tools\golive\kv_snapshot.py verify  --dir $Snap --wrangler-cloud $Base\V213Runtime\cloud
Start-Sleep -Seconds 60; python -B <clone>\tools\golive\kv_snapshot.py pointer --wrangler-cloud $Base\V213Runtime\cloud
# 7.3 Worker rollback AFTER 7.2
Push-Location $Base\V213Runtime\cloud
try { node node_modules\wrangler\bin\wrangler.js rollback <prior version id> -y -m "rollback" -c wrangler.v342.production.toml } finally { Pop-Location }
# 7.4 Runtime and tasks from backup
powershell.exe -NoProfile -ExecutionPolicy Bypass -File $W -Mode Rollback -LogonType Interactive -InstallRoot $Base -BackupDir $Bk
```
Rules: never roll the Worker back alone and never run 7.3 before 7.2 passed. A seal adding unknown KV keys (`v213:vm:company-deep:v1`, `v213:options:v2:s1`/`:s2`, `v213:vm:*`, price shards) rejects the whole seal on an older Worker; fields inside existing blobs (`gt20`, `rdr`, `bnk`) are safe, else run `7.1 -> 7.1b -> 7.2 -> 7.3 -> 7.4`.

### B4 Uninstall, B5 Off-slot collector & B6 Troubleshooting
`powershell.exe -NoProfile -ExecutionPolicy Bypass -File $W -Mode Uninstall -LogonType Interactive -InstallRoot $Base` removes tasks and `V213Runtime` while keeping `UserData`/`V342State` (never Rollback then Uninstall). `InvestorIntelligenceOffslotCollect` runs hourly outside `[slot-5m, slot+55m]`. Codes: `V342W_PACKAGE_SHA_MISMATCH`, `V342W_BACKUP_DIR_EXISTS`, `V342W_CWD_INSIDE_INSTALL_ROOT`, `V342W_RUNTIME_IN_USE`, `V342W_VERIFY_FAILED`; clock skew `<= 5s`.
