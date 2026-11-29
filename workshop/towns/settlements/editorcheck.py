from plan import *
import re
def sources():
 template=re.compile(r"""set u=CreateUnit\(Player\(PLAYER_NEUTRAL_PASSIVE\),'((?:tH|vS)\d{2})',([-\d.]+),([-\d.]+),([-\d.]+)\)\s+call BlzSetUnitFacingEx\(u,[-\d.]+\)\s+call SetUnitScale\(u,([\d.]+),([\d.]+),([\d.]+)\)""")
 def rows(s):
  return [(m[1],*(float(v) for v in m.groups()[1:])) for m in template.finditer(s)]
 orig=(inputs/'war3map.j').read_text(encoding='utf8')
 src=(out/'war3map.j').read_text(encoding='utf8')
 old=rows(orig[orig.index('function TownBlock0 takes'):orig.index('function NzSay ')])
 new=rows(src[src.index('function TownBlock0 takes'):src.index('function NzSay ')])
 added=rows(src[src.index('function StreetDetail0 takes'):src.index('function TownBlock0 takes')])
 baseline=(inputs/'war3mapUnits.doo').read_bytes();target=(out/'war3mapUnits.doo').read_bytes()
 assert len(old)==len(new)==689 and len(target)-len(baseline)==len(added)*111
 allowed=bytearray(len(baseline));allowed[12:16]=b'\1'*4
 for prev,node in zip(old,new):
  if prev==node:continue
  raw,x,y,angle,*scale=node
  offsets=[m.start() for m in re.finditer(prev[0].encode(),baseline) if m.start()+111<=len(baseline) and math.dist(struct.unpack_from('<ff',baseline,m.start()+8),prev[1:3])<.12]
  assert len(offsets)==1,prev
  p=offsets[0];assert target[p:p+4]==raw.encode() and math.dist(struct.unpack_from('<ff',target,p+8),(x,y))<.12
  old_sc=struct.unpack_from('<3f',baseline,p+24);new_sc=struct.unpack_from('<3f',target,p+24)
  assert all(abs(a/aa-b/bb)<.002 for a,aa,b,bb in zip(new_sc,old_sc,scale,prev[4:])),(node,old_sc,new_sc)
  for a,b in [(0,4),(8,16),(24,36)]:allowed[p+a:p+b]=b'\1'*(b-a)
 delta=np.frombuffer(baseline,np.uint8)!=np.frombuffer(target[:len(baseline)],np.uint8)
 assert not np.any(delta&(np.frombuffer(allowed,np.uint8)==0))
 for j,(raw,x,y,angle,*scale) in enumerate(added):
  p=len(baseline)+111*j
  assert target[p:p+4]==raw.encode() and math.dist(struct.unpack_from('<ff',target,p+8),(x,y))<.12
  assert abs(struct.unpack_from('<f',target,p+20)[0]-math.radians(angle))<.001 and math.dist(struct.unpack_from('<3f',target,p+24),scale)<.001
 print('Editor/scripting agreement:',len(added),'new placements;',sum(a!=b for a,b in zip(old,new)),'refitted or moved. Verified every other pre-existing placement byte.')
if __name__=='__main__':sources()
