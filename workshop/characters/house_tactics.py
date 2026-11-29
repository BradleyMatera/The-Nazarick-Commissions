def integrate(s):
 # Allies looking for a finisher can see the scout's mark even when another
 # hostile is closer. Explicit player orders still have priority.
 s=s.replace('    local unit foe=null\n    local unit depleted=null','    local unit foe=null\n    local unit markedFoe=null\n    local real markedDistance=99999999.\n    local unit depleted=null',1)
 key='                if dist<nearest then'
 assert s.count(key,s.index('function EntThink takes'),s.index('function EntTick takes'))==1
 a=s.index('function EntThink takes');b=s.index('function EntTick takes',a);t=s[a:b]
 t=t.replace(key,'''                if LoadReal(udg_NzLedger,GetHandleId(u),-9581)>NzClock() and LoadUnitHandle(udg_NzLedger,GetHandleId(u),-9582)!=c and dist<markedDistance then
                    set markedFoe=u
                    set markedDistance=dist
                endif
'''+key)
 t=t.replace('        set u=LoadUnitHandle(udg_NzLedger,-9062,i)','''        if markedFoe!=null then
            set foe=markedFoe
        endif
        set u=LoadUnitHandle(udg_NzLedger,-9062,i)''')
 t=t.replace('role==3 and LoadReal(udg_NzLedger,GetHandleId(c),GetHandleId(foe))>NzClock()','role==3 and MarchMarked(c,foe)')
 t=t.replace('                set score=score+65\n            elseif role==5', '''                if LoadUnitHandle(udg_NzLedger,GetHandleId(foe),-9582)!=c and MarchLinked(c) then
                    set score=score+115
                elseif LoadReal(udg_NzLedger,GetHandleId(foe),-21711)>NzClock() then
                    set score=0
                else
                    set score=score+65
                endif
            elseif role==5''')
 helper="""function EntFinisherInRange takes unit c,unit foe returns boolean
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
 s=s[:a]+helper+t+s[b:]
 # Hold a new scout mark for a short opening beat in an Ainz escort. A solo
 # officer on assignment can spend their own mark immediately.
 key='        call SaveReal(udg_NzLedger,k,-9581,NzClock()+duration)'
 return s.replace(key,'        call SaveReal(udg_NzLedger,k,-21711,NzClock()+3.5)\n'+key)

