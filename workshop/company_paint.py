from company_design import *
from courtlib import Image,ImageDraw,ImageOps,ImageEnhance,ImageFilter,blp,math,np
from PIL import ImageFont
from pathlib import Path
def write(rel,data):
 p=folder/'work'/rel;p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(data)
def palette(color):
 c=tuple(bytes.fromhex(color));return [(35,32,44),(207,218,222),(232,186,103),(115,76,48),c,tuple(int(v*.63) for v in c),(251,242,215),(173,144,104)]
def paint():
 glyphs=json.loads((folder/'glyphs.json').read_text())
 for j,(kit,polys) in enumerate(zip(kits,glyphs)):
  colors=palette(kit['color']);im=Image.new('RGB',(128,32));d=ImageDraw.Draw(im)
  for i,col in enumerate(colors):
   for yy in range(32):
    for xx in range(16):
     light=.67+.30*(1-yy/31)+.18*math.exp(-((xx-5)/2.2)**2)
     d.point((i*16+xx,yy),fill=tuple(min(255,int(v*light)) for v in col))
  write('Retinue/'+kit['raw']+'.blp',blp(im))
  for k,(name,shape,ops) in enumerate(kit['moves']):
   side=192;color=colors[4];rows,cols=np.mgrid[:side,:side];glow=np.exp(-((cols-97)**2+(rows-108)**2)/4300)+.18*np.exp(-((cols+rows-183)/10)**2)
   arr=np.clip(np.array([8,9,16])+glow[:,:,None]*np.array(color)*.37,0,255).astype('uint8')
   art=Image.fromarray(arr);p=ImageDraw.Draw(art);angle=.35+k*.22;proj=[]
   for points,ci in polys:
    a=np.array(points,dtype=float);xx=a[:,0]*math.cos(angle)-a[:,1]*math.sin(angle);yy=a[:,0]*math.sin(angle)+a[:,1]*math.cos(angle);zz=a[:,2]
    proj.append((yy.mean(),np.stack((xx+.32*zz,-zz+yy*.30),axis=1),ci))
   allp=np.concatenate([v[1] for v in proj]);low=allp.min(axis=0);high=allp.max(axis=0);scale=143/max(high-low);center=(high+low)*.5
   for t,v,col in sorted(proj,key=lambda v:v[0],reverse=True):
    pts=[tuple(vv) for vv in (v-center)*scale+[97,94]];shade=np.clip(.86+.17*math.sin(t*.10),.64,1.12);c=tuple(min(255,int(s*shade)) for s in colors[col]);p.polygon(pts,fill=c)
   # Target notation and preparation pips remain legible when downsampled to Warcraft's command card.
   stroke=(243,226,181);x,y=24,166
   if shape=='t':p.ellipse((x-8,y-8,x+8,y+8),outline=stroke,width=3);p.line((x-12,y,x+12,y),fill=stroke,width=2)
   elif shape=='a':p.line((x-9,y,x+9,y),fill=stroke,width=5);p.line((x,y-9,x,y+9),fill=stroke,width=5)
   elif shape=='p':p.polygon([(x,y-9),(x+9,y),(x,y+9),(x-9,y)],outline=stroke,width=3)
   else:p.ellipse((x-7,y-7,x+7,y+7),fill=stroke)
   if k>=4:p.arc((9,8,181,181),200,284,fill=color,width=5)
   for n in range(k%4+1):p.line((160-n*10,167,165-n*10,157),fill=color,width=4)
   p.rounded_rectangle((2,2,189,189),radius=8,outline=colors[2],width=4)
   art=art.resize((64,64),Image.Resampling.LANCZOS);fn=icon(j,k);write(fn,blp(art));write(fn.replace('CommandButtons\\BTN','CommandButtonsDisabled\\DISBTN'),blp(ImageEnhance.Brightness(art).enhance(.34)))
if __name__=='__main__':paint()

