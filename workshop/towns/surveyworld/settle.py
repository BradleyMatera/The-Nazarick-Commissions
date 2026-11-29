from ground import *
from assets import models
def develop(a,p,p0,main,little,protected,actors_):
 terrain=a[:,:,4];placed=[];walls=[];gates=[];crofts=[];arrivals={};districts=[]
 script=(src/'war3map.j').read_text(encoding='utf8')
 centers_=[tuple(s[1:3]) for s in sites]
 stops=actors_[:]
 # Keep station stops and unit destinations around the live districts open.
 for f in re.findall(r'function (?:FSPost|LKPost|StreetSeed).*?endfunction',script,re.S):
  xs=re.findall(r'SaveReal\(udg_NzLedger,[^,]+,1[0-3],([-\d.]+)\)',f)
  ys=re.findall(r'SaveReal\(udg_NzLedger,[^,]+,1[4-7],([-\d.]+)\)',f)
  stops.extend((float(x),float(y)) for x,y in zip(xs,ys))
 kdt=cKDTree(stops);old=(src/'war3map.doo').read_bytes();decor=list(struct.iter_unpack('<4sI7fBBiiI',old[16:-8]))
 def add(n,x,y,ang=0,sx=1,sy=None,sz=None):
  placed.append((n,round(x,2),round(y,2),round(ang%360,2),round(sx,4),round(sy or sx,4),round(sz or sx,4)))
 def paint(mask,t):
  mask=mask&((terrain&64)==0);terrain[mask]=(terrain[mask]&240)|t
 def wall(n,x,y,theta,length):
  # A wall run may bridge adjacent meshes slightly. Gate lanes and active actors have priority.
  vx,vy=math.cos(theta),math.sin(theta);pts=[(x+vx*t*length,y+vy*t*length) for t in (-.49,-.25,0,.25,.49)]
  if min(kdt.query(pts)[0])<152 or any(terrain[idx(*pt)]&64 for pt in pts):return False
  add(n,x,y,math.degrees(theta),length/460,1,1)
  walls.append([x,y,vx,vy,length]);return True
 # Outer lines use country-specific footprints. Polygon corners are towers rather than gaps between detached wall props.
 specs=[(0,'Carne','LogCurtain','CarneWatchgate',[( -1940,-1470),(1050,-1520),(1820,-970),(1870,740),(1110,1510),(-1230,1620),(-1960,890)]),
 (6,'Re-Estize','KingdomCurtain','MarchGate',[(-2570,-1830),(370,-2380),(1920,-2190),(2530,-1040),(2390,1260),(1350,2130),(-1180,2240),(-2490,1590)]),
 (5,'Arwintar','ImperialCurtain','CopperGate',[(-2630,-1810),(1750,-1780),(2840,-900),(2800,1070),(2030,1900),(-1550,1990),(-2630,1010)]),
 (8,'Silksuntecks','HolyCurtain','MarchGate',[(-2030,-1160),(-540,-1670),(1430,-1530),(2110,-620),(1880,1120),(480,1660),(-1600,1450),(-2070,530)]),
 (9,'Hoburns','KingdomCurtain','MarchGate',[(-1540,-1320),(1080,-1610),(2010,-530),(1740,1110),(510,1490),(-1390,1020)] )]
 for r,name,style,gate,verts in specs:
  cx,cy=centers_[r];poly=[(cx+dx,cy+dy) for dx,dy in verts];ct=0
  for j,(a0,b) in enumerate(zip(poly,poly[1:]+poly[:1])):
   ax,ay=a0;bx,by=b;ex,ey=bx-ax,by-ay;length=math.hypot(ex,ey);ux,uy=ex/length,ey/length;theta=math.atan2(ey,ex)
   # Main entrances follow the nearest trunk road or pre-existing dispatch road along each long side.
   gate_here=length>2100 or (j%2==0 and length>1000)
   if gate_here:
    possible=[]
    for f in np.linspace(.29,.71,17):
     x,y=ax+f*ex,ay+f*ey;iy,ix=idx(x,y);forward=p0[int((y+30720)/32),int((x+30720)/32)]
     cost=min(main[iy,ix],little[iy,ix],math.hypot(x-cx,y-cy)*.36)+abs(f-.5)*250
     if not forward&2 and not terrain[iy,ix]&64:possible.append((cost,f))
    gate_here=bool(possible)
   if gate_here:
    f=min(possible)[1];mid=f*length;gap=245
    x,y=ax+mid*ux,ay+mid*uy
    if kdt.query((x,y))[0]>130:add(gate,x,y,math.degrees(theta),1.12)
    gates.append([name,x,y]);intervals=[(0,mid-gap),(mid+gap,length)]
    # Connect the entrance apron to the existing street network without changing any blocked footprints.
    dot=(X-x)*ux+(Y-y)*uy;across=(X-x)*uy-(Y-y)*ux;paint((abs(dot)<130)&(abs(across)<520),0 if r==0 else 6)
   else:intervals=[(0,length)]
   for lo,hi in intervals:
    if hi<=lo:continue
    count=math.ceil((hi-lo)/490);span=(hi-lo)/count
    for k in range(count):
     d=lo+(k+.5)*span
     ct+=int(wall(style,ax+d*ux,ay+d*uy,theta,span+4))
  districts.append([name,ct])
 # The Great Wall on the supplied reference cuts Roble off from the Abelion Hills.
 barrier=line(coords('950,1438 954,1475 960,1509 968,1536 973,1560'),3)
 length=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(barrier,axis=0),axis=1))]);gateat=length[-1]*.59;segments=0
 def wallpos(s):return np.array([np.interp(s,length,barrier[:,j]) for j in range(2)])
 for lower,upper in ((0.,gateat-245),(gateat+245,length[-1])):
  ends=np.linspace(lower,upper,1+math.ceil((upper-lower)/425))
  for aa,bb in zip(ends,ends[1:]):
   v0,v1=wallpos(aa),wallpos(bb);vx,vy=v1-v0;wx,wy=(v1+v0)/2
   segments+=int(wall('KingdomCurtain',wx,wy,math.atan2(vy,vx),math.hypot(vx,vy)+5))
 gx,gy=wallpos(gateat);v=wallpos(gateat+40)-wallpos(gateat-40)
 add('MarchGate',gx,gy,math.degrees(math.atan2(v[1],v[0])),1.15);gates.append(['Great Wall of Roble',gx,gy]);districts.append(['Wall of Roble',segments])
 # E-Rantel already has three original concentric walls. Fill clear gaps, preserving four radial gates per enceinte.
 cx,cy=centers_[1]
 existing=[(float(x),float(y)) for raw,x,y in re.findall(r"CreateUnit\(Player\(PLAYER_NEUTRAL_PASSIVE\),'([^']+)',([-\d.]+),([-\d.]+),",script) if raw in ('tH30','tH35','tH18') or raw.startswith('vS')]
 existing += [(r[2],r[3]) for r in decor if r[0] in (b'YSw0',b'YSco')]
 for r in (950,1580,2250):
  n=round(math.tau*r/260);ct=0
  for j in range(n):
   theta=j*math.tau/n;dx,dy=r*math.cos(theta),r*math.sin(theta)
   if min(abs(dx),abs(dy))<270:continue
   x,y=cx+dx,cy+dy
   if any(math.dist((x,y),pt)<175 for pt in existing):continue
   ct+=int(wall('KingdomCurtain',x,y,theta+math.pi/2,math.tau*r/n+3))
  districts.append(['E-Rantel '+str(r),ct])
 # Field blocks outside the gates, with individual furrows, headlands and cart tracks.
 for r,offsets in [(0,[(-2730,-790),(-2440,845),(-710,-2450),(600,-2330),(850,2250)]),(6,[(530,-3030),(-1850,-2710),(3040,130)]),(5,[(-1750,-2550),(1430,-2470),(-3220,400)]),(1,[(-800,-3490),(1950,-2950),(-2980,750)]),(9,[(1200,-2190)]),(8,[(950,-2260)])]:
  cx,cy=centers_[r]
  for j,(dx,dy) in enumerate(offsets):
   x,y=cx+dx,cy+dy;theta=math.radians((12, -18,8,22,-8)[j%5]);u,v=math.cos(theta),math.sin(theta)
   for k in (-1,0,1):
    px,py=x-k*310*v,y+k*310*u;iy,ix=idx(px,py)
    if terrain[iy,ix]&64 or kdt.query((px,py))[0]<235:continue
    crop='TerraceOrchard' if j==1 and k==-1 else 'HarvestStrips'
    add(crop,px,py,math.degrees(theta));vx=(X-px)*u+(Y-py)*v;vy=-(X-px)*v+(Y-py)*u
    paint((abs(vx)<238)&(abs(vy)<144),11);paint((abs(vx-245)<46)&(abs(vy)<165),0);crofts.append((px,py))
 # Map symbols become inhabited road stops, mountain hold entrances, forts or quays.
 for n,refpt in places.items():
  x,y=mapped(refpt);arrivals[n]=[round(x),round(y)]
  if n in ('Re-Estize','Arwintar','E-Rantel','Carne','Nazarick','Hoburns','Silksuntecks','Feo Jera'):continue
  if n=='Sea City':
   add('SeaWard',x,y,20,1.35);continue
  if n.startswith('Feo '):kind='MountainHold'
  elif n in ('Imperial Castrum','Prart','Kalinsha','Loyts'):kind='MarchFort'
  elif n=='Crescent Lake':kind='LakeAnchorage'
  else:kind='RoadHamlet'
  # Place buildings beside the road and leave the marked arrival cell available.
  tilefree=[]
  for ang in range(0,360,30):
   vx,vy=math.cos(math.radians(ang)),math.sin(math.radians(ang));px,py=x+vx*260,y+vy*260;ij=idx(px,py)
   if not terrain[ij]&64 and kdt.query((px,py))[0]>175:tilefree.append((min(main[ij],little[ij]),ang,px,py))
  if tilefree:
   _,theta,px,py=max(tilefree);add(kind,px,py,theta+90,1.15 if kind!='MarchFort' else 1.55)
   if kind in ('RoadHamlet','MarchFort') and n not in ('Kalinsha','Prart'):
    _,theta,px,py=min(tilefree);add('TerraceOrchard',px,py,theta+90,.88)
  if n in ('Re-Robel','Re-Uroval','Prart'):
   ds=distance_transform_edt((terrain&64)==0,return_indices=True)[1];iy,ix=idx(x,y);jy,jx=ds[:,iy,ix]
   px,py=jx*128-30720,jy*128-30720;dx,dy=px-x,py-y
   add('PortLanding',px,py,math.degrees(math.atan2(dy,dx))-90,1.35)
 from boroughs import add_boroughs
 add_boroughs(placed,add,wall,gates,paint,kdt,terrain,main,little,crofts,districts)
 # Settlement walls get continuous ground collision, but never close their explicit gate lanes.
 for x,y,ux,uy,length in walls:
  ix=int((x+30720)/32);iy=int((y+30720)/32);span=int(length/64)+4
  sl=np.s_[iy-span:iy+span+1,ix-span:ix+span+1];y0,x0=np.mgrid[iy-span:iy+span+1,ix-span:ix+span+1];dx=x0*32-30720+16-x;dy=y0*32-30720+16-y
  p[sl][(abs(dx*ux+dy*uy)<length/2)&(abs(dy*ux-dx*uy)<27)]|=2
 data=dict(placements=placed,gates=gates,fields=crofts,districts=districts,arrivals=arrivals)
 (here/'settlements.json').write_text(json.dumps(data,default=lambda v:v.item()));return data

