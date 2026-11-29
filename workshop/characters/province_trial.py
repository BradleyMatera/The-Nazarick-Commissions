from province_game import *
from province_qaextras import extras
from province_worldtrial import diagnostic,street
from math import ceil
tag=sys.argv[1];selection=sys.argv[2:] or list(profiles);script=(P/'war3map.j').read_text(encoding='utf8')
def camera(raw):
 dist,lift=gallery_frame(raw,profiles[raw],scale(raw),assets,db,model_chunks,entries,part,np)
 return dist,lift+(45 if raw=='nzB9' else 0)
log=jf('PVLog','string k,string v','call PreloadGenClear()\ncall PreloadGenStart()\ncall Preload(v)\ncall PreloadGenEnd("NazarickTests\\\\'+tag+'_"+k+".txt")')
init=[]
for j,raw in enumerate(selection):
 zoff=camera(raw);pos=27+list(profiles).index(raw);ent=next(n+1 for n,v in enumerate(catalog) if v['raw']==raw)
 init+= [f"call SaveInteger(udg_NzLedger,-22500,{j},'{raw}')",f'call SaveInteger(udg_NzLedger,-22501,{j},{pos})',f'call SaveInteger(udg_NzLedger,-22502,{j},{zoff[0]})',f'call SaveInteger(udg_NzLedger,-22503,{j},{zoff[1]})']
