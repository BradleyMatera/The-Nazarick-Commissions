from pathlib import Path
import sys,struct,math,re,json,shutil,hashlib,subprocess
base=Path(__file__).resolve().parent
prior=base.parent/'tobslane'
sys.path.insert(0,str(prior))
from project_fs import active,guide,opened,extract,cl,add,parse,pack,patchrow,i,z,enc,compilej,centers,np,Image,ImageDraw,ImageFont,atomic,sha,tours,groups,places,root,town
start=base/'input';stage=base/'output';candidate=base/'release.tmp';art=stage/'Townscape'
for p in (start,art,base/'mesh'):p.mkdir(exist_ok=True,parents=True)
units=['U000','N000','E000','E001','N001','E003','EM00','EM01','EM02','EM03','EM04','EM05']
def pull(h,n,p):p.parent.mkdir(parents=True,exist_ok=True);assert extract(h,n.encode(),str(p),0),(n,p)
def sources():
 assert sha(active)==(prior/'installed.sha256').read_text().strip()
 (base/'seed').write_text(sha(active));(base/'guide.seed').write_text(sha(guide))
 h=opened(active)
 try:
  for n in ['war3map.j','war3map.w3u','war3map.wct','war3map.w3e','war3map.wpm','war3map.imp','(listfile)']:pull(h,n,start/n)
  obj={v[1]:v for v in parse((start/'war3map.w3u').read_bytes())[1]}
  for raw in units:
   path=next(v[4] for v in obj[raw][2] if v[0]=='umdl').replace('.mdl','.mdx')
   print(raw,path);pull(h,path,start/path)
  for path in ['Court\\U000.mdx','Forge\\N001.mdx','House\\N001.mdx']:
   if not (start/path).exists():pull(h,path,start/path)
 finally:cl(h)
if __name__=='__main__':sources()

