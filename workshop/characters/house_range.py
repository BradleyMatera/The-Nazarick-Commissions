from pathlib import Path
p=Path(__file__).with_name('house_tactics.py');s=p.read_text().replace(' s=s[:a]+t+s[b:]',''' helper="""function EntFinisherInRange takes unit c,unit foe returns boolean
    local integer raw=GetUnitTypeId(c)
    local integer slot=4*LoadInteger(udg_NzLedger,GetHandleId(c),610)
    local integer endSlot=slot+4
    local integer opt
    local integer id
    local real reach
    loop
        exitwhen slot>=endSlot
        set opt=LoadInteger(udg_NzLedger,raw,200+slot)
        if ModuloInteger(opt/100,100)==4 then
            set id=LoadInteger(udg_NzLedger,raw,slot)
            if EntReady(c,id) then
                set reach=BlzGetAbilityRealLevelField(BlzGetUnitAbility(c,id),ABILITY_RLF_CAST_RANGE,0)
                if IsUnitInRange(c,foe,RMaxBJ(80.,reach-20.)) then
                    return true
                endif
            endif
        endif
        set slot=slot+1
    endloop
    return false
endfunction

"""
 t=t.replace('and dist<markedDistance then','and dist<markedDistance and EntFinisherInRange(c,u) then')
 s=s[:a]+helper+t+s[b:]''')
p.write_text(s)

