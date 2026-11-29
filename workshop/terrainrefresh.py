from pathlib import Path
p=Path('land3.py');s=p.read_text(encoding='utf-8-sig')
a=s.index('roads=dist(');b=s.index('rim=dist',a)
s=s[:a]+'''from scipy.ndimage import gaussian_filter, map_coordinates
def grain(scale):
 m=max(4,round(n/scale));g=rng.normal(size=(m,m));a=map_coordinates(g,[Y*(m-1)/(n-1),X*(m-1)/(n-1)],order=3)
 return (a-a.mean())/a.std()
no=.72*grain(22)+.39*grain(8)+.18*grain(3)+.21*grain(58)
roads=dist(roadpaths)
'''+s[b:]
s=s.replace('tile=np.where(roads<360,1,tile);tile=np.where(roads<240,0,tile)','tile=np.where(roads<185,1,tile);tile=np.where(roads<100,0,tile)').replace('rgb[(roads<245)&~water]=[192,164,107]','rgb[(roads<120)&~water]=[178,156,107]').replace('~np','~np')
s=s.replace('urban=(d<size)','urban=(d<size*(1+.06*no))').replace('rgb=pal[tile]*(1+shade[:,:,None])+no[:,:,None]*3','rgb=pal[tile]*(1+shade[:,:,None])+no[:,:,None]*5')
p.write_text(s)
p=Path('regions3.py');s=p.read_text(encoding='utf-8-sig').replace('[(-1500,21800),(-7600,24000),(-12800,22700)]','[(5000,24000),(2000,24800),(-2900,24700),(-7600,24000),(-12800,22700)]');p.write_text(s)

