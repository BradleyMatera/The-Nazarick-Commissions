from build import *
from scipy.ndimage import label
from PIL import ImageDraw,ImageFont
from tempfile import TemporaryDirectory
from collections import defaultdict
import hashlib
def hashfile(f):
 with open(f,'rb') as h:return hashlib.file_digest(h,'sha256').hexdigest()
def verify():
 assert livehash()==(work/'input.sha256').read_text()
 h=opened(active);g=opened(candidate)
 try:
  with TemporaryDirectory(dir=work) as tmp:
   a=Path(tmp)/'a';b=Path(tmp)/'b'
   def get(h,key,p):assert extract(h,key.encode(),str(p),0),key;return p
   old=set(get(h,'(listfile)',a).read_text().splitlines());new=set(get(g,'(listfile)',b).read_text().splitlines())
   mod={str(f.relative_to(out)):f for f in out.rglob('*') if f.is_file()}
   assert new-old==set(mod)-old and old<=new
   for name in new-{'(listfile)','(attributes)'}:
    lhs=get(g,name,b);rhs=mod.get(name) or get(h,name,a)
    assert hashfile(lhs)==hashfile(rhs),name
   before=parse((inputs/'war3map.w3u').read_bytes());after=parse((out/'war3map.w3u').read_bytes())
   assert before[0]==after[0] and before[1]==after[1][:len(before[1])] and len(after[1])-len(before[1])==len(models)
   s=(out/'war3map.j').read_text(encoding='utf8')
   assert 'NazarickTests' not in s and 'STLog' not in s
   script=(out/'war3map.j').read_bytes();assert (out/'war3map.wct').read_bytes().endswith(script[script.index(b'function NzSay '):script.index(b'function InitCustomTriggers ')].strip()+bytes(1))
   assert 'call ExecuteFunc("StreetDetail0")' in s[:s.index('function NzSay ')] and 'call ExecuteFunc("StreetDetail0")' not in s[s.index('function NzSay '):]
   from river import pool,bed
   original=np.frombuffer((inputs/'war3map.wpm').read_bytes()[16:],np.uint8).reshape(1920,1920)
   path=np.frombuffer((out/'war3map.wpm').read_bytes()[16:],np.uint8).reshape(1920,1920)
   cx,cy=centers[6]
   axis=np.arange(1920)*32+16-30720
   wet=pool(axis[None,:]-cx,axis[:,None]-cy)
   from frontage import masks
   cross,footprints=masks()
   wanted=np.where(wet,original|10,original)
   wanted[cross]&=253
   wanted[footprints]|=10
   assert np.array_equal(path,wanted)
   comps,num=label((path&2)==0)
   for dx in (399,1167):
    col=(cx+dx+30720)//32
    rows=[int((cy+bed(dx)+dy+30720)//32) for dy in (-245,245)]
    crossings=comps[rows[0]:rows[1]+1,col-1:col+2]
    assert np.any(np.all(crossings>0,axis=0)),(dx,rows)
   for j,xy in geometry().items():
    x,y=xy;k=comps[(y+30720)//32,(x+30720)//32];assert k and k==comps[(centers[j[0]][1]+30720)//32,(centers[j[0]][0]+30720)//32],(j,k)
   stats=json.loads((work/'summary.json').read_text());ob=(out/'war3mapUnits.doo').read_bytes();ib=(inputs/'war3mapUnits.doo').read_bytes();ct=stats['newPlacements']
   assert len(ob)==len(ib)+ct*111
   for j in range(ct):
    v=ob[len(ib)+j*111:len(ib)+(j+1)*111];assert v[:2]==b'vS' and struct.unpack_from('<I',v,107)[0]==41800+j
   print(len(old),'existing archive members;',len(new-old),'additional imports;',len(models),'new scenery types;',sum(stats['objects'].values()),'scenery placements verified.')
   (work/'verified.sha256').write_text(hashfile(candidate))
 finally:cl(g);cl(h)
def streetmaps():
 # A local street plan based on actual terrain cells, building instances and office coordinates.
 s=(out/'war3map.j').read_text(encoding='utf8');terr=np.frombuffer((out/'war3map.w3e').read_bytes()[-481*481*7:],np.uint8).reshape(481,481,7)
 palette=np.array([(127,121,75),(151,115,76),(144,127,87),(134,131,102),(102,124,82),(62,97,71),(169,156,129),(110,111,105),(186,175,148),(210,218,211),(165,187,192),(150,139,74),(154,132,96),(95,93,85),(203,174,114),(78,108,78)],dtype=np.uint8)
 marks={0:[('Village well',-45,322),('Goblin watch',922,-995),('Herb house',756,-929),('Northern mill',-753,1340)],1:[('Adventurers’ Guild',441,-648),('Cemetery',-1550,1290),('Apothecary',1706,892),('Caravan gate',1863,-527)],6:[('Royal palace',-974,1313),('Blue Rose',644,1184),('Canal depots',609,-977),('Shelter cloister',-1982,-668)]}
 objs=[(int(k),float(x),float(y)) for k,x,y in re.findall(r"set u=CreateUnit\(Player\(PLAYER_NEUTRAL_PASSIVE\),'vS(\d\d)',([-\d.]+),([-\d.]+),",s)]
 font=ImageFont.truetype('C:/Windows/Fonts/segoeuib.ttf',16)
 for r,items in marks.items():
  cx,cy=centers[r];span=3900 if r==1 else 2650;res=560
  grid=np.linspace(-span,span,res);xx,yy=np.meshgrid(cx+grid,cy-grid)
  t=terr[((yy+30720)//128).astype(int),((xx+30720)//128).astype(int),4];im=Image.fromarray(np.where((t&64)[:,:,None]>0,[68,111,134],palette[t&15]).astype(np.uint8));d=ImageDraw.Draw(im)
  def xy(x,y):return ((x-cx+span)/(span*2)*res,(cy-y+span)/(span*2)*res)
  bounds=json.loads((D/'bounds.json').read_text())
  oldmatches=re.findall(r"set u=CreateUnit\(Player\(PLAYER_NEUTRAL_PASSIVE\),'tH(\d\d)',([-\d.]+),([-\d.]+),([-\d.]+)\)",s)
  for k,x,y,angle in oldmatches:
   name=list(bounds)[int(k)];w,h=bounds[name];x=float(x);y=float(y);ang=math.radians(float(angle))
   if abs(x-cx)>span+225 or abs(y-cy)>span+225:continue
   poly=[xy(x+u*math.cos(ang)-v*math.sin(ang),y+u*math.sin(ang)+v*math.cos(ang)) for u,v in [(-w,-h),(w,-h),(w,h),(-w,h)]]
   d.polygon(poly,fill='#76766c' if name in ('WallRun','Palisade','RoyalGate') else '#957957',outline='#645c4c')
  for k,x,y in objs:
   px,py=xy(x,y);color='#846d46' if k>=15 else '#5c4b44'
   d.ellipse((px-3,py-3,px+3,py+3),fill=color)
  for model,district,x,y,angle,scale in json.loads((work/'lots.json').read_text()):
   if district!=r:continue
   if model=='AppleCroft':
    px,py=xy(x,y);d.ellipse((px-6,py-4,px+6,py+4),fill='#526945');continue
   rad=math.radians(angle)
   def corner(dx,dy):return xy(x+scale*(dx*math.cos(rad)-dy*math.sin(rad)),y+scale*(dx*math.sin(rad)+dy*math.cos(rad)))
   if model=='WagonQuay':
    d.polygon([corner(dx,dy) for dx,dy in [(-60,-72),(60,-72),(60,72),(-60,72)]],fill='#846441');continue
   for start in [-158,-50,55]:
    d.polygon([corner(dx,dy) for dx,dy in [(start,-44),(start+98,-44),(start+98,45),(start,45)]],fill='#997455' if model=='SilkMercers' else '#796d59',outline='#564e41')
  post={0:(640,1120),1:(0,3264),6:(-928,-928)}[r]
  for j,(name,dx,dy) in enumerate(items+[('Commission office',*post)]):
   px,py=xy(cx+dx,cy+dy);off=(8,-16 if j%2==0 else 8)
   if r==0 and j==2:off=(-92,-20)
   if r==6 and j==3:off=(-34,12)
   d.ellipse((px-5,py-5,px+5,py+5),fill='#f4cb71',outline='#402e24',width=2)
   d.text((px+off[0],py+off[1]),name,fill='#fff5d9',stroke_width=2,stroke_fill='#3d382c',font=font)
  d.rounded_rectangle((12,12,205,48),radius=3,fill='#30382e')
  d.text((22,18),city[r][0],fill='#fcf0d6',font=font)
  d.polygon([(534,11),(528,32),(534,27),(540,32)],fill='#fff4d5',outline='#454434')
  d.text((527,32),'N',font=font,fill='#fff4d5',stroke_width=1,stroke_fill='#454434')
  im.save(work/f'plan-{r}.jpg',quality=92)
if __name__=='__main__':streetmaps();verify()

