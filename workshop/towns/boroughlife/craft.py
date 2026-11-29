from realm import *
import architecture
cultures=list(dict.fromkeys(r[2] for r in regions))
def farm_type(n):
 v=regions[n-1][5]
 if any(x in v for x in ('fish','pond','shell','net','reed')):return 'NetPonds'
 if any(x in v for x in ('cellar','mushroom','fung','spore','cave','alchemical')):return 'FungusVault'
 if any(x in v for x in ('horse','pasture','graz','cattle','paddock','fodder','boar')):return 'Fold'
 if any(x in v for x in ('herb','physic','incense','medicin','shade dye')):return 'PhysicBeds'
 if any(x in v for x in ('orchard','fruit','olive','palm','nursery')):return 'FruitGrove'
 if any(x in v for x in ('root','terrace')):return 'RootTerrace'
 return 'GrainBeds'
houses={'royal':'BurgessCourt','imperial':'GarrisonStores','timber':'VillageHome','tomb':'BlackBasilica','temple':'ArchiveCourt','holy':'GateChapel','port':'WagonQuay','dwarf':'MountainHold','reed':'ReedHall','council':'Pavilion','dragon':'DragonTuskLodge','rider':'RoundTent','giant':'TrollThrone','horn':'ClanLodge','hide':'SmallFangLodge','grove':'HallOfRoots','cavern':'MossKnoll','desert':'TourneyPavilion'}
families={'royal':('prism',4,3),'imperial':('dome',5,8),'timber':('timber',2,1),'tomb':('spire',14,13),'temple':('spire',5,8),'holy':('dome',5,3),'port':('dock',2,8),'dwarf':('prism',4,15),'reed':('woven',11,7),'council':('dome',4,3),'dragon':('horn',4,8),'rider':('timber',11,9),'giant':('prism',14,4),'horn':('horn',2,9),'hide':('woven',2,1),'grove':('woven',2,7),'cavern':('spire',14,13),'desert':('dome',0,8)}
farmnames=list(dict.fromkeys(farm_type(n+1) for n in range(len(regions))))
def craft():
 architecture.D=work
 for ix,row in enumerate(regions,1):
  n,_,c,gate,street,prod,roles=row;typ,wall,roof=families[c]
  m=architecture.Building(f'WardGate{ix:02}');B=m.block;D=m.drum
  h=110+(ix%4)*11;gap=104+(ix%3)*6;cloth=[8,9,10,13][(ix+len(c))%4]
  for side in (-1,1):
   x=side*gap
   if typ in ('prism','spire','dome'):
    D(x,0,-8,35,30,19,4,8);D(x,0,11,29,24,h-12,wall,8);D(x,0,h-1,31,34,10,4,8)
    if typ=='prism':
     B(x,0,h+8,49,49,10,wall)
     for a in (-1,1):
      for b in (-1,1):B(x+a*20,b*20,h+17,12,12,12,wall)
    elif typ=='spire':D(x,0,h+7,32,4,60,roof,8);D(x,0,h+67,8,0,13,10,6)
    else:D(x,0,h+8,34,29,11,roof,12);D(x,0,h+19,29,16,15,roof,12);D(x,0,h+34,16,0,13,10,12)
    B(x,-26,h*.44,9,4,25,15)
   elif typ=='horn':
    D(x,0,-5,40,31,25,4);D(x,0,20,28,23,h-15,2,7)
    D(x,0,h,29,18,35,5,8);D(x-side*7,0,h+31,17,9,26,5,8);D(x-side*15,0,h+54,10,0,25,5,8)
   else:
    for d in (-13,13):D(x+d,0,-10,9,8,h+13,2,8)
    B(x,0,h*.64,49,44,36,11);m.roof(x,0,h,65,60,26 if typ=='dock' else 42,roof)
    if typ=='woven':
     for j in range(4):D(x+side*(12+j*10),0,0,5,3,57-j*7,7,6)
   # The colors, punched charge and pennant notches distinguish individual wards within one culture.
   B(x,-28,h*.52,27,4,33,cloth)
   for j in range(1+ix%3):B(x-8+j*6,-31,h*.52+7,3,2,15,10)
   for j in range(3):
    dx=x+side*(40+j*31);B(dx,0,0,36,25,43-j*5,wall);D(dx,0,38-j*5,9,0,15,roof,4)
  B(0,0,h-14,2*gap,16,14,wall)
  B(0,0,h+2,70,22,8,roof);D(0,0,h+10,17,11,12,cloth,4+ix%5);D(0,0,h+22,12,0,14,10,5)
  from signal_gate import finish_gate
  finish_gate(m,gap,h,work)
 for name in farmnames:
  m=architecture.Building('Ward'+name);B=m.block;D=m.drum
  if name=='NetPonds':
   for y in (-42,54):
    B(0,y,-3,201,61,6,8)
    for j in range(12):B(-97+j*17,y,3,2,62,2,11)
    for dy in (-30,0,30):B(0,y+dy,4,202,2,2,11)
   for x in (-103,103):
    for y in (-75,88):D(x,y,-5,4,4,42,2,7)
   for j in range(12):B(-100+j*18,5,4,17,25,7,11)
  elif name=='FungusVault':
   for y in (-43,41):
    B(0,y,-4,200,57,12,14)
    for j in range(13):
     x=(j%7-3)*23+6*(j//7);py=y+(-11 if j%2 else 11);h=15+(j*7)%14
     D(x,py,7,4,3,h,0,7);D(x,py,h+5,13,7,7,13 if j%3 else 9,9);D(x,py,h+12,7,0,4,13,9)
   for x in (-96,96):B(x,0,2,9,140,5,2)
  elif name=='Fold':
   for x in (-100,-50,0,50,100):
    for y in (-65,65):B(x,y,-3,6,6,39,2)
   for z0 in (12,27):
    for y in (-65,65):B(0,y,z0,202,4,5,11)
    for x in (-100,100):B(x,0,z0,4,134,5,11)
   B(-55,26,10,51,23,16,11)
   for x,y in [(-22,20),(38,-19),(70,22)]:
    for k in (-8,8):
     for l in (-5,5):B(x+k,y+l,1,4,4,15,2)
    B(x,y,13,26,17,13,0);B(x+14,y,19,10,12,10,2)
  elif name=='FruitGrove':
   for x in (-67,4,71):
    for y in (-39,40):
     D(x,y,-3,6,4,50,2,7)
     for dx in (-10,13):D(x+dx,y,37,14,24,20,7,8);D(x+dx,y,57,24,4,21,7,8)
     for j in range(5):D(x-16+j*7,y-17,50+(j%2)*6,3,2,4,9,6)
  else:
   for j in range(5):
    y=(j-2)*31;B(0,y,-4,211,22,7,1)
    for k in range(15):
     x=(k-7)*14
     if name=='GrainBeds':
      for dx in (-3,3):m.face([(x+dx-2,y-2,3),(x+dx+2,y-2,3),(x+dx+5,y+1,26),(x+dx+2,y+1,29)],10)
     else:
      for d in (-1,1):m.face([(x-2,y,3),(x+3,y,3),(x+d*8,y+4,16),(x+d*9,y+1,14)],7)
      D(x,y,10,3,1,6,13 if name=='PhysicBeds' else 9,6)
  m.save()
 shutil.copyfile(survey/'convert.cjs',work/'convert.cjs');subprocess.run(['node',str(work/'convert.cjs')],check=True)
if __name__=='__main__':craft()

