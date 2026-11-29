from life_fs import *
tag=sys.argv[1]
s=(out/'war3map.j').read_text(encoding='utf8')
log='function FSLog takes string k,string v returns nothing\ncall PreloadGenClear()\ncall PreloadGenStart()\ncall Preload(v)\ncall PreloadGenEnd("NazarickTests\\\\'+tag+'_"+k+".txt")\nendfunction\n'
body=r'''function FSTrial takes nothing returns nothing
local integer t=LoadInteger(udg_NzLedger,-23598,0)
local integer i
local integer r
local integer idx
local integer j
local integer k
local integer b
local integer uid
local integer a
local integer stance
local integer stop
local unit p
local unit u=gg_unit_U000_0163
local real x
local real y
local string line
call SaveInteger(udg_NzLedger,-23598,0,t+1)
if t<80 then
    set idx=t/8
    set r=IntegerTertiaryOp(idx<5,2,8)
    set i=ModuloInteger(idx,5)
    if i>=3 then
        set i=i+1
    endif
    if ModuloInteger(t,8)==0 then
        call SetUnitPosition(u,NzRegionX(r),NzRegionY(r))
        call ClearTextMessages()
        call AtlasChat("-watchtown "+I2S(r+1)+" "+I2S(i+1))
    elseif ModuloInteger(t,8)==4 then
        call FSLog("view"+I2S(idx),R2S(GetCameraTargetPositionX())+"|"+R2S(GetCameraTargetPositionY())+"|"+I2S(IntegerTertiaryOp(LoadFogModifierHandle(udg_NzLedger,-23180,2)!=null,1,0)))
        call FSLog("frame",I2S(idx)+"_stand")
    endif
elseif t==80 then
    call AtlasChat("-leavewatch")
    call SetUnitPosition(u,NzRegionX(7),NzRegionY(7))
    call AtlasChat("-watchtown 9 3")
    call FSLog("denied",I2S(IntegerTertiaryOp(LoadTimerHandle(udg_NzLedger,-23180,1)==null,1,0)))
elseif t<609 then
    set idx=(t-81)/3
    set i=ModuloInteger(idx/2,44)+1
    set r=IntegerTertiaryOp(ModuloInteger(idx,2)==0,2,8)
    if ModuloInteger(t-81,3)==0 then
        call DCRemoteOrder("-send "+I2S(i)+" "+I2S(r+1)+VaultChoice(idx>=88," levy"," aid"))
    elseif ModuloInteger(t-81,3)==1 then
        call FSLog("case"+I2S(idx),I2S(LoadInteger(udg_NzLedger,DCKey(r),1))+"|"+I2S(LoadInteger(udg_NzLedger,-23100-r,21)))
        set j=0
        loop
            exitwhen j==3
            set uid=IntegerTertiaryOp(r==2,330,333)+j
            set b=-23100-uid
            set line=I2S(LoadInteger(udg_NzLedger,b,22))+"|"+I2S(LoadInteger(udg_NzLedger,b,21))+"|"
            set k=0
            loop
                exitwhen k==2
                set p=LoadUnitHandle(udg_NzLedger,b,k)
                set a=LoadInteger(udg_NzLedger,b,40+k)
                set stop=LoadInteger(udg_NzLedger,b-500,2000+k)
                set x=LoadReal(udg_NzLedger,b-500,3000+stop)
                set y=LoadReal(udg_NzLedger,b-500,3500+stop)
                set line=line+I2S(a)+","+I2S(IntegerTertiaryOp(GetUnitTypeId(p)!=0 and (GetUnitCurrentOrder(p)==OrderId("move") or IsUnitInRangeXY(p,x,y,35.) or IsUnitInRangeXY(p,LoadReal(udg_NzLedger,b,10+a),LoadReal(udg_NzLedger,b,14+a),145.)),1,0))+"|"
                set k=k+1
            endloop
            call FSLog("group"+I2S(idx)+"v"+I2S(j),line+LoadStr(udg_NzLedger,b,23))
            set j=j+1
        endloop
    else
        call DCRemoteOrder("-recall "+I2S(i))
        set b=IntegerTertiaryOp(r==2,-23430,-23433)
        call FSLog("return"+I2S(idx),I2S(LoadInteger(udg_NzLedger,b,22)+LoadInteger(udg_NzLedger,b-1,22)+LoadInteger(udg_NzLedger,b-2,22)+LoadInteger(udg_NzLedger,DCKey(r),1)))
    endif
elseif t==609 then
    call DCRemoteOrder("-send 25 3 aid")
    call DCRemoteOrder("-send 33 9 aid")
elseif t>=2000 then
    if ModuloInteger(t-2000,100)==99 then
        set i=(t-2000)/100
        set uid=330
        loop
            exitwhen uid>335
            set b=-23100-uid
            set k=0
            set line=I2S(LoadInteger(udg_NzLedger,b,21))
            loop
                exitwhen k==2
                set p=LoadUnitHandle(udg_NzLedger,b,k)
                set a=LoadInteger(udg_NzLedger,b,40+k)
                set x=GetUnitX(p)-LoadReal(udg_NzLedger,b,10+a)
                set y=GetUnitY(p)-LoadReal(udg_NzLedger,b,14+a)
                set line=line+"|"+I2S(R2I(SquareRoot(x*x+y*y)))
                set k=k+1
            endloop
            call FSLog("station"+I2S(uid)+"v"+I2S(i),line)
            set uid=uid+1
        endloop
        call DCRemoteOrder("-recall "+I2S(LoadInteger(udg_NzLedger,DCKey(2),1)))
        call DCRemoteOrder("-recall "+I2S(LoadInteger(udg_NzLedger,DCKey(8),1)))
        if i==0 then
            call DCRemoteOrder("-send 1 3 aid")
            call DCRemoteOrder("-send 3 9 aid")
        elseif i==1 then
            call DCRemoteOrder("-send 25 3 levy")
            call DCRemoteOrder("-send 33 9 levy")
        else
            call FSLog("done","Forest and Scripture trial complete")
            call PauseTimer(GetExpiredTimer())
        endif
    endif
elseif t>610 then
    if (LoadInteger(udg_NzLedger,-23102,25)>0 and LoadInteger(udg_NzLedger,-23108,25)>0) or t>1530 then
        set r=2
        loop
            set b=-23100-r
            set k=DCKey(r)
            call FSLog("earned"+I2S(r),I2S(LoadInteger(udg_NzLedger,b,25))+"|"+I2S(LoadInteger(udg_NzLedger,k,2))+"|"+LoadStr(udg_NzLedger,k,15))
            set p=LoadUnitHandle(udg_NzLedger,k,0)
            call SetUnitPosition(u,GetUnitX(p)+80.,GetUnitY(p))
            call SetWidgetLife(u,.4*BlzGetUnitMaxHP(u))
            call SetUnitState(u,UNIT_STATE_MANA,10.)
            call SaveInteger(udg_NzLedger,-11001,3,r)
            call DCBoard(7168)
            call DialogDisplay(Player(5),LoadDialogHandle(udg_NzLedger,0,30),false)
            call DCBoard(7135)
            call DCBoard(7167)
            call FSLog("service"+I2S(r),R2S(GetWidgetLife(u)/BlzGetUnitMaxHP(u))+"|"+R2S(GetUnitState(u,UNIT_STATE_MANA)/GetUnitState(u,UNIT_STATE_MAX_MANA))+"|"+I2S(LoadInteger(udg_NzLedger,-23180,3)))
            call DCRemoteOrder("-recall "+I2S(LoadInteger(udg_NzLedger,k,1)))
            call FSLog("cameraend"+I2S(r),I2S(IntegerTertiaryOp(LoadTimerHandle(udg_NzLedger,-23180,1)==null,1,0)))
            call SaveInteger(udg_NzLedger,50+r,31,8)
            set idx=IntegerTertiaryOp(r==2,0,1)
            call SaveInteger(udg_NzLedger,50+idx,31,5)
            call StreetOutcome(r,false)
            call FSLog("trade"+I2S(r),I2S(LoadInteger(udg_NzLedger,50+r,31))+"|"+I2S(LoadInteger(udg_NzLedger,50+idx,31)))
            call StreetOutcome(r,true)
            call DCRemoteOrder("-send 7 "+I2S(r+1)+" aid")
            call FSLog("closure"+I2S(r),I2S(LoadInteger(udg_NzLedger,b,25))+"|"+I2S(LoadInteger(udg_NzLedger,b,21))+"|"+I2S(IntegerTertiaryOp(LoadBoolean(udg_NzLedger,-23100-idx,60),1,0)))
            call DCRemoteOrder("-recall 7")
            call StreetOutcome(r,false)
            call SaveInteger(udg_NzLedger,k,2,3)
            call SaveReal(udg_NzLedger,k,30,NzClock()+180.)
            exitwhen r==8
            set r=8
        endloop
        call DCRemoteOrder("-send 32 3 aid")
        call DCRemoteOrder("-send 33 9 aid")
        call SaveInteger(udg_NzLedger,-23598,0,2000)
    endif
endif
set u=null
set p=null
endfunction
function FSStart takes nothing returns nothing
local integer uid=330
local integer j
local unit u
local string line
loop
    exitwhen uid>335
    set j=0
    set line=""
    loop
        exitwhen j==2
        set u=LoadUnitHandle(udg_NzLedger,-23100-uid,j)
        set line=line+I2S(BlzGetUnitSkin(u))+"|"
        set j=j+1
    endloop
    call FSLog("skins"+I2S(uid),line)
    set uid=uid+1
endloop
call FSLog("rulers",R2S(GetUnitX(gg_unit_Orex_0006))+"|"+R2S(GetUnitY(gg_unit_Orex_0006))+"|"+R2S(GetUnitX(gg_unit_Odrt_0016))+"|"+R2S(GetUnitY(gg_unit_Odrt_0016)))
set u=null
call FogEnable(false)
call FogMaskEnable(false)
call ClearSelection()
call SuspendTimeOfDay(true)
call SetFloatGameState(GAME_STATE_TIME_OF_DAY,12.)
call SetGameSpeed(MAP_SPEED_FASTEST)
call FSLog("boot","Forest and Scripture")
call TimerStart(CreateTimer(),.26,true,function FSTrial)
endfunction
'''
src=s.replace('function main takes',log+body+'function main takes').replace('    call RunInitializationTriggers(  )','    call RunInitializationTriggers(  )\n    call TimerStart(CreateTimer(),5.,false,function FSStart)')
jp=here/(tag+'.j');jp.write_bytes(enc(src));compilej(jp)
qa=root/('NewWorldQA-'+tag+'.w3x');shutil.copyfile(candidate,qa);h=opened(qa,False);assert add(h,str(jp),b'war3map.j',0x80000200,2,2);cl(h)

