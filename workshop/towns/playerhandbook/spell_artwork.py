"""Export Warcraft button mipmaps and prepare the six painted spell atlases."""
from release_paths import *
from common import Image,ImageDraw,np
from PIL import ImageEnhance,ImageOps,ImageFilter
from io import BytesIO
from struct import pack,unpack_from
from zipfile import ZipFile
import math

audit=work/'visual-audit'
artdir=audit/'paintings'
out=audit/'changed'
def put(name,data):
    p=out/name
    p.parent.mkdir(exist_ok=True,parents=True)
    p.write_bytes(data)
def read_blp(b):
    w,h=unpack_from('<II',b,12)
    offset=unpack_from('<I',b,28)[0]
    im=Image.frombytes('P',(w,h),b[offset:offset+w*h])
    pal=np.frombuffer(b[156:1180],np.uint8).reshape((256,4))[:,[2,1,0]].flatten().tolist()
    im.putpalette(pal)
    return im.convert('RGB')
def blp_mips(image):
    rgb=image.convert('RGB')
    thumb=rgb
    levels=[]
    while True:
        levels.append(thumb)
        if thumb.size==(1,1):break
        thumb=thumb.resize(tuple(max(1,v//2) for v in thumb.size),Image.Resampling.LANCZOS)
    # Give intermediate zoom levels a share of the palette, which reduces flicker in thin highlights.
    swatch=Image.new('RGB',(rgb.width+max(1,rgb.width//2),rgb.height))
    swatch.paste(rgb,(0,0));y=0
    for lv in levels[1:]:
        swatch.paste(lv,(rgb.width,y));y+=lv.height
    pal=swatch.quantize(colors=256,dither=Image.Dither.NONE)
    p=(pal.getpalette()+[0]*768)[:768]
    table=bytes(v for n in range(0,768,3) for v in (p[n+2],p[n+1],p[n],255))
    m=[level.quantize(palette=pal,dither=Image.Dither.NONE).tobytes() for level in levels]
    offsets=[];off=1180
    for lv in m:offsets.append(off);off+=len(lv)
    def arr(xs):return pack('<16I',*(xs+[0]*(16-len(xs))))
    return b'BLP1'+pack('<6I',1,0,*rgb.size,5,1)+arr(offsets)+arr([len(lv) for lv in m])+table+b''.join(m)
def pieces(filename):
    with Image.open(artdir/filename) as im:
        w,h=im.size
        for r in range(4):
            for c in range(4):
                # Keep the painted subject inside its own cell including any irregular paint at the seams.
                cell=im.crop((round(w*c/4)+3,round(h*r/4)+3,round(w*(c+1)/4)-3,round(h*(r+1)/4)-3))
                edge=cell.resize((124,124),Image.Resampling.LANCZOS).filter(ImageFilter.UnsharpMask(1,65,3))
                button=Image.new('RGB',(128,128),'#161518')
                button.paste(edge,(2,2))
                draw=ImageDraw.Draw(button);draw.line([(1,125),(1,1),(126,1)],fill='#7c7268');draw.line([(126,2),(126,126),(2,126)],fill='#332e2b')
                yield button
def build_buttons(z):
    groups=[list(pieces(f)) for f in ['court-a.png','court-b.png','court-c.png','grimoire-a.png','grimoire-b.png','grimoire-c.png']]
    items={f'BTNArt{i:02d}':im for i,im in enumerate(sum(groups[:3],[]))}
    grimoire=sum(groups[3:],[])
    for i,im in enumerate(grimoire[:40]):items['BTNAz'+str(i//4)+str(i%4)]=im
    for i,im in enumerate(grimoire[40:]):items['BTNArt'+str(48+i)]=im
    n=0
    for name in z.namelist():
        if not name.startswith('ReplaceableTextures/CommandButtons/') or not name.endswith('.blp'):continue
        stem=Path(name).stem
        img=items.get(stem)
        if img is None:img=read_blp(z.read(name))
        put(name,blp_mips(img))
        path='ReplaceableTextures/CommandButtonsDisabled/DIS'+stem+'.blp'
        assert path in z.namelist()
        gray=ImageOps.grayscale(img)
        dim=ImageOps.colorize(gray,'#090b10','#727984')
        put(path,blp_mips(dim));n+=1
    assert set(items)<=set(Path(n).stem for n in z.namelist()),set(items)-set(z.namelist())
    print(n,'enabled/disabled button pairs;',len(items),'painted buttons')

