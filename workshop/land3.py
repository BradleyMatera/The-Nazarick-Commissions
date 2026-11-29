from courtlib import *
from regions3 import *
side=448;n=449;offset=-28672
Y,X=np.mgrid[:n,:n];wx=X*128+offset;wy=Y*128+offset;rng=np.random.default_rng(727)
def ellipse(x,y,rx,ry):return ((wx-x)/rx)**2+((wy-y)/ry)**2
def dist(paths):
 d=np.full((n,n),1e6)
 for pts in paths:
  for (x,y),(a,b) in zip(pts,pts[1:]):
   dx=a-x;dy=b-y;t=np.clip(((wx-x)*dx+(wy-y)*dy)/(dx*dx+dy*dy),0,1)
   d=np.minimum(d,np.hypot(wx-x-t*dx,wy-y-t*dy))
 return d
from scipy.ndimage import gaussian_filter, map_coordinates
def grain(scale):
 m=max(4,round(n/scale));g=rng.normal(size=(m,m));a=map_coordinates(g,[Y*(m-1)/(n-1),X*(m-1)/(n-1)],order=3)
 return (a-a.mean())/a.std()
no=.72*grain(22)+.39*grain(8)+.18*grain(3)+.21*grain(58)
roads=dist(roadpaths)
rim=dist([[(-7400,28200),(-3200,25500),(1200,24300),(7500,20900),(9000,17300),(11500,14700),(10400,11800),(8500,9700)]])
mount=np.maximum(0,1-rim/3600)**1.5*(1+.22*no)
hills=np.maximum(0,1-ellipse(-12000,-11000,11000,5500))*(1+.4*no)
fore=(ellipse(1800,10000,10300,8400)<1+.075*no);elven=ellipse(7800,-22000,10000,5400)<1+.08*no
katze=ellipse(8800,-7100,10200,6800)<1+.09*no
lake=np.minimum(ellipse(1600,18300,2800,3900),ellipse(2450,15500,2100,1900))
lake=np.minimum(lake,ellipse(2100,20250,3700,3100))
coast=wx<(-24500+1300*np.sin(wy/2450)+2000*np.cos(wy/8500))
bay=(ellipse(-24200,-14500,11200,3500)<1+.07*no)|(ellipse(-27200,-2600,5900,3200)<1+.04*no)
gulf=ellipse(28200,-19700,6700,14100)<1+.04*no
river=dist([[(-1400,20100),(-3600,17700),(-5300,15300),(-6700,12600),(-7200,9800),(-9200,7600),(-10000,4500),(-12700,2100),(-14700,-600),(-17200,-2000),(-20800,-3100),(-27000,-2600)]])
shore=(lake<1+.035*no)|coast|bay|gulf|(river<205+30*no)
siteD=np.minimum.reduce([np.hypot(wx-x,wy-y) for name,x,y,*_ in sites])
water=shore&(roads>300)&(siteD>1400)
high=23+11*no+12*np.sin(wx/4100)*np.cos(wy/5700)+900*mount+170*hills
level=np.minimum(np.clip((roads-250)/680,0,1),np.clip((siteD-950)/1000,0,1))
high=22+(high-22)*level
high[water]=-120-np.clip((1-lake[water])*45,0,80)
# Terrain uses actual Warcraft terrain tiles across the western farmlands, stone plazas, snow and eastern wastes.
tiles=[b'Ldrt',b'Ldro',b'Ldrg',b'Lrok',b'Lgrs',b'Lgrd',b'Yrtl',b'Ybtl',b'Ygsb',b'Nsnw',b'Nice',b'Vcrp',b'Ddrt',b'Dbrk',b'Zsan',b'Adrg']
tile=np.where(no>.8,5,4);tile=np.where(fore|elven,np.where(no>.28,5,15),tile);tile=np.where(katze,np.where(no>.2,2,12),tile);tile=np.where(mount>.20,3,tile);tile=np.where((mount>.55)|(wy>24800)&(mount>.18),9,tile);tile=np.where(water,14,tile)
tile=np.where(roads<185,1,tile);tile=np.where(roads<100,0,tile)
def roadgrid(x,y,rad):
 dx=abs(wx-x);dy=abs(wy-y);return (dx<rad)&(dy<rad)&((dx<160)|(dy<160)|((dx%768)<120)|((dy%768)<120))
