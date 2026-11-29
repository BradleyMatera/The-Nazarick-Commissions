from photos import *
from html import escape
from html.parser import HTMLParser
from PIL import ImageFont
from writs import writs
tag='LakeCourtLanding'
def picture(im):
 stream=BytesIO();im.save(stream,format='JPEG',quality=87,optimize=True)
 return 'data:image/jpeg;base64,'+b64encode(stream.getvalue()).decode()
def plans(r):
 size=654;span=2860;cx,cy=centers[r];axis=np.linspace(-span,span,size);xx,yy=np.meshgrid(cx+axis,cy-axis)
 a=np.frombuffer((out/'war3map.w3e').read_bytes()[-481*481*7:],np.uint8).reshape(481,481,7)
 t=a[((yy+30720)//128).astype(int),((xx+30720)//128).astype(int),4]
 pal=np.array([(131,127,82),(161,130,89),(154,142,97),(143,137,103),(115,134,89),(83,112,78),(185,171,144),(141,137,124),(203,190,162),(205,210,205),(147,177,180),(160,145,79),(157,136,96),(109,104,94),(192,158,102),(92,113,83)])
 im=Image.fromarray(np.where((t&64)[:,:,None]>0,[76,120,134],pal[t&15]).astype('uint8'));d=ImageDraw.Draw(im)
 xy=lambda x,y:((x-cx+span)/(2*span)*size,(cy-y+span)/(2*span)*size)
 design=json.loads((work/'layout.json').read_text());shapes=[]
 for zone,n,x,y,off in design['refits']:
  if zone!=r:continue
  if str(off) in design['adjust']:n,x,y,ang,_=design['adjust'][str(off)]
  else:ang=0
  shapes.append((n,x,y,ang))
 shapes.extend((n,x,y,ang) for zone,n,x,y,ang,sc in design['extra'] if zone==r)
 for n,x,y,ang in shapes:
  px,py=xy(x,y);w,h=(8,5) if r==4 else (9,5)
  if n in ('AudiencePalace','MagicalAcademy','RedEyeSanctuary','ReedCouncil'):w,h=14,9
  if n in ('SedgeClump','SignalColumn','StandardPair','FishWeir'):w,h=2.5,2.5
  if n=='SandArc':w,h=13,8
  rot=math.radians(ang);poly=[(px+u*math.cos(rot)-v*math.sin(rot),py-u*math.sin(rot)-v*math.cos(rot)) for u,v in [(-w,-h),(w,-h),(w,h),(-w,h)]]
  color='#776546' if r==4 else '#8b7160'
  if n=='SedgeClump':color='#5c805b'
  d.polygon(poly,fill=color,outline='#655e4b')
 font=ImageFont.truetype('C:/Windows/Fonts/segoeuib.ttf',15)
 labels=([('Green Claw',115,-365),('Red Eye',-780,825),('Dragon Tusk',1000,785),('Razor Tail',1810,-415),('Small Fang',-1620,-625)] if r==4 else [('Audience court',70,1265),('Magic academy',-1450,610),('Knights’ quarter',-1450,-795),('Arena',1720,200),('Workers’ exchange',130,-845)])
 for j,(nm,dx,dy) in enumerate(labels+[('Commission office',*post[r])]):
  px,py=xy(cx+dx,cy+dy);d.ellipse((px-4,py-4,px+4,py+4),fill='#ffe5a2',outline='#563f29',width=2)
  d.text((px+6,py+4 if j in (0,4) else py-20),nm,font=font,fill='#fff2d5',stroke_width=2,stroke_fill='#433e34')
 d.rounded_rectangle((12,12,166,47),4,fill='#293a36');d.text((22,18),'Great Lake' if r==4 else 'Arwintar',font=font,fill='#f7ecd6')
 d.text((616,11),'N',font=font,fill='#fff2d5',stroke_width=2,stroke_fill='#433e34');d.polygon([(625,31),(619,44),(626,40),(631,44)],fill='#fff2d5')
 return im
def write(tag):
 assert sha(guide)==(work/'guide.seed').read_text()
 plate(tag)
 html=guide.read_text(encoding='utf8')
 src=(out/'war3map.j').read_text(encoding='utf8');sect=src[src.index('function NzName takes'):src.index('function NzUnitId takes')];names={int(i):s for i,s in re.findall(r'i==(\d+) then\s+return "([^"]+)"',sect)}
 body=['<section id="lake-and-empire"><h2>The Great Lake and the Baharuth Empire</h2><p>Two dispatch offices receive your orders. Five independent village watches share the lake office. In the empire, one warrant travels between the audience court, academy and knights. The missions and street plans interpret seasons 1–3 for play.</p>']
 for r,name,text,steps in [(4,'The five shores','Green Claw raises fish beside the council deck. Red Eye keeps a shrine and medicine huts on the western shore. Dragon Tusk holds its drill bank between the huts and the water. Razor Tail works the ferry, and Small Fang watches the smokehouses. Each village appoints its own speaker or lookout.','Send <code>-send 29 5 aid</code>. Zaryusu surveys the crossings in the commission <i>The five shores</i>. Try <code>-streets 5</code> for the replies of all five villages. Completed aid opens a smoked-fish counter at the reed-bank speaker. Bring Ainz there and use <code>-provisions 5</code> to restore 18% of maximum health and 12% of maximum mana to nearby living units you own.'),(5,'Arwintar','Enter Jircniv’s audience court by the imperial standards. Follow the paved road west to Fluder’s academy or east to the sand arena. The workers’ exchange and the knights’ supply court occupy the southern wards. Court procedure changes with the visitor. The academy welcomes Fluder; the memory of the twins brings guards to the palace steps.','Send <code>-send 36 6 aid</code>. Fluder delivers <i>Fluder’s sealed parcels</i> and the academy opens a procurement account. Bring Ainz to the commission office and use <code>-provisions 6</code>. The field warrant grants nearby units you own an eight-second ward of up to 1,800 damage.')]:
  body.extend([f'<h3>{name}</h3><p>{text}</p><p>{steps}</p>',f'<details><summary>Street plan and ten-second orientation</summary><img alt="{name} terrain and landmarks" style="max-width:100%;height:auto" src="{picture(plans(r))}"><p>Use the dispatch board’s <b>District streets and services</b> menu or a camera command. Ainz can stand in the district or send an officer from afar. Each camera lasts 18 seconds. Use <code>-leavewatch</code> to return early.</p><ul>'])
  for j,(label,*_) in enumerate(tours[r]):body.append(f'<li><code>-watchtown {r+1} {j+1}</code> &nbsp; {escape(label)}</li>')
  body.append('</ul></details><details><summary>In-game views</summary>')
  for k,j in enumerate([0,1,2,4,5]):
   body.append(f'<figure><img alt="{escape(tours[r][j][0])}" style="width:100%;height:auto" src="{picture(frame(tag,(r-4)*5+k))}"><figcaption>{escape(tours[r][j][0])}</figcaption></figure>')
  body.append('</details>')
 body.append('<h3>How word travels</h3><p>A completed aid assignment sends a consignment or warrant to the other district. One real store moves when the sender has at least four stores and the recipient has space. Levies shut the local public counter and put the other district on alert. A normally welcome visitor then needs a witness. The next aid report clears that alert. Counters restock every 65 seconds.</p><h3>Officer receptions</h3><p>These are hypothetical encounters. The same officer can be a familiar guest on one shore and require an escort on the next. During a levy, crews withdraw or present a witness while their village voices its own objection.</p>')
 for slot,label in enumerate(['Arwintar',*clans]):
  body.append('<details><summary>'+label+' · 44 officers</summary><table><thead><tr><th>Officer</th><th>Aid reception</th><th>Levy petition</th></tr></thead><tbody>')
  for i,v in register.items():
   stance,msg=v[slot];body.append(f'<tr><td>{escape(names[i])}</td><td><b>{["Welcome","Escort","Cordon"][stance-1]}.</b> {escape(msg)}</td><td>{escape(writs[i][0 if slot==0 else 1])}</td></tr>')
  body.append('</tbody></table></details>')
 body.append('<p>The Green Claw and Red Eye alliance, Zenberu’s challenge and the imperial response to Aura and Mare informed these encounters. <a href="https://www.crunchyroll.com/watch/GR5VWGMDR/departure">Departure</a> · <a href="https://www.crunchyroll.com/watch/G2XU0J59Q/lizard-men-gathering">Lizard Men, Gathering</a> · <a href="https://www.crunchyroll.com/watch/GZ7UVX2N9/war-of-words">War of Words</a></p></section>')
 assert html.count('<section id="three-towns">')==1 and html.count('<a href="#three-towns">')==1
 html=html.replace('<section id="three-towns">',''.join(body)+'<section id="three-towns">').replace('<a href="#three-towns">','<a href="#lake-and-empire">Lake tribes and Baharuth</a><a href="#three-towns">')
 html=html.replace('Street plan and ten-second orientation','Street plan and camera stops')
 HTMLParser().feed(html);(work/'guide.html').write_text(html,encoding='utf8')

