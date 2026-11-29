from common import *
from scipy.ndimage import gaussian_filter
import io,random
def build():
 rng=random.Random(819);b=base('war3map.w3e');off=13
 for _ in range(2):off+=4+4*struct.unpack_from('<I',b,off)[0]
 w,h,ox,oy=struct.unpack_from('<IIff',b,off);start=off+16
 assert (w,h,ox,oy)==(449,481,-28672.,-30720.)
 data=np.pad(np.frombuffer(b[start:],np.uint8).reshape(h,w,7),((0,0),(16,16),(0,0)),mode='edge').copy()
 wp=base('war3map.wpm');path=np.pad(np.frombuffer(wp[16:],np.uint8).reshape(1920,1792),((0,0),(64,64)),constant_values=206)
 px=-30720;yy,xx=np.mgrid[:481,:481];x=xx*128+px;y=yy*128+px;edgeMask=(xx<18)|(xx>462)
 rough=np.sin(y/1680)+.55*np.sin(y/745+x/920)
 sea=edgeMask&((x<(-27830+510*rough))|(x>(29500+310*rough))&(y<-10500))
 ridge=edgeMask&~sea
 data[:,:,4][sea]=64+14;data[:,:,4][ridge]=np.where(y[ridge]>9000,3,np.where(rough[ridge]>.1,5,4))
 zed=np.where(sea,7510,8340+np.maximum(0,rough)*520)
 for layer,val in [(0,zed%256),(1,zed//256),(3,np.full(x.shape,32))]:data[:,:,layer][edgeMask]=val[edgeMask].astype(np.uint8)
 def gridmask(mask):return np.repeat(np.repeat(mask[:-1,:-1],4,axis=0),4,axis=1)
 path[gridmask(ridge)]=64;path[gridmask(sea)]=10
 def tilepatch(cx,cy,rx,ry,func):
  a=max(0,int((cx-rx-px)//128));c=min(481,2+int((cx+rx-px)//128));b=max(0,int((cy-ry-px)//128));d=min(481,2+int((cy+ry-px)//128));sl=np.s_[b:d,a:c]
  return sl,func(x[sl],y[sl])
 def terra(sl,mask,tile,flat=False):
  field=data[sl];mask=mask if flat else mask&((field[:,:,4]&64)==0)
  field[:,:,4][mask]=np.uint8(tile)
  if flat:field[:,:,0][mask]=90;field[:,:,1][mask]=32;field[:,:,3][mask]=32;field[:,:,6][mask]=2
 def disk(cx,cy,rx,ry,tile,flat=False):
  sl,mask=tilepatch(cx,cy,rx,ry,lambda X,Y:((X-cx)/rx)**2+((Y-cy)/ry)**2<=1)
  terra(sl,mask,tile,flat)
  if flat:
   sy,sx=sl; aa=sx.start*4;bb=sy.start*4;g=gridmask(mask) if False else np.repeat(np.repeat(mask,4,axis=0),4,axis=1);v=path[bb:bb+g.shape[0],aa:aa+g.shape[1]];v[g[:v.shape[0],:v.shape[1]]]=64
 lines=[]
 def road(p,q,width,tile,flat=False):
  a,b=p;c,d=q;dx=c-a;dy=d-b
  def sel(X,Y):
   t=np.clip(((X-a)*dx+(Y-b)*dy)/max(1,dx*dx+dy*dy),0,1)
   return (X-a-t*dx)**2+(Y-b-t*dy)**2<=width**2
  sl,mask=tilepatch((a+c)/2,(b+d)/2,abs(dx)/2+width,abs(dy)/2+width,sel);terra(sl,mask,tile,flat)
  if flat:
   sy,sx=sl;g=np.repeat(np.repeat(mask,4,axis=0),4,axis=1);v=path[sy.start*4:sy.start*4+g.shape[0],sx.start*4:sx.start*4+g.shape[1]];v[g[:v.shape[0],:v.shape[1]]]=64
  lines.append((p,q,width))
 for r,remote in zip((9,12),edge):
  _,ex,ey,*_=remote;startpoint=centers[r];mid=((startpoint[0]+ex)//2,(startpoint[1]+ey)//2+650)
  disk(ex,ey,1250,870,8 if r==9 else 2,True);road(startpoint,mid,210,1,True);road(mid,(ex,ey),200,1,True)
 # Two different overland approaches to Carne, a ridge path and a farm road.
 for a,c in zip([centers[1],(-4020,-780),(-2300,1380),(-540,2010)],[(-4020,-780),(-2300,1380),(-540,2010),centers[0]]):road(a,c,116,1)
 zones=[]; layouts=[]
 for r,qs in enumerate(quarters):
  sx,sy=centers[r];ls=[]
  for j,(name,dx,dy,ang,anchor,types) in enumerate(qs):
   pt=(sx+dx,sy+dy);ls.append((name,pt,ang,anchor,types))
  if r in (9,12):
   name,ex,ey,ang,anchor,types=edge[0 if r==9 else 1];ls.append((name,(ex,ey),ang,anchor,types))
  for j,(name,p,ang,anchor,types) in enumerate(ls):
   t=([0,6,2,12,2,6,6,7,8,1,3,6,1,0,15][r])
   if r==1 and j==1:t=7
   if r==0 and j==2:
    for a in range(8):
     sx0,sy0=shift(p,400+a*76,-425,ang);disk(sx0,sy0,43,320,11 if a%2 else 1)
   if r in (5,6,8,11):disk(*p,630,425,8)
   if r==7:
    disk(*p,420,275,5);disk(*p,215,160,13)
   disk(*p,295,185,t);road(shift(p,-660,0,ang),shift(p,660,0,ang),105,t)
   if j<len(qs):road(centers[r],p,90,t)
   zones.append((r,name,*p,ang));layouts.append((r,j,p,ang,anchor,types))
 bounds=json.loads((D/'bounds.json').read_text());names=list(bounds);raw=lambda name:'tB%02d'%names.index(name)
 dood=base('war3map.doo');ct=struct.unpack_from('<I',dood,12)[0];fmt='<4sI7fBBiiI';assert len(dood)==24+50*ct
 old=[struct.unpack_from(fmt,dood,16+50*k) for k in range(ct)];record=[];occupied=[];stamp=max(row[-1] for row in old)+1
 s=base('war3map.j').decode()
 offices=[(centers[int(r)][0]+int(dx),centers[int(r)][1]+int(dy)) for r,dx,dy in re.findall(r"'nvil',NzRegionX\((\d+)\)\+\((-?\d+)\.\),NzRegionY\(\d+\)\+\((-?\d+)\.\)",s)]
 protected=[(x,y,270) for x,y in centers]+[(x+75,y+100,730) for x,y in offices]
 for a,b in re.findall(r"CreateUnit\(\s*p,\s*'\w{4}',\s*(-?[\d.]+),\s*(-?[\d.]+)",s):protected.append((float(a),float(b),97))
 # Keep legacy landmarks and field posts usable.
 for name in ['PlaceX','PlaceY']:pass
 def coords(name):return [float(v) for v in re.findall(r'return (-?\d+)\.',re.search('function '+name+r' takes.*?endfunction',s,re.S)[0])]
 protected += [(a,b,180) for a,b in zip(coords('PlaceX'),coords('PlaceY'))]
 def place(model,pt,ang,scale,solid=True):
  cx,cy=pt;rw,rd=bounds[model];rr=max(rw,rd)*scale
  if not inside_xy(cx,cy) or any(math.hypot(cx-a,cy-b)<rr+v for a,b,v in protected+occupied):return False
  ix=int((cx-px)//32);iy=int((cy-px)//32)
  if path[iy,ix]&2:return False
  occupied.append((cx,cy,rr*.77))
  record.append((raw(model).encode(),0,float(cx),float(cy),0.,math.radians(ang),scale,scale,scale,2,255,-1,0,stamp+len(record)))
  if solid and model not in ('RoyalGate','CanalBridge','Quay'):
   da=max(1,round(rr/32)+1);Y,X=np.mgrid[-da:da+1,-da:da+1];aa=math.radians(ang);u=X*32*math.cos(aa)+Y*32*math.sin(aa);v=-X*32*math.sin(aa)+Y*32*math.cos(aa);arr=path[iy-da:iy+da+1,ix-da:ix+da+1];arr[(abs(u)<rw*scale*.75)&(abs(v)<rd*scale*.72)]|=2
  return True
 from landmarks import add as landmarks
 landmarks(place,disk,road)
 for r,j,p,ang,anchor,types in layouts:
  for landing in [(0,325),(190,350),(-200,350),(0,-350),(600,355),(-590,-450),(840,390),(-830,430)]:
   if place(anchor,shift(p,*landing,ang),ang,1.16):break
  for n,(dx,dy) in enumerate([(a,b) for a in (-700,-415,-140,140,435,710) for b in (-238,252)]+[(-560,535),(395,540)]):
   md=types[(n+j)%len(types)];place(md,shift(p,dx,dy,ang),ang+(180 if dy>0 else 0)+rng.uniform(-8,8),rng.uniform(.88,1.08))
 # Palisade for Carne, ceremonial avenue around the tomb and actual shore clusters.
 for k in range(61):
  a=k*math.tau/61;dx=1640*math.cos(a);dy=1320*math.sin(a)
  if min(abs(dx),abs(dy))>330:place('Palisade',(centers[0][0]+dx,centers[0][1]+dy),math.degrees(a)+90,1.)
 for r,model in [(7,'TombPylon'),(5,'Watchtower')]:
  for k in range(6):
   for side in (-1,1):place(model,(centers[r][0]+side*355,centers[r][1]-980+k*345),45,.82)
 # Remove only overlapping ambient foliage and ornamental clutter; preserve legacy gate walls.
 keep=[]
 for row in old:
  t,_,cx,cy,*_=row
  if t==b'YSw0' and min(abs(math.hypot(cx-centers[1][0],cy-centers[1][1])-rr) for rr in (950,1580,2250))<65:continue
  if t in (b'LTlt',b'ATtr',b'LRrk',b'LPrs',b'LOlp',b'YOec',b'LPcw') and any(abs(cx-a)<v+45 and abs(cy-b)<v+45 for a,b,v in occupied):continue
  keep.append(row)
 save('war3map.doo',dood[:12]+i(len(keep)+len(record))+b''.join(struct.pack(fmt,*row) for row in keep+record)+dood[-8:])
 w3d=[[],[]]
 for k,name in enumerate(names):
  row=('YOlp',raw(name),[]);w3d[1].append(row)
  for field,t,v in [('dnam',3,name),('dfil',3,'Townscape\\'+name+'.mdl'),('dvar',0,1),('dptx',3,'none'),('dvis',1,800.),('dmis',1,.5),('dmas',1,2.)]:patchrow(row,field,t,v)
 save('war3map.w3d',pack(w3d,True))
 header=bytearray(base('war3map.w3e')[:start]);struct.pack_into('<IIff',header,off,481,481,-30720.,-30720.);save('war3map.w3e',header+data.tobytes());save('war3map.wpm',wp[:8]+i(1920)+i(1920)+path.tobytes())
 shadow=np.frombuffer(base('war3map.shd'),np.uint8).reshape(1920,1792);save('war3map.shd',np.pad(shadow,((0,0),(64,64))).tobytes())
 info=bytearray(base('war3map.w3i'));pos=info.index(b'TRIGSTR_018\0')+12
 for delta in (0,8,16,24):v=struct.unpack_from('<f',info,pos+delta)[0];struct.pack_into('<f',info,pos+delta,v+math.copysign(2048,v))
 struct.pack_into('<i',info,pos+48,468);save('war3map.w3i',info)
 mmp=bytearray(base('war3map.mmp'))
 for pos in range(8,len(mmp),16):
  val=struct.unpack_from('<i',mmp,pos+4)[0];struct.pack_into('<i',mmp,pos+4,round((16+448*val/256)*256/480))
 save('war3map.mmp',mmp)
 # Minimap and lobby preview both come from the actual terrain and placed roofs.
 pal=np.array([(161,136,93),(179,154,103),(130,133,92),(125,129,122),(108,142,74),(78,120,67),(181,161,126),(101,103,113),(148,151,130),(222,223,209),(167,206,210),(164,159,78),(106,101,78),(92,87,98),(188,166,117),(62,101,67)])
 rgb=pal[data[:,:,4]&15].astype(float);height=data[:,:,0].astype(float)+data[:,:,1].astype(float)*256;dy,dx=np.gradient(gaussian_filter(height,1))
 rgb+=np.clip((dy-dx)*.15,-40,35)[:,:,None];rgb[(data[:,:,4]&64)>0]=(65,113,143)
 im=Image.fromarray(np.uint8(np.clip(rgb[::-1],0,255)));draw=ImageDraw.Draw(im)
 for row in record:
  xx0=(row[2]-px)/128;yy0=480-(row[3]-px)/128;draw.rectangle((xx0-1,yy0-1,xx0+1,yy0+1),fill=('#b8956f','#b2aca2','#84717e')[int(row[0][-2:])%3])
 im.save(D/'terrain.png');mi=im.resize((256,256),Image.Resampling.LANCZOS);save('war3mapMap.blp',blp(mi));buf=io.BytesIO();mi.save(buf,format='TGA')
 for n in ['war3mapPreview.tga','war3mapImported\\war3mapPreview.tga']:save(n,buf.getvalue())
 rect=bytearray(base('war3map.w3r'));n=struct.unpack_from('<I',rect,4)[0]
 for j,(r,label,cx,cy,ang) in enumerate(zones):rect+=struct.pack('<4f',cx-345,cy-220,cx+345,cy+220)+z(label)+i(n+j)+i(0)+b'\0\x58\x91\xc0\xff'
 struct.pack_into('<I',rect,4,n+len(zones));save('war3map.w3r',rect)
 (D/'zones.json').write_text(json.dumps(zones));(D/'geometry.json').write_text(json.dumps({'scenery':len(record),'quarters':len(zones),'removedFoliage':len(old)-len(keep)}))
 return zones
if __name__=='__main__':print(len(build()))



