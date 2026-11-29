from grip_steel import *
from province_build import source,build_one
from house_build import dds
import traceback
stash=G/'source';stash.mkdir(exist_ok=True)
def materials():
 y,x=np.mgrid[0:256,0:1024];u=(x%128)/127.;v=y/255.;index=x//128;rng=np.random.default_rng(97);noise=rng.uniform(-1.,1.,x.shape)
 base=np.array([[91,53,36],[179,195,201],[188,146,76],[119,47,57],[118,202,222],[60,65,81],[215,206,174],[132,97,65]])[index]
 shade=.91+.09*np.cos(2*np.pi*(u-.5))+.027*noise+.022*np.sin(v*250+u*4)
 shade+=np.where(index==0,.060*np.cos(315*v+9*np.sin(35*u)),0)+np.where(index==7,.060*np.cos(120*u+4*np.sin(11*v)),0)
 albedo=np.uint8(np.clip(base*shade[:,:,None],0,255));normal=np.uint8(np.stack((127+5*np.cos(160*u+5*v),127+6*np.sin(165*v+6*u),np.full_like(u,254)),2));orm=np.uint8(np.stack((np.full_like(x,239),np.choose(index,[210,89,110,141,74,117,182,204]),np.choose(index,[5,209,202,26,15,194,8,0]),np.zeros_like(x)),2))
 return [dds(Image.fromarray(img),nm,limit=1024) for img,nm in ((albedo,'ArsenalGripColor'),(normal,'ArsenalGripNormal'),(orm,'ArsenalGripSurface'))]
def prepare():
 assert digest(candidate)==(P/'verified.sha256').read_text().strip()
 h=opened(candidate)
 try:
  for raw in roster:assert extract(h,base_path(raw).encode(),str(stash/(raw+'.mdx')),0),raw
 finally:cl(h)
 # Ainz's original eight animation slots are identical to the first eight labels on the fitted lich.
 profiles['U000']=('lich','overlord','sevenstaff','2d2733','e8dfc3','594270','c5a261');build_one('U000');shutil.copyfile(assets/'U000.mdx',stash/'U000.mdx');profiles.pop('U000')
 materials()
def node_skin(rec):
 return part(rec,b'SKIN','<u2',1).reshape(-1,8)
def strip(rec,ids):
 f=part(rec,b'PVTX','<u2',1).reshape(-1,3);s=node_skin(rec);w=(np.isin(s[:,:4],ids)*s[:,4:]).sum(1);return trimfaces(bytes(rec),np.mean(w[f],axis=1)<128)
def shell_bits(m,rig,raw):
 if raw!='U000':return
 b=m.bone('bone_chest');pel=m.bone('pelvis_bind_jnt');head=m.bone('hd_anim_bind_jnt');p=lambda x:np.array(x['p']);a=np.linspace(0,math.tau,max(18,round(55*m.detail)));t=np.linspace(0,1,max(5,round(13*m.detail)))[:,None]
 # The donor's tall helmet obscures the eyes from the strategy camera. Author a
 # continuous skull surface, including the temple and orbital hollows, in bind space.
 face=p(head)+[2.,0.,3.]
 az=np.linspace(-math.pi,math.pi,max(25,round(80*m.detail)))
 lat=np.linspace(-math.pi/2,math.pi/2,max(15,round(42*m.detail)))[:,None]
 yy=7.9*np.cos(lat)*np.sin(az);zz=np.broadcast_to(9.7*np.sin(lat),yy.shape)
 fx=7.5*np.cos(lat)*np.cos(az)
 depress=np.exp(-((np.abs(yy)-3.25)/2.6)**2-((zz-.25)/2.3)**2)
 fx-=3.3*depress*np.clip(np.cos(az),0.,1.)
 m.grid(face+np.stack((fx,yy,zz),axis=-1),head,6)
 for sg in (-1,1):
  eye=face+[6.18,sg*3.20,.35]
  m.orb(eye,[1.03,2.48,1.98],head,5)
  m.orb(eye+[1.00,0,.03],[.44,.64,.74],head,3)
  m.pipe(face+np.array([[6.6,sg*.8,2.5],[7.0,sg*3.6,3.3],[4.9,sg*6.1,2.4]]),[.54,1.03,.68],head,6)
  m.pipe(face+np.array([[5.9,sg*5.9,-1.8],[6.9,sg*4.7,-3.0],[6.3,sg*3.7,-4.0]]),[.85,1.06,.82],head,6)
  m.pipe(face+np.array([[1.2,sg*5.9,-1.4],[3.1,sg*5.4,-6.7],[6.1,sg*3.4,-8.7],[7.1,0,-9.1]]),[1.05,1.24,1.32,.93],head,6)
 m.orb(face+[7.07,0,-2.6],[.58,1.08,1.53],head,5)
 for j in range(-3,4):
  m.orb(face+[7.0-.10*j*j,j*.93,-5.25+abs(j)*.09],[.78,.50,1.25],head,6)
  m.orb(face+[6.78-.10*j*j,j*.92,-7.35+abs(j)*.08],[.68,.48,.78],head,6)
 arc=np.linspace(.66,math.tau-.66,max(17,round(52*m.detail)));s=np.linspace(0,1,max(7,round(13*m.detail)))[:,None]
 rad=(1-s)**.52;hood=np.stack(np.broadcast_arrays(-2+12.8*rad*np.cos(arc),12.6*rad*np.sin(arc),-11+26*s+1.8*rad*np.cos(arc)),axis=-1)
 m.grid(face+hood,head,5,True)
 for edge in (hood[:,0,:],hood[:,-1,:]):m.pipe(face+edge,[.79]*len(edge),head,2)
 for bone,z1,z2,r1,r2,c in ((pel,4,-47,13,24,5),(b,11,-20,16,13,5)):
  rad=r1+(r2-r1)*t+1.4*t*np.cos(a*13);arr=np.stack(np.broadcast_arrays(rad*np.cos(a)*.82,rad*np.sin(a),z1+(z2-z1)*t),axis=-1);m.grid(p(bone)+arr,bone,c,True)
 for sg in (-1,1):
  sh=m.bone(('L_' if sg>0 else 'R_')+'upr_arm_bind_jnt');q=p(sh);m.orb(q+[0,sg*2,1],[13,12.8,8.4],sh,2);m.orb(q+[1,sg*2.6,3],[11.8,12,8.2],sh,3)
  pa=p(b);m.pipe(pa+np.array([[9,sg*.8,-15],[14,sg*5,1],[8,sg*9,14],[0,sg*14,19],[-8,sg*17,18]]),[1.8,2.3,2.35,2.7,1.1],b,2)
