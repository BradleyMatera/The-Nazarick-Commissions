from build import *
from native_source import get
import io
from PIL import ImageOps, ImageFilter
A=C/'atelier';F=A/'forge';F.mkdir(exist_ok=True);db=json.loads((A/'native.json').read_text())
u32=lambda b,o:struct.unpack_from('<I',b,o)[0]
def chunks(b):
 assert b[:4]==b'MDLX';pos=4
 while pos<len(b):
  n=u32(b,pos+4);yield b[pos:pos+4],b[pos+8:pos+8+n];pos+=8+n
 assert pos==len(b)
def entries(b):
 pos=0
 while pos<len(b):
  n=u32(b,pos);assert n>4;yield b[pos:pos+n];pos+=n
 assert pos==len(b)
def part(blob,key,dtype,width):
 a=blob.index(key);return np.frombuffer(blob,dtype=dtype,count=u32(blob,a+4)*width,offset=a+8).reshape(-1,width)
def texrec(name):return i(0)+name.encode().ljust(260,b'\0')+i(3)
def rgbtex(im,p):im.convert('RGBA').save(p,format='DDS',pixel_format='DXT5')
def material(b,diff,norm,orm):
 a=next(x for x in entries(b) if len(x)>=128 and u32(x,76)==6);l=bytearray(a[20:20+108]);assert u32(l,56)==6
 struct.pack_into('<I',l,0,len(l));struct.pack_into('<I',l,4,0);struct.pack_into('<I',l,12,diff)
 for j,v in enumerate([diff,norm,orm]):struct.pack_into('<I',l,60+8*j,v)
 return i(20+len(l))+a[4:20]+l
def norm(x):return x/max(np.linalg.norm(x),1e-10)
class Surf:
 def __init__(self):self.v=[];self.f=[];self.uv=[];self.j=[]
 def point(self,p,uv,b):self.v.append(p);self.uv.append(uv);self.j.append(b);return len(self.v)-1
 def ring(self,fun,segments,rows,bone,cell):
  start=len(self.v)
  for j in range(rows+1):
   t=j/rows
   for k in range(segments+1):
    u=k/segments;p=fun(t,u);self.point(p,((cell+.035+.93*u)/4,.02+.96*t),bone(t) if callable(bone) else bone)
  for j in range(rows):
   for k in range(segments):
    a=start+j*(segments+1)+k;b=a+segments+1;self.f.extend([(a,a+1,b),(a+1,b+1,b)])
 def tube(self,p,r,b,cell,steps=18,rows=22,flat=1):
  def fn(t,u):
   po=np.array(p(t));axis=norm(np.array(p(min(1,t+.002)))-np.array(p(max(0,t-.002))));ref=[0,1,0] if abs(axis[1])<.75 else [1,0,0];ex=norm(np.cross(ref,axis));ey=np.cross(axis,ex);a=u*2*math.pi
   return po+r(t)*(ex*math.cos(a)+ey*math.sin(a)*flat)
  self.ring(fn,steps,rows,b,cell)
 def serialize(self,template,mat,lod,label):
  v=np.array(self.v,np.float32);f=np.array(self.f,np.uint16);uv=np.array(self.uv,np.float32);n=np.zeros_like(v);vv=v[f];ns=np.cross(vv[:,1]-vv[:,0],vv[:,2]-vv[:,0])
  for k in range(3):np.add.at(n,f[:,k],ns)
  n/=np.maximum(1e-8,np.linalg.norm(n,axis=1,keepdims=True));tan=np.zeros((len(v),4),np.float32);axis=np.zeros_like(n);axis[:,1]=1;axis[abs(n[:,1])>.85]=[1,0,0];tan[:,:3]=np.cross(axis,n);tan[:,:3]/=np.maximum(1e-8,np.linalg.norm(tan[:,:3],axis=1,keepdims=True));tan[:,3]=1
  skin=np.zeros((len(v),8),np.uint16)
  for k,b in enumerate(self.j):
   if isinstance(b,tuple):skin[k,0:2]=b[:2];skin[k,4:6]=[b[2],255-b[2]]
   else:skin[k,0]=b;skin[k,4]=255
  def chunk(t,x,ct):return t+i(ct)+x
  alg=template.index(b'MTGC');end=template.index(b'MATS');end+=8+4*u32(template,end+4)
  extent=struct.pack('<7f',float(np.linalg.norm(v,axis=1).max()),*v.min(0),*v.max(0))
  body=chunk(b'VRTX',v.tobytes(),len(v))+chunk(b'NRMS',n.tobytes(),len(v))+chunk(b'PTYP',i(4),1)+chunk(b'PCNT',i(f.size),1)+chunk(b'PVTX',f.tobytes(),f.size)+chunk(b'GNDX',b'',0)+template[alg:end]+i(mat)+i(0)+i(0)+i(lod)+label.encode().ljust(80,b'\0')+extent+i(0)+chunk(b'TANG',tan.tobytes(),len(v))+chunk(b'SKIN',skin.tobytes(),len(v)*8)+b'UVAS'+i(1)+chunk(b'UVBS',uv.tobytes(),len(v))
  return i(len(body)+4)+body
