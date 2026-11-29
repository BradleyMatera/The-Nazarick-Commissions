from pathlib import Path
root=Path(__file__).resolve().parent
p=root.parent/'charter_build.py';s=p.read_text()
s=s.replace(" lines=[]",""" lines=[]
 talents=[[1,9,16,28,31,37],[7,10,17,19,30,33,35],[2,12,18,24,25,26,27,43],[4,29,32,42],[5,6,13,14,21,22,23,39],[3,15,20,34,40,41],[8,11,36,38,44]]
 descriptions=['Bodyguard: protects travelers with a ward.','Field medicine: doubles field treatment.','Pathfinder: reads lookouts faster and reveals the route.','Drillmaster: trains faster and enlists an extra volunteer.','Interdiction: an escort guard fights harder; forced levies yield an extra auxiliary.','Quartermaster: convoy deliveries leave three extra stores.','Envoy: earns extra goodwill under a relief charter.']
 assert sorted(i for group in talents for i in group)==list(range(1,45))
 for n,group in enumerate(talents,1):
  lines.append(f'call SaveStr(udg_NzLedger,-11401,{n},{q(descriptions[n-1])})')
  for officer in group:lines.append(f'call SaveInteger(udg_NzLedger,-11400,{officer},{n})')""")
s=s.replace("(out/'menu.j').read_text(encoding='utf8')","(out/'orders.j').read_text(encoding='utf8')+'\\n\\n'+(out/'menu.j').read_text(encoding='utf8')")
s=s.replace('if s=="-dispatch" or s=="-commissions" then','if s=="-assignments" or DCArg(s,0)=="-send" or DCArg(s,0)=="-recall" or DCArg(s,0)=="-rally" then\\n        call DCRemoteOrder(s)\\n    elseif s=="-dispatch" or s=="-commissions" then')
s=s.replace("['war3map.j','war3map.wct','war3map.wts']","['war3map.j','war3map.wct','war3map.wts','war3map.w3u']")
s=s.replace(" for n,data in edits.items():(out/n).write_bytes(data)"," assert inputs['war3map.w3u'].count(b'Dwarven forge')==2\n edits['war3map.w3u']=inputs['war3map.w3u'].replace(b'Dwarven forge',b'Mountain ironworks')\n from company_build import parse\n assert len(parse(edits['war3map.w3u'])[1])==len(parse(inputs['war3map.w3u'])[1])\n for n,data in edits.items():(out/n).write_bytes(data)")
p.write_text(s)
p=root/'systems.j';s=p.read_text().replace('exitwhen j>111','exitwhen j>123')
s=s.replace('local integer recruits=1','local integer recruits=1\n    local integer talent=LoadInteger(udg_NzLedger,-11400,i)')
s=s.replace('    set delta=delta+affinity','''    if kind==5 and talent==4 then
        set recruits=recruits+1
    elseif levy and talent==5 then
        set recruits=recruits+1
    elseif not levy and talent==7 then
        set delta=delta+2
    endif
    if kind==6 and talent==6 and not levy then
        set stock=IMinBJ(99,stock+3)
    endif
    if levy then
        call BlzSetUnitName(post,LoadStr(udg_NzLedger,key,46)+" | levy checkpoint")
    else
        call BlzSetUnitName(post,LoadStr(udg_NzLedger,key,46)+" | open petition office")
    endif
    set delta=delta+affinity''')
s=s.replace('call SaveReal(udg_NzLedger,k,8,NzClock()+4.)','call SaveReal(udg_NzLedger,k,8,NzClock()+4.)')
s=s.replace('    call NzFx("Abilities', '''    if (kind==2 or kind==6) and LoadInteger(udg_NzLedger,-11400,i)==1 then
        call CompanyWard(LoadUnitHandle(udg_NzLedger,k,50),2500.)
    elseif kind==3 and LoadInteger(udg_NzLedger,-11400,i)==3 then
        call CourtTemp(c,0,20.,GetUnitX(u),GetUnitY(u))
    endif
    call NzFx("Abilities''',1)
s=s.replace('    local boolean done=false','    local boolean done=false\n    local integer talent=LoadInteger(udg_NzLedger,-11400,i)')
s=s.replace('actor,230.,true,false','actor,I2R(IntegerTertiaryOp(talent==5,420,230)),true,false')
s=s.replace('GetWidgetLife(actor)+280.','GetWidgetLife(actor)+I2R(IntegerTertiaryOp(talent==2,560,280))')
s=s.replace('kind==3 and work>=3','kind==3 and work>=IntegerTertiaryOp(talent==3,2,3)').replace('set done=work>=6','set done=work>=IntegerTertiaryOp(talent==4,4,6)')
p.write_text(s)
p=root/'menu.j';s=p.read_text().replace('set label=NzRegionName(r)+" | "+I2S','set label=I2S(r+1)+". "+NzRegionName(r)+" | "+I2S').replace('set label=NzName(i)','set label=I2S(i)+". "+NzName(i)').replace('+"|nA relief charter wins goodwill.', '+"|n"+LoadStr(udg_NzLedger,-11401,LoadInteger(udg_NzLedger,-11400,i))+"|nA relief charter wins goodwill.');p.write_text(s)
