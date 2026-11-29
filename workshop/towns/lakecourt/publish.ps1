$ErrorActionPreference='Stop'
if(Get-Process -Name 'Warcraft III' -EA SilentlyContinue){throw 'A game is still running'}
$map=Join-Path ([Environment]::GetFolderPath('MyDocuments')) 'Warcraft III/Maps/Download/Overlord - The Nazarick Commissions.w3x'
$editor=@(Get-Process -Name 'World Editor' -EA SilentlyContinue | Where-Object MainWindowHandle -ne 0)
if($editor.Count -ne 1 -or $editor[0].MainWindowTitle.Contains('*') -or !$editor[0].MainWindowTitle.Contains([IO.Path]::GetFileName($map))){throw 'The open editor document changed during QA'}
$path=$editor[0].Path
& .\towns\editor.ps1 CloseClean
$deadline=(Get-Date).AddSeconds(30)
do{$editor[0].Refresh();if(!$editor[0].MainWindowTitle.Contains([IO.Path]::GetFileName($map))){break};Start-Sleep -Milliseconds 350}while((Get-Date) -lt $deadline)
if($editor[0].MainWindowTitle.Contains([IO.Path]::GetFileName($map))){throw 'World Editor has not closed the original archive'}
try {
 python towns/lakecourt/acceptance.py install
 if($LASTEXITCODE -ne 0){throw 'Release verification or installation failed'}
} finally {
 Start-Process $path -ArgumentList ('-launch -loadfile "'+$map+'"') -WorkingDirectory ([IO.Path]::GetDirectoryName($path)) -WindowStyle Normal
}

