from charter_build import archive,src,out,title,regions,members,warrants

from html import escape as h
from commission_atlas import atlas

import re



script=(out/'war3map.j').read_text()

entries={int(num):int(talent) for num,talent in re.findall(r'SaveInteger\(udg_NzLedger,-11400,(\d+),(\d+)\)',script)}

talents={int(num):text for num,text in re.findall(r'SaveStr\(udg_NzLedger,-11401,(\d+),"([^"]+)"\)',script)}

assert len(entries)==len(members)==44

def names(ids):

    return ', '.join(members[n-1]['name'] for n in map(int,ids.split(',')) if n) or 'No special penalty'

districts=[]

for ix,(head,jobs) in enumerate(regions,1):

    place,office,_,favored,feared,aid,levy=head

    group='Anime-linked theater' if ix<=9 else 'Original frontier theater'

    sequence=''.join(f'<li><strong>{h(label)}</strong>. {h(brief)}</li>' for kind,label,brief,news in jobs)

    districts.append(f'<details id="region-{ix}"><summary>{ix}. {h(place)}</summary><p class="meta">{group} · {h(office)}</p><ol>{sequence}</ol><dl><dt>Relief charter</dt><dd>{h(aid)}</dd><dt>Forced levy</dt><dd>{h(levy)}</dd><dt>Local confidence bonus</dt><dd>{h(names(favored))}</dd><dt>Local confidence penalty</dt><dd>{h(names(feared))}</dd></dl></details>')

roster=''.join(f'<tr><td>{ix}</td><td>{h(m["name"])}</td><td>{h(talents[entries[ix]].replace(": ",". ",1))}</td></tr>' for ix,m in enumerate(members,1))

