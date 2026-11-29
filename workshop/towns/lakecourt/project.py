from pathlib import Path
import sys,math,struct,re,json,hashlib,shutil
work=Path(__file__).resolve().parent
D=work.parent;root=D.parent;prior=D/'settlements'
sys.path.extend([str(prior),str(D),str(root)])
from common import active,guide,opened,extract,cl,add,parse,pack,patchrow,i,z,enc,compilej,centers,np,Image,ImageDraw
from release import atomic
def sha(p):
 with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
inputs=work/'input';out=work/'output';art=out/'Townscape';candidate=work/'release.tmp'
for p in (inputs,art):p.mkdir(exist_ok=True,parents=True)
def prime():
 assert sha(active)==(prior/'installed.sha256').read_text().strip()
 (work/'seed').write_text(sha(active));(work/'guide.seed').write_text(sha(guide))
 h=opened(active)
 try:
  for n in ['war3map.j','war3map.wct','war3map.w3u','war3mapUnits.doo','war3map.doo','war3map.w3e','war3map.wpm','war3map.imp','(listfile)']:assert extract(h,n.encode(),str(inputs/n),0)
 finally:cl(h)
pat=re.compile(r"set u=CreateUnit\(Player\(PLAYER_NEUTRAL_PASSIVE\),'(tH\d\d)',([-\d.]+),([-\d.]+),([-\d.]+)\)")
bounds=json.loads((D/'bounds.json').read_text());names=list(bounds)
def region(x,y):
 for r in (4,5):
  if math.dist((x,y),centers[r])<2850:return r
def placed():
 s=(inputs/'war3map.j').read_text(encoding='utf8')
 for m in pat.finditer(s):
  x,y=map(float,m.group(2,3));r=region(x,y)
  if r is not None:yield r,names[int(m[1][2:])],round(x-centers[r][0]),round(y-centers[r][1])
if __name__=='__main__':
 prime();print(centers[4:6])
 for r in (4,5):print(r,[p[1:] for p in placed() if p[0]==r])
