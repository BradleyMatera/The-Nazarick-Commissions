from house_archive import *
from math import pi, sin, cos
# The two spell slots also serve the real CompanyArt caster. Each tuple is
# right shoulder sweep, left sweep, elbow flexion and torso turn, in degrees.
poses={
'N000':('Wing guard','Shielded advance',(-22,32,17,9)),
'N001':('Crossed blades','Glacial counter',(38,-35,28,19)),
'E000':('Whip lash','Beast signal',(66,-16,54,20)),
'E001':('Staff planting','Earth invocation',(-34,49,33,-14)),
'E002':('Commanding hand','Infernal decree',(23,10,24,-11)),
'E003':('Lance thrust','Blood offering',(48,-25,23,22)),
'H000':('Straight punch','Open-hand guard',(59,-31,46,17)),
'H001':('Formal salute','Impersonation cue',(-35,-12,42,12)),
'EM00':('Guarded jab','Cross counter',(50,-38,42,18)),
'EM01':('Mace blessing','Invocation',(32,42,26,-16)),
'EM02':('Lightning release','Grounded channel',(38,-28,37,11)),
'EM03':('Rifle brace','Recoil recovery',(15,-18,35,-5)),
'EM04':('Corrosive offering','Concealed strike',(15,37,27,13)),
'EM05':('Talisman fan','Swarm release',(47,36,22,-15)),
'NZ01':('Folded vigil','Open-wing blessing',(-16,17,10,9)),
'NZ02':('Stone hammer','Ground impact',(31,-45,22,-12)),
'NZ03':('Warding sweep','Ritual seal',(20,27,33,14)),
'NZ04':('Sheared thread','Divining reach',(23,-16,33,6)),
'NZ05':('Healing sign','Staff ward',(35,19,15,-7)),
'NZ06':('Steward’s bow','Inspection sweep',(11,-14,12,16)),
'NZ07':('Instrument lift','Probing gesture',(28,14,36,10)),
'NZ08':('Royal summons','Chitin guard',(27,-21,12,15)),
'NZ09':('Furnace surge','Crushing blow',(48,-31,39,19)),
'NZ27':('Brood summons','Hunting lunge',(16,30,21,-12)),
'NZ25':('Ruby strike','Blade return',(32,-41,32,23))}
poses['NZ22']=('Offering hand','Sheltering gesture',(21,-32,24,8))
def qmul(a,b):
 v=a[:3]*b[3]+b[:3]*a[3]+np.cross(a[:3],b[:3]);return np.r_[v,a[3]*b[3]-a[:3]@b[:3]]
def nrm(v):return v/max(1e-9,np.linalg.norm(v))
def rotation(track,spans,axis,deg):
 _,n,kind,glob=struct.unpack_from('<4sIII',track)
 if glob!=0xffffffff:return track
 mul=3 if kind>=2 else 1;stride=4+mul*16;records={}
 for j in range(n):
  off=16+j*stride;t=u32(track,off);records[t]=np.frombuffer(track[off+4:off+stride],'<f4').reshape(mul,4).copy()
 old=records.copy();ax=nrm(np.array(axis,dtype=float))
 for mode,(lo,hi) in enumerate(spans):
  local=sorted(k for k in old if lo<=k<=hi)
  if not local:continue
  for k in sorted(set(local+[round(lo+(hi-lo)*v/8) for v in range(9)])):
   if k in old:arr=old[k]
   else:
    ind=np.searchsorted(local,k);left=local[max(0,ind-1)];right=local[min(len(local)-1,ind)]
    f=(k-left)/(right-left) if right>left else 0
    a=old[left][0];b=old[right][0];b=b if a@b>=0 else -b
    q=nrm((1-f)*a+f*b);arr=np.tile(q,(mul,1))
   t=(k-lo)/(hi-lo);a=sin(pi*t)**2*(1 if mode==0 else -.85)*deg*pi/360
   dq=np.r_[ax*sin(a),cos(a)];records[k]=np.stack([nrm(qmul(v,dq)) if np.linalg.norm(v)>.5 else v for v in arr])
 return struct.pack('<4sIII',b'KGRT',len(records),kind,glob)+b''.join(i(k)+a.astype('<f4').tobytes() for k,a in sorted(records.items()))