body='''<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>The Nazarick Commissions • Field Guide</title><style>

*{box-sizing:border-box}body{max-width:56rem;margin:0 auto;padding:2rem clamp(1rem,5vw,3.5rem) 5rem;background:#faf6ec;color:#272219;font:1.05rem/1.56 Georgia,serif}h1,h2{line-height:1.18;color:#492f28}h1{font-size:clamp(2.3rem,6vw,3.6rem);margin:.3em 0}h2{margin:1.8em 0 .5em}a{color:#7a3528;text-underline-offset:.15em}nav{border-block:1px solid #af9474;padding:.7rem 0}nav a{margin-right:1em}code{background:#ede4d3;padding:.12em .3em}details{border-bottom:1px solid #cebea6;padding:.65rem .25rem}summary{cursor:pointer;font-weight:bold}dt{font-weight:bold}dd{margin:0 0 .55em}li{margin-bottom:.5em}table{width:100%;border-collapse:collapse}td,th{padding:.4em;text-align:left;border-bottom:1px solid #cebea6;vertical-align:top}.meta{color:#625244}

</style><h1>The Nazarick Commissions</h1><p>Field guide for Ainz Ooal Gown</p><nav><a href="#orders">Orders</a><a href="#districts">Districts</a><a href="#councils">Season councils</a><a href="#roster">Officer roster</a></nav>

<h2 id="orders">Your first three orders</h2>

<ol><li>Type <code>-send 10 1 aid</code> to send Lupusregina to Carne. She treats injured villagers, escorts a traveler from the treeline and helps drill the watch. You can move Ainz immediately.</li><li>Type <code>-send 4 5 aid</code> to give Cocytus his own command at the Great Lake. He can finish the district’s three chapters while Lupusregina is still in the field. Try <code>-assignments</code> to see where everyone is.</li><li>After Carne reports that its third chapter is complete, type <code>-rally 1</code> to bring its surviving auxiliaries to Ainz. Send Lupusregina or a different officer back to Carne for a standing assignment.</li></ol>

<p><code>-dispatch</code> opens the full command board from anywhere. Select a district to read reports, locate its field office, appoint an officer, recall them, rally reserves or change the mandate for their next report. You can also speak to the field office on the surface. <code>-send OFFICER DISTRICT aid</code> grants a relief charter. Replace <code>aid</code> with <code>levy</code> to requisition soldiers. <code>-recall 10</code> recalls Lupusregina alone. The 15 districts each support one officer, and each of the 44 officers can hold one appointment at a time.</p>

<p>Officers take their field skills with them. A scout must reach two lookouts, a healer attends the patient, and escorts must get the protected traveler to their destination. An officer who finishes all three chapters returns to Ainz. Casualties or a failed journey can interrupt a commission. Completed chapters stay on the regional ledger, so you can send a replacement. A mass muster or floor change leaves officers at their posts.</p>

<h2>What the kingdoms remember</h2><p>Officers and mandates both affect the outcome. Cocytus earns extra trust on the lake, while deploying Demiurge there carries a local penalty. A successful charter can bring villagers to the liaison, add stores and attract volunteers. A forced levy draws more soldiers immediately, spends local supplies and sends residents into shelter. Each seat keeps a diplomatic score. At +10, its merchants recognize preferred traders. At −12, they impose export restrictions. Carne and E-Rantel report to the royal seat, so a levy in one can affect merchants in the others.</p>

<p>After a district’s three chapters, send any available officer back on standing duty. Relief adds two stores and heals friendly or neutral patients within 720 game units for up to 650 life each. Field medics heal up to 950 life, bodyguards ward the patients they treat, scouts reveal the office’s perimeter, and quartermasters add four stores. Envoys earn extra trust. Recruitment spends two stores for up to two auxiliaries (three with drill or interdiction training) when the district holds at least three stores and has fewer than six living reserves. The first duty cycle comes due after 25 game seconds and later cycles every 90 seconds. The officer must be at the office. Replacing them preserves the district’s schedule. Chapter rewards and council musters can build a larger garrison, up to 24 local slots. Rallying transfers those same soldiers to Ainz.</p>

<h2 id="districts">District orders and reactions</h2><p>Open a district to read its chapter briefs and see who earns local trust. The trust adjustments influence both mandates. A friendly officer can soften resistance to a levy.</p>'''+''.join(districts)+'''

<h2 id="councils">Three season councils</h2><p>Type <code>-councils</code> to see which decisions are ready. Each council accepts one ruling. These are original decisions Ainz can make against the background of the first three seasons.</p>

<h3>Season 1 · The Blood Valkyrie inquiry</h3><p>Complete chapter one in Tob and chapter two in Slane. Sanctuary opens a roadside hospice that heals nearby wounded troops. Sealing the perimeter places permanent observation zones at both offices. The arc draws on the attack on Carne, Momon’s activity around E-Rantel, and the confrontation with Shalltear. <a href="https://overlord-anime.com/_season1/story.html">Official season one episode guide</a>.</p>

<h3>Season 2 · The demonic disturbance</h3><p>Complete chapter two in both Re-Estize and Nazarick. Open shelter lanes for survivors or raise a night cordon whose guards patrol the capital. The lake commissions follow the lizardmen’s defense and Cocytus’s responsibility for the survivors. Royal missions take inspiration from Sebas, Tsuare and Eight Fingers. <a href="https://www.crunchyroll.com/watch/GR5VWGMDR/departure">Departure</a> · <a href="https://yenpress.com/titles/9780316397629-overlord-vol-5-light-novel">The Men of the Kingdom</a>.</p>

<h3>Season 3 · The Katze muster</h3><p>Complete chapter two in both Arwintar and Katze. A civilian crossing sends a supply convoy with a further three stores due on arrival. Field banners muster four auxiliaries immediately and replenish one every 120 seconds when fewer than four remain in reserve. Carne’s watch, the Worker intrusion and the imperial road play out in their own districts. You decide what happens before the armies settle the outcome. <a href="https://www.crunchyroll.com/watch/G63KKE9Z6/butterfly-entangled-in-a-spiders-web">Butterfly Entangled in a Spider’s Web</a> · <a href="https://www.crunchyroll.com/watch/GYEXXD3Q6/another-battle">Another Battle</a>.</p>

<p>The district missions, officer postings and political choices are original material for this scenario. Roble, the highlands, Argland, the Dragon Kingdom, Abelion and Evasha have original local disputes set in the same period. Their commissions leave later conquests out of the timeline.</p>

<h2 id="roster">Officer numbers and field specialties</h2><p>Every officer retains their existing combat folio. Their commission specialty adds a particular advantage during field work.</p><table><thead><tr><th scope="col">#</th><th scope="col">Officer</th><th scope="col">Field specialty</th></tr></thead><tbody>'''+roster+'''</tbody></table><p><a href="../Overlord%20-%20The%20Field%20Companies/Field%20Companies%20Guide.html">Field company encounters and local map survey</a> · <a href="../Overlord%20-%20Court%20of%20Nazarick/Court%20of%20Nazarick%20Field%20Guide.html">Companion combat folios</a></p></html>'''

body=body.replace(districts[0],atlas(out,script,regions)+districts[0],1)
guide=out/'Commission Field Guide.html'

guide.write_text(body,encoding='utf-8')



