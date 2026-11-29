$ErrorActionPreference='Stop'
$build=(Resolve-Path -LiteralPath (Join-Path $PSScriptRoot '../..')).Path
$logs=(Resolve-Path -LiteralPath (Join-Path ([Environment]::GetFolderPath('MyDocuments')) 'Warcraft III/CustomMapData/NazarickTests')).Path
if(!(Test-Path -LiteralPath (Join-Path $PSScriptRoot 'installed.sha256')) -or (Get-Process -Name 'Warcraft III' -EA SilentlyContinue)){throw 'Installed-map check is pending'}
$receipts=Join-Path $PSScriptRoot 'native-results'
[void][IO.Directory]::CreateDirectory($receipts)
foreach($tag in @('LakeCourtFirst','LakeCourtRelease','LakeCourtRoutes','LakeCourtPaths','LakeCourtPatrol','LakeCourtLanding')){
 $mapName='NewWorldQA-'+$tag+'.w3x'
 $file=Join-Path $build $mapName
 if(Test-Path -LiteralPath $file){
  $actual=(Resolve-Path -LiteralPath $file).Path
  if([IO.Path]::GetDirectoryName($actual) -ne $build -or [IO.Path]::GetFileName($actual) -cne $mapName){throw 'Unexpected isolated archive'}
  Remove-Item -LiteralPath $actual
 }
 foreach($log in Get-ChildItem -LiteralPath $logs -Filter ($tag+'_*.txt') -File){
  if($log.Directory.FullName -ne $logs -or $log.Name -cnotmatch ('^'+$tag+'_(case\d+|return\d+|view\d+|clan\d+v\d+|earned\d+|service\d+|board\d+|cameraend\d+|(?:walking|positions)\d+(?:v\d+)?|fishtrade|warrant|embargo|denied|boot|frame|done)\.txt$')){continue}
  $dest=Join-Path $receipts $log.Name
  if(Test-Path -LiteralPath $dest){throw 'Receipt already exists'}
  Move-Item -LiteralPath $log.FullName -Destination $dest
 }
}
Write-Output 'Isolated playtest archives removed. Playtest results preserved in the build workspace.'
