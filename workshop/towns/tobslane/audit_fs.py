from life_fs import *
def verify():
 assert sha(active)==(here/'seed').read_text()
 src=opened(active);dst=opened(candidate)
 try:
  with TemporaryDirectory(dir=here) as tmp:
   a=Path(tmp)/'old';b=Path(tmp)/'new'
   def pull(h,n,p):assert extract(h,n.encode(),str(p),0),n;return p
   old=set(pull(src,'(listfile)',a).read_text().splitlines());new=set(pull(dst,'(listfile)',b).read_text().splitlines());changed={str(p.relative_to(out)):p for p in out.rglob('*') if p.is_file()}
   assert new==old|set(changed)
   for n in new-{'(listfile)','(attributes)'}:assert sha(pull(dst,n,b))==sha(changed[n] if n in changed else pull(src,n,a)),n
 finally:cl(src);cl(dst)
 j=(out/'war3map.j').read_bytes();assert b'FSTrial' not in j and b'NazarickTests' not in j and (out/'war3map.wct').read_bytes().endswith(j[j.index(b'function NzSay '):j.index(b'function InitCustomTriggers ')].strip()+bytes(1))
 layout=json.loads((here/'layout.json').read_text());a=parse((inp/'war3map.w3u').read_bytes());b=parse((out/'war3map.w3u').read_bytes());assert a[0]==b[0] and b[1][:len(a[1])]==a[1] and [v[1] for v in b[1][len(a[1]):]]==[raw(n) for n in models]
 orig=(inp/'war3mapUnits.doo').read_bytes();expect=bytearray(orig);newU=(out/'war3mapUnits.doo').read_bytes();struct.pack_into('<I',expect,12,struct.unpack_from('<I',orig,12)[0]+len(layout['extra']))
 for r,n,x,y,p in layout['refits']:
  assert reg(x,y)==r and math.dist(struct.unpack_from('<ff',orig,p+8),(x,y))<.15
  expect[p:p+4]=raw(n).encode()
 for typ,(x,y) in layout['heroes'].items():
  old=(-678.8,8110.8) if typ=='Orex' else (2158.4,9627.2)
  p,=[g.start() for g in re.finditer(typ.encode(),orig) if g.start()+16<len(orig) and math.dist(struct.unpack_from('<ff',orig,g.start()+8),old)<.15];struct.pack_into('<ff',expect,p+8,x,y)
 assert newU[:len(orig)]==expect and len(newU)==len(orig)+111*len(layout['extra'])
 for k,(r,n,x,y,ang,sc) in enumerate(layout['extra']):
  p=len(orig)+k*111;assert newU[p:p+4]==raw(n).encode() and math.dist(struct.unpack_from('<ff',newU,p+8),(x,y))<.1 and struct.unpack_from('<i',newU,p+107)[0]==45000+k
 from editor_fs import triggers
 assert (out/'war3map.wtg').read_bytes()==triggers()
 dd=bytearray((inp/'war3map.doo').read_bytes())
 for ptr in layout['trees']:
  assert dd[ptr:ptr+4]==b'LTlt' and reg(*struct.unpack_from('<ff',dd,ptr+8))==2
  sx,sy,sz=struct.unpack_from('<fff',dd,ptr+24);struct.pack_into('<fff',dd,ptr+24,sx*.62,sy*.62,sz*.47)
 assert bytes(dd)==(out/'war3map.doo').read_bytes()
 for n,size,step in [('war3map.w3e',481,128),('war3map.wpm',1920,32)]:
  def view(p):
   b=p.read_bytes();return np.frombuffer(b[-size*size*7:] if step==128 else b[16:],np.uint8).reshape(size,size,-1)
  prev=view(inp/n);newer=view(out/n);yy,xx=np.where(np.any(newer!=prev,axis=2));offset=0 if step==128 else 16
  assert all(reg(x*step+offset-30720,y*step+offset-30720) in (2,8) for x,y in zip(xx,yy))
  if step==128:assert len(xx)==layout['tiles']
  else:assert np.array_equal(prev|newer,newer)
 (here/'verified.sha256').write_text(sha(candidate));print(len(new),'archive members verified',len(layout['extra']),'new placements',len(layout['refits']),'refits',layout['tiles'],'terrain vertices')
if __name__=='__main__':verify()

