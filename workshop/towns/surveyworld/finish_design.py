from config import *
def change(file,a,b):
 p=here/file;s=p.read_text();assert s.count(a)==1,(file,a);p.write_text(s.replace(a,b))
change('assets.py',"'MountainHold','LakeAnchorage']","'MountainHold','LakeAnchorage','SeaWard']")
change('assets.py',"  elif n=='MarchFort':",'''  elif n=='SeaWard':
   for cx,cy,w,d in [(-112,12,166,152),(92,38,195,164),(-5,-112,275,68)]:
    for x in (cx-w*.4,cx+w*.4):
     for y in (cy-d*.4,cy+d*.4):D(x,y,-35,12,10,177,2,8)
    B(cx,cy,134,w,d,12,11)
   for cx,cy,w,d,h,roof in [(-112,15,113,96,91,8),(93,45,125,109,117,3)]:
    B(cx,cy,146,w,d,h,0);m.roof(cx,cy,146+h,w+24,d+19,d*.46,roof);B(cx,cy-d/2-1,149,20,3,43,2)
    for dx in (-.3,.3):B(cx+dx*w,cy-d/2-3,189,14,5,21,15)
   D(1,-112,145,14,11,125,4,10);D(1,-112,270,21,0,32,8,8)
  elif n=='MarchFort':''')
change('settle.py',"add('LakeAnchorage',x,y,20,1.65)","add('SeaWard',x,y,20,1.35)")
change('settle.py',' # E-Rantel already', ''' # The Great Wall on the supplied reference cuts Roble off from the Abelion Hills.
 barrier=line(coords('950,1438 954,1475 960,1509 968,1536 973,1560'),3)
 length=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(barrier,axis=0),axis=1))]);gateat=length[-1]*.59;segments=0
 def wallpos(s):return np.array([np.interp(s,length,barrier[:,j]) for j in range(2)])
 for lower,upper in ((0.,gateat-245),(gateat+245,length[-1])):
  ends=np.linspace(lower,upper,1+math.ceil((upper-lower)/425))
  for aa,bb in zip(ends,ends[1:]):
   v0,v1=wallpos(aa),wallpos(bb);vx,vy=v1-v0;wx,wy=(v1+v0)/2
   segments+=int(wall('KingdomCurtain',wx,wy,math.atan2(vy,vx),math.hypot(vx,vy)+5))
 gx,gy=wallpos(gateat);v=wallpos(gateat+40)-wallpos(gateat-40)
 add('MarchGate',gx,gy,math.degrees(math.atan2(v[1],v[0])),1.15);gates.append(['Great Wall of Roble',gx,gy]);districts.append(['Wall of Roble',segments])
 # E-Rantel already''')
change('package.py'," assert all(z(n) not in imp", " from parchment import make as textures\n assets+=textures()\n assert all(z(n) not in imp")
change('package.py',' for k in range(0,len(seeds),32):'+(here/'package.py').read_text().split(' for k in range(0,len(seeds),32):')[1].split(' runtime+=')[0]," from parchment import runtime as chart_runtime\n runtime+=chart_runtime()\n")
change('package.py','Type -roads for your nearest','Open -worldmap to inspect the supplied New World chart. Type -roads for your nearest')
change('package.py',"'    if cmd==\"-roads\" then\\n","'    if cmd==\"-worldmap\" then\\n        call SurveyChart()\\n    elseif cmd==\"-roads\" then\\n")

