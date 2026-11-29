"""Build a small, connected footpath graph from native terrain and object footprints.
The public attendants use it. Each edge is checked against the
walk map and shoreline before their collision with passing armies is disabled.
"""
from project import *
from scipy.ndimage import distance_transform_edt,label
from scipy.spatial.distance import cdist
from scipy.sparse.csgraph import shortest_path
import heapq
def model(path,r,goals):
 cx,cy=centers[r];col=(cx+30720)//32;row=(cy+30720)//32;sz=91
 x0=col-sz;y0=row-sz
 free=(path[y0:y0+2*sz+1,x0:x0+2*sz+1]&2)==0
 yy,xx=np.mgrid[:free.shape[0],:free.shape[1]];X=(xx+x0)*32+16-30720;Y=(yy+y0)*32+16-30720
 ground=np.frombuffer((out/'war3map.w3e').read_bytes()[-481*481*7:],np.uint8).reshape(481,481,7)
 free&=(ground[((Y+30720)//128),((X+30720)//128),4]&64)==0
 src=(inputs/'war3map.j').read_text(encoding='utf8')
 for typ,x,y in re.findall(r"CreateUnit\(\s*p,\s*'(h(?:tow|kee|cas|alt|bar|lum|bla|wtw|gtw|ctw))',\s*([-\d.]+),\s*([-\d.]+)",src):
  x=float(x);y=float(y)
  if abs(x-cx)<3000 and abs(y-cy)<3000:free&=((abs(X-x)>142)|(abs(Y-y)>142))
 layout=json.loads((work/'layout.json').read_text())
 for zone,n,x,y,off in layout['refits']:
  if zone!=r:continue
  if str(off) in layout['adjust']:n,x,y,_,_=layout['adjust'][str(off)]
  if n in ('SmokeRack','SignalColumn','DrumLookout'):size=44
  elif n in ('AudiencePalace','MagicalAcademy'):size=179
  else:size=83
  free &= (X-x)**2+(Y-y)**2 > size*size
 for zone,n,x,y,angle,scale in layout['extra']:
  if zone==r and n not in ('SedgeClump','ReedCanoe','FishWeir'):free&=(X-x)**2+(Y-y)**2>(65*scale)**2
 cc,num=label(free);largest=np.bincount(cc.ravel())[1:].argmax()+1;free&=cc==largest
 clearance=distance_transform_edt(free)
 def close(x,y,m):
  cost=np.where(clearance>=m,(X-x)**2+(Y-y)**2,1e20);v=np.unravel_index(cost.argmin(),cost.shape);assert cost[v]<550**2,(r,x,y,m);return tuple(map(int,v))
 def world(p):return (int(X[p]),int(Y[p]))
 anchors=[world(close(cx+dx,cy+dy,3.7)) for dx,dy in goals]
 ends=[close(x+(j-1)*48,y+j*22,1.65) for x,y in anchors for j in range(3)]
 safe=clearance>=1.25
 def visible(a,b):
  length=int(max(abs(a[0]-b[0]),abs(a[1]-b[1]))*4)+1
  yy=np.linspace(a[0],b[0],length).round().astype(int);xx=np.linspace(a[1],b[1],length).round().astype(int)
  return np.all(safe[yy,xx])
 def route(a,b):
  if visible(a,b):return [a,b]
  costs={a:0};prev={};heap=[(0,0,a)]
  while heap:
   _,g,p=heapq.heappop(heap)
   if p==b:break
   if g!=costs.get(p):continue
   for dy,dx in [(-1,0),(1,0),(0,-1),(0,1)]:
    q=(p[0]+dy,p[1]+dx)
    if not (0<=q[0]<safe.shape[0] and 0<=q[1]<safe.shape[1] and safe[q]):continue
    ng=g+1+.22/clearance[q]
    if ng<costs.get(q,1e12):costs[q]=ng;prev[q]=p;heapq.heappush(heap,(ng+math.dist(q,b),ng,q))
  assert b in prev,(r,a,b);chain=[b]
  while chain[-1]!=a:chain.append(prev[chain[-1]])
  chain.reverse();simple=[a];i=0
  while i<len(chain)-1:
   k=len(chain)-1
   while k>i+1 and not visible(chain[i],chain[k]):k-=1
   simple.append(chain[k]);i=k
  return simple
 nodes=list(dict.fromkeys(ends))
 for a in set(ends):
  for b in set(ends):
   for p in route(a,b):
    if p not in nodes:nodes.append(p)
 edges=np.zeros((len(nodes),len(nodes)))
 for i,a in enumerate(nodes):
  for j,b in enumerate(nodes[:i]):
   if visible(a,b):edges[i,j]=edges[j,i]=math.dist(a,b)
 d,pred=shortest_path(edges,directed=False,return_predecessors=True)
 assert np.isfinite(d).all()
 endIds=[nodes.index(e) for e in ends];worldnodes=list(map(world,nodes))
 step=[[int(pred[e,k]) if e!=k else k for k in range(len(nodes))] for e in endIds]
 for e,hops in zip(endIds,step):
  for k in range(len(nodes)):
   hop=hops[k];assert hop==k==e or (edges[k,hop]>0 and d[hop,e]<d[k,e])
 return dict(anchors=anchors,coords=worldnodes,ends=endIds,step=step)
def seedcode(r,graph):
 b=-23600-r;lines=[]
 for idx,(x,y) in enumerate(graph['coords']):
  lines += [f'call SaveReal(udg_NzLedger,{b},{3000+idx},{x}.)',f'call SaveReal(udg_NzLedger,{b},{3500+idx},{y}.)']
 for dest,hops in enumerate(graph['step']):
  for k,n in enumerate(hops):lines.append(f'call SaveInteger(udg_NzLedger,{b},{dest*160+k},{n})')
 for j in range(2 if r>=310 else 3):
  node=graph['ends'][j*3+j];x,y=graph['coords'][node]
  lines += [f'set u=LoadUnitHandle(udg_NzLedger,{-23100-r},{j})','call SetUnitPathing(u,false)',f'call SetUnitX(u,{x}.)',f'call SetUnitY(u,{y}.)',f'call SaveInteger(udg_NzLedger,{b},{2000+j},{node})']
 assert len(graph['coords'])<160
 return f'function FootwaySeed{r} takes nothing returns nothing\nlocal unit u\n'+'\n'.join(lines)+'\nset u=null\nendfunction\n'
runtime=r'''function FootwayWalk takes integer r,integer j returns nothing
    local integer b=-23600-r
    local integer street=-23100-r
    local integer pending=LoadInteger(udg_NzLedger,b,2000+j)
    local integer target=LoadInteger(udg_NzLedger,street,40+j)*3+j
    local unit u=LoadUnitHandle(udg_NzLedger,street,j)
    local real x=LoadReal(udg_NzLedger,b,3000+pending)
    local real y=LoadReal(udg_NzLedger,b,3500+pending)
    local boolean near=IsUnitInRangeXY(u,x,y,27.)
    local integer next
    if near then
        set next=LoadInteger(udg_NzLedger,b,target*160+pending)
        if next!=pending then
            call SaveInteger(udg_NzLedger,b,2000+j,next)
            call DCOrderMove(u,LoadReal(udg_NzLedger,b,3000+next),LoadReal(udg_NzLedger,b,3500+next))
        endif
    elseif GetUnitCurrentOrder(u)!=OrderId("move") or NzClock()>=LoadReal(udg_NzLedger,b,4500+j) then
        call SaveReal(udg_NzLedger,b,4500+j,NzClock()+1.65)
        call DCOrderMove(u,x,y)
    endif
    set u=null
endfunction
function FootwayPulse takes nothing returns nothing
    local integer j=0
    loop
        exitwhen j==3
        call FootwayWalk(4,j)
        call FootwayWalk(5,j)
        if j<2 then
            call FootwayWalk(310,j)
            call FootwayWalk(311,j)
            call FootwayWalk(312,j)
            call FootwayWalk(313,j)
        endif
        set j=j+1
    endloop
endfunction
'''

