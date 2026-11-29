const fs=require('fs'),path=require('path'),read=require('./rigread.cjs');const dest='characters/studio';
let models={};for(let n of fs.readdirSync(dest+'/references')){let id=n.slice(0,-4),m=read(dest+'/references/'+n);let geo=m.Geosets.filter(g=>!g.LevelOfDetail);models[id]=geo.map(g=>({name:g.Name,tex:m.Textures[m.Materials[g.MaterialID].Layers[0].TextureID]?.Image,n:g.Faces.length/3}));}fs.writeFileSync(dest+'/materials.json',JSON.stringify(models));

