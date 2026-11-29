from hdbase import *
from PIL import ImageOps
# Vertically centered facial paintings with a neutral border for the ears and rear of the head.
faces=Image.open(C/'Face atlas.png').convert('RGB');more=Image.open(C/'Supporting faces.png').convert('RGB')
def face(d):
 raw=d['raw'];idx=d.get('face');pal=d['pal'];skin=tuple(bytes.fromhex(pal[1]))
 if idx is None and d['group']=='court':
  im=Image.open(root/'company/portraits'/(raw+'.png')).convert('RGB');w,h=im.size;box=(w*.23,h*.12,w*.80,h*.68);im=im.crop(tuple(map(int,box)))
 elif idx is not None:
  sh=faces if idx<16 else more;j=idx%16;w,h=sh.size;im=sh.crop((j%4*w//4,j//4*h//4,(j%4+1)*w//4,(j//4+1)*h//4))
 else:im=None
 vals=np.full((384,384,3),skin,dtype=np.float32)
 if im is not None:
  img=np.asarray(im.resize((384,384)),dtype=float);y,x=np.mgrid[:384,:384];u=(x-192)/192;v=(y-186)/195
  a=np.clip((1.05-(u/.98)**2-(v*1.04)**4)*4.8,0,1)
  vals=vals*(1-a[:,:,None])+img*a[:,:,None]
 else:
  y,x=np.mgrid[:384,:384];shade=1-.1*((x-192)/192)**2+.04*np.cos(y/384*4);vals*=shade[:,:,None]
 img=Image.fromarray(vals.clip(0,255).astype('uint8')).resize((512,512));dds(img.convert('RGBA'),hd/('F'+raw+'.dds'))
if __name__=='__main__':
 for d in parts:
  if d['human']:face(d)

