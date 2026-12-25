<#
.SYNOPSIS
One release in the only safe order. The first failed step stops the script and says what to do.
.DESCRIPTION
Needs operator authorization, CLOUDFLARE_ACCOUNT_ID, a wrangler login, and the zip of an earlier release with its .manifest.json (it carries node_modules).
WorkDir is a new folder outside Base. Keep it until the next release: rollback.ps1 needs its kv folder. The backup of the runtime goes to
<Base>-Backups\<name of WorkDir>. The last lines print the exact rollback command and what comes next.
Before: raise the version (tests/test_v195_DOCS.py lists the files that hold it), run the tests, commit.
-DryRun prints the steps and changes nothing.
.EXAMPLE
.\release.ps1 -VendorZip D:\old\investor-intelligence-1.2.3.zip -VendorZipSha256 <sha256> -WorkDir D:\rel\1.2.4 -WorkerUrl https://<worker host> -DryRun
#>
[CmdletBinding()]
param(
    [Parameter(Mandatory = $true)][string]$VendorZip,
    [Parameter(Mandatory = $true)][string]$VendorZipSha256,
    [Parameter(Mandatory = $true)][string]$WorkDir,
    [Parameter(Mandatory = $true)][uri]$WorkerUrl,
    [string]$Base = (Join-Path $env:LOCALAPPDATA 'InvestorIntelligence'),
    [int]$MaxWaitMinutes = 180,
    [switch]$AllowConfigDiff,
    [switch]$DryRun
)
$ErrorActionPreference = 'Stop'
Set-StrictMode -Version Latest
$repo = [IO.Path]::GetFullPath((Join-Path $PSScriptRoot '..\..'))
$Base = [IO.Path]::GetFullPath($Base).TrimEnd('\')
$WorkDir = [IO.Path]::GetFullPath($WorkDir)
$py = if (Get-Command python -CommandType Function -ErrorAction SilentlyContinue) { 'python' } elseif ($env:PROJECT_PYTHON) { $env:PROJECT_PYTHON } else { 'python' }
$runtime = Join-Path $Base 'V213Runtime'
$package = Join-Path $WorkDir 'pkg'
$config = Join-Path $WorkDir 'worker.toml'
# here, because scripts/retention.py cleans this folder and keeps the newest complete backup
$backup = Join-Path "$Base-Backups" (Split-Path -Leaf $WorkDir)
$liveConfig = Join-Path $Base 'V342State\wrangler.v342.production.toml'
$kvTool = Join-Path $PSScriptRoot 'kv_snapshot.py'
$version = (Get-Content -LiteralPath (Join-Path $repo 'config\v342-publication-cadence.json') -Raw | ConvertFrom-Json).version
$zip = Join-Path $package "investor-intelligence-$version.zip"
$sha = '<zip_sha256 from build.json>'
$hint = 'nothing was changed'
$undo = "powershell -NoProfile -ExecutionPolicy Bypass -File `"$(Join-Path $PSScriptRoot 'rollback.ps1')`" -InstallRoot `"$Base`" -SnapshotDir `"$(Join-Path $WorkDir 'kv')`" -BackupDir `"$backup`" -PriorWorkerVersion <id that served before this release, from wrangler deployments list>"

function Invoke-Step([string]$Name, [string]$Exe, [string[]]$Arguments, [int[]]$Allowed = @(0)) {
    Write-Output "RELEASE $Name : $Exe $($Arguments -join ' ')"
    if ($DryRun) { return }
    [void](Get-Command $Exe -ErrorAction Stop)
    # with 2>&1 around this script a warning on stderr (wrangler prints some) would otherwise end the release half way
    $ErrorActionPreference = 'Continue'
    $global:LASTEXITCODE = -1
    try { & $Exe @Arguments } finally { $ErrorActionPreference = 'Stop' }
    if ($Allowed -notcontains $LASTEXITCODE) { throw "$Name exit code $LASTEXITCODE" }
}
function Invoke-Wrapper([string]$Name, [string[]]$Arguments) {
    Invoke-Step $Name 'powershell.exe' (@('-NoProfile', '-ExecutionPolicy', 'Bypass', '-File', (Join-Path $PSScriptRoot 'v342.ps1'), '-InstallRoot', $Base) + $Arguments)
}
# publisher every :00 (slots 01, 09, 17 UTC publish), collector every :20; the swap needs up to 45 quiet minutes before a slot
function Get-ClockReason([DateTime]$Utc) {
    $minute = $Utc.Minute
    if ($minute -ge 57 -or $minute -lt 3 -or ($minute -ge 18 -and $minute -lt 23)) { return 'a task starts now' }
    foreach ($slot in 1, 9, 17) {
        $since = $Utc.Hour * 60 + $minute - $slot * 60
        if ($since -ge -45 -and $since -lt 15) { return "publication slot $slot UTC" }
    }
}
function Get-ProcessReason {
    $scripts = (Join-Path $runtime 'scripts') + '\'
    if (Get-CimInstance Win32_Process | Where-Object { ([string]$_.CommandLine).Replace('/', '\').IndexOf($scripts, [StringComparison]::OrdinalIgnoreCase) -ge 0 }) {
        return 'the collector or publisher is running'
    }
}
function Wait-QuietMinute {
    Write-Output 'RELEASE wait : no slot minute, no running collector or publisher'
    if ($DryRun) { return }
    $shown = ''
    for ($i = 0; $i -lt $MaxWaitMinutes * 4; $i++) {
        $reason = Get-ClockReason (Get-Date).ToUniversalTime()
        if (-not $reason) { $reason = Get-ProcessReason }
        if (-not $reason) { return }
        if ($reason -ne $shown) { Write-Output "RELEASE waiting: $reason"; $shown = $reason }
        Start-Sleep -Seconds 15
    }
    throw "no quiet minute within $MaxWaitMinutes minutes"
}
function Test-Health {
    Write-Output "RELEASE health : GET /health must report product_version $version"
    if ($DryRun) { return }
    [Net.ServicePointManager]::SecurityProtocol = [Net.ServicePointManager]::SecurityProtocol -bor [Net.SecurityProtocolType]::Tls12
    $seen = ''
    foreach ($try in 1..12) {
        try { $seen = [string](Invoke-RestMethod -Uri ([uri]::new($WorkerUrl, '/health')) -TimeoutSec 20).product_version } catch { $seen = 'unreachable' }
        if ($seen -ceq $version) { return }
        Start-Sleep -Seconds 10
    }
    throw "/health reports $seen"
}

try {
    # KV capture needs it, but only after the build and a wait of up to three hours
    if (-not $DryRun -and -not $env:CLOUDFLARE_ACCOUNT_ID) { throw 'the environment variable CLOUDFLARE_ACCOUNT_ID is not set; "wrangler whoami" shows the value' }
    if (-not $DryRun) {
        if (Test-Path -LiteralPath $backup) { throw "$backup exists already, a rollback would take that older backup: use a WorkDir with a new folder name" }
        if ((Get-Content -LiteralPath (Join-Path $runtime 'config\v342-publication-cadence.json') -Raw | ConvertFrom-Json).version -ceq $version) { throw "version $version is already installed: repeat only the step that failed, or raise the version" }
    }
    Invoke-Step 'clean tree' 'git' @('-C', $repo, 'diff', '--quiet', 'HEAD')
    Invoke-Step 'build' $py @('-B', (Join-Path $PSScriptRoot 'build_v342_package.py'), '--repo', $repo, '--vendor-zip', $VendorZip, '--vendor-zip-sha256', $VendorZipSha256, '--out', $package, '--expect-version', $version, '--twice')
    if (-not $DryRun) { $sha = (Get-Content -LiteralPath (Join-Path $package 'build.json') -Raw | ConvertFrom-Json).zip_sha256 }
    Invoke-Step 'render config' $py @('-B', (Join-Path $PSScriptRoot 'render_worker_config.py'), '--template', (Join-Path $repo 'cloud\wrangler.v342.production.template.toml'), '--live', $liveConfig, '--out', $config)
    # exit code 1 lists changed keys: read them, then rerun in a new WorkDir with -AllowConfigDiff
    Invoke-Step 'diff config' $py @('-B', (Join-Path $PSScriptRoot 'worker_config_diff.py'), '--a', $liveConfig, '--b', $config) $(if ($AllowConfigDiff) { 0, 1 } else { 0 })
    Wait-QuietMinute
    Invoke-Step 'capture KV' $py @('-B', $kvTool, 'capture', '--dir', (Join-Path $WorkDir 'kv'), '--wrangler-cloud', (Join-Path $runtime 'cloud'))
    $install = @('-WorkerConfig', $config, '-PackageZip', $zip, '-ExpectedSha256', $sha)
    $hint = "production tasks may be disabled; run: v342.ps1 -Mode Rollback -InstallRoot `"$Base`" -BackupDir `"$backup`""
    Invoke-Wrapper 'quiesce' @('-Mode', 'Quiesce', '-BackupDir', $backup)
    Invoke-Wrapper 'install dry run' (@('-Mode', 'Install', '-DryRun', '-BackupDir', $backup) + $install)
    # the cleanup may take 15 minutes; until the deploy the new runtime meets the old Worker, so it comes last
    Invoke-Wrapper 'install' (@('-Mode', 'Install', '-NoRetention', '-BackupDir', $backup) + $install)
    $hint = "the new runtime is live, the Worker may be old: repeat the deploy, or roll back with $undo"
    if (-not $DryRun) { Push-Location -LiteralPath (Join-Path $runtime 'cloud') }
    try { Invoke-Step 'deploy Worker' 'node' @('node_modules\wrangler\bin\wrangler.js', 'deploy', '-c', 'wrangler.v342.production.toml') }
    finally { if (-not $DryRun) { Pop-Location } }
    Test-Health
    $hint = "runtime and Worker are both new: read the failed check; if it is real, roll back with $undo"
    Invoke-Wrapper 'verify' (@('-Mode', 'Verify') + $install)
    Invoke-Step 'livecheck KV' $py @('-B', $kvTool, 'livecheck')
    Invoke-Step 'PUT ledger' $py @('-B', (Join-Path $runtime 'scripts\v342_put_ledger.py'), 'status', '--runtime-root', $runtime)
    $hint = 'the release itself is complete, only the cleanup failed; the collector repeats it every day'
    Invoke-Step 'retention' $py @('-B', (Join-Path $runtime 'scripts\retention.py'), '--runtime-root', $runtime, '--apply')
    Write-Output "RELEASE rollback, if ever needed : $undo"
    Write-Output "NEXT notes : python $PSScriptRoot\release_notes.py <summary.md> --out <notes.md>"
    Write-Output "NEXT publish : git tag v$version, push the tag, gh release create v$version `"$zip`" `"$($zip -replace '\.zip$', '.manifest.json')`" --notes-file <notes.md>"
    # the standby checks out the tag that /health reports, so it fails until the tag exists; its seed is refused once the pool in it is older than 14 days
    Write-Output 'NEXT standby : only if the private ii-standby repo exists: run its workflow with dry_run=true, then renew its seed-latest release'
    Write-Output "RELEASE PASS version=$version dry_run=$([bool]$DryRun)"
} catch {
    Write-Output "RELEASE STOPPED $($_.Exception.Message); $hint"
    exit 1
}
