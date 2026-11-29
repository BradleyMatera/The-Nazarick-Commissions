from house_archive import *
tag='HouseholdRoad';s=(H/'candidate.j').read_text(encoding='utf8')
s=s.replace('        call CompanyCast(c,u,id,x,y)','''        if c==LoadUnitHandle(udg_NzLedger,-21950,1) then
            call SaveInteger(udg_NzLedger,-21950,6,LoadInteger(udg_NzLedger,-21950,6)+1)
            call SaveStr(udg_NzLedger,-21950,7,LoadStr(udg_NzLedger,-21950,7)+" "+GetObjectName(id))
        endif
        call CompanyCast(c,u,id,x,y)''')
log=jf('RoadLog','string k, string v','call PreloadGenClear()\ncall PreloadGenStart()\ncall Preload(v)\ncall PreloadGenEnd("NazarickTests\\\\HouseholdRoad_"+k+".txt")')
body=r'''local integer tick=LoadInteger(udg_NzLedger,-21950,0)
local integer n=tick/18
local integer phase=ModuloInteger(tick,18)
local integer idx=LoadInteger(udg_NzLedger,-21951,n)
local unit king=gg_unit_U000_0163
local unit u=LoadUnitHandle(udg_NzLedger,-21950,1)
local unit foe=LoadUnitHandle(udg_NzLedger,-21950,2)
local real x=14400.+2600.*ModuloInteger(idx,4)
local real y=-14200.+3000.*ModuloInteger(idx/4,2)
local string detail=""
call SaveInteger(udg_NzLedger,-21950,0,tick+1)
if tick==0 then
    call SaveInteger(udg_NzLedger,-21951,0,23)
    call SaveInteger(udg_NzLedger,-21951,1,26)
    call SaveInteger(udg_NzLedger,-21951,2,29)
    call SaveInteger(udg_NzLedger,-21951,3,32)
    call SaveInteger(udg_NzLedger,-21951,4,38)
    call SaveInteger(udg_NzLedger,-21951,5,44)
    call RoadLog("boot","Six surface escort encounters")
    call SetGameSpeed(MAP_SPEED_FASTEST)
    call FogEnable(false)
    call FogMaskEnable(false)
    set idx=23
    set x=14400.+2600.*ModuloInteger(idx,4)
    set y=-14200.+3000.*ModuloInteger(idx/4,2)
endif
if n>5 then
    call RoadLog("complete","Tested 6 surface gates with the original officers")
    call PauseTimer(GetExpiredTimer())
    return
endif
if phase==0 then
    call EntCompany(false)
    call IssueImmediateOrder(king,"stop")
    call NzGate(king,x,y,false)
    call NzRecall(idx,false)
    set u=LoadUnitHandle(udg_NzLedger,4,idx)
    call CourtEquip(u,0)
    call SetWidgetLife(u,BlzGetUnitMaxHP(u))
    call SetUnitState(u,UNIT_STATE_MANA,BlzGetUnitMaxMana(u))
    call SetWidgetLife(king,BlzGetUnitMaxHP(king))
    call SetUnitState(king,UNIT_STATE_MANA,BlzGetUnitMaxMana(king))
    call SaveUnitHandle(udg_NzLedger,-21950,1,u)
    call SaveInteger(udg_NzLedger,-21950,6,0)
    call SaveStr(udg_NzLedger,-21950,7,"")
    call RemoveSavedReal(udg_NzLedger,-9066,0)
    call RemoveSavedReal(udg_NzLedger,-9066,1)
elseif phase==3 then
    set foe=CreateUnit(Player(PLAYER_NEUTRAL_AGGRESSIVE),'hkni',GetUnitX(u)+145.,GetUnitY(u)+45.,180.)
    call BlzSetUnitMaxHP(foe,1600000)
    call SetWidgetLife(foe,1600000.)
    call PauseUnit(foe,true)
    call SaveUnitHandle(udg_NzLedger,-21950,2,foe)
    call RoadLog("start"+I2S(idx),"gate "+R2S(GetUnitX(king)-x)+" / "+R2S(GetUnitY(king)-y)+" sep "+R2S(DistanceBetweenPoints(GetUnitLoc(u),GetUnitLoc(foe)))+" threat "+I2S(IntegerTertiaryOp(EntThreat(u,foe),1,0)))
elseif phase==17 then
    set detail=NzName(idx)+" / "+I2S(LoadInteger(udg_NzLedger,-21950,6))+" / "+LoadStr(udg_NzLedger,-21950,7)
    call RoadLog("result"+I2S(idx),detail)
    call RoadLog("end"+I2S(idx),"follow "+I2S(IntegerTertiaryOp(LoadBoolean(udg_NzLedger,-9060,idx),1,0))+" / threat "+I2S(IntegerTertiaryOp(EntThreat(u,foe),1,0))+" / enemy dist "+R2S(DistanceBetweenPoints(GetUnitLoc(u),GetUnitLoc(foe)))+" / king dist "+R2S(DistanceBetweenPoints(GetUnitLoc(u),GetUnitLoc(king)))+" / order "+I2S(GetUnitCurrentOrder(u)))
    call RemoveUnit(foe)
    call EntJoin(idx,false)
    call SetUnitPosition(u,DepthX(5),28044.)
endif
set u=null
set king=null
set foe=null'''
s=s.replace('function main takes',log+jf('RoadCheck','nothing',body)+'function main takes').replace('    call RunInitializationTriggers(  )','    call RunInitializationTriggers(  )\n    call TimerStart(CreateTimer(),.65,true,function RoadCheck)')
p=H/'roadtrial.j';p.write_bytes(enc(s));compilej(p);dest=root/'NewWorldQA-HouseholdRoad.w3x';shutil.copyfile(active,dest);h=opened(dest,False)
try:assert add(h,str(p),b'war3map.j',0x80000200,2,2)
finally:cl(h)

