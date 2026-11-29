param($gameId,$tag)
. .\windows.ps1
$game=Get-Process -Id $gameId
$instance=Get-CimInstance Win32_Process -Filter "ProcessId=$gameId"
if(!$instance.CommandLine.Contains("NewWorldQA-$tag.w3x")){throw 'Unexpected game instance'}
$d=Join-Path ([Environment]::GetFolderPath('MyDocuments')) 'Warcraft III\CustomMapData\NazarickTests'
$frame=Join-Path $d ($tag+'_frame.txt');$done=Join-Path $d ($tag+'_done.txt')
$folder="characters/$tag";[void](New-Item -ItemType Directory -Force $folder)
$prev=''
for($i=0;$i -lt 18000 -and !$game.HasExited;$i++){
 if(Test-Path -LiteralPath $frame){$row=[IO.File]::ReadAllText($frame);if($row -match 'Preload\( "(\d+_(?:stand|cast))"'){$key=$matches[1];if($prev -ne $key){$game.Refresh();Snap $game.MainWindowHandle "$folder/$key.png";$prev=$key}}}
 if(Test-Path -LiteralPath $done){break}
 Start-Sleep -Milliseconds 175
}
(Get-ChildItem $folder -Filter *.png).Count

