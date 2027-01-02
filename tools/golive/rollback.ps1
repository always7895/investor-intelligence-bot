<#
.SYNOPSIS
Production rollback to previous release.
#>
[CmdletBinding()] param([Parameter(Mandatory=$true)][string]$InstallRoot,[Parameter(Mandatory=$true)][string]$SnapshotDir,[Parameter(Mandatory=$true)][string]$BackupDir,[Parameter(Mandatory=$true)][ValidatePattern('^\w[\w.-]*$')][string]$PriorWorkerVersion,[switch]$StandbyOff,[switch]$DryRun)
$ErrorActionPreference='Stop';function Full($p){[IO.Path]::GetFullPath($p).TrimEnd('\')};function Q($s){if($s -match '^[\w:\\.-]+$'){$s}else{"'"+$s.Replace("'","''")+"'"}};function _tl($p){Test-Path -LiteralPath $p -PathType Leaf}
$InstallRoot=Full $InstallRoot;$SnapshotDir=Full $SnapshotDir;$BackupDir=Full $BackupDir;$rt="$InstallRoot\V213Runtime";$idx="$SnapshotDir\index.json"
$wj='cloud\node_modules\wrangler\bin\wrangler.js';$wr=if(_tl "$rt\$wj"){"$rt\$wj"}elseif(_tl "$BackupDir\runtime\$wj"){"$BackupDir\runtime\$wj"}else{"$rt\$wj"}
$ct='wrangler.v342.production.toml';$cf=if(_tl "$rt\cloud\$ct"){"$rt\cloud\$ct"}elseif(_tl "$InstallRoot\V342State\$ct"){"$InstallRoot\V342State\$ct"}else{"$rt\cloud\$ct"}
$cd=if(_tl "$rt\$wj"){"$rt\cloud"}else{"$BackupDir\runtime\cloud"};$py=if($env:PROJECT_PYTHON){$env:PROJECT_PYTHON}else{'python'}
$v342="powershell.exe -NoProfile -ExecutionPolicy Bypass -File $(Q "$PSScriptRoot\v342.ps1") -InstallRoot $(Q $InstallRoot)";$kv="& $(Q $py) $(Q "$PSScriptRoot\kv_snapshot.py")"
$mt="`$_.CommandLine -and `$_.CommandLine.Replace('/','\').IndexOf('$($rt.Replace("'","''"))\',[StringComparison]5) -ge 0"
$steps=@(
'MANUAL disable private ii-standby STANDBY_ENABLED=false and wait for runs to finish'
"$v342 -Mode Contain"
'try { Stop-ScheduledTask -TaskName InvestorIntelligenceSealedFreshness } catch {}'
'try { Stop-ScheduledTask -TaskName InvestorIntelligenceOffslotCollect } catch {}'
"for (`$i=0; Get-CimInstance Win32_Process|Where-Object { $mt }; `$i++) { if (`$i -ge 60) { throw 'runtime processes still active' }; Start-Sleep -Seconds 5 }"
"$kv restore --dir $(Q $SnapshotDir) --wrangler-cloud $(Q $cd)"
"$kv verify --dir $(Q $SnapshotDir)"
'Start-Sleep -Seconds 60'
"if (($kv pointer|ConvertFrom-Json).run_id -cne (Get-Content -Raw -LiteralPath $(Q $idx)|ConvertFrom-Json).run_id) { throw 'KV pointer mismatch' }"
"node $(Q $wr) rollback $PriorWorkerVersion -y -m `"rollback`" -c $(Q $cf)"
"$v342 -Mode Rollback -LogonType Interactive -BackupDir $(Q $BackupDir)"
)
if($DryRun){$steps|%{"STEP $_"};exit 0}
$miss=@($idx,"$BackupDir\BACKUP-COMPLETE.json",$wr,$cf|?{-not (_tl $_)});if(-not $env:CLOUDFLARE_ACCOUNT_ID){$miss+='CLOUDFLARE_ACCOUNT_ID'}
if($miss){[Console]::Error.WriteLine("ROLLBACK REFUSED, nothing changed. Missing: $($miss -join ', ')");exit 1}
for($s=0;$s -lt $steps.Count;$s++){
"STEP $($steps[$s])";try{
if($steps[$s] -like 'MANUAL *'){if(-not $StandbyOff -and (Read-Host 'Type DONE') -cne 'DONE'){throw 'not confirmed'}}
else{$global:LASTEXITCODE=0;if($steps[$s] -match '^(?:& |node |powershell\.exe )|kv_snapshot\.py'){$ErrorActionPreference='Continue'};try{Invoke-Expression $steps[$s]}finally{$ErrorActionPreference='Stop'};if($LASTEXITCODE -ne 0){throw "exit code $LASTEXITCODE"}}
}catch{[Console]::Error.WriteLine("ROLLBACK STOPPED: $($_.Exception.Message)");$steps[$s..($steps.Count-1)]|%{[Console]::Error.WriteLine("  $_")};exit 1}
}
'ROLLBACK PASS'
