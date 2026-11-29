from pathlib import Path
from ctypes import *
import shutil
root=Path(__file__).resolve().parent
src=Path(r'C:\Users\Player\OneDrive\Documents\Warcraft III\Maps\Download\Great Tomp of Nazarick v1.4.w3x')
s=WinDLL(str(root/'storm/x64/StormLib.dll'),use_last_error=True)
def fn(name,*args):
 f=getattr(s,name); f.argtypes=args; f.restype=c_bool
 return f
op=fn('SFileOpenArchive',c_wchar_p,c_uint,c_uint,POINTER(c_void_p))
cl=fn('SFileCloseArchive',c_void_p)
extract=fn('SFileExtractFile',c_void_p,c_char_p,c_wchar_p,c_uint)
add=fn('SFileAddFileEx',c_void_p,c_wchar_p,c_char_p,c_uint,c_uint,c_uint)
def opened(path,ro=True):
 h=c_void_p(); assert op(str(path),0,0x100 if ro else 0,byref(h)),get_last_error()
 return h
if __name__=='__main__':
 h=opened(src); out=root/'base'; out.mkdir(exist_ok=True)
 assert extract(h,b'(listfile)',str(out/'list'),0),get_last_error()
 for n in (out/'list').read_text().splitlines():
  f=out/n; f.parent.mkdir(parents=True,exist_ok=True); assert extract(h,n.encode(),str(f),0),n
 print((out/'list').read_text());cl(h)
