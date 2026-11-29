from exp_build import *
from html import escape
from urllib.parse import quote
import csv
from retinue_release import install
qa=src.parents[2]/'CustomMapData'/'NazarickTests'
folder=src.parents[2]/title
def entry(tag,key):
 p=qa/f'{tag}_{key}.txt'
 if not p.is_file():return ''
 return re.search(r'call Preload\( "(.*?)" \)',p.read_text(errors='replace'))[1]
intro="""<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Field Companies | Expedition guide</title><style>body{margin:3rem auto;max-width:58rem;padding:0 1.1rem;background:#162022;color:#f4eddd;font:17px/1.6 Georgia,serif}h1,h2,th{color:#efd49d}a,code{color:#a4dfcc}table{border-collapse:collapse;width:100%}td,th{padding:.55rem;text-align:left;border-bottom:1px solid #50615f;vertical-align:top}h1{font-size:2.5em;line-height:1.1}</style>
<h1>The Field Companies</h1><p>Type <code>-summon</code> to bring a companion to Ainz. Use <code>-atlas</code> to travel to a district below. Type <code>-operation</code> to ping its field post. Approach with one of the listed escorts and repeat the command, or select the post. <code>-orders</code> gives the next objective and its location. <code>-withdraw</code> releases the current assignment so you can restart it. Completed operations last for the match.</p>
<figure style="margin:1.2rem 0"><img src="Field%20gestures.gif" alt="Pestonya tending, Fenn tracking, Enri signaling and Agu scouting" style="width:100%;max-width:760px"><figcaption>Four of the new work gestures, rendered from the playable models.</figcaption></figure><h2>Four places to take your party</h2>"""
ops=[('Carne Village','The Granary Watch','Meet the granary steward, then head to the palisade. Defeat two raids. Enri and Jugem together post two temporary pickets at the start. Four goblin volunteers join your army permanently when you win.'),
('Great Lake','The Reedwater Crossing','The envoy starts badly hurt. Bring a healer, restore at least half the envoy’s health, then walk to the far-bank healer. Stay close enough for the envoy to follow. Zaryusu and Crusch together protect the crossing with a ward and faster movement. Two marsh guards join you on arrival.'),
('Re-Estize','The Unmarked Door','The kitchen keeper has two witnesses to move. Lead them west to the safe house and protect them from pursuit. Sebas and Tsuare together ward both travelers. Once open, the shelter restores up to 500 health to nearby friendly units every 12 seconds. A lost witness sends you back to the post to regroup.'),
('Great Forest of Tob','The Missing Trail','Take a scout to the three lookouts in order. Hamsuke and Agu together reveal the ravine ahead. Two survivors return to the trailhead and the district receives eight stores. Every 90 seconds the route brings two more, up to capacity, while the district is below mobilization.')]
def make(tags):
 body=intro
 for s,(district,name,desc) in enumerate(ops,1):
  body+=f'<h3>{name} · {district}</h3><p>{desc}</p><p><small>Eligible escorts include '+', '.join(escape(members[i-1]['name']) for i in teams[s])+'.</small></p>'
 body+='''<h2>What informed the operations</h2><p>In Carne, Enri’s goblins take turns protecting the village, training its watch and doing fieldwork. That division of labor inspired the granary and its pickets. <a href="https://www.crunchyroll.com/watch/GR24PZD86/carne-village-once-more">Carne Village Once More</a></p><p>Zaryusu’s appeal to the other tribes and the chiefs’ council inspired an operation in which getting an envoy across the lake matters as much as fighting. <a href="https://www.crunchyroll.com/watch/GR5VWGMDR/departure">Departure</a> · <a href="https://www.crunchyroll.com/watch/G2XU0J59Q/lizard-men-gathering">Lizard Men, Gathering</a></p><p>Sebas’s decision to protect an injured stranger inspired the capital shelter. The four missions, rewards, work gestures and companion combinations are original scenarios for this map. <a href="https://www.crunchyroll.com/watch/G7PU40WN8/those-who-pick-up-those-who-are-picked-up">Those Who Pick Up, Those Who Are Picked Up</a></p>
<h2>Escort field trials</h2><p>Each trial enrolled one companion with Ainz and checked for premature casts during a quiet interval. The next event introduced an injured ally, a visible enemy, or a summoned enemy. The table shows the first spell Warcraft actually fired in the recorded successful trial. These tests exercise the starting folio under a particular condition. The last column gives the original assignment text that appears when this companion leads an operation.</p><table><tr><th>Companion</th><th>Situation</th><th>First spell</th><th>At the post</th></tr>'''
 notes=dict(line.split("|",1) for line in (out/"dispatches.txt").read_text(encoding="utf8").splitlines())
 for j in range(19,45):
  log=next((s for t in reversed(tags) if (s:=entry(t,'unit'+str(j))).startswith('PASS ')),None)
  assert log,(j,'no successful field evidence')
  raw=int(re.search(r'first (\d+)',log)[1]).to_bytes(4,'big').decode('ascii')
  idx=next(k for k in range(8) if spellid(j-1,k)==raw)
  stimulus='Critical ally' if j in [19,30,33,34,35,40,41] else 'Hostile summon' if j==36 else 'Hostile contact'
  body+=f'<tr><td>{escape(members[j-1]["name"])}</td><td>{stimulus}</td><td>{escape(kits[j-1]["moves"][idx][0])}</td><td>{escape(notes[str(j)])}</td></tr>'
 body+="</table><h2>Mixed patrols</h2><p>Every group moved with Ainz before meeting two enemies and a badly hurt ally. The game recorded spell effects, escort status and distance from Ainz. A focused cast landed on or near Ainz's designated opponent.</p><table><tr><th>Patrol</th><th>Cast and stayed with Ainz</th><th>Focused casts</th></tr>"
 for n,group in enumerate([[19,21,25,38],[20,22,23,24],[26,29,30,31],[28,32,33,42],[34,35,36,37],[27,39,40,43],[41,44]],1):
  log=next((v for tag in reversed(tags) if (v:=entry(tag,'patrol'+str(n))) and re.match(r'(\d+)/\1 ',v)),None)
  assert log,(n,"mixed patrol incomplete")
  score=log.split(" ")[0];focus=re.search(r'focused casts (\d+)',log)[1]
  body+=f"<tr><td>{', '.join(escape(members[i-1]['name']) for i in group)}</td><td>{score}</td><td>{focus}</td></tr>"
 body+='''</table><p>Across these patrols and the follow-up encounter, the engine recorded five finishers that used marks set by a teammate. In an isolated handoff, Fenn marked the target and Zaryusu used the opening while his own marking skill was recovering. The Sous-Chef held the mana tonic at full reserves, then restored a depleted ally from 40 mana to approximately 595. The shelter restored 500 health, and the opened forest route added two stores.</p><h2>Mapmaking notes from your collection</h2><p>All 205 map files present at the start of the survey had a readable game script. LoaP Medieval Times has named delivery and workplace areas and 165 enter-region registration calls. DBZ Tribute Elite 2.3.1t packs 340 rectangle definitions into a 352 × 352 map. Boss Battle 1.11 separates boss spawns, artifact points and portals, and declares 2,900 imports. The field companies use named posts, short routes, and encounters that exist only while active. The 44 work animations extend the skeletal models already in the map.</p><p>The survey counts calls written in the script. A loop may create many more objects in play. Blank import counts mean there was no readable declaration at the standard archive path.</p><p><a href="Local%20map%20survey.csv">All local maps and measurements</a> · <a href="../Overlord%20-%20The%20Living%20Court/Living%20Court%20Field%20Guide.html">Escort and kingdom commands</a> · <a href="../Overlord%20-%20Court%20of%20Nazarick/Court%20of%20Nazarick%20Field%20Guide.html">Full companion folios</a></p></html>'''
 guide=out/'Field Companies Guide.html';guide.write_text(body,encoding='utf8');return guide
