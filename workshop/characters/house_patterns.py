from nativeforge import *
# garment, hair, secondary material, trim, movement scale, silhouette
PAT={
'N001':('arthas','74aebe','7bcfe3','81c4d5','9de8f2',1.52,'Sentinel'),
'E000':('kid','e9ede2','eac773','ba413e','d4ad58',1.18,'Ranger'),
'E001':('kid','d4debe','eac773','65773e','c1a15d',1.18,'Druid'),
'E002':('archmage','882f35','25202b','42202b','c8b995',1.05,'Tailcoat'),
'E003':('sylvanas','a3263a','dce4f0','6e243b','cfad83',.97,'Valkyrie'),
'H000':('villager','26242c','d6d6c9','504650','d3c7b0',1.06,'Butler'),
'H001':('guard','736347','242129','5a4735','d8a74f',1.04,'Officer'),
'EM00':('jaina','262638','242635','454152','b9a38c',1.01,'Gauntlet'),
'EM01':('sorceress','2c292a','a03f36','862f38','cda157',1.03,'Cleric'),
'EM02':('jaina','292737','272533','4b475d','bfc4d4',1.03,'Storm'),
'EM03':('archer','414744','bc7954','696254','b19d66',.88,'Rifle'),
'EM04':('sorceress','302a35','e6be68','726355','d5b568',1.06,'Slime'),
'EM05':('jaina','302a3c','5b405c','78507c','cda9ac',.88,'Insect'),
'NZ01':('angel','b48685','d09ca0','c3a69e','ecce94',.77,'Cherub'),
'NZ02':('golem','524a4a','454047','70616a','b29663',1.8,'Monolith'),
'NZ03':('jaina','e5dece','302630','a3353a','c6a66b',1.03,'Shrine'),
'NZ04':('acolyte','46414a','24212e','5b555e','a79583',1.04,'Veil'),
'NZ05':('sorceress','292631','a07555','615249','cdb491',1.05,'Hound'),
'NZ06':('penguin','222c39','e5dac7','78664b','b0a083',1.,'Steward'),
'NZ07':('acolyte','655263','896c76','835e70','aaa18e',1.06,'Examiner'),
'NZ08':('spider','483734','35292b','6d5035','cba551',.79,'Scarab'),
'NZ09':('golem','4d342f','693829','a84a2c','ef9643',1.35,'Magma'),
'NZ27':('spider','414042','373b37','646253','ab9365',1.32,'Brood'),
'NZ25':('warden','7b283a','7a3849','a04652','bf9868',1.07,'Ruby')}
PAT['NZ22']=('woman','302a30','d8b573','685348','b79158',1.,'Attendant')
maid_troop=('woman','252a37','46362d','4d5361','a7a7b0',.97,'Houseguard')
def kit(raw,lod):
 rig,_,_,_,_,_,role=PAT[raw];bones=db[rig]['bones'];by={v['n']:v for v in bones};byid={v['id']:v for v in bones}
 def B(*names):
  for n in names:
   if n in by:return by[n]['id']
  return bones[0]['id']
 p=lambda id:np.array(byid[id]['p'],float)
 head=B('hd_anim_bind_jnt','bone_head','spider_head_bind_jnt');chest=B('bone_chest','bone_chest_bind_jnt','spine_03_bind_jnt','spine_02_bind_jnt');hip=B('pelvis_bind_jnt','bone_turret');rh=B('bone_hand_right','bone_hand_right_bind_jnt','R_hand_bind_jnt');lh=B('bone_hand_left','bone_hand_left_bind_jnt','L_hand_bind_jnt');hp=p(head);cp=p(chest);pp=p(hip);hand=p(rh);s=Surf();d=[1,.73,.48,.32][lod];ct=lambda n:max(5,round(n*d));tau=math.tau
 def tube(pts,rads,b,c=3,flat=1,quality=14):
  pts=np.array(pts,float);rads=np.array(rads,float)
  def sample(t):
   v=t*(len(pts)-1);j=min(int(v),len(pts)-2);return (1-v+j)*pts[j]+(v-j)*pts[j+1]
  s.tube(sample,lambda t:max(.025,float(np.interp(t,np.linspace(0,1,len(rads)),rads))),b,c,ct(quality),ct(max(12,len(pts)*4)),flat)
 def orb(center,sz,b,c=2):
  center=np.array(center);sz=np.array(sz)
  def at(t,u):
   a=u*tau;lat=(t-.5)*math.pi;return center+sz*[math.cos(lat)*math.cos(a),math.cos(lat)*math.sin(a),math.sin(lat)]
  s.ring(at,ct(24),ct(14),b,c)
 def oval(center,ry,rz,b,c=3,radius=.5):
  pts=[np.array(center)+[0,ry*math.cos(a),rz*math.sin(a)] for a in np.linspace(0,tau,27)];tube(pts,[radius]*len(pts),b,c)
 def cloth(lo,hi,top,bottom,r1,r2,c,fold=1,upper=False):
  rows=ct(20);cols=ct(int((hi-lo)*11));start=len(s.v)
  for j in range(rows+1):
   t=j/rows;z=top+(bottom-top)*t
   for k in range(cols+1):
    a=lo+(hi-lo)*k/cols;ca,sa=math.cos(a),math.sin(a);r=r1+(r2-r1)*t**.86+fold*math.cos(13*a+t)*t
    ring=np.array([pp[0]+ca*r*.78-(2.2*t*t if not upper else -max(0,ca)),pp[1]+sa*r,z+fold*math.cos(6*a)*t])
    sk=[v for v in bones if 'skirt' in v['n'] and (v['n'].startswith('L_') if sa>.2 else v['n'].startswith('R_') if sa<-.2 else v['n'].startswith('B_'))]
    if upper:joint=(chest,hip,round(255*(1-t)))
    elif sk:
     best=min(sk,key=lambda x:np.linalg.norm(np.array(x['p'])-ring));joint=(hip,best['id'],round(255*max(0,1-t*2.2)))
    else:joint=hip
    s.point(ring,((c+.02+.96*k/cols)/4,.025+.95*t),joint)
  for j in range(rows):
   for k in range(cols):
    a=start+j*(cols+1)+k;q=a+cols+1;s.f.extend([(a,q,a+1),(a+1,q,q+1)])
 def blade(h,b,size,side):
  tube([h+[-5,0,-7],h,h+[6,side*2,8]],[1.7,1.7,1.4],b,3)
  tube([h+[3,-5,5],h+[5,0,8],h+[3,5,5]],[.7,1.35,.7],b,3)
  tube([h+[5,0,8],h+[10,side*1,16],h+[size*.68,side*4,size*.65],h+[size,side*6,size]],[1.3,3.6,3.4,.05],b,2,.26)
 def rod(h,b,length,cell=3):
  top=h+[4,0,length*.71];tube([h+[-2,0,-length*.34],h,top],[1.2,1.5,1.1],b,cell);return top
 def glasses():
  for sg in (-1,1):oval(hp+[6.6,sg*2.9,3.5],2.45,1.7,head,3,.36)
  tube([hp+[6.7,-1,3.6],hp+[7.2,0,4.3],hp+[6.7,1,3.6]],[.31,.31,.31],head,3)
 def crown(b,center,r,points,cell):
  segs=points*8;pts=[]
  for k in range(segs+1):
   a=tau*k/segs;pts.append(center+[r*math.cos(a),r*math.sin(a),1.6])
  tube(pts,[.9]*len(pts),b,cell)
  for k in range(points):
   a=tau*k/points;pos=center+[r*math.cos(a),r*math.sin(a),2];tube([pos,pos+[0,0,3],pos+[math.cos(a),math.sin(a),6]],[1.35,1.0,.12],b,cell)
 maid=raw.startswith('EM') or role in ('Hound','Attendant','Houseguard')
 if maid or role in ('Valkyrie','Shrine','Veil'):
  floor=pp[2]*(.54 if role in ('Rifle','Gauntlet','Insect') else .18 if role=='Shrine' else .30)
  cloth(-math.pi,math.pi,pp[2]+2,floor,10.3,21 if role=='Rifle' else 24.3,2 if role in ('Valkyrie','Shrine') else 1,1.2)
  if maid:
   cloth(-1.20,1.20,pp[2]+1.1,floor+1.8,11.3,23.4 if role=='Rifle' else 25.3,0,.77)
   cloth(-.82,.82,cp[2]+5,pp[2]+.8,14.,11.2,0,.22,True)
   for j in range(21):
    a=-1.17+2.34*j/20;r=23 if role=='Rifle' else 25
    soft=pp+[math.cos(a)*r*.78-2.1,math.sin(a)*r,floor-pp[2]+1.8];orb(soft,[1.5,1.6,1.25],hip,0)
   for j in range(13):
    a=(j-6)*.185;orb(hp+[-1.2,6.4*math.sin(a),5.8+4.2*math.cos(a)],[1.6,1.7,1.25],head,0)
   for sg in (-1,1):
    sh=B(('L_' if sg>0 else 'R_')+'upr_arm_bind_jnt');sp=p(sh)
    for j in range(5):orb(sp+[1.8*math.cos(j*.7),sg*(1+j*.64),2.3*math.sin(j*.7)],[4.6,1.75,2.1],sh,0)
 if role=='Sentinel':
  # Armored biped drives the entire silhouette, including its synthetic lower pair of arms.
  for sg,side in [(-1,'R'),(1,'L')]:
   up=B(side+'_upr_arm_bind_jnt');el=B(side+'_lwr_arm_bind_jnt');hd=rh if sg<0 else lh
   wrist=p(hd);a=p(up)+[-1,-sg*3,-11];b=p(el)+[-6,sg*1,-10];c=wrist+[4,sg*7,-13]
   tube([a,(a+b)/2,b],[5.3,6.1,3.2],up,2,.84)
   tube([b,(b+c)/2,c],[3.8,5.5,2.9],el,2,.82)
   for j in range(3):tube([c,c+[4,sg*(j-1)*2,0],c+[6,sg*(j-1)*2.7,-4]],[1.45,1.10,.25],hd,2)
   blade(c,hd,35,sg);blade(wrist,hd,52,sg)
   for j in range(5):
    sp=p(up)+[-j*1.3,sg*(j+2),1-j*.3];tube([sp,sp+[-3,sg*3,6],sp+[-7-j,sg*(5+j),11+j*1.8]],[4.4,3.2,.10],up,2,.59)
   start=hp+[3,sg*5,8];tube([start,start+[-1,sg*3,6],start+[-5,sg*7,17],start+[-10,sg*10,23]],[1.55,1.23,.74,.10],head,2)
   eye=hp+[8.4,sg*3.7,3.5];orb(eye,[1.4,2.3,1.4],head,0)
  for j in range(7):
   z=cp[2]+8-j*3.1;orb([cp[0]+8.3,0,z],[4.5,11.2-abs(j-2)*.8,2.8],chest if j<4 else hip,2)
  for sg,side in [(-1,'R'),(1,'L')]:
   leg=B(side+'_leg_bind_jnt','bone_leg_'+('left' if sg>0 else 'right'),side+'_shin_bind_jnt')
   foot=B('bone_foot_'+('left' if sg>0 else 'right'),side+'_foot_bind_jnt')
   if foot!=bones[0]['id']:
    q=p(foot)
    for k in range(3):
     v=q+[4,sg*(k-1)*2.4,0];tube([v,v+[4,0,-1],v+[8,sg*(k-1)*.8,-2]],[1.6,1.1,.12],foot,2,.62)
   if leg!=bones[0]['id']:orb(p(leg)+[4,0,-2],[3.8,4.8,7.1],leg,2)
   for n in range(5):
    a=cp+[-9,sg*(8-n*.6),8-n*4];tube([a,a+[-3,sg*3,2],a+[-8-n,sg*5,5]],[2.9,2.4,.16],chest,2,.62)
 elif role in ('Ranger','Druid'):
  cloth(-math.pi,math.pi,cp[2]+4,pp[2]-2,8.0,8.9,0,.20,True)
  cloth(-2.7,2.7,cp[2]+4,pp[2]-2,8.35,9.1,2,.16,True)
  if role=='Druid':cloth(-math.pi,math.pi,pp[2]+1,pp[2]-14,8.7,13.1,2,.62)
  else:
   for sg in [-1,1]:
    thigh=B(('L_' if sg>0 else 'R_')+'upr_leg_bind_jnt',('L_' if sg>0 else 'R_')+'thigh_bind_jnt','pelvis_bind_jnt')
    orb(pp+[0,sg*4.6,-5],[5.5,5.35,8],thigh,0)
  for j in range(4):orb(cp+[6.7,0,2-j*2.8],[.45,.72,.65],chest,3)
  for sg in [-1,1]:
   for j in range(5):
    v=hp+[-1.2,sg*(3+j*.48),5.4-j*.28];tube([v,v+[-1.2,sg*.6,-2.2],v+[-3.,sg*.9,-4.5-j*.55]],[1.3,1.15,.12],head,3,.60)
  for sg in (-1,1):
   start=hp+[0,sg*4.5,2];tube([start,start+[-3,sg*4,1.5],start+[-6,sg*7.5,4.5]],[2.1,1.8,.09],head,2,.49)
  if role=='Ranger':
   tube([hand,hand+[5,-2,-14],hand+[18,-6,-22],hand+[27,-9,-17],hand+[29,-10,-9]],[1.9,1.4,.9,.55,.16],rh,3)
  else:
   top=rod(hand,rh,64,2)
   for sg in (-1,1):tube([top+[0,0,-7],top+[1,sg*4,1],top+[-2,sg*5,8],top+[0,sg*3,10]],[1.8,1.4,.85,.18],rh,3)
   orb(top+[0,0,3],[2.7,2.6,4],rh,2)
 elif role=='Tailcoat':
  glasses();cloth(-2.95,2.95,pp[2],pp[2]*.56,12,17,2,.55)
  t=pp+[-7,0,-3];tube([t,t+[-10,0,-8],t+[-23,3,-12],t+[-31,8,-7],t+[-38,9,2]],[3.7,3.2,2.2,1.5,.2],hip,3)
 elif role=='Valkyrie':
  top=rod(hand,rh,88,3);tube([top+[0,0,-11],top+[0,0,3],top+[1,0,14],top+[2,0,28]],[3.1,6,3,.08],rh,2,.52);crown(head,hp+[0,0,6],6.1,5,3)
 elif role=='Butler' or role=='Officer':
  cloth(-math.pi,math.pi,cp[2]+9,pp[2]-5,14.2,13.1,1,.25,True)
  for j in range(5):orb(cp+[10,2,5-j*3],[.62,.78,.8],chest,3)
  if role=='Butler':
   cloth(-math.pi,math.pi,pp[2]+2,pp[2]-16,12.3,15.3,1,.35)
   for k in range(-5,6):
    t=k/5;q=hp+[5.4,4.4*t,-.8];tube([q,q+[.1,0,-2.3],q+[-1,-t*.6,-3.9-2*(1-t*t)]],[1.25,1.05,.13],head,0,.55)
  if role=='Officer':
   orb(hp+[5.4,0,2],[3.6,6.5,7.6],head,0)
   for sg in (-1,1):orb(hp+[8.4,sg*2.7,3.4],[.60,1.35,1.2],head,1)
   orb(hp+[1,0,9.8],[8.4,8.2,2.5],head,2);orb(hp+[4,0,8.7],[9.9,7.9,.95],head,1)
  else:
   for sg in (-1,1):tube([cp+[10,0,4],cp+[9,sg*6,10],cp+[4,sg*7,13]],[.6,1.8,.55],chest,0,.5)
 elif role=='Attendant':
  # Cupped woven work basket with an arched handle attached to the wrist.
  center=hand+[2,1,-12]
  for tier in range(5):
   pts=[center+[6.2*math.cos(a),4.9*math.sin(a),tier*.95] for a in np.linspace(0,tau,25)];tube(pts,[.65]*len(pts),rh,3)
  for j in range(12):
   a=j*tau/12;v=center+[6.2*math.cos(a),4.9*math.sin(a),0];tube([v,v+[0,0,4.4]],[.55,.55],rh,2)
  pts=[center+[6.2*math.cos(a),0,4.4+8.7*math.sin(a)] for a in np.linspace(0,math.pi,17)];tube(pts,[.78]*len(pts),rh,3)
  for sg in [-1,1]:
   v=hp+[-4.4,sg*4.,5];tube([v,v+[-1.3,sg*3,-1],v+[-2.6,sg*3.5,-4.5]],[1.2,2.4,.3],head,0,.5)
 elif role=='Houseguard':
  for joint in (rh,lh):
   h=p(joint);orb(h,[3.35,3.3,3.7],joint,2);tube([h,h+[4,0,5],h+[9,0,14]],[.9,2.0,.07],joint,3,.34)
 elif role=='Gauntlet':
  glasses()
  for b in (lh,rh):
   h=p(b);orb(h,[5.5,5.8,5.4],b,2)
   for j in range(4):orb(h+[3.6,(j-1.5)*2.1,-1],[2.4,1.6,2.],b,3)
 elif role=='Cleric':
  top=rod(hand,rh,52,1);orb(top,[6,5.8,8],rh,2)
  for j in range(6):
   a=tau*j/6;sp=top+[4.1*math.cos(a),4.1*math.sin(a),-.5];tube([sp,sp+[2*math.cos(a),2*math.sin(a),4],sp+[0,0,9]],[1.7,1.2,.2],rh,3)
 elif role=='Storm':
  top=rod(hand,rh,49,2);oval(top+[0,0,2],3.7,5,rh,3,.76);orb(top+[0,0,2],[1.6,2,2.3],rh,2)
  tube([hp+[-4,0,6],hp+[-7,0,9],hp+[-10,0,3],hp+[-12,0,-13]],[2.9,3.3,3,.55],head,1)
 elif role=='Rifle':
  tube([hand+[-12,0,-3],hand+[-7,0,-2],hand,hand+[17,0,2],hand+[31,0,2]],[3.6,4.3,3.1,2.1,1.4],rh,2,.66)
  tube([hand+[5,0,5],hand+[23,0,5],hand+[33,0,5]],[1.35,1.25,1.3],rh,1)
  orb(hp+[6.7,-2.6,3.4],[1.2,2.6,2.2],head,1)
 elif role=='Slime':
  orb(hand+[0,-1,-4],[3.3,3.3,4.4],rh,2);tube([hand+[0,-1,-1],hand+[0,-1,3]],[1.4,1.2],rh,3)
  for sg in (-1,1):
   for j in range(3):
    v=hp+[-2,sg*(4+j*.8),5];pts=[v+[math.cos(k*.8+j)*1.7,sg*math.sin(k*.8+j)*1.6,-k*1.65] for k in range(11+j)]
    tube(pts,[1.85,1.6,.25],head,3)
 elif role in ('Insect','Hound','Examiner'):
  if role=='Insect':
   orb(hp+[5.5,0,1],[3.5,6.4,7],head,0)
   for sg in (-1,1):
    tube([hp+[8.2,sg*1.2,2.4],hp+[8.4,sg*2.8,3],hp+[7.5,sg*4.2,3.5]],[.35,.73,.16],head,1);orb(hp+[-1,sg*5.1,6.4],[3,3,3.3],head,2)
   orb(hand+[2,0,0],[6.2,4,3],rh,2)
  elif role=='Hound':
   orb(hp+[6.2,0,0],[6.0,4.8,3.5],head,2);orb(hp+[11.3,0,1.3],[1.4,2.4,1.6],head,1)
   for sg in (-1,1):tube([hp+[-1,sg*4.4,5],hp+[-2.3,sg*7.8,1],hp+[-3,sg*7.4,-5]],[2.8,3.2,.85],head,2,.56)
   rod(hand,rh,55)
  else:
   for j in range(-3,4):
    t=hp+[5,j*1.5,0];tube([t,t+[3,j*.55,-3],t+[4,j*.9,-8],t+[1,j*1.4,-12]],[1.8,1.4,.97,.17],head,2)
   tube([hand,hand+[0,0,4],hand+[1,0,24]],[1.8,.9,.1],rh,3)
 elif role=='Shrine':
  for sg in (-1,1):
   h=p(lh if sg>0 else rh);orb(h,[4.7,4.8,6.6],lh if sg>0 else rh,0)
  for j in range(4):tube([hand+[j-.5,0,-1],hand+[j-1,0,-8-j]],[1.1,1.1],rh,0,.13)
 elif role=='Veil':
  for sg in (-1,1):tube([hand+[0,sg*3,-7],hand,hand+[2,sg*2,4],hand+[6,sg*5,18]],[1.2,1.45,1.4,.15],rh,3,.44)
 elif role=='Cherub':
  orb(cp,[13,12,17],chest,2);orb(cp+[8,0,11],[12,11,12],chest,2)
  pts=[cp+[11*math.cos(a),11*math.sin(a),27] for a in np.linspace(0,tau,31)];tube(pts,[1.2]*len(pts),chest,3)
 elif role in ('Monolith','Magma','Ruby'):
  orb(cp+[10,0,3],[6.5,9,12],chest,3)
  for sg in (-1,1):
   for j in range(5):
    v=cp+[2-j,sg*(9+j*2),6+j];tube([v,v+[-2,sg*2,4],v+[-6,sg*(4+j),10+j]],[3.6,2,.15],chest,2)
 elif role in ('Scarab','Brood'):
  if role=='Scarab':crown(head,hp+[0,0,8],8,7,3)
  for sg in (-1,1):
   for j in range(6):
    st=pp+[-5*j,sg*(9+j*.4),7];tube([st,st+[-2,sg*4,3],st+[-7,sg*(6+j),8+j*.6]],[2.5,1.5,.12],hip,2)
 elif role=='Steward':
  rod(hand,rh,40,2);orb(cp+[6,0,6],[1.3,3.6,1.4],chest,3)
 return s

