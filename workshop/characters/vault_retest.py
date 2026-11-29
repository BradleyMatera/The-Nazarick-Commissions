from vault_compile import *
tag=sys.argv[1];s=(L/'war3map.j').read_text(encoding='utf8')
log=jf('SalReport','string k,string v','call PreloadGenClear()\ncall PreloadGenStart()\ncall Preload(v)\ncall PreloadGenEnd("NazarickTests\\\\'+tag+'_"+k+".txt")')
body=r'''local integer tick=LoadInteger(udg_NzLedger,-19800,0)
local integer k
local integer slot
local integer j
local unit u
local unit v
local real x
local real y
local integer idx
call SaveInteger(udg_NzLedger,-19800,0,tick+1)
if tick==0 then
    call SalReport("boot","Running real-map register, unit and geometry checks")
    call ClearTextMessages()
    call FogEnable(false)
    call FogMaskEnable(false)
    call SetFloatGameState(GAME_STATE_TIME_OF_DAY,12.)
    call SuspendTimeOfDay(true)
    call VaultEnter()
    call VaultOpen(0)
    call SalReport("enter",I2S(B2I(VaultInside(gg_unit_U000_0163)))+" names "+I2S(VaultGet(81))+" frames "+I2S(GetHandleId(VaultFrame(51))))
elseif tick==4 then
    call BlzFrameSetText(VaultFrame(51),"Albedo")
    call BlzFrameClick(VaultFrame(23))
    call VaultDraw()
    call SalReport("search",I2S(VaultGet(81)))
    call BlzFrameClick(VaultFrame(1))
    call VaultDraw()
elseif tick==12 then
    call SalReport("frame","0_stand")
    call SalReport("input",BlzFrameGetText(VaultFrame(51))+" selected "+I2S(VaultGet(12))+" found "+I2S(VaultGet(81)))
elseif tick==17 then
    call VaultSet(83,9360)
    call VaultMenuClick()
    set u=LoadUnitHandle(udg_NzLedger,4,1)
    call SalReport("fit",I2S(SalInt(BlzGetUnitSkin(u)=='sP01' and GetUnitTypeId(u)=='N000' and GetUnitAbilityLevel(u,'Rv00')>0)))
    call VaultSet(83,9362)
    call VaultMenuClick()
    call DialogDisplay(Player(5),LoadDialogHandle(udg_NzLedger,0,30),false)
    call SalReport("restore",I2S(SalInt(BlzGetUnitSkin(u)=='N000')))
elseif tick==25 then
    call VaultClose()
    call SetCameraField(CAMERA_FIELD_ROTATION,90.,0.)
    call SetCameraField(CAMERA_FIELD_ANGLE_OF_ATTACK,330.,0.)
    call SetCameraField(CAMERA_FIELD_TARGET_DISTANCE,1380.,0.)
    call SetCameraPosition(-27392.,-27392.)
elseif tick==31 then
    call SalReport("frame","1_stand")
elseif tick==42 then
    set u=CreateUnit(Player(5),'hfoo',-25000.,-25000.,0.)
    call SetUnitPosition(u,-27350.,-27300.)
    call SaveUnitHandle(udg_NzLedger,-19800,1,u)
elseif tick==46 then
    set u=LoadUnitHandle(udg_NzLedger,-19800,1)
    call SalReport("gate",I2S(B2I(not VaultInside(u))))
    call RemoveUnit(u)
    set k=VaultSpawn(VaultGet(99)+1,0,1,1)
    set u=LoadUnitHandle(udg_NzLedger,-14502,1)
    call UnitDamageTarget(gg_unit_U000_0163,u,200.,false,false,ATTACK_TYPE_CHAOS,DAMAGE_TYPE_UNIVERSAL,null)
    call SalReport("dummy",I2S(k)+" hits "+I2S(VaultGet(78))+" damage "+I2S(VaultGet(79)))
    call VaultClear(false)
elseif tick>=49 and tick<49+(VaultGet(99)+3)/4 then
    set j=0
    loop
    set idx=(tick-49)*4+j+1
    exitwhen idx>VaultGet(99) or j>3
    set k=VaultSpawn(idx,0,0,1)
    set u=LoadUnitHandle(udg_NzLedger,-14502,1)
    if k==1 and GetUnitTypeId(u)==LoadInteger(udg_NzLedger,-14600-idx,0) and VaultInside(u) then
        call SaveInteger(udg_NzLedger,-19800,2,LoadInteger(udg_NzLedger,-19800,2)+1)
    else
        call SalReport("spawn_fail_"+I2S(idx),I2S(GetUnitTypeId(u)))
    endif
    call VaultClear(false)
    set j=j+1
    endloop
elseif tick==49+(VaultGet(99)+3)/4 then
    call SalReport("catalog",I2S(LoadInteger(udg_NzLedger,-19800,2))+"/"+I2S(VaultGet(99)))
    set k=VaultSpawn(2,1,0,3)
    call VaultClear(false)
    set u=LoadUnitHandle(udg_NzLedger,-14502,1)
    call SalReport("world",I2S(k)+" Carne "+I2S(B2I(IsUnitInRangeXY(u,NzRegionX(0),NzRegionY(0),700.))))
    call VaultClear(true)
    call SalReport("recall",I2S(B2I(LoadUnitHandle(udg_NzLedger,-14502,1)==null)))
elseif tick>=51+(VaultGet(99)+3)/4 then
    set k=tick-51-(VaultGet(99)+3)/4
    set j=k/32
    set idx=ModuloInteger(k,32)
    if j>=6 then
        call VaultClear(false)
        call VaultReturn()
        call SalReport("done","6 model plates. Returned "+I2S(B2I(not VaultInside(gg_unit_U000_0163))))
        call PauseTimer(GetExpiredTimer())
        return
    endif
    set x=-27392.
    set y=-27360.
    if idx==0 then
        call VaultClear(false)
        call VaultSpawn(VaultGet(99)-3+2*ModuloInteger(j,2),0,0,1)
        call VaultSpawn(VaultGet(99)-2+2*ModuloInteger(j,2),0,0,1)
    endif
    set u=LoadUnitHandle(udg_NzLedger,-14502,1)
    set v=LoadUnitHandle(udg_NzLedger,-14502,2)
    call SetUnitX(u,x-80.)
    call SetUnitX(v,x+80.)
    call SetUnitY(u,y)
    call SetUnitY(v,y)
    call BlzSetUnitFacingEx(u,265.+IntegerTertiaryOp(j>=4,55,0))
    call BlzSetUnitFacingEx(v,265.+IntegerTertiaryOp(j>=4,55,0))
    call SetCameraField(CAMERA_FIELD_ROTATION,90.,0.)
    call SetCameraField(CAMERA_FIELD_ANGLE_OF_ATTACK,340.,0.)
    call SetCameraField(CAMERA_FIELD_TARGET_DISTANCE,480.,0.)
    call SetCameraField(CAMERA_FIELD_ZOFFSET,50.,0.)
    call SetCameraPosition(x,y)
    if idx==2 then
        if j>=2 and j<4 then
            call SetUnitAnimation(u,"walk")
            call SetUnitAnimation(v,"walk")
        else
            call SetUnitAnimation(u,"stand")
            call SetUnitAnimation(v,"stand")
        endif
    elseif idx==5 then
        call SalReport("frame",I2S(2+j)+"_stand")
    elseif idx==13 then
        call SetUnitAnimation(u,"attack")
        call SetUnitAnimation(v,"attack")
    elseif idx==16 then
        call SalReport("frame",I2S(2+j)+"_cast")
    endif
endif
set u=null
set v=null'''
s=s.replace('function main takes',log+jf('SalAudit','nothing',body.replace('B2I(','SalInt('))+'function main takes').replace('function SalReport takes',jf('SalInt','boolean val','if val then\n    return 1\nendif\nreturn 0','integer')+'function SalReport takes')
s=s.replace('    call RunInitializationTriggers(  )','    call RunInitializationTriggers(  )\n    call TimerStart(CreateTimer(),3.,false,function SalStart)').replace('function main takes',jf('SalStart','nothing','call TimerStart(CreateTimer(),.19,true,function SalAudit)')+'function main takes')
p=L/'qa.j';p.write_bytes(enc(s));compilej(p);qa=root/('NewWorldQA-'+tag+'.w3x');shutil.copyfile(L/'workspace.tmp',qa);h=opened(qa,False);assert add(h,str(p),b'war3map.j',0x80000200,2,2);assert cl(h)

