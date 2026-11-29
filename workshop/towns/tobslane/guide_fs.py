from life_fs import *
from html import escape
from html.parser import HTMLParser
from io import BytesIO
from base64 import b64encode
from PIL import ImageOps
atlasname='Forest and Scripture atlas.jpg'
def photos(tag):
 font=lambda n:ImageFont.truetype('C:/Windows/Fonts/georgiab.ttf',n)
 plate=Image.new('RGB',(1430,1440),'#1a2522');d=ImageDraw.Draw(plate);d.text((23,14),'The Great Forest of Tob and the Slane border',fill='#eee3c9',font=font(35))
 pics=[]
 for idx in range(10):
  im=Image.open(root/'characters'/tag/(str(idx)+'_stand.png')).convert('RGB')
  frame=im.crop((48,44,855,273));pics.append(frame)
  x=22+700*(idx//5);y=78+268*(idx%5);r=(2,8)[idx//5];part=[0,1,2,4,5][idx%5]
  plate.paste(ImageOps.fit(frame,(679,224)),(x,y));d.text((x,y+228),tours[r][part][0],fill='#e7d6ae',font=font(19))
 plate.save(here/atlasname,quality=92);return pics
def embed(im):
 b=BytesIO();im.save(b,format='JPEG',quality=88);return 'data:image/jpeg;base64,'+b64encode(b.getvalue()).decode()
def write(tag):
 assert sha(guide)==(here/'guide.seed').read_text()
 pictures=photos(tag);s=guide.read_text(encoding='utf8');script=(out/'war3map.j').read_text(encoding='utf8')
 names=dict((int(a),b) for a,b in re.findall(r'i==(\d+) then\s+return "([^"]+)"',script.split('function NzName takes')[1].split('function NzUnitId takes')[0]))
 items=['<section id="forest-scripture"><h2>The forest trails and the Slane border</h2><p>The three watches in each district hear the same dispatch. A cook, a patrol leader and a keeper of secrets can answer it differently. Click a resident to hear that post, or read all three with <code>-streets 3</code> or <code>-streets 9</code>. Recall an officer with <code>-recall OFFICER</code>. Local residents then return to their rounds.</p>']
 for ri,r in enumerate((2,8)):
  items+=[f'<h3>{["Great Forest of Tob","Slane Theocracy"][ri]}</h3>']
  items+=['<p>'+['Near Carne, the displaced goblins keep their cooking fires close to an escape trail. Gu holds the raised eastern challenge ground. Ryraryus’s listeners cover the lower entrances to the west. The old Wise King’s boundary and the apothecary’s herb frames survive between them. Send <code>-send 25 3 aid</code> to bring Hamsuke back. The trail office issues dressings that restore 22% of maximum life to nearby living units in your company. A completed relief effort can send supplies onward to Carne.','A pilgrim brings a patient to the outer hospice while the Sunlight reserve rehearses under angel plinths. Across the avenue, two witnesses guard the sealed archive. Send <code>-send 6 9 aid</code> for the response to Shalltear. At the examiner’s office, blessed restoratives return 12% of maximum life and 20% of maximum mana to nearby living units in your company. Pilgrim porters can deliver surplus stores to E-Rantel.'][ri]+'</p>',f'<p>Aid must be completed before the counter opens. Bring Ainz to the office and enter <code>-provisions {r+1}</code>. Supplies restock in 65 seconds. A completed levy shuts the counter and puts the receiving district on alert. Subsequent relief reopens the counter and clears the alert.</p>','<details><summary>Camera stops and in-game photographs</summary><ol>']
  for j,(label,*_) in enumerate(tours[r]):items.append(f'<li><code>-watchtown {r+1} {j+1}</code> · {escape(label)}</li>')
  items.append('</ol><p>Dispatch an officer or bring Ainz to the district. The camera returns after 18 seconds or when you type <code>-leavewatch</code>.</p>')
  for j,part in enumerate((0,1,2,4,5)):
   label=groups[r][j] if j<3 else tours[r][part][0];items.append(f'<figure><img style="width:100%;height:auto" alt="{escape(label)}" src="{embed(pictures[ri*5+j])}"><figcaption>{escape(label)}</figcaption></figure>')
  items.append('</details>')
  for j,g in enumerate(groups[r]):
   col=ri*3+j;items.append(f'<details><summary>{escape(g)} · all 44 officers</summary><table><thead><tr><th>Officer</th><th>Relief reception</th><th>Levy response</th></tr></thead><tbody>')
   for i,entries in register.items():
    st,rep=entries[col];msg=actions[col]+' '+levies[i][ri];items.append(f'<tr><td>{escape(names[i])}</td><td><b>{["Welcome","Escort","Cordon"][st-1]}.</b> {escape(rep)}</td><td>{escape(msg)}</td></tr>')
   items.append('</tbody></table></details>')
 items.append('<p>The camps, border institutions and individual meetings are playable interpretations of seasons 1–3. The forest draws on the early Carne and Wise King stories and the eastern giant and western serpent arc. Slane draws on the Sunlight Scripture at Carne and the early Black Scripture encounter. <a href="https://overlord-anime.com/_season2/movie/">Official season-three episode previews</a> · <a href="https://overlord-anime.com/_season1/story.html?st=3">Official first-season story</a>.</p></section>')
 for old in ('<section id="lake-and-empire">','<a href="#lake-and-empire">'):assert s.count(old)==1
 s=s.replace('<section id="lake-and-empire">',''.join(items)+'<section id="lake-and-empire">').replace('<a href="#lake-and-empire">','<a href="#forest-scripture">Tob and the Slane border</a><a href="#lake-and-empire">')
 HTMLParser().feed(s);(here/'guide.html').write_text(s,encoding='utf8')

