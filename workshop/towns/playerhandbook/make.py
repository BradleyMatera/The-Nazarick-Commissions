from books import *
import lessons as L
from lessons import head,p,steps,tab,note,link,cards,cmd,detail
from reference import commands,trouble
import wiki,plain,people,places,wiki_extra
from io import BytesIO
import base64
from PIL import Image
s=soup()
import cityspeech,older
older.simplify(s)
city_count=cityspeech.improve(s)
assert city_count>100,city_count
def direct(h):
    for a in h.next_siblings:
        if isinstance(a,Tag):
            if a.name=='h2':return
            yield a
def html(nodes):return ''.join(map(str,nodes))
def body(k):return list(direct(s.find(id=k)))
def inner(k):return [a for a in s.find(id=k).find_all(recursive=False) if a.name!='h2']
def first_steps(n):
    return '<h3>'+n+'</h3>'
def clean_table(thing):return '<div class="scroll">'+str(thing)+'</div>'
def bare_tag(v):return v.get_text(' ',strip=True)
sections=[]
def chapter(k,group,title,sub,content):sections.append((k,group,title,sub,content))
def termdict(which):return {int(k):v for k,v in re.findall(r'(?:if|elseif) \w+==(\d+) then\s+return "([^"]*)"',fun(which))}
def section_link(k):return next(t for id,g,t,sub,content in sections if id==k)
legacy_styles=s.body.find('style').get_text()
# Extract the major regional expansions that earlier guides nested inside the Sanctum.
regional=[]
for k in ('three-towns','lake-and-empire','forest-scripture','fieldwork'):
    elt=s.find(id=k).extract();regional.append(elt)
# Keep the map prints, numbered pins and every district record at their original link targets.
roster_table=next(x for x in body('roster') if x.name=='table')
officers={int(c[0].text):[c[1].text,c[2].text] for row in roster_table.select('tbody tr') if (c:=row.select('td'))}
# Give each place a compact page entry instead of a six-column table with tiny photographs.
town_table=s.select_one('#town-charters table');town_rows=[]
for tr in town_table.select('tbody tr'):
    cells=tr.find_all('td',recursive=False);num=int(cells[0].text);name=bare_tag(cells[1].b)
    photo=cells[1].find('details').extract();cells[1].b.extract();gate=bare_tag(cells[1]);street,food,jobs=map(bare_tag,cells[2:5])
    town_rows.append(f'<details id="town-{num}"><summary>{num}. {E(name)}</summary>'+p(f'<b>Gate</b> · {E(gate)}<br><b>Street</b> · {E(street)}<br><b>Local production</b> · {E(food)}<br><b>Working residents</b> · {E(jobs)}')+p(E(places.walks[num-1]))+p(f'Find this gate with {cmd("-borough "+str(num))}.')+str(photo)+'</details>')
