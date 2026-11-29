from pathlib import Path
p=Path(__file__).resolve().parent.parent/'exp_squads.py';s=p.read_text();a=s.index('if squad>6 then');b=s.index('if phase==0 then',a)
s=s[:a]+'''if squad>6 then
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
        call SQLog("done","Mixed patrols completed; shared finisher "+I2S(LoadInteger(udg_NzLedger,-9800,9)))
        call PauseTimer(GetExpiredTimer())
    endif
    return
endif
'''+s[b:];p.write_text(s)
