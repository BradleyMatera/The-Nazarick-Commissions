from province_cast import *
class Fittings(Surf):
 def __init__(self,rig,lod):
  super().__init__();self.rig=rig;self.nodes={x['n']:x for x in db[rig]['bones']};self.detail=[1,.72,.48,.32][min(lod,3)]
 def bone(self,*names):
  for n in names:
   if n in self.nodes:return self.nodes[n]
  return next(iter(self.nodes.values()))
 def grid(self,arr,b,cell,reverse=False):
  nr,nc=arr.shape[:2];start=len(self.v);self.v.extend(arr.reshape(-1,3));self.j.extend([b['id']]*(nr*nc));v,u=np.mgrid[0:nr,0:nc];self.uv.extend(np.stack(((cell+.04+.92*u/(nc-1))/4,.04+.92*v/(nr-1)),axis=-1).reshape(-1,2))
  a=start+np.arange(nr*nc).reshape(nr,nc)[:-1,:-1].ravel();f=np.r_[np.c_[a,a+1,a+nc],np.c_[a+1,a+nc+1,a+nc]];self.f.extend(f[:,::-1] if reverse else f)
 def orb(self,center,scale,b,k):
  lat=np.linspace(-math.pi/2,math.pi/2,max(6,int(15*self.detail)))[:,None];a=np.linspace(0,math.tau,max(9,int(29*self.detail)))[None,:];self.grid(np.array(center)+np.stack(np.broadcast_arrays(np.cos(lat)*np.cos(a),np.cos(lat)*np.sin(a),np.sin(lat)),axis=-1)*scale,b,k)
 def pipe(self,points,radii,b,k,flat=1):
  points=np.asarray(points,float);t=np.linspace(0,len(points)-1,max(len(points),round(4*len(points)*self.detail)));p=np.stack([np.interp(t,np.arange(len(points)),c) for c in points.T],axis=1);rad=np.interp(t,np.arange(len(radii)),radii);tangent=np.gradient(p,axis=0);tangent/=np.maximum(1e-9,np.linalg.norm(tangent,axis=1)[:,None]);cross=np.cross(tangent,[0,1.,0]);bad=np.linalg.norm(cross,axis=1)<.08;cross[bad]=np.cross(tangent[bad],[1.,0,0]);cross/=np.maximum(1e-9,np.linalg.norm(cross,axis=1)[:,None]);other=np.cross(tangent,cross);a=np.linspace(0,math.tau,max(8,int(17*self.detail)))[None,:,None];v=p[:,None,:]+rad[:,None,None]*(np.cos(a)*cross[:,None,:]+flat*np.sin(a)*other[:,None,:]);self.grid(v,b,k)
 def jewel(self,center,scale,b,k):
  a=np.arange(9)*math.pi/4;z=np.array([-1.,-.25,.22,1])[:,None];r=np.array([.02,.9,1,.02])[:,None];self.grid(np.array(center)+scale*np.stack(np.broadcast_arrays(r*np.cos(a),r*np.sin(a),z),axis=-1),b,k)