for j,(name,x,y,*_) in enumerate(sites):
 d=np.hypot(wx-x,wy-y)
 if j in (1,5,6,7,8,9,10,11,12):
  size={1:2400,5:2300,6:2350,7:1780}.get(j,1550)
  urban=(d<size*(1+.06*no));tile[urban]=8 if j!=7 else 13
  tile[roadgrid(x,y,size)&urban]=6 if j!=7 else 7
  if j==1:
   for r in (950,1580,2250):tile[(abs(d-r)<105)]=6
  if j==7:tile[(abs(wx-x)<350)&(abs(wy-y)<1520)]=7
 if j==0 or j==6:
  for a,b in [(1200,900),(-1600,-1150),(1700,-1500)]:
   farm=(abs(wx-x-a)<650)&(abs(wy-y-b)<390)&(roads>380)
   tile[farm]=np.where((Y[farm]%3)==0,1,11)
tile[(water==False)&(lake<1.14)&(roads>300)&(siteD>1400)]=2
height=np.clip(8192+high*4,0,65535).astype(np.uint16)
edge=(X<6)|(X>side-6)|(Y<5)|(Y>side-8)
field=np.zeros((n,n,7),np.uint8);field[:,:,0]=height%256;field[:,:,1]=height//256;field[:,:,2]=0;field[:,:,3]=32+64*edge.astype(np.uint8);field[:,:,4]=tile+64*water.astype(np.uint8);field[:,:,5]=rng.integers(0,16,(n,n));field[:,:,6]=2
emit('war3map.w3e',b'W3E!'+i(11)+b'L'+i(1)+i(len(tiles))+b''.join(tiles)+i(2)+b'CLdiCLgr'+struct.pack('<IIff',n,n,offset,offset)+field.tobytes())
path=np.full((side,side),64,np.uint8);path[water[:-1,:-1]]=10;path[((mount>.68)&(roads>550)&(siteD>1500))[:-1,:-1]]=74;path[edge[:-1,:-1]]=206
pf=np.repeat(np.repeat(path,4,axis=0),4,axis=1)
dood=[];used=set();random.seed(3412)
def put(raw,x,y,scale=1,rot=0,var=0,block=False):
 if abs(x)>27500 or abs(y)>27500:return
 k=(round(x/60),round(y/60))
 if k in used:return
 used.add(k);dood.append(struct.pack('<4sI7fBBiiI',raw.encode(),var,x,y,0.,rot,scale,scale,scale,2,255,-1,0,100+len(dood)))
 if block:
  iy=int((y-offset)/32);ix=int((x-offset)/32);pf[iy-1:iy+2,ix-1:ix+2]|=10
for k in range(30000):
 a=random.randrange(7,side-8);b=random.randrange(7,side-8);x=float(wx[b,a])+random.uniform(-53,53);y=float(wy[b,a])+random.uniform(-53,53)
 if siteD[b,a]<2250 or roads[b,a]<540 or edge[b,a]:continue
 if water[b,a]:
  if .78<lake[b,a]<1.1 and k%9==0:put('LPcw',x,y,.85)
 elif mount[b,a]>.33 and k%3==0:put('LRrk',x,y,random.uniform(1,2.4),random.random()*6.28,random.randrange(4))
 elif (fore[b,a] or elven[b,a] or (no[b,a]>1.15 and not katze[b,a])) and no[b,a]>-.85:
  put('ATtr' if elven[b,a] else 'LTlt',x,y,random.uniform(.88,1.4),random.random()*6.28,random.randrange(4),True)
 elif katze[b,a] and no[b,a]>.9 and k%7==0:put('ASbc',x,y,.8,random.random()*6.28)
 elif k%25==0:put('LRrk' if k%2 else 'LPrs',x,y,.75,random.random()*6.28)
