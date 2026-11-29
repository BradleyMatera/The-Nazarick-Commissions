const fs=require('fs'),W=require('war3-model');
const configs=JSON.parse(fs.readFileSync('company/models.json'));fs.mkdirSync('company/portraits',{recursive:true});
function texture(name){let rel=name.replaceAll('\\','/'),file=['company/work/','court/work/'].map(x=>x+rel).find(fs.existsSync);let b=fs.readFileSync(file);return {w:b.readUInt32LE(12),h:b.readUInt32LE(16),o:b.readUInt32LE(28),b};}
function deform(model,geo,index,frame) {
 let point=Array.from(geo.Vertices.slice(index*3,index*3+3));
 const group=geo.Groups[geo.VertexGroup[index]], bones=new Map(model.Bones.map(b=>[b.ObjectId,b]));
 function apply(b,p) {
  if (!b) return p;
  const track=b.Rotation.Keys.filter(k=>k.Frame>=20000&&k.Frame<=21400);
  const i=Math.max(1,track.findIndex(k=>k.Frame>=frame));
  const a=track[i-1],z=track[i],t=Math.max(0,Math.min(1,(frame-a.Frame)/(z.Frame-a.Frame)));
  const q=Array.from(a.Vector,(v,n)=>v*(1-t)+z.Vector[n]*t), length=Math.hypot(...q);
  const [x,y,zq,w]=q.map(v=>v/length),pivot=b.PivotPoint,[u,v,h]=p.map((val,n)=>val-pivot[n]);
  const tx=2*(y*h-zq*v),ty=2*(zq*u-x*h),tz=2*(x*v-y*u);
  const next=[u+w*tx+y*tz-zq*ty,v+w*ty+zq*tx-x*tz,h+w*tz+x*ty-y*tx].map((v,n)=>v+pivot[n]);
  return b.Parent==null?next:apply(bones.get(b.Parent),next);
 }
 const points=Array.from(group,id=>apply(bones.get(id),point));
 return point.map((_,n)=>points.reduce((v,p)=>v+p[n],0)/points.length);
}
for(let {raw} of configs.filter(c=>["NZ05","NZ12","NZ18","NZ32"].includes(c.raw))){let baseline=null; for(let fi=0;fi<21;fi++){let bytes=fs.readFileSync('expedition/Court/'+raw+'.mdx');let m=W.parseMDX(bytes.buffer.slice(bytes.byteOffset,bytes.byteOffset+bytes.byteLength)),tex=m.Textures.map(t=>texture(t.Image));
let size=250,buf=Buffer.alloc(size*size*4,0),zb=new Float32Array(size*size).fill(-1e5);let data=m.Geosets.map(g=>{let pp=[];for(let i=0;i<g.Vertices.length;i+=3){let [x,y,z]=deform(m,g,i/3,20000+fi*70);let h=x*.92+y*.39;pp.push([x*.39-y*.92,-z*.95+h*.31,h*.95+z*.31]);}return pp;});
let all=data.flat(),bounds=[0,1].map(ax=>[Math.min(...all.map(v=>v[ax])),Math.max(...all.map(v=>v[ax]))]),zoom=Math.min(...bounds.map(([a,b])=>(size-18)/(b-a)));
if(!baseline)baseline=[bounds,zoom*.85]; [bounds,zoom]=baseline;
for(let n=0;n<data.length;n++){let geo=m.Geosets[n],tt=tex[m.Materials[geo.MaterialID].Layers[0].TextureID],p=data[n].map(([x,y,z])=>[size/2+(x-(bounds[0][0]+bounds[0][1])/2)*zoom,size/2+(y-(bounds[1][0]+bounds[1][1])/2)*zoom,z]),uv=geo.TVertices[0];
for(let f=0;f<geo.Faces.length;f+=3){let ids=Array.from(geo.Faces.slice(f,f+3)),[a,b,c]=ids.map(i=>p[i]),area=(b[1]-c[1])*(a[0]-c[0])+(c[0]-b[0])*(a[1]-c[1]);if(Math.abs(area)<.0001)continue;
let n=ids[0]*3,light=.70+.35*Math.max(0,.67*geo.Normals[n]-.42*geo.Normals[n+1]+.61*geo.Normals[n+2]);
for(let y=Math.max(0,Math.floor(Math.min(a[1],b[1],c[1])));y<=Math.min(size-1,Math.ceil(Math.max(a[1],b[1],c[1])));y++)for(let x=Math.max(0,Math.floor(Math.min(a[0],b[0],c[0])));x<=Math.min(size-1,Math.ceil(Math.max(a[0],b[0],c[0])));x++){let v=((b[1]-c[1])*(x+.5-c[0])+(c[0]-b[0])*(y+.5-c[1]))/area,w=((c[1]-a[1])*(x+.5-c[0])+(a[0]-c[0])*(y+.5-c[1]))/area,u=1-v-w;if(Math.min(v,w,u)<0)continue;let z=v*a[2]+w*b[2]+u*c[2],idx=x+y*size;if(z<zb[idx])continue;zb[idx]=z;let coord=(k,max)=>Math.max(0,Math.min(max-1,Math.floor((v*uv[ids[0]*2+k]+w*uv[ids[1]*2+k]+u*uv[ids[2]*2+k])*max)));let pal=156+4*tt.b[tt.o+coord(1,tt.h)*tt.w+coord(0,tt.w)];for(let k=0;k<3;k++)buf[idx*4+k]=Math.min(255,tt.b[pal+2-k]*light);buf[idx*4+3]=255;}
}}
fs.writeFileSync('expedition/frames/'+raw+'-'+fi+'.rgba',buf);}

}