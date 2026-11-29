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
 if(beastMode){m.Geosets=[beast().geo(base)];for(let k=0;k<6;k++){let p=k===0?[0,0,38]:k===5?[34,0,53]:[k%2?18:-18,k<=2?-16:16,37];m.PivotPoints[k]=new F(p);m.Bones[k].PivotPoint=m.PivotPoints[k];}m.Cameras[0].Position=new F([135,-32,75]);m.Cameras[0].TargetPosition=new F([40,0,54]);}
 else{
 // Round out the existing painted silhouette and weight its extremities for the new poses.
 for(let i=0;i<base.Vertices.length;i+=3){let h=base.Vertices[i+2]/maxZ,w=base.VertexGroup[i/3];base.Vertices[i]*=(w===5?1.62:w===0?1.48:1.24);if(w===5)base.Vertices[i]+=1.8;if(w===1||w===2)base.Vertices[i]+=2.4*(1-h);}
 let equip=g.geo(base),floating=['halo','crown'].includes(gear),mantle=['spines','tail','fang','lava'].includes(gear),at=floating?[0,0,maxZ*1.02]:mantle?[-12,0,maxZ*.46]:[10,-maxZ*.23,maxZ*.52],sc=['boulder','heavyarm','fourblades'].includes(gear)?1.28:1;
 for(let i=0;i<equip.Vertices.length;i++){equip.Vertices[i]=at[i%3]+sc*equip.Vertices[i];}
 if(floating||mantle){equip.VertexGroup.fill(floating?5:0);equip.Groups=[[0],[1],[2],[3],[4],[5]];equip.TotalGroupsCount=6;}
 m.Geosets.push(equip);
 }
 // Retain the stock sequence indices. Channel's four command slots each get a separate motion.
 let factor={thrust:1.02,slash:1.13,cast:.72,strike:1.04,serve:.53,prowl:.82,aim:.42}[mode];
 for(let bi=0;bi<6;bi++){let bone=m.Bones[bi];for(let key of bone.Rotation.Keys){let t=key.Frame;if(t<2000||t>=5000)continue;
 let axis=bi===0?[0,1,.3]:bi<=2?[0,1,.05]:mode==='slash'?[.24,.63,.82]:mode==='aim'?[.4,.92,.15]:[.14,.98,.2];
 let ang=Math.atan2(key.Vector[1],key.Vector[3])*360/Math.PI;
 if(t>=3000&&t<=4900&&bi===4&&['cast','serve','aim','strike'].includes(mode))ang+=t===3260||t===4300?-25:t===3410||t===4650?33:0;
 key.Vector=quaternion(axis,ang*(t<3000?.87+(j%7)*.045:factor));
 }}
 for(let k=0;k<4;k++){
 let start=10000+k*1100,end=start+940;let seq=structuredClone(m.Sequences[3]);seq.Name=['Spell Throw','Spell Slam','Spell Channel','Spell Alternate'][k];seq.Interval=new Uint32Array([start,end]);seq.NonLooping=true;m.Sequences.push(seq);
 for(let bi=0;bi<6;bi++){let bone=m.Bones[bi],hand=bi===3||bi===4,side=bi===3?1:-1,role=hand?(bi===3?1:(['cast','serve','aim'].includes(mode)?1:.48)):bi===0?.24:bi===5?.19:.12,amp=(32+((j*7+k*11)%24))*factor*role,baseAng=mode==='aim'&&hand?-28:0;
 let axis=mode==='slash'?[.1,.65,side*.83]:mode==='cast'?[side*.68,.62,.18]:mode==='prowl'?[.12,1,side*.18]:mode==='serve'?[side*.38,.88,.22]:[side*.20,.87,.42];
 let times=[0,180+((j+k)%5)*20,480,610,940],keys=[[0,-1,.95,.30,0],[0,-.62,1.28,.75,0],[0,-1.15,-1.15,-.86,0],[0,-.75,.5,-.52,0]][k];
 for(let i=0;i<5;i++)bone.Rotation.Keys.push({Frame:start+times[i],Vector:quaternion(axis,(keys[i]*amp+((i>0&&i<4)?baseAng:0))*(bi===4&&mode==='cast'?-1:1))});
 }}
 writeModel(m,dir+'/Court/'+raw+'.mdx');
}
fs.writeFileSync('company/glyphs.json',JSON.stringify(previews));console.log('Validated 44 unit meshes and 44 signature effects');

