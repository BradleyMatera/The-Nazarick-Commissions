from project_fs import *
from facades import House
import architecture
from courtlib import blp
from math import sin,cos,pi,tau
models=['TrailLeanTo','RefugeKitchen','HerbFrames','BoundaryOak','TrollThrone','StoneDrums','SnakeMouth','SerpentScreen','MossKnoll','TrailBeacon','SealChapterhouse','ScriptureBarracks','PilgrimHospice','GateChapel','VotiveTower','IncensePorch','AngelPlinth','PrayerCircle','ReliefArcade','SixfoldLantern']
raw=lambda n:'vF%02d'%models.index(n)
def atlas():
 rng=np.random.default_rng(445);y,x=np.mgrid[:256,:256];a=np.zeros((1024,1024,3),np.uint8)
 for k,c in enumerate([(227,214,173),(167,132,86),(83,62,44),(105,51,67),(125,120,105),(210,194,157),(62,75,103),(64,92,45),(95,62,91),(202,156,63),(154,62,49),(119,88,58),(87,150,153),(107,129,62),(122,111,91),(71,72,81)]):
  n=rng.normal(0,4,(256,256))
  if k in (0,4,5,14,15):n+=np.where((y%35<3)|((x+(y//35%2)*36)%78<3),-28,0)+5*np.cos(x/24+y/31)
  elif k in (1,2,11):n+=6*np.sin(x*.44+np.sin(y/22)*2)+np.where((x+y//32)%27<2,-24,0)
  elif k in (7,13):n+=10*np.sin(x/11+np.sin(y/7))+7*np.cos(y/8-np.cos(x/5))
  elif k==9:n+=8*np.cos(x/7)+10*(y%40<3)
  else:n+=np.where((y%26<2)|((x+y//26*11)%29<2),-17,0)
  a[k//4*256:k//4*256+256,k%4*256:k%4*256+256]=np.clip(np.array(c)+n[:,:,None],0,255)
 (art/'ForestScripture.blp').write_bytes(blp(Image.fromarray(a)))
def make(name):
 m=House(name);B=m.block;R=m.drum;beam=m.beam;H=m.building
 def rock(x,y,z,r,h,mat=4):
  R(x,y,z,r*.8,r,h*.37,mat,7);R(x,y,z+h*.37,r,r*.55,h*.63,mat,7)
 def post(x,y,h):R(x,y,0,7,6,h,2,8);R(x,y,h,6,0,13,11,8)
 def finial(x,y,z):
  R(x,y,z,6,4,17,9,10);R(x,y,z+17,9,0,19,9,6)
 def six(x,y,z,rad,mat):
  for j in range(6):
   a=j*tau/6;b=(j+1)*tau/6
   beam((x+rad*cos(a),y,z+rad*sin(a)),(x+rad*cos(b),y,z+rad*sin(b)),2.3,mat)
 def tree(x,y,z,s,canopy):
  for j in range(7):
   t=j*tau/7
   beam((x+cos(t)*54*s,y+sin(t)*50*s,z),(x+cos(t)*8*s,y+sin(t)*8*s,z+44*s),7*s,2)
  R(x,y,z,19*s,14*s,90*s,2,11);R(x,y,z+86*s,14*s,7*s,52*s,11,10)
  for j in range(6):
   t=j*tau/6+.3;u=x+cos(t)*47*s;v=y+sin(t)*44*s;h=z+(130+12*(j%3))*s
   beam((x,y,z+79*s),(u,v,h),5*s,2)
   if canopy:
    # Flatten overlapping leaf sprays and give the outer canopy an irregular, serrated silhouette.
    for k in range(10):
     a=k*tau/10+.35*j;lx=u+cos(a)*24*s;ly=v+sin(a)*24*s;lz=h+(k%3*4-3)*s
     hue=7 if (j+k)%3 else 13
     pts=[(lx+24*s*cos(a+q*tau/8)*(1 if q%2 else .84),ly+19*s*sin(a+q*tau/8),lz+(2 if q%2 else -3)*s) for q in range(8)]
     for q in range(8):m.face([pts[q-1],pts[q],(lx-2*s,ly+2*s,lz+10*s)],hue)
     for q in range(3):
      tip=a+q*.63;mx=lx+18*s*cos(tip);my=ly+16*s*sin(tip)
      m.face([(mx-5*s,my,lz+1*s),(mx+8*s*cos(tip),my+9*s*sin(tip),lz-6*s),(mx+4*s,my+3*s,lz+3*s)],hue)
 if name in ('TrailLeanTo','RefugeKitchen'):
  for x in (-43,0,43):
   beam((x,-43,0),(x,13,66),3.5);beam((x,43,0),(x,13,66),3.5)
  for j in range(8):
   x=-54+13.5*j
   for y,t in [(-46,1),(48,11)]:
    m.face([(x,y,8),(x+14,y,8),(x+14,13,65),(x,13,65)],t if j%3 else 7)
  for x in (-51,51):post(x,-55,44)
  if name=='RefugeKitchen':
   for j in range(9):rock(28+15*cos(j*tau/9),-65+15*sin(j*tau/9),0,5,6)
   beam((7,-65,1),(26,-65,39),2);beam((47,-65,1),(26,-65,39),2);R(27,-65,9,10,13,13,15)
 elif name=='HerbFrames':
  for x in (-31,31):post(x,0,54);post(x,24,45)
  for z0 in (19,46):B(0,10,z0,77,36,4,11)
  for j in range(8):
   x=-30+9*j;beam((x,1,46),(x-2,0,34),1,1);R(x-2,0,22,3,6,13,7+j%2*6,7)
 elif name=='BoundaryOak':tree(0,0,0,1.25,True);B(0,-21,52,23,4,33,11);six(0,-24,67,8,1)
 elif name=='TrollThrone':
  for j in range(4):B(0,12+j*5,j*12,148-18*j,97-10*j,13,14)
  rock(0,40,44,38,84);rock(-36,15,44,17,38);rock(36,15,44,17,38)
  for x in (-64,64):post(x,-30,90);beam((x,-30,64),(x*.78,-30,109),5,0)
 elif name=='StoneDrums':
  for j,(x,y) in enumerate([(-27,6),(14,16),(34,-13)]):
   R(x,y,0,17,23,34+j*4,2,12);R(x,y,34+j*4,24,22,5,1,12)
   for a in range(8):
    t=a*pi/4;beam((x+17*cos(t),y+17*sin(t),4),(x+22*cos(t+.27),y+22*sin(t+.27),33+j*4),1.2,0)
 elif name in ('SnakeMouth','MossKnoll'):
  for j in range(13):
   a=(j/12)*pi;rock(79*cos(a),8+44*sin(a),0,32+8*sin(a),45+42*sin(a),4 if j%3 else 7)
  if name=='SnakeMouth':
   B(0,40,0,111,8,69,15)
   for side in (-1,1):
    for j in range(4):
     x=side*(47+j*9);beam((x,15,70-j*8),(side*(36+j*11),-17,49-j*9),3.5,0)
    beam((side*81,-5,3),(side*44,25,40),7,2)
   for j in range(5):beam((-39+j*15,-30,1),(-47+j*19,27,5),2.1,11)
   for j in range(8):
    x=-63+j*18;beam((x,18,73-abs(x)*.22),(x+8,-7,51-abs(x)*.20),4,2)
  else:tree(-15,35,42,.63,True)
 elif name=='SerpentScreen':
  for j in range(6):
   x=-44+j*18;post(x,9*sin(j),45+j%3*13);beam((x,9*sin(j),35),(x+15,9*sin(j+1),30),2)
 elif name=='TrailBeacon':
  post(0,0,86);B(0,0,65,46,9,10,11);B(0,0,50,33,10,9,1)
 elif name in ('SealChapterhouse','ScriptureBarracks','PilgrimHospice','GateChapel','IncensePorch','ReliefArcade'):
  big=name in ('SealChapterhouse','GateChapel');w=171 if big else 125;d=94 if big else 74;h=106 if big else 68
  roof=8 if name=='SealChapterhouse' else 6 if name in ('GateChapel','ScriptureBarracks') else 3
  H(0,9,w,d,h,5 if big else 0,roof,False)
  for j in range(4):
   x=(j-1.5)*w/4;B(x,-d/2-17,2,13,16,6,4);R(x,-d/2-17,8,5.6,5,45,0,10);R(x,-d/2-17,53,8,8,6,9,8)
  B(0,-d/2-16,59,w+5,29,6,5);m.roof(0,-d/2-16,65,w+10,32,14,roof)
  for j in range(4):B(0,-d/2-22-j*7,0,w*.6-j*4,15,12-j*3,4)
  if big:
   for x in (-w*.48,w*.48):
    R(x,-12,0,21,19,h+17,5,10);R(x,-12,h+17,24,0,51,roof,10);finial(x,-12,h+68)
   six(0,-d/2-1,h+21,15,9)
   if name=='SealChapterhouse':B(0,-d/2+5,9,33,8,47,15);six(0,-d/2,35,11,9)
  elif name=='PilgrimHospice':
   for x in (-36,0,35):B(x,-59,11,24,33,6,1);B(x,-55,17,20,23,3,0)
  elif name=='ScriptureBarracks':
   for x in (-52,53):m.pennant(x,-51,27,9)
  else:
   for j in range(6):R(j*14-35,-51,12,4,7,13,9 if j%2 else 14,9)
 elif name=='VotiveTower':
  R(0,0,0,23,17,90,5,10);R(0,0,90,23,22,9,9,10)
  for j in range(6):
   x=14*cos(j*tau/6);y=14*sin(j*tau/6);R(x,y,99,3,3,24,0,7)
  R(0,0,123,25,0,32,8,10);finial(0,0,153)
 elif name=='AngelPlinth':
  B(0,0,0,42,38,10,4);R(0,0,10,17,12,41,5,8);R(0,0,51,8,0,19,0,10);rock(0,0,65,6,10,9)
  for s in (-1,1):
   for j in range(5):beam((s*3,0,56+j),(s*(15+3*j),1,61+4*j),2.4,0)
 elif name=='PrayerCircle':
  for j in range(12):
   a=j*tau/12;b=(j+1)*tau/12;beam((60*cos(a),60*sin(a),2),(60*cos(b),60*sin(b),2),2,9)
   if j%2==0:R(62*cos(a),62*sin(a),0,6,5,19,5,9)
 else:
  R(0,0,0,9,6,58,5,8);R(0,0,58,13,10,6,9,6);R(0,0,64,9,7,16,12,6);R(0,0,80,13,0,16,8,6)
 m.save();p=mesh/(name+'.mdl');p.write_text(p.read_text().replace('Townscape\\Masonry.blp','Townscape\\ForestScripture.blp'))
if __name__=='__main__':
 architecture.D=here
 atlas()
 for name in models:make(name)
 (here/'convert.cjs').write_text((lake/'convert.cjs').read_text().replace('LakeCourt.blp','ForestScripture.blp'))
 subprocess.run(['node',str(here/'convert.cjs')],check=True)