def mesh(raw,lod):
 rig,style,gear,*_=profiles[raw];m=Fittings(rig,lod);B=m.bone;head=B('hd_anim_bind_jnt','bear_head_bind_jnt','mount_hd_anim_bind_jnt','bone_head','left_head_bind_jnt');chest=B('bone_chest','mount_bone_chest','spine_02_bind_jnt');hip=B('pelvis_bind_jnt','bear_pelvis_bind_jnt','mount_pelvis_bind_jnt','bone_turret');rh=B('bone_hand_right','bone_hand_right_bind_jnt','R_hand_bind_jnt','mount_bone_hand_right');lh=B('bone_hand_left','bone_hand_left_bind_jnt','L_hand_bind_jnt');p=lambda b:np.array(b['p'],float);h=p(head);c=p(chest);v=p(hip);s=float(np.clip(h[2]/94,.65,1.35));small=rig in ('kid','murloc');hair=1
 def orb(b,o,size,k):m.orb(p(b)+s*np.array(o),s*np.array(size),b,k)
 def tube(b,path,r,k,flat=1):m.pipe(p(b)+s*np.asarray(path),s*np.asarray(r),b,k,flat)
 def gem(b,o,size,k):m.jewel(p(b)+s*np.array(o),s*np.array(size),b,k)
 def mantle(b,top,base,rad,wide,k,turn=math.tau,phase=0):
  a=np.linspace(-turn/2+phase,turn/2+phase,max(9,int(36*m.detail)));t=np.linspace(0,1,max(4,int(12*m.detail)))[:,None];r=(rad+(wide-rad)*t)+.8*np.cos(11*a)*t;arr=np.stack(np.broadcast_arrays(.79*r*np.cos(a)-1.6*t,r*np.sin(a),top+(base-top)*t+.7*t*np.cos(5*a)),axis=-1)
  m.grid(p(b)+s*arr,b,k,True)
 def sword(b,length,width,curved=0):
  tube(b,[[0,0,-6],[0,0,4],[0,0,8]],[1.15,1.5,1.2],3)
  tube(b,[[0,-5,7],[0,0,8],[0,5,7]],[.65,1.45,.65],3)
  tube(b,[[0,0,8],[2,0,12],[length*.23,0,length*.64],[length*.32+curved,0,length]],[width*.62,width,width*.75,.10],2,.20)
 def pole(b,n):tube(b,[[-3,0,-n*.36],[0,0,0],[4,0,n*.68]],[1.45,1.5,1.15],3)
 if style in ('hamster','wolf','chameleon','serpent','hydra'):
  if style=='hamster':
   orb(chest,[0,0,-1],[34,31,29],1)
   for side in (-1,1):
    orb(head,[6,side*12,-3],[11,10,10],1);orb(head,[-5,side*10,13],[4.1,5.8,6],1);orb(head,[-3,side*10,14],[3.5,3.9,4.1],2);orb(head,[13,side*8,5],[2.3,1.7,2.3],0)
   tube(hip,[[-13,0,4],[-35,2,10],[-48,4,19],[-69,7,31],[-81,9,47]],[7.5,6.4,5.4,3.1,.22],2)
   for j in range(5):tube(hip,[[-24-j*10,0,8+j*5],[-29-j*10,0,15+j*5],[-31-j*10,0,19+j*5]],[2.6,1.4,.12],3)
  elif style=='wolf':
   for sg in (-1,1):
    for j in range(7):tube(chest,[[7-j*2,sg*(9+j),12-j*.6],[-3-j*2,sg*(13+j),9-j],[-8-j*2,sg*(13+j),1-j]],[3.4,3.8,.12],1)
  else:
   for sg in (-1,1):
    orb(head,[5,sg*6,4],[4.5,3,4],2);orb(head,[7,sg*8,4],[1.4,1.2,1.8],0)
    if style=='serpent':
     for j in range(4):tube(chest,[[0,sg*8,8],[-8-j*3,sg*(25+5*j),20-j*2],[-24-j,sg*(39-j),13-j*6]],[4.8,5.2,.25],2,.28)
   if style=='chameleon':tube(head,[[8,0,-1],[15,0,-2],[24,1,-6],[28,3,-5]],[1.7,1.1,.85,1.56],3)
  return m
 if style in ('scale','feather','crest','bones') or rig=='murloc':
  for sg in (-1,1):
   orb(head,[6,sg*3,-2],[8.5,4,3.4],1)
   for j in range(5):tube(head,[[10-j*1.4,sg*4,-2],[11-j*1.4,sg*4.3,-5]],[.7,.08],3)
  tube(hip,[[-3,0,0],[-13,0,-2],[-29,2,-6],[-41,5,-8],[-51,9,-7]],[7,6.5,4.4,2.2,.17],1)
  for j in range(8):tube(chest,[[-6-j*.7,0,12-j*2],[-11-j*.8,0,17-j*2],[-15-j*.8,0,18-j*2]],[2.9,1.8,.12],2,.55)
  if raw=='NZ14':orb(rh,[-1,0,3],[8,8,12],1)
  if style=='feather':
   for j in range(-4,5):tube(head,[[-2,j,5],[-4,1.6*j,12],[-6,2.1*j,19-abs(j)]],[.8,2.1,.1],3,.32)
 elif style in ('goblin','rider','ears'):
  for sg in (-1,1):
   tube(head,[[0,sg*4.8,2],[-1,sg*8.7,3.3],[-6,sg*13.,5.1]],[2.7,2.3,.10],1,.46)
   if style=='goblin':tube(head,[[6,sg*3,-3],[8,sg*3,-1],[8,sg*3,1]],[.8,.7,.1],3)
 if style in ('mane','loose','braid','fringe','bob','curls','ribbon','veil','ninja','prince','tags','cropped','demon'):
  for sg in (-1,1):
   for j in range(4):
    length=15 if style in ('mane','loose','braid','curls','veil') else 7
    tube(head,[[1-j,sg*(3.5+.45*j),8-j*.2],[2-j,sg*(5.7+.35*j),4],[-1-j,sg*(5.5+.5*j),0],[-3-j*.7,sg*(4+j*.55),-length+j]],[1.7,2.2,1.55,.16],1,.66)
  if style in ('fringe','ninja','bob','tags'):
   for j in range(-3,4):tube(head,[[2,j*1.55,9],[6,j*1.55,6.7],[7,j*1.5,2.6-(3 if style=='fringe' else 0)+abs(j)*.4]],[1.85,1.7,.13],1,.45)
  if style in ('braid','ribbon'):
   for j in range(8):orb(head,[-5.5-j*.18,(-1)**j*1.2,3-1.7*j],[2.7,2.5,2.15],1)
   for sg in (-1,1):orb(head,[-5.5,sg*2.2,-6],[1.9,2.8,1.5],2)
 if style in ('crown','prince','noble','mane') and (gear in ('scepter','crown','seal') or style=='prince'):
  mantle(head,8.3,6.7,7.65,7.7,3)
  for j in range(7):
   a=j*math.tau/7;gem(head,[5.8*math.cos(a),7.3*math.sin(a),9.1],[1.3,1.4,2.3],3)
 if style in ('beard','scholar') and rig not in ('woman','jaina'):
  for j in range(-4,5):
   tube(head,[[5.7,1.1*j,-2],[6.3,1.2*j,-4.2],[5.2,1.1*j,-7.5-1.3*(4-abs(j))]],[1.3,1.6,.16],1)
 if style in ('mask','ninja','demon','veil','tags','hood','cap','chef','jester'):
  if style in ('mask','ninja','demon','veil'):
   if style!='veil':orb(head,[6.2,0,2],[2.7,6.35,5.8 if style!='ninja' else 3.4],0 if style in ('mask','demon') else 2)
   for sg in (-1,1):tube(head,[[8.1,sg,2.5],[8.55,sg*3.1,2.9],[7.75,sg*4.9,3.4]],[.45,.83,.15],1)
   if style=='demon':
    for sg in (-1,1):tube(head,[[-1,sg*4,6],[-2,sg*8,9],[-5,sg*9,14],[-7,sg*7,17]],[2.3,2,1,.1],3)
  if style in ('hood','mask','cap','chef'):
   orb(head,[-1.5,0,5.9],[7.8,7.5,6.8 if style!='chef' else 8],2 if style!='chef' else 0)
   if style=='chef':
    for j in range(6):
     a=j*math.tau/6;orb(head,[4*math.cos(a)-1,4*math.sin(a),12],[4,3.8,4],0)
  if style=='jester':
   for sg in (-1,1):
    tube(head,[[0,sg*3,8],[-1,sg*9,15],[-5,sg*15,9],[-7,sg*16,5]],[4.2,3.2,1.9,.3],2 if sg<0 else 1);orb(head,[-7,sg*16,4],[2.2]*3,3)
 royal=style in ('prince','noble','crown','mane') and gear in ('seal','scepter','crown','sword','greatsword')
 if style in ('mask','hood','ninja','scholar','veil','demon') or royal:
  mantle(chest,5,-29 if royal or style in ('mask','demon') else -19,10.5,16.8,2,4.3,math.pi)
  gem(chest,[8,1,3],[1.3,2.3,2.1],3)
 if style in ('chef','tags','tattoo') or gear in ('flask','vial','grain','shaker','sack','herbs'):
  mantle(hip,5,-16,10.7,12.7,0 if style=='chef' else 2,2.0)
 if rig not in ('angel','hydra'):
  mantle(hip,3,1,10.8,11.0,2);gem(hip,[8.6,0,2.1],[1.,2.1,1.4],3)
 if gear in ('sword','katana','greatsword','frostblade','twin','rapier','blade'):
  sword(rh,{'greatsword':62,'katana':49,'frostblade':52,'twin':34,'rapier':51}.get(gear,45),{'greatsword':4.5,'rapier':1.15,'frostblade':3.9}.get(gear,2.7),6 if gear=='katana' else 0)
  if gear=='twin':sword(lh,29,2.1)
  if gear=='frostblade':
   for sg in (-1,1):gem(rh,[1,sg*3.3,12],[1.8,2.3,5.1],0)
 elif gear in ('spear','lance','staff','scepter','reed','orb','crystal','mace','hammer','axe','club','pick','cleaver'):
  n=45 if gear in ('mace','hammer','axe','pick','club') else 24 if gear=='cleaver' else 66 if gear in ('spear','lance') else 57;pole(rh,n);z=n*.68
  if gear in ('spear','lance','staff','scepter','crystal','orb','reed'):gem(rh,[4,0,z+5],[2.4 if gear in ('spear','lance') else 4,2.2 if gear in ('spear','lance') else 3.5,9 if gear in ('spear','lance') else 5],2)
  if gear in ('staff','reed','scepter','orb'):
   for sg in (-1,1):tube(rh,[[4,0,z-5],[5,sg*4,z],[5,sg*4.8,z+4],[4,sg*2,z+8]],[1.3,1.25,.85,.1],3)
  if gear in ('hammer','axe','pick','cleaver','mace','club'):
   gem(rh,[6,0,z],[8 if gear!='club' else 6,4 if gear in ('hammer','club','mace') else 1.8,6.8],2);orb(rh,[3,0,z+2],[3.9,3.5,4.2],3)
 elif gear in ('shield','buckler'):
  sword(rh,35,2.2);orb(lh,[1,0,1],[2.3,9 if gear=='shield' else 6.8,12 if gear=='shield' else 7.2],2);gem(lh,[3.3,0,2],[1.7,2.4,3.1],3)
 elif gear=='bow':
  tube(lh,[[1,-2,-26],[5,-1,-14],[0,0,-2],[4,0,12],[1,1,25]],[.2,1.65,1.9,1.55,.2],3);tube(lh,[[1,-2,-26],[-3,0,0],[1,1,25]],[.16,.24,.16],0)
 elif gear=='horn':
  tube(rh,[[1,0,2],[5,1,1],[10,2,-3],[14,2,-10],[13,2,-15]],[.8,1.1,2.6,4.1,5.2],3);orb(rh,[13,2,-15],[4.6,4.6,.7],1)
 elif gear in ('book','seal','scroll'):
  for k in range(3):gem(lh,[1,0,-2+k],[5.8,3.9,1.35],0 if k==1 else 2)
  if gear=='seal':gem(rh,[1,0,1],[2,2,3.1],3)
 elif gear in ('vial','flask','shaker','lantern'):
  orb(rh,[1,0,-5],[3.4,3.2,4.7],2);tube(rh,[[1,0,-3],[1,0,1],[1,0,4]],[2.6,1.25,1.5],3)
 elif gear in ('flowers','herbs','grain','reed'):
  for j in range(-3,4):
   tube(lh,[[0,0,-6],[1,j*.6,2],[3,j*1.4,9-abs(j)]],[.4,.45,.24],3);orb(lh,[3,j*1.4,8-abs(j)],[1.15,1.6,2.3],2)
 elif gear=='sack':orb(hip,[-6,8,-3],[5.5,5.7,8.5],2)
 if style=='tags':
  for j in range(20):gem(chest,[8.5-.07*(j%5-2)**2,(j%5-2)*2.5,3-(j//5)*2.2],[.65,1.35,1.9],3)
 if gear in ('jewel','crown','bells','fists','heavyarm','trail'):
  for j in range(-3,4):gem(chest,[8-.16*j*j,j*1.4,1+.19*j*j],[.75,.9,1.4],3)
 return m

