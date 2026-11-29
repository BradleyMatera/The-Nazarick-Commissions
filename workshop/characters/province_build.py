from province_mesh import *
from province_fits import tailor,dragons
from province_design import revisions
from house_motion import rotation,poses
from functools import lru_cache
from PIL import ImageDraw
import argparse
@lru_cache(4)
def source(rig):
 return dict(chunks((C/'studio/references'/(rig+'.mdx')).read_bytes()))
@lru_cache(100)
def texture(ref):
 data=reftex(ref)
 if data:return Image.open(io.BytesIO(data)).convert('RGBA')
 return None
def bake_image(im,name,fmt='BC3_UNORM',limit=768):
 # Power-of-two source sizes and a complete mip chain are required by the HD renderer.
 limit=1024 if limit>=768 else 512
 return dds(im,name,fmt,limit)
def kitmap(raw):
 rig,style,gear,coat,hair,sec,metal=profiles[raw];palette=['ece6d8',hair,sec,metal]
 if raw=='NZ11':
  u,v=np.meshgrid(np.linspace(0,1,128),np.linspace(0,1,256));rng=np.random.default_rng(91);parts=[]
  for j,color in enumerate(('f0e6d5','b5a58a','262c22','e7a8a5')):
   fur=np.sin(575*u+8*np.cos(2.6*v+u*8)+16*v)*np.sin(23*v+5*np.cos(u*6))
   shade=.96+.020*fur+.018*rng.uniform(-1,1,u.shape)+.014*np.cos(v*8)
   parts.append(shade[:,:,None]*np.array(list(bytes.fromhex(color))))
  return bake_image(Image.fromarray(np.uint8(np.clip(np.concatenate(parts,axis=1),0,255))),raw+'Fur',limit=512)
 xx,yy=np.meshgrid(np.arange(512),np.arange(256));u=(xx%128)/127;v=yy/255;cell=xx//128
 shades=.83+.15*np.sin(u*np.pi)+.035*np.cos(u*61+v*32)+.04*np.sin(v*87)*np.sin(u*89)
 shades+=np.where(cell==1,.12*np.cos(u*110+np.sin(v*5)*4),0)+np.where(cell==3,.12*np.cos(u*12+v*3),0)
 cols=np.array([list(bytes.fromhex(co)) for co in palette])[cell];return bake_image(Image.fromarray(np.uint8(np.clip(cols*shades[:,:,None],0,255))),raw+('QKit' if raw in revisions else 'PKit'),limit=512)
@lru_cache(5)
def maskset(rig):
 d=db[rig];masks={};face={};meta=source(rig)
 for g,rec in zip(d['geo'],entries(meta[b'GEOS'])):
  if g['lod'] or any(z in g['name'].lower() for z in ('skeleton','organs','corpse')):continue
  tid=d['materials'][g['m']][0][0];ref=d['textures'][tid] if isinstance(tid,int) else ''
  if not ref or 'diffuse' not in ref.lower():continue
  im=masks.setdefault(ref,Image.new('L',(384,384)));fm=face.setdefault(ref,Image.new('L',(384,384)));dr=ImageDraw.Draw(im);ds=ImageDraw.Draw(fm)
  if 'main' not in g['name'].lower() or rig in ('bear','wolf','hydra','myrmidon','murloc','lich','kobold','ogre','satyr'):
   dr.rectangle((0,0,383,383),fill=255);continue
  verts=part(rec,b'VRTX','<f4',3);uv=part(rec,b'UVBS','<f4',2);inds=part(rec,b'PVTX','<u2',1).reshape(-1,3);v=verts[inds].mean(1);h=next((b['p'][2] for b in d['bones'] if b['n']=='hd_anim_bind_jnt'),float(verts[:,2].max())*.91);mask=(v[:,2]<h-8)&((abs(v[:,1])<19)|(v[:,2]<h*.43));uv=np.int32(np.clip(uv*383,0,383))
  for f in inds[mask]:dr.polygon(uv[f].flatten().tolist(),fill=255)
  for f in inds[~mask]:ds.polygon(uv[f].flatten().tolist(),fill=255)
 return masks,face