town_extra=[e for e in inner('town-charters') if e.name=='details' and not e.find('table')]
# Style the cover using an actual map capture.
thumb=Image.open(work/'stills/1-13-3.jpg').convert('RGB')
thumb.thumbnail((720,450),Image.Resampling.LANCZOS)
buf=BytesIO();thumb.save(buf,'JPEG',quality=87)
banner='data:image/jpeg;base64,'+base64.b64encode(buf.getvalue()).decode()
chapter('start','Getting started','Your first game','Start at Nazarick. Visit Carne. Give a guardian a job.',p('New to Warcraft? Ainz is the person you control. The little map in the bottom corner shows the world. Click a character to choose them. Right-click the ground to tell them where to go. You can start with one short trip.')+p('To open the map, go to Warcraft III’s custom games and choose <b>Overlord - The Nazarick Commissions</b> in the Download folder. If it is already open in World Editor, use <b>Test Map</b>. Once you see Ainz and the small map, begin below.')+L.start+p(link('screen-walk','See all five pictures of the Carne order →'))+cards([('lore','New to Overlord?','Meet Ainz and find out why Carne matters.'),('anime-wiki','Watch the story unfold','Explore the first three seasons in pictures.')]))
chapter('lore','The Overlord wiki','What is Overlord?','Meet the ruler of Nazarick and the people who live beyond its gates.',wiki.intro+wiki_extra.lore_words())
chapter('anime-wiki','The Overlord wiki','The anime in pictures','Explore twelve turning points from the first three seasons.',wiki.timeline())
chapter('people-wiki','The Overlord wiki','Who’s who','Meet the guardians, maids, villagers, and rulers.',wiki.people()+wiki_extra.extra_people())
chapter('places-wiki','The Overlord wiki','Kingdoms and places','Find out who lives where and why each place matters.',wiki.places_wiki())
chapter('screen-walk','Getting started','Send a guardian in pictures','Follow Cocytus from the town menu to his first visit.',wiki.picture_lesson())
chapter('controls' ,'Getting started','Controls and map numbers','How to enter an order, read its numbers, and find Ainz again.',wiki_extra.screen_key()+L.controls+plain.order_figure()+plain.quiz())
chapter('magic','Ainz and his court','Casting your first spell','Aim a spell, read its card, and switch pages in a fight.',L.magic+p(link('ainz-books','Open all 15 spell pages →')))
chapter('ainz-books','Ainz and his court','Ainz’s spellbook','All 60 equipped-page spells with their keys, targets, ranges, and cooldowns.',p('Choose a page to see its four skills. Search by spell name if you already know it. Open '+link('help','the glossary')+' for words such as radius, ward, and mana.')+volumes(0))
chapter('court','Ainz and his court','Officers, escorts, and armies','Call an officer, form a party, or bring district troops to Ainz.',L.court+head('Watch three officers work as a team')+p('Call Fenn, Zaryusu Shasha, and Nfirea Bareare. Have them stand near Ainz, then type <code>-escort</code>. Fenn can mark one enemy with <b>Scent the Prey</b>. Zaryusu can attack that marked enemy with <b>Frost Pain Lunge</b>. Nfirea can use <b>Emergency Dose</b> when a friend loses a lot of health. A mark is a signal that tells the team which enemy to focus on.')+p(link('officers','Find an officer’s number and skills →')))
roster=p('Pick a name to see the officer number, field specialty, and skill pages. The number stays the same for town jobs, district jobs, and recalls. A skill may appear on more than one page. The description and wait time below come from that version of the skill.')
for num,(name,job) in officers.items():
    job=re.sub(r'^([^.]+)\.\s*([a-z])',lambda m:m[1]+' · '+m[2].upper(),job)
    roster+=f'<details id="officer-{num}"><summary>{num}. {E(name)}</summary>'+p(E(people.profiles[num-1]))+p('<b>What this person does on a job</b> · '+E(job))+p('Open the officer’s Character folio and choose the page name shown below. The first four buttons are the skills on that page.')+volumes(num)+'</details>'
chapter('officers','Ainz and his court','Officer list and skills','Find all 44 officer numbers and look inside their combat folios.',roster)
st=body('play')
related=wiki_extra.related()
for ix,entry in enumerate([a for a in st if a.name=='details'],1):
    entry['id']='episode-'+str(ix)
    r=related[ix-1];entry.append(BS(p('Related places and people · '+link(r[0],r[1])+' · '+link(r[2],r[3])),'html.parser'))
    entry.append(BS(p(link('arc-'+str(ix),'See the anime still and learn why this scene matters.')),'html.parser'))
