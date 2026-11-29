from config import *
import architecture
import subprocess
models=['LogCurtain','KingdomCurtain','ImperialCurtain','HarvestStrips','CarneWatchgate','MarchGate','CopperGate','PortLanding','MarchFort','RoadHamlet','TerraceOrchard','HolyCurtain','MountainHold','LakeAnchorage','SeaWard']
def buildart():
 architecture.D=here
 for n in models:
  m=architecture.Building(n);B=m.block;D=m.drum;H=m.house
  if n=='LogCurtain':
   for j in range(29):
    x=(j-14)*16;h=94+8*math.sin(j*3.71);D(x,0,-9,10,9,h,6,7);D(x,0,h-9,9,0,22,2,7)
   for ht in (27,62):B(0,11,ht,460,9,12,11)
   for x in (-180,0,180):B(x,16,0,12,14,82,2)
  elif n.endswith('Curtain'):
   empire=n=='ImperialCurtain';holy=n=='HolyCurtain';stone=5 if empire or holy else 4;h=148 if empire else 126
   B(0,0,-19,460,57,h+19,stone);B(0,0,-6,460,73,22,4)
   for z0 in (32,h-24,h-5):B(0,0,z0,460,62,7,4)
   for j in range(10):
    for side in (-1,1):B(j*46-206,side*23,h,24,13,20,stone)
   for x in (-156,0,156):
    for s in (-1,1):B(x,s*27,8,17,12,h-8,4)
   if empire or holy:
    for s in (-1,1):B(0,s*34,51,27,4,51,8 if holy else 9)
  elif n in ('CarneWatchgate','MarchGate','CopperGate'):
   timber=n=='CarneWatchgate';imperial=n=='CopperGate';h=146 if timber else 206
   for x in (-162,162):
    if timber:
     for ofs in (-19,19):
      for dy in (-19,19):B(x+ofs,dy,-8,12,12,h+8,2)
     B(x,0,h*.64,64,61,56,11);m.roof(x,0,h,83,85,43,1)
    else:
     D(x,0,-12,49,43,h,5 if imperial else 4,12);D(x,0,h-19,47,52,22,4,12);D(x,0,h+3,61,0,74,8 if imperial else 3,12)
     B(x,-44,h-60,11,3,25,15)
   B(0,0,h-30,326,21,14,2 if timber else 4)
   if not timber:
    B(0,0,h-14,310,29,10,5);B(-119,-16,h-70,20,4,51,9);B(119,-16,h-70,20,4,51,9)
  elif n=='HarvestStrips':
   for j in range(10):
    y=(j-4.5)*29;B(0,y,-3,413,16,5,1)
    for k in range(19):
     x=(k-9)*21+4*math.sin(j*8+k);z0=17+6*math.sin(k*17+j)
     for dx in (-4,4):
      m.face([(x+dx-4,y-4,1),(x+dx+3,y-4,1),(x+dx+6,y+2,z0+6),(x+dx+2,y+1,z0+7)],10 if (j+k)%4 else 7)
      m.face([(x+dx,y-5,1),(x+dx,y+4,1),(x+dx+3,y+1,z0+9)],10)
   for x,y in [(-142,112),(136,-96),(162,-93)]:
    D(x,y,0,9,5,16,10,7);D(x,y,16,5,12,23,10,7);D(x,y,14,6,6,4,2,7)
   for x in (-174,174):D(x,150,-3,10,7,23,11,8)
  elif n=='TerraceOrchard':
   for x in (-125,0,125):
    for y in (-69,65):
     D(x,y,-5,8,6,72,2,7)
     for off in (-13,15):D(x+off,y,42,15,30,28,7,9);D(x+off,y,70,30,8,25,7,9)
     for k in range(6):D(x-23+k*9,y-20,57+8*(k%2),4,4,6,9,6)
   B(0,-113,21,355,6,5,11)
   for x in (-173,0,173):B(x,-113,-2,7,7,35,2)
  elif n=='RoadHamlet':
   for x,y,w,d,h,roof in [(-103,18,110,77,62,1),(31,61,107,88,83,3),(112,-26,78,65,54,1)]:
    H(x,y,w,d,h,0,roof)
    for dx in (-.39,.39):B(x+dx*w,y-d/2-2,16,5,4,h,2)
    for dx in (-.23,.28):B(x+dx*w,y-d/2-3,36,13,5,17,15)
   D(-23,-66,-2,19,19,17,4,12);D(-23,-66,15,14,14,2,15,12)
  elif n in ('PortLanding','LakeAnchorage'):
   for j in range(19):B(0,j*15-135,12,110,14,9,11)
   for y in (-133,-36,59,130):
    for x in (-51,51):D(x,y,-100,7,7,145,2,7)
   if n=='LakeAnchorage':
    H(0,0,86,78,54,6,8)
   else:
    for x in (-32,28):D(x,-64,21,10,11,23,11,9)
    B(36,84,22,15,15,94,2);B(7,84,108,76,9,8,2);B(-24,84,47,3,3,63,2)
  elif n=='SeaWard':
   for cx,cy,w,d in [(-112,12,166,152),(92,38,195,164),(-5,-112,275,68)]:
    for x in (cx-w*.4,cx+w*.4):
     for y in (cy-d*.4,cy+d*.4):D(x,y,-35,12,10,177,2,8)
    B(cx,cy,134,w,d,12,11)
   for cx,cy,w,d,h,roof in [(-112,15,113,96,91,8),(93,45,125,109,117,3)]:
    B(cx,cy,146,w,d,h,0);m.roof(cx,cy,146+h,w+24,d+19,d*.46,roof);B(cx,cy-d/2-1,149,20,3,43,2)
    for dx in (-.3,.3):B(cx+dx*w,cy-d/2-3,189,14,5,21,15)
   D(1,-112,145,14,11,125,4,10);D(1,-112,270,21,0,32,8,8)
   for j,(x,y) in enumerate([(-235,-12),(236,-20),(-180,162),(190,173)]):
    for dx in (-30,30):
     for dy in (-23,23):D(x+dx,y+dy,-32,7,7,172,2,7)
    B(x,y,134,96,80,10,11);B(x,y,144,74,61,60,0);m.roof(x,y,204,93,77,42,8 if j%2 else 3)
    B(x,y-32,149,13,3,30,2)
   for x in (-160,160):B(x,103,136,22,117,8,11)
  elif n=='MarchFort':
   for x in (-95,95):
    for y in (-70,70):m.tower(x,y,29,101,4,3)
   H(0,39,151,67,88,4,3)
   for x in (-95,95):B(x,0,-4,18,145,59,4)
   for x in (-65,65):B(x,-68,-4,59,18,59,4)
  elif n=='MountainHold':
   for x in (-89,89):
    B(x,0,-9,52,88,107,4);B(x,0,98,58,96,15,5);D(x,0,113,37,0,34,3,4)
   B(0,20,-5,150,75,83,4);B(0,-21,0,51,3,63,15);B(0,5,82,168,76,12,5)
   for x in (-51,51):D(x,-28,4,12,10,69,5,6)
  m.save()
  if n=='HarvestStrips':
   f=here/'mesh'/(n+'.mdl');f.write_text(f.read_text().replace('Masonry.blp','HarvestEarth.blp'))
 from harvest import material
 material()
 script=(town/'settlements/convert.cjs').read_text().replace('ThreeCities.blp','Masonry.blp').replace("'output'","'out'").replace("decoded.Textures[0].Image!=='Townscape\\\\Masonry.blp'","!['Townscape\\\\Masonry.blp','Townscape\\\\HarvestEarth.blp'].includes(decoded.Textures[0].Image)")
 (here/'convert.cjs').write_text(script);subprocess.run(['node',str(here/'convert.cjs')],check=True)
if __name__=='__main__':buildart()

