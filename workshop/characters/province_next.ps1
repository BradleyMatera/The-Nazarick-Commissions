param([string]$Prior,[string]$Next)
$dir=Join-Path ([Environment]::GetFolderPath('MyDocuments')) 'Warcraft III/CustomMapData/NazarickTests'
$testPid=[int](Get-Content -LiteralPath "characters/atelier/provinces/$Prior.pid")
$ending=(Get-Date).AddMinutes(19)
while(!(Test-Path -LiteralPath "$dir/$($Prior)_done.txt")){
 if((Get-Date) -gt $ending -or !(Get-Process -Id $testPid -EA SilentlyContinue)){throw "The running test did not finish"}
 Start-Sleep -Seconds 3
}
$spec=Get-CimInstance Win32_Process -Filter "ProcessId=$testPid"
if($spec.Name -ne 'Warcraft III.exe' -or !$spec.CommandLine.Contains("NewWorldQA-$Prior.w3x")){throw "Refusing to close an unrelated window"}
$process=Get-Process -Id $testPid
$process.Kill()
if(!$process.WaitForExit(20000)){throw "Game client still running"}
if($Next){& .\characters\province_play.ps1 $Next}

