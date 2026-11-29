"""Observe the private Warcraft window and save the rendered frames for each cast."""
from release_paths import *
from common import Image
import ctypes as ct,re,time,sys
from concurrent.futures import ThreadPoolExecutor
from ctypes import wintypes as wt
folder=work/'officer-film';clips=folder/'takes';clips.mkdir(exist_ok=True)
log=Path('C:/Users/bradm/OneDrive/Documents/Warcraft III/CustomMapData/NazarickTests/officer-film-live.txt')
pid=int((folder/'game.pid').read_text(encoding='utf-8-sig'))
u=ct.windll.user32;g=ct.windll.gdi32
u.SetProcessDPIAware()
def target():
    handles=[]
    @ct.WINFUNCTYPE(ct.c_bool,wt.HWND,wt.LPARAM)
    def cb(h,l):
        k=wt.DWORD();u.GetWindowThreadProcessId(h,ct.byref(k));b=ct.create_unicode_buffer(256);u.GetWindowTextW(h,b,256)
        if k.value==pid and b.value=='Warcraft III' and u.IsWindowVisible(h):handles.append(h)
        return True
    u.EnumWindows(cb,0)
    if len(handles)!=1:raise RuntimeError(('Expected one Warcraft test window',handles))
    return handles[0]
class Surface:
    def __init__(self,h):
        self.h=h;r=wt.RECT();u.GetWindowRect(h,ct.byref(r));self.w=r.right-r.left;self.y=r.bottom-r.top
        self.dc=g.CreateCompatibleDC(0);bits=ct.c_void_p()
        info=struct.pack('<IiiHHIIiiII',40,self.w,-self.y,1,32,0,0,0,0,0,0)
        self.bmp=g.CreateDIBSection(self.dc,info,0,ct.byref(bits),0,0);g.SelectObject(self.dc,self.bmp);self.ptr=bits.value
    def get(self):
        assert u.PrintWindow(self.h,self.dc,2)
        return Image.frombytes('RGB',(self.w,self.y),ct.string_at(self.ptr,self.w*self.y*4),'raw','BGRX')
import struct
def run():
    surface=Surface(target());print('Capture dimensions',surface.w,surface.y,flush=True)
    key='';frames=[];t0=0;observed=[]
    last=time.monotonic()
    pool=ThreadPoolExecutor(max_workers=2)
    pending=[]
    def save(key,frames,duration):
        if not frames:return
        name=key.replace(' ','-')
        destination=clips/(name+'.webp')
        temporary=destination.with_suffix('.partial')
        frames[0].save(temporary,format='WEBP',save_all=True,append_images=frames[1:],duration=120,loop=0,quality=78,method=1)
        temporary.replace(destination)
        with (folder/'observed.tsv').open('a') as out:print(key,len(frames),round(duration,3),sep='\t',file=out)
    while True:
        try:
            match=re.search(r'FILM (\d+) (\d+) (cast|walk|done|aim|miss)',log.read_text())
            phase=(f'{int(match[1]):02} {int(match[2]):02} '+match[3]) if match else ''
        except (OSError,UnicodeError):phase=''
        if phase and key!=phase:
            if frames:pending.append(pool.submit(save,key,frames,time.monotonic()-t0))
            key=phase;frames=[];t0=time.monotonic()
            if key.endswith('done'):break
        image=surface.get()
        if key.endswith(('cast','walk','miss')) and len(frames)<16:
            # Keep the full action viewport; omit the fixed HUD from comparison frames.
            w,h=image.size
            piece=image.crop((int(w*.19),int(h*.075),int(w*.81),int(h*.74)));piece.thumbnail((760,520));frames.append(piece)
        if time.monotonic()-last>2:
            image.thumbnail((880,550));image.save(folder/'live.jpg');last=time.monotonic()
        time.sleep(.062)
    for future in pending:future.result()
    pool.shutdown()
if __name__=='__main__':run()
