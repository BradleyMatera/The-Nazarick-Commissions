from build import *
S=C/'studio';art=S/'art'
def packstudio(dest):
 shutil.copyfile(target,dest);h=opened(dest,False)
 changed={}
 for p in art.iterdir():
  if p.suffix in ('.dds','.blp') and not (p.name.startswith('F') and p.suffix=='.dds'):changed['Wardrobe\\'+p.name]=p
  elif p.suffix=='.mdx':changed['Cast\\'+p.name]=p
 try:
  imp=(out/'war3map.imp').read_bytes();extra=[k for k in changed if k.startswith('Wardrobe\\')];imp=imp[:4]+i(struct.unpack_from('<I',imp,4)[0]+len(extra))+imp[8:]+b''.join(b'\r'+z(n) for n in extra);p=S/'war3map.imp';p.write_bytes(imp);changed['war3map.imp']=p
  for k,p in changed.items():assert add(h,str(p),k.encode(),0x80000200,2,2),k
 finally:cl(h)
 print('Updated',len(changed),'studio assets')
if __name__=='__main__':packstudio(S/'studio.tmp')

