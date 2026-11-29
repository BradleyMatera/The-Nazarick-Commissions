from base_fw import *
from time import sleep,monotonic
tag='FieldRegaliaLive';pid=(root/'characters/atelier/provinces'/(tag+'.pid')).read_text(encoding='utf-8-sig').strip()
logs=active.parents[2]/'CustomMapData/NazarickTests'
def ps(name,*args):
 subprocess.run(['powershell','-NoProfile','-ExecutionPolicy','Bypass','-File',str(root/name),*args],check=True,cwd=root,stdout=subprocess.DEVNULL)
ref=Image.open(root/'court/finalengine.png').convert('RGB')
box=(351,264,528,289);example=np.asarray(ref.crop(box),dtype=float)
for j in range(6):
 end=monotonic()+60
 while monotonic()<end:
  receipt=logs/(tag+'_click'+str(j)+'.txt')
  if receipt.exists():break
  ps('showtest.ps1',pid);im=Image.open(root/'court/finalengine.png').convert('RGB');a=np.asarray(im,dtype=float)
  samples=[(float(abs(a[y:y+25,351:528]-example).mean()),y) for y in range(234,312)]
  cost,y=min(samples)
  if cost<9.5:
   im.save(base/f'menu-{j}.png')
   ps('towns/foreground-click.ps1',pid,tag,str(440/im.width),str((y+12)/im.height))
   stop=monotonic()+4
   while not receipt.exists() and monotonic()<stop:sleep(.18)
   if receipt.exists():break
  sleep(.3)
 else:raise RuntimeError(f'No confirmed work-order selection at {j}')
 print('Opened and dismissed work order',j+1,flush=True)

