import numpy as np, math
from province_design import revisions
dragons={'NZ14','NZ15','NZ16','NZ17','sE13','sE14','sE15','sE32','tU11','wC04'}
def tailor(m,raw):
 from province_cast import profiles,reserve
 goblin=profiles[raw][1] in ('goblin','rider')
 if raw not in revisions and raw not in reserve and not goblin:return m
 rig,style,gear,coat,hair,sec,metal=profiles[raw];B=m.bone;hd=B('hd_anim_bind_jnt','bear_head_bind_jnt','bone_head');ch=B('bone_chest','spine_03_bind_jnt','spine_02_bind_jnt');pel=B('pelvis_bind_jnt','bear_pelvis_bind_jnt','bone_turret');rh=B('bone_hand_right','bone_hand_right_bind_jnt');lh=B('bone_hand_left','bone_hand_left_bind_jnt')
 p=lambda b:np.array(b['p']);orb=lambda b,o,sz,k:m.orb(p(b)+o,np.array(sz),b,k);rod=lambda b,pts,r,k,flat=1:m.pipe(p(b)+np.array(pts),np.array(r),b,k,flat)
 def shell(b,top,base,rx,ry,rx2,ry2,cell,span=math.tau,pivot=0,fold=1.5):
  a=np.linspace(-span/2+pivot,span/2+pivot,max(14,round(64*m.detail)));t=np.linspace(0,1,max(5,round(17*m.detail)))[:,None];d=fold*(.33+.67*t)*np.cos(14*a+t*.8);v=np.stack(np.broadcast_arrays(((rx+(rx2-rx)*t)+d)*np.cos(a),((ry+(ry2-ry)*t)+d)*np.sin(a),top*(1-t)+base*t+.68*t*np.cos(7*a)),axis=-1)
  m.grid(p(b)+v,b,cell,True)
 def medallion(b,o,size,k=3):m.jewel(p(b)+o,np.array(size),b,k)
 def bigblade(b,ice=False):
  # A diamond cross section gives the blade a central ridge and two distinct edges.
  z=np.array([9,15,26,48,64]) if ice else np.array([7,13,38,56,65]);width=np.array([3.8,7.5,6.4,4.5,.05]) if ice else np.array([3.2,4.8,4.6,3,.08]);cross=np.array([[1,0],[0,1],[-1,0],[0,-1],[1,0]]);center=np.stack((z*(.34 if ice else .15),z*0,z),axis=-1);v=np.empty((5,5,3));v[:]=center[:,None,:];v[:,:,0]+=width[:,None]*cross[None,:,0];v[:,:,1]+=(width*.33)[:,None]*cross[None,:,1];m.grid(p(b)+v,b,3 if ice else 1)
  for sg in (-1,1):
   rod(b,[[1,0,9],[2,sg*5,11],[-1,sg*8,15]],[1.9,2.25,.2],3)
   if ice:
    for j in range(3):medallion(b,[4+j*3,sg*(3.5+j*.55),15+j*7],[2,1.5,5+j],3)
 def locks(color=1,length=14,fringe=False):
  for sg in (-1,1):
   for j in range(5):rod(hd,[[2-j*.85,sg*(3.4+j*.42),7.6],[1-j*.9,sg*6.1,4.2],[-1-j*.85,sg*6.7,.5],[-2-j,sg*(6+j*.45),-length+j*.6]],[1.5,2.1,1.55,.13],color,.62)
  if fringe:
   for j in range(-4,5):rod(hd,[[2.4,j*1.15,8.4],[6.,j*1.3,6.6],[7.8,j*1.35,4.0],[8.,j*1.4,1.6+abs(j)*.45]],[1.25,1.45,1.35,.12],color,.55)
 if raw in ('sE29','sE30','nzB8','nzD9'):
  tier=raw in ('sE30','nzB8')
  # Each feather has a convex upper vane, a lower vane, a ridge and a tapered tip.
  # Opposite wings are weighted to opposite native shoulder bones.
  def feather(b,a,v,width,col):
   start=np.array(a,float);delta=np.array(v,float);across=np.array([0.,-delta[2],delta[1]]);across/=max(1.,np.linalg.norm(across));t=np.linspace(0,1,max(7,round(19*m.detail)))[:,None];u=np.linspace(-1,1,max(5,round(7*m.detail)))[None,:]
   span=width*(np.sin(np.pi*t)**.68)*(.74+.5*t);vanes=start+delta*t[:,:,None]+span[:,:,None]*u[:,:,None]*across
   bow=2*np.sin(np.pi*t)+1.25*np.sin(np.pi*t)*(1-u*u);vanes[:,:,0]+=bow
   m.grid(p(b)+vanes,b,col);lower=vanes.copy();lower[:,:,0]-=.59*np.sin(np.pi*t)*(1-u*u);m.grid(p(b)+lower,b,col,True)
  for sg,prefix in ((1,'L_'),(-1,'R_')):
   wing=B(prefix+'shoulder_bind_jnt');paul=B(prefix+'upr_arm_bind_jnt')
   rod(wing,[[-5,sg*5,1],[-9,sg*14,7],[-12,sg*26,16],[-18,sg*41,21],[-22,sg*54,22]],[3,3.4,2.7,1.8,.25],3)
   for j in range(13):
    k=j/12;feather(wing,[-8-13*k,sg*(10+37*k),3+18*k],[-2-9*k,sg*(9+15*k),-21+11*k],3.4+.6*k,0)
   for j in range(9):
    k=j/8;feather(wing,[-6-13*k,sg*(9+35*k),4+18*k],[-2,sg*(8+8*k),-12+8*k],3.0,0)
   if tier:
    for j in range(9):
     k=j/8;feather(wing,[-9-4*k,sg*(8+12*k),-9+7*k],[-7,sg*(13+15*k),-23+9*k],3.2,0)
   orb(paul,[0,sg*2,-.6],[9.1,8.4,6.0],3);orb(paul,[1,sg*2,.9],[8.9,8.15,5.8],2)
   rod(hd,[[1,sg*4,6.4],[-1,sg*7.4,11.5],[-5,sg*10.8,16.2]],[2.45,1.9,.15],3)
  orb(hd,[.6,0,3.9],[8.3,7.65,9.15],3);orb(hd,[7.3,0,3.8],[3,6.4,5.1],2)
  rod(hd,[[9.1,-4.8,5.3],[10.3,0,4.5],[9.1,4.8,5.3]],[.54,.92,.54],1)
  angles=np.linspace(0,math.tau,39);rod(hd,[[-2+11.2*math.cos(a),12.6*math.sin(a),18.5] for a in angles],[.88]*len(angles),3)
  if raw=='nzB8':
   shell(pel,7,-52,13,16,22,26,0);shell(ch,13,-34,12.,15.5,17.,22.,0);angle=np.linspace(0,math.tau,45)
   for rad in (7.5,10.4):rod(hd,[[11.,rad*math.cos(a),3.+rad*math.sin(a)] for a in angle],[.72]*len(angle),3)
   for sg in (-1,1):
    wing=B(('L_' if sg>0 else 'R_')+'shoulder_bind_jnt')
    for j in range(10):
     k=j/9;feather(wing,[-7.,sg*(7.+9*k),-17+5*k],[-9.,sg*(13+14*k),-22+5*k],3.4,0)
    rod(rh,[[2,0,32],[2,sg*5,37],[1,sg*6,46]],[1.25,1.6,.15],3)
  if raw=='sE29':bigblade(rh,True)
  return m
 if goblin:
  # Sculpt the ears, recessed eyes, nose and lower jaw onto the rider's head.
  f=(int.from_bytes(raw.encode(),'big')%7-3)*.15
  orb(hd,[1.8,0,2.2],[8.4,7.8,9.0],1);orb(hd,[4.2,0,-.8],[7.1,6.6,5.8],1);orb(hd,[8.8,0,1.4],[5.6,4.7,3.15],1)
  for sg in (-1,1):
   base=[[0,sg*5.6,3.6],[-1,sg*8.1,7.3],[-5.8,sg*(13.7+f),11.7],[-9,sg*(18+f),16.8]]
   rod(hd,base,[3.15,3.2,2.15,.08],1,.45)
   rod(hd,[[-.2,sg*7,4.8],[-2.1,sg*9.4,7.8],[-6.,sg*14,11.7]],[.58,.82,.11],2,.5)
   orb(hd,[8.1,sg*4.8,4.7],[2.3,1.75,1.46],0);orb(hd,[9.76,sg*5.15,4.75],[.87,.8,.95],3)
   rod(hd,[[9.6,sg*2.,6.2],[8.9,sg*4.6,6.7],[5.8,sg*7.1,6.4]],[1.25,1.5,.48],1)
   rod(hd,[[9.6,sg*4.4,-1.95],[11.1,sg*4.65,-.6],[11.9,sg*4.75,1.6]],[1.05,.8,.1],0)
   orb(hd,[12.4,sg*2.15,1.7],[.8,1.0,.59],2)
  if raw in ('NZ31','sE17','tU02'):
   for n in range(4):orb(ch,[8.5,5.2-n*2.4,-1.-n*.7],[1.1,1.4,.75],3)
  return m
 if raw in ('NZMM','nzD1'):
  # Closed helms and broad weapon profiles read against dark armor at RTS scale.
  orb(hd,[-.4,0,2.5],[9.6,8.3,11.3],2);orb(hd,[6.5,0,3.8],[5.8,7.9,5.2],2)
  for sg in (-1,1):
   rod(hd,[[11.,sg*.8,5.1],[10.3,sg*4.6,5.45],[7.6,sg*7.3,6.5]],[.64,.92,.28],3)
   rod(hd,[[-2.,sg*5.,6.7],[-5.5,sg*8.4,11.3],[-10.,sg*12.5,15.5]],[2.15,1.76,.12],3)
   arm=B(('L_' if sg>0 else 'R_')+'upr_arm_bind_jnt');orb(arm,[0,sg*1.7,-.7],[11.1,10.5,6.6],3);orb(arm,[.4,sg*1.8,1.2],[11.0,10.6,6.35],2)
  shell(pel,2,-24,12,15,15,20,2,4.8,math.pi);shell(ch,8,-29,13,17,20,24,2,3.3,math.pi);bigblade(rh)
  if raw=='NZMM':bigblade(lh)
  else:
   orb(lh,[2,0,1],[4.5,12.5,23.],2)
   for sg in (-1,1):rod(lh,[[6,0,22],[6,sg*10.3,15],[6,sg*10.3,-9],[5,0,-23]],[1.05,1.12,1.15,.78],3)
  return m
 if raw in ('nzD8','nzD7','E006','nzD5','nzB9','Dw00','Dw01','Dw02','nzDA','rvOF'):
  m.v.clear();m.f.clear();m.j.clear();m.uv.clear()
  if raw=='nzD8':
   orb(ch,[0,0,-8],[27,29,32],2)
   for j in range(15):
    a=j*math.tau/15;cx,cy=math.cos(a),math.sin(a);rad=32.+7*math.sin(j*3)
    rod(ch,[[cx*12,cy*12,7],[cx*22,cy*22,28+j%4],[cx*rad,cy*rad,46],[cx*(rad+9)-cy*8,cy*(rad+9)+cx*8,54+j%5],[cx*(rad+7)-cy*15,cy*(rad+7)+cx*15,63-j%7]],[5.8,4.55,3.3,1.9,.14],1)
   for j in range(4):
    a=j*1.51;center=[24*math.cos(a),26*math.sin(a),-5+j*2];orb(ch,center,[4.0,4.7,6.4],1)
  elif raw in ('nzD7','E006'):
   orb(hd,[2,0,2],[7.5,7.1,8.9],0)
   for sg in (-1,1):orb(hd,[7.6,sg*3.7,3.2],[2.5,1.6,2.0],3)
   for j in range(4):
    a=j*1.57;rod(ch,[[7*math.cos(a),8*math.sin(a),2],[12*math.cos(a),12*math.sin(a),-8],[9*math.cos(a+.5),12*math.sin(a+.5),-19],[6*math.cos(a+1),7*math.sin(a+1),-25]],[1.65,1.45,.95,.08],3)
  elif raw in ('nzD5','nzB9'):
   face=B('mount_bone_head','hd_anim_bind_jnt','bone_head')
   for sg in (-1,1):
    rod(face,[[-2,sg*4,7],[-7,sg*8,11],[-12,sg*11,18]],[2.45,2.15,.2],3);orb(face,[8,sg*6.3,2],[2.9,1.5,2.55],3)
   for j in range(8):
    a=j*math.tau/8;orb(ch,[-2+8*math.cos(a),14*math.sin(a),1.6+8*math.sin(a)],[2.2,2.6,2.8],0)
  elif raw=='rvOF':
   for sg in (-1,1):
    pts=[[-2,sg*3.8,3],[-5,sg*7.1,14],[-11,sg*12,20],[-16,sg*16,23]]
    rod(hd,pts,[1.6,1.4,.94,.13],3);rod(hd,[pts[1],[-1,sg*8.,18],[0,sg*9.,21]],[1.1,.72,.12],3)
  else:
   for j in range(12):
    a=j*math.tau/12;sz=7.+(j%4)*1.5;medallion(ch,[16*math.cos(a),19*math.sin(a),6+4*math.cos(a*3)],[3.5,3.4,sz],3)
   for sg in (-1,1):
    side=B('bone_hand_left' if sg>0 else 'bone_hand_right','L_hand_bind_jnt' if sg>0 else 'R_hand_bind_jnt')
    for j in range(3):medallion(side,[2,sg*(j-1)*3.2,3.8],[2.5,2.6,4.5],3)
  return m
 if raw=='NZ11':
  # Coats, cheeks and digits use the actual animated bear bones. The old mane and
  # muzzle are clipped at the native skinning boundary in the model build.
  m.v.clear();m.f.clear();m.j.clear();m.uv.clear()
  orb(ch,[-9,0,-7],[66,45,51],1);orb(ch,[16,0,-15],[45,40,41],0);orb(hd,[-7,0,5],[32,31,29],1)
  for sg in (-1,1):
   orb(hd,[6,sg*16,-2],[23,18,20],0);orb(hd,[-17,sg*18,26],[9,9,10],1);orb(hd,[-11,sg*18,27],[5,6,6],3)
   orb(hd,[24,sg*22,15],[5.8,4.0,6.4],2);orb(hd,[27.5,sg*23.8,17.7],[1.65,1.3,1.6],0)
   for j in range(3):
    rod(hd,[[24,sg*25,1-j],[26,sg*32,2-j],[25,sg*(42+j),-j*1.6]],[.46,.31,.07],2)
   foot=B('bone_hand_left' if sg==1 else 'bone_hand_right');orb(foot,[1,0,3],[10.9,7.8,6.3],3)
   for paw in (foot,B('bone_leg_left' if sg==1 else 'bone_leg_right')):
    orb(paw,[-2,0,8.8],[12,9.5,17],1);orb(paw,[3,0,1.7],[10,8.,5.7],3)
    for j in range(3):orb(paw,[9,3.3*(j-1),1],[4.5,1.85,2.3],3)
   rod(hd,[[22,sg*19,20],[24,sg*20.8,21.9],[27,sg*19.,20.9]],[.75,1.1,.25],2)
  orb(hd,[32,0,3],[5.6,6.7,4.3],3);orb(hd,[27,0,-3.6],[4.2,4.2,3.8],0)
  tail=B('bear_tail_01_bind_jnt');rod(tail,[[0,0,0],[-13,1,9],[-22,3,25],[-21,4,41],[-12,5,54],[1,7,61],[12,8,59]],[7.1,6.9,6.6,5.2,4.1,2.6,.2],2)
  return m
 if raw in dragons:
  # Long muzzle, brow ridges and tapered bony tail replace the donor's human head.
  pale=raw in ('NZ16','sE13','sE15');skin=0 if pale else 1
  orb(hd,[1.7,0,1.0],[11.8,8.3,8.9],skin);orb(hd,[10,0,0],[11.5,6.2,4.6],skin);orb(hd,[9.5,0,-3.1],[10.6,5.5,2.75],skin)
  for sg in (-1,1):
   orb(hd,[6.4,sg*7.1,3.1],[2.65,1.5,1.75],3);orb(hd,[7.4,sg*8.1,3.2],[.64,.47,1.25],1)
   rod(hd,[[2,sg*6.2,4.9],[7,sg*7.0,5.0],[9,sg*4.7,3.6]],[1.5,1.6,.45],skin)
   orb(hd,[18,sg*3.4,1.6],[1.7,1.05,.72],1)
   for j in range(5):rod(hd,[[16-j*2,sg*(4+.27*j),-.5],[16.3-j*2,sg*(4+.27*j),-2.45]],[.61,.05],0)
   if raw=='NZ15':
    for j in range(3):rod(hd,[[-3-j*.6,sg*(2.7+j),7.3],[-7-j*1.3,sg*(4+j),10.8],[-11-j*1.5,sg*(5+j),12.5]],[1.8,1.25,.07],1)
  rod(pel,[[-5,0,1],[-17,1,-1],[-30,3,-6],[-46,7,-15],[-63,14,-20],[-79,22,-16]],[8.6,8.6,7.2,5.5,3.1,.23],skin)
  for j in range(11):
   origin=[-7-j*.34,0,12-j*2.8];rod(ch,[origin,[origin[0]-2.3,0,origin[2]+3],[origin[0]-4,0,origin[2]+4.2]],[1.55,1.,.08],skin)
  if raw=='NZ15':bigblade(rh,True);shell(pel,3,-13,10,12,12,15,2)
  if raw in ('NZ16','sE15'):
   shell(ch,4,-12,10.4,13.2,10.,13.8,2,2.4);medallion(ch,[10.6,0,-1],[1.5,2.7,3.5])
  if raw=='NZ14':
   arm=B('R_upr_arm_bind_jnt');orb(arm,[0,-1,-2],[9.2,10,13],1);orb(rh,[0,0,3],[8.2,8.3,10.4],1)
  return m
 if raw=='tU20':
  shell(pel,3,-48,9,12,25.5,30,2);shell(pel,3,-44,10.1,13.1,26.2,31,0,3.8,math.pi);shell(ch,6,-12,9.7,12.,9.,10.8,2);locks(1,22);medallion(ch,[10.4,0,4.1],[.9,2,2.9],3)
 if raw=='NZ18':
  shell(pel,3,-36,9,11.3,17,20.2,2);shell(ch,5,-11,10.,12.2,10.1,11.7,0,1.18);locks(1,5);shell(pel,3,.2,10.1,12.1,10.8,12.3,1)
 if raw=='NZ19':shell(pel,4,-24,10.8,13.8,15.,17.,2,3.7);locks(1,4,True)
 if raw in ('tU09','tU17','tU16','tU19'):
  armor=0 if raw=='tU16' else 2
  shell(ch,5,-14,11.5,15.3,10.4,12.2,armor)
  for sg in (-1,1):
   upper=B(('L_' if sg>0 else 'R_')+'upr_arm_bind_jnt');orb(upper,[0,0,0],[9,8.5,5.75],armor)
   if raw in ('tU09','tU17'):
    rod(ch,[[10,sg*.8,2.1],[10,sg*6.1,.5],[7,sg*10.7,4]],[.9,1.15,.38],3)
    orb(upper,[1,sg*1,-1.8],[9.2,8.6,1.2],3)
  shell(pel,4,-6,11.7,13.4,13.1,14.9,armor)
  if raw=='tU09':
   shell(ch,5,-35,12,16.,18,21.5,2,3.8,math.pi)
   for j in range(3):medallion(ch,[10.5,0,2-j*3.2],[1.25,3.8-j*.5,1.45],3)
  if raw=='tU17':
   locks(1,19);bigblade(rh);shell(pel,0,-31,10,13,17,21,2,3.6,math.pi)
   for sg in (-1,1):rod(pel,[[4,sg*12.,0],[5,sg*15,-15],[8,sg*18.5,-29]],[1.1,1.,.55],3)
  if raw=='tU19':
   locks(1,2);orb(rh,[8,0,31],[9.6,7.8,7.1],2)
 if raw=='tU12':
  locks(1,3,True);shell(ch,5,-40,11.4,15.5,19,25,1,3.8,math.pi);shell(pel,3,-30,10.7,13.3,16,19.3,2,3.1)
  for sg in (-1,1):
   orb(ch,[0,sg*13.,4],[7.5,5.2,3.4],3)
   for j in range(5):rod(ch,[[4-j,sg*13.4,3.8],[3-j,sg*15.1,-1.7]],[.85,.55],3)
  shell(ch,5,-1,11.,14.8,11.1,14.6,3,2.6)
 if raw in ('NZ24','nzB1','nzB3','tU05','tU03'):
  fabric=0 if raw=='NZ24' else 2
  shell(pel,3,-42,10.,12.5,17.,21.,fabric)
  if raw=='NZ24':
   for j in range(-6,7):
    o=[5.5,j*.75,-1.8-abs(j)*.3];rod(hd,[o,[6.8,j*.83,-6],[6.2,j*.85,-12],[4.8,j*.85,-19+abs(j)]],[1.55,1.8,1.15,.14],0)
  if raw=='tU03':
   shell(ch,5,-5,11.,13.5,12.,14.1,2);orb(hd,[-2,0,6.9],[7.8,7.9,4.5],2)
  if raw=='tU05':shell(ch,6,-14,11.,13.8,13.,17.1,2,4.4,math.pi)
  if raw=='nzB3':orb(hd,[1.4,0,3.5],[7.2,6.8,8.0],0)
 if raw=='tU18':
  shell(ch,8,-43,11.,14.,20,24,2,5.35,math.pi);orb(hd,[-1,0,5.], [9.2,8.2,9.6],2);orb(hd,[6.8,0,1.6],[3.4,6.5,6.6],0)
  for sg in (-1,1):rod(hd,[[10,sg,2.6],[10,sg*3,2.8],[8.9,sg*4.7,3.6]],[.36,.8,.17],1)
 if raw in ('tU09','tU16','tU17'):
  color=0 if raw=='tU16' else 2;trim=3
  for sg,prefix in ((1,'L_'),(-1,'R_')):
   shoulder=B(prefix+'upr_arm_bind_jnt');fore=B(prefix+'lwr_arm_bind_jnt');hip=B(prefix+'leg_01_bind_jnt');knee=B(prefix+'leg_02_bind_jnt');foot=B('bone_leg_left' if sg>0 else 'bone_leg_right')
   if raw=='tU09':
    for j in range(3):
     orb(shoulder,[-1,sg*(3+j*.9),-.4-j*3.0],[10.7-j*.85,11.4-j*.72,4.2],trim)
     orb(shoulder,[0,sg*(3+j*.9),.65-j*3.0],[10.65-j*.85,11.35-j*.72,4.15],color)
    rod(shoulder,[[-3,sg*4,4],[-4,sg*10,6.3],[-3,sg*14,7.4]],[2.7,2.2,.2],trim,.6)
    for j in range(2):orb(hip,[1,sg*1,-4-j*5],[8.1,8.2,5.5],color)
   if raw!='tU17':
    rod(fore,[[0,0,0],[1,sg*3.5,-5.7],[1,sg*6.5,-11.7]],[6.3,6.8,5.3],color)
    rod(fore,[[1,sg*5.3,-9.1],[1,sg*6.2,-10.7]],[6.0,5.8],trim)
    orb(knee,[4.,0,0.],[6.4,6.7,6.7],trim);rod(knee,[[1,0,-2],[-1,sg*.5,-10],[-1.8,sg*.8,-16]],[6.7,6.1,4.6],color)
    orb(foot,[3.2,0,-2.2],[8.3,5.7,5.6],trim)
  if raw=='tU09':
   orb(hd,[-1.4,0,6.7],[7.9,7.65,4.7],1)
   for j in range(-4,5):rod(hd,[[1,j*1.36,8.4],[4.5,j*1.32,7.3],[6.6,j*1.34,4.7+j*.27]],[1.45,1.6,.18],1)
   for sg in (-1,1):
    rod(ch,[[9.7,sg*13.8,4.1],[13,sg*9.1,1.8],[13.5,sg*.6,-3.4]],[1.25,1.4,.8],trim)
    rod(pel,[[10.5,sg*4.2,.0],[11,sg*10,-6],[4,sg*14.5,-12]],[1.4,1.65,.5],trim)
  if raw=='tU17':orb(ch,[10.7,0,3.5],[2,4.3,4.7],trim)
 if raw=='tU12':
  orb(hd,[-.9,0,6.9],[7.8,7.7,5.1],1);locks(1,2.5,True)
  for j in range(3):orb(ch,[11.5,4.2-j,2.-j*3],[1.5,2.0,1.3],3)
 if raw=='tU10':locks(1,6)
 return m

