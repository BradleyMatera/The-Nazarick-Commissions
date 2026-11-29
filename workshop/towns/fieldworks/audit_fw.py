from world_fw import *
from tempfile import TemporaryDirectory
def audit():
 assert sha(active)==(base/'seed').read_text()
 old=opened(active);new=opened(candidate)
 try:
  with TemporaryDirectory(dir=base) as d:
   a=Path(d)/'old';b=Path(d)/'new'
   pull(old,'(listfile)',a);pull(new,'(listfile)',b);original=set(a.read_text().splitlines());final=set(b.read_text().splitlines())
   changes={str(p.relative_to(stage)):p for p in stage.rglob('*') if p.is_file()};assert final==original|set(changes)
   for n in final-{'(listfile)','(attributes)'}:
    pull(new,n,b)
    if n in changes:assert sha(b)==sha(changes[n]),n
    else:pull(old,n,a);assert sha(a)==sha(b),n
 finally:cl(old);cl(new)
 j=(stage/'war3map.j').read_bytes();assert b'FWTrial' not in j and b'NazarickTests' not in j
 assert (stage/'war3map.wct').read_bytes().endswith(j[j.index(b'function NzSay '):j.index(b'function InitCustomTriggers ')].strip()+bytes(1))
 g0=parse((start/'war3map.w3u').read_bytes());g1=parse((stage/'war3map.w3u').read_bytes());assert g0[0]==g1[0] and g0[1]==g1[1][:-6]
 for k,row in enumerate(g1[1][-6:]):
  assert row[1]==f'vQ0{k}' and next(m[4] for m in row[2] if m[0]=='uabi')=='Avul' and b'MDLX'==(art/(signals[k]+'.mdx')).read_bytes()[:4]
 def chunks(p):
  data=p.read_bytes();assert data[:4]==b'MDLX';k=4;res={}
  while k<len(data):
   n=struct.unpack_from('<I',data,k+4)[0];res[data[k:k+4]]=data[k+8:k+8+n];k+=8+n
  assert k==len(data);return res
 for p in stage.rglob('*.mdx'):
  if p.parent==art:continue
  q=start/p.relative_to(stage);a=chunks(p);b=chunks(q)
  assert set(a)==set(b) and all(a[k]==v for k,v in b.items() if k!=b'GEOS')
  assert a[b'GEOS'].startswith(b[b'GEOS']);off=len(b[b'GEOS'])
  for lod in range(4):
   l=struct.unpack_from('<I',a[b'GEOS'],off)[0];assert (f'Field regalia {lod}'.encode() in a[b'GEOS'][off:off+l]);off+=l
  assert off==len(a[b'GEOS'])
 a=(start/'war3map.w3e').read_bytes();b=(stage/'war3map.w3e').read_bytes()
 assert len(a)==len(b) and a[:-481*481*7]==b[:-481*481*7]
 prev=np.frombuffer(a[-481*481*7:],np.uint8).reshape(-1,7);nxt=np.frombuffer(b[-481*481*7:],np.uint8).reshape(-1,7)
 assert np.array_equal(prev[:,[0,1,2,3,5,6]],nxt[:,[0,1,2,3,5,6]]) and np.array_equal(prev[:,4]&240,nxt[:,4]&240)
 stats=json.loads((base/'sites.json').read_text());assert np.count_nonzero(prev[:,4]!=nxt[:,4])==stats['tiles']
 digest=sha(candidate);(base/'verified.sha256').write_text(digest);print(len(final),'archive members,',len(changes),'revised files,',stats['tiles'],'terrain vertices',digest)
if __name__=='__main__':audit()

