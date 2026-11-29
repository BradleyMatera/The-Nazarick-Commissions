from grip_hand import *
import math
def quatmat(q):
 x,y,z,w=unit(q);return np.array([[1-2*(y*y+z*z),2*(x*y-z*w),2*(x*z+y*w)],[2*(x*y+z*w),1-2*(x*x+z*z),2*(y*z-x*w)],[2*(x*z-y*w),2*(y*z+x*w),1-2*(x*x+y*y)]])
def matquat(m):
 # Choose the largest diagonal term for numerical stability near a half turn.
 x=np.array([1+m[0,0]-m[1,1]-m[2,2],1-m[0,0]+m[1,1]-m[2,2],1-m[0,0]-m[1,1]+m[2,2],1+np.trace(m)]);j=int(np.argmax(x));q=np.zeros(4);q[j]=.5*np.sqrt(max(x[j],1e-12));d=4*q[j]
 if j==3:q[:3]=[(m[2,1]-m[1,2])/d,(m[0,2]-m[2,0])/d,(m[1,0]-m[0,1])/d]
 else:
  u=(j+1)%3;v=(j+2)%3;q[u]=(m[u,j]+m[j,u])/d;q[v]=(m[v,j]+m[j,v])/d;q[3]=(m[v,u]-m[u,v])/d
 return unit(q)
def xyz(m,v):return m[:3,:3]@v+m[:3,3]
def orient(x,y):
 x=unit(x);y=unit(y-x*(x@y));return np.column_stack([x,y,unit(np.cross(x,y))])
def decode(buf):
 out={};p=0
 while p<len(buf):
  n=u32(buf,p);node=buf[p:p+n];id,parent=struct.unpack_from('<Ii',node,84);tracks={};q=96
  while q<n:
   tag,c,mode,glob=struct.unpack_from('<4sIII',node,q);width=4 if tag==b'KGRT' else 3;stride=1+width*(3 if mode>=2 else 1);end=q+16+4*c*stride;data=np.frombuffer(node[q+16:end],'<u4').reshape((-1,stride));tracks[tag]=(data[:,0],data[:,1:1+width].copy().view('<f4'),glob,node[q:end]);q=end
  out[id]=(parent,node[:96],buf[p+n:p+n+8],tracks);p+=n+8
 return out
