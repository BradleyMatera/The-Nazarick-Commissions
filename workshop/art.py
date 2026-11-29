from pathlib import Path
import sys,math,struct as S,random
sys.path.insert(0,'localpy')
from PIL import Image,ImageDraw,ImageEnhance
from data import *
p=out/'Nazarick';p.mkdir(exist_ok=True)
atlas=Image.open(Path.home()/'.codex/generated_images/01a22091-95fb-7662-911a-461b3a0648ba/exec-9d880b78-919b-496c-97ca-80b0c9b8fac3.png').convert('RGB')
ids=codes+[f'Ag0{j}' for j in range(8)]+[f'Am0{j}' for j in range(6)]+['AzBK','AzGT']
def blp(im):
 im=im.convert('RGB').quantize(256);w,h=im.size;pal=im.getpalette();pal+=([0]*(768-len(pal)))
 table=b''.join(bytes([pal[i+2],pal[i+1],pal[i],255]) for i in range(0,768,3));mips=[]
 while True:
  mips.append(im.tobytes())
  if im.size==(1,1):break
  im=im.resize((max(1,im.width//2),max(1,im.height//2)),Image.Resampling.NEAREST)
 off=1180;offsets=[]
 for m in mips:offsets.append(off);off+=len(m)
 return b'BLP1'+S.pack('<6I',1,0,w,h,5,1)+S.pack('<16I',*(offsets+[0]*(16-len(mips))))+S.pack('<16I',*([len(m) for m in mips]+[0]*(16-len(mips))))+table+b''.join(mips)
def crop(i):
 x=i%8;y=i//8;s=atlas.width/8
 return atlas.crop((round(x*s)+2,round(y*s)+2,round((x+1)*s)-2,round((y+1)*s)-2)).resize((64,64),Image.Resampling.LANCZOS)
for i,raw in enumerate(ids):
 im=crop(i);draw=ImageDraw.Draw(im);draw.rectangle((0,0,63,63),outline=(31,26,32),width=2);draw.line((2,60,2,2,61,2),fill=(136,112,85));draw.line((2,61,61,61,61,3),fill=(55,45,51))
 for disabled in (False,True):
  prefix='DIS' if disabled else '';folder=out/'ReplaceableTextures'/('CommandButtonsDisabled' if disabled else 'CommandButtons');folder.mkdir(parents=True,exist_ok=True)
  (folder/(prefix+'BTN'+raw+'.blp')).write_bytes(blp(ImageEnhance.Brightness(im).enhance(.36) if disabled else im))
 row=next(r for r in at[1] if r[1]==raw);edit(row,'aart',3,'ReplaceableTextures\\CommandButtons\\BTN'+raw+'.blp')
(out/'war3map.w3a').write_bytes(pack(at,True))
# Build an original spell seal for every incantation. Each combines its own ring, radial marks and center silhouette.
from math import sin,cos,pi
def shape(r,a,z=0):return (r*cos(a),r*sin(a),z)
def vec(v):return '{ '+', '.join(f'{x:.5f}' for x in v)+' }'
def geo(vertices,faces,mat,bone):
 ss=['Geoset {',f'Vertices {len(vertices)} {{']+[vec(a)+',' for a in vertices]+['}',f'Normals {len(vertices)} {{']
 ss+=['{ 0, 0, 1 },']*len(vertices)+['}',f'TVertices {len(vertices)} {{']+[vec((.1+(j%4)*.24,.1+((j//4)%4)*.24))+',' for j in range(len(vertices))]+['}','VertexGroup { '+('0,'*len(vertices))+' }',f'Faces 1 {len(faces)*3} {{ Triangles {{ {{'+','.join(str(a) for tri in faces for a in tri)+'}, } }','Groups 1 1 { Matrices { '+str(bone)+' }, }','MinimumExtent { -160,-160,-15 }, MaximumExtent { 160,160,260 }, BoundsRadius 320,',f'MaterialID {mat}, SelectionGroup 0,','}'];return '\n'.join(ss)
md=Path('models');md.mkdir(exist_ok=True)
extent='MinimumExtent { -160,-160,-15 }, MaximumExtent { 160,160,260 }, BoundsRadius 320,'
def sequences(seq):return 'Sequences '+str(len(seq))+' {\n'+'\n'.join('Anim "'+n+'" { Interval { '+str(a)+','+str(b)+' }, '+('NonLooping,' if n in ('Death','Attack','Spell') else '')+extent+' }' for n,a,b in seq)+'\n}'
def header(n,seq,tex,add=False):
 return '\n'.join(['Version { FormatVersion 800, }','Model "'+n+'" { BlendTime 70, '+extent+' }',sequences(seq),'Textures '+str(len(tex))+' { '+' '.join('Bitmap { Image "Nazarick\\'+t+'", }' for t in tex)+' }','Materials '+str(len(tex))+' { '+' '.join('Material { Layer { '+('FilterMode Additive, Unshaded,' if add else 'FilterMode None,')+' TwoSided, static TextureID '+str(i)+', } }' for i in range(len(tex)))+' }'])
def track(kind,entries):return kind+' '+str(len(entries))+' { Linear, '+' '.join(str(t)+': '+vec(v)+',' for t,v in entries)+' }'
def bone(name,idx,keys):return 'Bone "'+name+'" { ObjectId '+str(idx)+', GeosetId Multiple, GeosetAnimId None, '+keys+' }'
seq=[('Stand',0,2000),('Death',2100,2400)]
for i,raw in enumerate(ids):
 vs=[];fs=[]
 def seg(a,b,w):
  dx=b[0]-a[0];dy=b[1]-a[1];l=math.hypot(dx,dy)
  if l<.001:return
  v=-dy*w/l;u=dx*w/l;n=len(vs);vs.extend([(a[0]+v,a[1]+u,a[2]),(b[0]+v,b[1]+u,b[2]),(b[0]-v,b[1]-u,b[2]),(a[0]-v,a[1]-u,a[2])]);fs.extend([(n,n+1,n+2),(n,n+2,n+3)])
 def loop(rad,n,z=0,step=1,offset=0,width=1.4):
  for j in range(n):seg(shape(rad,2*pi*j/n+offset,z),shape(rad,2*pi*(j+step)/n+offset,z),width)
 n=5+i%7;loop(120,50);loop(95,50,width=.8);loop(62,n,3,2,i*.19,1.8)
 for j in range(n):
  a=j*2*pi/n;seg(shape(80,a-.12),shape(113,a),2);seg(shape(113,a),shape(81,a+.12),1);seg(shape(40,a),shape(22,a+.22,10+i%4*7),2)
 content=header(raw,seq,['Light.tga'],True)+geo(vs,fs,0,0)+bone('Orbit',0,track('Rotation',[(j*500,(0,0,sin(j*pi/8),cos(j*pi/8))) for j in range(5)])+track('Scaling',[(0,(.72,.72,.72)),(300,(1,1,1)),(2000,(1,1,1)),(2100,(1,1,1)),(2400,(.01,.01,.01))]))+'PivotPoints 1 { { 0,0,0 }, }'
 (md/(raw+'.mdl')).write_text(content)
# A painted material atlas in separate strips permits small details to stay readable at RTS scale.
colors={'Ivory':(218,203,167),'Onyx':(36,29,55),'Lining':(103,31,65),'Gold':(208,153,57),'Steel':(106,130,159),'Crimson':(240,43,62),'Void':(23,17,26),'Bark':(73,54,72),'Violet':(161,86,218),'Ice':(116,202,242)}
for label,col in colors.items():
 im=Image.new('RGB',(32,32));pix=im.load()
 for y in range(32):
  for x in range(32):
   f=.83+.16*math.sin((x+y)*.18)+.12*(1-y/32)+.08*math.sin(x*2.3-y*1.7);pix[x,y]=tuple(max(0,min(255,int(c*f))) for c in col)
 (p/(label+'.blp')).write_bytes(blp(im))
seq=[('Stand',0,2000),('Walk',2100,2900),('Attack',3000,3700),('Spell',3800,4700),('Death',4800,5900),('Decay Flesh',6000,6800),('Stand Hit',7000,7300),('Portrait',7500,9500)]
class Figure:
 def __init__(self,n,bones):self.n=n;self.bones=bones;self.parts={}
 def tube(self,b,c,rings,k=10):
  vv,ff=self.parts.setdefault((b,c),([],[]));start=len(vv)
  for x,y,z,rx,ry in rings:
   for j in range(k):
    a=2*pi*j/k;vv.append((x+rx*cos(a),y+ry*sin(a),z))
  for t in range(len(rings)-1):
   for j in range(k):
    a=start+t*k+j;b0=start+t*k+(j+1)%k;ff.extend([(a,b0,a+k),(b0,b0+k,a+k)])
  for j in range(1,k-1):ff.extend([(start,start+j+1,start+j),(start+(len(rings)-1)*k,start+(len(rings)-1)*k+j,start+(len(rings)-1)*k+j+1)])
 def orb(self,b,c,x,y,z,rx,ry,rz):
  self.tube(b,c,[(x,y,z+rz*sin(a),max(.1,rx*cos(a)),max(.1,ry*cos(a))) for a in [-pi/2,-1,-.45,0,.45,1,pi/2]],12)
 def emit(self):
  cols=list(colors);body=[header(self.n,seq,[c+'.blp' for c in cols])]
  for (j,c),(vs,fs) in self.parts.items():body.append(geo(vs,fs,cols.index(c),j))
  for j,(label,pivot) in enumerate(self.bones):
   sign=(-1)**j; angles=[(0,0),(1000,2*sign),(2000,0),(2100,-9*sign),(2500,9*sign),(2900,-9*sign),(3000,0),(3200,(-20 if j else -8)*sign),(3390,(26 if j else 8)*sign),(3700,0),(3800,0),(4070,(-23 if j else -7)*sign),(4450,-10*sign),(4700,0),(4800,0),(5650,65),(5900,78),(6000,78),(6800,78),(7000,0),(7120,6),(7300,0)]
   tr=track('Rotation',[(t,(0,sin(a*pi/360),0,cos(a*pi/360))) for t,a in angles])
   tr+=track('Translation',[(0,(0,0,0)),(1000,(0,0,2)),(2000,(0,0,0)),(2100,(0,0,0)),(2500,(0,0,3)),(2900,(0,0,0)),(4800,(0,0,0)),(5900,(0,0,-30)),(6000,(0,0,-30)),(6800,(0,0,-160)),(7000,(0,0,0))])
   body.append(bone(label,j,tr))
  piv=[v for l,v in self.bones]
  for j,(name,pos) in enumerate([('Origin Ref',(0,0,3)),('Overhead Ref',(0,0,142)),('Chest Ref',(0,0,83)),('Hand Right Ref',(12,-30,86))]):
   body.append(f'Attachment "{name}" {{ ObjectId {len(self.bones)+j}, Parent 0, AttachmentID {j}, }}');piv.append(pos)
  headheight={'SorcererKing':119,'DarkYoung':91,'ElementalSkull':65,'BlackWings':104,'BloodValkyrie':100,'GlacierMarshal':102,'DarkWarrior':110}[self.n]
  body.append('Camera "Portrait" { Position { 149,-18,'+str(headheight+10)+' }, FieldOfView 0.56, FarClip 900, NearClip 5, Target { Position { 0,0,'+str(headheight)+' }, } }')
  body+=['PivotPoints '+str(len(piv))+' { '+''.join(vec(v)+',' for v in piv)+' }'];(md/(self.n+'.mdl')).write_text('\n'.join(body))
f=Figure('SorcererKing',[('Robe',(0,0,10)),('StaffArm',(0,-23,88)),('CastingArm',(0,23,88))])
f.tube(0,'Onyx',[(0,0,3,30,42),(-4,0,16,31,46),(0,0,52,19,25),(0,0,89,18,35),(0,0,101,13,24)],16)
for s in [-1,1]:
 f.tube(0,'Lining',[(18,12*s,5,7,6),(15,11*s,50,6,5),(14,16*s,89,5,6)],8)
 f.tube(0,'Gold',[(23,15*s,4,2,2),(19,15*s,48,2,2),(17,20*s,88,3,3)],7)
 f.orb(0,'Gold',0,30*s,99,19,17,11);f.orb(0,'Crimson',5,31*s,104,13,13,12)
 f.tube(0,'Gold',[(0,36*s,99,9,8),(-5,43*s,115,5,4),(-8,48*s,126,1,1)],8)
 f.tube(1 if s==-1 else 2,'Onyx',[(0,26*s,94,12,11),(4,36*s,79,13,12),(15,38*s,73,14,14)],10)
 for j in range(4):f.tube(1 if s==-1 else 2,'Ivory',[(18,34*s+j*2,74,2,2),(28+j,34*s+j*2,76,1.4,1.3)],6)
f.orb(0,'Onyx',-5,0,117,22,22,25);f.orb(0,'Ivory',9,0,119,15,15,17);f.orb(0,'Ivory',14,0,107,9,11,7)
for s in [-1,1]:
 f.orb(0,'Void',21,s*7.4,122,4.5,5,4.6);f.orb(0,'Crimson',25,s*7.5,122,1.8,2.2,2.3)
for j in range(6):f.orb(0,'Void',22,-6+j*2.4,109,1.5,.65,2)
f.orb(0,'Crimson',19,0,78,8,8,9)
f.tube(1,'Gold',[(24,-40,2,2,2),(24,-40,138,3,3)],9)
for j in range(5):
 a=j*2*pi/5;f.tube(1,'Gold',[(24,-40,128,3,3),(24+11*cos(a),-40+11*sin(a),140,2.5,2.5),(24+8*cos(a),-40+8*sin(a),154,1.6,1.6)],7);f.orb(1,'Violet' if j%2 else 'Crimson',24+8*cos(a),-40+8*sin(a),154,3,3,3)
f.emit()
f=Figure('DarkYoung',[('Carapace',(0,0,58))]+[(f'Tendril{j}',(0,0,65)) for j in range(6)])
f.orb(0,'Bark',0,0,82,40,34,37);f.orb(0,'Void',30,0,86,12,24,19)
for j in range(10):
 a=2*pi*j/10;f.tube(0,'Ivory',[(38,20*cos(a),86+16*sin(a),2.4,2.4),(39,14*cos(a),86+11*sin(a),.4,.4)],6)
for j in range(6):
 a=2*pi*j/6;f.tube(j+1,'Bark',[(18*cos(a),18*sin(a),76,15,15),(42*cos(a),42*sin(a),55,13,13),(59*cos(a+.18),59*sin(a+.18),22,9,9),(75*cos(a+.26),75*sin(a+.26),3,4,5)],10)
 f.tube(j+1,'Bark',[(15*cos(a),15*sin(a),98,11,11),(38*cos(a),38*sin(a),122,8,8),(40*cos(a+.35),40*sin(a+.35),145,5,5),(30*cos(a+.6),30*sin(a+.6),160,1,1)],9)
 f.orb(0,'Crimson',32*cos(a),28*sin(a),99,4,4,4)
f.emit()
f=Figure('ElementalSkull',[('Skull',(0,0,48)),('Shards',(0,0,55))]);f.orb(0,'Ivory',0,0,67,22,20,24);f.orb(0,'Ivory',8,0,49,15,14,9)
for s in [-1,1]:
 f.orb(0,'Void',17,s*10,69,7,7,7);f.orb(0,'Ice',22,s*10,69,4,4,4)
for j in range(8):
 a=j*pi/4;f.tube(1,'Ice' if j%2==0 else 'Violet',[(25*cos(a),25*sin(a),45,1,1),(33*cos(a),33*sin(a),64,5,5),(37*cos(a),37*sin(a),79+j%3*3,1,1)],5)
f.emit()




# Named guardian silhouettes are built for the overhead RTS camera.
def gem(f,b,c,x,y,z,r):
 f.tube(b,c,[(x,y,z-r,1,1),(x,y,z,r,r),(x,y,z+r,1,1)],6)
def wing(f,b,y,light):
 s=1 if y>0 else -1
 f.tube(b,'Onyx',[(-5,y,73,7,6),(-27,y+23*s,95,6,5),(-46,y+49*s,117,3,2)],8)
 for j in range(7):
  k=j/6;ox=-9-36*k;oy=y+s*(11+38*k);oz=80+35*k
  f.tube(b,light if j%3==0 else 'Onyx',[(ox,oy,oz,4,4),(ox-14,oy+6*s,oz-10,6,4),(ox-28-7*k,oy+(10+9*k)*s,oz-28+7*k,1,.45)],7)
f=Figure('BlackWings',[('Gown',(0,0,0)),('RightWing',(-5,-20,75)),('LeftWing',(-5,20,75))])
f.tube(0,'Ivory',[(0,0,2,24,31),(-3,0,16,24,32),(0,0,56,10,14),(0,0,78,13,19),(0,0,87,10,16)],14)
f.tube(0,'Gold',[(1,0,57,10,14),(1,0,63,11,15)],14)
f.orb(0,'Onyx',-3,0,106,13,15,19);f.orb(0,'Ivory',5,0,102,9,11,13)
for s in [-1,1]:
 f.tube(0,'Onyx',[(-6,s*9,112,7,7),(-9,s*11,90,8,6),(-15,s*10,54,4,4)],9)
 f.tube(0,'Ivory',[(0,s*9,116,4,4),(1,s*18,124,3,3),(10,s*20,130,1,1)],8)
 f.orb(0,'Gold',13,s*4.5,105,1.5,2.1,1.2);f.tube(0,'Ivory',[(0,s*14,84,6,5),(1,s*22,70,5,5),(12,s*24,62,3,3)],8)
 wing(f,1 if s<0 else 2,s*14,'Steel')
gem(f,0,'Gold',12,0,81,5);f.emit()
f=Figure('BloodValkyrie',[('Cuirass',(0,0,5)),('LanceArm',(0,-12,80)),('Gauntlet',(0,12,80))])
f.tube(0,'Crimson',[(0,0,25,22,27),(0,0,52,13,18),(0,0,64,10,12),(0,0,82,15,20)],12)
for s in [-1,1]:
 f.tube(0,'Steel',[(0,s*10,5,9,7),(0,s*10,23,6,6),(0,s*9,45,8,7)],9)
 f.orb(0,'Crimson',0,19*s,81,9,12,8)
 f.tube(0,'Steel',[(0,s*14,88,6,5),(-3,s*23,97,3,3),(-6,s*28,108,.8,.8)],8)
 f.tube(1 if s<0 else 2,'Crimson',[(0,s*17,80,7,7),(1,s*24,65,6,5),(16,s*24,67,4,4)],8)
f.orb(0,'Steel',-3,0,101,13,15,16);f.orb(0,'Ivory',5,0,99,10,11,13)
f.tube(0,'Steel',[(-4,0,114,8,9),(-13,0,100,10,9),(-20,0,75,6,6),(-25,0,58,2,2)],8)
f.tube(1,'Gold',[(17,-25,9,2,2),(17,-25,115,2,2)],8)
f.tube(1,'Crimson',[(17,-25,96,3,3),(17,-25,117,6,8),(17,-25,151,.6,.6)],8)
gem(f,0,'Crimson',15,0,75,5);f.emit()
f=Figure('GlacierMarshal',[('Thorax',(0,0,15))]+[('Blade'+str(j),(0,(-1)**j*21,73+(j//2)*16)) for j in range(4)])
f.orb(0,'Ice',-6,0,64,24,26,36);f.orb(0,'Steel',-22,0,51,18,24,29);f.orb(0,'Ice',5,0,101,18,19,18)
for j in range(6):
 a=2*pi*j/6;f.tube(0,'Steel',[(15*cos(a),15*sin(a),49,7,7),(31*cos(a),32*sin(a),30,5,5),(43*cos(a),44*sin(a),4,2,2)],7)
for j in range(4):
 s=(-1)**j;z0=65+(j//2)*20;y=s*(30+(j//2)*13);x=9 if j<2 else -6
 f.tube(j+1,'Ice',[(x,s*15,z0,8,8),(x-4,y,z0-7,7,6),(x+19,y+s*7,z0+1,5,4)],8)
 f.tube(j+1,'Gold',[(x+18,y+s*7,z0-10,2,3),(x+18,y+s*7,z0+9,2,3)],6)
 f.tube(j+1,'Ice',[(x+18,y+s*7,z0+6,5,2),(x+27,y+s*11,z0+32,5,2),(x+32,y+s*13,z0+53,.5,.5)],6)
for s in [-1,1]:
 f.orb(0,'Crimson',18,9*s,104,2.8,3.3,2.4)
 f.tube(0,'Ivory',[(15,s*9,94,4,4),(24,s*13,87,3,3),(31,s*8,94,1,1)],7)
f.emit()



f=Figure('DarkWarrior',[('BlackPlate',(0,0,10)),('GreatswordR',(0,-19,88)),('GreatswordL',(0,19,88))])
f.tube(0,'Onyx',[(0,0,44,15,19),(0,0,62,12,16),(0,0,86,21,28),(0,0,96,15,19)],12)
f.tube(0,'Lining',[(-12,0,91,8,24),(-18,0,57,8,23),(-27,0,13,6,30)],10)
f.tube(0,'Gold',[(0,0,57,15,18),(0,0,61,15,18)],12)
f.orb(0,'Onyx',1,0,109,14,16,18);f.tube(0,'Steel',[(11,0,99,5,10),(12,0,111,5,14),(9,0,120,3,10)],10)
f.tube(0,'Void',[(15,0,109,2,13),(15,0,113,3,13)],8)
for j,s in enumerate([-1,1],1):
 f.orb(0,'Crimson',17,6*s,111,2,3,1)
 f.tube(0,'Gold',[(0,10*s,120,4,4),(-3,16*s,131,3,3),(-6,15*s,137,1,1)],7)
 f.tube(0,'Steel',[(3,11*s,3,11,8),(0,10*s,22,7,6),(0,11*s,45,7,8)],8)
 f.orb(0,'Onyx',0,23*s,91,13,13,9)
 f.tube(j,'Steel',[(0,20*s,87,7,8),(2,31*s,68,6,6),(17,33*s,73,6,5)],8)
 f.tube(j,'Gold',[(17,33*s,63,2,2),(17,33*s,84,3,3)],6)
 f.tube(j,'Gold',[(17,33*s,81,3,8),(17,33*s,85,3,10)],6)
 f.tube(j,'Steel',[(17,33*s,84,3,6),(21,35*s,102,3,6),(28,40*s,148,2,5),(32,41*s,162,.6,.6)],6)
f.emit()


