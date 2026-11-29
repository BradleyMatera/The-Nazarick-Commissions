from prepare import *
import colorsys
cloth=Image.open(C/'Cloth atlas.png').convert('RGB');citycloth=Image.open(C/'City cloth atlas.png').convert('RGB')
for row in rows:
 raw=row['raw'];j=row['index'];ct=row['group']=='court';g=row['gear']
 ref=cloth if ct or j in (12,17) else citycloth
 if ct:tile=j if j<14 else None
 else:tile={1:4,3:5,9:0,10:1,16:2,20:3,14:6,33:7,18:8,19:9,12:15,17:14}.get(j,
  13 if 47<=j<=60 or j==2 else 12 if row.get('cut') in ('lizard','troll') else 10 if g in ('staff','scepter','crystal') else 15 if g in ('book','herbs','vial') else 11 if g in ('lance','sword','shield') else 14)
 if tile is not None and row.get('cut') not in ('serpent',):
  w,h=ref.size;im=ref.crop((tile%4*w//4+1,tile//4*h//4+1,(tile%4+1)*w//4-1,(tile//4+1)*h//4-1)).resize((256,256))
  if not ct and j not in (1,3,9,10,12,14,16,17,18,19,20,33):
   coat=color[wards[j-1][1]] if j<=60 else ['c4c7c4','635348','8c3c49','a42a39'][j-61]
   from PIL import ImageOps
   tinted=ImageOps.colorize(im.convert('L'),'#151521','#'+coat,whitepoint=202)
   im=Image.blend(im,tinted,.43)
  (art/(raw+'Cloth.blp')).write_bytes(blp(im))
 # A separate emissive palette keeps the spell hues saturated against grass and snow.
 baseh=[.755,.30,.25,.533,.035,.966,.125,.105,.55,.091,.635,.54,.16,.818][j] if ct and j<14 else (j*.1327+.14)%1
 stops=[]
 for v in range(8):
  h=(baseh+[-.05,-.085,.025,0,.045,-.022,.064,.012][v])%1
  rgb=colorsys.hsv_to_rgb(h,[.99,.96,.95,.93,.92,.74,.58,.82][v],[.20,.28,.42,.55,.61,.73,.83,.68][v])
  stops.append(''.join(f'{int(k*255):02x}' for k in rgb))
 paint(raw+'Light',stops)


extra=Image.open(C/'Supporting faces.png').convert('RGB')
tiles={4:0,5:1,6:2,7:3,13:4,15:5,29:6,30:7,31:8,36:9,37:10,38:11,62:12,63:13,61:14,64:15}
for row in rows:
 if row['group']=='court' or row['index'] not in tiles:continue
 j=tiles[row['index']];w,h=extra.size;im=extra.crop((j%4*w//4,j//4*h//4,(j%4+1)*w//4,(j//4+1)*h//4))
 row['face']=16+j
 (art/(row['raw']+'Face.blp')).write_bytes(blp(im.resize((256,256))))
 for disabled in (False,True):
  loc=out/'ReplaceableTextures'/('CommandButtonsDisabled' if disabled else 'CommandButtons');file=loc/(('DIS' if disabled else '')+'BTNCast'+row['raw']+'.blp')
  port=im.resize((64,64));file.write_bytes(blp(port.point(lambda v:int(v*.42)) if disabled else port))
(C/'cast.json').write_text(json.dumps(rows,indent=1),encoding='utf8')
