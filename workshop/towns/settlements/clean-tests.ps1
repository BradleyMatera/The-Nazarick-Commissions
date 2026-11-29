$ErrorActionPreference='Stop'
$build=(Resolve-Path -LiteralPath (Join-Path $PSScriptRoot '../..')).Path
$logs=Join-Path ([Environment]::GetFolderPath('MyDocuments')) 'Warcraft III/CustomMapData/NazarickTests'
$tags=@('ThreeCitiesA','ThreeCitiesFinal','ThreeCitiesQuays','ThreeCitiesRoster','ThreeCitiesLedger')
if(!(Test-Path -LiteralPath (Join-Path $PSScriptRoot 'installed.sha256')) -or (Get-Process -Name 'Warcraft III' -EA SilentlyContinue)){throw 'Waiting for verification of the installed map'}
$receipt=Join-Path $PSScriptRoot 'native-trials'
[void][IO.Directory]::CreateDirectory($receipt)
foreach($tag in $tags){
 $testName='NewWorldQA-'+$tag+'.w3x'
 $testFile=Join-Path $build $testName
 if(Test-Path -LiteralPath $testFile){
  $actual=(Resolve-Path -LiteralPath $testFile).Path
  if([IO.Path]::GetDirectoryName($actual) -ne $build -or [IO.Path]::GetFileName($actual) -cne $testName){throw 'Unexpected QA file'}
  Remove-Item -LiteralPath $actual
 }
 foreach($log in Get-ChildItem -LiteralPath $logs -Filter ($tag+'_*.txt') -File){
  if($log.Directory.FullName -ne (Resolve-Path -LiteralPath $logs).Path -or $log.Name -cnotmatch ('^'+$tag+'_(case\d+|return\d+|earned\d+|service\d+|bridge\d+|watch|cleanup|closed|levy|relay|restock|button|wagon|debit|royal|skins|mandate|denied|boot|frame|done)\.txt$')){continue}
  $dest=Join-Path $receipt $log.Name
  if(Test-Path -LiteralPath $dest){throw 'Existing trial receipt'}
  Move-Item -LiteralPath $log.FullName -Destination $dest
 }
}
Write-Output 'Isolated game archives cleared and native QA receipts preserved outside Warcraft Documents.'
