from life import *
from scipy.ndimage import distance_transform_edt
from scipy.spatial import cKDTree
def chart():
 p=np.frombuffer((out/'war3map.wpm').read_bytes()[16:],np.uint8).reshape(1920,1920)
 cx,cy=centers[5];x0=(cx-2800+30720)//32;y0=(cy-2200+30720)//32;area=p[y0:y0+145,x0:x0+175]
 pic=Image.fromarray(np.where(((area&2)!=0)[:,:,None],np.array([75,62,54]),np.array([201,199,164])).astype(np.uint8)[::-1]).resize((875,725),Image.Resampling.NEAREST);d=ImageDraw.Draw(pic)
 xy=lambda x,y:(((x+30720)/32-x0)*5,(145-((y+30720)/32-y0))*5)
 s=(inputs/'war3map.j').read_text(encoding='utf8')
 for m in re.finditer(r"CreateUnit\(\s*(?:p|Player\([^)]+\)),\s*'(\w+)',\s*([-\d.]+),\s*([-\d.]+)",s):
  n,x,y=m[1],float(m[2]),float(m[3]);px,py=xy(x,y)
  if 0<px<875 and 0<py<725:
   radius=7 if n.startswith('tH') else 13
   d.ellipse((px-radius,py-radius,px+radius,py+radius),outline='#61322e',width=2)
   if not n.startswith('tH'):d.text((px,py+12),n,fill='black')
 for j,(dx,dy) in enumerate(points[5]):
  x,y=nearest(p,5,dx,dy);px,py=xy(x,y);d.ellipse((px-6,py-6,px+6,py+6),fill='blue');d.text((px+7,py-4),str(j),fill='blue');print(j,x,y,x-cx,y-cy)
 pic.save(work/'imperial-paths.png')
if __name__=='__main__':chart()
