from reading_workshop import *
from character_stories import stories
from cast_media import portraits,dest,host
from wiki import eras
from collections import defaultdict
import base64,unicodedata
def slug(x):
 return re.sub('[^a-z0-9]+','-',unicodedata.normalize('NFKD',x).lower()).strip('-')
def ln(key,label):return f'<a href="#{key}">{E(label)}</a>'
def epurl(se,ep):return host+(f'_season1/story.html?st={ep}' if se==1 else f'_season2/story/?ep={ep+14*(se==3)}')
def cite(url,label):return f'<a href="{url}">{E(label)}</a>'
def para(t):return '<p>'+t+'</p>'
def h(t):return '<h2>'+E(t)+'</h2>'
def steps(items):return '<ol class="steps">'+''.join('<li>'+q+'</li>' for q in items)+'</ol>'
def figure(id,cap):return f'<figure class="lesson-photo castpic"><img loading="lazy" data-copy="{id}" alt="{E(re.sub("<[^>]*>","",cap).split(" · ")[0],quote=True)}"><figcaption>{cap}</figcaption></figure>'
heroexamples="""Start with one living enemy, then try the same spot with enemies around Ainz.|Put a friendly fighter in front of Albedo. Watch both health bars when the fighter comes under attack.|Stand just behind your lead fighter with one enemy ahead. See where Aura sends her beast.|Put two enemies together on open ground. Watch who is inside Mare’s earth magic when it lands.|Put Cocytus between a friend and a hostile fighter. First challenge the foe, then close the gap.|Bring two enemies close together on a clear road. Watch what happens inside the edge of the fire.|Leave room between Shalltear and the first enemy. Watch her close the distance and check what her second move calls.|Have a friendly fighter take the first hit. Step in with Sebas and watch which unit moves.|Put a friend and a foe on opposite sides of the Treasury keeper. Read which one each button accepts.|Walk Yuri toward the front of a small fight. Compare a hit close up with the reach of her throw.|Stand near one of your villagers or fighters. Watch the area Lupusregina can protect before she moves again.|Set one enemy near another. Compare a mark on one target with a lightning spell that can reach beyond it.|Give Shizu a clear line to one target. Mark it, then watch the first shot from a distance.|Start just outside a foe’s reach. Check where the target ends up before trying to surround it.|Try the bug attack against one enemy, then read the riposte before letting a foe attack Entoma.|Keep a friend nearby before flying toward the front. Check who will benefit before committing Victim.|Place a group of enemies on open ground. Compare a distant throw with a move centered on the golem.|Choose a clear spot behind your front line. Use it to learn how a shrine and its guard work together.|Set one ally apart from the rest. Compare finding someone with following a clue.|Let a friendly unit lose some health. Pause to read which patient each of Pestonya’s moves can reach.|Choose a short, open path through your party. Watch how household service helps units move or recover.|Use one foe at first. It is easier to follow a mark or a change in movement on a single target.|Put two enemies near the same patch of ground. Check how much room the insects cover.|Start away from buildings. Place the first effect on clear ground so the flames are easy to see.|Use one opponent in an open space. Compare where the performer starts with where the trick lands.|Face one opponent at close range. Compare the two tail attacks and watch the target’s health.|Pick an enemy at the edge of the fight. Follow the marked foe with your eyes before Fenn bounds forward.|Use a clear stretch of path. Compare becoming hard to see with crossing open ground.|Put Zenberu close to one enemy. Start with the challenge and watch the follow-up from arm’s reach.|Put two foes near Zaryusu, then leave just one in reach. Compare the ice burst with the move that watches for an opening.|Let a friend lose health near the water or on an open practice floor. Try shelter first, then a cure.|Set a clear rally point near a friendly group. Watch which ally responds to each call.|Choose an empty space beside Enri. Sound the horn, count the new defenders, then test the rally.|Wait until a friendly unit is hurt before using the potion. Watch its health before and after each dose.|Pick an easy-to-recognize doorway or patch of road. Remember that spot before calling a friend inside.|Keep a friendly unit nearby. Prepare a room first so you know where you are trying to lead the guest.|Look for a summoned enemy. Compare what Fluder can learn about a target with a move that can disrupt a summon.|Choose one large enemy and a quiet area around it. Mark it before trying the release move.|Stand near one enemy and an open patch behind your own line. Try the research and desk actions separately.|Pick an empty patch near a foe. Watch where the larvae appear before closing the nest.|Have a friendly unit wait near the bartender. Set up the bar, then check who can receive a tonic.|Choose open ground behind the front line. Find the stove before trying to serve anyone.|Choose a place at the edge of your group. Set up a picket there before trying the shield drill.|Pick a stretch of road with room for another unit. Compare reading the trail with marking a safe way through.|Choose an open spot away from the main fight. Watch where the informant or shelter appears.""".split('|')
assert len(heroexamples)==45
# These stills were identified in the official episode galleries. Context views are explicitly labeled.
shots={7:('s2-6-3','Sebas pauses in the alley where he finds Tsuare.'),34:('s1-3-4','Nemu stays beside her older sister Enri in the protective light.'),35:('s2-6-4','Sebas holds the injured Tsuare after finding her in the capital.'),43:('s3-3-1','Agu sits between Enri and a larger goblin in the forest story.'),42:('s3-11-5','Jugem stands beside Enri as Carne faces the prince’s troops.'),28:('s2-3-2','Zenberu raises his weapon during the lake alliance story.'),31:('s2-1-6','The Green Claw brothers appear together at the lake.'),58:('s3-8-4','Arche raises her staff in the arena.'),59:('s3-8-3','Hekkeran watches his opponent during the arena fight.'),77:('s3-8-6','Imina draws her bow in the arena.'),80:('s3-8-5','Roberdyck raises a glowing circle during Foresight’s fight.'),63:('s2-8-1','Gagaran sits between two companions in red cloaks.'),108:('s2-12-1','Demiurge wears the blue mask of Jaldabaoth.'),161:('s3-10-4','King Ramposa sits beside Gazef during the debate about war.'),163:('s3-11-1','Barbro rides at the head of his troops.'),166:('s2-12-3','Zero raises a fist to fight in the capital.'),133:('s1-3-5','A Death Knight raises its weapon during the Carne raid.'),140:('s3-13-3','A towering Dark Young stands above the army on the plains.'),151:('s1-4-5','The shining angel appears during Nigun’s confrontation with Ainz.'),83:('s3-5-5','A troll reaches over the village wall in the Carne attack. This is the danger facing the village, not a portrait of Gu.'),8:('s1-11-4','The Treasury encounter in season 1. Look for the uniform and peaked cap.'),173:('s2-3-5','Rank after rank of skeletons confronts the lake tribes. This picture shows the troops in Iguva’s campaign.'),15:('s2-4-4','Find the small pink guardian with a halo above the twins. That is Victim beside Demiurge and Cocytus.'),57:('s3-9-2','Jircniv is at the left. The large knight beside him is Baziwood Peshmel.'),73:('s2-11-4','Look to either side of Lakyus, in blue at the center. The matching scouts beside her are Tina and Tia.'),74:('s2-11-4','The two scouts flanking Lakyus are Tia and Tina. Look at their matching outfits and the different colors in their hair.'),167:('s2-9-3','The hooded fighter on the right is Succulent. Cocco Doll stands at the left.'),172:('s2-9-3','Cocco Doll is the man on the left with the narrow beard. Succulent stands beside him.'),26:('s3-4-5','Aura and Ainz ride together in the forest. Follow the silhouette from the beast’s head to the two riders.'),27:('s3-4-5','The forest expedition gives Aura a reason to bring her beasts. This picture shows the mounted party, not a portrait of Quadracile.')}
bank={}
def imagefile(key):
 if key not in bank:
  p=dest/(key+'.webp');assert p.exists(),key
  bank[key]='data:image/webp;base64,'+base64.b64encode(p.read_bytes()).decode()
 return 'art-'+key
