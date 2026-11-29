from books import *
from spell_artwork import audit
groups=[]
for actor in range(1,45):
    table={int(k):raw for k,raw in re.findall(r"call SaveInteger\(udg_NzLedger,'[^']+',(\d+),'([^']+)'\)",fun('CourtLoad'+str(actor)))}
    entries=[]
    for j in (0,1,2,3,44,45,46,47):
        raw=table[j];q=rows[raw];assert raw.startswith(('Rv','Rw')),raw
        tip=re.sub(r'\|c[0-9A-Fa-f]{8}|\|r','',q['aub1'].split('|n')[0])
        entries.append({'raw':raw,'name':q['anam'],'hint':tip,'actor':names[actor]})
    groups.append(entries)
(audit/'officer-plates.json').write_text(json.dumps(groups,ensure_ascii=False),encoding='utf8')