for j,(name,x,y,*_) in enumerate(sites):
 if j in (1,5,6,7,8,9,10,11,12):
  ring=1950 if j in (1,5,6) else 1220
  for k in range(32) if j in (1,7) else range(0):
   ang=k*2*math.pi/32
   if k%8 in (0,1,7):continue
   put('JSco' if j==7 else 'YSco',x+ring*math.cos(ang),y+ring*math.sin(ang),1.15,ang)
  for L in [-1,1]:
   for k in range(-4,5):
    if k:put('AObr' if j==7 else 'LOlp',x+L*260,y+k*335,.95)
  if j!=7:put('YOfn',x+550,y+480,1.18)
  else:
   for side0 in (-1,1):
    put('KOst',x+side0*550,y+180,1.5);put('IOsl',x+side0*850,y-860,1.4)
 if j in (0,6):
  put('LSwm',x+1580,y+970,1.1);put('LOch',x+1050,y+750,.9);put('LOhb',x-1300,y-1050,1.)
 if j in (2,4,13,14):
  for k in range(7):put('AObr' if j==13 else 'LOlp',x+620*math.cos(k*.9),y+520*math.sin(k*.9),.85)
 if j==3:
  for k in range(14):put('JSco' if k%4==0 else 'JSax',x+2000+random.uniform(-750,750),y+random.uniform(-980,980),random.uniform(.65,1.1),random.random()*6)
# Continuous districts and recognizable approaches. Leave road crossings open through every wall.
def localprop(j,raw,dx,dy,scale=1.,angle=0.,blocked=False):
 sx,sy=sites[j][1:3];put(raw,sx+dx,sy+dy,scale,angle,0,blocked)
def rampart(j,r,skip):
 sx,sy=sites[j][1:3];count=round(2*math.pi*r/170)
 for k in range(count):
  a=2*math.pi*k/count;dx,dy=r*math.cos(a),r*math.sin(a);x,y=sx+dx,sy+dy
  if any(abs(math.atan2(math.sin(a-dir),math.cos(a-dir)))<w for dir,w in skip):continue
  ix,iy=int((x-offset)/128),int((y-offset)/128)
  if roads[iy,ix]<380:continue
  localprop(j,'YSw0',dx,dy,1.35,a+math.pi*.5,True)
for rad in (950,1580,2250):rampart(1,rad,[(.0,.19),(1.6,.19),(3.13,.19),(4.75,.19)])
for x,y in [(-1650,1020),(-1260,1100),(1400,520),(1180,510)]:localprop(1,'YOec',x,y,1.3,.25)
for i in range(7):
 for sign in (-1,1):
  localprop(5,'YOks' if i in (0,6) else 'YOlp',sign*430,-1200+i*355,1.15,math.pi*(sign+1)/2)
  localprop(6,'YSw0',sign*(850+i*155),1150,1.2,0,True)
for i in range(5):
 localprop(0,'LSgr',950+i*260,1270,1.08)
 localprop(0,'VOfl',-1190+i*220,-1420,1.15)
 localprop(8,'AOob',math.cos(i*1.257)*820,math.sin(i*1.257)*820,1.6)
 localprop(10,'GSah',-900+i*460,1500,1.4,0)
 localprop(12,'LSst',-1350+i*680,1470,1.15)
 localprop(14,'AOgs',math.cos(i*1.257)*1090,math.sin(i*1.257)*1090,1.2)
for j in [2,4,10,13,14]:
 for i in range(38):
  a=random.random()*6.283;r=random.uniform(1400,2250);dx=r*math.cos(a);dy=r*math.sin(a);sx,sy=sites[j][1:3];iy,ix=int((sy+dy-offset)/128),int((sx+dx-offset)/128)
  if roads[iy,ix]>450 and not water[iy,ix]:localprop(j,'LRrk' if j in (10,13) else 'ATtr' if j==14 else 'LTlt',dx,dy,random.uniform(.75,1.5),a)
