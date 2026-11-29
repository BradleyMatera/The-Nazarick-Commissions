from source import *
from urllib.request import urlopen
from urllib.parse import urljoin
from concurrent.futures import ThreadPoolExecutor
from PIL import Image,ImageDraw,ImageOps
ar=work/'stills';ar.mkdir(exist_ok=True)
pairs=[(1,3),(1,6),(1,9),(1,13),(2,2),(2,5),(2,7),(2,13),(3,4),(3,8),(3,9),(3,12)]
def pull(arg):
    s,e=arg;host='https://overlord-anime.com/_season'+str(min(s,2))+'/'
    if s==1:
        data=urlopen(host+f'assets/outline/{e}.js',timeout=15).read().decode('utf8')
        dom=BS(data,'lxml');imgs=dom.select('.sceneImage img') or dom.select('#imageMain img')
        paths=[urljoin(host,x['src']) for x in imgs];link=host+f'story.html?st={e}'
    else:
        which=e+14*(s==3);link=host+f'story/?ep={which}';paths=[host+f'assets/story/{which}_{i}.jpg' for i in range(1,7)]
    assert len(paths)>=3,(s,e,paths)
    for i in (0,2,4):
        path=ar/f'{s}-{e}-{i+1}.jpg'
        if not path.exists():path.write_bytes(urlopen(paths[i],timeout=20).read())
        Image.open(path).verify()
    return [link,paths]
if __name__=='__main__':
 with ThreadPoolExecutor(5) as pool:refs=list(pool.map(pull,pairs))
 (ar/'refs.json').write_text(json.dumps(refs))
 sheet=Image.new('RGB',(3*172,12*105),'#263830');d=ImageDraw.Draw(sheet)
 for n,(s,e) in enumerate(pairs):
    for j,k in enumerate((1,3,5)):
        im=Image.open(ar/f'{s}-{e}-{k}.jpg').convert('RGB');sheet.paste(ImageOps.fit(im,(168,82)),(j*172,n*105));d.text((j*172+3,n*105+82),f'S{s} E{e}  / {k}')
 sheet.save(ar/'proof.jpg',quality=88)

