from retinue_build import *
import sys
tag=sys.argv[1]
s=(destdir/'war3map.j').read_text(encoding='utf8')
fn=jf('ESLog','string kind, string msg',r'''call PreloadGenClear()
call PreloadGenStart()
call Preload(msg)
call PreloadGenEnd("NazarickTests\\TAG_"+kind+".txt")'''.replace('TAG',tag))
fn+=jf('ESRun','nothing',r'''local integer tick=LoadInteger(udg_NzLedger,-9400,0)+1
local integer j
local integer hits=0
local integer stores
local unit king=gg_unit_U000_0163
local unit c=LoadUnitHandle(udg_NzLedger,4,11)
local unit foe=LoadUnitHandle(udg_NzLedger,-9401,1)
local unit patient=LoadUnitHandle(udg_NzLedger,-9401,2)
local unit u
local unit speaker
local string miss=LoadStr(udg_NzLedger,-9400,9)
local real x
local real y
local integer idx=0
local integer phase=0
local real separation=0.
local unit lup=LoadUnitHandle(udg_NzLedger,4,10)
local string trace=""
call SaveInteger(udg_NzLedger,-9400,0,tick)
if tick>=6 and tick<=22 then
    set trace="N "+LoadStr(udg_NzLedger,-9411,11)+" #"+I2S(LoadInteger(udg_NzLedger,-9403,11))+" L "+LoadStr(udg_NzLedger,-9411,10)+" #"+I2S(LoadInteger(udg_NzLedger,-9403,10))+" pt "+R2S(GetWidgetLife(patient))
    call ESLog("t"+I2S(tick),trace)
endif
if tick==1 then
    call DepthTravel(3)
    call NzRecall(11,false)
    set foe=CreateUnit(Player(PLAYER_NEUTRAL_AGGRESSIVE),'hkni',GetUnitX(king)+290.,GetUnitY(king),180.)
    call BlzSetUnitMaxHP(foe,1300000)
    call SetWidgetLife(foe,1300000.)
    call BlzSetUnitWeaponBooleanField(foe,UNIT_WEAPON_BF_ATTACKS_ENABLED,0,false)
    call SaveUnitHandle(udg_NzLedger,-9401,1,foe)
    call ESLog("boot","Summoned Nabe and placed hostile")
elseif tick==6 then
    if not LoadBoolean(udg_NzLedger,-9402,'NARQ') or not LoadBoolean(udg_NzLedger,-9402,'NARR') or GetWidgetLife(foe)>=1295000. then
        set miss=miss+" mark/combo"
    endif
    call IssueImmediateOrder(c,"holdposition")
    call SaveInteger(udg_NzLedger,-9400,3,LoadInteger(udg_NzLedger,-9403,11))
elseif tick==9 then
    if LoadBoolean(udg_NzLedger,-9060,11) or LoadInteger(udg_NzLedger,-9400,3)!=LoadInteger(udg_NzLedger,-9403,11) then
        set miss=miss+" manual-hold"
    endif
    call RemoveUnit(foe)
    set foe=CreateUnit(Player(PLAYER_NEUTRAL_AGGRESSIVE),'hkni',GetUnitX(c)+230.,GetUnitY(c),180.)
    call BlzSetUnitMaxHP(foe,1500000)
    call SetWidgetLife(foe,1500000.)
    call PauseUnit(foe,true)
    call SaveUnitHandle(udg_NzLedger,-9401,1,foe)
    call CourtEquip(c,11)
    call IssueTargetOrder(c,"smart",king)
elseif tick==13 then
    if not LoadBoolean(udg_NzLedger,-9060,11) or not LoadBoolean(udg_NzLedger,-9402,'ADVQ') then
        set miss=miss+" right-click/advanced"
    endif
    call EntCompany(false)
    call RemoveUnit(foe)
    call NzRecall(10,false)
    set patient=CreateUnit(Player(5),'hfoo',GetUnitX(king)+80.,GetUnitY(king),180.)
    call BlzSetUnitMaxHP(patient,20000)
    call SetWidgetLife(patient,1300.)
    call SaveUnitHandle(udg_NzLedger,-9401,2,patient)
elseif tick==17 then
    if not LoadBoolean(udg_NzLedger,-9060,10) or GetWidgetLife(patient)<3400. or LoadInteger(udg_NzLedger,-9403,10)<1 then
        set miss=miss+" healer"
    endif
    call DepthTravel(6)
    call NzMuster()
    set j=0
    loop
        exitwhen j>=7
        set u=CreateUnit(Player(PLAYER_NEUTRAL_AGGRESSIVE),'hkni',GetUnitX(king)-650.+210.*j,GetUnitY(king)+560.,180.)
        call BlzSetUnitMaxHP(u,1000000)
        call SetWidgetLife(u,1000000.)
        call PauseUnit(u,true)
        set j=j+1
    endloop
    set foe=CreateUnit(Player(PLAYER_NEUTRAL_AGGRESSIVE),'hkni',GetUnitX(king)+390.,GetUnitY(king)+230.,180.)
    call BlzSetUnitMaxHP(foe,2000000)
    call SetWidgetLife(foe,2000000.)
    call BlzSetUnitWeaponBooleanField(foe,UNIT_WEAPON_BF_ATTACKS_ENABLED,0,false)
    call SaveUnitHandle(udg_NzLedger,-9401,1,foe)
    call ESLog("tactics","Opening combo, direct orders, advanced book, triage. Failures "+miss)
elseif tick==22 then
    set j=1
    loop
        exitwhen j>18
        if LoadInteger(udg_NzLedger,-9403,j)>0 then
            set hits=hits+1
        endif
        set j=j+1
    endloop
    if hits<13 then
        set miss=miss+" party casts "+I2S(hits)
    endif
    if GetWidgetLife(LoadUnitHandle(udg_NzLedger,4,15))<=.405 then
        set miss=miss+" victim"
    endif
    call ESLog("party","Casting core members "+I2S(hits)+"; failures "+miss)
    call EntCompany(false)
    call RemoveUnit(foe)
    call NzGate(king,NzRegionX(0),NzRegionY(0),false)
    call NzRecall(32,false)
    set speaker=EnvWitness(0,GetUnitX(king),GetUnitY(king))
    call EnvVisit()
    if EnvRoster(0,speaker)!=32 or not LoadBoolean(udg_NzLedger,-9250,32) then
        set miss=miss+" Carne identity"
    endif
    call NzAid()
    call SaveInteger(udg_NzLedger,0,582,15)
    call WorldCouncil(903)
    if EnvTerms(1)!="preferred traders" or EnvTerms(5)!="ordinary trade" then
        set miss=miss+" royal dispatch"
    endif
elseif tick==24 then
    call NzGate(king,NzRegionX(8),NzRegionY(8),false)
    call NzRecall(6,false)
    set speaker=EnvWitness(8,GetUnitX(king),GetUnitY(king))
    call EnvVisit()
    if EnvRoster(8,speaker)!=-6 or not LoadBoolean(udg_NzLedger,-9258,6) then
        set miss=miss+" Slane identity"
    endif
    call WorldCouncil(906)
    set u=LoadUnitHandle(udg_NzLedger,58,12)
    call SetUnitInvulnerable(u,false)
    call UnitDamageTarget(king,u,100000.,true,false,ATTACK_TYPE_CHAOS,DAMAGE_TYPE_UNIVERSAL,null)
elseif tick==26 then
    if EnvTerms(8)!="export restrictions" or LoadReal(udg_NzLedger,-9085,8)<=NzClock() then
        set miss=miss+" witnessed harm"
    endif
    set stores=LoadInteger(udg_NzLedger,58,31)
    call WorldCouncil(902)
    if LoadInteger(udg_NzLedger,58,31)!=stores or LoadInteger(udg_NzLedger,0,582)!=0 then
        set miss=miss+" embargo"
    endif
    call EnvEvent(king,GetUnitX(king)+3200.,GetUnitY(king),1)
    if LoadReal(udg_NzLedger,-9158,1)>NzClock() then
        set miss=miss+" unseen report"
    endif
    call ESLog("final","Escort tactics and 15-region council system. Failures "+miss)
    call EntCompany(false)
    call NzGate(king,NzRegionX(4),NzRegionY(4),false)
    call NzRecall(8,false)
    set speaker=EnvWitness(4,GetUnitX(king),GetUnitY(king))
    set u=LoadUnitHandle(udg_NzLedger,4,8)
    call BlzSetUnitSkin(u,NzUnitId(29))
    if EnvRoster(4,speaker)!=29 then
        set miss=miss+" visible disguise"
    endif
    call ShowUnit(u,false)
    if EnvRoster(4,speaker)==29 then
        set miss=miss+" hidden visitor"
    endif
    call ShowUnit(u,true)
    call BlzSetUnitSkin(u,GetUnitTypeId(u))
    call EntCompany(false)
    call DepthTravel(2)
    call NzRecall(4,false)
    set u=LoadUnitHandle(udg_NzLedger,4,4)
    call SetUnitPosition(u,GetUnitX(king)+1130.,GetUnitY(king))
    call EntJoin(4,true)
    call SaveReal(udg_NzLedger,-9401,4,SquareRoot((GetUnitX(u)-GetUnitX(king))*(GetUnitX(u)-GetUnitX(king))+(GetUnitY(u)-GetUnitY(king))*(GetUnitY(u)-GetUnitY(king))))
elseif tick==32 then
    set u=LoadUnitHandle(udg_NzLedger,4,4)
    set separation=SquareRoot((GetUnitX(u)-GetUnitX(king))*(GetUnitX(u)-GetUnitX(king))+(GetUnitY(u)-GetUnitY(king))*(GetUnitY(u)-GetUnitY(king)))
    if separation>LoadReal(udg_NzLedger,-9401,4)-100. then
        set miss=miss+" formation"
    endif
    call ESLog("formation",R2S(LoadReal(udg_NzLedger,-9401,4))+" to "+R2S(separation)+" gaps "+miss)
elseif tick>=33 then
    set idx=1+(tick-33)/4
    set phase=ModuloInteger(tick-33,4)
    if idx>18 then
        call ESLog("complete","Eighteen single-companion encounters and field tests. Gaps "+miss)
        call PauseTimer(GetExpiredTimer())
    elseif phase==0 then
        call EntCompany(false)
        call NzRecall(idx,false)
        set u=LoadUnitHandle(udg_NzLedger,4,idx)
        call CourtEquip(u,0)
        call SetWidgetLife(u,.5*BlzGetUnitMaxHP(u))
        call SaveInteger(udg_NzLedger,-9401,7,LoadInteger(udg_NzLedger,-9403,idx))
        set foe=CreateUnit(Player(PLAYER_NEUTRAL_AGGRESSIVE),'hkni',GetUnitX(u)+110.,GetUnitY(u)+85.,180.)
        call BlzSetUnitMaxHP(foe,2000000)
        call SetWidgetLife(foe,2000000.)
        call PauseUnit(foe,true)
        call SaveUnitHandle(udg_NzLedger,-9401,1,foe)
        set patient=CreateUnit(Player(5),'hfoo',GetUnitX(u)+70.,GetUnitY(u)+60.,180.)
        call BlzSetUnitMaxHP(patient,20000)
        call SetWidgetLife(patient,1200.)
        call SaveUnitHandle(udg_NzLedger,-9401,2,patient)
    elseif phase==3 then
        if LoadInteger(udg_NzLedger,-9401,7)==LoadInteger(udg_NzLedger,-9403,idx) then
            set miss=miss+" single "+I2S(idx)
        endif
        call ESLog("single"+I2S(idx),I2S(LoadInteger(udg_NzLedger,-9403,idx)-LoadInteger(udg_NzLedger,-9401,7))+" real casts; "+LoadStr(udg_NzLedger,-9411,idx))
        call RemoveUnit(foe)
        call RemoveUnit(patient)
    endif
endif
call SaveStr(udg_NzLedger,-9400,9,miss)
set king=null
set c=null
set foe=null
set patient=null
set u=null
set speaker=null''')
spy="""        call SaveInteger(udg_NzLedger,-9403,EntMember(c),1+LoadInteger(udg_NzLedger,-9403,EntMember(c)))
        if id=='%s' then
            call SaveBoolean(udg_NzLedger,-9402,'NARQ',true)
        elseif id=='%s' then
            call SaveBoolean(udg_NzLedger,-9402,'NARR',true)
        elseif id>='Rw00' and id<='RwZZ' and EntMember(c)==11 then
            call SaveBoolean(udg_NzLedger,-9402,'ADVQ',true)
        endif
"""%(spellid(10,0),spellid(10,3))
s=replace(s,'        call CompanyCast(c,u,id,x,y)',spy+'        call CompanyCast(c,u,id,x,y)')
s=replace(s,'    if not LoadBoolean(udg_NzLedger,-9060,i) or GetOwningPlayer','    call SaveStr(udg_NzLedger,-9411,i,"skip active "+I2S(IntegerTertiaryOp(LoadBoolean(udg_NzLedger,-9060,i),1,0))+" pause "+R2S(LoadReal(udg_NzLedger,-9061,i)-NzClock())+" hp "+R2S(GetWidgetLife(c))+" owner "+I2S(GetPlayerId(GetOwningPlayer(c))))\n    if not LoadBoolean(udg_NzLedger,-9060,i) or GetOwningPlayer')
s=replace(s,'    if best>0 then','    call SaveStr(udg_NzLedger,-9411,i,"best "+I2S(best)+" slot "+I2S(bestSlot)+" hp "+R2S(worst)+" foe "+I2S(GetUnitTypeId(foe))+" page "+I2S(page)+" range "+R2S(reach)+" mana "+R2S(GetUnitState(c,UNIT_STATE_MANA))+" ready2 "+I2S(IntegerTertiaryOp(EntReady(c,LoadInteger(udg_NzLedger,raw,page*4+2)),1,0)))\n    if best>0 then')
s=replace(s,'    if ok then\n        call SaveReal(udg_NzLedger,-9061','    call SaveStr(udg_NzLedger,-9411,i,LoadStr(udg_NzLedger,-9411,i)+" ok "+I2S(IntegerTertiaryOp(ok,1,0)))\n    if ok then\n        call SaveReal(udg_NzLedger,-9061')
s=replace(s,'function main takes',fn+'function main takes');s=replace(s,'    call RunInitializationTriggers(  )','    call RunInitializationTriggers(  )\n    call TimerStart(CreateTimer(),1.65,true,function ESRun)')
p=destdir/'qa.j';p.write_bytes(enc(s));compilej(p);m=root/f'NewWorldQA-{tag}.w3x';shutil.copyfile(archive,m);h=opened(m,False);assert add(h,str(p),b'war3map.j',0x80000200,2,2);assert cl(h)

