from html import escape
from pathlib import Path
root=Path(__file__).resolve().parent
regions={}
for l in (root/'voices.tsv').read_text(encoding='utf8').splitlines():
    if '|' not in l:
        region=l
        regions[region]=[]
    else:
        n,sign,voice=l.split('|')
        regions[region].append((n,sign,voice))
import sys
sys.path.insert(0,str(root.parent))
from company_build import kits,members
def faces(rows,sign):
    return ', '.join(escape(kits[int(n)-1].get('name') or members[int(n)-1]['name']) for n,s,_ in rows if s==sign) or '—'
body='''<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>The Living Court | Field guide</title><style>
body{background:#161820;color:#efebdc;font:18px/1.58 Georgia,serif;max-width:56rem;margin:3rem auto;padding:0 1rem}h1,h2,th{color:#f3d89a}h1{font-size:2.8em;line-height:1.05}td,th{border-bottom:1px solid #52505b;text-align:left;padding:.55rem;vertical-align:top}code{color:#9ad9d2}a{color:#a9dcef}table{border-collapse:collapse}small{color:#d0c9bb}
</style><h1>The Living Court</h1><p>Field orders for Ainz and his traveling companions.</p>
<h2>Lead an escort</h2><p>Use <code>-summon</code> to choose one companion, use <code>-muster</code> to bring the court, or issue <code>-escort</code> to enlist nearby roster members. You can also select a companion and right-click Ainz. Move Ainz to lead. Fighters outside formation close the gap on foot. The escort takes positions around him and fights from the four spells currently on each command card. Switching a companion’s folio changes the options they can use.</p>
<p>Order Ainz to attack a unit to mark the party’s focus. Followers can also answer an attack on Ainz or a companion. They consider living, visible targets in range. Narberal can set up a conductor and discharge it. Lupusregina can interrupt her offensive role to treat an injured ally. Abilities that spend settlement stores, sacrifice an ally or recall the party stay under your control.</p>
<p>Give a companion a direct attack or spell order to take over briefly. Hold Position, Stop, Patrol, and ground movement orders detach that individual. Use <code>-standdown</code> to release everyone. Floor gates carry nearby allies. If someone falls behind on a different floor, summon them to your side.</p>
<h2>Enter a settlement</h2><p>Bring Enri to Carne and the villagers open the granary. Lead Shalltear to the Slane sanctuary and the sentries move to protect the novices. These are simulated encounters for this map. Residents identify a visible member near both the witness and Ainz, using the district’s order of precedence when several familiar faces arrive together. Pandora’s Actor can be mistaken for the form he wears.</p>
<p>Witnesses remember relief, cargo deliveries, forced levies, civilian deaths, road defense, treatment of injuries, dangerous magic, and provisioning. The nearby resident or steward must be alive. Reports of the same kind from one district have a 25-second interval. A familiar ally can strengthen a favorable report. A recent serious incident can make even a trusted visitor’s reception tense.</p>
<p>Select a resident to hear their account. Use <code>-standing</code> to read the receiving seat’s standing, trade terms and latest report. Carne, E-Rantel and the royal capital share dispatches. Other seats keep independent records. At +10 standing, a successful delivery earns 150 extra gold. At −12, the seat suspends exports and new charters. Bringing supplies or relief can repair the relationship. Standing runs from −30 to +30 for the match.</p>
<h2>Who attracts local attention</h2><table><thead><tr><th>District</th><th>Welcomed</th><th>Raises concern</th></tr></thead><tbody>'''
for reg,rows in regions.items():
    body+=f'<tr><th>{escape(reg)}</th><td>{faces(rows,"-")}</td><td>{faces(rows,"+")}</td></tr>'
body+='</tbody></table><p><a href="../Overlord%20-%20Court%20of%20Nazarick/Court%20of%20Nazarick%20Field%20Guide.html">Companion spell and folio reference</a></p></html>'
(root/'Living Court Field Guide.html').write_text(body,encoding='utf8')