def verify():
 old,new=opened(src),opened(arc);a=out/'old.tmp';b=out/'new.tmp'
 assert extract(old,b'(listfile)',str(a),0);names=set(a.read_bytes().splitlines())
 touched={('Court\\'+m['raw']+'.mdx').lower().encode() for m in members}|{b'war3map.w3e',b'war3map.wts',b'war3map.wct',b'war3map.j'}
 for n in names-{b'(listfile)',b'(attributes)'}:
  assert extract(old,n,str(a),0) and extract(new,n,str(b),0),n
  if n.lower() in touched:
   assert a.read_bytes()!=b.read_bytes(),n
   expected=out/n.decode().replace('\\','/')
   assert expected.read_bytes()==b.read_bytes(),n
  else:assert a.read_bytes()==b.read_bytes(),n
 assert cl(old) and cl(new); assert 'function EXSpy' not in (out/'war3map.j').read_text()
 print(len(names),'archive names inspected')
if __name__=='__main__':
 import sys
 verify()
 if sys.argv[1:]:
  g=make(sys.argv[1:])
  for p in [g,out/'Local map survey.csv',out/'Field gestures.gif']:install(p,folder/p.name)
  install(arc,src.with_name(arc.name))
  print(src.with_name(arc.name),folder/g.name)

