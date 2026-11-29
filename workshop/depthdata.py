from courtlib import *
from copy import deepcopy
depth=root/'depths';work=depth/'work';work.mkdir(parents=True,exist_ok=True)
previous=src.with_name('Overlord - The New World.w3x')
assert hashlib.sha256(previous.read_bytes()).hexdigest()=='59f204a6e0040e87609b701d39d44213a182357afd5c29bb7ba0fde882ca6f42'
def write(n,b):
 p=work/n;p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(b);return p
def read(n):
 return (out/n if (out/n).exists() else base/n).read_bytes()
rooms=['Catacomb Galleries','Subterranean Lake','Frozen Prison','Forest Amphitheater','Blazing Temple','Royal Apartments','Hall of the Throne','Sealed Treasury']
stations=['Ossuary lectern','Pearl cistern','Rime obelisk','Laurel arch','Cinder furnace','Household desk','Audience throne','Reliquary vault']
cx=lambda j:-25088+j*7168
cy=30272
spells=[('Obsidian Sword','foe',7,'Three hovering blades strike one target for 2,900 damage each at staggered intervals.'),('Icefall','point',12,'Freeze foes within 480 for three seconds. A falling ice shard hits them for 7,400 after 1.5 seconds.'),('Spiral of Cinders','point',10,'A rotating helix strikes six points around the target for 3,200 damage per impact.'),('Violet Storm Lance','point',7,'Fire a piercing column 1,800 range long. Each of three strikes deals 4,200 damage.'),('Ossuary Bind','point',14,'Snare enemies within 460 for four seconds and summon six skeletal guards for 24 seconds.'),('Chalice of Respite','point',12,'Restore 3,200 life to allies in a 650 radius on each of three pulses.'),('Chains of Judgment','foe',15,'Hold one enemy for four seconds, then deliver 9,000 damage to it.'),('Processional Gate','point',16,'Move Ainz and nearby allies to open ground within 4,800 range and shield arrivals for 6,000 damage.')]
raws=[f'Dp0{j}' for j in range(8)]
def lookup(name,values,rett):
 return jf(name,'integer i','\n'.join(('if' if j==0 else 'elseif')+f' i=={j} then\n    return {v}' for j,v in enumerate(values))+'\nendif\nreturn '+('""' if rett=='string' else '0'),rett)


