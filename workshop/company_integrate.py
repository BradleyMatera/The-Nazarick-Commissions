from pathlib import Path
p=Path('company_mesh.cjs');s=p.read_text();s=s.replace('function getModel(file)',Path('company/sculpts.cjs').read_text().replace('module.exports={dress,livery};','')+'\nfunction getModel(file)',1)
a=s.index(' if(beastMode){');b=s.index(' // Retain the stock',a)
s=s[:a]+''' let body=dress(j,rows[j]);let material=structuredClone(mat);material.Layers[0].TextureID=2;m.Materials.push(material);m.Textures.push({Image:'Retinue\\\\\\\\L'+raw+'.blp',Flags:0});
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
 if(gear==='fourblades'){let swords=new Surface();for(let sg of [-1,1])for(let tier of [0,1]){let bone=tier?(sg<0?1:2):(sg<0?3:4),hand=tier?[1,sg*43,45]:[12,sg*44,52],tip=add(hand,[38+tier*5,sg*5,tier?-10:22]),mid=add(hand,mul(sub(tip,hand),.75));swords.rod(hand,mid,2.1,4.4,bone,1);swords.rod(mid,tip,4.4,.1,bone,1);swords.rod(add(hand,[6,-4,0]),add(hand,[6,4,0]),1.5,1.5,bone,2);}equip=swords.geo(base,1);}
 else{for(let i=0;i<equip.Vertices.length;i++)equip.Vertices[i]=at[i%3]+sc*equip.Vertices[i];
 if(floating||mantle){equip.VertexGroup.fill(floating?5:0);equip.Groups=[[0],[1],[2],[3],[4],[5]];equip.TotalGroupsCount=6;}}
 m.Geosets.push(equip);}
 const pivots=animal?[[0,0,42],[8,-14,39],[-12,-14,39],[8,14,39],[-12,14,39],[20,0,bodyH*.75]]:[[0,0,54],[0,-8,50],[0,8,50],[0,-20,77],[0,20,77],[2,0,90]];
 for(let k=0;k<6;k++){m.PivotPoints[k]=new F(pivots[k]);m.Bones[k].PivotPoint=m.PivotPoints[k];}
 let face=animal?[20,0,bodyH*.75]:[2,0,bodyH*.82];m.Cameras[0].Position=new F([125,-25,face[2]+11]);m.Cameras[0].TargetPosition=new F(face);
''' + s[b:]
s=s.replace("fs.writeFileSync('company/glyphs.json'","fs.writeFileSync('company/livery.json',JSON.stringify(livery));fs.writeFileSync('company/glyphs.json'")
p.write_text(s)

