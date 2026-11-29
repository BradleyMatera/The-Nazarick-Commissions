from common import *
from episodes import episodes,choices
from acts import acts,cast
from html import escape as h
from build import modes,tips
import base64
def render():
 old=guide.read_text(encoding='utf8')
 if '<!-- streets-start -->' in old:
  a=old.index('<!-- streets-start -->');b=old.index('<!-- streets-end -->')+len('<!-- streets-end -->');old=old[:a]+old[b:]
 old=re.sub(r'<nav>.*?</nav>','<nav><a href="#play">Play the anime</a><a href="#commands">Commands</a><a href="#streets">City residents</a><a href="#orders">Dispatch</a><a href="#districts">District map</a><a href="#councils">Councils</a><a href="#roster">Roster</a></nav>',old,count=1,flags=re.S)
 chart=base64.b64encode((D/'regional-chart.png').read_bytes()).decode()
 old=re.sub(r'(<div class="atlas-map"><img [^>]*?src="data:image/png;base64,)[^"]+',lambda m:m[1]+chart,old,count=1)
 old=old.replace('width="449" height="481"','width="481" height="481"')
 sc=(stage/'war3map.j').read_text(encoding='utf8')
 offsets=re.findall(r"set post=CreateUnit\(Player\(PLAYER_NEUTRAL_PASSIVE\),'nvil',NzRegionX\((\d+)\)\+\((-?\d+)\.\),NzRegionY\(\d+\)\+\((-?\d+)\.\),235\.\)",sc)
 for rr,dx,dy in offsets:
  r=int(rr);x=centers[r][0]+int(dx);y=centers[r][1]+int(dy)
  old=re.sub(r'(href="#region-'+str(r+1)+r'"[^>]*?style=")left:[0-9.]+%;top:[0-9.]+%',lambda m:m[1]+f'left:{(x+30720)/614.4:.2f}%;top:{(30720-y)/614.4:.2f}%',old)
 zones=json.loads((D/'zones.json').read_text())
 body=['<!-- streets-start --><h2 id="play">Play the anime as Ainz</h2><p>Start at the surface of Nazarick. Type <code>-anime</code> and choose a season, or enter <code>-episode 1</code> to go straight to Carne. Each entry below is a playable adaptation of an early-season turning point. Local dialogue, stages and alternate rulings are original to the map. The open world keeps running during the chronicle.</p><p>Bring the companions you want beside Ainz before opening the gate. Officers deployed on commissions stay in their districts. Each encounter supplies its own witnesses and opponents, including temporary portrayals of people who also appear in the sandbox. Use your usual grimoire, units and commands in the encounter. Read <code>-objective</code> if you lose the trail.</p><p>In escorts, defeat the attackers and approach within 850 of your witness so they can join you. Lead them to the green destination marker. If the streets are crowded, wait there for them to catch up. In battles and duels, defeat the whole hostile company, including reinforcements. Protect your witness and keep Ainz alive. Once the objective is complete, open <code>-anime</code> for the two rulings. The relief ruling leaves a local attendant who heals Ainz. The military ruling leaves a sentry who wards him. Nearby residents remember their district’s most recent ruling. Continue exploring or use <code>-next</code>.</p>']
 for ep,(season,r,n,mode,guest,foe,brief,end) in enumerate(episodes,1):
  if ep in (1,5,9):body.append(f'<h3>Season {season}</h3>')
  c1,c2=choices[ep-1];body.append(f'<details><summary>{ep}. {h(n)} · {h(sites[r][0])}</summary><p>{h(brief)} {h(acts[ep][4]) if ep in acts else ""}</p><p>Accompanying figure: {h(cast[ep][1])}. Your ruling: {h(c1)} or {h(c2)}.</p><code>-episode {ep}</code></details>')
 body.append('''<h3>Replay, reset or keep playing</h3><p><code>-replay</code> returns to the opening of the current or most recently selected encounter. Choosing another episode replaces the encounter in progress. Resolving a replay replaces that episode’s previous ruling and post. <code>-resetanime</code> opens the reset menu; clearing the chronicle removes its actors, posts, rulings and completion history. Your sandbox armies, commissions and world economy carry on. For a completely fresh start, open <code>-reset</code>, choose <strong>Restart the whole map</strong>, and confirm.</p><p>The sequence follows the Carne and cemetery incidents, the Blood Valkyrie, the lizardmen, the capital disturbance, the Worker expedition and the Katze campaign. The outer districts have original local history within this setting. <a href="https://www.crunchyroll.com/news/guides/2024/11/8/overlord-watch-order">Crunchyroll’s arc and season guide</a> · <a href="https://yenpress.com/series/overlord">Publisher’s original volume sequence</a>.</p><h2 id="commands">Command directory</h2><p>Type <code>-cmds</code>, <code>-commands</code> or <code>-help</code> in Warcraft chat. The Nazarick command menu and the F9 quest log also point to these controls.</p>''')
 for v in json.loads((D/'commands.json').read_text()):body.append('<p>'+h(v)+'</p>')
 body.append('''<h2 id="streets">Neighborhoods and city residents</h2><p>Type <code>-cities</code> to travel to a named neighborhood or look up a resident. The resident page includes travel, both arts and a practice opponent. Residents walk between their posts, use support arts on injured neighbors, and respond to nearby hostiles. Survey and supply services can be requested in person. A district under export restrictions calls its porters back to their posts.</p>''')
 for r,(name,*_) in enumerate(sites):
  body.append('<details><summary>'+h(name)+'</summary><p>'+h(' · '.join(z[1] for z in zones if z[0]==r))+'</p>')
  for place,n,model,job,a,b in people:
   if place!=r:continue
   body.append('<h4>'+h(n)+'</h4><p>'+h(job)+'</p><ul>')
   for title,mode,power,cd in (a,b):
    meaning={'field':f'{power} ward on self and {int(power*.65)} on the protected ally','guard':f'{power} maximum health for the guard','reveal':'1,200 sight radius','slow':f'{power} impact damage','six':f'{power} total nominal damage across six strikes','volley':f'{power} total nominal damage across three missiles','supply':f'{power} local stores'}.get(mode,str(power))
    body.append(f'<li><strong>{h(title)}</strong> — {tips[modes.index(mode)]}. {h(meaning)}. {cd}s cooldown.</li>')
   body.append('</ul>')
  body.append('</details>')
 street_photo=base64.b64encode((D/'E-Rantel.png').read_bytes()).decode('ascii')
 body.append('<figure><img width="880" height="493" style="max-width:100%;height:auto" src="data:image/png;base64,'+street_photo+'" alt="E-Rantel in Warcraft III. A guild runner stands near the fountain as Lizie casts Restorative Draught."><figcaption>E-Rantel, inside the citadel. Lizie treats a guild runner at the fountain during an in-game test.</figcaption></figure>')
 body.append('<details><summary>Find these systems in World Editor</summary><p>Open the Terrain Editor at E-Rantel and use the unit layer to select the houses, walls and guild buildings individually. Their custom unit IDs begin with <code>tH</code>. The Import Manager lists their meshes and masonry material under <code>Townscape</code>.</p><p>In the Object Editor, look up a city art by the name on its spell card. In the Trigger Editor, select the map name to open the custom JASS script. Search for <code>TownResolve</code> for city spell effects, <code>EntThink</code> for follower decisions, <code>DCVisit</code> for commissions or <code>SagaPulse</code> for story objectives.</p></details>')
 body.append('<!-- streets-end -->')
 old=old.replace('<h2 id="orders">',''.join(body)+'<h2 id="orders">',1)
 (D/'field-guide.html').write_text(old,encoding='utf8')
if __name__=='__main__':render()

