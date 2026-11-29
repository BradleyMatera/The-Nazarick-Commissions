from pathlib import Path
import sys
base=Path(__file__).resolve().parents[2]/"characters"
sys.path.insert(0,str(base.parent/'localpy'))
from PIL import Image,ImageStat,ImageChops
im=Image.open(base.parent/'towns/boroughlife/live.png').convert('RGB')
play=Image.open(base/'ProvincialFinalCast/0_stand.png').convert('RGB')
def diff(a,b,box):return max(ImageStat.Stat(ImageChops.difference(a.crop(box),b.crop(box))).mean)
size=play.size
if diff(im.resize(size),play,(126,17,192,31))<8 and diff(im.resize(size),play,(663,55,718,71))<12:print('in-game')
else:
 ref=Image.open(base.parent/'expedition/loading-ready.png').convert('RGB');w,h=ref.size
 print('ready' if diff(im.resize((w,h)),ref,(int(w*.2),int(h*.84),int(w*.78),int(h*.94)))<7 else 'loading')

