const {kit}=require('./sculpt.cjs'),{Surface,add}=require('./surface.cjs');
function regalia(row){
 let s=new Surface(),{rod,ball,ring,ribbon,blade}=kit(s),j=row.index;
 function chain(b,c,points,widths){for(let k=1;k<points.length;k++)rod(b,c,points[k-1],points[k],widths[k-1],widths[k],8)}
 function plume(b,c,a,tip,width){let m=a.map((v,k)=>v*.46+tip[k]*.54);let e=[0,width,.18*width];let l=add(m,e),r=add(m,e.map(x=>-x));s.face([a,l,tip],b,c);s.face([a,tip,r],b,c);rod(b,c,a,tip,1.15,.14)}
 function braid(b,c,p,d,n){for(let k=0;k<n;k++)ball(b,k===n-1?5:c,[p[0]-k*.68,p[1]+d*Math.sin(k*1.5)*1.6,p[2]-k*3.4],[3.7-k*.1,3.6-k*.09,3.6])}
 function lace(b,z,rx,ry,n,col){for(let k=0;k<n;k++){let a=k*2*Math.PI/n,aa=(k+1)*2*Math.PI/n,am=(a+aa)/2;s.face([[rx*Math.cos(a),ry*Math.sin(a),z],[rx*Math.cos(aa),ry*Math.sin(aa),z],[rx*1.03*Math.cos(am),ry*1.03*Math.sin(am),z-3.4]],b,col)}}
 function bow(b,p,size){for(let d of [-1,1]){s.face([p,add(p,[0,d*size,4]),add(p,[1,d*(size+1),-3.5])],b,4);ribbon(b,4,[p,add(p,[-2,d*3,-7]),add(p,[-4,d*6,-15])],[1.6,2.5,.9])}ball(b,5,p,[1.8,2,2])}
 const arms=d=>d<0?3:4;
 if(j===0){
  for(let d of [-1,1]){chain(5,6,[[0,d*9,113],[-5,d*18,110],[-11,d*22,112],[-14,d*23,120]],[3.7,3,1.7,.1]);
   for(let k=0;k<10;k++)plume(0,k%3?0:2,[-7,d*(10+k*1.45),57+k*1.3],[-23-k*2.0,d*(21+k*3.0),25+k*4.8],4.6);
   ribbon(0,5,[[10,d*13,79],[14,d*5,72],[10,d*9,57],[13,d*5,44]],[.95,1.3,1.05,.5]);}
  ball(0,5,[13,0,73],[2.2,3,3.3]);
 }else if(j===1||j===2){for(let d of [-1,1]){rod(5,1,[1,d*9,95],[-6,d*22,101],4,.16);plume(0,5,[9,d*15,78],[15,d*6,62],2.4)}
  if(j===1){chain(3,4,[[10,-22,55],[22,-29,54],[35,-32,42],[43,-27,28],[38,-17,19]],[1.8,1.55,1.3,.8,.1]);for(let k=0;k<4;k++)ball(0,5,[12,1,72-k*4],[1,1.2,1.2])}
  else{lace(0,35,15,20,16,5);for(let d of [-1,1])rod(3,4,[12,-25,76],[16,-25+d*9,105],3,.4)}
 }else if(j===3){for(let d of [-1,1]){for(let k=0;k<4;k++){let p=[-5+k*2,d*(24-k),67+k*5];plume(arms(d),k%2?6:4,p,add(p,[-14,d*(12+k),17+k*3]),5)}
  chain(5,4,[[13,d*10,99],[23,d*14,92],[29,d*9,96]],[4.2,2.6,.24]);rod(5,6,[-3,d*8,111],[-14,d*18,132],2.1,.35)}
 }else if(j===4){for(let k=-4;k<=4;k++){let y=k*2.25;ribbon(0,5,[[11,y*1.22,76],[11.6,y,64],[10,y,52]],[.22,.25,.16])}bow(0,[13,0,78],4.7);for(let k=0;k<8;k++)ball(0,7,[-11-k*4.4,Math.sin(k*.63)*4,49-k*1.9],[3.5-k*.28,3.5-k*.28,3.5-k*.28]);
 }else if(j===5){lace(0,19,17,24,24,6);lace(0,27,16,22,24,0);lace(5,112,11,14,16,6);bow(5,[-6,10,112],9);for(let n=0;n<6;n++)ball(5,2,[-11-n*.1,9+Math.sin(n)*2.3,108-n*4],[5.7-n*.4,5.7-n*.4,5])
 }else if(j===6){for(let d of [-1,1]){plume(0,0,[11,d*13,79],[13,d*2,60],3);plume(5,2,[10,d*6,92],[8,d*2,84],2.8)}bow(0,[13,0,80],4)
 }else if(j===7){ring(5,0,[[4,0,107,17,16],[4,0,109,17.5,16]]);for(let d of [-1,1]){rod(0,5,[9,d*16,77],[11,d*5,68],1.4,1.1);ball(0,5,[13,d*5,72],[1.1,1.3,1.4])}}
 if(j>=8&&j<=13){lace(0,35,16,22,22,6);for(let d of [-1,1]){ribbon(0,6,[[8,d*12,79],[13,d*7,71],[11,d*6,59]],[1.9,1.9,1.2]);ball(arms(d),6,[9,d*22,55],[4.9,4.9,3.2])}bow(0,[-12,0,55],8);
  if(j===8){ring(5,4,[[2,0,85,6.5,7],[2,0,89,7,7.4]]);ball(5,5,[9,0,87],[2.5,2.7,2.9]);ball(5,2,[-10,0,107],[7,6,7])}
  if(j===9){for(let d of [-1,1])braid(5,2,[-6,d*11,103],d,9);ring(5,3,[[-2,0,109,16,18],[-3,0,112,15,17],[-5,0,120,7,8]]);}
  if(j===10){for(let i=-3;i<=3;i++)plume(5,2,[-7,i*2.3,110],[-19,i*2.1,61+Math.abs(i)*3],2.8);bow(5,[-10,0,109],5)}
  if(j===11){s.face([[14,1,105],[14,9,105],[13,8,97],[14,2,97]],5,0);for(let k=0;k<3;k++){ball(0,4,[12,2+k*3,65],[2,1.8,4]);rod(3,7,[16,-25,54+k*1.4],[50,-25,54+k*1.4],1,.7)}}
  if(j===12){for(let d of [-1,1])for(let k=0;k<8;k++){let a=k*1.5;ball(5,2,[-4+3*Math.cos(a),d*(12+2*Math.sin(a)),108-k*4.4],[4.7-k*.22,4.7-k*.22,4.1])}}
  if(j===13){for(let d of [-1,1]){chain(5,2,[[-2,d*7,111],[-3,d*12,122],[3,d*16,127]],[2.4,1.3,.15]);for(let k=0;k<3;k++)chain(0,0,[[-5,d*12,57+k*6],[-14,d*(24+k*3),54+k*8],[-7,d*(32+k*3),42+k*7]],[2.4,1.6,.32])}}
 }
 if(j>13){
  if([14,15,19,20,21,22,24,25,26,27,28,29,30,38,39,40].includes(j)){
   if([27,28,29,30].includes(j)){for(let k=0;k<8;k++)plume(0,j===29?6:4,[-10,0,53+k*4],[-21,0,58+k*4],2.6);for(let d of [-1,1])rod(5,6,[12,d*7,93],[19,d*8,87],1.7,.2)}
   else if([24,25,26].includes(j)){for(let d of [-1,1])for(let k=0;k<4;k++){let z=j===26?50:55;rod(5,j===26?5:6,[23+k,d*7,z+k*2],[30+k,d*(12+k*2),z+k*1.7],.6,.11)}}
   else{for(let k=0;k<7;k++){let a=k*2.4,x=Math.cos(a)*12,y=Math.sin(a)*13;plume(0,k%2?5:4,[x,y,48+k*2],[x-5,y*1.24,57+k*2],2)}}
  }else if([17,31,33,34,43].includes(j)){braid(5,2,[-8,8,103],1,j===33?5:8);bow(0,[11,0,76],5);ribbon(0,4,[[12,0,58],[14,0,44],[16,2,28]],[3.6,4.4,3.7])}
  else{for(let d of [-1,1]){plume(0,4,[8,d*14,78],[14,d*4,66],3.3);ball(0,5,[12,d*4,70],[1,1.3,1.3]);}if(j===35)for(let k=0;k<5;k++)plume(5,2,[9,k*2-4,92],[5,k*2-5,67+Math.abs(k-2)*3],1.8)}
 }
 if(j===0){let h=[12,-26,99];for(let side of [-1,1]){let e=[18+side*6,-26+side*18,103],tail=[10,-26+side*9,92];s.face([h,e,add(e,[3,side*4,9]),tail],3,7);rod(3,5,h,e,1.4,.6)}}
 if(j===3){for(let d of [-1,1]){let upper=arms(d),lower=d<0?10:11;
  chain(lower,3,[[-8,d*20,67],[-12,d*37,47],[5,d*49,39]],[5,4.3,3]);
  blade(lower,6,[5,d*49,39],[24,d*76,62],3.1);
  blade(upper,7,[11,d*38,55],[17,d*65,99],4);
  for(let k=0;k<3;k++){let p=[1,d*10,16+k*8];plume(d<0?1:2,4,p,add(p,[-5,d*6,12]),3.8)}
 }}
 if(j===5){let p=[8,-27,58];chain(3,4,[p,add(p,[3,-5,27]),add(p,[7,-8,60]),add(p,[11,-11,91])],[2.,6.1,4.3,.15]);}
 return s
}
module.exports={regalia};

