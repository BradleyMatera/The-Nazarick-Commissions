from pathlib import Path
import sys,hashlib,struct,re,json,math,shutil,subprocess,os
here=Path(__file__).resolve().parent
town=here.parent;root=town.parent;lake=town/'lakecourt'
sys.path[:0]=list(map(str,[lake,town/'settlements',town,root]))
from common import active,guide,opened,extract,cl,add,parse,pack,patchrow,i,z,enc,compilej,centers,np,Image,ImageDraw,ImageFont
from release import atomic
from tempfile import TemporaryDirectory
inp=here/'input';out=here/'output';art=out/'Townscape';mesh=here/'mesh';candidate=here/'release.tmp'
for p in (inp,art,mesh):p.mkdir(parents=True,exist_ok=True)
def sha(p):
 with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def prime():
 assert sha(active)==(lake/'installed.sha256').read_text().strip()
 (here/'seed').write_text(sha(active));(here/'guide.seed').write_text(sha(guide))
 h=opened(active)
 try:
  for n in ['war3map.j','war3map.wct','war3map.wtg','war3map.w3u','war3mapUnits.doo','war3map.doo','war3map.w3e','war3map.wpm','war3map.imp','(listfile)']:assert extract(h,n.encode(),str(inp/n),0)
 finally:cl(h)
groups={2:['Goblin trail camp','Gu’s eastern ridge','Ryraryus’s western hollow'],8:['Pilgrims’ hospice','Sunlight Scripture yard','Sealed Black Scripture archive']}
# Each view looks north from the road, so the foreground remains visible during a watch.
places={2:[(-1220,1130),(1450,650),(-1520,-850)],8:[(-900,-580),(1150,-430),(0,660)]}
tours={r:[(groups[r][j],*places[r][j],(1720,1810,1750)[j]) for j in range(3)]+[('Delegation',0,0,1380)]+([('Wise King’s clearing',760,680,1640),('Herb gatherers’ verge',-260,-500,1540)] if r==2 else [('Processional avenue',-445,115,1740),('Border sanctuary',1620,-430,1690)]) for r in groups}
names=list(json.loads((town/'bounds.json').read_text()))
pat=re.compile(r"set u=CreateUnit\(Player\(PLAYER_NEUTRAL_PASSIVE\),'(tH\d\d)',([-\d.]+),([-\d.]+),([-\d.]+)\)")
def reg(x,y):
 for r in groups:
  if math.dist((x,y),centers[r])<2800:return r
if __name__=='__main__':
 prime()
 s=(inp/'war3map.j').read_text(encoding='utf8')
 for r in groups:
  cx,cy=centers[r]
  print(r,[(names[int(m[1][2:])],round(float(m[2])-cx),round(float(m[3])-cy)) for m in pat.finditer(s) if reg(float(m[2]),float(m[3]))==r])
  print('native',[(typ,round(float(x)-cx),round(float(y)-cy)) for typ,x,y in re.findall(r"CreateUnit\(\s*p,\s*'([^']+)',\s*([-\d.]+),\s*([-\d.]+)",s) if reg(float(x),float(y))==r])

