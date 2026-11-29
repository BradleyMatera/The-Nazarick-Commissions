from ground import *
def add_boroughs(placed,add,wall,gates,paint,kdt,terrain,main,little,crofts,districts):
 seats=[('Re-Robel',680,True),('Re-Uroval',615,True),('E-Asenal',800,False),('Re-Beauleuror',725,False),('Re-Blumrushur',690,False),('E-Raevel',790,False),('E-Pespel',670,False),('Debone',620,False),('Kalinsha',625,False)]
 for n,r,port in seats:
  cx,cy=mapped(places[n]);road=np.minimum(main,little)
  wx=lambda rad,theta:(cx+rad*math.cos(theta),cy+rad*math.sin(theta))
  # Align two gate openings to different approach roads, and keep the seaward face open.
  vals=[]
  for turn in range(0,360,5):
   t=math.radians(turn);q=idx(*wx(r,t));q1=idx(*wx(r+250,t))
   if terrain[q]&64 or terrain[q1]&64:continue
   vals.append((road[q]+road[q1]*.6,t))
  if not vals:continue
  v1=min(vals)[1];delta=lambda a,b:abs(math.atan2(math.sin(a-b),math.cos(a-b)))
  v2=min([(s+60*abs(math.pi-delta(v1,t)),t) for s,t in vals if delta(v1,t)>math.pi*.55],default=(0,v1+math.pi))[1]
  style='LogCurtain' if n=='Debone' else 'KingdomCurtain'
  cnt=0
  for j in range(16):
   t=(j+.5)*math.tau/16
   if min(delta(t,v1),delta(t,v2))<.27:continue
   left,right=wx(r,j*math.tau/16),wx(r,(j+1)*math.tau/16);x,y=(np.array(left)+right)/2
   if terrain[idx(x,y)]&64 or (port and terrain[idx(*wx(r+180,t))]&64):continue
   theta=math.atan2(right[1]-left[1],right[0]-left[0])
   cnt+=int(wall(style,x,y,theta,math.dist(left,right)+4))
  for t in (v1,v2):
   x,y=wx(r,t)
   if not terrain[idx(x,y)]&64 and kdt.query((x,y))[0]>160:
    add('CarneWatchgate' if style=='LogCurtain' else 'MarchGate',x,y,math.degrees(t)+90,.72)
    gates.append([n,x,y])
   for d in (r+175,r,r-175,r-350):
    gx,gy=wx(d,t);paint(dab(gx,gy,122)<1,0 if style=='LogCurtain' else 6)
  def vacant(x,y,clear):
   return not terrain[idx(x,y)]&64 and kdt.query((x,y))[0]>clear and not any(math.dist((x,y),p[1:3])<clear for p in placed)
  for j in range(10):
   t=(j+.3)*math.tau/10
   if min(delta(t,v1),delta(t,v2))<.32:continue
   x,y=wx(r*.64,t)
   if not vacant(x,y,215):continue
   add('RoadHamlet',x,y,math.degrees(t)+80,.77 if j%3 else .94)
  for j in range(7):
   t=(j+.13)*math.tau/7
   if min(delta(t,v1),delta(t,v2))<.45:continue
   x,y=wx(r+285,t)
   if not vacant(x,y,285) or road[idx(x,y)]<180:continue
   sx,sy=math.cos(t),math.sin(t);u=(X-x)*sx+(Y-y)*sy;v=(Y-y)*sx-(X-x)*sy
   mask=(abs(u)<190)&(abs(v)<127)
   if np.any(terrain[mask]&64):continue
   add('TerraceOrchard' if j%4==0 else 'HarvestStrips',x,y,math.degrees(t),.86);paint(mask,11);crofts.append((x,y))
  districts.append([n,cnt])

