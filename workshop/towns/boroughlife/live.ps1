$ErrorActionPreference='Stop'
. .\windows.ps1
$map=Join-Path ([Environment]::GetFolderPath('MyDocuments')) 'Warcraft III/Maps/Download/Overlord - The Nazarick Commissions.w3x'
$hash=(Get-FileHash -LiteralPath $map -Algorithm SHA256).Hash
if($hash -ne (Get-Content -Raw towns/boroughlife/installed.sha256).Trim()){throw 'Installed map differs from the playtest'}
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
  Snap $window 'towns/boroughlife/live.png'
  $state=python towns/boroughlife/screen.py
  if($state -eq 'ready'){
   [void][NzWindow]::SetForegroundWindow($window)
   Start-Sleep -Milliseconds 180
   if([NzWindow]::GetForegroundWindow() -eq $window){[Windows.Forms.SendKeys]::SendWait(" ")}
  }
  if($state -eq 'in-game'){
   Start-Sleep -Seconds 3
   Snap $window 'towns/boroughlife/live.png'
   $p.Id | Set-Content towns/boroughlife/live.pid
   $shell=New-Object -ComObject WScript.Shell
   [void]$shell.AppActivate($p.Id)
   Start-Sleep -Milliseconds 550
   if([NzWindow]::GetForegroundWindow() -ne $window){throw 'The installed test window did not take focus'}
   [Windows.Forms.SendKeys]::SendWait("{ENTER}")
   Start-Sleep -Milliseconds 200
   [Windows.Forms.SendKeys]::SendWait("-envoys")
   Start-Sleep -Milliseconds 150
   [Windows.Forms.SendKeys]::SendWait("{ENTER}")
   Start-Sleep -Milliseconds 850
   Snap $window 'towns/boroughlife/board.png'
   $until=(Get-Date).AddMinutes(5)
   while(!(Test-Path 'towns/boroughlife/live-confirmed') -and (Get-Date) -lt $until){Start-Sleep -Milliseconds 500}
   if(!(Test-Path 'towns/boroughlife/live-confirmed')){throw 'Live town board confirmation timed out'}
   'Installed map reached the game HUD, opened the charter board, and accepted a posting.' 
   return
  }
 }
 throw 'The live game HUD did not appear'
}finally{
 $spec=Get-CimInstance Win32_Process -Filter ("ProcessId="+$p.Id) -EA SilentlyContinue
 if($spec -and $spec.Name -eq 'Warcraft III.exe' -and $spec.CommandLine.Contains([IO.Path]::GetFileName($map))){$p.Kill();[void]$p.WaitForExit(15000)}
}

