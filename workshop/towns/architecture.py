import math,struct,json,subprocess
from pathlib import Path
D=Path(__file__).resolve().parent
models={}
class Building:
 def __init__(self,name):
  self.name=name;self.v=[];self.faces=[];self.uv=[];self.norm=[]
 def face(self,pts,mat):
  first=len(self.v);self.v.extend(pts)
  a,b,c=pts[:3];e=[b[i]-a[i] for i in range(3)];f=[c[i]-a[i] for i in range(3)]
  n=(e[1]*f[2]-e[2]*f[1],e[2]*f[0]-e[0]*f[2],e[0]*f[1]-e[1]*f[0]);h=math.hypot(*n) or 1
  self.norm.extend([tuple(t/h for t in n)]*len(pts))
  for u,v in [(0,1),(1,1),(1,0),(0,0)][:len(pts)]:self.uv.append(((mat%4+.012+.976*u)/4,(mat//4+.012+.976*v)/4))
  for i in range(1,len(pts)-1):self.faces.extend([first,first+i,first+i+1])
 def block(self,x,y,z,w,d,h,mat,top=None):
  bottom=[(x+sx*w/2,y+sy*d/2,z) for sx,sy in [(-1,-1),(1,-1),(1,1),(-1,1)]];upper=[(a,b,z+h) for a,b,_ in bottom]
  for i in range(4):self.face([bottom[i-1],bottom[i],upper[i],upper[i-1]],mat)
  self.face(upper,mat if top is None else top)
 def roof(self,x,y,z,w,d,h,mat):
  a,b,c,e=[(x+sx*w/2,y+sy*d/2,z) for sx,sy in [(-1,-1),(1,-1),(1,1),(-1,1)]]
  l=(x-w*.45,y,z+h);r=(x+w*.45,y,z+h)
  for pts in ([a,b,r,l],[b,c,r],[c,e,l,r],[e,a,l]):self.face(pts,mat)
 def drum(self,x,y,z,r,up,h,mat,n=10):
  a=[(x+r*math.cos(k*math.tau/n),y+r*math.sin(k*math.tau/n),z) for k in range(n)]
  b=[(x+up*math.cos(k*math.tau/n),y+up*math.sin(k*math.tau/n),z+h) for k in range(n)]
  for k in range(n):
   self.face([a[k-1],a[k],b[k],b[k-1]] if up else [a[k-1],a[k],b[k]],mat)
  if up:
   for k in range(1,n-1):self.face([b[0],b[k],b[k+1]],mat)
 def tower(self,x,y,r,h,wall,roof,base=0):
  self.drum(x,y,base,r,r,h,wall);self.drum(x,y,base+h,r*1.16,r*1.16,12,4);self.drum(x,y,base+h+12,r*1.27,0,r*1.9,roof)
 def house(self,x,y,w,d,h,mat,roof):
  self.block(x,y,-5,w+12,d+12,22,4);self.block(x,y,17,w,d,h,mat);self.roof(x,y,h+17,w+28,d+25,d*.46,roof)
  self.block(x+w*.25,y+d*.18,h+20,17,20,d*.54,4)
  self.block(x,y-d/2-1,17,w*.2,5,h*.75,10)
 def save(self):
  def vec(a):return '{'+','.join('%.4f'%v for v in a)+'},'
  lo=list(map(min,zip(*self.v)));hi=list(map(max,zip(*self.v)));ext='MinimumExtent '+vec(lo)+' MaximumExtent '+vec(hi)+' BoundsRadius '+str(round(max(math.hypot(*v) for v in self.v))+2)+','
  n=len(self.v)
  mdl='Version { FormatVersion 800, } Model "'+self.name+'" { BlendTime 100, '+ext+' } Sequences 1 { Anim "Stand" { Interval {0,1000}, '+ext+'} } Textures 1 { Bitmap { Image "Townscape\\Masonry.blp", } } Materials 1 { Material { Layer { FilterMode None, TwoSided, static TextureID 0, } } } '
  mdl+=f'Geoset {{ Vertices {n} {{'+''.join(map(vec,self.v))+f'}} Normals {n} {{'+''.join(map(vec,self.norm))+f'}} TVertices {n} {{'+''.join(map(vec,self.uv))+'} VertexGroup {'+'0,'*n+'} Faces 1 '+str(len(self.faces))+' { Triangles {{'+','.join(map(str,self.faces))+',} } } Groups 1 1 { Matrices {0}, } '+ext+' MaterialID 0, SelectionGroup 0, } Bone "Root" { ObjectId 0, GeosetId Multiple, GeosetAnimId None, } PivotPoints 1 {{0,0,0},}'
  (D/'mesh').mkdir(exist_ok=True);(D/'mesh'/(self.name+'.mdl')).write_text(mdl)
  models[self.name]=(round(max(abs(lo[0]),hi[0])),round(max(abs(lo[1]),hi[1])))
def build():
 for name,kind,w,d,h,wall,roof in [
  ('Croft','home',152,112,88,0,1),('Steading','home',209,122,99,6,1),('Apothecary','shop',177,132,159,0,3),('Guildhall','hall',285,176,170,0,3),('Burgess','home',169,125,176,0,2),('Alehouse','shop',218,140,138,0,2),('Merchant','shop',162,116,148,9,3),('Cloister','hall',255,157,164,12,8),('Palazzo','hall',283,166,192,9,8),('Barracks','home',232,133,118,4,3),('Keep','keep',284,185,156,4,3),('Academy','keep',247,170,180,9,8),('Crypt','crypt',190,120,118,5,3),('Ossuary','crypt',123,84,80,4,3),('ReedHall','reed',198,136,100,11,1),('ReedHut','reed',136,102,72,11,1),('ClanLodge','home',166,125,89,6,1),('Lookout','tower',85,85,164,6,1),('Watchtower','tower',102,102,192,12,3),('Beacon','tower',82,82,176,15,8),('Pavilion','tent',167,109,106,7,7),('RoundTent','tent',123,92,84,11,11),('Shrine','temple',205,148,150,4,8),('BlackBasilica','temple',286,171,196,5,14),('Storehouse','home',200,142,100,6,2),('CountingHouse','shop',196,131,158,12,8),('HallOfRoots','reed',200,147,113,13,15),('DryingRack','rack',113,59,76,13,11),('GardenWell','well',88,88,62,4,1),('MarketStall','stall',116,88,66,6,7),('WallRun','wall',220,46,136,4,3),('Palisade','palisade',176,31,101,6,1),('Quay','quay',165,86,25,13,13),('TombPylon','spire',88,88,165,5,14),('Waystone','spire',63,63,89,15,8),('RoyalGate','gate',280,70,145,4,3),('Windmill','mill',150,150,172,0,1),('CanalBridge','bridge',245,103,22,4,6),('ImperialStand','stand',200,108,110,9,7),('Sepulchre','temple',200,138,122,5,3)]:
  m=Building(name)
  if kind in ('home','shop','hall','keep','mill'):
   m.house(0,0,w,d,h,wall,roof)
   if kind=='shop':
    for x in (-w*.34,w*.34):m.block(x,-d*.69,0,9,9,68,6)
    m.roof(0,-d*.59,64,w*.85,d*.47,18,7 if roof==2 else 8)
   if kind in ('hall','keep'):
    for x in (-w*.48,w*.48):
     if kind=='keep':m.tower(x,d*.33,w*.17,h*1.45,wall,roof)
     else:m.house(x,-d*.17,w*.33,d*.87,h*.90,wall,roof)
   if kind=='mill':
    m.drum(0,0,0,52,41,260,4);m.drum(0,0,260,58,0,64,1)
    for k in range(4):
     a=.55+k*math.pi/2
     m.face([(u*math.cos(a)-v*math.sin(a),-85,206+u*math.sin(a)+v*math.cos(a)) for u,v in [(4,0),(100,0),(100,21),(23,17)]],11)
  elif kind in ('reed','rack','stall','quay','bridge'):
   for sx in (-1,1):
    for sy in (-1,1):m.block(sx*w*.43,sy*d*.39,-26,12,12,h+32 if kind in ('rack','stall') else 70,13)
   m.block(0,0,30 if kind=='reed' else 3,w,d,12,13)
   if kind=='reed':m.block(0,0,42,w*.8,d*.75,h,wall);m.roof(0,0,h+42,w+18,d+18,65,roof)
   if kind in ('rack','stall'):m.roof(0,0,h+8,w+14,d+10,18,roof)
   if kind=='bridge':
    for s in (-1,1):m.block(0,s*d*.49,24,w,10,24,4)
  elif kind=='crypt' or kind=='temple':
   m.block(0,0,0,w+26,d+24,18,wall);m.block(0,10,18,w*.75,d*.70,h,wall);m.roof(0,4,h+19,w+26,d+29,60,roof)
   for x in [-.42,-.15,.15,.42]:m.drum(x*w,-d*.42,18,10,9,h,wall,8)
   if kind=='temple':m.tower(0,d*.33,w*.17,h+65,wall,roof)
  elif kind=='tower':m.tower(0,0,w*.49,h,wall,roof)
  elif kind=='tent':m.drum(0,0,0,w*.48,w*.46,h*.52,wall,8);m.drum(0,0,h*.52,w*.54,0,h*.77,roof,8)
  elif kind=='well':m.drum(0,0,0,37,38,30,4);m.block(-28,0,25,8,9,58,6);m.block(28,0,25,8,9,58,6);m.roof(0,0,78,90,73,33,roof)
  elif kind=='wall':
   m.block(0,0,0,w,d,h,wall)
   for j in range(6):m.block(-w*.43+j*w*.17,0,h,21,d,23,wall)
  elif kind=='palisade':
   for j in range(12):m.drum((j-5.5)*15,0,0,10,10,h-10,6,5);m.drum((j-5.5)*15,0,h-10,10,0,24,6,5)
  elif kind=='spire':
   m.block(0,0,0,w,d,18,wall);m.drum(0,0,18,w*.45,w*.32,h,wall,4);m.drum(0,0,h+18,w*.34,0,37,roof,4)
  elif kind=='gate':
   for x in (-105,105):m.tower(x,0,41,h,wall,roof)
   m.block(0,0,h-36,204,50,37,4);m.roof(0,0,h,218,63,33,roof)
  elif kind=='stand':
   for j in range(5):m.block(0,-d*.4+j*d*.2,0,w,d*.21,h*(j+1)/5,wall)
   for x in (-w*.43,w*.43):m.block(x,d*.4,0,10,10,h+53,6)
   m.roof(0,d*.28,h+53,w+10,d*.58,18,roof)
  m.save()
 for name in ('Headstone','WheatSheaf','GardenLantern','ReedCanoe'):
  m=Building(name)
  if name=='Headstone':
   m.block(0,0,-3,44,32,10,4);m.block(0,0,7,32,14,43,5);m.roof(0,0,50,34,16,8,4)
  elif name=='WheatSheaf':
   for j in range(8):
    a=j*2.4;xx=(j%3)*12-14;yy=(j//3)*12-15;m.drum(xx,yy,0,4,2,30+j%3*6,1,4);m.drum(xx,yy,30+j%3*6,6,0,17,1,5)
  elif name=='GardenLantern':
   m.drum(0,0,0,13,9,9,4);m.drum(0,0,9,5,5,57,5,6);m.block(0,0,66,16,16,21,0);m.roof(0,0,87,27,27,13,5)
  else:
   for j in range(8):
    start=-83+j*21;end=start+21;ra=23*math.sin(j*math.pi/8);rb=23*math.sin((j+1)*math.pi/8)
    for side in (-1,1):m.face([(start,0,3),(end,0,3),(end,side*rb,20),(start,side*ra,20)],13)
   for xx in (-27,22):m.block(xx,0,16,8,39,4,6)
  m.save()
 (D/'bounds.json').write_text(json.dumps(models))
if __name__=='__main__':build()

