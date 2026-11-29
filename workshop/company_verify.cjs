const fs=require('fs'),path=require('path'),W=require('war3-model'),crypto=require('crypto');
const kits=JSON.parse(fs.readFileSync('company/models.json')),get=n=>{const b=fs.readFileSync(n);return W.parseMDX(b.buffer.slice(b.byteOffset,b.byteOffset+b.byteLength));};
let models=new Set(),effects=new Set(),castSets=new Set();
for(const k of kits){
 const file='company/work/Court/'+k.raw+'.mdx',fx='company/work/Retinue/'+k.raw+'.mdx',m=get(file),e=get(fx);
 for(const [file,model] of [[fileName(k,'Court'),m],[fileName(k,'Retinue'),e]]){
  for (const t of model.Textures) if(t.Image.split('\\').some(part=>!part)||!fs.existsSync('company/work/'+t.Image.replaceAll('\\','/')))throw Error(file+' '+t.Image);
  for(const g of model.Geosets){if(g.Faces.some(v=>v>=g.Vertices.length/3)||g.VertexGroup.some(v=>v>=g.Groups.length))throw Error(file+' bad mesh');}
 }
 if(m.Sequences.length!==16||m.Sequences.slice(8).some(seq=>!seq.NonLooping)||!m.Cameras.length)throw Error(k.raw+' animation or camera');
 if(m.Sequences.slice(8).some(seq=>!m.Bones.every(b=>b.Rotation.Keys.some(key=>key.Frame>=seq.Interval[0]&&key.Frame<=seq.Interval[1]))))throw Error(k.raw+' missing keys');
 let sha=v=>crypto.createHash('sha256').update(v).digest('hex');models.add(sha(fs.readFileSync(file)));effects.add(sha(fs.readFileSync(fx)));castSets.add(sha(JSON.stringify(m.Bones.slice(0,6).map(b=>b.Rotation.Keys.filter(k=>k.Frame>=10000)))));
}
function fileName(k,sub){return sub+'/'+k.raw+'.mdx';}
if(models.size!==44||effects.size!==44||castSets.size!==44)throw Error('duplicates');
console.log(models.size+' unit assets, '+effects.size+' effects, '+castSets.size+' distinct cast-motion sets with 8 sequences each; all dependencies resolved.');

