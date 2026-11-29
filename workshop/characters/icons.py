from prepare import C,out,art,rows,color
from PIL import Image,ImageDraw,ImageEnhance
import json, numpy as np
from common import blp
from profiles import wards
geometry=json.loads((C/'preview.json').read_text())
for row in rows:
 if row['group']=='court' or row['face'] is not None:continue
 raw=row['raw'];g=geometry[raw];v=np.array(g['v']).reshape((-1,3));tri=np.array(g['f']);cols=g['c']
 # Crop to head, shoulders and primary gear, with the same painted palette as the in-game sculpt.
 from struct import unpack_from
 b=(art/(raw+'.blp')).read_bytes();pal=np.frombuffer(b[156:1180],np.uint8).reshape(256,4)[:,[2,1,0]]
 index=np.frombuffer(b,np.uint8,count=512*128,offset=unpack_from('<I',b,28)[0]).reshape(128,512)
 colors=pal[index[64,32::64]]
 height=75 if row.get('cut')=='serpent' else 92;pr=np.column_stack((96+(v[:,1]*.91+v[:,0]*.42)*2.7,95-(v[:,2]-height-v[:,0]*.15+v[:,1]*.05)*2.7));dep=v[:,0]*.91-v[:,1]*.42+v[:,2]*.16
 im=Image.new('RGB',(192,192),'#252733');d=ImageDraw.Draw(im)
 for k in np.argsort(dep[tri].mean(axis=1)):
  ids=tri[k];p=v[ids];n=np.cross(p[1]-p[0],p[2]-p[0]);shade=.67+.31*abs(n@[.65,-.3,.7])/(np.linalg.norm(n)+.0001);d.polygon([tuple(pt) for pt in pr[ids]],fill=tuple((colors[min(cols[k],7)]*shade).astype(int)))
 im=im.resize((64,64),Image.Resampling.LANCZOS)
 for mode in (False,True):
  loc=out/'ReplaceableTextures'/('CommandButtonsDisabled' if mode else 'CommandButtons');(loc/(('DIS' if mode else '')+'BTNCast'+raw+'.blp')).write_bytes(blp(ImageEnhance.Brightness(im).enhance(.4) if mode else im))

