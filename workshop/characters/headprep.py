from hdbase import *
import collections
src=(S/'human.obj').read_text().splitlines()
vs=np.array([[float(x) for x in l.split()[1:4]] for l in src if l.startswith('v ')])
groups=collections.defaultdict(list);g=None
for l in src:
 if l.startswith('g '):g=l[2:]
 if l.startswith('f '):groups[g].append([int(w.split('/')[0])-1 for w in l.split()[1:]])
def center(g,v):return v[np.unique(np.array(groups[g]).flatten())].mean(0)
heads={}
for sex in ('female','male'):
 for age in ('young','old'):
  v=vs.copy()
  for l in (S/f'caucasian-{sex}-{age}.target').read_text().splitlines():
   if l and l[0].isdigit():
    i,x,y,z=l.split()[:4];v[int(i)]+=np.array([float(x),float(y),float(z)])*.85
  eye=center('joint-l-eye',v);neck=center('joint-neck',v);top=v[np.unique(groups['body'])][:,1].max()
  tris=[]
  limit=eye[1]-(top-eye[1])*1.3
  for face in groups['body']:
   f=v[face].mean(0)
   if f[1]<limit:continue
   tris.extend([[face[0],face[k],face[k+1]] for k in range(1,len(face)-1)])
  ids=sorted({i for tri in tris for i in tri});mapidx={k:j for j,k in enumerate(ids)}
  # x points forward in MDX; center the eyes at z=0. Size is normalized by eye to crown.
  sz=top-eye[1];coords=v[ids];point=np.column_stack(((coords[:,2]-eye[2])/sz,coords[:,0]/sz,(coords[:,1]-eye[1])/sz))
  heads[sex+age]=dict(v=point.round(5).tolist(),f=[[mapidx[i] for i in tri] for tri in tris],eye=round(abs(eye[0]/sz),4))
(S/'heads.json').write_text(json.dumps(heads,separators=(',',':')))
print('Composed sculpt topology',[(k,len(v['f'])) for k,v in heads.items()])

