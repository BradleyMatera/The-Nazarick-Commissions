from common import *
def add(place,disk,road):
 cx,cy=centers[1]
 for ring in (950,1580,2250):
  count=round(math.tau*ring/215.)
  for k in range(count):
   a=k*math.tau/count;dx=ring*math.cos(a);dy=ring*math.sin(a)
   if min(abs(dx),abs(dy))<235:continue
   place('Watchtower' if k%11==0 else 'WallRun',(cx+dx,cy+dy),math.degrees(a)+90,.99)
  for side in (1,-1):place('RoyalGate',(cx+side*ring,cy),90,1.05,False)
 # Closely-spaced burial rows and longitudinal lanes of a walled cemetery.
 grave=(cx-1550,cy+1290)
 for row in range(4):
  for col in range(7):
   place('Headstone',shift(grave,-350+col*110,-310+row*130,22),22,.90)
 # Arwintar's arena has a sand floor and a horseshoe of actual stepped terraces.
 cx,cy=centers[5];ax,ay=cx+1720,cy+200
 disk(ax,ay,660,505,14)
 for k in range(16):
  if k in (0,8):continue
  a=k*math.tau/16;place('ImperialStand',(ax+590*math.cos(a),ay+455*math.sin(a)),math.degrees(a)-90,1.1)
 for s in (-1,1):place('RoyalGate',(ax+s*740,ay),90,.85,False)
 # Farmland around the windmill can be identified from the ground as well as from the minimap.
 cx,cy=centers[0]
 for j in range(6):
  for k in range(7):place('WheatSheaf',shift((cx-1420,cy+980),155*k-430,108*j,10),10,.85,False)
 # Open entry court, low funerary lights and elevated planting beds around the tomb.
 cx,cy=centers[7]
 for side in (-1,1):
  for n in range(9):place('GardenLantern',(cx+side*265,cy-970+n*205),0,.92,False)
 # Canoes, drying platforms and pier walks at the lake.
 cx,cy=centers[4]
 for k in range(5):
  place('Quay',(cx+900+k*75,cy+1350+k*100),42,.97,False)
  place('ReedCanoe',(cx+660+k*120,cy+1470+k*82),48,.94,False)

