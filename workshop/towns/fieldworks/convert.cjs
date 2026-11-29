const fs=require('fs'),p=require('path'),w=require('war3-model');
for(const file of fs.readdirSync(p.join(__dirname,'mesh'))){
 const model=w.parseMDL(fs.readFileSync(p.join(__dirname,'mesh',file),'utf8'));
 const bytes=w.generateMDX(model),decoded=w.parseMDX(bytes);
 if(decoded.Sequences.length!==4 || decoded.Bones.length!==4 || decoded.CollisionShapes.length!==1 || !decoded.Geosets[0].Faces.length || decoded.Textures[0].Image!=='Townscape\\ForestScripture.blp')throw Error(file);
 fs.writeFileSync(p.join(__dirname,'output','Townscape',file.replace('.mdl','.mdx')),Buffer.from(bytes));
}
