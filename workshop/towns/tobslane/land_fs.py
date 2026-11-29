from models_fs import *
from scipy.ndimage import distance_transform_edt
def landscape():
 data=bytearray((inp/'war3map.w3e').read_bytes());a=np.frombuffer(data,np.uint8,offset=len(data)-481*481*7).reshape(481,481,7);prev=a.copy()
 yy,xx=np.ogrid[:481,:481];X=xx*128-30720;Y=yy*128-30720
 for r in groups:
  cx,cy=centers[r];x=X-cx;y=Y-cy;dry=(a[:,:,4]&0xc0)==0
  def paint(mask,t):
   mask=mask&dry;a[:,:,4][mask]=(a[:,:,4][mask]&240)|t
  def lane(a,b,width,t):
   dx=b[0]-a[0];dy=b[1]-a[1];k=np.clip(((x-a[0])*dx+(y-a[1])*dy)/(dx*dx+dy*dy),0,1)
   paint((x-a[0]-k*dx)**2+(y-a[1]-k*dy)**2<width**2,t)
  paint(((x/2380)**2+(y/1940)**2<1)&((a[:,:,4]&15)==15),4 if r==2 else 5)
  if r==2:
   shade=(x/2280)**2+(y/1860)**2<1
   v=np.sin(x/260+y/315)+.58*np.cos(y/170-x/350);paint(shade&(v>.23),5);paint(shade&(v<-.67),4)
   for start,end in [((-1950,-990),(-1000,-405)),((-1000,-405),(-520,40)),((-520,40),(-1180,1120)),((-520,40),(385,350)),((385,350),(820,610)),((820,610),(1500,575)),((-520,40),(-260,-525))]:lane(start,end,90,1)
   for k,(px,py) in enumerate(places[r]):paint(((x-px)/(290 if k<2 else 210))**2+((y-py)/172)**2<1,2 if k==1 else 1)
   bump=83*np.maximum(0,1-((x-1530)/870)**2-((y-830)/620)**2)**2
   bump-=58*np.maximum(0,1-((x+1540)/610)**2-((y+820)/460)**2)**2
   h=(a[:,:,0].astype(int)+256*a[:,:,1].astype(int))+np.where(dry,bump,0).astype(int);a[:,:,0]=h%256;a[:,:,1]=h//256
  else:
   for start,end,w,t in [((-1850,-795),(-650,-420),110,6),((-650,-420),(0,655),120,8),((0,655),(1270,-350),105,6),((1270,-350),(1860,-350),100,8),((-740,300),(686,300),74,8)]:lane(start,end,w,t)
   for k,(px,py) in enumerate(places[r]):
    ring=((x-px)/(310 if k!=2 else 405))**2+((y-py)/(190 if k!=2 else 290))**2
    paint(ring<1,8 if k!=1 else 1);paint((ring>.76)&(ring<1),6)
 (out/'war3map.w3e').write_bytes(data);return int(np.any(prev!=a,axis=2).sum())
