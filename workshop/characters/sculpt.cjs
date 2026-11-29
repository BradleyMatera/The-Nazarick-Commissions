const {Surface,add,mul,sub,norm,cross}=require('./surface.cjs');
const tau=2*Math.PI;
function kit(s){
 function ring(b,c,rings,n=16,pleats=0) {
  const at=([cx,cy,z,rx,ry],k)=>{let a=k*tau/n,scale=1+pleats*(k%2?1:-1);return [cx+rx*scale*Math.cos(a),cy+ry*scale*Math.sin(a),z]};
  for(let k=0;k<n;k++)for(let j=1;j<rings.length;j++)s.face([at(rings[j-1],k),at(rings[j-1],k+1),at(rings[j],k+1),at(rings[j],k)],b,c)
 }
 const rod=(b,c,a,z,r,t,n=8)=>s.rod(a,z,r,t,b,c,n),ball=(b,c,p,z)=>s.orb(p,z,b,c);
 function ribbon(b,c,points,widths,dir=[0,1,0]){for(let j=1;j<points.length;j++)s.face([add(points[j-1],mul(dir,-widths[j-1])),add(points[j-1],mul(dir,widths[j-1])),add(points[j],mul(dir,widths[j])),add(points[j],mul(dir,-widths[j]))],b,c)}
 function blade(b,c,grip,tip,w=4){let d=norm(sub(tip,grip)),side=norm(cross(d,[1,0,0]));if(Math.hypot(...side)<.1)side=[0,1,0];
  let base=add(grip,mul(d,7)),mid=add(tip,mul(d,-12)),cent=add(mid,[1.8,0,0]);rod(b,0,add(grip,mul(d,-8)),base,1.6,1.8);rod(b,5,add(base,mul(side,-w*1.8)),add(base,mul(side,w*1.8)),1.7,1.1);
  for(let sg of [-1,1])s.face([base,add(base,mul(side,sg*w*.76)),add(mid,mul(side,sg*w)),tip,cent],b,c)}
 return {ring,rod,ball,ribbon,blade}
}
function city(row){
 const s=new Surface(),{ring,rod,ball,ribbon,blade}=kit(s),{index:i,gear,cut}=row;
 const gob=cut==='goblin',troll=cut==='troll',lizard=cut==='lizard',serpent=cut==='serpent';
 const bulky=troll?1.52:[9,13,19,36,42].includes(i)?1.22:gob?.85:1, small=gob?.79:[5,14,18,29,30].includes(i)?.90:1;
 const robe=['vial','herbs','crystal','scepter','crown','book','seal','grain'].includes(gear), knight=['sword','lance','hammer','mace','greatsword','shield'].includes(gear);
 if(serpent){let prev=[-52,12,7];for(let k=0;k<=16;k++){let t=k/16,a=t*tau*1.12,pt=[-21+29*Math.cos(a)+20*t,17*Math.sin(a),6+62*t*t];rod(0,k%4?3:5,prev,pt,1+k*.65,2+k*.58);prev=pt}ball(5,3,[20,0,76],[18,15,11]);for(let d of [-1,1]){ball(5,5,[29,d*11,80],[3,3,2]);rod(5,6,[32,d*7,74],[34,d*7,62],2,.1);rod(5,4,[12,d*8,82],[4,d*17,99],3,.4)}return s}
 // Articulated boots, separate thighs and shaped breastplate; garment layers are built around the joints.
 for(let d of [-1,1]){let leg=d<0?1:2;rod(leg,4,[0,d*8,51],[2,d*9,28],7*bulky,5*bulky);ring(leg,0,[[1,d*9,4,6.5,5],[1,d*9,20,6,5.5],[2,d*9,31,5.5,5.8]]);ball(leg,0,[5,d*9,5],[10,6,4.8]);rod(leg,5,[2,d*9,23],[2,d*9,26],6.1,6.2);}
 ring(0,3,[[0,0,40,11,14*bulky],[0,0,49,10,13*bulky],[0,0,58,9,11*bulky],[0,0,74,12.6,18*bulky],[0,0,80,9.5,15*bulky],[0,0,83,6.2,7]]);
 ring(0,4,[[0,0,54,10,12.5*bulky],[0,0,59,10,12.5*bulky]]);ball(0,5,[10,0,57],[2.4,4.4,2.7]);
 if(robe||[10,17,18].includes(i)){let rad=gear==='crown'?30:20,low=gear==='crown'||gear==='crystal'?8:20;
  ring(0,3,[[0,0,low,rad*.73,rad],[0,0,low+8,rad*.72,rad*.96],[0,0,53,10,13*bulky]],20,.055);
  ring(0,5,[[0,0,low+3,rad*.75,rad*1.02],[0,0,low+5,rad*.74,rad*1.01]],20,.055);
  ribbon(0,4,[[11,0,76],[10,0,59],[rad*.75,0,low+4]],[4.5,3,6]);
 }
 if(knight||troll){for(let k=0;k<3;k++)ring(0,k===1?4:7,[[1,0,61+k*5,11.5+k*.6,(14+k)*bulky],[1,0,65+k*5,12+k*.65,(15+k)*bulky]]);
  for(let d of [-1,1]){let arm=d<0?3:4;ball(arm,7,[0,d*17*bulky,77],[9,9,7]);rod(arm,5,[0,d*16*bulky,74],[1,d*19*bulky,71],7.5,7)}
 }
 for(let d of [-1,1]){let arm=d<0?3:4,y=d*18*bulky;rod(arm,3,[0,y,77],[2,y+d*4,63],6.8,4.1);rod(arm,knight?7:4,[2,y+d*4,63],[9,y+d*5,52],4.8,3.4);ball(arm,1,[9,y+d*5,51],[4.3,3.6,4.6]);}
 const hz=98,hair=cut==='hood'?3:2;
 ball(5,1,[2,0,hz],[11.3,11.6,14.3]);ring(0,6,[[0,0,79,8,8.7],[0,0,85,7.3,7.5]]);
 for(let d of [-1,1]){ball(5,1,[1,d*11.4,98],[2.5,2.5,4]);if(gob||lizard||cut==='elf'){rod(5,1,[0,d*10,99],[-6,d*(gob?24:20),105],4.5,.15)}}
 if(row.face===undefined||row.face===null){for(let d of [-1,1]){ball(5,6,[12,d*4.9,100],[1.65,3.8,1.65]);ball(5,0,[13.3,d*4.7,100],[.9,1.6,1.6]);rod(5,2,[12,d*2.1,102],[10.8,d*8.5,103.1],1.1,.5)}ball(5,1,[13.2,0,96],[2.6,2.2,3.8]);rod(5,0,[11.6,-3.7,91.4],[11.6,3,91.4],.65,.43)}
 if(gob||lizard||troll){ball(5,1,[10,0,92],[9,9,6]);for(let d of [-1,1])rod(5,6,[14,d*7,89],[16,d*8,96],2.2,.16);
  if(lizard){let a=[-7,0,45];for(let k=0;k<7;k++){let b=[-15-k*6,Math.sin(k*.6)*6,38-k*3];rod(0,1,a,b,7-k,6.5-k);a=b}for(let k=0;k<5;k++)rod(0,4,[-11,0,53+k*6],[-20,0,56+k*6],3.8,.2)}
 }else{
 if(cut!=='bald')ball(5,hair,[-2.2,0,104],[10.9,12.3,10.2]);let length={braid:16,bun:11,bob:16,elf:28,mane:41,loose:24,veil:39,hood:27,beard:12,crop:7}[cut]||10;
 // Overlapping tapered hair locks along the back; the brow stays visible.
 for(let k=0;k<(cut==="bald"?0:11);k++){let a=(50+k*26)*Math.PI/180, x=Math.cos(a)*10,y=Math.sin(a)*11.5;rod(5,hair,[x,y,105],[x-3.2,y*1.09,102-length+Math.abs(k-5)*.75],3.7,.45)}
 if(cut==='bun')ball(5,2,[-12,0,104],[7.5,7,7.8]);if(cut==='braid')for(let j=0;j<7;j++)ball(5,j===6?5:2,[-12-j*.6,(j%2)*2,99-j*4],[4.3-j*.27,4.4-j*.27,4.4]);
 if(cut==='beard')rod(5,2,[10,0,92],[7,0,76],7,.85);
 if(cut==='hood'){ring(5,3,[[-2,0,86,11,15],[-4,0,98,13,15],[-3,0,111,11,12],[-5,0,117,1,1]],16);}
 }
 // Cloaks are modeled front and back, with fold highlights, collar and fastening.
 if(robe||[1,9,10,17,18,29,30,33,43,44].includes(i)){for(let k=0;k<10;k++){let a=Math.PI*.30+k*Math.PI*.14,aa=a+Math.PI*.14,pt=(t,z,l)=>[Math.cos(t)*(l?21:10)-(l?7:2),Math.sin(t)*(l?25:18)*bulky,z+(l?3*Math.cos(t*8):0)];s.face([pt(a,78,0),pt(aa,78,0),pt(aa,17,1),pt(a,17,1)],0,i===18?3:4)}ball(0,5,[10,-5,79],[2.8,3.4,3.1])}
 if(i===9){for(let d of [-1,1]){for(let k=0;k<3;k++){let a=d<0?3:4;ball(a,7,[0,d*(19+k*1.8),80-k*2.2],[9-k,6,3]);}ribbon(0,5,[[9,d*12,75],[13,d*4,68],[10,d*8,58]],[.8,1,.45])}}
 if(i===10){rod(0,0,[-4,12,53],[-13,29,16],2.8,2.1);rod(0,5,[-4,12,53],[-3,11,57],3.3,3.1);}
 if(i===17){for(let k=0;k<5;k++){let a=k*1.256;ball(0,5,[14,6+2.2*Math.cos(a),76+2.2*Math.sin(a)],[1.5,1.7,1.6])}blade(3,0,[9,-23,51],[38,-47,120],5.2);}
 if(i===18){for(let d of [-1,1]){ribbon(5,3,[[8,d*5,113],[11,d*12,106],[9,d*14,96],[4,d*13,84]],[2.8,2.7,2.5,2.4],[1,0,0]);}}
 if(i===19){let h=[15,-25,83];for(let d of [-1,1]){rod(3,7,h,add(h,[d*13,0,0]),5.9,7.9,8);rod(3,5,add(h,[d*10,0,0]),add(h,[d*11,0,0]),8.2,8.2,8);}}
 if(i===29||i===30){for(let d of [-1,1])ribbon(0,0,[[8,d*14,78],[14,d*4,71],[10,-d*8,58]],[1.8,1.8,1.1]);}
 if(i===62){for(let k=0;k<17;k++){let y=(k%5-2)*4.2,z=61+Math.floor(k/5)*4.8;ball(0,k%3?5:7,[11.7,y,z],[1.8,2.3,2.7])}}
 if(i===63){ball(3,0,[13,-23,59],[6.5,6.5,7]);ball(3,5,[16,-25,63],[2,2,2]);}
 if(i===64){ball(5,6,[10,0,98],[6,11,12]);for(let d of [-1,1]){rod(5,0,[16,d*2,101],[14,d*8,104],1.9,1.4);rod(5,4,[14,d*7,96],[14,d*4,92],1,.2)}}
 const grip=[9,-(18*bulky+5),51],tip=add(grip,[29,-3,42]);let b=3;
 if(['sword','katana','greatsword','blade','twin','shield'].includes(gear)){blade(b,gear==='greatsword'?0:7,grip,add(tip,[gear==='katana'?13:0,0,gear==='greatsword'?17:0]),gear==='greatsword'?7:3.4);if(gear==='twin')blade(4,7,[9,23,50],[24,31,82],3)}
 if(['staff','spear','lance','scepter','mace','hammer','axe','pick','club','rider'].includes(gear)){
  let head=add(grip,[6,0,gear==='hammer'?22:47]);rod(b,gear==='lance'?7:4,add(grip,[-5,0,-30]),head,2.1,2.3);if(['spear','lance','rider'].includes(gear))blade(b,7,head,add(head,[2,0,23]),5);
  else if(['hammer','mace','axe','pick','club'].includes(gear)){ball(b,7,head,[gear==='hammer'?13:7,6,7]);for(let k=0;k<4;k++)rod(b,5,head,add(head,[Math.cos(k*1.57)*12,Math.sin(k*1.57)*12,5]),3,.4)}
  else{for(let d of [-1,1])rod(b,5,add(head,[0,0,-5]),add(head,[0,d*7,8]),2.5,1);ball(b,4,add(head,[0,0,8]),[4.2,4.2,6.2]);}
 }
 if(gear==='bow'){let last=null;for(let k=0;k<=8;k++){let a=k*Math.PI/8,pt=add(grip,[Math.sin(a)*13-10,0,Math.cos(a)*32]);if(last)rod(b,4,last,pt,2.1,1.5);last=pt}rod(b,6,add(grip,[-10,0,-32]),add(grip,[-10,0,32]),.45,.45)}
 if(['vial','herbs','crystal','lantern','grain'].includes(gear)){if(gear==='crystal')for(let k=0;k<3;k++)rod(b,5,add(grip,[0,k*3-3,0]),add(grip,[3,k*5-5,13+k*2]),3,.1);else{ball(b,gear==='vial'?4:5,add(grip,[4,0,1]),[5,5,6]);rod(b,5,add(grip,[4,0,6]),add(grip,[4,0,12]),2.2,2)}}
 if(gear==='book'||gear==='seal'){s.face([[10,-30,49],[17,-32,51],[19,-19,61],[12,-18,60]],3,4);rod(3,5,[11,-30,50],[13,-18,60],1.5,1.2)}
 if(gear==='crown'||i===12){ring(5,5,[[1,0,106,11.8,12.3],[1,0,109,11.9,12.4]]);for(let k=0;k<7;k++){let a=k*tau/7;rod(5,5,[1+11*Math.cos(a),12*Math.sin(a),109],[1+11*Math.cos(a),12*Math.sin(a),114+2*(k%2)],2,.15)}}
 if(gear==='shield'||[4,16,36].includes(i)){let y=18*bulky+9;for(let k=0;k<6;k++){let a=tau*k/6,aa=tau*(k+1)/6;s.face([[12,y+3,56],[12+11*Math.cos(a),y,57+17*Math.sin(a)],[12+11*Math.cos(aa),y,57+17*Math.sin(aa)]],4,k%3===0?5:4)}}
 if(gear==='rider'){// Goblin astride a separate sculpted wolf; rider and mount share the walk tracks.
  for(let j=0;j<s.v.length;j+=3){s.v[j]*=.83;s.v[j+1]*=.88;s.v[j+2]=s.v[j+2]*.73+31}
  ball(0,2,[-3,0,37],[30,13,15]);ball(5,2,[23,0,53],[15,11,13]);ball(5,0,[39,0,50],[9,7,6]);for(let d of [-1,1]){rod(5,2,[21,d*7,60],[14,d*10,74],5,.4);ball(5,5,[32,d*8,56],[2,2,2]);for(let k=0;k<2;k++){let x=k?17:-23;let bone=k?(d<0?3:4):(d<0?1:2);rod(bone,2,[x,d*9,37],[x-2,d*12,18],5,3.6);rod(bone,2,[x-2,d*12,18],[x+5,d*12,3],3.6,2.2)}}rod(0,2,[-24,0,40],[-44,2,56],6,1)}
 return s;
}
module.exports={kit,city};

