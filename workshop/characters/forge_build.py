from nativeforge import *
from PIL import ImageDraw
import hashlib
variants=[('Albedo','sorceress','N000'),('Cocytus','cryptlord','N001')]
def reftex(name):
 qn=name.replace('/','\\').rsplit('.',1)[0]
 return get('war3.w3mod:_hd.w3mod:'+qn+'.dds') or get('war3.w3mod:'+qn+'.dds')
def shade(im,mask,base,partname):
 ar=np.asarray(im.convert('RGBA')).copy();v=ar[:,:,:3].astype(float);L=v@np.array([.24,.61,.15]);y=L/255
 if base=='sorceress':
  if 'hair' in partname.lower():rgb=np.stack((10+48*y,9+40*y,17+63*y),2)
  else:
   # Retain the native shading and stitching within garment UV islands.
   gold=(v[:,:,0]>v[:,:,2]*1.35)&(v[:,:,1]>v[:,:,0]*.64)&(v[:,:,1]<v[:,:,0]*.95)
   rgb=np.stack((51+192*y**.66,48+193*y**.66,55+187*y**.66),2);rgb[gold]=v[gold]*.94+[8,6,3]
 else:
  rgb=np.stack((15+134*y**.85,44+169*y**.9,63+181*y**.9),2)
 a=np.asarray(mask.resize(im.size,Image.Resampling.BILINEAR)).astype(float)[:,:,None]/255
 ar[:,:,:3]=np.clip(v*(1-a)+rgb*a,0,255).astype('uint8');return Image.fromarray(ar)
def build(d,basecode,raw):
 path=C/'studio/references'/(basecode+'.mdx');orig=path.read_bytes();src=dict(chunks(orig));meta=db[basecode];g0=list(entries(src[b'GEOS']));assert len(g0)==len(meta['geo'])
 tex=bytearray(src[b'TEXS']);origtex=bytearray(tex);masks={};mt=list(entries(src[b'MTLS']));atlas('Surface')
 edit=[];new=[];changes=0;source_tris=0;live=0
 refs=[x for x in meta['textures']]
 for idx,(record,g) in enumerate(zip(g0,meta['geo'])):
  buf=bytearray(record);v=part(buf,b'VRTX','<f4',3);uv=part(buf,b'UVBS','<f4',2);f=part(buf,b'PVTX','<u2',1).reshape(-1,3);x,y,z0=v.copy().T;nm=g['name'].split(':')[-1].lower();texid=meta['materials'][g['m']][0][0];tn=refs[texid] if isinstance(texid,int) else ''
  if not g['lod'] and not any(c in nm for c in ('organs','skeleton','corpse','burrow')):source_tris+=len(f)
  if tn and 'diffuse' in tn.lower() and not any(c in nm for c in ('organs','skeleton','corpse','burrow')):
   if tn not in masks:masks[tn]=Image.new('L',(1024,1024))
   if not g['lod']:
    dr=ImageDraw.Draw(masks[tn])
    if basecode=='cryptlord' or 'hair' in nm:dr.rectangle((0,0,1023,1023),fill=255)
    else:
     for ids in f:
      pt=v[ids].mean(0);cloth=(pt[2]<61.5 and abs(pt[1])<30) or (60<pt[2]<76.2 and abs(pt[1])<11 and pt[0]<9) or any(k in nm for k in ['bracelet','pauldron','tiara'])
      if cloth:dr.polygon([tuple(float(a)*1023 for a in uv[j]) for j in ids],fill=255)
  if basecode=='sorceress':
   if nm=='hair_geo':
    depth=np.clip((94-z0)/24,0,1);v[:,2]-=depth*13;v[:,0]-=depth*2
   elif 'pauldron' in nm:v[:,1]*=.82;v[:,2]=81+(z0-81)*.78
   elif 'tiara' in nm:v[:,0]*=.9;v[:,2]=94+(z0-94)*.80
   elif nm=='main_geo':
    # Stretch only vertices bound to the independently weighted skirt panels.
    sk=part(buf,b'SKIN','<u2',1).reshape(-1,8);cl=np.array([bone['id'] for bone in meta['bones'] if 'skirt' in bone['n']]);frac=(np.isin(sk[:,:4],cl)*sk[:,4:]).sum(1)/255;v[:,2]-=frac*np.clip((60-z0)/37,0,1)*12;v[:,1]*=1+.14*frac*np.clip((60-z0)/37,0,1)
  elif 'armor' in nm or nm=='main_geo':
   # Carve a narrower abdomen and a longer mandible from the existing insect surface.
   rear=np.clip((17-x)/65,0,1);v[:,1]*=1-.19*rear;v[:,0]+=rear*9
   front=np.clip((x-63)/27,0,1)*np.clip((113-z0)/27,0,1);v[:,0]+=front*5.6;v[:,2]-=front*2.1
  changes+=int(np.count_nonzero(np.linalg.norm(v-np.stack([x,y,z0],1),axis=1)>1e-4));edit.append(bytes(buf))
 for idx,name in enumerate(refs):
  if not name:continue
  data=reftex(name)
  if not data:continue
  code=hashlib.sha1(name.encode()).hexdigest()[:10];plain=F/('B'+code+'.dds')
  if not plain.exists():plain.write_bytes(data)
  off=idx*268+4;origtex[off:off+260]=('Forge\\'+plain.name).encode().ljust(260,b'\0')
  actual=plain
  if name in masks:
   actual=F/(raw+code+'.dds');im=Image.open(io.BytesIO(data)).convert('RGBA');rgbtex(shade(im,masks[name],basecode,name),actual)
  tex[off:off+260]=('Forge\\'+actual.name).encode().ljust(260,b'\0')
 # Native sequences and timing are retained; append index aliases used by existing spell handlers.
 for lod in range(4):
  template=next(p for p,g in zip(g0,meta['geo']) if g['lod']==lod);s=mesh(d,basecode,lod);new.append(s.serialize(template,len(mt),lod,d+' equipment'));live+=len(s.f) if lod==0 else 0
 n=len(refs);mat=material(src[b'MTLS'],n,n+1,n+2)
 tex+=b''.join(texrec('Forge\\'+q) for q in ('Surface.dds','SurfaceN.dds','SurfaceO.dds'))
 def filepatch(overrides):
  return b'MDLX'+b''.join(k+i(len(t))+t for k,v in chunks(orig) for t in [overrides.get(k,v)])
 (F/(raw+'Base.mdx')).write_bytes(filepatch({b'TEXS':bytes(origtex)}))
 (F/(raw+'.mdx')).write_bytes(filepatch({b'TEXS':bytes(tex),b'GEOS':b''.join(edit+new),b'MTLS':src[b'MTLS']+mat}))
 report=dict(source=basecode,nativeDetailTriangles=source_tris,addedDetailTriangles=live,total=source_tris+live,bones=len(meta['bones']),sequences=len(meta['seq']),editedVerticesAllLODs=changes,lods=4,
   preservedChunks=[k.decode() for k in src if k not in (b'TEXS',b'GEOS',b'MTLS')])
 print(d,report);return report
if __name__=='__main__':
 rep={d:build(d,base,raw) for d,base,raw in variants};(A/'native-pass.json').write_text(json.dumps(rep,indent=2))