episodes=html([a for a in st if a.name in ('h3','details') and not a.get_text().startswith('Replay, reset')])+str(st[-1])
chapter('story','Playing the world','Anime episodes and resets','Follow the twelve encounters from seasons 1–3 and choose what happens next.',L.story+episodes)
chapter('travel','Playing the world','Travel and maps','Read the parchment, use a travel gate, or cross to Sea City.',L.travel+head('Three different places with numbers')+p('Town 26 is Sea City. Town 28 is the Dragon Kingdom gate across the water. The Dragon Kingdom is also district 13. Type <code>-visit 13</code> to reach the district. Then use <code>-borough 28</code> to mark the right gate. Walk Ainz to the mark. Type <code>-ferry</code> to cross. To come back, stand near the island gate and use the same command.')+html(x for x in inner('road-survey') if x.name!='p' or 'Enri' in x.text or 'Great Lake' in x.text))
chapter('towns','Playing the world','Town gates and daily life','Find the 50 town numbers and see what the watch, farmers, and traders do.',L.towns+plain.gate_diagram()+plain.clock_diagram()+html(town_extra)+head('Town register')+''.join(town_rows))
dis=body('districts')
chapter('districts','Playing the world','District jobs and councils','Run a longer assignment, raise reserves, and unlock political choices.',L.districts+head('Words you will see on job reports')+p('A <b>scout</b> goes ahead to look for danger. A <b>quartermaster</b> looks after supplies. A <b>drillmaster</b> trains troops. A <b>cordon</b> is a line of guards that limits where people can go. If a report says <b>interdiction</b>, someone is trying to stop a group or its supplies from getting through. A <b>palisade</b> is a tall wooden fence.')+head('Three orders you can try')+html([e for e in body('orders') if e.name in ('ol','p')])+head('What people remember')+html(direct(s.find('h2',string='What the kingdoms remember')))+html([e for e in dis if e.name not in ('style','p')])+head('Season councils')+html(body('councils')))
marketrows=[termdict(k) for k in ('NzRegionName','WorldExport','WorldImport','WorldTech')]
assert all(len(row)==15 for row in marketrows)
chapter('trade','Playing the world','Trade, supplies, and research','Move a shipment, improve local technology, or collect taxes.',L.market+head('Try a shipment with a real buyer')+p('Start in '+marketrows[0][0]+'. Check its store with <code>-talk</code>. Choose <b>Collect '+marketrows[1][0]+'</b> if it can spare a load. Travel to '+next(marketrows[0][n] for n in range(1,15) if marketrows[2][n]==marketrows[1][0])+', which asks for this cargo. Talk to that council and pick <b>Deliver '+marketrows[1][0]+'</b>. Now you have helped both ends of the trade route.')+head('Where to buy and deliver cargo')+tab(['District','Makes','Requests','Local research'],[[str(n+1)+'. '+E(marketrows[0][n])]+[E(v[n]) for v in marketrows[1:]] for n in range(15)]))
chapter('residents','Playing the world','Cities and resident skills','Look up neighborhood stops and the people who live there.',p('Type <code>-cities</code>. Choose a district, then a neighborhood or a resident. Read a resident’s two skills before using the practice option. For instance, look up Lizie in E-Rantel to see what she can do for a wounded ally. Open a district below for its neighborhoods and people.')+html([a for a in body('streets') if a.name!='p']))
chapter('regions','Playing the world','Regional walks and receptions','See how named towns, clans, and border posts receive each officer.',p('Pick a region to see its streets, camera stops, and officer reactions. These tables describe district visits. For a direct order to one town gate, use '+link('towns','Town gates and daily life')+'.')+''.join('<details id="'+el['id']+'"><summary>'+E(bare_tag(el.h2))+'</summary>'+html(x for x in el.find_all(recursive=False) if x.name!='h2')+'</details>' for el in regional[:3]))
chapter('field','Playing the world','Field operations and relief','Lead a party on a field mission or send supplies to a working post.',L.operations+note('Example: You send a guardian to help Slane. The report comes in. The guardian is at full health. When you try to use the healing beds, the workers keep the supplies. Nobody needs care yet. That is a successful check, even though the number of stores stays the same.')+html(x for x in regional[3].find_all(recursive=False) if x.name!='h2'))
chapter('tomb','Practice and exploration','Tomb floors and rewards','Visit the Ring destinations, finish deliveries, and earn treasury seals.',L.tomb)
san=inner('sanctum');idx=next(i for i,x in enumerate(san) if x.name=='h3')
chapter('sanctum','Practice and exploration','Sanctum and unit spawning','Create a test fight or send a batch of units to the world.',L.sanctum+p('The Field orders button also runs commands from the island. Choosing a field order returns Ainz to the recorded entry point first, so local orders use that location.'))
chapter('gallery','Practice and exploration','Character and equipment gallery','Look up portraits, weapon fittings, and how to inspect models in game.',head('How to read the pictures')+p('Each row shows what the same character looks like while standing, walking, attacking, or casting. Look at the hands first. A sword should turn with the hand that holds it. Then look at the feet and shoulders as the body moves. In the Sanctum, use <b>Grip view</b> to look from the side. Press <b>Full view</b> to step back.')+p('A <b>rig</b> is the hidden frame that makes a 3D character move. Its moving parts are called bones, even on a suit of armor. A <b>mesh</b> is the outer shape you see. It is made of tiny triangles. You can use the picture and spell names without knowing how many triangles a model has.')+html(san[idx:]))
chapter('command-list','Quick reference','Command directory','Find a chat command by task and see a working example.',commands)
chapter('help','Quick reference','Troubleshooting and glossary','Find out why an order failed or what a game term means.',trouble)
legacy={'town-charters':'towns','road-survey':'travel','play':'story','commands':'command-list','streets':'residents','orders':'districts','councils':'districts','roster':'officers','fieldwork':'field'}
def render():
    nav='';prev=None;arts=[]
    order=['start','screen-walk','controls','lore','anime-wiki','people-wiki','places-wiki','magic','ainz-books','court','officers','story','travel','towns','districts','trade','residents','regions','field','tomb','sanctum','gallery','command-list','help']
    sections.sort(key=lambda item:order.index(item[0]))
    assert len(sections)==len(order)
    for ix,(k,g,title,sub,c) in enumerate(sections):
        if g!=prev:nav+=f'<p>{E(g)}</p>';prev=g
        nav+=f'<a href="#{k}">{E(title)}</a>'
        a='<section class="chapter" id="'+k+'" aria-labelledby="title-'+k+'">'
        for old,new in legacy.items():
            if new==k:a+='<span id="'+old+'"></span>'
        if k=='start':a+=f'<div class="cover"><div><h1 id="title-start">The Nazarick<br>Commissions</h1><p>Player’s field guide &amp; Overlord wiki</p></div><img alt="Ainz in armor in the season one duel" src="{banner}"></div><p class="cover-credit">Anime still · Ainz in armor. <a href="https://overlord-anime.com/_season1/story.html?st=13">Season 1, episode 13</a>.</p><div class="quicklinks"><a href="#screen-walk">Learn with pictures</a><a href="#lore">Explore the Overlord wiki</a><a href="#command-list">Look up a command</a></div><h2>Your first game</h2>'
        else:a+=f'<h1 id="title-{k}">{E(title)}</h1><p class="lead">{E(sub)}</p>'
        a+=c+'<div class="pager">'
        if ix:a+=link(sections[ix-1][0],'← '+sections[ix-1][2])
        if ix+1<len(sections):a+=link(sections[ix+1][0],sections[ix+1][2]+' →')
        arts.append(a+'</div></section>')
    h='''<!doctype html><html lang="en"><head><meta charset="utf-8"><link rel="icon" href="data:,"><meta name="viewport" content="width=device-width,initial-scale=1"><title>The Nazarick Commissions | Field guide and Overlord wiki</title><style>'''+(work/'style.css').read_text()+legacy_styles+'''</style></head><body><a class="skip" href="#reading">Skip to guide</a>
<header class="mast"><a href="#start" aria-label="Return to the first game guide">Nazarick <span>/ Field guide</span></a><form id="find" role="search"><label class="sr" for="term">Search the field guide</label><input id="term" type="search" autocomplete="off" placeholder="Search spells, places, commands…" /><button type="submit">Search</button></form></header><div class="layout"><aside><button id="contents" aria-controls="chapters" aria-expanded="false">Chapters ▾</button><nav id="chapters" aria-label="Guide chapters">'''+nav+'''</nav></aside><main id="reading" tabindex="-1"><section id="results" hidden><h1>Search results</h1><p id="feedback" role="status"></p><div id="hits"></div><button id="more" hidden>Show more results</button></section>'''+''.join(arts)+'''</main></div><script>'''+(work/'guide.js').read_text(encoding='utf8')+'</script></body></html>'
    h=h.replace('<img ','<img loading="lazy" ').replace('loading="lazy" loading="lazy"','loading="lazy"')
    (work/'finished.html').write_text(h,encoding='utf8')
if __name__=='__main__':render()

