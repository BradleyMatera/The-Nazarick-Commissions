from mpq import *
from objects import *
import struct,math,re,json,random,subprocess,sys,hashlib
from pathlib import Path
from courtcatalog import *
sys.path.insert(0,str(root/'localpy'))
from PIL import Image,ImageDraw,ImageFont,ImageOps,ImageEnhance,ImageFilter
import numpy as np
base=root/'court/base';out=root/'court/work';base.mkdir(parents=True,exist_ok=True);out.mkdir(parents=True,exist_ok=True)
if not (base/'war3map.j').exists():
 h=opened(root/'Sovereign.w3x');ls=base/'files';assert extract(h,b'(listfile)',str(ls),0)
 for n in ls.read_text().splitlines():
  f=base/n;f.parent.mkdir(exist_ok=True,parents=True);assert extract(h,n.encode(),str(f),0)
 cl(h)
def emit(name,data):
 p=out/name;p.parent.mkdir(exist_ok=True,parents=True);p.write_bytes(data);return p
def source(name):return (base/name).read_bytes()
def enc(text):return text.replace('\r\n','\n').replace('\n','\r\n').encode('utf8')
def q(v):return '"'+v.replace('\\','\\\\').replace('"','\\"')+'"'
def jf(name,args,lines,ret='nothing'):return 'function '+name+' takes '+args+' returns '+ret+'\n'+'\n'.join('    '+l for l in lines.splitlines())+'\nendfunction\n\n'
def record(name):
 result={}
 for l in Path(name+'.ini').read_text(encoding='utf-8-sig').splitlines():
  if l.startswith('['):row={};result[l[1:-1]]=row
  elif '=' in l:
   k,v=l.split('=',1);row[k]=v.strip('"').replace('\\\\','\\')
 return result
def patchrow(row,k,t,v,l=0,p=0):
 row[2][:]=[m for m in row[2] if (m[0],m[2])!=(k,l)];row[2].append((k,t,l,p,v,row[0]))
def blp(im):
 im=im.convert('RGB').quantize(256);w,h=im.size;pal=im.getpalette();pal+=[0]*(768-len(pal));tab=bytes(k for j in range(0,768,3) for k in [pal[j+2],pal[j+1],pal[j],255]);m=[]
 while True:
  m.append(im.tobytes())
  if im.size==(1,1):break
  im=im.resize((max(1,im.width//2),max(1,im.height//2)),Image.Resampling.NEAREST)
 off=1180;offsets=[]
 for mip in m:offsets.append(off);off+=len(mip)
 return b'BLP1'+struct.pack('<6I',1,0,w,h,5,1)+struct.pack('<16I',*(offsets+[0]*(16-len(m))))+struct.pack('<16I',*([len(v) for v in m]+[0]*(16-len(m))))+tab+b''.join(m)
centers=[(5200,5500),(-11100,12000),(-4300,21400),(20300,-4900),(18800,21300),(23300,5900)]
places=['Carne Village','E-Rantel','Great Forest of Tob','Katze Plains','Lizardman Wetlands','Royal March']

