function VaultInside takes unit u returns boolean
    return u!=null and RAbsBJ(GetUnitX(u)+27392.)<1820. and RAbsBJ(GetUnitY(u)+27392.)<1350.
endfunction
function VaultGet takes integer k returns integer
    return LoadInteger(udg_NzLedger,-14500,k)
endfunction
function VaultSet takes integer k, integer v returns nothing
    call SaveInteger(udg_NzLedger,-14500,k,v)
endfunction
function VaultFrame takes integer k returns framehandle
    return LoadFrameHandle(udg_NzLedger,-14501,k)
endfunction
function VaultClose takes nothing returns nothing
    call BlzFrameSetVisible(VaultFrame(0),false)
    call BlzFrameSetFocus(VaultFrame(51),false)
endfunction
function VaultEnter takes nothing returns nothing
    local unit king=gg_unit_U000_0163
    if GetWidgetLife(king)>.405 and not VaultInside(king) then
        call SaveReal(udg_NzLedger,-14500,91,GetUnitX(king))
        call SaveReal(udg_NzLedger,-14500,92,GetUnitY(king))
        call NzGate(king,-27392.,-27780.,false)
        call SelectUnitForPlayerSingle(king,Player(5))
    endif
    set king=null
endfunction
function VaultReturn takes nothing returns nothing
    call VaultClose()
    if VaultInside(gg_unit_U000_0163) then
        call NzGate(gg_unit_U000_0163,LoadReal(udg_NzLedger,-14500,91),LoadReal(udg_NzLedger,-14500,92),false)
        call SelectUnitForPlayerSingle(gg_unit_U000_0163,Player(5))
    endif
endfunction
function VaultGateCheck takes nothing returns nothing
    local unit u=GetEnteringUnit()
    if u!=gg_unit_U000_0163 and not LoadBoolean(udg_NzLedger,-14500,90) and LoadInteger(udg_NzLedger,GetHandleId(u),-14507)!=1 and not IsUnitType(u,UNIT_TYPE_STRUCTURE) then
        call SetUnitPosition(u,-24900.,-24900.)
        call IssueImmediateOrder(u,"stop")
    endif
    set u=null
endfunction
function VaultFindSlot takes nothing returns integer
    local integer k=1
    local unit u
    loop
        exitwhen k>96
        set u=LoadUnitHandle(udg_NzLedger,-14502,k)
        if u==null or GetUnitTypeId(u)==0 or GetWidgetLife(u)<=.405 then
            if u!=null then
                call RemoveSavedBoolean(udg_NzLedger,GetHandleId(u),-14500)
                call RemoveSavedInteger(udg_NzLedger,GetHandleId(u),-12000)
                call RemoveSavedInteger(udg_NzLedger,GetHandleId(u),-14507)
            call RemoveUnit(u)
                call RemoveSavedHandle(udg_NzLedger,-14502,k)
            endif
            set u=null
            return k
        endif
        set k=k+1
    endloop
    set u=null
    return 0
endfunction
function VaultSpawn takes integer entry, integer dest, integer side, integer size returns integer
    local integer bank=-14600-entry
    local integer raw=LoadInteger(udg_NzLedger,bank,0)
    local integer city=LoadInteger(udg_NzLedger,bank,3)
    local integer n=0
    local integer slot
    local integer j
    local integer orig
    local integer clone
    local player owner=Player(5)
    local real x=-27392.
    local real y=-27392.
    local real a
    local unit u
    if not VaultInside(gg_unit_U000_0163) or raw==0 or size<1 or size>6 or dest<0 or dest>16 then
        return 0
    endif
    if dest==16 then
        set x=LoadReal(udg_NzLedger,-14500,91)
        set y=LoadReal(udg_NzLedger,-14500,92)
    elseif dest>0 then
        set x=NzRegionX(dest-1)
        set y=NzRegionY(dest-1)
    endif
    if side==1 then
        set owner=Player(PLAYER_NEUTRAL_AGGRESSIVE)
    elseif side==2 then
        set owner=Player(PLAYER_NEUTRAL_PASSIVE)
    endif
    if dest==0 then
        set x=x+IntegerTertiaryOp(side==1,340,-340)
    endif
    loop
        exitwhen n>=size
        set slot=VaultFindSlot()
        exitwhen slot==0
        set a=6.283185*ModuloInteger(slot,11)/11.
        call SaveBoolean(udg_NzLedger,-14500,90,true)
        set u=CreateUnit(owner,raw,x+(90.+18.*ModuloInteger(slot,5))*Cos(a),y+(90.+18.*ModuloInteger(slot,5))*Sin(a),IntegerTertiaryOp(side==1,180,0))
        call SaveBoolean(udg_NzLedger,-14500,90,false)
        exitwhen u==null
        call SaveBoolean(udg_NzLedger,GetHandleId(u),-14500,true)
        call SaveUnitHandle(udg_NzLedger,-14502,slot,u)
        call SaveInteger(udg_NzLedger,-14503,slot,dest)
        call SaveInteger(udg_NzLedger,GetHandleId(u),-14507,IntegerTertiaryOp(dest==0,1,2))
        call BlzSetUnitName(u,LoadStr(udg_NzLedger,bank,1))
        if IsUnitType(u,UNIT_TYPE_HERO) then
            call SetHeroLevel(u,10,false)
            call UnitStripHeroLevel(u,0)
            call UnitSetUsesFood(u,false)
        endif
        if city>0 then
            set orig=-12100-city
            set clone=-12100-5000-slot
            call FlushChildHashtable(udg_NzLedger,clone)
            set j=0
            loop
                exitwhen j>15
                if j>=12 then
                    call SaveStr(udg_NzLedger,clone,j,LoadStr(udg_NzLedger,orig,j))
                else
                    call SaveInteger(udg_NzLedger,clone,j,LoadInteger(udg_NzLedger,orig,j))
                endif
                set j=j+1
            endloop
            call SaveInteger(udg_NzLedger,GetHandleId(u),-12000,5000+slot)
            call UnitAddAbility(u,LoadInteger(udg_NzLedger,orig,10))
            call UnitAddAbility(u,LoadInteger(udg_NzLedger,orig,11))
        endif
        if raw=='sDum' then
            call PauseUnit(u,true)
            call CreateTextTagUnitBJ("Practice target",u,65.,10.,100.,90.,45.,0.)
            call SetTextTagPermanent(bj_lastCreatedTextTag,false)
            call SetTextTagLifespan(bj_lastCreatedTextTag,20.)
            call SetTextTagFadepoint(bj_lastCreatedTextTag,16.)
            call PingMinimapEx(GetUnitX(u),GetUnitY(u),3.,255,215,65,false)
        endif
        set n=n+1
    endloop
    if dest>0 and n>0 then
        call PingMinimapEx(x,y,4.,115,210,218,false)
    endif
    set u=null
    set owner=null
    return n
