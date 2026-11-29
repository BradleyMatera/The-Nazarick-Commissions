from courtlib import *
from frontier3 import lookup
seats=['Village elders','Frontier garrison','Tob clan moot','Border quartermasters','Lake tribal council','Imperial chancery','Royal court','Guardian council','Temple council','Coastal magistrates','Dwarven guilds','Council delegates','Royal frontier wardens','Clan speakers','Forest elders']
voices=['Our granaries can feed the walled city. The herb beds need tending first.','Every merchant bound for the frontier passes our gates. We need grain for the garrison.','Keep the hunting paths open. The smiths need iron for their tools.','Few merchants risk these plains without an escort. We need livestock to supply their camps.','Our boats carry fish across the shallows. Bring wood for the hulls.','The academies are interested in relics reaching the imperial road.','Royal roads bind the capital to E-Rantel. The tanners seek hides from the hills.','The quartermasters maintain the gates. They seek arcane materials from the Empire.','Pilgrims and temples require crystal. We judge the undead sovereign by what he does here.','Coastal salt travels inland from the harbor. The chapels seek incense.','The forges consume recovered metal from the plains. Our caravan carries iron back down.','Our mountain road needs food for winter. Fish from the lake will keep.','The frontier forts need iron for their defenders. The plains need our livestock.','Salt keeps our hides from spoiling on the way to market.','Forest paths carry remedies north. We need grain in exchange.']
def apply(s):
 s=s.replace('function WorldCouncil takes',lookup('WorldSpeaker','integer i','string',[q(x) for x in seats],'""')+lookup('WorldConcern','integer i','string',[q(x) for x in voices],'""')+'function WorldCouncil takes')
 s=s.replace('WorldPolity(r)+" | Stores "+I2S(stock)','WorldSpeaker(r)+" | Stores "+I2S(stock)').replace('call NzButton(d,"Negotiate a trade charter",905)','call NzButton(d,"Negotiate a trade charter",905)\n        call NzButton(d,"Demand a levy",906)').replace('a<=905','a<=906')
 s=s.replace('elseif act==901 then\n        call NzReport()', 'elseif act==901 then\n        call NzSay(WorldSpeaker(r)+": "+WorldConcern(r))\n        call NzReport()')
 s=s.replace('elseif act==905 then','''elseif act==906 then
        if stock<2 or NzClock()<LoadReal(udg_NzLedger,k,81) then
            call NzSay("There are no taxes available for collection.")
        else
            call SaveReal(udg_NzLedger,k,81,NzClock()+75.)
            call SaveInteger(udg_NzLedger,k,31,stock-2)
            call SetPlayerState(Player(5),PLAYER_STATE_RESOURCE_GOLD,GetPlayerState(Player(5),PLAYER_STATE_RESOURCE_GOLD)+360)
            call NzOpinion(r,36)
            if r==0 or r==1 then
                call NzOpinion(6,10)
            endif
            call NzSay("The levy yielded 360 gold. The council records the coercion.")
        endif
    elseif act==905 then''')
 s=s.replace('call SaveInteger(udg_NzLedger,50+r,31,4)','''call SaveInteger(udg_NzLedger,50+r,31,4)
    if r==7 then
        call SaveInteger(udg_NzLedger,50+r,0,-35)
    elseif r==8 then
        call SaveInteger(udg_NzLedger,50+r,0,28)
    elseif r==3 or r==13 then
        call SaveInteger(udg_NzLedger,50+r,0,15)
    endif''')
 s=s.replace('if u==null or GetUnitTypeId(u)==0 or (GetWidgetLife(u)<=.405 and not IsUnitType(u,UNIT_TYPE_HERO)) then','''if mass then
        set x=GetUnitX(c)+(ModuloInteger(i-1,11)-5)*148.
        set y=GetUnitY(c)+280.+((i-1)/11)*147.
    endif
    if u==null or GetUnitTypeId(u)==0 or (GetWidgetLife(u)<=.405 and not IsUnitType(u,UNIT_TYPE_HERO)) then''')
 s=s.replace('call GroupEnumUnitsInRange(g,a,b,640.,null)','call GroupEnumUnitsInRange(g,a,b,1180.,null)')
 s=s.replace('call DisableTrigger(gg_trg_give_ainz_gold)','''call DisableTrigger(gg_trg_give_ainz_gold)
    call SetPlayerState(Player(5),PLAYER_STATE_RESOURCE_GOLD,15000)
    call SetPlayerState(Player(5),PLAYER_STATE_RESOURCE_LUMBER,5000)''')
 return s

