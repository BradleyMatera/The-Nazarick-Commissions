const fs=require('fs'), path=require('path'), W=require('war3-model');
const rows=JSON.parse(fs.readFileSync('company/models.json'));
const dir='company/work';fs.mkdirSync(dir+'/Court',{recursive:true});fs.mkdirSync(dir+'/Retinue',{recursive:true});
const add=(a,b)=>a.map((v,i)=>v+b[i]),sub=(a,b)=>a.map((v,i)=>v-b[i]),mul=(a,b)=>a.map(v=>v*b), cross=(a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]], norm=a=>mul(a,1/(Math.hypot(...a)||1));const F=Float32Array;
class Surface{
 constructor(){this.v=[];this.n=[];this.uv=[];this.b=[];this.f=[];this.faces=[];}
 face(pts,bone,col){let n=this.v.length/3,normal=norm(cross(sub(pts[1],pts[0]),sub(pts[2],pts[0])));for(let i=0;i<pts.length;i++){this.v.push(...pts[i]);this.n.push(...normal);this.b.push(bone);this.uv.push((col+(.16+.66*(i===1||i===2)))/8,.14+.72*(i>1));}for(let i=1;i<pts.length-1;i++)this.f.push(n,n+i,n+i+1);this.faces.push([pts,col]);}
 rod(a,b,r,s,bone,col,steps=8){let axis=norm(sub(b,a)),ex=norm(cross(axis,Math.abs(axis[2])>.8?[0,1,0]:[0,0,1])),ey=cross(axis,ex),at=(p,k,d)=>add(p,add(mul(ex,d*Math.cos(k*2*Math.PI/steps)),mul(ey,d*Math.sin(k*2*Math.PI/steps))));for(let k=0;k<steps;k++){this.face([at(a,k,r),at(a,k+1,r),at(b,k+1,s),at(b,k,s)],bone,col);if(s>.1)this.face([b,at(b,k,s),at(b,k+1,s)],bone,col);}}
 orb(p,sz,b,c){let at=(a,t)=>add(p,[sz[0]*Math.cos(a)*Math.cos(t),sz[1]*Math.sin(a)*Math.cos(t),sz[2]*Math.sin(t)]);for(let k=0;k<10;k++)for(let j=0;j<6;j++){let a=k*Math.PI/5,t=-Math.PI/2+j*Math.PI/6;this.face([at(a,t),at(a+Math.PI/5,t),at(a+Math.PI/5,t+Math.PI/6),at(a,t+Math.PI/6)],b,c);}}
 geo(template,material=1){let groups=Math.max(...this.b)+1;return {...template,Vertices:new F(this.v),Normals:new F(this.n),TVertices:[new F(this.uv)],Faces:new Uint16Array(this.f),VertexGroup:new Uint8Array(this.b),Groups:Array.from({length:groups},(_,i)=>[i]),TotalGroupsCount:groups,MaterialID:material,Anims:[]};}
}
function insignia(g,n){const M=new Surface();let b=3;let rod=(a,z,r,s,c=2)=>M.rod(a,z,r,s,b,c),ball=(p,z,c=4)=>M.orb(p,z,b,c),blade=(a,z,r,c=1)=>{let m=add(a,mul(sub(z,a),.68));rod(a,m,r*.65,r,c);rod(m,z,r,.1,c);};
let o=[0,0,0],p=(x,y,z)=>[x,y,z];const shaft=(h=66)=>{rod(p(0,0,-18),p(3,0,h),2.4,2,3);rod(p(0,0,8),p(1,0,18),3.2,3.2,2);};
switch(g){
case 'halberd':case 'frostblade':case 'lance':case 'fourblades':case 'cleaver':case 'shears':case 'needle':
 shaft(g==='lance'?76:34);if(g==='halberd'){blade(p(3,0,38),p(17,0,81),8);blade(p(4,0,47),p(-16,0,63),10,4);}
 else if(g==='shears'){blade(p(2,0,20),p(16,0,58),4);blade(p(2,0,20),p(-10,0,58),4);}
 else if(g==='cleaver'){M.face([p(0,0,12),p(19,0,15),p(17,0,48),p(1,0,54)],b,1);rod(p(1,0,14),p(1,0,52),2,2);}
 else if(g==='fourblades'){for(let j=0;j<4;j++){let y=j%2?-21:21,z=10+Math.floor(j/2)*18;blade(p(0,y,z),p(34+(j%2)*10,y,z+24),4,1);}}
 else{blade(p(2,0,20),p(6,0,g==='lance'?102:g==='needle'?59:76),g==='needle'?1.7:6,g==='frostblade'?4:1);rod(p(-9,0,20),p(12,0,20),2,2);}
 break;
case 'staff':case 'rod':case 'crook':case 'reed':case 'mace':case 'broom':case 'trail':shaft(63);if(g==='broom'){for(let i=-3;i<=3;i++)rod(p(2,0,49),p(i*3,2*Math.cos(i),79),2,1,7);}
 else if(g==='mace'){ball(p(2,0,62),[9,9,11]);for(let i=0;i<6;i++)blade(p(2,0,60),p(2+13*Math.cos(i),13*Math.sin(i),66),4,1);}
 else{for(let i=-1;i<=1;i+=2){rod(p(2,0,55),p(i*8,0,65),2,2,g==='reed'?7:2);rod(p(i*8,0,65),p(i*4,0,75),2,.8);}if(g!=='trail')ball(p(2,0,66),[4,4,g==='rod'?9:5]);}break;
case 'rifle':rod(p(-15,0,1),p(19,0,5),4.8,4.1,0);rod(p(16,0,5),p(47,0,5),2.6,2.1,1);rod(p(36,0,5),p(48,0,5),3,3,0);rod(p(-6,0,-7),p(0,0,3),2.8,3,3);rod(p(0,0,11),p(12,0,11),2.3,3,4);break;
case 'whip':case 'tail':case 'fang':case 'spines':case 'talons':
 for(let j=0;j<(g==='spines'?5:g==='talons'?3:1);j++){let last=o;for(let k=1;k<=8;k++){let t=k/8,pt=g==='whip'?[t*52,Math.sin(t*5)*14,Math.sin(t*6)*20]:[t*(g==='tail'?57:25),j*3+t*(j-1),Math.sin(t*3)*9+(g==='spines'?j*5:0)];rod(last,pt,(1-t)*(g==='tail'?9:4)+1,Math.max(.25,(1-t)*4),g==='whip'?3:g==='fang'?7:1);last=pt;}}break;
case 'fists':case 'gauntlets':case 'heavyarm':case 'buckler':case 'beetle':case 'boulder':case 'core':
 ball(o,g==='boulder'?[15,15,16]:g==='buckler'?[4,15,17]:[8,9,10],g==='boulder'?5:0);for(let i=0;i<4;i++){ball(p(4,(i-1.5)*3,5),[4,2,4],g==='core'?4:1);}if(g==='beetle'){for(let i=0;i<3;i++)for(let s of [-1,1])rod(p(0,s*3,i*3),p(5,s*13,i*4-3),2,1,3);}break;
case 'halo':case 'crown':case 'bells':case 'jewel':case 'orb':case 'lava':
 for(let i=0;i<12;i++){let a=i*Math.PI/6,z=g==='halo'?0:3;rod(p(Math.cos(a)*11,Math.sin(a)*11,z),p(Math.cos(a+Math.PI/6)*11,Math.sin(a+Math.PI/6)*11,z),1.8,1.8,2);if(g==='crown'&&i%2===0)blade(p(Math.cos(a)*11,Math.sin(a)*11,3),p(Math.cos(a)*14,Math.sin(a)*14,12),2,2);}
 if(g!=='halo'&&g!=='crown')ball(p(0,0,4),[7,7,g==='lava'?11:8],4);break;
case 'book':case 'ofuda':case 'mask':case 'ribbon':case 'crest':
 for(let s of [-1,1]){let h=g==='ribbon'?28:14;M.face([p(0,0,-h),p(-4,s*11,-h*.7),p(-4,s*11,h),p(0,0,h*.85)],b,g==='book'?7:4);rod(p(0,0,-h),p(-4,s*11,-h*.7),1,1,2);rod(p(-4,s*11,-h*.7),p(-4,s*11,h),1,1,2);}
 break;
case 'flask':case 'vial':case 'shaker':case 'basket':case 'horn':
 if(g==='horn'){let last=o;for(let k=1;k<=7;k++){let a=k*.24,z=[15*Math.sin(a),0,17*(1-Math.cos(a))];rod(last,z,1+(k-1)*.85,1+k*.85,7);last=z;}}
 else{ball(o,[g==='basket'?14:6,g==='basket'?10:6,8],g==='basket'?3:4);rod(p(0,0,6),p(0,0,15),3,3,1);rod(p(0,0,15),p(0,0,18),4,4,3);}
 break;
case 'chameleon':ball(o,[10,8,6],4);blade(o,p(14,0,0),4,7);break;
default:throw Error(g);
}return M;}
function beast(){let s=new Surface();s.orb([0,0,48],[46,21,24],0,4);s.orb([43,0,55],[23,17,19],5,4);for(let side of [-1,1]){s.orb([48,side*15,62],[7,6,7],5,2);s.orb([52,side*18,63],[3,2.2,3],5,0);for(let j=0;j<3;j++){let x=-28+j*26,b=1+(j+(side>0?1:0))%4;let a=[x,side*12,46],k=[x+4,side*29,26],h=[x+13,side*30,7];s.rod(a,k,6,4.1,b,4);s.rod(k,h,4.1,2.8,b,4);for(let n of [-1,1])s.rod(h,[x+20,side*30+n*4,5],2.4,.6,b,7);}}let last=[-32,0,49];for(let k=1;k<=14;k++){let a=k*.36,z=[-43-21*Math.sin(a)-k*.6,0,38+13*Math.cos(a)];s.rod(last,z,8-k*.48,7.6-k*.48,0,4);last=z;}for(let j=0;j<11;j++)s.rod([-31+j*6,0,64+7*Math.sin(j*.3)],[-32+j*6,0,72+7*Math.sin(j*.3)],3,0,0,7);return s;}
function quaternion(axis,angle){let a=angle*Math.PI/360;let v=norm(axis);return new F([...mul(v,Math.sin(a)),Math.cos(a)]);}
const traits={thrust:'lance needle reed frostblade',slash:'halberd fourblades cleaver shears whip tail talons spines',cast:'staff rod crook orb lava core halo ofuda',strike:'fists gauntlets heavyarm buckler mace beetle boulder',serve:'basket broom shaker flask vial ribbon book mask jewel bells horn crest',prowl:'fang chameleon trail crown'};
let previews=[];
// Eight paint swatches per figure: eyes/boots, skin, hair, dominant cloth, secondary cloth, trim, ivory, metal.
const livery=[
'18162a f1d9cb 30223f f2e9de 2a243c c6a650 e9d6a4 514864','211e28 94603d eac65d efdbab 657f32 bda86b fcdb8f 856644','28282a 966643 e6c76f 557446 e7d4ba c4ae70 c3b995 805a3c','123446 66a8c7 88cce9 3275a0 99d6e4 f7d576 e9fbff 6baac3',
'211824 c88669 271c26 982f37 352536 bc8165 ddb88d 77717b','211325 ecd4ce c6c3d9 80263b 502736 d8a59d fedef4 af6874','171822 cfa582 d7cec0 302c36 48434b a08d71 f6eee0 82868f','211b20 d6b789 b5986c 80704b 4e4234 ddc075 f3d2a0 897e65',
'232536 edcab8 37384c 24384c 50647c bcc4bb f9efe6 728898','30222a b68359 94463d 43332f d7bcb3 bd915d f7dfc8 827174','201b31 e6c6bb 292037 312738 66546f b69960 efe8df a29ba4','292f2e e8cbb8 c48470 675b4c 737867 a4ac93 f3dfcd 778780',
'33312f edceb2 e5b463 342e3c 665169 ce9b59 f8e8d5 a2a3a1','2a1930 e6c9ca 604267 452c4f 724567 c59aac f1d8dc 813b4b','563d50 f5c2bc f2d7bd d691a6 f4b7c6 f1c074 fdf2df d8b3ae','302e31 5e5b5a 3e4144 676564 868076 ccb592 a9a293 535456',
'302533 f0cebb 342d39 c04f61 f1e8d7 c8a465 fce9d4 89818a','272028 c39f9f 31272d 39333c 65505b a77979 e1c6bb 847479','312a27 b59571 bba789 795e53 403b3d aa8e76 f3e6cf 938778','20242a e2b04b 282b32 21252d 383e4b edc35f f1e9cf bd985a',
'3f2730 ad7f8c 855268 715068 9e6d76 b38d79 dec7ac 826a74','252122 5b4132 2e2624 653737 965245 d4b35c e7c990 806a4c','361e1f cb5c29 42252b 552c2b a83d22 f3a340 f9c66e 5f4143','261e32 e6d5bc 6f4b68 70405d 3d3249 d7b266 f0dfc0 a39a91',
'2d261e bb9263 96724c b8956c e1c8a4 c9a37c f1dec6 655040','24282c 3a4047 373c43 353e4b 5d6670 bca58a c9c5b7 6b7282','363b21 94b761 68984a 648d46 94b965 d8bb63 e9da93 718453','2a2b24 82745b 796b51 64503c 7e6548 be9766 e4d7b0 8f8675',
'202b26 637862 476755 506d60 715e48 b99b6a d2c4a4 829a96','4c4145 d8c8bd bdaead cfc1ae b39591 d6a979 f3e6d6 9f948e','29312b 738268 465c49 68745e 7e654a c1a577 d5c6a5 97957e','372b27 edc3a0 ad754d 927044 647348 ceaa72 eed3a5 8b7d62',
'302b32 e9c5a0 c29d65 677451 494c47 b89e62 e0cab0 7f7c70','362e31 edc6a3 b78153 7d9aa9 546873 cb9b76 f4dfbd 9e8b75','302a2c eed1bc d5b88a 4c4650 9e8c90 b99f79 f4e9d8 91878a','302b38 d6b79b d2d0c3 494365 686481 d4b573 eee4ce 9697a5',
'281e28 c09590 872f43 752b39 443140 d5a088 e2bfc1 98555f','2b2927 d6c7a7 c8b790 584655 393941 c8ad73 dfd5b6 9a8c75','35242d 9a7684 674851 664754 987478 b79777 ddbbaa 7d666e','443d32 d7c8ad b39a79 70684b 584b46 bcb493 f4e9ce 9e9788',
'24352b 738c61 565144 454444 525344 c9b57f f5ebe0 a6a394','313823 84955d 586346 68513e 6b754e b39565 e1c691 877f68','2e3824 92a361 66734b 78694e 68754b b19c6f d9cb98 868665','2a2330 e5bfa8 d9b66f 79486d 504058 d9bc84 f3dcca 9c8a8b'];
function dress(j,kit){
 const s=new Surface();let gear=kit.gear,b=0,rod=(a,z,r,t,col,steps=9)=>s.rod(a,z,r,t,b,col,steps),orb=(p,z,c)=>s.orb(p,z,b,c);
 function ring(z1,z2,rx,ry,rx2,ry2,col,shift=0,fold=0){let at=(i,z,ax,ay)=>{let a=i*Math.PI/10,fl=1+fold*(i%2?1:-1);return [shift+Math.cos(a)*ax*fl,Math.sin(a)*ay*fl,z];};for(let i=0;i<20;i++)s.face([at(i,z1,rx,ry),at(i+1,z1,rx,ry),at(i+1,z2,rx2,ry2),at(i,z2,rx2,ry2)],b,col);}
 const arm=(sg,bone,shoulder,elbow,hand,bulk=1,armor=false)=>{b=bone;rod(shoulder,elbow,5.9*bulk,4.2*bulk,armor?7:3);orb(shoulder,[6.5*bulk,6.2*bulk,7.5*bulk],armor?7:3);rod(elbow,hand,4.1*bulk,3.4*bulk,armor?4:3);orb(hand,[4.2*bulk,3.1*bulk,4.5*bulk],armor?7:1);};
 const wing=(base,sg,len,w,col)=>{let [x,y,z]=base;for(let k=0;k<7;k++){let u=k/6;s.face([[x,y,z],[x-15-u*len*.60,y+sg*(12+len*(1-u)),z+len*(.72-u*.52)],[x-10-u*len*.54,y+sg*(9+len*(1-u)),z+len*(.50-u*.74)]],b,col);rod([x,y,z],[x-13-u*len*.50,y+sg*(12+len*(1-u)),z+len*(.62-u*.65)],2.2,.35,w);}};
 if(j===26)return beast();
 if([14,15,19,21,22,24,25,38].includes(j)){
 if(j===14){orb([0,0,69],[21,17,25],4);b=5;orb([8,0,93],[17,14,16],1);for(let sg of [-1,1]){b=sg<0?3:4;wing([0,sg*13,83],sg,20,6,6);rod([4,sg*11,77],[14,sg*15,64],4,2.8,1);b=sg<0?1:2;rod([0,sg*5,55],[8,sg*9,43],5,2.5,1);} }
 if(j===15){orb([0,0,75],[20,33,30],3);orb([7,0,84],[15,30,14],4);b=5;orb([7,0,110],[13,15,14],1);for(let sg of [-1,1]){orb([18,sg*7,112],[3,4,1.8],5);arm(sg,sg<0?3:4,[0,sg*31,90],[2,sg*45,66],[9,sg*48,37],2.25,true);b=sg<0?1:2;rod([0,sg*15,56],[0,sg*20,10],14,12,3,6);orb([7,sg*20,8],[17,14,7],4);}}
 if(j===19){orb([0,0,39],[20,19,30],3);orb([12,0,40],[11,14,26],6);b=5;orb([2,0,70],[15,16,16],2);rod([13,0,69],[29,0,66],5.5,.6,5);for(let sg of [-1,1]){b=5;orb([12,sg*7,73],[3,2,3],0);rod([6,sg*7,77],[-5,sg*20,81],2.5,.15,5);b=sg<0?3:4;rod([1,sg*15,53],[-3,sg*23,22],5.8,1.,3);b=sg<0?1:2;orb([5,sg*9,7],[11,6,3],5);}}
 if(j===21||j===38){orb([-5,0,40],[27,22,30],2);orb([6,0,60],[16,16,22],3);b=5;orb([12,0,83],[11,13,13],1);for(let sg of [-1,1]){b=5;orb([20,sg*9,85],[4,4,5],j===21?0:5);rod([14,sg*5,91],[1,sg*19,111],1.6,.45,2);for(let k=0;k<3;k++){b=1+(k+(sg>0?1:0))%4;let a=[7-k*7,sg*14,49-k*3],knee=[10-k*9,sg*(25+k*3),34],foot=[18-k*13,sg*(31+k*3),8];rod(a,knee,3.4,2.6,4);rod(knee,foot,2.7,.7,2);}}}
 if(j===22){for(let i=0;i<9;i++){let a=i*2.4,r=i?18:0;b=i%5;orb([Math.cos(a)*r,Math.sin(a)*r,24+i%3*4],[14,14,21+i%4*4],3);rod([Math.cos(a)*r+10,Math.sin(a)*r,18],[Math.cos(a)*r+6,Math.sin(a)*r,42+i%4*4],2,1.,5);}b=5;orb([2,0,57],[12,13,19],4);}
 if(j===24||j===25){let wolf=j===25,z=wolf?45:36;b=0;orb([-5,0,z],[wolf?28:31,wolf?14:25,wolf?14:26],3);b=5;orb([23,0,z+14],[wolf?15:17,wolf?12:17,wolf?15:16],1);orb([wolf?38:36,0,z+10],[wolf?11:6,8,6],4);orb([wolf?47:40,0,z+12],[3,4,3],0);for(let sg of [-1,1]){b=5;orb([29,sg*10,z+18],[3,2,3],0);rod([19,sg*9,z+24],[15,sg*12,z+(wolf?44:35)],wolf?6.5:5.,1.,2);for(let k of [0,1]){b=1+k+(sg>0?2:0);let x=k?20:-22;rod([x,sg*(wolf?10:14),z],[x+(k?-3:5),sg*(wolf?12:17),15],wolf?5:7,3.6,3);orb([x+3,sg*(wolf?12:17),7],[9,4.8,5],1);}}b=0;let from=[-25,0,z+1];for(let k=1;k<=10;k++){let t=k/10,to=wolf?[-26-25*t,2,z+17*Math.sin(t*3)-9*t]:[-27-24*Math.sin(t*3),-3,z+42*t];rod(from,to,(wolf?7:5)*(1-t*.7),Math.max(.6,(wolf?7:5)*(1-t*.8)),wolf?2:4);from=to;}}
 return s;
 }
 let lizard=[27,28,29,30].includes(j),gob=[41,42].includes(j),chef=j===40,mush=j===39,maid=[8,9,10,11,12,13,18,34].includes(j),dressSkirt=[0,2,5,8,9,10,11,12,13,16,17,18,20,23,29,31,33,34,35,37,39,40,43].includes(j);
 let giant=j===3,small=[1,2,33,42].includes(j),w=giant?1.43:chef||j===27?1.27:gob?.92:1,waist=15*w,sh=20*w,cz=small?90:98,headZ=cz+3,skin=1;
 for(let sg of [-1,1]){b=sg<0?1:2;let y=sg*8*w;rod([0,y,53],[-1,y,28],6.8*w,5.1*w,dressSkirt?4:3);rod([-1,y,28],[2,y,9],5.4*w,3.8*w,0);orb([5,y,6],[9,5.3,4.8],0);rod([1,y,15],[0,y,18],5,5,5);}
 b=0;ring(44,58,11*w,waist,10*w,waist*.90,3);ring(58,76,10*w,waist*.90,13*w,sh,3);ring(76,83,13*w,sh,8*w,10*w,3);ring(57,61,11*w,waist*.98,11*w,waist*.98,5);orb([11*w,0,59],[2.2,3.6,3.6],5);
 if(dressSkirt){let z=[0,5,16,17,29,35,37,43].includes(j)?12:[2,8,9,10,11,12,13].includes(j)?34:25,r=maid||j===5?22:18;ring(z,55,r*.82*w,r*w,10*w,waist,3,0,.05);ring(z,z+3,r*.82*w,r*w,(r-.7)*.82*w,(r-.7)*w,maid?6:5,0,.05);if(maid||chef){s.face([[11*w,-9,59],[11*w,9,59],[r*.87*w,12,z+5],[r*.87*w,-12,z+5]],b,6);s.face([[14*w,-7,76],[14*w,7,76],[11*w,6,60],[11*w,-6,60]],b,6);}}
 if([4,6,7,35,37,43].includes(j)){for(let sg of [-1,1])s.face([[12*w,sg*11,80],[14*w,sg*3,75],[12*w,sg,62]],b,4);for(let k=0;k<3;k++)orb([13,0,68+k*4],[1,1.2,1.2],5);}
 if(j===0){for(let sg of [-1,1])wing([-6,sg*10,58],sg,45,0,2);}
 if(j===5){for(let sg of [-1,1])wing([-5,sg*11,73],sg,26,0,4);}
 if(giant){for(let k=0;k<5;k++)orb([7,0,48+k*8],[11+k*.7,14+k*1.5,5],k%2?4:7);for(let sg of [-1,1]){arm(sg,sg<0?3:4,[0,sg*sh,78],[1,sg*(sh+10),62],[12,sg*(sh+16),52],1.18,true);arm(sg,sg<0?10:11,[-5,sg*22,66],[-12,sg*34,56],[1,sg*43,45],1.01,true);}}
 else for(let sg of [-1,1])arm(sg,sg<0?3:4,[0,sg*sh*.93,77],[2,sg*(sh+3),63],[9,sg*(sh+5),52],(gob?.84:j===27&&sg<0?1.85:1.)*w,[8,11,36].includes(j));
 b=5;orb([2,0,headZ],[mush?9:11*w,12*w,small?13:15],skin);
 if(j===20){for(let k=0;k<7;k++){let a=(k-3)*3;rod([12,a,headZ-4],[20,a*1.1,headZ-13],3.4,2.4,1);rod([20,a*1.1,headZ-13],[15,a*1.23,headZ-23+Math.abs(k-3)],2.4,.5,1);}}
 if(giant||lizard||gob||chef||j===18){orb([10,0,headZ-4],[giant?9:lizard?12:6,10*w,7],skin);if(lizard||giant){for(let sg of [-1,1]){rod([10,sg*8,headZ-4],[19,sg*10,headZ-12],3.3,.4,6);if(giant)rod([0,sg*8,headZ+10],[-8,sg*14,headZ+27],3,.35,4);}}if(chef)for(let sg of [-1,1])rod([13,sg*7,headZ-10],[18,sg*8,headZ-1],3,.2,6);}
 if(!giant&&!lizard&&!mush&&!chef&&![7,20,37].includes(j)){orb([-2,0,headZ+6],[10.6*w,12.4*w,11],2);for(let sg of [-1,1]){let len=[0,5,10,12,17,31,43].includes(j)?31:12;rod([-2,sg*9*w,headZ+7],[-4,sg*11*w,headZ-len],5.6,1.9,2);rod([6,sg*7,headZ+12],[11,sg*6.2,headZ+3.5],3.7,.6,2);}}
 if(j===7){ring(headZ+8,headZ+15,13,14,12,13,3,2);ring(headZ+7,headZ+9,15,16,15,16,0,4);for(let sg of [-1,1])orb([12,sg*4.9,headZ],[2.4,2.8,3.1],0);orb([12,0,headZ-7],[2,2.3,2],0);}
 else if(mush){orb([0,0,headZ+10],[24,24,10],2);for(let k=0;k<7;k++)orb([Math.cos(k)*14,Math.sin(k)*14,headZ+17],[3,3,1.7],6);}
 else{for(let sg of [-1,1]){orb([9.8*w,sg*6.5*w,headZ+1],[2.2,3.2,2.2],j===37?0:6);orb([11.6*w,sg*6.4*w,headZ+1],[1.,1.5,1.65],j===3?5:0);}}
 if(j===0||j===36){for(let sg of [-1,1]){rod([0,sg*9,headZ+9],[-6,sg*19,headZ+19],4.4,2.4,6);rod([-6,sg*19,headZ+19],[1,sg*22,headZ+23],2.4,.2,6);}}
 if([1,2].includes(j)||gob){for(let sg of [-1,1])rod([0,sg*10,headZ],[-5,sg*(gob?23:22),headZ+5],4.5,.35,1);}
 if(maid){for(let k=-3;k<=3;k++)orb([0,k*3.1,headZ+15-Math.abs(k)*1.3],[3.3,3.4,2.8],6);}
 if(j===6||j===35){rod([9,0,headZ-8],[6,0,headZ-(j===35?31:18)],6.1,.55,2);}
 if(j===40){ring(headZ+8,headZ+17,13,15,13,15,6);for(let k=0;k<6;k++)orb([Math.cos(k)*8,Math.sin(k)*9,headZ+19],[8,8,7],6);}
 if(j===4||j===8){for(let sg of [-1,1]){for(let k=0;k<8;k++){let a=k*Math.PI/4,aa=(k+1)*Math.PI/4;rod([13,sg*6+3.9*Math.cos(a),headZ+1+2.8*Math.sin(a)],[13,sg*6+3.9*Math.cos(aa),headZ+1+2.8*Math.sin(aa)],.55,.55,5);}}}
 if(lizard||j===4){b=0;let a=[-7,0,49];for(let k=0;k<6;k++){let z=[-15-k*7,Math.sin(k*.5)*6,39-k*3];rod(a,z,Math.max(1.,7-k),Math.max(.4,6-k),j===4?7:1);a=z;}}
 return s;
}



