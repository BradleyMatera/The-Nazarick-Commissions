const fs=require('fs'),path=require('path'),W=require('war3-model');
const {Surface,F,add,sub,mul,norm}=require('./surface.cjs'),{kit,city}=require('./sculpt.cjs'),{regalia}=require('./court.cjs');
const dir=path.join(__dirname,'payload'),rows=JSON.parse(fs.readFileSync(path.join(__dirname,'cast.json'))),tau=2*Math.PI;
function read(file){let b=fs.readFileSync(file);return W.parseMDX(b.buffer.slice(b.byteOffset,b.byteOffset+b.byteLength))}
function write(m,file){let bytes=W.generateMDX(m),test=W.parseMDX(bytes);if(!test.Geosets.length||test.Geosets.some(g=>!g.Faces.length||!g.Vertices.every(Number.isFinite)||Math.max(...g.Faces)>=g.Vertices.length/3))throw Error(file);fs.writeFileSync(path.join(dir,'Cast',file+'.mdx'),Buffer.from(bytes))}
function mat(m,img,additive=false){let k=m.Textures.length;m.Textures.push({Image:img,Flags:0});let l={...m.Materials[0].Layers[0],TextureID:k,Shading:additive?17:16,FilterMode:additive?3:0,Alpha:1};m.Materials.push({Layers:[l],PriorityPlane:0,RenderMode:0});return m.Materials.length-1}
function mask(row,template,material){let s=new Surface();function pt(u,v){let a=(u-.5)*2.60,b=(.49-v)*2.35;return [2.8+12.0*Math.cos(a)*Math.cos(b),12.7*Math.sin(a)*Math.cos(b),98+14.8*Math.sin(b)]}
 for(let y=0;y<10;y++)for(let x=0;x<12;x++){let uv=[[x/12,y/10],[x/12,(y+1)/10],[(x+1)/12,(y+1)/10],[(x+1)/12,y/10]],start=s.uv.length;s.face(uv.map(a=>pt(...a)),5,1);uv.forEach(([u,v],k)=>{s.uv[start+2*k]=.13+.74*u;s.uv[start+2*k+1]=.10+.85*v})}return s.geo(template,material)}
