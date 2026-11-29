$ErrorActionPreference='Stop'
$build=(Resolve-Path -LiteralPath (Join-Path $PSScriptRoot '../..')).Path
$receipts=Join-Path $PSScriptRoot 'receipts'
[void][IO.Directory]::CreateDirectory($receipts)
$src=(Resolve-Path -LiteralPath (Join-Path ([Environment]::GetFolderPath('MyDocuments')) 'Warcraft III/CustomMapData/NazarickTests')).Path
$state=python towns/surveyworld/screen.py
if($state -ne 'in-game' -or (Get-Process -Name 'Warcraft III' -EA SilentlyContinue)){throw 'Installed-map test is still running'}
foreach($label in @('SurveyRoadsA','SurveyRoadsB','SurveyViews')){
 $name='NewWorldQA-'+$label+'.w3x'
 $file=Get-Item -LiteralPath (Join-Path $build $name)
 if($file.Directory.FullName -ne $build -or $file.Name -cne $name){throw 'Unexpected test archive'}
 Remove-Item -LiteralPath $file.FullName
 foreach($record in Get-ChildItem -LiteralPath $src -Filter ($label+'_*.txt') -File){
  if($record.Directory.FullName -ne $src -or $record.Name -cnotmatch ('^'+$label+'_(?:frame|boot|done|road[0-9]+|npc[0-9]+|walk[0-9]+|request|overlay|closed)\.txt$')){continue}
  $to=Join-Path $receipts $record.Name
  if(Test-Path -LiteralPath $to){throw 'Receipt already filed'}
  Move-Item -LiteralPath $record.FullName -Destination $to
 }
}
Get-Process -Name 'World Editor' -EA SilentlyContinue | select -ExpandProperty MainWindowTitle
python -c "import sys;sys.path.insert(0,'towns/surveyworld');from final import *;print('Map, chart, screenshots and field guide verified:',sha(active)==json.loads((here/'native.json').read_text())['sha256'] and sha(guide)==sha(here/'guide.html') and all(sha(guide.parent/n)==sha(here/n) for n in ('New World road chart.jpg','New World in Warcraft III.jpg')))"

