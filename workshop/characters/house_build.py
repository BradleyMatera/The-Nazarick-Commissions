from house_patterns import *
from forge_build import reftex
from PIL import ImageDraw
import hashlib,sys
H=A/'house';H.mkdir(exist_ok=True);assets=H/'assets';assets.mkdir(exist_ok=True);tmp=H/'work';tmp.mkdir(exist_ok=True)
def dds(im,name,fmt='BC3_UNORM',limit=1024):
 dst=assets/(name+'.dds')
 if dst.exists():return dst
 im=im.convert('RGBA');im.thumbnail((limit,limit),Image.Resampling.LANCZOS);p=tmp/(name+'.png');im.save(p)
 subprocess.run([str(A/'texconv.exe'),'-nologo','-y','-f',fmt,'-m','0','-o',str(assets),str(p)],check=True,stdout=subprocess.DEVNULL)
 return dst
def matmaps(raw):
 rig,coat,hair,sec,trim,scale,role=PAT[raw];pal=['eee8dd','2b2732',sec,trim];sz=512;yy,xx=np.mgrid[:256,:sz];u=(xx%128)/127;v=yy/255;cell=xx//128;colors=np.array([list(bytes.fromhex(c)) for c in pal])[cell];curve=.78+.18*np.sin(u*math.pi)+.038*np.cos(v*59+u*17)
 curve+=.035*np.sin((xx+yy)*1.61)*np.cos((xx-yy)*.96);curve-=.14*((v>.83)&(v<.86));curve+=.12*((v>.88)&(v<.90))
 return dds(Image.fromarray(np.uint8(np.clip(colors*curve[:,:,None],0,255))),raw+'Kit')
def sequences(original,names):
 records=[original[j:j+132] for j in range(0,len(original),132)]
 def get(rex,alt=0):return next((k for k,n in enumerate(names) if re.search(rex,n,re.I)),alt)
 stand=get('^Stand');walk=get('^Walk',stand);atk=get('^Attack',get('Stand Work|Stand 2',stand));cast=get('Spell|Channel',atk);second=get('Attack 2|Stand Ready|Victory',atk);work=get('Stand Work|Stand Talk|Victory|Stand 2',stand)
 picks=[k for k,n in enumerate(names) if re.search('attack|spell|channel|stand ready|victory',n,re.I)] or [atk,cast];nums=[stand,walk,atk,cast,get('Death|Dissipate',stand),get('Decay|Dissipate',stand),stand,second]+[picks[k%len(picks)] for k in range(8)]+[work,cast,second]
 labels=['Stand','Walk','Attack','Spell','Death','Decay Flesh','Portrait','Stand Hit','Spell Throw','Spell Slam','Spell Channel','Spell Alternate','Spell First','Spell Second','Spell Third','Spell Fourth','Stand Work Alternate','Spell Special One','Spell Special Two']
 return b''.join(n.encode().ljust(80,b'\0')+records[j][80:] for j,n in zip(nums,labels))+original
def trimfaces(rec,keep):
 start=rec.index(b'PVTX');count=u32(rec,start+4);face=part(rec,b'PVTX','<u2',1).reshape(-1,3);v=face[keep].copy()
 if len(v)==len(face):return rec
 if len(v)==0:v=np.zeros((1,3),'<u2')
 b=bytearray(rec[:start]+b'PVTX'+i(v.size)+v.tobytes()+rec[start+8+2*count:]);struct.pack_into('<I',b,0,len(b));struct.pack_into('<I',b,b.index(b'PCNT')+8,v.size);return bytes(b)
def tint(im,mask,target,pct,mode):
 ar=np.asarray(im.convert('RGBA')).copy();v=ar[:,:,:3].astype('float32');lum=(v@np.array([.24,.61,.15],dtype='float32'))/255;col=np.array(list(bytes.fromhex(target)));mapped=np.clip(col[None,None,:]*(.19+1.36*lum[:,:,None])+lum[:,:,None]**2*35,0,255)
 if mask is None:a=pct
 else:a=np.asarray(mask.resize(im.size,Image.Resampling.BILINEAR)).astype(float)[:,:,None]*pct/255
 ar[:,:,:3]=np.clip(v*(1-a)+mapped*a,0,255);return Image.fromarray(ar)
