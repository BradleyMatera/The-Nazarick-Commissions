from craft import *
from scipy.ndimage import distance_transform_edt
def make():
 e=(src/'war3map.w3e').read_bytes();a=np.frombuffer(e[109:],np.uint8).reshape(481,481,7).copy()
 wp=(src/'war3map.wpm').read_bytes();p=np.frombuffer(wp[16:],np.uint8).reshape(1920,1920).copy()
 sy,sx=np.mgrid[:481,:481];X=sx*128-30720;Y=sy*128-30720
 def pti(x,y):return (int((y+30720)//32),int((x+30720)//32))
 def vertex(x,y):return (round((y+30720)/128),round((x+30720)/128))
 # Sea City gains a leveled quay island beside its existing houses on piles.
 ox,oy=anchors[25];ix0,iy0=ox-450,oy+430
 wet0=(a[:,:,4]&64)>0
 h=a[:,:,0].astype(float)+256.*a[:,:,1]
 ell=np.sqrt(((X-ix0)/860)**2+((Y-iy0)/740)**2)
 island=(ell<1.20)&wet0
 nh=np.interp(ell,[0,.89,1.01,1.20],[8310,8310,8070,7650]).astype(int)
 a[:,:,0][island]=nh[island]%256;a[:,:,1][island]=nh[island]//256
 a[:,:,4][island]=np.where(ell[island]<1.01,14,78)
 def quad(v):return np.repeat(np.repeat(v[:-1,:-1],4,axis=0),4,axis=1)
 p[quad(island&(ell<1.01))]=64
 gridids=label((p&2)==0)[0];main=np.bincount(gridids.ravel())[1:].argmax()+1;isle=gridids[pti(ix0,iy0)]
 assert isle and isle!=main
 clearance=distance_transform_edt((p&2)==0)*32
 js=(src/'war3map.j').read_text(encoding='utf8')
 occ=[(float(x),float(y)) for x,y in re.findall(r"CreateUnit\(\s*(?:p|Player\([^)]+\)),\s*'[^']{4}',\s*(-?[\d.]+),\s*(-?[\d.]+)",js)]
 dr=(src/'war3map.doo').read_bytes();dood=list(struct.iter_unpack('<4sI7fBBiiI',dr[16:-8]))
 original=cKDTree(occ+[r[2:4] for r in dood if r[0] not in (b'LTlt',b'ATtr',b'LPrs',b'LRrk',b'ASbc')])
 nature=cKDTree([r[2:4] for r in dood if r[0] in (b'LTlt',b'ATtr',b'LRrk')])
 h=a[:,:,0].astype(float)+256.*a[:,:,1]
 prior=[];ward=[];scene=[]
 # Gate, service lane, beds and homes flank the route between the charter road and the common.
 stops=np.array([(0,-335),(0,-85),(0,80),(188,82),(-187,83),(-90,282),(102,282),(0,-483)])
 props=np.array([(0,-335),(340,64),(-360,110),(-250,310),(285,307),(345,-157),(-335,-157)])
 foot=np.array([[0,-438],[0,-335],[0,-223],[0,-88],[0,80],[188,82],[-187,83],[-90,282],[102,282],[0,-483],
                [0,-145],[0,0],[80,80],[-80,80],[-50,182],[45,183],[0,195]])
 def visit(n):
  name,reg,c,gn,street,food,roles=regions[n-1];x0,y0=anchors[n-1]
  if n==26:x0,y0=ix0,iy0
  want=isle if n==26 else main;recommended=460 if n<=26 else 75
  spread=.87+.075*(n%5)
  curve=(n%7-3)*13
  def district(z):
   v=z.astype(float).copy();v[:,0]*=spread;v[:,0]+=curve*np.clip((v[:,1]+360)/500,0,1);v[:,1]*=.94+.035*(n%4)
   return v
  found=None
  for radius in ([0,128,256] if n==26 else [0,360,620,920,1250,1600,2000,2480,3070,3650,4380]):
   for step in range(1 if radius==0 else max(12,round(radius/60))):
    theta=step*math.tau/(1 if radius==0 else max(12,round(radius/60)))
    cx=round((x0+math.cos(theta)*radius)/32)*32;cy=round((y0+math.sin(theta)*radius)/32)*32
    if not(-29600<cx<29600 and -29300<cy<25550) or (abs(cx+27392)<2600 and abs(cy+27392)<2050):continue
    if any(math.hypot(cx-x,cy-y)<1100 for x,y in prior):continue
    for b in range(0,360,30):
     ang=math.radians(b);mat=np.array([[math.cos(ang),math.sin(ang)],[-math.sin(ang),math.cos(ang)]])
     def fit(z):return (district(z)@mat+[cx,cy]).round().astype(int)
     samples=fit(foot);pp=fit(props);coords=np.concatenate((samples,pp));iy=(coords[:,1]+30720)//32;ix=(coords[:,0]+30720)//32
     if not np.all(gridids[iy,ix]==want):continue
     gap=clearance[iy[:len(samples)],ix[:len(samples)]].min()
     if gap<60:continue
     distances=original.query(pp)[0]
     if np.min(distances)<170 or np.min(original.query(samples)[0])<90:continue
     if np.min(nature.query(samples)[0])<82:continue
     zs=h[((coords[:,1]+30720)/128).round().astype(int),((coords[:,0]+30720)/128).round().astype(int)]
     cost=abs(radius-recommended)*.7+max(0,375-distances.min())*.6+(zs.max()-zs.min())*.72-gap*.05
     if found is None or cost<found[0]:found=(cost,cx,cy,b,fit(stops),pp)
   if found is not None and radius>=recommended:break
  if found is None:raise ValueError(('no reachable ward lot',n,name))
  _,cx,cy,b,way,pp=found;prior.append((cx,cy));ang=math.radians(b);u,v=math.cos(ang),math.sin(ang)
  # Connect gate to an existing road where the road can be reached across dry ground.
  roads=np.isin(a[:,:,4]&15,[0,1,6,7,8])&((a[:,:,4]&64)==0)&((X-way[7,0])**2+(Y-way[7,1])**2<2100**2)
  oy1,ox1=np.where(roads);dist=np.hypot(X[oy1,ox1]-way[7,0],Y[oy1,ox1]-way[7,1]);connection=None
  for q in np.argsort(dist):
   end=(int(X[oy1[q],ox1[q]]),int(Y[oy1[q],ox1[q]]));samp=np.linspace(way[7],end,max(2,int(dist[q]/32)+1)).astype(int)
   if np.all(gridids[(samp[:,1]+30720)//32,(samp[:,0]+30720)//32]==want):connection=end;break
  def paintline(A,B,w,t):
   x,y=A;dx,dy=B[0]-x,B[1]-y;u0=np.clip(((X-x)*dx+(Y-y)*dy)/max(1,dx*dx+dy*dy),0,1)
   mask=((X-x-u0*dx)**2+(Y-y-u0*dy)**2<w*w)&((a[:,:,4]&64)==0)
   a[:,:,4][mask]=(a[:,:,4][mask]&240)|t
  tile=6 if c in ('royal','holy','council','imperial','temple','tomb','dwarf') else 0
  for s,t,width in [(7,0,108),(0,2,100),(3,4,94),(2,5,86),(2,6,86)]:paintline(way[s],way[t],width,tile)
  if connection:paintline(way[7],connection,81,1)
  for x,y in [pp[1],pp[5]]:
   lx=(X-x)*u+(Y-y)*v;ly=-(X-x)*v+(Y-y)*u;mask=(abs(lx)<118)&(abs(ly)<99)&((a[:,:,4]&64)==0);a[:,:,4][mask]=(a[:,:,4][mask]&240)|(11 if c not in ('dwarf','cavern','tomb','reed','port') else 2)
  fs='Ward'+farm_type(n)
  house=houses[c]
  for j,(model,scale,delta) in enumerate([(f'WardGate{n:02}',1.04,0),(fs,1.06,0),(house,.88,3),('ReedHut' if c=='reed' else 'Croft' if c in ('timber','hide','rider') else 'RoadHamlet',.72,-9),('CountingHouse' if c in ('royal','council','imperial') else 'ReedHall' if c in ('port','reed') else house,.7,180),(fs,.95,0),('MarketStall' if c not in ('dwarf','giant','cavern') else 'Storehouse',.93,14)]):
   x,y=map(int,pp[j]);scene.append([n,j,model,x,y,(b+delta)%360,scale])
   # Collision only under solid structures and gate pillars. Keep the central gate arch and roads clear.
   for ox,oy,hw,hh in ([(-110,0,23,20),(110,0,23,20)] if j==0 else [(0,0,57,32)] if j in (2,3,4,6) else []):
    xx0=x+ox*u-oy*v;yy0=y+ox*v+oy*u;ci,ck=pti(xx0,yy0);my,mx=np.mgrid[ci-4:ci+5,ck-4:ck+5];dx=mx*32-30704-xx0;dy=my*32-30704-yy0
    p[ci-4:ci+5,ck-4:ck+5][(abs(dx*u+dy*v)<hw)&(abs(dy*u-dx*v)<hh)]|=2
  ward.append(dict(id=n,name=name,center=[cx,cy],angle=b,stops=way.tolist(),road=connection))
 for n in range(1,N+1):visit(n)
 # Remove stray native saplings and rocks where the new crew buildings sit.
 props=cKDTree([(row[3],row[4]) for row in scene]);keep=[r for r in dood if not(r[0] in (b'LTlt',b'ATtr',b'LPrs',b'LRrk') and props.query(r[2:4])[0]<180)]
 (out/'war3map.doo').write_bytes(dr[:12]+i(len(keep))+b''.join(struct.pack('<4sI7fBBiiI',*r) for r in keep)+dr[-8:])
 final=label((p&2)==0)[0];main2=np.bincount(final.ravel())[1:].argmax()+1
 for w in ward:
  refid=final[pti(ix0,iy0)] if w['id']==26 else main2
  assert refid and all(final[pti(*s)]==refid for s in w['stops']),w['name']
 lost=[(x,y) for x,y in occ if -30720<x<30720 and -30720<y<30720 and gridids[pti(x,y)]==main and final[pti(x,y)]!=main2]
 assert not lost,lost[:4]
 (out/'war3map.w3e').write_bytes(e[:109]+a.tobytes());(out/'war3map.wpm').write_bytes(wp[:16]+p.tobytes())
 (work/'layout.json').write_text(json.dumps({'wards':ward,'props':scene}));print(len(scene),'placements',len(keep),'doodads, connected',N,'wards',flush=True)
if __name__=='__main__':make()

