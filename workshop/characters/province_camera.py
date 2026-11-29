def gallery_frame(raw,profile,scale,assets,db,chunks,entries,part,np):
 model=dict(chunks((assets/(raw+'.mdx')).read_bytes()));geo=list(entries(model[b'GEOS']));native=db[profile[0]]['geo'];living=[]
 for index,rec in enumerate(geo):
  if index<len(native):
   g=native[index]
   if g['lod'] or any(k in g['name'].lower() for k in ('skeleton_geo','organ','corpse','burrow_geo')):continue
  elif index!=len(native):continue
  faces=part(rec,b'PVTX','<u2',1).ravel()
  if faces.size<6:continue
  living.append(part(rec,b'VRTX','<f4',3)[np.unique(faces)])
 v=np.vstack(living)*scale;low=v.min(0);high=v.max(0);size=high-low
 return int(np.clip(4.95*max(size[2],size[0]*.70,size[1]*.81),390,2350)),int(np.clip(low[2]+.53*size[2],24,285))

