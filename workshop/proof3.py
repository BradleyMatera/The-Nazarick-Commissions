from grimoire3 import *
import sys
tag=sys.argv[1];s=(out/'war3map.j').read_text(encoding='utf8')
am={r[1]:{v[0]:v[4] for v in r[2]} for r in parse((out/'war3map.w3a').read_bytes(),True)[1]}
def f(name,vals,rett):return jf(name,'integer i','\n'.join(('if' if k==0 else 'elseif')+f' i=={k} then\n    return {v}' for k,v in enumerate(vals))+'\nendif\nreturn '+('""' if rett=='string' else '0'),rett)
qa=f('AuditOrder',[q(am[raw]['Ncl6']) for raw in raws],'string')+f('AuditShape',[am[raw]['Ncl2'] for raw in raws],'integer')+jf('AuditLog','string name, string line',r'''call PreloadGenClear()
call PreloadGenStart()
call Preload(line)
call PreloadGenEnd("NazarickTests\\TAG_"+name+".txt")'''.replace('TAG',tag))
qa+=jf('AuditWorld','nothing',r'''local integer t=LoadInteger(udg_NzLedger,-900,0)+1
local integer j
local integer i=0
local integer id
local integer tier
local integer gold
local integer ok=0
local unit c=gg_unit_U000_0163
local unit u
local unit v
local string errors=LoadStr(udg_NzLedger,-900,1)
local real x
local real y
call SaveInteger(udg_NzLedger,-900,0,t)
if t==1 then
    call AuditLog("boot","Final map reached live simulation.")
elseif t==4 then
    loop
        exitwhen i>=15
        call NzGate(c,NzRegionX(i),NzRegionY(i),false)
        if not IsUnitInRangeXY(c,NzRegionX(i),NzRegionY(i),500) then
            set errors=errors+" gate"+I2S(i)
        endif
        set i=i+1
    endloop
    call NzGate(c,NzRegionX(0),NzRegionY(0),false)
    call WorldCouncil(902)
    call NzGate(c,NzRegionX(1),NzRegionY(1),false)
    call WorldCouncil(903)
    call WorldCouncil(904)
    call WorldIndustry(1,0)
    if LoadUnitHandle(udg_NzLedger,51,70)==null then
        set errors=errors+" garrison"
    endif
    call NzOpinion(1,-35)
    call WorldCouncil(905)
    set gold=GetPlayerState(Player(5),PLAYER_STATE_RESOURCE_GOLD)
    call WorldCouncil(906)
    if GetPlayerState(Player(5),PLAYER_STATE_RESOURCE_GOLD)!=gold+360 or LoadInteger(udg_NzLedger,56,0)<10 then
        set errors=errors+" levy"
    endif
    call NzOpinion(1,100)
    if LoadBoolean(udg_NzLedger,51,33) then
        set errors=errors+" revocation"
    endif
    call NzGate(c,NzRegionX(7),NzRegionY(7),false)
    set i=0
    loop
        exitwhen i>=13
        set u=LoadUnitHandle(udg_NzLedger,667,i)
        if GetUnitTypeId(u)==0 or LoadInteger(udg_NzLedger,GetHandleId(u),668)!=i+1 then
            set errors=errors+" landmark"+I2S(i)
        endif
        set i=i+1
    endloop
    call SetUnitPosition(c,PlaceX(3)+180.,PlaceY(3))
    call PlaceVisit(3,true)
    set u=LoadUnitHandle(udg_NzLedger,667,203)
    set gold=GetPlayerState(Player(5),PLAYER_STATE_RESOURCE_GOLD)
    call UnitDamageTarget(c,u,1000000.,true,false,ATTACK_TYPE_CHAOS,DAMAGE_TYPE_UNIVERSAL,null)
    if GetPlayerState(Player(5),PLAYER_STATE_RESOURCE_GOLD)<gold+450 then
        set errors=errors+" guild-bounty"
    endif
    call SetUnitPosition(c,PlaceX(5)+160.,PlaceY(5))
    set tier=LoadInteger(udg_NzLedger,54,31)
    call PlaceVisit(5,true)
    if LoadInteger(udg_NzLedger,54,31)!=tier+4 then
        set errors=errors+" fisheries"
    endif
    call NzGate(c,NzRegionX(7),NzRegionY(7),false)
    call AuditLog("geography","Fifteen gates; grain shipment; economic research unlocked a guard; levy; alarm and charter revocation. Missed: "+errors)
elseif t>=6 and t<18 then
    set j=t-6
    if ModuloInteger(j,4)==0 then
        call NzPage(10+j/4)
    endif
    set id=NzRaw(40+j)
    set x=GetUnitX(c)+310.
    set y=GetUnitY(c)-150.
    call SetUnitFacing(c,0)
    call UnitResetCooldown(c)
    call IssueImmediateOrder(c,"stop")
    if AuditShape(j)==0 then
        call IssueImmediateOrder(c,AuditOrder(j))
    elseif AuditShape(j)==2 then
        call IssuePointOrder(c,AuditOrder(j),x,y)
    else
        set u=CreateUnit(Player(PLAYER_NEUTRAL_AGGRESSIVE),'uske',x,y,180)
        call BlzSetUnitMaxHP(u,100000)
        call SetWidgetLife(u,100000)
        if j==5 then
            call SaveUnitHandle(udg_NzLedger,-900,3,u)
        endif
        call IssueTargetOrder(c,AuditOrder(j),u)
    endif
elseif t==19 then
    loop
        exitwhen i>=12
        if LoadBoolean(udg_NzLedger,-901,NzRaw(40+i)) then
            set ok=ok+1
        else
            set errors=errors+" spell"+I2S(i)
        endif
        set i=i+1
    endloop
    if GetOwningPlayer(LoadUnitHandle(udg_NzLedger,-900,3))!=Player(5) then
        set errors=errors+" domination"
    endif
    call AuditLog("magic",I2S(ok)+"/12 new Ainz spells dispatched. Missed: "+errors)
    call NzGate(c,NzRegionX(0)-800.,NzRegionY(0)+600.,false)
    call NzRecall(6,false)
    call NzRecall(1,false)
    set u=LoadUnitHandle(udg_NzLedger,4,6)
    set v=LoadUnitHandle(udg_NzLedger,4,1)
    call SetUnitPosition(u,GetUnitX(c)-190,GetUnitY(c))
    call SetUnitPosition(v,GetUnitX(c)+200,GetUnitY(c))
    call SetUnitFacing(c,258)
    call SetUnitFacing(u,258)
    call SetUnitFacing(v,258)
    call SelectUnitForPlayerSingle(c,Player(5))
    call SetCameraField(CAMERA_FIELD_TARGET_DISTANCE,980,1.)
    call PanCameraToTimed(GetUnitX(c),GetUnitY(c),.5)
    call ClearTextMessages()
elseif t==23 then
    set u=LoadUnitHandle(udg_NzLedger,4,6)
    call CourtEquip(u,0)
    set id=LoadInteger(udg_NzLedger,GetUnitTypeId(u),1)
    call IssueImmediateOrder(u,"roar")
elseif t==25 then
    set u=LoadUnitHandle(udg_NzLedger,4,6)
    set id=LoadInteger(udg_NzLedger,GetUnitTypeId(u),1)
    call CourtEquip(u,6)
    if BlzGetUnitAbilityCooldownRemaining(u,LoadInteger(udg_NzLedger,GetUnitTypeId(u),25))<1 then
        set errors=errors+" folio recovery"
    endif
    call AuditLog("final","Economy, additional spells, per-unit recovery. Missed: "+errors)
    call PauseTimer(GetExpiredTimer())
endif
call SaveStr(udg_NzLedger,-900,1,errors)
set c=null
set u=null
set v=null''')
s=s.replace('function main takes',qa+'\nfunction main takes').replace('    call RunInitializationTriggers(  )','    call RunInitializationTriggers(  )\n    call TimerStart(CreateTimer(),1.6,true,function AuditWorld)').replace('    if id=='+repr('AX00')+' then\n        call NzQueue','    call SaveBoolean(udg_NzLedger,-901,id,true)\n    if id=='+repr('AX00')+' then\n        call NzQueue')
p=root/'court/audit.j';p.write_bytes(enc(s));subprocess.run([r'F:\Games\Battle.net\Warcraft III\_retail_\x86_64\JassHelper\pjass.exe','clean-common.j','clean-Blizzard.j',str(p)],check=True)
m=root/('NewWorldQA-'+tag+'.w3x');shutil.copyfile(root/'NewWorld.w3x',m);h=opened(m,False);assert add(h,str(p),b'war3map.j',0x80000200,2,2);assert cl(h)