function getModel(file){let b=fs.readFileSync(file);return W.parseMDX(b.buffer.slice(b.byteOffset,b.byteOffset+b.byteLength));}
function writeModel(m,dest){let b=W.generateMDX(m),a=W.parseMDX(b);if(!a.Geosets.length||a.Sequences.length!==m.Sequences.length)throw Error(dest);fs.writeFileSync(dest,Buffer.from(b));}
for(let j=0;j<rows.length;j++){
 let {raw,gear,color}=rows[j],mode=Object.keys(traits).find(k=>traits[k].split(' ').includes(gear))||'aim',g=insignia(gear,j),m=getModel('court/work/Court/'+raw+'.mdx'),base=m.Geosets[0];
 const palettes='Retinue\\'+raw+'.blp';m.Textures.push({Image:palettes,Flags:0});let mat=structuredClone(m.Materials[0]);mat.Layers[0].TextureID=1;m.Materials.push(mat);
 const beastMode=gear==='chameleon',maxZ=Math.max(...Array.from(base.Vertices).filter((v,i)=>i%3===2));let points=g.v;
 previews.push(g.faces);
 let sig=getModel('depths/work/Depths/Art1.mdx');let f=g.geo(sig.Geosets[0],0);f.VertexGroup.fill(0);f.Groups=[[0]];f.TotalGroupsCount=1;
 let zmin=Math.min(...Array.from(f.Vertices).filter((_,i)=>i%3===2));for(let i=0;i<f.Vertices.length;i+=3){f.Vertices[i]*=2.6;f.Vertices[i+1]*=2.6;f.Vertices[i+2]=(f.Vertices[i+2]-zmin)*2.6+15;}
 sig.Geosets=[f];sig.Textures[0].Image=palettes;writeModel(sig,dir+'/Retinue/'+raw+'.mdx');
 let body=dress(j,rows[j]);let material=structuredClone(mat);material.Layers[0].TextureID=2;m.Materials.push(material);m.Textures.push({Image:'Retinue\\L'+raw+'.blp',Flags:0});
 let bodygeo=body.geo(base,2);m.Geosets=[bodygeo];let animal=[14,15,19,21,22,24,25,26,38].includes(j);
 if(!animal){
 // Paint clothing with the companion's original costume art across the rounded garment.
 let cloth=new Surface();
 for(let index=0;index<body.faces.length;index++){let [pts,col]=body.faces[index];let z=pts.reduce((a,p)=>a+p[2],0)/pts.length;
 if(![3,4].includes(col)||z<16||z>84||j===3||j===40||j===39)continue;
 let start=cloth.uv.length,at=body.faces.slice(0,index).reduce((a,f)=>a+f[0].length,0);
 cloth.face(pts.map(([x,y,z])=>[x*1.018,y*1.018,z]),body.b[at],col);
 let front=pts.reduce((a,p)=>a+p[0],0)>=0;
 for(let k=0;k<pts.length;k++){let [x,y,z]=pts[k];let u=.5+(front?-1:1)*y/108;cloth.uv[start+2*k]=(Math.max(.22,Math.min(.78,u))+(front?0:1))*.5;cloth.uv[start+2*k+1]=Math.max(.27,Math.min(.93,1-z/116));}
 }
 if(cloth.v.length)m.Geosets.push(cloth.geo(base,0));
 }
 let bodyH=Math.max(...body.v.filter((v,i)=>i%3===2)),floating=['halo','crown'].includes(gear),mantle=['spines','tail','fang','lava'].includes(gear);
 let at=floating?[0,0,bodyH+7]:mantle?[-12,0,bodyH*.46]:[9,-25,52],sc=['boulder','heavyarm'].includes(gear)?1.30:1;
 if(j===15)at=[10,-48,38];if(j===21)at=[7,0,96];if(j===14)at=[4,0,116];
 if(![24,25,26,38,22].includes(j)){
 let equip=g.geo(base,1);
 if(gear==='fourblades'){let swords=new Surface();for(let sg of [-1,1])for(let tier of [0,1]){let bone=tier?(sg<0?10:11):(sg<0?3:4),hand=tier?[1,sg*43,45]:[12,sg*44,52],tip=add(hand,[38+tier*5,sg*5,tier?-10:22]),mid=add(hand,mul(sub(tip,hand),.75));swords.rod(hand,mid,2.1,4.4,bone,1);swords.rod(mid,tip,4.4,.1,bone,1);swords.rod(add(hand,[6,-4,0]),add(hand,[6,4,0]),1.5,1.5,bone,2);}equip=swords.geo(base,1);}
 else{for(let i=0;i<equip.Vertices.length;i++)equip.Vertices[i]=at[i%3]+sc*equip.Vertices[i];
 if(floating||mantle){equip.VertexGroup.fill(floating?5:0);equip.Groups=[[0],[1],[2],[3],[4],[5]];equip.TotalGroupsCount=6;}}
 m.Geosets.push(equip);}
 // The face is a painted curved surface on the head joint; profile and back remain fully sculpted.
 let mask=new Surface(),gob=[41,42].includes(j),young=[1,2,33,42].includes(j),monster=[3,15,19,20,21,22,24,25,26,27,28,29,30,38,39,40].includes(j);
 let center=[2,0,young?93:101],sizes=[15,12,15],crop=[.25,.13,.78,.65];
 if(j===0||j===5||j===20||j===40||j===39)crop=[.14,.10,.86,.76];
 if(monster){let settings={3:[[3,0,100],[21,17,17]],15:[[7,0,111],[14,14,13]],19:[[3,0,70],[18,14,14]],20:[[3,0,101],[18,15,17]],21:[[12,0,84],[12,13,14]],22:[[3,0,58],[14,13,18]],24:[[24,0,49],[20,17,16]],25:[[25,0,58],[23,14,16]],26:[[43,0,55],[25,18,20]],27:[[7,0,100],[21,14,15]],28:[[7,0,100],[20,13,14]],29:[[7,0,100],[20,13,14]],30:[[7,0,100],[20,13,14]],38:[[12,0,83],[14,13,13]],39:[[3,0,99],[12,10,12]],40:[[6,0,101],[20,15,16]]};[center,sizes]=settings[j];}
 if(j===14){center=[8,0,93];sizes=[18,14,16];}if(gob)sizes=[17,12,14];if([25,26].includes(j))crop=[.12,.16,.88,.77];
 const cap=(h,t)=>{let r=h*Math.PI*.49;return [center[0]+sizes[0]*Math.cos(r),center[1]+sizes[1]*Math.sin(r)*Math.cos(t),center[2]+sizes[2]*Math.sin(r)*Math.sin(t)];};
 for(let k=0;k<6;k++)for(let i=0;i<20;i++){let a=i*Math.PI/10,z=(i+1)*Math.PI/10,pts=[cap(k/6,a),cap((k+1)/6,a),cap((k+1)/6,z),cap(k/6,z)],start=mask.uv.length;mask.face(pts,5,0);for(let n=0;n<pts.length;n++){let py=(pts[n][1]-center[1])/sizes[1],pz=(pts[n][2]-center[2])/sizes[2];mask.uv[start+2*n]=crop[0]+(.5-py*.5)*(crop[2]-crop[0]);mask.uv[start+2*n+1]=crop[1]+(.5-pz*.5)*(crop[3]-crop[1]);}}
 let facial=structuredClone(mat);facial.Layers[0].TextureID=3;m.Materials.push(facial);m.Textures.push({Image:'Retinue\\F'+raw+'.blp',Flags:0});m.Geosets.push(mask.geo(base,3));
 if(j===0||j===5){
 let armor=new Surface(),cx=j===0?0:4,trim=j===0?2:1;
 for(let side of [-1,1]){let bone=side<0?3:4;armor.orb([1,side*20,78],[10,11,6],bone,cx);armor.rod([1,side*25,79],[-5,side*31,90],4,.2,bone,trim);}
 for(let k=0;k<3;k++){armor.orb([8,0,69+k*4],[9,15-k,3],0,cx);armor.rod([16,-8+k,70+k*4],[16,8-k,70+k*4],.9,.9,0,trim);}
 m.Geosets.push(armor.geo(base,1));}
 const pivots=animal?[[0,0,42],[8,-14,39],[-12,-14,39],[8,14,39],[-12,14,39],[20,0,bodyH*.75]]:[[0,0,54],[0,-8,50],[0,8,50],[0,-20,77],[0,20,77],[2,0,90]];
 for(let k=0;k<6;k++){m.PivotPoints[k]=new F(pivots[k]);m.Bones[k].PivotPoint=m.PivotPoints[k];}
 let face=animal?[20,0,bodyH*.75]:[2,0,bodyH*.82];m.Cameras[0].Position=new F([125,-25,face[2]+11]);m.Cameras[0].TargetPosition=new F(face);
 // Retain the stock sequence indices. Channel's four command slots each get a separate motion.
 let factor={thrust:1.02,slash:1.13,cast:.72,strike:1.04,serve:.53,prowl:.82,aim:.42}[mode];
 for(let bi=0;bi<6;bi++){let bone=m.Bones[bi];for(let key of bone.Rotation.Keys){let t=key.Frame;if(t<2000||t>=5000)continue;
 let axis=bi===0?[0,1,.3]:bi<=2?[0,1,.05]:mode==='slash'?[.24,.63,.82]:mode==='aim'?[.4,.92,.15]:[.14,.98,.2];
 let ang=Math.atan2(key.Vector[1],key.Vector[3])*360/Math.PI;
 if(t>=3000&&t<=4900&&bi===4&&['cast','serve','aim','strike'].includes(mode))ang+=t===3260||t===4300?-25:t===3410||t===4650?33:0;
 key.Vector=quaternion(axis,ang*(t<3000?.87+(j%7)*.045:factor));
 }}
 for(let k=0;k<8;k++){
 let start=10000+k*1100,end=start+940;let seq=structuredClone(m.Sequences[3]);seq.Name=['Spell Throw','Spell Slam','Spell Channel','Spell Alternate','Spell First','Spell Second','Spell Third','Spell Fourth'][k];seq.Interval=new Uint32Array([start,end]);seq.NonLooping=true;m.Sequences.push(seq);
 for(let bi=0;bi<6;bi++){let bone=m.Bones[bi],hand=bi===3||bi===4,side=bi===3?1:-1,role=hand?(bi===3?1:(['cast','serve','aim'].includes(mode)?1:.48)):bi===0?.24:bi===5?.19:.12,amp=(32+((j*7+k*11)%24))*factor*role,baseAng=mode==='aim'&&hand?-28:0;
 let axis=mode==='slash'?[.1,.65,side*.83]:mode==='cast'?[side*.68,.62,.18]:mode==='prowl'?[.12,1,side*.18]:mode==='serve'?[side*.38,.88,.22]:[side*.20,.87,.42];
 let times=[0,180+((j+k)%5)*20,480,610,940],keys=[[0,-1,.95,.30,0],[0,-.62,1.28,.75,0],[0,-1.15,-1.15,-.86,0],[0,-.75,.5,-.52,0]][k%4];
 for(let i=0;i<5;i++)bone.Rotation.Keys.push({Frame:start+times[i],Vector:quaternion(axis,(keys[i]*amp+((i>0&&i<4)?baseAng:0))*(bi===4&&mode==='cast'?-1:1))});
 }}
 if(j===3){for(let n=0;n<2;n++){let b=structuredClone(m.Bones[3+n]);b.ObjectId=10+n;b.Name=n?'Lower Arm Left':'Lower Arm Right';b.PivotPoint=new F([-5,n?22:-22,66]);m.PivotPoints.push(b.PivotPoint);
 for(let key of b.Rotation.Keys){if(key.Frame>=3000&&key.Frame<5000||key.Frame>=10000){let v=key.Vector;key.Vector=quaternion([.34,.48,n?-.82:.82],-Math.atan2(Math.hypot(v[0],v[1],v[2]),v[3])*360/Math.PI*.83);}}m.Bones.push(b);}}
 writeModel(m,dir+'/Court/'+raw+'.mdx');
}
fs.writeFileSync('company/livery.json',JSON.stringify(livery));fs.writeFileSync('company/glyphs.json',JSON.stringify(previews));console.log('Validated 44 unit meshes and 44 signature effects');

