const add=(a,b)=>a.map((v,i)=>v+b[i]),sub=(a,b)=>a.map((v,i)=>v-b[i]),mul=(a,b)=>a.map(v=>v*b), cross=(a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]], norm=a=>mul(a,1/(Math.hypot(...a)||1));const F=Float32Array;
class Surface{
 constructor(){this.v=[];this.n=[];this.uv=[];this.b=[];this.f=[];this.faces=[];}
 face(pts,bone,col){let n=this.v.length/3,normal=norm(cross(sub(pts[1],pts[0]),sub(pts[2],pts[0])));for(let i=0;i<pts.length;i++){this.v.push(...pts[i]);this.n.push(...normal);this.b.push(bone);this.uv.push((col+(.16+.66*(i===1||i===2)))/8,.14+.72*(i>1));}for(let i=1;i<pts.length-1;i++)this.f.push(n,n+i,n+i+1);this.faces.push([pts,col]);}
 rod(a,b,r,s,bone,col,steps=8){let axis=norm(sub(b,a)),ex=norm(cross(axis,Math.abs(axis[2])>.8?[0,1,0]:[0,0,1])),ey=cross(axis,ex),at=(p,k,d)=>add(p,add(mul(ex,d*Math.cos(k*2*Math.PI/steps)),mul(ey,d*Math.sin(k*2*Math.PI/steps))));for(let k=0;k<steps;k++){this.face([at(a,k,r),at(a,k+1,r),at(b,k+1,s),at(b,k,s)],bone,col);if(s>.1)this.face([b,at(b,k,s),at(b,k+1,s)],bone,col);}}
 orb(p,sz,b,c){let at=(a,t)=>add(p,[sz[0]*Math.cos(a)*Math.cos(t),sz[1]*Math.sin(a)*Math.cos(t),sz[2]*Math.sin(t)]);for(let k=0;k<10;k++)for(let j=0;j<6;j++){let a=k*Math.PI/5,t=-Math.PI/2+j*Math.PI/6;this.face([at(a,t),at(a+Math.PI/5,t),at(a+Math.PI/5,t+Math.PI/6),at(a,t+Math.PI/6)],b,c);}}
 geo(template,material=1){let groups=Math.max(...this.b)+1;return {...template,Vertices:new F(this.v),Normals:new F(this.n),TVertices:[new F(this.uv)],Faces:new Uint16Array(this.f),VertexGroup:new Uint8Array(this.b),Groups:Array.from({length:groups},(_,i)=>[i]),TotalGroupsCount:groups,MaterialID:material,Anims:[]};}
}

module.exports={Surface,F,add,sub,mul,norm,cross};