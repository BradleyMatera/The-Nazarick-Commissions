from ground import *
import io,random
from PIL import ImageOps
def draw(a,main,little,se):
 pal=np.array([(163,140,102),(156,135,99),(152,150,112),(142,143,132),(147,165,117),(116,148,103),(181,171,147),(118,118,118),(158,161,143),(224,230,220),(175,200,198),(177,170,96),(142,132,115),(93,92,101),(197,174,126),(97,131,95)])
 t=a[:,:,4]&15;wet=(a[:,:,4]&64)>0;h=a[:,:,0].astype(float)+256.*a[:,:,1];dy,dx=np.gradient(gaussian_filter(h,.8))
 shade=np.clip((dy-dx)*.19,-63,50);rgb=pal[t].astype(float)+shade[:,:,None]
 sea=distance_transform_edt(wet);pattern=(np.sin(yy*.60+xx*.13)+np.sin(yy*.24-xx*.019))*1.6;depth=np.clip(sea/13,0,1)
 for j,(first,deep) in enumerate(((138,72),(174,121),(165,138))):rgb[:,:,j][wet]=(first+(deep-first)*depth+pattern)[wet]
 im=Image.fromarray(np.uint8(np.clip(rgb[::-1],0,255))).resize((1280,1280),Image.Resampling.BICUBIC);d=ImageDraw.Draw(im)
 def xy(pt):x,y=pt;return ((x+30720)/48,(30720-y)/48)
 rng=random.Random(2118)
 for j in range(6,443):
  for k in range(5,476):
   if (t[j,k] in (5,15) and not wet[j,k] and rng.random()<.047):
    x,y=xy((k*128-30720,j*128-30720));d.line((x-2,y+1,x,y-3,x+2,y+1),fill='#6b8167',width=1)
 for tracks,width,col in ((minor,2,'#a49167'),(major,4,'#78674d'),(major,2,'#dec295')):
  for q in tracks:
   d.line([xy(p) for p in line(q)],fill=col,width=width)
 # The minimap and illustrated chart share a terrain base and mark the same play-space.
 overview=im.copy();od=ImageDraw.Draw(overview)
 for j,(n,pt) in enumerate(se['arrivals'].items(),1):
  x,y=xy(pt);r=6 if j<=7 else 3
  od.ellipse((x-r,y-r,x+r,y+r),fill='#fae5b9',outline='#413a30',width=2)
 (out/'war3mapMap.blp').write_bytes(blp(overview.resize((256,256),Image.Resampling.LANCZOS)))
 small=io.BytesIO();overview.resize((512,512),Image.Resampling.LANCZOS).save(small,'TGA')
 for f in (out/'war3mapPreview.tga',out/'war3mapImported/war3mapPreview.tga'):f.parent.mkdir(exist_ok=True);f.write_bytes(small.getvalue())
 font=lambda size,face='georgia':ImageFont.truetype('C:/Windows/Fonts/'+face+'.ttf',size)
 d.rectangle((0,0,1279,76),fill='#273c39')
 d.text((30,11),'THE NEW WORLD',font=font(34,'georgiab'),fill='#f3e1b5')
 d.text((31,51),'BEFORE THE CONQUEST    /    THE NAZARICK COMMISSIONS',font=font(14),fill='#dfd1b0')
 d.text((1252,36),'Roads and settlements',anchor='rm',font=font(22,'georgiai'),fill='#e8dcbc')
 for label_,wx,wy in [('Fresh Water Sea',-26100,6400),('Border Lake',18200,-20100),('Katze Plains',9400,-7100),('Azerlisia',7100,19200),('Great Lake',2600,17100),('Tob',-1600,11000),('Abelion Hills',-13000,-13300),('Dolor Desert',1300,-27100),('Karsanas',24500,5450),('Argland',-16800,22100),('Dragon Kingdom',19200,-15000),('Baharuth',18700,14500)]:
  x,y=xy((wx,wy));d.text((x,y),label_,anchor='mm',font=font(17,'georgiai'),fill='#24473e',stroke_width=1,stroke_fill='#d6d4ad')
 for j,(n,pt) in enumerate(se['arrivals'].items(),1):
  x,y=xy(pt);r=12 if j<=7 else 10
  d.ellipse((x-r,y-r,x+r,y+r),fill='#723e34' if j<=7 else '#4a5548',outline='#f4e1b6',width=2)
  d.text((x,y),str(j),font=font(12,'georgiab'),anchor='mm',fill='#fff1cc')
 canvas=Image.new('RGB',(1660,1280),'#eee5cd');canvas.paste(im,(0,0));d=ImageDraw.Draw(canvas)
 d.text((1304,27),'Road register',font=font(29,'georgiab'),fill='#334238')
 d.text((1305,71),'Use -roads and a number in game.',font=font(17),fill='#495346')
 for j,n in enumerate(se['arrivals'],1):
  y=105+(j-1)*40
  d.text((1314,y),str(j).rjust(2,'0'),font=font(16,'georgiab'),fill='#884936')
  d.text((1360,y-2),n,font=font(20),fill='#2c3b34')
 d.line((1306,1164,1630,1164),fill='#a79b76',width=1)
 d.text((1306,1183),'Positions follow the playable terrain.',font=font(15,'georgiai'),fill='#485346')
 d.text((1306,1210),'Reference cartography by Golden Luke.',font=font(15),fill='#485346')
 canvas.save(here/'New World road chart.jpg',quality=94,optimize=True)
 canvas.thumbnail((860,700));canvas.save(here/'overview.jpg')

