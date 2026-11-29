from exp_build import *
import sys
tag=sys.argv[1]
s=(out/'war3map.j').read_text()
groups=[[19,21,25,38],[20,22,23,24],[26,29,30,31],[28,32,33,42],[34,35,36,37],[27,39,40,43],[41,44]]
assert sorted(i for g in groups for i in g)==list(range(19,45))
seed='\n'.join(f'call SaveInteger(udg_NzLedger,{-9820-n},{j},{i})' for n,g in enumerate(groups) for j,i in enumerate(g))
fn=jf('SQSeed','nothing',seed)
fn+=jf('SQLog','string key, string msg',r'''call PreloadGenClear()
call PreloadGenStart()
call Preload(msg)
call PreloadGenEnd("NazarickTests\\TAG_"+key+".txt")'''.replace('TAG',tag))
fn+=jf('SQSpy','unit c, unit target, integer id, real x, real y',r'''local integer i=EntMember(c)
local unit enemy=LoadUnitHandle(udg_NzLedger,-9800,1)
if i>0 and LoadBoolean(udg_NzLedger,-9060,i) then
    call SaveInteger(udg_NzLedger,-9810,i,LoadInteger(udg_NzLedger,-9810,i)+1)
    if enemy!=null and (target==enemy or (target==null and IsUnitInRangeXY(enemy,x,y,190.))) then
        call SaveInteger(udg_NzLedger,-9800,7,LoadInteger(udg_NzLedger,-9800,7)+1)
    endif
    if target!=null and IsUnitAlly(target,Player(5)) and GetWidgetLife(target)<.7*BlzGetUnitMaxHP(target) then
        call SaveInteger(udg_NzLedger,-9800,8,LoadInteger(udg_NzLedger,-9800,8)+1)
    endif
endif''')
fn+=jf('SQRun','nothing',r'''local integer t=LoadInteger(udg_NzLedger,-9800,0)
local integer squad=t/14
local integer phase=ModuloInteger(t,14)
local integer j=0
local integer i=0
local integer n=0
local integer hits=0
local unit king=gg_unit_U000_0163
local unit u=null
local unit foe=LoadUnitHandle(udg_NzLedger,-9800,1)
local unit patient=LoadUnitHandle(udg_NzLedger,-9800,2)
local real x=GetUnitX(king)
local real y=GetUnitY(king)
local string details=""
call SaveInteger(udg_NzLedger,-9800,0,t+1)
if t==0 then
    call SQSeed()
    call DepthTravel(2)
    call SQLog("boot","Seven mixed patrols")
endif
if squad>6 then
    if t==98 then
        call EntCompany(false)
        call NzRecall(40,false)
        set u=LoadUnitHandle(udg_NzLedger,4,40)
        call CourtEquip(u,11)
        set patient=CreateUnit(Player(5),'hmpr',GetUnitX(u)+95.,GetUnitY(u)+70.,180.)
        call BlzSetUnitMaxMana(patient,2500)
        call SetUnitState(patient,UNIT_STATE_MANA,2500.)
        call SaveUnitHandle(udg_NzLedger,-9800,2,patient)
        call SaveInteger(udg_NzLedger,-9800,11,LoadInteger(udg_NzLedger,-9810,40))
    elseif t==102 then
        call SaveBoolean(udg_NzLedger,-9800,12,LoadInteger(udg_NzLedger,-9810,40)==LoadInteger(udg_NzLedger,-9800,11))
        call SetUnitState(patient,UNIT_STATE_MANA,40.)
    elseif t==108 then
        call SQLog("mana","full reserves held "+I2S(IntegerTertiaryOp(LoadBoolean(udg_NzLedger,-9800,12),1,0))+" | restored to "+R2S(GetUnitState(patient,UNIT_STATE_MANA)))
        call EntCompany(false)
        set u=LoadUnitHandle(udg_NzLedger,-9603,1)
        call SetUnitPosition(patient,GetUnitX(u)+90.,GetUnitY(u)+50.)
        call BlzSetUnitMaxHP(patient,5000)
        call SetWidgetLife(patient,1000.)
        call SaveBoolean(udg_NzLedger,-9649,3,true)
        call SaveBoolean(udg_NzLedger,-9649,4,true)
        call SaveInteger(udg_NzLedger,52,31,5)
        call MarchBenefits()
        call SQLog("benefits","shelter health "+R2S(GetWidgetLife(patient))+" | route stores "+I2S(LoadInteger(udg_NzLedger,52,31)))
        call RemoveUnit(patient)
    elseif t==109 then
        call NzRecall(26,false)
        set u=LoadUnitHandle(udg_NzLedger,4,26)
        call CourtEquip(u,0)
        call BlzStartUnitAbilityCooldown(u,'Rv2U',18.)
        set foe=CreateUnit(Player(PLAYER_NEUTRAL_AGGRESSIVE),'hkni',GetUnitX(u)+220.,GetUnitY(u)+75.,180.)
        call BlzSetUnitMaxHP(foe,1900000)
        call SetWidgetLife(foe,1900000.)
        call PauseUnit(foe,true)
        call SaveUnitHandle(udg_NzLedger,-9800,1,foe)
        call SaveInteger(udg_NzLedger,-9800,16,LoadInteger(udg_NzLedger,-9800,9))
    elseif t==112 then
        call NzRecall(29,false)
        set u=LoadUnitHandle(udg_NzLedger,4,29)
        call CourtEquip(u,0)
        call BlzStartUnitAbilityCooldown(u,'Rv35',16.)
        call IssueTargetOrder(king,"attack",foe)
    elseif t==119 then
        call SQLog("relay","Fenn to partner "+I2S(LoadInteger(udg_NzLedger,-9800,9)-LoadInteger(udg_NzLedger,-9800,16))+" | remaining HP "+R2S(GetWidgetLife(foe)))
        call EntCompany(false)
        call RemoveUnit(foe)
        set u=LoadUnitHandle(udg_NzLedger,-9604,0)
        call SetUnitPosition(king,GetUnitX(u),GetUnitY(u))
        call NzRecall(25,false)
        call NzRecall(43,false)
        call SaveBoolean(udg_NzLedger,-9649,4,false)
        call MarchStart(4)
    elseif t>=120 then
        if LoadBoolean(udg_NzLedger,-9649,4) or t>=210 then
            call SQLog("trail","finished "+I2S(IntegerTertiaryOp(LoadBoolean(udg_NzLedger,-9649,4),1,0))+" | pair "+I2S(IntegerTertiaryOp(LoadBoolean(udg_NzLedger,-9604,9),1,0))+" | stage "+I2S(LoadInteger(udg_NzLedger,-9604,4)))
            call SQLog("done","Mixed patrols completed; shared finisher "+I2S(LoadInteger(udg_NzLedger,-9800,9)))
            call PauseTimer(GetExpiredTimer())
        else
            set i=LoadInteger(udg_NzLedger,-9604,4)
            if i>0 and (i!=LoadInteger(udg_NzLedger,-9800,20) or ModuloInteger(t,5)==0) then
                call SaveInteger(udg_NzLedger,-9800,20,i)
                set u=LoadUnitHandle(udg_NzLedger,-9604,i)
                call IssuePointOrder(king,"move",GetUnitX(u),GetUnitY(u))
            endif
        endif
    endif
    return
endif
if phase==0 then
    call EntCompany(false)
    call SaveInteger(udg_NzLedger,-9800,7,0)
    call SaveInteger(udg_NzLedger,-9800,8,0)
    loop
        set i=LoadInteger(udg_NzLedger,-9820-squad,j)
        exitwhen i==0
        call NzRecall(i,false)
        set u=LoadUnitHandle(udg_NzLedger,4,i)
        call CourtEquip(u,0)
        set j=j+1
    endloop
    call IssuePointOrder(king,"move",DepthX(2)-440.+ModuloInteger(squad+1,2)*580.,28044.)
elseif phase==3 then
    set foe=CreateUnit(Player(PLAYER_NEUTRAL_AGGRESSIVE),'hkni',x+280.,y+60.,180.)
    call BlzSetUnitMaxHP(foe,1800000)
    call SetWidgetLife(foe,1800000.)
    call UnitAddType(foe,UNIT_TYPE_SUMMONED)
    call PauseUnit(foe,true)
    call SaveUnitHandle(udg_NzLedger,-9800,1,foe)
    set u=CreateUnit(Player(PLAYER_NEUTRAL_AGGRESSIVE),'hkni',x-320.,y-70.,180.)
    call BlzSetUnitMaxHP(u,1800000)
    call SetWidgetLife(u,1800000.)
    call PauseUnit(u,true)
    call SaveUnitHandle(udg_NzLedger,-9800,3,u)
    set patient=CreateUnit(Player(5),'hfoo',x+80.,y+90.,180.)
    call BlzSetUnitMaxHP(patient,60000)
    call SetWidgetLife(patient,800.)
    call SaveUnitHandle(udg_NzLedger,-9800,2,patient)
    call IssueTargetOrder(king,"attack",foe)
elseif phase==6 or phase==9 then
    if GetWidgetLife(foe)>.405 then
        call IssueTargetOrder(king,"attack",foe)
    endif
elseif phase==13 then
    loop
        set i=LoadInteger(udg_NzLedger,-9820-squad,j)
        exitwhen i==0
        set u=LoadUnitHandle(udg_NzLedger,4,i)
        set n=LoadInteger(udg_NzLedger,-9810,i)
        if n>0 and LoadBoolean(udg_NzLedger,-9060,i) and IsUnitInRange(u,king,1500.) then
            set hits=hits+1
        endif
        set details=details+" "+I2S(i)+"="+I2S(n)
        set j=j+1
    endloop
    call SQLog("patrol"+I2S(squad+1),I2S(hits)+"/"+I2S(j)+" still escorting and cast; "+details+" | focused casts "+I2S(LoadInteger(udg_NzLedger,-9800,7))+" | patient health "+R2S(GetWidgetLife(patient))+" | distressed ally casts "+I2S(LoadInteger(udg_NzLedger,-9800,8)))
    call EntCompany(false)
    call RemoveUnit(foe)
    call RemoveUnit(patient)
    call RemoveUnit(LoadUnitHandle(udg_NzLedger,-9800,3))
    call RemoveSavedHandle(udg_NzLedger,-9800,1)
    set j=0
    loop
        set i=LoadInteger(udg_NzLedger,-9820-squad,j)
        exitwhen i==0
        call SetUnitPosition(LoadUnitHandle(udg_NzLedger,4,i),DepthX(5),28044.)
        set j=j+1
    endloop
endif''')
s=replace(s,'function EntResolveSpell takes',fn+'function EntResolveSpell takes')
s=replace(s,'        call CompanyCast(c,u,id,x,y)','        call SQSpy(c,u,id,x,y)\n        call CompanyCast(c,u,id,x,y)')
s=changefn(s,'MarchSpend','    if c==scout or MarchLinked(c) then','    if scout!=null and scout!=c and LoadReal(udg_NzLedger,k,-9581)>NzClock() then\n        call SaveInteger(udg_NzLedger,-9800,9,1+LoadInteger(udg_NzLedger,-9800,9))\n    endif\n    if c==scout or MarchLinked(c) then')
s=replace(s,'    call RunInitializationTriggers(  )','    call RunInitializationTriggers(  )\n    call TimerStart(CreateTimer(),1.15,true,function SQRun)')
p=out/'squads.j';p.write_bytes(enc(s));compilej(p);m=root/f'NewWorldQA-{tag}.w3x';shutil.copyfile(arc,m);h=opened(m,False);assert add(h,str(p),b'war3map.j',0x80000200,2,2);assert cl(h)
