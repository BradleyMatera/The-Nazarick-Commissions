from retinue_build import *
from pathlib import Path
from tempfile import TemporaryDirectory, NamedTemporaryFile
import os
from urllib.parse import unquote
from html.parser import HTMLParser
import sys
def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def install(src,dst):
 dst.parent.mkdir(parents=True,exist_ok=True)
 with NamedTemporaryFile(dir=dst.parent,delete=False) as t:name=Path(t.name)
 try:
  shutil.copyfile(src,name)
  assert digest(name)==digest(src)
  os.replace(name,dst)
 finally:
  name.unlink(missing_ok=True)
def verify():
 a,b=opened(source),opened(archive)
 with TemporaryDirectory() as tmp:
  px,py=Path(tmp)/'old',Path(tmp)/'new'
  assert extract(a,b'(listfile)',str(px),0)
  names=set(px.read_bytes().splitlines())-{b'war3map.j',b'war3map.wts',b'war3map.wct',b'(attributes)',b'(listfile)'}
  for n in names:
   assert extract(a,n,str(px),0) and extract(b,n,str(py),0) and px.read_bytes()==py.read_bytes(),n
  print('Unchanged archive members verified:',len(names))
 assert cl(a) and cl(b)
 sheet=(destdir/'voices.tsv').read_text(encoding='utf8').splitlines()
 profiles=[int(x.split('|')[0]) for x in sheet if '|' in x]
 assert sorted(set(profiles))==list(range(1,45))
 print('Regional introductions:',len(profiles),'districts:',sum('|' not in x for x in sheet))
 script=(destdir/'war3map.j').read_text(encoding='utf8')
 assert 'function ESRun' not in script and 'NazarickTests' not in script
 assert script.count('function CourtLoad')==44
if __name__=='__main__':
 verify()
 if 'install' in sys.argv:
  target=source.with_name(archive.name)
  guide=destdir/'Living Court Field Guide.html'
  doc=source.parents[2]/edition/guide.name
  install(guide,doc)
  link=re.search('href="(\\.\\./[^"]+)"',doc.read_text(encoding='utf8'))[1]
  assert (doc.parent/unquote(link)).is_file()
  install(archive,target)
  print(target, digest(target), doc, sep='\n')
