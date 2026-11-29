from finish_spell_library import *
from stage_spell_release import repack
def build_portraits():
    rows=json.loads((audit/'portraits.json').read_text())
    changes={}
    with Image.open(artdir/'faces-corrections.png') as source:
        w,h=source.size
        corrected={key:source.crop((i*w//2+2,2,(i+1)*w//2-2,h-2)).resize((128,128),Image.Resampling.LANCZOS) for i,key in enumerate(('tU35','tU40'))}
    for i in range(3):
        group=rows[i*16:i*16+16];name=f'faces-{i:02d}.png'
        if len(group)==16:photos=list(pieces(name))
        else:
            with Image.open(artdir/name) as sheet:
                w,h=sheet.size;photos=[sheet.crop((c*w//2+2,r*h//2+2,(c+1)*w//2-2,(r+1)*h//2-2)).resize((128,128),Image.Resampling.LANCZOS) for r in range(2) for c in range(2)]
        for row,img in zip(group,photos,strict=True):
            stem='BTNCast'+row['raw'];path=btn(stem,corrected.get(row['raw'],img))
            for n in (path,path.replace('/CommandButtons/BTN','/CommandButtonsDisabled/DISBTN')):changes[n]=delta/n
    assert len(changes)==72
    from repair_art_references import repair
    with ZipFile(dist/'World-Editor-Sources.zip') as z:changes.update(repair(z))
    can=audit/'portraits.pending';shutil.copyfile(active,can)
    h=opened(can,False)
    try:
        for name,p in changes.items():assert add(h,str(p),name.replace('/','\\').encode(),0x80000200,2,2)
        compact=storm.SFileCompactArchive;compact.argtypes=[c_void_p,c_wchar_p,c_uint];compact.restype=c_bool
        assert compact(h,str(audit/'final-files.txt'),0)
    finally:cl(h)
    assert can.open('rb').read(512)==active.open('rb').read(512)
    h=opened(can)
    try:
        check=audit/'portrait-check.bin'
        with ZipFile(dist/'World-Editor-Sources.zip') as z:
            for entry in z.infolist():
                n=entry.filename
                assert extract(h,n.replace('/','\\').encode(),str(check),0),n
                crc=zlib.crc32(changes[n].read_bytes()) if n in changes else entry.CRC
                assert zlib.crc32(check.read_bytes())==crc,n
        check.unlink()
    finally:cl(h)
    return can,changes
def install(can,changes):
    assert digest(active)==digest(dist/asset)
    temp=active.with_suffix('.pending');shutil.copyfile(can,temp);os.replace(temp,active)
    shutil.copyfile(active,dist/asset)
    repack(dist/'World-Editor-Sources.zip',dict(changes))
    files={'towns/playerhandbook/visual-audit/portraits.json':audit/'portraits.json'}
    files['towns/playerhandbook/war3map.j']=delta/'war3map.j'
    for p in artdir.glob('faces-*.png'):files['towns/playerhandbook/visual-audit/paintings/'+p.name]=p
    repack(dist/'Authoring-Art-and-Inputs.zip',files)
    for n,p in changes.items():put(n,p.read_bytes())
    dest=repo/'workshop/towns/playerhandbook'
    shutil.copyfile(work/'town_portrait_art.py',dest/'town_portrait_art.py')
    shutil.copyfile(work/'stage_spell_release.py',dest/'stage_spell_release.py')
    for f in ('repair_art_references.py','audit_spell_art.py','character-browser.cjs'):
        shutil.copyfile(work/f,dest/f)
    shutil.copyfile(delta/'war3map.j',repo/'map/war3map.j')
    shutil.copyfile(delta/'war3map.j',work/'war3map.j')
    page=site/'index.html';html=page.read_text(encoding='utf8').replace('993 MB',f'{round(active.stat().st_size/1_000_000)} MB');page.write_text(html,encoding='utf8')
    print('Repacked and verified',36,'portrait pairs;',active.stat().st_size,'bytes',flush=True)
if __name__=='__main__':
    install(*build_portraits())

