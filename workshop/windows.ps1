Add-Type -AssemblyName UIAutomationClient,UIAutomationTypes,System.Drawing,System.Windows.Forms
Add-Type @"
using System;
using System.Runtime.InteropServices;
public static class NzWindow {
 [DllImport("user32.dll")] public static extern bool PrintWindow(IntPtr hwnd, IntPtr hdc,int flags);
 [DllImport("user32.dll")] public static extern bool GetWindowRect(IntPtr hwnd,out R rect);
 [DllImport("user32.dll")] public static extern bool SetForegroundWindow(IntPtr hwnd);
 [DllImport("user32.dll")] public static extern IntPtr GetForegroundWindow();
 [DllImport("user32.dll")] public static extern IntPtr GetLastActivePopup(IntPtr hwnd);
 [DllImport("user32.dll")] public static extern IntPtr SendMessage(IntPtr hwnd,int msg,IntPtr wp,IntPtr lp);
 public struct R {public int L,T,Rt,B;}
}
"@
function Snap([IntPtr]$hw,[string]$name) {
 $r=[NzWindow+R]::new();[void][NzWindow]::GetWindowRect($hw,[ref]$r);$w=$r.Rt-$r.L;$h=$r.B-$r.T
 if($w -le 0 -or $h -le 0){return}
 $b=[Drawing.Bitmap]::new($w,$h);$g=[Drawing.Graphics]::FromImage($b);$dc=$g.GetHdc()
 try {[void][NzWindow]::PrintWindow($hw,$dc,2)}finally{$g.ReleaseHdc($dc);$g.Dispose()}
 $s=[Drawing.Bitmap]::new($b,([int][Math]::Min(880,$w)),([int]($h*[Math]::Min(880,$w)/$w)))
 $s.Save((Join-Path (Get-Location) $name),[Drawing.Imaging.ImageFormat]::Png);$s.Dispose();$b.Dispose()
}
function WindowInfo([IntPtr]$hw) {
 $root=[Windows.Automation.AutomationElement]::FromHandle($hw)
 $root.Current.Name
 $root.FindAll([Windows.Automation.TreeScope]::Children,[Windows.Automation.Condition]::TrueCondition) | ForEach-Object { $_.Current.ControlType.ProgrammaticName+' '+$_.Current.Name }
}