def atlas(name):
 h,w=512,1024;y,x=np.mgrid[:h,:w];u=(x%256)/255;v=y/(h-1);cell=x//256;ridge=.55+.45*np.cos(2*np.pi*(u*14+v*1.5));groove=np.exp(-((u-.5)/.044)**2)
 color=np.array([(244,236,222),(49,43,61),(128,183,197),(197,152,75)])[cell]
 directional=1-.30*(2*u-1)**2+.075*np.sin(v*45+u*10)+.045*ridge
 directional[cell==1]=(.70+.37*np.abs(np.sin((u[cell==1]-.5)*12+v[cell==1]*47))+.24*groove[cell==1])
 directional[cell==0]=.92+.034*np.sin(x[cell==0]*1.7)*np.sin(y[cell==0]*2.1)+.045*np.cos(u[cell==0]*18+v[cell==0]*4);directional[(cell==0)&(v>.935)&(v<.945)]=.68
 rgbtex(Image.fromarray(np.uint8(np.clip(color*directional[:,:,None],0,255))),F/'Surface.dds')
 du=.16*np.sin(u*math.pi*28+v*8);dv=.08*np.cos(v*30+u*6);rgbtex(Image.fromarray(np.uint8(127+127*np.stack((du,dv,np.sqrt(1-du*du-dv*dv)),2))),F/'SurfaceN.dds')
 orm=Image.fromarray(np.uint8(np.stack((np.full_like(x,238),np.choose(cell,[123,163,78,85]),np.choose(cell,[20,10,99,217])),2))).convert('RGBA');orm.putalpha(0);rgbtex(orm,F/'SurfaceO.dds')
def mesh(d,base,idx):
 b={v['n']:v for v in db[base]['bones']};bn=lambda n:b[n]['id'];p=lambda n:np.array(b[n]['p']);s=Surf();detail=[1,.78,.55,.38][idx];ct=lambda n:max(5,int(n*detail))
 if d=='Albedo':
  hp=p('hd_anim_bind_jnt');root=bn('hd_anim_bind_jnt');pel=bn('pelvis_bind_jnt')
  for sg in (-1,1):
   def horn(t):return hp+np.array([1-11*t-3*math.sin(math.pi*t),sg*(5.3+9.4*math.sin(t*1.7)),6.5+4.2*t+8.3*t**3])
   s.tube(horn,lambda t:(.03+2.75*(1-t)**.77)*(1+.045*math.cos(t*125)),root,0,ct(22),ct(42),.84)
   # Each feather has two curved vanes, a keel, and a closed thickness profile.
   for row in range(3):
    for k in range(13-row*2):
     a=k/(12-row*2);r=np.array([-6.8-row*1.25,sg*(7+19*a+row*2),52+8*a+row*3]);tip=r+np.array([-13-11*a,sg*(8+22*a),-34+27*a+row*4])
     length=tip-r
     def feather(t,u):
      line=r+length*t+np.array([-4*math.sin(t*math.pi),sg*3*math.sin(t*math.pi),4*math.sin(t*math.pi)]);wid=(.045+math.sin(math.pi*(.02+.975*t))**.78)*(4.7-row*.55);ang=u*2*math.pi
      return line+np.array([.20*wid*math.cos(ang)-.18*wid*abs(math.sin(ang)),sg*wid*math.sin(ang),wid*.24*math.sin(ang)])
     s.ring(feather,ct(10),ct(12),pel,1)
  from tailored import gown
  gown(s,db[base],idx)
  # Construct dimensional gold piping on the front of the native bodice.
  for sg in [-1,1]:
   for j in range(3):
    def cord(t):return [6.8+.9*math.sin(t*math.pi),sg*(1.0+(7+j)*t),64+j*4+6*t+2*math.sin(t*math.pi)]
    s.tube(cord,lambda t:.44,bn('bone_chest'),3,ct(8),ct(12))
 else:
  for sg,side in [(-1,'R'),(1,'L')]:
   hp=p('hd_anim_bind_jnt')
   s.tube(lambda t:hp+[3-12*t,sg*(5+13*t),7+30*t-8*t*t],lambda t:2.0*(1-t)+.16,bn('hd_anim_bind_jnt'),2,ct(12),ct(22))
   for rank in range(5):
    basept=p(side+'_pauldron_bind_jnt')+[-2*rank,sg*rank,rank*.45]
    s.tube(lambda t:basept+[-(6+rank)*t,sg*(5+rank)*t,(12+rank*2)*t],lambda t:(3.8-rank*.22)*(1-t)**.88+.04,bn(side+'_pauldron_bind_jnt'),2,ct(12),ct(16),.62)
   # Two lower articulated limbs driven by that side's existing shoulder, forearm and hand.
   up=bn(side+'_upr_arm_bind_jnt');lw=bn(side+'_lwr_arm_bind_jnt');hand=bn('bone_hand_'+('left' if sg>0 else 'right'))
   a=np.array([29,sg*19,74]);el=np.array([10,sg*45,63]);end=np.array([47,sg*55,55])
   for z,(pt,finish,bone,r1,r2) in enumerate([(a,el,up,6,4.1),(el,end,lw,5.8,3.3)]):
    s.tube(lambda t:pt*(1-t)+finish*t+[0,0,3*math.sin(t*math.pi)],lambda t:(r1*(1-t)+r2*t)*(1+.14*np.sin(math.pi*t*6)),bone,2,ct(17),ct(18),.8)
   for j in range(3):
    s.tube(lambda t:end+[8*t,sg*(j-1)*(2+3*t),-3*t-5*t*t],lambda t:1.55*(1-t)+.09,hand,2,ct(8),ct(8))
   for handpt,bone,ex in [(end,hand,0),(p('bone_hand_'+('left' if sg>0 else 'right')),hand,1)]:
    s.tube(lambda t:handpt+[(t-.18)*58,sg*t*(18+ex*8),t*(14+ex*16)],lambda t:.12+(2.9+math.sin(t*math.pi)*1.1)*(1-t**4),bone,2,ct(8),ct(15),.21)
 return s

