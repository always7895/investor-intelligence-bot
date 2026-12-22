[CmdletBinding()] param([ValidateRange(20,120)][int]$CohortLimit = 80, [ValidatePattern('^[A-Za-z0-9._-]{1,32}$')][string]$CohortSeed = 'V342-FULL')
$ErrorActionPreference = 'Stop'; $here = Split-Path -Parent $MyInvocation.MyCommand.Path; $py = if ($env:PROJECT_PYTHON) { $env:PROJECT_PYTHON } else { (Get-Command python -ErrorAction Stop).Source }
$names = 'SEC_CONTACT_EMAIL', 'SEC_CORE_USER_AGENT', 'B33_COHORT_SEED', 'B33_COHORT_LIMIT', 'II_S1_CACHE_ONLY', 'PYTHONPATH', 'B33_CACHE_NAMESPACE', 'PYTHONUTF8'; $saved = @{}; foreach ($n in $names) { $saved[$n] = [Environment]::GetEnvironmentVariable($n, 'Process') }
try {
    foreach ($n in 'SEC_CONTACT_EMAIL', 'SEC_CORE_USER_AGENT') { if ([string]::IsNullOrWhiteSpace($saved[$n])) { [Environment]::SetEnvironmentVariable($n, [Environment]::GetEnvironmentVariable($n, 'User'), 'Process') } }
    $env:PYTHONPATH = Join-Path $here 'v342_guard'; $env:B33_CACHE_NAMESPACE = $CohortSeed; $env:B33_COHORT_SEED = $CohortSeed; $env:B33_COHORT_LIMIT = "$CohortLimit"; $env:II_S1_CACHE_ONLY = '1'; $env:PYTHONUTF8 = '1'
    # one process runs all 12 steps and prints the STEP / V342_SEC_12STEP lines v342_cycle parses
    Push-Location (Split-Path -Parent $here); try { & $py -B (Join-Path $here 'sec_core_b33.py') run-all | ForEach-Object { Write-Host ([string]$_) }; $code = $LASTEXITCODE } finally { Pop-Location }
    exit $code
} finally { foreach ($n in $names) { [Environment]::SetEnvironmentVariable($n, $saved[$n], 'Process') } }
