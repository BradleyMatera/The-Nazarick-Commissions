from film_coverage import source,missing
import film_frames as frames
from PIL import Image,ImageDraw
from pathlib import Path
import sys
def run(first,last):
    folder=frames.folder
    def render(a):
        files=source(a)/'takes'
        if missing(a):raise RuntimeError(a)
        board=Image.new('RGB',(8*136,143),'#11151b')
        d=ImageDraw.Draw(board);d.text((4,1),str(a)+'  '+frames.names[a],font=frames.font)
        for j,(slot,frac) in enumerate([(-1,.45),(0,.20),(0,.70),(1,.49),(2,.43),(3,.58),(44,.50),(47,.56)]):
            path=files/(f'{a:02}-00-walk.webp' if slot<0 else f'{a:02}-{slot:02}-cast.webp')
            with Image.open(path) as im:board.paste(frames.closeup(frames.samples(im,[frac])[0]),(j*136,21))
        return board
    out=Image.new('RGB',(1088,(last-first+1)*143))
    for j,a in enumerate(range(first,last+1)):out.paste(render(a),(0,j*143))
    p=folder/f'handcheck-{first}-{last}.jpg';out.save(p,quality=90)
if __name__=='__main__':run(*map(int,sys.argv[1:3]))
