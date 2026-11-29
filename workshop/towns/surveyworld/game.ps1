param([string]$Tag)
$ErrorActionPreference='Stop'
python towns/surveyworld/trial.py $Tag
if($LASTEXITCODE){throw 'QA script failed to compile'}
& .\characters\province_play.ps1 $Tag
$folder=Join-Path ([Environment]::GetFolderPath('MyDocuments')) 'Warcraft III/CustomMapData/NazarickTests'
$log=Join-Path $folder ($Tag+'_request.txt')
$end=(Get-Date).AddMinutes(5)
while(!(Test-Path -LiteralPath $log) -and (Get-Date) -lt $end){Start-Sleep -Milliseconds 300}
if(Test-Path -LiteralPath $log){
 $testClient=[int](Get-Content ("characters/atelier/provinces/"+$Tag+'.pid'))
 powershell -NoProfile -ExecutionPolicy Bypass -File towns/foreground-click.ps1 $testClient $Tag .4955 .406
}
& .\characters\province_next.ps1 $Tag

