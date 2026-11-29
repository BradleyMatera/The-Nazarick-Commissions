$ErrorActionPreference='Stop'
$base=(Resolve-Path (Join-Path $PSScriptRoot '../..')).Path
$docs=Join-Path ([Environment]::GetFolderPath('MyDocuments')) 'Warcraft III'
$qaDir=(Resolve-Path (Join-Path $docs 'CustomMapData/NazarickTests')).Path
$dest=Join-Path $PSScriptRoot 'receipts'
[void][IO.Directory]::CreateDirectory($dest)
if(Get-Process -Name 'Warcraft III' -EA SilentlyContinue){throw 'Game client still in use'}
foreach($label in @('WardCircuitA','WardCircuitB')){
 $name='NewWorldQA-'+$label+'.w3x'
 $archive=Get-Item -LiteralPath (Join-Path $base $name)
 if($archive.Directory.FullName -ne $base -or $archive.Name -cne $name){throw 'Unexpected QA archive'}
 Remove-Item -LiteralPath $archive.FullName
 foreach($f in Get-ChildItem -LiteralPath $qaDir -Filter ($label+'_*.txt') -File){
  if($f.Directory.FullName -ne $qaDir -or $f.Name -cnotmatch ('^'+$label+'_(frame|boot|base|done|parallel|circuit|aid|levy|outbound|return|chart|town\d+|shift[0-3]_\d+)\.txt$')){continue}
  Move-Item -LiteralPath $f.FullName -Destination (Join-Path $dest $f.Name)
 }
}
foreach($name in @('release.tmp','publication.tmp')){
 $scratch=Get-Item -LiteralPath (Join-Path $PSScriptRoot $name)
 if($scratch.Directory.FullName -ne $PSScriptRoot -or $scratch.Name -cne $name){throw 'Unexpected staging file'}
 Remove-Item -LiteralPath $scratch.FullName
}
python -c "import sys;sys.path.insert(0,'towns/boroughlife');from realm import *;p=json.loads((work/'verified.json').read_text());assert sha(active)==p['sha256'] and sha(guide)==sha(work/'guide.html') and all(sha(guide.parent/n)==sha(work/n) for n in ('Town charters.jpg','Towns in play.jpg'));print(active,guide,sep='\n')"
if($LASTEXITCODE){throw 'Installed files failed verification'}
Get-Process -Name 'World Editor' -ErrorAction SilentlyContinue|Where-Object MainWindowHandle -ne 0|ForEach-Object {$_.MainWindowTitle}

