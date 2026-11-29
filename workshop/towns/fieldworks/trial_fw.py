from world_fw import *
tag=sys.argv[1]
s=(stage/'war3map.j').read_text(encoding='utf8')
reg=['local unit u'];order=(root/'characters/atelier/grips/GripFinal.order').read_text().splitlines();old=(root/'characters/atelier/grips/GripFinal.j').read_text(encoding='utf8')
def get(bank,k):return int(re.search(rf'SaveInteger\(udg_NzLedger,{bank},{k},(\d+)\)',old)[1])
for k,raw in enumerate(units):
 dist=get(-22701,order.index(raw));lift=get(-22702,order.index(raw))
 if raw=='U000':dist,lift=485,120
 reg += [f"call SaveInteger(udg_NzLedger,-24511,{k},'{raw}')",f'call SaveInteger(udg_NzLedger,-24512,{k},{dist})',f'call SaveInteger(udg_NzLedger,-24513,{k},{lift})']
log='function FWLog takes string k,string v returns nothing\ncall PreloadGenClear()\ncall PreloadGenStart()\ncall Preload(v)\ncall PreloadGenEnd("NazarickTests\\\\'+tag+'_"+k+".txt")\nendfunction\n'
body=r'''function FWCam takes real x,real y,real dist,real lift returns nothing
    call SetCameraField(CAMERA_FIELD_ROTATION,90.,0.)
    call SetCameraField(CAMERA_FIELD_ANGLE_OF_ATTACK,334.,0.)
    call SetCameraField(CAMERA_FIELD_TARGET_DISTANCE,dist,0.)
    call SetCameraField(CAMERA_FIELD_ZOFFSET,lift,0.)
    call SetCameraPosition(x,y)
endfunction
function FWTrial takes nothing returns nothing
local integer t=LoadInteger(udg_NzLedger,-24510,0)
local integer n
local integer ph
local integer j
local integer r
local integer id
local integer k
local integer b
local integer st
local integer stock
local unit u=LoadUnitHandle(udg_NzLedger,-24510,1)
local unit p
local unit site
local real x=17300.
local real y=-12200.
local string line
call SaveInteger(udg_NzLedger,-24510,0,t+1)
if t<240 then
    set n=t/20
    set ph=ModuloInteger(t,20)
    if ph==0 then
        if u!=null then
            call RemoveUnit(u)
        endif
        set u=CreateUnit(Player(5),LoadInteger(udg_NzLedger,-24511,n),x,y,260.)
        call SetUnitPathing(u,false)
        call SetUnitInvulnerable(u,true)
        call SetUnitAcquireRange(u,0.)
        call IssueImmediateOrder(u,"holdposition")
        call SetUnitX(u,x)
        call SetUnitY(u,y)
        call SaveUnitHandle(udg_NzLedger,-24510,1,u)
        call ClearSelection()
        call ClearTextMessages()
        call SetUnitAnimationByIndex(u,0)
    elseif ph==3 then
        call FWLog("frame",I2S(n*3)+"_stand")
    elseif ph==6 then
        call IssuePointOrder(u,"move",x+155.,y+45.)
    elseif ph==9 then
        call FWLog("walk"+I2S(n),R2S(GetUnitX(u)-x))
        call FWLog("frame",I2S(n*3+1)+"_stand")
    elseif ph==12 then
        call IssueImmediateOrder(u,"stop")
        call SetUnitX(u,x)
        call SetUnitY(u,y)
        call BlzSetUnitFacingEx(u,240.)
        call SetUnitAnimationByIndex(u,17)
    elseif ph==14 then
        call SetUnitTimeScale(u,0.)
        call FWLog("frame",I2S(n*3+2)+"_cast")
        call FWLog("actor"+I2S(n),I2S(GetUnitTypeId(u))+"|"+I2S(BlzGetUnitSkin(u)))
    endif
    call FWCam(GetUnitX(u),GetUnitY(u),I2R(LoadInteger(udg_NzLedger,-24512,n)),I2R(LoadInteger(udg_NzLedger,-24513,n)))
elseif t<384 then
    set n=(t-240)/6
    set ph=ModuloInteger(t-240,6)
    set j=n/4
    set st=ModuloInteger(n,4)
    set b=-23430-j
    set site=LoadUnitHandle(udg_NzLedger,b,75)
    call FWCam(GetUnitX(site),GetUnitY(site),565.,100.)
    if ph==0 then
        if t==240 then
            call RemoveUnit(u)
            call RemoveSavedHandle(udg_NzLedger,-24510,1)
        endif
        call ClearTextMessages()
        if st==0 then
            call ClearSelection()
            call SelectUnit(site,true)
        endif
        call FWSignal(b,st)
    elseif ph==2 and st==0 then
        call FWLog("click"+I2S(j),I2S(LoadInteger(udg_NzLedger,-24510,92))+"|"+I2S(LoadInteger(udg_NzLedger,-11001,3))+"|"+I2S(GetUnitAbilityLevel(site,'Aloc')))
        call DialogDisplay(Player(5),LoadDialogHandle(udg_NzLedger,0,30),false)
        call ClearSelection()
    elseif ph==3 then
        call FWLog("frame",I2S(36+n)+"_stand")
        call FWLog("site"+I2S(n),I2S(GetUnitTypeId(site))+"|"+R2S(GetUnitX(site))+"|"+R2S(GetUnitY(site)))
    endif
elseif t<560 then
    set n=t-384
    set r=IntegerTertiaryOp(ModuloInteger(n,2)==0,2,8)
    set id=ModuloInteger(n/2,44)+1
    call DCRemoteOrder("-send "+I2S(id)+" "+I2S(r+1)+VaultChoice(n>=88," levy"," aid"))
    set line=I2S(LoadInteger(udg_NzLedger,DCKey(r),1))
    set j=0
    loop
        exitwhen j==3
        set b=-23100-IntegerTertiaryOp(r==2,330,333)-j
        set line=line+"|"+I2S(LoadInteger(udg_NzLedger,b,21))+","+I2S(LoadInteger(udg_NzLedger,b,22))+","+I2S(LoadInteger(udg_NzLedger,b,96))
        set j=j+1
    endloop
    call DCRemoteOrder("-recall "+I2S(id))
    call FWLog("send"+I2S(n),line+"|"+I2S(LoadInteger(udg_NzLedger,DCKey(r),1))+"|"+I2S(LoadInteger(udg_NzLedger,b,96)))
elseif t==560 then
    call FWLog("none",I2S(IntegerTertiaryOp(FWDeliver(2,0),1,0)))
    call DCRemoteOrder("-send 25 3 aid")
    call DCRemoteOrder("-send 33 9 aid")
elseif t<2000 then
    if (LoadInteger(udg_NzLedger,-23102,25)==1 and LoadInteger(udg_NzLedger,-23108,25)==1) or t==1800 then
        call FWLog("reports",I2S(LoadInteger(udg_NzLedger,-23102,25))+"|"+I2S(LoadInteger(udg_NzLedger,-23108,25)))
        call SaveInteger(udg_NzLedger,-24510,0,2000)
    endif
elseif t<2006 then
    set n=t-2000
    set r=IntegerTertiaryOp(n<3,2,8)
    set j=ModuloInteger(n,3)
    set b=-23430-n
    set p=LoadUnitHandle(udg_NzLedger,4,IntegerTertiaryOp(r==2,25,33))
    call SaveInteger(udg_NzLedger,50+r,31,4)
    call SaveReal(udg_NzLedger,-23100-r,78,0.)
    call SetWidgetLife(p,.40*BlzGetUnitMaxHP(p))
    call SetUnitState(p,UNIT_STATE_MANA,.1*GetUnitState(p,UNIT_STATE_MAX_MANA))
    if n==0 then
        call SaveInteger(udg_NzLedger,50,31,99)
        call FWLog("full",I2S(IntegerTertiaryOp(FWDeliver(r,j),1,0))+"|"+I2S(LoadInteger(udg_NzLedger,50+r,31)))
        call SaveInteger(udg_NzLedger,50,31,5)
    endif
    if n==1 then
        call SaveReal(udg_NzLedger,GetHandleId(p),8,0.)
    endif
    if n==5 then
        call SaveBoolean(udg_NzLedger,-23101,60,true)
    endif
    call AtlasChat("-relief "+I2S(r+1))
    call DCBoard(7141+j)
    call DCBoard(7144+j)
    call DialogDisplay(Player(5),LoadDialogHandle(udg_NzLedger,0,30),false)
    set line=I2S(LoadInteger(udg_NzLedger,b,79))+"|"+I2S(LoadInteger(udg_NzLedger,50+r,31))+"|"+I2S(LoadInteger(udg_NzLedger,50,31))+"|"+R2S(LoadReal(udg_NzLedger,GetHandleId(p),9))+"|"+R2S(GetWidgetLife(p)/BlzGetUnitMaxHP(p))+"|"+R2S(GetUnitState(p,UNIT_STATE_MANA)/RMaxBJ(1.,GetUnitState(p,UNIT_STATE_MAX_MANA)))+"|"+I2S(LoadInteger(udg_NzLedger,-24510,90))+"|"+I2S(IntegerTertiaryOp(LoadBoolean(udg_NzLedger,-23101,60),1,0))
    call AtlasChat("-relief "+I2S(r+1)+" "+I2S(j+1))
    call FWLog("work"+I2S(n),line+"|"+I2S(LoadInteger(udg_NzLedger,50+r,31)))
elseif t==2006 then
    call SaveReal(udg_NzLedger,-23102,78,0.)
    call SaveInteger(udg_NzLedger,52,31,0)
    call FWLog("empty",I2S(IntegerTertiaryOp(FWDeliver(2,1),1,0)))
    call SaveInteger(udg_NzLedger,52,31,4)
    call DCRemoteOrder("-recall 25")
    call DCRemoteOrder("-send 25 3 levy")
    call FWLog("levy",I2S(IntegerTertiaryOp(FWDeliver(2,1),1,0))+"|"+I2S(LoadInteger(udg_NzLedger,52,31)))
elseif t==2007 then
    set p=LoadUnitHandle(udg_NzLedger,4,33)
    call SaveInteger(udg_NzLedger,58,31,4)
    call SaveReal(udg_NzLedger,-23108,78,0.)
    call SetWidgetLife(p,BlzGetUnitMaxHP(p))
    call SetUnitState(p,UNIT_STATE_MANA,GetUnitState(p,UNIT_STATE_MAX_MANA))
    set line=I2S(IntegerTertiaryOp(FWDeliver(8,0),1,0))+"|"+I2S(IntegerTertiaryOp(FWDeliver(8,1),1,0))
    call DCRemoteOrder("-recall 33")
    call DCRemoteOrder("-recall 25")
    call DCRemoteOrder("-send 25 9 aid")
    set p=LoadUnitHandle(udg_NzLedger,4,25)
    call BlzSetUnitMaxMana(p,0)
    call FWLog("capacity",line+"|"+I2S(IntegerTertiaryOp(FWDeliver(8,1),1,0))+"|"+I2S(LoadInteger(udg_NzLedger,58,31)))
    call DCRemoteOrder("-send 33 3 aid")
    set p=LoadUnitHandle(udg_NzLedger,4,33)
    call CompanyWard(p,2300.)
    call FWLog("wardcap",I2S(IntegerTertiaryOp(FWDeliver(2,1),1,0))+"|"+I2S(LoadInteger(udg_NzLedger,52,31))+"|"+R2S(LoadReal(udg_NzLedger,GetHandleId(p),9)))
elseif t==2190 then
    call FWLog("done",I2S(LoadInteger(udg_NzLedger,-24510,90))+"|"+I2S(LoadInteger(udg_NzLedger,-24510,91)))
    call PauseTimer(GetExpiredTimer())
endif
set p=null
set site=null
set u=null
endfunction
'''
init='function FWStart takes nothing returns nothing\n'+'\n'.join(reg)+'''\ncall FogEnable(false)
call FogMaskEnable(false)
call SuspendTimeOfDay(true)
call SetFloatGameState(GAME_STATE_TIME_OF_DAY,12.)
call SetGameSpeed(MAP_SPEED_FASTEST)
call FWLog("boot","Field works and regalia")
call TimerStart(CreateTimer(),.31,true,function FWTrial)
endfunction
'''
edits={'        call SetUnitAnimationByIndex(u,stance)':'        call SetUnitAnimationByIndex(u,stance)\n        call SaveInteger(udg_NzLedger,b,96,stance)','    call SaveFogModifierHandle(udg_NzLedger,GetHandleId(t),-23471,f)':'    call SaveFogModifierHandle(udg_NzLedger,GetHandleId(t),-23471,f)\n    call SaveInteger(udg_NzLedger,-24510,90,LoadInteger(udg_NzLedger,-24510,90)+1)','    call RemoveSavedHandle(udg_NzLedger,k,-23471)':'    call RemoveSavedHandle(udg_NzLedger,k,-23471)\n    call SaveInteger(udg_NzLedger,-24510,91,LoadInteger(udg_NzLedger,-24510,91)+1)','function main takes':log+body+init+'function main takes','    call RunInitializationTriggers(  )':'    call RunInitializationTriggers(  )\n    call TimerStart(CreateTimer(),5.,false,function FWStart)'}
edits['    if work>=1 and work<=6 then']='    if work>=1 and work<=6 then\n        call SaveInteger(udg_NzLedger,-24510,92,work)'
for a,b in edits.items():assert s.count(a)==1;s=s.replace(a,b)
jp=base/(tag+'.j');jp.write_bytes(enc(s));compilej(jp)
qa=root/('NewWorldQA-'+tag+'.w3x');shutil.copyfile(candidate,qa) if '--script-only' not in sys.argv else None;h=opened(qa,False);assert add(h,str(jp),b'war3map.j',0x80000200,2,2);cl(h)