def donor_texture(raw,j,ref):
 rig,style,gear,coat,hair,sec,metal=profiles[raw];code=hashlib.sha1(ref.encode()).hexdigest()[:10];masks,skin=maskset(rig)
 modified=ref in masks;name=raw+('Q' if raw in revisions else 'P')+code if modified else ('M' if '_orm.' in ref.lower() else 'T')+code
 dst=assets/(name+'.dds')
 if dst.exists():return dst
 im=texture(ref)
 if im is None:return None
 im=im.copy();im.thumbnail((1024,1024));fmt='BC3_UNORM'
 if modified:
  ishair='hair' in ref.lower();im=tint(im,masks[ref],hair if ishair or rig in ('bear','wolf','hydra','murloc') else coat,.85 if not ishair else .93,style)
  if style in ('goblin','rider') and ref in skin:im=tint(im,skin[ref],'76925a',.83,style)
  if raw in dragons and ref in skin:
   arr=np.array(im);orig=np.array(texture(ref).resize(im.size));lum=orig[:,:,:3].mean(2)/255.;col=np.array(list(bytes.fromhex(hair)));scales=Image.fromarray(np.uint8(np.clip(col*(.68+.48*lum[:,:,None]),0,255))).convert('RGBA');scales.putalpha(im.getchannel('A'));im=Image.composite(scales,im,skin[ref].resize(im.size))
  if ishair and int(hair[:2],16)>170:
   arr=np.array(im);orig=np.array(texture(ref).resize(im.size));lum=orig[:,:,:3].mean(2)/255.;col=np.array(list(bytes.fromhex(hair)));arr[:,:,:3]=np.uint8(np.clip(col*(.58+.60*lum[:,:,None]),0,255));im=Image.fromarray(arr)
 elif '_orm.' in ref.lower():im.putalpha(im.getchannel('A').point(lambda a:round(a*.08)))
 return bake_image(im,name,fmt,1024 if raw in index and not (raw.startswith('tU') and int(raw[2:])>=47) else 512)