def anime(i,se,ep,context):
 k={148:6,149:29,196:1,198:4}.get(i,i)
 if k in portraits:
  link=host+portraits[k][1];return figure(imagefile('p'+str(k)),E(cat[k]['name'])+' · Official anime character art. Follow the full figure to see the outfit, then look at the smaller views for details. '+cite(link,'Official character sheet'))
 if i in shots:
  key,cap=shots[i];a,b,_=map(int,key[1:].split('-'));return figure(imagefile(key),E(cap)+' · '+cite(epurl(a,b),f'Season {a}, episode {b}'))
 a,b,n,alt,_,_,_=eras[context]
 return figure(imagefile(f's{a}-{b}-{n}'),E(alt)+' · <b>Story setting.</b> This picture shows the world around this entry. '+cite(epurl(a,b),f'Season {a}, episode {b}'))
def ctx(i,se,ep):
 if se==1:return 0 if ep<=4 else 1 if ep<=7 else 2 if ep<=9 else 3
 if se==2:return 4 if ep<=3 else 5 if ep<=5 else 6 if ep<=10 else 7
 if se==3:return 8 if ep<=5 else 9 if ep<=8 else 10 if ep<=10 else 11
 if 178<=i<=186 or 145<=i<=146 or i in (46,154):return 8
 if 173<=i<=177 or i==55:return 4
 if i in (66,105,151,189,190,191,192):return 0
 if i in (53,150,160,187,188):return 11
 if 109<=i<=123:return [8,2,8,11,4,10,6,9,0,7,4,10,8,8,8][i-109]
 return 3 if i<45 or i>=195 else 9
