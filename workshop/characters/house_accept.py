from house_archive import *
from html.parser import HTMLParser
from release import atomic
from tempfile import TemporaryDirectory
import os
logs=active.parents[2]/'CustomMapData/NazarickTests'
raws=['N000']+list(PAT)
def payload(tag,k):
 text=(logs/(tag+'_'+k+'.txt')).read_text(encoding='utf8');return re.search(r'call Preload\( "(.*?)" \)',text)[1]
def evidence():
 for tag,sel in [('HouseholdDress',raws[:-1]),('HouseholdService',['NZ22']),('HouseholdFinish',['E000','E001','H000'])]:
  assert payload(tag,'done').startswith(str(len(sel))+' individually')
  for n,raw in enumerate(sel):
   rc=int.from_bytes(raw.encode(),'big');assert payload(tag,'actor'+str(n))==f'{rc} / {rc} / 1 / 1' and float(payload(tag,'walk'+str(n)))>10,(tag,raw)
   for kind in ['stand','cast']:
    for side in range(2):assert (C/tag/(str(n*2+side)+'_'+kind+'.png')).is_file()
   if tag=='HouseholdFinish':assert payload(tag,'other'+str(n))=='1 / 1'
  earlier,expected,rot,visible=payload(tag,'gallery').split(' / ');assert earlier==expected and rot=='305' and visible=='1'
  assert payload(tag,'cleanup')=='1' and payload(tag,'next')==str(int.from_bytes(b'E000','big'))
 assert payload('HouseholdCourt','complete').startswith('44/44')
 maid,walk=payload('HouseholdService','maid').split(' / ');assert int(maid)==int.from_bytes(b'E005','big') and float(walk)>10
 assert 'Cocytus' in payload('HouseholdFinish','caption') and len(payload('HouseholdFinish','caption'))>14
 print('26 visual/movement/skill cases, three final detail retests, wardrobe swap, restore, rotation, navigation, spell preview and exit passed.')
def install():
 evidence()
 assert approved_input(),'The map was edited during testing'
 assert digest(guide)==(H/'guide.original.sha256').read_text().strip(),'The guide was edited during testing'
 html=(H/'field-guide.html').read_text(encoding='utf8');HTMLParser().feed(html)
 for raw in raws:
  name=next(v['name'] for v in rows if v['raw']==raw);assert '<summary>'+name.replace("'",'&#x27;')+'</summary>' in html,name
 assert all(n in html for n in ['model-gallery','Command directory','Season 3','District orders','Ward','Cast I'])
 target=H/'candidate.tmp';proof=(H/'verified.sha256').read_text().strip();assert proof==digest(target)
 atomic(target,active);assert digest(active)==proof
 atomic(H/'field-guide.html',guide)
 for f in ('Model comparison.jpg','Household lineup.jpg'):atomic(H/f,guide.parent/f)
 (D/'installed.sha256').write_text(proof);(H/'installed.sha256').write_text(proof);print(active,active.stat().st_size,proof)
if __name__=='__main__':install() if 'install' in sys.argv else evidence()

