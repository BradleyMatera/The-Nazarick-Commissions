from house_build import *
from PIL import ImageDraw,ImageFont
def contact(tag,selection,cols=5,pose='stand',step=1):
 folder=C/tag;ids={v['raw']:v['name'] for v in rows};names=list(selection);img=Image.new('RGB',(cols*190,math.ceil(len(names)/cols)*174),'#1d2330');dr=ImageDraw.Draw(img);font=ImageFont.truetype('C:/Windows/Fonts/segoeui.ttf',13)
 for j,raw in enumerate(names):
  x=j%cols*190;y=j//cols*174;p=folder/(str(j*2+(1 if step==2 else 0))+'_'+pose+'.png')
  if p.exists():
   im=Image.open(p).convert('RGB').crop((314,110,568,326));im.thumbnail((187,149));img.paste(im,(x+(190-im.width)//2,y))
  dr.text((x+6,y+148),ids[raw][:25],font=font,fill='#eed7ad')
 img.save(H/(tag+'-'+pose+'.jpg'),quality=92)
if __name__=='__main__':contact(sys.argv[1],sys.argv[2:] or ['N000']+list(PAT))

