from nativeforge import *
from forge_build import variants
from PIL import ImageOps
# Use the native ORM masks as a paint layer. Keep eye, skin, hair transparency and surface roughness.
for name,rig,raw in variants:
 path=F/(raw+'.mdx');src=dict(chunks(path.read_bytes()));tex=bytearray(src[b'TEXS']);meta=db[rig]
 for j,ref in enumerate(meta['textures']):
  if '_orm.' not in ref.lower():continue
  import hashlib
  code=hashlib.sha1(ref.encode()).hexdigest()[:10];base=F/('B'+code+'.dds')
  if not base.exists():continue
  im=Image.open(base).convert('RGBA');a=im.getchannel('A');im.putalpha(a.point(lambda x:round(x*.04)));file=F/(raw+code+'.dds');rgbtex(im,file)
  tex[j*268+4:j*268+264]=('Forge\\'+file.name).encode().ljust(260,b'\0')
 # Keep every original timing curve. The leading aliases satisfy the campaign's established index contract.
 rec=src[b'SEQS'];assert len(rec)==132*len(meta['seq']);records=[rec[k:k+132] for k in range(0,len(rec),132)]
 def pick(pattern,fallback):
  return next((k for k,n in enumerate(meta['seq']) if re.search(pattern,n,re.I)),fallback)
 ix=[pick('^Stand(?: 1)?$',0),pick('^Walk',0),pick('^Attack',0),pick('Spell|Channel',0),pick('^Death',0),pick('^Decay|Dissipate',0),pick('^Stand',0),pick('Hit|Stand Ready|Stand 2',0)]
 choices=[k for k,n in enumerate(meta['seq']) if re.search('Attack|Spell|Channel|Victory|Defend|Ready',n,re.I)]
 ix+= [choices[k%len(choices)] for k in range(8)]+[pick('Victory|Stand 2',0),pick('Channel|Spell Throw|Attack Spell',ix[3]),pick('Attack 2|Stand Ready|Stand Victory',ix[2])]
 labels=['Stand','Walk','Attack','Spell','Death','Decay Flesh','Portrait','Stand Hit','Spell Throw','Spell Slam','Spell Channel','Spell Alternate','Spell First','Spell Second','Spell Third','Spell Fourth','Stand Work Alternate','Spell Special One','Spell Special Two']
 seq=b''.join(n.encode().ljust(80,b'\0')+records[k][80:] for n,k in zip(labels,ix))+rec
 src[b'TEXS']=bytes(tex);src[b'SEQS']=seq;path.write_bytes(b'MDLX'+b''.join(k+i(len(v))+v for k,v in src.items()))

