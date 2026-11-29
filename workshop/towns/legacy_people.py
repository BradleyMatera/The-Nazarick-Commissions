from common import *
s=base('war3map.j').decode()
for m in re.finditer(r'function CreateUnitsForPlayer(\d+) takes.*?endfunction',s,re.S):
 for handle,raw,x,y in re.findall(r"set (gg_unit_\w+|u) = CreateUnit\( p, '([A-Z]\w{3})', (-?[\d.]+), (-?[\d.]+)",m[0]):
  x,y=float(x),float(y);r=min(range(15),key=lambda j:math.hypot(x-centers[j][0],y-centers[j][1]))
  if int(m[1])!=5:print(m[1],r,handle,raw,round(x),round(y))

