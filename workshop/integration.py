from mpq import *
import sys
tag=sys.argv[1]
script=Path('mod/war3map.j').read_text(encoding='utf8')
qa=r'''
function NzProof takes string key, boolean ok, string detail returns nothing
    call PreloadGenClear()
    call PreloadGenStart()
    if ok then
        call Preload("PASS "+detail)
    else
        call Preload("FAIL "+detail)
    endif
    call PreloadGenEnd("NazarickTests\\TAG_"+key+".txt")
endfunction
function NzCases takes nothing returns nothing
    local integer n=LoadInteger(udg_NzLedger,-110,0)
    local unit c=gg_unit_U000_0163
    local unit u=LoadUnitHandle(udg_NzLedger,-110,1)
    local unit a
    local unit v
    local integer j=0
    local integer count=0
    local group g
    local player enemy=Player(PLAYER_NEUTRAL_AGGRESSIVE)
    local real x=25500
    local real y=-10200
    if n==0 then
        call SetUnitPosition(c,x,y)
        call BlzSetUnitWeaponBooleanField(c,UNIT_WEAPON_BF_ATTACKS_ENABLED,0,false)
        call SetUnitInvulnerable(c,true)
        set u=CreateUnit(enemy,'hkni',x+280,y,180)
        call BlzSetUnitMaxHP(u,350000)
        call SetWidgetLife(u,350000)
        call SaveUnitHandle(udg_NzLedger,-110,1,u)
        call NzPage(3)
        call IssueImmediateOrder(c,"thunderclap")
    elseif n==1 then
        call NzProof("freeze",LoadReal(udg_NzLedger,GetHandleId(u),1)>NzClock(),"duration left "+R2S(LoadReal(udg_NzLedger,GetHandleId(u),1)-NzClock())+" spell expiry "+R2S(LoadReal(udg_NzLedger,5,'Az30'))+" dist "+R2S(GetUnitX(u)-GetUnitX(c)))
        call NzPage(0)
        call IssueTargetOrder(c,"doom",u)
    elseif n==2 then
        call NzProof("delayed",GetWidgetLife(u)>.405 and LoadBoolean(udg_NzLedger,GetHandleId(u),4),"HP "+R2S(GetWidgetLife(u))+" pending "+I2S(GetHandleId(u)))
    elseif n==5 then
        call NzProof("release",GetWidgetLife(u)<=.405,"HP after time resumed "+R2S(GetWidgetLife(u)))
        set u=CreateUnit(enemy,'ugho',x+220,y,180)
        call BlzSetUnitMaxHP(u,40000)
        call SetWidgetLife(u,40000)
        call SaveUnitHandle(udg_NzLedger,-110,1,u)
        call IssueImmediateOrder(c,"roar")
    elseif n==6 then
        call IssueTargetOrder(c,"acidbomb",u)
    elseif n==8 then
        call NzProof("eclipse_wait",GetWidgetLife(u)>.405 and GetWidgetLife(u)>39000,"death-immune target before countdown "+R2S(GetWidgetLife(u)))
    elseif n==16 then
        call NzProof("eclipse_end",GetWidgetLife(u)<=.405,"death-immune target after twelve seconds "+R2S(GetWidgetLife(u)))
        call NzPage(2)
        loop
            exitwhen j>=17
            call CreateUnit(enemy,'hfoo',x+260+j*10,y+220,180)
            set j=j+1
        endloop
        call IssuePointOrder(c,"blizzard",x+250,y+250)
    elseif n==18 then
        set g=CreateGroup()
        call GroupEnumUnitsInRange(g,x+250,y+250,1200,null)
        loop
            set v=FirstOfGroup(g)
            exitwhen v==null
            call GroupRemoveUnit(g,v)
            if GetUnitTypeId(v)=='nzD8' and GetOwningPlayer(v)==Player(5) then
                set count=count+1
            endif
        endloop
        call DestroyGroup(g)
        call NzProof("sacrifices",count>=3,"Dark Young after seventeen sacrifices "+I2S(count))
        call NzPage(1)
        call NzPage(2)
        call NzProof("cooldown",BlzGetUnitAbilityCooldownRemaining(c,'Az21')>0,"page switch retained "+R2S(BlzGetUnitAbilityCooldownRemaining(c,'Az21')))
        call NzRecall(15,false)
        set a=LoadUnitHandle(udg_NzLedger,4,15)
        call NzRecall(15,false)
        call NzProof("singleton",a==LoadUnitHandle(udg_NzLedger,4,15) and GetUnitTypeId(a)=='NZ01',"Victim recalled twice")
        call NzMuster()
        loop
            exitwhen j>=45
            if GetUnitTypeId(LoadUnitHandle(udg_NzLedger,4,j))!=0 then
                set count=count+1
            endif
            set j=j+1
        endloop
        call NzProof("roster",count>=48,"living roster plus Dark Young "+I2S(count))
        call NzGate(c,20300,-4900,true)
        call NzProof("travel",NzRegion(GetUnitX(c),GetUnitY(c))==3,"Ainz reached Katze Plains")
        call NzOpinion(3,80)
        call NzProof("alarm",NzMood(3)=="mobilized","regional state "+NzMood(3))
        call NzOpinion(3,-100)
        call NzProof("relief",NzMood(3)=="welcoming","regional state "+NzMood(3))
        call NzFrontierTick()
        set a=LoadUnitHandle(udg_NzLedger,80,0)
        set j=LoadInteger(udg_NzLedger,80,5)
        call SetUnitPosition(a,NzRegionX(5)+300,NzRegionY(5)+250)
        call NzRoute(0,3,5)
        call NzProof("trade",LoadInteger(udg_NzLedger,80,5)==j+1,"convoy counted at destination")
        call NzPage(6)
        call IssueImmediateOrder(c,"avatar")
    elseif n==20 then
        call NzProof("momon",BlzGetUnitSkin(c)=='NZMM' and LoadBoolean(udg_NzLedger,0,20),"armored skin and melee form")
    elseif n==34 then
        call NzProof("restored",BlzGetUnitSkin(c)=='U000' and not LoadBoolean(udg_NzLedger,0,20),"caster form restored")
        call NzProof("complete",true,"integration sequence completed")
        call PauseTimer(GetExpiredTimer())
    endif
    call SaveInteger(udg_NzLedger,-110,0,n+1)
    set c=null
    set u=null
    set v=null
    set a=null
    set g=null
endfunction
'''.replace('TAG',tag)
script=script.replace('function main takes',qa+'\nfunction main takes').replace('    call RunInitializationTriggers(  )','    call RunInitializationTriggers(  )\n    call TimerStart(CreateTimer(),1.5,true,function NzCases)')
test=root/('QA-'+tag+'.w3x');shutil.copyfile(root/'Sovereign.w3x',test);p=root/'integration.j';p.write_text(script,encoding='utf8');h=opened(test,False);assert add(h,str(p),b'war3map.j',0x80000200,2,2);cl(h)

