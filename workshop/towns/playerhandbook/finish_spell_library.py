"""Add illustrated officer, civic and elemental spell families to the same map."""
from spell_presentation import *
from spell_schools import SCHOOLS,MOTIFS,classify
from roster3 import types
from ctypes import c_wchar_p,c_void_p,c_bool,c_uint
from mpq import s as storm

delta=audit/'finaldelta'
delta.mkdir(exist_ok=True)
def write(name,b):
    f=delta/name;f.parent.mkdir(parents=True,exist_ok=True);f.write_bytes(b)
def btn(name,img):
    path='ReplaceableTextures/CommandButtons/'+name+'.blp'
    write(path,blp_mips(img))
    dim=ImageOps.colorize(ImageOps.grayscale(img),'#090b10','#727984')
    write('ReplaceableTextures/CommandButtonsDisabled/DIS'+name+'.blp',blp_mips(dim))
    return path
def add_art(z):
    sheets=json.loads((audit/'officer-plates.json').read_text(encoding='utf8'))
    city=json.loads((audit/'city-and-court-plates.json').read_text(encoding='utf8'))
    j=z.read('war3map.j').decode()
    specs={k:int(v)//100000-1 for k,v in re.findall(r"raw=='([^']+)' then\s+return (\d+)",j)}
    mechs=list(types)
    db=parse(z.read('war3map.w3a'),True);units={}
    for row in db[1]:
        units[row[1]]=(row,{m[0]:m[4] for m in row[2]})
    def update(raw,path):
        row,fields=units[raw]
        ico=path.replace('/','\\')
        if fields.get('aart')!=ico:patchrow(row,'aart',3,ico)
    for i in range(22):
        keys=sheets[2*i]+sheets[2*i+1]
        for e,img in zip(keys,pieces(f'officer-{i:02d}.png'),strict=True):
            raw=e['raw'];update(raw,btn('BTN'+raw,img))
    for i in range((len(city)+15)//16):
        for e,img in zip(city[16*i:16*i+16],pieces(f'civic-{i:02d}.png')):
            raw=e['raw'];existing='ReplaceableTextures/CommandButtons/BTN'+raw+'.blp'
            update(raw,btn(('BTN' if existing in z.namelist() else 'BTNCommission')+raw,img))
    school={}
    selected={}
    mapped=0
    by_mech=Counter()
    for raw,(row,fields) in units.items():
        if raw not in specs or not raw.startswith('C0'):continue
        i=classify(fields['anam']);mech=mechs[specs[raw]]
        if i<0 or mech not in MOTIFS:continue
        variant=MOTIFS[mech];key=(i,variant)
        if key not in selected:
            tile=list(pieces(f'school-{i:02d}.png'))[variant]
            selected[key]=btn(f'BTNSchool{i}{variant:02d}',tile)
        update(raw,selected[key])
        school[raw]=i;by_mech[SCHOOLS[i][0]]+=1;mapped+=1
    for raw,(row,fields) in units.items():
        if raw[:2] in ('Pg','Pf'):
            i=classify(fields['anam'])
            if i>=0:school[raw]=i
    write('war3map.w3a',objects(db,True))
    print('352 signature actions,',len(city),'additional actions,',mapped,'element-specific officer spells',dict(by_mech),flush=True)
    return school
def tint(z,school):
    b=z.read('war3map.j');s=b.decode().replace('\r\n','\n')
    anchor='function NzCastCue takes string path,real x,real y,real scale,real angle returns nothing'
    assert s.count(anchor)==1
    a=s.index(anchor);e=s.index('endfunction',a)+len('endfunction')
    old=s[a:e]
    scaled=old.replace('function NzCastCue takes','function NzSchoolCue takes').replace('real angle returns nothing','real angle,integer raw returns nothing')
    scaled=scaled.replace('    call BlzSetSpecialEffectScale(e,scale)','    local integer school=LoadInteger(udg_NzLedger,-25813,raw)\n    call BlzSetSpecialEffectScale(e,scale)')
    colors='\n'.join(('    if' if i==0 else '    elseif')+f' school=={i+1} then\n        call BlzSetSpecialEffectColor(e,{r},{g},{b})' for i,(_,_,(r,g,b)) in enumerate(SCHOOLS))+'\n    endif'
    scaled=scaled.replace('    call BlzPlaySpecialEffect(e,ANIM_TYPE_BIRTH)',colors+'\n    call BlzPlaySpecialEffect(e,ANIM_TYPE_BIRTH)')
    s=s[:a]+scaled+'\n'+anchor+'\n    call NzSchoolCue(path,x,y,scale,angle,0)\nendfunction'+s[e:]
    bare='call NzCastCue(CourtVfx(mech),x,y,1.05,Atan2(y-GetUnitY(c),x-GetUnitX(c)))'
    assert s.count(bare)==1
    s=s.replace(bare,'call NzSchoolCue(CourtVfx(mech),x,y,1.05,Atan2(y-GetUnitY(c),x-GetUnitX(c)),id)')
    fills=[];calls=[]
    for ix in range(0,len(school),60):
        nm='NzPaintSchool'+str(ix//60)
        fills.append('function '+nm+' takes nothing returns nothing\n'+'\n'.join("    call SaveInteger(udg_NzLedger,-25813,'"+k+"',"+str(v+1)+")" for k,v in sorted(school.items())[ix:ix+60])+'\nendfunction\n')
        calls.append('    call '+nm+'()')
    s=s.replace('function InitCustomTriggers takes',''.join(fills)+'\nfunction InitCustomTriggers takes')
    # Keep table initialization in the editable custom script as well as the compiled runtime.
    anchor='function NzCastArt takes'
    added='function NzLoadSchools takes nothing returns nothing\n'+'\n'.join(calls)+'\nendfunction\n'
    s=s.replace('function InitCustomTriggers takes',added+'function InitCustomTriggers takes')
    # Lazy initialization avoids editing main() or making a map-wide initialization dependency.
    anchor='    local integer school=LoadInteger(udg_NzLedger,-25813,raw)\n'
    assert s.count(anchor)==1
    s=s.replace(anchor,anchor+'''    if raw!=0 and not LoadBoolean(udg_NzLedger,-25813,0) then
        call SaveBoolean(udg_NzLedger,-25813,0,true)
        call ExecuteFunc("NzLoadSchools")
        set school=LoadInteger(udg_NzLedger,-25813,raw)
    endif
''')
    before='    call NzFx(fx,x,y,.9)\n    if m==2 or m==3 then'
    assert s.count(before)==1
    s=s.replace(before,'    call NzSchoolCue(fx,x,y,.9,angle,sk)\n    if m==2 or m==3 then')
    anchor='    set e=AddSpecialEffect(path,x,y)\n    call BlzSetSpecialEffectColor(e,red,green,blue)'
    assert s.count(anchor)==1
    s=s.replace(anchor,'''    set e=AddSpecialEffect(path,x,y)
    if SquareRoot((x-GetUnitX(c))*(x-GetUnitX(c))+(y-GetUnitY(c))*(y-GetUnitY(c)))>1. then
        call BlzSetSpecialEffectYaw(e,Atan2(y-GetUnitY(c),x-GetUnitX(c)))
    else
        call BlzSetSpecialEffectYaw(e,GetUnitFacing(c)*bj_DEGTORAD)
    endif
    call BlzSetSpecialEffectColor(e,red,green,blue)''')
    new=s.replace('\n','\r\n').encode()
    write('war3map.j',new);compilej(delta/'war3map.j')
    w=z.read('war3map.wct')
    def body(js):return js[js.index(b'function NzSay '):js.index(b'function InitCustomTriggers ')].strip()+b'\0'
    pos=w.index(b'function NzSay ')-4;assert w[pos+4:]==body(b)
    v=body(new);write('war3map.wct',w[:pos]+struct.pack('<I',len(v))+v)
def build():
    with ZipFile(dist/'World-Editor-Sources.zip') as z:
        source=audit/'ainz-input';source.mkdir(exist_ok=True)
        for name in z.namelist():
            if re.fullmatch(r'Nazarick/(?:Az|Ag|Am)[^/]+[.]mdx',name):(source/Path(name).name).write_bytes(z.read(name))
        subprocess.run(['node',str(work/'sovereign_fx.cjs'),str(source),str(delta/'Nazarick')],check=True)
        school=add_art(z);tint(z,school)
        original=set(z.namelist())
        new=sorted({p.relative_to(delta).as_posix() for p in delta.rglob('*') if p.is_file()}-original)
        assert all(n.endswith('.blp') for n in new)
        imp=z.read('war3map.imp')
        ver,num=struct.unpack_from('<II',imp)
        assert len(imp[8:].split(b'\0'))==num+1
        write('war3map.imp',struct.pack('<II',ver,num+len(new))+imp[8:]+b''.join(b'\r'+n.replace('/','\\').encode()+b'\0' for n in new))
        manifest=original|set(new)
        (audit/'final-files.txt').write_bytes(b'\r\n'.join(n.replace('/','\\').encode() for n in sorted(manifest,key=str.lower))+b'\r\n')
        can=audit/'final.pending';shutil.copyfile(active,can);h=opened(can,False)
        try:
            for p in delta.rglob('*'):
                if p.is_file():assert add(h,str(p),str(p.relative_to(delta)).encode(),0x80000200,2,2),p
            compact=storm.SFileCompactArchive;compact.argtypes=[c_void_p,c_wchar_p,c_uint];compact.restype=c_bool
            assert compact(h,str(audit/'final-files.txt'),0)
        finally:cl(h)
        assert active.open('rb').read(512)==can.open('rb').read(512)
        h=opened(can)
        try:
            tmp=audit/'final-member.bin'
            for path in manifest:
                local=delta/path
                target=zlib.crc32(local.read_bytes()) if local.is_file() else z.getinfo(path).CRC
                assert extract(h,path.replace('/','\\').encode(),str(tmp),0) and zlib.crc32(tmp.read_bytes())==target,path
            tmp.unlink()
        finally:cl(h)
        for p in delta.rglob('*'):
            if p.is_file():put(p.relative_to(delta).as_posix(),p.read_bytes())
        print('Checked',len(manifest),'archive files;',len(new),'added icons;',can.stat().st_size,'bytes.',flush=True)
if __name__=='__main__':build()

