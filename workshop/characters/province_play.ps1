param([string]$tag)
$map=(Resolve-Path -LiteralPath ("NewWorldQA-"+$tag+".w3x")).Path
if([IO.Path]::GetFileName($map) -ne ("NewWorldQA-"+$tag+".w3x") -or [IO.Path]::GetDirectoryName($map) -ne (Get-Location).Path){throw 'Expected the isolated QA map'}
if(Get-Process -Name 'Warcraft III' -EA SilentlyContinue){throw 'There is already a game client'}
$folder="characters/atelier/provinces"
$logdir=Join-Path ([Environment]::GetFolderPath('MyDocuments')) 'Warcraft III/CustomMapData/NazarickTests'
if(Test-Path "$logdir/$($tag)_boot.txt"){throw 'Use a new trial tag'}
$exe='F:/Games/Battle.net/Warcraft III/_retail_/x86_64/Warcraft III.exe'
$game=Start-Process $exe -ArgumentList ('-launch -loadfile "'+$map+'" -editor -testmapprofile WorldEdit -nowfpause -windowmode windowed') -WorkingDirectory ([IO.Path]::GetDirectoryName($exe)) -PassThru
$game.Id | Set-Content "$folder/$tag.pid"
$capture=(Get-Content -Raw characters/capture.ps1).Replace('2800','18000')
[IO.File]::WriteAllText((Join-Path (Get-Location) "$folder/watch.ps1"),$capture)
Start-Process powershell -ArgumentList ('-NoProfile -ExecutionPolicy Bypass -File '+$folder+'/watch.ps1 '+$game.Id+' '+$tag) -WorkingDirectory (Get-Location).Path -WindowStyle Hidden
for($a=0;$a -lt 6 -and !(Test-Path "$logdir/$($tag)_boot.txt") -and !$game.HasExited;$a++){python expedition/ready.py $game.Id $tag}
if(!(Test-Path "$logdir/$($tag)_boot.txt")){throw 'Game did not start the scenario'}

