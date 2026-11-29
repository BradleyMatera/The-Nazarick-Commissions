from courtlib import *
import os
doc=src.parents[2];guide=doc/'Overlord - The New World'
guide.mkdir(exist_ok=True)
files=[(root/'NewWorld.w3x',src.with_name('Overlord - The New World.w3x'))]+[(root/'court'/n,guide/n) for n in ['The New World Field Guide.html','New World Atlas.png']]
def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
for a,b in files:
 if b.exists():assert digest(a)==digest(b),b
 else:
  t=b.with_name(b.name+'.installing')
  assert not t.exists()
  shutil.copyfile(a,t);assert digest(t)==digest(a);os.replace(t,b)
 print(b,b.stat().st_size,digest(b))
assert b.parent==doc/'Overlord - The New World'

