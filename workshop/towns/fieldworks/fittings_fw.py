from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'characters'))
from grip_steel import Arsenal,roster,db,chunks,entries,part
from base_fw import *
def equip(raw,rig,lod):
 m=Arsenal(rig,lod);B=lambda n:m.nodes[n]
 chest=B('bone_chest');hip=B('pelvis_bind_jnt');head=B('hd_anim_bind_jnt');left=B('L_upr_arm_bind_jnt');right=B('R_upr_arm_bind_jnt')
 def p(b):return np.asarray(b['p'],float)
 def tube(b,path,r,k):m.pipe(p(b)+np.asarray(path),r,b,k)
 def gem(b,c,sc,k):m.jewel(p(b)+c,np.asarray(sc),b,k)
 def ball(b,c,sc,k):m.orb(p(b)+c,sc,b,k)
 def leaf(b,a,d,w,depth,k):
  a=np.asarray(a);d=np.asarray(d);t=np.linspace(0,1,max(7,int(16*m.detail)))[:,None];az=np.linspace(0,math.tau,max(9,int(22*m.detail)))[None,:]
  edge=np.sin(np.pi*t)**.77+.013;axis=d/np.linalg.norm(d);cross=np.cross(axis,[1.,0.,0.]);cross/=max(.001,np.linalg.norm(cross));normal=np.cross(cross,axis)
  pos=p(b)+a+t[:,:,None]*d+edge[:,:,None]*(w*np.cos(az)[:,:,None]*cross+depth*np.sin(az)[:,:,None]*normal)
  m.grid(pos,b,k)
 def plaque(b,c,k,stone):
  gem(b,c,[1.9,4.3,5.1],k);gem(b,np.array(c)+[1.1,0,.2],[1.6,2.6,3.1],stone)
 def cords(b,c,sg,length,k):
  for j in range(2):
   path=np.array([[0,0,0],[1,sg*(3+j),-2],[.8,sg*(7+j),-3-j],[0,sg*length,-1.1]])
   tube(b,np.asarray(c)+path,[.45,.64,.55,.40],k)
 if raw=='U000':
  # Paired articulated collar leaves follow the shoulders while the center seal stays on the chest.
  for sg,b in [(1,left),(-1,right)]:
   for k in range(5):
    o=[7-k*2.7,sg*(3+k*1.2),5-k*.6]
    leaf(b,o,[-7-k*1.8,sg*(4+k),-9-k*1.6],2.75,1.05,2 if k%2==0 else 5)
   cords(chest,[12,sg*2,8],sg,11,2)
  plaque(chest,[13,0,6],2,3)
 elif raw=='N000':
  # Curved feather vanes originate on the back of the waist, separate from both arms.
  for sg in (-1,1):
   for j in range(9):
    x=-10-j*.48;y=sg*(3+j*.96);zz=3+j*.76;tip=[-8-.8*j,sg*(8+j*1.45),-18+j*1.65]
    leaf(hip,[x,y,zz],tip,3.6,1.25,5)
    tube(hip,[[x,y,zz],[x+tip[0]*.5,y+tip[1]*.5,zz+tip[2]*.5],[x+tip[0],y+tip[1],zz+tip[2]]],[.48,.46,.14],1)
   cords(chest,[9,sg,7],sg,7,2)
  plaque(chest,[9.9,0,6],2,4)
 elif raw=='N001':
  for sg,b in [(1,left),(-1,right)]:
   for j in range(4):
    leaf(b,[6-j*2.7,sg*2,5-j],[4-j,sg*(8+j*1.35),-3.8-j*1.7],3.2,2.4,4)
    gem(b,[4-j*2.6,sg*(6+j),3-j],[1.6,1.5,2.4],1)
  for j in range(5):gem(chest,[-11,0,10-j*4],[4.4-j*.35,5.2-j*.4,4.8],4)
 elif raw=='E003':
  for sg,b in [(1,left),(-1,right)]:
   for j in range(4):leaf(b,[4-j*2,sg*2,2+j*.6],[-5-j*.8,sg*(6+j*1.5),9+j*1.4],2.65,1.25,3)
   tube(chest,[[8,sg*2,8],[8.7,sg*4,6],[7.8,sg*8,7],[5,sg*10,10]],[.65,.8,.75,.42],6)
  plaque(chest,[10,0,7],1,3)
 elif raw in ('E000','E001'):
  sg=1 if raw=='E000' else -1;b=left if sg>0 else right
  for k in range(5):leaf(b,[2-k,sg*k*.8,2],[1-k*.9,sg*(4.2+k*.85),-7+k*.7],1.8,.68,7 if raw=='E000' else 6)
  for j in range(3):tube(chest,[[5.6,sg*(5-j),3+j],[7,sg*(2-j),j],[6.5,sg*(-2-j),-2+j]],[.48,.64,.42],2)
  gem(hip,[4.9,sg*4,-2],[1.3,2.2,2.8],2 if raw=='E000' else 4)
 else:
  # Six different station insignia and functional kit, fitted above the existing apron and weapon.
  for sg,b in [(1,left),(-1,right)]:
   for j in range(5):
    o=[4-j*2.1,sg*(1+j*.4),2.9-j*.35]
    leaf(b,o,[-1,sg*(3.5+j*.5),-4.5-j*.65],2.1,1,6)
  if raw=='EM00':
   for sg in (-1,1):
    arc=[[7,sg,7],[7.5,sg*4,6.7],[5,sg*7,7.2],[-1,sg*7.7,7.8]]
    tube(chest,arc,[1,1.1,1,.7],5)
   plaque(chest,[8,0,6],1,4)
  elif raw=='EM01':
   for j in range(3):
    off=[3+j*2.6,-7-j*.35,-5+j*.45];ball(hip,off,[1.5,1.5,3.3],3);ball(hip,np.array(off)+[0,0,3.3],[1.1,1.1,1.15],2)
   cords(chest,[8,1,4],1,7,2)
  elif raw=='EM02':
   for sg in (-1,1):tube(chest,[[9,sg,6],[8.7,sg*4,5],[9,sg*3,3.1],[8,sg*7,1.3]],[.6,.75,.65,.25],1)
   for j in range(3):gem(hip,[5+j*1.7,-6,-3-j*.7],[1.2,1.3,2.3],4)
  elif raw=='EM03':
   for j in range(5):
    c=np.array([3.2+j*1.75,-9+j*.6,-4.2]);tube(hip,[c+[0,0,-1.6],c+[0,0,2.4],c+[0,0,3.1]],[.87,.87,.30],2)
   plaque(chest,[9,3.1,4],5,1)
  elif raw=='EM04':
   for j in range(3):
    c=np.array([4+j*1.8,7+j*.42,-4-j*.45]);ball(hip,c,[1.5,1.5,2.4],4);tube(hip,[c+[0,0,1],c+[0,0,3.6]],[.85,.65],2)
   plaque(chest,[8.7,0,6],2,4)
  elif raw=='EM05':
   for sg in (-1,1):
    for j in range(3):leaf(hip,[-3+j*2,sg*7,-1-j*.65],[-4,sg*(5+j),-7-j],2.5,1.2,5 if j%2 else 3)
   for j in range(3):gem(chest,[8,0,6-j*2.8],[1.5,2.2-j*.3,1.7],3)
 return m
