from pathlib import Path
import re,sys,json,hashlib,shutil
work=Path(__file__).resolve().parent
town=work.parent
root=town.parent
sys.path[:0]=[str(town/'guide-tools'),str(town),str(root)]
from bs4 import BeautifulSoup as BS,Tag
from common import active,guide,opened,extract,cl,parse
def digest(p):return hashlib.file_digest(p.open('rb'),'sha256').hexdigest()
def prep():
 h=opened(active)
 try:
  for n in ('war3map.j','war3map.w3a','war3map.wts'):
   assert extract(h,n.encode(),str(work/n),0)
 finally:cl(h)
 assert digest(work/'war3map.j')==digest(town/'boroughlife/out/war3map.j')
 shutil.copyfile(guide,work/'original.html')
def soup():
 return BS((work/'original.html').read_bytes().decode('utf8'),'lxml')
if __name__=='__main__':
 prep();s=soup()
 for h in s.find_all('h2'):
  print(h.parent.name,h.parent.get('id'),h.get('id'),h.get_text(strip=True))
 a=parse((work/'war3map.w3a').read_bytes(),True)
 for raw in ('Az00','AX00','Dp07','Rw00','C000','Rv00'):
  row=next(r for r in a[1] if r[1]==raw);print(raw,[(m[0],m[4]) for m in row[2] if m[0] in ('anam','aub1','Ncl2','ahky','aran','acdn','atar','amcs')])