def skull(s,lod,head,meta):
 donor=db['cryptlord'];src=dict(chunks((C/'studio/references/cryptlord.mdx').read_bytes()));hp=np.array(next(b['p'] for b in meta['bones'] if b['id']==head));old=np.array(next(b['p'] for b in donor['bones'] if b['n']=='hd_anim_bind_jnt'));skids=[b['id'] for b in donor['bones'] if any(x in b['n'] for x in ('head','hd_anim','jaw','mandible','eye','cheek','lip','nose','brow'))];base=0
 for g,rec in zip(donor['geo'],entries(src[b'GEOS'])):
  if g['lod']!=lod or 'main' not in g['name']:continue
  verts=part(rec,b'VRTX','<f4',3);faces=part(rec,b'PVTX','<u2',1).reshape(-1,3);wt=part(rec,b'SKIN','<u2',1).reshape(-1,8);influence=(np.isin(wt[:,:4],skids)*wt[:,4:]).sum(1)/255;pts=verts[faces].mean(1);chosen=faces[(influence[faces].mean(1)>.31)&(pts[:,0]>old[0]-10)]
  ids=np.unique(chosen);lookup={}
  for j in ids:
   v=verts[j]-old;pos=hp+v*[.77,.81,1.03]+[0,0,3];lookup[j]=s.point(pos,((2+.08+.80*np.clip((v[1]+22)/44,0,1))/4,.12+.75*np.clip((v[2]+15)/38,0,1)),head)
  for f in chosen:s.f.append(tuple(lookup[j] for j in f))
  base+=len(chosen)
 # Raised crown and interlocking mandibles close its junction with the biped neck.
 def line(points,rad):
  pts=np.array(points)+hp;ts=np.linspace(0,1,len(points));s.tube(lambda t:np.array([np.interp(t,ts,pts[:,j]) for j in range(3)]),lambda t:np.interp(t,ts,rad),head,2,12,18,.67)
 for sg in [-1,1]:line([[4,sg*7,-.5],[9,sg*10,-2],[15,sg*9,-6],[19,sg*4,1]],[3.3,3.1,1.8,.12])
 return base
