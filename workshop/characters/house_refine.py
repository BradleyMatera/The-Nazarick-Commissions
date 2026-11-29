from house_build import *
def skinup():
 p=C/'house_patterns.py';s=p.read_text()
 s=s.replace("'arthas','294955'","'arthas','74aebe'").replace("'E000':('archer'","'E000':('kid'").replace("'E001':('priest'","'E001':('kid'").replace("'H000':('paladin'","'H000':('villager'").replace("'.83,'Ranger'","'.83,'Ranger'")
 s=s.replace("58',.83,'Ranger'","58',1.18,'Ranger'").replace("5d',.87,'Druid'","5d',1.18,'Druid'")
 s=s.replace("chest=B('bone_chest','spine_03", "chest=B('bone_chest','bone_chest_bind_jnt','spine_03").replace("B('bone_hand_right','R_hand_bind_jnt')","B('bone_hand_right','bone_hand_right_bind_jnt','R_hand_bind_jnt')").replace("B('bone_hand_left','L_hand_bind_jnt')","B('bone_hand_left','bone_hand_left_bind_jnt','L_hand_bind_jnt')")
 s=s.replace(" elif role in ('Ranger','Druid'):\n","""  for sg,side in [(-1,'R'),(1,'L')]:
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
""")
 s=s.replace("  if role=='Officer':\n","""  if role=='Butler':
   cloth(-math.pi,math.pi,pp[2]+2,pp[2]-16,12.3,15.3,1,.35)
   for k in range(-5,6):
    t=k/5;q=hp+[5.4,4.4*t,-.8];tube([q,q+[.1,0,-2.3],q+[-1,-t*.6,-3.9-2*(1-t*t)]],[1.25,1.05,.13],head,0,.55)
  if role=='Officer':
""")
 p.write_text(s)
 # Add geometry-specific coloration for the twins' complexions, uncovered ears and hands.
 p=C/'house_build.py';s=p.read_text().replace("masks={};origcount","masks={};skinm={};origcount").replace("  geos.append(trimfaces(bytes(rec),keep))","""   if role in ('Ranger','Druid') and tn_safe(meta,g) and 'main' in nm:
    sm=skinm.setdefault(ref,Image.new('L',(512,512)));sd=ImageDraw.Draw(sm)
    for tri in f[keep & ((pts[:,2]>hp[2]-3.2)|((abs(pts[:,1])>14)&(pts[:,2]<hp[2]-7)))]:
     sd.polygon([tuple(np.clip(uv[j]*511,0,511)) for j in tri],fill=255)
  geos.append(trimfaces(bytes(rec),keep))""")
 s=s.replace('def build(raw):',"def tn_safe(meta,g):return isinstance(meta['materials'][g['m']][0][0],int)\ndef build(raw):")
 s=s.replace("   elif '_orm.' in ref.lower():","    if ref in skinm:im=tint(im,skinm[ref],'986743',.48,role)\n   elif '_orm.' in ref.lower():")
 s=s.replace("raw+code if ref in masks","raw+'R'+code if ref in masks and raw in ('N001','E000','E001','H000') else raw+code if ref in masks")
 p.write_text(s)
if __name__=='__main__':skinup()

