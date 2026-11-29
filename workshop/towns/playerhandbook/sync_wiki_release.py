from release_paths import *
from zipfile import ZipFile,ZIP_DEFLATED,ZIP_STORED
candidate=work/'cast-guide.html'
old=work/'prior-wiki.sha'
assert digest(guide)==digest(site/'guide/index.html')
films=work/'officer-film/guide-media'
movies=sorted(films.glob('officer-*.mp4'))
posters=sorted(films.glob('officer-*.jpg'))
comparisons=sorted(films.glob('*-comparison.jpg'))
assert len(comparisons)==2 and len(posters)==44 and len(movies)==44 and (films/'chapters.json').is_file()
for f in movies+posters+comparisons:
 for directory in (guide.parent/'officer-films',site/'guide/officer-films'):
  directory.mkdir(exist_ok=True)
  target=directory/f.name
  pending=target.with_suffix('.pending');shutil.copyfile(f,pending);os.replace(pending,target)
tmp=guide.with_suffix('.html.pending');shutil.copyfile(candidate,tmp);os.replace(tmp,guide)
shutil.copyfile(guide,site/'guide/index.html')
shutil.copyfile(work/'wiki_builder.py',repo/'workshop/towns/playerhandbook/wiki_builder.py')
with ZipFile(dist/'Field-Guide-and-Atlases.zip','w',ZIP_DEFLATED,compresslevel=5) as z:
 for p in sorted(guide.parent.iterdir()):
  if p.suffix.lower() in ('.jpg','.html'):z.write(p,p.name)
 for f in movies+posters+comparisons:z.write(f,'officer-films/'+f.name,compress_type=ZIP_STORED)
with ZipFile(dist/'Field-Guide-and-Atlases.zip') as z:assert z.read(guide.name)==guide.read_bytes()
