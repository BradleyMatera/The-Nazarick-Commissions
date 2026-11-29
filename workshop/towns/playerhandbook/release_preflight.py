from release_paths import *
from bs4 import BeautifulSoup as B
from zipfile import ZipFile
import re
assert digest(guide)==digest(site/'guide/index.html')
for page in (site/'index.html',site/'guide/index.html'):
 s=B(page.read_bytes().decode(),'lxml')
 for el,attr in [('img','src'),('a','href'),('link','href'),('source','src'),('video','poster')]:
  for n in s.find_all(el):
   val=n.get(attr,'')
   if not val or val.startswith(('#','http:','https:','data:','mailto:')):continue
   if val.startswith('file:') or re.match(r'^[a-zA-Z]:',val):raise AssertionError(val[:100])
   assert (page.parent/val.split('#')[0]).exists(),val
assert digest(active)==digest(dist/asset)
movies=sorted((site/'guide/officer-films').glob('officer-*.mp4'))
posters=sorted((site/'guide/officer-films').glob('officer-*.jpg'))
comparisons=sorted((site/'guide/officer-films').glob('*-comparison.jpg'))
assert len(comparisons)==2 and len(movies)==44 and len(posters)==44
from hashlib import file_digest
with ZipFile(dist/'Field-Guide-and-Atlases.zip') as z:
 for f in movies+posters+comparisons:
  rel='officer-films/'+f.name
  h=digest(f)
  with z.open(rel) as member:assert file_digest(member,'sha256').hexdigest()==h,rel
  assert digest(guide.parent/rel)==h,rel
files=[p for p in sorted(dist.iterdir()) if p.suffix in ('.w3x','.zip')]
hashes=[]
for p in files:
 if p.suffix=='.zip':
  with ZipFile(p) as z:assert z.testzip() is None,p
 hashes.append(digest(p)+'  '+p.name)
(dist/'SHA256SUMS.txt').write_text('\n'.join(hashes)+'\n',encoding='ascii')
(repo/'release-checksums.txt').write_text('\n'.join(hashes)+'\n',encoding='ascii')
print('Release verified',[(p.name,p.stat().st_size) for p in files])
