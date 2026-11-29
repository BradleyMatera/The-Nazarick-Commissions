const fs=require('fs'),path=require('path'),W=require('war3-model'),read=require('./rigread.cjs');
const {Surface,F,add,sub,mul,cross,norm}=require('./surface.cjs'),{kit}=require('./sculpt.cjs');
const base='characters/studio',art=base+'/art',design=JSON.parse(fs.readFileSync(base+'/design.json')),refs=JSON.parse(fs.readFileSync(base+'/texrefs.json')),heads=JSON.parse(fs.readFileSync(base+'/heads.json'));
const tau=2*Math.PI,clamp=(v,a,b)=>Math.max(a,Math.min(b,v)),arg=process.argv.slice(2),metrics={};
const overlay=require('./identity.cjs');
function qmul(a,b){return [a[3]*b[0]+a[0]*b[3]+a[1]*b[2]-a[2]*b[1],a[3]*b[1]-a[0]*b[2]+a[1]*b[3]+a[2]*b[0],a[3]*b[2]+a[0]*b[1]-a[1]*b[0]+a[2]*b[3],a[3]*b[3]-a[0]*b[0]-a[1]*b[1]-a[2]*b[2]]}
function sample(keys,frame,lo,hi,num){let a=keys.filter(k=>k.Frame>=lo&&k.Frame<=hi);if(!a.length)return num===4?[0,0,0,1]:null;let j=a.findIndex(k=>k.Frame>=frame);if(j<0)return Array.from(a[a.length-1].Vector);if(j===0)return Array.from(a[0].Vector);let l=a[j-1],r=a[j],f=(frame-l.Frame)/(r.Frame-l.Frame||1),x=Array.from(l.Vector),y=Array.from(r.Vector),sign=num===4&&x.reduce((s,v,i)=>s+v*y[i],0)<0?-1:1,z=x.map((v,i)=>v*(1-f)+sign*y[i]*f);return num===4?norm(z):z}
function motion(m,d){
 let seq=m.Sequences,find=(re,fallback)=>seq.find(x=>re.test(x.Name))||fallback||seq[0],stand=find(/^Stand(?:\s*-?\s*1)?$/i),walk=find(/^Walk/i,stand),atk=find(/^Attack/i,stand),cast=find(/(Attack Spell|Spell|Channel)/i,atk),second=find(/^Attack.*2|Stand Ready|Stand Defend/i,atk),work=find(/Stand Work|Stand Talk|Cinematic.*(?:Salute|Talk)|Stand Victory|Stand.*Alternate/i,stand),spellSet=seq.filter(s=>/Attack|Cast|Channel|Spell|Defend|Stand Ready|Stand Victory/i.test(s.Name));
 if(!spellSet.length)spellSet=[cast,atk];let arr=[stand,walk,atk,cast,find(/^Death/i),find(/^Decay Flesh/i,stand),stand,find(/Stand Hit|Stand Ready/i,stand)];for(let k=0;k<8;k++)arr.push(spellSet[(d.index+k)%spellSet.length]);arr.push(work,cast,second);
 let names=['Stand','Walk','Attack','Spell','Death','Decay Flesh','Portrait','Stand Hit','Spell Throw','Spell Slam','Spell Channel','Spell Alternate','Spell First','Spell Second','Spell Third','Spell Fourth','Stand Work Alternate','Spell Special One','Spell Special Two'];
 let spans=arr.map((a,k)=>{let natural=a.Interval[1]-a.Interval[0];return Math.round(k===0||k===6?clamp(natural,950,2800):k===1?clamp(natural,600,1020):k===16?1300:k>=8?840+(d.index%6)*28:clamp(natural,470,1600))}),st=0,start=spans.map(v=>{let x=st;st+=v+130;return x});
 for(let bone of [...m.Bones,...m.Helpers]){for(const field of ['Rotation','Translation','Scaling']){
  let orig=bone[field];if(!orig||!orig.Keys?.length)continue;let n=field==='Rotation'?4:3,list=[],defaultV=n===4?[0,0,0,1]:field==='Scaling'?[1,1,1]:[0,0,0];
  for(let k=0;k<arr.length;k++){let [lo,hi]=arr[k].Interval,keys=orig.Keys.filter(a=>a.Frame>=lo&&a.Frame<=hi),len=spans[k],count=keys.length>1?Math.min(k===1?19:23,Math.max(5,keys.length)):2;
   let prev=null;for(let z=0;z<count;z++){let u=z/(count-1),phase=k>=8&&k!==16?Math.pow(u,.85+.05*((d.index+k)%7)):u,v=sample(keys,lo+phase*(hi-lo),lo,hi,n)||defaultV;
    if(k>=8&&field==='Rotation'&&/upr_arm|bone_hand|bone_chest|hd_anim_bind|jaw_bind/.test(bone.Name)){let side=/^R|right/.test(bone.Name)?-1:1,deg=(/upr_arm/.test(bone.Name)?11+k%5*2:/bone_hand/.test(bone.Name)?8:4)*side*(k%2?-1:1);let a=deg*Math.PI/360*Math.sin(Math.PI*u)**2;v=norm(qmul(v,[0,Math.sin(a)*.72,Math.sin(a)*.694,Math.cos(a)]))}
    if(z>0&&z<count-1&&prev&&v.every((x,i)=>Math.abs(x-prev[i])<.00018))continue;
    list.push({Frame:start[k]+Math.round(u*len),Vector:new F(v)});prev=v}
  }
  bone[field]={LineType:1,GlobalSeqId:null,Keys:list};
 }bone.GeosetId=null;bone.GeosetAnimId=null;}
 m.Sequences=arr.map((a,k)=>({...a,Name:names[k],Interval:new Uint32Array([start[k],start[k]+spans[k]]),NonLooping:![0,1,6].includes(k),Rarity:0,BoundsRadius:350,MinimumExtent:new F([-220,-230,-40]),MaximumExtent:new F([230,240,320])}))
 for(let a of m.Attachments){delete a.Visibility;delete a.Rotation;delete a.Scaling;delete a.Translation;a.Path=''}
}
function normals(v,faces){let n=new Float32Array(v.length);for(let k=0;k<faces.length;k+=3){let ia=faces[k]*3,ib=faces[k+1]*3,ic=faces[k+2]*3;let q=cross([v[ib]-v[ia],v[ib+1]-v[ia+1],v[ib+2]-v[ia+2]],[v[ic]-v[ia],v[ic+1]-v[ia+1],v[ic+2]-v[ia+2]]);for(let j of [ia,ib,ic])for(let x=0;x<3;x++)n[j+x]+=q[x]}for(let i=0;i<n.length;i+=3){let l=Math.hypot(n[i],n[i+1],n[i+2])||1;for(let k=0;k<3;k++)n[i+k]/=l}return n}
function geometry(template,v,n,uv,faces,weight,material){
 let groups=[],ids=new Map(),indices=[],first=w=>w[0]||0;
 // Classic MDX blends the bones in each matrix group. Preserve dominant joints and blend at articulations.
 for(let w of weight){let group=Array.isArray(w)?w:[w],key=group.join('/');if(!ids.has(key)){ids.set(key,groups.length);groups.push(group)}indices.push(ids.get(key))}
 if(groups.length>255){let scores=new Map();for(let ix of indices)scores.set(ix,(scores.get(ix)||0)+1);let used=[...scores.keys()].sort((a,b)=>(groups[a].length===1?-1:0)-(groups[b].length===1?-1:0)||scores.get(b)-scores.get(a)).slice(0,254),ng=used.map(k=>groups[k]);indices=indices.map(i=>used.includes(i)?used.indexOf(i):Math.max(0,ng.findIndex(a=>a.includes(first(groups[i])))));groups=ng}
 return {...template,Vertices:new F(v),Normals:new F(n),TVertices:[new F(uv)],Faces:new Uint16Array(faces),VertexGroup:new Uint8Array(indices),Groups:groups,TotalGroupsCount:groups.reduce((n,g)=>n+g.length,0),MaterialID:material,Anims:[],Unselectable:false,MinimumExtent:new F([-260,-250,-40]),MaximumExtent:new F([260,250,360]),BoundsRadius:430,LevelOfDetail:0,Name:'',SkinWeights:undefined,Tangents:undefined};
}
function build(d){
 const file=base+'/references/'+d.rig+'.mdx',src=fs.readFileSync(file),m=read(file),old=m.Geosets,mt=m.Materials,tx=m.Textures,baseGeo=old[0],name=d.raw;
 let ref=refs[name],texNames=[],materials=[],geos=[],maxZ=0,minZ=1e4,uvskins=[],pos=0;
 for(let g of old){let i=src.indexOf('SKIN',pos);if(i<0){uvskins.push(null);continue}let count=src.readUInt32LE(i+4);uvskins.push(new Uint16Array(src.buffer.slice(src.byteOffset+i+8,src.byteOffset+i+8+2*count)));pos=i+8+2*count}
 let map=new Map();function mat(tex,cut=false){let key=tex+cut;if(map.has(key))return map.get(key);let j=texNames.length;texNames.push({Image:tex,Flags:0});materials.push({PriorityPlane:0,RenderMode:0,Layers:[{TextureID:j,FilterMode:cut?1:0,Shading:16,Alpha:1,CoordId:0,TVertexAnimId:null}]});map.set(key,j);return j}
 let B=(re,fallback)=>{let b=m.Bones.find(b=>re.test(b.Name));return b?b.ObjectId:(fallback??m.Bones[0].ObjectId)},head=B(/^hd_anim_bind_jnt$|^bone_head$/i,B(/(?:left_head|bear_head|head)_bind_jnt|bone_head_left/i)),chest=B(/^bone_chest$/i),hand=B(/^bone_hand_right$/i,chest),pelvis=B(/^pelvis_bind_jnt$|^bone_turret$/i,chest),hp=Array.from(m.PivotPoints[head]),cp=Array.from(m.PivotPoints[chest]),gp=Array.from(m.PivotPoints[hand]),H=clamp((hp[2]-cp[2])*.45,6.5,19),human=d.human;
 for(let [ix,g] of old.entries()){
  if(g.LevelOfDetail!==0||/corpse|skeleton|organs|gutz|burrow|lumber|gold_geo|blood_geo|death_geo|main_[bc]_geo|armor_[bc]_geo/i.test(g.Name))continue;
  if(human&&/hair|helmet|tiara|beard|eyebrow/.test(g.Name))continue;
  if(d.raw==='N001'&&/hair|weapon/.test(g.Name))continue;
  if((d.raw==='N000'||(d.group==='court'&&[8,9,10,11,12,13].includes(d.index)))&&/weapon|knives|arrow|quiver|shield/.test(g.Name))continue;
  const tex=tx[mt[g.MaterialID].Layers[0].TextureID]?.Image;if(!ref[tex])continue;
  let v=g.Vertices,n=g.Normals,uv=g.TVertices[0],skin=uvskins[ix],faces=[],wt=[];
  for(let j=0;j<v.length/3;j++){let list=[];for(let k=0;k<4;k++){let id=skin?.[j*8+k],w=skin?.[j*8+4+k];if(w>0&&typeof id==='number')list.push([g.Groups[id]?.[0]??id,w])}list.sort((a,b)=>b[1]-a[1]);wt.push(list.length?(list[1]&&list[1][1]>.40*list[0][1]?[list[0][0],list[1][0]]:[list[0][0]]):[pelvis]);}
  for(let i=0;i<g.Faces.length;i+=3){let ids=[g.Faces[i],g.Faces[i+1],g.Faces[i+2]],z=ids.reduce((s,j)=>s+v[3*j+2],0)/3,y=ids.reduce((s,j)=>s+v[3*j+1],0)/3,x=ids.reduce((s,j)=>s+v[3*j],0)/3;
   if(human&&/main/.test(g.Name)&&z>hp[2]-.52*H&&Math.abs(y-hp[1])<H*2.7&&Math.abs(x-hp[0])<H*2.15)continue;
   if(d.raw==='N001'&&z>hp[2]-H*.85)continue;
   faces.push(...ids);maxZ=Math.max(maxZ,z);minZ=Math.min(minZ,z);
  }if(faces.length)geos.push(geometry(baseGeo,v,n,uv,faces,wt,mat(ref[tex],true)))
 }
 if(!geos.length)throw Error(name+' no base surface');
 function surface(s,material){if(!s.f.length)return;geos.push(geometry(baseGeo,s.v,s.n,s.uv,s.f,s.b,material))}
 const pal=mat('Cast\\'+name+'.blp'),cloth=fs.existsSync('characters/payload/Cast/'+name+'Cloth.blp')?mat('Cast\\'+name+'Cloth.blp'):pal;
 if(human){
  let oldAge=[3,31,38].includes(d.index)&&d.group==='city'||d.group==='court'&&[6,35].includes(d.index);
  let mesh=heads[(d.female?'female':'male')+(oldAge?'old':'young')],v=[],uv=[],faces=mesh.f.flat(),wt=[];
  let h=H*(d.rig==='kid'?1.15:1),eyeZ=hp[2]+h*.48;
  for(let [x,y,z] of mesh.v){v.push(hp[0]+(x+.85)*h,hp[1]+y*h*(d.female?.97:1.05),eyeZ+z*h);uv.push(clamp(.5-y*.40,.015,.985),clamp(.42-z*.388,.01,.99));wt.push(head)}
  geos.push(geometry(baseGeo,v,normals(v,faces),uv,faces,wt,mat('Wardrobe\\F'+name+'.blp')));
 }
 overlay({d,m,B,head,chest,hand,pelvis,hp,cp,gp,H,human,pal,cloth,mat,surface,baseGeo});
 motion(m,d);m.Version=800;m.Info.Name=d.name;m.Info.BoundsRadius=430;m.Geosets=geos;m.Textures=texNames;m.Materials=materials;m.TextureAnims=[];m.GeosetAnims=[];m.BindPoses=[];m.EventObjects=[];m.Lights=[];m.ParticleEmitters=[];m.ParticleEmitters2=[];m.RibbonEmitters=[];m.CollisionShapes=[];m.FaceFX=[];m.Cameras=[{Name:'Portrait',Position:new F(add(hp,[H*7,-H*1.8,H*1.1])),TargetPosition:new F(add(hp,[0,0,H*.38])),FarClip:2000,NearClip:1,FieldOfView:.54}];
 let result=W.generateMDX(m),again=W.parseMDX(result);if(again.Sequences.length!==19)throw Error(name);fs.writeFileSync(art+'/'+name+'.mdx',Buffer.from(result));metrics[name]=[geos.reduce((x,g)=>x+g.Faces.length/3,0),m.Bones.length,Math.round(maxZ-minZ)];}
for(let d of design){if(arg.length&&!arg.includes(d.raw))continue;build(d)}fs.writeFileSync(base+'/metrics'+(arg.length?'Sample':'')+'.json',JSON.stringify(metrics));console.log(Object.keys(metrics).length+' engine-ready studio models, triangle / rig data:',Object.entries(metrics).slice(0,4));

