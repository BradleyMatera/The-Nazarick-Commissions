from settle import *
import subprocess
styles={k:f'qW{j:02d}' for j,k in enumerate(models)}
candidate=here/'release.tmp'
notes={'Re-Estize':'Approach the royal precinct from the lower market. Two crossings serve the canal ward.','Arwintar':'The copper-roofed gates enclose the imperial registry, audience grounds and arena quarter.','E-Rantel':'Follow the radial streets through the three walls. The guild and cemetery occupy different wards.','Carne':'Grain is grown beyond the timber watchgates. The village common leads to the herb house and goblin watch.','Nazarick':'The tomb stands inland near Carne and the approaches to Tob.','Hoburns':'The peninsula road leads east through Debone toward the great wall.','Silksuntecks':'The southern road meets the Theocracy garrison and Scripture relief posts.','Imperial Castrum':'The imperial stronghold watches the approach above the Katze Plains.','Re-Robel':'Royal cargoes reach the Fresh Water Sea at this western quay.','Re-Uroval':'The northern port serves the road into the royal interior.','Prart':'The fortified port guards the north coast of the Roble peninsula.','Crescent Lake':'The crescent shore lies southwest of the Theocracy seat.','Sea City':'The cartographer marks a sea settlement off the far southeastern shore.'}
for n in places:
 if n not in notes:notes[n]='Watch the caravans bound for the passes of Azerlisia.' if n.startswith('Feo') else 'A frontier watch post controls this stretch of the Roble road.' if n in ('Kalinsha','Loyts') else 'An agricultural road settlement serves travellers between the larger towns.'
