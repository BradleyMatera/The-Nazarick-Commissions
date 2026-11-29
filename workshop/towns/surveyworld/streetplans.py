from package import *
from PIL import ImageOps
from io import BytesIO
def plans():
 a=np.frombuffer((out/'war3map.w3e').read_bytes()[109:],np.uint8).reshape(481,481,7);tile=a[:,:,4]&15
 pal=np.array([(176,152,109),(165,138,99),(174,165,126),(146,145,131),(156,175,124),(127,157,109),(192,182,159),(143,144,137),(166,163,138),(225,229,209),(177,201,197),(185,169,94),(139,134,120),(115,112,108),(211,185,144),(111,144,101)])
 rgb=pal[tile].copy();rgb[(a[:,:,4]&64)!=0]=[96,147,156];bg=Image.fromarray(np.uint8(rgb[::-1]))
 dct=json.loads((here/'settlements.json').read_text())
 props=dct['placements'];s=(src/'war3map.j').read_text(encoding='utf8')
 data=parse((src/'war3map.w3u').read_bytes());model={r[1]:next((m[4] for m in r[2] if m[0]=='umdl'),'') for r in data[1]}
 old=[]
 for raw,x,y,ang in re.findall(r"CreateUnit\(Player\(PLAYER_NEUTRAL_PASSIVE\),'([^']+)',([-\d.]+),([-\d.]+),([-\d.]+)\)",s):
  mod=model.get(raw,'')
  if 'Townscape' in mod:old.append((mod.split('\\')[-1].split('.')[0],float(x),float(y),float(ang)))
 panels=[('Carne','Timber watch and working fields',0,3600),('E-Rantel','Three concentric defensive lines',1,3700),('Re-Estize','Royal precinct and canal crossings',6,3800),('Arwintar','Imperial city and arena',5,3900),('Silksuntecks','Theocracy border seat',8,3100),('Re-Robel','Royal port on the Fresh Water Sea',None,1450)]
 img=Image.new('RGB',(1200,1660),'#e9dfc4');fonts=lambda size,f='georgia':ImageFont.truetype('C:/Windows/Fonts/'+f+'.ttf',size)
 for k,(name,sub,r,radius) in enumerate(panels):
  cx,cy=sites[r][1:3] if r is not None else dct['arrivals'][name];w,h=584,445;scale=min(w/(2*radius),h/(1.72*radius));rh=h/(2*scale);rw=w/(2*scale)
  def xy(x,y):return (w/2+(x-cx)*scale,h/2-(y-cy)*scale)
  view=bg.transform((w,h),Image.Transform.AFFINE,(1/scale/128,0,(cx-rw+30720)/128,0,1/scale/128,(30720-cy-rh)/128),Image.Resampling.BILINEAR);pen=ImageDraw.Draw(view)
  def form(x,y,ang,hw,hh,col,line=None):
   t=math.radians(ang);u,v=math.cos(t),math.sin(t);pts=[xy(x+i*hw*u-j*hh*v,y+i*hw*v+j*hh*u) for i,j in ((-1,-1),(1,-1),(1,1),(-1,1))]
   pen.polygon(pts,fill=col,outline=line)
  for n,x,y,t in old:
   if abs(x-cx)>radius or abs(y-cy)>rh:continue
   if any(nm in n for nm in ('Wall','Palisade')):form(x,y,t,107,22,'#685844')
   elif 'Gate' in n:form(x,y,t,117,32,'#826247')
   elif any(nm in n for nm in ('Row','Wheat','Bed','Sheaf','Lantern','Waystone','Rack','Apple')):continue
   else:form(x,y,t,82 if 'Hut' not in n else 57,47,'#9b7655','#755c43')
  for n,x,y,ang,sx,sy,sz in props:
   if abs(x-cx)>radius+280 or abs(y-cy)>rh+200:continue
   if n.endswith('Curtain'):form(x,y,ang,230*sx,27*sy,'#593c30')
   elif n.endswith('Gate') or n=='CarneWatchgate':
    u,v=math.cos(math.radians(ang)),math.sin(math.radians(ang))
    for side in (-1,1):form(x+side*162*sx*u,y+side*162*sx*v,ang,40*sx,44*sx,'#734735')
   elif n=='HarvestStrips' or n=='TerraceOrchard':
    form(x,y,ang,206*sx,145*sy,'#c5a65e','#a2864c')
    for j in (-86,-28,28,86):form(x-j*sy*math.sin(math.radians(ang)),y+j*sy*math.cos(math.radians(ang)),ang,203*sx,7*sy,'#907a46')
   else:form(x,y,ang,85*sx,53*sy,'#8d624f','#694f3f')
  for gate,x,y in dct['gates']:
   if gate!=name:continue
   px,py=xy(x,y);pen.ellipse((px-3,py-3,px+3,py+3),fill='#f6e1a4',outline='#824b33')
  px=8+600*(k%2);py=10+537*(k//2);img.paste(view,(px,py+58));ink=ImageDraw.Draw(img);ink.text((px+1,py),name,font=fonts(24,'georgiab'),fill='#333e35');ink.text((px+1,py+31),sub,font=fonts(16,'georgiai'),fill='#536050')
 ImageDraw.Draw(img).text((12,1625),'Ground plans from the playable terrain     •     Dark lines are walls. Gold stripes mark farm plots.',font=fonts(18),fill='#38463c')
 return img

