$ErrorActionPreference='Stop'
$build=(Resolve-Path -LiteralPath (Join-Path $PSScriptRoot '../..')).Path
$logDir=(Resolve-Path -LiteralPath (Join-Path ([Environment]::GetFolderPath('MyDocuments')) 'Warcraft III/CustomMapData/NazarickTests')).Path
$proof=Join-Path $PSScriptRoot 'native-results'
[void][IO.Directory]::CreateDirectory($proof)
if(!(Test-Path -LiteralPath (Join-Path $PSScriptRoot 'installed.sha256')) -or (Get-Process -Name 'Warcraft III' -EA SilentlyContinue)){throw 'Live-map check is pending'}
foreach($tag in @('ForestScripture01','ForestScriptureWatch')){
 $file=(Resolve-Path -LiteralPath (Join-Path $build ('NewWorldQA-'+$tag+'.w3x'))).Path
 if([IO.Path]::GetDirectoryName($file) -ne $build -or [IO.Path]::GetFileName($file) -cne ('NewWorldQA-'+$tag+'.w3x')){throw 'Unexpected QA archive'}
 Remove-Item -LiteralPath $file
 foreach($f in Get-ChildItem -LiteralPath $logDir -Filter ($tag+'_*.txt') -File){
  if($f.Directory.FullName -ne $logDir -or $f.Name -cnotmatch ('^'+$tag+'_(boot|frame|done|denied|rulers|(?:skins|view|case|return|earned|service|closure|trade|cameraend)\d+|(?:group|station)\d+v\d+)\.txt$')){continue}
  $dest=Join-Path $proof $f.Name
  if(Test-Path -LiteralPath $dest){throw 'Duplicate receipt'}
  Move-Item -LiteralPath $f.FullName -Destination $dest
 }
}
'Isolated test archives removed and receipts filed.'

