from life import *
tag=sys.argv[1];src=(out/'war3map.j').read_text(encoding='utf8')
views=[(r,j) for r in (4,5) for j in (0,1,2,4,5)]
log='function LCLog takes string k,string v returns nothing\ncall PreloadGenClear()\ncall PreloadGenStart()\ncall Preload(v)\ncall PreloadGenEnd("NazarickTests\\\\'+tag+'_ "+k+".txt")\nendfunction\n'
log=log.replace('_ "+','_"+')
watch=r'''function LCTestCamera takes integer r,integer part returns nothing
    call ClearTextMessages()
    call AtlasChat("-watchtown "+I2S(r+1)+" "+I2S(part+1))
endfunction
function LCCheck takes integer b,integer count,boolean localClan returns integer
    local integer j=0
    local integer fail=0
    local integer dest
    local integer nav=b-500
    local integer pending
    local boolean turning
    local unit u
    loop
        exitwhen j>=count
        set u=LoadUnitHandle(udg_NzLedger,b,j)
        set dest=LoadInteger(udg_NzLedger,b,40+j)
        set turning=false
        if HaveSavedInteger(udg_NzLedger,nav,2000+j) then
            set pending=LoadInteger(udg_NzLedger,nav,2000+j)
            set turning=LoadInteger(udg_NzLedger,nav,(dest*3+j)*160+pending)!=pending and IsUnitInRangeXY(u,LoadReal(udg_NzLedger,nav,3000+pending),LoadReal(udg_NzLedger,nav,3500+pending),32.)
        endif
        if GetUnitTypeId(u)==0 or (GetUnitCurrentOrder(u)!=OrderId("move") and not turning and not IsUnitInRangeXY(u,LoadReal(udg_NzLedger,b,10+dest),LoadReal(udg_NzLedger,b,14+dest),175.)) then
            set fail=fail+1
        endif
        set j=j+1
    endloop
    set u=null
    return fail
endfunction
'''
run=r'''local integer t=LoadInteger(udg_NzLedger,-23498,0)
local integer i
local integer r
local integer b
local integer idx
local integer phase
local integer j
local integer k
local integer part
local integer off
local integer bad
local real x
local real y
local string line
local unit c=gg_unit_U000_0163
local unit p
call SaveInteger(udg_NzLedger,-23498,0,t+1)
if t<80 then
    set idx=t/8
    set r=4+idx/5
    set part=ModuloInteger(idx,5)
    if part>=3 then
        set part=part+1
    endif
    if ModuloInteger(t,8)==0 then
        call SetUnitPosition(c,NzRegionX(r),NzRegionY(r))
        call LCTestCamera(r,part)
    elseif ModuloInteger(t,8)==4 then
        call LCLog("view"+I2S(idx),R2S(GetCameraTargetPositionX())+"|"+R2S(GetCameraTargetPositionY())+"|"+I2S(IntegerTertiaryOp(LoadFogModifierHandle(udg_NzLedger,-23180,2)!=null,1,0)))
        call LCLog("frame",I2S(idx)+"_stand")
    endif
elseif t==80 then
    call AtlasChat("-leavewatch")
    call SetUnitPosition(c,NzRegionX(7),NzRegionY(7))
    call LCTestCamera(5,4)
    call LCLog("denied",I2S(IntegerTertiaryOp(LoadTimerHandle(udg_NzLedger,-23180,1)==null,1,0)))
elseif t<609 then
    set idx=(t-81)/3
    set phase=ModuloInteger(t-81,3)
    set r=4+ModuloInteger(idx,2)
    set i=ModuloInteger(idx/2,44)+1
    set b=-23100-r
    if phase==0 then
        call DCRemoteOrder("-send "+I2S(i)+" "+I2S(r+1)+VaultChoice(idx>=88," levy"," aid"))
    elseif phase==1 then
        set line=I2S(r)+"|"+I2S(LoadInteger(udg_NzLedger,DCKey(r),1))+"|"+I2S(LoadInteger(udg_NzLedger,b,21))+"|"+I2S(LCCheck(b,3,false))+"|"+LoadStr(udg_NzLedger,b,23)
        call LCLog("case"+I2S(idx),line)
        if r==4 then
            set j=0
            loop
                exitwhen j==4
                set b=-23410-j
                set line=I2S(LoadInteger(udg_NzLedger,b,22))+"|"+I2S(LoadInteger(udg_NzLedger,b,21))+"|"+I2S(LCCheck(b,2,true))+"|"+LoadStr(udg_NzLedger,b,23)
                call LCLog("clan"+I2S(idx)+"v"+I2S(j),line)
                set j=j+1
            endloop
        endif
    else
        call DCRemoteOrder("-recall "+I2S(i))
        set bad=LoadInteger(udg_NzLedger,b,22)+LoadInteger(udg_NzLedger,DCKey(r),1)
        if r==4 then
            set j=0
            loop
                exitwhen j==4
                set bad=bad+LoadInteger(udg_NzLedger,-23410-j,22)
                set j=j+1
            endloop
        endif
        call LCLog("return"+I2S(idx),I2S(bad))
    endif
elseif t==609 then
    call DCRemoteOrder("-send 29 5 aid")
    call DCRemoteOrder("-send 36 6 aid")
elseif t>=2000 then
    if t==2110 or t==2220 or t==2330 then
        set idx=0
        loop
            exitwhen idx==6
            if idx<2 then
                set b=-23104-idx
                set off=3
            else
                set b=-23410-(idx-2)
                set off=2
            endif
            set j=0
            set line=""
            loop
                exitwhen j==off
                set p=LoadUnitHandle(udg_NzLedger,b,j)
                set k=LoadInteger(udg_NzLedger,b,40+j)
                set x=GetUnitX(p)-LoadReal(udg_NzLedger,b,10+k)
                set y=GetUnitY(p)-LoadReal(udg_NzLedger,b,14+k)
                set line=line+I2S(R2I(SquareRoot(x*x+y*y)))+"|"
                set j=j+1
            endloop
            call LCLog("walking"+I2S(idx)+"v"+I2S((t-2110)/110),line)
            if idx<2 then
                set j=0
                set line=""
                loop
                    exitwhen j==3
                    set p=LoadUnitHandle(udg_NzLedger,b,j)
                    set k=LoadInteger(udg_NzLedger,b-500,2000+j)
                    set line=line+I2S(k)+","+I2S(R2I(GetUnitX(p)))+","+I2S(R2I(GetUnitY(p)))+","+I2S(GetUnitCurrentOrder(p))+"|"
                    set j=j+1
                endloop
                call LCLog("positions"+I2S(idx)+"v"+I2S((t-2110)/110),line)
            endif
            set idx=idx+1
        endloop
        call DCRemoteOrder("-recall "+I2S(LoadInteger(udg_NzLedger,DCKey(4),1)))
        call DCRemoteOrder("-recall "+I2S(LoadInteger(udg_NzLedger,DCKey(5),1)))
        if t==2110 then
            call DCRemoteOrder("-send 2 5 aid")
            call DCRemoteOrder("-send 1 6 aid")
        elseif t==2220 then
            call DCRemoteOrder("-send 10 5 levy")
            call DCRemoteOrder("-send 6 6 levy")
        else
            call LCLog("done","176 dispatches complete")
            call PauseTimer(GetExpiredTimer())
        endif
    endif
elseif t>610 then
    if (LoadInteger(udg_NzLedger,-23104,25)>0 and LoadInteger(udg_NzLedger,-23105,25)>0) or t>1700 then
        set r=4
        loop
            exitwhen r>5
            set k=DCKey(r)
            set b=-23100-r
            call LCLog("earned"+I2S(r),I2S(LoadInteger(udg_NzLedger,b,25))+"|"+I2S(LoadInteger(udg_NzLedger,k,2))+"|"+LoadStr(udg_NzLedger,k,15))
            set p=LoadUnitHandle(udg_NzLedger,k,0)
            call SetUnitPosition(c,GetUnitX(p)+80.,GetUnitY(p))
            call SetWidgetLife(c,.4*BlzGetUnitMaxHP(c))
            call SetUnitState(c,UNIT_STATE_MANA,10.)
            call SaveInteger(udg_NzLedger,-11001,3,r)
            call DCBoard(7168)
            call DialogDisplay(Player(5),LoadDialogHandle(udg_NzLedger,0,30),false)
            call DCBoard(7135)
            call LCLog("board"+I2S(r),I2S(LoadInteger(udg_NzLedger,-23180,3)))
            call DCBoard(7167)
            call LCLog("service"+I2S(r),R2S(GetWidgetLife(c)/BlzGetUnitMaxHP(c))+"|"+R2S(GetUnitState(c,UNIT_STATE_MANA)/GetUnitState(c,UNIT_STATE_MAX_MANA))+"|"+R2S(LoadReal(udg_NzLedger,GetHandleId(c),9))+"|"+I2S(IntegerTertiaryOp(LoadReal(udg_NzLedger,b,27)>NzClock(),1,0)))
            call DCRemoteOrder("-recall "+I2S(LoadInteger(udg_NzLedger,k,1)))
            call LCLog("cameraend"+I2S(r),I2S(IntegerTertiaryOp(LoadTimerHandle(udg_NzLedger,-23180,1)==null and LoadFogModifierHandle(udg_NzLedger,-23180,2)==null,1,0)))
            set r=r+1
        endloop
        call SaveInteger(udg_NzLedger,54,31,9)
        call SaveInteger(udg_NzLedger,55,31,7)
        call DCReaction(4,2,29,false)
        call LCLog("fishtrade",I2S(LoadInteger(udg_NzLedger,54,31))+"|"+I2S(LoadInteger(udg_NzLedger,55,31)))
        call DCReaction(5,2,36,true)
        call DCRemoteOrder("-send 29 5 aid")
        call LCLog("embargo",I2S(LoadInteger(udg_NzLedger,-23104,21))+"|"+I2S(LoadInteger(udg_NzLedger,-23411,21))+"|"+I2S(LoadInteger(udg_NzLedger,-23105,25)))
        call DCRemoteOrder("-recall 29")
        call SaveInteger(udg_NzLedger,54,31,5)
        call SaveInteger(udg_NzLedger,55,31,9)
        call DCReaction(5,2,36,false)
        call DCRemoteOrder("-send 29 5 aid")
        call LCLog("warrant",I2S(LoadInteger(udg_NzLedger,55,31))+"|"+I2S(LoadInteger(udg_NzLedger,54,31))+"|"+I2S(LoadInteger(udg_NzLedger,-23104,21)))
        call DCRemoteOrder("-recall 29")
        call SaveInteger(udg_NzLedger,DCKey(4),2,3)
        call SaveInteger(udg_NzLedger,DCKey(5),2,3)
        call SaveReal(udg_NzLedger,DCKey(4),30,NzClock()+120.)
        call SaveReal(udg_NzLedger,DCKey(5),30,NzClock()+120.)
        call DCRemoteOrder("-send 29 5 aid")
        call DCRemoteOrder("-send 36 6 aid")
        call SaveInteger(udg_NzLedger,-23498,0,2000)
    endif
endif
set c=null
set p=null'''
init=r'''call FogEnable(false)
call FogMaskEnable(false)
call ClearSelection()
call SuspendTimeOfDay(true)
call SetFloatGameState(GAME_STATE_TIME_OF_DAY,12.)
call SetGameSpeed(MAP_SPEED_FASTEST)
call LCLog("boot","Lake and court")
call TimerStart(CreateTimer(),.27,true,function LCTrial)'''
defs=log+watch+fn('LCTrial',run)+fn('LCStart',init);s=src.replace('function main takes',defs+'function main takes').replace('    call RunInitializationTriggers(  )','    call RunInitializationTriggers(  )\n    call TimerStart(CreateTimer(),5.,false,function LCStart)')
jp=work/(tag+'.j');jp.write_bytes(enc(s));compilej(jp);qa=root/('NewWorldQA-'+tag+'.w3x');shutil.copyfile(candidate,qa);h=opened(qa,False);assert add(h,str(jp),b'war3map.j',0x80000200,2,2);cl(h)

