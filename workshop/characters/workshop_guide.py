from vault_compile import *
from html import escape
from base64 import b64encode
from PIL import ImageFont
import io
def gallery(tag):
 evidence=C/tag
 def card(n,caption):
  with Image.open((C/'OrdersBench' if n=='0_stand.png' else evidence)/n) as im:
   b=io.BytesIO();im.convert('RGB').save(b,format='JPEG',quality=92);uri='data:image/jpeg;base64,'+b64encode(b.getvalue()).decode()
  return '<figure><img style="max-width:100%;height:auto" width="880" src="'+uri+'" alt="'+escape(caption,quote=True)+'"><figcaption>'+escape(caption)+'</figcaption></figure>'
 book=json.loads((L/'catalog.json').read_text());m=json.loads((A/'native-pass.json').read_text());refs=json.loads((A/'native.json').read_text())
 text='''<!-- sanctum-open --><section id="sanctum"><h2>Sovereign Sanctum</h2><p>Click <strong>Sanctum</strong> above the battlefield, or select the Sovereign Threshold near Ainz’s starting position. The gate records where Ainz stood, then brings him alone to the southwest island. <strong>Return</strong> brings him back to that location. Chat shortcuts are <code>-lab</code> and <code>-lab exit</code>.</p>
 <p>The Reliquary holds the court and the model workshop. The Embassy lists city residents and regional workers. The Menagerie holds armies and monsters. Each building opens the relevant register. Select <strong>All</strong> to see the whole collection. Type part of a name and press <strong>Search</strong>. Select a row to see its role, set allegiance and batch size, then press <strong>Summon</strong>.</p>
 <p>The default destination is the training floor. The destination button and the Astral Dispatch Orrery can send a batch to any of the 15 regional centers, or to the entry beacon. Allies belong to the orange player, hostiles fight for the neutral hostile player and civilians appear as neutral passive. The register tracks up to 96 living specimens across the room and the outside world.</p>
 <p>The Crucible offers an enduring damage target and reports total hits and damage. Practice restores health, mana and equipped ability cooldowns. Floor reset removes local specimens. Recalling deployed units has a separate confirmation. The same desk also opens the season guide, command directory and independent guardian dispatch board.</p>
 <h3>Character workshop</h3><p>Search <strong>wardrobe study</strong> for Albedo or <strong>armor study</strong> for Cocytus. Search <strong>Warcraft</strong> for their base meshes. For a campaign fitting, choose <strong>Trial controls → Campaign wardrobe</strong> and select a guardian. You can restore both original appearances there. These two detailed studies use the Reforged HD renderer.</p>'''
 text+=card('0_stand.png','The in-game register filtered to Albedo.')+card('1_stand.png','The testing ground on the southwest shelf.')
 text+='<table><thead><tr><th>Study</th><th>Starting mesh</th><th>Base triangles</th><th>Study triangles</th><th>Native bones</th></tr></thead><tbody>'
 for name,ref in [('Albedo','Sorceress'),('Cocytus','Crypt Lord')]:
  v=m[name];text+=f'<tr><td>{name}</td><td>{ref}</td><td>{v["nativeDetailTriangles"]:,}</td><td>{v["total"]:,}</td><td>{v["bones"]}</td></tr>'
 text+='''</tbody></table><p>Counts cover close-range living surfaces. Each model contains four levels of detail. The source meshes, skin weights, facial motions, attack timing, camera and attachment points come from the installed game. The fitting adds or reshapes physical surfaces. The Albedo study has a jointed gown, horn ridges, waist-mounted feather vanes and gold bodice piping. The Cocytus study has a narrowed abdomen, elongated mandibles, a second pair of arms, icy shoulder spines and blades. His current gait retains the Crypt Lord’s low stance.</p>'''
 for n,cap in [('2_stand.png','Warcraft Sorceress and Albedo, standing.'),('2_cast.png','Sorceress and Albedo in their native attack motion.'),('3_stand.png','Warcraft Crypt Lord and Cocytus, standing.'),('3_cast.png','Crypt Lord and Cocytus in their native attack motion.'),('6_stand.png','Albedo in profile.'),('7_stand.png','Cocytus in profile.')]:text+=card(n,cap)
 text+='<details><summary>Installed Warcraft III geometry reference</summary><p>Living triangles are counted per detail level. Corpse, organ, skeleton and burrow geometry are excluded. The bone count includes the model’s native facial and equipment bones.</p><table><tr><th>Model</th><th>LOD 0</th><th>LOD 1</th><th>LOD 2</th><th>LOD 3</th><th>Bones</th></tr>'
 for n,d in sorted(refs.items()):
  bins=[sum(g['t'] for g in d['geo'] if g['lod']==j and not any(x in g['name'].lower() for x in ('organs','skeleton','corpse','burrow'))) for j in range(4)]
  text+=f'<tr><td>{escape(n)}</td>'+''.join(f'<td>{t:,}</td>' for t in bins+[len(d['bones'])])+'</tr>'
 text+='</table></details><details><summary>Summoning register · '+str(len(book))+' entries</summary><ul>'
 text+=''.join('<li>'+escape(v['name'])+' — '+escape(v['note'])+'</li>' for v in book)
 text+='''</ul></details><p>The register includes the existing map roster, additional early-season characters and troop roles, and four workshop entries. Supplemental units reuse fitting models and abilities. Minor and unseen roles have map-specific visual interpretations.</p><p>The quick trial entry draws on Valve’s <a href="https://www.dota2.com/reborn/part1/">Demo Hero</a>. Character references include the official <a href="https://overlord-anime.com/_season1/character.html">first-season lineup</a> and <a href="https://overlord-anime.com/_season2/character/">early-season character directory</a>.</p></section><!-- sanctum-close -->'''
 g=guide.read_text(encoding='utf8');g=re.sub(r'<!-- sanctum-open -->.*?<!-- sanctum-close -->','',g,flags=re.S);g=g.replace('</nav>','<a href="#sanctum">Sovereign Sanctum</a></nav>',1) if 'href="#sanctum"' not in g else g
 at=g.find('</nav>');g=g[:at+6]+text+g[at+6:] if at>=0 else g.replace('</body>',text+'</body>');(L/'guide.html').write_text(g,encoding='utf8')
if __name__=='__main__':gallery(sys.argv[1])

