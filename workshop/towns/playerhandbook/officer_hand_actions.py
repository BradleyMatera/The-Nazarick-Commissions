"""Add three keyed gestures to officers whose native rig has no combat clip."""
from officer_film_art import *
import math
# dominant upper arm, opposite arm, forearm, wrist, torso. The three beats are
# a quick delivery, a sustained gesture, and a finishing release.
GESTURES={
'E000':('Whip flick','Hand signal','Side lash', (52,-19,36,-22,24)),
'E001':('Raise the staff','Plant the staff','Call the roots', (36,28,-44,17,-15)),
'NZ06':('Present the baton','Usher a guest','Sweep the hall', (40,-28,23,-20,17)),
'NZ16':('Lift the reed','Cup the cure','Bless the shore', (29,32,-39,20,-14)),
'NZ18':('Lift the horn','Sound the horn','Signal the muster', (41,29,-44,-19,12)),
'NZ20':('Point the way','Offer flowers','Welcome a friend', (29,-22,29,-19,14)),
'NZ22':('Offer the basket','Dress a wound','Hand over supplies', (27,32,-34,15,-12)),
'NZ33':('Identify the contact','Give the signal','Dismiss the escort', (32,-24,29,24,18))}
def quat(q):
    n=np.linalg.norm(q);return q/n if n>.00001 else np.array([0.,0.,0.,1.])
def mul(q,r):return quat(np.r_[q[3]*r[:3]+r[3]*q[:3]+np.cross(q[:3],r[:3]),q[3]*r[3]-q[:3]@r[:3]])
def delta(axis,degrees):
    t=math.radians(degrees)/2;return np.r_[np.asarray(axis)/np.linalg.norm(axis)*math.sin(t),math.cos(t)]
