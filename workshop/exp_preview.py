from exp_build import *
import subprocess
from courtlib import Image
from PIL import ImageDraw,ImageFont
import json
s=(root/'company_render.cjs').read_text()
start=s.index('for(let {raw}')
s=s[:start]+'''function deform(model,geo,index,frame) {
 let point=Array.from(geo.Vertices.slice(index*3,index*3+3));
 const group=geo.Groups[geo.VertexGroup[index]], bones=new Map(model.Bones.map(b=>[b.ObjectId,b]));
 function apply(b,p) {
  if (!b) return p;
  const track=b.Rotation.Keys.filter(k=>k.Frame>=20000&&k.Frame<=21400);
  const i=Math.max(1,track.findIndex(k=>k.Frame>=frame));
  const a=track[i-1],z=track[i],t=Math.max(0,Math.min(1,(frame-a.Frame)/(z.Frame-a.Frame)));
  const q=Array.from(a.Vector,(v,n)=>v*(1-t)+z.Vector[n]*t), length=Math.hypot(...q);
  const [x,y,zq,w]=q.map(v=>v/length),pivot=b.PivotPoint,[u,v,h]=p.map((val,n)=>val-pivot[n]);
  const tx=2*(y*h-zq*v),ty=2*(zq*u-x*h),tz=2*(x*v-y*u);
  const next=[u+w*tx+y*tz-zq*ty,v+w*ty+zq*tx-x*tz,h+w*tz+x*ty-y*tx].map((v,n)=>v+pivot[n]);
  return b.Parent==null?next:apply(bones.get(b.Parent),next);
 }
 const points=Array.from(group,id=>apply(bones.get(id),point));
 return point.map((_,n)=>points.reduce((v,p)=>v+p[n],0)/points.length);
}
'''+s[start:]
s=s.replace('for(let {raw} of configs){','for(let {raw} of configs.filter(c=>["NZ05","NZ12","NZ18","NZ32"].includes(c.raw))){let baseline=null; for(let fi=0;fi<21;fi++){')
s=s.replace("'company/work/Court/'+raw","'expedition/Court/'+raw").replace('let [x,y,z]=g.Vertices.slice(i,i+3);','let [x,y,z]=deform(m,g,i/3,20000+fi*70);')
s=s.replace('for(let n=0;n<data.length;n++){','if(!baseline)baseline=[bounds,zoom*.85]; [bounds,zoom]=baseline;\nfor(let n=0;n<data.length;n++){').replace("'company/portraits/'+raw+'.rgba'","'expedition/frames/'+raw+'-'+fi+'.rgba'")+'}'
(out/'frames').mkdir(exist_ok=True)
file=root/'exp_render.cjs';file.write_text(s);subprocess.run(['node',str(file)],cwd=root,check=True)
font=ImageFont.truetype('C:/Windows/Fonts/georgia.ttf',18)
seq=[]
for f in range(21):
 frame=Image.new('RGB',(760,210),'#162022');draw=ImageDraw.Draw(frame)
 for j,(raw,name) in enumerate([('NZ05','Pestonya'),('NZ12','Fenn'),('NZ18','Enri'),('NZ32','Agu')]):
  im=Image.frombytes('RGBA',(250,250),(out/'frames'/f'{raw}-{f}.rgba').read_bytes()).resize((180,180),Image.Resampling.LANCZOS)
  frame.paste(im,(190*j+5,0),im);draw.text((190*j+95,181),name,anchor='mt',font=font,fill='#efd49d')
 seq.append(frame)
seq[0].save(out/'Field gestures.gif',save_all=True,append_images=seq[1:],duration=[75]*20+[480],loop=0,disposal=2)

