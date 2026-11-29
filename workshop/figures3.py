from courtlib import *
from scipy.ndimage import distance_transform_edt, binary_fill_holes, binary_propagation
folder=Path.home()/'.codex/generated_images/01a22091-95fb-7662-911a-461b3a0648ba'
keys=['df6','d13','03e','44e','724','ad4','842','325']
ids=['U000']+[m['raw'] for m in members]+['NZMM','nzD8','nzD7']
por=Image.open(next(folder.glob('exec-a31*.png'))).convert('RGB')
meshdir=root/'court/mesh';meshdir.mkdir(exist_ok=True)
seq=[('Stand',0,1800),('Walk',2000,2800),('Attack',3000,3700),('Spell',4000,4900),('Death',5100,6100),('Decay Flesh',6200,6900),('Portrait',7100,8900),('Stand Hit',9100,9450)]
ext='MinimumExtent { -100,-135,-12 }, MaximumExtent { 150,135,190 }, BoundsRadius 225,'
def v(x):return '{'+','.join('%.4f'%a for a in x)+'}'
def artmask(im):
 arr=np.array(im).astype(int);r,g,b=arr.transpose(2,0,1)
 key=(r>135)&(b>125)&(g<.66*np.minimum(r,b))
 seed=np.zeros(key.shape,bool);seed[0]=key[0];seed[-1]=key[-1];seed[:,0]=key[:,0];seed[:,-1]=key[:,-1]
 return ~binary_propagation(seed,mask=key) & ~((r>180)&(g<75)&(b>175))
