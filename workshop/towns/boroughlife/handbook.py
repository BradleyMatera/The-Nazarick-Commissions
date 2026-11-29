from realm import *
from html import escape
from html.parser import HTMLParser
from PIL import ImageOps
from io import BytesIO
import base64
def uri(im):
    b=BytesIO();im.convert('RGB').save(b,'JPEG',quality=88,optimize=True)
    return 'data:image/jpeg;base64,'+base64.b64encode(b.getvalue()).decode()
def handbook():
    s=guide.read_text(encoding='utf8')
    s=s.replace('Select any of the 26 marks','Select any of the 50 marks').replace('through <code>-roads 26</code>','through <code>-roads 50</code>')
    album=Image.new('RGB',(1440,84+4*286),'#223a35');draw=ImageDraw.Draw(album)
    title=ImageFont.truetype('C:/Windows/Fonts/georgiab.ttf',34);font=ImageFont.truetype('C:/Windows/Fonts/georgia.ttf',17)
    draw.text((18,18),'At the gates of the New World',font=title,fill='#faeac7')
    shots=[(4,'Carne'),(18,'Feo Raizo'),(25,'Crescent Lake'),(26,'Sea City'),(29,'Karsanas'),(30,'The Equestrian King'),(32,'The Minotaur Nation'),(37,'Dark Dwarf Country'),(41,'Zerns'),(45,'Dolor Desert'),(102,'Great Lake · fish breeder’s welcome'),(103,'Great Lake · households under levy')]
    for i,(num,title_) in enumerate(shots):
        f=root/'characters'/'WardCircuitB'/f'{num}_stand.png'
        if not f.is_file() and num<=50:f=root/'characters'/'WardCircuitA'/f'{num}_stand.png'
        im=Image.open(f).convert('RGB');size=im.size;im=im.crop(tuple(int(a*size[j%2]) for j,a in enumerate((.12,.14,.87,.70))))
        x=12+i%3*475;y=76+i//3*286;album.paste(ImageOps.fit(im,(463,245)),(x,y));draw.text((x,y+252),title_,font=font,fill='#f7e7bd')
    album.save(work/'Towns in play.jpg',quality=91,optimize=True)
    parts=['<section id="town-charters"><h2>At the town gates</h2><p>Open <code>-envoys</code> and choose a town, an officer, and <b>Aid</b> or <b>Levy</b>. Selecting one of the three local residents opens that town’s charter directly. <code>-borough N</code> pings the gate and reports its street, watch, stores and standing with Nazarick. <code>-assignments</code> lists posted officers. <code>-recall OFFICER</code> brings one back to Ainz.</p>',
    '<p>Try the two royal ports while Ainz stays at home. Send <code>-envoy 7 8 aid</code> to Re-Robel and <code>-envoy 2 9 levy</code> to Re-Uroval. After a full collection round, read <code>-borough 8</code> to see the warning from across the kingdom. Recall the collecting officer with <code>-recall 2</code>. A subsequent relief round can quiet the watch.</p>',
    '<h3>Watch a working day</h3><p>From five in the morning, the watch musters outside while producers and traders begin their rounds. At eleven the three spread through the market and farm. At sixteen deliveries go into the stores. At twenty the watch returns to the gate and households turn in. Click a resident to read about the local watch and stores. Production ranges from pasture, fish pens and orchards to root terraces and fungus vaults.</p>',
    '<h3>Read the gate</h3><p>The semaphore on the gate’s outer shoulder shows its state. Raised high means a welcome. Level means papers are being checked. A lowered arm means the households have withdrawn. Straight down marks a levy. A moving warning arm means word of a neighboring levy has arrived. In ordinary conditions the arm sits slightly raised.</p>',
    '<p>A town can have one posted officer. Other officers can work in other towns of the same kingdom. Each 40-second round of aid adds one store and improves relations. A levy consumes one available store, yields 18 gold and costs trust. The first levy round also alerts the realm for 90 seconds. Evening production replenishes peaceful towns up to eight stores. A familiar face can earn a different reception after several relief visits.</p>',
    '<p><code>-send</code> still assigns a district commission. Its news travels through affiliated wards. Direct town charters take local precedence. Independent realms such as Karsanas and the land of the Equestrian King answer their own charters. To visit Sea City on foot, take Ainz to the Dragon Kingdom’s Scale Gate and use <code>-ferry</code>. The Outer Pier offers the return crossing.</p>',
    '<details><summary>Map of all fifty town gates</summary><img alt="Numbered gate positions on the playable terrain" style="max-width:100%;height:auto" src="'+uri(Image.open(work/'Town charters.jpg'))+'"></details>',
    '<details><summary>Town register with gates, streets, farms and residents</summary><table><thead><tr><th>No.</th><th>Town and gate</th><th>Street</th><th>Local production</th><th>Residents</th></tr></thead><tbody>']
    for n,row in enumerate(regions,1):
        town,_,_,gate,street,food,jobs=row
        path=root/'characters/WardCircuitB'/f'{n}_stand.png'
        view=Image.open(path).convert('RGB');width,height=view.size
        view=view.crop((int(width*.115),int(height*.133),int(width*.884),int(height*.724)))
        view.thumbnail((615,390),Image.Resampling.LANCZOS)
        photo='<details><summary>In-game view</summary><img loading="lazy" alt="'+escape(town+' street and working quarter',quote=True)+'" width="'+str(view.width)+'" style="max-width:100%;height:auto" src="'+uri(view)+'"></details>'
        parts.append('<tr><td>'+str(n)+'</td><td><b>'+escape(town)+'</b><br>'+escape(gate)+photo+'</td><td>'+escape(street)+'</td><td>'+escape(food)+'</td><td>'+escape(jobs.replace(';',', '))+'</td></tr>')
    parts+=['</tbody></table></details>','<details><summary>Views from inside Warcraft III</summary><img alt="Twelve town and gate views from in-game tests" style="max-width:100%;height:auto" src="'+uri(album)+'"></details>',
    '<p>The lizardmen’s fish breeding and their relationship with Cocytus draw on season two. The guilds, village watch and frontier markets extend the early-season setting. Several outer countries have only a label on Golden Luke’s parchment. Their ward plans, gate names, trades and diplomatic responses are original to this scenario. <a href="https://overlord-anime.com/_season2/character/">Official season two character guide</a>.</p></section>']
    s=s.replace('<nav>','<nav><a href="#town-charters">Town charters</a>',1).replace('<section id="road-survey">',''.join(parts)+'<section id="road-survey">',1)
    pos='<h2 id="commands">Command directory</h2>'
    assert s.count(pos)==1;s=s.replace(pos,pos+'<p><code>-envoys</code> opens the town board. <code>-envoy OFFICER TOWN aid</code> and <code>-envoy OFFICER TOWN levy</code> issue direct postings. <code>-borough N</code> reads the local watch. <code>-ferry</code> carries Ainz between the Dragon Kingdom gate and Sea City. See the <a href="#town-charters">town register</a>.</p>',1)
    HTMLParser().feed(s);assert s.count('id="town-charters"')==1
    (work/'guide.html').write_text(s,encoding='utf8')

