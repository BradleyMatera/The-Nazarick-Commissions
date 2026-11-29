param([int]$first=1,[int]$last=44,[string]$take='main')
$ErrorActionPreference='Stop'
$folder=Join-Path $PSScriptRoot 'officer-film'
$test=Join-Path $folder 'OfficerFilmQA.w3x'
$pidfile=Join-Path $folder 'game.pid'
$prior=Get-Process -Name 'Warcraft III' -ErrorAction SilentlyContinue
if($prior){
    if($prior.Count -gt 1 -or $prior.Id -ne [int](Get-Content $pidfile)){throw 'Different game is running'}
    $proc=Get-CimInstance Win32_Process -Filter "ProcessId=$($prior.Id)"
    if(!$proc.CommandLine.Contains($test)){throw 'Unexpected map'}
    Stop-Process -Id $prior.Id
    $prior.WaitForExit(10000)|Out-Null
}
$recorders=Get-CimInstance Win32_Process -Filter "Name='python.exe'" | Where-Object {$_.CommandLine -match 'python(?:\.exe)?"?\s+-u\s+film_capture\.py\s*$'}
foreach ($proc in $recorders){Stop-Process -Id $proc.ProcessId}
New-Item -ItemType Directory -Path (Join-Path $folder $take) -ErrorAction SilentlyContinue |Out-Null
foreach ($n in @('takes','observed.tsv')){
    $src=Join-Path $folder $n
    $dest=Join-Path (Join-Path $folder $take) $n
    if(Test-Path -LiteralPath $src){
        if((Resolve-Path -LiteralPath $src).Path -notlike "$folder\*"){throw 'Unexpected capture folder'}
        if(Test-Path -LiteralPath $dest){throw 'Take already exists'}
        Move-Item -LiteralPath $src -Destination $dest
    }
}
$log='C:\Users\bradm\OneDrive\Documents\Warcraft III\CustomMapData\NazarickTests\officer-film-live.txt'
if(Test-Path -LiteralPath $log){Remove-Item -LiteralPath $log}
python -u film_officers.py $first $last
if($LASTEXITCODE -ne 0){throw 'QA build failed'}
$p=Start-Process 'F:\Games\Battle.net\Warcraft III\_retail_\x86_64\Warcraft III.exe' -ArgumentList ('-launch -loadfile "'+$test+'" -editor -testmapprofile WorldEdit -nowfpause -windowmode windowed') -PassThru
$p.Id | Set-Content $pidfile
