from depthdata import *
from guide3 import embed
def render():
 b=(work/'war3map.w3e').read_bytes();a=np.frombuffer(b[109:],np.uint8).reshape(481,449,7);t=a[:,:,4]&15
 palette=np.array([(135,110,78),(115,93,58),(118,117,85),(78,83,82),(98,128,74),(65,102,67),(165,157,137),(110,102,115),(146,153,120),(200,216,222),(111,176,201),(163,144,81),(98,77,68),(69,56,67),(173,156,112),(61,89,58)],np.uint8)
 rgb=palette[t].copy();rgb[(a[:,:,4]&64)>0]=[53,108,139];terrain=Image.fromarray(rgb[::-1])
 f=ImageFont.truetype('C:/Windows/Fonts/georgiab.ttf',23);sm=ImageFont.truetype('C:/Windows/Fonts/segoeui.ttf',16)
 plate=Image.new('RGB',(1160,920),'#171d1a');d=ImageDraw.Draw(plate);d.text((30,19),'The Great Tomb · floor directory',font=ImageFont.truetype('C:/Windows/Fonts/georgiab.ttf',32),fill='#e6cea3')
 d.text((31,64),'Each survey shows a playable district. Gold marks the ring arrival. Ivory marks its service landmark.',font=sm,fill='#c1c4b5')
 props=(work/'war3map.doo').read_bytes();pts=[struct.unpack_from('<ff',props,16+50*j+8) for j in range(int.from_bytes(props[12:16],'little'))]
 for j,n in enumerate(rooms):
  left=30+(j%2)*565;top=111+(j//2)*199;x=cx(j);y=cy-2048
  d.text((left,top),n,font=f,fill='#efe1ca');img=terrain.crop((j*56,0,j*56+56,32)).resize((530,123),Image.Resampling.NEAREST);g=ImageDraw.Draw(img)
  def loc(wx,wy):return ((wx-(x-3584))*530/7168,(30720-wy)*123/4096)
  for xx,yy in pts:
   if abs(xx-x)<3500 and yy>26624:
    px,py=loc(xx,yy);g.ellipse((px-1.6,py-1.5,px+1.6,py+1.5),fill='#444b40')
  for xx,yy,col in [(x-460,y-180,'#facc66'),(x,y+540,'#f4eada')]:
   px,py=loc(xx,yy);g.ellipse((px-5,py-5,px+5,py+5),fill=col,outline='#222724',width=2)
  plate.paste(img,(left,top+36));d.text((left,top+163),stations[j],font=sm,fill='#c3baa6')
 plate.save(depth/'Great Tomb floor directory.png');return embed(plate)
if __name__=='__main__':
 import depthguide
 depthguide.build();p=depth/'Depths of Nazarick Field Guide.html';s=p.read_text(encoding='utf8');s=s.replace('<h2>Inside the Great Tomb</h2>','<h2>Inside the Great Tomb</h2><a href="Great%20Tomb%20floor%20directory.png"><img class="atlas" alt="Eight floor districts with marked arrival and service landmarks" src="'+render()+'"></a>')
 s=s.replace('<h3>Design notes and sources</h3>','<h3>Design notes and sources</h3><p>This archive carries 178 MDX model files and 465 BLP images. The models include characters, props and spell effects. Images include textures and paired active and disabled icons. Eight architectural materials are shared across the new rooms, spells and challengers. In the local Warcraft collection, LOAP Medieval Times v8.5 occupies 1.75 MiB, Angel Arena Allstars 2.2.1b occupies 5.70 MiB and the two examined DBZ Tribute Elite editions occupy 13.66 and 30.03 MiB. These are measured archive sizes; the game’s performance also depends on which assets and units are visible at once.</p>')
 p.write_text(s,encoding='utf8')

