// Render action-specific silhouettes with soft edges, a separate accent layer, and a readable release.
const fs=require('fs'),path=require('path'),W=require('war3-model');
const [folder,manifest]=process.argv.slice(2);
const tau=Math.PI*2,cos=Math.cos,sin=Math.sin;
const wrap=b=>b.buffer.slice(b.byteOffset,b.byteOffset+b.byteLength);
const track=rows=>({GlobalSeqId:null,LineType:1,Keys:rows.map(([Frame,...v])=>({Frame,Vector:new Float32Array(v)}))});
function strokes(){
  const vertices=[],uv=[],faces=[];
  function ribbon(points,width,plane='flat'){
    const start=vertices.length/3;
    points.forEach((p,i)=>{
      const before=points[Math.max(0,i-1)],after=points[Math.min(points.length-1,i+1)],t=i/(points.length-1);
      const dx=after[0]-before[0],dy=after[1]-before[1],dz=after[2]-before[2];
      let across=[-dy,dx,0];
      if(plane==='up')across=[-dz*.22,-dz*.62,dx*.22+dy*.62];
      if(Math.hypot(...across)<.001)across=[0,1,0];
      const size=width*(.10+.90*sin(t*Math.PI)**.65)/Math.hypot(...across);
      for(const side of [-1,1]){
        vertices.push(...p.map((v,j)=>v+side*across[j]*size));uv.push(side*.5+.5,.05+t*.90);
      }
      if(i){const j=start+(i-1)*2;faces.push(j,j+1,j+2,j+1,j+3,j+2);}
    });
  }
  const line=(count,width,fn,plane)=>ribbon(Array.from({length:count+1},(_,i)=>fn(i/count)),width,plane);
  return {vertices,uv,faces,line,ribbon};
}
function motif(kind,actor,slot){
  const main=strokes(),glints=strokes(),seed=actor*.72+slot*1.67, v=(actor+slot)%3;
  const polar=(r,a,z)=>[r*cos(a),r*sin(a),z];
  const arc=(r,a,b,z,w=5)=>main.line(32,w,t=>polar(r,a+(b-a)*t,z));
  function mote(x,y,z,s){
    glints.line(8,s*.35,t=>[x,y+(t-.5)*s*2,z+s*sin(t*Math.PI)*.16]);
    glints.line(8,s*.26,t=>[x+(t-.5)*s*.86,y,z+(t-.5)*s*2.4],'up');
  }
  function ring(n,r,z,spread=0){
    for(let j=0;j<n;j++){const a=tau*j/n+seed*.13;arc(r,a,a+tau/n*.78,z+j*spread,4);}
  }
  function spray(n,r,z){
    for(let j=0;j<n;j++){const a=seed+j*2.39996,s=r*(.27+.67*(j+1)/n);mote(cos(a)*s,sin(a)*s,z+sin(j*1.7)*15,4+j%4);}
  }
  function coil(n,r,h,turns,tip){
    for(let j=0;j<n;j++)main.line(44,tip,t=>polar(r*(.66+.36*sin(t*Math.PI))*(1-t*.35),tau*j/n+t*turns+seed*.1,5+t*h));
  }
  function slash(n,r,depth){
    for(let j=0;j<n;j++){
      const a=(j-(n-1)/2)*.42;
      main.line(36,8,t=>[r*(t-.42)*1.65,depth*sin(t*Math.PI*1.1+a)+a*38,16+(j%2?1-t:t)*51+9*sin(t*Math.PI)]);
    }
  }
  if(['sweep','draw','four','claw','hook','lash'].includes(kind)){
    if(kind==='sweep')main.line(48,10,t=>polar(68+16*t,-1.7+3.1*t,17+35*sin(Math.PI*t)));
    if(kind==='hook')main.line(42,8,t=>[54*sin(1.6*Math.PI*t),-42+80*t,18+39*sin(Math.PI*t)]);
    if(kind==='lash')main.line(56,5,t=>[-86+170*t,41*sin(t*7.4)*sin(t*Math.PI),24+36*sin(t*Math.PI)]);
    if(kind==='draw')slash(1,97,37);
    if(kind==='four')slash(4,87,53);
    if(kind==='claw')slash(3,60,25);
    spray(6,65,44);
  }else if(['lunge','tracer','volley','needle','sever'].includes(kind)){
    const n=kind==='volley'?3:kind==='needle'?2:1;
    for(let j=0;j<n;j++)main.line(30,kind==='tracer'?3.4:5,t=>[-90+177*t,7*(j-(n-1)/2)+sin(t*3.2)*j*5,33+9*j-11*t]);
    mote(63,0,25,14);if(kind==='sever')slash(2,53,-31);
  }else if(['bolt','double','storm'].includes(kind)){
    const n=kind==='storm'?6:kind==='double'?2:1;
    for(let j=0;j<n;j++){let a=kind==='storm'?tau*j/6:0,off=kind==='double'?(j-.5)*23:0;
      let pp=Array.from({length:15},(_,k)=>{let t=k/14,x=-70+t*145,y=off+sin(k*4.7+j)*12*sin(t*Math.PI);return [x*cos(a)-y*sin(a),x*sin(a)+y*cos(a),50-18*t+11*sin(k*2.3+j)*sin(t*Math.PI)];});
      main.ribbon(pp,4.8);glints.ribbon(pp.slice(6,12).map((p,k)=>[p[0]+2*k,p[1]+(j%2?-1:1)*k*3,p[2]+k]),2);
    }spray(7,53,37);
  }else if(['rift','rock','ice','flame','burst','palm','pressure'].includes(kind)){
    if(['rift','rock','ice'].includes(kind)){
      let n=kind==='rift'?5:kind==='rock'?4:7;
      for(let j=0;j<n;j++){let a=(kind==='ice'?(j-3)*.24:j*tau/n)+seed*.09;
        main.line(18,6,t=>polar(12+73*t,a+.095*sin(t*18+j),4+t*3));
        const p=polar(42+j%3*8,a,5),h=kind==='ice'?42+j%3*12:kind==='rock'?32:12;
        main.ribbon([p,[p[0]+5*cos(a),p[1]+5*sin(a),p[2]+h*.48],[p[0]+16*cos(a),p[1]+16*sin(a),p[2]+h]],7,'up');
      }
    }else if(kind==='flame'){
      for(let j=0;j<7;j++){let a=j*2.39996;main.line(28,9,t=>[42*cos(a)+11*sin(t*6+j),30*sin(a)+8*cos(t*5+j),4+t*(55+j%3*15)]);}
    }else{
      for(let j=0;j<(kind==='palm'?3:6);j++){let a=kind==='palm'?(j-1)*.39:j*tau/6;
        main.line(24,8,t=>polar(10+78*t,a+.06*sin(t*5),10+24*sin(t*Math.PI)));}
      if(kind==='pressure')ring(3,64,5);
    }spray(7,70,33);
  }else if(['ward','wall','shell','cage','bind','web','thread'].includes(kind)){
    const n=kind==='wall'?4:kind==='web'?7:kind==='thread'?2:kind==='ward'?2:5;
    for(let j=0;j<n;j++){let a=kind==='wall'?(j-1.5)*.40:tau*j/n+seed*.12;
      if(kind==='web'){main.line(16,4,t=>polar(73*t,a,8+7*sin(t*Math.PI)));continue;}
      if(kind==='thread'||kind==='bind'){main.line(32,5,t=>polar(52*(1-.6*t),a+1.7*t,5+68*t));continue;}
      main.line(32,7,t=>polar(56*(.55+.45*sin(t*Math.PI)),a+(t-.5)*.89,8+((kind==='shell'||kind==='cage')?80:65)*sin(t*Math.PI)));
    }if(kind==='web'){ring(7,37,10);ring(7,61,9);}spray(5,44,44);
  }else if(['wing','veil','mist','echo'].includes(kind)){
    if(kind==='wing'){for(let side of [-1,1])for(let j=0;j<5;j++)main.line(22,6,t=>[-18*t-j*5,side*(12+t*(68-j*7)),18+t*(47+j*2)+15*sin(t*Math.PI)]);}
    else for(let j=0;j<3;j++)main.line(42,kind==='mist'?11:6,t=>[(-55+110*t)*cos(j*.75),(-55+110*t)*sin(j*.75)+21*sin(t*4.8+j),11+14*j+15*sin(t*Math.PI)]);
    spray(6,50,39);
  }else if(['pack','swarm','track','drive','escort','rally','horn'].includes(kind)){
    if(kind==='horn'||kind==='rally'){for(let j=0;j<3;j++)arc(28+19*j,-.93,.93,12+4*j,5);}
    else if(kind==='swarm'){for(let j=0;j<9;j++){const a=j*2.39996;main.line(17,4,t=>[48*cos(a)-14+29*t,40*sin(a)+6*sin(t*5+j),15+j%3*11+13*sin(t*Math.PI)]);}}
    else {for(let j=0;j<5;j++){const x=-63+j*29,y=(j%2?1:-1)*16;main.line(17,6,t=>[x-10+t*20,y+6*sin(t*Math.PI),5+(kind==='drive'?12:3)*sin(t*Math.PI)]);}
      if(kind==='escort')arc(38,-.7,1.25,7,4);
    }spray(4,39,17);
  }else if(['mend','cleanse','halo','dawn','calm','vial','drain','blood','coil','pool'].includes(kind)){
    if(kind==='vial'){coil(2,24,45,3.3,5);spray(10,28,42);}
    else if(kind==='blood'||kind==='drain'||kind==='coil'){coil(3,54,68,kind==='drain'?-2.8:2.6,7);spray(5,38,40);}
    else if(kind==='pool'){ring(3,58,5);ring(3,32,8);spray(7,43,14);}
    else {coil(kind==='calm'?2:3,kind==='calm'?24:41,kind==='calm'?40:72,2.3,5);if(kind==='halo'||kind==='dawn')ring(3,34,69);spray(8,40,63);}
  }else if(['grove','leaf','nest'].includes(kind)){
    for(let j=0;j<6;j++){let a=j*tau/6+seed*.12;main.line(24,6,t=>polar(12+37*t,a+.6*t,5+42*sin(t*Math.PI*.8)));
      glints.line(14,5,t=>polar(29+13*t,a+.29+.36*t,30+10*sin(t*Math.PI)));}
  }else if(['lens','duel','mark','sight','seal','script','store','shelter','gate'].includes(kind)){
    if(kind==='gate'||kind==='shelter'){for(let j=0;j<2;j++)main.line(36,6,t=>[-10+j*20,46*cos(Math.PI*t),4+77*sin(Math.PI*t)]);}
    else if(kind==='script'||kind==='store'){
      for(let j=0;j<3;j++)main.line(14,4,t=>[-26+52*t,-16+14*j,8+10*t+j*4]);mote(19,13,31,9);
    }else{
      let n=kind==='duel'?2:4,r=kind==='seal'?46:36;for(let j=0;j<n;j++)arc(r,j*tau/n+.12,j*tau/n+tau/n*.65,kind==='sight'?35:9,4);
      if(kind==='sight'||kind==='lens')for(let j=0;j<4;j++)main.line(12,3,t=>polar(21+13*t,j*tau/4,30));
      else mote(0,0,20,10);
    }spray(4,28,23);
  }else throw new Error(kind);
  if(!glints.faces.length)spray(4,37,32);
  return [main,glints];
}
for(const spec of JSON.parse(fs.readFileSync(manifest))){
  const f=path.join(folder,spec.name),m=W.parseMDX(wrap(fs.readFileSync(f))),base=m.Geosets[0],s=motif(spec.kind,spec.actor,spec.slot);
  m.Geosets=s.map((part,i)=>{
    const v=new Float32Array(part.vertices),norm=new Float32Array(v.length);
    for(let k=2;k<norm.length;k+=3)norm[k]=1;
    return {...base,Vertices:v,Normals:norm,Faces:new Uint16Array(part.faces),VertexGroup:new Uint8Array(v.length/3),Groups:[[0]],TotalGroupsCount:1,MaterialID:0,TVertices:[new Float32Array(part.uv)],MinimumExtent:new Float32Array([-118,-118,-8]),MaximumExtent:new Float32Array([118,118,119]),BoundsRadius:195};
  });
  // The action opens quickly, holds through contact, then fades without an abrupt cut.
  const b=m.Bones[0];m.Bones=[b];b.ObjectId=0;b.Parent=null;b.GeosetId=null;b.GeosetAnimId=null;
  delete b.Rotation;delete b.Translation;
  const intervals=m.Sequences.map(s=>Array.from(s.Interval));
  const [birth,stand,death]=intervals;
  const percent=(iv,p)=>iv[0]+Math.round((iv[1]-iv[0])*p);
  b.Scaling=track([[birth[0],.62,.62,.48],[percent(birth,.34),1,1,.98],[birth[1],1,1,1],[stand[0],1,1,1],[stand[1],1,1,1],[death[0],1,1,1],[death[1],1.14,1.14,1.12]]);
  m.GeosetAnims=s.map((_,i)=>({GeosetId:i,Flags:0,Alpha:track([[birth[0],.04],[percent(birth,i?.32:.17),i?.72:1],[birth[1],i?.66:.88],[stand[0],.86],[stand[1],.80],[death[0],.80],[percent(death,.45),i?.15:.28],[death[1],0]])}));
  const baked=Buffer.from(W.generateMDX(m)),test=W.parseMDX(wrap(baked));
  if(test.Geosets.length!==2||test.Geosets.some(g=>g.Faces.some(n=>n>=g.Vertices.length/3)))throw Error(spec.name);
  fs.writeFileSync(f,baked);
}
