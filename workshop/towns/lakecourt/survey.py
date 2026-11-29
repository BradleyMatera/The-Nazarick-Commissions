from project import *
s=(inputs/'war3map.j').read_text(encoding='utf8')
from collections import Counter
for r in (4,5):
 cx,cy=centers[r]
 print('zone',r)
 place=[(u,round(float(x)-cx),round(float(y)-cy)) for u,x,y in re.findall(r"CreateUnit\(\s*(?:p|Player\([^)]+\)),\s*'(\w+)',\s*([-\d.]+),\s*([-\d.]+)",s) if math.hypot(float(x)-cx,float(y)-cy)<2800]
 print(Counter(u for u,x,y in place if not u.startswith(('tH','vS'))))
 print([(u,x,y) for u,x,y in place if not u.startswith(('tH','vS'))][:80])
 print([(s[m.start()-35:m.end()+70]).strip() for m in list(re.finditer(r"NzRegionX\("+str(r)+r"\)",s)) if 'CreateUnit' in s[m.start()-80:m.start()]][:11])