def tn_safe(meta,g):return isinstance(meta['materials'][g['m']][0][0],int)
def build(raw):
 rig,coat,hair,sec,trim,scale,role=PAT[raw];meta=db[rig];src=dict(chunks((C/'studio/references'/(rig+'.mdx')).read_bytes()));bones=meta['bones'];head=next((v for v in bones if v['n']=='hd_anim_bind_jnt'),next((v for v in bones if v['n']=='bone_head'),bones[0]));hp=np.array(head['p']);tex=bytearray(src[b'TEXS']);mats=list(entries(src[b'MTLS']));geos=[];masks={};skinm={};origcount=0;live=0;loose=[]
 remove={'Sentinel':['hair','cape','book','weapon'],'Storm':['weapon','cape','pauldron'],'Gauntlet':['weapon','cape','pauldron'],'Insect':['weapon','cape','pauldron'],'Shrine':['weapon','cape','pauldron'],'Rifle':['weapon','arrow','quiver','pauldron'],'Ranger':['weapon','arrow','quiver'],'Tailcoat':['pauldron','cape'],'Butler':['weapon','pauldron'],'Officer':['shield','axe','helmet'],'Valkyrie':['weapon','arrow','quiver'],'Ruby':['weapon'],'Druid':['weapon'],'Hound':['tiara','pauldron'],'Cleric':['tiara','pauldron'],'Slime':['tiara','pauldron']}.get(role,[])
 archive=list(entries(src[b'GEOS']))
 for g,orig in zip(meta['geo'],archive):
  rec=bytearray(orig);v=part(rec,b'VRTX','<f4',3);uv=part(rec,b'UVBS','<f4',2);f=part(rec,b'PVTX','<u2',1).reshape(-1,3);pts=v[f].mean(1);nm=g['name'].split(':')[-1].lower();death=any(c in nm for c in ('corpse','organs','skeleton','burrow'));keep=np.ones(len(f),bool)
  if any(k in nm for k in remove):keep[:]=False
  if role=='Sentinel' and 'main' in nm:keep&=~((pts[:,2]>hp[2]-7)&(abs(pts[:,1]-hp[1])<13)&(abs(pts[:,0]-hp[0])<16))
  if 'hair' in nm and (raw in ('EM02','EM04','E003','NZ03') or role in ('Ranger','Druid')):
   low=np.clip((hp[2]+2-v[:,2])/19,0,1);v[:,2]-=low*(9 if raw not in ('E000','E001') else -3)
  if role=='Cherub' and 'main' in nm:
   # Keep the wing root and flight motion, shorten the phoenix's tail and beak.
   if len(v):v[:,0]=np.where(v[:,0]<-10,-10+(v[:,0]+10)*.30,v[:,0]);v[:,0]=np.where(v[:,0]>24,24+(v[:,0]-24)*.34,v[:,0])
  if role in ('Monolith','Magma') and 'main' in nm:v[:,1]*=1.12 if role=='Monolith' else .94
  if g['lod']==0 and not death:
   origcount+=len(f);live+=int(keep.sum())
   tid=meta['materials'][g['m']][0][0];ref=meta['textures'][tid] if isinstance(tid,int) else ''
   if ref and keep.any() and 'diffuse' in ref.lower():
    mask=masks.setdefault(ref,Image.new('L',(512,512)));dr=ImageDraw.Draw(mask)
    if role in ('Sentinel','Cherub','Monolith','Magma','Scarab','Brood','Ruby','Steward') or any(k in nm for k in ['hair','robe','cape','armor','pauldron','weapon','tiara']):dr.rectangle((0,0,511,511),fill=255)
    else:
     # Paint the uniform islands; preserve the source face, ears, eyes and hands.
     for tri in f[keep & (pts[:,2]<hp[2]-9) & ((abs(pts[:,1])<19)|(pts[:,2]<hp[2]*.45))]:
      dr.polygon([tuple(np.clip(uv[j]*511,0,511)) for j in tri],fill=255)
   if role in ('Ranger','Druid') and tn_safe(meta,g) and 'main' in nm:
    sm=skinm.setdefault(ref,Image.new('L',(512,512)));sd=ImageDraw.Draw(sm)
    for tri in f[keep & ((pts[:,2]>hp[2]-3.2)|((abs(pts[:,1])>14)&(pts[:,2]<hp[2]-7)))]:
     sd.polygon([tuple(np.clip(uv[j]*511,0,511)) for j in tri],fill=255)
  geos.append(trimfaces(bytes(rec),keep))
 for j,ref in enumerate(meta['textures']):
  if not ref:continue
  data=reftex(ref)
  if not data:continue
  code=hashlib.sha1(ref.encode()).hexdigest()[:10];plain='T'+code;modified=ref in masks or '_orm.' in ref.lower();name=(raw+'R'+code if ref in masks and raw in ('N001','E000','E001','H000') else raw+code if ref in masks else 'M'+code if '_orm.' in ref.lower() else plain);dst=assets/(name+'.dds')
  if not dst.exists():
   im=Image.open(io.BytesIO(data)).convert('RGBA');fmt='BC1_UNORM' if data[84:88]==b'DXT1' else 'BC3_UNORM'
   if ref in masks:
    ha='hair' in ref.lower();im=tint(im,masks[ref],hair if ha else coat,.92 if ha or role in ('Sentinel','Magma') else .82,role)
    if ref in skinm:im=tint(im,skinm[ref],'986743',.48,role)
   elif '_orm.' in ref.lower():
    im.putalpha(im.getchannel('A').point(lambda a:round(a*.08)));fmt='BC3_UNORM'
   if not modified and max(im.size)<=1024 and data[84:88] in (b'DXT1',b'DXT5',b'DXT3',b'ATI2') and u32(data,28)>1:dst.write_bytes(data)
   else:dds(im,name,fmt,1024)
  off=j*268+4;tex[off:off+260]=('House\\'+dst.name).encode().ljust(260,b'\0')
 kitfile=matmaps(raw);tx=[('House\\'+kitfile.name),'Forge\\SurfaceN.dds','Forge\\SurfaceO.dds'];start=len(meta['textures']);newmat=material(src[b'MTLS'],start,start+1,start+2)
 # Equipment shader uses a neutral emissive input, including for donors whose first material glows.
 blank=dds(Image.new('RGB',(16,16),(0,0,0)),'UnlitInput')
 m=bytearray(newmat);struct.pack_into('<I',m,20+60+8*3,start+3);tx.append('House\\'+blank.name)
 tex+=b''.join(texrec(n) for n in tx);sumkit=0;headfaces=0
 for lod in sorted({g['lod'] for g in meta['geo']}):
  s=kit(raw,lod)
  if raw=='N001':
   triangles=skull(s,lod,head['id'],meta);headfaces+=triangles if lod==0 else 0
  vt=next(p for p,g in zip(archive,meta['geo']) if g['lod']==lod);assert len(s.v)<65536
  geos.append(s.serialize(vt,len(mats),lod,role+' fittings'));sumkit+=len(s.f) if lod==0 else 0
 src[b'GEOS']=b''.join(geos);src[b'SEQS']=sequences(src[b'SEQS'],meta['seq']);src[b'TEXS']=bytes(tex);src[b'MTLS']+=m
 out=assets/(raw+'.mdx');out.write_bytes(b'MDLX'+b''.join(k+i(len(b))+b for k,b in src.items()));record=dict(raw=raw,rig=rig,role=role,base=origcount,triangles=live+sumkit,joints=len(bones),headFaces=headfaces);(H/(raw+'.json')).write_text(json.dumps(record));print(record,flush=True)
if __name__=='__main__':
 for raw in sys.argv[1:] or PAT:build(raw)

