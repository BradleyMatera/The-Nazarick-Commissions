"""Make an ordered visual index and a motion study from live Warcraft frames."""
from spell_artwork import *
from PIL import ImageDraw,ImageFont,ImageOps
import sys
folder=work/'officer-film';take=folder/'takes';index=json.loads((folder/'index.json').read_text())
from books import fun
names=re.findall(r'return "([^"]+)"',fun('NzName'))
font=ImageFont.truetype('C:/Windows/Fonts/segoeui.ttf',14)
def inspect(a,first=0,count=48):
    from collections import Counter
    width=230;height=143;cols=6 if count>12 else 4
    out=Image.new('RGB',(width*cols,(36+height)*((count+cols-1)//cols)+32),'#17191c');d=ImageDraw.Draw(out)
    d.text((9,7),f'{a:02}   {names[a]}     |     Spell slots {first+1} to {first+count}',font=font)
    for j in range(count):
        n=j+first;k=f'{a:02}-{n:02}';x=(j%cols)*width;y=32+j//cols*(height+36);raw,name,mode,friend=index[k]
        f=take/(k+'-cast.webp')
        if f.exists():
            with Image.open(f) as im:
                im.seek(min(im.n_frames-1,max(1,im.n_frames//3)));out.paste(ImageOps.fit(im.convert('RGB'),(width-2,height)),(x,y))
        d.text((x+2,y+height),f'{n+1}. {name[:32]}',font=font,fill='#f5d699' if f.exists() else '#ff706c')
    p=folder/f'board-{a:02}-{first:02}.jpg';out.save(p,quality=88);return p
def movement(a):
    files=[take/f'{a:02}-00-walk.webp']+ [take/f'{a:02}-{n:02}-cast.webp' for n in (0,1,2,3,24,25,26,27,4,13,32)]
    out=Image.new('RGB',(810,((len(files)+2)//3)*174),'#151619');d=ImageDraw.Draw(out)
    for j,f in enumerate(files):
        if not f.exists():continue
        with Image.open(f) as im:
            x=j%3*270;y=j//3*174
            for k,frac in enumerate((.10,.47,.83)):
                im.seek(min(im.n_frames-1,int(im.n_frames*frac)))
                w,h=im.size
                crop=im.crop((w*.10,h*.08,w*.78,h*.98))
                out.paste(ImageOps.fit(crop,(89,143)),(x+k*90,y))
            label='Walking' if 'walk' in f.name else index[f.stem[:5]][1]
            d.text((x+2,y+145),label[:34],font=font)
    out.save(folder/f'motion-{a:02}.jpg',quality=87)
if __name__=='__main__':
    for a in map(int,sys.argv[1:]):inspect(a);movement(a)
