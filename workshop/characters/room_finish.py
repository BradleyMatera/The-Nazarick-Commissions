from pathlib import Path
C=Path(__file__).parent
p=C/'vault_compile.py';s=p.read_text();needle=" (L/'war3map.w3u').write_bytes(pack(units));"
s=s.replace(needle,""" for raw,mesh in [('sV01','WallRun'),('sV02','TombPylon'),('sV03','GardenLantern')]:
  row=('hhou',raw,[]);units[1].append(row)
  for key,v in [('unam','Sanctum masonry'),('umdl','Townscape\\\\\\\\'+mesh+'.mdx'),('uabi','Avul,Aloc'),('upat','')]:patchrow(row,key,3,v)
  patchrow(row,'ucol',1,0.);patchrow(row,'usca',1,1.17 if raw=='sV01' else .91)
"""+needle)
needle=" calls+=['call TriggerRegisterPlayerUnitEvent(t,Player(5),EVENT_PLAYER_UNIT_SELECTED,null)'"
s=s.replace(needle,""" for side in (-1,1):
  for j in range(-6,7):calls.append("call CreateUnit(Player(PLAYER_NEUTRAL_PASSIVE),'sV01',"+str(CX+j*250)+".,"+str(CY+side*1170)+".,0.)")
  for j in range(-4,5):calls.append("call CreateUnit(Player(PLAYER_NEUTRAL_PASSIVE),'sV01',"+str(CX+side*1660)+".,"+str(CY+j*245)+".,90.)")
  for j in (-1,0,1):calls.append("call CreateUnit(Player(PLAYER_NEUTRAL_PASSIVE),'sV02',"+str(CX+side*1620)+".,"+str(CY+j*1110)+".,270.)")
  for j in (-2,-1,1,2):calls.append("call CreateUnit(Player(PLAYER_NEUTRAL_PASSIVE),'sV03',"+str(CX+j*350)+".,"+str(CY+side*320)+".,270.)")
"""+needle)
p.write_text(s)
p=C/'vault_ui.j';s=p.read_text().replace('    elseif page==5 then','''    elseif page==7 then
        call DialogSetMessage(d,"Wardrobe | fit the original campaign guardian")
        call NzButton(d,"Albedo | fit native-rig study",9360)
        call NzButton(d,"Cocytus | fit native-rig study",9361)
        call NzButton(d,"Restore both campaign appearances",9362)
    elseif page==5 then''').replace('        call NzButton(d,"Dispatch guardians and maids",9347)','        call NzButton(d,"Dispatch guardians and maids",9347)\n        call NzButton(d,"Campaign wardrobe",9351)').replace('    elseif a==9343 then','''    elseif a==9351 then
        call VaultMenu(7)
    elseif a>=9360 and a<=9362 then
        if a==9360 then
            call BlzSetUnitSkin(LoadUnitHandle(udg_NzLedger,4,1),'sP01')
        elseif a==9361 then
            call BlzSetUnitSkin(LoadUnitHandle(udg_NzLedger,4,4),'sP03')
        else
            call BlzSetUnitSkin(LoadUnitHandle(udg_NzLedger,4,1),'N000')
            call BlzSetUnitSkin(LoadUnitHandle(udg_NzLedger,4,4),'N001')
        endif
        call VaultMenu(7)
    elseif a==9343 then''')
p.write_text(s)
p=C/'vault_compile.py';s=p.read_text().replace('a<=9350','a<=9362');p.write_text(s)

