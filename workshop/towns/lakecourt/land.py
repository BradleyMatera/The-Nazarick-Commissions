from project import *
from architecture_lake import models
from collections import Counter
from scipy.ndimage import label
raw=lambda n:'vL%02d'%models.index(n)
tours={4:[('Green Claw council',120,-365,1500),('Red Eye shrine',-760,765,1520),('Dragon Tusk drill bank',890,790,1590),('Delegation',0,0,1460),('Razor Tail ferry',1820,-415,1520),('Small Fang smokehouses',-1620,-625,1510)],5:[('Jircniv’s audience court',60,1180,1970),('Fluder’s academy',-1440,540,1710),('Knights and supply court',-1460,-920,1810),('Delegation',0,0,1460),('Arena terraces',1720,200,2110),('Workers’ exchange',30,-1000,1520)]}
pools=[(-130,-1120,205,100),(-575,-1090,130,90),(-1285,-230,130,100),(1690,-970,140,105),(-1865,-470,166,141),(2010,-510,170,262)]
def mask(x,y):
 result=False
 for cx,cy,w,h in pools:result=result|(((x-cx)/w)**2+((y-cy)/h)**2<1)
 result=result|((y>-550)&(y<1360)&(abs(x-(2025+83*np.sin((y+600)/255)))<108))
 result=result|((y>-460)&(y<1030)&(abs(x-(-1840+200*np.sin((y+300)/430)))<80))
 return result
def landscape():
 data=bytearray((inputs/'war3map.w3e').read_bytes());a=np.frombuffer(data,np.uint8,offset=len(data)-481*481*7).reshape(481,481,7);before=a.copy()
 yy,xx=np.ogrid[:481,:481];X=xx*128-30720;Y=yy*128-30720
 for r in (4,5):
  cx,cy=centers[r];x=X-cx;y=Y-cy
  def paint(area,t):area=area&((a[:,:,4]&0xc0)==0);a[:,:,4][area]=(a[:,:,4][area]&240)|t
  def lane(px,py,qx,qy,w,t):
   u=np.clip(((x-px)*(qx-px)+(y-py)*(qy-py))/max(1,(qx-px)**2+(qy-py)**2),0,1)
   paint((x-px-u*(qx-px))**2+(y-py-u*(qy-py))**2<w*w,t)
  if r==4:
   margin=(abs(x)<2170)&(abs(y)<1550);patch=np.sin(x/177.+y/240.)+.7*np.cos(y/109.)
   paint(margin&((a[:,:,4]&15)==15),4);paint(margin&(patch>1.03),5)
   for px,py,qx,qy in [(55,-300,-760,600),(55,-300,820,660),(55,-300,-1590,-610),(55,-300,1830,-445),(-770,590,-1610,-630)]:lane(px,py,qx,qy,83,1)
   for px,py,w,h in pools:
    paint(((x-px)/(w+115))**2+((y-py)/(h+110))**2<1,2)
   wet=mask(x,y);a[:,:,0][wet]=66;a[:,:,1][wet]=29;a[:,:,2][wet]=239;a[:,:,3][wet]=32;a[:,:,4][wet]=78;a[:,:,6][wet]=(a[:,:,6][wet]&240)|2
  else:
   for px,py,qx,qy,w,t in [(60,-1640,60,1250,143,8),(-2090,520,1670,520,140,6),(-1620,-1010,1120,-1010,118,6),(-1440,-1180,-1440,650,84,8),(800,-1060,1660,180,80,8)]:lane(px,py,qx,qy,w,t)
   paint((abs(x-70)<540)&(abs(y-1160)<280),8);paint((abs(x+1430)<330)&(abs(y-498)<230),6)
   ring=((x-1715)/490)**2+((y-192)/302)**2;paint(ring<1.04,1);paint((ring>.72)&(ring<1.03),14)
   paint((abs(x+1450)<435)&(abs(y+1100)<190),1)
   for sx in (-245,245):paint((abs(x-sx)<45)&(y>120)&(y<955),14)
 (out/'war3map.w3e').write_bytes(data)
 wp=bytearray((inputs/'war3map.wpm').read_bytes());path=np.frombuffer(wp,np.uint8,offset=16).reshape(1920,1920)
 axis=np.arange(1920)*32+16-30720;wx=axis[None,:]-centers[4][0];wy=axis[:,None]-centers[4][1];path[mask(wx,wy)]|=10
 return wp,int(np.any(before!=a,axis=2).sum())
