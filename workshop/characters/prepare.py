from pathlib import Path
import sys
C=Path(__file__).resolve().parent
sys.path.insert(0,str(C.parent/'towns'))
from common import *
from roster3 import members
from profiles import *
out=C/'payload'; art=out/'Cast';art.mkdir(exist_ok=True,parents=True)
def paint(raw,colors):
 w,h=512,96
 y,x=np.mgrid[:h,:64];pixels=[]
 for i,hx in enumerate(colors):
  col=np.array(tuple(bytes.fromhex(hx)))[None,None,:];u=(x+.5)/64;v=(y+.5)/h
  shade=.86+.16*np.sin(np.pi*u)+.055*np.cos(np.pi*v)
  if i in (3,4):shade+=.03*np.cos(u*6.28*4)+.014*np.cos((x+y)*1.2);shade+=.095*((v>.88)&(v<.93))
  if i in (5,7):shade+=.17*np.exp(-((v-u*.25-.32)/.06)**2)-.08*np.exp(-((v-.66)/.045)**2)
  if i==2:shade+=.06*np.cos(u*32-v*5)+.045*np.cos(u*79+v*8)
  pixels.append(np.uint8(np.clip(col*shade[:,:,None],0,255)))
 (art/(raw+'.blp')).write_bytes(blp(Image.fromarray(np.concatenate(pixels,axis=1)).resize((512,128))))
atlas=Image.open(C/'Face atlas.png').convert('RGB');aw,ah=atlas.size
def cell(idx):return atlas.crop((idx%4*aw//4,idx//4*ah//4,(idx%4+1)*aw//4,(idx//4+1)*ah//4))
rows=[]
livery=json.loads((root/'company/livery.json').read_text())
for i,m in enumerate(members):
 raw=m['raw'];colors=livery[i].split()
 # The twins' white suits and dark-elf complexions, Cocytus' exoskeleton and the Pleiades' black and white uniforms.
 if i in (1,2):colors[3:5]=['f3ead5','6b763e' if i==2 else 'a43a39']
 if i in range(8,14):colors[3]='252435';colors[6]='eee5d9'
 paint(raw,colors)
 tile={0:12,5:13,10:14,13:15}.get(i)
 if tile is not None:(art/(raw+'Face.blp')).write_bytes(blp(cell(tile).resize((256,256))))
 rows.append(dict(raw=raw,name=m['name'],group='court',index=i,face=tile,gear=json.loads((root/'company/models.json').read_text())[i]['gear'],accent=colors[5]))
for i,(r,name,p,job,a,b) in enumerate(people,1):
 hair,main,lining,trim,gear,cut=wards[i-1];raw='tU%02d'%i
 skin='8a9c68' if cut=='goblin' else '73945a' if cut in ('lizard','troll') else '559da5' if cut=='serpent' else 'b68168' if i in (9,19,33,36) else 'e7baa0'
 colors=['232033',skin,color[hair],color[main],color[lining],color[trim],'eae1cd','96a3af']
 paint(raw,colors)
 tile=face_tiles.get(i)
 if tile is not None:
  im=cell(tile);(art/(raw+'Face.blp')).write_bytes(blp(im.resize((256,256))))
  for disabled in (False,True):
   loc=out/'ReplaceableTextures'/('CommandButtonsDisabled' if disabled else 'CommandButtons');loc.mkdir(parents=True,exist_ok=True)
   im2=im.resize((64,64));im2=im2.point(lambda v:int(v*.42)) if disabled else im2
   (loc/(('DIS' if disabled else '')+'BTNCast'+raw+'.blp')).write_bytes(blp(im2))
 rows.append(dict(raw=raw,name=name,index=i,group='city',gear=gear,cut=cut,face=tile,accent=color[trim],arts=[a[1],b[1]]))
for j,(raw,name,gear,cut,hair,coat,trim) in enumerate([
 ('nzB1','Nigun Grid Luin','scepter','crop','b5b3aa','c4c7c4','be9e61'),
 ('nzB2','Clementine','twin','bob','edcd7c','402d2e','bf9367'),
 ('nzB3','Khajiit Dale Badantel','staff','bald','996d54','7e3139','b99a65'),
 ('nzB6','Jaldabaoth','seal','mask','191a20','ac2534','d1ab72')],61):
 paint(raw,['21202b','d6a680',hair,coat,'442e3b',trim,'ece0c7','83909d'])
 rows.append(dict(raw=raw,name=name,index=j,group='scene',gear=gear,cut=cut,face=None,accent=trim,arts=[]))
(C/'cast.json').write_text(json.dumps(rows,indent=1),encoding='utf8')
# Reuse the project's own rigid-mesh math and bone indexing.
lib=(root/'company_mesh.cjs').read_text(encoding='utf8')
(C/'surface.cjs').write_text(lib[lib.index('const add='):lib.index('function insignia')]+ '\nmodule.exports={Surface,F,add,sub,mul,norm,cross};')

