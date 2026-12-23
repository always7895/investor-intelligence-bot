"""Rollback order is code, not prose: run rollback.ps1 with recorded stand-ins for every external command."""
import json,os,random,subprocess,tempfile,unittest
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
RUN_ID='20261223T090611Z-f226ccc12adf'
FULL=['contain','stop','stop','restore','verify','sleep','pointer','worker','runtime']
# one PowerShell process runs every case; rollback.ps1 calls the stand-ins because functions win over programs on PATH
HARNESS=r'''
function global:Hit($name,$text){$global:Log+=,$text;$global:LASTEXITCODE=[int]($name -eq $global:Fail)}
function global:powershell.exe{$t=$args -join ' ';if($t -match '-Mode Contain'){Hit 'contain' 'contain'}elseif($t -match '-Mode Rollback'){Hit 'runtime' 'runtime'}else{Hit 'x' ('UNKNOWN '+$t)}}
function global:python{$t=$args -join ' ';foreach($k in 'restore','verify','pointer'){if($t -match "kv_snapshot\.py $k"){Hit $k $k}};if($t -match 'pointer'){'{"present":true,"run_id":"'+$global:Pointer+'"}'}}
function global:node{Hit 'worker' 'worker'}
function global:Stop-ScheduledTask{param($TaskName) Hit 'stop' 'stop'}
function global:Get-CimInstance{}
function global:Start-Sleep{param($Seconds) Hit 'sleep' 'sleep'}
$in=Get-Content -Raw -LiteralPath $env:RB_CASES|ConvertFrom-Json
$out=foreach($c in $in.cases){
  $global:Log=@();$global:Fail=$c.fail;$global:Pointer=$c.pointer;$global:LASTEXITCODE=0
  $p=@{InstallRoot=$in.root;SnapshotDir=$in.snap;BackupDir=$in.bk;PriorWorkerVersion='0a1b2c3d-1111-4222-8333-444455556666';StandbyOff=$true;DryRun=[bool]$c.dry}
  $text=@(& $in.script @p)
  [pscustomobject]@{rc=$LASTEXITCODE;log=@($global:Log);steps=@($text|?{"$_".StartsWith('STEP ')}).Count}
}
ConvertTo-Json -InputObject @($out) -Depth 4 -Compress|Set-Content -LiteralPath $env:RB_OUT -Encoding UTF8
'''


class RollbackOrder(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        rng=random.Random(195);other='20261221T080000Z-'+''.join(rng.choice('0123456789abcdef') for _ in range(12))
        cls.failing=[s for s in dict.fromkeys(FULL) if s not in('stop','sleep')]
        cases=[{'fail':'','pointer':RUN_ID,'dry':False}]+[{'fail':s,'pointer':RUN_ID,'dry':False} for s in cls.failing]+[{'fail':'','pointer':other,'dry':False},{'fail':'','pointer':RUN_ID,'dry':True}]
        with tempfile.TemporaryDirectory() as d:
            t=Path(d);cloud=t/'root/V213Runtime/cloud'
            for p in(cloud/'node_modules/wrangler/bin/wrangler.js',cloud/'wrangler.v342.production.toml',t/'bk/BACKUP-COMPLETE.json'):
                p.parent.mkdir(parents=True,exist_ok=True);p.write_text('{}')
            (t/'snap').mkdir();(t/'snap/index.json').write_text(json.dumps({'run_id':RUN_ID}))
            (t/'cases.json').write_text(json.dumps({'root':str(t/'root'),'snap':str(t/'snap'),'bk':str(t/'bk'),'script':str(ROOT/'tools/golive/rollback.ps1'),'cases':cases}))
            (t/'h.ps1').write_text(HARNESS)
            env={**os.environ,'RB_CASES':str(t/'cases.json'),'RB_OUT':str(t/'out.json'),'CLOUDFLARE_ACCOUNT_ID':'x','PROJECT_PYTHON':'python'}
            r=subprocess.run(['powershell.exe','-NoProfile','-ExecutionPolicy','Bypass','-File',str(t/'h.ps1')],env=env,capture_output=True,text=True,errors='replace',timeout=300)
            assert (t/'out.json').is_file(),r.stdout+r.stderr
            res=json.loads((t/'out.json').read_text('utf-8-sig'))
        cls.ok,*cls.failed,cls.wrong_pointer,cls.dry=res

    def test_full_run_uses_the_only_safe_order(self):
        self.assertEqual((self.ok['rc'],self.ok['log']),(0,FULL))

    def test_a_failure_at_any_step_stops_everything_after_it(self):
        self.assertEqual(len(self.failed),len(self.failing))
        for step,r in zip(self.failing,self.failed):
            with self.subTest(step=step):
                self.assertNotEqual(r['rc'],0);self.assertEqual(r['log'],FULL[:FULL.index(step)+1])

    def test_pointer_on_another_run_never_reaches_the_worker(self):
        self.assertNotEqual(self.wrong_pointer['rc'],0);self.assertEqual(self.wrong_pointer['log'][-1],'pointer')

    def test_dry_run_changes_nothing(self):
        self.assertEqual((self.dry['rc'],self.dry['log'],self.dry['steps']),(0,[],11))


if __name__=='__main__':
    unittest.main()
