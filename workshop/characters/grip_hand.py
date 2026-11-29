from grip_schema import *
from functools import lru_cache
def unit(v):
 v=np.asarray(v,float);return v/max(1e-8,np.linalg.norm(v))
def rotate(a,b):
 a,b=unit(a),unit(b);v=np.cross(a,b);c=float(np.dot(a,b))
 if c<-.99998:
  axis=unit(np.cross(a,[0,1,0] if abs(a[1])<.8 else [1,0,0]));return 2*np.outer(axis,axis)-np.eye(3)
 k=np.array([[0,-v[2],v[1]],[v[2],0,-v[0]],[-v[1],v[0],0]])
 return np.eye(3)+k+k@k/max(1e-7,1+c)
@lru_cache(None)
def grip(rig,side):
 bones=db[rig]['bones'];by={v['n'].lower():v for v in bones};i=side.lower();word='right' if side=='R' else 'left';sg=-1 if side=='R' else 1
 parent=next((by[k] for k in ('bone_hand_'+word,'bone_hand_'+word+'_bind_jnt',i+'_hand_bind_jnt','bone_'+word+'_hand',i+'_palm_bind_jnt') if k in by),None)
 if parent is None:raise ValueError((rig,side,'missing articulated hand'))
 wrist=np.array(parent['p'],float)
 fingers={k:[by[s] for j in range(1,4) if (s:=f'{i}_{k}_finger_0{j}_bind_jnt') in by] for k in ('ind','mid','rng','pnk')}
 useful=[v for v in fingers.values() if len(v)>=2]
 if len(useful)>=2:
  k0=np.mean([f[0]['p'] for f in useful],axis=0);a=unit(np.subtract(useful[0][0]['p'],useful[-1][0]['p']))
  palm=unit(k0-wrist);palm=unit(palm-a*(palm@a));inside=unit(np.cross(a,palm))
  if inside@np.array([0,-sg,0])<0:inside=-inside
  span=np.linalg.norm(np.subtract(useful[0][0]['p'],useful[-1][0]['p']));radius=np.clip(.205*span,.71,2.65)
  origin=k0+palm*(.22*radius)+inside*(1.3*radius)
 else:
  a=np.array([1.,0,0]);palm=unit([0,sg*.26,-1]);inside=unit([0,-sg,-.26]);span=4.;radius=1.;origin=wrist+[2,sg*2,-3]
 # A native weapon pivot is authoritative only when it actually lies in this palm.
 sockets=[np.array(b['p']) for b in bones if re.match(r'(weapon(_0[12])?|[lr]_weapon)_bind_jnt$',b['n'],re.I)]
 near=min(sockets,key=lambda x:np.linalg.norm(x-origin),default=None)
 if near is not None and np.linalg.norm(near-origin)<1.7*radius:origin=.76*origin+.24*near
 transformations={}
 def onto(joints,goal):
  old=[np.array(b['p'],float) for b in joints];old.append(old[-1]+.73*(old[-1]-old[-2]))
  for j,b in enumerate(joints):transformations[b['id']]=(old[j],goal[j],rotate(old[j+1]-old[j],goal[j+1]-goal[j]))
 for dig in useful:
  joints=[np.array(b['p'],float) for b in dig];center=origin+a*((joints[0]-origin)@a);u=unit(joints[0]-center);v=unit(np.cross(a,u));v*=1 if v@palm>0 else -1
  rad=np.linalg.norm(joints[0]-center);angle=0.;goals=[joints[0]]
  lengths=[np.linalg.norm(q2-q1) for q1,q2 in zip(joints,joints[1:])];lengths.append(.78*lengths[-1])
  for distance in lengths:
   angle=min(3.83,angle+2*np.arcsin(min(.8,distance/(2*max(rad,.70)))));goals.append(center+rad*(np.cos(angle)*u+np.sin(angle)*v))
  onto(dig,goals)
 thumb=[by[k] for j in (1,2,3) if (k:=f'{i}_tmb_0{j}_bind_jnt') in by]
 if len(thumb)==3 and useful:
  q=[np.array(b['p']) for b in thumb];target=origin+.36*span*a-inside*(.98*radius)+palm*(.52*radius)
  t1=q[0]+unit(origin+.48*span*a+inside*.85*radius-q[0])*np.linalg.norm(q[1]-q[0])
  t2=t1+unit(target-t1)*np.linalg.norm(q[2]-q[1]);t3=t2+unit(target-.2*span*a-t2)*np.linalg.norm(q[2]-q[1])*.76
  onto(thumb,[q[0],t1,t2,t3])
 return dict(hand=parent['id'],wrist=wrist,origin=origin,axis=a,palm=palm,inside=inside,r=float(radius),span=float(span),fingers=transformations)
def close_hand(rec,g):
 if not g['fingers']:return 0
 skin=part(rec,b'SKIN','<u2',1).reshape(-1,8);mask=(np.isin(skin[:,:4],list(g['fingers']))*skin[:,4:]).sum(1)>0
 ids=np.where(mask)[0]
 if not len(ids):return 0
 v=part(rec,b'VRTX','<f4',3);n=part(rec,b'NRMS','<f4',3);t=part(rec,b'TANG','<f4',4) if b'TANG' in rec else None
 orig=v[ids].astype(float);norm0=n[ids].astype(float);tan0=t[ids,:3].astype(float) if t is not None else None
 dst=orig.copy();dn=norm0.copy();dt=tan0.copy() if tan0 is not None else None;ss=skin[ids].copy()
 for k in range(4):
  for bid,(start,end,R) in g['fingers'].items():
   ii=np.where((ss[:,k]==bid)&(ss[:,k+4]>0))[0]
   if len(ii)==0:continue
   w=ss[ii,k+4,None]/255.;dst[ii]+=w*((orig[ii]-start)@R.T+end-orig[ii]);dn[ii]+=w*(norm0[ii]@R.T-norm0[ii])
   if dt is not None:dt[ii]+=w*(tan0[ii]@R.T-tan0[ii])
   ss[ii,k]=g['hand']
 v[ids]=dst;n[ids]=dn/np.maximum(1e-8,np.linalg.norm(dn,axis=1)[:,None])
 if dt is not None:t[ids,:3]=dt/np.maximum(1e-8,np.linalg.norm(dt,axis=1)[:,None])
 # Collapse repeated hand influences so the glove and all finger rings use the identical transform.
 for k in range(3):
  for j in range(k+1,4):
   same=(ss[:,k]==ss[:,j])&(ss[:,k+4]>0)&(ss[:,j+4]>0);ss[same,k+4]+=ss[same,j+4];ss[same,j+4]=0
 skin[ids]=ss;return len(ids)

