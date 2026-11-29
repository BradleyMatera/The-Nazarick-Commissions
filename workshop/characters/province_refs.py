from province_cast import *
from urllib.request import urlopen
from concurrent.futures import ThreadPoolExecutor
refs=P/'reference';refs.mkdir(exist_ok=True)
pairs=list(zip(['NZ15','NZ16','tU20','tU16','tU10','tU17','tU18','NZ18','NZ19','tU12','NZ24','tU09'],['15','16','17','18','19','20','21a','22','23','24','25','26']))
def one(pair):
 raw,n=pair;f=refs/(raw+'.png')
 if not f.exists():
  try:f.write_bytes(urlopen('https://overlord-anime.com/_season2/assets/character/'+n+'.png',timeout=12).read())
  except Exception:return
 im=Image.open(f).convert('RGBA');im=im.crop(im.getbbox());im.thumbnail((147,194));return im
sheet=Image.new('RGB',(6*152,2*223),'#777d86');d=ImageDraw.Draw(sheet)
with ThreadPoolExecutor(4) as exe:
 for j,(pair,im) in enumerate(zip(pairs,exe.map(one,pairs))):
  if im:x=j%6*152;y=j//6*223;sheet.paste(im,(x+(152-im.width)//2,y),im);d.text((x+4,y+196),name(pair[0])[:21],fill='white')
sheet.save(refs/'board.jpg',quality=90)

