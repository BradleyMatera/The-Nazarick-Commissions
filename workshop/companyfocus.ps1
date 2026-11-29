. .\windows.ps1
Add-Type @"
using System;
using System.Runtime.InteropServices;
using System.Text;
public static class TestWindow {
 public delegate bool Callback(IntPtr w,IntPtr p);
 [DllImport("user32.dll")] public static extern bool EnumWindows(Callback c,IntPtr p);
 [DllImport("user32.dll")] public static extern uint GetWindowThreadProcessId(IntPtr h,out uint id);
 [DllImport("user32.dll",CharSet=CharSet.Unicode)] public static extern int GetWindowText(IntPtr w,StringBuilder s,int len);
 [DllImport("user32.dll")] public static extern bool ShowWindow(IntPtr w,int mode);
}
"@
$testId=[int]$args[0]
if(!(Get-CimInstance Win32_Process -Filter "ProcessId=$testId").CommandLine.Contains("NewWorldQA-")){throw 'Not a test map'}
$cb=[TestWindow+Callback]{param($w,$p) $windowProc=[uint32]0;[void][TestWindow]::GetWindowThreadProcessId($w,[ref]$windowProc);if($windowProc -eq $testId){$name=[Text.StringBuilder]::new(200);[void][TestWindow]::GetWindowText($w,$name,200);if($name.ToString() -eq 'Warcraft III'){[void][TestWindow]::ShowWindow($w,5);$rect=[NzWindow+R]::new();[void][NzWindow]::GetWindowRect($w,[ref]$rect);if(($rect.Rt-$rect.L) -gt 700 -and ($rect.B-$rect.T) -gt 500){[void][NzWindow]::SetForegroundWindow($w);Start-Sleep -Milliseconds 200;if([NzWindow]::GetForegroundWindow() -eq $w){[Windows.Forms.SendKeys]::SendWait("^8");Start-Sleep -Milliseconds 140;[Windows.Forms.SendKeys]::SendWait("88");Write-Host "Sent to game surface" } }}};return $true}
[void][TestWindow]::EnumWindows($cb,[IntPtr]::Zero)



