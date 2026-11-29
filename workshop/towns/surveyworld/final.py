from package import *
from io import BytesIO
from PIL import ImageOps,ImageStat
import base64,os,tempfile
from html.parser import HTMLParser
from html import escape
tag='SurveyRoadsB';logs=active.parents[2]/'CustomMapData/NazarickTests'
def result(k):
 f=logs/(tag+'_'+k+'.txt')
 return re.search(r'call Preload\( "(.*?)" \)',f.read_text())[1]
def encoded(im):
 b=BytesIO();im.convert('RGB').save(b,'JPEG',quality=90);return 'data:image/jpeg;base64,'+base64.b64encode(b.getvalue()).decode()
def guidebook(proof,deck):
 s=guide.read_text(encoding='utf8');se=json.loads((here/'settlements.json').read_text());jobs=json.loads((here/'workers.json').read_text())
 picture=here/'New World road chart.jpg';sheet=Image.open(picture)
 guidebase=Image.open(out/'war3mapPreview.tga')
 pat=r'(<img alt="Terrain of the playable Warcraft map, with north at the top" width="481" height="481" src=")[^"]+(")'
 s,num=re.subn(pat,lambda m:m[1]+encoded(guidebase)+m[2],s);assert num==1
 for ix,(_,x,y,*_) in enumerate(sites,1):
  key=f'(<a class="pin" href="#region-{ix}" [^>]+style=")left:[^"]+(">)'
  s,n=re.subn(key,lambda m:m[1]+f'left:{(x+30720)/614.4:.2f}%;top:{(30720-y)/614.4:.2f}%'+m[2],s);assert n==1
 parts=['<section id="road-survey"><h2>Roads of the New World</h2><p>Open <code>-worldmap</code> to unfold Golden Luke’s chart, then select a town mark to ping its location on the battlefield. Close folds the chart. Type <code>-roads</code> for the mapped place nearest Ainz. Use <code>-roads 1</code> through <code>-roads 26</code> for a named destination. The numbers on this road register apply to the roads command. The district board uses its own commission numbers.</p><p>The game starts before the conquest. The parchment depicts later borders. City quarters have room for Warcraft units to move, so the playable chart below expands the central frontier and compresses the outer countries. The Great Lake, the Tomb floors and the Sovereign Sanctum retain their campaign locations. The roads, coastlines, mountain terrain and water are built into the battlefield.</p>',
 '<figure><img alt="Terrain chart with numbered road destinations" style="max-width:100%;height:auto" src="'+encoded(sheet)+'"></figure>',
 '<h3>Three walks through the New World</h3><ul><li><b>Carne to E-Rantel.</b> Start among Carne’s outer grain strips. Follow the cart lane through the timber watchgate to the village common. Take the southwest road toward E-Rantel. Move inward through its three stone rings, then turn toward the guild or the cemetery.</li><li><b>The western peninsula.</b> Follow the western royal road out of Re-Estize to the wharves at Re-Robel. Continue south into the Roble approaches. The Great Wall cuts across the neck of the peninsula. Its guarded opening leads toward the roads connecting Loyts, Debone and Hoburns.</li><li><b>The imperial frontier.</b> Arwintar’s paved streets meet its copper-roofed gates. Beyond them the road leaves the farm belt and descends toward the Imperial Castrum and the Katze Plains. Border Lake stretches away to the southeast.</li></ul>',
 '<p>Enri’s farms and goblin watch draw on season three. E-Rantel’s guild and burial district follow season one, and the royal palace and lower wards draw on season two. Street plans for towns shown only as dots, their residents, and routes through the outer countries are map adaptations. <a href="https://www.primevideo.com/detail/0SXMCNRGCDNCB9FH8RE32ZBBFW">Season three episode guide</a> · <a href="https://overlord-anime.com/_season1/story.html?st=9">Season one story guide</a> · <a href="https://yenpress.com/titles/9780316397629-overlord-vol-5-light-novel">The Men of the Kingdom</a>.</p>','<details><summary>Road destinations and commands</summary><table><thead><tr><th>Command</th><th>Place</th><th>Field note</th></tr></thead><tbody>']
 for i_,n in enumerate(places,1):parts.append('<tr><td><code>-roads '+str(i_)+'</code></td><td>'+escape(n)+'</td><td>'+escape(notes[n])+'</td></tr>')
 parts.append('</tbody></table></details>')
 caps=[(0,'Carne’s timber approach'),(1,'Grain strips outside Carne'),(8,'The Re-Estize royal capital'),(7,'E-Rantel’s ring approach'),(2,'An imperial gate'),(3,'Re-Robel on the Fresh Water Sea'),(4,'The Imperial Castrum'),(13,'Roble’s border wall'),(16,'E-Asenal on the royal road'),(18,'The port town of Re-Robel'),(6,'Sea City'),(20,'The parchment in Warcraft III')]
 album=Image.new('RGB',(1200,6*277+65),'#243b36');d=ImageDraw.Draw(album);font=lambda n:ImageFont.truetype('C:/Windows/Fonts/georgia.ttf',n)
 d.text((17,12),'The New World in Warcraft III',font=font(32),fill='#f9e6bb')
 for i_,(k,cap) in enumerate(caps):
  f=root/'characters'/('SurveyViews' if k in json.loads((here/'SurveyViews.json').read_text()) else tag)/f'{k}_stand.png';im=Image.open(f).convert('RGB');ww,hh=im.size
  im=im.crop((ww*.075,hh*.135,ww*.925,hh*.735)) if k!=20 else im.crop((ww*.155,hh*.130,ww*.849,hh*.86))
  x=(i_%2)*600+8;y=i_//2*277+60;album.paste(ImageOps.fit(im,(583,232)),(x,y));d.text((x+1,y+238),cap,font=font(19),fill='#efe1be')
 album.save(here/'New World in Warcraft III.jpg',quality=91,optimize=True)
 from streetplans import plans
 parts.append('<details><summary>Six settlement ground plans</summary><img style="max-width:100%;height:auto" alt="Playable walls, fields and urban buildings" src="'+encoded(plans())+'"></details>')
 parts.append('<details><summary>Walk the new terrain in Warcraft III</summary><img style="max-width:100%;height:auto" alt="Twelve views from inside Warcraft III" src="'+encoded(album)+'"></details></section>')
 s=s.replace('<nav>','<nav><a href="#road-survey">World road chart</a>',1).replace('<section id="sanctum">',''.join(parts)+'<section id="sanctum">',1)
 cmd='<h2 id="commands">Command directory</h2>'
 s=s.replace(cmd,cmd+'<p><code>-worldmap</code> opens the parchment. <code>-roads</code> finds the mapped place closest to Ainz. Select any of the 26 marks or use <code>-roads N</code> to locate that destination. See the <a href="#road-survey">road register</a>.</p>')
 HTMLParser().feed(s);assert s.count('id="road-survey"')==1
 (here/'guide.html').write_text(s,encoding='utf8')
