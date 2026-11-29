from nativeforge import *
def gown(s,meta,lod):
 b={v['n']:v['id'] for v in meta['bones']};waist=b['pelvis_bind_jnt'];chest=b['bone_chest'];step=[1,.78,.53,.36][lod]
 def panel(lo,hi,r0,r1,shift):
  rows=max(6,int(22*step));cols=max(6,int((hi-lo)*12*step));start=len(s.v)
  for j in range(rows+1):
   t=j/rows
   for k in range(cols+1):
    a=lo+(hi-lo)*k/cols;front=math.cos(a);side=math.sin(a);fall=(.5-.5*front)
    length=(53+5*fall) if not shift else 34+9*fall-4*math.sin(k/cols*math.pi)
    rad=r0+(r1-r0)*t**.8+shift+.95*math.sin(a*13+2.6*t)*t+.72*math.cos(a*19-1.6*t)*t*t
    x=-1+front*rad*.80-t*t*(3+3*fall);y=side*rad;z=61.-length*t+.64*t*t*math.sin(a*8)
    joint='B_long_skirt_0' if front<-.42 else ('L' if side>=0 else 'R')+'_long_skirt_A_0'
    level=1+t*2;ix=min(3,int(level));j0=b[joint+str(ix)+'_bind_jnt'];j1=b[joint+str(min(3,ix+1))+'_bind_jnt']
    wt=(waist,j0,round(255*(1-t/.18))) if t<.18 else (j0,j1,round(255*(1-(level-ix))))
    s.point([x,y,z],((.025+.95*k/cols)/4,.03+.94*t),wt)
  for j in range(rows):
   for k in range(cols):
    a=start+j*(cols+1)+k;c=a+cols+1;s.f.extend([(a,c,a+1),(a+1,c,c+1)])
 panel(-math.pi,math.pi,9.2,25.8,0)
 for ang in (-2.15,-1.34,1.34,2.15):panel(ang-.47,ang+.47,9.0,21.2,1.30)
 start=len(s.v);cols=max(24,int(72*step));rows=max(9,int(21*step))
 for j in range(rows+1):
  t=j/rows;rx=np.interp(t,[0,.38,.75,1],[7.9,6.95,11.7,10.0]);ry=np.interp(t,[0,.38,.75,1],[9.5,8.9,12.3,11.8])
  for k in range(cols+1):
   a=2*math.pi*k/cols;ca=math.cos(a);sa=math.sin(a);z=60+t*(19.3+2.*abs(sa)-.8*max(0,ca));s.point([-.1+rx*ca+1.7*t*max(0,ca),ry*sa,z],((.04+.92*k/cols)/4,.02+.85*(1-t)),(waist,chest,round(255*(1-t))))
 for j in range(rows):
  for k in range(cols):
   a=start+j*(cols+1)+k;c=a+cols+1;s.f.extend([(a,a+1,c),(a+1,c+1,c)])
 for side in (-1,1):
  for rank in range(3):
   def line(t):
    y=side*(.3+9.6*t);z=65.5+rank*4.2+5.6*t-1.7*math.sin(math.pi*t);u=np.clip((z-60)/20,0,1);rx=np.interp(u,[0,.38,.75,1],[7.9,6.95,11.7,10.]);ry=np.interp(u,[0,.38,.75,1],[9.5,8.9,12.3,11.8]);return [1.5+rx*math.sqrt(max(.08,1-(y/ry)**2)),y,z]
   s.tube(line,lambda t:.49,chest,3,max(6,int(9*step)),max(9,int(19*step)))

