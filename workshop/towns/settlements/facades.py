from plan import *
import architecture as lib
from courtlib import blp
from PIL import ImageFilter
lib.D=work
from architecture import Building
from math import sin,cos,pi
class House(Building):
 def beam(self,start,end,r,mat=2):
  a=np.array(start);b=np.array(end);v=b-a;v=v/np.linalg.norm(v)
  ref=np.array([0,0,1]) if abs(v[2])<.9 else np.array([1,0,0])
  u=np.cross(v,ref);u=r*u/np.linalg.norm(u);t=np.cross(v,u)
  ring=[-u-t,u-t,u+t,-u+t]
  for k in range(4):self.face([tuple(a+ring[k-1]),tuple(a+ring[k]),tuple(b+ring[k]),tuple(b+ring[k-1])],mat)
 def pennant(self,x,y,z,mat,w=17):
  self.block(x,y,z,3,3,43,2);self.face([(x,y,z+40),(x+w,y-1,z+36),(x+w*.8,y-2,z+20),(x,y,z+23)],mat)
 def window(self,x,y,z,w,h,wall=2):
  self.block(x,y,z,w+5,6,h+5,wall);self.block(x,y-4,z+3,w,3,h,12)
  self.block(x,y-6,z+2,2.8,3,h+1,wall);self.block(x,y-6,z+h*.55,w,3,3,wall)
  self.block(x,y-3,z-1,w+10,11,4,wall)
 def building(self,x,y,w,d,h,wall,roof,frame=True):
  self.block(x,y,-4,w+5,d+5,14,4);self.block(x,y,10,w,d,h,wall)
  self.roof(x,y,h+10,w+16,d+17,d*.44,roof)
  self.beam((x-w*.45,y,h+9+d*.44),(x+w*.45,y,h+9+d*.44),3,roof)
  if frame:
   for xx in (-.46,-.24,0,.24,.46):self.block(x+w*xx,y-d/2,10,5,5,h,2)
   for zz in (.12,.53,.97):self.block(x,y-d*.5,10+h*zz,w+2,5,5,2)
   for xx in (-.45,.25):self.beam((x+w*xx,y-d*.5-1,12+h*.56),(x+w*(xx+.19),y-d*.5-1,h+6),2,2)
  self.block(x,y-d/2-1,9,23,6,min(44,h*.65),2)
  for xx in [-.33,.32]:self.window(x+w*xx,y-d/2-2,10+h*.49,w*.122,h*.28)
  self.block(x-w*.30,y+d*.16,h+10,13,14,d*.48,5)
  # Backs and side elevations are visible when the camera turns or the street bends.
  for xx in (-.34,0,.34):
   self.block(x+w*xx,y+d*.5+1,h*.51,w*.12,5,h*.22,2)
   self.block(x+w*xx,y+d*.5+4,h*.51+3,w*.09,3,h*.17,12)
  for sign in (-1,1):
   for yy in (-.26,.26):
    self.block(x+sign*(w*.5+1),y+d*yy,h*.50,5,d*.13,h*.26,2)
    self.block(x+sign*(w*.5+4),y+d*yy,h*.50+3,3,d*.095,h*.20,12)
  for j in range(1,6):
   t=j/6;zh=10+h+(1-t)*d*.44
   self.block(x,y-t*(d+17)*.50,zh,w+12,2.1,1.9,roof)
 def arch(self,x,y,z,r,depth,mat=4):
  for j in range(11):
   a=pi*j/11;b=pi*(j+1)/11
   p=[(x+q*cos(v),z+q*sin(v)) for q,v in ((r,a),(r+8,a),(r+8,b),(r,b))]
   for off in (-depth/2,depth/2):self.face([(u,y+off,h) for u,h in p],mat)
   for k in range(4):self.face([(p[k-1][0],y-depth/2,p[k-1][1]),(p[k][0],y-depth/2,p[k][1]),(p[k][0],y+depth/2,p[k][1]),(p[k-1][0],y+depth/2,p[k-1][1])],mat)
 def turret(self,x,y,r,h,roof):
  self.drum(x,y,0,r,r*.94,h,5,12);self.drum(x,y,h-8,r*1.10,r*1.10,11,4,12)
  self.drum(x,y,h+3,r*1.22,r*.32,r*1.45,roof,12);self.drum(x,y,h+3+r*1.45,r*.38,0,r*.98,roof,12)
  self.window(x,y-r*.91,h-45,10,21,5)
