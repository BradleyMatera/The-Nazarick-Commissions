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
 if(giant){for(let k=0;k<5;k++)orb([7,0,48+k*8],[11+k*.7,14+k*1.5,5],k%2?4:7);for(let sg of [-1,1]){arm(sg,sg<0?3:4,[0,sg*sh,78],[1,sg*(sh+10),62],[12,sg*(sh+16),52],1.18,true);arm(sg,sg<0?1:2,[-5,sg*22,66],[-12,sg*34,56],[1,sg*43,45],1.01,true);}}
 else for(let sg of [-1,1])arm(sg,sg<0?3:4,[0,sg*sh*.93,77],[2,sg*(sh+3),63],[9,sg*(sh+5),52],(gob?.84:j===27&&sg<0?1.85:1.)*w,[8,11,36].includes(j));
 b=5;orb([2,0,headZ],[mush?9:11*w,12*w,small?13:15],skin);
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
module.exports={dress,livery};

