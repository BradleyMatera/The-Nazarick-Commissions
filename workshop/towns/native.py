from common import *
def buildings(units):
 placements=(stage/'war3map.doo').read_bytes()
 rows=[struct.unpack_from('<4sI7fBBiiI',placements,16+j*50) for j in range(struct.unpack_from('<I',placements,12)[0])]
 props=[r for r in rows if r[0].startswith(b'tB')];assert len(props)>500
 rows=[r for r in rows if not r[0].startswith(b'tB')]
 save('war3map.doo',placements[:12]+i(len(rows))+b''.join(struct.pack('<4sI7fBBiiI',*r) for r in rows)+placements[-8:])
 # The terrain objects are native preplaced scenery units. A custom model is resolved by its exact import path.
 names=list(json.loads((D/'bounds.json').read_text()))
 for j,model in enumerate(names):
  row=('hhou','tH%02d'%j,[]);units[1].append(row)
  for k,t,v in [('unam',3,re.sub(r'(?<!^)([A-Z])',r' \1',model)),('umdl',3,'Townscape\\'+model+'.mdl'),('uabi',3,'Aloc,Avul'),('ucol',1,0.),('upat',3,''),('ubld',1,0.),('uubs',3,''),('usca',1,1.),('ufoo',0,0),('ufma',0,0),('umvs',0,0),('ubdg',0,1),('uaen',0,0),('ushb',3,''),('uine',0,0),('uhos',0,0)]:patchrow(row,k,t,v)
 b=base('war3mapUnits.doo');p=b.index(b'nvil');assert b[p+111:p+115]==b'nvil'
 sample=b[p:p+111];lst=[];scripts=[];build=[]
 for j,(raw,var,x,y,z0,ang,sc,sy,sz,*_) in enumerate(props):
  raw=b'tH'+raw[2:];v=bytearray(sample);v[:4]=raw;struct.pack_into('<7f',v,8,x,y,z0,ang,sc,sy,sz);struct.pack_into('<i',v,107,21000+j);lst.append(v)
  build.append(f"set u=CreateUnit(Player(PLAYER_NEUTRAL_PASSIVE),'{raw.decode()}',{x:.1f},{y:.1f},{math.degrees(ang)%360:.2f})\ncall BlzSetUnitFacingEx(u,{math.degrees(ang)%360:.2f})\ncall SetUnitScale(u,{sc:.3f},{sy:.3f},{sz:.3f})")
  if j%28==27 or j==len(props)-1:
   scripts.append(jf('TownBlock'+str(len(scripts)),'nothing','local unit u\n'+'\n'.join(build)+'\nset u=null'));build=[]
 count=struct.unpack_from('<I',b,12)[0];save('war3mapUnits.doo',b[:12]+i(count+len(lst))+b[16:]+b''.join(lst))
 (D/'block.j').write_text(''.join(scripts));(D/'blockcalls.j').write_text(''.join(f'    call ExecuteFunc("TownBlock{j}")\n' for j in range(len(scripts))))
 (stage/'war3map.w3d').unlink(missing_ok=True)

