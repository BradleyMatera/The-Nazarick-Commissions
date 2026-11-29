from house_archive import *
tag='HouseholdService';s=(H/(tag+'.j')).read_text(encoding='utf8')
a=s.index('function MarchSpend takes');p=s.index('    call RemoveSavedReal',a)
s=s[:p]+'''    if scout!=null and scout!=c and LoadReal(udg_NzLedger,k,-9581)>NzClock() and LoadBoolean(udg_NzLedger,-21910,9) then
        call SaveBoolean(udg_NzLedger,-21910,6,true)
    endif
'''+s[p:]
a=s.index('        call CompanyCast(c,u,id,x,y)',s.index('function EntResolveSpell takes'))
s=s[:a]+'''        if LoadBoolean(udg_NzLedger,-21910,9) then
            call SaveStr(udg_NzLedger,-21910,8,LoadStr(udg_NzLedger,-21910,8)+" "+GetUnitName(c)+"/"+GetObjectName(id))
        endif
'''+s[a:]
f=jf('ServiceScene','nothing',r'''local integer tick=LoadInteger(udg_NzLedger,-21910,0)
local unit u=LoadUnitHandle(udg_NzLedger,-21910,1)
local unit foe=LoadUnitHandle(udg_NzLedger,-21910,2)
local unit king=gg_unit_U000_0163
local unit scout=LoadUnitHandle(udg_NzLedger,4,26)
local unit fighter=LoadUnitHandle(udg_NzLedger,4,29)
local unit medic=LoadUnitHandle(udg_NzLedger,4,33)
local real x=16600.
local real y=-12000.
call SaveInteger(udg_NzLedger,-21910,0,tick+1)
if tick==0 then
    set u=CreateUnit(Player(5),'E005',x,y,261.)
    call SaveUnitHandle(udg_NzLedger,-21910,1,u)
    call SetUnitPathing(u,false)
    call ClearSelection()
    call ClearTextMessages()
    call SetUnitAnimationByIndex(u,0)
    call SetCameraField(CAMERA_FIELD_ROTATION,90.,0.)
    call SetCameraField(CAMERA_FIELD_ANGLE_OF_ATTACK,338.,0.)
    call SetCameraField(CAMERA_FIELD_TARGET_DISTANCE,550.,0.)
    call SetCameraField(CAMERA_FIELD_ZOFFSET,61.,0.)
    call SetCameraPosition(x,y)
elseif tick==3 then
    call HouseEvidence("frame","92_stand")
elseif tick==4 then
    call IssuePointOrder(u,"move",x+180.,y)
elseif tick==8 then
    call HouseEvidence("maid",I2S(GetUnitTypeId(u))+" / "+R2S(GetUnitX(u)-x))
    call IssueImmediateOrder(u,"stop")
    call BlzSetUnitFacingEx(u,320.)
    call SetUnitAnimationByIndex(u,2)
elseif tick==9 then
    call HouseEvidence("frame","92_cast")
elseif tick==12 then
    call RemoveUnit(u)
    call EntCompany(false)
    call SetUnitX(king,x)
    call SetUnitY(king,y)
    call SetWidgetLife(king,BlzGetUnitMaxHP(king))
    call SetUnitState(king,UNIT_STATE_MANA,BlzGetUnitMaxMana(king))
    call NzRecall(26,false)
    set scout=LoadUnitHandle(udg_NzLedger,4,26)
    call CourtEquip(scout,0)
    call SetUnitPathing(scout,false)
    call SetUnitX(scout,x+100.)
    call SetUnitY(scout,y+20.)
    call SetWidgetLife(scout,BlzGetUnitMaxHP(scout))
    set foe=CreateUnit(Player(PLAYER_NEUTRAL_AGGRESSIVE),'hkni',x+245.,y+10.,175.)
    call PauseUnit(foe,true)
    call BlzSetUnitMaxHP(foe,1600000)
    call SetWidgetLife(foe,1600000.)
    call SaveUnitHandle(udg_NzLedger,-21910,2,foe)
    call SaveBoolean(udg_NzLedger,-21910,9,true)
    call EntThink(26)
elseif tick==17 then
    call NzRecall(29,false)
    call NzRecall(33,false)
    set fighter=LoadUnitHandle(udg_NzLedger,4,29)
    set medic=LoadUnitHandle(udg_NzLedger,4,33)
    call CourtEquip(fighter,0)
    call CourtEquip(medic,0)
    call SetUnitPathing(fighter,false)
    call SetUnitPathing(medic,false)
    call SetUnitX(fighter,x+150.)
    call SetUnitY(fighter,y+10.)
    call SetUnitX(medic,x+70.)
    call SetUnitY(medic,y-30.)
    call SetWidgetLife(fighter,.15*BlzGetUnitMaxHP(fighter))
    call SaveReal(udg_NzLedger,-21910,4,GetWidgetLife(fighter))
    call EntThink(29)
    call EntThink(33)
elseif tick==60 then
    call HouseEvidence("team",I2S(IntegerTertiaryOp(LoadBoolean(udg_NzLedger,-21910,6),1,0))+" / "+I2S(IntegerTertiaryOp(GetWidgetLife(fighter)>LoadReal(udg_NzLedger,-21910,4)+100.,1,0))+" / "+R2S(1600000.-GetWidgetLife(foe)))
    call HouseEvidence("actions",LoadStr(udg_NzLedger,-21910,8))
    call HouseEvidence("done","1 individually exercised")
    call PauseTimer(GetExpiredTimer())
endif
set u=null
set foe=null
set king=null
set scout=null
set medic=null
set fighter=null''')
s=s.replace('function HouseCheck takes',f+'function HouseCheck takes').replace('    call HouseEvidence("done",I2S(n)+" individually exercised")','    call RemoveUnit(u)\n    call RemoveUnit(v)\n    call TimerStart(CreateTimer(),.32,true,function ServiceScene)')
p=H/'serviceproof.j';p.write_bytes(enc(s));compilej(p);h=opened(root/('NewWorldQA-'+tag+'.w3x'),False)
try:assert add(h,str(p),b'war3map.j',0x80000200,2,2)
finally:cl(h)

