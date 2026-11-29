from house_build import *
def refine(raw):
 rig=PAT[raw][0];kid=rig=='kid';src=dict(chunks((assets/(raw+'.mdx')).read_bytes()));ref=dict(chunks((C/'studio/references'/(rig+'.mdx')).read_bytes()));m=db[rig];bones={x['n']:x for x in m['bones']};hd=bones['hd_anim_bind_jnt']['id'];hp=np.array(bones['hd_anim_bind_jnt']['p']);chest=next(v['id'] for v in m['bones'] if 'chest' in v['n']);cp=next(np.array(v['p']) for v in m['bones'] if v['id']==chest)
 colors=[(246,215,119) if kid else (216,219,218),(213,169,86) if kid else (165,173,176),(162,103,68) if kid else (244,244,236),(46,49,46) if not kid else (253,246,220)]
 y,x=np.mgrid[:256,:512];u=(x%128)/127.;v=y/255.;factor=.88+.13*np.cos((u-.48)*3)+.085*np.sin(66*u+4*np.sin(v*6))+.037*np.cos(134*u-v*4);base=np.array(colors)[x//128]*factor[:,:,None];atlasname=raw+'PortraitFit';dds(Image.fromarray(np.uint8(np.clip(base,0,255))),atlasname)
 tex=bytearray(src[b'TEXS']);tid=len(tex)//268;tex+=b''.join(texrec(z) for z in ['House\\'+atlasname+'.dds','Forge\\SurfaceN.dds','Forge\\SurfaceO.dds','House\\UnlitInput.dds'])
 # Preserve the donor's hair strands and alpha cutout while lifting its very dark source pigment.
 oldt=next(j for j,n in enumerate(m['textures']) if 'hair_diffuse' in n.lower());im=Image.open(io.BytesIO(reftex(m['textures'][oldt]))).convert('RGBA');a=np.array(im);lum=(a[:,:,:3].astype(float)@np.array([.25,.6,.15]))/255
 dark=np.array([158,114,47] if kid else [126,133,142]);light=np.array([255,229,155] if kid else [248,246,237]);a[:,:,:3]=dark+(light-dark)*lum[:,:,None]**.65;name=raw+'HairFit';dds(Image.fromarray(a),name);pos=oldt*268+4;tex[pos:pos+260]=('House\\'+name+'.dds').encode().ljust(260,b'\0')
 src[b'TEXS']=bytes(tex);matidx=len(list(entries(src[b'MTLS'])));m1=bytearray(material(ref[b'MTLS'],tid,tid+1,tid+2));struct.pack_into('<I',m1,20+60+8*3,tid+3);src[b'MTLS']+=m1
 models=list(entries(ref[b'GEOS']));added=0
 for lod in range(4):
  s=Surf();q=[1,.8,.6,.4][lod];ct=lambda k:max(5,round(k*q))
  def strand(path,radii,cell,flat=.62,b=hd):
   points=np.array(path);ts=np.linspace(0,1,len(points));s.tube(lambda t:np.array([np.interp(t,ts,points[:,j]) for j in range(3)]),lambda t:np.interp(t,ts,radii),b,cell,ct(11),ct(14),flat)
  if kid:
   # Fitted golden crown; its lower rim rises above the eyes in front and drops at the nape.
   def scalp(t,u):
    a=math.tau*u;fr=(math.cos(a)+1)/2;lat=-.68+.98*fr+t*(math.pi/2+.68-.98*fr);return hp+[1.4+8.0*math.cos(lat)*math.cos(a),6.9*math.cos(lat)*math.sin(a),4.2+7.7*math.sin(lat)]
   s.ring(scalp,ct(40),ct(19),hd,0)
   for sg in [-1,1]:
    for j in range(6):
     low=(7.0 if raw=='E001' else 3.8)+j*.41
     strand([hp+[1-j*.55,sg*(3.3+.3*j),9.8-j*.45],hp+[2-j*.55,sg*6.25,6],hp+[1-j*.48,sg*6.9,1],hp+[.3-j*.73,sg*(6.8+.2*j),3-low]],[1.5,1.8,1.28,.08],j%2,.56)
    # Tapered ears with a thick helix, inner ear crease and backward-pointing tip.
    h=hp+[1,sg*5.1,2];strand([h,h+[-1,sg*3,1],h+[-3,sg*6,2.7],h+[-6,sg*10,4.6]],[2.2,2.35,1.4,.08],2,.46)
    strand([h+[1,0,1],h+[0,sg*3,2.5],h+[-3,sg*6.3,3.6],h+[-6,sg*10,4.6]],[.8,.72,.49,.08],2,.6)
   for j in range(-4,5):
    a=j*.153;strand([hp+[3.4,4.7*math.sin(a),10.3],hp+[6.9,6*math.sin(a),8.3],hp+[8.3,7*math.sin(a),5.4+abs(j)*.16],hp+[8.0,8*math.sin(a)+(.8 if raw=='E001' else -.7),4.6-1.4*math.cos(j*.6)]],[1.65,1.4,1,.07],(j+4)%2,.44)
   for sg in [-1,1]:
    # Shaped collar panels, piping and tails of the twins' white jackets.
    strand([cp+[4,sg*4.2,4],cp+[6.4,sg*4.1,1.1],cp+[7.4,sg*2.1,-4],cp+[7.5,sg*.5,-6]],[1.5,1.5,1,.3],3,.45,chest)
  else:
   # Silver swept hair, sideburns and a tapered beard. Leave the mouth and eyes visible.
   for sg in [-1,1]:
    for j in range(6):
     strand([hp+[4-j*.8,sg*(3.8+j*.22),6.8],hp+[1-j*.68,sg*5.9,5.8],hp+[-3-j*.35,sg*5.8,3.0],hp+[-5-j*.22,sg*4.7,1.4-j*.50]],[1.4,1.6,1.16,.10],j%2)
    for j in range(5):
     jf=j/4;strand([hp+[3.3+3*jf,sg*(5.9-2.1*jf),.7-1.85*jf],hp+[5.7+2*jf,sg*(5.1-2.6*jf),-2.4-2*jf],hp+[4.8+2.2*jf,sg*(3.5-2.5*jf),-6.-1.8*jf]],[1.3,1.6,.14],j%2)
    strand([cp+[3,sg*8.7,5.5],cp+[7.8,sg*8.,3.0],cp+[9.1,sg*3.7,-4.0],cp+[9.6,sg*1.,-8.]],[2.2,2.5,1.4,.2],3,.43,chest)
    strand([cp+[7.9,sg*5.0,4.],cp+[8.2,sg*3.0,5.5],cp+[8.3,sg*.6,5.]],[.38,1.7,.65],2,.65,chest)
  vt=next(v for g,v in zip(m['geo'],models) if g['lod']==lod);src[b'GEOS']+=s.serialize(vt,matidx,lod,'Head and collar');added+=len(s.f) if not lod else 0
 target=assets/(raw+'.mdx');target.write_bytes(b'MDLX'+b''.join(k+i(len(v))+v for k,v in src.items()));report=H/(raw+'.json');record=json.loads(report.read_text());record['triangles']+=added;report.write_text(json.dumps(record))
if __name__=='__main__':
 for raw in ('E000','E001','H000'):refine(raw)

