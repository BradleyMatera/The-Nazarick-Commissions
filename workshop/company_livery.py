from company_paint import *
from scipy.ndimage import distance_transform_edt
import struct
liveries=json.loads((folder/'livery.json').read_text())
for kit,colors in zip(kits,liveries):
 raw=kit['raw'];im=Image.new('RGB',(256,64))
 for i,h in enumerate(colors.split()):
  col=np.array(tuple(bytes.fromhex(h)))[None,None];y,x=np.mgrid[:64,:32]
  val=.93+.055*(1-y/63)+.045*np.exp(-((x-9)/8)**2)+.012*np.cos(.21*y+.09*x)
  rgb=np.clip(col*val[:,:,None],0,255).astype(np.uint8);im.paste(Image.fromarray(rgb),(i*32,0))
 write('Retinue/L'+raw+'.blp',blp(im))
 # Remove the magenta-key spill from the original costume paintings before wrapping them on the rig.
 old=(root/'court/work/Court'/(raw+'.blp')).read_bytes();w,h=struct.unpack_from('<II',old,12)
 palette=np.frombuffer(old[156:1180],np.uint8).reshape(256,4)[:,[2,1,0]]
 ix=np.frombuffer(old,np.uint8,count=w*h,offset=struct.unpack_from('<I',old,28)[0]).reshape(h,w)
 pix=palette[ix].astype('int16');r,g,b=pix.transpose(2,0,1)
 spill=(r>g*1.32+21)&(b>g*1.34+22)&(r>100)&(b>96)
 ids=distance_transform_edt(spill,return_distances=False,return_indices=True)
 cleaned=Image.fromarray(pix[tuple(ids)].astype('uint8'));write('Court/'+raw+'.blp',blp(cleaned))

