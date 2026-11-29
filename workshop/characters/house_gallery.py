from house_build import *
def integrate(s,selected):
 # Use a separate preview handle. An original officer is only touched by the explicit fit button.
 ui=r'''function HouseBar takes boolean visible returns nothing
    local integer j=65
    loop
        exitwhen j>76
        call BlzFrameSetVisible(VaultFrame(j),visible)
        set j=j+1
    endloop
endfunction
function HouseDismiss takes nothing returns nothing
    local unit u=LoadUnitHandle(udg_NzLedger,-21700,0)
    local integer slot=LoadInteger(udg_NzLedger,-21700,1)
    if u!=null and u==LoadUnitHandle(udg_NzLedger,-14502,slot) then
        call RemoveSavedHandle(udg_NzLedger,-14502,slot)
        call RemoveSavedBoolean(udg_NzLedger,GetHandleId(u),-14500)
        call RemoveSavedInteger(udg_NzLedger,GetHandleId(u),-14507)
        call RemoveUnit(u)
    endif
    call RemoveSavedHandle(udg_NzLedger,-21700,0)
    call HouseBar(false)
    if LoadBoolean(udg_NzLedger,-21700,8) then
        call ResetToGameCamera(.25)
        call PanCameraToTimedForPlayer(Player(5),GetUnitX(gg_unit_U000_0163),GetUnitY(gg_unit_U000_0163),.25)
        call RemoveSavedBoolean(udg_NzLedger,-21700,8)
    endif
    set u=null
endfunction
function HouseShow takes integer pos returns nothing
    local integer entry=LoadInteger(udg_NzLedger,-21701,pos)
    local integer slot
    local unit u
    local real x=-27872.
    local real y=-27264.
    if not VaultInside(gg_unit_U000_0163) or entry<=0 then
        return
    endif
    call HouseDismiss()
    set slot=VaultFindSlot()
    if slot==0 or VaultSpawn(entry,0,2,1)==0 then
        call NzSay("The summoning register is full. Dismiss a specimen to use the fitting room.")
        return
    endif
    call VaultClose()
    set u=LoadUnitHandle(udg_NzLedger,-14502,slot)
    call SaveUnitHandle(udg_NzLedger,-21700,0,u)
    call SaveInteger(udg_NzLedger,-21700,1,slot)
    call SaveInteger(udg_NzLedger,-21700,2,pos)
    call SaveInteger(udg_NzLedger,-21700,3,260)
    call SaveBoolean(udg_NzLedger,-21700,8,true)
    call SaveBoolean(udg_NzLedger,-21700,4,false)
    call SetUnitInvulnerable(u,true)
    call SetUnitAcquireRange(u,0.)
    call SetUnitPathing(u,false)
    call SetUnitX(u,x)
    call SetUnitY(u,y)
    call BlzSetUnitFacingEx(u,260.)
    call SetUnitAnimationByIndex(u,0)
    call SetCameraField(CAMERA_FIELD_ROTATION,90.,0.)
    call SetCameraField(CAMERA_FIELD_ANGLE_OF_ATTACK,336.,0.)
    call SetCameraField(CAMERA_FIELD_TARGET_DISTANCE,550.+IntegerTertiaryOp(GetUnitTypeId(u)=='NZ02',1030,IntegerTertiaryOp(GetUnitTypeId(u)=='NZ09',670,IntegerTertiaryOp(GetUnitTypeId(u)=='N001',140,0))),0.)
    call SetCameraField(CAMERA_FIELD_ZOFFSET,60.+IntegerTertiaryOp(GetUnitTypeId(u)=='NZ02',145,IntegerTertiaryOp(GetUnitTypeId(u)=='NZ09',95,0)),0.)
    call SetCameraPosition(x,y)
    call HouseBar(true)
    call BlzFrameSetText(VaultFrame(76),LoadStr(udg_NzLedger,-14600-entry,1))
    call BlzFrameSetText(VaultFrame(73),"Earlier art")
    set u=null
endfunction
function HouseButton takes integer k returns nothing
    local integer pos=LoadInteger(udg_NzLedger,-21700,2)
    local integer entry=LoadInteger(udg_NzLedger,-21701,pos)
    local integer slot=LoadInteger(udg_NzLedger,-21700,1)
    local integer angle
    local integer raw
    local unit u=LoadUnitHandle(udg_NzLedger,-21700,0)
    local unit officer
    if not VaultInside(gg_unit_U000_0163) or u==null or GetUnitTypeId(u)==0 or LoadUnitHandle(udg_NzLedger,-14502,slot)!=u then
        call HouseDismiss()
        return
    endif
    if k==65 or k==66 then
        call HouseShow(1+ModuloInteger(pos-1+COUNT+IntegerTertiaryOp(k==65,-1,1),COUNT))
    elseif k==67 then
        set angle=ModuloInteger(LoadInteger(udg_NzLedger,-21700,3)+45,360)
        call SaveInteger(udg_NzLedger,-21700,3,angle)
        call BlzSetUnitFacingEx(u,I2R(angle))
    elseif k>=68 and k<=72 then
        if k<=70 then
            call SetUnitAnimationByIndex(u,k-68)
        else
            call SetUnitAnimationByIndex(u,k-54)
            set raw=GetUnitTypeId(u)
            if not HaveSavedInteger(udg_NzLedger,raw,0) then
                call ExecuteFunc("CourtLoad"+I2S(LoadInteger(udg_NzLedger,-21702,pos)))
            endif
            call BlzFrameSetText(VaultFrame(76),LoadStr(udg_NzLedger,-14600-entry,1)+"  |cffebd4a1"+GetObjectName(LoadInteger(udg_NzLedger,raw,k-71))+"|r")
            call NzFx(LoadStr(udg_NzLedger,-21705,pos)+I2S(k-71)+".mdx",GetUnitX(u)+78.,GetUnitY(u),.72)
        endif
    elseif k==73 then
        if LoadBoolean(udg_NzLedger,-21700,4) then
            call BlzSetUnitSkin(u,GetUnitTypeId(u))
            call BlzFrameSetText(VaultFrame(73),"Earlier art")
        else
            call BlzSetUnitSkin(u,LoadInteger(udg_NzLedger,-21703,pos))
            call BlzFrameSetText(VaultFrame(73),"Native rig")
        endif
        call SaveBoolean(udg_NzLedger,-21700,4,not LoadBoolean(udg_NzLedger,-21700,4))
        call SetUnitAnimationByIndex(u,0)
    elseif k==74 then
        set raw=LoadInteger(udg_NzLedger,-14600-entry,0)
        set officer=LoadUnitHandle(udg_NzLedger,4,LoadInteger(udg_NzLedger,-21702,pos))
        if officer!=null and GetUnitTypeId(officer)==raw then
            call BlzSetUnitSkin(officer,BlzGetUnitSkin(u))
            call NzSay("Fitted "+LoadStr(udg_NzLedger,-14600-entry,1)+".")
        else
            call NzSay("Summon this officer to the court before fitting a campaign appearance.")
        endif
    elseif k==75 then
        call HouseDismiss()
        call VaultOpen(1)
    endif
    set u=null
    set officer=null
endfunction
'''.replace('COUNT',str(len(selected)))
 # HouseButton references VaultOpen, which is already declared here.
 s=s.replace('function VaultMenu takes',ui+'\nfunction VaultMenu takes')
 s=s.replace('    if k==60 then','    if k>=65 and k<=75 then\n        call HouseButton(k)\n        return\n    elseif k==26 then\n        call HouseShow(IMaxBJ(1,LoadInteger(udg_NzLedger,-21704,VaultGet(12))))\n        return\n    elseif k==60 then',1)
 s=s.replace('    if k==0 or k==60 then','    if k==0 or k==60 or (k>=65 and k<=76) then')
 mark='    call VaultElement("BUTTON","ScriptDialogButton",24,'
 layout='    call VaultElement("BUTTON","ScriptDialogButton",26,.435,.410,.16,.022,"Model gallery")\n'
 # Give the portrait detail text room under the new entry point.
 s=s.replace('42,0.4320,0.4060,0.2170,0.0670','42,0.4320,0.3790,0.2170,0.0370')
 for k,label in enumerate(['Previous','Next','Rotate','Idle','Walk','Attack','Cast I','Cast II','Earlier art','Fit officer','Back']):
  col=k if k<6 else k-6;x=.168+col*.078;y=.225 if k<6 else .196;layout+=f'    call VaultElement("BUTTON","ScriptDialogButton",{65+k},{x:.4f},{y:.4f},.076,.026,"{label}")\n'
 layout+='    call VaultElement("TEXT","",76,.195,.524,.420,.024,"")\n    call HouseBar(false)\n'
 s=s.replace(mark,layout+mark)
 catalog=json.loads((C/'sanctum/catalog.json').read_text())
 stores=[]
 for n,raw in enumerate(selected,1):
  j=next(r['index'] for r in rows if r['raw']==raw);entry=next(k+1 for k,r in enumerate(catalog) if r['raw']==raw)
  stores.append('    call SaveStr(udg_NzLedger,-21705,'+str(n)+','+q('Cast\\'+raw+'V')+')')
  stores.extend([f'    call SaveInteger(udg_NzLedger,-21701,{n},{entry})',f'    call SaveInteger(udg_NzLedger,-21702,{n},{j+1})',f"    call SaveInteger(udg_NzLedger,-21703,{n},'hL{j:02d}')",f'    call SaveInteger(udg_NzLedger,-21704,{entry},{n})'])
 a=s.index('    call VaultLayout()');s=s[:a]+'\n'.join(stores)+'\n'+s[a:]
 s=s.replace('    call VaultSet(11,category)','    if LoadBoolean(udg_NzLedger,-21700,8) then\n        call ExecuteFunc("HouseDismiss")\n    endif\n    call VaultSet(11,category)')
 s=s.replace('    if u==gg_unit_U000_0163 then\n        call VaultClose()','    if u==gg_unit_U000_0163 then\n        call ExecuteFunc("HouseDismiss")\n        call VaultClose()')
 s=s.replace('        call DialogSetMessage(d,"Wardrobe | fit the original campaign guardian")','        call DialogSetMessage(d,"Campaign wardrobe")\n        call NzButton(d,"Open the household model gallery",9352)')
 s=s.replace('    elseif a==9351 then','    elseif a==9352 then\n        call HouseShow(1)\n    elseif a==9351 then')
 s=s.replace('Cocytus | fit native-rig study','Cocytus | upright sentinel').replace('Cocytus | armor study','Cocytus | upright sentinel')
 s=s.replace('function VaultReturn takes nothing returns nothing\n    call VaultClose()', 'function VaultReturn takes nothing returns nothing\n    call ExecuteFunc("HouseDismiss")\n    call VaultClose()')
 s=s.replace('    local integer j=0\n    call VaultClose()\n    call DialogClear(d)', '    local integer j=0\n    call HouseDismiss()\n    call VaultClose()\n    call DialogClear(d)')
 return s