units={r[1]:{m[0]:m[4] for m in r[2]} for r in parse((work/'wiki-units.w3u').read_bytes())[1]}
gallery={}
for d in s.select('#gallery details'):
 if d.summary and d.img:gallery.setdefault(d.summary.get_text(' ',strip=True).casefold(),d)
cities={n.get_text(' ',strip=True):n for n in s.select('#residents h4')}
directory=defaultdict(list); pages=[]
def linkpage(n,title,g,slugid,body,sub=''):
 directory[g].append((title,slugid,sub))
 pages.append(f'<section class="chapter character-page" id="{slugid}" aria-labelledby="title-{slugid}"><a class="back-index" href="#character-wiki">← Find a character</a><h1 id="title-{slugid}">{E(title)}</h1><p class="lead">{E(g)}'+(' · '+E(sub) if sub else '')+'</p>'+body+'<p>'+ln('character-wiki','Back to the character index')+'</p></section>')
def inspect_img(i,name):
 d=gallery.get(name.casefold())
 if not d:return ''
 im=d.img
 if not im.get('id'):im['id']='model-photo-'+str(i)
 if not d.get('id'):d['id']='model-gallery-'+str(i)
 return h('Recognize this unit in Warcraft')+figure(im['id'],'Warcraft III model of '+E(name)+'. Start with the standing view. Then compare the outline and the item in its hands as it turns or acts. '+ln(d['id'],'Open the model gallery entry.'))
