from geography import *
from scipy.ndimage import map_coordinates
from scipy.spatial import cKDTree
from PIL import ImageFilter
from collections import Counter
yy,xx=np.mgrid[:481,:481];X=xx*128-30720;Y=yy*128-30720
idx=lambda x,y:(round((y+30720)/128),round((x+30720)/128))
def pix(q):return [((x+30720)/128,(y+30720)/128) for x,y in q]
def shape(polys,fill=True):
 im=Image.new('L',(481,481));d=ImageDraw.Draw(im)
 for q in polys:
  if fill:d.polygon(pix(q),fill=255)
  else:d.line(pix(q),fill=255,width=1)
 return np.asarray(im)>0
def trace(paths):return distance_transform_edt(~shape(paths,False))*128
def dab(x,y,r,s=None):return ((X-x)/r)**2+((Y-y)/(s or r))**2
def actors(script):
 return [(float(x),float(y)) for x,y in re.findall(r"CreateUnit\(\s*(?:p|Player\([^)]+\)),\s*'[^']{4}',\s*(-?[\d.]+),\s*(-?[\d.]+)",script)]
def build():
 rng=np.random.default_rng(773)
 assert all(np.linalg.det([world[b]-world[a],world[c]-world[a]])<0 for a,b,c in tri.simplices)
 # Look back into the actual supplied scan to recover small shoreline deviations between our traced points.
 original=Image.open(Path.home()/'Downloads/dik8iw6-2e81c264-cf30-4f0b-adb5-1bce6e6ac037.png').convert('RGB').resize((3775,2670))
 sample=np.asarray(original.filter(ImageFilter.MedianFilter(3)))
 sourceXY=np.zeros((481,481,2))
 for ids in tri.simplices:
  a,b,c=world[ids];bb=np.column_stack((b-a,c-a));match=(X>=min(a[0],b[0],c[0]))&(X<=max(a[0],b[0],c[0]))&(Y>=min(a[1],b[1],c[1]))&(Y<=max(a[1],b[1],c[1]))
  iy,ix=np.where(match);u,v=np.linalg.solve(bb,np.array([X[match]-a[0],Y[match]-a[1]]));ok=(u>=-1e-8)&(v>=-1e-8)&(u+v<=1.0000001)
  origin,p,q=ref[ids];sourceXY[iy[ok],ix[ok]]=origin+u[ok,None]*(p-origin)+v[ok,None]*(q-origin)
 u,v=sourceXY.round().astype(int).transpose(2,0,1);R,G,B=sample[v,u].astype(float).transpose(2,0,1)
 water=shape([line(p+[p[0]]) for p in waters]);signed=(distance_transform_edt(water)-distance_transform_edt(~water))*128
 blue=(G-R>6)&(B-R>3)&(abs(G-B)<32);correction=gaussian_filter(blue.astype(float),1.1)
 water=(signed+(correction-.47)*370)>0
 mountains=trace([line(p) for p in ridges]);routes=[line(p) for p in major];secondary=[line(p) for p in minor]
 main=trace(routes);little=trace(secondary);historical=trace(roadpaths)
 routesx=main.copy();log=np.frombuffer((src/'war3map.w3e').read_bytes()[109:],np.uint8).reshape(481,481,7)
 oldwet=(log[:,:,4]&64)!=0;oldtile=log[:,:,4]&15
 h0=log[:,:,0].astype(float)+256.*log[:,:,1]
 rad=[2200,3330,2110,1970,2780,2990,2860,1940,2520,2230,2050,2100,2330,1950,1850]
 protected=np.full(X.shape,1.e6)
 for (n,x,y,*_),r in zip(sites,rad):protected=np.minimum(protected,np.hypot(X-x,Y-y)-r)
 # Keep the existing northern lake basins and the connected settlements on its shore.
 lake=((X-2250)/5400)**2+((Y-17500)/7130)**2<1
 protected=np.minimum(protected,np.where(lake&oldwet,-150,1.e6))
 script=(src/'war3map.j').read_text(encoding='utf8')
 handles=actors(script)
 pointsIm=Image.new('L',(481,481));dr=ImageDraw.Draw(pointsIm)
 for x,y in handles:
  if -30600<x<30600 and -30600<y<26600:dr.point(pix([(x,y)])[0],fill=255)
 dist=distance_transform_edt(~(np.asarray(pointsIm)>0))*128
 protected=np.minimum(protected,dist-260)
 reserve=(Y>=26496)|((np.abs(X+27392)<2100)&(np.abs(Y+27392)<1700))
 # Keep the isolated test district, floor strip, map perimeter and their path boundaries intact.
 reserve|=(xx<5)|(yy<5)|(xx>475)|(yy>475)
 adapt=np.clip(protected/850,0,1);adapt[reserve]=0
 # Settlement landings accommodate the countryside landmarks without artificially filling the water around ports.
 close=np.full_like(X,1.e6,dtype=float)
 for n,p in places.items():
  if n in ('Sea City','Crescent Lake'):continue
  x,y=mapped(p);close=np.minimum(close,np.hypot(X-x,Y-y))
 roads=np.minimum(main,little)
 wet0=water&(roads>135)&(close>380)
 # Keep historic expedition corridors, only where the traced waters do not extend into open sea.
 wet0&=~((historical<205)&(signed<670))
 wet=np.where(adapt<.5,oldwet,wet0)
 noise=gaussian_filter(rng.normal(size=X.shape),5);noise/=noise.std()
 detail=(np.sin(X/560+Y/730)+np.cos(Y/370-X/850))*.5
 ridge=np.exp(-(mountains/(650+120*np.sin(Y/1100)))**2)*(.82+.16*detail)
 hills=(dab(-12500,-11400,7800,4700)<1)
 forest=(dab(1300,10500,7300,6300)<1+.08*noise)|(dab(3200,15100,4800,6400)<1)|(dab(6800,-22200,6000,4300)<1)|(dab(-6760,-23400,5100,3500)<1)
 katze=dab(9400,-7280,6900,4000)<1+.12*noise
 desert=(v>2110+100*np.sin(u/240))&(u>1370)&(u<2820)
 coast=(distance_transform_edt(~wet)-distance_transform_edt(wet))*128
 level=91+46*noise+23*detail+ridge*(710+125*np.cos(X/515))+hills*(90+68*np.sin(X/1200+Y/1270))
 level=level*np.clip(np.minimum(roads,close)/610,.12,1)
 level=np.where(coast<680,np.interp(coast,[-1600,-350,-100,0,180,680],[-185,-125,-98,-87,-37,38])+14*detail,level)
 h=(8192+level*4)*adapt+h0*(1-adapt)
 h=np.where(wet&~oldwet,np.minimum(h,7760),h)
 h=np.where(~wet&oldwet&~reserve&(adapt>.3),np.maximum(h,8070),h)
 tile=np.where(noise>.65,5,np.where(noise<-1.25,2,4));tile=np.where(forest,np.where(noise>.12,15,5),tile)
 tile=np.where(katze,np.where(noise>0,12,2),tile);tile=np.where(desert,np.where(noise>1,1,14),tile)
 tile=np.where(ridge>.28,3,tile);tile=np.where((ridge>.61)&(v<1020),9,tile)
 tile=np.where(hills&(noise>.22),2,tile);tile=np.where(abs(coast)<235,14,tile)
 tile=np.where((historical<145)&~water,2,tile);tile=np.where(little<155,1,tile);tile=np.where(main<210,0,tile);tile=np.where(wet,14,tile)
 terrain=log.copy();apply=(adapt>.35)&~reserve
 terrain[:,:,0]=h.round().astype(int)%256;terrain[:,:,1]=h.round().astype(int)//256
 terrain[:,:,4][apply]=(tile[apply]+64*wet[apply]).astype(np.uint8)
 terrain[:,:,2][apply]=0;terrain[:,:,3][apply]=32
 terrain[:,:,4][~apply]=log[:,:,4][~apply];wet=(terrain[:,:,4]&64)>0
 terrain[reserve]=log[reserve]
 wp0=(src/'war3map.wpm').read_bytes();p0=np.frombuffer(wp0[16:],np.uint8).reshape(1920,1920);p=p0.copy()
 def quad(m):return np.repeat(np.repeat(m[:-1,:-1],4,axis=0),4,axis=1)
 p[quad(apply)]=64;p[quad(apply&wet)]=10;p[quad(apply&(ridge>.66)&(roads>350)&(historical>400)&(close>660))]=74
 # Preserve passes on the old roads and around ongoing field missions. Existing district collision remains authoritative.
 walls=protected<25;p[quad(walls|reserve)]=p0[quad(walls|reserve)]
 d=(src/'war3map.doo').read_bytes();fmt='<4sI7fBBiiI';rows=list(struct.iter_unpack(fmt,d[16:-8]));keep=[]
 tree=[b'LTlt',b'ATtr'];natural=tree+[b'LRrk',b'LPrs',b'ASbc',b'LPcw']
 used=set();nextid=max(r[-1] for r in rows)+1
 for row in rows:
  raw,_,x,y=row[:4];j,k=idx(x,y)
  if 0<=j<481 and 0<=k<481 and apply[j,k] and raw in natural:continue
  keep.append(row);used.add((round(x/78),round(y/78)))
 for _ in range(23500):
  j,k=rng.integers(5,476,size=2);x=X[j,k]+rng.uniform(-55,55);y=Y[j,k]+rng.uniform(-55,55)
  if not apply[j,k] or wet[j,k] or min(roads[j,k],historical[j,k])<370 or close[j,k]<670 or dist[j,k]<400:continue
  token=(round(x/78),round(y/78))
  if token in used:continue
  if ridge[j,k]>.37:raw=b'LRrk'
  elif forest[j,k] and noise[j,k]>-1.2:raw=b'ATtr' if y<-16000 else b'LTlt'
  elif noise[j,k]>1.1 and not desert[j,k] and not katze[j,k] and rng.random()<.34:raw=b'LTlt'
  elif katze[j,k] and rng.random()<.035:raw=b'ASbc'
  else:continue
  sz=rng.uniform(.84,1.38) if raw!=b'LRrk' else rng.uniform(1.2,2.5)
  keep.append((raw,int(rng.integers(0,3)) if raw in tree+[b'LRrk'] else 0,x,y,0,rng.uniform(0,math.tau),sz,sz,sz,2,255,-1,0,nextid));nextid+=1;used.add(token)
  if raw in tree:
   iy,ix=int((y+30720)/32),int((x+30720)/32);p[iy-1:iy+2,ix-1:ix+2]|=2
 (out/'war3map.doo').write_bytes(d[:12]+i(len(keep))+b''.join(struct.pack(fmt,*row) for row in keep)+d[-8:])
 print('terrain',apply.sum(),'water',wet.sum(),'wilderness objects',len(keep),'dry ports',[(n,wet[idx(*mapped(places[n]))]) for n in ('Re-Robel','Re-Uroval','Prart')])
 return terrain,p,p0,main,little,protected,handles

