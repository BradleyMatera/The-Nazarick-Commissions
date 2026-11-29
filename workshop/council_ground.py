import math,struct,re
def tracks(script,sites,data):
 coords=lambda axis:[float(v) for v in re.findall(r'return (-?\d+)\.',re.search('function NzRegion'+axis+r' takes.*?endfunction',script,re.S)[0])]
 centers=list(zip(coords('X'),coords('Y')))
 b=bytearray(data);off=13
 for _ in range(2):off+=4+4*struct.unpack_from('<I',b,off)[0]
 w,h,ox,oy=struct.unpack_from('<IIff',b,off);off+=16
 assert len(b)==off+w*h*7
 for r,(sx,sy) in enumerate(sites):
  cx,cy=centers[r];x,y=cx+sx,cy+sy
  tile=[1,6,15,2,2,6,6,7,6,8,3,8,1,12,15][r]
  for ax,ay,bx,by in [(0,0,155,130),(155,130,520,320),(0,0,-190,140),(-190,140,-450,295)]:
   steps=math.ceil(math.hypot(ax-bx,ay-by)/36)
   for k in range(steps+1):
    px=x+ax+(bx-ax)*k/steps;py=y+ay+(by-ay)*k/steps
    for ix in range(round((px-ox)/128)-1,round((px-ox)/128)+2):
     for iy in range(round((py-oy)/128)-1,round((py-oy)/128)+2):
      at=off+7*(iy*w+ix)+4
      if math.hypot(ox+ix*128-px,oy+iy*128-py)<=105 and not(b[at]&64):b[at]=(b[at]&240)|tile
 return bytes(b)
