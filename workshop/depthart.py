from depthdata import *
import itertools
img=Image.open(Path.home()/'.codex/generated_images/01a22091-95fb-7662-911a-461b3a0648ba/exec-959cdb3f-fe1d-4b6a-a921-da6a7c4aaccf.png').convert('RGB')
def cell(i):
 x=i%4;y=i//4
 return img.crop((x*img.width//4+3,y*img.height//4+3,(x+1)*img.width//4-3,(y+1)*img.height//4-3))
def icon(j):return f'ReplaceableTextures\\CommandButtons\\BTNDepth{j}.blp'
for j in range(16):
 im=cell(j)
 if j<8:write(f'Depths\\Stone{j}.blp',blp(im.resize((256,256),Image.Resampling.LANCZOS)))
 im=im.resize((64,64),Image.Resampling.LANCZOS);ImageDraw.Draw(im).rectangle((0,0,63,63),outline='#9d8056',width=2)
 write(icon(j),blp(im));write(icon(j).replace('CommandButtons\\BTN','CommandButtonsDisabled\\DISBTN'),blp(ImageEnhance.Brightness(im).enhance(.34)))
meshdir=depth/'mesh';meshdir.mkdir(exist_ok=True)
def vec(v):return '{'+','.join(f'{x:.4f}' for x in v)+'}'
class Mesh:
 def __init__(self):self.v=[];self.f=[];self.uv=[];self.b=[];self.bone=0
 def face(self,points):
  n=len(self.v);self.v.extend(points);self.b.extend([self.bone]*len(points));self.uv.extend([(0,1),(1,1),(1,0),(0,0)][:len(points)])
  self.f.extend((n,n+i,n+i+1) for i in range(1,len(points)-1))
 def tube(self,x,y,z,r,s,h,n=8,stretch=1):
  a=[(x+math.cos(k*math.tau/n)*r,y+math.sin(k*math.tau/n)*r*stretch,z) for k in range(n)]
  b=[(x+math.cos(k*math.tau/n)*s,y+math.sin(k*math.tau/n)*s*stretch,z+h) for k in range(n)]
  for k in range(n):self.face([a[k-1],a[k],b[k],b[k-1]]);self.face([b[k-1],b[k],(x,y,z+h)])
 def box(self,x,y,z,w,d,h):
  a=[(x+xx*w/2,y+yy*d/2,z) for xx,yy in [(-1,-1),(1,-1),(1,1),(-1,1)]];b=[(i,j,z+h) for i,j,_ in a];self.face(b)
  for k in range(4):self.face([a[k-1],a[k],b[k],b[k-1]])
 def save(self,name,material,kind):
  ext='MinimumExtent {-300,-300,-60}, MaximumExtent {300,300,600}, BoundsRadius 680,'
  seq=[('Stand',0,1600),('Death',1800,2500)] if kind=='building' else [('Birth',0,400),('Stand',410,1100),('Death',1110,1900)] if kind=='spell' else [('Stand',0,1500),('Walk',1600,2400),('Attack',2500,3150),('Spell',3200,3900),('Death',4000,4900)]
  md='Version { FormatVersion 800, } Model "'+name+'" { BlendTime 80, '+ext+'} Sequences '+str(len(seq))+' {'+''.join('Anim "'+k+'" { Interval {'+f'{a},{b}'+'}, '+('NonLooping,' if k not in ('Stand','Walk') else '')+ext+'}' for k,a,b in seq)+'} Textures 1 { Bitmap { Image "Depths\\Stone'+str(material)+'.blp", } } Materials 1 { Material { Layer { FilterMode '+('Additive, Unshaded' if kind=='spell' else 'None')+', TwoSided, static TextureID 0, } } }'
  n=len(self.v);groups=max(self.b)+1;md+=f' Geoset {{ Vertices {n} {{'+''.join(vec(v)+',' for v in self.v)+f'}} Normals {n} {{'+'{0,0,1},'*n+f'}} TVertices {n} {{'+''.join(vec(v)+',' for v in self.uv)+'} VertexGroup {'+','.join(map(str,self.b))+',} Faces 1 '+str(3*len(self.f))+' { Triangles {{'+','.join(str(j) for tri in self.f for j in tri)+',} } } Groups '+str(groups)+' '+str(groups)+' {'+''.join('Matrices {'+str(b)+'},' for b in range(groups))+'} '+ext+'MaterialID 0, SelectionGroup 0, }'
  piv=[]
  for g in range(groups):
   tr='';piv.append((0,(-1 if g%2 else 1)*42 if g else 0,135 if g else 0))
   if kind=='spell':
    tr='Scaling 6 { Linear, 0:{0.12,0.12,0.12}, 380:{1,1,1}, 410:{1,1,1}, 1100:{1.1,1.1,1.1}, 1110:{1,1,1}, 1900:{0.05,0.05,0.05}, } Rotation 4 { Linear, 0:{0,0,0,1}, 600:{0,0,0.71,0.71}, 1110:{0,0,1,0}, 1900:{0,0,0.71,-0.71}, }'
   if kind=='guardian':
    if g:
     angles=[(0,0),(1500,0),(1600,-16),(2000,16),(2400,-16),(2500,-10),(2820,-58),(2980,48),(3150,0),(3200,0),(3530,-55),(3900,0),(4000,0),(4900,30)]
     tr='Rotation '+str(len(angles))+' { Linear,'+''.join(str(t)+':'+vec((0,math.sin(math.radians(a*(1 if g==1 else -1)/2)),0,math.cos(math.radians(a/2))))+',' for t,a in angles)+'}'
    else:tr='Translation 6 { Linear, 0:{0,0,0},750:{0,0,4},1500:{0,0,0},4000:{0,0,0},4700:{0,0,-70},4900:{0,0,-140}, }'
   md+=' Bone "Part'+str(g)+'" { ObjectId '+str(g)+','+('Parent 0,' if g else '')+'GeosetId Multiple, GeosetAnimId None, '+tr+'}'
  md+=' PivotPoints '+str(groups)+' {'+''.join(vec(v)+',' for v in piv)+'}'
  (meshdir/(name+'.mdl')).write_text(md)
for j in range(8):
 m=Mesh()
 if j==0:
  for side in [-1,1]:
   m.box(0,side*75,0,150,30,125);m.tube(0,side*75,125,30,0,80,4)
  m.box(0,0,0,122,135,42);m.box(0,0,42,140,143,16)
 elif j==1:
  for z,r,s,h in [(0,105,100,25),(25,85,55,30),(55,55,98,42),(97,102,102,12),(109,30,10,90)]:m.tube(0,0,z,r,s,h,18)
 elif j==2:
  for k in range(7):
   a=k*2.4;d=52 if k else 0;h=155 if k else 270;m.tube(d*math.cos(a),d*math.sin(a),0,35,25,h,5);m.tube(d*math.cos(a),d*math.sin(a),h,25,0,72,5)
 elif j==3:
  for sign in (-1,1):
   m.tube(0,sign*120,0,36,29,186,12);m.box(0,sign*120,177,84,84,23)
  for k in range(12):
   a=k*math.pi/12;b=(k+1)*math.pi/12
   for x in [-22,22]:m.face([(x,120*math.cos(a),188+115*math.sin(a)),(x,150*math.cos(a),188+145*math.sin(a)),(x,150*math.cos(b),188+145*math.sin(b)),(x,120*math.cos(b),188+115*math.sin(b))])
   m.face([(-22,150*math.cos(a),188+145*math.sin(a)),(22,150*math.cos(a),188+145*math.sin(a)),(22,150*math.cos(b),188+145*math.sin(b)),(-22,150*math.cos(b),188+145*math.sin(b))])
 elif j==4:
  m.tube(0,0,0,128,95,105);m.tube(0,0,105,95,65,110);m.tube(0,0,215,64,74,22)
  for k in range(4):m.tube(73*math.cos(k*1.57),73*math.sin(k*1.57),65,25,15,160,5)
 elif j==5:
  m.box(0,0,65,140,240,22)
  for side in (-1,1):
   for end in (-1,1):m.tube(side*54,end*98,0,13,11,65,8)
  m.tube(0,77,87,24,14,75,9);m.box(0,-25,87,67,81,9)
 elif j==6:
  for k in range(3):m.box(0,0,18*k,200-k*28,240-k*34,18)
  m.box(0,0,54,113,135,41);m.box(-54,0,91,24,145,164)
  for side in (-1,1):m.box(5,side*63,88,115,16,34);m.tube(-54,side*55,240,20,0,65,5)
 else:
  for z,r,s,h in [(0,125,110,26),(26,87,68,85),(111,86,92,24),(135,55,7,95)]:m.tube(0,0,z,r,s,h,6)
 m.save(f'Hall{j}',j,'building')
for j in range(8):
 m=Mesh()
 for k in range([3,7,18,9,6,1,9,16][j]):
  a=k*2.4;x=math.cos(a);y=math.sin(a)
  if j==0:m.tube(x*67,y*67,28,5,13,84,4);m.tube(x*67,y*67,112,13,0,46,4);m.box(x*67,y*67,22,44,12,7)
  elif j==1:m.tube(x*55,y*55,24+k*4,0,16,74,5);m.tube(x*55,y*55,98+k*4,16,0,20,5)
  elif j==2:m.tube(x*(38+k*3),y*(38+k*3),k*10,14,0,50,5)
  elif j==3:m.face([(x*17,y*17,k*17),(x*37,y*37,24+k*17),(x*5,y*5,k*17+90)])
  elif j==4:m.tube(x*72,y*72,3,12,9,94,6);m.face([(x*80,y*80,94),(x*63,y*63,94),(x*32,y*32,146)])
  elif j==5:m.tube(0,0,5,35,9,18);m.tube(0,0,23,9,10,50);m.tube(0,0,73,10,49,50)
  elif j==6:m.tube(20*math.sin(k),16*math.cos(k),k*22,18,12,19,4)
  else:
   a=k*math.tau/16;b=(k+1)*math.tau/16;m.face([(0,94*math.cos(a),105+94*math.sin(a)),(0,113*math.cos(a),105+113*math.sin(a)),(0,113*math.cos(b),105+113*math.sin(b)),(0,94*math.cos(b),105+94*math.sin(b))])
 m.save(f'Art{j}',[0,2,4,7,0,1,5,6][j],'spell')
for j in range(3):
 m=Mesh();m.tube(0,0,78,36,59,72,6+j);m.tube(2,0,150,29,20,38,5+j);m.tube(2,0,188,21,0,18+j*12,5)
 for side in (-1,1):
  m.tube(0,side*25,4,23,18,76,5);m.box(10,side*25,0,57,36,19)
  m.bone=1 if side<0 else 2;m.tube(0,side*53,101,22,31,48,5);m.box(4,side*63,68,43,32,40)
  if j==0:m.tube(0,side*66,137,25,0,80,4)
  elif j==1:m.tube(18,side*67,21,6,18,86,5)
  else:m.box(6,side*85,59,32,14,100);m.tube(0,side*40,149,17,0,75,5)
  m.bone=0
 m.save(f'Warden{j}',[2,4,7][j],'guardian')
js=Path('convert.cjs').read_text().replace('"models"','"depths/mesh"').replace('"mod/Nazarick"','"depths/work/Depths"');(root/'depthconvert.cjs').write_text(js);subprocess.run(['node','depthconvert.cjs'],check=True)

