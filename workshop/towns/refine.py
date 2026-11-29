from pathlib import Path
d=Path(__file__).parent
p=d/'city.j';s=p.read_text(encoding='utf-8-sig')
s=s[s.index('function TownHostile takes'):]
i=s.index('function TownCast takes');j=s.index('    set kind=',i)
pre=s[i:j]
new=pre.replace('function TownCast takes nothing returns nothing','function TownResolve takes integer id, integer slot, unit c, unit u returns nothing')
for line in ['    local unit c=GetTriggerUnit()\n','    local integer id=LoadInteger(udg_NzLedger,GetHandleId(c),-12000)\n','    local integer slot=0\n','    local unit u=LoadUnitHandle(udg_NzLedger,bank,25)\n']:new=new.replace(line,'')
new=new[:new.index('    if id<=0')]+'    if id<=0 or u==null or NzClock()<LoadReal(udg_NzLedger,bank,20+slot) then\n        return\n    endif\n'
s=s[:i]+new+s[j:]
at='    call SetUnitAnimation(c,"spell")'
s=s.replace(at,'    call BlzStartUnitAbilityCooldown(c,LoadInteger(udg_NzLedger,bank,10+slot),I2R(LoadInteger(udg_NzLedger,bank,6+slot)))\n'+at)
at='function TownThink takes'
s=s.replace(at,'''function TownCast takes nothing returns nothing
    local unit c=GetTriggerUnit()
    local integer id=LoadInteger(udg_NzLedger,GetHandleId(c),-12000)
    local integer b=-12100-id
    local integer slot=0
    if GetSpellAbilityId()==LoadInteger(udg_NzLedger,b,11) then
        set slot=1
    elseif GetSpellAbilityId()!=LoadInteger(udg_NzLedger,b,10) then
        return
    endif
    call TownResolve(id,slot,c,LoadUnitHandle(udg_NzLedger,b,25))
    set c=null
endfunction

function TownOrder takes integer id, integer slot, unit target returns boolean
    local unit c=LoadUnitHandle(udg_NzLedger,-12000,id)
    local integer bank=-12100-id
    local integer before=LoadInteger(udg_NzLedger,bank,50+slot)
    if GetWidgetLife(c)<=.405 or target==null or NzClock()<LoadReal(udg_NzLedger,bank,20+slot) or GetUnitAbilityLevel(c,LoadInteger(udg_NzLedger,bank,10+slot))==0 then
        return false
    endif
    call SaveUnitHandle(udg_NzLedger,bank,25,target)
    call TownResolve(id,slot,c,target)
    set c=null
    return LoadInteger(udg_NzLedger,bank,50+slot)>before
endfunction

'''+at);p.write_text(s,encoding='utf8')
p=d/'build.py';s=p.read_text();s=s.replace("'call SetUnitInvulnerable(u,true)']",'''f"call UnitAddAbility(u,'{spell(j,0)}')",f"call UnitAddAbility(u,'{spell(j,1)}')",'call SetUnitInvulnerable(u,true)']''')
s=s.replace('-ainz or -nazarick: main menu.','-ainz: select or revive Ainz. -nazarick: game menu.').replace('-rise: raise the fallen.','-rise: call an undead legion.')
# Make the command list accessible from the original control menu.
needle=" s=s.replace('    call DCSeed()"
s=s.replace(needle,''' s=s.replace('call DialogSetMessage(d,"Court of Nazarick")','call DialogSetMessage(d,"Court of Nazarick")')
'''+needle);p.write_text(s)

