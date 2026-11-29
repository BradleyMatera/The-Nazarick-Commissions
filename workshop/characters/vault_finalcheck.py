from nativeforge import *
p=C/'vault_ui.j';s=p.read_text().replace('    elseif k==51 then','    elseif k==51 or k==23 then').replace('StringCase(BlzFrameGetText(f),false)','StringCase(BlzFrameGetText(VaultFrame(51)),false)');p.write_text(s)
p=C/'vault_compile.py';s=p.read_text().replace("line('TEXT','',45,.144,.484,.065,.018,'Find a name')","button(23,.142,.491,.078,.030,'Search')");p.write_text(s)
p=C/'vault_qa.py';s=p.read_text().replace('    call SaveStr(udg_NzLedger,-14500,30,"albedo")','    call BlzFrameClick(VaultFrame(23))').replace('    call VaultSet(12,VaultGet(101))','    call BlzFrameClick(VaultFrame(1))').replace('    call SalReport("frame","0_stand")','''    call SalReport("frame","0_stand")
    call SalReport("input",BlzFrameGetText(VaultFrame(51))+" selected "+I2S(VaultGet(12))+" found "+I2S(VaultGet(81)))''')
s=s.replace('elseif tick==25 then','''elseif tick==17 then
    call VaultSet(83,9360)
    call VaultMenuClick()
    set u=LoadUnitHandle(udg_NzLedger,4,1)
    call SalReport("fit",I2S(SalInt(BlzGetUnitSkin(u)=='sP01' and GetUnitTypeId(u)=='N000' and GetUnitAbilityLevel(u,'Rv00')>0)))
    call VaultSet(83,9362)
    call VaultMenuClick()
    call DialogDisplay(Player(5),LoadDialogHandle(udg_NzLedger,0,30),false)
    call SalReport("restore",I2S(SalInt(BlzGetUnitSkin(u)=='N000')))
elseif tick==25 then''').replace('    call SalReport("recall",','    call SalReport("recall",')
# Compress the catalog loop into 4 imports per tick. Each type is still created and verified individually.
s=s.replace('elseif tick>=49 and tick<49+VaultGet(99) then','elseif tick>=49 and tick<49+(VaultGet(99)+3)/4 then').replace('    set idx=tick-48','    set j=0\n    loop\n    set idx=(tick-49)*4+j+1\n    exitwhen idx>VaultGet(99) or j>3').replace('elseif tick==49+VaultGet(99) then','    set j=j+1\n    endloop\nelseif tick==49+(VaultGet(99)+3)/4 then').replace('51+VaultGet(99)','51+(VaultGet(99)+3)/4').replace('tick-51-VaultGet(99)','tick-51-(VaultGet(99)+3)/4')
(C/'vault_retest.py').write_text(s)

