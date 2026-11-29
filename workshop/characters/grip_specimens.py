from grip_verify import *
from grip_gallery import scripts
def augment():
    assert digest(release)==(G/'verified.sha256').read_text()
    packages=scripts();base=opened(candidate)
    changes=json.loads((G/'changed.json').read_text())
    u=G/'war3map.w3u'
    tab=parse((P/'war3map.w3u').read_bytes().replace(bytes.fromhex('c3a2e282ace284a2'),bytes.fromhex('e28099')))
    by={r[1]:r for r in tab[1]}
    try:
        for j,(raw,prev) in enumerate((('U000','p155'),('E005','p156'))):
            assert prev not in by
            f=G/('Earlier'+raw+'.mdx');path='House\\'+f.name;assert extract(base,base_path(raw).encode(),str(f),0)
            packages[path]=f;row=(by[raw][0],prev,[]);tab[1].append(row)
            patchrow(row,'umdl',3,path);patchrow(row,'unam',3,'Earlier appearance | '+name(raw))
            factor=getval(by[raw],'usca',None)
            if factor is not None:patchrow(row,'usca',1,factor)
    finally:cl(base)
    u.write_bytes(pack(tab));packages[u.name]=u
    imp=G/'imports.new';data=imp.read_bytes();paths=[s for s in packages if s.startswith('House\\')]
    absent=[s for s in paths if z(s) not in data]
    if absent:imp.write_bytes(data[:4]+i(u32(data,4)+len(absent))+data[8:]+b''.join(b'\r'+z(s) for s in absent))
    packages['war3map.imp']=imp
    h=opened(release,False)
    try:
        for k,f in packages.items():assert add(h,str(f),k.encode(),0x80000200,2,2)
        assert fn('SFileCompactArchive',c_void_p,c_wchar_p,c_bool)(h,None,False)
    finally:cl(h)
    changes.update({k:str(f) for k,f in packages.items()});(G/'changed.json').write_text(json.dumps(changes))
    verify()
if __name__=='__main__':augment()

