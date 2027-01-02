<#
.SYNOPSIS
Release runner in strict runbook order.
#>
[CmdletBinding()] param([Parameter(Mandatory=$true)][string]$VendorZip,[Parameter(Mandatory=$true)][string]$VendorZipSha256,[Parameter(Mandatory=$true)][string]$WorkDir,[Parameter(Mandatory=$true)][uri]$WorkerUrl,[string]$Base=(Join-Path $env:LOCALAPPDATA 'InvestorIntelligence'),[int]$MaxWaitMinutes=180,[switch]$AllowConfigDiff,[switch]$DryRun)
$ErrorActionPreference='Stop';Set-StrictMode -Version Latest;Set-Alias _jp Join-Path
$repo=[IO.Path]::GetFullPath((_jp $PSScriptRoot '..\..'));$Base=[IO.Path]::GetFullPath($Base).TrimEnd('\');$WorkDir=[IO.Path]::GetFullPath($WorkDir)
$py=if(Get-Command python -CommandType Function -EA 0){'python'}elseif($env:PROJECT_PYTHON){$env:PROJECT_PYTHON}else{'python'}
$runtime=_jp $Base 'V213Runtime';$package=_jp $WorkDir 'pkg';$config=_jp $WorkDir 'worker.toml';$backup=_jp "$Base-Backups" (Split-Path -Leaf $WorkDir)
$liveConfig=_jp $Base 'V342State\wrangler.v342.production.toml';$kvTool=_jp $PSScriptRoot 'kv_snapshot.py'
$version=(Get-Content -LiteralPath (_jp $repo 'config\v342-publication-cadence.json') -Raw|ConvertFrom-Json).version
$zip=_jp $package "investor-intelligence-$version.zip";$sha='<zip_sha256 from build.json>';$hint='nothing was changed'
$undo="powershell -NoProfile -ExecutionPolicy Bypass -File `"$(_jp $PSScriptRoot 'rollback.ps1')`" -InstallRoot `"$Base`" -SnapshotDir `"$(_jp $WorkDir 'kv')`" -BackupDir `"$backup`" -PriorWorkerVersion <id>"
function Invoke-Step([string]$Name,[string]$Exe,[string[]]$Arguments,[int[]]$Allowed=@(0)){
Write-Output "RELEASE $Name : $Exe $($Arguments -join ' ')";if($DryRun){return};[void](Get-Command $Exe -EA Stop)
$ErrorActionPreference='Continue';$global:LASTEXITCODE=-1;try{& $Exe @Arguments}finally{$ErrorActionPreference='Stop'}
if($Allowed -notcontains $LASTEXITCODE){throw "$Name exit code $LASTEXITCODE"}
}
function _iw($n,[string[]]$a){Invoke-Step $n 'powershell.exe' (@('-NoProfile','-ExecutionPolicy','Bypass','-File',(_jp $PSScriptRoot 'v342.ps1'),'-InstallRoot',$Base)+$a)}
function Get-ClockReason([DateTime]$Utc){
$m=$Utc.Minute;if($m -ge 57 -or $m -lt 3 -or ($m -ge 18 -and $m -lt 23)){return 'a task starts now'}
foreach($s in 1,9,17){$d=$Utc.Hour*60+$m-$s*60;if($d -ge -45 -and $d -lt 15){return "publication slot $s UTC"}}
}
function _wait{
Write-Output 'RELEASE wait : quiet window';if($DryRun){return};$sh='';$sc=(_jp $runtime 'scripts')+'\'
for($i=0;$i -lt $MaxWaitMinutes*4;$i++){
$r=Get-ClockReason (Get-Date).ToUniversalTime();if(-not $r -and (Get-CimInstance Win32_Process|?{("$($_.CommandLine)").Replace('/','\').IndexOf($sc,[StringComparison]5) -ge 0})){$r='the collector or publisher is running'}
if(-not $r){return};if($r -ne $sh){Write-Output "RELEASE waiting: $r";$sh=$r};Start-Sleep -Seconds 15
};throw "no quiet minute within $MaxWaitMinutes minutes"
}
function _hlth{
Write-Output "RELEASE health : GET /health $version";if($DryRun){return};[Net.ServicePointManager]::SecurityProtocol=[Net.ServicePointManager]::SecurityProtocol -bor [Net.SecurityProtocolType]::Tls12;$s=''
foreach($t in 1..12){try{$s=[string](Invoke-RestMethod -Uri ([uri]::new($WorkerUrl,'/health')) -TimeoutSec 20).product_version}catch{$s='unreachable'};if($s -ceq $version){return};Start-Sleep -Seconds 10};throw "/health reports $s"
}
try{
if(-not $DryRun){
if(-not $env:CLOUDFLARE_ACCOUNT_ID){throw 'the environment variable CLOUDFLARE_ACCOUNT_ID is not set; "wrangler whoami" shows the value'}
if(Test-Path -LiteralPath $backup){throw "$backup exists already: use a new WorkDir"}
if((Get-Content -LiteralPath (_jp $runtime 'config\v342-publication-cadence.json') -Raw|ConvertFrom-Json).version -ceq $version){throw "version $version is already installed"}
}
Invoke-Step 'clean tree' 'git' @('-C',$repo,'diff','--quiet','HEAD')
Invoke-Step 'build' $py @('-B',(_jp $PSScriptRoot 'build_v342_package.py'),'--repo',$repo,'--vendor-zip',$VendorZip,'--vendor-zip-sha256',$VendorZipSha256,'--out',$package,'--expect-version',$version,'--twice')
if(-not $DryRun){$sha=(Get-Content -LiteralPath (_jp $package 'build.json') -Raw|ConvertFrom-Json).zip_sha256}
Invoke-Step 'render config' $py @('-B',(_jp $PSScriptRoot 'render_worker_config.py'),'--template',(_jp $repo 'cloud\wrangler.v342.production.template.toml'),'--live',$liveConfig,'--out',$config)
Invoke-Step 'diff config' $py @('-B',(_jp $PSScriptRoot 'worker_config_diff.py'),'--a',$liveConfig,'--b',$config) $(if($AllowConfigDiff){0,1}else{0})
_wait
Invoke-Step 'capture KV' $py @('-B',$kvTool,'capture','--dir',(_jp $WorkDir 'kv'),'--wrangler-cloud',(_jp $runtime 'cloud'))
$inst=@('-WorkerConfig',$config,'-PackageZip',$zip,'-ExpectedSha256',$sha)
$hint="tasks disabled; run v342.ps1 -Mode Rollback -InstallRoot `"$Base`" -BackupDir `"$backup`""
_iw 'quiesce' @('-Mode','Quiesce','-BackupDir',$backup)
_iw 'install dry run' (@('-Mode','Install','-DryRun','-BackupDir',$backup)+$inst)
_iw 'install' (@('-Mode','Install','-NoRetention','-BackupDir',$backup)+$inst)
$hint="new runtime live; repeat deploy or roll back: $undo"
if(-not $DryRun){Push-Location -LiteralPath (_jp $runtime 'cloud')}
try{Invoke-Step 'deploy Worker' 'node' @('node_modules\wrangler\bin\wrangler.js','deploy','-c','wrangler.v342.production.toml')}finally{if(-not $DryRun){Pop-Location}}
_hlth;$hint="verify failed; if real, roll back: $undo"
_iw 'verify' (@('-Mode','Verify')+$inst)
Invoke-Step 'livecheck KV' $py @('-B',$kvTool,'livecheck')
Invoke-Step 'PUT ledger' $py @('-B',(_jp $runtime 'scripts\v342_put_ledger.py'),'status','--runtime-root',$runtime)
$hint='release complete; only retention failed'
Invoke-Step 'retention' $py @('-B',(_jp $runtime 'scripts\retention.py'),'--runtime-root',$runtime,'--apply')
Write-Output "RELEASE rollback : $undo`nNEXT notes : python $PSScriptRoot\release_notes.py <summary.md> --out <notes.md>`nNEXT publish : git tag v$version && gh release create v$version `"$zip`" `"$($zip -replace '\.zip$','.manifest.json')`" --notes-file <notes.md>"
Write-Output "RELEASE PASS version=$version dry_run=$([bool]$DryRun)"
}catch{Write-Output "RELEASE STOPPED $($_.Exception.Message); $hint";exit 1}
