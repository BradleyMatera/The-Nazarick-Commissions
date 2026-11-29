from world_fw import *
from PIL import ImageOps
from html import escape
from io import BytesIO
from base64 import b64encode
names=['Ainz','Albedo','Aura','Mare','Cocytus','Shalltear','Yuri','Lupusregina','Narberal','CZ','Solution','Entoma']
title='Field regalia and relief posts.jpg'
def frame(tag,n,pose):
 im=Image.open(root/'characters'/tag/f'{n}_{pose}.png').convert('RGB')
 return im.crop((238,119,632,369) if n<36 and tag!='FieldGong' else (200,95,674,355))
def album(tag,partial=False):
 font=lambda n:ImageFont.truetype('C:/Windows/Fonts/georgiab.ttf',n)
 sheet=Image.new('RGB',(1218,1702),'#192622');d=ImageDraw.Draw(sheet)
 d.text((16,12),'Nazarick in the field',font=font(33),fill='#ead9b3')
 colors=['#d8cbad','#b0bdab']
 for k,name in enumerate(names+labels):
  try:im=frame('FieldGong',1,'stand') if k==13 and not partial else frame(tag,k*3 if k<12 else 36+4*(k-12)+1,'stand')
  except FileNotFoundError:
   if partial:continue
   raise
  x=12+(k%3)*402;y=75+(k//3)*270
  sheet.paste(ImageOps.fit(im,(390,221),centering=(.5,.74)),(x,y));d.text((x+1,y+224),name,font=font(22),fill=colors[k>=12])
 sheet.save(base/title,quality=91,optimize=True);small=sheet.copy();small.thumbnail((700,970));small.save(base/'check.jpg')
def guidewrite(tag):
 assert sha(guide)==(base/'guide.seed').read_text()
 album(tag)
 def embed(im):
  b=BytesIO();im.save(b,format='JPEG',quality=85);return 'data:image/jpeg;base64,'+b64encode(b.getvalue()).decode()
 html=guide.read_text(encoding='utf8')
 p=['<section id="fieldwork"><h2>Relief work in Tob and Slane</h2><p>Each of the six posts has a signal arm. An empty arm means the residents are on their rounds. A teal pennant welcomes the delegation, amber calls for a witness, and red closes ranks. A forced levy raises red at all three posts. Recall the officer and the pennants come down.</p><p>Select a work post in the world to inspect its job. You can also open <b>Local relief work</b> on the district streets board, or type <code>-relief 3</code> for Tob and <code>-relief 9</code> for Slane. Finish a relief commission and keep a living officer posted there on an aid charter. Confirm <b>Deliver one store</b> to fund the job. Both the reserve and the 65-second wait are shared across the three posts in that district. The explicit two-number command delivers immediately.</p><table><thead><tr><th>Post</th><th>Delivery command</th><th>What happens</th></tr></thead><tbody>']
 for k,label in enumerate(labels):
  p.append(f'<tr><td>{escape(label)}</td><td><code>-relief {3 if k<3 else 9} {k%3+1}</code></td><td>{escape(descriptions[k])}</td></tr>')
 p.append('</tbody></table><p>The porters keep the store when Carne is full, the patient is already healed, the officer has no missing mana, or a ward of at least 1,400 is still active.</p>')
 p.append('<details><summary>How to read the signal arm</summary><p>These are the four signals at the challenge gong in the eastern forest.</p>')
 for j,state in enumerate(('Off duty - bare crossbar','Welcome - teal','Escort - amber','Cordon - red')):
  p.append(f'<figure><img style="max-width:100%;height:auto" src="{embed(frame("FieldGong",j,"stand"))}" alt="{escape(state)}"><figcaption>{escape(state)}</figcaption></figure>')
 p.append('</details><details><summary>Field portraits and the six supply posts</summary>')
 im=Image.open(base/title);p+=['<img style="width:100%;height:auto" alt="Twelve field portraits and six relief work posts captured in Warcraft III" src="'+embed(im)+'"></details></section>']
 assert html.count('<section id="forest-scripture">')==1 and html.count('<a href="#forest-scripture">')==1
 html=html.replace('<section id="forest-scripture">',''.join(p)+'<section id="forest-scripture">').replace('<a href="#forest-scripture">','<a href="#fieldwork">Local relief work</a><a href="#forest-scripture">')
 (base/'guide.html').write_text(html,encoding='utf8')
if __name__=='__main__':album(sys.argv[1],True)

