from common import *
from tempfile import TemporaryDirectory,NamedTemporaryFile
from html.parser import HTMLParser
import os,sys
seed=root/'council'/'Overlord - The Nazarick Commissions.w3x'
def atomic(source,dest):
 with NamedTemporaryFile(dir=dest.parent,delete=False) as tf:tmp=Path(tf.name)
 try:
  shutil.copyfile(source,tmp);assert digest(tmp)==digest(source);os.replace(tmp,dest)
 finally:tmp.unlink(missing_ok=True)
def verify():
 with TemporaryDirectory() as tmp:
  a,b=Path(tmp)/'a',Path(tmp)/'b';old=opened(seed);new=opened(D/'install.tmp')
  try:
   assert extract(old,b'(listfile)',str(a),0) and extract(new,b'(listfile)',str(b),0)
   expected={str(f.relative_to(stage)).lower():f for f in stage.rglob('*') if f.is_file()}
   oldnames={v.lower() for v in a.read_text().splitlines()};newnames={v.lower() for v in b.read_text().splitlines()}
   assert newnames==oldnames|set(expected),(oldnames-newnames,newnames-oldnames-set(expected))
   for name in newnames-{'(attributes)','(listfile)'}:
    assert extract(new,name.encode(),str(b),0),name
    if name in expected:assert b.read_bytes()==expected[name].read_bytes(),name
    else:assert extract(old,name.encode(),str(a),0) and a.read_bytes()==b.read_bytes(),name
  finally:cl(old);cl(new)
 j=(stage/'war3map.j').read_text(encoding='utf8')
 assert 'TSRun' not in j and 'NazarickTests' not in j and 'CMExtras' not in j
 e=(stage/'war3map.w3e').read_bytes();assert struct.unpack_from('<IIff',e,93)==(481,481,-30720.,-30720.) and len(e)==109+481*481*7
 w=(stage/'war3map.wpm').read_bytes();assert struct.unpack_from('<II',w,8)==(1920,1920) and len(w)==16+1920**2
 assert len((stage/'war3map.shd').read_bytes())==1920**2
 scu=json.loads((D/'geometry.json').read_text())['scenery'];orig=base('war3mapUnits.doo');unit=(stage/'war3mapUnits.doo').read_bytes()
 assert len(unit)==len(orig)+scu*111 and struct.unpack_from('<I',unit,12)[0]-struct.unpack_from('<I',orig,12)[0]==scu
 assert orig[16:]==unit[16:len(orig)]
 rawUnits={r for p,r,m in parse((stage/'war3map.w3u').read_bytes())[1]}
 rawArts={r for p,r,m in parse((stage/'war3map.w3a').read_bytes(),True)[1]}
 from build import raw,spell
 assert all(raw(k) in rawUnits and all(spell(k,t) in rawArts for t in (0,1)) for k in range(1,len(people)+1))
 assert all((stage/'Townscape'/(name+'.mdx')).exists() for name in json.loads((D/'bounds.json').read_text()))
 g=(D/'field-guide.html').read_text(encoding='utf8');HTMLParser().feed(g);assert len(re.findall(r'<code>-episode \d+</code>',g))>=12 and all(art[0].replace("'",'&#x27;') in g or art[0] in g for *_,a,b in people for art in (a,b))
 print('Verified',len(newnames),'archive entries;',len(people),'city actors;',len(people)*2,'arts;',scu,'native placements;',len(list((stage/'Townscape').glob('*.mdx'))),'building and prop meshes.')
if __name__=='__main__':
 verify()
 if 'install' in sys.argv:
  prior=D/'installed.sha256'
  assert digest(active) in {digest(seed),prior.read_text().strip() if prior.exists() else ''},'Live map was edited after the build'
  atomic(D/'install.tmp',active);atomic(D/'field-guide.html',guide);prior.write_text(digest(active))
  print(active,digest(active))

