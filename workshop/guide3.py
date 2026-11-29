from roster3 import *
from grimoire3 import pages as additional,raws as advanced
from province3 import sites,routes
from policy3 import seats,voices
from html import escape
from io import BytesIO
import base64
def embed(im):
 b=BytesIO();im.save(b,format='WEBP',quality=87);return 'data:image/webp;base64,'+base64.b64encode(b.getvalue()).decode()
def atlas():
 im=Image.open('court/terrain.png').convert('RGB').resize((1250,1250));d=ImageDraw.Draw(im);font=ImageFont.truetype('C:/Windows/Fonts/georgiab.ttf',19)
 shifts=[(-20,25),(-16,30),(-18,-34),(14,23),(18,-18),(18,-15),(-20,27),(22,19),(-14,35),(14,23),(12,-28),(-12,-32),(-20,35),(-16,32),(15,26)]
 for j,((nm,x,y,*_),delta) in enumerate(zip(sites,shifts)):
  x=(x+28672)*1250/57344;y=(28672-y)*1250/57344;ax=x+delta[0];ay=y+delta[1];an='rm' if delta[0]<0 else 'lm';box=d.textbbox((ax,ay),nm,font=font,anchor=an)
  d.line((x,y,ax,ay),fill='#f1ddb0',width=2);d.rounded_rectangle((box[0]-5,box[1]-4,box[2]+5,box[3]+4),4,fill='#28302c');d.text((ax,ay),nm,fill='#fff3cf',font=font,anchor=an);d.ellipse((x-5,y-5,x+5,y+5),fill='#edc27a' if j!=7 else '#e7c4ff',outline='#252322',width=2)
 d.rounded_rectangle((24,24,72,113),8,fill='#232e29');d.text((48,39),'N',font=font,anchor='mm',fill='#f9dfa3');d.polygon([(48,54),(37,91),(48,83),(59,91)],fill='#f9dfa3')
 im.save('court/New World Atlas.png');return embed(im)
def codex():
 am={r[1]:{v[0]:v[4] for v in r[2]} for r in parse((out/'war3map.w3a').read_bytes(),True)[1]}
 folder=Path.home()/'.codex/generated_images/01a22091-95fb-7662-911a-461b3a0648ba';por=Image.open(next(folder.glob('exec-a31*.png'))).convert('RGB')
 rows=[]
 allpages=[(title,[f'Az{j}{k}' for k in range(4)]) for j,(title,_) in enumerate(books)]+[(title,advanced[4*j:4*j+4]) for j,(title,_) in enumerate(additional)]
 for j,(who,role,pages) in enumerate([('Ainz Ooal Gown','Ruler of Nazarick',allpages)]+[(m['name'],m['role'],m['pages']) for m in members]):
  p=por.crop((por.width*(j%8)//8,por.height*(j//8)//6,por.width*(j%8+1)//8,por.height*(j//8+1)//6)).resize((90,90))
  choices=[]
  for title,ids in pages:
   data=[]
   for raw in ids:
    d=am[raw];desc=d['aub1'].split('|n')[0];data.append([d['anam'],desc,round(d['acdn']),round(d['aran']) if d['Ncl2'] else 0])
   choices.append([title,data])
  rows.append([who,role,choices,embed(p)])
 assert sum(sum(len(p[1]) for p in row[2]) for row in rows)==1812
 return json.dumps(rows,ensure_ascii=False).replace('</','<\\/')
def cities():
 listings=[]
 for i,(name,x,y,pol,exp,tech,need) in enumerate(sites):
  roads=', '.join(sites[b if a==i else a][0] for a,b in routes if i in (a,b));buyers=', '.join(s[0] for s in sites if s[6]==exp)
  benefit='Each tier produces one extra store per fifteen seconds.' if i in (0,4,9,13) else 'Each tier maintains an extra sentry. Mobilization turns sentries against Nazarick.' if i in (1,3,12) else 'Each tier restores 300 life and 200 mana to Ainz per fifteen seconds within 1,800 range while the district is peaceful.' if i in (5,7,8,10) else 'Each tier adds 45 movement speed to departing wagons.'
  listings.append(f'<details><summary>{name}<small>{pol}</small></summary><p>{seats[i]} · {escape(voices[i])}</p><dl><dt>Exports</dt><dd>{exp}. Buyers include {buyers}.</dd><dt>Requests</dt><dd>{need}</dd><dt>{tech}</dt><dd>{benefit}</dd><dt>Connected roads</dt><dd>{roads}</dd></dl></details>')
 return ''.join(listings)
if __name__=='__main__':
 template=Path('guide3.template').read_text(encoding='utf-8-sig')
 for k,v in [('__ATLAS__',atlas()),('__CITIES__',cities()),('__DATA__',codex())]:template=template.replace(k,v)
 (root/'court/The New World Field Guide.html').write_text(template,encoding='utf8')

