from config import *
from PIL import ImageOps
tag=sys.argv[1];deck=json.loads((here/(tag+'.json')).read_text())['shots'];n=len(deck)
sheet=Image.new('RGB',(1000,((n+3)//4)*170),'#243936');d=ImageDraw.Draw(sheet)
for j,(cap,*_) in enumerate(deck):
 f=root/'characters'/tag/f'{j}_stand.png'
 if not f.exists():continue
 im=Image.open(f).convert('RGB');w,h=im.size
 im=im.crop((w*.05,h*.12,w*.95,h*.75));x=j%4*250;y=j//4*170;sheet.paste(ImageOps.fit(im,(246,140)),(x,y));d.text((x+4,y+144),cap,fill='#efe3bd')
sheet.save(here/'view.jpg')