def patch_model(b,raw):
    from check_officer_grips import gb
    m=dict(gb.chunks(b));seq=bytearray(m[b'SEQS'])
    def interval(j):return struct.unpack_from('<II',seq,j*132+80)
    start=max(interval(i)[1] for i in range(len(seq)//132))+1500
    spans=[(*interval(i),start+k*1300,length) for k,(i,length) in enumerate(((17,780),(18,960),(17,820)))]
    r,l,e,w,t=GESTURES[raw][3]
    bones={'r_upr_arm_bind_jnt':([.18,.79,.59],r),'l_upr_arm_bind_jnt':([.18,.78,-.61],l),
           'r_lwr_arm_bind_jnt':([.12,.27,.96],e),'l_lwr_arm_bind_jnt':([.18,.31,-.93],-.55*e),
           'bone_hand_right':([.7,.35,.16],w),'bone_hand_left':([.65,.31,-.22],-.42*w),
           'bone_chest':([.1,.12,.98],t),'hd_anim_bind_jnt':([.12,.74,.24],-t*.21)}
    changes=set()
    def augment(track,width,name=''):
        tag,n,mode,glob=struct.unpack_from('<4sIII',track)
        if glob!=0xffffffff:return track
        mult=3 if mode>=2 else 1;stride=4+4*width*mult
        keys=[]
        for i in range(n):
            pos=16+i*stride;tm=struct.unpack_from('<I',track,pos)[0];keys.append((tm,track[pos+4:pos+stride]))
        new=[]
        for k,(lo,hi,dst,length) in enumerate(spans):
            local=[(time,vals) for time,vals in keys if lo<=time<=hi]
            styling=tag==b'KGRT' and name in bones
            if not local and not styling:continue
            if not local:local=[(lo,np.tile([0,0,0,1],mult).astype('<f4').tobytes())]
            # Donor source keys are retained; only the three new intervals are written.
            if styling:
                changes.add(name)
                times=np.array([time for time,v in local]);qs=[np.frombuffer(v,'<f4').reshape(mult,width)[0] for _,v in local]
                for step in range(15):
                    f=step/14;now=lo+(hi-lo)*f;j=np.searchsorted(times,now)
                    left=max(0,j-1);right=min(j,len(times)-1);mix=np.clip((now-times[left])/max(1,times[right]-times[left]),0,1)
                    q0,q1=qs[left],qs[right];q1=q1 if q0@q1>=0 else -q1
                    base=quat(q0*(1-mix)+q1*mix)
                    if k==0:curve=np.interp(f,[0,.20,.42,.68,1],[0,-.36,1.,.46,0])
                    elif k==1:curve=np.interp(f,[0,.30,.57,.77,1],[0,.9,1.,.74,0])
                    else:curve=np.interp(f,[0,.18,.39,.53,.72,1],[0,.22,-.36,-1.,-.47,0])
                    axis,amplitude=bones[name]
                    value=mul(base,delta(axis,amplitude*curve))
                    new.append((dst+round(f*length),np.tile(value,mult).astype('<f4').tobytes()))
            else:
                copied={dst+round((time-lo)*length/max(1,hi-lo)):vals for time,vals in local}
                copied.setdefault(dst,local[0][1]);copied.setdefault(dst+length,local[-1][1]);new.extend(copied.items())
        if not new:return track
        merged=sorted(keys+new,key=lambda kv:kv[0])
        return struct.pack('<4sIII',tag,len(merged),mode,glob)+b''.join(struct.pack('<I',t)+v for t,v in merged)
    def sized(v):return struct.pack('<I',len(v))+v[4:]
    def optional(rec,tags):
        for tag,width in tags:
            i=rec.find(tag)
            if i<0:continue
            _,n,mode,glob=struct.unpack_from('<4sIII',rec,i)
            end=i+16+n*(4+width*4*(3 if mode>=2 else 1))
            assert end<=len(rec),(raw,tag)
            rec=sized(rec[:i]+augment(rec[i:end],width)+rec[end:])
        return rec
    src=m[b'BONE'];pos=0;parts=[]
    while pos<len(src):
        size=struct.unpack_from('<I',src,pos)[0];rec=src[pos:pos+size];name=rec[4:84].partition(b'\0')[0].decode().lower()
        q=96;tracks=[];got=False
        while q<size:
            tag,n,mode,_=struct.unpack_from('<4sIII',rec,q);width=4 if tag==b'KGRT' else 3
            assert tag in (b'KGRT',b'KGTR',b'KGSC')
            end=q+16+n*(4+width*4*(3 if mode>=2 else 1))
            tracks.append(augment(rec[q:end],width,name));got|=tag==b'KGRT';q=end
        if not got and name in bones:
            tracks.append(augment(struct.pack('<4sIII',b'KGRT',0,1,0xffffffff),4,name))
        parts.append(sized(rec[:96]+b''.join(tracks))+src[pos+size:pos+size+8]);pos+=size+8
    m[b'BONE']=b''.join(parts)
    assert len(changes)>=6,(raw,changes)
    for key,tags in [(b'GEOA',[(b'KGAO',1),(b'KGAC',3)]),(b'ATCH',[(b'KATV',1)])]:
        if key in m:m[key]=b''.join(optional(rec,tags) for rec in gb.entries(m[key]))
    materials=[]
    for rec in gb.entries(m[b'MTLS']):
        assert rec[12:16]==b'LAYS'
        layers=b''.join(optional(x,[(b'KMTA',1)]) for x in gb.entries(rec[20:]))
        materials.append(sized(rec[:20]+layers))
    m[b'MTLS']=b''.join(materials)
    assign={2:0,3:1,8:0,9:2,10:1,11:0,12:1,13:0,14:2,15:2,17:0,18:1}
    for slot,k in assign.items():
        _,_,dst,length=spans[k];struct.pack_into('<II',seq,132*slot+80,dst,dst+length)
        struct.pack_into('<I',seq,132*slot+92,1)
    m[b'SEQS']=bytes(seq)
    out=b'MDLX'+b''.join(k+struct.pack('<I',len(v))+v for k,v in m.items())
    assert dict(gb.chunks(out))[b'GEOS']==dict(gb.chunks(b))[b'GEOS']
    return out,len(changes)
def build():
    with ZipFile(dist/'World-Editor-Sources.zip') as z:
        for raw in GESTURES:
            path=f'House/{raw}.mdx';b,n=patch_model(z.read(path),raw);writefile(path,b);print(raw,n,len(b),flush=True)
if __name__=='__main__':build()