def gethalf(im,side):
 im=im.crop((0,im.height*side//2,im.width,im.height*(side+1)//2))
 mask=artmask(im);hist=mask.sum(axis=0);bounds=[0]
 for j in range(1,6):
  c=im.width*j//6;rad=im.width//16;xs=np.arange(c-rad,c+rad);bounds.append(xs[np.argmin(hist[xs]+abs(xs-c)*.08)])
 bounds.append(im.width)
 result=[]
 for a,b in zip(bounds,bounds[1:]):
  pix=im.crop((a,0,b,im.height)).convert('RGBA');alpha=Image.fromarray((mask0:=mask[:,a:b].astype(np.uint8))*255);pix.putalpha(alpha);box=alpha.getbbox();result.append(pix.crop(box))
 return result
def build(j,front,back):
 raw=ids[j];ratio=min(2.2,front.width/front.height);h=135 if j in (0,4,16,37,46) else 112
 if j==47:h=62
 W=max(12,round(42*ratio));H=42
 front=front.resize((252,252),Image.Resampling.LANCZOS);back=back.resize((252,252),Image.Resampling.LANCZOS)
 atlas=Image.new('RGB',(512,256))
 # Fill transparent texels from their nearest painted neighbour to keep the sides continuous.
 for k,pic in enumerate((front,back)):
  a=np.array(pic);idx=distance_transform_edt(a[:,:,3]<100,return_distances=False,return_indices=True);filled=a[idx[0],idx[1],:3];atlas.paste(Image.fromarray(filled),(2+256*k,2))
 emit('Court\\'+raw+'.blp',blp(atlas))
 mask=np.asarray(front.getchannel('A').resize((W,H),Image.Resampling.BOX))>80
 dt=distance_transform_edt(np.pad(mask,1))
 verts=[];uv=[];group=[];index={};faces=[]
 def vertex(x,y,side):
  k=x,y,side
  if k in index:return index[k]
  depth=(max(.0,dt[y:y+2,x:x+2].mean())/H)**.58*h*.52+1
  yy=(.5-x/W)*ratio*h;z=(1-y/H)*h
  xx=depth*(1 if not side else -.9)
  g=0 if y/H>.62 and abs(yy)<h*.07 else (1 if yy<0 else 2) if y/H>.62 else (3 if yy<0 else 4) if abs(yy)>h*.145 and y/H>.15 else 5 if y/H<.25 else 0
  index[k]=len(verts);verts.append((xx,yy,z));uv.append(((2+(x/W if not side else 1-x/W)*251+side*256)/512,(2+y/H*251)/256));group.append(g);return index[k]
 for y,x in zip(*np.nonzero(mask)):
  a,b,c,d=[vertex(tx,ty,0) for tx,ty in [(x,y),(x+1,y),(x+1,y+1),(x,y+1)]]
  A,B,C,D=[vertex(tx,ty,1) for tx,ty in [(x,y),(x+1,y),(x+1,y+1),(x,y+1)]]
  faces.extend([(a,b,c),(a,c,d),(A,C,B),(A,D,C)])
  for test,f in [(y==0 or not mask[y-1,x],(b,a,A,B)),(x==W-1 or not mask[y,x+1],(c,b,B,C)),(y==H-1 or not mask[y+1,x],(d,c,C,D)),(x==0 or not mask[y,x-1],(a,d,D,A))]:
   if test:faces.extend([(f[0],f[1],f[2]),(f[0],f[2],f[3])])
 vs=' '.join(v(i)+',' for i in verts);uvs=' '.join(v(i)+',' for i in uv);n=len(verts)
 md=['Version { FormatVersion 800, }','Model "Court'+raw+'" { BlendTime 90, '+ext+' }','Sequences 8 {'+' '.join('Anim "'+name+'" { Interval { '+str(st)+','+str(en)+' }, '+('NonLooping,' if name in ('Attack','Spell','Death','Stand Hit') else '')+ext+' }' for name,st,en in seq)+'}', 'Textures 1 { Bitmap { Image "Court\\'+raw+'.blp", } }','Materials 1 { Material { Layer { FilterMode None, TwoSided, static TextureID 0, } } }',f'Geoset {{ Vertices {n} {{ '+vs+' } '+f'Normals {n} {{ '+'{1,0,0},'*n+'} '+f'TVertices {n} {{ '+uvs+'} VertexGroup {'+','.join(map(str,group))+',} '+f'Faces 1 {3*len(faces)} {{ Triangles {{ {{'+','.join(str(a) for tri in faces for a in tri)+'}, } } Groups 6 6 {'+''.join('Matrices { '+str(i)+' },' for i in range(6))+'} '+ext+' MaterialID 0, SelectionGroup 0, }']
 piv=[(0,0,h*.48),(0,-h*.1,h*.57),(0,h*.1,h*.57),(0,-h*.19,h*.73),(0,h*.19,h*.73),(0,0,h*.8)]
 for g,name in enumerate(['Body','RightLeg','LeftLeg','RightArm','LeftArm','Head']):
  s=1 if g in (1,4) else -1
  angles=[(0,0),(900,s*(2 if g else .6)),(1800,0),(2000,s*(19 if 0<g<5 else 2)),(2400,-s*(19 if 0<g<5 else 2)),(2800,s*(19 if 0<g<5 else 2)),(3000,0),(3260,(-40 if g==3 else 4)),(3410,(58 if g==3 else -6)),(3700,0),(4000,0),(4300,(-52 if g in (3,4) else -5)),(4650,-20 if g in (3,4) else 0),(4900,0),(5100,0),(6000,85 if not g else 0),(6100,85 if not g else 0),(6200,85 if not g else 0),(6900,85 if not g else 0),(7100,0),(8000,2 if g==5 else 0),(8900,0),(9100,0),(9210,-10 if not g else 0),(9450,0)]
  rot='Rotation '+str(len(angles))+' { Linear, '+''.join(str(t)+': '+v((0,math.sin(math.radians(a/2)),0,math.cos(math.radians(a/2))))+',' for t,a in angles)+' }'
  trans='Translation 7 { Linear, 5100:{0,0,0}, 6000:{0,0,-40}, 6100:{0,0,-40}, 6200:{0,0,-40}, 6900:{0,0,-160}, 7100:{0,0,0}, 9450:{0,0,0}, }' if not g else ''
  md.append('Bone "'+name+'" { ObjectId '+str(g)+', '+('Parent 0,' if g else '')+' GeosetId Multiple, GeosetAnimId None, '+rot+' '+trans+' }')
 for k,(name,pos) in enumerate([('Origin',(0,0,0)),('Chest',(0,0,h*.65)),('Overhead',(0,0,h)),('Hand Right',(2,-h*.23,h*.55))]):
  md.append(f'Attachment "{name} Ref" {{ ObjectId {6+k}, Parent {3 if k==3 else 0}, AttachmentID {k}, }}');piv.append(pos)
 md+=['Camera "Portrait" { Position '+v((h*1.1,0,h*.84))+', FieldOfView 0.55, FarClip 1000, NearClip 4, Target { Position '+v((0,0,h*.80))+', } }','PivotPoints 10 {'+''.join(v(p)+',' for p in piv)+'}']
 (meshdir/(raw+'.mdl')).write_text('\n'.join(md))
 im=por.crop((por.width*(j%8)//8,por.height*(j//8)//6,por.width*(j%8+1)//8,por.height*(j//8+1)//6)).resize((64,64),Image.Resampling.LANCZOS)
 ImageDraw.Draw(im).rectangle((0,0,63,63),outline='#aa8853',width=2)
 for disabled in (False,True):
  prefix='DIS' if disabled else '';emit('ReplaceableTextures\\CommandButtons'+('Disabled' if disabled else '')+'\\'+prefix+'BTNCourt'+raw+'.blp',blp(ImageEnhance.Brightness(im).enhance(.36) if disabled else im))
for k,key in enumerate(keys):
 im=Image.open(next(folder.glob('exec-'+key+'*.png'))).convert('RGB')
 for j,(a,b) in enumerate(zip(gethalf(im,0),gethalf(im,1))):build(k*6+j,a,b)
print('Painted and rigged 48 court figures')


