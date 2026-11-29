const fs = require('fs');
const path = require('path');
const W = require('war3-model');
const roster = JSON.parse(fs.readFileSync('expedition/motion.json','utf8'));
// Root, near leg, far leg, near arm, far arm, and head. Animal rigs use the arm tracks for front legs.
const poses = {
  tend: [[12,8,-12,-46,-33,18],[22,13,-20,-64,-53,27],[16,10,-16,-43,-57,22]],
  scout: [[-4,8,-5,-68,-14,-14],[-7,11,-10,-83,-6,25],[-2,7,-4,-52,-10,-24]],
  muster: [[-5,12,-6,-48,16,3],[-9,15,-13,-96,28,-6],[4,8,-3,-21,8,9]],
  serve: [[9,5,-5,-30,-40,6],[16,10,-11,-55,-57,10],[8,6,-5,-43,-46,5]],
  prowl: [[8,-14,16,12,-10,23],[14,11,-9,-16,14,38],[3,-8,10,6,-6,-11]],
  inspect: [[4,2,-3,-38,-12,17],[9,5,-5,-62,-27,30],[5,2,-2,-44,-40,-13]]
};
const axes=[[0,1,.12],[0,1,0],[0,1,0],[.16,.88,.33],[-.15,.87,-.38],[.14,.65,.8]];
function quaternion(axis,degrees) {
  const half=degrees*Math.PI/360, scale=Math.sin(half)/Math.hypot(...axis);
  return new Float32Array([...axis.map(v=>v*scale),Math.cos(half)]);
}
const parse=b=>W.parseMDX(b.buffer.slice(b.byteOffset,b.byteOffset+b.byteLength));
for(const {raw,style,idx} of roster) {
  const src=path.join('expedition','input-models',raw+'.mdx'),dest=path.join('expedition','Court',raw+'.mdx');
  const m=parse(fs.readFileSync(src)),keys=poses[style],start=20000,end=21400;
  if(m.Sequences.length!==16)throw Error(raw+' sequence count');
  const seq=structuredClone(m.Sequences[3]);seq.Name='Stand Work Alternate';seq.Interval=new Uint32Array([start,end]);seq.NonLooping=true;m.Sequences.push(seq);
  for(const [i,bone] of m.Bones.entries()) {
    if(!bone.Rotation)continue;
    const part=i<6?i:3+(i%2), phase=(idx%5)*9+(part>2?50:0);
    const angles=[0,keys[0][part],keys[1][part],keys[2][part],0],times=[0,310+phase,710+phase,1000+phase,1400];
    for(let j=0;j<times.length;j++)bone.Rotation.Keys.push({Frame:start+times[j],Vector:quaternion(axes[part],angles[j]*(.90+(idx%9)*.025))});
  }
  const output=Buffer.from(W.generateMDX(m)),check=parse(output);
  if(check.Sequences[16].Interval[1]!==end||check.Bones.filter(b=>b.Rotation).some(b=>b.Rotation.Keys.filter(k=>k.Frame>=start&&k.Frame<=end).length!==5))throw Error(raw+' bad work track');
  fs.writeFileSync(dest,output);
}
console.log(roster.length+' animated models round-tripped.');
