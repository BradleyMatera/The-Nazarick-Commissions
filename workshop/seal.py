from pathlib import Path
from math import sin,cos,pi
import subprocess,sys
sys.path.insert(0,'localpy')
from PIL import Image
p=Path('mod/Nazarick');p.mkdir(exist_ok=True)
Image.new('RGBA',(8,8),(255,255,255,255)).save(p/'Light.tga')
mdl=['''Version { FormatVersion 800, }
Model "Astral Seal" { NumGeosets 2, NumBones 2, BlendTime 100, MinimumExtent { -132, -132, -4 }, MaximumExtent { 132, 132, 8 }, BoundsRadius 190, }
Sequences 2 {
 Anim "Stand" { Interval { 0, 4000 }, MinimumExtent { -132, -132, -4 }, MaximumExtent { 132, 132, 8 }, BoundsRadius 190, }
 Anim "Death" { Interval { 4001, 4100 }, NonLooping, MinimumExtent { -132, -132, -4 }, MaximumExtent { 132, 132, 8 }, BoundsRadius 190, }
}
Textures 1 { Bitmap { Image "Nazarick\\Light.tga", } }
Materials 1 { Material { Layer { FilterMode Additive, Unshaded, TwoSided, Unfogged, static TextureID 0, } } }''']
def pt(r,a):return (r*cos(a),r*sin(a))
for band in range(2):
 vert=[];tris=[]
 def line(a,b,w):
  dx,dy=b[0]-a[0],b[1]-a[1];l=(dx*dx+dy*dy)**.5
  u,v=-dy*w/l,dx*w/l;n=len(vert)
  vert.extend([(a[0]+u,a[1]+v),(b[0]+u,b[1]+v),(b[0]-u,b[1]-v),(a[0]-u,a[1]-v)])
  tris.extend([(n,n+1,n+2),(n,n+2,n+3)])
 for r in ((126,116) if band==0 else (88,57)):
  for j in range(72):line(pt(r,j*pi/36),pt(r,(j+1)*pi/36),.8)
 if band==0:
  for j in range(32):
   a=j*pi/16;line(pt(116,a-.025),pt(124,a),.85);line(pt(124,a),pt(116,a+.025),.85)
 else:
  for j in range(6):
   a=j*pi/3;line(pt(88,a),pt(88,a+2*pi/3),1.05)
   line(pt(92,a-.045),pt(111,a),.9);line(pt(111,a),pt(92,a+.045),.9)
 def vec(x,y,z):return '{ %.4f, %.4f, %.4f },'%(x,y,z)
 mdl+=['Geoset {','Vertices %d {'%len(vert),*[vec(x,y,2+band) for x,y in vert],'}','Normals %d {'%len(vert),*(['{ 0, 0, 1 },']*len(vert)),'}','TVertices %d {'%len(vert),*(['{ 0.5, 0.5 },']*len(vert)),'}','VertexGroup {',*(['0,']*len(vert)),'}','Faces 1 %d { Triangles { {'%(len(tris)*3),','.join(str(i) for t in tris for i in t), '}, } }','Groups 1 1 { Matrices { %d }, }'%band,'MinimumExtent { -132, -132, -4 }, MaximumExtent { 132, 132, 8 }, BoundsRadius 190, MaterialID 0, SelectionGroup 0,','}']
for j in range(2):
 mdl+=['Bone "Ring%d" {'%j,'ObjectId %d, GeosetId %d, GeosetAnimId None,'%(j,j),'Rotation 5 { Linear,']
 for t in range(5):
  a=t*pi/4*(1 if j==0 else -1);mdl+=['%d: { 0, 0, %.6f, %.6f },'%(t*1000,sin(a),cos(a))]
 mdl+=['} }']
mdl+=['PivotPoints 2 { { 0, 0, 0 }, { 0, 0, 0 }, }']
Path('seal.mdl').write_text('\n'.join(mdl))
subprocess.run(['node','-e',"const m=require('war3-model'),f=require('fs');let model=m.parseMDL(f.readFileSync('seal.mdl','utf8'));let b=m.generateMDX(model);f.writeFileSync('mod/Nazarick/AstralSeal.mdx',Buffer.from(b));console.log(m.parseMDX(b).Geosets.length)"],check=True)


