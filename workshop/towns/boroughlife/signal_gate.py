import math,re
from pathlib import Path
def finish_gate(m,gate_x,cap,work):
    # The semaphore and pennon sit on the gate's outer shoulder so units still fit under its lintel.
    x=gate_x+28;y=-15;z=cap+39
    B=m.block;D=m.drum
    D(x,y,0,7,5,z+6,2,8)
    D(x,y,z+5,7,0,12,10,8)
    start=len(m.v)
    B(x+36,y,z-3,77,6,6,11)
    for dx in (16,36,56):B(x+dx,y,z-4,5,8,8,10)
    m.face([(x+52,y-1,z-3),(x+72,y-1,z-3),(x+72,y-1,z-23),(x+62,y-1,z-18),(x+52,y-1,z-23)][:4],9)
    m.face([(x+52,y-1,z-3),(x+62,y-1,z-18),(x+52,y-1,z-23)],9)
    m.save()
    path=work/'mesh'/(m.name+'.mdl');s=path.read_text()
    seqs=['Stand','Stand Work','Stand Ready','Stand Defend','Stand Victory','Stand Channel']
    s=re.sub(r'Sequences 1 \{ Anim "Stand" \{ Interval \{0,1000\}, (.*?)\} \}',lambda a:'Sequences 6 { '+' '.join(f'Anim "{seq}" {{ Interval {{{100+1600*j},{1600+1600*j}}}, '+a[1]+'}' for j,seq in enumerate(seqs))+' }',s,count=1)
    s=re.sub(r'VertexGroup \{[^}]*\}','VertexGroup {'+'0,'*start+'1,'*(len(m.v)-start)+'}',s,count=1)
    s=s.replace('Groups 1 1 { Matrices {0}, }','Groups 2 2 { Matrices {0}, Matrices {1}, }')
    keys=[]
    for k,angle in enumerate((25,75,0,-42,-85,45)):
        for off,delta in ((100,0),(850,12 if k==5 else 0),(1600,0)):
            a=math.radians(-angle-delta)/2;keys.append(f'{k*1600+off}: {{0,{math.sin(a):.6f},0,{math.cos(a):.6f}}},')
    s=s[:s.index('PivotPoints')]+'Bone "Watch signal" { ObjectId 1, Parent 0, GeosetId Multiple, GeosetAnimId None, Rotation 18 { Linear, '+''.join(keys)+' } } '+f'PivotPoints 2 {{ {{0,0,0}}, {{{x},{y},{z}}}, }}'
    path.write_text(s)

