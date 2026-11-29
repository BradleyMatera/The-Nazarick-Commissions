from realm import *
from geography import blp
from PIL import ImageOps
import io
def maps():
    layout=json.loads((work/'layout.json').read_text())['wards']
    tex=Image.open(Path.home()/'Downloads/dik8iw6-2e81c264-cf30-4f0b-adb5-1bce6e6ac037.png').convert('RGB')
    tex=tex.crop(tuple(round(v*(tex.width/3775 if j%2==0 else tex.height/2670)) for j,v in enumerate((170,459,3600,2500)))).resize((2048,1024),Image.Resampling.LANCZOS)
    d=ImageDraw.Draw(tex)
    for x,y in extra:
        u=(x-170)*2048/3430;v=(y-459)*1024/2041
        d.polygon([(u,v-6),(u+5,v),(u,v+6),(u-5,v)],fill='#663b2b',outline='#f7dfa4',width=2)
    for j in range(2):
        for k in range(2):
            (art/f'WorldParchment{j}{k}.blp').write_bytes(blp(tex.crop((1024*k,512*j,1024*(k+1),512*(j+1)))))
    h=opened(active)
    try:extractone(h,'war3mapPreview.tga',src/'preview.tga')
    finally:cl(h)
    terrain=Image.open(src/'preview.tga').convert('RGB');d=ImageDraw.Draw(terrain);sz=terrain.width
    def world(p,size):return ((p[0]+30720)*size/61440,(30720-p[1])*size/61440)
    x,y=world(layout[25]['center'],sz);d.ellipse((x-6,y-5,x+6,y+5),fill='#b7ae83',outline='#97a28c')
    for wn in layout:
        x,y=world(wn['stops'][0],sz)
        d.rectangle((x-1,y-1,x+1,y+1),fill='#684635',outline='#ecdaa5',width=1)
    (out/'war3mapMap.blp').write_bytes(blp(terrain.resize((256,256),Image.Resampling.LANCZOS)))
    for dest in [out/'war3mapPreview.tga',out/'war3mapImported/war3mapPreview.tga']:
        dest.parent.mkdir(exist_ok=True);terrain.save(dest)
    sheet=Image.new('RGB',(1900,1320),'#f1ead7'); sheet.paste(terrain.resize((1180,1180),Image.Resampling.BICUBIC),(32,96));d=ImageDraw.Draw(sheet)
    font=lambda size,bold=False:ImageFont.truetype('C:/Windows/Fonts/'+('georgiab' if bold else 'georgia')+'.ttf',size)
    d.text((32,20),'The town charters of the New World',font=font(44,True),fill='#38453c')
    d.text((1238,42),'Gate register',font=font(28,True),fill='#724535')
    d.text((1240,81),'Numbers correspond to -borough and -envoy.',font=font(20),fill='#464c3c')
    points=[]
    for i,wn in enumerate(layout,1):
        x,y=world(wn['stops'][0],1180);x+=32;y+=96
        candidates=[(x,y)]+[(x+r*math.cos(a*math.pi/8),y+r*math.sin(a*math.pi/8)) for r in (21,35,50,65,82) for a in range(16)]
        X,Y=next((p for p in candidates if 45<p[0]<1200 and 109<p[1]<1262 and all(math.dist(p,old)>=28 for old in points)),(x,y))
        points.append((X,Y));d.line((x,y,X,Y),fill='#382e24',width=2);d.ellipse((X-13,Y-13,X+13,Y+13),fill='#6e4434' if i<27 else '#35564f',outline='#fff0c2',width=2);d.text((X,Y),str(i),font=font(13,True),anchor='mm',fill='#fff2d1')
        xx=1240+((i-1)//25)*320;yy=131+((i-1)%25)*44
        d.text((xx,yy),f'{i:02}',font=font(16,True),fill='#865643')
        name=regions[i-1][0];name={'Karsanas City State Alliance':'Karsanas Alliance','Land of the Equestrian King':'Equestrian King'}.get(name,name)
        d.text((xx+39,yy-2),name,font=font(18),fill='#344039')
    d.text((32,1282),'Playable gate positions. Outer settlements are interpretations of Golden Luke’s parchment.',font=font(18),fill='#444e40')
    sheet.save(work/'Town charters.jpg',quality=93,optimize=True)
if __name__=='__main__':maps()
