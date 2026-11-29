$ErrorActionPreference='Stop'
. .\windows.ps1
$map=Join-Path ([Environment]::GetFolderPath('MyDocuments')) 'Warcraft III/Maps/Download/Overlord - The Nazarick Commissions.w3x'
$hash=(Get-FileHash -LiteralPath $map -Algorithm SHA256).Hash
if($hash -ne (Get-Content -Raw characters/atelier/provinces/installed.sha256).Trim()){throw 'Installed map differs from the playtest'}
if(Get-Process -Name 'Warcraft III' -EA SilentlyContinue){throw 'A game is already open'}
$exe='F:/Games/Battle.net/Warcraft III/_retail_/x86_64/Warcraft III.exe'
$p=Start-Process $exe -ArgumentList ('-launch -loadfile "'+$map+'" -editor -testmapprofile WorldEdit -nowfpause -windowmode windowed') -WorkingDirectory ([IO.Path]::GetDirectoryName($exe)) -PassThru
$ending=(Get-Date).AddMinutes(4)
try{
 while((Get-Date) -lt $ending){
  Start-Sleep -Seconds 3
  $p.Refresh()
  if($p.HasExited){throw 'Game exited before reaching the map'}
  $window=$p.MainWindowHandle
  if(!$window){continue}
  Snap $window 'characters/atelier/provinces/live.png'
  $state=python characters/province_screen.py
  if($state -eq 'ready'){
   [void][NzWindow]::SetForegroundWindow($window)
   Start-Sleep -Milliseconds 180
   if([NzWindow]::GetForegroundWindow() -eq $window){[Windows.Forms.SendKeys]::SendWait(" ")}
  }
  if($state -eq 'in-game'){
   Start-Sleep -Seconds 3
   Snap $window 'characters/atelier/provinces/live.png'
   'Installed map reached the game HUD and the Sanctum interface.'
   return
  }
 }
 throw 'The live game HUD did not appear'
}finally{
 $spec=Get-CimInstance Win32_Process -Filter ("ProcessId="+$p.Id) -EA SilentlyContinue
 if($spec -and $spec.Name -eq 'Warcraft III.exe' -and $spec.CommandLine.Contains([IO.Path]::GetFileName($map))){$p.Kill();[void]$p.WaitForExit(15000)}
}