def gesture(raw):
 srcpath=F/'N000.mdx' if raw=='N000' else assets/(raw+'.mdx');src=dict(chunks(srcpath.read_bytes()));rig='sorceress' if raw=='N000' else PAT[raw][0]
 original=dict(chunks((C/'studio/references'/(rig+'.mdx')).read_bytes()));seqs=original[b'SEQS'];names=db[rig]['seq'];en=list(range(len(names)));chosen=[]
 for patterns in (['^Spell 1','Attack Spell','Spell Slam','^Attack','Stand 2'],['Channel','Attack 2','Stand Victory','Stand 3','Stand Ready','Stand 2']):
  idx=next(j for pat in patterns for j in en if re.search(pat,names[j],re.I) and j not in chosen);chosen.append(idx)
 spans=[struct.unpack_from('<II',seqs,j*132+80) for j in chosen];seq=bytearray(src[b'SEQS'])
 for j,idx in enumerate(chosen):
  rec=seqs[idx*132:(idx+1)*132];seq[(17+j)*132+80:(18+j)*132]=rec[80:]
  if j==0 and rig in ('kid','penguin'):seq[2*132+80:3*132]=rec[80:]
 src[b'SEQS']=bytes(seq);r,l,e,s=poses[raw][2];angles={'R_upr_arm_bind_jnt':([.2,.75,.6],r),'L_upr_arm_bind_jnt':([.2,.75,-.6],l),'R_lwr_arm_bind_jnt':([.2,.3,1],e),'L_lwr_arm_bind_jnt':([.3,.2,1],-.64*e),'spine_02_bind_jnt':([.1,.2,1],s),'hd_anim_bind_jnt':([.1,.9,.2],-.28*s),'leg_LF1_01_bind_jnt':([.2,.7,.3],l),'leg_RF1_01_bind_jnt':([.2,.7,-.3],r)}
 bones=original[b'BONE'];p=0;out=[];animated=0
 while p<len(bones):
  ln=u32(bones,p);node=bones[p:p+ln];name=node[4:84].split(b'\0')[0].decode();j=96;blocks=[]
  while j<ln:
   tag,count,interp,glob=struct.unpack_from('<4sIII',node,j);assert tag in (b'KGTR',b'KGSC',b'KGRT'),tag
   end=j+16+count*(4+(16 if tag==b'KGRT' else 12)*(3 if interp>=2 else 1));tr=node[j:end]
   if tag==b'KGRT' and name in angles:
    updated=rotation(tr,spans,*angles[name]);animated+=updated!=tr;tr=updated
   blocks.append(tr);j=end
  alltracks=b''.join(blocks);out.append(i(96+len(alltracks))+node[4:96]+alltracks+bones[p+ln:p+ln+8]);p+=ln+8
 assert p==len(bones) and animated>=2,(raw,animated);src[b'BONE']=b''.join(out)
 if raw=='NZ02':
  # The stone colossus and the lava guardian share a donor but only Guren glows.
  tx=bytearray(src[b'TEXS'])
  tid=next(j for j,n in enumerate(db[rig]['textures']) if 'emissive' in n.lower());a=4+268*tid;tx[a:a+260]=b'House\\UnlitInput.dds'.ljust(260,b'\0');src[b'TEXS']=bytes(tx)
 target=assets/(raw+'.mdx');target.write_bytes(b'MDLX'+b''.join(k+i(len(v))+v for k,v in src.items()))
 return {'casts':poses[raw][:2],'jointsChanged':animated,'sourceClips':[names[j] for j in chosen]}
if __name__=='__main__':
 details={raw:gesture(raw) for raw in poses};(H/'gestures.json').write_text(json.dumps(details,indent=2));print([(r,v['jointsChanged']) for r,v in details.items()])
