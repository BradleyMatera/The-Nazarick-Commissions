from province_game import *
from PIL import Image,ImageDraw,ImageFont,ImageOps
from html import escape
from base64 import b64encode
from io import BytesIO
from house_accept import payload
from collections import defaultdict
from pathlib import Path
font=ImageFont.truetype('C:/Windows/Fonts/segoeui.ttf',15)
small=ImageFont.truetype('C:/Windows/Fonts/segoeui.ttf',12)
def evidence_rows():
 result={}
 for file in sorted(P.glob('Provincial*.order'),key=lambda p:p.stat().st_mtime):
  tag=file.stem
  for n,raw in enumerate(file.read_text().splitlines()):
   shots=[C/tag/(str(2*n+q)+'_'+k+'.png') for q,k in ((0,'stand'),(1,'stand'),(0,'cast'),(1,'cast'))]
   if all(f.exists() for f in shots):
    result[raw]=tag,n,shots
 return result
def crop(path):
 with Image.open(path) as im:return im.convert('RGB').crop((312,113,565,332))
def sheet(raws,evidence,cols=6,w=173,h=149,k=0):
 result=Image.new('RGB',(cols*w,((len(raws)+cols-1)//cols)*(h+29)),'#19232d');dr=ImageDraw.Draw(result)
 for k0,raw in enumerate(raws):
  x=(k0%cols)*w;y=(k0//cols)*(h+29);im=crop(evidence[raw][2][k]);result.paste(ImageOps.fit(im,(w-2,h)),(x,y))
  label=name(raw)
  if dr.textlength(label,font=small)>w-8:label=label[:22]+'…'
  dr.text((x+4,y+h+3),label,fill='#f4e7c8',font=small)
 return result
def review():
 ev=evidence_rows()
 for j in range(0,len(ev),24):sheet(list(ev)[j:j+24],ev).save(P/('check-'+str(j)+'.jpg'),quality=90)
def img(data):
 out=BytesIO();data.save(out,'JPEG',quality=83,optimize=True);return 'data:image/jpeg;base64,'+b64encode(out.getvalue()).decode()
def document():
 from province_design import revisions
 from importlib.util import spec_from_file_location,module_from_spec
 spec=spec_from_file_location('district_citizens',root/'towns/citizens.py');town=module_from_spec(spec);spec.loader.exec_module(town)
 script=(P/'war3map.j').read_text(encoding='utf8')
 old=guide.read_text(encoding='utf8');assert 'id="province-gallery"' not in old
 (P/'guide.seed').write_text(digest(guide));ev=evidence_rows();records=json.loads(manifest.read_text());folio=json.loads((H/'folio.json').read_text());cards=[]
 h=opened(seed)
 try:assert extract(h,b'war3map.w3a',str(P/'source-abilities'),0)
 finally:cl(h)
 abilities={rr[1]:getval(rr,'anam',rr[1]) for rr in parse((P/'source-abilities').read_bytes(),True)[1]}
 words={'court':'Court officers and allies','city':'District residents','scene':'Story encounters','register':'Sovereign Sanctum register','worker':'Civil occupations','creature':'Ritual specimens'}
 heroes=['NZMM','tU09','tU10','tU16','tU17','tU18','tU19','tU20','NZ15','NZ16','NZ11','NZ18','NZ19','NZ24','tU12','nzB2','nzD1','nzD8','nzB8','nzB9']
 plate=sheet(heroes,ev,4,230,182);plate.save(P/'New World cast.jpg',quality=92)
 for kind,title in words.items():
  cards.append('<h4>'+title+'</h4>')
  for raw in profiles:
   if group(raw)!=kind:continue
   tag,n,shots=ev[raw];actor=name(raw);m=json.loads((P/(raw+'.json')).read_text());board=Image.new('RGB',(4*226,215),'#19232d');dr=ImageDraw.Draw(board)
   for k,pth in enumerate(shots):
    board.paste(ImageOps.fit(crop(pth),(224,186)),(226*k,0));dr.text((226*k+6,188),['Idle','Walk','First action','Second action'][k],font=font,fill='#eee1c5')
   if kind=='city':
    bank=-12100-int(raw[2:])
    def entry(field):return re.search(r'call SaveStr\(udg_NzLedger,'+str(bank)+','+str(field)+r',"([^"]*)"\)',script)[1]
    actions=[entry(12),entry(13)];desc=entry(9)
   elif kind=='court':
    fn=script.split('function CompanyArt'+str(index[raw]['index'])+' takes')[1].split('endfunction')[0];keys=re.findall(r"if id=='(R[wv]..)' then",fn);assert len(keys)==8;actions=[abilities[key] for key in keys]
   elif raw in arts.arts:actions=[v[0] for v in arts.arts[raw]]
   else:actions=list(verb(raw))
   if kind!='city':desc={'creature':'The offering rehearses two animal gestures.','court':'The first pair of arts use the fitted cast movements. The remaining arts are available from the officer’s spell pages.','register':'Press Q or W and aim at the ground. Computer-controlled combatants use these actions when fighting.','worker':'The two gestures alternate when you select an idle worker in town.','scene':'This encounter actor has two point-targeted actions. Press Q or W and aim at the ground while controlling the actor.'}[kind]
   if raw in arts.arts:
    actions=[label+'  -  '+arts.tips[arts.modes.index(mode) if mode in arts.modes else 10] for label,mode in arts.arts[raw]]
   cards.append('<details><summary>'+escape(actor)+'</summary><p>'+escape(desc)+'</p><figure><img width="904" style="max-width:100%;height:auto" loading="lazy" src="'+img(board)+'" alt="'+escape(actor)+' standing, walking and performing both actions in Warcraft III"></figure><p>'+escape(' · '.join(actions))+'</p><p>'+escape(m['rig'].title())+' rig · '+format(m['triangles'],',')+' living mesh triangles at maximum detail · '+str(m['joints'])+' bones</p></details>')
 new='<h3 id="province-gallery">The New World cast</h3><p>Find a resident or officer in the Sovereign Sanctum register and open <strong>Model gallery</strong>. Previous and Next also visit the encounter cast, troops and town occupations. Use <strong>Cast I</strong> and <strong>Cast II</strong> to rehearse a spell or work gesture. <strong>Fit resident</strong> applies the selected look to a living district resident. The earlier appearance is available for comparison.</p><p>Costumes of named characters draw on the official <a href="https://overlord-anime.com/_season1/character.html">first-season character sheets</a> and <a href="https://overlord-anime.com/_season2/character/">season two and three character sheets</a>. Martial arts, royal orders and town jobs combine moves from the series with original playable adaptations.</p><img loading="lazy" style="max-width:100%;height:auto" width="920" src="'+img(plate)+'" alt="Twenty actors photographed in Warcraft III">'+''.join(cards)
 street=C/'ProvincialFinalWorld';streetshots=[street/(str(800+j)+'_stand.png') for j in range(4)]
 if all(p.is_file() for p in streetshots):
  board=Image.new('RGB',(880,540),'#19232d');draw=ImageDraw.Draw(board)
  for j,p in enumerate(streetshots):
   with Image.open(p) as im:scene=im.crop((4,38,872,365)).resize((437,235),Image.Resampling.LANCZOS)
   x=j%2*440;y=j//2*270;board.paste(scene,(x,y));draw.text((x+7,y+238),['Gazef at the muster','Evileye in the capital','Lizie in E-Rantel','Jircniv at court'][j],font=font,fill='#f1dec7')
  new=new.replace('<h4>Court officers and allies</h4>','<figure><img style="max-width:100%;height:auto" src="'+img(board)+'" alt="Four campaign locations in Warcraft III"><figcaption>The campaign actors at their actual map positions.</figcaption></figure><h4>Court officers and allies</h4>',1)
 shots=[street/(str(j)+'_stand.png') for j in range(810,818)]
 if all(p.is_file() for p in shots):
  board=Image.new('RGB',(880,4*228),'#18232c');dr=ImageDraw.Draw(board)
  for j,p in enumerate(shots):
   x=(j%2)*440;y=(j//2)*228
   with Image.open(p) as im:area=im.crop((270,92,606,331));board.paste(ImageOps.fit(area,(435,190)),(x,y))
   dr.text((x+7,y+194),['Hamsuke','Gazef','Momon','Dominion Authority'][j//2]+(' | earlier appearance' if j%2==0 else ' | fitted appearance'),font=font,fill='#f1dec7')
  new=new.replace('<h4>Court officers and allies</h4>','<details><summary>Four fittings in the playable Sanctum gallery</summary><img style="max-width:100%;height:auto" src="'+img(board)+'" alt="Earlier and fitted appearances photographed in the Warcraft III model gallery"></details><h4>Court officers and allies</h4>',1)
 old=old.replace('cycle through 26 officers','cycle through '+str(26+len(profiles))+' gallery entries').replace('<a href="#model-gallery">Model gallery</a>','<a href="#model-gallery">Model gallery</a><a href="#province-gallery">New World cast</a>')
 insert=old.index('<details><summary>Installed Warcraft III geometry reference');(P/'guide.html').write_text(old[:insert]+new+old[insert:],encoding='utf8')
if __name__=='__main__':document() if 'guide' in sys.argv else review()

