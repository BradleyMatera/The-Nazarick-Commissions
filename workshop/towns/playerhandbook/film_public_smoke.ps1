$ErrorActionPreference='Stop'
$folder=Join-Path $PSScriptRoot 'officer-film'
if(Get-Process -Name 'Warcraft III' -ErrorAction SilentlyContinue){throw 'A Warcraft game is already running'}
$map=Join-Path ([Environment]::GetFolderPath('MyDocuments')) 'Warcraft III\Maps\Download\Overlord - The Nazarick Commissions.w3x'
if((Get-FileHash -LiteralPath $map -Algorithm SHA256).Hash.ToLowerInvariant() -ne (Get-Content (Join-Path $folder 'checked.sha'))){throw 'Installed map differs from tested map'}
$game='F:\Games\Battle.net\Warcraft III\_retail_\x86_64\Warcraft III.exe'
$p=Start-Process $game -ArgumentList ('-launch -loadfile "'+$map+'" -editor -testmapprofile WorldEdit -nowfpause -windowmode windowed') -PassThru
$p.Id|Set-Content (Join-Path $folder 'real.pid')
