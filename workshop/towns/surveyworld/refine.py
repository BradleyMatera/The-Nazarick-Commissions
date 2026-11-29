from config import *
def change(file,a,b):
 p=here/file;s=p.read_text();assert s.count(a)==1,(file,a);p.write_text(s.replace(a,b))
change('assets.py','  m.save()','''  m.save()
  if n=='HarvestStrips':
   f=here/'mesh'/(n+'.mdl');f.write_text(f.read_text().replace('Masonry.blp','HarvestEarth.blp'))
 from harvest import material
 material()''')
change('assets.py',".replace(\"'output'\",\"'out'\")",".replace(\"'output'\",\"'out'\").replace(\"decoded.Textures[0].Image!=='Townscape\\\\\\\\Masonry.blp'\",\"!['Townscape\\\\\\\\Masonry.blp','Townscape\\\\\\\\HarvestEarth.blp'].includes(decoded.Textures[0].Image)\")")
change('assets.py','   for x in (-174,174):','''   for x,y in [(-142,112),(136,-96),(162,-93)]:
    D(x,y,0,9,5,16,10,7);D(x,y,16,5,12,23,10,7);D(x,y,14,6,6,4,2,7)
   for x in (-174,174):''')
change('assets.py',"  elif n=='MarchFort':",'''   for j,(x,y) in enumerate([(-235,-12),(236,-20),(-180,162),(190,173)]):
    for dx in (-30,30):
     for dy in (-23,23):D(x+dx,y+dy,-32,7,7,172,2,7)
    B(x,y,134,96,80,10,11);B(x,y,144,74,61,60,0);m.roof(x,y,204,93,77,42,8 if j%2 else 3)
    B(x,y-32,149,13,3,30,2)
   for x in (-160,160):B(x,103,136,22,117,8,11)
  elif n=='MarchFort':''')
change('package.py',' assets+=textures()'," assets+=textures()+['Townscape\\\\\\\\HarvestEarth.blp']")
change('trial.py',"call SetCameraField(CAMERA_FIELD_ROTATION,90.,0.)","call SetCameraField(CAMERA_FIELD_FARZ,15000.,0.)\\ncall SetCameraField(CAMERA_FIELD_ROTATION,90.,0.)")
change('trial.py',"se['gates'][-1][1:]","next(g[1:] for g in se['gates'] if g[0]=='Great Wall of Roble')")
change('trial.py'," view('Parchment'",''' for n in ['E-Asenal','E-Pespel','Re-Robel','Re-Uroval']:
  view(n+' streets',*se['arrivals'][n],2400,309)
 view('Parchment' ''')

