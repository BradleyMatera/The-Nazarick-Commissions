from charter_build import *
from commission_guide import guide
from retinue_release import install
from tempfile import TemporaryDirectory
from urllib.parse import unquote
import sys
folder=src.parents[2]/title
changed={b'war3map.j',b'war3map.wts',b'war3map.wct',b'war3map.w3e',b'war3map.w3u'}
with TemporaryDirectory() as tmp:
 a,b=Path(tmp)/'base',Path(tmp)/'release'
 old,new=opened(src),opened(archive)
 try:
  assert extract(old,b'(listfile)',str(a),0) and extract(new,b'(listfile)',str(b),0)
  names=set(a.read_bytes().lower().splitlines())
  assert names==set(b.read_bytes().lower().splitlines())
  checked=0
  for n in sorted(names-{b'(listfile)',b'(attributes)'}):
   assert extract(old,n,str(a),0) and extract(new,n,str(b),0),n
   x,y=a.read_bytes(),b.read_bytes()
   assert (x!=y)==(n in changed),n
   if n in changed:assert (out/n.decode()).read_bytes()==y
   checked+=1
 finally:
  cl(old);cl(new)
 for name in ['war3map.j','war3map.wct','war3map.wts','war3map.w3u']:
  payload=(out/name).read_bytes()
  assert not any(s in payload for s in (b'CMExtras',b'CMLog',b'NazarickTests',b'Dwarven forge',b'Dwarven holds',b'Runecraft')),name
 for path in re.findall(r'href="(\.\./[^"]+)"',guide.read_text(encoding='utf8')):
  assert (folder/unquote(path)).resolve().is_file(),path
 print(f'{checked} archive files verified, including {len(changed)} changed members.')
 if 'install' in sys.argv:
  install(guide,folder/guide.name)
  install(archive,src.with_name(archive.name))
  print(src.with_name(archive.name))
  print(hashlib.sha256(archive.read_bytes()).hexdigest())

