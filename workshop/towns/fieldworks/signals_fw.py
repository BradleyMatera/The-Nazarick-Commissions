from base_fw import *
from facades import House
import architecture
from math import sin,cos,tau
signals=['RefugeBreadOven','ChallengeGong','ListeningHollow','HospiceFountain','ReserveLectern','WitnessDispatch']
def make(k,n):
 m=House(n);B=m.block;R=m.drum;beam=m.beam
 def stone(x,y,z,r,h,mat):R(x,y,z,r*.82,r,h*.45,mat,9);R(x,y,z+h*.45,r,r*.65,h*.55,mat,9)
 def post(x,y,h,mat):R(x,y,0,6,5,h,mat,10);R(x,y,h,7,2,8,9 if k>2 else 1,8)
 def pile(x,y,z):
  for j in range(3):stone(x+j*11,y+2*(j%2),z,7,8,1)
 if k==0:
  for j in range(4):R(-19,0,j*8,36-j*2,35-j*2,8,14,14)
  for j in range(8):
   a=j*math.pi/16;b=(j+1)*math.pi/16;R(-19,0,31+28*sin(a),32*cos(a),32*cos(b),28*(sin(b)-sin(a)),1,16)
  B(-18,-26,10,31,4,22,15);B(28,-2,19,65,30,5,11)
  for x in (3,50):B(x,-2,0,5,20,20,2)
  pile(9,0,25);pile(16,-9,25);post(46,13,104,2)
 elif k==1:
  for x in (-48,40):
   post(x,6,112,2);beam((x,6,79),(x*.6,6,107),3)
  beam((-55,6,107),(48,6,107),6);beam((-17,6,106),(-13,6,89),1.6);beam((11,6,106),(7,6,89),1.6)
  for j in range(32):
   a=j*tau/32;b=(j+1)*tau/32
   for radius,inner,y,dy,color in [(32,27,4,-3,9),(27,15,1,-3,11),(15,7,-2,-3,9),(7,0,-5,-4,9)]:
    m.face([(radius*cos(a),y,62+radius*sin(a)),(radius*cos(b),y,62+radius*sin(b)),(inner*cos(b),y+dy,62+inner*sin(b)),(inner*cos(a),y+dy,62+inner*sin(a))],color)
  for j in range(3):stone(-32+j*31,6,0,14,13,4)
 elif k==2:
  for j in range(11):
   a=j*math.pi/10;stone(32*cos(a),12*sin(a),0,13,23+21*sin(a),4 if j%3 else 7)
  for j in range(5):
   x=-29+j*14;beam((x,-15,0),(x*.68,8,18),3.1,2)
  post(41,6,103,2);m.face([(-22,12,0),(22,12,0),(18,12,25),(-17,12,25)],15)
 elif k==3:
  for j in range(4):R(-11,0,j*5,36-j*3,36-j*3,5,5,16)
  R(-11,0,19,13,9,23,4,12);R(-11,0,42,12,31,9,5,16);R(-11,0,51,28,26,2,12,16)
  for j in range(8):
   a=j*tau/8;R(-11+25*cos(a),25*sin(a),52,2,1.5,5,9,6)
  post(45,10,101,5);B(45,10,50,19,18,7,9)
 elif k==4:
  for j in range(3):B(0,0,j*5,90-9*j,52-7*j,5,5)
  B(-7,0,15,21,21,31,4);B(-7,-5,45,51,30,5,9)
  for sign in (-1,1):
   for j in range(5):
    x=-7+sign*(2+j*4);B(x,-5,50-j*.7,5,22,3.2,0)
  for x in (-39,39):post(x,10,100,5);R(x,10,82,9,9,5,9,10)
 else:
  for j in range(3):B(0,3,j*6,97-7*j,51-6*j,6,4)
  for x in (-35,35):R(x,4,18,6,5,31,5,10)
  B(0,5,48,89,37,8,5);B(-18,6,57,30,21,13,11);B(-18,6,69,33,23,3,9)
  for j in range(4):R(12+j*6,7,56,3,3,18,0,8)
  post(44,12,105,5)
 x,y,z0=(40,7,98) if k in (1,4) else (44,10,98)
 if k==1:
  # The disk and its suspension beam occupy the whole first bay. Hang the pennant on a separate high arm.
  beam((x,y,100),(x,y,170),3.8,2);beam((x,y,129),(x-22,y,160),2.4,11)
  R(x,y,165,6,2,13,1,8);z0=163
 beam((x,y,z0),(x-49,y,z0),2.4,9 if k>=3 else 11)
 counts=[len(m.v)]
 for state,mat in enumerate((12,9,10),1):
  for j in range(10):
   def v(j,bottom):
    t=j/10;return (x-4-42*t,y+2.9*sin(t*tau+.23),z0-4-(23+6*cos(t*tau*state))*(1 if bottom else 0))
   m.face([v(j,False),v(j+1,False),v(j+1,True),v(j,True)],mat)
  for j in range(state):
   xx=x-13-j*9;m.face([(xx,y-3,z0-10),(xx+2.3,y-3,z0-13),(xx,y-3,z0-17),(xx-2.3,y-3,z0-13)],0)
  counts.append(len(m.v))
 m.save();p=base/'mesh'/(n+'.mdl');s=p.read_text();s=s.replace('Townscape\\Masonry.blp','Townscape\\ForestScripture.blp')
 s=re.sub(r'Sequences 1 \{ Anim "Stand" \{ Interval \{0,1000\}, (.*?)\} \}',lambda m:'Sequences 4 { '+' '.join(f'Anim "{label}" {{ Interval {{{100+1600*j},{1600+1600*j}}}, '+m[1]+'}' for j,label in enumerate(['Stand','Stand Work','Stand Ready','Stand Defend']))+' }',s,count=1)
 assert 'Sequences 4' in s
 g=[0]*counts[0]
 for j in range(3):g+=[j+1]*(counts[j+1]-counts[j])
 s=re.sub(r'VertexGroup \{[^}]*\}', 'VertexGroup {'+','.join(map(str,g))+',}',s,count=1)
 s=s.replace('Groups 1 1 { Matrices {0}, }','Groups 4 4 { Matrices {0}, Matrices {1}, Matrices {2}, Matrices {3}, }')
 bones=[]
 for j in range(1,4):
  scale=[];rot=[]
  for seq in range(4):
   vis=1 if j==seq else .001
   for off,angle in [(100,-.055),(850,.065),(1600,-.055)]:
    key=seq*1600+off;scale.append(f'{key}: {{{vis},{vis},{vis}}},');rot.append(f'{key}: {{0,0,{sin(angle/2):.6f},{cos(angle/2):.6f}}},')
  bones.append(f'Bone "Cloth{j}" {{ ObjectId {j}, Parent 0, GeosetId Multiple, GeosetAnimId None, Scaling 12 {{ Linear, '+''.join(scale)+' } Rotation 12 { Linear, '+''.join(rot)+' } } ')
 s=s[:s.index('PivotPoints')]+''.join(bones)+'CollisionShape "Worktable" { ObjectId 4, Box, Vertices 2 { {-51,-38,0}, {53,30,111}, } } PivotPoints 5 { {0,0,0}, '+(f'{{{x},{y},{z0}}}, '*3)+'{0,0,0}, }'
 p.write_text(s)
def build():
 architecture.D=base
 for k,n in enumerate(signals):make(k,n)
 script=(prior/'convert.cjs').read_text().replace("if(!decoded.Geosets[0].Faces.length", "if(decoded.Sequences.length!==4 || decoded.Bones.length!==4 || decoded.CollisionShapes.length!==1 || !decoded.Geosets[0].Faces.length")
 (base/'convert.cjs').write_text(script);subprocess.run(['node',str(base/'convert.cjs')],check=True)
if __name__=='__main__':build()

