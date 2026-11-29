from common import *
from scipy.ndimage import gaussian_filter, distance_transform_edt
from PIL import ImageOps
import io,random
def finish():
 e=bytearray((stage/'war3map.w3e').read_bytes());a=np.frombuffer(e,np.uint8,offset=109).reshape(481,481,7);yy,xx=np.mgrid[:481,:481];x=xx*128-30720;y=yy*128-30720
 wp=bytearray((stage/'war3map.wpm').read_bytes());path=np.frombuffer(wp,np.uint8,offset=16).reshape(1920,1920)
 noise=np.sin(x/1140+y/1120)*.44+np.sin(x/2380-y/1380)*.51+np.sin(y/660+x/1170)*.18
 def cells(m):return np.repeat(np.repeat(m[:-1,:-1],4,axis=0),4,axis=1)
 # The old southern extension repeated one terrain row. Form a southern watershed and a traversable forest shelf.
 south=(y<-26400);gap=np.clip((-26400-y)/1150,0,1);water=a[:,:,4]&64>0
 coast=-24000+1500*np.sin(y/2670)+1800*np.cos(y/7000)
 shore=(x<coast)|(x>24800+1300*np.cos(y/5600))
 forest=(x>-6800)&(x<17400)
 wet=south&shore
 tile=np.where(wet,14,np.where(forest,np.where(noise>.15,5,15),np.where(noise>.2,2,4)))
 h0=(a[:,:,0].astype(float)+256*a[:,:,1].astype(float));ht=(1-gap)*h0+gap*np.where(wet,7490,8250+175*noise+85*np.sin(x/3500))
 a[:,:,0][south]=(ht[south].astype(int)%256);a[:,:,1][south]=(ht[south].astype(int)//256)
 a[:,:,4][south]=np.uint8(tile[south]+64*wet[south]);a[:,:,3][south]=32
 path[cells(south&~wet)]=64;path[cells(wet)]=10
 # Blend eastern extension into its native hills and shore; retain the built relay and both approach roads.
 east=(x>25980)&(y>-10300)&(y<25200);shelf=(x>29500+850*np.sin(y/2700))&(y<4700)
 rise=np.clip((x-25980)/1800,0,1);old=(a[:,:,0].astype(float)+256*a[:,:,1].astype(float))
 target=np.where(shelf,7560,8320+310*np.maximum(0,np.sin(y/1700+x/3400)) +110*noise)
 height=((1-rise)*old+rise*target).astype(int)
 a[:,:,0][east]=height[east]%256;a[:,:,1][east]=height[east]//256;a[:,:,4][east]=np.where(shelf,78,np.where(noise>.38,3,np.where(noise>-.15,5,4)))[east]
 a[:,:,3][east]=32;path[cells(east&~shelf)]=64;path[cells(east&shelf)]=10
 rim=(xx<4)|(xx>476)|(yy<4)|(yy>476);a[:,:,3][rim]|=64;path[cells(rim)]=206
 save('war3map.w3e',e);save('war3map.wpm',wp)
 info=bytearray((stage/'war3map.w3i').read_bytes());at=info.index(b'TRIGSTR_018\0')+12
 for off,v in [(4,-29824.),(12,29696.),(20,29696.),(28,-29824.)]:struct.pack_into('<f',info,at+off,v)
 struct.pack_into('<iiiiii',info,at+32,6,6,6,6,468,468);save('war3map.w3i',info)
 # Painted relief uses the underlying playable height, water, roads and towns.
 palette=np.array([(171,151,111),(189,166,120),(156,149,113),(146,144,127),(150,169,112),(121,151,99),(190,176,149),(134,134,126),(175,173,146),(229,222,199),(182,202,189),(170,170,110),(152,143,115),(120,117,117),(200,181,140),(103,132,94)])
 tile=a[:,:,4]&15;water=(a[:,:,4]&64)>0
 h=a[:,:,0].astype(float)+256*a[:,:,1].astype(float);dy,dx=np.gradient(gaussian_filter(h,1));rgb=palette[tile].astype(float)
 shade=np.clip((dy-dx)*.14,-48,33);rgb+=shade[:,:,None]+noise[:,:,None]*4
 deep=np.clip(distance_transform_edt(water)/14,0,1)
 for axis,(v1,v2) in enumerate([(135,86),(168,132),(162,147)]):rgb[:,:,axis][water]=(v1+(v2-v1)*deep[water])
 im=Image.fromarray(np.uint8(np.clip(rgb[::-1],0,255))).resize((960,960),Image.Resampling.BICUBIC)
 draw=ImageDraw.Draw(im);rnd=random.Random(923);coords=lambda wx,wy:((wx+30720)/64,(30720-wy)/64)
 for k in range(45000):
  i0=rnd.randrange(5,476);j=rnd.randrange(6,445);ix0,iy=i0*2,(480-j)*2
  if tile[j,i0] in (15,5) and not water[j,i0] and rnd.random()<.30:
   col=rnd.choice(('#687e58','#768d63','#87976b'))
   draw.line((ix0-2,iy+1,ix0,iy-3,ix0+2,iy+1),fill=col,width=1)
 from regions3 import roadpaths,sites
 for pts in roadpaths:
  draw.line([coords(*p) for p in pts],fill='#958569',width=2)
 draw.rectangle((0,0,959,55),fill='#343839')
 for j in range(8):
  cx=(j+.5)*120;draw.line((cx-35,28,cx+35,28),fill='#6a716b',width=1);draw.ellipse((cx-12,16,cx+12,40),fill='#55564a',outline='#b6a77c',width=2)
  draw.text((cx,28),str(j+1),anchor='mm',fill='#fff0c8',font=ImageFont.truetype('C:/Windows/Fonts/georgiab.ttf',15))
 for j,(name,wx,wy,*_) in enumerate(sites):
  cx,cy=coords(wx,wy);r=7 if j in (1,5,6) else 5
  draw.ellipse((cx-r-2,cy-r-2,cx+r+2,cy+r+2),fill='#e0d7ac',outline='#544d3d',width=2)
  draw.polygon([(cx,cy-r),(cx+r,cy),(cx,cy+r),(cx-r,cy)],fill='#6a4946' if j!=7 else '#513f5d')
 im.save(D/'chart.png');mi=im.resize((256,256),Image.Resampling.LANCZOS);save('war3mapMap.blp',blp(mi))
 # Lobby and field guide can show place names at larger scale.
 for name,wx,wy,*_ in sites:
  cx,cy=coords(wx,wy);label={'Great Lake wetlands':'Great Lake','Azerlisia highlands':'Azerlisia','Great Forest of Evasha':'Evasha','Great Forest of Tob':'Tob','Slane Theocracy':'Slane','Roble Holy Kingdom':'Roble','Argland Council State':'Argland'}.get(name,name)
  draw.text((cx,cy+(17 if name!='Nazarick' else -19)),label,anchor='mm',font=ImageFont.truetype('C:/Windows/Fonts/georgiab.ttf',17),fill='#312d25',stroke_width=2,stroke_fill='#ded7bc')
 im.save(D/'regional-chart.png');buf=io.BytesIO();im.resize((512,512),Image.Resampling.LANCZOS).save(buf,format='TGA')
 for n in ('war3mapPreview.tga','war3mapImported\\war3mapPreview.tga'):save(n,buf.getvalue())

