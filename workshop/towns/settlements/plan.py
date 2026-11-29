from pathlib import Path
import sys, math, struct, json, shutil, tempfile
work=Path(__file__).resolve().parent
D=work.parent
root=D.parent
sys.path[:0]=[str(D),str(root)]
from common import active, guide, opened, cl, extract, add, np, parse, pack, patchrow, compilej, enc, i, z, digest, centers, Image, ImageDraw
from quarters import quarters
from release import atomic
verified=root/'characters/atelier/grips/installed.sha256'
def livehash():
 import hashlib
 with open(active,'rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
inputs=work/'input';out=work/'output';art=out/'Townscape';inputs.mkdir(exist_ok=True);art.mkdir(exist_ok=True,parents=True)
files=['war3map.j','war3map.wct','war3map.w3u','war3mapUnits.doo','war3map.doo','war3map.w3e','war3map.wpm','war3map.imp','(listfile)']
def prime():
 assert livehash()==verified.read_text().strip()
 h=opened(active)
 try:
  for n in files:assert extract(h,n.encode(),str(inputs/n),0),n
 finally:cl(h)
 (work/'input.sha256').write_text(livehash())
fmt='<4sI7fBBiiI'
def readrows():
 data=(inputs/'war3map.doo').read_bytes();cnt=struct.unpack_from('<I',data,12)[0];assert len(data)==24+cnt*50
 return [list(t) for t in struct.iter_unpack(fmt,data[16:-8])]
names=list(json.loads((D/'bounds.json').read_text()))
def nm(row):return names[int(row[0][2:])] if row[0][:2]==b'tB' else row[0].decode()
if __name__=='__main__':
 prime()
 for r in [0,1,6]:
  x,y=centers[r]
  for name,dx,dy,_,anchor,types in quarters[r]:
   import re
   matches=re.findall(r"CreateUnit\(Player\(PLAYER_NEUTRAL_PASSIVE\),'tH(\d\d)',([-\d.]+),([-\d.]+),", (inputs/'war3map.j').read_text(encoding='utf8'))
   rows=sorted((math.hypot(float(px)-x-dx,float(py)-y-dy),names[int(n)],int(float(px)-x),int(float(py)-y),j) for j,(n,px,py) in enumerate(matches))
   print(r,name,[(a,b,c,id) for _,a,b,c,id in rows[:5]])

