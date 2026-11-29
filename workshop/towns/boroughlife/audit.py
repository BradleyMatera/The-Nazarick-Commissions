from realm import *
from tempfile import TemporaryDirectory
def audit():
    before=opened(active);after=opened(candidate)
    try:
        with TemporaryDirectory(dir=work) as td:
            l=Path(td)/'old';r=Path(td)/'new'
            extractone(before,'(listfile)',l);extractone(after,'(listfile)',r)
            changes={str(f.relative_to(out)):f for f in out.rglob('*') if f.is_file()}
            names=set(r.read_text().splitlines())
            assert names==set(l.read_text().splitlines())|set(changes)
            for f in sorted(names-{'(attributes)','(listfile)'}):
                extractone(after,f,r)
                if f in changes: assert r.read_bytes()==changes[f].read_bytes(),f
                else:
                    extractone(before,f,l);assert r.read_bytes()==l.read_bytes(),f
    finally:cl(before);cl(after)
    j=(out/'war3map.j').read_bytes()
    assert b'function QTour' not in j and (out/'war3map.wct').read_bytes().endswith(j[j.index(b'function NzSay '):j.index(b'function InitCustomTriggers ')].strip()+bytes(1))
    v=(src/'war3mapUnits.doo').read_bytes();u=(out/'war3mapUnits.doo').read_bytes()
    assert u[16:len(v)]==v[16:] and len(u)==len(v)+350*111
    summary={'members':len(names),'changed':len(changes),'sha256':sha(candidate)}
    print(summary);(work/'audit.json').write_text(json.dumps(summary))
if __name__=='__main__':audit()
