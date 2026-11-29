from grip_pack import *
from province_album import payload
from html.parser import HTMLParser
from tempfile import TemporaryDirectory
from mpq import s,c_wchar_p,c_bool
from release import atomic
from collections import Counter
def finalize():
    # This correction changes only the display name on the stored earlier-appearance unit.
    key='war3map.w3u';source=(P/key).read_bytes();bad=bytes.fromhex('c3a2e282ace284a2');good=bytes.fromhex('e28099')
    assert source.count(bad)==1
    target=G/key;target.write_bytes(source.replace(bad,good));assert len(parse(target.read_bytes())[1])==len(parse(source)[1])
    changes=json.loads((G/'changed.json').read_text());changes[key]=str(target)
    h=opened(release,False)
    try:
        assert add(h,str(target),key.encode(),0x80000200,2,2)
        fn('SFileCompactArchive',c_void_p,c_wchar_p,c_bool)(h,None,False) or failcompact()
    finally:cl(h)
    (G/'changed.json').write_text(json.dumps(changes))
def failcompact():raise OSError(get_last_error(),'Could not compact release')
def verify():
    changes=json.loads((G/'changed.json').read_text());base=opened(candidate);final=opened(release)
    try:
        with TemporaryDirectory(dir=G) as td:
            p=Path(td)/'member'
            def read(h,n):
                assert extract(h,n.encode(),str(p),0),n
                return p.read_bytes()
            old=set(read(base,'(listfile)').decode().splitlines());new=set(read(final,'(listfile)').decode().splitlines())
            assert new==old|set(changes)
            for key in new-{'(listfile)','(attributes)'}:
                assert read(final,key)==(Path(changes[key]).read_bytes() if key in changes else read(base,key)),key
            im=read(final,'war3map.imp');imports={x[1:].decode().lower() for x in im[8:].split(bytes(1)) if x}
            assert (new-old) and all(s.lower() in imports for s in new-old)
            j=read(final,'war3map.j');assert b'NazarickTests' not in j and b'GripTest' not in j and b'Grip view' in j
            assert read(final,'war3map.wct').endswith(j[j.index(b'function NzSay '):j.index(b'function InitCustomTriggers ')].strip()+bytes(1))
            unitpaths={r[1]:getval(r,'umdl') for r in parse(read(final,'war3map.w3u'))[1]}
            for raw,(rig,gear) in roster.items():
                path=base_path(raw);assert unitpaths[raw].lower()==path.lower() or raw=='N001' and unitpaths[raw]=='Forge\\N001.mdx',(raw,unitpaths[raw],path)
                original=dict(chunks((stash/(raw+'.mdx')).read_bytes()));md=dict(chunks(read(final,path)))
                assert md[b'PIVT']==original[b'PIVT'] and md[b'BPOS']==original[b'BPOS']
                geo=list(entries(md[b'GEOS']));assert len(geo)==len(list(entries(original[b'GEOS'])))+4
                for g in geo[-4:]:
                    verts=part(g,b'VRTX','<f4',3);faces=part(g,b'PVTX','<u2',1);skin=node_skin(g)
                    assert np.isfinite(verts).all() and faces.max()<len(verts) and (skin[:,4:].sum(axis=1)==255).all(),raw
                for off in range(0,len(md[b'TEXS']),268):
                    tx=md[b'TEXS'][off+4:off+264].split(bytes(1))[0].decode()
                    if tx.startswith(('House\\','Forge\\')):assert tx in new,tx
                d=json.loads((G/(raw+'.json')).read_text());assert d['triangles']>40 and (d['vertices']>0 or rig=='penguin')
                for side,hand in d['hands'].items():
                    assert np.isclose(np.linalg.norm(hand['axis']),1) and np.linalg.norm(np.array(hand['at'])-hand['wrist'])>.5,(raw,side)
                if 'support' in d:assert d['support']['maximumReachError']<.5 and d['support']['frames']>10 and original[b'BONE']!=md[b'BONE'],raw
            (G/'verified.sha256').write_text(digest(release));print('Verified',len(new),'archive members;',len(roster),'fittings; compressed archive',release.stat().st_size,flush=True)
    finally:cl(final);cl(base)
def receipt():
    covered={}
    for file in sorted(G.glob('GripFinal*.order'),key=lambda p:p.stat().st_mtime):
        tag=file.stem
        if not (active.parents[2]/'CustomMapData/NazarickTests'/(tag+'_done.txt')).is_file():continue
        order=file.read_text().splitlines();assert payload(tag,'done')==str(len(order))+' inspected'
        zoom=payload(tag,'zoom').split(' / ');full=payload(tag,'full').split(' / ');assert zoom[0]=='Full view' and full[0]=='Grip view' and float(zoom[1])+40<float(full[1]),(zoom,full)
        if tag=='GripFinalDetail':
            for key,expected in [('oldAinz','p155'),('newAinz','U000'),('maid','E005')]:
                assert int(payload(tag,key))==int.from_bytes(expected.encode(),'big'),(tag,key,payload(tag,key))
        with TemporaryDirectory(dir=G) as td:
            f=Path(td)/'model';h=opened(root/('NewWorldQA-'+tag+'.w3x'))
            try:
                for n,raw in enumerate(order):
                    key=int.from_bytes(raw.encode(),'big');assert payload(tag,'actor'+str(n))==f'{key} / {key}',(tag,raw)
                    walk=float(payload(tag,'walk'+str(n)));assert walk>4,(raw,walk)
                    photos=[C/tag/(str(3*n+v)+'_'+k+'.png') for v,k in ((0,'stand'),(1,'stand'),(0,'cast'),(1,'cast'),(2,'cast'),(2,'stand'))]
                    assert extract(h,base_path(raw).encode(),str(f),0);hd=digest(f)
                    if hd==digest(models/(raw+'.mdx')) and all(p.is_file() for p in photos):
                        for photo in photos:
                            with Image.open(photo) as image:
                                assert image.width>=800 and image.height>=450
                                pixels=np.asarray(image.convert('RGB').crop((315,174,563,350)))
                                assert pixels.std()>15,(raw,photo)
                        assert len({digest(p) for p in photos})>=4,raw
                        covered[raw]={'trial':tag,'actor':n,'walk':walk,'model':hd,'photos':[str(p) for p in photos]}
            finally:cl(h)
    missing=set(roster)-set(covered);assert not missing,sorted(missing)
    (G/'playtest.json').write_text(json.dumps(covered,indent=2));print(len(covered),'individual live movement and six-view checks')
if __name__=='__main__':
    if 'finalize' in sys.argv:finalize()
    if 'receipt' in sys.argv:receipt()
    else:verify()

