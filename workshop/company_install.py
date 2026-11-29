from company_build import *
from tempfile import NamedTemporaryFile
import sys,os
world=base.parents[2];reports=world/'CustomMapData/NazarickTests'
game=(reports/'courtC_final.txt').read_text()
assert 'Engine casts 352/352. Failures "' in game,game
scene=(reports/(sys.argv[1]+'_final.txt')).read_text()
assert 'Fenrir and quarry. Failures "' in scene,scene
dest=world/title
dest.mkdir(exist_ok=True)
def install(src,to):
 digest=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
 if to.exists() and digest(to)!=digest(src):
  assert to==base.with_name(title+'.w3x') and digest(to)=='a2ea46fc8a2bfe445659da65a82da72850d13dda83f6342aaf0ed3a679e3cf47',str(to)
 if not to.exists() or digest(to)!=digest(src):
  with NamedTemporaryFile(dir=to.parent,delete=False) as staging:
   with src.open('rb') as f:shutil.copyfileobj(f,staging)
  staged=Path(staging.name);assert digest(staged)==digest(src)
  os.replace(staged,to)
 assert digest(to)==digest(src)
 print(to,to.stat().st_size,digest(to))
for n in ['Court roster.png','Court portrait materials.png','Court of Nazarick Field Guide.html']:
 install(folder/n,dest/n)
install(folder/'Court of Nazarick.w3x',base.with_name(title+'.w3x'))

