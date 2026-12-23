# RUNBOOK (v19.2.1)

## A. Bootstrap & Install (outside `$Base`)
- Clean OS Bootstrap: `powershell.exe -NoProfile -ExecutionPolicy Bypass -File tools\golive\v342.ps1 -Mode Bootstrap -InstallRoot $Base` (or standalone `.\install-v342-runtime.ps1 -Bootstrap`; add `-DryRun` for preflight). Auto-detects pure-CPU dual System One (`Nemotron-3.5-Decision-8B` + `Piccolo-4B-VL`) with `N`/`2`/`1`/`0`-engine standalone fallback; exits 1 and lists `missing` unless 64-bit Python 3.12, its packages and Node 20 are ready.
- Release loop (explicit operator authorization required): `build_v342_package.py --twice` -> `render_worker_config.py` & `worker_config_diff.py` -> `kv_snapshot.py capture` -> `Quiesce` -> `Install -DryRun` -> `Install` -> `wrangler deploy -c wrangler.v342.production.toml` -> `/health` (`product_version: "19.2.1"`) -> `Verify` -> `kv_snapshot.py livecheck`.

## B. Operations
- Per-cycle PUT budget is 102 retry-inclusive tries (48 ranking + (4 options + 3 view models (up to 5 across up to 3 company shards <= 60 KB each) + 9 price shards) x3); UTC day ledger cap `600` (market partition cap `630` under D2).
- TAIFEX underlyings auto-sync from the official `stockLists` into `data/cache/taifex_underlyings_latest.json` (overrides the config map). Optional `EDINET_API_KEY` / `OPENDART_API_KEY` enable an optional archive fetch to `data/cache/{edinet,opendart}_filings_latest.json` (no downstream consumer yet); unset means `SKIPPED_NO_API_KEY`, zero network.

### B3 Contain and rollback (order matters)
Run outside `$Base`. If a separate private cloud standby repo (`ii-standby`) exists, first set its `STANDBY_ENABLED=false`, or it keeps publishing during the rollback:
1. `7.1 Contain`: `v342.ps1 -Mode Contain -InstallRoot $Base` then `Verify -ExpectContained`.
2. `7.1b`: `Stop-ScheduledTask -TaskName InvestorIntelligenceSealedFreshness` and confirm 0 runtime processes.
3. `7.2 KV restore FIRST`: `kv_snapshot.py restore --dir $Snap` -> `verify` -> wait 60s -> `pointer`.
4. `7.3 Worker rollback AFTER 7.2`: `wrangler rollback <prior_id> -y -m "rollback" -c wrangler.v342.production.toml`.
5. `7.4 Runtime`: `v342.ps1 -Mode Rollback -LogonType Interactive -InstallRoot $Base -BackupDir $Bk`.

Rules: never roll the Worker back alone and never run 7.3 before 7.2 passed. A seal adding unknown KV keys (`v213:vm:company-deep:v1`, `v213:options:v2:s1`/`:s2`, `v213:vm:*`, price shards) rejects the whole seal on an older Worker; run `7.1 -> 7.1b -> 7.2 -> 7.3 -> 7.4`.

### B4 Uninstall
`v342.ps1 -Mode Uninstall -LogonType Interactive -InstallRoot $Base` removes tasks and `V213Runtime` while preserving `UserData`/`V342State`.
