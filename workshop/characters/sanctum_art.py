from build import *
from architecture import Building
from PIL import ImageOps,ImageFilter
L=C/'sanctum';L.mkdir(exist_ok=True)
shells=['Threshold','Reliquary','Embassy','Menagerie','Orrery','Crucible']
names=['Sovereign Threshold','Reliquary of Names','Embassy of the Living','Legion Menagerie','Astral Dispatch Orrery','Crucible of Trials']
def make():
 for idx,n in enumerate(shells):
  m=Building(n);rad=123 if idx else 94
  for j in range(4):m.drum(0,0,j*6,rad-5*j,rad-5*j,6,5 if j%2==0 else 8,16)
  for k in range(16):
   a=k*math.tau/16;x,y=(rad-7)*math.cos(a),(rad-7)*math.sin(a);m.drum(x,y,24,3,2.4,4,8,5)
  if idx in (0,4):
   for k in range(32):
    a=k*math.tau/32;b=(k+1)*math.tau/32
    for offset,depth,r,t,mat in [(0,14,77,14,5),(-8,3,81,4,8),(8,3,81,4,8)]:
     def pt(v,s,d):return (s*math.cos(v),offset+d,117+s*math.sin(v))
     for d in [-depth/2,depth/2]:m.face([pt(a,r,d),pt(b,r,d),pt(b,r-t,d),pt(a,r-t,d)],mat)
     for s in (r,r-t):m.face([pt(a,s,-depth/2),pt(b,s,-depth/2),pt(b,s,depth/2),pt(a,s,depth/2)],mat)
   for side in [-1,1]:m.tower(68*side,0,19,71,5,8,23)
   m.drum(0,0,79,0,17,29,15,8);m.drum(0,0,108,17,0,39,15,8)
   if idx==4:
    for k in range(8):
     a=k*math.tau/8;x,y=83*math.cos(a),66*math.sin(a);m.drum(x,y,24,9,7,31,8,8);m.drum(x,y,55,10,0,18+k%3*6,15,8)
  elif idx in (1,2):
   m.block(0,9,24,128,94,79,5 if idx==1 else 12);m.roof(0,12,104,165,125,49,14 if idx==1 else 3)
   for x in (-65,-33,33,65):
    m.drum(x,-53,23,10,7,78,12,12);m.drum(x,-53,97,11,10,9,8,12)
   m.roof(0,-49,107,164,46,29,8);m.block(0,-40,24,29,5,63,10)
   for i in range(5):m.block((i-2)*25,-39,87,12,4,10,8)
   if idx==1:m.tower(0,28,26,151,5,8,20)
   else:
    for x in (-68,68):m.tower(x,25,23,115,12,3,23)
  elif idx==3:
   for k in range(12):
    a=k*math.tau/12;x,y=81*math.cos(a),81*math.sin(a);m.drum(x,y,24,9,5,68,5,8);m.drum(x,y,92,10,0,21,8,8)
    if k not in (8,9):
     b=(k+1)*math.tau/12
     for h in (39,65,87):m.face([(x,y,h),(81*math.cos(b),81*math.sin(b),h),(81*math.cos(b),81*math.sin(b),h+5),(x,y,h+5)],8)
   m.drum(0,10,24,49,43,24,5,12);m.drum(0,10,48,39,0,58,15,6)
  else:
   for j in range(4):m.drum(0,0,24+j*10,74-j*8,70-j*8,10,5 if j%2 else 8,16)
   for k in range(6):
    a=k*math.tau/6;x,y=68*math.cos(a),68*math.sin(a);m.drum(x,y,25,12,6,59,5,8);m.drum(x,y,84,9,0,28,15,6)
   m.drum(0,0,64,0,22,27,15,8);m.drum(0,0,91,22,0,57,15,8)
  m.save()
  p=D/'mesh'/(n+'.mdl');(L/(n+'.mdl')).write_text(p.read_text());p.unlink()
  # Paint a miniature of this exact structure under a warm rim light for the interface.
  im=Image.new('RGB',(256,256));pix=im.load()
  for y in range(256):
   for x in range(256):
    a=max(0,1-math.hypot(x-125,(y-132)*.8)/164);pix[x,y]=(int(9+27*a),int(12+22*a),int(22+43*a))
  dr=ImageDraw.Draw(im);sc=.78;pts=m.v;tri=[]
  for ix in range(0,len(m.faces),3):
   ids=m.faces[ix:ix+3];pp=[pts[i] for i in ids];uv=m.uv[ids[0]];mat=int(uv[0]*4)+4*int(uv[1]*4)
   col={5:(81,73,90),8:(220,178,97),15:(102,213,220),12:(208,197,181),14:(106,68,124),3:(80,109,145),10:(58,43,43)}.get(mat,(120,102,94))
   normal=m.norm[ids[0]];light=.68+max(0,-.4*normal[0]-.6*normal[1]+.7*normal[2])*.38;poly=[(128+(x*.90+y*.38)*sc,199+(y*.49-x*.20-z*.82)*sc) for x,y,z in pp]
   tri.append((sum(-y*.82+x*.3+z*.56 for x,y,z in pp)/3,poly,tuple(min(255,int(q*light)) for q in col)))
  for _,poly,col in sorted(tri,key=lambda t:t[0]):dr.polygon(poly,fill=col)
  for inset,col in [(3,'#b28d51'),(7,'#544a45'),(10,'#87724c')]:dr.rounded_rectangle((inset,inset,255-inset,255-inset),radius=8,outline=col,width=2)
  (L/(n+'.blp')).write_bytes(blp(im.resize((128,128),Image.Resampling.LANCZOS)))
 subprocess.run(['node','-e',"""const fs=require('fs'),w=require('war3-model');for(let n of fs.readdirSync('characters/sanctum').filter(n=>n.endsWith('.mdl'))){let p='characters/sanctum/'+n,m=w.parseMDL(fs.readFileSync(p,'utf8')),b=w.generateMDX(m);w.parseMDX(b);fs.writeFileSync(p.replace('.mdl','.mdx'),Buffer.from(b));}"""],cwd=root,check=True)
if __name__=='__main__':make()

