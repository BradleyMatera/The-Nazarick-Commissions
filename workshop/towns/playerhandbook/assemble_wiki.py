from wiki_builder import *
import reading_trails
rewrite_start();rewrite_pictures();reading_trails.main()
# Correct the command wording against TownCast, which chooses the training copy's target.
for key,old,new in [('learn-residents','Use Watch bow on a foe. For Frontier first aid, pick a hurt friendly unit.','Move Brita near the hostile unit and press Watch bow. The practice copy picks its foe. Let Brita herself lose health, then press Frontier first aid. The copy treats herself.'),('learn-sanctum','Aim at the hostile unit.','Move Brita close to the hostile and press Watch bow once. The practice copy picks the nearest foe.'),('learn-court','watch them learn nothing from a fight','miss what they do in a fight')]:
 for x in s.find(id=key).find_all(string=True):
  if old in x:x.replace_with(x.replace(old,new))
for x in s.find_all(string=lambda x:x and ('to Ally' in x or 'side to Ally' in x)):
 if x.parent.name!='script':x.replace_with(x.replace('to Ally','to Allied'))
catpages();townpages()
def section(key,title,content):
 return f'<section class="chapter" id="{key}" aria-labelledby="title-{key}"><h1 id="title-{key}">{title}</h1>'+content+'</section>'
def render_list():
 groups=[]
 for g,entries in directory.items():
  cols=''.join(f'<li data-who="{E((title+" "+sub+" "+g).lower(),quote=True)}">'+ln(key,title)+(f' <small>{E(sub)}</small>' if sub else '')+'</li>' for title,key,sub in sorted(entries,key=lambda r:r[0].casefold()))
  groups.append('<section class="who-group"><h2>'+E(g)+'</h2><ul class="who-list">'+cols+'</ul></section>')
 return ''.join(groups)
index=section('character-wiki','Find a character', '<p class="lead">Look up someone you met in the show or on the map. Each page explains who they are, where to find them, and one thing you can try yourself.</p><p>Start with '+ln('character-cocytus','Cocytus at the lake')+', '+ln('character-brita','Brita’s bow and first aid')+', or '+ln('character-enri-emmot','Enri and her goblins')+'. These entries contain story spoilers through season 3.</p><label for="char-query"><b>Find a name, job, or home</b></label><input type="search" id="char-query" placeholder="Try Climb, Carne, or gate" autocomplete="off"><p id="who-count" aria-live="polite"></p>'+render_list())
main=s.select_one('main');append(main,index+''.join(pages))
after(s.select_one('#chapters a[href="#people-wiki"]'),'<a href="#character-wiki">Find a character</a>')
after(s.select_one('#people-wiki .lead'),para(ln('character-wiki','Browse every character, unit, and town worker.')))
for d in s.select('#gallery details'):
 if not d.summary:continue
 name=d.summary.get_text(' ',strip=True);key='character-'+slug(name)
 if any(key==t[1] for g in directory.values() for t in g):after(d.summary,para(ln(key,'Read the character page and practice lesson.')))
# Give each documentary picture a specific point of entry in place and a useful next action.
for fig in s.select('#regions figure, #field figure'):
 if not fig.figcaption:continue
 cap=fig.figcaption.get_text(' ',strip=True);c=cap.lower()
 if ' - ' in cap:
  tip='Find the small signal arm first. Its position and the color hanging from it tell you how the post received its visitor. Compare this frame with the next state before sending a different officer.'
 elif any(w in c for w in ('shrine','council','drill','ferry','smokehouse')):
  tip='Find the place named above. Look from the work area toward the route by the water. Imagine a visitor arriving there. Use the Great Lake district entry to see which person comes out to greet that visitor.'
 elif any(w in c for w in ('imperial','knight','arwintar','audience','academy','arena','exchange')):
  tip='Find the main gathering place in this view of Arwintar. Follow the approach someone on foot would use. Then compare this stop with the next one. A visitor to the emperor meets different people from a visitor to the supply court.'
 elif any(w in c for w in ('scripture','hospice','sanctuary','avenue','archive')):
  tip='Start with the approach to the building or road named above. Look for the space where a visitor would have to stop. Read the district’s reception for the officer you plan to bring, then compare it with the reply in game.'
 elif any(w in c for w in ('forest','clearing','goblin','ridge','hollow','herb')):
  tip='Follow the open path between the trees with your eyes. That opening gives a visitor a way in. Compare the next forest view and notice which paths lead to work sites and which lead to creatures’ territory.'
 else:continue
 append(fig.figcaption,' '+tip)
