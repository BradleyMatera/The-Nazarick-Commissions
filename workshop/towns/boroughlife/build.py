from laws import *
from craft import farmnames,farm_type
def build():
 d=json.loads((work/'layout.json').read_text());wards=d['wards'];scenery=d['props'];ob=parse((src/'war3map.w3u').read_bytes());ud={r[1]:r for r in ob[1]}
 def propname(r):return next((m[4].replace('/','\\').split('\\')[-1].rsplit('.',1)[0] for m in r[2] if m[0]=='umdl'),'')
 prior={propname(r):r[1] for r in ob[1] if r[1].startswith(('tH','vS','vL','vF','qW'))}
 prior.update({propname(r):r[1] for r in ob[1] if any(m[0]=='umdl' and m[4].startswith('Townscape\\') for m in r[2]) and any(m[0]=='uabi' and 'Aloc' in m[4] for m in r[2])})
 ids={}
 for j,p in enumerate(sorted(art.glob('*.mdx'))):
  model=p.stem;rid=f'bG{j:02}';assert rid not in ud
  tmpl=ud['tH00'];row=(tmpl[0],rid,list(tmpl[2]));patchrow(row,'umdl',3,'Townscape\\'+model+'.mdl')
  gateidx=int(model[-2:]) if model.startswith('WardGate') else 0
  patchrow(row,'unam',3,regions[gateidx-1][3] if gateidx else re.sub('([a-z])([A-Z])',r'\1 \2',model[4:]));ob[1].append(row);ids[model]=rid
 ids={**prior,**ids}
 # Civilians use only movement and selection, with regional models applied as native skins.
 assert 'bCiv' not in ud;civ=('nvil','bCiv',[])
 for k,t,v in [('unam',3,'Ward resident'),('uabi',3,'Avul'),('umvs',0,244),('ucol',1,12.),('uaen',0,0),('uacq',1,0.),('ufoo',0,0)]:patchrow(civ,k,t,v)
 ob[1].append(civ);(out/'war3map.w3u').write_bytes(pack(ob))
 imp=(src/'war3map.imp').read_bytes();newfiles=['Townscape\\'+p.name for p in sorted(art.glob('*.mdx'))]
 assert all(z(n) not in imp for n in newfiles);imp=imp.replace(b'Townscape\\\\HarvestEarth.blp',b'Townscape\\HarvestEarth.blp')
 (out/'war3map.imp').write_bytes(imp[:4]+i(struct.unpack_from('<I',imp,4)[0]+len(newfiles))+imp[8:]+b''.join(b'\r'+z(n) for n in newfiles))
 units=(src/'war3mapUnits.doo').read_bytes();start=units.index(b'tH00');sample=units[start:start+111];rows=[];spawns=[]
 for j,(n,k,model,x,y,ang,sc) in enumerate(scenery):
  raw=ids[model];row=bytearray(sample);row[:4]=raw.encode();struct.pack_into('<7f',row,8,x,y,0.,math.radians(ang),sc,sc,sc);struct.pack_into('<i',row,107,210000+j);rows.append(row)
  spawns.append(f"set u=CreateUnit(Player(PLAYER_NEUTRAL_PASSIVE),'{raw}',{x}.,{y}.,{ang}.)\ncall SetUnitX(u,{x}.)\ncall SetUnitY(u,{y}.)\ncall BlzSetUnitFacingEx(u,{ang}.)\ncall SetUnitScale(u,{sc},{sc},{sc})")
  if k==0:spawns[-1]+=f'\ncall SaveUnitHandle(udg_NzLedger,{-25200-n},75,u)'
 (out/'war3mapUnits.doo').write_bytes(units[:12]+i(len(rows)+struct.unpack_from('<I',units,12)[0])+units[16:]+b''.join(rows))
 js=(src/'war3map.j').read_text(encoding='utf8')
 def rep(a,b):
  nonlocal js
  assert js.count(a)==1,a;js=js.replace(a,b)
 defs=[];calls=[]
 for j in range(0,len(spawns),14):
  name=f'BLScenery{j}';defs.append(f'function {name} takes nothing returns nothing\nlocal unit u\n'+'\n'.join(spawns[j:j+14])+'\nset u=null\nendfunction\n');calls.append(f'    call ExecuteFunc("{name}")')
 rep('function WorldSurveyBlock0 takes',''.join(defs)+'function WorldSurveyBlock0 takes')
 rep('    set udg_NzLedger=InitHashtable()', '    set udg_NzLedger=InitHashtable()\n'+'\n'.join(calls))
 definitions=[];seed=[]
 for w,row in zip(wards,regions):
  n=w['id'];name,reg,c,gate,street,food,roles=row;roles=roles.split(';');b=-25200-n
  sets=['local unit u',f'call SaveInteger(udg_NzLedger,{b},2,{reg})',f'call SaveInteger(udg_NzLedger,{b},35,4)']
  realmgroup=([6,5,6,6,7,8,9,6,6,6,6,6,6,6,10,10,10,10,5,9,9,9,9,9,14,60,11,12,61,62,63,64,65,66,14,67,68,69,70,71,72,73,74,75,76,2,4,3,13,14])[n-1]
  sets.append(f'call SaveInteger(udg_NzLedger,{b},18,{realmgroup})')
  sets.append(f'call SaveBoolean(udg_NzLedger,{b},19,{str(realmgroup<60).lower()})')
  for j,v in enumerate([name,gate,street,food,*roles],10):sets.append(f'call SaveStr(udg_NzLedger,{b},{j},"{v}")')
  for j,(x,y) in enumerate(w['stops']):
   sets.extend([f'call SaveReal(udg_NzLedger,{b},{100+j},{x}.)',f'call SaveReal(udg_NzLedger,{b},{110+j},{y}.)'])
  for j in range(1,45):sets.append(f'call SaveInteger(udg_NzLedger,{b},{200+j},{stance(n,j)})')
  for j,skin in enumerate(looks[c]):
   x,y=w['stops'][[0,5,6][j]];skin='nspg' if skin=='nzsp' else skin
   sets.extend([f"set u=CreateUnit(Player(PLAYER_NEUTRAL_PASSIVE),'bCiv',{x}.,{y}.,{120+60*j}.)",f"call BlzSetUnitSkin(u,'{skin}')",f'call BlzSetUnitName(u,"{name} {roles[j]}")','call SetUnitInvulnerable(u,true)','call SetUnitAcquireRange(u,0.)',f'call SetUnitMoveSpeed(u,{228+12*j}.)',f'call SaveUnitHandle(udg_NzLedger,{b},{80+j},u)',f'call SaveInteger(udg_NzLedger,GetHandleId(u),-25488,{n})',f'call SaveInteger(udg_NzLedger,GetHandleId(u),-25489,{j})'])
  sets.extend([f'call BLRefresh({n},true)','set u=null'])
  label_=f'BLWard{n}';definitions.append(f'function {label_} takes nothing returns nothing\n'+'\n'.join(sets)+'\nendfunction\n');seed.append(f'call ExecuteFunc("{label_}")')
 pre='function BLInit takes nothing returns nothing\nlocal dialog d=DialogCreate()\nlocal trigger t=CreateTrigger()\ncall SaveDialogHandle(udg_NzLedger,-25000,9,d)\ncall TriggerRegisterDialogEvent(t,d)\ncall TriggerAddAction(t,function BLChoice)\n'
 for j,msg in enumerate(['dawn muster and tending the beds','midday market and exchange','evening deliveries and counting','night watch and rest']):pre+=f'call SaveStr(udg_NzLedger,-25001,{j},"{msg}")\n'
 for j,msg in enumerate(traits[1:],1):pre+=f'call SaveStr(udg_NzLedger,-25002,{j},"{msg}")\n'
 init=pre+'\n'.join(seed)+'\ncall TimerStart(CreateTimer(),.50,true,function BLPulse)\ncall CreateQuestBJ(bj_QUESTTYPE_OPT_DISCOVERED,"Town charters and daily life","Open -envoys or select a resident. Use -envoy OFFICER TOWN aid or levy. A town writ assigns one officer directly. District assignments send news to their outlying towns. Use -borough N to inspect the gate and -recall OFFICER to return home. The Commission Field Guide lists all fifty towns.","ReplaceableTextures\\\\CommandButtons\\\\BTNTownHall.blp")\nset t=null\nset d=null\nendfunction\n'
 rep('function WorldSurveyShift takes',(work/'runtime.j').read_text()+(work/'menu.j').read_text()+''.join(definitions)+init+'function WorldSurveyShift takes')
 rep('    call ExecuteFunc("WorldSurveySeed")','    call ExecuteFunc("WorldSurveySeed")\n    call ExecuteFunc("BLInit")')
 rep('    if r>=0 then\n        call DCEnd(r)','    if r>=100 and r<150 then\n        call BLRelease(r-99)\n    elseif r>=0 then\n        call DCEnd(r)')
 rep('    call StreetArrive(r,i,levy)','    call StreetArrive(r,i,levy)\n    call BLProvince(r)')
 rep('    call SaveInteger(udg_NzLedger,k,1,0)\n    call SaveInteger(udg_NzLedger,k,4,0)','    call SaveInteger(udg_NzLedger,k,1,0)\n    call BLProvince(r)\n    call SaveInteger(udg_NzLedger,k,4,0)')
 rep('            if n>0 then\n                set label=label+" | serving "+NzRegionName(n-1)','            if n>100 then\n                set label=label+" | serving "+LoadStr(udg_NzLedger,-25200-(n-100),10)\n            elseif n>0 then\n                set label=label+" | serving "+NzRegionName(n-1)')
 rep('        if n==0 then\n            call NzSay("No officers are deployed.', '''        set j=1
        loop
            exitwhen j>50
            set i=LoadInteger(udg_NzLedger,-25200-j,28)
            if i>0 then
                call NzSay("#"+I2S(i)+" "+NzName(i)+" | "+LoadStr(udg_NzLedger,-25200-j,10)+" | town charter")
                set n=n+1
            endif
            set j=j+1
        endloop
        if n==0 then
            call NzSay("No officers are deployed.''')
 rep('    if cmd=="-worldmap" then','''    if cmd=="-envoys" then
        call BLBoard(100)
    elseif cmd=="-ferry" then
        call BLFerry()
    elseif cmd=="-borough" then
        if n>=1 and n<=50 and arg==I2S(n) then
            call BLRead(n)
        else
            call BLBoard(100)
        endif
    elseif cmd=="-envoy" then
        set last=S2I(DCArg(s,2))
        if n>=1 and n<=44 and arg==I2S(n) and last>=1 and last<=50 and DCArg(s,2)==I2S(last) and (DCArg(s,3)=="aid" or DCArg(s,3)=="levy") and DCArg(s,4)=="" then
            call BLEnvoy(n,last,DCArg(s,3)=="levy")
        else
            call NzSay("Use -envoy OFFICER TOWN aid or levy. Open -envoys to choose both.")
        endif
    elseif cmd=="-worldmap" then''')
 rep('    if LoadInteger(udg_NzLedger,GetHandleId(u),-24804)>0 then','''    if LoadInteger(udg_NzLedger,GetHandleId(u),-25488)>0 then
        call BLRead(LoadInteger(udg_NzLedger,GetHandleId(u),-25488))
        call BLBoard(200+LoadInteger(udg_NzLedger,GetHandleId(u),-25488))
    elseif LoadInteger(udg_NzLedger,GetHandleId(u),-24804)>0 then''')
 # Keep existing road numbers and their destinations, adding clickable sites in the outer countries.
 rep('if ix<1 or ix>26 then','if ix>=27 and ix<=50 then\n call BLRead(ix)\n return\nendif\nif ix<1 or ix>50 then')
 a='  exitwhen j>26\n  set x=LoadReal(udg_NzLedger,-24801,j)-GetUnitX(gg_unit_U000_0163)\n  set y=LoadReal(udg_NzLedger,-24802,j)-GetUnitY(gg_unit_U000_0163)'
 rep(a,a.replace('j>26','j>50').replace('  set x=', '  if j>26 then\n   set x=LoadReal(udg_NzLedger,-25200-j,100)-GetUnitX(gg_unit_U000_0163)\n   set y=LoadReal(udg_NzLedger,-25200-j,110)-GetUnitY(gg_unit_U000_0163)\n  else\n  set x=')+'\n  endif')
 rep('set x=LoadReal(udg_NzLedger,-24801,ix)\nset y=', 'if ix>26 then\n call BLRead(ix)\n return\nendif\nset x=LoadReal(udg_NzLedger,-24801,ix)\nset y=')
 buttons=[]
 for ix,(x,y) in enumerate(refs[26:],27):
  px=.02+.76*(x-170)/3430;py=.536-.452*(y-459)/2041
  buttons.extend([f'set g=BlzCreateFrameByType("BUTTON","WardMap{ix}",panel,"",0)',f'call BlzFrameSetAbsPoint(g,FRAMEPOINT_CENTER,{px:.6f},{py:.6f})','call BlzFrameSetSize(g,.014,.014)','call BlzTriggerRegisterFrameEvent(click,g,FRAMEEVENT_CONTROL_CLICK)',f'call SaveInteger(udg_NzLedger,-24821,GetHandleId(g),{ix})'])
 rep('set g=BlzCreateFrameByType("TEXT","SurveyCaption"','\n'.join(buttons)+'\nset g=BlzCreateFrameByType("TEXT","SurveyCaption"')
 # Point extra landings to their actual gate from the register; keep the original published town coordinates.
 js=js.replace('or -roads 1 through -roads 26','or -roads 1 through -roads 50').replace('The Commission Field Guide has the numbered road chart.','The Commission Field Guide has the numbered road chart and the remaining 24 charters.')
 (out/'war3map.j').write_bytes(enc(js));compilej(out/'war3map.j')
 wc=(src/'war3map.wct').read_bytes();k=wc.index(b'function NzSay ');body=enc(js[js.index('function NzSay '):js.index('function InitCustomTriggers ')].strip())+bytes(1);(out/'war3map.wct').write_bytes(wc[:k-4]+i(len(body))+body)
 assert sha(active)==(work/'seed').read_text()
 shutil.copyfile(active,candidate);h=opened(candidate,False)
 try:
  for p in out.rglob('*'):
   if p.is_file():assert add(h,str(p),str(p.relative_to(out)).encode(),0x80000200,2,2),p
 finally:cl(h)
 print('Built',len(rows),'objects,',len(newfiles),'meshes,',N,'wards')
if __name__=='__main__':build()

