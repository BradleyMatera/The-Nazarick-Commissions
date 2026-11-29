"""Let practice summons join the Crucible floor and clear with its existing roster."""
from officer_cast_staging import function,replace_once
def patch_room(s):
    inside=function(s,'VaultInside')
    find=function(s,'VaultFindSlot')
    s=replace_once(s,inside+'\n','')
    s=replace_once(s,find+'\n','')
    old=function(s,'NzRaise')
    new=r'''function VaultFloorPoint takes real x, real y returns boolean
    return RAbsBJ(x+27392.)<1820. and RAbsBJ(y+27392.)<1350.
endfunction
function VaultInside takes unit u returns boolean
    return u!=null and VaultFloorPoint(GetUnitX(u),GetUnitY(u))
endfunction
'''+find+r'''
function NzRaise takes player p, integer id, real x, real y, real seconds returns unit
    local unit u
    local integer slot=0
    local boolean previous=LoadBoolean(udg_NzLedger,-14500,90)
    if VaultFloorPoint(x,y) and VaultInside(gg_unit_U000_0163) then
        set slot=VaultFindSlot()
        if slot==0 then
            return null
        endif
        call SaveBoolean(udg_NzLedger,-14500,90,true)
    endif
    set u=CreateUnit(p,id,x,y,270)
    if slot!=0 then
        call SaveBoolean(udg_NzLedger,-14500,90,previous)
        if u!=null then
            call SaveBoolean(udg_NzLedger,GetHandleId(u),-14500,true)
            call SaveInteger(udg_NzLedger,GetHandleId(u),-14507,1)
            call SaveUnitHandle(udg_NzLedger,-14502,slot,u)
            call SaveInteger(udg_NzLedger,-14503,slot,0)
        endif
    endif
    if u!=null then
        call UnitAddType(u,UNIT_TYPE_SUMMONED)
        if seconds>0 then
            call UnitApplyTimedLife(u,'BTLF',seconds)
        endif
    endif
    return u
endfunction'''
    return replace_once(s,old,new)
