from pathlib import Path
p=Path('company_mesh.cjs');s=p.read_text()
a=s.index(' const pivots=animal?')
s=s[:a]+''' // The face is a painted curved surface on the head joint; profile and back remain fully sculpted.
 let mask=new Surface(),gob=[41,42].includes(j),young=[1,2,33,42].includes(j),monster=[3,15,19,20,21,22,24,25,26,27,28,29,30,38,39,40].includes(j);
 let center=[2,0,young?93:101],sizes=[15,12,15],crop=[.25,.13,.78,.65];
 if(j===0||j===5||j===20||j===40||j===39)crop=[.14,.10,.86,.76];
 if(monster){let settings={3:[[3,0,100],[21,17,17]],15:[[7,0,111],[14,14,13]],19:[[3,0,70],[18,14,14]],20:[[3,0,101],[18,15,17]],21:[[12,0,84],[12,13,14]],22:[[3,0,58],[14,13,18]],24:[[24,0,49],[20,17,16]],25:[[25,0,58],[23,14,16]],26:[[43,0,55],[25,18,20]],27:[[7,0,100],[21,14,15]],28:[[7,0,100],[20,13,14]],29:[[7,0,100],[20,13,14]],30:[[7,0,100],[20,13,14]],38:[[12,0,83],[14,13,13]],39:[[3,0,99],[12,10,12]],40:[[6,0,101],[20,15,16]]};[center,sizes]=settings[j];}
 if(j===14){center=[8,0,93];sizes=[18,14,16];}if(gob)sizes=[17,12,14];if([25,26].includes(j))crop=[.12,.16,.88,.77];
 const cap=(h,t)=>{let r=h*Math.PI*.49;return [center[0]+sizes[0]*Math.cos(r),center[1]+sizes[1]*Math.sin(r)*Math.cos(t),center[2]+sizes[2]*Math.sin(r)*Math.sin(t)];};
 for(let k=0;k<6;k++)for(let i=0;i<20;i++){let a=i*Math.PI/10,z=(i+1)*Math.PI/10,pts=[cap(k/6,a),cap((k+1)/6,a),cap((k+1)/6,z),cap(k/6,z)],start=mask.uv.length;mask.face(pts,5,0);for(let n=0;n<pts.length;n++){let py=(pts[n][1]-center[1])/sizes[1],pz=(pts[n][2]-center[2])/sizes[2];mask.uv[start+2*n]=crop[0]+(.5-py*.5)*(crop[2]-crop[0]);mask.uv[start+2*n+1]=crop[1]+(.5-pz*.5)*(crop[3]-crop[1]);}}
 let facial=structuredClone(mat);facial.Layers[0].TextureID=3;m.Materials.push(facial);m.Textures.push({Image:'Retinue\\\\\\\\F'+raw+'.blp',Flags:0});m.Geosets.push(mask.geo(base,3));
 if(j===0||j===5){
 let armor=new Surface(),cx=j===0?0:4,trim=j===0?2:1;
 for(let side of [-1,1]){let bone=side<0?3:4;armor.orb([1,side*20,78],[10,11,6],bone,cx);armor.rod([1,side*25,79],[-5,side*31,90],4,.2,bone,trim);}
 for(let k=0;k<3;k++){armor.orb([8,0,69+k*4],[9,15-k,3],0,cx);armor.rod([16,-8+k,70+k*4],[16,8-k,70+k*4],.9,.9,0,trim);}
 m.Geosets.push(armor.geo(base,1));}
''' +s[a:]
s=s.replace("if(giant||lizard||gob||chef||j===18)", "if(j===20){for(let k=0;k<7;k++){let a=(k-3)*3;rod([12,a,headZ-4],[20,a*1.1,headZ-13],3.4,2.4,1);rod([20,a*1.1,headZ-13],[15,a*1.23,headZ-23+Math.abs(k-3)],2.4,.5,1);}}\\n if(giant||lizard||gob||chef||j===18)".replace('\\n','\n'))
# Extend the insect geometry into a plated, visibly four-armed warrior. Secondary hands use independent joints added below.
s=s.replace('arm(sg,sg<0?1:2,[-5,sg*22,66]','arm(sg,sg<0?10:11,[-5,sg*22,66]').replace('bone=tier?(sg<0?1:2)','bone=tier?(sg<0?10:11)')
s=s.replace(' writeModel(m,dir+',""" if(j===3){for(let n=0;n<2;n++){let b=structuredClone(m.Bones[3+n]);b.ObjectId=10+n;b.Name=n?'Lower Arm Left':'Lower Arm Right';b.PivotPoint=new F([-5,n?22:-22,66]);m.PivotPoints.push(b.PivotPoint);
 for(let key of b.Rotation.Keys){if(key.Frame>=3000&&key.Frame<5000||key.Frame>=10000){let v=key.Vector;key.Vector=quaternion([.34,.48,n?-.82:.82],-Math.atan2(Math.hypot(v[0],v[1],v[2]),v[3])*360/Math.PI*.83);}}m.Bones.push(b);}}
 writeModel(m,dir+""")
p.write_text(s)
p=Path('company_livery.py');s=p.read_text().replace('val=.75+.24*(1-y/63)+.18*np.exp(-((x-9)/8)**2)+.035*np.cos(.21*y+.09*x)+.012*np.sin(1.8*x+2.5*y)','val=.93+.055*(1-y/63)+.045*np.exp(-((x-9)/8)**2)+.012*np.cos(.21*y+.09*x)')
p.write_text(s)

