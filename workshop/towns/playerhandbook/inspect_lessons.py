from survey_chars import *
from PIL import Image,ImageDraw
from io import BytesIO
import base64
for area in s.select('main>.chapter'):
 print(area['id'], ' / '.join(i.get_text(' ',strip=True)[:70] for i in area.select('h2,h3')[:12]))
for n in ['screen-walk','start','controls','people-wiki']:
 f=s.select_one('#'+n)
 for x in f.find_all(recursive=False):
  print(n,x.name,x.get('class'),x.get_text(' ',strip=True)[:145])
 if n=='screen-walk':
  for i,x in enumerate(f.select('figure')):
   print(i,x.get_text(' ',strip=True),x.img.get('alt'))
   im=Image.open(BytesIO(base64.b64decode(x.img['src'].split(',')[1])));im.thumbnail((900,580));im.save(work/f'guide-shot{i}.jpg')

