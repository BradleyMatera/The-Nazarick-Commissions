from life import *
from PIL import ImageOps,ImageFont
from io import BytesIO
from base64 import b64encode
def frame(tag,j):
 im=Image.open(root/'characters'/tag/(str(j)+'_stand.png')).convert('RGB')
 return im.crop((48,44,855,273))
def plate(tag):
 font=lambda n:ImageFont.truetype('C:/Windows/Fonts/georgiab.ttf',n)
 pic=Image.new('RGB',(1410,1420),'#1b2223');d=ImageDraw.Draw(pic);d.text((23,14),'The Great Lake and the Baharuth Empire',fill='#f2e9d0',font=font(34))
 for j in range(10):
  r=4+j//5;k=j%5;part=[0,1,2,4,5][k];x=22+693*(j//5);y=73+k*268
  pic.paste(ImageOps.fit(frame(tag,j),(672,224)),(x,y));d.text((x,y+229),tours[r][part][0],fill='#e2d7b7',font=font(19))
 pic.save(work/(tag+' atlas.jpg'),quality=91)
if __name__=='__main__':plate(sys.argv[1])
