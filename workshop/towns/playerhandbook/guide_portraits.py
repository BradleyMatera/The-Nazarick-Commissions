from pathlib import Path
import json
def generate():
    from spell_artwork import read_blp,Image,out,work,audit,root
    import math
    portraits={}
    db=json.loads((audit/'inventory.json').read_text(encoding='utf8'))['characters']
    roster=json.loads((root/'characters/sanctum/catalog.json').read_text(encoding='utf8'))
    tiles=[];paths={}
    for entry in roster:
        raw=entry['raw'];name=entry['name'];p=db.get(raw,{}).get('icon','').replace('\\','/')
        if not p or p=='(inherited)' or not (out/p).is_file():continue
        if p not in paths:
            paths[p]=len(tiles);tiles.append(read_blp(((audit/'finaldelta'/p) if (audit/'finaldelta'/p).is_file() else (out/p)).read_bytes()).resize((96,96),Image.Resampling.LANCZOS))
        portraits[name.casefold()]=paths[p]
    cols=12;rows=math.ceil(len(tiles)/cols)
    image=Image.new('RGB',(96*cols,96*rows),'#101115')
    for i,im in enumerate(tiles):image.paste(im,(i%cols*96,i//cols*96))
    folder=work/'spell-library'
    image.save(folder/'faces.webp',quality=92,method=6)
    (folder/'faces.json').write_text(json.dumps({'cols':cols,'rows':rows,'portraits':portraits},ensure_ascii=False),encoding='utf8')
    print(len(portraits),'register names represented by',len(tiles),'actual map portraits')
def attach(s):
    import base64
    d=Path(__file__).parent/'spell-library'
    data=json.loads((d/'faces.json').read_text(encoding='utf8'));cols=data['cols'];rows=data['rows']
    style=s.new_tag('style');style.string=('.unit-button-portrait{display:flex;align-items:center;gap:1em;margin:.85em 0 1.2em}.unit-button-portrait span{width:64px;height:64px;flex:none;border:1px solid #574f43;background-image:url(data:image/webp;base64,'+base64.b64encode((d/'faces.webp').read_bytes()).decode()+f');background-size:{100*cols}% {100*rows}%;background-repeat:no-repeat}}');s.head.append(style)
    for page in s.select('.character-page'):
        name=page.h1.get_text(' ',strip=True);idx=data['portraits'].get(name.casefold())
        if idx is None:continue
        fig=s.new_tag('figure',attrs={'class':'unit-button-portrait'})
        img=s.new_tag('span',attrs={'role':'img','aria-label':'Warcraft command portrait for '+name})
        img['style']=f'background-position:{100*(idx%cols)/(cols-1):.5f}% {100*(idx//cols)/(rows-1):.5f}%'
        fig.append(img);caption=s.new_tag('figcaption');caption.string='Look for this portrait when choosing '+name+' in Warcraft.';fig.append(caption);page.h1.insert_after(fig)
if __name__=='__main__':generate()

