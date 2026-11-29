from project import *
def make(m,n):
 B=m.block;R=m.drum;beam=m.beam
 if n=='EaglePillar':
  for j in range(4):B(0,0,j*7,70-j*9,65-j*8,7,5)
  R(0,0,28,20,16,74,5,12);R(0,0,99,23,23,8,9,12);R(0,0,107,9,13,23,9,9)
  for side in (-1,1):
   for j in range(7):
    a=(side*(7+j*3),0,119+j);b=(side*(28+4*j),-2,137+j*2);c=(side*(43+j*1.8),7,161+j*1.6)
    m.face([a,b,c,(side*16,5,132+j)],9);beam(a,b,2.4,9)
  R(0,-3,126,8,6,10,9,10);m.face([(-3,-7,134),(3,-7,134),(0,-16,130)],9)
 elif n=='SandArc':
  def yy(x,y):return y-x*x/1000.
  def strip(w,y0,y1,z):
   for k in range(8):
    x0=w*(k/8-.5);x1=w*((k+1)/8-.5)
    m.face([(x0,yy(x0,y0),z),(x1,yy(x1,y0),z),(x1,yy(x1,y1),z),(x0,yy(x0,y1),z)],5)
    m.face([(x0,yy(x0,y0),0),(x1,yy(x1,y0),0),(x1,yy(x1,y0),z),(x0,yy(x0,y0),z)],4)
   for x in (-w/2,w/2):m.face([(x,yy(x,y0),0),(x,yy(x,y1),0),(x,yy(x,y1),z),(x,yy(x,y0),z)],4)
  for j in range(7):strip(175+8*j,-90+j*23,-67+j*23,15+j*14)
  for x in (-89,-45,0,45,89):
   R(x,yy(x,60),100,6,5,55,5,9);R(x,yy(x,60),153,8,8,6,9,9)
  for j in range(8):
   a=-118+j*29.5;b=a+29.5
   m.face([(a,yy(a,16),164),(b,yy(b,16),164),(b,yy(b,80),176),(a,yy(a,80),176)],6)
   m.face([(a,yy(a,16),159),(b,yy(b,16),159),(b,yy(b,16),164),(a,yy(a,16),164)],9)
  for x in (-86,86):m.pennant(x,yy(x,69),173,10,19)
 else:raise ValueError(n)
