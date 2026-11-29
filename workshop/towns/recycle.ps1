$maps=[IO.Path]::GetFullPath('C:\Users\Player\OneDrive\Documents\Warcraft III\Maps\Download')
$active='Overlord - The Nazarick Commissions.w3x'
$expected=(Get-Content towns/installed.sha256 -Raw).Trim()
if ((Get-FileHash -LiteralPath (Join-Path $maps $active)).Hash -ne $expected){throw 'Verified current map must be installed first'}
$proof=Get-Content towns/preservation.json -Raw | ConvertFrom-Json
$names=@('Great Tomp of Nazarick v1.4.w3x','Overlord - Court of Nazarick.w3x','Overlord - Depths of Nazarick.w3x','Overlord - Sovereign of Nazarick.w3x','Overlord - The Field Companies.w3x','Overlord - The Living Court.w3x','Overlord - The New World.w3x')
$paths=@()
foreach($name in $names){
 $target=[IO.Path]::GetFullPath((Join-Path $maps $name))
 if([IO.Path]::GetDirectoryName($target) -ne $maps -or $name -eq $active){throw 'Unexpected map location'}
 if(!(Test-Path -LiteralPath $target)){continue}
 $entry=$proof.PSObject.Properties[$name].Value
 if(!$entry -or @($entry.missingFiles).Count -or $entry.missingIds.PSObject.Properties.Count -gt 0 -or @( $entry.missingFunctions | Where-Object {$_ -ne 'NzRoute'} ).Count){throw "Feature review incomplete for $name"}
 if((Get-FileHash -LiteralPath $target).Hash -ne $entry.sha256){throw "The archived map has been modified: $name"}
 $paths+=$target
}
Add-Type -AssemblyName Microsoft.VisualBasic
foreach($target in $paths){
 [Microsoft.VisualBasic.FileIO.FileSystem]::DeleteFile($target,[Microsoft.VisualBasic.FileIO.UIOption]::OnlyErrorDialogs,[Microsoft.VisualBasic.FileIO.RecycleOption]::SendToRecycleBin)
 if(Test-Path -LiteralPath $target){throw "Could not recycle $target"}
}
"Recycled $($paths.Count) superseded map files."

