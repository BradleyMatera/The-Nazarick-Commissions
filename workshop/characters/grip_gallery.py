from grip_schema import G,P,enc,i,compilej
def scripts():
    script=(P/'war3map.j').read_text(encoding='utf8')
    def edit(before,after):
        nonlocal script
        assert script.count(before)==1,before
        script=script.replace(before,after)
    edit('exitwhen j>76\n        call BlzFrameSetVisible(VaultFrame(j),visible)','exitwhen j>77\n        call BlzFrameSetVisible(VaultFrame(j),visible)')
    edit('if k>=65 and k<=75 then','if (k>=65 and k<=75) or k==77 then')
    edit('(k>=65 and k<=76)','(k>=65 and k<=77)')
    edit('    call VaultElement("TEXT","",76,.195,.524,.420,.024,"")','    call VaultElement("TEXT","",76,.195,.524,.420,.024,"")\n    call VaultElement("BUTTON","ScriptDialogButton",77,.558,.196,.076,.026,"Grip view")')
    anchor='    call BlzFrameSetText(VaultFrame(73),"Earlier art")\n    set u=null'
    edit(anchor,'    call SaveBoolean(udg_NzLedger,-21700,9,false)\n    call BlzFrameSetText(VaultFrame(77),"Grip view")\n'+anchor)
    anchor='    elseif k==75 then\n        call HouseDismiss()'
    edit(anchor,'''    elseif k==77 then
        call SaveBoolean(udg_NzLedger,-21700,9,not LoadBoolean(udg_NzLedger,-21700,9))
        set angle=550+IntegerTertiaryOp(GetUnitTypeId(u)=='NZ02',1030,IntegerTertiaryOp(GetUnitTypeId(u)=='NZ09',670,IntegerTertiaryOp(GetUnitTypeId(u)=='N001',140,0)))
        if pos>26 then
            set angle=LoadInteger(udg_NzLedger,-22435,pos)
        endif
        if LoadBoolean(udg_NzLedger,-21700,9) then
            call SetCameraField(CAMERA_FIELD_TARGET_DISTANCE,RMaxBJ(190.,I2R(angle)*.52),.17)
            call SetCameraField(CAMERA_FIELD_ROTATION,61.,.17)
            call BlzFrameSetText(VaultFrame(77),"Full view")
        else
            call SetCameraField(CAMERA_FIELD_TARGET_DISTANCE,I2R(angle),.17)
            call SetCameraField(CAMERA_FIELD_ROTATION,90.,.17)
            call BlzFrameSetText(VaultFrame(77),"Grip view")
        endif
'''+anchor)
    edit('Rotate a specimen and rehearse its two actions.','Use Grip view for a close side angle. Rotate a specimen and rehearse its two actions.')
    edit('pos-1+181+IntegerTertiaryOp(k==65,-1,1),181','pos-1+183+IntegerTertiaryOp(k==65,-1,1),183')
    end='        call SaveInteger(udg_NzLedger,-21701,181,128)'
    rows=[]
    for pos,entry,old,dist,lift,first,second in [(182,1,'p155',655,105,'Raise the Staff of Ainz Ooal Gown','Release the invocation'),(183,126,'p156',450,67,'Cross the blades','Reverse parry')]:
        for bank,slot,val in ((-21701,pos,entry),(-21702,pos,0),(-21703,pos,repr(old)),(-21704,entry,pos),(-22401,pos,4),(-22435,pos,dist),(-22436,pos,lift)):
            rows.append(f'        call SaveInteger(udg_NzLedger,{bank},{slot},{val})')
        for bank,value in ((-22403,first),(-22404,second)):
            rows.append(f'        call SaveStr(udg_NzLedger,{bank},{pos},"{value}")')
    edit(end,'\n'.join(rows)+'\n'+end)
    j=G/'war3map.j';j.write_bytes(enc(script));compilej(j)
    wc=(P/'war3map.wct').read_bytes();idx=wc.index(b'function NzSay ')
    body=enc(script[script.index('function NzSay '):script.index('function InitCustomTriggers ')].strip())+bytes(1)
    w=G/'war3map.wct';w.write_bytes(wc[:idx-4]+i(len(body))+body)
    return {j.name:j,w.name:w}

