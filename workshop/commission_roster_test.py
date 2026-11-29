from charter_build import *
from company_design import spellid
import sys
tag=sys.argv[1]
s=(out/'war3map.j').read_text()
keys='\n'.join(f"call SaveInteger(udg_NzLedger,-11807,{i},'{spellid(i-1,0)}')" for i,m in enumerate(members,1))
fn=jf('RosterLog','string key, string msg',r'''call PreloadGenClear()
call PreloadGenStart()
call Preload(msg)
call PreloadGenEnd("NazarickTests\\commandE_"+key+".txt")''')
fn+=jf('RosterRun','nothing',r'''local integer t=LoadInteger(udg_NzLedger,-11800,0)+1
local integer i
local integer r
local integer k
local integer num
local integer j=0
local unit king=gg_unit_U000_0163
local unit u
local boolean levy
local boolean follow
local string msg
call SaveInteger(udg_NzLedger,-11800,0,t)
if t==1 then
    KEYS
    call RosterLog("boot","Roster field-duty test")
    call NzPage(0)
endif
if t<=47 then
    if t>3 then
        set i=t-3
        set r=ModuloInteger(i-1,15)
        set k=DCKey(r)
        set u=LoadUnitHandle(udg_NzLedger,4,i)
        set msg=LoadStr(udg_NzLedger,k,15)
        set follow=LoadInteger(udg_NzLedger,k,1)==i and LoadInteger(udg_NzLedger,-11000,i)==r+1 and GetUnitTypeId(u)==NzUnitId(i) and HaveSavedString(udg_NzLedger,k,15)
        call DCRemoteOrder("-recall "+I2S(i))
        set follow=follow and LoadUnitHandle(udg_NzLedger,4,i)==u and IsUnitInRange(u,king,850.) and LoadBoolean(udg_NzLedger,-9060,i) and LoadInteger(udg_NzLedger,k,1)==0 and LoadInteger(udg_NzLedger,-11000,i)==0
        if follow then
            call SaveInteger(udg_NzLedger,-11800,1,LoadInteger(udg_NzLedger,-11800,1)+1)
        endif
        call RosterLog("officer"+I2S(i),NzName(i)+" return "+I2S(IntegerTertiaryOp(follow,1,0))+"; first skill level "+I2S(GetUnitAbilityLevel(u,LoadInteger(udg_NzLedger,-11807,i)))+"; "+msg)
    endif
    if t<=44 then
        set i=t
        set r=ModuloInteger(i-1,15)
        set k=DCKey(r)
        set levy=ModuloInteger(t,2)==0
        // Fixture starts each district on its post-chapter duty with supplies available.
        call SaveInteger(udg_NzLedger,k,2,3)
        call RemoveSavedString(udg_NzLedger,k,15)
        call SaveInteger(udg_NzLedger,50+r,31,30)
        call SaveReal(udg_NzLedger,k,30,0.)
        call DCSend(r,i,levy)
        call DCVisit(r)
    endif
    if t==2 then
        set u=CreateUnit(Player(PLAYER_NEUTRAL_AGGRESSIVE),'ugho',GetUnitX(king)+220.,GetUnitY(king),180.)
        call BlzSetUnitMaxHP(u,30000)
        call SetWidgetLife(u,30000.)
        call SaveUnitHandle(udg_NzLedger,-11800,3,u)
        call IssueTargetOrder(king,"acidbomb",u)
    elseif t==5 then
        call RosterLog("spell","Active Ainz spell cooldown "+R2S(LoadReal(udg_NzLedger,5,'Az00')-NzClock())+"; target HP "+R2S(GetWidgetLife(LoadUnitHandle(udg_NzLedger,-11800,3))))
    endif
elseif t==48 then
    call RosterLog("complete",I2S(LoadInteger(udg_NzLedger,-11800,1))+"/44 deployed, performed duty and recalled to Ainz on same handle")
    call PauseTimer(GetExpiredTimer())
endif
set u=null
set king=null'''.replace('KEYS',keys))
fn=fn.replace('commandE_',tag+'_')
s=replace(s,'function main takes',fn+'function main takes')
s=replace(s,'    call RunInitializationTriggers(  )','    call RunInitializationTriggers(  )\n    call TimerStart(CreateTimer(),1.0,true,function RosterRun)')
p=out/'rosterqa.j';p.write_bytes(enc(s));compilej(p);target=root/f'NewWorldQA-{tag}.w3x';shutil.copyfile(archive,target);h=opened(target,False);assert add(h,str(p),b'war3map.j',0x80000200,2,2);assert cl(h)

