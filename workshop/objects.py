import struct,io
from pathlib import Path
def i(v): return struct.pack('<i',v)
def z(v): return v.encode()+b'\0'
def parse(data,level=False):
 s=io.BytesIO(data)
 def num(): return struct.unpack('<i',s.read(4))[0]
 def four(): return s.read(4).decode('latin1')
 def st():
  b=bytearray()
  while (v:=s.read(1))!=b'\0':
   assert v; b.extend(v)
  return b.decode('utf8')
 assert num()==2; tables=[]
 for _ in range(2):
  rows=[];tables.append(rows)
  for _ in range(num()):
   parent,raw=four(),four();mods=[]
   for _ in range(num()):
    key,t=four(),num(); lev,ptr=(num(),num()) if level else (0,0)
    v=num() if t==0 else st() if t==3 else struct.unpack('<f',s.read(4))[0]
    mods.append((key,t,lev,ptr,v,four()))
   rows.append((parent,raw,mods))
 assert not s.read()
 return tables
def pack(tables,level=False):
 b=bytearray(i(2))
 for rows in tables:
  b+=i(len(rows))
  for parent,raw,mods in rows:
   b+=parent.encode('latin1')+raw.encode('latin1')+i(len(mods))
   for k,t,l,p,v,e in mods:
    b+=k.encode()+i(t)+(i(l)+i(p) if level else b'')+(i(v) if t==0 else z(v) if t==3 else struct.pack('<f',v))+e.encode('latin1')
 return bytes(b)
if __name__=='__main__':
 data=Path('base/war3map.w3u').read_bytes(); tabs=parse(data); assert pack(tabs)==data
 for tab in tabs:
  for p,r,mods in tab: print(p,r.replace('\0',''),[(k,v) for k,t,l,pt,v,end in mods])
