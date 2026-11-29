from pathlib import Path
r=Path(__file__).resolve().parent
p=r/'qa_scenario.j';s=p.read_text()
s=s.replace('call DepthTravel(2)','call SetGameSpeed(MAP_SPEED_FASTEST)\n    call DepthTravel(2)',1)
# Add a half-turn after deployment for each caster, away from the former trial's combatants.
s=s.replace('        call CourtEquip(u,0)','        call CourtEquip(u,0)\n        call SetUnitPosition(u,x+140.,y+80.)\n        call SetUnitFacing(u,30.)\n        call EntJoin(idx,true)')
s=s.replace('        call EntCompany(false)\n        if foe!=null','''        set u=LoadUnitHandle(udg_NzLedger,4,idx)
        call EXLog("trace"+I2S(idx),LoadStr(udg_NzLedger,-9782,idx)+" | active "+I2S(IntegerTertiaryOp(LoadBoolean(udg_NzLedger,-9060,idx),1,0))+" | member "+I2S(EntMember(u))+" | detached by "+I2S(LoadInteger(udg_NzLedger,-9783,idx))+" | order "+I2S(GetUnitCurrentOrder(u))+" | foe life "+R2S(GetWidgetLife(foe)))
        call EntCompany(false)
        call SetUnitPosition(u,DepthX(5),28044.)
        if foe!=null''')
s=s.replace('    call NzRecall(30,false)\n    call MarchStart(2)','    call NzRecall(30,false)\n    call NzRecall(29,false)\n    call MarchStart(2)').replace('    call NzRecall(35,false)\n    call MarchStart(3)','    call NzRecall(35,false)\n    call NzRecall(7,false)\n    call MarchStart(3)').replace('    call NzRecall(43,false)\n    call MarchStart(4)','    call NzRecall(43,false)\n    call NzRecall(25,false)\n    call MarchStart(4)')
s=s.replace('    call EXLog("done",','    call EXLog("pairs","Carne "+I2S(IntegerTertiaryOp(LoadBoolean(udg_NzLedger,-9601,9),1,0))+" | Lake "+I2S(IntegerTertiaryOp(LoadBoolean(udg_NzLedger,-9602,9),1,0))+" | Capital "+I2S(IntegerTertiaryOp(LoadBoolean(udg_NzLedger,-9603,9),1,0))+" | Forest "+I2S(IntegerTertiaryOp(LoadBoolean(udg_NzLedger,-9604,9),1,0)))\n    call EXLog("done",')
p.write_text(s)
p=r.parent/'exp_qa.py';s=p.read_text()
s=s.replace('42:[0,1,3]','42:[0,1,2,3]')
s=s.replace("p=out/'qa.j'",'''script=changefn(script,'EntOrders','        call EntJoin(i,false)','        call SaveInteger(udg_NzLedger,-9783,i,id)\\n        call EntJoin(i,false)')
script=changefn(script,'EntThink','    if not LoadBoolean','    call SaveStr(udg_NzLedger,-9782,i,"Skip life "+R2S(GetWidgetLife(c))+" | lock "+R2S(LoadReal(udg_NzLedger,-9061,i)-NzClock()))\\n    if not LoadBoolean')
script=changefn(script,'EntThink','    if ok then','    call SaveStr(udg_NzLedger,-9782,i,"score "+I2S(best)+" slot "+I2S(bestSlot)+" ok "+I2S(IntegerTertiaryOp(ok,1,0))+" target "+I2S(GetUnitTypeId(winner))+" health "+R2S(worst)+" visible "+I2S(hostiles))\\n    if ok then')
p=out/'qa.j' '''.replace("')\nscript","')\nscript").replace('\n        call EntJoin','\\n        call EntJoin').replace('\n    if not LoadBoolean','\\n    if not LoadBoolean').replace('\n    if ok then','\\n    if ok then').rstrip())
p.write_text(s)

