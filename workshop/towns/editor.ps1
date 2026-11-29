param([string]$Action="List")
Add-Type @'
using System;
using System.Text;
using System.Runtime.InteropServices;
public class NativeWorldMenu {
 [DllImport("user32.dll")] public static extern IntPtr GetMenu(IntPtr w);
 [DllImport("user32.dll")] public static extern IntPtr GetSubMenu(IntPtr menu,int pos);
 [DllImport("user32.dll")] public static extern int GetMenuItemCount(IntPtr menu);
 [DllImport("user32.dll")] public static extern uint GetMenuItemID(IntPtr menu,int pos);
 [DllImport("user32.dll",CharSet=CharSet.Unicode)] public static extern int GetMenuString(IntPtr menu,uint pos,StringBuilder s,int max,uint flags);
 [DllImport("user32.dll")] public static extern bool PostMessage(IntPtr w,uint m,IntPtr wp,IntPtr lp);
}
'@
$windows=@(Get-Process -Name 'World Editor' -EA SilentlyContinue | Where-Object MainWindowHandle -ne 0)
if($windows.Count -ne 1){throw 'Expected one editor window'}
$win=$windows[0]
$menu=[NativeWorldMenu]::GetMenu($win.MainWindowHandle)
function Entries([IntPtr]$m,[string]$path){
 for($j=0;$j -lt [NativeWorldMenu]::GetMenuItemCount($m);$j++){
  $buf=[Text.StringBuilder]::new(512);[void][NativeWorldMenu]::GetMenuString($m,$j,$buf,512,0x400)
  $label=$buf.ToString().Replace('&','');$sub=[NativeWorldMenu]::GetSubMenu($m,$j);$newpath="$path/$label"
  if($sub -ne [IntPtr]::Zero){Entries $sub $newpath}
  elseif($label){[pscustomobject]@{Path=$newpath; Id=[NativeWorldMenu]::GetMenuItemID($m,$j)}}
 }
}
$entries=@(Entries $menu '')
if($Action -eq 'List'){
 $win.MainWindowTitle
 $entries | Where-Object Path -match '^/File/(Close|Open|Save)|Map Size|Object Editor|Object Manager|Map Description' | Select Path,Id
} elseif($Action -eq 'CloseClean'){
 $known=(Get-Content towns/preservation.json -Raw | ConvertFrom-Json).PSObject.Properties.Name
 $caption=$win.MainWindowTitle
 $name=if($caption -match '\[([^\]]+)\]$'){[IO.Path]::GetFileName($matches[1])}else{''}
 if($name -notin $known -or $caption.Contains('*')){throw "Map is not clean: $($win.MainWindowTitle)"}
 $item=@($entries | Where-Object Path -match '^/File/Close(?:\s|$)')
 if($item.Count -ne 1){throw 'Native close command was not found uniquely'}
 [void][NativeWorldMenu]::PostMessage($win.MainWindowHandle,0x111,[IntPtr]::new([long]$item[0].Id),[IntPtr]::Zero)
} elseif($Action -eq 'Size'){
 $item=@($entries | Where-Object Path -match 'Map Size and Camera Bounds');if($item.Count -ne 1){throw 'Could not identify map bounds command'}
 [void][NativeWorldMenu]::PostMessage($win.MainWindowHandle,0x111,[IntPtr]::new([long]$item[0].Id),[IntPtr]::Zero)
}