def build():
 obj={v[1]:v for v in parse((start/'war3map.w3u').read_bytes())[1]};stats={}
 for raw in units:
  path=next(v[4] for v in obj[raw][2] if v[0]=='umdl').replace('.mdl','.mdx')
  orig=(start/path).read_bytes();src=dict(chunks(orig));rig=roster[raw][0];geos=list(entries(src[b'GEOS']));geo=db[rig]['geo'];mat=len(list(entries(src[b'MTLS'])))-1;assert b'ArsenalGripColor' in src[b'TEXS'] and mat>0
  parts=[];stats[raw]=[]
  for lod in range(4):
   m=equip(raw,rig,lod);assert 25<len(m.v)<65535 and np.isfinite(m.v).all()
   template=next(g for g,z in zip(geos,geo) if z['lod']==lod);detail=m.serialize(template,mat,lod,'Field regalia '+str(lod));parts.append(detail);stats[raw].append([len(m.v),len(m.f)])
  src[b'GEOS']+=b''.join(parts);data=b'MDLX'+b''.join(k+i(len(v))+v for k,v in src.items())
  paths=[path]
  if raw=='N001' and sha(start/path)==sha(start/'Forge/N001.mdx'):paths.append('Forge\\N001.mdx')
  for n in paths:
   p=stage/n;p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(data)
  assert len(list(entries(dict(chunks(data))[b'GEOS'])))==len(geos)+4
 (base/'fittings.json').write_text(json.dumps(stats))
if __name__=='__main__':build()

