from package import *
tag=sys.argv[1] if len(sys.argv)>1 else 'SurveyRoadsA'
def make():
 se=json.loads((here/'settlements.json').read_text());workers=json.loads((here/'workers.json').read_text())
 path=np.frombuffer((out/'war3map.wpm').read_bytes()[16:],np.uint8).reshape(1920,1920)
 seenseg=[];cases=[]
 def ground(x,y,r):
  yy,xx=int((y+30720)/32),int((x+30720)/32)
  return not np.any(path[yy-r:yy+r+1,xx-r:xx+r+1]&2)
 for n,(x,y,angle,*_) in [(row[0],row[1:]) for row in se['placements'] if row[0] in ('CarneWatchgate','MarchGate','CopperGate')]:
  name=min(se['gates'],key=lambda gate:math.dist(gate[1:3],(x,y)))[0]
  dx,dy=-math.sin(math.radians(angle)),math.cos(math.radians(angle))
  if name in seenseg:continue
  for shift in (0,50,-50):
   cx=x+shift*dy;cy=y-shift*dx
   if all(ground(cx+dx*s,cy+dy*s,1) for s in range(-272,273,16)):
    cases.append((name,round(cx-dx*265),round(cy-dy*265),round(cx+dx*265),round(cy+dy*265)));seenseg.append(name);break
 cx,cy=sites[1][1:3]
 for dx,dy in [(1,0),(0,-1),(-1,0),(0,1)]:
  if all(ground(cx+dx*s,cy+dy*s,1) for s in range(1900,2560,20)):
   cases.append(('E-Rantel',cx+dx*1920,cy+dy*1920,cx+dx*2540,cy+dy*2540));break
 assert len(cases)>=5,cases
 j=(out/'war3map.j').read_text(encoding='utf8')
 j=j.replace('globals\n','globals\ninteger SurveySpawned=0\ninteger SurveyBad=0\ninteger SurveyTick=0\ninteger SurveyLast=0\nunit array SurveyRunner\nreal array SurveyX\nreal array SurveyY\n',1)
 for n,x,y,angle,sx,sy,sz in se['placements']:
  txt=f'call SetUnitY(u,{y:.2f})\ncall BlzSetUnitFacingEx(u,{angle:.2f})\ncall SetUnitScale(u,{sx:.4f},{sy:.4f},{sz:.4f})'
  old=f"set u=CreateUnit(Player(PLAYER_NEUTRAL_PASSIVE),'{styles[n]}',{x:.2f},{y:.2f},{angle:.2f})\ncall SetUnitX(u,{x:.2f})\n"+txt
  assert j.count(old)==1
  j=j.replace(old,old+f"\nset SurveySpawned=SurveySpawned+1\nif GetUnitTypeId(u)!='{styles[n]}' or RAbsBJ(GetUnitX(u)-{x:.2f})>2. or RAbsBJ(GetUnitY(u)-{y:.2f})>2. then\nset SurveyBad=SurveyBad+1\nendif".replace('--','- -'))
 j=j.replace('call PingMinimapEx(x,y,4.,232','set SurveyLast=ix\ncall PingMinimapEx(x,y,4.,232')
 shots=[]
 def view(label,x,y,zoom,ang=312):shots.append([label,round(x),round(y),zoom,ang])
 for typ,cap in [('CarneWatchgate','Carne timber gate'),('HarvestStrips','Carne outer fields'),('CopperGate','Arwintar gate'),('PortLanding','Re-Robel waterfront'),('MarchFort','Imperial Castrum'),('MountainHold','Dwarf hold'),('SeaWard','Sea City')]:
  pts=[p for p in se['placements'] if p[0]==typ]
  ix=2 if typ=='CarneWatchgate' else 0;n,x,y,*_=pts[min(ix,len(pts)-1)]
  view(cap,x,y,1350 if typ not in ('SeaWard','HarvestStrips') else 1550)
 for nm,r,zoom in [('E-Rantel from above',1,6100),('Royal capital from above',6,5800),('Arwintar from above',5,6500),('Carne from above',0,5400),('Roble peninsula',9,5750),('Slane fortified seat',8,5300)]:
  x,y=sites[r][1:3];view(nm,x,y,zoom,290)
 for nm,pos,zoom in [('Roble Great Wall',next(g[1:] for g in se['gates'] if g[0]=='Great Wall of Roble'),2100),('Azerlisia passes',mapped((1814,815)),5600),('Border Lake',mapped((2360,1625)),6100)]:view(nm,*pos,zoom,301)
 for n in ['E-Asenal','E-Pespel','Re-Robel','Re-Uroval']:
  view(n+' streets',*se['arrivals'][n],2400,309)
 view('Parchment' ,*sites[0][1:3],2000)
 log=r'''function SurveyLog takes string k,string v returns nothing
call PreloadGenClear()
call PreloadGenStart()
call Preload(v)
call PreloadGenEnd("NazarickTests\\TAG_"+k+".txt")
endfunction
'''.replace('TAG',tag)
 fields=[]
 for k,(name,x,y,zoom,angle) in enumerate(shots):
  fields.append(('if' if k==0 else 'elseif')+f' slot=={k} then\ncall SetCameraPosition({x}.,{y}.)\ncall SetCameraField(CAMERA_FIELD_TARGET_DISTANCE,{zoom}.,0.)\ncall SetCameraField(CAMERA_FIELD_ANGLE_OF_ATTACK,{angle}.,0.)')
  if name=='Parchment':fields[-1]+='\nif phase==0 then\ncall AtlasChat("-worldmap")\nendif'
 body='''function SurveyTestTick takes nothing returns nothing
local integer phase=ModuloInteger(SurveyTick,9)
local integer slot=SurveyTick/9
local integer k=0
local unit u
local string s=""
set SurveyTick=SurveyTick+1
call ClearTextMessages()
'''+ '\n'.join(fields)+'\nelse\n'
 body+='if SurveyLast!=3 and slot<'+str(len(shots)+15)+' then\nif slot=='+str(len(shots))+' and phase==0 then\ncall SurveyLog("overlay",I2S(IntegerTertiaryOp(BlzFrameIsVisible(LoadFrameHandle(udg_NzLedger,-24820,0)),1,0)))\ncall SurveyLog("request","Click E-Rantel")\nendif\nreturn\nendif\ncall SurveyLog("closed",I2S(IntegerTertiaryOp(BlzFrameIsVisible(LoadFrameHandle(udg_NzLedger,-24820,0)),0,1)))\n'
 for k,c in enumerate(cases):
  n,x,y,ex,ey=c;body+=f'call SurveyLog("walk{k}",R2S(GetUnitX(SurveyRunner[{k}]))+"|"+R2S(GetUnitY(SurveyRunner[{k}])))\n'
 for ix,*_ in workers:
  body+=f'set u=LoadUnitHandle(udg_NzLedger,-24803,{ix})\ncall SurveyLog("npc{ix}",I2S(GetUnitTypeId(u))+"|"+R2S(GetUnitX(u)-SurveyX[{ix}])+"|"+R2S(GetUnitY(u)-SurveyY[{ix}]))\n'
 body+='call SurveyLog("done",I2S(SurveySpawned)+"|"+I2S(SurveyBad)+"|"+I2S(SurveyLast))\ncall PauseTimer(GetExpiredTimer())\nreturn\nendif\ncall SetCameraField(CAMERA_FIELD_FARZ,15000.,0.)\ncall SetCameraField(CAMERA_FIELD_ROTATION,90.,0.)\nif phase==5 then\ncall SurveyLog("frame",I2S(slot)+"_stand")\nendif\nendfunction\n'
 init='function SurveyTestStart takes nothing returns nothing\nlocal integer k=1\nlocal unit u\ncall SurveyLog("boot","Road survey")\ncall FogEnable(false)\ncall FogMaskEnable(false)\ncall SuspendTimeOfDay(true)\ncall SetFloatGameState(GAME_STATE_TIME_OF_DAY,12.)\nloop\nexitwhen k>26\ncall AtlasChat("-roads "+I2S(k))\ncall SurveyLog("road"+I2S(k),I2S(SurveyLast)+"|"+LoadStr(udg_NzLedger,-24800,k))\nset k=k+1\nendloop\n'
 for ix,*_ in workers:
  init+=f'set u=LoadUnitHandle(udg_NzLedger,-24803,{ix})\nset SurveyX[{ix}]=GetUnitX(u)\nset SurveyY[{ix}]=GetUnitY(u)\n'
 for k,(_,x,y,ex,ey) in enumerate(cases):
  init+=f"set u=CreateUnit(Player(PLAYER_NEUTRAL_PASSIVE),'hfoo',{x}.,{y}.,0.)\ncall SetUnitMoveSpeed(u,360.)\ncall SetUnitInvulnerable(u,true)\nset SurveyRunner[{k}]=u\ncall IssuePointOrder(u,\"move\",{ex}.,{ey}.)\n"
 init+='call TimerStart(CreateTimer(),.41,true,function SurveyTestTick)\nendfunction\n'
 j=j.replace('function main takes',log+body+init+'function main takes').replace('    call RunInitializationTriggers(  )','    call RunInitializationTriggers(  )\n    call TimerStart(CreateTimer(),6.,false,function SurveyTestStart)')
 p=here/(tag+'.j');p.write_bytes(enc(j));compilej(p)
 qa=root/f'NewWorldQA-{tag}.w3x';shutil.copyfile(candidate,qa);h=opened(qa,False);assert add(h,str(p),b'war3map.j',0x80000200,2,2);cl(h)
 (here/(tag+'.json')).write_text(json.dumps(dict(shots=shots,cases=cases)));print(cases)
if __name__=='__main__':make()

