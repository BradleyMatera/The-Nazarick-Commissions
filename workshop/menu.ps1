Add-Type @"
using System;
using System.Runtime.InteropServices;
using System.Text;
public static class NzMenuWin {
 [DllImport("user32.dll")] public static extern IntPtr GetMenu(IntPtr hwnd);
 [DllImport("user32.dll")] public static extern IntPtr GetSubMenu(IntPtr menu,int pos);
 [DllImport("user32.dll")] public static extern int GetMenuItemCount(IntPtr menu);
 [DllImport("user32.dll",CharSet=CharSet.Unicode)] public static extern int GetMenuString(IntPtr menu,int pos,StringBuilder buf,int len,int flags);
 [DllImport("user32.dll")] public static extern int GetMenuItemID(IntPtr menu,int pos);
 [DllImport("user32.dll")] public static extern bool PostMessage(IntPtr hwnd,int msg,IntPtr wp,IntPtr lp);
}
"@
function ReadMenu([IntPtr]$m,[string]$label) {
 for($j=0;$j -lt [NzMenuWin]::GetMenuItemCount($m);$j++) {
  $s=[Text.StringBuilder]::new(1024);$null=[NzMenuWin]::GetMenuString($m,$j,$s,1024,1024)
  $sub=[NzMenuWin]::GetSubMenu($m,$j)
  if($sub -ne 0){ReadMenu $sub ($label+'/'+$s.ToString())}else{[pscustomobject]@{Name=($label+'/'+$s.ToString());Id=[NzMenuWin]::GetMenuItemID($m,$j)}}
 }
}

