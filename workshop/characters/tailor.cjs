const {Surface}=require('./surface.cjs');
function tailor(m,row,template,material){
 let court=row.group==='court',i=row.index;
 if(court){m.Geosets=m.Geosets.filter(g=>g.MaterialID!==0);if([0,5].includes(i)){let armor=m.Geosets.filter(g=>g.MaterialID===1);if(armor.length>1)m.Geosets=m.Geosets.filter(g=>g!==armor[armor.length-1]);}}
 let s=new Surface(),isDress=court?[0,2,5,8,9,10,11,12,13].includes(i):['crown','vial','herbs','book','crystal','scepter','grain'].includes(row.gear)||[10,17,18].includes(i);
 let bulk=court?(i===3?1.43:1):row.cut==='troll'?1.52:[9,13,19,36,42].includes(i)?1.22:row.cut==='goblin'?.85:1;
 let low=isDress?(court?([0,5].includes(i)?12:34):row.gear==='crown'?8:20):42;
 let skirt=isDress?(court?([0,5].includes(i)?21:22):row.gear==='crown'?30:20):14.5*bulk;
 let bands=[[low,skirt*.85+1,skirt+1,.995],[low+5,skirt*.83+1,skirt,.93],[52,11.5,15.5*bulk,.59],[58,11.0,15.25*bulk,.49],[66,14.5,17*bulk,.32],[75,15.,19*bulk,.13],[80,9,15*bulk,.035]];
 let pt=(b,theta)=>[(b[1]+.3*Math.cos(10*theta))*Math.cos(theta),b[2]*Math.sin(theta),b[0]];
 for(let k=0;k<32;k++)for(let n=1;n<bands.length;n++){
  let a=-Math.PI+k*Math.PI/16,b=a+Math.PI/16,pts=[pt(bands[n-1],a),pt(bands[n-1],b),pt(bands[n],b),pt(bands[n],a)],uv=s.uv.length;s.face(pts,0,0);
  for(let j=0;j<4;j++){let t=(j===0||j===3)?a:b;let z=bands[j<2?n-1:n][3], front=Math.cos((a+b)*.5)>0;
   s.uv[uv+j*2]=front?.5-.47*Math.sin(t):.97-.09*Math.abs(Math.cos(t));s.uv[uv+j*2+1]=z}
 }m.Geosets.push(s.geo(template,material))
}
module.exports=tailor;

