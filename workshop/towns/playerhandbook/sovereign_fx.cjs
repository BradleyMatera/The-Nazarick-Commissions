// Give world-tier casts a moving, readable focal shape inside a quieter version of their seal.
const fs=require('fs'),path=require('path'),W=require('war3-model'),{geometry,mesh}=require('./spell_effects.cjs');
const [input,output]=process.argv.slice(2),tau=Math.PI*2,sin=Math.sin,cos=Math.cos;
const mapping=[
'heart','wail','cut','clock','rift','sun','arc','blast','pillar','horns','root','spears','clock','track','gate','well',
'bones','crown','horns','blast','spears','arc','well','rain','cut','shield','shield','heart','soul','standard','cyclone','bones',
'wings','gate','cage','soul','sun','shield','wail','burst'];
const school=['shield','arrow','root','cut','sun','soul','burst','lens','shield','track','arc','wings','soul','standard'];
function newShape(key,i){
  const {line,stroke,polar,vert,uv,idx}=mesh();
  const ring=(r,z,w,start=0,end=tau)=>line(48,w,t=>polar(r,start+(end-start)*t,z));
  if(key==='heart'){
    for(const angle of [0,Math.PI/3,2*Math.PI/3])line(60,4.3,t=>{let a=t*tau,y=3.1*16*sin(a)**3,z=75+3.1*(13*cos(a)-5*cos(2*a)-2*cos(3*a)-cos(4*a));return [cos(angle)*y,sin(angle)*y,z];});
    for(let j=0;j<4;j++)line(16,3,t=>polar(69-40*t,j*tau/4+t*.6,10+80*t));
  }else if(key==='clock'){
    ring(64,15,3.5);for(let j=0;j<12;j++){let a=j*tau/12;stroke([polar(48,a,16),polar(61,a,16)],j%3?2:4);}
    stroke([[-10,-8,18],[0,0,20],[38,27,20]],4);stroke([[0,0,20],[-23,23,20]],5);
  }else if(key==='rift'){
    for(let j=0;j<3;j++)line(15,5-j,t=>[-100+t*195,10*sin(t*Math.PI*3)+6*j,110-94*t+7*j]);
  }else if(key==='sun'||key==='blast'){
    for(let j=0;j<10;j++){let a=tau*j/10;line(18,4.1,t=>polar(9+(78+(j%2)*15)*t,a+.12*t,48+27*sin(t*Math.PI)-33*t));}
    for(let j=0;j<3;j++)ring(25+j*11,43+9*j,3);
  }else if(key==='pillar'||key==='spears'){
    const n=key==='pillar'?6:3;
    for(let j=0;j<n;j++){let a=tau*j/n,r=key==='pillar'?23:38;
      line(18,6.8,t=>polar(r+(key==='pillar'?9:30)*t,a,10+145*t));
      stroke([polar(r-8,a,42),polar(r,a,9),polar(r+8,a,42)],4);}
    if(key==='pillar')ring(65,6,4);
  }else if(key==='well'||key==='cyclone'){
    for(let j=0;j<3;j++)line(68,5,t=>polar(10+68*t,tau*j/3+tau*t*1.22,key==='well'?12+19*t:10+105*t));
  }else if(key==='cage'||key==='bones'||key==='horns'||key==='crown'){
    const n=key==='cage'?7:5;
    for(let j=0;j<n;j++){let a=j*tau/n;line(18,5,t=>polar((key==='cage'?39:21)+sin(t*Math.PI)*30+(key==='horns'?35*t:0),a+sin(t*2)*.32,5+85*t));
      if(key==='bones')line(13,3,t=>polar(38-18*t,a+.2+t*.59,38+t*22));}
    if(key==='crown')ring(31,20,4);
  }else if(key==='wail'){
    for(let j=0;j<4;j++)line(26,4,t=>[j*22-24,cos(t*Math.PI)*(.5+j*.22)*55,32+sin(t*Math.PI)*(.5+j*.23)*61]);
  }else return geometry(key,i);
  return {vert,uv,idx};
}
const track=rows=>({LineType:1,GlobalSeqId:null,Keys:rows.map(([Frame,...v])=>({Frame,Vector:new Float32Array(v)}))});
const wrap=b=>b.buffer.slice(b.byteOffset,b.byteOffset+b.byteLength);
fs.mkdirSync(output,{recursive:true});
for(const name of fs.readdirSync(input).filter(n=>n.endsWith('.mdx'))){
  const id=name.slice(0,-4),k=id.startsWith('Az')?Number(id[2])*4+Number(id[3]):Number(id.slice(2))+(id.startsWith('Am')?8:0);
  const key=id==='AzBK'?'lens':id==='AzGT'?'gate':id.startsWith('Az')?mapping[k]:school[k];
  const m=W.parseMDX(wrap(fs.readFileSync(path.join(input,name)))),g=structuredClone(m.Geosets[0]),d=newShape(key,Number.isFinite(k)?k:0);
  const mat=structuredClone(m.Materials[0]);mat.Layers[0].TextureID=m.Textures.length;mat.Layers[0].Alpha=1;
  m.Textures.push({Image:'CourtFX\\V06.blp',Flags:0});m.Materials.push(mat);
  g.MaterialID=m.Materials.length-1;g.Vertices=new Float32Array(d.vert);g.Normals=new Float32Array(d.vert.length);for(let i=2;i<d.vert.length;i+=3)g.Normals[i]=1;
  g.Faces=new Uint16Array(d.idx);g.TVertices=[new Float32Array(d.uv)];g.VertexGroup=new Uint8Array(d.vert.length/3);g.Groups=[[1]];g.TotalGroupsCount=1;
  m.Geosets.push(g);
  m.Bones.push({Name:'Cast silhouette',ObjectId:1,Flags:256,GeosetId:1,GeosetAnimId:null,
    Scaling:track([[0,.23,.23,.15],[125,1.07,1.07,1.13],[360,.98,.98,1],[750,1,1,1],[1190,1.035,1.035,1.05],[2000,1,1,1],[2100,1,1,1],[2400,1.08,1.08,1.1]])});
  m.PivotPoints.push(new Float32Array([0,0,0]));
  m.GeosetAnims=[{GeosetId:0,Flags:0,Alpha:track([[0,.18],[320,.32],[2000,.27],[2100,.25],[2400,0]])},
    {GeosetId:1,Flags:0,Alpha:track([[0,.18],[115,1],[400,.9],[1200,.82],[2000,.74],[2100,.74],[2400,0]])}];
  const b=Buffer.from(W.generateMDX(m)),test=W.parseMDX(wrap(b));if(test.Geosets.length!==2||test.Bones.length!==2||test.PivotPoints.length!==2)throw Error(name);
  fs.writeFileSync(path.join(output,name),b);
}

