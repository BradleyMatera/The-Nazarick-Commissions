param([int]$GameId,[string]$Tag,[double]$XRatio,[double]$YRatio)
$process=Get-CimInstance Win32_Process -Filter "ProcessId=$GameId"
if($process.Name -ne 'Warcraft III.exe' -or $process.CommandLine -notlike "*NewWorldQA-$Tag.w3x*"){throw 'Expected the specified QA client'}
Add-Type @'
using System;
using System.Runtime.InteropServices;
public class QAInput {
 [StructLayout(LayoutKind.Sequential)]public struct R{public int x,y,r,b;}
 [StructLayout(LayoutKind.Sequential)]public struct P{public int x,y;}
 [DllImport("user32.dll")]public static extern bool GetWindowRect(IntPtr h,out R r);
 [DllImport("user32.dll")]public static extern bool ScreenToClient(IntPtr h,ref P p);
 [DllImport("user32.dll")]public static extern bool PostMessage(IntPtr h,uint m,IntPtr wp,IntPtr lp);
}
'@
$hw=(Get-Process -Id $GameId).MainWindowHandle;$rect=[QAInput+R]::new();[void][QAInput]::GetWindowRect($hw,[ref]$rect)
$p=[QAInput+P]::new();$p.x=$rect.x+[int](($rect.r-$rect.x)*$XRatio);$p.y=$rect.y+[int](($rect.b-$rect.y)*$YRatio);[void][QAInput]::ScreenToClient($hw,[ref]$p)
$pt=[IntPtr]::new([long](($p.y -shl 16) -bor $p.x));[void][QAInput]::PostMessage($hw,0x200,[IntPtr]::Zero,$pt);[void][QAInput]::PostMessage($hw,0x201,[IntPtr]::new(1),$pt);Start-Sleep -Milliseconds 80;[void][QAInput]::PostMessage($hw,0x202,[IntPtr]::Zero,$pt)

