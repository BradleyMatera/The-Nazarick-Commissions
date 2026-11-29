from pathlib import Path
c=Path(__file__).parent
p=c/'house_archive.py';s=p.read_text().replace("  if raw=='N000':continue\n","")
s=s.replace("  if raw=='N001':rows0.append(by['sP03'])","  if raw=='N001':rows0.append(by['sP03'])").replace("mdx=assets/(raw+'.mdx');imports[model]=mdx","mdx=assets/(raw+'.mdx');imports[model]=mdx\n  if raw=='N001':imports['Forge\\\\N001.mdx']=mdx")
p.write_text(s)
p=c/'house_gallery.py';s=p.read_text().replace("550.+IntegerTertiaryOp(GetUnitTypeId(u)=='NZ02',240,IntegerTertiaryOp(GetUnitTypeId(u)=='N001',135,0))","550.+IntegerTertiaryOp(GetUnitTypeId(u)=='NZ02',1030,IntegerTertiaryOp(GetUnitTypeId(u)=='NZ09',670,IntegerTertiaryOp(GetUnitTypeId(u)=='N001',140,0)))").replace('CAMERA_FIELD_ZOFFSET,60.,0.','CAMERA_FIELD_ZOFFSET,60.+IntegerTertiaryOp(GetUnitTypeId(u)==\\x27NZ02\\x27,145,IntegerTertiaryOp(GetUnitTypeId(u)==\\x27NZ09\\x27,95,0)),0.'.replace('\\x27',"'")).replace('call NzSay("Fitted "+LoadStr(udg_NzLedger,-14600-entry,1)+".")','call NzSay("Fitted "+LoadStr(udg_NzLedger,-14600-entry,1)+".")\n        else\n            call NzSay("Summon this officer to the court before fitting a campaign appearance.")')
s=s.replace(' return s\n',""" s=s.replace('function VaultReturn takes nothing returns nothing\\n    call VaultClose()', 'function VaultReturn takes nothing returns nothing\\n    call ExecuteFunc("HouseDismiss")\\n    call VaultClose()')
 s=s.replace('    local integer j=0\\n    call VaultClose()\\n    call DialogClear(d)', '    local integer j=0\\n    call HouseDismiss()\\n    call VaultClose()\\n    call DialogClear(d)')
 return s\n""");p.write_text(s)
p=c/'house_proof.py';s=p.read_text().replace("s=(native_at/'war3map.j').read_text(encoding='utf8')","s=(H/'candidate.j').read_text(encoding='utf8')")
s=s.replace('if tick==0 then','''if tick==0 then
    call VaultEnter()
    call VaultOpen(1)
    call HouseShow(2)
    call HouseButton(67)
    call HouseButton(69)
    call HouseButton(71)
    call HouseButton(72)
    call HouseButton(73)
    call HouseEvidence("gallery",I2S(BlzGetUnitSkin(LoadUnitHandle(udg_NzLedger,-21700,0)))+" / "+I2S(LoadInteger(udg_NzLedger,-21703,2))+" / "+I2S(LoadInteger(udg_NzLedger,-21700,3))+" / "+I2S(IntegerTertiaryOp(BlzFrameIsVisible(VaultFrame(65)),1,0)))
    call HouseButton(74)
    call HouseButton(73)
    call HouseButton(74)
    call HouseButton(66)
    call HouseEvidence("next",I2S(GetUnitTypeId(LoadUnitHandle(udg_NzLedger,-21700,0))))
    call HouseButton(75)
    call VaultReturn()
    call HouseEvidence("cleanup",I2S(IntegerTertiaryOp(LoadUnitHandle(udg_NzLedger,-21700,0)==null and not BlzFrameIsVisible(VaultFrame(65)),1,0)))
''').replace('    call HouseEvidence("done",','''    if phase==0 then
        call VaultEnter()
        call HouseShow(2)
        return
    elseif phase==5 then
        call HouseEvidence("frame","90_stand")
        return
    elseif phase<9 then
        return
    endif
    call HouseButton(75)
    call VaultReturn()
    call HouseEvidence("done",''').replace('CAMERA_FIELD_ZOFFSET,61.,0.',"CAMERA_FIELD_ZOFFSET,61.+IntegerTertiaryOp(raw=='NZ02',145,IntegerTertiaryOp(raw=='NZ09',95,0)),0.").replace("250,IntegerTertiaryOp(raw==\\'N001\\',160,0)","1030,IntegerTertiaryOp(raw==\\'NZ09\\',670,IntegerTertiaryOp(raw==\\'N001\\',160,0))")
s=s.replace("packhouse(root/('NewWorldQA-'+tag+'.w3x'),selected,s)","""p=H/(tag+'.j');p.write_bytes(enc(s));compilej(p)
target=root/('NewWorldQA-'+tag+'.w3x');shutil.copyfile(H/'candidate.tmp',target);h=opened(target,False)
try:assert add(h,str(p),b'war3map.j',0x80000200,2,2)
finally:cl(h)
""")
p.write_text(s)

