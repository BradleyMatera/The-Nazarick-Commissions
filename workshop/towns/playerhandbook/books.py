from source import *
from html import escape as E
from plain import plain_tip,tactic
from page_notes import notes
j=(work/'war3map.j').read_text(encoding='utf8')
def fun(k):return re.search(r'^function '+k+r' takes .*?^endfunction',j,re.M|re.S)[0]
names={int(k):v for k,v in re.findall(r'i==(\d+) then\s+return "([^"]*)"',fun('NzName'))}
rows={r[1]:{m[0]:m[4] for m in r[2]} for r in parse((work/'war3map.w3a').read_bytes(),True)[1]}
nums={int(k):v for k,v in re.findall(r'i==(\d+) then\s+return \'([^\']+)\'',fun('NzRaw'))}
titles={int(k)-100:v for v,k in re.findall(r'call NzButton\(d,"([^"]+)",(1[01]\d)\)',fun('NzMenu'))}
def card(raw,identity):
    q=rows[raw];tip=q['aub1'].split('|n')[0];tip=re.sub(r'\|c[0-9a-fA-F]{8}|\|r','',tip).strip()
    assert 'TRIGSTR_' not in tip and tip,raw
    typ=q['Ncl2'];allowed=q.get('atar','').split(',')
    target='Takes effect when pressed' if typ==0 else ('Click a spot on the ground' if typ==2 else 'Click a unit or the ground' if typ==3 else 'Click an enemy' if 'enemy' in allowed and 'friend' not in allowed else 'Click an ally' if 'friend' in allowed and 'enemy' not in allowed else 'Click a unit')
    facts=[target,f"Ready again in {q['acdn']:g} seconds" if q['acdn'] else 'Ready again right away']
    if typ and q.get('aran',0):facts.append(f"Range {q['aran']:,.0f}")
    if q.get('amcs',0):facts.append(f"{q['amcs']:g} mana")
    easy=plain_tip(tip);use=tactic(tip,q['anam'],typ,target)
    how='Press '+q['ahky']+' or click the skill. '+(target[:1].upper()+target[1:]+'.' if typ else 'It starts right away.')
    extra='<p class="use"><b>Try it.</b> '+E(use)+'</p>' if use else ''
    info='<p><b>How to use it.</b> '+E(how)+'</p>'+extra
    stats='<details class="exact"><summary>Game card and numbers</summary><p>'+E(tip)+'</p><small>'+E(' · '.join(facts))+'</small></details>'
    return '<article class="spell" id="'+identity+'" data-entry="'+E(q['anam'],quote=True)+'"><h5><kbd>'+E(q['ahky'])+'</kbd> '+E(q['anam'])+'</h5><p>'+E(easy)+'</p>'+info+'<small>'+E(facts[1])+'</small>'+stats+'</article>'
def volumes(officer):
    if officer:
        s=fun('CourtLoad'+str(officer))
        labels={int(k)-100:v for k,v in re.findall(r'call SaveStr\(udg_NzLedger,\'[^\']+\',(\d+),"([^"]+)"\)',s)}
        ids={int(k):v for k,v in re.findall(r"call SaveInteger\(udg_NzLedger,'[^']+',(\d+),'([^']+)'\)",s)}
    else:labels=titles;ids=nums
    assert len(ids)==len(labels)*4,(officer,len(ids),len(labels))
    blocks=[]
    for num,title in sorted(labels.items()):
        ident=f'folio-{officer}-{num+1}';prefix=f'Page {num+1} · ' if not officer else ''
        blocks.append(f'<details id="{ident}"><summary>{E(prefix+title)}</summary>'+('' if officer else f'<p><b>{E(notes[num][0])}.</b> {E(notes[num][1])}</p><p>In chat, type <code>-book {num+1}</code> to equip these four spells.</p>')+''.join(card(ids[4*num+k],ident+'-'+str(k)) for k in range(4))+'</details>')
    return ''.join(blocks)
if __name__=='__main__':print(len(nums),len(titles),len(names),sum(volumes(n).count('class="spell"') for n in range(45)))

