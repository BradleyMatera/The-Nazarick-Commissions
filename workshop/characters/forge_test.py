from forge_build import *
tag=sys.argv[1];r=(C/'bench.py').read_text();s=(out/'war3map.j').read_text(encoding='utf8')
r=r[:r.index("p=S/'bench.j'")]
r=r[r.index("log=jf("):]
r=r.replace('pg*4+j','pg*2+j').replace('j>=4','j>=2').replace('1.5)*135.','.5)*174.').replace('660.','550.').replace('cx=17300.','cx=17300.').replace('if pg>=2','if pg>=6').replace('if p==7 then','if p==0 and pg>=2 and pg<4 then\n            call SetUnitAnimation(u,"walk")\n        endif\n        if p==7 then').replace('263.+5*j','(268.+0.*j+IntegerTertiaryOp(pg>=4,64,0))').replace('2 comparison groups','6 comparison plates')
seq=[('sFb0','Original sorceress'),('N000','Albedo'),('sFb1','Original Crypt Lord'),('N001','Cocytus')]*3
exec(r)
p=A/'bench.j';p.write_bytes(enc(s));compilej(p)
u=parse((out/'war3map.w3u').read_bytes());by={b:r for r in u[1] for a,b,m in [r]}
for k,(na,rig,raw) in enumerate(variants):
 row=('nvil','sFb'+str(k),[]);u[1].append(row)
 for obj,n in [(row,raw+'Base'),(by[raw],raw)]:
  patchrow(obj,'umdl',3,'Forge\\'+n+'.mdx');patchrow(obj,'usca',1,.86 if k==1 else 1.08)
  for clr in ('uclr','uclg','uclb'):patchrow(obj,clr,0,255)
p2=A/'bench.w3u';p2.write_bytes(pack(u));qa=root/('NewWorldQA-'+tag+'.w3x');shutil.copyfile(target,qa);h=opened(qa,False)
try:
 for name,src in [('war3map.j',p),('war3map.w3u',p2)]+[('Forge\\'+a.name,a) for a in F.iterdir()]:
  assert add(h,str(src),name.encode(),0x80000200,2,2),name
finally:cl(h)

