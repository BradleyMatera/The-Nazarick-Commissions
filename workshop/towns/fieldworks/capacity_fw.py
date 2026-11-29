from base_fw import *
p=base/'world_fw.py';s=p.read_text()
a='    elseif r==2 and j==0 and LoadInteger(udg_NzLedger,50,31)>=99 then'
b='''    elseif r==8 and j==1 and (GetUnitState(u,UNIT_STATE_MAX_MANA)<=0. or GetUnitState(u,UNIT_STATE_MANA)>=GetUnitState(u,UNIT_STATE_MAX_MANA)-.05) then
        call NzSay("This officer has no missing mana. The vigil keeps its supplies.")
    elseif r==8 and j==0 and GetWidgetLife(u)>=BlzGetUnitMaxHP(u)-.05 then
        call NzSay("This officer is already at full health. The beds stay ready.")
    elseif r==2 and j==1 and LoadReal(udg_NzLedger,GetHandleId(u),8)>NzClock() and LoadReal(udg_NzLedger,GetHandleId(u),9)>=1400. then
        call NzSay("This officer already carries a ward at least as strong. The store stays in reserve.")
'''
assert s.count(a)==1;s=s.replace(a,b+a)
p.write_text(s)
p=base/'trial_fw.py';s=p.read_text()
a='elseif t==2190 then'
b=r'''elseif t==2007 then
    set p=LoadUnitHandle(udg_NzLedger,4,33)
    call SaveInteger(udg_NzLedger,58,31,4)
    call SaveReal(udg_NzLedger,-23108,78,0.)
    call SetWidgetLife(p,BlzGetUnitMaxHP(p))
    call SetUnitState(p,UNIT_STATE_MANA,GetUnitState(p,UNIT_STATE_MAX_MANA))
    set line=I2S(IntegerTertiaryOp(FWDeliver(8,0),1,0))+"|"+I2S(IntegerTertiaryOp(FWDeliver(8,1),1,0))
    call DCRemoteOrder("-recall 33")
    call DCRemoteOrder("-recall 25")
    call DCRemoteOrder("-send 25 9 aid")
    set p=LoadUnitHandle(udg_NzLedger,4,25)
    call BlzSetUnitMaxMana(p,0)
    call FWLog("capacity",line+"|"+I2S(IntegerTertiaryOp(FWDeliver(8,1),1,0))+"|"+I2S(LoadInteger(udg_NzLedger,58,31)))
    call DCRemoteOrder("-send 33 3 aid")
    set p=LoadUnitHandle(udg_NzLedger,4,33)
    call CompanyWard(p,2300.)
    call FWLog("wardcap",I2S(IntegerTertiaryOp(FWDeliver(2,1),1,0))+"|"+I2S(LoadInteger(udg_NzLedger,52,31))+"|"+R2S(LoadReal(udg_NzLedger,GetHandleId(p),9)))
'''
assert s.count(a)==1;s=s.replace(a,b+a);p.write_text(s)
p=base/'accept_fw.py';s=p.read_text().replace(" assert val('reports')"," assert val('capacity')=='0|0|0|4' and val('wardcap')=='0|4|2300.000'\n assert val('reports')");p.write_text(s)
p=base/'cleanup.ps1';s=p.read_text().replace('empty|full|levy|reports','empty|full|levy|reports|capacity|wardcap');p.write_text(s)

