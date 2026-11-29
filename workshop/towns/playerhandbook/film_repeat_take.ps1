param([Parameter(Mandatory=$true)][int]$officer)
$ErrorActionPreference='Stop'
if($officer -lt 1 -or $officer -gt 44){throw 'Invalid officer number'}
$folder=(Resolve-Path (Join-Path $PSScriptRoot 'officer-film')).Path
$idFilm=[int](Get-Content (Join-Path $folder 'game.pid'))
$test=Get-CimInstance Win32_Process -Filter "ProcessId=$idFilm"
if($test.Name -ne 'Warcraft III.exe' -or !$test.CommandLine.Contains((Join-Path $folder 'OfficerFilmQA.w3x'))){throw 'Wrong game'}
$log=Join-Path ([Environment]::GetFolderPath('MyDocuments')) 'Warcraft III\CustomMapData\NazarickTests\officer-film-live.txt'
if(!(Select-String -LiteralPath $log -Pattern 'FILM 45 0 done' -Quiet)){throw 'Film rotation is still active'}
$prefix=('{0:D2}' -f $officer)
$backup=Join-Path $folder ('replay-'+$prefix+'-'+(Get-Date -Format HHmmss))
New-Item -Type Directory -Path $backup | Out-Null
$m=(Resolve-Path (Join-Path $folder 'guide-media')).Path
foreach($name in @(("officer-{0}.mp4" -f $prefix),("{0}.json" -f $prefix))){
    $old=Join-Path $m $name
    if(Test-Path -LiteralPath $old){
        if(!(Resolve-Path $old).Path.StartsWith($m+'\')){throw 'Unexpected capture path'}
        Move-Item -LiteralPath $old -Destination (Join-Path $backup $name)
    }
}
if(Test-Path -LiteralPath (Join-Path $m 'chapters.json')){Copy-Item -LiteralPath (Join-Path $m 'chapters.json') -Destination (Join-Path $backup 'chapters.json')}
Move-Item -LiteralPath $log -Destination (Join-Path $backup 'previous.log')
$record=Start-Process -FilePath (Get-Command python).Source -ArgumentList '-u film_capture.py' -WorkingDirectory $PSScriptRoot -WindowStyle Hidden -RedirectStandardOutput (Join-Path $backup 'recorder.log') -RedirectStandardError (Join-Path $backup 'recorder-error.log') -PassThru
Start-Sleep -Seconds 3
if($record.HasExited){throw 'Warcraft recorder quit before the repeat started'}
$keys=New-Object -ComObject WScript.Shell
if(!$keys.AppActivate($idFilm)){throw 'Could not activate test game'}
Start-Sleep -Milliseconds 200
$keys.SendKeys('{ENTER}');Start-Sleep -Milliseconds 170
$keys.SendKeys('-film '+$officer);Start-Sleep -Milliseconds 100
$keys.SendKeys('{ENTER}')
Write-Output ('Recording officer '+$officer+' with the same game process.')
