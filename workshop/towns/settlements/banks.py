from plan import *
from river import bed
import re
def show():
 pattern=re.compile(r"set u=CreateUnit\(Player\(PLAYER_NEUTRAL_PASSIVE\),'(tH\d\d)',([-\d.]+),([-\d.]+),([-\d.]+)\)")
 cx,cy=centers[6];src=(inputs/'war3map.j').read_text(encoding='utf8')
 allp=[(names[int(m[1][2:])],float(m[2])-cx,float(m[3])-cy) for m in pattern.finditer(src)]
 allp += [(k,float(x)-cx,float(y)-cy) for k,x,y in re.findall(r"CreateUnit\(\s*p,\s*'([^']+)',\s*([-\d.]+),\s*([-\d.]+)",src)]
 allp += [(n,p-cx,q-cy) for n,r,p,q,_,_ in json.loads((work/'lots.json').read_text()) if r==6]
 print([(n,round(x),round(y)) for n,x,y in allp if -600<x<2250 and abs(y-bed(x))<390])
 for name,nearx,lastdy in [('Alehouse',350,-2100),('Storehouse',86,-1250),('Quay',605,-1400)]:
  points=[]
  for xx in range(nearx-320,nearx+321,32):
   for yy in range(lastdy-150,lastdy+151,32):
    separation=min(math.hypot(xx-a,yy-b) for nm,a,b in allp if nm!=name or math.hypot(xx-a,yy-b)>530)
    if abs(yy-bed(xx))>320 and min(abs(xx-399),abs(xx-1167))>145:points.append((math.hypot(xx-nearx,yy-lastdy),int(separation),xx,yy))
  print(name,sorted([a for a in points if a[1]>176])[:3])
if __name__=='__main__':show()
