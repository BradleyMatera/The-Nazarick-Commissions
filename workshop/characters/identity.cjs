const {Surface,add,mul,sub,cross,norm}=require('./surface.cjs'),{kit}=require('./sculpt.cjs');
const tau=2*Math.PI;
module.exports=function({d,m,B,head,chest,hand,pelvis,hp,cp,gp,H,human,pal,cloth,mat,surface}){
 let deco=new Surface(),silk=new Surface(),hair=new Surface();let {rod,ball,ribbon,blade}=kit(deco),idx=d.index,isCourt=d.group==='court',maid=isCourt&&idx>=8&&idx<=13,al=d.raw==='N000',coc=d.raw==='N001',shall=d.raw==='E003';
 const hi=H,ht=hp[2],a=(p,x,y,z)=>add(p,[x,y,z]),pi=Math.PI;
 function sweep(s,bone,color,pts,widths,thick=.5,n=9){let rings=[];for(let k=0;k<pts.length;k++){let tangent=norm(sub(pts[Math.min(k+1,pts.length-1)],pts[Math.max(0,k-1)])),axis=norm(cross(tangent,Math.abs(tangent[0])>.88?[0,1,0]:[1,0,0])),axis2=cross(tangent,axis);rings.push(Array.from({length:n},(_,j)=>add(pts[k],add(mul(axis,Math.cos(tau*j/n)*widths[k]),mul(axis2,Math.sin(tau*j/n)*widths[k]*thick)))))}
  for(let k=0;k<rings.length-1;k++)for(let j=0;j<n;j++){let start=s.uv.length;s.face([rings[k][j],rings[k][(j+1)%n],rings[k+1][(j+1)%n],rings[k+1][j]],bone,color);for(let q=0;q<4;q++){s.uv[start+q*2]=(color+.15+.68*((j+(q===1||q===2?1:0))/n))/8;s.uv[start+q*2+1]=.06+.88*(k+(q>1?1:0))/(rings.length-1)}}
 }
 function chain(b,c,pts,rads){sweep(deco,b,c,pts,rads,1,10)}
 function feather(b,c,start,end,w){let vec=sub(end,start),m=add(start,mul(vec,.52)),axis=norm(cross(vec,[1,0,.05]));for(let k=0;k<8;k++){
   let t=k/8,tt=(k+1)/8,p=add(start,mul(vec,t)),v=add(start,mul(vec,tt)),sw=w*Math.sin(pi*t)**.76,ew=w*Math.sin(pi*tt)**.76;for(let side of [-1,1]){
    deco.face([p,add(add(p,mul(axis,sw*side)),[-1,0,1]),add(add(v,mul(axis,ew*side)),[-1,0,1]),v],b,c);
    if(k>0&&k<7)rod(b,c,p,add(add(v,mul(axis,sw*side*.9)),[-.4,0,0]),.32,.09,4)
   }}
  chain(b,c,[start,m,end],[.9,.62,.1])}
 if(human){
  // Tapered tresses lie on a continuous skull cap; the visible part and fringe are independent of the facial painting.
  let center=a(hp,-.1*hi,0,.48*hi),rY=hi*.87,rX=hi*.93;
  let bald=d.cut==='bald'||d.rig==='acolyte'&&d.group==='scene',hood=d.cut==='hood'||d.raw==='tU18',long=d.longhair||shall,part=d.female?.31:-.27;
  if(!bald&&!hood){
   let at=(angle,t)=>{let end=.05+.44*Math.cos(angle),phi=pi/2*(1-t)+end*t;return a(center,-.20*hi+rX*Math.cos(phi)*Math.cos(angle),rY*Math.cos(phi)*Math.sin(angle),hi*1.075*Math.sin(phi))};
   for(let k=0;k<32;k++)for(let j=0;j<8;j++){let aa=k*tau/32,ab=(k+1)*tau/32;hair.face([at(aa,j/8),at(aa,(j+1)/8),at(ab,(j+1)/8),at(ab,j/8)],head,2)}
   for(let k=0;k<34;k++){let aa=k*tau/34,side=Math.sin(aa),rear=.5-.5*Math.cos(aa),end=long?hi*(.18+3.8*rear):hi*(.18+.83*rear),root=at(aa,.37),mid=at(aa,.9),tip=a(mid,-hi*(.12+.39*rear),side*hi*.045,-end*(.88+.18*Math.cos(k*2.1)));
    let bend=a(mid,-.22*hi,side*.14*hi,-end*.52);sweep(hair,head,k%6===2?0:2,[root,mid,bend,tip],[.12*hi,.205*hi,.145*hi,.016*hi],.35,7)}
   for(let k=-4;k<=4;k++){let t=k/4,root=a(center,-.2*hi,(t*.5+part)*hi,.95*hi);sweep(hair,head,2,[root,a(center,.46*hi,(t*.61+part*.4)*hi,.79*hi),a(center,.79*hi,t*.66*hi,.40*hi),a(center,.81*hi,(t*.67-.13)*hi,.18*hi-Math.abs(t+.2)*.08*hi)],[.06*hi,.14*hi,.12*hi,.007*hi],.36,7)}
  }
  for(let side of [-1,1]){let p=a(hp,.68*hi,side*(.325*hi),.47*hi);
   if(!['tU18','nzB6'].includes(d.raw)){ball(head,6,p,[hi*.13,hi*.21,hi*.112]);ball(head,al?5:0,a(p,.10*hi,0,.012*hi),[hi*.055,hi*.098,hi*.095]);ball(head,6,a(p,.152*hi,-.031*hi,.049*hi),[.09,.14,.13]);chain(head,2,[a(p,-.02*hi,-side*.16*hi,.18*hi),a(p,.02,0,.21*hi),a(p,-.06*hi,side*.23*hi,.16*hi)],[.026*hi,.042*hi,.013*hi])}
   if(al){chain(head,6,[a(hp,.1*hi,side*.61*hi,1.24*hi),a(hp,-.25*hi,side*1.05*hi,1.33*hi),a(hp,-.63*hi,side*1.3*hi,1.36*hi),a(hp,-.89*hi,side*1.39*hi,1.64*hi),a(hp,-.95*hi,side*1.38*hi,1.9*hi)],[.22*hi,.19*hi,.135*hi,.08*hi,.01*hi]);}
   if(isCourt&&[1,2].includes(idx)||d.cut==='elf')chain(head,1,[a(hp,0,side*.72*hi,.4*hi),a(hp,-.35*hi,side*1.1*hi,.57*hi),a(hp,-.7*hi,side*1.53*hi,.73*hi)],[.23*hi,.14*hi,.015*hi]);
   if(maid){for(let k=0;k<6;k++){let u=k/6;ball(head,6,a(center,-.04*hi,side*u*.71*hi,(1.13-.38*u*u)*hi),[.16*hi,.14*hi,.10*hi])}}
  }
  if(d.raw==='EM03'){deco.face([a(hp,.79*hi,-.45*hi,.62*hi),a(hp,.85*hi,-.13*hi,.62*hi),a(hp,.86*hi,-.15*hi,.35*hi),a(hp,.77*hi,-.44*hi,.33*hi)],head,0)}
  if(d.cut==='beard'||['H000','NZ24'].includes(d.raw)){for(let k=-6;k<=6;k++){let t=k/6;let p=a(hp,.52*hi,hi*t*.54,-.16*hi);sweep(hair,head,2,[p,a(p,-.10*hi,0,-.20*hi),a(p,-.20*hi,-t*.12*hi,-(.38+.51*(1-t*t))*hi)],[.13*hi,.14*hi,.012*hi],.54,7)}}
 }
 // Fit the custom front panels to the actual cuirass or gown perimeter; preserve native boots, cuffs, seams and skin.
 let torso=m.Geosets.find(g=>!g.LevelOfDetail&&/main/.test(g.Name)),points=torso?.Vertices||[],waist=Array.from(m.PivotPoints[pelvis])[2],chestZ=cp[2],neck=hp[2]-hi*.78;
 if(waist>chestZ-3||waist<chestZ*.47)waist=chestZ*.81;
 let civilian=d.group==='worker',dress=al||shall||maid||d.gear==='crown'||d.raw==='tU18',lower=dress?(al?.085:shall?.14:maid?.32:.18)*ht:waist*.80,skirtBones=m.Bones.filter(b=>/skirt.*(bind|jnt)|cape.*jnt/i.test(b.Name));
 let rx=ht*(d.female?.10:.13),ry=ht*(d.female?.155:.18);
 if(human&&cloth!==pal){
  let zs=[lower,lower+.045*ht,lower+(waist-lower)*.5,waist,waist+(chestZ-waist)*.55,chestZ,neck];
  let rings=zs.map((z,i)=>{let r=[];for(let k=0;k<=36;k++){let a0=k*tau/36,ca=Math.cos(a0),sa=Math.sin(a0),natural=Math.hypot(rx*ca,ry*sa);
    let radius=natural*(i<3&&dress?1.08+.18*(3-i):i===3?.82:i===4?.91:.95);
    let maximum=(i<3&&dress?1.95:1.47)*natural,visible=[];
    for(let n=0;n<points.length;n+=3){let x=points[n]-cp[0],y=points[n+1]-cp[1],rr=Math.hypot(x,y);if(Math.abs(points[n+2]-z)>ht*.032||rr>maximum||rr<radius*.5)continue;if((x*ca+y*sa)/(rr||1)>.968)visible.push(rr)}
    if(visible.length){visible.sort((x,y)=>x-y);radius=Math.max(radius,visible[Math.floor((visible.length-1)*.91)])}
    let fold=(i<3&&dress?.055:.013)*Math.cos(a0*(maid?13:9)+.28*i),x=cp[0]+ca*(radius+1.0)*(1+fold),y=cp[1]+sa*(radius+1.0)*(1+fold),zz=z+(i<2?1.55*Math.sin(3*a0+.4*d.index):0);r.push([x,y,zz])}return r});
  for(let n=1;n<rings.length;n++)for(let k=0;k<36;k++){
   let pts=[rings[n-1][k],rings[n-1][k+1],rings[n][k+1],rings[n][k]],start=silk.uv.length,avg=pts[0],b=n<=3?pelvis:chest;
   if(n<=3&&dress&&skirtBones.length){let nearest=skirtBones.slice().sort((a,c)=>Math.hypot(...sub(m.PivotPoints[a.ObjectId],avg))-Math.hypot(...sub(m.PivotPoints[c.ObjectId],avg)))[0];b=nearest.ObjectId}
   silk.face(pts,b,0);for(let t=0;t<4;t++){let angle=tau*(k+(t===1||t===2?1:0))/36;silk.uv[start+t*2]=Math.cos(angle)>=0?.5-.46*Math.sin(angle):.945-.07*Math.abs(Math.cos(angle));silk.uv[start+t*2+1]=[.99,.91,.72,.56,.39,.21,.015][n-(t<2?1:0)]}
   if((n===1&&dress||n===4)&&k%2===0)rod(b,5,pts[0],pts[1],.47,.44,5)
  }
 }
 if(al){for(let d0 of [-1,1])for(let k=0;k<22;k++){let t=k/21,p=a(cp,-ht*.09,d0*ht*(.09+.12*t),ht*(-.14+.12*t)),tip=a(p,-ht*(.15+.1*t),d0*ht*(.17+.27*t),ht*(-.26+.51*t));feather(pelvis,k%4?0:2,p,tip,ht*(.036+.012*t))}}
 if(coc){
   let p=[hp[0]+3,0,hp[2]],sz=ht;
   ball(head,3,p,[sz*.109,sz*.118,sz*.108]);
   for(let sg of [-1,1]){
    ball(head,4,a(p,sz*.082,sg*sz*.062,sz*.013),[sz*.038,sz*.048,sz*.022]);
    chain(head,4,[a(p,4,sg*4,9),a(p,1,sg*8,16),a(p,-4,sg*10,29)],[2.8,2.1,.29]);
    chain(head,7,[a(p,9,sg*10,-3),a(p,16,sg*13,-7),a(p,24,sg*6,-2)],[4.1,2.9,.25]);
    for(let k=0;k<5;k++){let zz=cp[2]-k*7;ball(chest,k%2?3:4,[cp[0]+14,sg*(11-k),zz],[11,14-k*.7,5.3]);}
   }
   for(let k=0;k<5;k++){let v=a(cp,-11,0,10-k*8);chain(chest,4,[v,a(v,-6,0,2),a(v,-14,0,8)],[4.1,2.7,.18]);}
  } 
 if(d.raw==='NZ05'){let h=hi;ball(head,1,a(hp,h*.8,0,h*.12),[h*.82,h*.61,h*.41]);ball(head,0,a(hp,h*1.52,0,h*.24),[h*.21,h*.34,h*.17]);for(let sg of [-1,1])chain(head,2,[a(hp,0,sg*h*.62,h),a(hp,-h*.2,sg*h*.92,h*.4),a(hp,-h*.38,sg*h*.86,-h*.41)],[h*.39,h*.36,h*.08]);}
 if(d.raw==='NZ11'){let sn=a(hp,31,0,-8);for(let sg of [-1,1]){ball(head,6,a(sn,3,sg*2.5,-5),[2.7,2.2,6.8]);for(let k=0;k<4;k++)chain(head,6,[a(sn,0,sg*5,-k),a(sn,0,sg*18,k-4),a(sn,-3,sg*(28+k*2),k*2-5)],[.55,.36,.08]);}let t=a(cp,-54,0,-17);chain(pelvis,7,[t,a(t,-21,0,5),a(t,-37,6,19),a(t,-46,13,32),a(t,-54,18,29)],[7,6,4,2,.3]);}
 if(d.raw==='NZ07'){for(let k=-3;k<=3;k++){let t=k/3,p=a(hp,7,t*4,1);chain(head,4,[p,a(p,5,t*2,-4),a(p,7,t*3,-9),a(p,4,t*5,-14)],[2,1.8,1.2,.21]);}}
 if(coc){for(let side of [-1,1]){let arm=B(side<0?/bone_hand_right/:/bone_hand_left/,chest);let h=Array.from(m.PivotPoints[arm]),start=a(cp,-ht*.03,side*.09*ht,-ht*.04),el=a(cp,-ht*.10,side*.23*ht,-ht*.13),p=a(cp,.035*ht,side*.3*ht,-ht*.19);chain(chest,3,[start,el,p],[.041*ht,.033*ht,.022*ht]);blade(chest,6,p,a(p,.27*ht,side*.16*ht,.20*ht),ht*.024);blade(arm,7,h,a(h,.26*ht,side*.19*ht,.36*ht),ht*.033);for(let k=0;k<6;k++)feather(chest,4,a(cp,-5,side*(12+k),3+k*2),a(cp,-14,side*(26+k),19+k*3),4.1);chain(head,4,[hp,a(hp,9,side*13,5),a(hp,17,side*16,2),a(hp,22,side*9,8)],[5,3.5,2.4,.3]);} }
 let weapon=d.gear;
 if(al||shall||maid||d.cut==='goblin'&&d.gear==='shield'){let p=gp;
  if(al||shall||['rod','staff','rifle','broom','lance','crook'].includes(weapon)){
   if(weapon==='rifle'){chain(hand,0,[a(p,-8,0,-1),p,a(p,23,0,2),a(p,44,0,2)],[4.4,4.1,2.8,1.9]);rod(hand,7,a(p,17,-1,3),a(p,45,-1,3),1.1,1);ball(hand,4,a(p,9,0,7),[4,1.8,2.5]);}
   else {let top=a(p,7,0,ht*.48);chain(hand,7,[a(p,-3,0,-ht*.29),p,top],[1.6,1.5,1.8]);if(al){for(let side of [-1,1]){let a1=a(top,1,side*9,3),a2=a(top,4,side*17,15),a3=a(top,2,side*15,-5),a4=a(top,0,side*4,-9);deco.face([top,a1,a2,a3,a4],hand,7);rod(hand,5,a2,a3,.8,.65)}}else if(shall)chain(hand,4,[top,a(top,0,0,7),a(top,1,0,ht*.28)],[4.2,6.4,.16]);else ball(hand,5,top,[4,4,6]);}
  }else if(weapon==='gauntlets'||weapon==='fists'){for(let dd of [-1,1]){let b=B(dd>0?/bone_hand_left/:/bone_hand_right/,hand),v=Array.from(m.PivotPoints[b]);ball(b,7,v,[4.4,4.7,4.2]);for(let k=0;k<4;k++)ball(b,5,a(v,2.4,dd*(k-1.5)*1.25,-2),[1.65,.8,1.1])}}
 }
 if(d.raw==='E002'){let p=a(cp,-3,0,-ht*.17);let ps=[p];for(let k=1;k<=10;k++)ps.push(a(p,-k*ht*.034,Math.sin(k*.38)*6,k*.4-Math.sin(k*.3)*5));chain(pelvis,7,ps,ps.map((_,k)=>3.4-.30*k))}
 if(d.raw==='tU18'||d.raw==='nzB6'){ball(head,6,a(hp,.65*hi,0,.42*hi),[.41*hi,.69*hi,.79*hi]);for(let sg of [-1,1]){let p=a(hp,1.01*hi,sg*.29*hi,.50*hi);chain(head,0,[a(p,0,-sg*.11*hi,.03*hi),p,a(p,-.07*hi,sg*.18*hi,.11*hi)],[.035*hi,.10*hi,.025*hi])}}
 surface(hair,pal);surface(silk,cloth);surface(deco,pal)
}

