param([int]$GameId,[string]$Tag,[double]$XRatio,[double]$YRatio)
$process=Get-CimInstance Win32_Process -Filter "ProcessId=$GameId"
if($process.Name -ne 'Warcraft III.exe' -or $process.CommandLine -notlike "*Overlord - The Nazarick Commissions.w3x*"){throw 'Unexpected client'}
Add-Type @'
using System;using System.Runtime.InteropServices;
public class ActiveQA {
 public struct R{public int x,y,r,b;}public struct P{public int x,y;}
 [DllImport("user32.dll")]public static extern bool GetWindowRect(IntPtr h,out R r);
 [DllImport("user32.dll")]public static extern bool SetCursorPos(int x,int y);
 [DllImport("user32.dll")]public static extern bool GetCursorPos(out P p);
 [DllImport("user32.dll")]public static extern IntPtr WindowFromPoint(P p);
 [DllImport("user32.dll")]public static extern uint GetWindowThreadProcessId(IntPtr h,out uint pid);
 [DllImport("user32.dll")]public static extern void mouse_event(uint flag,uint dx,uint dy,uint data,UIntPtr extra);
}
'@
$hw=(Get-Process -Id $GameId).MainWindowHandle;$sh=New-Object -ComObject WScript.Shell; [void]$sh.AppActivate($GameId);Start-Sleep -Milliseconds 450
$r=[ActiveQA+R]::new();[void][ActiveQA]::GetWindowRect($hw,[ref]$r);$p=[ActiveQA+P]::new();$p.x=$r.x+[int](($r.r-$r.x)*$XRatio);$p.y=$r.y+[int](($r.b-$r.y)*$YRatio)
$win=[ActiveQA]::WindowFromPoint($p);[uint32]$procId=0;[void][ActiveQA]::GetWindowThreadProcessId($win,[ref]$procId);if($procId -ne $GameId){throw 'QA client is not at target point'}
$origin=[ActiveQA+P]::new();[void][ActiveQA]::GetCursorPos([ref]$origin)
[void][ActiveQA]::SetCursorPos($p.x,$p.y);Start-Sleep -Milliseconds 120;[ActiveQA]::mouse_event(2,0,0,0,[UIntPtr]::Zero);Start-Sleep -Milliseconds 100;[ActiveQA]::mouse_event(4,0,0,0,[UIntPtr]::Zero);Start-Sleep -Milliseconds 150;[void][ActiveQA]::SetCursorPos($origin.x,$origin.y)


. .\windows.ps1
Start-Sleep -Milliseconds 450
Snap $hw ('towns/boroughlife/'+$Tag+'.png')
