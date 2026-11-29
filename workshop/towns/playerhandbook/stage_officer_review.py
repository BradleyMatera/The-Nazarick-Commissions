from officer_film_art import *
from officer_cast_staging import visual_script
from officer_named_magic import patch_shared
from officer_practice_room import patch_room
from ctypes import c_void_p,c_wchar_p,c_uint,c_bool
from mpq import s as storm
def build():
    with ZipFile(dist/'World-Editor-Sources.zip') as z:
        before=z.read('war3map.j')
        s=patch_room(patch_shared(visual_script(before.decode().replace('\r\n','\n'))))
        b=s.replace('\n','\r\n').encode()
        p=writefile('war3map.j',b);compilej(p)
        w=z.read('war3map.wct');pos=w.index(b'function NzSay ')-4
        def body(js):return js[js.index(b'function NzSay '):js.index(b'function InitCustomTriggers ')].strip()+b'\0'
        assert w[pos+4:]==body(before)
        script=body(b);writefile('war3map.wct',w[:pos]+struct.pack('<I',len(script))+script)
        changes={p.relative_to(patchdir).as_posix():p for p in patchdir.rglob('*') if p.is_file()}
        assert set(changes)<=set(z.namelist()) and len(changes)==412,len(changes)
        staged=folder/'reviewed.pending';shutil.copyfile(active,staged)
        h=opened(staged,False)
        try:
            for n,p in changes.items():assert add(h,str(p),n.replace('/','\\').encode(),0x80000200,2,2),n
            comp=storm.SFileCompactArchive;comp.argtypes=[c_void_p,c_wchar_p,c_uint];comp.restype=c_bool
            assert comp(h,str(audit/'final-files.txt'),0)
        finally:cl(h)
        assert active.open('rb').read(512)==staged.open('rb').read(512)
        h=opened(staged)
        try:
            chk=folder/'check.bin'
            for e in z.infolist():
                n=e.filename;assert extract(h,n.replace('/','\\').encode(),str(chk),0),n
                assert zlib.crc32(chk.read_bytes())==(zlib.crc32(changes[n].read_bytes()) if n in changes else e.CRC),n
            chk.unlink()
        finally:cl(h)
        (folder/'checked.sha').write_text(digest(staged))
        print(len(changes),'updated resources;',len(z.infolist()),'members checked; playable candidate:',staged.stat().st_size,flush=True)
if __name__=='__main__':build()
