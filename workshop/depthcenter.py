from depthdata import *
def fix():
 # Center the enlarged terrain on the engine grid. Preserve world-space positions of all original towns.
 e=bytearray((work/'war3map.w3e').read_bytes());arr=np.frombuffer(e[109:],np.uint8).reshape(481,449,7)
 arr=np.concatenate((np.repeat(arr[:1],16,axis=0),arr[:433],arr[449:]),axis=0)
 struct.pack_into('<f',e,105,-30720.);write('war3map.w3e',bytes(e[:109])+arr.tobytes())
 p=(work/'war3map.wpm').read_bytes();a=np.frombuffer(p[16:],np.uint8).reshape(1920,1792)
 a=np.concatenate((np.full((64,1792),206,np.uint8),a[:1728],a[1792:]));write('war3map.wpm',p[:16]+a.tobytes())
 i3=bytearray((work/'war3map.w3i').read_bytes());cp=i3.index(b'TRIGSTR_018\0')+12
 for o in (12,20):struct.pack_into('<f',i3,cp+o,29440.)
 struct.pack_into('<i',i3,cp+40,20);struct.pack_into('<i',i3,cp+52,452);write('war3map.w3i',i3)
 d=bytearray((work/'war3map.doo').read_bytes());orig=struct.unpack_from('<I',read('war3map.doo'),12)[0]
 for k in range(orig,struct.unpack_from('<I',d,12)[0]):
  pos=16+k*50+12;struct.pack_into('<f',d,pos,struct.unpack_from('<f',d,pos)[0]-2048.)
 write('war3map.doo',d)
 rect=bytearray((work/'war3map.w3r').read_bytes());p=len(read('war3map.w3r'))
 for j in range(8):
  for off in (4,12):struct.pack_into('<f',rect,p+off,struct.unpack_from('<f',rect,p+off)[0]-2048.)
  p=rect.index(0,rect.index(0,p+16)+9)+5
 assert p==len(rect);write('war3map.w3r',rect)
 m=bytearray(read('war3map.mmp'))
 for p in range(8,len(m),16):
  y0=struct.unpack_from('<i',m,p+8)[0];struct.pack_into('<i',m,p+8,round((16+448*y0/256)*256/480))
 write('war3map.mmp',m)
def script(s):
 # Scope translated numbers to floor systems, plus the north camera limit and region boundary.
 def replace(m):
  name=m.group(1)
  if name.startswith('Depth') or name=='NzRegion':
   return re.sub(r'(?<![0-9])(?:28850|31950|28672|30812|30092|30120|29760|30350|30272|29820|29770)(?![0-9])',lambda k:str(int(k[0])-2048) if k[0]!='28672' or name=='NzRegion' else k[0],m[0])
  return m[0]
 s=re.sub(r'(?ms)^function (\w+) takes .*?^endfunction',replace,s)
 return s.replace('31744.-GetCameraMargin(CAMERA_MARGIN_TOP)','29696.-GetCameraMargin(CAMERA_MARGIN_TOP)')

