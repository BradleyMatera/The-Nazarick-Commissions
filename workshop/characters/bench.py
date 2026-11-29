from packstudio import *
tag=sys.argv[1]
seq=[('N000','Albedo'),('hsor','Warcraft sorceress'),('tU09','Gazef'),('hcth','Warcraft captain'),('N001','Cocytus'),('nogr','Warcraft ogre'),('EM02','Narberal'),('Hjai','Warcraft Jaina')]
src=(C/'showcase.py').read_text();s=(out/'war3map.j').read_text(encoding='utf8')
log=jf('BenchLog','string k,string v',r'''call PreloadGenClear()
call PreloadGenStart()
call Preload(v)
call PreloadGenEnd("NazarickTests\\TAG_"+k+".txt")'''.replace('TAG',tag))
fn=jf('BenchRun','nothing',r'''local integer t=LoadInteger(udg_NzLedger,-13400,0)
local integer pg=t/18
local integer p=ModuloInteger(t,18)
local integer j=0
local unit u
local real x
local real y=-12200.
local real cx=17300.
call SaveInteger(udg_NzLedger,-13400,0,t+1)
if t==0 then
    INIT
    call FogEnable(false)
    call FogMaskEnable(false)
    call SetFloatGameState(GAME_STATE_TIME_OF_DAY,13.)
    call SuspendTimeOfDay(true)
    call ClearTextMessages()
    call BenchLog("boot","Visual comparison entered")
endif
if pg>=2 then
    call BenchLog("done","2 comparison groups")
    call PauseTimer(GetExpiredTimer())
    return
endif
call SetCameraField(CAMERA_FIELD_ROTATION,90.,0.)
call SetCameraField(CAMERA_FIELD_ANGLE_OF_ATTACK,337.,0.)
call SetCameraField(CAMERA_FIELD_TARGET_DISTANCE,660.,0.)
call SetCameraField(CAMERA_FIELD_ZOFFSET,48.,0.)
call SetCameraPosition(cx,y)
loop
    exitwhen j>=4
    set x=cx+(I2R(j)-1.5)*135.
    set u=LoadUnitHandle(udg_NzLedger,-13402,j)
    if p==0 then
        if u!=null then
            call RemoveUnit(u)
        endif
        set u=CreateUnit(Player(PLAYER_NEUTRAL_PASSIVE),LoadInteger(udg_NzLedger,-13401,pg*4+j),x,y,268.)
        call SaveUnitHandle(udg_NzLedger,-13402,j,u)
        call SetUnitPathing(u,false)
        call SetUnitInvulnerable(u,true)
    endif
    call SetUnitX(u,x)
    call SetUnitY(u,y)
    call BlzSetUnitFacingEx(u,263.+5*j)
    if p==7 then
        call SetUnitAnimation(u,"attack")
    endif
    set j=j+1
endloop
if p==3 then
    call BenchLog("frame",I2S(pg)+"_stand")
elseif p==8 then
    call BenchLog("frame",I2S(pg)+"_cast")
endif
set u=null'''.replace('INIT','\n'.join("call SaveInteger(udg_NzLedger,-13401,"+str(n)+",'"+r+"')" for n,(r,_) in enumerate(seq))))
s=s.replace('function main takes',log+fn+'function main takes').replace('    call RunInitializationTriggers(  )','    call RunInitializationTriggers(  )\n    call TimerStart(CreateTimer(),.48,true,function BenchRun)')
p=S/'bench.j';p.write_bytes(enc(s));compilej(p);qa=root/('NewWorldQA-'+tag+'.w3x');packstudio(qa);h=opened(qa,False);assert add(h,str(p),b'war3map.j',0x80000200,2,2);assert cl(h)

