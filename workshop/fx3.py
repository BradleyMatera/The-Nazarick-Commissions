from roster3 import *
from grimoire3 import raws
import colorsys
folder=Path.home()/'.codex/generated_images/01a22091-95fb-7662-911a-461b3a0648ba'
atlas=Image.open(next(folder.glob('exec-1392*.png'))).convert('RGB')
mechs=list(types)
palette={'root':(.33,.65),'heal':(.29,.62),'fieldheal':(.30,.72),'relief':(.12,.90),'ward':(.14,.71),'cleanse':(.53,.56),'echo':(.95,.67),'veil':(.77,.71),'chain':(.58,.83),'siphon':(.98,.8),'bleed':(.97,.82),'swarm':(.22,.73),'field':(.05,.95),'rain':(.56,.75),'copy':(.74,.70),'goblin':(.24,.75)}
def art():
 for idx in range(56):
  k,l=idx%7,idx//7;im=atlas.crop((round(atlas.width*k/7)+2,round(atlas.height*l/8)+2,round(atlas.width*(k+1)/7)-2,round(atlas.height*(l+1)/8)-2)).resize((64,64),Image.Resampling.LANCZOS)
  ImageDraw.Draw(im).rectangle((0,0,63,63),outline='#695842',width=2)
  for disabled in (False,True):
   prefix='DIS' if disabled else '';emit('ReplaceableTextures\\CommandButtons'+('Disabled' if disabled else '')+'\\'+prefix+'BTNArt%02d.blp'%idx,blp(ImageEnhance.Brightness(im).enhance(.34) if disabled else im))
def icon(i):return 'ReplaceableTextures\\CommandButtons\\BTNArt%02d.blp'%i
def update():
 a=parse((out/'war3map.w3a').read_bytes(),True)
 for row in a[1]:
  raw=row[1]
  if raw in abilities:patchrow(row,'aart',3,icon(mechs.index(abilities[raw]['mech'])))
  elif raw in raws:patchrow(row,'aart',3,icon([18,16,4,6,26,33,23,20,30,19,21,5][raws.index(raw)]))
 emit('war3map.w3a',pack(a,True))
