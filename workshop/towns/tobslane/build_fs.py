from life_fs import *
def package():
 assert sha(active)==(here/'seed').read_text()
 s,path=assets((inp/'war3map.j').read_text(encoding='utf8'));s=integrate(s,path)
 jp=out/'war3map.j';jp.write_bytes(enc(s));compilej(jp)
 from editor_fs import triggers
 (out/'war3map.wtg').write_bytes(triggers())
 wc=(inp/'war3map.wct').read_bytes();a=wc.index(b'function NzSay ');body=enc(s[s.index('function NzSay '):s.index('function InitCustomTriggers ')].strip())+bytes(1);(out/'war3map.wct').write_bytes(wc[:a-4]+i(len(body))+body)
 imp=(inp/'war3map.imp').read_bytes();paths=[str(p.relative_to(out)) for p in art.iterdir()]
 assert not any(z(p) in imp for p in paths)
 (out/'war3map.imp').write_bytes(imp[:4]+i(struct.unpack_from('<I',imp,4)[0]+len(paths))+imp[8:]+b''.join(b'\r'+z(p) for p in paths))
 shutil.copyfile(active,candidate);h=opened(candidate,False)
 try:
  for p in out.rglob('*'):
   if p.is_file():assert add(h,str(p),str(p.relative_to(out)).encode(),0x80000200,2,2),p
 finally:cl(h)
 print('Built',candidate.stat().st_size)
if __name__=='__main__':package()
