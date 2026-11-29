"""Place the actual in-game button next to every skill title in the offline guide."""
import base64,io,json,math
from pathlib import Path
def attach(s):
    from bs4 import BeautifulSoup
    bundle=Path(__file__).parent/'spell-library'
    data=json.loads((bundle/'slots.json').read_text(encoding='utf8'))
    img=(bundle/'command-card.webp').read_bytes()
    style=s.new_tag('style')
    style.string=('.spell h5{display:flex;align-items:center;gap:.45em;flex-wrap:wrap}.spell-icon{width:42px;height:42px;display:inline-block;flex:0 0 42px;'
        +'background-image:url(data:image/webp;base64,'+base64.b64encode(img).decode()+');'
        +f'background-size:{data["cols"]*100}% {data["rows"]*100}%;background-repeat:no-repeat;border-radius:2px'+'}')
    s.head.append(style)
    for card in s.select('article.spell'):
        _,off,pg,k=card['id'].split('-')
        key=f'{off}-{int(pg)-1}-{k}';tile,name=data['slots'][key]
        assert card['data-entry']==name,(card['id'],name)
        icon=s.new_tag('span')
        icon['class']='spell-icon';icon['aria-hidden']='true'
        icon['style']=f'background-position:{100*(tile%data["cols"])/(data["cols"]-1):.5f}% {100*(tile//data["cols"])/(data["rows"]-1):.5f}%'
        card.h5.insert(0,icon)
    examples=[
        ('folio-0-11-0','Fireball','Find the orange ember with the long tail. Press Q, then click the ground at the target’s feet.'),
        ('folio-0-11-1','Hell Flame','Look for the dark figure wrapped in violet flame. Press W and click the enemy itself. Wait for all three hits.'),
        ('folio-4-1-1','Glacial Advance','Look for the ice-blue forward rush. With Cocytus selected, press W and click open ground. The effect appears where he lands.'),
        ('folio-4-2-0','Hoarfrost Lance','Open Cocytus’s Frost set. The icy spear is a different button. Press Q and pick an enemy.')]
    section=BeautifulSoup('<section class="reader-lesson" id="read-spell-icons"><h2>Find your spell by its picture</h2><p>The little square next to each skill name is the picture on your game buttons. Click a picture below to read the full skill. In Warcraft, point to the square and wait for its name before you cast.</p><ul></ul></section>','html.parser').section
    for key,label,tip in examples:
        card=s.find(id=key);assert card['data-entry']==label
        li=s.new_tag('li');link=s.new_tag('a',href='#'+key)
        link.append(BeautifulSoup(str(card.h5.select_one('.spell-icon')),'html.parser').span)
        link.append(' '+label);li.append(link);li.append(' — '+tip);section.ul.append(li)
    s.select_one('#magic .lead').insert_after(section)
    style.string=str(style.string)+'#read-spell-icons ul{list-style:none;padding:0}#read-spell-icons li{margin:.8em 0}#read-spell-icons .spell-icon{vertical-align:middle;margin-right:.25em}'

def generate():
    from spell_artwork import audit,out,work,read_blp,parse,Image,dist,ZipFile
    from books import fun,nums
    import re
    a=parse((out/'war3map.w3a').read_bytes(),True)
    rows={r[1]:{f[0]:f[4] for f in r[2]} for r in a[1]}
    paths={};tiles=[];slots={}
    for officer in range(45):
        ids=nums if officer==0 else {int(k):v for k,v in re.findall(r"call SaveInteger\(udg_NzLedger,'[^']+',(\d+),'([^']+)'\)",fun('CourtLoad'+str(officer)))}
        for loc,raw in ids.items():
            spell=rows[raw];path=spell['aart'].replace('\\','/')
            if path not in paths:
                tex=read_blp((out/path).read_bytes()).resize((64,64),Image.Resampling.LANCZOS)
                paths[path]=len(tiles);tiles.append(tex)
            slots[f'{officer}-{loc//4}-{loc%4}']=[paths[path],spell['anam']]
    cols=20;nrows=math.ceil(len(tiles)/cols)
    sprite=Image.new('RGB',(64*cols,64*nrows),'#141418')
    for i,glyph in enumerate(tiles):sprite.paste(glyph,((i%cols)*64,(i//cols)*64))
    folder=work/'spell-library';folder.mkdir(exist_ok=True)
    sprite.save(folder/'command-card.webp',quality=90,method=6)
    (folder/'slots.json').write_text(json.dumps({'cols':cols,'rows':nrows,'slots':slots},ensure_ascii=False),encoding='utf8')
    print(len(slots),'skill pages and',len(tiles),'distinct icons')
if __name__=='__main__': generate()

