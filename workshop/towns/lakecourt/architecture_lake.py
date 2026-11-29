from project import *
from facades import House
import architecture as lib
from courtlib import blp
from math import cos,sin,pi
lib.D=work
models=['AudiencePalace','TriumphalGallery','MagicalAcademy','ArchiveCourt','KnightCasern','ImperialRegistry','BannerStand','ImperialGate','CopperMarket','GarrisonStores','SignalColumn','TourneyPavilion','ReedCouncil','RedEyeSanctuary','DragonTuskLodge','StiltDwelling','FerryLanding','SmokeRack','DrumLookout','FishWeir','ReedCanoe','SmallFangLodge','RazorTailBoathouse','SedgeClump','StandardPair']
models+=['EaglePillar','SandArc']
def atlas():
 from PIL import Image as Img
 rng=np.random.default_rng(508);Y,X=np.mgrid[:256,:256];a=np.zeros((1024,1024,3),np.uint8)
 for k,col in enumerate([(224,207,172),(177,141,75),(81,56,42),(134,62,40),(147,139,125),(213,204,182),(63,102,106),(61,104,67),(72,85,137),(206,165,74),(148,47,52),(121,94,62),(90,146,151),(121,145,73),(141,117,86),(64,67,74)]):
  noise=rng.normal(0,4,(256,256))
  if k in (0,4,5,14,15):
   v=Y%32;u=(X+(Y//32)%2*38)%76;noise+=np.where((v<2)|(u<3),-32,np.where((v<5)|(u<6),9,0))+4*np.sin(X/17+np.sin(Y/12))
  if k in (1,2,11,13):noise+=7*np.sin(X*(1.4 if k in (1,13) else .60)+np.sin(Y/24))+np.where(((X+Y//55)%19)<2,-22,0)
  if k in (3,6,8):noise+=np.where(((X+Y//24*13)%29<2)|(Y%24<3),-22,1)+4*np.cos(X/8)
  if k in (9,10):noise+=np.cos(X/9)*10+np.where(Y%41<3,10,0)
  a[k//4*256:k//4*256+256,k%4*256:k%4*256+256]=np.clip(np.array(col)+noise[:,:,None],0,255)
 (art/'LakeCourt.blp').write_bytes(blp(Img.fromarray(a)))
def make(n):
 m=House(n);B=m.block;R=m.drum;H=m.building;beam=m.beam
 def col(x,y,h,base=0):
  R(x,y,base,12,12,6,5,10);R(x,y,base+6,8,6,h-16,5,12);R(x,y,base+h-10,7,12,10,9,12)
 def flag(x,y,z,w=16):
  B(x,y,z,3,3,54,9);m.face([(x,y,z+53),(x+w,y+2,z+48),(x+w*.9,y+1,z+25),(x,y,z+29)],10)
 def dome(x,y,z,r):
  for j in range(6):
   a=j*pi/12;b=(j+1)*pi/12;R(x,y,z+r*sin(a),r*cos(a),r*cos(b),r*(sin(b)-sin(a)),6,20)
  R(x,y,z+r-1,4,1,18,9,10)
 def portico(x,y,w,h):
  for k in range(5):col(x+(k-2)*w/4,y,h)
  B(x,y,h,w+28,38,10,5);B(x,y,h+10,w+32,41,4,9);m.roof(x,y,h+14,w+34,55,20,6)
 def rack(x,y):
  for xx in (-39,39):B(x+xx,y,0,5,6,62,2)
  beam((x-44,y,60),(x+44,y,60),3)
  for j in range(6):
   xx=x-30+j*12;beam((xx,y,60),(xx,y,47-j%2*3),1,1);R(xx,y,25,2,6,12,6,7);R(xx,y,37,6,2,12,12,7)
 def deck(x,y,w,d,z=25):
  for xx in [-.42,.42]:
   for yy in [-.4,.4]:R(x+w*xx,y+d*yy,-24,6,5,z+25,2,8)
  for j in range(11):B(x+(j-5)*w/11,y,z,w/11-1,d,6,11)
 def hut(x,y,w,d,h,crest,mark):
  deck(x,y,w+24,d+31);B(x,y,32,w,d,h,1)
  m.roof(x,y,30+h,w+28,d+32,d*.59,mark)
  for j in range(11):
   xx=x+(j-5)*w/10
   for sign in (-1,1):beam((xx,y,31+h+d*.59),(xx,y+sign*(d/2+16),26+h),2,1)
  B(x,y-d/2-2,32,w*.23,4,h*.81,2)
  for xx in [-.44,.44]:B(x+xx*w,y-d/2-3,26,6,6,h+14,2)
  for xx in [-.32,.32]:B(x+xx*w,y-d/2-3,49,w*.12,5,10,2)
  for j in range(4):B(x,y-d/2-12-j*6,1,32,8,28-j*6,11)
  if crest:
   for side in [-1,1]:beam((x+side*26,y-d/2,46+h),(x-side*3,y-d/2,86+h),3,crest)
 def lodge(x,y,r,h,roof):
  deck(x,y,r*2.15,r*1.72,29);R(x,y,35,r,r*.96,h,1,12);R(x,y,35+h,r*1.18,r*.58,r*.54,roof,12);R(x,y,35+h+r*.54,r*.60,3,r*.54,roof,12)
  for j in range(12):
   a=j*pi/6;beam((x+r*1.16*cos(a),y+r*1.16*sin(a),35+h),(x+2*cos(a),y+2*sin(a),35+h+r*1.08),2,11)
  B(x,y-r+1,35,32,9,43,2)
  for j in range(24):
   a=j*math.tau/24;rr=r*1.14;beam((x+rr*cos(a),y+rr*sin(a),32+h),(x+r*.54*cos(a+.015),y+r*.54*sin(a+.015),38+h+r*.54),1.65,1)
  for j in range(12):
   a=j*pi/6;beam((x+r*cos(a),y+r*sin(a),31),(x+r*.98*cos(a),y+r*.98*sin(a),33+h),2.6,2)
  for sd in (-1,1):
   R(x+sd*27,y-r+2,30,6,6,52,11,8);m.face([(x+sd*26,y-r-5,78),(x+sd*43,y-r-4,76),(x+sd*39,y-r-6,51),(x+sd*26,y-r-5,57)],10 if roof==1 else 7)
 def tusk(x,y,base,side=1):
  for k in range(4):R(x+side*k*k*1.5,y,base+k*14,10-k*2,8-k*2,16,5,8)
 def canoe(x,y):
  for j in range(11):
   t=(j-5)/5;rr=max(2,18*(1-t*t));zz=10*t*t
   B(x+j*10-50,y,zz,11,rr*2,4,2)
   for sd in (-1,1):B(x+j*10-50,y+sd*rr,zz,11,4,12,11)
  for j in (-23,9,35):B(x+j,y,8,5,27,4,1)
 if n=='AudiencePalace':
  for k in range(4):B(0,8,k*6,347-k*12,195-k*12,8,5)
  H(0,25,226,110,133,5,6,False);R(0,25,147,51,51,32,5,18);dome(0,25,179,55)
  for sd in [-1,1]:
   H(sd*115,15,80,97,93,5,6,False);R(sd*134,38,109,20,20,28,5,12);dome(sd*134,38,136,23);flag(sd*148,-31,134)
  portico(0,-63,130,94)
  for j in range(7):B(0,-66-j*6,0,145,9,25-j*3,5)
 elif n in ('TriumphalGallery','ArchiveCourt','ImperialRegistry','KnightCasern','GarrisonStores','CopperMarket'):
  wall=5 if n not in ('GarrisonStores','KnightCasern') else 4
  H(0,7,173,92,99 if n!='GarrisonStores' else 75,wall,6 if n in ('TriumphalGallery','ArchiveCourt','ImperialRegistry') else 3,False)
  if n in ('TriumphalGallery','ImperialRegistry'):portico(0,-57,134,62);flag(70,-43,78)
  elif n=='ArchiveCourt':
   for x in (-67,-24,24,67):col(x,-56,69);m.arch(x+17,-55,39,13,9,5)
   B(0,-55,68,179,34,10,5)
  elif n=='KnightCasern':
   for x in (-70,70):R(x,-23,0,19,19,118,4,10);m.roof(x,-23,118,49,49,26,3);flag(x,-23,136)
   for j in range(5):beam((-26+j*13,-50,0),(-25+j*13,-40,56),2,9)
  elif n=='CopperMarket':
   for j in range(7):m.roof((j-3)*18,-54,57,18,47,14,10 if j%2 else 0)
   B(0,-62,22,126,24,5,11)
   for j in range(8):R(-53+j*15,-61,27,6,5,11,9 if j%2 else 6,8)
  else:
   for j in range(7):B(-50+j%4*25,-56-j//4*19,0,21,17,19,11)
 elif n=='MagicalAcademy':
  H(0,0,179,114,141,5,6,False);portico(0,-72,90,75)
  for x,y,r,h in [(-79,22,31,184),(68,29,24,154),(0,32,29,207)]:
   R(x,y,0,r,r,h,5,14);R(x,y,h-6,r+6,r+6,10,9,14);dome(x,y,h+3,r+5)
   for a in range(8):B(x+r*.94*cos(a*pi/4),y+r*.94*sin(a*pi/4),h-37,7,7,23,12)
 elif n=='BannerStand':
  for j in range(6):B(0,j*15-24,0,175,16,14+j*12,4);B(0,j*15-24,13+j*12,175,14,4,5)
  for x in (-77,0,77):col(x,55,119)
  m.roof(0,49,118,193,66,28,6);flag(-77,52,134);flag(77,52,134)
 elif n=='ImperialGate':
  for x in (-66,66):B(x,0,0,43,56,106,5);B(x,0,103,50,64,10,9);flag(x,0,132)
  m.arch(0,0,65,47,35,5);B(0,0,118,170,50,12,5);B(0,-26,106,53,5,15,10)
 elif n in ('SignalColumn','StandardPair','TourneyPavilion'):
  if n=='TourneyPavilion':
   for x in (-43,43):
    for y in (-34,34):col(x,y,65)
   m.roof(0,0,64,117,94,45,10);flag(0,0,102)
  else:
   for x in ([-29,29] if n=='StandardPair' else [0]):
    col(x,0,85);flag(x,0,82,24);R(x,0,1,17,17,8,4,12)
 elif n=='ReedCouncil':
  lodge(0,0,68,66,11);deck(0,-74,105,38);tusk(-36,-87,29,1);tusk(36,-87,29,-1)
 elif n=='RedEyeSanctuary':
  lodge(0,4,60,74,1);hut(46,15,54,49,40,0,13)
  for j in range(9):
   a=j*.65;R(64*cos(a),66*sin(a),28,6,7,13,10,8);R(64*cos(a),66*sin(a),41,6,1,14,13,6)
  R(-2,-61,87,11,8,8,10,12);flag(-41,-52,68,19)
 elif n in ('StiltDwelling','SmallFangLodge','RazorTailBoathouse','DragonTuskLodge'):
  if n=='DragonTuskLodge':
   lodge(0,3,55,54,11);tusk(-44,-49,24,1);tusk(44,-49,24,-1)
   for x in (-62,62):R(x,-30,23,16,16,24,10,10)
  elif n=='RazorTailBoathouse':hut(0,12,142,62,52,0,13);canoe(5,-62);deck(-66,-21,33,89,16)
  elif n=='SmallFangLodge':hut(0,8,122,81,60,5,11);rack(23,-59);tusk(-56,-39,28)
  else:hut(0,4,102,65,44,0,1)
 elif n=='FerryLanding':deck(0,0,144,65,23);canoe(0,-52);R(61,21,-12,7,7,63,2,8)
 elif n=='SmokeRack':rack(0,0);rack(10,27);R(-51,11,0,12,13,17,11,8)
 elif n=='DrumLookout':
  deck(0,0,79,68,73)
  for x in (-31,31):
   for y in (-23,23):B(x,y,71,6,6,61,2)
  m.roof(0,0,130,101,80,36,1);R(0,0,79,19,21,24,10,12);beam((-30,0,0),(30,0,74),3)
 elif n=='FishWeir':
  for j in range(13):
   xx=(j-6)*10;yy=abs(j-6)*5;R(xx,yy,-14,3,2,39+j%3*3,2,6)
   if j>0:beam((xx-10,abs(j-7)*5,18),(xx,yy,18),2,1)
  for j in range(5):R(-29+j*14,31,0,6,5,11,11,8)
 elif n=='ReedCanoe':canoe(0,0)
 elif n=='SedgeClump':
  for j in range(31):
   a=j*2.39;r=5+4*math.sqrt(j);x=r*cos(a);y=r*sin(a);h=16+j%8*4
   beam((x,y,-3),(x*1.25,y*1.25,h),1,13);R(x*1.25,y*1.25,h,2,1,6,1,6)
 else:
  from monuments import make as extra_model
  extra_model(m,n)
 m.save();p=work/'mesh'/(n+'.mdl');p.write_text(p.read_text().replace('Townscape\\Masonry.blp','Townscape\\LakeCourt.blp'))
if __name__=='__main__':
 atlas()
 for n in models:make(n)
 script=(prior/'convert.cjs').read_text().replace('ThreeCities.blp','LakeCourt.blp')
 (work/'convert.cjs').write_text(script)
 import subprocess
 subprocess.run(['node',str(work/'convert.cjs')],check=True)
 (art/'ReedCanoe.mdx').replace(art/'ReedFishingCanoe.mdx')

