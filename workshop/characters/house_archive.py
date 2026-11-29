from house_build import *
from tempfile import TemporaryDirectory
native_at=H/'base';native_at.mkdir(exist_ok=True);marker=native_at/'original.sha256'
baseline=C/'sanctum/workspace.tmp'
def approved_input():
 current=digest(active)
 return current==marker.read_text().strip() or ((H/'installed.sha256').exists() and current==(H/'installed.sha256').read_text().strip())
def prime():
 current=digest(active)
 if marker.exists():
  assert approved_input() and digest(baseline)==marker.read_text().strip(),'Installed map or archived starting map changed outside the workbench'
  return
 h=opened(active)
 try:
  for n in ('war3map.w3u','war3map.j','war3map.wct','war3map.imp','(listfile)'):
   assert extract(h,n.encode(),str(native_at/n),0),n
 finally:cl(h)
 marker.write_text(current)
def packhouse(dest,selected,script=None,final=False):
 prime();data=parse((native_at/'war3map.w3u').read_bytes());by={r:row for row in data[1] for _,r,_ in [row]};changes={};imports={};selected=list(selected);installed=set((native_at/'(listfile)').read_text().splitlines())
 for index,raw in enumerate(selected):
  model='Forge\\N000.mdx' if raw=='N000' else 'House\\'+raw+'.mdx'
  rows0=[by[raw]]+[v for k,v in by.items() if k!=raw and any(f[0]=='umdl' and f[4]=='Cast\\'+raw+'.mdx' for f in v[2])]
  if raw=='N001':rows0.append(by['sP03'])
  for row in rows0:
   patchrow(row,'umdl',3,model)
   pin=1.12 if raw=='N000' else PAT[raw][5];patchrow(row,'usca',1,pin)
   for key in ('uclr','uclg','uclb'):patchrow(row,key,0,255)
  mdx=assets/(raw+'.mdx');imports[model]=mdx
  if raw=='N001':imports['Forge\\N001.mdx']=mdx
  tx=dict(chunks(mdx.read_bytes()))[b'TEXS']
  for j in range(0,len(tx),268):
   name=tx[j+4:j+264].split(b'\0',1)[0].decode()
   if name.startswith('House\\'):
    p=assets/name.split('\\')[1];assert p.exists(),p;imports[name]=p
   elif name.startswith('Forge\\'):assert name in installed
 if final:
  # The unnamed household battle maid has a stock WC3 unit type of her own.
  troop='E005';female=assets/(troop+'.mdx');imports['House\\E005.mdx']=female
  patchrow(by[troop],'umdl',3,'House\\E005.mdx');patchrow(by[troop],'usca',1,.97)
  for j in range(0,len(dict(chunks(female.read_bytes()))[b'TEXS']),268):
   name=dict(chunks(female.read_bytes()))[b'TEXS'][j+4:j+264].split(bytes(1),1)[0].decode()
   if name.startswith('House'+chr(92)):imports[name]=assets/name.split(chr(92))[1]
  # Keep the original low-detail campaign art reachable from the fitting room.
  for raw in selected:
   j=next(v['index'] for v in rows if v['raw']==raw);r=(by[raw][0],'hL%02d'%j,[]);data[1].append(r)
   patchrow(r,'unam',3,'Earlier appearance | '+next(v['name'] for v in rows if v['raw']==raw));patchrow(r,'umdl',3,'Cast\\'+raw+'.mdx')
  from house_gallery import integrate
  from house_tactics import integrate as tactics
  script=tactics(integrate((native_at/'war3map.j').read_text(encoding='utf8'),selected))
 if script is not None:
  p=H/(dest.stem+'.j');p.write_bytes(enc(script));compilej(p);changes['war3map.j']=p
  if final:
   old=(native_at/'war3map.wct').read_bytes();a=old.index(b'function NzSay ');custom=enc(script[script.index('function NzSay '):script.index('function InitCustomTriggers ')].strip())+b'\0';p=H/'war3map.wct';p.write_bytes(old[:a-4]+i(len(custom))+custom);changes['war3map.wct']=p
 p=H/(dest.stem+'.w3u');p.write_bytes(pack(data));changes['war3map.w3u']=p
 imp=(native_at/'war3map.imp').read_bytes();p=H/(dest.stem+'.imp');added=sorted(set(imports)-installed);p.write_bytes(imp[:4]+i(u32(imp,4)+len(added))+imp[8:]+b''.join(b'\r'+z(n) for n in added));changes['war3map.imp']=p
 shutil.copyfile(baseline,dest);h=opened(dest,False)
 try:
  for key,p in {**imports,**changes}.items():assert add(h,str(p),key.encode(),0x80000200,2,2),key
 finally:cl(h)
 print('Packed',len(selected),'appearances;',len(imports),'model/material files;',dest.stat().st_size,flush=True)

