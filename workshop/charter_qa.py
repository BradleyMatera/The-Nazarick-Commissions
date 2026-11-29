from charter_build import *
import sys
tag=sys.argv[1]
s=(out/'war3map.j').read_text()
who=[10,11,2,12,4,3,7,1,6,19,16,8,9,14,13]
fn=jf('CMLog','string key, string msg',r'''call PreloadGenClear()
call PreloadGenStart()
call Preload(msg)
call PreloadGenEnd("NazarickTests\\TAG_"+key+".txt")'''.replace('TAG',tag))
fn+=jf('CMRun','nothing',r'''local integer t=LoadInteger(udg_NzLedger,-11700,0)+1
local integer r=0
local integer i=0
local integer k
local integer total=0
local integer active=0
local integer guards=0
local integer count=0
local integer n
local unit king=gg_unit_U000_0163
local unit u=null
local unit p=null
local real x
local real y
local string states=""
call SaveInteger(udg_NzLedger,-11700,0,t)
if t==1 then
    SEED
    call DCBoard(7000)
    call DCBoard(7010)
    call DCBoard(7040)
    call DCBoard(7080)
    call DCBoard(7160)
    call DialogDisplay(Player(5),LoadDialogHandle(udg_NzLedger,0,30),false)
    call CMLog("boot","Dispatch board started Carne with officer "+I2S(LoadInteger(udg_NzLedger,DCKey(0),1)))
elseif t>=2 and t<=15 then
    set r=t-1
    if r==8 or r==13 then
        call DCRemoteOrder("-send "+I2S(LoadInteger(udg_NzLedger,-11701,r))+" "+I2S(r+1)+" levy")
    else
        call DCRemoteOrder("-send "+I2S(LoadInteger(udg_NzLedger,-11701,r))+" "+I2S(r+1)+" aid")
    endif
    call CMLog("start"+I2S(r),"commission "+I2S(LoadInteger(udg_NzLedger,DCKey(r),1))+" | leader HP "+R2S(GetWidgetLife(LoadUnitHandle(udg_NzLedger,4,LoadInteger(udg_NzLedger,-11701,r)))))
    if t==4 then
        call NzRecall(12,false)
        call CMLog("recall","Katze cleared "+I2S(LoadInteger(udg_NzLedger,DCKey(3),1))+" | companion within reach "+I2S(IntegerTertiaryOp(IsUnitInRange(king,LoadUnitHandle(udg_NzLedger,4,12),850.),1,0)))
        call DCSend(3,12,false)
        call DCSend(5,12,false)
    endif
elseif t==16 then
    call NzMuster()
    call EntCompany(true)
    call DepthTravel(2)
    call SaveReal(udg_NzLedger,-11700,2,GetUnitX(king))
    call SaveReal(udg_NzLedger,-11700,3,GetUnitY(king))
    call IssuePointOrder(king,"move",GetUnitX(king)+520.,GetUnitY(king)+65.)
    loop
        exitwhen r>=15
        set i=LoadInteger(udg_NzLedger,-11701,r)
        if LoadInteger(udg_NzLedger,-11000,i)==r+1 and not LoadBoolean(udg_NzLedger,-9060,i) then
            set active=active+1
        endif
        set r=r+1
    endloop
    call CMLog("ownership",I2S(active)+"/15 remote officers after group recall, local escort and floor gate")
elseif t==22 then
    call CMLog("ainz","Distance moved on another floor "+R2S(SquareRoot((GetUnitX(king)-LoadReal(udg_NzLedger,-11700,2))*(GetUnitX(king)-LoadReal(udg_NzLedger,-11700,2))+(GetUnitY(king)-LoadReal(udg_NzLedger,-11700,3))*(GetUnitY(king)-LoadReal(udg_NzLedger,-11700,3)))))
endif
if t>16 and ModuloInteger(t,6)==0 then
    set r=0
    loop
        exitwhen r>=15
        set k=DCKey(r)
        set n=LoadInteger(udg_NzLedger,k,2)
        set total=total+n
        set states=states+" "+I2S(r)+":"+I2S(n)+"@"+I2S(LoadInteger(udg_NzLedger,k,1))+"/"+I2S(LoadInteger(udg_NzLedger,k,4))+"/"+I2S(LoadInteger(udg_NzLedger,k,5))
        if n>=3 then
            set count=count+1
        endif
        set r=r+1
    endloop
    call CMLog("progress",I2S(total)+" chapters | "+states)
    if total==45 or t>=360 then
        set r=0
        loop
            exitwhen r>=15
            set k=DCKey(r)
            set i=LoadInteger(udg_NzLedger,-11701,r)
            call CMLog("district"+I2S(r),I2S(LoadInteger(udg_NzLedger,k,2))+"/3 | "+NzRegionName(r)+" | "+EnvTerms(r)+" | reserves "+I2S(DCReserves(r))+" | "+LoadStr(udg_NzLedger,k,15))
            if LoadInteger(udg_NzLedger,-11000,i)==0 and LoadBoolean(udg_NzLedger,-9060,i) then
                set guards=guards+1
            else
                call CMLog("missing"+I2S(i),"Region "+I2S(r)+" range "+I2S(IntegerTertiaryOp(IsUnitInRange(king,LoadUnitHandle(udg_NzLedger,4,i),1200.),1,0))+" health "+R2S(GetWidgetLife(LoadUnitHandle(udg_NzLedger,4,i)))+" active "+I2S(LoadInteger(udg_NzLedger,-11000,i)))
            endif
            set r=r+1
        endloop
        set n=DCReserves(0)
        set u=LoadUnitHandle(udg_NzLedger,DCKey(0),100)
        call DCRally(0)
        call DCRally(0)
        call CMLog("rally","Before "+I2S(n)+" after "+I2S(DCReserves(0))+" same soldier reached Ainz "+I2S(IntegerTertiaryOp(IsUnitInRange(u,king,600.),1,0)))
        call DCWarrant(0,false)
        call DCWarrant(1,true)
        call DCWarrant(2,true)
        set n=DCReserves(3)
        call DCWarrant(2,true)
        call CMLog("councils","Three decisions "+I2S(LoadInteger(udg_NzLedger,-11500,0))+"/"+I2S(LoadInteger(udg_NzLedger,-11500,1))+"/"+I2S(LoadInteger(udg_NzLedger,-11500,2))+" | repeated decision gained "+I2S(DCReserves(3)-n))
        call CMLog("arrivals",I2S(LoadInteger(udg_NzLedger,-11703,0))+" post-completion gate arrivals")
        call CMLog("done",I2S(total)+"/45 chapters, "+I2S(count)+"/15 chains, "+I2S(guards)+"/15 officers rejoined, field spells "+I2S(LoadInteger(udg_NzLedger,-11700,4)))
        call TimerStart(CreateTimer(),1.,true,function CMExtras)
        call PauseTimer(GetExpiredTimer())
    endif
endif'''.replace('SEED','\n'.join(f'call SaveInteger(udg_NzLedger,-11701,{r},{i})' for r,i in enumerate(who))))
pos=fn.index('function CMRun')
s=replace(s,'function DCKey takes',fn[:pos]+'function DCKey takes')
fn=(out/"extra_qa.j").read_text()+"\n"+fn[pos:]
s=changefn(s,'DCEnd','    call DCClear(r)','''    call CMLog("end"+I2S(r),"chapter "+I2S(LoadInteger(udg_NzLedger,k,2))+" | step "+I2S(LoadInteger(udg_NzLedger,k,4))+" | leader "+R2S(GetWidgetLife(c))+" | subject "+R2S(GetWidgetLife(LoadUnitHandle(udg_NzLedger,k,50)))+" | at "+R2S(GetUnitX(c))+","+R2S(GetUnitY(c))+" | goal "+R2S(GetUnitX(LoadUnitHandle(udg_NzLedger,k,51)))+","+R2S(GetUnitY(LoadUnitHandle(udg_NzLedger,k,51))))
    call DCClear(r)''')
s=changefn(s,'DCVisit','                call NzRecall(i,false)','''                call NzRecall(i,false)
                if IsUnitInRange(c,gg_unit_U000_0163,850.) and LoadBoolean(udg_NzLedger,-9060,i) then
                    call SaveInteger(udg_NzLedger,-11703,0,1+LoadInteger(udg_NzLedger,-11703,0))
                endif''')
s=replace(s,'function main takes',fn+'function main takes')
s=replace(s,'        call CompanyCast(c,u,id,x,y)','        if LoadInteger(udg_NzLedger,GetHandleId(c),-11190)>0 then\n            call SaveInteger(udg_NzLedger,-11700,4,1+LoadInteger(udg_NzLedger,-11700,4))\n        endif\n        call CompanyCast(c,u,id,x,y)')
s=replace(s,'    call RunInitializationTriggers(  )','    call RunInitializationTriggers(  )\n    call TimerStart(CreateTimer(),1.,true,function CMRun)')
p=out/'qa.j';p.write_bytes(enc(s));compilej(p);target=root/f'NewWorldQA-{tag}.w3x';shutil.copyfile(archive,target);h=opened(target,False);assert add(h,str(p),b'war3map.j',0x80000200,2,2);assert cl(h)
