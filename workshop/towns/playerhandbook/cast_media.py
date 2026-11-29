from source import *
from urllib.request import urlopen
from urllib.parse import urljoin
from concurrent.futures import ThreadPoolExecutor
from PIL import Image,ImageDraw,ImageOps
from io import BytesIO
dest=work/'cast-media';dest.mkdir(exist_ok=True)
host='https://overlord-anime.com/'
ids='0:1a 153:1b 1:2a 6:3 2:4 3:5 5:6 4:7 7:8 9:12 10:14 11:9 12:13 13:11 14:10 29:15 30:16 64:17 60:18 54:19 61:20 62:21a 32:22 33:23 56:24 36:25 53:26'
portraits={int(k):('_season2/assets/character/'+v+'.png','_season2/character/#C'+v) for k,v in (t.split(':') for t in ids.split())}
for k,num in [(105,12),(47,15),(45,16),(25,10),(106,17),(107,18),(48,19),(51,20),(49,21),(50,22)]:portraits[k]=(f'_season1/images/character/{num}.png',f'_season1/character.html?c={num}')
def get(url):
 for i in range(3):
  try:return urlopen(url,timeout=14).read()
  except Exception:
   if i==2:raise
def save(key,ref):
 path=dest/(key+'.webp')
 if not path.exists():
  im=Image.open(BytesIO(get(host+ref))).convert('RGBA');box=im.getbbox()
  if box:im=im.crop(box)
  im.thumbnail((680,480));im.save(path,quality=83,method=4)
def episode(x):
 season,ep=x;folder='_season1/' if season==1 else '_season2/';idx=ep+(14 if season==3 else 0)
 if season==1:
  doc=BS(get(host+folder+f'assets/outline/{ep}.js'),'lxml');imgs=doc.select('.sceneImage img') or doc.select('#imageMain img');urls=[folder+a['src'].lstrip('./') for a in imgs]
 else:urls=[folder+f'assets/story/{idx}_{i}.jpg' for i in range(1,7)]
 for shot,url in enumerate(urls,1):save(f's{season}-{ep}-{shot}',url)
def sheet(season):
 files=sorted(dest.glob('p*.webp')) if not season else [dest/f's{season}-{ep}-{i}.webp' for ep in range(1,14) for i in range(1,7)]
 im=Image.new('RGB',(6*155,((len(files)+5)//6)*96),'#41484a');d=ImageDraw.Draw(im)
 for i,f in enumerate(files):
  if f.exists():
   a=Image.open(f).convert('RGBA');a.thumbnail((152,77));x=(i%6)*155;y=(i//6)*96;im.paste(a,(x,y),a);d.text((x,y+77),f.stem,fill='white')
 im.save(dest/f'sheet{season}.jpg',quality=89)
if __name__=='__main__':
 tasks=[('p',k) for k in portraits]+[(s,e) for s in range(1,4) for e in range(1,14)]
 def action(x):
  try:save('p'+str(x[1]),portraits[x[1]][0]) if x[0]=='p' else episode(x)
  except Exception as e:print(x,str(e),flush=True)
 with ThreadPoolExecutor(12) as ex:list(ex.map(action,tasks))
 for n in range(4):sheet(n)