def officermoves(i):
 book=s.find(id=f'folio-{i}-1'); pg=book.summary.get_text(' ',strip=True)
 cards=book.select(':scope > article.spell')[:2]
 gate='Guardians and officers' if i<=8 else 'Pleiades' if i<=14 else 'Court and allies '+str(1+(i-15)//7)
 out=h('Try two skills yourself')+para(heroexamples[i])+steps((['Type <code>-ainz</code> to select Ainz. Type <code>-book 1</code> to put Death magic on his command card.'] if not i else [f'Type <code>-summon</code> and choose <b>{gate}</b>, then <b>{E(names[i])}</b>. Click the officer on the ground and check the name in the bottom panel.',f'Open <b>Character folio</b> and choose <b>{E(pg)}</b>. Check the first two buttons against the names below.']))
 for c in cards:
  key=c.h5.kbd.get_text(strip=True); title=c['data-entry'];how=c.select('p')[1].get_text(' ',strip=True).split('How to use it.')[-1].strip()
  out+='<h3>'+E(title)+'</h3>'+para(E(how))+para('<b>What to watch for.</b> '+E(c.p.get_text(' ',strip=True)))+para(E(c.small.get_text(' ',strip=True))+'. '+ln(c['id'],'Read this skill’s full game card.'))
 out+=para('If pressing a key types a letter, close the chat line and click the spell button with the mouse. If a different spell fires, check the name above the portrait and reopen the set.')
 return out+h('All skill sets')+para('Open a set to see all four buttons, how to aim them, and how long they take to come back.')+'<ul class="booklinks">'+''.join('<li>'+ln(b['id'],b.summary.get_text(' ',strip=True))+'</li>' for b in s.select('[id^="folio-'+str(i)+'-"]') if b.name=='details')+'</ul>'
def notes_for(n):
 return [(li.strong.get_text(' ',strip=True),li.get_text(' ',strip=True).partition('·')[2].strip()) for li in n.find_next_sibling('ul').select('li') if li.strong]
def registersteps(i,r,city):
 shell={1:'Court',2:'Cities',3:'Legions'}[r['group']]
 return steps([f'Type <code>-lab</code>. In the register, click the <b>{shell}</b> tab. Use the search box or the list to find <b>{E(r["name"])}</b>.', 'Leave the destination on <b>Training floor</b>. Choose <b>Allied</b> as the side. Set the count to one, then press <b>Summon x1</b> and click <b>Close</b>. Click the new unit on the floor and check its name below the battlefield.'])
def citymoves(i,r,hd):
 detail=hd.find_parent('details');name=r['name'];loc=detail.summary.get_text(' ',strip=True)
 out=h('Practice the two city skills')+para('To see this person at home, open <code>-cities</code>, choose <b>'+E(loc)+'</b>, and look for the resident by name. To operate a practice copy yourself, follow these steps.')+registersteps(i,r,True)
 for idx,(title,tip) in enumerate(notes_for(hd)):
  q=rows[units[r['raw']]['uabi'].split(',')[idx]]
  assert q['Ncl2']==0
  kind=int(re.search(r'call SaveInteger\(udg_NzLedger,'+str(-12100-r['city'])+','+str(2+idx)+r',(-?\d+)\)',j)[1]) if re.search(r'call SaveInteger\(udg_NzLedger,'+str(-12100-r['city'])+','+str(2+idx)+r',(-?\d+)\)',j) else None
  castsFoe=kind<=5 if kind is not None else any(w in tip.lower() for w in ('enemy','enemies','shots','strikes','six times'))
  setup='Put one hostile specimen nearby. Give the caster room to act. The copy finds the nearest valid foe when you press the button.' if castsFoe else 'For a healing test, let the copy lose some health first. For a shield or a summon, leave space around it. On the training floor this button starts from the caster.'
  out+='<h3>'+E(title)+'</h3>'+para(setup)+para('Select '+E(name)+', then click <b>'+E(title)+'</b> or press <kbd>'+E(q['ahky'])+'</kbd> once. The button acts immediately. '+E(tip))
 return out+para('In the actual city, residents choose who needs help or which foe is close. A practice copy uses the simpler training-floor rules above. '+ln(hd['id'],'Read the city entry.'))
def othermoves(i,r):
 records=[rows[a] for a in units.get(r['raw'],{}).get('uabi','').split(',') if a in rows and a.startswith(('Pf','Pg'))]
 out=h('Try this unit in Warcraft')+registersteps(i,r,False)
 if records:
  for q in records:
   tip=q['aub1'].split('—')[-1].strip();simple=tip.split('Cooldown')[0].strip();name=q['anam'];setup='Place one hostile unit on open ground. Aim at its feet and watch its health or movement.' if 'allies' not in tip and 'reinforcement' not in tip and 'decoy' not in tip else 'Leave an open space near your allies. Aim there and watch for the shield, helper, or copy described below.'
   out+='<h3>'+E(name)+'</h3>'+para(setup)+para('Click <b>'+E(name)+'</b> on the selected unit’s command card, then left-click the ground. '+E(simple)+' '+E('Ready again in '+str(int(q.get('acdn',0)))+' seconds.'))
 else:
  msg=('In Model gallery, use Idle, Walk, Attack, and the cast previews to inspect the pose. Use the main officer page for the campaign character’s own skill sets.' if i>=195 else 'Use the practice copy to recognize the worker’s clothes and tools. For a working resident, visit the district itself and follow a worker on a normal day.' if 109<=i<=123 else 'Check the command card on this particular copy. To inspect an icon, rest the pointer on it and read the name and target. A passive skill works by itself. If the card shows Attack, place a hostile specimen nearby and order one attack to see the unit’s normal reach.')
  out+=para(msg)
 if i in (148,149,196,198):out+=para(ln('character-'+slug(cat[{148:6,149:29,196:1,198:4}[i]]['name']),'Open the main officer and all 48 skills.'))
 return out+para('Use <code>-lab exit</code> to bring Ainz back to the place he entered from.')
def catpages():
 seen=set()
 for i,r in enumerate(cat):
  name=r['name'];id='character-'+slug(name);extra='';dupe=id in seen
  if dupe:extra='Separate register entry';id+='-'+slug(r['raw'])
  seen.add(id);hd=cities.get(name) if r['city'] else None
  if hd and not hd.get('id'):hd['id']='city-resident-'+str(i)
  g='Ainz and the 44 officers' if i<=44 else 'City residents and fighters' if hd or 161<=i<=172 else 'Regional workers' if 109<=i<=123 else 'Model workshop' if i>=195 else 'Story characters, troops, and creatures'
  if i in stories:se,ep,who,story=stories[i]
  else:
   se=ep=0;role=r['note'].split('|')[-1].strip()
   if hd:who=hd.find_next_sibling('p').get_text(' ',strip=True);story='This is a local role created for the map. In the early anime, named heroes share the world with ordinary villagers, guards, and workers. Here you can meet this resident in '+hd.find_parent('details').summary.get_text(' ',strip=True)+'.'
   elif 109<=i<=123:who=name+' is a local worker. Look for the '+role+' in the model gallery to recognize this occupation.';story='The map gives this job to a worker in its settlements. The early anime supplies the setting. The worker’s route and equipment are part of the game.'
   elif i>=195:who='This entry displays a model in the fitting room. Use it to compare a pose, outfit, or animation against another model.';story='This is a workshop display used to study Warcraft models.'
   else:who=f'The summoning register lists {name} as “{role}.” You can place this unit on the practice floor and compare it with other units from its group.';story='This entry represents a unit or a type of fighter. The early story connection is shown in the picture below. The name on the practice register identifies the version you can use in this map.'
  co=ctx(i,se,ep)
  body=h('Who is this?')+para(E(who))+anime(i,se,ep,co)+h('In seasons 1–3')+para(E(story)+((' '+cite(epurl(se,ep),f'Visit the official season {se}, episode {ep} page.')) if se else ''))
  if dupe:body+=para('The register has two units with this name. This page covers the additional specimen. '+ln('character-'+slug(name),'Open the main entry.'))
  if i<=44:body+=officermoves(i)
  elif hd:body+=citymoves(i,r,hd)
  else:body+=othermoves(i,r)
  body+=inspect_img(i,name)
  linkpage(i,name,g,id,body,extra or (hd.find_parent('details').summary.get_text(' ',strip=True) if hd else ''))
  if hd:after(hd.find_next_sibling('ul'),para(ln(id,'Open '+name+'’s wiki page.')))
  if i<=44:
   old=s.find(id=f'officer-{i}');after(old.summary,para(ln(id,'Meet '+name+' and try the first two skills.'))) if old and old.summary else None
 for a in s.select('#people-wiki a[href^="#officer-"]'):
  i=int(a['href'].split('-')[-1]);a['href']='#character-'+slug(names[i])
def townpages():
 for t in s.select('#towns details[id^=town-]'):
  num=int(t['id'].split('-')[1]);name=t.summary.get_text(' ',strip=True).split('. ',1)[1];fields=[v.strip(' ·') for v in t.p.get_text('|',strip=True).split('|')];gate,street,product,roles=fields[1::2];entries=[]
  for k,role in enumerate(roles.split(', ')):
   id=f'local-{num}-{k+1}';title=role[:1].upper()+role[1:];fn=['meets visitors at the gate','works the local land or supply site','moves goods or records through town'][k];body=h('Where to find this person')+para(f'The {E(role)} {fn} in {E(name)}. The town’s gate is called {E(gate)}. Its street is {E(street)}, and its local work includes {E(product)}.')+h('Follow one working day')+steps([f'Type <code>-borough {num}</code>. Watch for the flash on the minimap. Look for {E(gate)}, then follow the street inward. This command lets you find the place while Ainz stays where he is.', ['Look at the gate around five in the morning on the game clock. The watch comes to its post. Check again after eight at night, when the households go indoors.','Look outside the gate around five in the morning on the game clock. Follow the worker toward the farm or work site. Check the market around eleven, then look for deliveries around four.','Watch the street around eleven in the morning on the game clock. Find where goods change hands. Check again near four for deliveries, then after eight as households go home.'][k],f'Open <code>-envoys</code>, choose {E(name)}, choose a free officer, and send aid. Read who comes to the gate. Compare the greeting with the ordinary day you just watched.'])+para('These residents have daily jobs in the simulation. Their part is to work and react. You give orders to the visiting officer. '+ln(t['id'],'Read the gate, street, and local work together.'))+h('Where the show fits')+para('This is a local job written for the Warcraft town. It gives you someone to follow between the larger events of seasons 1–3.')
   scene=next((k for k in (0,1,6,10,4) if any(v in name.lower() for v in {0:['carne'],1:['e-rantel'],6:['re-estize'],10:['arwintar'],4:['claw','eye','tusk','fang','tail']}[k])),None)
   if scene is not None:
    ss,ep,shot,alt,*_=eras[scene];body+=figure(imagefile(f's{ss}-{ep}-{shot}'),E(alt)+' · This is an anime scene from the surrounding story. The named job and its daily schedule belong to the Warcraft town. '+cite(epurl(ss,ep),f'Season {ss}, episode {ep}'))
   if t.img:
    if not t.img.get('id'):t.img['id']='ward-photo-'+str(num)
    body+=figure(t.img['id'],'In-game view of '+E(name)+'. Look for the meeting point between the street and the gate. This is a town view shared by its workers.')
   entries.append(ln(id,title));linkpage(num,title+' of '+name,'People at the 50 town gates',id,body,name)
  after(t.p,para('Meet the people here. '+' · '.join(entries)))

