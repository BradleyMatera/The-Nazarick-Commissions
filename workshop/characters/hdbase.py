from build import *
from native_source import get,S
from selection import *
from profiles import wards,color,face_tiles
import io,colorsys
hd=C/'studio'/'art';hd.mkdir(exist_ok=True)
extra=json.loads((C/'workers.json').read_text());allrows=rows+extra
native=json.loads((S/'materials.json').read_text());parts=[]
for v in allrows:
 g=v['group'];j=v['index'];raw=v['raw']
 rig=(court_rigs[j] if g=='court' else city_rigs[j-1] if g=='city' else scene_rigs[j-61] if g=='scene' else worker_rigs[j-65])
 if g=='court':
  if j==3:rig='ogre'
  if j in [19,23,37,39,40,41,42]:rig={19:'penguin',23:'villager',37:'lich',39:'villager',40:'ogre',41:'kobold',42:'kobold'}[j]
  if j==14:rig='kid'
  if j==1:rig='archer'
  if j==2:rig='priest'
 if g=='city' and j in (2,47,48,49,50,51,55,56,57,58,59,60):rig='kobold'
 if g=='city' and j==10:rig='guard'
 female=g=='court' and j in female_court or g=='city' and j in female_city or g=='scene' and j==62 or g=='worker' and j in (65,71,79)
 palettes=json.loads((root/'company/livery.json').read_text())
 if g=='court':pal=palettes[j].split()
 else:
  wr=wards[j-1] if g=='city' else wards[[12,0,21,11][j-61]] if g=='scene' else wards[[2,23,27,31,10,45,36,20,21,26,25,24,23,26,27][j-65]]
  pal=['282430','d9b39a',color[wr[0]],color[wr[1]],color[wr[2]],color[wr[3]],'e4d8bc','9299a0']
 if g=='scene' and j==62:pal[2:5]=['ebc466','62534a','8b6542']
 if g=='scene' and j==63:pal[3]='732f39'
 if g=='scene' and j==64:pal[3]='902d36'
 if g=='court' and j in (1,2):pal[3:5]=['e5ddc6','506c43']
 if g=='court' and j in range(8,14):pal[3]='201e29'
 if g=='court' and j==3:pal[3:6]=['49849f','9accd1','82becb']
 human=rig in ('woman','archer','priest','jaina','villager','captain','footman','sorceress','warden','kid','archmage','paladin','guard','acolyte','arthas','peasant','rifle','druid','sylvanas') and not(g=='court' and j in (18,20,39))
 longhair=(g=='court' and j in (0,5,9,10,12,16,17,31,34,43)) or v.get('cut') in ('mane','loose','braid','elf','veil')
 parts.append(dict(v,rig=rig,female=bool(female),human=human,longhair=longhair,pal=pal))
(S/'design.json').write_text(json.dumps(parts))
def source_tex(name):
 loc='war3.w3mod:_hd.w3mod:'+name.replace('/','\\').rsplit('.',1)[0]+'.dds'
 b=get(loc)
 if not b:return None
 return Image.open(io.BytesIO(b)).convert('RGBA')
def tint(im,pal,hair,hard):
 # Preserve the source value structure and microcontrast. Mix with a two-stop dyed surface.
 from PIL import ImageOps,ImageEnhance
 rgb=im.convert('RGB');lum=ImageOps.grayscale(rgb)
 main=pal[2] if hair else pal[3];hi=tuple(bytes.fromhex(main))
 shade=tuple(int(v*(.14 if hair else .27)) for v in hi);light=tuple(min(255,round(v*1.24+22)) for v in hi)
 dyed=ImageOps.colorize(lum,shade,light,blackpoint=8,whitepoint=207)
 res=Image.blend(rgb,dyed,.88 if hair else .62 if hard else .74)
 res.putalpha(im.getchannel('A'));return res
def dds(im,file):im.save(file,format='DDS',pixel_format='DXT5')
def materials(designs):
 cache={};refs={}
 for d in designs:
  if not d.get('rig'):continue
  n=d['rig'];pal=d['pal'];raw=d['raw'];refs[raw]={}
  for geo in native[n]:
   name=geo['tex'] or '';nk=name.lower()
   if not name or name.startswith('Replaceable') or 'diffuse' not in nk or any(w in nk for w in ('corpse','skeleton','organs','gutz','burrow')):continue
   if name not in cache:
    im=source_tex(name)
    if im is not None:im.thumbnail((1024,1024),Image.Resampling.LANCZOS)
    cache[name]=im
   im=cache[name]
   if im is None:continue
   code=hashlib.sha1(name.encode()).hexdigest()[:7];hair='hair' in nk or 'fur' in nk;main='_main' in nk;shared=not(hair or main)
   key='D'+('Kit' if shared else raw)+code
   refs[raw][name]='Wardrobe\\'+key+'.dds'
   if not (hd/(key+'.dds')).exists():
    tex=im.copy() if shared else tint(im,pal,hair,d['gear'] in ('lance','sword','greatsword','shield','blade','gauntlets'))
    if shared:tex.thumbnail((512,512),Image.Resampling.LANCZOS)
    dds(tex,hd/(key+'.dds'))
 (S/'texrefs.json').write_text(json.dumps(refs))
if __name__=='__main__':materials(parts if len(sys.argv)<2 else [v for v in parts if v['raw'] in sys.argv[1:]])

