from pathlib import Path
c=Path(__file__).parent
p=c/'models.cjs';s=p.read_text().replace("for(let row of rows){","for(let row of [...rows,...JSON.parse(fs.readFileSync('characters/workers.json'))]){").replace('(court?8:row.group==="scene"?0:2)','(court?8:row.group==="city"?2:0)')
s=s.replace(' animate(m,row);',""" if(row.group==='worker'){
   const {kit}=require('./sculpt.cjs'),tool=new Surface(),{rod,ball,ribbon}=kit(tool);
   const j=row.index-65;
   if([0,6,9,13].includes(j)){for(let k=0;k<4;k++)ball(4,j===9?6:4,[8+(k%2)*4,21+Math.floor(k/2)*4,49],[5.5,4.5,8]);}
   else if([1,5,8,11].includes(j)){rod(3,6,[7,-20,52],[15,-29,60],2.7,2.6);rod(3,4,[10,-23,55],[12,-25,57],3.,3.);}
   else {for(let k=0;k<3;k++)ribbon(4,j===4?6:4,[[9,20,49],[11,22+k*2,54],[13,25+k*2,61]],[1.,2.2,.3])}
   m.Geosets.push(tool.geo(temp,0));
   for(const [idx,b] of m.Bones.entries())if(b.Rotation)for(const key of b.Rotation.Keys)if(key.Frame>20000&&key.Frame<21400)key.Vector=quat([.16,1,.21],(idx===3?-46:idx===4?-24:idx===0?12:5)*(1+.022*(j%6))*(key.Frame<20700?.68:1));
 }
 animate(m,row);""")
p.write_text(s)
p=c/'audit.py';s=p.read_text().replace('==580','==595').replace("108 rigs and 472","123 rigs and 472");p.write_text(s)

