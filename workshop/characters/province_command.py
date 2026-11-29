response=r'''function ProvinceBattleOrder takes nothing returns nothing
    local unit c=GetAttacker()
    local unit enemy=GetTriggerUnit()
    local integer pos=LoadInteger(udg_NzLedger,-22400,GetUnitTypeId(c))
    local integer k
    local integer slot
    local integer sk
    local integer mode
    local integer best=-1
    local integer priority
    local integer pick=-1
    local real x
    local real y
    if pos>0 and LoadInteger(udg_NzLedger,-22401,pos)==3 and GetPlayerController(GetOwningPlayer(c))!=MAP_CONTROL_USER and NzEnemy(c,enemy) then
        set k=GetHandleId(c)
        if LoadReal(udg_NzLedger,k,-22432)<=NzClock() then
            set slot=0
            loop
                exitwhen slot>=2
                set sk=LoadInteger(udg_NzLedger,-22410-slot,pos)
                set mode=LoadInteger(udg_NzLedger,sk,-22425)
                if GetUnitAbilityLevel(c,sk)>0 and BlzGetUnitAbilityCooldownRemaining(c,sk)<=.01 then
                    set priority=2+IntegerTertiaryOp(slot==LoadInteger(udg_NzLedger,k,-22433),1,0)
                    if mode==2 or mode==3 or mode==6 then
                        if GetWidgetLife(c)<.7*I2R(BlzGetUnitMaxHP(c)) then
                            set priority=7
                        elseif mode==3 then
                            set priority=-1
                        else
                            set priority=1
                        endif
                    endif
                    if priority>best then
                        set best=priority
                        set pick=slot
                    endif
                endif
                set slot=slot+1
            endloop
            if pick>=0 then
                set sk=LoadInteger(udg_NzLedger,-22410-pick,pos)
                set mode=LoadInteger(udg_NzLedger,sk,-22425)
                if mode==2 or mode==3 or mode==6 then
                    set x=GetUnitX(c)
                    set y=GetUnitY(c)
                else
                    set x=GetUnitX(enemy)
                    set y=GetUnitY(enemy)
                endif
                call SaveReal(udg_NzLedger,k,-22432,NzClock()+3.)
                call SaveInteger(udg_NzLedger,k,-22433,1-pick)
                call IssuePointOrder(c,VaultChoice(pick==0,"flamestrike","blizzard"),x,y)
            endif
        endif
    endif
    set c=null
    set enemy=null
endfunction
'''

