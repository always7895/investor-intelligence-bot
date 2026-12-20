<# Moves the InvestorIntelligence-TaifexOptionsEod daily trigger, sets StartWhenAvailable; -WhatIf previews. #>
[CmdletBinding(SupportsShouldProcess=$true)]
param([ValidatePattern('^([01]\d|2[0-3]):[0-5]\d$')][string]$DailyTime='07:30',[string]$TaskName='InvestorIntelligence-TaifexOptionsEod')
Set-StrictMode -Version Latest;$ErrorActionPreference='Stop';try{
$t=[datetime]::ParseExact($DailyTime,'HH:mm',[cultureinfo]::InvariantCulture).TimeOfDay;if($t -ge [timespan]'07:45' -and $t -le [timespan]'08:30'){throw 'TAIFEX_TIME_IN_BRIEFING_WINDOW'}
$k=Get-ScheduledTask -TaskName $TaskName;$g=@($k.Triggers);if($g.Count -ne 1){throw 'TAIFEX_TRIGGER_COUNT'}
if(-not $k.Settings.StartWhenAvailable -and $PSCmdlet.ShouldProcess($TaskName,'StartWhenAvailable true')){$s=$k.Settings;$s.StartWhenAvailable=$true;Set-ScheduledTask -TaskName $TaskName -Settings $s|Out-Null;'TAIFEX_START_WHEN_AVAILABLE_SET'}
$o=[datetime]$g[0].StartBoundary;$n=$o.Date.Add($t);if($o -eq $n){'TAIFEX_TRIGGER_UNCHANGED';return}
if($PSCmdlet.ShouldProcess($TaskName,('StartBoundary '+$o.ToString('s')+' -> '+$n.ToString('s')))){$g[0].StartBoundary=$n.ToString('s');Set-ScheduledTask -TaskName $TaskName -Trigger $g|Out-Null;'TAIFEX_TRIGGER_MOVED '+$DailyTime}
}catch{'TAIFEX_TASK_TIME_FAILED '+$_.Exception.Message;exit 1}
