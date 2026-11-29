"""Render motion strips from real samples, centered on the selected unit."""
from film_review import *
from PIL import Image,ImageDraw,ImageOps
import numpy as np
def samples(im, fractions):
    n=im.n_frames
    frames=[]
    for f in fractions:
        im.seek(min(n-1,int(f*n)))
        frames.append(im.convert('RGB'))
    return frames
def closeup(view):
    arr=np.asarray(view);r,g,b=(arr[:,:,i].astype(int) for i in range(3))
    y,x=np.nonzero((g>169)&(g>r*2.1)&(g>b*2.8)&(r<83))
    if len(x)>14:
        cx=(np.quantile(x,.14)+np.quantile(x,.86))*.5
        cy=np.quantile(y,.88)
        width=np.clip((np.quantile(x,.94)-np.quantile(x,.06))*2.0,75,view.width*.52)
    else:
        cx=view.width*.35;cy=view.height*.74;width=view.width*.5
    return ImageOps.fit(view.crop((round(cx-width*.66),round(cy-width*1.02),round(cx+width*.66),round(cy+width*.10))),(136,116))
def batch(first,last):
    board=Image.new('RGB',(12*105,(last-first+1)*(4*73+22)),'#11151b')
    d=ImageDraw.Draw(board)
    arms=Image.new('RGB',(8*136,(last-first+1)*143),'#11151b');aD=ImageDraw.Draw(arms)
    for a in range(first,last+1):
        y=(a-first)*(4*73+22);d.text((3,y+1),f'{a:02}   {names[a]}     |     Q W E R, left to right in folio order',font=font)
        for n in range(48):
            key=f'{a:02}-{n:02}'
            file=take/(key+'-cast.webp')
            if file.is_file():
                with Image.open(file) as im:
                    frame=samples(im,[.39])[0];board.paste(ImageOps.fit(frame,(103,71)),(n%12*105,y+22+n//12*73))
            else:d.text((n%12*105,y+22+n//12*73),'No capture',fill='red')
        offset=(a-first)*143
        aD.text((5,offset),names[a]+'   |   walk, turn, first action, impact, second action, recovery, last folio',font=font)
        for col,(n,f) in enumerate([(-1,.12),(-1,.75),(0,.18),(0,.65),(1,.32),(2,.72),(44,.50),(47,.4)]):
            file=take/(f'{a:02}-00-walk.webp' if n<0 else f'{a:02}-{n:02}-cast.webp')
            if file.exists():
                with Image.open(file) as im:arms.paste(closeup(samples(im,[f])[0]),(136*col,offset+22))
    p=folder/f'sweep-{first:02}-{last:02}.jpg';board.save(p,quality=88)
    arms.save(folder/f'grips-{first:02}-{last:02}.jpg',quality=91)
if __name__=='__main__':batch(*map(int,sys.argv[1:3]))
