from pathlib import Path
p=Path(__file__).resolve().parent.parent/'exp_squads.py'
s=p.read_text()
old='''        call SQLog("done","Mixed patrols completed; shared finisher "+I2S(LoadInteger(udg_NzLedger,-9800,9)))
        call PauseTimer(GetExpiredTimer())'''
new='''        call RemoveUnit(patient)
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
        call BlzStartUnitAbilityCooldown(u,'REPLACE_TAG',16.)
        call IssueTargetOrder(king,"attack",foe)
    elseif t==119 then
        call SQLog("relay","Fenn to partner "+I2S(LoadInteger(udg_NzLedger,-9800,9)-LoadInteger(udg_NzLedger,-9800,16))+" | remaining HP "+R2S(GetWidgetLife(foe)))
        call SQLog("done","Mixed patrols completed; shared finisher "+I2S(LoadInteger(udg_NzLedger,-9800,9)))
        call PauseTimer(GetExpiredTimer())'''
from sys import path
path.insert(0,str(p.parent))
from exp_build import spellid
p.write_text(s.replace(old,new.replace('REPLACE_TAG',spellid(28,1))))

