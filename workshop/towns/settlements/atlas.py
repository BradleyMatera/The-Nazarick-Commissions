from plan import *
from PIL import ImageFont,ImageOps
from base64 import b64encode
from html.parser import HTMLParser
import io
from watch import tours
from streets import visits
from html import escape
import re
shots=root/'characters/ThreeCitiesLedger'
districts=[
 ('Carne Village','The well, the fields and the goblin watch','The paths out of the common lead to barley plots, the mill and the herb house. Look for the watch on the stockade side of the village. Enri’s people come out for familiar visitors. The goblins drill when Cocytus arrives, while the herb gatherers take cover from Shalltear.','-send 10 1 aid','Lupusregina returns to Carne. Finish the aid commission, then bring Ainz to the office. The herb counter restores a quarter of maximum health to nearby units you own.',[(0,'Village common'),(1,'Harvest lanes'),(2,'Goblin watch')]),
 ('E-Rantel','The guild, the potion trade and the burial road','Read the three rings as a fortified trading city. Follow the burial road northwest to the chapel and rows of graves, or take the eastern road to the apothecaries. The guild knows Narberal as Nabe. Its runner brings her graveyard notices. Demiurge’s arrival sends the same runner back behind the watch.','-send 11 2 aid','Send Narberal to work with the guild. After successful aid, its counter restores 30% of maximum mana to nearby units you own.',[(4,'Adventurers’ Guild'),(5,'Burial road'),(6,'Apothecaries')]),
 ('Re-Estize royal capital','The palace above the lower wards','The palace sits on the raised northern approach. Blue Rose has a separate quarter, and the relief cloister and canal depots occupy the lower streets. Climb’s escort receives Sebas and takes the request for help to Blue Rose. Demiurge instead draws a cordon, and the lower ward moves civilians toward shelter.','-send 7 7 aid','Send Sebas to the capital. Successful aid opens the relief office, which gives Ainz 48 seconds of vision over the canal district.',[(8,'Royal residence'),(9,'Blue Rose quarter'),(10,'Canal depots')])]
def frame(n):
 source=shots.parent/'ThreeCitiesRoster' if n in (0,2) else shots
 im=Image.open(source/f'{n}_stand.png').convert('RGB')
 if n==8:return im.crop((100,51,760,291))
 return im.crop((61,62,850,350))
def embed(im):
 f=io.BytesIO();im.save(f,format='JPEG',quality=89,optimize=True)
 return 'data:image/jpeg;base64,'+b64encode(f.getvalue()).decode()
