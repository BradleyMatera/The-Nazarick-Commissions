from company_build import *
import sys
tag=sys.argv[1];s=(outdir/'war3map.j').read_text()
fn=jf('CVlog','string kind, string msg',r'''call PreloadGenClear()
call PreloadGenStart()
call Preload(msg)
call PreloadGenEnd("NazarickTests\\TAG_"+kind+".txt")'''.replace('TAG',tag))
fn+=jf('CVrun','nothing','''local integer tick=LoadInteger(udg_NzLedger,-8500,0)+1
local integer i=1
local integer ok=0
local unit a=LoadUnitHandle(udg_NzLedger,4,1)
local unit aura=LoadUnitHandle(udg_NzLedger,4,2)
local unit h=LoadUnitHandle(udg_NzLedger,4,44)
local unit nemu=LoadUnitHandle(udg_NzLedger,4,34)
local unit target=LoadUnitHandle(udg_NzLedger,-8500,1)
local unit foe=LoadUnitHandle(udg_NzLedger,-8500,2)
local unit pet
local real x=DepthX(6)
local real y=28250.
local real ax
local real ay
local string miss=LoadStr(udg_NzLedger,-8500,4)
call SaveInteger(udg_NzLedger,-8500,0,tick)
if tick==1 then
call DepthTravel(6)
call NzMuster()
call CVlog("boot","Assembled through normal muster")
elseif tick==2 then
loop
exitwhen i>44
set pet=LoadUnitHandle(udg_NzLedger,4,i)
if GetUnitTypeId(pet)==NzUnitId(i) and GetUnitAbilityLevel(pet,'CFlb')>0 then
set ok=ok+1
endif
set i=i+1
endloop
if ok!=44 then
set miss=miss+" muster"+I2S(ok)
endif
call SetUnitPosition(a,x-200.,y)
call SetUnitPosition(aura,x+390.,y)
call SetUnitPosition(nemu,x-420.,y)
set target=CreateUnit(Player(5),'hfoo',x-90.,y-30.,90.)
set foe=CreateUnit(Player(PLAYER_NEUTRAL_AGGRESSIVE),'hkni',x+510.,y-30.,90.)
call SetUnitInvulnerable(foe,true)
call BlzSetUnitWeaponBooleanField(foe,UNIT_WEAPON_BF_ATTACKS_ENABLED,0,false)
call BlzSetUnitMaxHP(target,50000)
call SetWidgetLife(target,50000.)
call SaveUnitHandle(udg_NzLedger,-8500,1,target)
call SaveUnitHandle(udg_NzLedger,-8500,2,foe)
call IssueTargetOrder(a,"acidbomb",target)
call IssuePointOrder(aura,"flamestrike",x+400.,y-100.)
call IssuePointOrder(nemu,"flamestrike",x-650.,y-260.)
call SetUnitPosition(h,1600.,2400.)
call SaveInteger(udg_NzLedger,50,31,16)
call SaveInteger(udg_NzLedger,50,0,10)
call IssuePointOrder(h,"rainoffire",1600.,2400.)
elseif tick==3 then
if LoadUnitHandle(udg_NzLedger,GetHandleId(target),-8120)!=a then
set miss=miss+" oath"
endif
set ax=GetWidgetLife(a)
call UnitDamageTarget(foe,target,15000.,true,false,ATTACK_TYPE_CHAOS,DAMAGE_TYPE_UNIVERSAL,null)
if GetWidgetLife(a)>=ax or GetWidgetLife(target)<=38000. then
set miss=miss+" damage-sharing"
endif
if not HaveSavedReal(udg_NzLedger,GetHandleId(nemu),-8101) then
set miss=miss+" rally-point"
endif
if LoadInteger(udg_NzLedger,50,31)!=19 or LoadInteger(udg_NzLedger,50,0)!=7 then
set miss=miss+" trade"
endif
call IssueTargetOrder(nemu,"thunderbolt",target)
call IssueTargetOrder(aura,"thunderbolt",foe)
elseif tick==4 then
if not IsUnitInRangeXY(target,LoadReal(udg_NzLedger,GetHandleId(nemu),-8101),LoadReal(udg_NzLedger,GetHandleId(nemu),-8102),215.) then
set miss=miss+" return-to-refuge"
endif
set pet=LoadUnitHandle(udg_NzLedger,GetHandleId(aura),-8124)
if GetUnitTypeId(pet)==0 or LoadReal(udg_NzLedger,GetHandleId(aura),GetHandleId(foe))<=NzClock() then
set miss=miss+" pack-hunt"
endif
call RemoveUnit(foe)
call CVlog("final","44 normal muster entries, guard damage transfer, Carne stocks and alarm, safe-point recall, Fenrir and quarry. Failures "+miss)
call ClearTextMessages()
call SetUnitPosition(a,x-230.,y+50.)
call SetUnitPosition(LoadUnitHandle(udg_NzLedger,4,4),x+80.,y+90.)
call SetUnitPosition(LoadUnitHandle(udg_NzLedger,4,6),x+290.,y-90.)
call SetUnitPosition(LoadUnitHandle(udg_NzLedger,4,11),x-50.,y-80.)
call SetUnitPosition(LoadUnitHandle(udg_NzLedger,4,27),x+150.,y-210.)
call SetUnitPosition(gg_unit_U000_0163,x-450.,y-200.)
call ClearSelection()
call SelectUnit(LoadUnitHandle(udg_NzLedger,4,11),true)
call PanCameraToTimed(x,y,.3)
call SetCameraField(CAMERA_FIELD_TARGET_DISTANCE,970.,.3)
call PauseTimer(GetExpiredTimer())
endif
call SaveStr(udg_NzLedger,-8500,4,miss)
set a=null
set aura=null
set h=null
set nemu=null
set target=null
set foe=null
set pet=null''')
s=s.replace('function main takes',fn+'function main takes').replace('    call RunInitializationTriggers(  )','    call RunInitializationTriggers(  )\n    call TimerStart(CreateTimer(),2.2,true,function CVrun)')
p=folder/'scenario.j';p.write_bytes(enc(s));compilej(p);m=root/f'NewWorldQA-{tag}.w3x';shutil.copyfile(folder/'Court of Nazarick.w3x',m);h=opened(m,False);assert add(h,str(p),b'war3map.j',0x80000200,2,2);assert cl(h)

