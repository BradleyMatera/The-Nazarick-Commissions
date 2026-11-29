from pathlib import Path
import sys
import time
import subprocess
root=Path(__file__).resolve().parent.parent
sys.path.insert(0,str(root))
from courtlib import Image
from PIL import ImageChops,ImageStat
pid,tag=sys.argv[1:]
logs=Path(r'C:\Users\Player\OneDrive\Documents\Warcraft III\CustomMapData\NazarickTests')
ref=Image.open(root/'expedition/loading-ready.png').convert('RGB')
w,h=ref.size
cut=(int(w*.20),int(h*.84),int(w*.78),int(h*.94))
for idx in range(12):
 if (logs/(tag+'_boot.txt')).exists():break
 args=['powershell','-NoProfile','-ExecutionPolicy','Bypass','-File']
 subprocess.run(args+[str(root/'showtest.ps1'),pid],cwd=root,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
 try:
  im=Image.open(root/'court/finalengine.png').convert('RGB');im.thumbnail((440,280))
  score=max(ImageStat.Stat(ImageChops.difference(im.crop(cut),ref.crop(cut))).mean)
  if score<7:
   subprocess.run(args+[str(root/'continue3.ps1'),pid],cwd=root)
 except (FileNotFoundError,OSError):pass
 time.sleep(2)
print('Booted', (logs/(tag+'_boot.txt')).exists())