for j in [4,9]:
 x,y=sites[j][1:3]
 cells=np.argwhere(water & (np.hypot(wx-x,wy-y)<4100))
 if len(cells):
  cells=sorted(cells,key=lambda c:float((wx[tuple(c)]-x)**2+(wy[tuple(c)]-y)**2))
  for k in range(min(6,len(cells)//12)):
   by,bx=cells[k*12];put('NWsp' if j==9 and k in (2,4) else 'NWrw',float(wx[by,bx]),float(wy[by,bx]),1.1 if j==9 else .85,k*.29)
for k in range(-15,16):
 if -2<=k<=2:continue
 localprop(9,'YSw0',1800,k*175,1.35,math.pi/2,True)
for k in range(13):
 localprop(3,'LOsw' if k%3 else 'LSst',-1600+k*270,1650+260*math.sin(.61*k),1.+.3*(k%2),.24*k)
for k in range(6):
 localprop(7,'KOst' if k in (0,5) else 'IOob',(-1 if k%2 else 1)*475,1030-(k//2)*460,1.35)
for j in (5,6,9,11):
 for k in range(6):
  a=k*.92+.6;localprop(j,'YOec',math.cos(a)*1080,math.sin(a)*1240,.9,a)


from objects import i
emit('war3map.doo',b'W3do'+i(8)+i(11)+i(len(dood))+b''.join(dood)+i(0)+i(0))
emit('war3map.wpm',b'MP3W'+i(0)+i(side*4)+i(side*4)+pf.tobytes());emit('war3map.shd',bytes(side*side*16))
# Terrain-derived minimap, shaded using actual elevation with coastlines, road junctions and named settlement markers in the atlas.
pal=np.array([(152,123,79),(129,104,61),(127,120,85),(117,126,126),(116,145,80),(73,114,73),(161,154,132),(87,86,108),(132,141,109),(205,214,216),(158,203,213),(174,157,85),(105,92,88),(51,53,74),(164,153,115),(67,102,68)],float)
dy,dx=np.gradient(high);shade=np.clip(-dx*.018+dy*.012,-.34,.37)
rgb=pal[tile]*(1+shade[:,:,None])+no[:,:,None]*5
rgb[water]=np.stack([49+5*no,102+5*no,136+4*no],axis=2)[water]
rgb[(roads<120)&~water]=[178,156,107]
atlas=Image.fromarray(np.uint8(np.clip(rgb,0,255))[::-1].copy())
mini=atlas.resize((256,256),Image.Resampling.LANCZOS);emit('war3mapMap.blp',blp(mini))
atlas.resize((1000,1000),Image.Resampling.LANCZOS).save('court/terrain.png')
# All actors, towns, lobby start markers and trigger rectangles are relocated through the same mapping.
anchors=[((5200,5500),(1600,2400),.75),((-12400,12500),(-4100,-3400),1.85),((12200,-10500),(5200,1900),.54),((-12500,-12500),(19600,-16100),.95),((4100,12100),(17700,8800),2.0),((-7300,-4300),(-750,8100),.9),((-1600,-3800),(2100,9600),.95),((1800,20),(260,10800),1.),((-13200,-1500),(-15100,8600),1.)]
def warp(x,y):
 (ox,oy),(nx,ny),s=min(anchors,key=lambda z:(x-z[0][0])**2+(y-z[0][1])**2)
 return nx+(x-ox)*s,ny+(y-oy)*s
units=bytearray(source('war3mapUnits.doo'));js=source('war3map.j').decode('utf8');occ={};placements=[]
def newunit(m):
 pre,uid,xs,ys=m.groups();x=float(xs);y=float(ys);xb,yb=warp(x,y)
 key=(uid,round(x,1),round(y,1));match=None
 for pos0 in re.finditer(uid.encode(),units):
  p=pos0.start()
  if p+16<=len(units):
   ox,oy=struct.unpack_from('<ff',units,p+8)
   if abs(ox-x)<.065 and abs(oy-y)<.065:match=p;break
 if match is None:return m[0]
 cx,cy=int((xb-offset)/32),int((yb-offset)/32)
 for dd in range(0,1000,80):
  good=False
  for k in range(12):
   xx=xb+dd*math.cos(k*.525);yy=yb+dd*math.sin(k*.525);ix,iy=int((xx-offset)/32),int((yy-offset)/32)
   if 0<=ix<pf.shape[1] and 0<=iy<pf.shape[0] and not pf[iy,ix]&2 and (int(xx/100),int(yy/100)) not in occ:
    xb,yb=xx,yy;good=True;break
  if good:break
 occ[(int(xb/100),int(yb/100))]=1;struct.pack_into('<ff',units,match+8,xb,yb);placements.append((uid,xb,yb))
 return f"{pre}'{uid}', {xb:.1f}, {yb:.1f}"
js=re.sub(r"(= CreateUnit\( p, )'([^']{4})', (-?\d+\.\d+), (-?\d+\.\d+)",newunit,js)
assert len(placements)>250,len(placements)
# Editor start locations are actual placement records; JASS start locations are independently regenerated here.
for m in list(re.finditer(b'sloc',units)):
 pos=m.start();x,y=struct.unpack_from('<ff',units,pos+8);xx,yy=warp(x,y);struct.pack_into('<ff',units,pos+8,xx,yy)
emit('war3mapUnits.doo',units)
def startloc(m):
 a,b=warp(float(m[2]),float(m[3]));return m[1]+f'{a:.1f}, {b:.1f}'
js=re.sub(r'(DefineStartLocation\( \d+, )(-?[\d.]+), (-?[\d.]+)',startloc,js)
r=bytearray(source('war3map.w3r'));p=8;rects={}
for k in range(struct.unpack_from('<I',r,4)[0]):
 x,y,xx,yy=struct.unpack_from('<4f',r,p);en=r.index(0,p+16);name=r[p+16:en].decode();c,d=warp((x+xx)/2,(y+yy)/2);w=(xx-x)/2;h=(yy-y)/2
 if name=='spawning trolls':c,d=sites[2][1:3];w,h=4200,2300
 if name=='Region 031':c,d=sites[7][1:3];w,h=1800,1750
 if name=='Region 032':c,d=0,0;w,h=25600,25500
 box=(c-w,d-h,c+w,d+h);rects[name.replace(' ','_')]=box;struct.pack_into('<4f',r,p,*box);p=r.index(0,en+9)+5
assert p==len(r)
emit('war3map.w3r',r)
js=re.sub(r'(set gg_rct_(\w+) = Rect\( )[^)]*',lambda m:m[1]+', '.join(f'{v:.1f}' for v in rects[m[2]])+' ',js)
js=re.sub(r'call SetCameraBounds\([^\n]+',r'call SetCameraBounds( -27904.+GetCameraMargin(CAMERA_MARGIN_LEFT),-28032.+GetCameraMargin(CAMERA_MARGIN_BOTTOM),27904.-GetCameraMargin(CAMERA_MARGIN_RIGHT),27648.-GetCameraMargin(CAMERA_MARGIN_TOP),-27904.+GetCameraMargin(CAMERA_MARGIN_LEFT),27648.-GetCameraMargin(CAMERA_MARGIN_TOP),27904.-GetCameraMargin(CAMERA_MARGIN_RIGHT),-28032.+GetCameraMargin(CAMERA_MARGIN_BOTTOM) )',js)
info=bytearray(source('war3map.w3i'));cp=info.index(b'TRIGSTR_018\0')+12;struct.pack_into('<8f',info,cp,-27392,-27904,27392,27392,-27392,27392,27392,-27904);struct.pack_into('<ii',info,cp+48,436,436)
# W3I v25 player records store the starting camera positions.
pos=cp+61
for _ in range(4):pos=info.index(0,pos)+1
pos+=4
for _ in range(4):pos=info.index(0,pos)+1
pos+=4+12+4+4
pos=info.index(0,pos)+1;pos+=1+4
count=struct.unpack_from('<I',info,pos)[0];assert count==8,(pos,count);pos+=4
for _ in range(count):
 pos+=16;pos=info.index(0,pos)+1;x,y=struct.unpack_from('<ff',info,pos);struct.pack_into('<ff',info,pos,*warp(x,y));pos+=16
emit('war3map.w3i',info)
# Coordinate markers use normalized minimap coordinates.
mmp=bytearray(source('war3map.mmp'))
for pos in range(8,len(mmp),16):
 ix,iy=struct.unpack_from('<ii',mmp,pos+4);wx0=-14336+(ix/256)*28672;wy0=-14336+((256-iy)/256)*28672;u,v=warp(wx0,wy0);struct.pack_into('<ii',mmp,pos+4,round((u-offset)/57344*256),round(256-(v-offset)/57344*256))
emit('war3map.mmp',mmp)
Path('court/world.j').write_text(js,encoding='utf8')
print('terrain',side,'doodads',len(dood),'relocated actors',len(placements))




