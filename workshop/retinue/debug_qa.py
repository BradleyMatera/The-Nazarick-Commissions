from pathlib import Path
p=Path('retinue_qa.py')
s=p.read_text()
s=s.replace('call SaveInteger(udg_NzLedger,-9400,0,tick)', '''local unit lup=LoadUnitHandle(udg_NzLedger,4,10)
local string trace=""
call SaveInteger(udg_NzLedger,-9400,0,tick)
if tick>=6 and tick<=22 then
    set trace="N "+LoadStr(udg_NzLedger,-9411,11)+" #"+I2S(LoadInteger(udg_NzLedger,-9403,11))+" L "+LoadStr(udg_NzLedger,-9411,10)+" #"+I2S(LoadInteger(udg_NzLedger,-9403,10))+" pt "+R2S(GetWidgetLife(patient))
    call ESLog("t"+I2S(tick),trace)
endif''')
s=s.replace('s=replace(s,\'function main takes\'', '''s=replace(s,'    if not LoadBoolean(udg_NzLedger,-9060,i) or GetOwningPlayer','    call SaveStr(udg_NzLedger,-9411,i,"skip active "+I2S(IntegerTertiaryOp(LoadBoolean(udg_NzLedger,-9060,i),1,0))+" pause "+R2S(LoadReal(udg_NzLedger,-9061,i)-NzClock())+" hp "+R2S(GetWidgetLife(c))+" owner "+I2S(GetPlayerId(GetOwningPlayer(c))))\\\\n    if not LoadBoolean(udg_NzLedger,-9060,i) or GetOwningPlayer')
s=replace(s,'    if best>0 then','    call SaveStr(udg_NzLedger,-9411,i,"best "+I2S(best)+" slot "+I2S(bestSlot)+" hp "+R2S(worst)+" foe "+I2S(GetUnitTypeId(foe))+" page "+I2S(page)+" range "+R2S(reach)+" mana "+R2S(GetUnitState(c,UNIT_STATE_MANA))+" ready2 "+I2S(IntegerTertiaryOp(EntReady(c,LoadInteger(udg_NzLedger,raw,page*4+2)),1,0)))\\\\n    if best>0 then')
s=replace(s,'    if ok then\\\\n        call SaveReal(udg_NzLedger,-9061','    call SaveStr(udg_NzLedger,-9411,i,LoadStr(udg_NzLedger,-9411,i)+" ok "+I2S(IntegerTertiaryOp(ok,1,0)))\\\\n    if ok then\\\\n        call SaveReal(udg_NzLedger,-9061')
s=replace(s,'function main takes\'''')
# store numeric decisions even if no target
s=s.replace('local integer bestSlot\\n','local integer bestSlot\\n')
p.write_text(s)