def check():
 proof=json.loads((here/'archive.json').read_text());assert proof['sha256']==sha(candidate)
 assert result('done')==str(proof['placements'])+'|0|3',result('done')
 assert result('overlay')==result('closed')=='1'
 for j,n in enumerate(places,1):assert result('road'+str(j))==f'{j}|{n}'
 jobs=json.loads((here/'workers.json').read_text())
 for j,*_ in jobs:
  raw,dx,dy=map(float,result('npc'+str(j)).split('|'));assert raw and math.hypot(dx,dy)>1,(j,dx,dy)
 deck=json.loads((here/(tag+'.json')).read_text());distances=[]
 for j,(n,x,y,ex,ey) in enumerate(deck['cases']):
  measured=tuple(map(float,result('walk'+str(j)).split('|')));distances.append(math.dist(measured,(ex,ey)));assert distances[-1]<65,(n,measured,(ex,ey))
 for j,shot in enumerate(deck['shots']):
  f=root/'characters'/('SurveyViews' if j in json.loads((here/'SurveyViews.json').read_text()) else tag)/f'{j}_stand.png';im=Image.open(f).convert('RGB');assert ImageStat.Stat(im.crop((210,100,650,335))).mean[1]>15,(j,shot)
 guidebook(proof,deck);proof.update(gate_walks=len(distances),largest_arrival_error=round(max(distances),1),workers=len(jobs),captured=len(deck['shots']),roads=len(places));(here/'native.json').write_text(json.dumps(proof));print(proof)
def replace(source,dest):
 with tempfile.NamedTemporaryFile(dir=dest.parent,delete=False) as t:p=Path(t.name)
 try:shutil.copyfile(source,p);assert sha(source)==sha(p);os.replace(p,dest)
 finally:p.unlink(missing_ok=True)
def install():
 wanted=json.loads((here/'native.json').read_text())['sha256']
 assert sha(active)==(here/'seed').read_text() and sha(guide)==(here/'guide.seed').read_text() and sha(candidate)==wanted
 for name in ('New World road chart.jpg','New World in Warcraft III.jpg'):replace(here/name,guide.parent/name)
 replace(here/'guide.html',guide);replace(candidate,active);assert sha(active)==wanted
 (here/'installed.sha256').write_text(wanted);(town/'installed.sha256').write_text(wanted)
if __name__=='__main__':install() if 'install' in sys.argv else check()

