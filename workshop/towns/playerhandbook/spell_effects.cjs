// Build lightweight, directional effect meshes. All three phases play on the same Warcraft rig.
const fs=require('fs'),path=require('path'),W=require('war3-model');
const [input, output, specFile]=process.argv.slice(2);

const tau=Math.PI*2, sin=Math.sin,cos=Math.cos;
const wrap=b=>b.buffer.slice(b.byteOffset,b.byteOffset+b.byteLength);
function mesh(){
  const vert=[],uv=[],idx=[];
  function stroke(points,width){
    const start=vert.length/3;
    for(let j=0;j<points.length;j++){
      const p=points[j],a=points[Math.max(0,j-1)],b=points[Math.min(j+1,points.length-1)],t=j/(points.length-1);
      const dx=b[0]-a[0],dy=b[1]-a[1],norm=Math.hypot(dx,dy)||1;
      const w=width*(.12+.88*Math.pow(sin(Math.PI*t),.57));
      // A billboard-like upper rail makes an upright filament visible from the RTS camera.
      const wx=Math.hypot(dx,dy)<.01?w:-dy*w/norm,wy=Math.hypot(dx,dy)<.01?0:dx*w/norm;
      for(const side of [-1,1]){vert.push(p[0]+wx*side,p[1]+wy*side,p[2]+side*w*.24);uv.push((side+1)/2,t);}
      if(j){const k=start+(j-1)*2;idx.push(k,k+1,k+2,k+1,k+3,k+2);}
    }
  }
  function line(n,w,f){stroke(Array.from({length:n+1},(_,k)=>f(k/n)),w);}
  const polar=(r,a,z)=>[r*cos(a),r*sin(a),z];
  return {line,stroke,polar,vert,uv,idx};
}
function geometry(fam,i){
  const {line,stroke,polar,vert,uv,idx}=mesh(),v=i%3;
  const arc=(r,a,b,z,w)=>line(20,w,t=>polar(r,a+(b-a)*t,z));
  const blade=(a,rad,z)=>line(26,6.5,t=>polar(rad*(.52+t*.56),a+t*1.68,z+52*sin(t*Math.PI)-23*t));
  const sig=(x,y,z,scale)=>{for(let a=0;a<4;a++)line(4,2.7,t=>[x+cos(a*tau/4)*scale*t,y+sin(a*tau/4)*scale*t,z+scale*(1-t)]);};
  if(fam==='shield'){
    for(let j=0;j<3;j++){let a=tau*j/3+v*.17;let p=(side,z,r)=>[cos(a)*r-sin(a)*side,sin(a)*r+cos(a)*side,z];
      stroke([p(0,7,57),p(-26,30,69),p(-25,79,66),p(0,96,60),p(25,79,66),p(26,30,69),p(0,7,57)],5);
      stroke([p(0,13,59),p(0,52,73),p(0,89,60)],3.5);}
  }else if(fam==='cut'){for(let j=0;j<2+v;j++)blade(-1.45+j*.65,74+j*10,32+j*8);}
  else if(fam==='arrow'){for(let j=0;j<1+v;j++){let y=(j-v/2)*21;stroke([[-100,y,52],[-28,y,38],[53,y,30],[75,y,28]],5);stroke([[39,y-14,36],[75,y,28],[39,y+14,36]],4);}}
  else if(fam==='burst'){for(let j=0;j<7+v;j++){let a=tau*j/(7+v);line(10,5,t=>polar(15+95*t,a+.12*sin(4*t),7+28*sin(Math.PI*t)));sig(cos(a)*85,sin(a)*85,12,8);}}
  else if(fam==='root'){for(let j=0;j<5;j++){let a=tau*j/5;line(24,5,t=>polar(73-48*t,a+.85*t+sin(6*t)*.12,4+64*t));line(9,3,t=>polar(55-16*t,a+.22-.48*t,25+30*t));}}
  else if(fam==='renew'){for(let j=0;j<4+v;j++){let a=tau*j/(4+v);line(16,5,t=>polar(28+20*sin(Math.PI*t),a+t*1.5,10+95*t));sig(23*cos(a),23*sin(a),85+j*4,8);}}
  else if(fam==='arc'){for(let j=0;j<3;j++){let y=(j-1)*22;let pts=[];for(let k=0;k<=7;k++)pts.push([-95+25*k,y+sin(k*11+j)*13,47-k*2+cos(k*5+j)*16]);stroke(pts,3.7);}}
  else if(fam==='soul'){for(let j=0;j<3;j++)line(32,5,t=>polar(72*(1-t)+10,tau*j/3+2.15*t,5+82*t));sig(0,0,92,16);}
  else if(fam==='gate'){for(let j=0;j<2;j++)line(32,5,t=>[14*j,cos(t*Math.PI)*(45+12*j),8+sin(t*Math.PI)*(105+12*j)]);arc(49,0,tau,5,3.5);}
  else if(fam==='track'){for(let j=0;j<4;j++){let x=j*35-69,y=(j%2?1:-1)*12;stroke([[x-9,y,4],[x+1,y+3,5],[x+12,y,5]],5);}stroke([[29,-25,6],[63,0,6],[29,25,6]],4);}
  else if(fam==='standard'){for(let j=0;j<2+v;j++){let x=(j-(1+v)/2)*28;stroke([[x,0,3],[x,0,92]],3.5);stroke([[x,0,91],[x+26,3,79],[x,0,64]],5);}arc(42,.2,2.9,4,3);}
  else if(fam==='rain'){for(let j=0;j<7;j++){let a=j*2.4;line(8,3.8,t=>[cos(a)*63+32*(1-t),sin(a)*54,8+(1-t)*(74+j*6)]);}}
  else if(fam==='lens'){arc(55,0,tau,14,3);line(20,4,t=>[-56+112*t,27*sin(Math.PI*t),29]);line(20,4,t=>[-56+112*t,-27*sin(Math.PI*t),29]);sig(0,0,28,17);}
  else if(fam==='wings'){for(let side of [-1,1])for(let j=0;j<4;j++)line(12,4.8,t=>[-40*t+j*7,side*(8+t*(48+j*7)),24+t*(45-j*7)+18*sin(Math.PI*t)]);}
  else if(fam==='seal'){for(let j=0;j<3;j++)arc(34+j*9,j*.92,j*.92+4.4,10+j*7,3);sig(0,0,22,20);}
  else throw Error(fam);
  return {vert,uv,idx};
}
module.exports={geometry,mesh};
if(require.main===module){
const specs=JSON.parse(fs.readFileSync(specFile));
let triangles=0;
for(const [i,sp] of specs.entries()){
  const name='V'+String(i).padStart(2,'0')+'.mdx', m=W.parseMDX(wrap(fs.readFileSync(path.join(input,name)))),g=m.Geosets[0],d=geometry(sp,i);
  g.Vertices=new Float32Array(d.vert);g.Faces=new Uint16Array(d.idx);g.VertexGroup=new Uint8Array(d.vert.length/3);
  g.TVertices=[new Float32Array(d.uv)];g.Normals=new Float32Array(d.vert.length);for(let n=2;n<g.Normals.length;n+=3)g.Normals[n]=1;
  const track=(rows)=>({GlobalSeqId:null,LineType:1,Keys:rows.map(([Frame,...v])=>({Frame,Vector:new Float32Array(v)}))});
  const group=['track','cut','arrow','arc','rain'].includes(sp);
  m.Bones[0].Rotation=track([[0,0,0,0,1],[1450,0,0,0,1]]);
  const s=group?[.68,1.08,1.0]:[.36,1.14,1.0];
  m.Bones[0].Scaling=track([[0,s[0],s[0],.22],[130,s[1],s[1],.96],[380,1,1,1],[460,1,1,1],[780,1,1,1],[800,1,1,1],[1120,1.07,1.07,1.04],[1450,1.13,1.13,1.08]]);
  m.GeosetAnims=[{GeosetId:0,Flags:0,Alpha:track([[0,.1],[65,.96],[240,.83],[450,.78],[460,.78],[780,.72],[800,.72],[1050,.33],[1450,0]])}];
  const result=Buffer.from(W.generateMDX(m)),check=W.parseMDX(wrap(result));
  if(check.Geosets[0].Faces.some(k=>k>=d.vert.length/3)||d.vert.some(a=>!Number.isFinite(a))||!check.GeosetAnims.length)throw Error(name);
  fs.writeFileSync(path.join(output,name),result);triangles+=d.idx.length/3;
}
console.log(specs.length+' animated effects, '+triangles+' total triangles');


}
