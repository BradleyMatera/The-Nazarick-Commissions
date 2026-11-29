from pathlib import Path
d=Path(__file__).parent
f=d/'architecture.py';s=f.read_text();pos=" (D/'bounds.json').write_text";s=s.replace(pos,''' for name in ('Headstone','WheatSheaf','GardenLantern','ReedCanoe'):
  m=Building(name)
  if name=='Headstone':
   m.block(0,0,-3,44,32,10,4);m.block(0,0,7,32,14,43,5);m.roof(0,0,50,34,16,8,4)
  elif name=='WheatSheaf':
   for j in range(8):
    a=j*2.4;xx=(j%3)*12-14;yy=(j//3)*12-15;m.drum(xx,yy,0,4,2,30+j%3*6,1,4);m.drum(xx,yy,30+j%3*6,6,0,17,1,5)
  elif name=='GardenLantern':
   m.drum(0,0,0,13,9,9,4);m.drum(0,0,9,5,5,57,5,6);m.block(0,0,66,16,16,21,0);m.roof(0,0,87,27,27,13,5)
  else:
   for j in range(8):
    start=-83+j*21;end=start+21;ra=23*math.sin(j*math.pi/8);rb=23*math.sin((j+1)*math.pi/8)
    for side in (-1,1):m.face([(start,0,3),(end,0,3),(end,side*rb,20),(start,side*ra,20)],13)
   for xx in (-27,22):m.block(xx,0,16,8,39,4,6)
  m.save()
'''+pos);f.write_text(s)
f=d/'landscape.py';s=f.read_text(encoding='utf-8-sig').replace(' for r,j,p,ang,anchor,types in layouts:'," from landmarks import add as landmarks\n landmarks(place,disk,road)\n for r,j,p,ang,anchor,types in layouts:").replace("  if t in (b'LTlt'",'''  if t==b'YSw0' and min(abs(math.hypot(cx-centers[1][0],cy-centers[1][1])-rr) for rr in (950,1580,2250))<65:continue
  if t in (b'LTlt' ''').replace("b'LTlt' ,","b'LTlt',")
f.write_text(s,encoding='utf8')
f=d/'build.py';s=f.read_text()
needle=" for r,ids in rgn.items():"
s=s.replace(needle,'''  jobs=['Field hand','Guild runner','Trail scout','Camp quartermaster','Reed fisher','Academy courier','Market porter','Burial gardener','Chapel scribe','Salt porter','Pack handler','Council courier','Cattle keeper','Granary porter','Herb gatherer']
  workers=['hpea','nvil','earc','hfoo','nmrm','hpea','nvlw','uaco','hmpr','hpea','hrif','nvil','hpea','opeo','edry']
  setup+=[f"set u=CreateUnit(Player(PLAYER_NEUTRAL_PASSIVE),'{workers[r]}',{dest[0]}.,{dest[1]}.,180.)",f'call BlzSetUnitName(u,{q(jobs[r]+" | "+n)})',f'call SaveUnitHandle(udg_NzLedger,{b},60,u)',f'call SaveInteger(udg_NzLedger,GetHandleId(u),-12801,{zix+1})']
'''+needle).replace("set u=null\\\\nset t=null')","call TimerStart(CreateTimer(),2.,true,function AtlasStreets)\\\\nset u=null\\\\nset t=null')")
s=s.replace("systems=(D/'city.j').read_text()","systems=(D/'streetlife.j').read_text()+'\\\\n'+(D/'city.j').read_text()")
s=s.replace("    elseif LoadInteger(udg_NzLedger,GetHandleId(u),-12410)>0 then","""    elseif LoadInteger(udg_NzLedger,GetHandleId(u),-12801)>0 then
        call NzSay(GetUnitName(u)+" | "+EnvTerms(LoadInteger(udg_NzLedger,-12199-LoadInteger(udg_NzLedger,GetHandleId(u),-12801),5))+SagaWitness(LoadInteger(udg_NzLedger,-12199-LoadInteger(udg_NzLedger,GetHandleId(u),-12801),5)))
    elseif LoadInteger(udg_NzLedger,GetHandleId(u),-12410)>0 then""");f.write_text(s)

