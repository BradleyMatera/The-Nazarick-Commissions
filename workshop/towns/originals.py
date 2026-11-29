from common import *
from collections import Counter
wts=base('war3map.wts').decode(errors='replace').replace('\r','')
labels={int(a):b.strip() for a,b in re.findall(r'STRING (\d+)[^\n]*\n(?:[^{]*?)\{\n(.*?)\n\}',wts,re.S)}
def name(v):return labels.get(int(v[8:]),v) if isinstance(v,str) and v.startswith('TRIGSTR_') else str(v)
rows={p:m for p,raw,m in parse(base('war3map.w3u'))[0]}
s=base('war3map.j').decode()
for unit,items in rows.items():
 vals=[name(v) for k,t,l,ptr,v,e in items if k in ('unam','upro')]
 if unit[0].isupper() and vals:print(unit,' | '.join(vals)[:115])

