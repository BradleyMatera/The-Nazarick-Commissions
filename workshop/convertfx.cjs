const fs = require("fs");
const path = require("path");
const {parseMDL,generateMDX,parseMDX} = require("war3-model");
for (const file of fs.readdirSync("court/fxmesh")) {
  const model = parseMDL(fs.readFileSync(path.join("court/fxmesh",file),"utf8"));
  if (model.Sequences.length > 2) {
    for(const g of model.Geosets) {
      const n=g.Normals; n.fill(0);
      for(let i=0;i<g.Faces.length;i+=3) {
        let [a,b,c]=Array.from(g.Faces.slice(i,i+3),v=>v*3);
        let v=g.Vertices,x=v[b]-v[a],y=v[b+1]-v[a+1],z=v[b+2]-v[a+2];
        let X=v[c]-v[a],Y=v[c+1]-v[a+1],Z=v[c+2]-v[a+2];
        for(const idx of [a,b,c]){ n[idx]+=y*Z-z*Y;n[idx+1]+=z*X-x*Z;n[idx+2]+=x*Y-y*X;}
      }
      for(let i=0;i<n.length;i+=3){let l=Math.hypot(n[i],n[i+1],n[i+2])||1;n[i]/=l;n[i+1]/=l;n[i+2]/=l;}
    }
  }
  const b=generateMDX(model),check=parseMDX(b);
  if(!check.Geosets.length || !check.Sequences.length)throw Error(file);
  fs.writeFileSync(path.join("court/work/CourtFX",file.replace(".mdl",".mdx")),Buffer.from(b));
}

