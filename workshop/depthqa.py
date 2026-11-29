from depthbuild import *
import sys
tag=sys.argv[1]
s=(work/'war3map.j').read_text();aa=parse((work/'war3map.w3a').read_bytes(),True);am={r[1]:{m[0]:m[4] for m in r[2]} for r in aa[1]}
qa=lookup('DQOrder',[q(am[a]['Ncl6']) for a in raws],'string')+jf('DQlog','string kind, string data',r'''call PreloadGenClear()
call PreloadGenStart()
call Preload(data)
call PreloadGenEnd("NazarickTests\\TAG_"+kind+".txt")'''.replace('TAG',tag))
qa+=jf('DQrun','nothing',r'''local integer tick=LoadInteger(udg_NzLedger,-7400,0)+1
local integer j=0
local integer id
local integer sum=0
local integer n
local unit c=gg_unit_U000_0163
local unit u
local string fail=LoadStr(udg_NzLedger,-7400,1)
call SaveInteger(udg_NzLedger,-7400,0,tick)
if tick==1 then
    call DQlog("boot","Depths simulation started")
elseif tick==4 then
    loop
        exitwhen j>=8
        call DepthTravel(j)
        if DepthHere()!=j or not DepthNear(j) or GetUnitTypeId(LoadUnitHandle(udg_NzLedger,-7301,j))==0 then
            set fail=fail+" floor"+I2S(j)
        endif
        set j=j+1
    endloop
    call DepthTravel(0)
    call DepthWork()
    call DepthTravel(7)
    call DepthWork()
    call DepthTravel(1)
    call DepthWork()
    call DepthTravel(4)
    call DepthWork()
    call DepthTravel(5)
    call DepthWork()
    call NzGate(c,1600.,2400.,true)
    call DepthWork()
    if LoadInteger(udg_NzLedger,-7300,1)!=3 or LoadInteger(udg_NzLedger,-7300,0)!=3 then
        set fail=fail+" commissions"
    endif
    call DepthTravel(7)
    call DepthRedeem()
    if LoadInteger(udg_NzLedger,-7300,0)!=1 then
        set fail=fail+" treasury"
    endif
    call DepthTravel(3)
    call DepthDrill()
    set j=0
    loop
        exitwhen j>=3
        call SetUnitPosition(c,DepthBeacon(j),DepthBeaconY(j))
        call DepthPulse()
        set j=j+1
    endloop
    if LoadInteger(udg_NzLedger,-7300,0)!=2 then
        set fail=fail+" drill"
    endif
    call DQlog("travel","Eight rooms, three jobs, treasury warrant, beacon drill. Misses "+fail)
elseif tick>=5 and tick<=7 then
    call DepthTravel(3)
    call DepthTrial(tick-5)
    set u=LoadUnitHandle(udg_NzLedger,-7300,6)
    if GetUnitTypeId(u)==0 then
        set fail=fail+" spawn"
    endif
    call SaveReal(udg_NzLedger,-7300,8,0.)
    call DepthPulse()
    if not LoadBoolean(udg_NzLedger,-7300,9) then
        set fail=fail+" telegraph"
    endif
    call SaveReal(udg_NzLedger,-7300,8,0.)
    call DepthPulse()
    call UnitDamageTarget(c,u,1000000.,true,false,ATTACK_TYPE_CHAOS,DAMAGE_TYPE_UNIVERSAL,null)
elseif tick==8 then
    if LoadInteger(udg_NzLedger,-7300,2)!=3 then
        set fail=fail+" trial reward"
    endif
    call DepthTrial(1)
    call DepthTravel(-1)
    call DepthPulse()
    if LoadUnitHandle(udg_NzLedger,-7300,6)!=null then
        set fail=fail+" withdrawal"
    endif
    call DQlog("arena","Three actual champions, attack cycles, victories, and withdrawal. Misses "+fail)
    call DepthTravel(3)
    call SetUnitInvulnerable(c,true)
    call BlzSetUnitWeaponBooleanField(c,UNIT_WEAPON_BF_ATTACKS_ENABLED,0,false)
elseif tick>=10 and tick<18 then
    set j=tick-10
    call NzPage(13+j/4)
    set id=NzRaw(52+j)
    call IssueImmediateOrder(c,"stop")
    call UnitResetCooldown(c)
    if j==0 or j==6 then
        set u=CreateUnit(Player(PLAYER_NEUTRAL_AGGRESSIVE),'hkni',GetUnitX(c)+185.,GetUnitY(c),180.)
        call BlzSetUnitMaxHP(u,150000)
        call SetWidgetLife(u,150000.)
        call IssueTargetOrder(c,DQOrder(j),u)
    else
        call IssuePointOrder(c,DQOrder(j),GetUnitX(c)+155.,GetUnitY(c)-90.)
    endif
elseif tick==20 then
    loop
        exitwhen j>=8
        if not LoadBoolean(udg_NzLedger,-7401,NzRaw(52+j)) then
            set fail=fail+" spell"+I2S(j)
        endif
        set j=j+1
    endloop
    call DepthTravel(6)
    call SetUnitFacing(c,245.)
    call PanCameraToTimed(DepthX(6)-100.,28452.,.5)
    call SetCameraField(CAMERA_FIELD_TARGET_DISTANCE,1380.,.7)
    call ClearTextMessages()
    call DQlog("final","Eight spells plus travel, work, duels and retreat. Misses "+fail)
    call PauseTimer(GetExpiredTimer())
endif
call SaveStr(udg_NzLedger,-7400,1,fail)
set c=null
set u=null''')
s=s.replace('function main takes',qa+'\nfunction main takes').replace('    call RunInitializationTriggers(  )','    call RunInitializationTriggers(  )\n    call TimerStart(CreateTimer(),1.65,true,function DQrun)').replace("    if id=='Dp00' then\n        call NzFx","    call SaveBoolean(udg_NzLedger,-7401,id,true)\n    if id=='Dp00' then\n        call NzFx")
p=depth/'qa.j';p.write_bytes(enc(s));compilej(p);m=root/f'NewWorldQA-{tag}.w3x';shutil.copyfile(depth/'Depths.w3x',m);h=opened(m,False);assert add(h,str(p),b'war3map.j',0x80000200,2,2);assert cl(h)


