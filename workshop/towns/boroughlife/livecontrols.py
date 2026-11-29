from realm import *
p=work/'live.ps1';s=p.read_text()
needle="   'Installed map reached the game HUD and the Sanctum interface.'"
new=r'''   $p.Id | Set-Content towns/boroughlife/live.pid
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
   'Installed map reached the game HUD, opened the charter board, and accepted a posting.' '''
assert needle in s;p.write_text(s.replace(needle,new))
p=work/'click.ps1';s=(work.parent/'foreground-click.ps1').read_text();s=s.replace('!=$','!=$').replace('"*NewWorldQA-$Tag.w3x*"','"*Overlord - The Nazarick Commissions.w3x*"')
s+=r'''
. .\windows.ps1
Start-Sleep -Milliseconds 450
Snap $hw ('towns/boroughlife/'+$Tag+'.png')
'''
p.write_text(s)

