from streets import geometry,city,centers,literal
from facades import models
from plan import inputs
import re
def extend(s):
 props={n:'vS%02d'%models.index(n) for n in ['CounterQuiet','CounterOpen','CounterLevy']}
 key=lambda n:"'"+props[n]+"'"
 for r in city:
  pat=r"set post=CreateUnit\(Player\(PLAYER_NEUTRAL_PASSIVE\),'nvil',NzRegionX\("+str(r)+r"\)\+\(([-\d.]+)\),NzRegionY\(\d+\)\+\(([-\d.]+)\)"
  dx,dy=map(float,re.search(pat,s).groups());cx,cy=centers[r]
  pos=s.index('set u=null',s.index('function StreetSeed'+str(r)+' takes'))
  s=s[:pos]+f"set u=CreateUnit(Player(PLAYER_NEUTRAL_PASSIVE),{key('CounterQuiet')},{cx+dx-98:.1f},{cy+dy+128:.1f},270.)\ncall SaveUnitHandle(udg_NzLedger,{-23100-r},4,u)\n"+s[pos:]
 start='function StreetOutcome takes'
 body=r'''function StreetCourier takes integer origin,integer dest,boolean levy returns nothing
    local integer b=-23100-dest
    local integer a=LoadInteger(udg_NzLedger,50+origin,31)
    local integer d=LoadInteger(udg_NzLedger,50+dest,31)
    local string news=""
    if levy then
        set news=NzRegionName(origin)+" reports a forced levy. "+NzRegionName(dest)+" orders an escort for the next relief delegation."
        call SaveBoolean(udg_NzLedger,b,60,true)
    else
        call SaveBoolean(udg_NzLedger,b,60,false)
        if origin==6 then
            set news="The palace issues a relief warrant to "+NzRegionName(dest)+"."
        elseif origin==0 then
            set news="Carne sends its harvest account to the E-Rantel guild."
        else
            set news="E-Rantel forwards the guild's sealed account to the royal court."
        endif
        if a>=4 and d<99 then
            call SaveInteger(udg_NzLedger,50+origin,31,a-1)
            call SaveInteger(udg_NzLedger,50+dest,31,d+1)
            set news=news+" A wagon transfers one store."
        endif
    endif
    call SaveStr(udg_NzLedger,b,61,news)
    call NzSay(news)
endfunction
'''
 s=s.replace(start,body+start)
 s=s.replace('if LoadInteger(udg_NzLedger,b,25)<0 and stance==1 then','if (LoadInteger(udg_NzLedger,b,25)<0 or LoadBoolean(udg_NzLedger,b,60)) and stance==1 then').replace('After the last levy, an escort must witness the delivery.','A levy report requires an escort to witness the delivery.')
 s=s.replace('set line=line+" Levy orders follow. "+LoadStr(udg_NzLedger,b,33)','set line=NzName(i)+" presents a levy writ. "+LoadStr(udg_NzLedger,b,33)')
 anchor='    if levy then\n        call SaveInteger(udg_NzLedger,b,25,-1)'
 assert s.count(anchor)==1
 s=s.replace(anchor,'''    if r==6 then
        call StreetCourier(r,0,levy)
        call StreetCourier(r,1,levy)
    else
        call StreetCourier(r,IntegerTertiaryOp(r==0,1,6),levy)
    endif
    call BlzSetUnitSkin(LoadUnitHandle(udg_NzLedger,b,4),IntegerTertiaryOp(levy,RED,GREEN))
'''.replace('RED',key('CounterLevy')).replace('GREEN',key('CounterOpen'))+anchor)
 s=s.replace('    if LoadInteger(udg_NzLedger,b,25)>0 then','    if HaveSavedString(udg_NzLedger,b,61) then\n        call NzSay(LoadStr(udg_NzLedger,b,61))\n    endif\n    if LoadInteger(udg_NzLedger,b,25)>0 then')
 s=s.replace('        call NzButton(d,"Read district dispatch",7165)','        if StreetCity(r) then\n            call NzButton(d,"Visit public counter",7167)\n        endif\n        call NzButton(d,"Read district dispatch",7165)')
 s=s.replace('    elseif action>=7160 and action<=7166 then','    elseif action==7167 and StreetCity(r) then\n        call StreetSupply(r)\n        return\n    elseif action>=7160 and action<=7166 then')
 s=s.replace('            call NzSay("Mandate changed for "','            call StreetArrive(r,LoadInteger(udg_NzLedger,DCKey(r),1),LoadBoolean(udg_NzLedger,DCKey(r),3))\n            call NzSay("Mandate changed for "')
 s=s.replace('            call EnvReport(r)\n            set j=0','            call EnvReport(r)\n            if StreetCity(r) then\n                call StreetReport(r)\n            endif\n            set j=0')
 return s

