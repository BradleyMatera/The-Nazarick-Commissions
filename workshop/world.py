import sys,struct as st,random,math
from pathlib import Path
sys.path.insert(0,'localpy')
import numpy as np
from PIL import Image
base=Path('base');out=Path('mod')
b=(base/'war3map.w3e').read_bytes();off=b.index(st.pack('<II',225,225));start=off+16
n=353;side=n-1;rng=np.random.default_rng(1127)
old=np.frombuffer(b[start:],np.uint8).reshape(225,225,7)
Y,X=np.mgrid[:n,:n];wx=X*128-14336;wy=Y*128-14336
west=(X<225)&(Y<225); wooded=(wx<11500)&(wy>14336); marsh=(wx>=11500)&(wy>14500)
noise=np.sin(X*.111+Y*.038)+np.cos(Y*.09-X*.051)+.4*np.sin(Y*.24+X*.17)
road=np.minimum.reduce([abs(wy-(-5400+1350*np.sin(wx/5400))),abs(wx-(21500+1550*np.sin(wy/7200))),abs(wy-(21300+1350*np.sin(wx/5200))),abs(wx-(-4200+630*np.sin(wy/3900)))])<310
lake=((wx-23000)/5150)**2+((wy-23900)/3300)**2+.09*np.sin(X*.21)+.1*np.cos(Y*.18)
water=(lake<1)&marsh&~road
height=8192+(72*noise+90*np.sin(X*.045+Y*.055)).astype(int)
height[road]=(8192+.25*(height[road]-8192)).astype(int)
height[water]=7910
tile=np.where(wooded,np.where(noise>.6,5,4),np.where(marsh,np.where(noise>.5,2,5),np.where(noise>.6,1,np.where(noise<-.95,2,4))))
tile[water]=2;tile[road]=0
field=np.zeros((n,n,7),np.uint8);field[:,:,0]=height%256;field[:,:,1]=height//256
field[:,:,2]=0;field[:,:,3]=32;field[:,:,4]=tile+water.astype(int)*64;field[:,:,5]=rng.integers(0,16,(n,n));field[:,:,6]=2
field[:225,:225]=old
# Open two road cuts through the former north and east map margins.
cut=(((X>=211)&(X<=226)&(abs(wy-(-5400+1350*np.sin(wx/5400)))<345))|((Y>=211)&(Y<=226)&(abs(wx-(-4200+630*np.sin(wy/3900)))<345)))
field[cut]=np.array([0,32,0,32,0,4,2],np.uint8)
edge=(X<=5)|(Y<=3)|(X>=n-7)|(Y>=n-9)
field[:,:,3][~west&edge]|=64
(out/'war3map.w3e').write_bytes(b[:off]+st.pack('<IIff',n,n,-14336,-14336)+field.tobytes())
wpm=(base/'war3map.wpm').read_bytes();oldp=np.frombuffer(wpm[16:],np.uint8).reshape(896,896)
def expand(a):return np.repeat(np.repeat(a[:-1,:-1],4,axis=0),4,axis=1)
pf=np.full((side*4,side*4),64,np.uint8);pf[expand(water)]=10;pf[expand(edge)]=206
pf[:896,:896]=oldp;pf[expand(cut)]=64
(out/'war3map.shd').write_bytes(bytes((side*4)**2))
# Use the existing map's doodad types and retain its special cliff doodad table.
d=(base/'war3map.doo').read_bytes();num=st.unpack_from('<I',d,12)[0];p=16;maxid=0
for _ in range(num):
 count=st.unpack_from('<I',d,p+42)[0];p+=46
 for __ in range(count):p+=4+8*st.unpack_from('<I',d,p)[0]
 maxid=max(maxid,st.unpack_from('<I',d,p)[0]);p+=4
new=bytearray();random.seed(718);added=0
hubs=[(-4300,21400),(20300,-4900),(18800,21300),(23300,5900)]
def decor(raw,x,y,var,scale):
 global added
 added+=1
 new.extend(st.pack('<4sI7fBBiiI',raw,var,x,y,0.,random.random()*6.28,scale,scale,scale,2,255,-1,0,maxid+added))
for k in range(7500):
 x=random.randrange(7,n-8);y=random.randrange(6,n-10);a=x*128-14336;b0=y*128-14336
 if west[y,x] or edge[y,x] or road[y,x] or any((a-hx)**2+(b0-hy)**2<1300**2 for hx,hy in hubs):continue
 if water[y,x]:
  if k%7==0:decor(b'LPcw',a,b0,0,.9)
  continue
 if wooded[y,x] and noise[y,x]>.02:
  decor(b'LTlt',a,b0,random.randrange(4),random.uniform(.9,1.3))
  pf[y*4+1:y*4+3,x*4+1:x*4+3]|=10
 elif k%6==0:decor(b'LRrk' if k%4 else b'LPrs',a,b0,0,random.uniform(.7,1.3))
for hx,hy in hubs:
 for i in [-1,1]:
  decor(b'LOlp',hx+350*i,hy-220,0,1.2)
(out/'war3map.doo').write_bytes(d[:12]+st.pack('<I',num+added)+d[16:p]+new+d[p:])
(out/'war3map.wpm').write_bytes(wpm[:8]+st.pack('<II',side*4,side*4)+pf.tobytes())
info=bytearray((base/'war3map.w3i').read_bytes());cp=info.index(b'TRIGSTR_018\0')+12
corners=list(st.unpack_from('<8f',info,cp))
for j,val in enumerate(corners):
 if val>0:corners[j]+=16384
st.pack_into('<8f',info,cp,*corners);st.pack_into('<ii',info,cp+48,340,340)
(out/'war3map.w3i').write_bytes(info)
# Replace the minimap with the expanded world while retaining the detailed original quadrant.
pal=np.array([(135,106,68),(155,128,82),(123,112,78),(126,127,116),(98,130,69),(70,112,66)],float)
rgb=pal[tile]+noise[:,:,None]*8;rgb[water]=[64,112,135];rgb[wooded&~road&~water]*=.83
atlas=Image.fromarray(np.uint8(np.clip(rgb,0,255))[::-1].copy()).resize((512,512),Image.Resampling.BILINEAR)
sz=round(512*224/352);im=Image.open(base/'war3mapMap.blp').convert('RGB');atlas.paste(im.resize((sz,sz)),(0,512-sz))
mini=atlas.resize((256,256),Image.Resampling.LANCZOS).quantize(256);palette=mini.getpalette();bgra=b''.join(bytes((palette[j+2],palette[j+1],palette[j],255)) for j in range(0,768,3))
mips=[mini.resize((256>>i,256>>i),Image.Resampling.NEAREST).tobytes() for i in range(9)]
off=156+1024;offsets=[]
for mip in mips:offsets.append(off);off+=len(mip)
(out/'war3mapMap.blp').write_bytes(b'BLP1'+st.pack('<6I',1,0,256,256,5,1)+st.pack('<16I',*(offsets+[0]*7))+st.pack('<16I',*([len(m) for m in mips]+[0]*7))+bgra+b''.join(mips))
assert Image.open(out/'war3mapMap.blp').size==(256,256)
for x,y in hubs:assert not pf[int((y+14336)/32),int((x+14336)/32)]&2,(x,y)
print('terrain',n,'doodads',added)