def make(source=None):
 source=source or guide
 g=source.read_text(encoding='utf8');assert 'id="three-towns"' not in g
 if source==guide:(work/'guide.seed').write_text(digest(guide))
 else:assert digest(source)==(work/'guide.seed').read_text()
 fnt=lambda name,n:ImageFont.truetype('C:/Windows/Fonts/'+name+'.ttf',n)
 plate=Image.new('RGB',(1500,912),'#191d1e');d=ImageDraw.Draw(plate)
 d.text((30,16),'The settlements of Re-Estize',font=fnt('georgiab',39),fill='#faf2d9')
 d.text((31,70),'CARNE VILLAGE   /   E-RANTEL   /   THE ROYAL CAPITAL',font=fnt('segoeui',17),fill='#cfb680')
 body=['<section id="three-towns"><h2>Three settlements of Re-Estize</h2><p>These district walks use the setting of seasons 1–3. The commission routes, street plans and public services are original gameplay adaptations. All nine street views below were photographed in Warcraft III.</p>']
 for i,(name,title,description,cmd,example,pictures) in enumerate(districts):
  y=115+i*262
  d.text((30,y),name,font=fnt('georgiab',24),fill='#f8e6bc')
  line=Image.new('RGB',(1080,174),'#28251f');l=ImageDraw.Draw(line)
  for j,(n,sub) in enumerate(pictures):
   x=30+485*j
   shot=frame(n)
   plate.paste(ImageOps.fit(shot,(478,164)),(x,y+40))
   d.text((x,y+211),sub,font=fnt('segoeui',18),fill='#eee1c9')
   line.paste(ImageOps.fit(shot,(358,138)),(j*360,0))
   l.text((j*360+9,144),sub,font=fnt('segoeui',17),fill='#fff1cf')
  zone=[1,2,7][i]
  description+=[' Apple crofts and grain strips mark the change from town to open farmland.', ' The streets between rings are lined with adjoining guild houses, shop awnings and enclosed courts.', ' Silk merchants line the upper streets. Down by the water, three quay cranes handle cargo beside the two crossings.'][i]
  body+=[f'<h3>{name}</h3><p><strong>{title}.</strong> {description}</p><img alt="In-game street views of {name}" style="width:100%;height:auto" src="{embed(line)}"><p><code>{cmd}</code> — {example}</p>',f'<details><summary>Street plan and camera stops</summary><img alt="Terrain plan showing landmarks and commission office" style="max-width:100%" src="{embed(Image.open(work/f"plan-{zone-1}.jpg"))}"><p>'+', '.join(f'<code>-watchtown {zone} {j+1}</code> {label}' for j,(label,*_) in enumerate(tours[zone-1]))+f'. <code>-watchtown {zone} 4</code> shows your delegation.</p></details>']
 body+=['<h3>News travels between districts</h3><p>Carne reports to E-Rantel. The guild reports to the royal court. The court sends word back to both frontier offices. A completed levy shuts the local counter and puts the receiving district on alert. Even a welcome visitor can then draw an escort. A successful aid report clears that warning and transfers one store when the sending office can spare it and the recipient has room.</p><p>Open the commission board and choose a district, then <b>District streets and services</b>. You can also use <code>-streets 2</code> to read E-Rantel’s latest report or <code>-provisions 2</code> to collect at its office. Green awnings mark open counters. Red shutters mark a levy closure. Active counters restock after 65 seconds. For other districts in this atlas, replace 2 with 1 or 7.</p><p>To watch from afar, first send someone or bring Ainz to the district. Each camera visit lasts 18 seconds. <code>-leavewatch</code> restores your view immediately. Ainz keeps his position and orders throughout.</p><p>Setting references: <a href="https://overlord-anime.com/_season1/story.html?st=9">season one’s E-Rantel cemetery</a> and <a href="https://overlord-anime.com/_season2/story/">season two’s capital storyline</a>.</p></section>']
 code=(out/'war3map.j').read_text(encoding='utf8')
 nameblock=code[code.index('function NzName takes'):code.index('function NzUnitId takes')]
 roster={int(i):n for i,n in re.findall(r'i==(\d+) then\s+return "([^"]+)"',nameblock)}
 parts=['<h3>Delegation register</h3><p>Choose a district to see its initial reception for each of the 44 officers on an aid assignment. Recent levies can turn a welcome into an escort. A levy order always triggers a cordon.</p>']
 for r,(title,*_) in zip((0,1,6),districts):
  parts.extend(['<details><summary>'+title+' · 44 officers</summary><table><thead><tr><th>Officer</th><th>Street response</th></tr></thead><tbody>'])
  for i,(stance,line) in sorted(visits[r].items()):
   parts.append('<tr><td>'+escape(roster[i])+'</td><td><b>'+('Welcome','Escort','Cordon')[stance-1]+'.</b> '+escape(line)+'</td></tr>')
  parts.append('</tbody></table></details>')
 body[-1]=body[-1].replace('and <a href="https://overlord-anime.com/_season2/story/">season two’s capital storyline</a>','<a href="https://overlord-anime.com/_season2/story/?ep=13">season two’s royal capital</a> and <a href="https://overlord-anime.com/_season2/story/?ep=18">season three’s Carne Village</a>').replace('cemetery</a> <a','cemetery</a>, <a').replace('</section>',''.join(parts)+'</section>')
 plate.save(work/'Town field atlas.jpg',quality=92,optimize=True)
 nav='<a href="#weapon-fitting">';hdr='<h3 id="weapon-fitting">'
 assert g.count(nav)==1 and g.count(hdr)==1
 g=g.replace(nav,'<a href="#three-towns">Town field atlas</a>'+nav).replace(hdr,''.join(body)+hdr)
 HTMLParser().feed(g)
 (work/'guide.html').write_text(g,encoding='utf8')
if __name__=='__main__':make()