css="""
.reader-lesson {margin:2rem 0 2.4rem}.reader-lesson li,.character-page li {margin:.55em 0}.reader-check {padding:.75em 1em;border-left:4px solid #b19253;background:rgba(168,147,95,.13)}.shotframe {position:relative}.shotframe img {display:block;width:100%;height:auto}.sight{position:absolute;pointer-events:none;border:3px solid #ffe068;border-radius:5px;box-shadow:0 0 0 2px #382608;box-sizing:border-box}.castpic img{max-height:440px;object-fit:contain}.castpic:has(img[data-copy^="art-p"]) img{background:#d9d4c5}.who-list,.booklinks{columns:2;column-gap:2rem}.who-list li,.booklinks li{break-inside:avoid;margin:.5em 0}.who-list small{display:block}.back-index{display:inline-block;margin:0 0 1rem}#char-query{display:block;width:min(100%,32rem);font:inherit;padding:.65em;margin:.55em 0}#who-count{min-height:1.5em}.who-group[hidden],.who-list li[hidden]{display:none!important}@media(max-width:630px){.who-list,.booklinks{columns:1}.sight{border-width:2px}}"""
from first_play_lessons import update
update(s,lesson,after)
from spell_card_art import attach as attach_spell_art
attach_spell_art(s)
from guide_portraits import attach as attach_portraits
attach_portraits(s)
from officer_film_guide import attach as attach_officer_films
attach_officer_films(s)
for node in s.find_all(string=True):
 if node.parent.name in ('script','style'):continue
 old=str(node)
 new=old.replace('open the Reliquary and select','choose the Court tab and select').replace('open the Reliquary, select','choose the Court tab, select').replace('Its Practice control restores health, mana, and equipped spell cooldowns.', 'In the register, choose Trial controls, then Restore health, mana and cooldowns.')
 if new!=old:node.replace_with(new)
s.style.append(css)
old=s.find('script');js=old.string
assert 'a.hash===\'#\'+last' in js
js=js.replace("a.hash==='#'+last","(a.hash==='#'+last||page.classList.contains('character-page')&&a.hash==='#character-wiki')").replace("heading=t;kind=2;","heading=t;kind=(n.tagName==='H1'&&page.classList.contains('character-page'))?9:2;")
extra="""
const input=document.getElementById('char-query'), groups=[...document.querySelectorAll('.who-group')];
function filterCharacters(){const q=input.value.toLowerCase().trim().split(/\\s+/).filter(Boolean);let total=0;for(const group of groups){let n=0;for(const item of group.querySelectorAll('[data-who]')){const match=q.every(w=>item.dataset.who.includes(w));item.hidden=!match;if(match)n++;}group.hidden=n===0;total+=n;}document.getElementById('who-count').textContent=total?total+' matching entries. Choose a name to open its page.':'No matches. Try just a first name or a town.';}
input.addEventListener('input',filterCharacters);filterCharacters();
for(const img of document.querySelectorAll('img[data-copy]')){const src=document.getElementById(img.dataset.copy);if(src)img.src=src.getAttribute('src');}
"""
old.string=js.replace("route(Boolean(location.hash));",extra+"\nroute(Boolean(location.hash));")
# Images are stored once. Every figure resolves offline, including pictures reached through deep links.
lib=s.new_tag('div',attrs={'hidden':'','aria-hidden':'true'});s.body.insert(0,lib)
for k,v in bank.items():lib.append(s.new_tag('img',attrs={'id':'art-'+k,'alt':'','src':v,'loading':'lazy'}))
path=work/'cast-guide.html';path.write_text(str(s),encoding='utf8');print(len(pages),len(bank),path.stat().st_size)
