import math,re,json
import numpy as np
from plan import centers,inputs,work,out
from river import bed,pool
from streets import geometry

def make(m,n):
 B=m.block;H=m.building
 if n in ('GuildStreet','BurgessCourt','SilkMercers'):
  elegant=n=='SilkMercers'
  forms={'GuildStreet':[( -111,7,98,83,94,6),(0,0,113,96,137,3),(113,15,94,76,87,7)],
         'BurgessCourt':[(-94,9,119,90,127,3),(30,7,104,82,85,6),(103,82,62,62,134,6)],
         'SilkMercers':[(-113,15,102,86,123,8),(0,6,117,99,155,6),(120,21,106,84,107,3)]}
  for j,(x,y,w,d,h,r) in enumerate(forms[n]):
   H(x,y,w,d,h,5 if elegant else 0,r)
   if j!=2:
    # Gabled dormer facing the street, with its ridge perpendicular to the main house.
    z=h+17;B(x,y-d*.30,z,33,32,21,0)
    m.face([(x-20,y-d*.30-17,z+18),(x+20,y-d*.30-17,z+18),(x,y-d*.30-17,z+39)],0)
    for side in (-1,1):m.face([(x,y-d*.30-19,z+41),(x+side*23,y-d*.30-19,z+17),(x+side*23,y+4,z+17),(x,y+4,z+41)],r)
    m.window(x,y-d*.30-18,z+3,11,13)
   if elegant or j==1:
    B(x,y-d*.55-10,46,w*.70,28,5,2)
    for side in (-1,1):B(x+side*w*.32,y-d*.55-20,0,4,4,50,2)
    for k in range(5):m.roof(x+w*.14*(k-2),y-d*.55-10,51,w*.15,39,11,(9 if elegant else 10) if k%2 else 0)
  for q in (-64,65):
   B(q,-57,0,5,5,74,15);m.beam((q,-57,72),(q,-70,78),2,15)
   m.drum(q,-70,56,5,8,12,9,8);m.drum(q,-70,68,8,1,6,15,8)
 elif n=='WagonQuay':
  for j in range(16):B(0,(j-7.5)*10,-2,133,9,14,11)
  for x in (-61,61):
   for y in (-71,0,71):m.drum(x,y,-12,6,6,35,2,9)
  B(-33,27,12,15,15,146,2);m.beam((-33,27,112),(34,27,192),5);m.beam((-33,27,148),(37,27,193),4)
  m.drum(34,27,186,6,6,6,15,8);m.beam((34,27,185),(34,27,67),1.6,2);B(34,27,46,25,24,21,11)
  for j in range(9):
   x=-39+(j%3)*24;y=-60+(j//3)*19
   if j%3==1:m.drum(x,y,12,8,9,21,11,10);m.drum(x,y,24,10,10,3,15,10)
   else:B(x,y,12,17,16,14,1);m.beam((x-6,y-9,13),(x+6,y-9,25),1.2,2)
 elif n=='AppleCroft':
  for j,(x,y) in enumerate([(-51,0),(44,12),(0,70)]):
   m.drum(x,y,0,6,4,55,2,8)
   for side in (-1,1):
    m.beam((x,y,28),(x+side*20,y+5,60),3)
    m.drum(x+side*15,y+2,46,17,24,18,7 if j%2 else 13,9);m.drum(x+side*15,y+2,64,24,7,18,7 if j%2 else 13,9)
    for k in range(4):m.drum(x+side*15+(k-1)*6,y-17,59+3*(k%2),3,3,5,10,6)
  for x in range(-60,70,27):B(x,-31,0,4,5,23,11)
  B(0,-31,13,127,4,4,2)
 else:raise ValueError(n)
names=['GuildStreet','BurgessCourt','SilkMercers','WagonQuay','AppleCroft']

def plots(scene,extra,s,path):
 from scipy.spatial import cKDTree
 static=[(float(x),float(y)) for x,y in re.findall(r"CreateUnit\(\s*p,\s*'[^']+',\s*([-\d.]+),\s*([-\d.]+)",s)]
 stops=list(geometry().values())
 for r,dx,dy in [(0,640,1120),(1,0,3264),(6,-928,-928)]:
  cx,cy=centers[r];stops.append((cx+dx,cy+dy))
 known=list((x,y) for x,y,_ in scene)+static+stops
 F=[]
 def trylot(n,r,dx,dy,angle,rad,scale):
  x,y=round(centers[r][0]+dx),round(centers[r][1]+dy)
  if math.dist((x,y),min(known,key=lambda p:math.dist((x,y),p)))<rad:return False
  if r==6 and abs(dy-bed(dx))<240 and n!='WagonQuay':return False
  if path[(y+30720)//32,(x+30720)//32]&2:return False
  known.append((x,y));scene.append((x,y,n));extra.append((n,x,y,round(angle)%360,scale));F.append([n,r,x,y,round(angle)%360,scale]);return True
 for rad,n,num in [(635,'BurgessCourt',8),(1205,'GuildStreet',15),(1920,'BurgessCourt',21),(2550,'GuildStreet',17)]:
  for j in range(num):
   a=math.tau*(j+.33)/num;dx,dy=rad*math.cos(a),rad*math.sin(a)
   if min(abs(dx),abs(dy))<195 or (dx<-1080 and dy>850):continue
   trylot(n,1,dx,dy,math.degrees(a)+90,201,.94)
 for row,cy in enumerate((-1160,-625,-175,330,825,1210)):
  for j in range(8):
   x=-1920+j*495+100*(row%2)
   if -1510<x<-500 and cy>660:continue
   if abs(x+970)<230 or abs(x-(580+(1000-cy)*.15))<150:continue
   trylot('SilkMercers' if cy>0 else 'BurgessCourt',6,x,cy,8 if row%2==0 else 172,205,1.03)
 for x in (-190,820,1500):
  trylot('WagonQuay',6,x,bed(x)+233,92,105,1.11)
 for x,y in [(-1630,195),(-1380,155),(-956,-700),(-1420,1505),(120,1530),(455,1230),(800,865),(-1910,953)]:trylot('AppleCroft',0,x,y,15,112,1.12)
 (work/'lots.json').write_text(json.dumps(F))
def masks():
 yy,xx=np.ogrid[:1920,:1920];X=xx*32+16-30720;Y=yy*32+16-30720
 cx,cy=centers[6];wx=X-cx;wy=Y-cy
 cross=((abs(wx-399)<84)|(abs(wx-1167)<84))&(abs(wy-bed(wx))<308)
 footprints=np.zeros((1920,1920),bool)
 for n,r,x,y,angle,sc in json.loads((work/'lots.json').read_text()):
  if n not in ('GuildStreet','BurgessCourt','SilkMercers'):continue
  i=(y+30720)//32;j=(x+30720)//32
  a=math.radians(angle)
  lx=X[:,j-8:j+9]-x;ly=Y[i-8:i+9,:]-y
  localx=lx*math.cos(a)+ly*math.sin(a);localy=-lx*math.sin(a)+ly*math.cos(a)
  footprints[i-8:i+9,j-8:j+9]|=(abs(localx)<137*sc)&(abs(localy-6*sc)<38*sc)
 return cross,footprints