def choose_motion(raw,src,rig):
 from house_motion import rotation
 d=db[rig];native=source(rig);ns=native[b'SEQS'];names=d['seq'];prior=[];spans=[]
 for patterns in (('^Spell (1|Slam)','Attack Spell','^Attack','Cinematic Point','Stand 2','Stand 3','^Stand'),('Channel','Attack 2','Stand Victory','Stand Ready','Stand 3','Cinematic','Stand 2','^Attack','^Stand','^Walk')):
  opt=next((j for regex in patterns for j,n in enumerate(names) if re.search(regex,n,re.I) and struct.unpack_from('<II',ns,132*j+80) not in spans),None)
  if opt is None:opt=next(j for j,n in enumerate(names) if struct.unpack_from('<II',ns,j*132+80) not in spans and not re.search('Death|Decay|Dissipate',n,re.I))
  prior.append(opt);spans.append(struct.unpack_from('<II',ns,opt*132+80))
 gear=profiles[raw][2];moves={'twin':(51,-42,42,22),'sword':(41,-20,24,14),'greatsword':(59,-38,36,18),'katana':(59,-45,42,24),'frostblade':(42,-32,27,17),'bow':(16,-41,39,6),'horn':(42,12,46,-9),'staff':(-23,40,31,13),'orb':(25,41,19,-12),'shield':(-22,44,18,-12),'fists':(53,-35,43,16),'vial':(20,-11,44,9),'book':(21,-25,27,10),'lance':(42,-22,17,15),'spear':(38,-22,14,17),'hammer':(52,-36,37,15),'reed':(13,41,25,-12)}
 dlt=int(hashlib.sha256(raw.encode()).digest()[0])%11-5;r,l,e,s=moves.get(gear,(28,-19,23,12));r+=dlt;l-=dlt*.6
 poses[raw]=(gear+' release',gear+' recover',(r,l,e,s));PAT[raw]=(rig,*profiles[raw][3:7],1.,profiles[raw][1])
 seq=bytearray(src[b'SEQS'])
 for j,ch in enumerate(prior):
  seq[(17+j)*132+80:(18+j)*132]=ns[ch*132+80:(ch+1)*132]
  if j==0 and not any(re.match('Attack',n) for n in names):seq[2*132+80:3*132]=ns[ch*132+80:(ch+1)*132]
 src[b'SEQS']=bytes(seq)
 axes={}
 for b in d['bones']:
  n=b['n'];low=n.lower()
  if 'corpse' in low:continue
  if low.endswith(('r_upr_arm_bind_jnt','r_lwr_arm_bind_jnt','l_upr_arm_bind_jnt','l_lwr_arm_bind_jnt')):
   deg=(r if 'r_upr' in low else l if 'l_upr' in low else e if 'r_lwr' in low else -.64*e);axes[n]=([.2,.68,.72 if 'r_' in low else -.72],deg)
  elif raw in ('sE29','sE30','nzD9','nzB8') and low in ('l_shoulder_bind_jnt','r_shoulder_bind_jnt'):
   axes[n]=([.82,.24,.18],(-1 if low.startswith('l') else 1)*18)
  elif ('spine_02' in low or low in ('bone_chest','mount_bone_chest')):axes[n]=([.15,.2,1],s*.7)
  elif low in ('hd_anim_bind_jnt','bone_head','bear_head_bind_jnt','mount_hd_anim_bind_jnt','left_head_bind_jnt','right_head_bind_jnt','m_neck_6_bind_jnt','m_tail_4_bind_jnt'):axes[n]=([.2,.9,.3],(-.8 if rig in ('wolf','hydra','bear') else -.33)*s)
  elif raw in reserve and ('neck_bind_jnt' in low or 'tail_02' in low or 'jaw_bind_jnt' in low or ('wing_01' in low and raw=='nzB9')):
   axes[n]=([.28,.71,.34],e*.53)
  elif ('jaw_bind_jnt' in low or 'tail_02_bind' in low) and rig in ('bear','hydra','wolf','murloc'):axes[n]=([.15,.85,.32],e*.72)
 bones=native[b'BONE'];p0=0;out=[];count=0
 while p0<len(bones):
  ln=u32(bones,p0);node=bones[p0:p0+ln];n=node[4:84].split(bytes(1))[0].decode();j=96;tracks=[]
  while j<ln:
   tag,num,interp,glob=struct.unpack_from('<4sIII',node,j);assert tag in (b'KGRT',b'KGTR',b'KGSC')
   end=j+16+num*(4+(16 if tag==b'KGRT' else 12)*(3 if interp>=2 else 1));tr=node[j:end]
   if tag==b'KGRT' and n in axes:
    updated=rotation(tr,spans,*axes[n]);count+=int(updated!=tr);tr=updated
   tracks.append(tr);j=end
  t=b''.join(tracks);out.append(i(96+len(t))+node[4:96]+t+bones[p0+ln:p0+ln+8]);p0+=ln+8
 assert p0==len(bones) and count>=2,(rig,count);src[b'BONE']=b''.join(out)
 return [names[k] for k in prior],count
