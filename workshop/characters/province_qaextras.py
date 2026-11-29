from province_game import *
def extras():
 fn=r'''function PVAICheck takes nothing returns nothing
    local unit c=LoadUnitHandle(udg_NzLedger,-22565,0)
    local unit d=LoadUnitHandle(udg_NzLedger,-22565,1)
    call PVLog("initiative",I2S(LoadInteger(udg_NzLedger,GetHandleId(c),'ZERO'))+" / "+I2S(LoadInteger(udg_NzLedger,GetHandleId(d),'PAL')))
    call RemoveUnit(c)
    call RemoveUnit(d)
    call RemoveUnit(LoadUnitHandle(udg_NzLedger,-22565,2))
    call RemoveUnit(LoadUnitHandle(udg_NzLedger,-22565,3))
    call DestroyTimer(GetExpiredTimer())
    set c=null
    set d=null
endfunction
function PVAIStart takes nothing returns nothing
    local unit c=CreateUnit(Player(PLAYER_NEUTRAL_AGGRESSIVE),'sE05',16450.,-10350.,0.)
    local unit d=CreateUnit(Player(PLAYER_NEUTRAL_AGGRESSIVE),'sE19',16800.,-10350.,0.)
    local unit t=CreateUnit(Player(5),'hkni',16485.,-10350.,180.)
    local unit v=CreateUnit(Player(5),'hkni',16835.,-10350.,180.)
    call PauseUnit(t,true)
    call PauseUnit(v,true)
    call BlzSetUnitMaxHP(t,500000)
    call BlzSetUnitMaxHP(v,500000)
    call SetWidgetLife(t,500000.)
    call SetWidgetLife(v,500000.)
    call SetWidgetLife(d,BlzGetUnitMaxHP(d)*.48)
    call SaveUnitHandle(udg_NzLedger,-22565,0,c)
    call SaveUnitHandle(udg_NzLedger,-22565,1,d)
    call SaveUnitHandle(udg_NzLedger,-22565,2,t)
    call SaveUnitHandle(udg_NzLedger,-22565,3,v)
    call IssueTargetOrder(c,"attack",t)
    call IssueTargetOrder(d,"attack",v)
    call TimerStart(CreateTimer(),6.5,false,function PVAICheck)
    set c=null
    set d=null
    set t=null
    set v=null
endfunction
'''
 return fn.replace("'ZERO'","'"+arts.spells('sE05')[1]+"'").replace("'PAL'","'"+arts.spells('sE19')[0]+"'")

