<#
.SYNOPSIS
Production rollback to the previous release.
.DESCRIPTION
The order matters: standby off, contain, KV, Worker, runtime. An older Worker rejects a whole seal that holds a KV key it does not
know, so KV goes first, and the Worker is never rolled back alone.
release.ps1 prints this command filled in: SnapshotDir is the kv folder in its WorkDir, BackupDir is <InstallRoot>-Backups\<name of WorkDir>. PriorWorkerVersion is the Worker version
that served before the release (list with dates, in V213Runtime\cloud): node node_modules\wrangler\bin\wrangler.js deployments list -c wrangler.v342.production.toml
Every step is one command string: -DryRun prints it, a real run executes that same string.
.EXAMPLE
.\rollback.ps1 -InstallRoot $env:LOCALAPPDATA\InvestorIntelligence -SnapshotDir D:\rel\1.2.4\kv -BackupDir $env:LOCALAPPDATA\InvestorIntelligence-Backups\1.2.4 -PriorWorkerVersion <id> -DryRun
#>
[CmdletBinding()] param(
  [Parameter(Mandatory=$true)][string]$InstallRoot,
  [Parameter(Mandatory=$true)][string]$SnapshotDir,
  [Parameter(Mandatory=$true)][string]$BackupDir,
  [Parameter(Mandatory=$true)][ValidatePattern('^\w[\w.-]*$')][string]$PriorWorkerVersion,
  [switch]$StandbyOff,  # the caller has already switched the cloud standby off (or there is none)
  [switch]$DryRun
)
$ErrorActionPreference = 'Stop'
function Full([string]$p) { [IO.Path]::GetFullPath($p).TrimEnd('\') }
function Q([string]$s) { if ($s -match '^[\w:\\.-]+$') { $s } else { "'" + $s.Replace("'", "''") + "'" } }

$InstallRoot = Full $InstallRoot; $SnapshotDir = Full $SnapshotDir; $BackupDir = Full $BackupDir
$runtime  = "$InstallRoot\V213Runtime"
$index    = "$SnapshotDir\index.json"
$wrangler = "$runtime\cloud\node_modules\wrangler\bin\wrangler.js"
if (-not (Test-Path -LiteralPath $wrangler -PathType Leaf) -and (Test-Path -LiteralPath "$BackupDir\runtime\cloud\node_modules\wrangler\bin\wrangler.js" -PathType Leaf)) { $wrangler = "$BackupDir\runtime\cloud\node_modules\wrangler\bin\wrangler.js" }
$config   = "$runtime\cloud\wrangler.v342.production.toml"
if (-not (Test-Path -LiteralPath $config -PathType Leaf) -and (Test-Path -LiteralPath "$InstallRoot\V342State\wrangler.v342.production.toml" -PathType Leaf)) { $config = "$InstallRoot\V342State\wrangler.v342.production.toml" }
$cloudDir = if (Test-Path -LiteralPath "$runtime\cloud\node_modules\wrangler\bin\wrangler.js" -PathType Leaf) { "$runtime\cloud" } else { "$BackupDir\runtime\cloud" }
$python   = if ($env:PROJECT_PYTHON) { $env:PROJECT_PYTHON } else { 'python' }
$v342 = "powershell.exe -NoProfile -ExecutionPolicy Bypass -File $(Q "$PSScriptRoot\v342.ps1") -InstallRoot $(Q $InstallRoot)"
$kv   = "& $(Q $python) $(Q "$PSScriptRoot\kv_snapshot.py")"
$match = "`$_.CommandLine -and `$_.CommandLine.Replace('/','\').IndexOf('$($runtime.Replace("'", "''"))\', [StringComparison]::OrdinalIgnoreCase) -ge 0"

$steps = @(
  "MANUAL if the private cloud standby repo ii-standby exists, set its STANDBY_ENABLED=false and wait until none of its runs is in progress"
  # no Verify here: a damaged runtime is the main reason for a rollback and would stop it; Contain checks its own work
  "$v342 -Mode Contain"
  "try { Stop-ScheduledTask -TaskName InvestorIntelligenceSealedFreshness } catch {}"
  # Contain disables the collector but does not stop a run already in progress
  "try { Stop-ScheduledTask -TaskName InvestorIntelligenceOffslotCollect } catch {}"
  "for (`$i = 0; Get-CimInstance Win32_Process | Where-Object { $match }; `$i++) { if (`$i -ge 60) { throw 'runtime processes still active' }; Start-Sleep -Seconds 5 }"
  "$kv restore --dir $(Q $SnapshotDir) --wrangler-cloud $(Q $cloudDir)"
  "$kv verify --dir $(Q $SnapshotDir)"
  "Start-Sleep -Seconds 60"
  # 'pointer' exits 0 even when the pointer is absent or wrong, so its answer is compared with the snapshot
  "if (($kv pointer | ConvertFrom-Json).run_id -cne (Get-Content -Raw -LiteralPath $(Q $index) | ConvertFrom-Json).run_id) { throw 'KV pointer is not on the snapshot run' }"
  "node $(Q $wrangler) rollback $PriorWorkerVersion -y -m `"rollback`" -c $(Q $config)"
  "$v342 -Mode Rollback -LogonType Interactive -BackupDir $(Q $BackupDir)"
)
if ($DryRun) { $steps | ForEach-Object { "STEP $_" }; exit 0 }

# Refuse before the first change. Without BACKUP-COMPLETE.json, v342.ps1 Rollback can pass and leave the runtime untouched.
$missing = @($index, "$BackupDir\BACKUP-COMPLETE.json", $wrangler, $config | Where-Object { -not (Test-Path -LiteralPath $_ -PathType Leaf) })
if (-not $env:CLOUDFLARE_ACCOUNT_ID) { $missing += 'environment variable CLOUDFLARE_ACCOUNT_ID' }
if ($missing) { [Console]::Error.WriteLine("ROLLBACK REFUSED, nothing changed. Missing: $($missing -join ', ')"); exit 1 }

for ($s = 0; $s -lt $steps.Count; $s++) {
  "STEP $($steps[$s])"
  try {
    if ($steps[$s] -like 'MANUAL *') {
      if (-not $StandbyOff -and (Read-Host 'Type DONE when this is done or does not apply') -cne 'DONE') { throw 'not confirmed by the operator' }
    } else {
      $global:LASTEXITCODE = 0
      $isNative = $steps[$s] -match '^(?:& |node |powershell\.exe )|kv_snapshot\.py'
      if ($isNative) { $ErrorActionPreference = 'Continue' }
      try { Invoke-Expression $steps[$s] } finally { $ErrorActionPreference = 'Stop' }
      if ($LASTEXITCODE -ne 0) { throw "exit code $LASTEXITCODE" }
    }
  } catch {
    [Console]::Error.WriteLine("ROLLBACK STOPPED: $($_.Exception.Message)`nFix the cause, then continue in this order, never skipping a step:")
    $steps[$s..($steps.Count - 1)] | ForEach-Object { [Console]::Error.WriteLine("  $_") }
    exit 1
  }
}
'ROLLBACK PASS'