endfunction
function VaultClear takes boolean world returns nothing
    local integer j=1
    local unit u
    loop
        exitwhen j>96
        set u=LoadUnitHandle(udg_NzLedger,-14502,j)
        if u!=null and (world==(LoadInteger(udg_NzLedger,-14503,j)>0)) then
            call RemoveSavedBoolean(udg_NzLedger,GetHandleId(u),-14500)
            call RemoveSavedInteger(udg_NzLedger,GetHandleId(u),-12000)
            call RemoveSavedInteger(udg_NzLedger,GetHandleId(u),-14507)
            call RemoveUnit(u)
            call RemoveSavedHandle(udg_NzLedger,-14502,j)
        endif
        set j=j+1
    endloop
    if not world then
        call VaultSet(78,0)
        call VaultSet(79,0)
    endif
    set u=null
endfunction
function VaultHealUnit takes unit u returns nothing
    local integer j=0
    local integer id
    local integer k=GetHandleId(u)
    local integer b=-12100-LoadInteger(udg_NzLedger,k,-12000)
    call SetWidgetLife(u,BlzGetUnitMaxHP(u))
    call SetUnitState(u,UNIT_STATE_MANA,BlzGetUnitMaxMana(u))
    call UnitResetCooldown(u)
    loop
        exitwhen BlzGetUnitAbilityByIndex(u,j)==null or j>100
        set id=BlzGetAbilityId(BlzGetUnitAbilityByIndex(u,j))
        call RemoveSavedReal(udg_NzLedger,k,id)
        if CourtFamily(id)>0 then
            call RemoveSavedReal(udg_NzLedger,k,CourtFamily(id))
        endif
        set j=j+1
    endloop
    if b< -17100 then
        call RemoveSavedReal(udg_NzLedger,b,20)
        call RemoveSavedReal(udg_NzLedger,b,21)
    endif
endfunction
function VaultHeal takes nothing returns nothing
    local integer j=1
    local unit u
    call VaultHealUnit(gg_unit_U000_0163)
    loop
        exitwhen j>96
        set u=LoadUnitHandle(udg_NzLedger,-14502,j)
        if VaultInside(u) and GetWidgetLife(u)>.405 then
            call VaultHealUnit(u)
        endif
        set j=j+1
    endloop
    set u=null
endfunction
function VaultDamage takes nothing returns nothing
    if GetUnitTypeId(BlzGetEventDamageTarget())=='sDum' and GetEventDamage()>0 then
        call VaultSet(78,VaultGet(78)+1)
        call VaultSet(79,VaultGet(79)+R2I(GetEventDamage()+.5))
        call BlzSetEventDamage(0.)
    endif
endfunction
function VaultMatches takes string name, string needle returns boolean
    local integer j=0
    local integer n=StringLength(needle)
    if n==0 then
        return true
    endif
    set name=StringCase(name,false)
    loop
        exitwhen j+n>StringLength(name)
        if SubString(name,j,j+n)==needle then
            return true
        endif
        set j=j+1
    endloop
    return false
endfunction

function VaultBoundaryLeft takes nothing returns nothing
    local unit u=GetLeavingUnit()
    if LoadBoolean(udg_NzLedger,GetHandleId(u),-14500) and LoadInteger(udg_NzLedger,GetHandleId(u),-14507)==1 and GetWidgetLife(u)>.405 then
        call SetUnitPosition(u,-27392.,-27392.)
        call IssueImmediateOrder(u,"stop")
    endif
    if u==gg_unit_U000_0163 then
        call VaultClose()
    endif
    set u=null
endfunction