reg=''.join(jf('PVReg'+str(n),'nothing','\n'.join(init[n*100:(n+1)*100])) for n in range(ceil(len(init)/100)))
run=r'''local integer tick=LoadInteger(udg_NzLedger,-22505,0)
local integer n=tick/17
local integer phase=ModuloInteger(tick,17)
local integer raw=LoadInteger(udg_NzLedger,-22500,n)
local integer pos=LoadInteger(udg_NzLedger,-22501,n)
local integer kind=LoadInteger(udg_NzLedger,-22401,pos)
local integer id=LoadInteger(udg_NzLedger,-21702,pos)
local integer sk
local integer slot
local integer seen
local boolean sent
local integer ok
local integer original=-12100-id
local integer j=0
local integer bank=-12100-id
local unit u=LoadUnitHandle(udg_NzLedger,-22505,1)
local unit target=LoadUnitHandle(udg_NzLedger,-22505,2)
local unit ally=LoadUnitHandle(udg_NzLedger,-22505,3)
local unit t
local real x=17300.
local real y=-12200.
if kind==1 then
    set bank=-87100-n
endif
call SaveInteger(udg_NzLedger,-22505,0,tick+1)
if n>=COUNT then
    call PVLog("done",I2S(n)+" completed")
    call PauseTimer(GetExpiredTimer())
    return
endif
if phase==0 then
    if u!=null then
        call RemoveUnit(u)
        call RemoveUnit(target)
        call RemoveUnit(ally)
    endif
    set u=CreateUnit(Player(5),raw,x,y,270.)
    set target=CreateUnit(Player(PLAYER_NEUTRAL_AGGRESSIVE),'hkni',x+390.,y+18.,180.)
    set ally=CreateUnit(Player(5),'hfoo',x+385.,y+28.,180.)
    call PauseUnit(target,true)
    call PauseUnit(ally,true)
    call SetUnitPathing(u,false)
    call SetUnitX(u,x)
    call SetUnitY(u,y)
    call SetUnitInvulnerable(u,true)
    call SetUnitAcquireRange(u,0.)
    call BlzSetUnitMaxHP(target,500000)
    call SetWidgetLife(target,500000.)
    call BlzSetUnitMaxHP(ally,100000)
    call SetWidgetLife(ally,15000.)
    if kind==0 then
        call CourtEquip(u,0)
    elseif kind==1 then
        call FlushChildHashtable(udg_NzLedger,bank)
        loop
            exitwhen j>15
            if j>=12 then
                call SaveStr(udg_NzLedger,bank,j,LoadStr(udg_NzLedger,original,j))
            else
                call SaveInteger(udg_NzLedger,bank,j,LoadInteger(udg_NzLedger,original,j))
            endif
            set j=j+1
        endloop
        call SaveInteger(udg_NzLedger,GetHandleId(u),-12000,75000+n)
        call SetWidgetLife(u,.65*BlzGetUnitMaxHP(u))
    endif
    call SaveUnitHandle(udg_NzLedger,-22505,1,u)
    call SaveUnitHandle(udg_NzLedger,-22505,2,target)
    call SaveUnitHandle(udg_NzLedger,-22505,3,ally)
    call SaveInteger(udg_NzLedger,-22505,4,0)
    call ClearTextMessages()
    call ClearSelection()
    call IssueImmediateOrder(u,"holdposition")
    call BlzSetUnitFacingEx(u,258.)
    call SetUnitAnimationByIndex(u,0)
elseif phase==2 then
    call PVLog("frame",I2S(n*2)+"_stand")
elseif phase==4 then
    call IssuePointOrder(u,"move",x+180.,y+10.)
elseif phase==6 then
    call PVLog("walk"+I2S(n),R2S(GetUnitX(u)-x))
    call PVLog("frame",I2S(n*2+1)+"_stand")
elseif phase==8 or phase==12 then
    set slot=IntegerTertiaryOp(phase==8,0,1)
    call IssueImmediateOrder(u,"stop")
    call SetUnitX(u,x)
    call SetUnitY(u,y)
    call BlzSetUnitFacingEx(u,IntegerTertiaryOp(slot==0,260,315))
    set t=target
    if kind==0 then
        set sk=LoadInteger(udg_NzLedger,raw,slot)
        call CompanyCast(u,t,sk,GetUnitX(t),GetUnitY(t))
        set ok=IntegerTertiaryOp(sk!=0 and GetUnitAbilityLevel(u,sk)>0 and LoadReal(udg_NzLedger,GetHandleId(u),sk)>NzClock(),1,0)
    elseif kind==1 then
        set sk=LoadInteger(udg_NzLedger,bank,10+slot)
        if LoadInteger(udg_NzLedger,bank,2+slot)>5 then
            set t=ally
        endif
        call SaveInteger(udg_NzLedger,-22505,8,LoadInteger(udg_NzLedger,bank,50+slot))
        set sent=IssueImmediateOrder(u,VaultChoice(slot==0,"roar","thunderclap"))
        call PVLog("cityorder"+I2S(n)+"_"+I2S(slot),I2S(IntegerTertiaryOp(sent,1,0)))
        set ok=0
    elseif kind==3 then
        set sk=LoadInteger(udg_NzLedger,-22410-slot,pos)
        call SaveInteger(udg_NzLedger,-22505,8,LoadInteger(udg_NzLedger,GetHandleId(u),sk))
        set sent=IssuePointOrder(u,VaultChoice(slot==0,"flamestrike","blizzard"),x+205.,y+24.)
        call PVLog("order"+I2S(n)+"_"+I2S(slot),I2S(sk)+" / "+I2S(GetUnitAbilityLevel(u,sk))+" / "+I2S(IntegerTertiaryOp(sent,1,0))+" / "+I2S(GetUnitCurrentOrder(u)))
        set ok=0
    else
        call ProvinceMotion(pos,slot,u)
        set sk=LoadInteger(udg_NzLedger,-22410-slot,pos)
        set ok=IntegerTertiaryOp(sk==0 or GetUnitAbilityLevel(u,sk)>0,1,0)
    endif
    call SaveInteger(udg_NzLedger,-22505,4,ok+LoadInteger(udg_NzLedger,-22505,4))
elseif phase==9 or phase==13 then
    call PVLog("frame",I2S(n*2+IntegerTertiaryOp(phase==9,0,1))+"_cast")
elseif (phase==11 or phase==15) and kind==1 then
    set slot=IntegerTertiaryOp(phase==11,0,1)
    set sk=LoadInteger(udg_NzLedger,bank,10+slot)
    if GetUnitAbilityLevel(u,sk)>0 and LoadInteger(udg_NzLedger,bank,50+slot)>LoadInteger(udg_NzLedger,-22505,8) then
        call SaveInteger(udg_NzLedger,-22505,4,1+LoadInteger(udg_NzLedger,-22505,4))
    endif
elseif (phase==11 or phase==15) and kind==3 then
    set slot=IntegerTertiaryOp(phase==11,0,1)
    set sk=LoadInteger(udg_NzLedger,-22410-slot,pos)
    call PVLog("effect"+I2S(n)+"_"+I2S(slot),I2S(LoadInteger(udg_NzLedger,GetHandleId(u),sk))+" / "+R2S(BlzGetUnitAbilityCooldownRemaining(u,sk)))
    if GetUnitAbilityLevel(u,sk)>0 and LoadInteger(udg_NzLedger,GetHandleId(u),sk)>LoadInteger(udg_NzLedger,-22505,8) then
        call SaveInteger(udg_NzLedger,-22505,4,1+LoadInteger(udg_NzLedger,-22505,4))
    endif
elseif phase==16 then
    call PVLog("actor"+I2S(n),I2S(GetUnitTypeId(u))+" / "+I2S(BlzGetUnitSkin(u))+" / "+I2S(LoadInteger(udg_NzLedger,-22505,4))+" / "+I2S(kind))
endif
call SetCameraField(CAMERA_FIELD_ROTATION,90.,0.)
call SetCameraField(CAMERA_FIELD_ANGLE_OF_ATTACK,338.,0.)
call SetCameraField(CAMERA_FIELD_TARGET_DISTANCE,I2R(LoadInteger(udg_NzLedger,-22502,n)),0.)
call SetCameraField(CAMERA_FIELD_ZOFFSET,I2R(LoadInteger(udg_NzLedger,-22503,n)),0.)
call SetCameraPosition(GetUnitX(u),GetUnitY(u))
set u=null
set target=null
set ally=null
set t=null'''.replace('COUNT',str(len(selection)))
begin='\n'.join(f'call ExecuteFunc("PVReg{n}")' for n in range(ceil(len(init)/100)))+'''
call SetGameSpeed(MAP_SPEED_NORMAL)
call FogEnable(false)
call FogMaskEnable(false)
call SuspendTimeOfDay(true)
call SetFloatGameState(GAME_STATE_TIME_OF_DAY,12.)
call VaultEnter()
call HouseShow(53)
call HouseButton(71)
call PVLog("district",BlzFrameGetText(VaultFrame(76)))
call HouseButton(73)
call HouseButton(74)
call HouseButton(73)
call HouseButton(74)
call HouseButton(75)
call VaultReturn()
call PVLog("boot","Starting individually staged appearances")
call TimerStart(CreateTimer(),.28,true,function PVTrial)'''
if tag.startswith('ProvincialFinal'):
 reg+=extras()
 begin=begin.replace('call SetGameSpeed','call PVAIStart()\ncall SetGameSpeed').replace('call HouseButton(75)','call HouseShow(77)\ncall HouseButton(73)\ncall HouseButton(74)\ncall PVLog("fit",I2S(BlzGetUnitSkin(LoadUnitHandle(udg_NzLedger,-12000,33)))+" / "+I2S(LoadInteger(udg_NzLedger,-21703,77)))\ncall HouseButton(73)\ncall HouseButton(74)\ncall HouseButton(75)')
if tag=='ProvincialFinalGhost':begin=begin.replace('.28,true,function PVTrial','.49,true,function PVTrial')
street_scene=''
if tag=='ProvincialFinalWorld':
 reg+=diagnostic(script)
 street_scene=street()
 begin=begin.replace('call PVAIStart()','call PVAIStart()\ncall PVWorld()').replace('call TimerStart(CreateTimer(),.28,true,function PVTrial)','call TimerStart(CreateTimer(),.8,true,function PVStreet)')
script=script.replace('function main takes',log+reg+jf('PVTrial','nothing',run)+street_scene+jf('PVStart','nothing',begin)+'function main takes').replace('    call RunInitializationTriggers(  )','    call RunInitializationTriggers(  )\n    call TimerStart(CreateTimer(),4.5,false,function PVStart)')
p=P/(tag+'.j');p.write_bytes(enc(script));compilej(p);dst=root/('NewWorldQA-'+tag+'.w3x');shutil.copyfile(candidate,dst);h=opened(dst,False)
try:assert add(h,str(p),b'war3map.j',0x80000200,2,2)
finally:cl(h)
(P/(tag+'.order')).write_text('\n'.join(selection))

