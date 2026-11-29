from company_build import *
from guide3 import embed
from courtlib import Image,ImageDraw,ImageEnhance,ImageFont
from html import escape
from io import BytesIO
from base64 import b64encode
import numpy as np
def gallery():
 w,h=1440,((len(kits)+5)//6)*238+114
 page=Image.new('RGB',(w,h),'#172422');dr=ImageDraw.Draw(page)
 f=lambda n:ImageFont.truetype('C:/Windows/Fonts/georgia.ttf',n)
 mono=ImageFont.truetype('C:/Windows/Fonts/segoeui.ttf',14)
 dr.text((26,15),'The court of Nazarick',font=f(37),fill='#f4ead5')
 dr.text((29,70),'FIELD ROSTER   /   44 COMPANIONS',font=mono,fill='#c9b084')
 for j,kit in enumerate(kits):
  left=(j%6)*240;top=101+(j//6)*238
  if (j+j//6)%2==0:dr.rectangle((left,top,left+239,top+237),fill='#1e2c2a')
  body=Image.frombytes('RGBA',(250,250),(folder/'portraits'/(kit['raw']+'.rgba')).read_bytes()).resize((167,167),Image.Resampling.LANCZOS)
  page.paste(body,(left+36,top+6),body)
  name=members[j]['name'];size=18 if len(name)<22 else 15
  dr.text((left+120,top+187),name,font=f(size),fill='#eee7d5',anchor='mm');dr.text((left+120,top+214),kit['school'],font=mono,fill='#'+kit['color'],anchor='mm')
 page.save(folder/'Court roster.png');return page
def main():
 s=(depth/'Depths of Nazarick Field Guide.html').read_text(encoding='utf8')
 a=s.index('const roster=')+len('const roster=');b=s.index(';const sel=',a);rows=json.loads(s[a:b]);assert len(rows)==45
 notes=[t.split('|',1) for t in (folder/'notes.txt').read_text(encoding='utf8').splitlines() if t.strip()]
 assert len(notes)==len(kits)
 refs={'S1':('Season I','https://overlord-anime.com/_season1/story.html'),'S2':('The early cast and its roles','https://overlord-anime.com/_season2/character/'),'S3':('Season III','https://overlord-anime.com/_season2/story/'),'I':('Nazarick setting and the published novels','https://yenpress.com/series/overlord')}
 rows[0][3]=embed(Image.open(folder/'portraits/U000.png'))
 cards=[]
 for j,(kit,(tag,note),row) in enumerate(zip(kits,notes,rows[1:])):
  page=[]
  for k,(name,shape,actions) in enumerate(kit['moves']):
   page.append([name,desc(actions),timing(j,k),reach(j,k,shape)])
  row[2]=[[kit['school'],page[:4]],[kit['discipline'],page[4:]]]+row[2];row[1]=correct(row[1]);row[3]=embed(Image.open(folder/'portraits'/(kit['raw']+'.png')))
  if j==26:
   for _,spells in row[2]:
    for sp in spells:sp[0]=correct(sp[0])
  ref,url=refs[tag];names=escape(kit['school'])+' — '+' · '.join(escape(m[0]) for m in kit['moves'][:4])+'</p><p>'+escape(kit['discipline'])+' — '+' · '.join(escape(m[0]) for m in kit['moves'][4:])
  cards.append(f'<details><summary>{escape(row[0])}<small>{escape(kit["school"])}</small></summary><p>{escape(note)}</p><p>{names}.</p><p><a href="{url}">{ref}</a></p></details>')
 s=s[:a]+json.dumps(rows,ensure_ascii=False).replace('</','<\\/')+s[b:]
 s=s.replace('<title>Depths of Nazarick','<title>Court of Nazarick').replace('<h1>Depths of Nazarick</h1>','<h1>Court of Nazarick</h1>')
 s=s.replace('<nav>','<nav><a href="#companions">The roster</a>')
 header='''<section id="companions"><h2>The court and its allies</h2><p>Choose Orange. Enter <code>-summon</code>, choose one companion, and select them. Their four starting commands occupy Q, W, E and R. Press B for the folio. The opening school is the signature set. The named second discipline on the folio menu contains four more individual actions. Personal arts opens the previous personal set. Each companion has twelve pages. Deliberate and Quick are alternate preparations of existing moves.</p>
 <p>Try Narberal and Shalltear side by side. Narberal can mark a conductor and consume it for a focused thunderbolt. Shalltear can place offerings near her lance, drain a foe and summon a separate physical double. For a noncombat route, send Tsuare to prepare a safe house and deliver supplies to a surface settlement.</p>
 <p>Early-season roles and demonstrated powers guide these designs. Spell titles without a documented counterpart, damage values, durations and combinations are map mechanics. The individual notes identify household and little-seen characters whose moves are original interpretations.</p>'''
 gallery()
 s=s.replace('<section id="depths">',header+'<p><a href="Court%20roster.png">View all 44 in-game model renders</a></p><div class="regions">'+''.join(cards)+'</div></section><section id="depths">',1)
 s=s.replace('Great%20Tomb%20floor%20directory.png','../Overlord%20-%20Depths%20of%20Nazarick/Great%20Tomb%20floor%20directory.png')
 s=s.replace('This archive carries 178 MDX model files and 465 BLP images.', 'The previous Depths edition carried 178 MDX models and 465 BLP images. This edition replaces the companion bodies and adds 44 signature effects, 352 command icons with disabled variants, personalized materials and corrected portraits.')
 s=s.replace('Each companion has six pages of personal techniques and field duties, plus','Each companion has eight pages of signature techniques, personal arts and field duties, plus')
 s=s.replace("let tile=el('div','','power');","let tile=el('div','','power');")
 (folder/'Court of Nazarick Field Guide.html').write_text(s,encoding='utf8')
if __name__=='__main__':main()