def texture():
 rng=np.random.default_rng(315);sz=256;y,x=np.mgrid[:sz,:sz];basecols=[(200,174,133),(143,106,54),(85,54,36),(140,65,43),(130,128,119),(185,177,150),(73,91,109),(68,101,75),(61,73,119),(162,131,69),(151,52,48),(108,88,58),(86,128,139),(121,149,85),(130,109,91),(77,69,68)]
 atlas=np.empty((1024,1024,3),np.uint8)
 for k,col in enumerate(basecols):
  noise=rng.normal(0,4,(sz,sz))+2*cos(0)*np.sin(x/23+y/33)
  if k in (4,5,14,15):
   row=y//34;u=(x+(row%2)*36)%72;v=y%34;noise+=np.where((v<3)|(u<3),-33,np.where((v<6)|(u<5),13,0))+np.sin((x+(row%2)*36)//72*23+row)*8
  if k in (3,6,8):
   row=y//26;u=(x+(row%2)*15)%31;v=y%26;noise+=np.where((u<2)|(v>22-np.abs(u-15)*.23),-28,0)+7*np.cos(u/6)+.24*v
  if k in (1,2,11):noise+=np.sin(.75*x+1.4*np.sin(y/39))*6+np.where(x%37<2,-16,0)
  if k in (7,9,10):noise+=.06*y+np.cos(x/9)*6
  atlas[k//4*sz:k//4*sz+sz,k%4*sz:k%4*sz+sz]=np.clip(np.asarray(col)+noise[:,:,None],0,255)
 (art/'ThreeCities.blp').write_bytes(blp(Image.fromarray(atlas)))
def make(n):
 m=House(n);B=m.block;T=m.turret;H=m.building;P=m.pennant
 if n=='CarneWell':
  for j in range(12):
   a=j*pi/6;m.drum(24*cos(a),24*sin(a),0,8,8,22+(j%2)*2,4,6)
  for x in (-32,32):B(x,0,0,7,7,78,2)
  m.roof(0,0,76,86,65,31,1);m.beam((-34,0,55),(34,0,55),3);m.beam((0,0,55),(0,0,18),1,11)
  for x in (-45,44):m.drum(x,-19,0,7,9,14,11)
 elif n=='WatchHut':
  for x in (-26,26):
   for y in (-24,24):B(x,y,0,9,9,136,2)
  for z0 in (42,93):m.beam((-26,-24,z0-37),(26,-24,z0+4),4)
  B(0,0,92,78,73,8,11);B(0,0,99,64,59,18,2);m.roof(0,0,142,88,83,36,1)
  for x in (-12,12):m.beam((x,-32,0),(x,-31,96),2)
  for j in range(8):B(0,-32,5+12*j,25,4,3,2)
  P(31,0,154,7);m.drum(36,8,0,13,13,24,11)
 elif n in ('VillageHome','HerbHouse','HarvestBarn'):
  barn=n=='HarvestBarn';w,d=(167,91) if barn else (131,89);H(0,8,w,d,71 if barn else 63,0,1)
  for j in range(5):
   x=-w*.44+j*w*.21;B(x,-48,0,4,4,27,2)
  B(0,-48,13,w*.91,3,4,11)
  if n=='HerbHouse':
   for j in range(8):
    x=30+(j%4)*8;y=-60+(j//4)*9;m.drum(x,y,0,4,5,9,3);m.drum(x,y,8,6,2,11,13,6)
  if barn:
   for x in (-53,-29,47):m.drum(x,-49,0,11,12,23,1,8)
 elif n in ('VillageHall','GuildOffice'):
  H(0,3,201,119,108,0,1 if n=='VillageHall' else 3)
  H(-66,-38,73,58,78,0,1 if n=='VillageHall' else 3)
  if n=='VillageHall':
   for x in (-46,44):m.drum(x,-66,0,12,14,29,11,8)
   m.roof(27,-68,51,94,38,15,1)
  else:T(72,33,23,142,6);P(72,33,201,10)
 elif n=='AdventurersGuild':
  H(0,8,229,116,124,0,3);H(-72,-27,76,83,96,0,3)
  for x in (-34,34):B(x,-72,0,7,7,68,2)
  m.roof(0,-60,66,101,64,29,6)
  B(69,-56,55,39,6,32,11)
  for sign in (-1,1):m.beam((69-sign*11,-61,60),(69+sign*11,-61,82),2,9)
  for j in range(4):B(0,-76-j*6,0,76,9,13-j*3,4)
  H(59,44,94,79,164,0,3);m.roof(0,-24,140,69,61,29,3)
  for x in (-66,74):P(x,-65,85,10,24)
  B(-82,-73,17,39,11,37,2)
  for j in range(4):B(-96+8*j,-80,35+(j%2)*3,6,2,9,0)
 elif n=='ApothecaryShop':
  H(0,4,140,100,103,0,7);m.roof(0,-62,65,109,40,14,7)
  B(0,-68,19,86,16,6,2)
  for j in range(8):
   x=-34+10*j;m.drum(x,-68,25,4,5,8,7+j%4,9);m.drum(x,-68,33,2,2,5,12,8)
 elif n=='BurialChapel':
  B(0,0,0,170,104,11,4);H(0,8,132,84,81,15,6,False)
  for x in (-53,53):m.turret(x,-32,17,105,6)
  m.arch(0,-46,38,22,12,5)
  for x in (-53,53):m.drum(x,-48,0,8,9,21,4);m.drum(x,-48,21,3,0,14,9)
 elif n=='RingGate':
  for x in (-89,89):T(x,0,34,129,6);P(x,0,210,10)
  for x in (-49,49):B(x,0,0,14,42,73,4)
  m.arch(0,0,72,42,42,5);B(0,0,126,162,44,12,4)
  for j in range(-4,5):B(j*17,0,138,10,43,12,4)
 elif n=='RoyalResidence':
  H(0,8,241,120,151,5,8,False);H(0,-32,85,73,171,5,8,False)
  for x in (-108,108):T(x,-24,24,183,8);P(x,0,238,9)
  for x in (-63,-34,34,63):m.window(x,-54,84,15,30,5)
  for j in range(5):B(0,-80-j*6,0,93,12,18-j*3,5)
  P(0,-10,202,10,28)
  for side in (-1,1):
   sx=side*132
   H(sx,51,94,144,127,5,8,False);T(sx+side*27,87,23,218,8)
   for yy in (-16,34,70):B(sx+side*48,yy,88,6,15,29,12)
   T(side*61,29,15,221,8);m.drum(side*61,29,245,2,0,21,9,8)
  T(0,42,32,245,8);m.drum(0,42,323,3,0,25,9,8)
  for a in range(-3,4):B(a*13,-74,129,5,5,19,5)
 elif n=='BlueRoseHouse':
  H(0,7,220,119,126,5,6);H(74,-24,67,69,105,0,6)
  B(-64,-58,76,31,5,40,8)
  for j in range(5):
   a=j*2*pi/5;m.drum(-64+5*cos(a),-62+4*sin(a),87+4*sin(a),4,3,6,12,8)
  for x in (-44,40):P(x,-57,68,8)
 elif n=='ReliefCloister':
  H(0,16,207,92,95,0,3);m.roof(0,-46,63,195,46,20,3)
  for x in (-79,-39,0,39,79):B(x,-56,0,8,11,64,5)
  for x in (-58,-20,20,58):m.arch(x,-55,32,15,9)
  for x in (-58,58):B(x,-53,15,29,16,4,11)
 elif n=='CanalDepot':
  H(0,9,174,95,101,14,15);B(-46,-48,3,42,6,48,2)
  for j in range(5):
   x=8+(j%3)*18;y=-45-j//3*17;B(x,y,0,16,16,17,11);m.beam((x-7,y-9,1),(x+7,y-9,16),1.2,2)
 elif n=='RoyalGallery':
  H(0,8,211,113,129,5,8,False)
  for x in (-86,-43,0,43,86):B(x,-62,0,11,17,79,5);m.window(x,-50,88,16,25,5)
  B(0,-65,76,202,34,9,5)
  for j in range(4):m.arch(-64+43*j,-65,48,15,12,5)
 elif n=='MarketCloth':
  B(0,0,23,88,43,6,2)
  for x in (-40,40):
   for y in (-18,18):B(x,y,0,4,4,60,2)
  for j in range(6):m.roof(-39+j*16,0,58,16,60,15,10 if j%2==0 else 0)
  for j in range(7):m.drum(-33+11*j,-8,29,4.7,4,7+(j%3)*2,7+j%4,8)
 elif n=='WallArch':
  for x in (-83,83):B(x,0,-2,26,35,58,4);B(x,0,53,30,39,9,5)
  m.arch(0,0,54,69,32,4);B(0,0,128,184,40,10,5)
  for j in range(-5,6):B(j*17,0,138,9,38,13,4)
 elif n=='CapitalBasinBridge':
  for j in range(12):
   yy=(j-5.5)*14;hh=8+16*sin(pi*(j+.5)/12)
   B(0,yy,-2,105,15,hh+2,5)
   for x in (-50,50):B(x,yy,hh,7,15,15,4)
  for x in (-51,51):
   for y in (-75,75):B(x,y,10,9,9,33,5);m.drum(x,y,43,5,3,8,9,8)
 elif n in ('CounterQuiet','CounterOpen','CounterLevy'):
  pigment={'CounterQuiet':6,'CounterOpen':7,'CounterLevy':10}[n]
  B(0,6,0,87,55,6,4)
  for x in (-37,37):
   for y in (-15,28):B(x,y,5,5,5,67,2)
  m.roof(0,6,71,100,70,20,pigment);B(0,26,6,80,5,58,11);B(0,-12,23,82,20,7,2)
  if n=='CounterOpen':
   for j in range(7):m.drum(-31+j*10,-12,30,3.6,4,8,7+j%4,8)
  if n=='CounterLevy':
   for x in range(-36,40,11):B(x,-18,30,7,5,34,2)
  P(44,18,82,pigment,24)
 elif n=='BarleyBed':
  for j in range(6):
   for k in range(5):
    x=-41+j*16+3*sin(k+j);y=-36+k*17
    h=19+6*cos(j+k);m.beam((x,y,0),(x+2,y,h),1.3,13)
    for side in (-1,1):m.beam((x,y,h*.52),(x+4*side,y+2,h+1),1.35,1)
    m.drum(x+2,y,h,2.8,1.0,6,1,5)
 elif n=='YewParterre':
  B(0,0,0,93,43,7,5);B(0,0,6,85,35,4,14)
  for j in range(3):
   x=-28+j*28;m.drum(x,0,10,4,4,12,2);m.drum(x,0,19,11,16,13,7,10);m.drum(x,0,32,16,3,10,7,10)
 elif n=='BurialRow':
  for j in (-1,0,1):
   x=j*27;B(x,0,0,16,12,4,4);B(x,0,4,12,6,17+j*3,5);m.drum(x,0,20+j*3,6,3,5,5,6)
 else:
  from frontage import make as frontage
  frontage(m,n)
 m.save();p=work/'mesh'/(n+'.mdl');p.write_text(p.read_text().replace('Townscape\\Masonry.blp','Townscape\\ThreeCities.blp'))
 return len(m.faces)//3
models=['CarneWell','WatchHut','VillageHome','HerbHouse','HarvestBarn','AdventurersGuild','ApothecaryShop','BurialChapel','RingGate','RoyalResidence','BlueRoseHouse','ReliefCloister','CanalDepot','RoyalGallery','MarketCloth']
models+=['BarleyBed','YewParterre','BurialRow']
models+=['CounterQuiet','CounterOpen','CounterLevy']
models+=['WallArch','CapitalBasinBridge']
models+=['VillageHall','GuildOffice']
from frontage import names as district_frontages
models+=district_frontages
if __name__=='__main__':
 texture();print({n:make(n) for n in models})

