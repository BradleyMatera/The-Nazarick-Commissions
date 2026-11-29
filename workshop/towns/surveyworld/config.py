from pathlib import Path
import sys,math,struct,json,re,hashlib,shutil
here=Path(__file__).resolve().parent
town=here.parent
root=town.parent
sys.path[:0]=[str(town),str(root)]
from common import active,guide,opened,extract,cl,add,Image,ImageDraw,ImageFont,np,enc,i,z,compilej,parse,pack,patchrow
from courtlib import blp
from regions3 import sites,roadpaths
from scipy.spatial import Delaunay,cKDTree
from scipy.ndimage import distance_transform_edt,gaussian_filter,label
src=here/'source';out=here/'out';art=out/'Townscape'
for p in (src,art):p.mkdir(exist_ok=True,parents=True)
def sha(p):
 with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def extractone(h,n,p):assert extract(h,n.encode(),str(p),0),n
def prime():
 h=opened(active)
 try:
  for n in ['(listfile)','war3map.w3e','war3map.wpm','war3map.doo','war3map.j','war3mapUnits.doo','war3map.wct','war3map.w3u','war3map.imp','war3mapMap.blp','war3mapPreview.tga']:extractone(h,n,src/n)
 finally:cl(h)
 (here/'seed').write_text(sha(active));(here/'guide.seed').write_text(sha(guide))
# Positions digitised in the 3775 x 2670 reference view, measured from its upper left.
# Paired points register the continent to established actor and expedition districts.
points=[
 ((170,460),(-30720,26900)),((1100,460),(-13500,26900)),((1800,460),(1500,26900)),((2650,460),(21000,26900)),((3600,460),(30720,26900)),
 ((170,1200),(-30720,1000)),((170,1850),(-30720,-16900)),((170,2500),(-30720,-30720)),
 ((1300,2500),(-12000,-30720)),((2100,2500),(1000,-30720)),((2800,2500),(20000,-30720)),((3600,2500),(30720,-30720)),
 ((3600,1000),(30720,12000)),((3600,1650),(30720,-9000)),
 ((1843,1176),(1600,2400)),((1865,1231),(-4100,-3400)),((1916,1124),(5200,1900)),
 ((1300,987),(-15100,8600)),((2359,985),(17700,8800)),((1922,1710),(300,-17900)),
 ((1810,1087),(600,8500)),((1839,956),(6900,21300)),((1814,1013),(2500,13800)),
 ((2055,1340),(8400,-7200)),((459,1556),(-21800,-8300)),((1060,582),(-17000,20900)),
 ((2650,1692),(19600,-16100)),((1260,1430),(-12300,-11300)),
 ((1655,1860),(-6900,-22200)),((1575,1980),(-6000,-25400)),
 ((1094,1151),(-19800,2600)),((1714,631),(-1300,24300)),
 ((2280,1430),(13500,-11200)),((2470,1550),(15700,-13400)),
 ((945,1485),(-16600,-8480)),((2264,1275),(14000,-3900)),
 ((2070,720),(11000,22000)),((2920,1000),(25500,8500)),((3060,1630),(24800,-12400)),
 ((2550,570),(19000,23900)),((950,840),(-23600,11300)),((870,1810),(-16000,-22000)),
 ((1460,1150),(-10700,2700)),((1470,890),(-9300,12600)),((1950,1490),(1600,-12000))]
ref=np.asarray([a for a,b in points]);world=np.asarray([b for a,b in points])
tri=Delaunay(ref)
def mapped(q):
 q=np.asarray(q);idx=tri.find_simplex(q);assert np.all(idx>=0),q[idx<0]
 weights=np.einsum('...ij,...j->...i',tri.transform[idx,:2],q-tri.transform[idx,2])
 return np.einsum('...i,...ij->...j',np.concatenate([weights,1-weights.sum(axis=-1,keepdims=True)],axis=-1),world[tri.simplices[idx]])
def line(q,step=12):
 pts=[q[0]]
 for a,b in zip(q,q[1:]):
  n=max(1,math.ceil(math.dist(a,b)/step));pts.extend([(a[0]+(b[0]-a[0])*j/n,a[1]+(b[1]-a[1])*j/n) for j in range(1,n+1)])
 return mapped(pts)
if __name__=='__main__':
 prime()
 for face in tri.simplices:
  a,b,c=world[face];area=np.linalg.det([b-a,c-a])
  if area>=0:print('FOLD',face.tolist(),ref[face].tolist(),area)
 print('done',sha(active))

