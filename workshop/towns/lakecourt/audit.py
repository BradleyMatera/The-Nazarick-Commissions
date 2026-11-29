from land import *
from tempfile import TemporaryDirectory
def verify():
 seed=(work/'seed').read_text();assert sha(active)==seed
 source=opened(active);dest=opened(candidate)
 try:
  with TemporaryDirectory(dir=work) as tmp:
   a=Path(tmp)/'original';b=Path(tmp)/'release'
   def get(h,n,p):assert extract(h,n.encode(),str(p),0),n;return p
   old=set(get(source,'(listfile)',a).read_text().splitlines());new=set(get(dest,'(listfile)',b).read_text().splitlines())
   changed={str(p.relative_to(out)):p for p in out.rglob('*') if p.is_file()}
   assert new==old|set(changed)
   for n in sorted(new-{'(listfile)','(attributes)'}):
    assert sha(get(dest,n,b))==sha(changed[n] if n in changed else get(source,n,a)),n
 finally:cl(source);cl(dest)
 j=(out/'war3map.j').read_bytes();assert b'function LCTrial' not in j and b'NazarickTests' not in j
 assert (out/'war3map.wct').read_bytes().endswith(j[j.index(b'function NzSay '):j.index(b'function InitCustomTriggers ')].strip()+bytes(1))
 before=parse((inputs/'war3map.w3u').read_bytes());after=parse((out/'war3map.w3u').read_bytes())
 assert before[0]==after[0] and before[1]==after[1][:len(before[1])] and [r[1] for r in after[1][len(before[1]):]]==[raw(n) for n in models]
 layout=json.loads((work/'layout.json').read_text())
 old=(inputs/'war3mapUnits.doo').read_bytes();data=(out/'war3mapUnits.doo').read_bytes();expect=bytearray(old)
 struct.pack_into('<I',expect,12,struct.unpack_from('<I',old,12)[0]+len(layout['extra']))
 for r,n,x,y,p in layout['refits']:
  assert region(x,y)==r and math.dist(struct.unpack_from('<ff',old,p+8),(x,y))<.12
  expect[p:p+4]=raw(n).encode()
 for off,(n,x,y,a,sc) in layout['adjust'].items():
  p=int(off);expect[p:p+4]=raw(n).encode();struct.pack_into('<ff',expect,p+8,x,y);struct.pack_into('<4f',expect,p+20,math.radians(a),*sc)
 oldd=(inputs/'war3map.doo').read_bytes();dd=(out/'war3map.doo').read_bytes()
 rows=[oldd[j:j+50] for j in range(16,len(oldd)-8,50)]
 keep=[row for row in rows if not (row[:4]==b'YOks' and region(*struct.unpack_from('<ff',row,8))==5)]
 assert dd==oldd[:12]+i(len(keep))+b''.join(keep)+oldd[-8:] and len(rows)-len(keep)==4
 assert data[:len(old)]==expect and len(data)-len(old)==111*len(layout['extra'])
 for k,(r,n,x,y,ang,sc) in enumerate(layout['extra']):
  p=len(old)+k*111;assert data[p:p+4]==raw(n).encode() and math.dist(struct.unpack_from('<ff',data,p+8),(x,y))<.12 and struct.unpack_from('<i',data,p+107)[0]==43000+k
  assert f"'{raw(n)}',{x}.,{y}.,{ang}.".encode() in j[:j.index(b'function NzSay ')]
 a=np.frombuffer((inputs/'war3map.w3e').read_bytes()[-481*481*7:],np.uint8).reshape(481,481,7)
 b=np.frombuffer((out/'war3map.w3e').read_bytes()[-481*481*7:],np.uint8).reshape(481,481,7)
 yy,xx=np.where(np.any(a!=b,axis=2));assert len(yy)==layout['tiles'] and all(region(x*128-30720,y*128-30720) in (4,5) for x,y in zip(xx,yy))
 oldp=np.frombuffer((inputs/'war3map.wpm').read_bytes()[16:],np.uint8).reshape(1920,1920);newp=np.frombuffer((out/'war3map.wpm').read_bytes()[16:],np.uint8).reshape(1920,1920)
 yy,xx=np.where(oldp!=newp);assert all(region(x*32-30704,y*32-30704) in (4,5) for x,y in zip(xx,yy)) and np.array_equal(newp|oldp,newp)
 (work/'verified.sha256').write_text(sha(candidate));print(len(new),'archive members verified;',len(layout['refits']),'refits,',len(layout['extra']),'new placements,',layout['tiles'],'changed terrain vertices.')
if __name__=='__main__':verify()