def support(src,rig,raw,gear,sequence_slots=(0,1,2,17,18),rifle_cycle=False):
 nodes=decode(src[b'BONE']);by={b['n'].lower():b['id'] for b in db[rig]['bones']};piv={b['id']:np.array(b['p']) for b in db[rig]['bones']}
 arms={};held='L' if gear=='bow' else 'R'
 for side in ('R','L'):
  prefix=side.lower()+'_';g=grip(rig,side);up=by.get(prefix+'upr_arm_bind_jnt');el=by.get(prefix+'lwr_arm_bind_jnt')
  if up is None or el is None:return {'frames':0,'reason':'no joint chain'}
  arms[side]=(up,el,g['hand'],g)
 chest=by.get('bone_chest',by.get('spine_02_bind_jnt'))
 seq=src[b'SEQS'];spans={}
 for idx in sequence_slots:spans[struct.unpack_from('<II',seq,idx*132+80)]=idx
 baked={};maximum=0;frames=0;eye=np.eye(4)
 for (lo,hi),clip in sorted(spans.items()):
  for time in np.unique(np.r_[np.arange(lo,hi,100),hi]):
   cache={};world0={}
   def value(tr,k,default):
    if k not in tr:return default
    ts,vs,glob,_=tr[k];local=(ts>=lo)&(ts<=hi)
    if not local.any():return default
    ts=ts[local];vs=vs[local];j=np.searchsorted(ts,time);j0=max(0,j-1);j1=min(j,len(ts)-1)
    frac=np.clip((int(time)-int(ts[j0]))/max(1,int(ts[j1])-int(ts[j0])),0,1);v0,v1=vs[j0],vs[j1]
    if k==b'KGRT' and v0@v1<0:v1=-v1
    v=v0*(1-frac)+v1*frac;return unit(v) if k==b'KGRT' else v
   def world(j):
    if j not in nodes:return eye
    if j not in world0:
     par,_,_,tr=nodes[j];pivot=piv[j];q=value(tr,b'KGRT',[0,0,0,1]);s=value(tr,b'KGSC',[1,1,1]);off=value(tr,b'KGTR',[0,0,0]);loc=np.eye(4);loc[:3,:3]=quatmat(q)@np.diag(s);loc[:3,3]=pivot+off-loc[:3,:3]@pivot;world0[j]=world(par)@loc
    return world0[j]
   def current(j):
    if j in cache:return cache[j]
    if j not in nodes:return eye
    par=nodes[j][0];cache[j]=current(par)@np.linalg.solve(world(par),world(j));return cache[j]
   def place(j,new):
    par,_,_,_=nodes[j];local=np.linalg.solve(current(par),new);scale=np.linalg.norm(local[:3,:3],axis=0);q=matquat(local[:3,:3]/np.maximum(scale,1e-10));t=local[:3,3]-piv[j]+local[:3,:3]@piv[j];cache[j]=new
    vals=baked.setdefault(j,{b'KGRT':{},b'KGTR':{},b'KGSC':{}});vals[b'KGRT'][int(time)]=q;vals[b'KGTR'][int(time)]=t;vals[b'KGSC'][int(time)]=scale
   chestm=world(chest);co=xyz(chestm,piv[chest]);F=unit(chestm[:3,0]);L=unit(chestm[:3,1]);U=unit(chestm[:3,2]);z=(time-lo)/max(1,hi-lo);active=clip not in (0,1);swing=np.sin(np.pi*z)**2 if active else 0.
   mag=np.clip(np.linalg.norm(piv[arms['R'][0]]-piv[arms['R'][1]])/16.,.6,1.6);right,left=arms['R'][3],arms['L'][3]
   if gear=='bow':
    bow=co+mag*(F*(22+3*swing)+L*4+U*(6+6*swing));pull=17.+swing*12.
    aims={'L':(bow,U,F),'R':(bow-F*pull*mag+L*.10,F,-U)}
   elif gear=='rifle':
    firing=co+mag*(F*(8.-2.8*swing)-L*8.+U*(3.5+swing));aims={'R':(firing,U,F),'L':(firing+F*17.-U*3.1,U,F)}
    if rifle_cycle and active:
     beats=(.13,.36,.59) if clip==17 else (.22,)
     kick=sum(np.exp(-((z-beat)/.08)**2) for beat in beats)
     barrel=unit(F+.095*kick*U);vertical=unit(U-.095*kick*F)
     trigger=firing-mag*F*3.0*kick+U*.5*kick
     aims={'R':(trigger,vertical,barrel),'L':(trigger+17.*barrel-3.1*vertical,vertical,barrel)}
   else:
    phase=np.sin(2*np.pi*z)*(1. if active else .08)
    direction=unit(F*(.67+.26*swing)+U*(.75-.60*swing)+L*.79*phase);across=unit(np.cross(direction,L));hand=co+mag*(F*(13+5*swing)-L*(3.2-2*phase)-U*(3.5-3*swing));off=max(2.7,right['span']*.70)*1.83
    aims={'R':(hand,direction,across),'L':(hand-direction*off,direction,across)}
   # Translate the entire implement into the intersection of both reachable
   # volumes, preserving the exact distance between the primary and support grip.
   correction=np.zeros(3)
   for sweep in range(26):
    prior=correction.copy()
    for side,(want,ax,ay) in aims.items():
     up,el,hd,g=arms[side];S,E,W=[xyz(world(j),piv[j]) for j in (up,el,hd)]
     rot=orient(ax,ay)@orient(g['axis'],g['palm']).T;goal=want+correction-rot@(g['origin']-piv[hd])
     l1=np.linalg.norm(E-S);l2=np.linalg.norm(W-E);ray=goal-S;dist=np.linalg.norm(ray)
     correction+=unit(ray)*(np.clip(dist,abs(l1-l2)+.1,l1+l2-.21)-dist)
    if np.linalg.norm(correction-prior)<.0002:break
   aims={s:(w+correction,x,y) for s,(w,x,y) in aims.items()}
   for side in (held,'L' if held=='R' else 'R'):
    up,el,hd,g=arms[side];want,ax,ay=aims[side];old=[world(j) for j in (up,el,hd)];S,E,W=[xyz(mm,piv[j]) for mm,j in zip(old,(up,el,hd))]
    rot=orient(ax,ay)@orient(g['axis'],g['palm']).T;target=want-rot@(g['origin']-piv[hd]);l1=np.linalg.norm(E-S);l2=np.linalg.norm(W-E)
    if min(l1,l2)<.01:continue
    axis=unit(target-S);dist=np.clip(np.linalg.norm(target-S),abs(l1-l2)+.03,l1+l2-.08);Wn=S+axis*dist
    pole=(L*(1 if side=='L' else -1)-U*.92-F*.14);pole=unit(pole-axis*(axis@pole));along=(l1*l1-l2*l2+dist*dist)/(2*dist);En=S+axis*along+pole*np.sqrt(max(0,l1*l1-along*along))
    for j,oldm,start,end,R in ((up,old[0],S,S,rotate(E-S,En-S)),(el,old[1],E,En,rotate(W-E,Wn-En))):
     new=oldm.copy();new[:3,:3]=R@oldm[:3,:3];new[:3,3]=end+R@(oldm[:3,3]-start);place(j,new)
    new=old[2].copy();new[:3,:3]=rot;new[:3,3]=Wn-rot@piv[hd];place(hd,new);maximum=max(maximum,np.linalg.norm(xyz(new,g['origin'])-want))
   frames+=1
 if not frames:raise ValueError((raw,'empty support motion'))
 out=[]
 for j,(_,header,tail,tracks) in nodes.items():
  if j not in baked:body=b''.join(x[3] for x in tracks.values())
  else:
   chunks0=[]
   for tag in (b'KGTR',b'KGRT',b'KGSC'):
    records={}
    if tag in tracks:
     ts,vs,_,_=tracks[tag];records={int(k):v for k,v in zip(ts,vs) if not any(lo<=k<=hi for lo,hi in spans)}
    records.update(baked[j][tag]);prev=None;bl=[]
    for k,v in sorted(records.items()):
     if tag==b'KGRT' and prev is not None and prev@v<0:v=-v
     prev=v;bl.append(i(k)+np.array(v,'<f4').tobytes())
    chunks0.append(struct.pack('<4sIII',tag,len(records),1,0xffffffff)+b''.join(bl))
   body=b''.join(chunks0)
  out.append(i(96+len(body))+header[4:]+body+tail)
 src[b'BONE']=b''.join(out);return {'frames':frames,'maximumReachError':round(float(maximum),2)}

