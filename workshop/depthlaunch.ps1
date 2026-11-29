param([string]$Name)
$path=(Resolve-Path -LiteralPath $Name).Path
if((Split-Path $path -Parent) -ne (Get-Location).Path -or !(Split-Path -Leaf $path).StartsWith("NewWorldQA-")){throw 'Expected an isolated QA map'}
if(Get-Process -Name 'Warcraft III' -ErrorAction SilentlyContinue){throw 'A Warcraft session is running'}
$p=Start-Process 'F:\Games\Battle.net\Warcraft III\_retail_\x86_64\Warcraft III.exe' -ArgumentList ('-launch -loadfile "'+$path+'" -editor -testmapprofile WorldEdit -nowfpause -windowmode windowed') -WorkingDirectory 'F:\Games\Battle.net\Warcraft III\_retail_\x86_64' -PassThru
Write-Output $p.Id
for($n=0;$n -lt 150;$n++){
 if($p.HasExited){return}
 $p.Refresh()
 if($p.WorkingSet64 -gt 8GB){$p.Kill(); [void]$p.WaitForExit(8000); Write-Output 'Stopped oversized QA load';return}
 Start-Sleep -Milliseconds 800
}

