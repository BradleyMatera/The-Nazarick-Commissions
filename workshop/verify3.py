from roster3 import *
from landmarks3 import marks
from regions3 import sites,roadpaths
from scipy.ndimage import label
from grimoire3 import raws
wpm=(out/'war3map.wpm').read_bytes();ww,hh=struct.unpack_from('<2I',wpm,8);assert (ww,hh)==(1792,1792)
labels,_=label(np.frombuffer(wpm[16:],np.uint8).reshape(hh,ww)&2==0)
def connected(x,y):return int(labels[int((y+28672)/32),int((x+28672)/32)])
region=connected(sites[0][1],sites[0][2]);assert region>0
for site in sites:assert connected(*site[1:3])==region,site
for path in roadpaths:
 for x,y in path:assert connected(x,y)==region,(x,y)
for r,dx,dy,n,*_ in marks:
 x,y=sites[r][1:3];assert any(connected(x+dx+v,y+dy+w)==region for v,w in [(120,0),(-120,0),(0,120),(0,-120)]),n
su=parse((out/'war3map.w3u').read_bytes());sa=parse((out/'war3map.w3a').read_bytes(),True);U={r[1]:{mod[0]:mod[4] for mod in r[2]} for r in su[1]};A={r[1]:{mod[0]:mod[4] for mod in r[2]} for r in sa[1]}
for m in members:
 u=U[m['raw']];assert not u['uhab'] and 'CFlb' in u['uabi'].split(',')
 for _,ids in m['pages']:
  assert len({A[a]['Ncl6'] for a in ids})==4
  for k,id in enumerate(ids):
   a=A[id];assert a['abpx']==k and a['ahky']=='QWER'[k] and a['acdn']==abilities[id]['cd'];assert (out/a['aart']).exists()
for j,m in enumerate(['U000']+[m['raw'] for m in members]+['NZMM','nzD8','nzD7']):
 u=U[m];assert (out/u['umdl']).read_bytes().startswith(b'MDLX') and (out/u['uico']).read_bytes().startswith(b'BLP1')
d=(out/'war3map.doo').read_bytes();n=struct.unpack_from('<I',d,12)[0];db=record('doodad')
# Tree types use a separate object table; every other doodad must exist with a matching variation.
for j in range(n):
 raw,var=struct.unpack_from('<4sI',d,16+50*j);raw=raw.decode();assert raw in db or raw in ['ATtr','LTlt'],raw
 if raw in db:assert var<int(db[raw]['numvar']),(raw,var,db[raw]['numvar'])
s=(out/'war3map.j').read_bytes().decode().replace('\r','');wct=(out/'war3map.wct').read_bytes();p=wct.index(b'function NzSay');assert len(wct)-p==struct.unpack_from('<I',wct,p-4)[0]
trigger=wct[p:-1].decode().replace('\r','').strip();assert trigger==s[s.index('function NzSay '):s.index('function InitCustomTriggers ')].strip()
assert all(m in s for m in ['call PlaceSeed(r)','call PlaceVisit(a-1100,true)','call WorldIndustry(i,tick)','call CourtAct(c,u,id,x,y)'])
print('15 region squares, 18 roads and 13 landmarks share traversable ground. 440 companion pages, 48 models, imports, placements and editor custom text verified.')

