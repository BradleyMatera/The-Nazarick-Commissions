from pathlib import Path
r=Path(__file__).resolve().parent
p=r/'jobs.j';s=p.read_text()
a=s.index('function MarchLead ');b=s.index('function MarchCleanup ',a)
part=s[a:b].replace('    local unit u','    local unit choice=null\n    local real best=1250000.\n    local real dx\n    local real dy\n    local real dist\n    local unit u').replace('                return u','''                set dx=GetUnitX(u)-GetUnitX(near)
                set dy=GetUnitY(u)-GetUnitY(near)
                set dist=dx*dx+dy*dy
                if dist<best then
                    set best=dist
                    set choice=u
                endif''').replace('    return null','    return choice')
s=s[:a]+part+s[b:];s=s.replace('    set lead=MarchLead(s,king)\n    if s==2','    if s==1 or s==4 then\n        set lead=MarchLead(s,dest)\n    else\n        set lead=MarchLead(s,king)\n    endif\n    if s==2')
p.write_text(s)
p=r.parent/'exp_squads.py';s=p.read_text()
s=s.replace('        call SQLog("done","Mixed patrols completed;', '''        call EntCompany(false)
        call RemoveUnit(foe)
        set u=LoadUnitHandle(udg_NzLedger,-9604,0)
        call SetUnitPosition(king,GetUnitX(u),GetUnitY(u))
        call NzRecall(25,false)
        call NzRecall(43,false)
        call SaveBoolean(udg_NzLedger,-9649,4,false)
        call MarchStart(4)
    elseif t>=120 then
        if LoadBoolean(udg_NzLedger,-9649,4) or t>=210 then
            call SQLog("trail","finished "+I2S(IntegerTertiaryOp(LoadBoolean(udg_NzLedger,-9649,4),1,0))+" | pair "+I2S(IntegerTertiaryOp(LoadBoolean(udg_NzLedger,-9604,9),1,0))+" | stage "+I2S(LoadInteger(udg_NzLedger,-9604,4)))
            call SQLog("done","Mixed patrols completed;''')
s=s.replace('        call PauseTimer(GetExpiredTimer())\n    endif\n    return','''            call PauseTimer(GetExpiredTimer())
        else
            set i=LoadInteger(udg_NzLedger,-9604,4)
            if i>0 and (i!=LoadInteger(udg_NzLedger,-9800,20) or ModuloInteger(t,5)==0) then
                call SaveInteger(udg_NzLedger,-9800,20,i)
                set u=LoadUnitHandle(udg_NzLedger,-9604,i)
                call IssuePointOrder(king,"move",GetUnitX(u),GetUnitY(u))
            endif
        endif
    endif
    return''')
p.write_text(s)
