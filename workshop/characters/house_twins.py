from house_motion import *
# Warcraft's three child idle sequence names point to exactly the same frames.
# Copy the underlying idle to two unused intervals including visibility tracks.
def track(t,width):
 tag,n,mode,glob=struct.unpack_from('<4sIII',t);stride=4+width*4*(3 if mode>=2 else 1);assert len(t)==16+n*stride
 if glob!=0xffffffff:return t
 kept=[t[16+k*stride:16+(k+1)*stride] for k in range(n)];idle=[v for v in kept if 867<=u32(v,0)<=2867]
 for begin in [130000,134000]:
  kept.extend(i(begin+u32(v,0)-867)+v[4:] for v in idle)
 return struct.pack('<4sIII',tag,len(kept),mode,glob)+b''.join(kept)
def sized(b):return i(len(b))+b[4:]
def extra(buf,tag,width):
 p=buf.find(tag)
 return buf if p<0 else sized(buf[:p]+track(buf[p:],width))
def fix(raw):
 path=assets/(raw+'.mdx');src=dict(chunks(path.read_bytes()));native=dict(chunks((C/'studio/references/kid.mdx').read_bytes()));s=bytearray(src[b'SEQS'])
 for j,st in [(2,130000),(3,134000),(17,130000),(18,134000)]:struct.pack_into('<II',s,j*132+80,st,st+2000)
 src[b'SEQS']=bytes(s);src[b'GEOA']=b''.join(extra(b,b'KGAO',1) for b in entries(native[b'GEOA']));src[b'ATCH']=b''.join(extra(b,b'KATV',1) for b in entries(native[b'ATCH']))
 materials=[]
 for rec in entries(src[b'MTLS']):
  layers=b''.join(extra(x,b'KMTA',1) for x in entries(rec[20:]));materials.append(sized(rec[:20]+layers))
 src[b'MTLS']=b''.join(materials)
 r,l,e,s=poses[raw][2];angles={'R_upr_arm_bind_jnt':([.2,.75,.6],r),'L_upr_arm_bind_jnt':([.2,.75,-.6],l),'R_lwr_arm_bind_jnt':([.2,.3,1],e),'L_lwr_arm_bind_jnt':([.3,.2,1],-.64*e),'spine_02_bind_jnt':([.1,.2,1],s),'hd_anim_bind_jnt':([.1,.9,.2],-.28*s)}
 bones=native[b'BONE'];pos=0;out=[]
 while pos<len(bones):
  size=u32(bones,pos);rec=bones[pos:pos+size];name=rec[4:84].split(b'\0')[0].decode();p=96;tracks=[]
  while p<len(rec):
   tag,count,interp,glob=struct.unpack_from('<4sIII',rec,p);width=4 if tag==b'KGRT' else 3;end=p+16+count*(4+width*4*(3 if interp>=2 else 1));t=track(rec[p:end],width)
   if name in angles and tag==b'KGRT':t=rotation(t,[(130000,132000),(134000,136000)],*angles[name])
   tracks.append(t);p=end
  out.append(sized(rec[:96]+b''.join(tracks))+bones[pos+size:pos+size+8]);pos+=size+8
 src[b'BONE']=b''.join(out);path.write_bytes(b'MDLX'+b''.join(k+i(len(v))+v for k,v in src.items()))
if __name__=='__main__':
 for raw in ['E000','E001']:fix(raw)

