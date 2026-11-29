"""Compare three actual frames of every cast, grouped by officer and folio."""
from film_frames import Image, ImageDraw, ImageOps, folder, font, samples, names
import time, sys
from film_coverage import source
def review(a,final=False):
    out=folder/('verified-motion' if final else 'motion-sheets');out.mkdir(exist_ok=True)
    path=out/f'{a:02}.jpg'
    if path.exists():return True
    roots=(source(a)/'takes',) if final else (folder/'takes',folder/'second/takes',folder/'full/takes')
    take=next((d for d in roots if (d/f'{a:02}-47-cast.webp').is_file()),None)
    if take is None:return False
    files=[take/f'{a:02}-{i:02}-cast.webp' for i in range(48)]
    if not all(p.exists() and p.stat().st_size for p in files):return False
    board=Image.new('RGB',(1056,748),'#1b2027');draw=ImageDraw.Draw(board)
    draw.text((3,2),names[a]+'  |  early, middle, late  |  Q, W, E, R in each row',font=font)
    for i,p in enumerate(files):
        x=i%4*264;y=22+(i//4)*60
        with Image.open(p) as im:
            for j,frame in enumerate(samples(im,[.13,.45,.86])):
                board.paste(ImageOps.contain(frame,(86,57)),(x+86*j,y))
    board.save(path,quality=89);return True
if __name__=='__main__':
    final=bool(sys.argv[1:])
    pending=set(range(1,45))
    while pending:
        for a in sorted(pending):
            if review(a,final):pending.remove(a)
        if pending:time.sleep(5)
