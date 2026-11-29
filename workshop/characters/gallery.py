from build import *
from html import escape
from PIL import Image,ImageDraw,ImageFont
import io,base64
group=C/'figuresFinal'
def shot(i,mode):
 folder=C/'figuresStreet' if i in (13,14,15,27,28,29,30,31) else group
 with Image.open(folder/f'{i}_{mode}.png') as im:
  return im.convert('RGB').crop((135,60,744,326))
def uri(im):
 b=io.BytesIO();im.save(b,format='JPEG',quality=90,optimize=True);return 'data:image/jpeg;base64,'+base64.b64encode(b.getvalue()).decode('ascii')
def render():
 parts=['<!-- cast-gallery-start --><h2 id="characters">Character models in Warcraft III</h2><p>Use <code>-summon</code> to field the guardians and Pleiades or <code>-cities</code> to visit the residents. Each officer has eight personal spell effects. Each city actor has two. Their cast poses and effects also play when the unit acts independently. The last group appears in story encounters.</p><p>The images below were captured in Warcraft III. Read each group from left to right. Open a group to compare the resting pose with a casting frame.</p>']
 for k in range(27):
  label=' · '.join(escape(v['name']) for v in rows[k*4:k*4+4]);parts.append('<details'+(' open' if k in (0,2,13) else '')+'><summary>'+label+'</summary>')
  for key,cap in [('stand','At rest'),('cast','Casting pose')]:
   if k==26 and key=='cast':cap='Encounter gesture'
   im=shot(k,key)
   parts.append(f'<figure style="margin:0.8rem 0"><img src="{uri(im)}" alt="{cap}. {label}" width="609" height="266" style="max-width:100%;height:auto"><figcaption>{cap}</figcaption></figure>')
  parts.append('</details>')
 workers=json.loads((C/'workers.json').read_text())
 parts.append('<h3>People at work</h3><p>Across the 56 neighborhoods, 15 regional occupations have their own dress, tools and work motions. A worker who reaches the end of a route can pause to work. When trade closes, workers head back to shelter.</p>')
 for n in range(4):
  label=' � '.join(escape(v['name']) for v in workers[n*4:n*4+4]);im=shot(n+28,'cast')
  parts.append(f'<details><summary>{label}</summary><figure><img width="609" style="max-width:100%;height:auto" src="{uri(im)}" alt="{label}, at work in Warcraft III"><figcaption>Work gesture</figcaption></figure></details>')
 with Image.open(C/'figuresStreet/27_cast.png') as im:
  parts.append('<figure><img width="880" style="max-width:100%;height:auto" src="'+uri(im.convert('RGB'))+'" alt="The retinue visits Lizie in E-Rantel in Warcraft III"><figcaption>Ainz and his retinue visiting Lizie in E-Rantel.</figcaption></figure>')
 parts.append('<details><summary>Art and editor reference</summary><p>The portraits, clothing, meshes, motion and effects were made for this map. The early anime guides the named designs. Minor characters without a clear screen design and original garrison units use interpretations of their roles and equipment. Find character and effect models in the Import Manager under <code>Cast</code>. The two new cast sequences are named <code>Spell Special One</code> and <code>Spell Special Two</code>.</p><p>Character references. <a href="https://overlord-anime.com/_season1/character.html">Official first-season lineup</a> and <a href="https://overlord-anime.com/_season2/character/">official early-season character guide</a>.</p><details><summary>Painted texture sheets and prompts</summary>')
 for name,prompt in zip(['Face atlas.png','Cloth atlas.png','City cloth atlas.png','Supporting faces.png'],json.loads((C/'art-prompts.json').read_text())):
  with Image.open(C/name) as im:
   im.thumbnail((480,480));parts.append('<figure><img width="320" style="max-width:100%" src="'+uri(im.convert('RGB'))+'" alt="'+name+'"><figcaption>'+name+' · Built-in image generation</figcaption></figure><p>'+escape(prompt)+'</p>')
 parts.append('</details></details><!-- cast-gallery-end -->')
 text=guide.read_text(encoding='utf8');text=re.sub('<!-- cast-gallery-start -->.*?<!-- cast-gallery-end -->','',text,flags=re.S)
 nav='<a href="#characters">Character gallery</a>'
 if nav not in text:text=text.replace('<nav>','<nav>'+nav,1)
 assert '<h2 id="play">' in text
 html=text.replace('<h2 id="play">',''.join(parts)+'<h2 id="play">',1);(C/'guide.html').write_text(html,encoding='utf8')
 # A small comparison plate can be opened directly without navigating the guide.
 pages=[(0,'Guardians'),(2,'Pleiades'),(13,'Royal court and lake'),(15,'Blue Rose and the royal court')]
 panel=Image.new('RGB',(1218,650),'#191b21');draw=ImageDraw.Draw(panel)
 font=ImageFont.truetype('C:/Windows/Fonts/segoeuib.ttf',18);small=ImageFont.truetype('C:/Windows/Fonts/segoeui.ttf',15)
 for n,(k,title) in enumerate(pages):
  x=(n%2)*609;y=n//2*325;panel.paste(shot(k,'stand'),(x,y));draw.text((x+12,y+270),title,font=font,fill='#ead9b2')
  names=[v['name'] for v in rows[k*4:k*4+4]];labels=[n.split(' ')[0] for n in names];draw.text((x+12,y+296),'  /  '.join(labels),font=small,fill='white')
 panel.save(C/'Cast in Warcraft III.jpg',quality=94)
if __name__=='__main__':render()