def build_one(raw):
 rig,style,gear,coat,hair,sec,metal=profiles[raw];d=db[rig];src=source(rig).copy();tex=bytearray(src[b'TEXS']);mats=list(entries(src[b'MTLS']));n=len(d['textures'])
 for j,ref in enumerate(d['textures']):
  if not ref:continue
  dst=donor_texture(raw,j,ref)
  if dst is None:continue
  start=j*268+4;tex[start:start+260]=('House\\'+dst.name).encode().ljust(260,bytes(1))
 atlas=kitmap(raw);files=['House\\'+atlas.name,'Forge\\SurfaceN.dds','Forge\\SurfaceO.dds','House\\UnlitInput.dds'];
 if raw=='NZ11':
  normal=dds(Image.new('RGBA',(32,32),(128,128,255,255)),'FieldFurNormal');rough=dds(Image.new('RGBA',(32,32),(242,248,0,0)),'FieldFurRough');files[1:3]=['House'+chr(92)+normal.name,'House'+chr(92)+rough.name]
 tex+=b''.join(texrec(x) for x in files)
 mat=bytearray(material(src[b'MTLS'],n,n+1,n+2));struct.pack_into('<I',mat,20+60+8*3,n+3);src[b'MTLS']+=mat;src[b'TEXS']=bytes(tex);geos=[];old=list(entries(src[b'GEOS']));total=0;custom=0
 side=[b['id'] for b in d['bones'] if re.search('left_neck|right_neck|head_left|head_right|jaw_left|jaw_right',b['n'])]
 for g,record in zip(d['geo'],old):
  partname=g['name'].split(':')[-1].lower();rec=bytearray(record);v=part(rec,b'VRTX','<f4',3);f=part(rec,b'PVTX','<u2',1).reshape(-1,3);keep=np.ones(len(f),bool)
  remove=('weapon','sword','axe_geo','shield','book_geo','gold_geo','lumber','hammer','arrow_geo','quiver','tiara','bomb')
  if any(k in partname for k in remove) or ('helmet' in partname and style!='helm') or ('cape' in partname and style in ('demon','prince','noble','mask')):keep[:]=False
  if rig=='hydra' and style!='hydra' and 'main' in partname:
   sk=part(rec,b'SKIN','<u2',1).reshape(-1,8);weight=(np.isin(sk[:,:4],side)*sk[:,4:]).sum(1);keep &= weight[f].mean(1)<68
  if rig=='bear':
   v[:,1]*=1.17;v[:,0]*=.86
  if rig=='murloc':v[:,1]*=1.10 if raw=='NZ14' else .92
  if raw=='sE01' and 'main' in partname:v[:,1]*=1.24
  if raw=='sE05' and 'main' in partname:v[:,1]*=1.17
  if raw in ('NZ11','tU39') and 'main' in partname:v[:,2]*=1.04
  if 'hair' in partname and style in ('bob','cropped','tags'):
   top=v[:,2].max();v[:,2]+=np.maximum(0,top-9-v[:,2])*.53
  if raw in ('NZMM','nzD1') and any(x in partname for x in ('hair','helmet','pauldron','cape')):keep[:]=False
  if raw=='nzD8' and any(x in partname for x in ('leaf','leaves','foliage')):keep[:]=False
  if raw=='nzD5' and any(x in partname for x in ('cargo','box','chest','bag','saddle','treasure')):keep[:]=False
  if raw in ('tU09','tU12','tU17','tU16') and 'pauldron' in partname:keep[:]=False
  if raw in ('tU09','tU12') and ('hair' in partname or 'cape' in partname):keep[:]=False
  if raw=='NZ11' and not any(z in partname for z in ('skeleton','corpse','organs')):
   keep &= v[f,2].mean(1)<14
  if raw in dragons or style in ('goblin','rider'):
   if any(s in partname for s in ('hair','helm','pauldron')):keep[:]=False
   if 'main' in partname:
    hp=next(b['p'] for b in d['bones'] if b['n'] in ('hd_anim_bind_jnt','bone_head'));cent=v[f].mean(1);keep &= ~((cent[:,2]>hp[2]-6)&(abs(cent[:,1]-hp[1])<14)&(abs(cent[:,0]-hp[0])<22))
  if raw=='tU19' and 'main' in partname:v[:,1]*=1.18
  geos.append(trimfaces(bytes(rec),keep))
  if not g['lod'] and not re.search('corpse|organs|skeleton|burrow',partname):total+=int(keep.sum())
 for lod in sorted({g['lod'] for g in d['geo']}):
  m=tailor(mesh(raw,lod),raw);vt=next(v for v,g in zip(old,d['geo']) if g['lod']==lod);assert 0<len(m.v)<65536,(raw,lod,len(m.v));geos.append(m.serialize(vt,len(mats),lod,'New World '+gear));custom+=len(m.f) if lod==0 else 0
 src[b'GEOS']=b''.join(geos);src[b'SEQS']=sequences(src[b'SEQS'],d['seq']);clips,count=choose_motion(raw,src,rig)
 mdx=assets/(raw+'.mdx');mdx.write_bytes(b'MDLX'+b''.join(k+i(len(v))+v for k,v in src.items()))
 if rig=='kid':
  from house_twins import fix
  fix(raw)
 (P/(raw+'.json')).write_text(json.dumps(dict(rig=rig,triangles=total+custom,fittings=custom,joints=len(d['bones']),keyed=count,clips=clips)));print(raw,rig,total+custom,flush=True)
if __name__=='__main__':
 import traceback
 fail=[]
 for raw in sys.argv[1:] or profiles:
  try:build_one(raw)
  except Exception:
   traceback.print_exc();fail.append(raw)
 if fail:print('FAILED',fail);sys.exit(1)

