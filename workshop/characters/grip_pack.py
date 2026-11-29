from grip_build import *
from mpq import fn,c_void_p,c_uint,get_last_error
release=G/'release.tmp'
def stage(raws,target):
 # Always build on the completed New World archive, including its previous art
 # toggle. Keep other JASS, terrain, placements, object stats and spell data intact.
 assert digest(candidate)==(P/'verified.sha256').read_text().strip()
 old=opened(candidate);t=G/'imports.old';f=G/'list.old'
 try:assert extract(old,b'war3map.imp',str(t),0) and extract(old,b'(listfile)',str(f),0)
 finally:cl(old)
 names=set(f.read_text().splitlines());seen={s.lower() for s in names};changes={}
 for raw in raws:
  file=models/(raw+'.mdx');changes[base_path(raw)]=file
  if raw=='N001':changes['Forge\\N001.mdx']=file
  b=dict(chunks(file.read_bytes()))[b'TEXS']
  for j in range(0,len(b),268):
   ref=b[j+4:j+264].split(bytes(1))[0].decode()
   if ref.startswith('House\\') and ref.lower() not in seen:
    local=assets/ref.split('\\')[-1];assert local.exists(),ref;changes[ref]=local
 new=[r for r in changes if r.lower() not in seen];imp=t.read_bytes();dest=G/'imports.new';dest.write_bytes(imp[:4]+i(u32(imp,4)+len(new))+imp[8:]+b''.join(b'\r'+z(v) for v in sorted(new)));changes['war3map.imp']=dest
 from grip_gallery import scripts
 changes.update(scripts())
 shutil.copyfile(candidate,target);h=opened(target,False)
 try:
  for key,file in changes.items():assert add(h,str(file),key.encode(),0x80000200,2,2),(key,get_last_error())
 finally:cl(h)
 if target==release:(G/'changed.json').write_text(json.dumps({k:str(f) for k,f in changes.items()}))
 return target
if __name__=='__main__':stage(list(roster),release)

