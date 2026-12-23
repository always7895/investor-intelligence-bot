# RUNBOOK

Run everything outside `$Base`.

Clean OS: `powershell.exe -NoProfile -ExecutionPolicy Bypass -File tools\golive\v342.ps1 -Mode Bootstrap -InstallRoot $Base` (`-DryRun` for preflight).

## Release order (explicit operator authorization required)
`build_v342_package.py --twice` -> `render_worker_config.py` & `worker_config_diff.py` -> `kv_snapshot.py capture` -> `Quiesce` -> `Install -DryRun` -> `Install` -> `wrangler deploy -c wrangler.v342.production.toml` -> `/health` -> `Verify` -> `kv_snapshot.py livecheck`.

Per-cycle PUT budget is 102 retry-inclusive tries (4 options + 3 view models + 9 price shards, x3, plus 48 ranking).

### B3 Contain and rollback (order matters)
If a separate private cloud standby repo (`ii-standby`) exists, first set its `STANDBY_ENABLED=false`, or it keeps publishing during the rollback:
1. `7.1 Contain`: `v342.ps1 -Mode Contain -InstallRoot $Base` then `Verify -ExpectContained`.
2. `7.1b`: `Stop-ScheduledTask -TaskName InvestorIntelligenceSealedFreshness` and confirm 0 runtime processes.
3. `7.2 KV restore FIRST`: `kv_snapshot.py restore --dir $Snap` -> `verify` -> wait 60s -> `pointer`.
4. `7.3 Worker rollback AFTER 7.2`: `wrangler rollback <prior_id> -y -m "rollback" -c wrangler.v342.production.toml`.
5. `7.4 Runtime`: `v342.ps1 -Mode Rollback -LogonType Interactive -InstallRoot $Base -BackupDir $Bk`.

Rules: never roll the Worker back alone and never run 7.3 before 7.2 passed. A seal adding unknown KV keys (such as `v213:vm:company-deep:v1`) rejects the whole seal on an older Worker.

### B4 Uninstall
`v342.ps1 -Mode Uninstall -LogonType Interactive -InstallRoot $Base` preserves `UserData`/`V342State`.
