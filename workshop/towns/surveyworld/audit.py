from package import *
from tempfile import TemporaryDirectory
def verify():
 before=opened(active);after=opened(candidate)
 try:
  with TemporaryDirectory(dir=here) as td:
   l=Path(td)/'old';r=Path(td)/'new';extractone(before,'(listfile)',l);extractone(after,'(listfile)',r)
   changes={str(f.relative_to(out)):f for f in out.rglob('*') if f.is_file()}
   alln=set(r.read_text().splitlines());assert alln==set(l.read_text().splitlines())|set(changes)
   for f in alln-{'(attributes)','(listfile)'}:
    extractone(after,f,r)
    if f in changes:assert sha(r)==sha(changes[f]),f
    else:extractone(before,f,l);assert sha(l)==sha(r),f
 finally:cl(before);cl(after)
 print('Verified',len(alln),'archive members,',len(changes),'changed')
 j=(out/'war3map.j').read_bytes();assert b'SurveyTest' not in j
 assert (out/'war3map.wct').read_bytes().endswith(j[j.index(b'function NzSay '):j.index(b'function InitCustomTriggers ')].strip()+bytes(1))
 assert len(set(styles.values()))==len(styles)
 e=(out/'war3map.w3e').read_bytes();orig=(src/'war3map.w3e').read_bytes()
 a=np.frombuffer(e[109:],np.uint8).reshape(481,481,7);o=np.frombuffer(orig[109:],np.uint8).reshape(a.shape)
 p=np.frombuffer((out/'war3map.wpm').read_bytes()[16:],np.uint8).reshape(1920,1920);p0=np.frombuffer((src/'war3map.wpm').read_bytes()[16:],np.uint8).reshape(p.shape)
 mask=(Y>=26496)|((abs(X+27392)<2100)&(abs(Y+27392)<1700))
 assert np.array_equal(a[mask],o[mask]);full=np.repeat(np.repeat(mask[:-1,:-1],4,0),4,1);assert np.array_equal(p[full],p0[full])
 # Terrain and path flags on the open waters, kept native reserve and the new land seats.
 for refpt in [(810,890),(2365,1567),(1680,1876)]:
  k=idx(*mapped(refpt));assert a[k][4]&64,(refpt,k);assert p[4*k[0],4*k[1]]&2,refpt
 rows=json.loads((here/'settlements.json').read_text());structs=rows['placements']
 assert sum(a[0]=='HarvestStrips' for a in structs)>=30 and len(set(x[0] for x in structs))==len(styles)
 d=(out/'war3map.doo').read_bytes();assert len(d)==24+50*struct.unpack_from('<I',d,12)[0]
 u=(out/'war3mapUnits.doo').read_bytes();v=(src/'war3mapUnits.doo').read_bytes()
 assert u[16:len(v)]==v[16:] and len(u)==len(v)+111*len(structs)
 for j,r in enumerate(structs):
  b=u[len(v)+111*j:];assert b[:4].decode()==styles[r[0]] and math.dist(r[1:3],struct.unpack_from('<2f',b,8))<.01
 jsondata={'archive_members':len(alln),'changed_files':len(changes),'placements':len(structs),'terrain_vertices':int(np.any(a!=o,axis=2).sum()),'sha256':sha(candidate)}
 (here/'archive.json').write_text(json.dumps(jsondata));print(jsondata)
if __name__=='__main__':verify()

