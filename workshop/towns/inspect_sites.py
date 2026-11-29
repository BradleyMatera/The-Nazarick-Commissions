from common import *
s=base('war3map.j').decode()
for par,raw,m in parse(base('war3map.w3u'))[1]:
 if raw.startswith('LN'):print(raw,[v for k,t,l,p,v,e in m if k=='unam'])
for raw,x,y in re.findall(r"CreateUnit\(\s*p,\s*'(\w{4})',\s*(-?[\d.]+),\s*(-?[\d.]+)",s):
 if (float(x)+3750)**2+(float(y)+3710)**2<1700**2:print(raw,x,y)