def models():
 mdroot=root/'court/fxmesh';mdroot.mkdir(exist_ok=True,parents=True)
 vec=lambda seq:'{'+','.join(f'{v:.3f}' for v in seq)+'}'
 for idx,me in enumerate(mechs):
  rng=random.Random(714+idx);vs=[];uv=[];faces=[];h,s=palette.get(me,(.06+(idx*.113)%1,.58))
  tex=Image.new('RGB',(32,32))
  for y in range(32):
   for x in range(32):
    lum=(.24+.75*math.sin(math.pi*(x+.5)/32)**.5)*(.6+.4*math.sin(math.pi*(y+.5)/32));tex.putpixel((x,y),tuple(round(255*v) for v in colorsys.hsv_to_rgb(h%1,s,lum)))
  name='V%02d'%idx;emit('CourtFX\\'+name+'.blp',blp(tex))
  def ribbon(a,b,w):
   t=math.atan2(b[1]-a[1],b[0]-a[0])+math.pi/2;dx,dy=w*math.cos(t),w*math.sin(t);off=len(vs)
   vs.extend([(a[0]-dx,a[1]-dy,a[2]),(a[0]+dx,a[1]+dy,a[2]),(b[0]+dx*.25,b[1]+dy*.25,b[2]),(b[0]-dx*.25,b[1]-dy*.25,b[2])]);uv.extend([(0,0),(1,0),(1,1),(0,1)]);faces.extend([(off,off+1,off+2),(off,off+2,off+3)])
  for k in range(5+idx%6):
   a=k*2*math.pi/(5+idx%6);ca,sa=math.cos(a),math.sin(a)
   if me in ('ward','cover','brace','echo','heal','renew','cleanse','fieldheal','camp','relief'):
    # Bent ribbons rise in an arch around the recipient.
    for j in range(8):
     def pos(t):return ((56-25*t)*math.cos(a+.85*t),(56-25*t)*math.sin(a+.85*t),3+118*t)
     ribbon(pos(j/8),pos((j+1)/8),4.2)
   elif me in ('dart','double','line','execute','push','slam','bleed'):
    for j in range(6):
     def pos(t):return ((40+80*t)*math.cos(a+t*.7),(40+80*t)*math.sin(a+t*.7),90-71*t)
     ribbon(pos(j/6),pos((j+1)/6),5.7)
   elif me in ('root','field','bones','swarm','rain','chain','pull','mantra'):
    start=(ca*85,sa*85,2)
    for j in range(4):
     end=(start[0]+rng.uniform(-24,24),start[1]+rng.uniform(-24,24),start[2]+rng.uniform(14,36));ribbon(start,end,6-j);start=end
   else:ribbon((ca*13,sa*13,12),(ca*75,sa*75,40+rng.random()*62),4)
  ext='MinimumExtent {-160,-160,-5}, MaximumExtent {160,160,160}, BoundsRadius 245,'
  an=lambda n,a,b:'Anim "'+n+'" { Interval {'+str(a)+','+str(b)+'}, NonLooping, '+ext+' }'
  md='Version { FormatVersion 800, } Model "'+name+'" { BlendTime 15, '+ext+' } Sequences 3 {'+an('Birth',0,450)+an('Stand',460,780)+an('Death',800,1450)+'} Textures 1 { Bitmap { Image "CourtFX\\'+name+'.blp", } } Materials 1 { Material { Layer { FilterMode Additive, Unshaded, TwoSided, static TextureID 0, } } }'
  md+=f' Geoset {{ Vertices {len(vs)} {{ '+''.join(vec(v)+',' for v in vs)+f'}} Normals {len(vs)} {{ '+'{0,0,1},'*len(vs)+f'}} TVertices {len(vs)} {{ '+''.join(vec(v)+',' for v in uv)+'} VertexGroup {'+'0,'*len(vs)+'} Faces 1 '+str(len(faces)*3)+' { Triangles { {'+','.join(str(n) for f in faces for n in f)+',} } } Groups 1 1 { Matrices {0}, } '+ext+' MaterialID 0, SelectionGroup 0, }'
  md+=' Bone "Burst" { ObjectId 0, GeosetId Multiple, GeosetAnimId None, Scaling 7 { Linear, 0:{.1,.1,.1}, 240:{1.2,1.2,1.2}, 450:{1,1,1}, 460:{1,1,1}, 780:{1,1,1}, 800:{1,1,1}, 1450:{.01,.01,.01}, } Rotation 5 { Linear, 0:{0,0,0,1}, 450:{0,0,.3,.954}, 780:{0,0,.45,.893}, 800:{0,0,.45,.893}, 1450:{0,0,.70,.714}, } } PivotPoints 1 {{0,0,0},}'
  (mdroot/(name+'.mdl')).write_text(re.sub(r'(?<=[{,])\.(?=\d)','0.',md))
 js=Path('convert.cjs').read_text().replace('"models"','"court/fxmesh"').replace('"mod/Nazarick"','"court/work/CourtFX"');Path('convertfx.cjs').write_text(js);subprocess.run(['node','convertfx.cjs'],check=True)
def apply(s):
 s=s.replace('function CourtAct takes',jf('CourtVfx','integer i','\n'.join(('if' if i==0 else 'elseif')+f' i=={i+1} then\n    return '+q('CourtFX\\V%02d.mdx'%i) for i in range(len(mechs)))+'\nendif\nreturn ""','string')+'function CourtAct takes')
 a=s.index('function CourtAct takes');b=s.index('endfunction',a)
 return s[:a]+s[a:b].replace('call NzFx(fx,x,y,1.)','call NzFx(CourtVfx(mech),x,y,1.05)\n    call NzFx(fx,x,y,1.)')+s[b:]
if __name__=='__main__':art();models()


