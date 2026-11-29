from pathlib import Path
import math,re,struct
def arrange(script,pathing):
 coords=lambda axis:[float(v) for v in re.findall(r'return (-?\d+)\.',re.search('function NzRegion'+axis+r' takes.*?endfunction',script,re.S)[0])]
 centers=list(zip(coords('X'),coords('Y')))[:15]
 w,h=struct.unpack_from('<II',pathing,8);ox=-w*16;oy=-h*16
 def land(x,y):
  tx,ty=int((x-ox)//32),int((y-oy)//32)
  return 0<=tx<w and 0<=ty<h and not(pathing[16+ty*w+tx]&2)
 hostiles=[]
 for m in re.finditer(r'function Create(?:Units|Buildings)ForPlayer([0-9]+) takes.*?endfunction',script,re.S):
  if int(m[1]) in {4,5}:continue
  for x,y in re.findall(r"CreateUnit\(\s*p,\s*'\w{4}',\s*(-?[\d.]+),\s*(-?[\d.]+)",m[0]):hostiles.append((float(x),float(y)))
 offsets=[]
 for r,(cx,cy) in enumerate(centers):
  choices=[]
  for dist in [1300,1600,1900,2200,2550,2900,3250]:
   for a in range(0,360,15):
    dx=round(dist*math.cos(math.radians(a))/32)*32;dy=round(dist*math.sin(math.radians(a))/32)*32
    x,y=cx+dx,cy+dy
    if any(math.hypot(x-ex,y-ey)<dist+1150 for n,(ex,ey) in enumerate(centers) if n!=r):continue
    tiles=[land(x+tx,y+ty) for tx in range(-650,700,64) for ty in range(-260,580,64)]
    if not all(tiles):continue
    clearance=min(math.hypot(x-ex,y-ey) for ex,ey in hostiles)
    choices.append((min(clearance,2900)-dist*.27+55*math.cos(math.radians(a-[60,165,135,270,45,225,225,30,315,70,65,120,140,210,300][r])),-dist,dx,dy))
  if not choices:raise ValueError((r,cx,cy))
  _,_,dx,dy=max(choices);offsets.append((dx,dy))
 return offsets
