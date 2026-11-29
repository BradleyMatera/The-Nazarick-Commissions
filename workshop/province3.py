from courtlib import *
from regions3 import *
demands=['herbs','grain','iron','livestock','timber','relics','hides','arcana','crystal','incense','salvage','fish','iron','salt','grain']
sites[:]=[row[:6]+(demands[i],) for i,row in enumerate(sites)]
assert set(row[4] for row in sites)<=set(demands)
def apply(s):
 # Regional alarm travels to the two royal seats. Avoid recursively propagating rumors back.
 point='call NzOpinion(r,22)'
 s=s.replace(point,point+'\n            if r==0 or r==1 then\n                call NzOpinion(6,8)\n            elseif r==6 then\n                call NzOpinion(1,8)\n            endif')
 s=s.replace('call SaveReal(udg_NzLedger,k,2,NzClock()+60)','call SaveReal(udg_NzLedger,k,2,NzClock()+60)\n            if LoadBoolean(udg_NzLedger,k,33) then\n                call SaveBoolean(udg_NzLedger,k,33,false)\n                call NzSay(NzRegionName(r)+" has revoked its trade charter.")\n            endif')
 t=jf('WorldIndustry','integer r, integer tick',r'''local integer k=50+r
local integer tier=LoadInteger(udg_NzLedger,k,32)
local integer n=0
local unit u
local unit a=gg_unit_U000_0163
local real x=NzRegionX(r)
local real y=NzRegionY(r)
if tier<1 then
    return
endif
if r==0 or r==4 or r==9 or r==13 then
    call SaveInteger(udg_NzLedger,k,31,IMinBJ(99,LoadInteger(udg_NzLedger,k,31)+tier))
elseif r==1 or r==3 or r==12 then
    loop
        exitwhen n>=tier
        set u=LoadUnitHandle(udg_NzLedger,k,70+n)
        if u==null or GetWidgetLife(u)<.405 then
            if NzMood(r)=="mobilized" then
                set u=CreateUnit(Player(PLAYER_NEUTRAL_AGGRESSIVE),'hfoo',x+680+n*95,y+710,225)
            else
                set u=CreateUnit(Player(PLAYER_NEUTRAL_PASSIVE),'hfoo',x+680+n*95,y+710,225)
            endif
            call SaveUnitHandle(udg_NzLedger,k,70+n,u)
        elseif NzMood(r)=="mobilized" then
            call SetUnitOwner(u,Player(PLAYER_NEUTRAL_AGGRESSIVE),false)
        else
            call SetUnitOwner(u,Player(PLAYER_NEUTRAL_PASSIVE),false)
        endif
        set n=n+1
    endloop
elseif r==5 or r==7 or r==8 or r==10 then
    if IsUnitInRangeXY(a,x,y,1800.) and NzMood(r)!="mobilized" then
        call SetUnitState(a,UNIT_STATE_MANA,GetUnitState(a,UNIT_STATE_MANA)+200.*tier)
        call SetWidgetLife(a,GetWidgetLife(a)+300.*tier)
    endif
endif
set u=null
set a=null''')
 s=s.replace('function NzPulseWorld takes',t+'function NzPulseWorld takes').replace('set k=50+i\n        set x=NzRegionX(i)','set k=50+i\n        call WorldIndustry(i,tick)\n        set x=NzRegionX(i)')
 s=s.replace('call IssuePointOrder(u,"move",x,y)\n    set u=null\nendfunction\nfunction WorldRoads', 'call IssuePointOrder(u,"move",x,y)\n    set u=null\nendfunction\nfunction WorldRoads') # inject via exact local dispatch scope
 pat='call IssuePointOrder(u,"move",x,y)';idx=s.index(pat,s.index('function WorldDispatch takes'))
 s=s[:idx]+'''if dest==a then
        set start=b
    else
        set start=a
    endif
    if start==2 or start==6 or start==11 or start==14 then
        call SetUnitMoveSpeed(u,365.+45.*LoadInteger(udg_NzLedger,50+start,32))
    else
        call SetUnitMoveSpeed(u,365.)
    endif
    '''+s[idx:]
 return s