const poses={
 guard:[[2,7,-8,-37,-31,5],[-9,19,-18,-111,-59,-11],[12,-13,21,-22,-83,9]],
 missile:[[-8,-6,5,-50,-30,4],[-11,-20,18,-93,-85,-6],[15,17,-13,-48,-26,14]],
 heal:[[6,4,-5,-27,-20,11],[18,12,-12,-72,-59,25],[9,7,-8,-48,-41,12]],
 blade:[[-11,13,-11,-86,19,-10],[-19,18,-16,-117,10,-17],[23,-18,15,25,-64,21]],
 chant:[[-5,5,-8,-49,-29,-12],[-12,9,-11,-103,-90,-21],[13,-8,12,-55,-27,16]],
 punch:[[-9,14,-12,28,-46,-7],[-17,16,-18,53,-71,-11],[19,-19,20,-83,19,12]],
 stalk:[[9,-13,12,-32,16,15],[15,-21,20,-55,32,25],[-10,14,-18,-85,-15,-21]]
};
function style(row,slot){
 const g=row.gear,a=row.arts?.[slot]||'';if(['heal','mana','supply'].includes(a))return 'heal';
 if(['ward','guard','field'].includes(a))return 'guard';if(['shot','volley','reveal'].includes(a))return 'missile';
 if(['six','strike','fan'].includes(a))return 'blade';if(a==='slow')return 'chant';
 if(['rifle','whip','needle','trail'].includes(g))return slot?'missile':'stalk';
 if(['fists','heavyarm','gauntlets','boulder','beetle'].includes(g))return slot?'guard':'punch';
 if(['halberd','lance','fourblades','frostblade','shears','cleaver','fang'].includes(g))return slot?'blade':'guard';
 return slot?'chant':(['crook','basket','flask','broom','vial'].includes(g)?'heal':'stalk')
}
function quat(axis,degrees){let a=degrees*Math.PI/360;return new F([...norm(axis).map(v=>v*Math.sin(a)),Math.cos(a)])}
function animate(m,row){
 for(let slot=0;slot<2;slot++){let st=23000+slot*1600,end=st+1100,seq=structuredClone(m.Sequences[3]);seq.Name=slot?'Spell Special Two':'Spell Special One';seq.Interval=new Uint32Array([st,end]);seq.NonLooping=true;m.Sequences.push(seq);
 let pose=poses[style(row,slot)],individual=(row.index%7-3)*.032;
 for(let [i,bone] of m.Bones.entries()){if(!bone.Rotation)continue;let part=i<6?i:3+i%2,ang=[0,...pose.map(p=>p[part]),0],sag=part===3?-1:1,axis=[part>=3?.13*sag:.02,.92,part<3?.12:style(row,slot)==='blade'?.81*sag:.27*sag];
 for(let [k,off] of [0,225+row.index%5*12,485+row.index%4*15,690+row.index%8*11,1100].entries())bone.Rotation.Keys.push({Frame:st+off,Vector:quat(axis,ang[k]*(1+individual))})}}
}
function bounds(m){let a=[1e4,1e4,1e4],b=[-1e4,-1e4,-1e4];for(const g of m.Geosets){for(let k=0;k<g.Vertices.length;k++){let j=k%3;a[j]=Math.min(a[j],g.Vertices[k]);b[j]=Math.max(b[j],g.Vertices[k])}}return [a,b]}
const fxsrc=path.join('depths/work/Depths/Art1.mdx');
function effect(row,slot){
 let m=read(fxsrc),s=new Surface(),{rod,ball,blade,ring,ribbon}=kit(s),id=row.index,p=row.group==='court'?row.moves[slot]:row.arts[slot];
 let style=p,kind=style==='six'||/six|slash|marked|line|cut|slash|strike|shove/i.test(p)?'blades':/heal|rescue|mend|restore|mana|purge/.test(p)?'heal':/ward|shield|guard|field|brace|intercept|barrier/.test(p)?'ward':/shot|volley|rifle|fire|sight|reveal|flare/.test(p)?'flare':/bind|slow|root|cripple|pull/.test(p)?'bind':/supply|levy|horn|anchor|recall|stores/.test(p)?'standard':'burst';
 let theme=row.group==='court'?['wing','leaf','leaf','ice','fire','blood','fist','mask','fist','sun','bolt','bolt','drop','insect'][id]:'';
 let sides=3+(id+slot)%4,sz=31+((id*3+slot*7)%17),tilt=(id*.227+slot*.48);
 for(let k=0;k<sides;k++){let a=tilt+k*tau/sides,pt=(r,z,delta=0)=>[r*Math.cos(a+delta),r*Math.sin(a+delta),z],c=3+k%4;
  if(kind==='ward'){s.face([pt(sz,10,-.25),pt(sz,10,.25),pt(sz*.9,45,.22),pt(sz*.78,56),pt(sz*.9,45,-.22)],0,c);rod(0,6,pt(sz,11,-.25),pt(sz*.78,56),1.35,.4)}
  else if(kind==='heal'){ribbon(0,c,[pt(sz,9),pt(sz*.85,23,.12),pt(sz*.6,40,.32),pt(sz*.47,58,.53)],[1.1,3.8,2.2,.2],[-Math.sin(a),Math.cos(a),0]);ball(0,6,pt(sz*.75,34,.20),[2,2,3.2]);}
  else if(kind==='blades'){let p0=pt(sz,12),p1=pt(sz*.9,36,.46),p2=pt(sz*.55,57,.76);s.face([p0,p1,p2,pt(sz*.85,36,.37)],0,c);rod(0,6,p0,p1,1.3,.72)}
  else if(kind==='bind'){let last=pt(sz,6);for(let n=1;n<=6;n++){let v=pt(sz*(1-n*.08),6+n*6,n*.20);rod(0,c,last,v,2.4-n*.2,1.9-n*.18);last=v}}
  else if(kind==='standard'){ribbon(0,c,[pt(sz*.74,8),pt(sz*.7,28),pt(sz*.66,61)],[.6,3.6,.3]);s.face([pt(sz*.67,50),pt(sz,55,.15),pt(sz*.69,41)],0,6)}
  else{let a1=pt(9,13),b=pt(sz*.65,26,.10),v=pt(sz+7,42+(k%2)*12,-.09);rod(0,c,a1,b,1.4,3.1);rod(0,c,b,v,3.1,.12)}
  if(theme==='wing'||theme==='leaf'||theme==='insect'){s.face([pt(9,25),pt(sz*.6,39,.2),pt(sz,52,.45),pt(sz*.67,34,.33)],0,theme==='wing'?2:4)}
  if(theme==='ice'||theme==='blood'){let v=pt(sz*.48,12);rod(0,4,v,pt(sz*.55,26),2.5,4);rod(0,6,pt(sz*.55,26),pt(sz*.6,46),4,.1)}
  if(theme==='bolt'){let v=pt(sz*.24,63);for(let n=1;n<=4;n++){let e=pt(sz*(.24+.15*n),63-n*12,n%2?.16:-.13);rod(0,6,v,e,1.8,1.25);v=e}}
 }m.Geosets=[s.geo(m.Geosets[0],0)];m.Geosets[0].VertexGroup.fill(0);m.Textures[0].Image='Cast\\'+row.raw+'Light.blp';m.Materials[0].Layers[0].Shading=17;m.Materials[0].Layers[0].FilterMode=3;
 let bone=m.Bones[0];bone.Rotation={LineType:1,GlobalSeqId:null,Keys:[0,400,410,1100,1110,1900].map((t,k)=>({Frame:t,Vector:quat([0,0,1],[0,25,25,65,0,kind==='blades'?68:28][k])}))};
 bone.Scaling={LineType:1,GlobalSeqId:null,Keys:[[0,.35],[180,1.08],[400,1],[410,1],[1100,1.06],[1110,.69],[1290,1.22],[1510,1.03],[1900,.02]].map(([Frame,k])=>({Frame,Vector:new F([k,k,k])}))};write(m,row.raw+'V'+slot)
}
let books=fs.readFileSync('company/kits.txt','utf8').trim().split(/\r?\n/).filter(l=>!l.startsWith('#'));let more=fs.readFileSync('company/disciplines.txt','utf8').trim().split(/\r?\n/).filter(l=>!l.startsWith('#'));let preview={};
for(let row of [...rows,...JSON.parse(fs.readFileSync('characters/workers.json'))]){
 let court=row.group==='court',m=read('expedition/Court/'+(court?row.raw:'N000')+'.mdx'),temp=m.Geosets[0];m.Info.Name=row.name;
 if(court){let eq=regalia(row);if(!eq.f.length)throw Error(row.name);let palette=mat(m,'Cast\\'+row.raw+'.blp');m.Geosets.push(eq.geo(temp,palette));
  m.Textures[2].Image='Cast\\'+row.raw+'.blp';if(row.face!=null){m.Textures[3].Image='Cast\\'+row.raw+'Face.blp';let g=m.Geosets.find(g=>g.MaterialID===3);let uv=g.TVertices[0];let mn=[1,1],mx=[0,0];for(let k=0;k<uv.length;k++){mn[k%2]=Math.min(mn[k%2],uv[k]);mx[k%2]=Math.max(mx[k%2],uv[k])}for(let k=0;k<uv.length;k++){let d=k%2;uv[k]=(d?.10:.13)+(uv[k]-mn[d])/(mx[d]-mn[d])*(d?.85:.74)}}
  row.moves=[...books[row.index].split('|').slice(4),...more[row.index].split('|').slice(2)].map(v=>v.split(';')[2]);if(row.moves.length!==8)throw Error(row.raw)
 }else{m.Geosets=[];m.GeosetAnims=[];m.Materials=m.Materials.slice(0,1);m.Textures=[{Image:'Cast\\'+row.raw+'.blp',Flags:0}];m.Materials[0].Layers[0].TextureID=0;
  let shape=city(row);m.Geosets.push(shape.geo(temp,0));if(row.face!=null)m.Geosets.push(mask(row,temp,mat(m,'Cast\\'+row.raw+'Face.blp')));
  let camera=m.Cameras[0];camera.TargetPosition=new F([1,0,row.cut==='serpent'?71:90]);camera.Position=new F([128,-37,row.cut==='serpent'?95:115]);
 }
 if(fs.existsSync(path.join(dir,'Cast',row.raw+'Cloth.blp'))&&row.gear!=='rider')require('./tailor.cjs')(m,row,temp,mat(m,'Cast\\'+row.raw+'Cloth.blp'));
 if(court)m.Materials[3].Layers[0].Shading=17;
 else if(row.face!=null)m.Materials[1].Layers[0].Shading=17;
 if(row.group==='worker'){
   const {kit}=require('./sculpt.cjs'),tool=new Surface(),{rod,ball,ribbon}=kit(tool);
   const j=row.index-65;
   if([0,6,9,13].includes(j)){for(let k=0;k<4;k++)ball(4,j===9?6:4,[8+(k%2)*4,21+Math.floor(k/2)*4,49],[5.5,4.5,8]);}
   else if([1,5,8,11].includes(j)){rod(3,6,[7,-20,52],[15,-29,60],2.7,2.6);rod(3,4,[10,-23,55],[12,-25,57],3.,3.);}
   else {for(let k=0;k<3;k++)ribbon(4,j===4?6:4,[[9,20,49],[11,22+k*2,54],[13,25+k*2,61]],[1.,2.2,.3])}
   m.Geosets.push(tool.geo(temp,0));
   for(const [idx,b] of m.Bones.entries())if(b.Rotation)for(const key of b.Rotation.Keys)if(key.Frame>20000&&key.Frame<21400)key.Vector=quat([.16,1,.21],(idx===3?-46:idx===4?-24:idx===0?12:5)*(1+.022*(j%6))*(key.Frame<20700?.68:1));
 }
 animate(m,row);
 write(m,row.raw);for(let j=0;j<(court?8:row.group==="city"?2:0);j++)effect(row,j);
 if(!court){let g=m.Geosets[0];let vertices=[],faces=[],colors=[];for(let i=0;i<g.Faces.length;i+=3){let ix=Array.from(g.Faces.slice(i,i+3));faces.push(ix);colors.push(Math.floor(g.TVertices[0][ix[0]*2]*8))}preview[row.raw]={v:Array.from(g.Vertices),f:faces,c:colors};}
}
fs.writeFileSync('characters/preview.json',JSON.stringify(preview));console.log(rows.length+' character rigs and 472 cast effects parsed from their exported MDX.');

