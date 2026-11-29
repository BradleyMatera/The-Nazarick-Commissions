from pathlib import Path
import sys,struct,subprocess
sys.path.insert(0,'localpy')
from PIL import Image,ImageOps
out=Path('mod')
assets=Path.home()/'.codex/generated_images/01a22091-95fb-7662-911a-461b3a0648ba'
src=Image.open(assets/'exec-2bca1412-6ee7-4f9d-b551-7ceb7827bced.png').convert('RGB')
img=ImageOps.fit(src,(1280,720)); img.resize((1024,512),Image.Resampling.LANCZOS).save(out/'Nazarick/Kingdom.tga')
small=ImageOps.fit(img,(256,256),centering=(.25,.5));small.save(out/'war3mapPreview.tga')
(out/'war3mapImported').mkdir(exist_ok=True);small.save(out/'war3mapImported/war3mapPreview.tga')
model=r'''Version { FormatVersion 800, }
Model "Before the Conquest" { BlendTime 0, MinimumExtent { -5,-400,-230 }, MaximumExtent { 5,400,230 }, BoundsRadius 500, }
Sequences 1 { Anim "Stand" { Interval { 0,2000 }, MinimumExtent { -5,-400,-230 }, MaximumExtent { 5,400,230 }, BoundsRadius 500, } }
Textures 1 { Bitmap { Image "Nazarick\Kingdom.tga", } }
Materials 1 { Material { Layer { FilterMode None, Unshaded, Unfogged, TwoSided, static TextureID 0, } } }
Geoset {
Vertices 4 { { 0,-285,-160 }, { 0,285,-160 }, { 0,285,160 }, { 0,-285,160 }, }
Normals 4 { { 1,0,0 }, { 1,0,0 }, { 1,0,0 }, { 1,0,0 }, }
TVertices 4 { { 0,1 }, { 1,1 }, { 1,0 }, { 0,0 }, }
VertexGroup { 0,0,0,0, }
Faces 1 6 { Triangles { { 0,1,2,0,2,3 }, } }
Groups 1 1 { Matrices { 0 }, }
MinimumExtent { -5,-400,-230 }, MaximumExtent { 5,400,230 }, BoundsRadius 500, MaterialID 0, SelectionGroup 0, }
Bone "Canvas" { ObjectId 0, GeosetId 0, GeosetAnimId None, }
PivotPoints 1 { { 0,0,0 }, }
Camera "Camera01" { Position { 480,0,0 }, FieldOfView 0.9, FarClip 2000, NearClip 5, Target { Position { 0,0,0 }, } }'''
Path('models/Kingdom.mdl').write_text(model)
info=bytearray((out/'war3map.w3i').read_bytes());o=info.index(b'TRIGSTR_018\0')+12+56+5
assert info[o+4]==0
info[o:o+5]=struct.pack('<i',-1)+b'Nazarick\\Kingdom.mdx\0';(out/'war3map.w3i').write_bytes(info)

