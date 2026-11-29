from vault_compile import *
tag=sys.argv[1];s=(L/'war3map.j').read_text();log=jf('TrialLog','string k,string v','call PreloadGenClear()\ncall PreloadGenStart()\ncall Preload(v)\ncall PreloadGenEnd("NazarickTests\\\\'+tag+'_"+k+".txt")')
f=jf('TrialRun','nothing',r'''local integer t=LoadInteger(udg_NzLedger,-19900,0)
local integer k
local integer j
local integer n
local unit c
local unit e
local unit u
local integer before
call SaveInteger(udg_NzLedger,-19900,0,t+1)
if t==0 then
    call TrialLog("boot","Sovereign Hall controls")
    call BlzFrameClick(VaultFrame(60))
elseif t==2 then
    call BlzFrameSetText(VaultFrame(51),"Albedo")
    call BlzFrameClick(VaultFrame(23))
elseif t==4 then
    call BlzFrameClick(VaultFrame(1))
elseif t==6 then
    call TrialLog("frame","0_stand")
    call TrialLog("input",BlzFrameGetText(VaultFrame(51))+" | "+I2S(VaultGet(81))+" | "+I2S(VaultGet(12)))
elseif t==14 then
    call BlzFrameClick(VaultFrame(24))
elseif t==16 then
    call TrialLog("orders",I2S(VaultGet(83)))
    call VaultSet(83,9401)
    call ExecuteFunc("VaultOrders")
    call VaultSet(83,9420)
    call ExecuteFunc("VaultOrders")
    call TrialLog("depart",I2S(IntegerTertiaryOp(not VaultInside(gg_unit_U000_0163),1,0)))
    call VaultEnter()
elseif t>=18 and t<33 then
    set j=t-17
    set k=VaultSpawn(1,j,0,1)
    set u=LoadUnitHandle(udg_NzLedger,-14502,1)
    if k==1 and IsUnitInRangeXY(u,NzRegionX(j-1),NzRegionY(j-1),900.) then
        call SaveInteger(udg_NzLedger,-19900,1,1+LoadInteger(udg_NzLedger,-19900,1))
    endif
    call VaultClear(true)
elseif t==34 then
    call TrialLog("regions",I2S(LoadInteger(udg_NzLedger,-19900,1))+"/15")
    set j=1
    loop
        exitwhen j>VaultGet(99) or LoadInteger(udg_NzLedger,-14600-j,0)=='tU03'
        set j=j+1
    endloop
    call VaultSpawn(j,0,0,1)
    set c=LoadUnitHandle(udg_NzLedger,-14502,1)
    call SetWidgetLife(c,20.)
    set k=LoadInteger(udg_NzLedger,GetHandleId(c),-12000)
    set before=LoadInteger(udg_NzLedger,-12103,50)
    call TownResolve(k,0,c,c)
    call TrialLog("clone",I2S(k)+" hp "+I2S(R2I(GetWidgetLife(c)))+" original unchanged "+I2S(IntegerTertiaryOp(LoadInteger(udg_NzLedger,-12103,50)==before,1,0)))
    call VaultClear(false)
elseif t>=36 and t<52 then
    set k=VaultSpawn(VaultGet(99)-5,0,2,6)
    call SaveInteger(udg_NzLedger,-19900,2,LoadInteger(udg_NzLedger,-19900,2)+k)
elseif t==52 then
    call TrialLog("limit",I2S(LoadInteger(udg_NzLedger,-19900,2))+" then "+I2S(VaultSpawn(2,0,0,1)))
    call VaultClear(false)
    call TrialLog("reset",I2S(VaultFindSlot()))
elseif t==53 then
    call VaultReturn()
    call TrialLog("done","Field orders and regional projection completed")
    call PauseTimer(GetExpiredTimer())
endif
set u=null
set c=null
set e=null''')
s=s.replace('function main takes',log+f+jf('TrialStart','nothing','call TimerStart(CreateTimer(),.34,true,function TrialRun)')+'function main takes');s=s.replace('    call RunInitializationTriggers(  )','    call RunInitializationTriggers(  )\n    call TimerStart(CreateTimer(),3.,false,function TrialStart)')
p=L/'runtime-check.j';p.write_bytes(enc(s));compilej(p);qa=root/('NewWorldQA-'+tag+'.w3x');shutil.copyfile(L/'workspace.tmp',qa);h=opened(qa,False);assert add(h,str(p),b'war3map.j',0x80000200,2,2);assert cl(h)

