$ErrorActionPreference='Stop'
$activeMap=Join-Path ([Environment]::GetFolderPath('MyDocuments')) 'Warcraft III/Maps/Download/Overlord - The Nazarick Commissions.w3x'
if((Get-FileHash -LiteralPath $activeMap).Hash -ne (Get-Content -Raw characters/atelier/grips/installed.sha256).Trim()){throw 'Installed release has changed'}
if(Get-Process -Name 'Warcraft III' -EA SilentlyContinue){throw 'A client is still open'}
$work=(Get-Item -LiteralPath (Join-Path $PSScriptRoot '..')).FullName
$tags=@('ProvincialCourt','ProvincialFittings','ProvincialActions','ProvincialFinalProbe','ProvincialFinalCast','ProvincialFinalWorld','ProvincialFinalGhost','GripBench','GripFinal','GripFinalDetail')
foreach($tag in $tags){
 $expected="NewWorldQA-$tag.w3x"
 $item=Get-Item -LiteralPath (Join-Path $work $expected) -EA SilentlyContinue
 if(!$item){continue}
 if($item.PSIsContainer -or $item.Directory.FullName -ne $work -or $item.Name -cne $expected){throw 'Unexpected QA path'}
 Remove-Item -LiteralPath $item.FullName
}