def stamp(a,p,p0,main,little,se,worldhandles):
 objects=parse((src/'war3map.w3u').read_bytes());ob={r[1]:r for r in objects[1]};template=ob['tH00']
 for n,k in styles.items():
  assert k not in ob;row=(template[0],k,list(template[2]));patchrow(row,'umdl',3,'Townscape\\'+n+'.mdl');patchrow(row,'unam',3,re.sub('(?<!^)([A-Z])',r' \1',n));objects[1].append(row)
 (out/'war3map.w3u').write_bytes(pack(objects));imp=(src/'war3map.imp').read_bytes();assets=['Townscape\\'+n+'.mdx' for n in styles]
 from parchment import make as textures
 assets+=textures()+['Townscape\\\\HarvestEarth.blp']
 assert all(z(n) not in imp for n in assets)
 (out/'war3map.imp').write_bytes(imp[:4]+i(struct.unpack_from('<I',imp,4)[0]+len(assets))+imp[8:]+b''.join(b'\r'+z(n) for n in assets))
 j=(src/'war3map.j').read_text(encoding='utf8');text=j
 def edit(a,b):
  nonlocal text
  assert text.count(a)==1,a;text=text.replace(a,b)
 u=(src/'war3mapUnits.doo').read_bytes();pre=u.index(b'tH00');sample=u[pre:pre+111];assert abs(struct.unpack_from('<f',sample,8)[0])<31000
 rows=[];clauses=[]
 for ix,(n,x,y,ang,sx,sy,sz) in enumerate(se['placements']):
  obj=styles[n];unit=bytearray(sample);unit[:4]=obj.encode();struct.pack_into('<7f',unit,8,x,y,0,math.radians(ang),sx,sy,sz);struct.pack_into('<i',unit,107,190000+ix);rows.append(unit)
  clauses.append(f"set u=CreateUnit(Player(PLAYER_NEUTRAL_PASSIVE),'{obj}',{x:.2f},{y:.2f},{ang:.2f})\ncall SetUnitX(u,{x:.2f})\ncall SetUnitY(u,{y:.2f})\ncall BlzSetUnitFacingEx(u,{ang:.2f})\ncall SetUnitScale(u,{sx:.4f},{sy:.4f},{sz:.4f})")
 (out/'war3mapUnits.doo').write_bytes(u[:12]+i(len(rows)+struct.unpack_from('<I',u,12)[0])+u[16:]+b''.join(rows))
 functions=[];calls=[]
 for start in range(0,len(rows),16):
  name='WorldSurveyBlock'+str(start//16);functions.append(f'function {name} takes nothing returns nothing\nlocal unit u\n'+'\n'.join(clauses[start:start+16])+'\nset u=null\nendfunction\n');calls.append('    call ExecuteFunc("'+name+'")')
 edit('function TownBlock0 takes',''.join(functions)+'function TownBlock0 takes')
 edit('    call ExecuteFunc("TownBlock0")','\n'.join(calls)+'\n    call ExecuteFunc("TownBlock0")')
 valid=label((p&2)==0)[0];counts=np.bincount(valid.ravel());primary=int(counts[1:].argmax()+1)
 def safe(x,y):return valid[int((y+30720)/32),int((x+30720)/32)]==primary
 bad=[]
 for n,(x,y) in se['arrivals'].items():
  if n=='Sea City':continue
  if not any(safe(x+dx,y+dy) for dx in range(-320,321,64) for dy in range(-320,321,64)):bad.append(n)
 assert not bad,bad
 oldcc=label((p0&2)==0)[0];oldmajor=int(np.bincount(oldcc.ravel())[1:].argmax()+1)
 harmed=[]
 for x,y in worldhandles:
  iy,ix=int((y+30720)/32),int((x+30720)/32)
  if not 0<ix<1919 or not 0<iy<1919:continue
  if oldcc[iy,ix]==oldmajor and valid[iy,ix]!=primary:harmed.append((x,y))
 assert not harmed,('isolated existing units',harmed[:20])
 jobs=[];defs=[];seeds=[]
 for ix,(n,(x,y)) in enumerate(se['arrivals'].items(),1):
  def lit(f,s):return f'call SaveStr(udg_NzLedger,-24800,{f},"{s}")'
  seeds += [lit(ix,n),lit(40+ix,notes[n]),f'call SaveReal(udg_NzLedger,-24801,{ix},{x}.)',f'call SaveReal(udg_NzLedger,-24802,{ix},{y}.)']
  if ix<=7 or n in ('Sea City','Feo Jera'):continue
  # Choose two unobstructed points beside this actual road, and require a passable corridor between them.
  found=None
  for rad in (200,320,130,440):
   for phi in range(0,360,20):
    vx,vy=math.cos(math.radians(phi)),math.sin(math.radians(phi))
    px,py=round(x+vx*rad),round(y+vy*rad)
    qx,qy=round(px-vy*225),round(py+vx*225)
    if all(safe(px+(qx-px)*k/8,py+(qy-py)*k/8) for k in range(9)) and all(math.dist((px,py),(bx,by))>100 for _,bx,by,*_ in se['placements']):found=px,py,qx,qy;break
   if found:break
  if found:
   px,py,qx,qy=found;raw='hrif' if n.startswith('Feo') else 'hfoo' if n in ('Imperial Castrum','Kalinsha','Loyts') else ('nvil' if ix%2 else 'nvlw')
   name=(n+' stone surveyor' if raw=='hrif' else n+' gate watch' if raw=='hfoo' else n+' wharf keeper' if n in ('Prart','Re-Robel','Re-Uroval') else n+' market carrier')
   jobs.append((ix,name,px,py,qx,qy));seeds.extend([f"set u=CreateUnit(Player(PLAYER_NEUTRAL_PASSIVE),'{raw}',{px}.,{py}.,248.)",f'call BlzSetUnitName(u,"{name}")','call SetUnitInvulnerable(u,true)','call SetUnitAcquireRange(u,0.)',f'call SaveUnitHandle(udg_NzLedger,-24803,{ix},u)',f'call SaveInteger(udg_NzLedger,GetHandleId(u),-24804,{ix})'])
   for key,v in enumerate(found):seeds.append(f'call SaveReal(udg_NzLedger,{-24805-key},{ix},{v}.)')
 runtime='''function WorldSurveyShift takes nothing returns nothing
local integer ix=1
local integer lap=LoadInteger(udg_NzLedger,-24800,98)+1
local integer key
local unit u
call SaveInteger(udg_NzLedger,-24800,98,lap)
loop
 exitwhen ix>26
 set u=LoadUnitHandle(udg_NzLedger,-24803,ix)
 if u!=null and GetWidgetLife(u)>.405 then
  set key=-24805-2*ModuloInteger(ix+lap,2)
  call IssuePointOrder(u,"move",LoadReal(udg_NzLedger,key,ix),LoadReal(udg_NzLedger,key-1,ix))
 endif
 set ix=ix+1
endloop
set u=null
endfunction
function WorldSurveyRead takes integer ix returns nothing
local real x
local real y
local real d
local real best=100000000000.
local integer j=1
if ix<1 or ix>26 then
 loop
  exitwhen j>26
  set x=LoadReal(udg_NzLedger,-24801,j)-GetUnitX(gg_unit_U000_0163)
  set y=LoadReal(udg_NzLedger,-24802,j)-GetUnitY(gg_unit_U000_0163)
  set d=x*x+y*y
  if d<best then
   set best=d
   set ix=j
  endif
  set j=j+1
 endloop
endif
set x=LoadReal(udg_NzLedger,-24801,ix)
set y=LoadReal(udg_NzLedger,-24802,ix)
call PingMinimapEx(x,y,4.,232,192,98,false)
call NzSay(I2S(ix)+". "+LoadStr(udg_NzLedger,-24800,ix)+" | "+LoadStr(udg_NzLedger,-24800,40+ix))
endfunction
'''
 from parchment import runtime as chart_runtime
 runtime+=chart_runtime()
 runtime+='function WorldSurveySeed takes nothing returns nothing\nlocal unit u\n'+'\n'.join(seeds)+'\ncall TimerStart(CreateTimer(),17.,true,function WorldSurveyShift)\ncall CreateQuestBJ(bj_QUESTTYPE_OPT_DISCOVERED,"Roads of the New World","Open -worldmap to inspect the supplied New World chart. Type -roads for your nearest mapped place, or -roads 1 through -roads 26 to ping a destination. Select a local gate watch, porter or wharf keeper for directions. The Commission Field Guide has the numbered road chart.","ReplaceableTextures\\\\CommandButtons\\\\BTNMap.blp")\nset u=null\nendfunction\n'
 assert len(places)==26
 edit('function FWDeliver takes',runtime+'function FWDeliver takes')
 edit('    if cmd=="-relief" then','    if cmd=="-worldmap" then\n        call SurveyChart()\n    elseif cmd=="-roads" then\n        call WorldSurveyRead(n)\n    elseif cmd=="-relief" then')
 edit('    call AtlasSeed()','    call AtlasSeed()\n    call ExecuteFunc("WorldSurveySeed")')
 audience='function WorldAudience takes nothing returns nothing\n    local unit u=GetTriggerUnit()\n    local integer work=LoadInteger(udg_NzLedger,GetHandleId(u),-24501)\n    if'
 edit(audience,audience+' LoadInteger(udg_NzLedger,GetHandleId(u),-24804)>0 then\n        call WorldSurveyRead(LoadInteger(udg_NzLedger,GetHandleId(u),-24804))\n    elseif')
 (out/'war3map.j').write_bytes(enc(text));compilej(out/'war3map.j')
 wc=(src/'war3map.wct').read_bytes();k=wc.index(b'function NzSay ');body=enc(text[text.index('function NzSay '):text.index('function InitCustomTriggers ')].strip())+bytes(1)
 (out/'war3map.wct').write_bytes(wc[:k-4]+i(len(body))+body)
 (here/'workers.json').write_text(json.dumps(jobs));print('residents',len(jobs),'roadstops',len(places),'props',len(rows),'connected legacy actors',len(worldhandles),'gates',len(se['gates']),'fields',len(se['fields']),se['districts'])
def run():
 a,p,p0,m,l,protected,actors_=build();se=develop(a,p,p0,m,l,protected,actors_);stamp(a,p,p0,m,l,se,actors_)
 e=(src/'war3map.w3e').read_bytes();(out/'war3map.w3e').write_bytes(e[:109]+a.tobytes());(out/'war3map.wpm').write_bytes((src/'war3map.wpm').read_bytes()[:16]+p.tobytes())
 from chart import draw
 draw(a,m,l,se)
 assert sha(active)==(here/'seed').read_text()
 shutil.copyfile(active,candidate);h=opened(candidate,False)
 try:
  for f in out.rglob('*'):
   if f.is_file():assert add(h,str(f),str(f.relative_to(out)).encode(),0x80000200,2,2),f
 finally:cl(h)
if __name__=='__main__':run()

