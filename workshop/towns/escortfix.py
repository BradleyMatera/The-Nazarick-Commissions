from pathlib import Path
d=Path(__file__).parent
f=d/'chronicle.j';s=f.read_text()
a='function SagaDecision takes'
s=s.replace(a,'''function SagaWitnessDamage takes nothing returns nothing
    local unit attacker
    local integer j=1
    if LoadInteger(udg_NzLedger,-12400,0)==0 or GetTriggerUnit()!=LoadUnitHandle(udg_NzLedger,-12401,0) then
        return
    endif
    set attacker=GetEventDamageSource()
    loop
        exitwhen j>8
        if j!=6 and attacker==LoadUnitHandle(udg_NzLedger,-12401,j) then
            return
        endif
        set j=j+1
    endloop
    // Sandbox sieges and street practice can continue alongside the escort.
    call BlzSetEventDamage(0.)
    set attacker=null
endfunction

'''+a)
a=s.index('        if IsUnitInRange(king,guest,750.)');b=s.index('        set success=',a)
s=s[:a]+'''        if alive==0 and IsUnitInRange(king,guest,850.) and not LoadBoolean(udg_NzLedger,-12401,44) then
            call SaveBoolean(udg_NzLedger,-12401,44,true)
            call SaveReal(udg_NzLedger,-12401,45,NzClock()+4.)
            call NzSay("The witness joins your escort. Lead them to the green marker.")
        endif
        if alive==0 and LoadBoolean(udg_NzLedger,-12401,44) then
            if IsUnitInRange(king,dest,650.) then
                call IssuePointOrder(guest,"move",GetUnitX(dest),GetUnitY(dest))
                if IsUnitInRange(king,dest,305.) and NzClock()>=LoadReal(udg_NzLedger,-12401,45) and not IsUnitInRange(guest,dest,265.) and IsUnitInRange(guest,king,1000.) then
                    call SetUnitPosition(guest,GetUnitX(king),GetUnitY(king))
                endif
            elseif IsUnitInRange(guest,king,1050.) then
                call IssueTargetOrder(guest,"move",king)
            endif
        endif
'''+s[b:]
f.write_text(s)
f=d/'build.py';s=f.read_text().replace('localzone=[0,0,1,1,0,1,3,2,1,0,0,0]','localzone=[2,0,1,1,0,1,3,2,1,0,0,0]')
s=s.replace('call TriggerAddAction(t,function TownCast)\\n','call TriggerAddAction(t,function TownCast)\\nset t=CreateTrigger()\\ncall TriggerRegisterPlayerUnitEvent(t,Player(5),EVENT_PLAYER_UNIT_DAMAGING,null)\\ncall TriggerAddAction(t,function SagaWitnessDamage)\\n')
f.write_text(s)

