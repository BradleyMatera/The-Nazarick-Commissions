from pathlib import Path
from ctypes import *
C=Path(__file__).parent;S=C/'studio';lib=WinDLL(str(next((S/'CascLib/bin').rglob('CascLib.dll'))),use_last_error=True)
def fn(n,args):
 v=getattr(lib,n);v.argtypes=args;v.restype=c_bool;return v
H=c_void_p;P=POINTER
op=fn('CascOpenStorage',[c_char_p,c_uint32,P(H)]);fo=fn('CascOpenFile',[H,c_char_p,c_uint32,c_uint32,P(H)])
rd=fn('CascReadFile',[H,c_void_p,c_uint32,P(c_uint32)]);sz=fn('CascGetFileSize64',[H,P(c_uint64)])
cl=fn('CascCloseFile',[H]);cs=fn('CascCloseStorage',[H])
h=H();assert op(b'F:\\Games\\Battle.net\\Warcraft III',0,byref(h)),get_last_error()
def get(path):
 f=H()
 if not fo(h,path.encode(),0,0,byref(f)):return None
 try:
  n=c_uint64();assert sz(f,byref(n));data=create_string_buffer(n.value);got=c_uint32();assert rd(f,data,n.value,byref(got)) and got.value==n.value;return data.raw
 finally: cl(f)
if __name__=='__main__':
 for prefix in ('war3.w3mod:','war3.w3mod\\','war3.w3mod:_hd.w3mod:','war3.w3mod\\_hd.w3mod\\',''):
  name=prefix+r'units\human\footman\footman.mdx';data=get(name);print(name,len(data or b'')); 
  if data:(S/('footman'+('hd' if '_hd' in prefix else 'sd')+'.mdx')).write_bytes(data)