def assets(s):
 units=parse((inp/'war3map.w3u').read_bytes());ud={v[1]:v for v in units[1]}
 for n in models:
  assert raw(n) not in ud;row=(ud['tH00'][0],raw(n),list(ud['tH00'][2]))
  patchrow(row,'unam',3,re.sub(r'(?<!^)([A-Z])',r' \1',n));patchrow(row,'umdl',3,'Townscape\\'+n+'.mdl');units[1].append(row)
 (out/'war3map.w3u').write_bytes(pack(units));b=bytearray((inp/'war3mapUnits.doo').read_bytes());src=bytes(b)
 extra=[];refits=[];occupied=[];tiles=landscape();template=[]
 def replace(m):
  x,y=map(float,m.group(2,3));r=reg(x,y)
  if r is None:return m[0]
  n=names[int(m[1][2:])];cx,cy=centers[r];dx=x-cx;dy=y-cy
  if r==2:
   if n=='ClanLodge':new='StoneDrums' if dx>1100 else 'MossKnoll'
   elif n=='GardenWell':new='MossKnoll' if dy>1050 else 'TrailBeacon'
   else:new=dict(Waystone='BoundaryOak',RoundTent='TrailLeanTo',DryingRack='HerbFrames',HallOfRoots='RefugeKitchen').get(n)
  else:new=dict(Shrine='SealChapterhouse' if dy>500 else 'GateChapel',Cloister='PilgrimHospice' if dx<0 and dy<500 else 'IncensePorch',Watchtower='VotiveTower',MarketStall='ReliefArcade',Croft='PilgrimHospice',Alehouse='IncensePorch',Barracks='ScriptureBarracks').get(n)
  occupied.append((x,y))
  if not new:return m[0]
  ix=[g.start() for g in re.finditer(m[1].encode(),src) if g.start()+111<=len(src) and math.dist(struct.unpack_from('<ff',src,g.start()+8),(x,y))<.1];assert len(ix)==1
  p=ix[0];template.append(src[p:p+111]);b[p:p+4]=raw(new).encode();refits.append((r,new,x,y,p));return m[0].replace(m[1],raw(new))
 s=pat.sub(replace,s)
 wp=bytearray((inp/'war3map.wpm').read_bytes());path=np.frombuffer(wp,np.uint8,offset=16).reshape(1920,1920)
 occupied.extend((float(x),float(y)) for x,y in re.findall(r"CreateUnit\(\s*p,\s*'[^']+',\s*([-\d.]+),\s*([-\d.]+)",s))
 def put(r,n,dx,dy,angle,scale,gap=90):
  cx,cy=centers[r]
  for rad in (0,64,128,210,295):
   for d in range(8 if rad else 1):
    x=cx+round(dx+rad*math.cos(d*math.tau/8));y=cy+round(dy+rad*math.sin(d*math.tau/8))
    if path[(y+30720)//32,(x+30720)//32]&2 or any(math.dist((x,y),v)<gap for v in occupied):continue
    occupied.append((x,y));extra.append((r,n,x,y,angle%360,scale));return x,y
  return None
 for k,(px,py) in enumerate(places[2]):
  for j,(dx,dy,n) in enumerate(([(-80,170,'RefugeKitchen'),(210,180,'TrailLeanTo'),(-260,45,'TrailLeanTo'),(-190,-165,'HerbFrames'),(180,-130,'TrailBeacon')],[(0,180,'TrollThrone'),(-270,20,'StoneDrums'),(220,20,'StoneDrums'),(-240,265,'MossKnoll'),(230,250,'MossKnoll')],[(0,135,'SnakeMouth'),(-210,15,'SerpentScreen'),(225,35,'SerpentScreen'),(180,210,'MossKnoll'),(-210,205,'MossKnoll')])[k]):
   assert put(2,n,px+dx,py+dy,0 if j==0 else 18*j-28,1.72 if j==0 else 1.12,115)
 for j in range(32):
  a=math.tau*j/32
  put(2,'BoundaryOak' if j%3 else 'MossKnoll',round(2000*math.cos(a)),round(1530*math.sin(a)),j*31,.94+(j%4)*.12,115)
 for k,(px,py) in enumerate(places[8]):
  for j,(dx,dy,n) in enumerate(([(-180,145,'PilgrimHospice'),(170,120,'ReliefArcade'),(-190,-125,'SixfoldLantern'),(180,-110,'IncensePorch')],[(0,80,'PrayerCircle'),(-240,145,'ScriptureBarracks'),(240,145,'ScriptureBarracks'),(-180,-115,'AngelPlinth'),(180,-115,'AngelPlinth')],[(0,-65,'PrayerCircle'),(-290,-105,'VotiveTower'),(290,-105,'VotiveTower'),(-190,150,'AngelPlinth'),(190,150,'AngelPlinth')])[k]):
   assert put(8,n,px+dx,py+dy,0 if j%2==0 else 350,1.46 if j==0 else 1.12,100)
 for j in range(10):
  for side in (-1,1):put(8,'SixfoldLantern',-620+j*66+side*96,-374+j*100-side*54,j*6,1.,53)
 # Shorten only the foreground trees obscuring the hollow and the goblin approach. Their roots and collision stay at their original coordinates.
 dd=bytearray((inp/'war3map.doo').read_bytes());treechanges=[]
 for ptr in range(16,len(dd)-8,50):
  x,y=struct.unpack_from('<ff',dd,ptr+8)
  if dd[ptr:ptr+4]!=b'LTlt':continue
  dx=x-centers[2][0];dy=y-centers[2][1]
  if ((dx+1520)/340)**2+((dy+910)/245)**2<1 or ((dx+1220)/220)**2+((dy-1060)/240)**2<1:
   sc=struct.unpack_from('<fff',dd,ptr+24);struct.pack_into('<fff',dd,ptr+24,sc[0]*.62,sc[1]*.62,sc[2]*.47);treechanges.append(ptr)
 assert treechanges;(out/'war3map.doo').write_bytes(dd)
 # Give substantial structures footprints. Keep small waymarks and open-sided art passable.
 for r,n,x,y,ang,sc in extra:
  if n not in ('SnakeMouth','TrollThrone','PilgrimHospice','ScriptureBarracks','IncensePorch','RefugeKitchen','BoundaryOak'):continue
  ix=(x+30720)//32;iy=(y+30720)//32;yy,xx=np.mgrid[iy-5:iy+6,ix-5:ix+6]
  xx=(xx*32+16-30720-x);yy=(yy*32+16-30720-y);a=math.radians(ang);ww,dd=(21,21) if n=='BoundaryOak' else (57,29)
  path[iy-5:iy+6,ix-5:ix+6][(abs(xx*math.cos(a)+yy*math.sin(a))<ww*sc)&(abs(-xx*math.sin(a)+yy*math.cos(a))<dd*sc)]|=10
 # Align both editor spawn points and the pre-existing faction registry with the new clearings.
 from scipy.ndimage import distance_transform_edt
 def clear(px,py):
  ix=(px+30720)//32;iy=(py+30720)//32;win=path[iy-12:iy+13,ix-12:ix+13];yy,xx=np.mgrid[:25,:25]
  ok=distance_transform_edt((win&2)==0)>2;cost=np.where(ok,(xx-12)**2+(yy-12)**2,1e6);a,c=np.unravel_index(cost.argmin(),cost.shape)
  assert ok[a,c];return (ix-12+c)*32-30704,(iy-12+a)*32-30704
 heroes={}
 for unit,coord,old,runtime in [('Orex',(1450,570),(-678.8,8110.8),'1380.,9095.'),('Odrt',(-1520,-945),(2158.4,9627.2),'-672.,9595.')]:
  x,y=clear(centers[2][0]+coord[0],centers[2][1]+coord[1]);heroes[unit]=[int(x),int(y)]
  hits=[g.start() for g in re.finditer(unit.encode(),src) if g.start()+16<len(src) and math.dist(struct.unpack_from('<ff',src,g.start()+8),old)<.15];assert len(hits)==1
  struct.pack_into('<ff',b,hits[0]+8,x,y);s=s.replace(f"'{unit}', {old[0]}, {old[1]},",f"'{unit}', {x}., {y}.,")
  assert s.count('SetUnitPosition(u,'+runtime+')')==1;s=s.replace('SetUnitPosition(u,'+runtime+')',f'SetUnitPosition(u,{x}.,{y}.)')
  # Revive on the same side of the forest as their original assignment.
  key='gg_unit_'+unit+('_0006' if unit=='Orex' else '_0016')
  s=s.replace('ReviveHeroLoc( '+key+', GetRandomLocInRect(gg_rct_spawning_trolls), false )',f'ReviveHero( {key}, {x}., {y}., false )')
 cmds=[]
 for j,(r,n,x,y,ang,sc) in enumerate(extra):
  v=bytearray(template[0]);v[:4]=raw(n).encode();struct.pack_into('<7f',v,8,x,y,0.,math.radians(ang),sc,sc,sc);struct.pack_into('<i',v,107,45000+j);b.extend(v)
  cmds+= [f"set u=CreateUnit(Player(PLAYER_NEUTRAL_PASSIVE),'{raw(n)}',{x}.,{y}.,{ang}.)",f'call BlzSetUnitFacingEx(u,{ang}.)',f'call SetUnitScale(u,{sc},{sc},{sc})']
 struct.pack_into('<I',b,12,struct.unpack_from('<I',src,12)[0]+len(extra));(out/'war3mapUnits.doo').write_bytes(b);(out/'war3map.wpm').write_bytes(wp)
 defs=[];calls=[]
 for j in range(0,len(cmds),48):
  name='FSScene'+str(j);defs.append('function '+name+' takes nothing returns nothing\nlocal unit u\n'+'\n'.join(cmds[j:j+48])+'\nset u=null\nendfunction\n');calls.append('    call ExecuteFunc("'+name+'")')
 s=s.replace('function TownBlock0 takes',''.join(defs)+'function TownBlock0 takes').replace('    call ExecuteFunc("TownBlock0")','\n'.join(calls)+'\n    call ExecuteFunc("TownBlock0")')
 (here/'layout.json').write_text(json.dumps(dict(refits=refits,extra=extra,adjust={},tiles=tiles,heroes=heroes,trees=treechanges)));return s,path