def extra_fingers(m,g,sg,offset):
 a,p,n=g['axis'],g['palm'],g['inside'];anchor=g['origin']+offset;r=g['r'];h={'id':g['hand']}
 m.orb(anchor-p*3.3-n*r*1.15,[4.1,3.9,3.2],h,4)
 for j in range(4):
  c=anchor+(j-1.5)*r*1.35*a
  q=c+np.array([-n*(r+1)-p*1.9,-n*(r+1)+p*1.1,-.59*n*r+p*(r+1.1),.67*n*r+p*(r+1),n*(r+1)])
  m.pipe(q,[1.30,1.36,1.28,.92,.34],h,4)
def revision(raw):
 rig,gear=roster[raw];items=weapons(raw,gear);grips={s:grip(rig,s) for s,k in items};src=dict(chunks((stash/(raw+'.mdx')).read_bytes()));native=db[rig];dgeo=native['geo'];geos=list(entries(src[b'GEOS']));original=source(rig);texcount=len(src[b'TEXS'])//268;mm=len(list(entries(src[b'MTLS'])));mat=bytearray(material(src[b'MTLS'],texcount,texcount+1,texcount+2));struct.pack_into('<I',mat,20+60+8*3,texcount+3);src[b'MTLS']+=mat
 src[b'TEXS']+=b''.join(texrec('House\\'+f+'.dds') for f in ('ArsenalGripColor','ArsenalGripNormal','ArsenalGripSurface','UnlitInput'))
 two=gear in ('bow','rifle') or (gear=='greatsword' and raw not in ('NZMM','nzD1','nzD6')) or raw=='tU10'
 if two:grips={side:grip(rig,side) for side in ('R','L')}
 jids={v['hand'] for v in grips.values()};new=[];stats={'rig':rig,'gear':gear,'hands':{},'vertices':0,'triangles':0}
 for side,g in grips.items():stats['hands'][side]={'wrist':g['wrist'].tolist(),'at':g['origin'].tolist(),'axis':g['axis'].tolist(),'fingerBones':len(g['fingers']),'socket':g['hand'],'radius':g['r']}
 for j,ge in enumerate(geos):
  rec=bytearray(ge);nativebody=j<len(dgeo)
  if nativebody:
   nm=dgeo[j]['name'].split(':')[-1].lower()
   if not any(k in nm for k in ('skeleton_geo','corpse','organs','death_geo')):
    if (raw=='U000' and ('book_' in nm or nm in ('chain_geo','helmet_geo','pauldron_geo'))) or any(w in nm for w in ('weapon_geo','sword_geo','arrow_geo','quiver_geo','shield_geo','axe_geo','bow_geo','staff_geo','rifle_geo','gun_geo','book_geo','hammer_geo','lance_geo','spear_geo')):
     f=part(rec,b'PVTX','<u2',1).reshape(-1,3);rec=bytearray(trimfaces(bytes(rec),np.zeros(len(f),bool)))
    else:
     for g in grips.values():
      nv=close_hand(rec,g)
      if dgeo[j]['lod']==0:stats['vertices']+=nv
  else:
   # Only hand-bound fittings are removed. Animated coats, hair, armor and face geometry are kept.
   rec=bytearray(strip(rec,list(jids)))
  new.append(bytes(rec))
 for lod in range(4):
  m=Arsenal(rig,lod);m.two=two;shell_bits(m,rig,raw)
  for side,kind in items:
   g=grips[side];m.attach(g,kind)
   if raw=='N001':
    sg=-1 if side=='R' else 1;offset=np.array([4,sg*7,-13.]);extra_fingers(m,g,sg,offset);m.attach(g,'shortsword',offset,True)
  vt=next(rec for rec,z in zip(geos,dgeo) if z['lod']==lod);assert len(m.v)<65535,(raw,lod,len(m.v));new.append(m.serialize(vt,mm,lod,'Palm-fitted '+gear))
  if lod==0:stats['triangles']=len(m.f)
 src[b'GEOS']=b''.join(new)
 # Refit finger geometry and weapons at every LOD before optionally baking the support arm.
 if two:
  from grip_support import support
  stats['support']=support(src,rig,raw,gear)
 (models/(raw+'.mdx')).write_bytes(b'MDLX'+b''.join(k+i(len(v))+v for k,v in src.items()));(G/(raw+'.json')).write_text(json.dumps(stats));print(raw,gear,stats['vertices'],flush=True)
if __name__=='__main__':
 if 'prepare' in sys.argv:prepare()
 else:
  failed=[]
  for raw in sys.argv[1:] or roster:
   try:revision(raw)
   except Exception:traceback.print_exc();failed.append(raw)
  if failed:print('FAILED',failed);sys.exit(1)

