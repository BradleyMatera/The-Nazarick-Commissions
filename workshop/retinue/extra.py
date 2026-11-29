from pathlib import Path
p=Path(__file__).resolve().parent.parent/'retinue_qa.py'
s=p.read_text()
s=s.replace('local unit lup=','local integer idx=0\nlocal integer phase=0\nlocal real separation=0.\nlocal unit lup=')
a='''    call PauseTimer(GetExpiredTimer())
endif
call SaveStr'''
b='''    call EntCompany(false)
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
call SaveStr'''
assert a in s;p.write_text(s.replace(a,b))
p=p.parent/'retinue'/'councils.j';s=p.read_text().replace('return u!=null and witness!=null and GetOwningPlayer','return u!=null and witness!=null and not IsUnitHidden(u) and GetOwningPlayer');p.write_text(s)

