const fs=require('fs'),p=require('path'),w=require('war3-model');
for(const file of fs.readdirSync(p.join(__dirname,'mesh'))){
 const model=w.parseMDL(fs.readFileSync(p.join(__dirname,'mesh',file),'utf8'));
 const bytes=w.generateMDX(model),decoded=w.parseMDX(bytes);
 if(!decoded.Geosets[0].Faces.length || !['Townscape\\Masonry.blp','Townscape\\HarvestEarth.blp'].includes(decoded.Textures[0].Image))throw Error(file);
 fs.writeFileSync(p.join(__dirname,'out','Townscape',file.replace('.mdl','.mdx')),Buffer.from(bytes));
}
