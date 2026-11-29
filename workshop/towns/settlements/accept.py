from verify import hashfile
from plan import *
from streets import visits,city
from atlas import make,shots
from html.parser import HTMLParser
from tempfile import TemporaryDirectory
import re
tag=shots.name
records=active.parents[2]/'CustomMapData/NazarickTests'
def get(k):
 p=records/(tag+'_'+k+'.txt')
 return re.search(r'call Preload\( "(.*?)" \)',p.read_text(encoding='utf8'))[1]
def validate():
 from build import candidate
 from editorcheck import sources
 sources()
 from facades import models
 hd=hashfile(candidate);assert hd==(work/'verified.sha256').read_text()
 proof={}
 for n,(levy,i,r) in enumerate((b,i,r) for b in (0,1) for i in range(1,45) for r in city):
  loc,officer,stance,tracking,errors,dialogue=get('case'+str(n)).split('|',5)
  assert list(map(int,(loc,officer,stance,tracking,errors)))==[r,i,3 if levy else visits[r].get(i,(2,''))[0],i,0],(n,loc,officer,stance,tracking,errors)
  assert len(dialogue)>24 and get('return'+str(n))=='0|0',n
  proof.setdefault('visits',[]).append([r,i,levy,stance,dialogue])
 for r in city:
  event=get('earned'+str(r));assert event.startswith('1|1|'),(r,event)
  hp,mana,fog,restock=map(float,get('service'+str(r)).split('|'));assert restock==1
  assert {0:abs(hp-.65)<.002,1:mana>1000,6:fog==1}[r]
  proof.setdefault('chapters',{})[r]=event
 for k in ['watch','cleanup','closed','levy','relay','restock','button','wagon','debit','royal','skins','mandate','denied','bridge0','bridge1','done']:
  proof[k]=get(k)
 assert get('closed')=='150.000|0.000' and get('denied')==get('cleanup')=='1'
 assert get('mandate')=='0|3' and get('relay').startswith('2|') and 'levy' in get('relay')
 assert get('restock')=='150.000' and float(get('button').split('|')[0])>1000 and get('button').endswith('|1')
 asint=lambda m:int.from_bytes(('vS%02d'%models.index(m)).encode(),'big')
 assert get('levy')==f'-1|1|{asint("CounterLevy")}|8' and get('wagon')==f'10|1|0|{asint("CounterOpen")}'
 left,talent=map(int,get('debit').split('|'));assert left==10+(4 if talent==6 else 2)-1
 assert get('royal')=='10|7|9'
 x,y,fog,dx,dy=map(float,get('watch').split('|'));assert abs(x+5640)<12 and abs(y+2060)<12 and fog==1 and abs(dx)+abs(dy)<.01
 edited,miss=map(int,get('skins').split('|'));assert edited>0 and miss==0
 for j in (0,1):
  start,passed,dx,dy=map(float,get('bridge'+str(j)).split('|'))
  assert start < -200 and passed>203,(j,start,passed,dx,dy)
 assert all((shots/(str(i)+'_stand.png')).stat().st_size>30000 for i in [*range(12),20])
 with TemporaryDirectory(dir=work) as tmp:
  p=Path(tmp)/'entry';h=opened(root/('NewWorldQA-'+tag+'.w3x'))
  try:
   for file in out.rglob('*'):
    if not file.is_file():continue
    name=str(file.relative_to(out));assert extract(h,name.encode(),str(p),0)
    assert hashfile(p)==hashfile(work/(tag+'.j') if name=='war3map.j' else file),name
   qa=(work/(tag+'.j')).read_text(encoding='utf8');qa=qa[:qa.index('function STLog takes')]+qa[qa.index('function main takes'):]
   qa=qa.replace('\n    call TimerStart(CreateTimer(),5.,false,function StreetTrialStart)','')
   assert qa==(out/'war3map.j').read_text(encoding='utf8')
  finally:cl(h)
 proof['sha256']=hd
 (work/'proof.json').write_text(json.dumps(proof,indent=2))
 make()
 assert (work/'Town field atlas.jpg').stat().st_size>80000
 print('Accepted 264 arrivals and 264 recalls, 3 independent commissions and services, inter-district state and stock, two traversable bridges.')
def publish():
 from build import candidate
 hd=hashfile(candidate)
 assert hd==(work/'verified.sha256').read_text()==json.loads((work/'proof.json').read_text())['sha256']
 assert livehash()==(work/'input.sha256').read_text()
 assert digest(guide)==(work/'guide.seed').read_text()
 guidefile=work/'guide.html';s=guidefile.read_text(encoding='utf8')
 HTMLParser().feed(s);assert all(t in s for t in ['id="three-towns"','id="weapon-fitting"','id="province-gallery"','-watchtown 7 4','-send 11 2 aid'])
 atomic(candidate,active);assert hd==livehash()
 atomic(guidefile,guide);atomic(work/'Town field atlas.jpg',guide.parent/'Town field atlas.jpg')
 for p in (work,D):(p/'installed.sha256').write_text(hd)
 print('Installed',hd,active)
if __name__=='__main__':publish() if 'install' in sys.argv else validate()
