"""Keep the reusable Crucible target available after an instant-death spell."""
from finish_spell_library import *
from stage_spell_release import repack

def patch(s):
    old = """    local integer id=GetUnitTypeId(u)
    if not absolute and (IsUnitType(u,UNIT_TYPE_UNDEAD)"""
    new = """    local integer id=GetUnitTypeId(u)
    // Score death magic on the reusable Crucible target, including delayed casts.
    if id=='sDum' then
        call NzStrike(c,u,8000)
        return
    endif
    if not absolute and (IsUnitType(u,UNIT_TYPE_UNDEAD)"""
    if '\r\n' in s:
        old=old.replace('\n','\r\n');new=new.replace('\n','\r\n')
    assert s.count(old)==1
    return s.replace(old,new)

def main():
    with ZipFile(dist/'World-Editor-Sources.zip') as z:
        before=z.read('war3map.j');b=patch(before.decode()).encode()
        write('war3map.j',b);compilej(delta/'war3map.j')
        w=z.read('war3map.wct');pos=w.index(b'function NzSay ')-4
        def body(js):
            return js[js.index(b'function NzSay '):js.index(b'function InitCustomTriggers ')].strip()+b'\0'
        assert w[pos+4:]==body(before)
        script=body(b);write('war3map.wct',w[:pos]+struct.pack('<I',len(script))+script)
        changes={n:delta/n for n in ('war3map.j','war3map.wct')}
        assert digest(active)==digest(dist/asset)
        staged=active.with_suffix('.pending');shutil.copyfile(active,staged)
        h=opened(staged,False)
        try:
            for n,p in changes.items():assert add(h,str(p),n.encode(),0x80000200,2,2)
            compact=storm.SFileCompactArchive;compact.argtypes=[c_void_p,c_wchar_p,c_uint];compact.restype=c_bool
            assert compact(h,str(audit/'final-files.txt'),0)
        finally:cl(h)
        h=opened(staged)
        try:
            check=audit/'execute-check.bin'
            for entry in z.infolist():
                n=entry.filename
                assert extract(h,n.replace('/','\\').encode(),str(check),0),n
                crc=zlib.crc32(changes[n].read_bytes()) if n in changes else entry.CRC
                assert zlib.crc32(check.read_bytes())==crc,n
            check.unlink()
        finally:cl(h)
    os.replace(staged,active);shutil.copyfile(active,dist/asset)
    for n,p in changes.items():put(n,p.read_bytes())
    shutil.copyfile(delta/'war3map.j',repo/'map/war3map.j')
    shutil.copyfile(delta/'war3map.j',work/'war3map.j')
    print('Installed checked playtest map',active.stat().st_size,flush=True)
    repack(dist/'World-Editor-Sources.zip',dict(changes))

if __name__=='__main__':main()
