from nativeforge import *
for raw in ['N000','N001']:
 donor=dict(chunks((F/(raw+'Base.mdx')).read_bytes()));edit=dict(chunks((F/(raw+'.mdx')).read_bytes()))
 for mode,keys in [('Tex',[b'TEXS']),('Shape',[b'GEOS',b'MTLS',b'TEXS'])]:
  patch={k:edit[k] for k in keys}
  if mode=='Shape':patch[b'TEXS']=donor[b'TEXS']+edit[b'TEXS'][len(donor[b'TEXS']):]
  (F/(raw+mode+'.mdx')).write_bytes(b'MDLX'+b''.join(k+i(len(a))+a for k,v in donor.items() for a in [patch.get(k,v)]))
s=(C/'forge_test.py').read_text().replace("seq=[('sFb0','Original sorceress'),('N000','Albedo'),('sFb1','Original Crypt Lord'),('N001','Cocytus')]*3","seq=[('sFb0','source'),('sFa0','complete'),('sFt0','color alone'),('sFs0','shape alone'),('sFb1','source'),('sFa1','complete'),('sFt1','color alone'),('sFs1','shape alone'),('N000','Albedo'),('sFa0','Albedo comparison'),('N001','Cocytus'),('sFa1','Cocytus comparison')]").replace("p2=A/'bench.w3u'", """for k,(_,__,raw) in enumerate(variants):
 for mode,key in [('','a'),('Shape','s'),('Tex','t')]:
  row=('nvil','sF'+key+str(k),[]);u[1].append(row);patchrow(row,'umdl',3,'Forge\\\\'+raw+mode+'.mdx');patchrow(row,'usca',1,.86 if k else 1.08)
p2=A/'bench.w3u'""").replace("and pg>=2 and pg<4","and pg>=8 and pg<9")
exec(s)

