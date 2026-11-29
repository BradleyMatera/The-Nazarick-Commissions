from plan import *
def extra(qa,wrap):
 from facades import models
 raw=lambda n:"'vS%02d'"%models.index(n)
 action=r'''local integer t=LoadInteger(udg_NzLedger,-23240,0)
local integer k=DCKey(1)
local unit p=LoadUnitHandle(udg_NzLedger,k,0)
local unit c=gg_unit_U000_0163
local real ax
local real ay
local integer m
local integer wrong=0
local unit u
local group group0
call SaveInteger(udg_NzLedger,-23240,0,t+1)
if t==0 then
    call StreetWatchEnd()
    call ClearTextMessages()
    call SetUnitPosition(c,NzRegionX(7),NzRegionY(7))
    call SaveReal(udg_NzLedger,-23240,1,GetUnitX(c))
    call SaveReal(udg_NzLedger,-23240,2,GetUnitY(c))
    call AtlasChat("-watchtown 2 2")
    call STLog("denied",I2S(IntegerTertiaryOp(LoadTimerHandle(udg_NzLedger,-23180,1)==null,1,0)))
    call SaveInteger(udg_NzLedger,k,2,3)
    call SaveInteger(udg_NzLedger,51,31,10)
    call SaveReal(udg_NzLedger,k,30,NzClock()+90.)
    call DCRemoteOrder("-send 5 2 levy")
    call SaveInteger(udg_NzLedger,-11001,3,1)
    call DCBoard(7168)
    call DialogDisplay(Player(5),LoadDialogHandle(udg_NzLedger,0,30),false)
    call DCBoard(7131)
elseif t==2 then
    set ax=GetCameraTargetPositionX()
    set ay=GetCameraTargetPositionY()
    call STLog("watch",R2S(ax)+"|"+R2S(ay)+"|"+I2S(IntegerTertiaryOp(LoadFogModifierHandle(udg_NzLedger,-23180,2)!=null,1,0))+"|"+R2S(GetUnitX(c)-LoadReal(udg_NzLedger,-23240,1))+"|"+R2S(GetUnitY(c)-LoadReal(udg_NzLedger,-23240,2)))
    call STLog("frame","20_stand")
elseif t==3 then
    call DCBoard(7164)
    call STLog("mandate",I2S(IntegerTertiaryOp(LoadBoolean(udg_NzLedger,k,3),1,0))+"|"+I2S(LoadInteger(udg_NzLedger,-23101,21)))
    call DCBoard(7164)
    call SaveReal(udg_NzLedger,k,30,NzClock()-1.)
    call SaveInteger(udg_NzLedger,51,31,10)
    call DCVisit(1)
    call STLog("levy",I2S(LoadInteger(udg_NzLedger,-23101,25))+"|"+I2S(IntegerTertiaryOp(LoadBoolean(udg_NzLedger,-23106,60),1,0))+"|"+I2S(BlzGetUnitSkin(LoadUnitHandle(udg_NzLedger,-23101,4)))+"|"+I2S(LoadInteger(udg_NzLedger,51,31)))
    call DCRemoteOrder("-recall 5")
    call STLog("cleanup",I2S(IntegerTertiaryOp(LoadTimerHandle(udg_NzLedger,-23180,1)==null and LoadFogModifierHandle(udg_NzLedger,-23180,2)==null,1,0)))
    call DCRemoteOrder("-send 7 7 aid")
    call STLog("relay",I2S(LoadInteger(udg_NzLedger,-23106,21))+"|"+LoadStr(udg_NzLedger,-23106,23))
elseif t==4 then
    call DCRemoteOrder("-recall 7")
    call SetUnitPosition(c,GetUnitX(p),GetUnitY(p))
    call SaveReal(udg_NzLedger,-23101,27,0.)
    call SetUnitState(c,UNIT_STATE_MANA,150.)
    call AtlasChat("-provisions 2")
    call STLog("closed",R2S(GetUnitState(c,UNIT_STATE_MANA))+"|"+R2S(LoadReal(udg_NzLedger,-23101,27)))
    call SaveInteger(udg_NzLedger,51,31,10)
    call SaveInteger(udg_NzLedger,56,31,9)
    call SaveReal(udg_NzLedger,k,30,NzClock()+80.)
    call DCRemoteOrder("-send 11 2 aid")
    call SaveReal(udg_NzLedger,k,30,NzClock()-1.)
    call DCVisit(1)
    call STLog("debit",I2S(LoadInteger(udg_NzLedger,51,31))+"|"+I2S(LoadInteger(udg_NzLedger,-11400,11)))
    call STLog("wagon",I2S(LoadInteger(udg_NzLedger,56,31))+"|"+I2S(LoadInteger(udg_NzLedger,-23101,25))+"|"+I2S(IntegerTertiaryOp(LoadBoolean(udg_NzLedger,-23106,60),1,0))+"|"+I2S(BlzGetUnitSkin(LoadUnitHandle(udg_NzLedger,-23101,4))))
    call SaveInteger(udg_NzLedger,-11001,3,1)
    call DCBoard(7167)
    call STLog("button",R2S(GetUnitState(c,UNIT_STATE_MANA))+"|"+I2S(IntegerTertiaryOp(LoadReal(udg_NzLedger,-23101,27)>NzClock(),1,0)))
    call SetUnitState(c,UNIT_STATE_MANA,150.)
    call DCBoard(7167)
    call STLog("restock",R2S(GetUnitState(c,UNIT_STATE_MANA)))
    call DCRemoteOrder("-recall 11")
elseif t==5 then
    call SaveInteger(udg_NzLedger,56,31,10)
    call SaveInteger(udg_NzLedger,50,31,6)
    call SaveInteger(udg_NzLedger,51,31,8)
    call DCReaction(6,2,7,false)
    call STLog("royal",I2S(LoadInteger(udg_NzLedger,56,31))+"|"+I2S(LoadInteger(udg_NzLedger,50,31))+"|"+I2S(LoadInteger(udg_NzLedger,51,31)))
    set group0=CreateGroup()
    call GroupEnumUnitsInRange(group0,NzRegionX(0),NzRegionY(0),2350.,null)
    set m=0
    loop
        set u=FirstOfGroup(group0)
        exitwhen u==null
        call GroupRemoveUnit(group0,u)
        if GetUnitTypeId(u)=='hhou' or GetUnitTypeId(u)=='ogru' then
            set m=m+1
            if BlzGetUnitSkin(u)==GetUnitTypeId(u) then
                set wrong=wrong+1
            endif
        endif
    endloop
    call DestroyGroup(group0)
    call STLog("skins",I2S(m)+"|"+I2S(wrong))
    set m=0
    loop
        exitwhen m==2
        set ax=NzRegionX(6)+399.+768.*m
        set ay=NzRegionY(6)-1680.+.072*(399.+768.*m-700.)
        set u=CreateUnit(Player(PLAYER_NEUTRAL_PASSIVE),'nvil',ax,ay-270.,90.)
        call SetUnitCreepGuard(u,false)
        call RemoveGuardPosition(u)
        call SetUnitMoveSpeed(u,400.)
        call SetUnitPathing(u,true)
        call IssuePointOrder(u,"move",ax,ay+270.)
        call SaveUnitHandle(udg_NzLedger,-23242,m,u)
        call SaveReal(udg_NzLedger,-23242,10+m,GetUnitY(u)-ay)
        call SaveReal(udg_NzLedger,-23242,20+m,GetUnitY(u)-ay)
        set m=m+1
    endloop
elseif t>5 and t<15 then
    set m=0
    loop
        exitwhen m==2
        set u=LoadUnitHandle(udg_NzLedger,-23242,m)
        set ax=NzRegionX(6)+399.+768.*m
        set ay=NzRegionY(6)-1680.+.072*(399.+768.*m-700.)
        if RAbsBJ(GetUnitX(u)-ax)<142. then
            call SaveReal(udg_NzLedger,-23242,20+m,RMaxBJ(LoadReal(udg_NzLedger,-23242,20+m),GetUnitY(u)-ay))
        endif
        set m=m+1
    endloop
elseif t==15 then
    set m=0
    loop
        exitwhen m==2
        set u=LoadUnitHandle(udg_NzLedger,-23242,m)
        set ax=NzRegionX(6)+399.+768.*m
        set ay=NzRegionY(6)-1680.+.072*(399.+768.*m-700.)+265.
        call STLog("bridge"+I2S(m),R2S(LoadReal(udg_NzLedger,-23242,10+m))+"|"+R2S(LoadReal(udg_NzLedger,-23242,20+m))+"|"+R2S(GetUnitX(u)-ax)+"|"+R2S(GetUnitY(u)-ay))
        call RemoveUnit(u)
        set m=m+1
    endloop
    call STLog("done","district services, court dispatch, watch, skins and quay crossings")
    call PauseTimer(GetExpiredTimer())
endif
set u=null
set p=null
set c=null
set group0=null'''
 qa=qa.replace('call STLog("done","60 dispatches and 3 district services")','call TimerStart(CreateTimer(),.85,true,function StreetTrialFollow)')
 return wrap('StreetTrialFollow',action),qa

