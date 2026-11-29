from config import *
def material():
 rng=np.random.default_rng(219);y,x=np.mgrid[:128,:128];sheet=np.empty((512,512,3),np.uint8)
 for k,color in enumerate([(188,163,117),(96,70,41),(119,84,53),(102,112,124),(139,139,121),(178,166,142),(122,95,57),(134,143,53),(97,113,129),(162,101,43),(218,179,75),(144,110,64),(152,139,97),(149,131,84),(187,158,94),(65,55,46)]):
  v=rng.normal(0,4,(128,128))
  if k in (7,10):v+=9*np.sin(.31*x+.88*np.sin(y/17))+13*np.sin(x/27);v+=np.where((x+8*np.sin(y/15))%24<3,13,-2)
  if k in (1,2,11):v+=7*np.sin(y/3+.9*np.sin(x/19))+3*np.cos(x/7)
  sheet[k//4*128:(k//4+1)*128,k%4*128:(k%4+1)*128]=np.clip(np.array(color)+v[:,:,None],0,255)
 (art/'HarvestEarth.blp').write_bytes(blp(Image.fromarray(sheet)))

