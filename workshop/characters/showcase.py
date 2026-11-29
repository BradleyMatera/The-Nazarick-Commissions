from build import *
tag=sys.argv[1] if len(sys.argv)>1 else 'figuresA'
raws='\n'.join("call SaveInteger(udg_NzLedger,-13200,"+str(j)+",'"+v['raw']+"')" for j,v in enumerate(rows))
labels='\n'.join('call SaveStr(udg_NzLedger,-13201,'+str(j)+','+q(v['name'])+')' for j,v in enumerate(rows))
fx='\n'.join('call SaveStr(udg_NzLedger,-13202,'+str(j)+','+q('Cast\\'+v['raw']+'V')+')' for j,v in enumerate(rows))
log=jf('FigureLog','string key,string msg',r'''call PreloadGenClear()
call PreloadGenStart()
call Preload(msg)
call PreloadGenEnd("NazarickTests\\TAG_"+key+".txt")'''.replace('TAG',tag))
show=jf('FigureShow','nothing',r'''local integer t=LoadInteger(udg_NzLedger,-13204,0)
local integer pg=t/20
local integer tick=ModuloInteger(t,20)
local integer j=0
local integer idx
local integer raw
local integer slot
local integer frame
local unit u
local unit a
local effect light
local real x
local real y=-12200.
local real cx=17300.
local texttag lab
if t==0 then
    RAWS
    LABELS
    PATHS
    call SetTimeOfDay(13.)
    call SuspendTimeOfDay(true)
    call FogEnable(false)
    call FogMaskEnable(false)
    call EnableOcclusion(false)
    call ClearTextMessages()
    call FigureLog("boot","Loaded character art test")
endif
call SaveInteger(udg_NzLedger,-13204,0,t+1)
if pg>=27 then
    call FigureLog("done","108 models, 27 groups")
    call PauseTimer(GetExpiredTimer())
    return
endif
call SetCameraField(CAMERA_FIELD_ROTATION,90.,0.)
call SetCameraField(CAMERA_FIELD_ANGLE_OF_ATTACK,337.,0.)
call SetCameraField(CAMERA_FIELD_TARGET_DISTANCE,660.,0.)
call SetCameraField(CAMERA_FIELD_ZOFFSET,45.,0.)
call SetCameraPosition(cx,y)
loop
    exitwhen j>=4
    set idx=pg*4+j
    set raw=LoadInteger(udg_NzLedger,-13200,idx)
    set x=cx+(I2R(j)-1.5)*125.
    set u=LoadUnitHandle(udg_NzLedger,-13203,j)
    if tick==0 then
        if u!=null then
            call ShowUnit(u,false)
        endif
        if idx<44 then
            set u=LoadUnitHandle(udg_NzLedger,4,idx+1)
            if u==null then
                call NzRecall(idx+1,true)
                set u=LoadUnitHandle(udg_NzLedger,4,idx+1)
            endif
            call SaveBoolean(udg_NzLedger,-9060,idx+1,false)
        elseif idx<104 then
            set u=LoadUnitHandle(udg_NzLedger,-12000,idx-43)
        else
            set u=CreateUnit(Player(5),raw,x,y,268.)
        endif
        if GetWidgetLife(u)<=.405 and IsUnitType(u,UNIT_TYPE_HERO) then
            call ReviveHero(u,x,y,false)
        endif
        if u==null or GetWidgetLife(u)<=.405 then
            call FigureLog("absent"+I2S(idx),"Absent actor")
        endif
        call SaveUnitHandle(udg_NzLedger,-13203,j,u)
        call ShowUnit(u,true)
        call SetUnitInvulnerable(u,true)
        call SetUnitPathing(u,false)
        call IssueImmediateOrder(u,"stop")
        call SetUnitMoveSpeed(u,0.)
        call SetUnitAnimationByIndex(u,0)
        if j==0 then
            call ClearSelection()
            // Skip selection; selecting a live resident opens their real service dialogue.
        endif
    endif
    call SetUnitX(u,x)
    call SetUnitY(u,y)
    call BlzSetUnitFacingEx(u,264.+6.*j)
    if tick>=7 and tick<=14 then
        set slot=tick-7
        if idx>=44 then
            set slot=ModuloInteger(slot,2)
        endif
        set frame=17+slot
        if slot>=2 then
            set frame=8+slot
        endif
        call SetUnitAnimationByIndex(u,frame)
        if idx<104 then
            set light=AddSpecialEffect(LoadStr(udg_NzLedger,-13202,idx)+I2S(slot)+".mdx",x+22.,y-26.)
            call BlzSetSpecialEffectScale(light,.83)
            call DestroyEffect(light)
        endif
    endif
    set j=j+1
endloop
if tick==2 then
    call FigureLog("frame",I2S(pg)+"_stand")
elseif tick==9 then
    call FigureLog("frame",I2S(pg)+"_cast")
endif
set u=null
set light=null'''.replace('RAWS',raws).replace('LABELS',labels).replace('PATHS',fx).replace('call SetTimeOfDay(13.)','call SetFloatGameState(GAME_STATE_TIME_OF_DAY,13.)'))
s=(out/'war3map.j').read_text(encoding='utf8');s=s.replace('function main takes',log+show+'function main takes').replace('    call RunInitializationTriggers(  )','    call RunInitializationTriggers(  )\n    call TimerStart(CreateTimer(),.31,true,function FigureShow)')
p=C/'showcase.j';p.write_bytes(enc(s));compilej(p);qa=root/('NewWorldQA-'+tag+'.w3x');shutil.copyfile(target,qa);h=opened(qa,False);assert add(h,str(p),b'war3map.j',0x80000200,2,2);assert cl(h)