def nearest(path,r,dx,dy):
 cx,cy=centers[r];classes,num=label((path&2)==0);major=np.bincount(classes.ravel())[1:].argmax()+1
 for dist in range(0,1200,32):
  for j in range(16):
   x=round(cx+dx+dist*math.cos(j*math.tau/16));y=round(cy+dy+dist*math.sin(j*math.tau/16));col=(x+30720)//32;row=(y+30720)//32
   if (classes[row-2:row+3,col-2:col+3]==major).all():return x,y
 raise ValueError((r,dx,dy))
def assets(s):
 units=parse((inputs/'war3map.w3u').read_bytes());ud={v[1]:v for v in units[1]}
 for n in models:
  assert raw(n) not in ud
  row=(ud['tH00'][0],raw(n),list(ud['tH00'][2]));patchrow(row,'unam',3,re.sub(r'(?<!^)([A-Z])',r' \1',n));patchrow(row,'umdl',3,'Townscape\\'+('ReedFishingCanoe' if n=='ReedCanoe' else n)+'.mdl');units[1].append(row)
 (out/'war3map.w3u').write_bytes(pack(units))
 b=bytearray((inputs/'war3mapUnits.doo').read_bytes());src=bytes(b);scene=[];base=[];refits=[];extra=[];adjust={}
 wp,tiles=landscape();path=np.frombuffer(wp,np.uint8,offset=16).reshape(1920,1920)
 em=dict(Keep='AudiencePalace',Palazzo='TriumphalGallery',CountingHouse='ImperialRegistry',Academy='MagicalAcademy',Cloister='ArchiveCourt',ImperialStand='BannerStand',Pavilion='TourneyPavilion',Merchant='CopperMarket',MarketStall='CopperMarket',Barracks='KnightCasern',Storehouse='GarrisonStores',Watchtower='SignalColumn',RoyalGate='ImperialGate')
 lake=dict(ReedHall='ReedCouncil',Quay='FerryLanding',ReedHut='StiltDwelling',DryingRack='SmokeRack',Lookout='DrumLookout')
 def swap(m):
  old=m[1];x,y=map(float,m.group(2,3));r=region(x,y)
  if r is None:return m[0]
  dx=x-centers[r][0];dy=y-centers[r][1];n=(em if r==5 else lake).get(names[int(old[2:])]);scene.append((x,y))
  if not n:return m[0]
  if n=='ReedCouncil' and dx<-450:n='RedEyeSanctuary'
  elif n=='ReedCouncil' and dy>600:n='DragonTuskLodge' if dx>575 else 'StiltDwelling'
  offsets=[v.start() for v in re.finditer(old.encode(),src) if v.start()+111<=len(src) and math.dist(struct.unpack_from('<ff',src,v.start()+8),(x,y))<.12];assert len(offsets)==1
  p=offsets[0];base.append(src[p:p+111]);b[p:p+4]=raw(n).encode()
  refits.append([r,n,x,y,p]);return m[0].replace(old,raw(n))
 s=pat.sub(swap,s)
 for k,rec in enumerate([v for v in refits if v[1]=='BannerStand']):
  r,n,px,py,p=rec
  slots=[j for j in range(16) if j not in (0,8,12)]
  assert len(slots)==len([v for v in refits if v[1]=='BannerStand'])
  a=slots[k]*math.tau/16
  nx=centers[5][0]+1720+round(560*math.cos(a));ny=centers[5][1]+200+round(438*math.sin(a))
  ang=round(math.degrees(math.atan2(math.sin(a)/438,math.cos(a)/560))-90)%360
  wide=round(math.hypot(560*math.sin(a),438*math.cos(a))*.393/201,3)
  adjust[p]=('SandArc',nx,ny,ang,(wide,1.,1.))
 for r,n,px,py,p in refits:
  if n in ('AudiencePalace','MagicalAcademy','ReedCouncil','RedEyeSanctuary'):
   factor={'AudiencePalace':1.69,'MagicalAcademy':1.4,'ReedCouncil':1.31,'RedEyeSanctuary':1.3}[n]
   angle=math.degrees(struct.unpack_from('<f',src,p+20)[0])
   adjust[p]=(n,px,py,angle,tuple(round(v*factor,3) for v in struct.unpack_from('<3f',src,p+24)))
 byxy={(raw(n),f'{px:.1f}',f'{py:.1f}'):(p,adjust[p]) for r,n,px,py,p in refits if p in adjust}
 def shift(m):
  key=(m[1],f'{float(m[2]):.1f}',f'{float(m[3]):.1f}')
  if key not in byxy:return m[0]
  p,(n,x,y,a,sc)=byxy[key];b[p:p+4]=raw(n).encode();struct.pack_into('<ff',b,p+8,x,y);struct.pack_into('<4f',b,p+20,math.radians(a),*sc)
  return f"set u=CreateUnit(Player(PLAYER_NEUTRAL_PASSIVE),'{raw(n)}',{x:.1f},{y:.1f},{a:.4f})\n    call BlzSetUnitFacingEx(u,{a:.4f})\n    call SetUnitScale(u,{sc[0]},{sc[1]},{sc[2]})"
 rx=r"set u=CreateUnit\(Player\(PLAYER_NEUTRAL_PASSIVE\),'(vL\d\d)',([-\d.]+),([-\d.]+),([-\d.]+)\)\s+call BlzSetUnitFacingEx\(u,[-\d.]+\)\s+call SetUnitScale\(u,[\d.]+,[\d.]+,[\d.]+\)"
 s=re.sub(rx,shift,s)
 assert all(raw(n).encode()==b[p:p+4] for p,(n,*_) in adjust.items())
 # Guard native actors, post clearances and pre-existing commission travel lanes.
 native=[(float(x),float(y)) for x,y in re.findall(r"CreateUnit\(\s*p,\s*'[^']+',\s*([-\d.]+),\s*([-\d.]+)",s)]
 posts=[(centers[4][0]+1248,centers[4][1]-352),(centers[5][0]-2304,centers[5][1]+2304)]
 def put(r,n,dx,dy,ang,sc,clear,water=False):
  cx,cy=centers[r];x=cx+int(dx);y=cy+int(dy);ix=(x+30720)//32;iy=(y+30720)//32
  if any(math.hypot(x-a,y-b)<clear for a,b in scene+native+posts):return False
  if path[iy,ix]&2 and not water:return False
  scene.append((x,y));extra.append([r,n,x,y,ang%360,sc]);return True
 for r,n,x,y,a in [(4,'SmallFangLodge',-1620,-625,18),(4,'RazorTailBoathouse',1820,-415,338)]:
  for dd in (0,96,192,288,384):
   if any(put(r,n,x+round(dd*math.cos(t)),y+round(dd*math.sin(t)),a,1.38,150) for t in [0,1.6,3.2,4.8]):break
  else:raise ValueError(n)
 for x,y in [(-1620,-625),(1800,-415),(-825,650),(820,680),(35,-365)]:
  for k,(dx,dy,n) in enumerate([(-258,132,'StiltDwelling'),(230,180,'StiltDwelling'),(370,-75,'StiltDwelling'),(-220,-170,'SmokeRack'),(170,-175,'FerryLanding'),(-385,-160,'StiltDwelling'),(99,309,'SmokeRack')]):put(4,n,x+dx,y+dy,14+k*26,1.1,125)
 for j,(x,y,w,h) in enumerate(pools):
  put(4,'FishWeir',x-45,y,11+j*29,1.20,34,True);put(4,'ReedCanoe',x+62,y,20+j*14,1.,38,True)
  for k in range(10):
   a=k*math.tau/10;put(4,'SedgeClump',x+(w+33)*math.cos(a),y+(h+30)*math.sin(a),k*37,1.15,40,True)
 for j in range(10):
  for side in (-1,1):put(5,'StandardPair',side*240,105+j*120,0,.92,80)
 for j in range(9):
  for row in (-1720,-395):put(5,'CopperMarket',-1210+j*305,row,12 if row==-395 else 175,.91,184)
 for j in range(8):
  a=j*math.tau/8;put(5,'SignalColumn',1715+570*math.cos(a),200+380*math.sin(a),j*45,.85,86)
 dood=(inputs/'war3map.doo').read_bytes();rows=[dood[j:j+50] for j in range(16,len(dood)-8,50)];keep=[]
 for row in rows:
  x,y=struct.unpack_from('<ff',row,8)
  if row[:4]==b'YOks' and region(x,y)==5:
   extra.append([5,'EaglePillar',round(x),round(y),270,1.08])
  else:keep.append(row)
 (out/'war3map.doo').write_bytes(dood[:12]+i(len(keep))+b''.join(keep)+dood[-8:])
 # New major buildings get actual ground footprints. Smaller props leave walkways open.
 for r,n,x,y,a,sc in extra:
  if n not in ('StiltDwelling','SmallFangLodge','RazorTailBoathouse','CopperMarket'):continue
  ix=(x+30720)//32;iy=(y+30720)//32
  yy,xx=np.mgrid[iy-5:iy+6,ix-5:ix+6];dx=xx*32+16-30720-x;dy=yy*32+16-30720-y;angle=math.radians(a)
  block=(abs(dx*math.cos(angle)+dy*math.sin(angle))<55*sc)&(abs(-dx*math.sin(angle)+dy*math.cos(angle))<28*sc)
  path[iy-5:iy+6,ix-5:ix+6][block]|=10
 cmds=[]
 for j,(r,n,x,y,a,sc) in enumerate(extra):
  v=bytearray(base[0]);v[:4]=raw(n).encode();struct.pack_into('<7f',v,8,x,y,0.,math.radians(a),sc,sc,sc);struct.pack_into('<i',v,107,43000+j);b.extend(v)
  cmds.extend([f"set u=CreateUnit(Player(PLAYER_NEUTRAL_PASSIVE),'{raw(n)}',{x}.,{y}.,{a}.)",f'call BlzSetUnitFacingEx(u,{a}.)',f'call SetUnitScale(u,{sc},{sc},{sc})'])
 struct.pack_into('<I',b,12,struct.unpack_from('<I',src,12)[0]+len(extra));(out/'war3mapUnits.doo').write_bytes(b);(out/'war3map.wpm').write_bytes(wp)
 funcs=[];calls=[]
 for j in range(0,len(cmds),60):
  name='LakeCourtBlock'+str(j);funcs.append('function '+name+' takes nothing returns nothing\nlocal unit u\n'+'\n'.join(cmds[j:j+60])+'\nset u=null\nendfunction\n');calls.append('    call ExecuteFunc("'+name+'")')
 s=s.replace('function TownBlock0 takes',''.join(funcs)+'function TownBlock0 takes').replace('    call ExecuteFunc("TownBlock0")','\n'.join(calls)+'\n    call ExecuteFunc("TownBlock0")')
 (work/'layout.json').write_text(json.dumps(dict(refits=refits,extra=extra,tiles=tiles,adjust=adjust)))
 return s,path
