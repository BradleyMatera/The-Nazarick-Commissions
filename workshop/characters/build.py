from pathlib import Path
import sys
C=Path(__file__).resolve().parent; sys.path.insert(0,str(C.parent/'towns'))
from common import *
from release import atomic
out=C/'payload'; rows=json.loads((C/'cast.json').read_text());basefile=D/'install.tmp';target=C/'release.tmp'
def data():
 units=parse((stage/'war3map.w3u').read_bytes());unitsBy={r:row for row in units[1] for _,r,_ in [row]}
 for v in rows:
  k=v['raw'];row=unitsBy[k];patchrow(row,'umdl',3,'Cast\\'+k+'.mdx')
  if v['group']=='city':
   ix=v['index'];scale={1:.93,2:.83,3:.89,5:.87,9:1.10,11:1.08,14:.84,16:.94,18:.75,19:1.12,20:.95,29:.89,30:.89,39:1.33,40:1.25}.get(ix,.82 if ix>=47 else 1.)
   patchrow(row,'usca',1,scale)
  if v['group']!='court':patchrow(row,'uico',3,'ReplaceableTextures\\CommandButtons\\BTNCast'+k+'.blp')
 # Recurring story combatants use the same likeness as the sandbox cast.
 for k,who in [('nzB4','E003'),('nzB5','NZ15'),('nzB7','tU32')]:patchrow(unitsBy[k],'umdl',3,'Cast\\'+who+'.mdx')
 (out/'war3map.w3u').write_bytes(pack(units))
 s=(stage/'war3map.j').read_text(encoding='utf8')
 for v in rows:
  k=v['raw'];ix=v['index']
  if v['group']=='court':
   a=s.index('function CompanyArt'+str(ix)+' takes');b=s.index('endfunction',a);fn=s[a:b]
   def moves(m):
    slot=int(m[1])-8
    return 'set fx='+q('Cast\\'+k+'V'+str(slot)+'.mdx')+'\n    call SetUnitAnimationByIndex(c,'+str(17+slot if slot<2 else 8+slot)+')'
   fn,n=re.subn(r'call SetUnitAnimationByIndex\(c,(8|9|10|11|12|13|14|15)\)',moves,fn);assert n==8,(k,n)
   s=s[:a]+fn+s[b:]
  elif v['group']=='city':
   for slot in (0,1):
    prefix='call SaveStr(udg_NzLedger,'+str(-12100-ix)+','+str(14+slot)+','
    s,n=re.subn(re.escape(prefix)+'"[^"]+"\\)',lambda m:prefix+q('Cast\\'+k+'V'+str(slot)+'.mdx')+')',s);assert n==1
 a=s.index('function TownResolve takes');b=s.index('endfunction',a);fn=s[a:b];assert 'call SetUnitAnimation(c,"spell")' in fn;s=s[:a]+fn.replace('call SetUnitAnimation(c,"spell")','call SetUnitAnimationByIndex(c,17+slot)')+s[b:]
 # Legacy color multipliers on the old Warcraft models darken the painted faces.
 start=s.index('call SaveUnitHandle(udg_NzLedger,-12000,1,u)')
 stop=s.index('call SaveUnitHandle(udg_NzLedger,-12000,28,u)',start)
 district=s[start:stop]
 district,count=re.subn(r'    call SetUnitVertexColor\(u,\d+,\d+,\d+,255\)\n','',district)
 assert count==8,count
 s=s[:start]+district+s[stop:]
 (out/'war3map.j').write_bytes(enc(s));compilej(out/'war3map.j')
 w=(stage/'war3map.wct').read_bytes();p=w.index(b'function NzSay ');custom=enc(s[s.index('function NzSay '):s.index('function InitCustomTriggers ')].strip())+b'\0';(out/'war3map.wct').write_bytes(w[:p-4]+i(len(custom))+custom)
 imp=(stage/'war3map.imp').read_bytes();files=sorted([str(p.relative_to(out)) for p in out.rglob('*') if p.is_file() and p.suffix in ('.mdx','.blp')]);assert len(files)==len(set(files));(out/'war3map.imp').write_bytes(imp[:4]+i(struct.unpack_from('<I',imp,4)[0]+len(files))+imp[8:]+b''.join(b'\r'+z(n) for n in files))
 shutil.copyfile(basefile,target);h=opened(target,False)
 try:
  for p in out.rglob('*'):
   if p.is_file():assert add(h,str(p),str(p.relative_to(out)).encode(),0x80000200,2,2),p
 finally:cl(h)
 print(len(rows),'rigs,',len(files),'imported character, texture, icon and effect assets',target.stat().st_size)
if __name__=='__main__':data()

