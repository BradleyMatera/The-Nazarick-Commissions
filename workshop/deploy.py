from mpq import *
import os,hashlib
final=root/'Sovereign.w3x'
dest=src.with_name('Overlord - Sovereign of Nazarick.w3x')
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
if dest.exists() and sha(dest)!=sha(final):
 assert dest.stat().st_size==2186774,'Installed build changed'
 h=opened(dest);test=opened(root/'SovereignQA.w3x')
 for n in ['war3map.wts','war3map.w3i','war3map.w3u','war3map.w3a','war3map.w3e','war3map.wct','war3map.wtg']:
  a=root/'old-installed';b=root/'old-qa';assert extract(h,n.encode(),str(a),0) and extract(test,n.encode(),str(b),0)
  assert a.read_bytes()==b.read_bytes(),n
 cl(h);cl(test)
tmp=dest.with_suffix('.updating');assert not tmp.exists()
shutil.copyfile(final,tmp)
try:os.replace(tmp,dest)
finally:tmp.unlink(missing_ok=True)
assert sha(dest)==sha(final)
print(dest,sha(dest),sep='\n')

