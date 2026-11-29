const fs=require('fs'),path=require('path'),W=require('war3-model');
const [dir,manifest,result]=process.argv.slice(2);
const rows=JSON.parse(fs.readFileSync(manifest)),bad=[],warnings=[],stats={models:0,geosets:0,triangles:0,vertices:0,clips:0,noGeometry:0};
for(const [index,name] of rows.entries()){
 const b=fs.readFileSync(path.join(dir,index+'.mdx'));
 try{
  let m;try{m=W.parseMDX(b.buffer.slice(b.byteOffset,b.byteOffset+b.length));}catch(e){
   if(!String(e).includes('Incorrect camera chunk data EVTS'))throw e;
   const chunks=[b.subarray(0,4)];for(let at=4;at<b.length;){const size=b.readUInt32LE(at+4),end=at+8+size;
    if(end>b.length)throw Error('truncated MDX chunk');
    if(b.toString('ascii',at,at+4)!=='CAMS')chunks.push(b.subarray(at,end));at=end;}
   const mesh=Buffer.concat(chunks);m=W.parseMDX(mesh.buffer.slice(mesh.byteOffset,mesh.byteOffset+mesh.length));warnings.push([name,'Reforged CAMS excluded from third-party mesh parser']);
  }stats.models++;
  if(!m.Geosets.length)stats.noGeometry++;
  for(const g of m.Geosets){
   const verts=g.Vertices.length/3;
   if(!g.Vertices.every(Number.isFinite)||!g.Normals.every(Number.isFinite)||g.Faces.some(x=>x<0||x>=verts)||g.Faces.length%3||g.MaterialID>=m.Materials.length)throw Error('bad mesh indices, vertex values or material');
   if(g.TVertices.some(uv=>uv.length!==verts*2||!uv.every(Number.isFinite)))throw Error('bad UV set');
   stats.geosets++;stats.vertices+=verts;stats.triangles+=g.Faces.length/3;
  }
  for(const s of m.Sequences){if(s.Interval[0]>s.Interval[1])throw Error('invalid clip '+s.Name);stats.clips++;}
 }catch(e){bad.push([name,String(e).slice(0,140)]);}
}
fs.writeFileSync(result,JSON.stringify({stats,bad,warnings},null,2));console.log(JSON.stringify(stats),'problems',bad.length,JSON.stringify(bad.slice(0,3)));

