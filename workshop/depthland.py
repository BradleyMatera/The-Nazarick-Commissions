from depthdata import *
import io
def build():
 b=read('war3map.w3e');header=bytearray(b[:109]);struct.pack_into('<II',header,93,449,481);old=np.frombuffer(b[109:],np.uint8).reshape(449,449,7)
 nod=np.stack([old[-1].copy() for _ in range(32)]);rng=np.random.default_rng(3161)
 yy,xx=np.mgrid[449:481,0:449];x=xx*128-28672;y=yy*128-28672;plane=np.floor_divide(xx,56).clip(0,7);dx=x-(-25088+plane*7168);dy=y-cy
 inside=(abs(dx)<2980)&(abs(dy)<1320)
 lake=(plane==1)&(((dx-250)/1500)**2+((dy-400)/670)**2<1)&(abs(dy)>250)&(abs(dx)>360)
 baseTile=np.choose(plane,[3,4,9,4,13,6,7,13]);floorTile=np.choose(plane,[7,14,10,8,12,8,13,7])
 tile=np.where(inside,baseTile,3);road=abs(dy+245)<205
 pattern=np.choose(plane,[(abs(dx)%768<150)|(abs(dy)%500<130),road|((abs(dx)%940<135)&(dy<300)),np.cos(dx/375+dy/540)>.78,(abs(np.hypot(dx-700,dy)-760)<145)|road,(np.abs(dy-np.sin(dx/450)*490)<160), ((xx//3+yy//3)%2==0),abs(dy)<420,(abs(dx)%950<200)|(abs(dy)<215)])
 tile=np.where(inside&(pattern|road),floorTile,tile);tile[lake]=14;h=np.where(inside,8250,9000+rng.uniform(0,650,x.shape));h[lake]=7650
 nod[:,:,0]=(h.astype(int)&255);nod[:,:,1]=(h.astype(int)>>8);nod[:,:,2]=0;nod[:,:,3]=32+np.uint8((yy>=474)|(xx<6)|(xx>442))*64
 nod[:,:,4]=tile+64*lake.astype(int);nod[:,:,5]=rng.integers(0,4,x.shape);nod[:,:,6]=2
 write('war3map.w3e',bytes(header)+old.tobytes()+nod.tobytes())
 pf=read('war3map.wpm');py,px=np.mgrid[1792:1920,:1792];px=px*32-28672;py=py*32-28672;idx=np.clip((px+28672)//7168,0,7);rx=px-(-25088+idx*7168);ry=py-cy
 safe=(abs(rx)<2880)&(abs(ry)<1230)&(px>-27648)&(px<27648)
 wet=(idx==1)&(((rx-250)/1500)**2+((ry-400)/670)**2<1)&(abs(ry)>250)&(abs(rx)>360)
 strip=np.where(safe,64,206).astype(np.uint8);strip[wet&safe]=10
 write('war3map.wpm',pf[:12]+i(1920)+pf[16:]+strip.tobytes());write('war3map.shd',read('war3map.shd')+bytes(128*1792))
 info=bytearray(read('war3map.w3i'));cp=info.index(b'TRIGSTR_018\0')+12
 for off in (12,20):struct.pack_into('<f',info,cp+off,31488.)
 struct.pack_into('<i',info,cp+52,468);write('war3map.w3i',info)
 rect=bytearray(read('war3map.w3r'));ct=struct.unpack_from('<I',rect,4)[0];struct.pack_into('<I',rect,4,ct+8)
 for j,n in enumerate(rooms):rect+=struct.pack('<4f',cx(j)-2800,cy-1190,cx(j)+2800,cy+1190)+z(n)+i(ct+j)+i(0)+b'\0\x58\x91\xc0\xff'
 write('war3map.w3r',rect)
 orig=read('war3map.doo');ct=struct.unpack_from('<I',orig,12)[0];added=[];r=random.Random(3388)
 def prop(raw,j,dx,dy,scale=1,ang=0):
  xx=cx(j)+dx;ys=cy+dy
  if abs(xx)>27600:return
  added.append(struct.pack('<4sI7fBBiiI',raw.encode(),0,xx,ys,0.,ang,scale,scale,scale,2,255,-1,0,9000+len(added)))
 props=[('DSah','LObr','LOsw'),('NWrw','LRrk','LPcw'),('IOob','LRrk','IOss'),('YSaw','LTlt','YOks'),('KOst','AObr','JSco'),('YSco','YOlp','YOfn'),('IOob','KOst','LObr'),('DSah','YOec','IOob')]
 for j,(grand,side,small) in enumerate(props):
  for dx0 in range(-2400,2600,400):
   for sy in (-1,1):
    prop(side,j,dx0+r.randint(-65,65),sy*(890+r.randint(-45,150)),r.uniform(.9,1.65),r.random()*6.28)
    if abs(dx0)%800==0:prop(small,j,dx0,sy*740,1.1)
  for dx0 in (-2190,1960):prop(grand,j,dx0,390,1.4,1.57)
  if j==3:
   for k in range(40):
    a=k*math.tau/40
    if abs(math.sin(a))>.3:prop('YSw0',j,850+950*math.cos(a),780*math.sin(a),1.4,a+1.57)
  if j==0:
   for dx0 in range(-1700,1900,600):
    for sy in (-1,1):prop('DSah',j,dx0,sy*610,.9,1.57)
  if j==2 or j==4:
   for k in range(18):prop('IOob' if j==2 else 'AObr',j,r.randrange(-2400,2400),r.choice((-1,1))*r.randrange(820,1150),r.uniform(.5,1.45))
 write('war3map.doo',orig[:12]+i(ct+len(added))+orig[16:-8]+b''.join(added)+orig[-8:])
 m=bytearray(read('war3map.mmp'))
 for p in range(8,len(m),16):
  y0=struct.unpack_from('<i',m,p+8)[0];struct.pack_into('<i',m,p+8,round((32+448*y0/256)*256/480))
 write('war3map.mmp',m)
 # The map preview includes both the terrain survey and the separate underground stratum.
 im=Image.new('RGB',(448,480));im.paste(Image.open('court/terrain.png').resize((448,448)),(0,32))
 colors=['#4c444f','#456d69','#b4d4dc','#558450','#733f36','#c8bb9a','#694759','#a38d5c']
 draw=ImageDraw.Draw(im)
 for j,c in enumerate(colors):
  draw.rectangle((j*56,0,(j+1)*56-1,31),fill='#302e32');draw.rounded_rectangle((j*56+4,6,j*56+51,27),4,fill=c);draw.line((j*56+9,18,j*56+47,18),fill='#d0b57d',width=2)
 mini=im.resize((256,256),Image.Resampling.LANCZOS);write('war3mapMap.blp',blp(mini));bb=io.BytesIO();mini.save(bb,format='TGA');write('war3mapPreview.tga',bb.getvalue());write('war3mapImported\\war3mapPreview.tga',bb.getvalue())
 print('expanded to 448 x 480;',len(added),'interior props')


