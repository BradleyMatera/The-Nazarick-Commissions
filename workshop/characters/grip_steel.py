from grip_hand import *
from province_mesh import Fittings
class Arsenal(Fittings):
 def __init__(self,rig,lod):super().__init__(rig,lod);self.tips=[]
 def attach(self,g,kind,offset=None,second=False):
  b={'id':g['hand']};a=g['axis'].copy();f=g['palm'].copy();n=unit(np.cross(a,f));center=g['origin'].copy();scale=np.clip(g['span']/6.,.70,1.45);R=g['r'];half=max(g['span']*.70,2.7)
  if offset is not None:center+=offset
  if second:a=unit(a+.34*f-.19*n);f=unit(f-a*(a@f));n=unit(np.cross(a,f))
  # Local x runs through the knuckles. Local y spans the guard, local z its thickness.
  def pts(q):
   q=np.asarray(q,float);return center+q[...,0,None]*a+q[...,1,None]*f+q[...,2,None]*n
  def tube(points,radii,color,flat=1.):self.pipe(pts(points),radii,b,color,flat)
  def ball(q,sz,color):
   v=np.asarray(q);lat=np.linspace(-math.pi/2,math.pi/2,max(6,round(13*self.detail)))[:,None];theta=np.linspace(0,math.tau,max(10,round(25*self.detail)))[None,:]
   self.grid(pts(v+np.stack(np.broadcast_arrays(np.cos(lat)*np.cos(theta),np.cos(lat)*np.sin(theta),np.sin(lat)),axis=-1)*sz),b,color)
  def band(x,r,l,col):tube([(x-l/2,0,0),(x+l/2,0,0)],[r,r],col)
  def jewel(q,sz,col):
   theta=np.linspace(0,math.tau,9);t=np.array([-1,-.35,.30,1])[:,None];rad=np.array([.035,1.,.83,.04])[:,None]
   self.grid(pts(np.array(q)+sz*np.stack(np.broadcast_arrays(t,rad*np.cos(theta),rad*np.sin(theta)),axis=-1)),b,col)
  def gripwrap():
   band(0,R,2*half+.45,0)
   t=np.linspace(0,1,max(23,round(103*self.detail)));ang=t*math.tau*5.5
   tube(np.c_[(2*t-1)*half,R*np.cos(ang),R*np.sin(ang)],[R*.14]*len(t),0)
   for x in (-half,half):band(x,R*1.19,.62*scale,2)
  def shaft(x0,x1,r=1.6,c=7):tube([(x0,0,0),(x0+.8,0,0),(x1-1,0,0),(x1,0,0)],[r*.66,r,r,r*.56],c)
  def blade(x,length,width,mat,curvature=0):
   ts=np.array([0.,.045,.14,.57,.83,.94,1.]);ww=np.array([.52,.88,1.,.91,.75,.41,.015])*width
   cross=np.array([[0,-1],[.78,-.35],[1,0],[.78,.35],[0,1],[-.78,.35],[-1,0],[-.78,-.35],[0,-1.]])
   v=np.empty((len(ts),len(cross),3));v[:,:,0]=x+length*ts[:,None];v[:,:,1]=curvature*ts[:,None]**2+ww[:,None]*cross[:,0];v[:,:,2]=ww[:,None]*cross[:,1]*.22
   self.grid(pts(v),b,mat);self.tips.append(pts([x+length,curvature,0]))
  blades={'sword':(43,3.1,1,0),'shortsword':(33,2.55,1,0),'stiletto':(30,1.25,1,.5),'katana':(48,2.15,1,5.5),'longkatana':(55,2.3,1,5.8),'scimitar':(41,2.8,1,7.0),'rapier':(48,1.15,1,0),'momon':(57,4.5,5,0),'kilineiram':(61,4.6,5,1.),'frostblade':(52,5.8,4,2.4),'greatsword':(56,4.,1,0),'flameblade':(43,3.3,2,2.5),'cleaver':(22,5.3,1,0)}
  if kind=='gauntlet':
   back=-3.2*R if np.dot(n,g['inside'])>0 else 3.2*R
   for j in range(4):
    x=(j-1.5)*g['span']*.27
    ball([x,.3,back],[1.45*scale,2.65*scale,1.45*scale],1)
   ball([0,-1.6*scale,back],[half*1.23,3.7*scale,1.18*scale],5)
   tube([[-half,-3.9*scale,back],[0,-4.4*scale,back],[half,-3.9*scale,back]],[.59*scale]*3,2)
   return
  if kind=='insectshield':
   gripwrap()
   for j in range(5):
    y=(j-2)*4.3*scale
    width=(9-abs(j-2)*1.8)*scale
    ball([0,y,3.1*R],[width,4.4*scale,2.8*scale],3 if j%2 else 5)
    for sg in (-1,1):tube([[sg*width*.68,y,3*R],[sg*(width+1),y-1,2*R],[sg*(width+2),y-4,R]],[1.1,.85,.15],5)
   return
  if kind=='paperseal':
   for j in range(3):
    x=j*1.1*scale
    plane=np.array([[[x-1.1,0,0],[x+1.1,0,0]],[[x-1.65+j,9,j*.52],[x+1.65+j,9,j*.52]],[[x-1.65+j*2,18,1+j],[x+1.65+j*2,18,1+j]]])*scale
    self.grid(pts(plane),b,6);self.grid(pts(plane-[0,0,.18]),b,6,True)
    tube([[x+j,7,j*.52+.30],[x+j,11,1+j*.52],[x+2*j,15,1.5+j*.63]],[.4,.46,.28],3)
   return
  if kind in blades:
   gripwrap();x=half+1.4*scale;length,width,col,bend=blades[kind];width*=scale
   for sg in (-1,1):
    tube([[x,0,0],[x-.5*scale,sg*width*.95,0],[x+(1.6 if kind in ('katana','longkatana') else 2.6)*scale,sg*width*1.8,0]],[1.55*scale,1.20*scale,.42*scale],2)
   end=-half
   if self.two:
    end=-half*2.78;shaft(end,-half,R*.94,0);t=np.linspace(0,1,max(22,round(81*self.detail)));ang=t*math.tau*3.6;tube(np.c_[end+t*(-half-end),R*.98*np.cos(ang),R*.98*np.sin(ang)],[R*.14]*len(t),0);band(end,R*1.19,.7*scale,2)
   ball([end-1.1*scale,0,0],[1.8*scale,1.35*scale,1.35*scale],2);blade(x+.55,length*scale,width,col,bend*scale)
   if kind in ('kilineiram','frostblade','momon'):
    jewel([x+2,0,width*.21],[2.1*scale,1.7*scale,.69*scale],4 if kind=='frostblade' else 2)
    if kind=='frostblade':
     for q in (0,1,2):jewel([x+6+q*5.4,(-1)**q*(width*.78),0],[4.4,1.55,1.1],4)
   return
  if kind in ('shield','buckler','towershield'):
   # The palm closes around a transverse bar. Two iron brackets put the boss and
   # shell on the far side of the fist; the back of the shield stays clear of the wrist.
   size=(8.3 if kind=='buckler' else 16. if kind=='towershield' else 12.)*scale;offset0=3.15*R
   gripwrap()
   for x in (-half,half):tube([[x,0,0],[x,0,offset0]],[1.0*scale,1.12*scale],1)
   t=np.linspace(.025,1.,max(7,round(13*self.detail)))[:,None];ang=np.linspace(0,math.tau,max(19,round(45*self.detail)))[None,:];xx=t*np.cos(ang)*size*.78;yy=t*np.sin(ang)*size*(1.35 if kind=='towershield' else 1.02);zz=offset0+(1-t*t)*size*.26;v=np.stack(np.broadcast_arrays(xx,yy,zz),axis=-1)
   self.grid(pts(v),b,3);self.grid(pts(v-[0,0,.55]),b,0,True)
   rim=v[-1];tube(rim,[.85*scale]*len(rim),2);ball([0,0,offset0+size*.24],[size*.25,size*.25,1.65*scale],1);return
  if kind in ('spear','lance','bloodlance','trident','staff','scepter','reed','orb','stormrod','druidstaff','crystal','mace','clericmace','hammer','axe','pick','club','ginnungagap','baton','instrument','sevenstaff'):
   gripwrap();long=kind in ('lance','bloodlance','spear','trident','staff','druidstaff','sevenstaff','ginnungagap')
   x=(51. if long else 33. if kind not in ('instrument','baton') else 15.)*scale;tail=(-22 if long else -9)*scale;wood=7 if kind not in ('bloodlance','stormrod','instrument','trident','sevenstaff','ginnungagap') else 2
   shaft(tail,-half,R*.84,wood);shaft(half,x,R*.86,wood);band(x-1.3,R*1.27,2.*scale,2);ball([tail,0,0],[1.3*scale,R,R],2)
   if kind in ('spear','lance','bloodlance','trident','instrument'):
    blade(x,(24 if kind=='bloodlance' else 14 if kind!='instrument' else 5)*scale,(4.6 if kind=='bloodlance' else 2.7 if kind!='instrument' else .95)*scale,3 if kind=='bloodlance' else 2 if kind=='trident' else 1)
    if kind=='trident':
     for sg in (-1,1):tube([[x-3,0,0],[x+1,sg*4.8,0],[x+10,sg*4.8,0],[x+14,sg*4.,0]],[1.15,1.35,.83,.12],2)
   elif kind in ('mace','clericmace','hammer','club'):
    ball([x+2*scale,0,0],[5.6*scale,5.4*scale,5.4*scale],7 if kind=='club' else 1)
    if kind=='hammer':
     for sg in (-1,1):jewel([x+3*scale,sg*5*scale,0],[5.4*scale,4.2*scale,5.1*scale],1)
    else:
     for j in range(7):
      a0=j*math.tau/7;jewel([x+3,4.35*scale*math.cos(a0),4.35*scale*math.sin(a0)],[3.9*scale,2.*scale,2.*scale],2 if kind=='clericmace' else 1)
   elif kind in ('axe','ginnungagap','pick'):
    for sg in ((-1,1) if kind=='ginnungagap' else (1,)):
     q=np.array([[x-5,1,0],[x+3,2,0],[x+9,9*sg,0],[x+11,14*sg,0],[x+4,17*sg,0],[x-5,17*sg,0],[x-10,12*sg,0],[x-3,8*sg,0],[x-5,1,0]],float);q[:,1]*=scale
     if kind=='pick':tube([[x,0,0],[x+1,sg*6,0],[x-3,sg*13,0]],[2.1,1.6,.17],1)
     else:
      centerq=np.array([x,7*sg,0]);arr=np.stack((np.repeat(centerq[None,:],len(q),0)+[0,0,2.0],q,np.repeat(centerq[None,:],len(q),0)-[0,0,2.0]));self.grid(pts(arr),b,5 if kind=='ginnungagap' else 1)
   elif kind=='sevenstaff':
    for j in range(7):
     ang=j*math.tau/7;dy,dz=math.cos(ang),math.sin(ang);tube([[x-10,0,0],[x-5,dy*3.7,dz*3.7],[x+2,dy*9,dz*9],[x+9,dy*7,dz*7]],[1.55,1.85,1.4,.9],2);jewel([x+9,dy*7,dz*7],[2.4,2.05,2.05],(4,3,5,6,2,4,3)[j])
   elif kind!='baton':
    for sg in (-1,1):tube([[x-3,0,0],[x+1,sg*4.3*scale,0],[x+6,sg*4.5*scale,0],[x+10,sg*1.3*scale,0]],[R*1.1,R,.76*R,.12],2 if kind!='druidstaff' else 7)
    jewel([x+4.2*scale,0,0],[4.2*scale,2.7*scale,2.7*scale],4 if kind in ('crystal','stormrod') else 3)
   self.tips.append(pts([x+8,0,0]));return
  if kind=='bow':
   gripwrap();arms=[]
   limb=float(np.clip(np.linalg.norm(g['wrist']-g['origin'])/7.,.80,1.24))
   for sg in (-1,1):
    pp=np.array([[sg*half,0,0],[sg*13*limb,-1.8*limb,0],[sg*27*limb,-5.8*limb,0],[sg*38*limb,-13.0*limb,0],[sg*43*limb,-13.4*limb,0],[sg*45*limb,-11.8*limb,0]])
    tube(pp,[R*1.22,2.10*limb,1.72*limb,1.20*limb,.85*limb,.54*limb],7,.72)
    tube(pp[1:4]+[0,.77*limb,.18*limb],[.67*limb,.56*limb,.34*limb],2)
    tube(pp[-2:],[.94*limb,.58*limb],6)
    arms.append(pp[-1])
   draw=grip(self.rig,'R');h2=draw['hand'];nock=draw['origin']
   for endpoint in arms:
    # Only the nock end of the string follows the drawing fingers.
    angles=np.linspace(0,math.tau,9);ring=np.c_[np.zeros(9),.34*limb*np.cos(angles),.34*limb*np.sin(angles)]
    v=np.stack([pts(endpoint+ring),nock+ring]);start=len(self.v);self.grid(v,b,6);self.j[start+9:start+18]=[h2]*9
   return
  if kind=='rifle':
   # Barrel and stock cross the trigger grip at a right angle.
   gripwrap();tube([[0,-11,0],[0,-7,0],[0,0,0],[0,19,0],[0,39,0]],[3.4,3.8,2.5,2.,1.4],5,.7)
   tube([[2,-3,0],[2,19,0],[2,41,0]],[1.55,1.4,1.15],1)
   tube([[-6,17,0],[-.3,17,0]],[1.35,1.65],0)
   for y in (20,27,34):tube([[2,y,0],[2,y+1.1,0]],[1.65,1.65],2)
   tube([[-1,-.4,0],[-4,1,0],[-4,4.4,0],[-.3,6,0]],[.55,.55,.55,.55],1);return
  if kind=='whip':
   gripwrap();tube([[half,0,0],[half+5,0,0],[half+14,-2,-2],[half+24,-10,-5],[half+28,-22,-5],[half+25,-30,-3]],[R,.95*R,.7*R,.41*R,.28*R,.10],0);return
  if kind=='shears':
   for sg in (-1,1):
    ang=np.linspace(0,math.tau,22);tube([[half*.1+2.4*math.cos(v),sg*1.1+2.0*math.sin(v),0] for v in ang],[.57]*len(ang),2);blade(half,17*scale,1.3*scale,1,sg*3)
   return
  if kind in ('vial','flask','shaker','lantern'):
   gripwrap();ball([-half-3,0,0],[4.1*scale,3.4*scale,3.4*scale],4 if kind in ('flask','vial') else 2);band(half+.6,R*1.4,1.3,7);return
  if kind in ('book','scroll','seal'):
   gripwrap()
   if kind=='book':
    # Keep the binding in the hand and the pages in front of the fingertips.
    for j,c in enumerate((3,6,3)):ball([0,4.8*scale,(j-1)*.85*scale],[6.4*scale,4.8*scale,.74*scale],c)
   elif kind=='scroll':shaft(-half-2,half+2,R*1.28,6);band(0,R*1.40,1.4*scale,3)
   else:jewel([half+1.5,0,0],[1.65*scale,2.35*scale,2.35*scale],2)
   return
  if kind in ('flowers','herbs','grain','horn','basket'):
   if kind=='basket':
    for j in range(5):
     ang=np.linspace(0,math.tau,26);tube([[5.8*math.cos(v),-10+j*.75,4.7*math.sin(v)] for v in ang],[.61]*len(ang),7)
    t=np.linspace(0,math.pi,24);tube([[5.8*math.cos(v),-7.+7.5*math.sin(v),0] for v in t],[.72]*len(t),7)
   elif kind=='horn':tube([[-half,0,0],[0,0,0],[half,0,0],[half+5,-.8,0],[half+8,-5,0],[half+8,-10,0]],[R*.7,R,R*1.3,2.7*scale,3.7*scale,4.4*scale],2)
   else:
    for j in range(-2,3):
     tube([[-half,0,j*.18],[half,j*.3,0],[half+8-abs(j),j*1.4,0]],[.35,.38,.28],7);jewel([half+9-abs(j),j*1.4,0],[2.2,1.1,1.1],6 if kind!='herbs' else 7)
   return
  raise ValueError(kind)
 def grid(self,arr,b,cell,reverse=False):
  start=len(self.uv);super().grid(arr,b,cell,reverse)
  self.uv[start:]=np.array(self.uv[start:])*[.5,1]

