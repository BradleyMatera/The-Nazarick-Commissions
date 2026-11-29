from pathlib import Path
d=Path(__file__).parent
f=d/'common.py';s=f.read_text();s+="\nfrom factions import registry\nfaction_people,hero_refs=registry(base('war3map.j').decode())\npeople=list(people)+faction_people\n";f.write_text(s)
f=d/'build.py';s=f.read_text().replace("def spell(j,k):return 'tA%02d'%((j-1)*2+k)","def spell(j,k):\n ix=(j-1)*2+k\n return ('tA%02d'%ix) if ix<100 else ('tD%02d'%(ix-100))")
start=s.index('  setup+= [f"set u=CreateUnit');end=s.index('  color=',start)
s=s[:start]+'''  ref=hero_refs.get(j)
  if ref is None:
   setup.append(f"set u=CreateUnit(Player(PLAYER_NEUTRAL_PASSIVE),'{raw(j)}',{pos[0]}.,{pos[1]}.,245.)")
  elif isinstance(ref,str):
   setup.append('set u='+ref)
  else:
   ty,xx,yy=ref;setup.append(f"set u=TownOriginal('{ty}',{xx:.1f},{yy:.1f})")
  if ref:
   setup += [f"call BlzSetUnitSkin(u,'{raw(j)}')",f'call BlzSetUnitName(u,{q(n)})',f'call BlzSetHeroProperName(u,{q(n)})',f'call SetUnitPosition(u,{pos[0]}.,{pos[1]}.)']
  setup += [f'call SaveUnitHandle(udg_NzLedger,-12000,{j},u)',f'call SaveInteger(udg_NzLedger,GetHandleId(u),-12000,{j})',f"call UnitAddAbility(u,'{spell(j,0)}')",f"call UnitAddAbility(u,'{spell(j,1)}')"]
  if not ref:setup.append('call SetUnitInvulnerable(u,true)')
'''+s[end:]
s=s.replace(" localzone=[", " write(lines,'Integer',-12045,16,len(people))\n localzone=[")
# Existing native interactive landmarks keep their unit rawcodes, services, triggers and names.
at=" for j,(r,n,parent,job,*arts) in enumerate(people,1):"
a=s.index(at)
s=s[:a]+''' facades=['Apothecary','RoyalGate','Sepulchre','Guildhall','HallOfRoots','ReedHall','ReedHall','Academy','ImperialStand','Keep','Storehouse','BlackBasilica','Storehouse']
 for row in units[1]:
  if row[1].startswith('LN') and row[1][2:].isdigit():
   patchrow(row,'umdl',3,'Townscape\\\\\\\\'+facades[int(row[1][2:])]+'.mdl')
'''+s[a:]
s=s.replace(" s=s.replace('    if s==", """ s=s.replace('    if s==""",1)
f.write_text(s)
f=d/'city.j';s=f.read_text(encoding='utf-8-sig');s='''function TownOriginal takes integer raw, real x, real y returns unit
    local group g=CreateGroup()
    local unit u
    local unit found=null
    local real d
    local real best=99999999.
    call GroupEnumUnitsOfPlayer(g,Player(4),null)
    loop
        set u=FirstOfGroup(g)
        exitwhen u==null
        call GroupRemoveUnit(g,u)
        if GetUnitTypeId(u)==raw and LoadInteger(udg_NzLedger,GetHandleId(u),-12000)==0 then
            set d=(GetUnitX(u)-x)*(GetUnitX(u)-x)+(GetUnitY(u)-y)*(GetUnitY(u)-y)
            if d<best then
                set best=d
                set found=u
            endif
        endif
    endloop
    call DestroyGroup(g)
    set g=null
    set u=null
    return found
endfunction

'''+s
mark='function TownResolve takes'
s=s.replace(mark,'''function TownThreat takes unit c, unit u returns boolean
    local integer i=LoadInteger(udg_NzLedger,GetHandleId(c),-12000)
    if TownHostile(u) then
        return true
    endif
    return i>28 and GetOwningPlayer(u)==Player(5) and IsUnitEnemy(u,GetOwningPlayer(c)) and GetWidgetLife(u)>.405 and not IsUnitType(u,UNIT_TYPE_STRUCTURE) and not BlzIsUnitInvulnerable(u) and EnvTerms(LoadInteger(udg_NzLedger,-12100-i,0))=="export restrictions"
endfunction

'''+mark)
s=s.replace('kind<=5 and not TownHostile(u)','kind<=5 and not TownThreat(c,u)').replace('if TownHostile(v) then','if TownThreat(c,v) then')
f.write_text(s)
f=d/'chronicle.j';s=f.read_text().replace('ModuloInteger(id,28)','ModuloInteger(id,LoadInteger(udg_NzLedger,-12045,16))').replace('ModuloInteger(id+13,28)','ModuloInteger(id+LoadInteger(udg_NzLedger,-12045,16)/2-1,LoadInteger(udg_NzLedger,-12045,16))');f.write_text(s)
f=d/'controls.j';s=f.read_text();s=s.replace('call RestartGame(true)','call RestartGame(false)')
a=s.index('    elseif action>=8400');b=s.index('        set n=action-8450',a)
s=s[:a]+'''    elseif (action>=8400 and action<8415) or action==8600 then
        if action>=8400 and action<8415 then
            set r=action-8400
            call SaveInteger(udg_NzLedger,-12048,3,r)
            call SaveInteger(udg_NzLedger,-12048,4,0)
        else
            set r=LoadInteger(udg_NzLedger,-12048,3)
        endif
        call DialogSetMessage(d,NzRegionName(r)+" | residents and arts")
        set j=1
        set n=0
        set b=LoadInteger(udg_NzLedger,-12048,4)
        loop
            exitwhen j>LoadInteger(udg_NzLedger,-12045,16)
            if LoadInteger(udg_NzLedger,-12100-j,0)==r then
                if n>=b and n<b+5 then
                    call NzButton(d,LoadStr(udg_NzLedger,-12100-j,1),8700+j)
                endif
                set n=n+1
            endif
            set j=j+1
        endloop
        if n>5 then
            if n>b+5 then
                call SaveInteger(udg_NzLedger,-12048,4,b+5)
            else
                call SaveInteger(udg_NzLedger,-12048,4,0)
            endif
            call NzButton(d,"Next residents",8600)
        endif
        call NzButton(d,"Neighborhoods",8220+r)
    elseif action>=8701 and action<=8700+LoadInteger(udg_NzLedger,-12045,16) then
'''+s[b:]
f.write_text(s.replace('set n=action-8450','set n=action-8700'))
f=d/'build.py';s=f.read_text().replace('call AtlasMenu(8450+LoadInteger','call AtlasMenu(8700+LoadInteger');f.write_text(s)

