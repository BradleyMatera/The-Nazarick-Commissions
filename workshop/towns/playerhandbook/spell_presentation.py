"""Build the presentation pass on the verified map without changing ability mechanics."""
from spell_artwork import *
from common import compilej,add,cl,opened,extract,parse,patchrow,pack as objects
import subprocess,struct,zlib
from collections import Counter
STYLES='shield root burst renew arrow cut cut arc track rain soul wings track seal renew renew soul gate burst lens standard lens seal gate cut standard renew root wings cut renew standard gate seal gate standard lens track lens track shield shield shield gate renew burst'.split()
COLOR=['7bb4eb','709d59','cf9953','6cca8c','d6c393','c9d8db','d2a774','7ebdf0','a3b4cf','bdd9ee','967bbb','a9bfce','e1bd6f','7babea','b4d9bf','a1c88b','c86c8e','a397cf','e39150','bccdae','b5a373','bca98b','99bcdf','d4b476','c96e71','ddb674','8ab98d','cdccba','8aaf74','c9d3e4','caac79','d3bc86','a7bdca','c6a478','a89abc','a8aa71','c9b37f','bcae87','e1a96c','b4bb95','97b9cb','92b6ce','b3c0ca','b496cb','8fbbab','c9b394']
def fx(z):
    assert len(STYLES)==len(COLOR)==46
    inp=audit/'fx-input';inp.mkdir(exist_ok=True)
    rows=np.linspace(-1,1,64)[None,:];line=np.linspace(0,1,64)[:,None]
    for i,co in enumerate(COLOR):
        nm=f'V{i:02d}';(inp/(nm+'.mdx')).write_bytes(z.read('CourtFX/'+nm+'.mdx'))
        c=np.array(bytes.fromhex(co) and list(bytes.fromhex(co)))
        body=(.82*np.exp(-4.1*rows**2)+.18*np.exp(-.7*rows**2))*(.72+.28*np.sin(line*3.14159))
        core=.44*np.exp(-21*rows**2)*(.9+.1*np.cos(8*line))
        rgb=np.clip(body[:,:,None]*c+(240-c)*core[:,:,None],0,255).astype('uint8')
        put('CourtFX/'+nm+'.blp',blp_mips(Image.fromarray(rgb)))
    spec=audit/'styles.json';spec.write_text(json.dumps(STYLES))
    subprocess.run(['node',str(work/'spell_effects.cjs'),str(inp),str(out/'CourtFX'),str(spec)],check=True)
def motion(z):
    # Slots 17/18 hold bespoke officer gestures. Keep their joint tracks and timing intact.
    count=Counter()
    for name in z.namelist():
        if not name.startswith('House/') or not name.endswith('.mdx'):continue
        b=z.read(name);start=4
        while start<len(b) and b[start:start+4]!=b'SEQS':start+=8+struct.unpack_from('<I',b,start+4)[0]
        if start>=len(b):continue
        size=struct.unpack_from('<I',b,start+4)[0];base=start+8
        seq=[b[j:j+132] for j in range(base,base+size,132)]
        label=lambda rec:rec[:80].partition(b'\0')[0].decode()
        if len(seq)<20 or label(seq[17])!='Spell Special One':continue
        orig=seq[19:]
        clips={a[80:88]:label(a) for a in orig}
        changed=0
        for slot in (3,8,9,10,11,12,13,14,15):
            prev=clips.get(seq[slot][80:88],'')
            if not re.match(r'^(Stand(?: Victory| Ready)?(?: [0-9]+)?|(?:Attack|Spell) Swim.*|Dissipate|Death.*|Decay.*)$',prev,re.I):continue
            priorities={3:['spell','channel','attack'],8:['throw','attack','spell'],9:['slam','attack','spell'],10:['channel','spell','attack'],11:['spell','attack','channel'],12:['spell','attack','channel'],13:['channel','attack','spell'],14:['throw','attack','spell'],15:['slam','attack','spell']}[slot]
            chosen=None
            for typ in priorities:
                choices=[a for a in orig if typ in label(a).lower() and not re.search(r'swim|lumber|gold|cinematic|morph',label(a),re.I)]
                if choices:chosen=choices[slot%len(choices)];break
            if chosen and chosen[80:88]!=seq[slot][80:88]:
                seq[slot]=seq[slot][:80]+chosen[80:];changed+=1
        if changed:put(name,b[:base]+b''.join(seq)+b[base+size:]);count['rigs']+=1;count['aliases']+=changed
    print(dict(count));return count
def definitions(z):
    a=parse(z.read('war3map.w3a'),True)
    spellslots={f'AX{i//4}{i%4}':v for i,v in enumerate([46,47,48,49,50,51,52,53,54,55,13,5])}
    missing={'btnmagicmissile':4,'btnsupplyon':30,'btnimmolation':18,'btnfrostnova':9}
    repairs=Counter()
    for row in a[1]:
        raw=row[1];fields={m[0]:m[4] for m in row[2]}
        path=fields.get('aart','').replace('\\','/').rsplit('/',1)[-1].lower().replace('.blp','')
        if raw in spellslots or path in missing:
            i=spellslots[raw] if raw in spellslots else missing[path]
            patchrow(row,'aart',3,'ReplaceableTextures\\CommandButtons\\BTNArt%02d.blp'%i)
            repairs['dedicated' if raw in spellslots else 'missing_icons']+=1
    put('war3map.w3a',objects(a,True))
    units=parse(z.read('war3map.w3u'))
    for row in units[1]:
        for field in row[2][:]:
            k,t,level,_,v,_=field
            if k=='umdl' and '\\\\' in v:
                clean=v.replace('\\\\','\\')
                target=clean.replace('\\','/').rsplit('.',1)[0]+'.mdx'
                assert target in z.namelist(),target
                patchrow(row,k,t,clean,level);repairs['landmark_models']+=1
    put('war3map.w3u',objects(units))
    print(dict(repairs));return repairs
def visuals(z):
    b=z.read('war3map.j');s=b.decode().replace('\r\n','\n')
    def replace(a,b):
        nonlocal s
        assert s.count(a)==1,a
        s=s.replace(a,b)
    helper="""function NzCueEnd takes nothing returns nothing
    local timer t=GetExpiredTimer()
    local integer k=GetHandleId(t)
    call DestroyEffect(LoadEffectHandle(udg_NzLedger,k,-25714))
    call RemoveSavedHandle(udg_NzLedger,k,-25714)
    call DestroyTimer(t)
    set t=null
endfunction

function NzCastCue takes string path,real x,real y,real scale,real angle returns nothing
    local effect e=AddSpecialEffect(path,x,y)
    local timer t=CreateTimer()
    call BlzSetSpecialEffectScale(e,scale)
    call BlzSetSpecialEffectYaw(e,angle)
    call BlzPlaySpecialEffect(e,ANIM_TYPE_BIRTH)
    call SaveEffectHandle(udg_NzLedger,GetHandleId(t),-25714,e)
    call TimerStart(t,.44,false,function NzCueEnd)
    set e=null
    set t=null
endfunction

"""
    replace('function NzClock takes',helper+'function NzClock takes')
    replace('    call NzFx(CourtVfx(mech),x,y,1.05)','    call NzCastCue(CourtVfx(mech),x,y,1.05,Atan2(y-GetUnitY(c),x-GetUnitX(c)))')
    replace('    call NzFx(fx,x,y,1.)\n    if mech==1 then','    if mech==1 then')
    start=s.index('function CompanyArt0 takes');end=s.index('function CompanyCast takes')
    block=s[start:end];old='call NzFx(fx,x,y,.72)';assert block.count(old)==352
    block=block.replace(old,'call NzCastCue(fx,x,y,.72,angle)')
    # Movement skills can cap or displace the landing. Place their signal at the actual result.
    pat=r'(    call NzCastCue\(fx,x,y,\.72,angle\)\n)(    set dist=RMinBJ[^\n]+\n    call CompanyMove\(c,[^\n]+\n    set x=GetUnitX\(c\)\n    set y=GetUnitY\(c\)\n)'
    block,n=re.subn(pat,r'\2\1',block);assert n>0
    s=s[:start]+block+s[end:]
    replace('    call NzFx(LoadStr(udg_NzLedger,bank,14+slot),x,y,1.22)','    call NzCastCue(LoadStr(udg_NzLedger,bank,14+slot),x,y,1.06,Atan2(y-GetUnitY(c),x-GetUnitX(c)))')
    j=s.replace('\n','\r\n').encode();put('war3map.j',j);compilej(out/'war3map.j')
    w=z.read('war3map.wct')
    def body(j):return j[j.index(b'function NzSay '):j.index(b'function InitCustomTriggers ')].strip()+bytes(1)
    pos=w.index(b'function NzSay ')-4;assert w[pos+4:]==body(b)
    bodyj=body(j);put('war3map.wct',w[:pos]+struct.pack('<I',len(bodyj))+bodyj)
    print(n,'movement cues synchronized')
def build():
    with ZipFile(dist/'World-Editor-Sources.zip') as z:
        fx(z);motion(z);definitions(z);visuals(z)
        members=set(z.namelist());files=[p for p in out.rglob('*') if p.is_file()]
        assert all(p.relative_to(out).as_posix() in members for p in files)
        candidate=audit/'map.pending'
        shutil.copyfile(active,candidate)
        h=opened(candidate,False)
        try:
            for p in files:
                assert add(h,str(p),str(p.relative_to(out)).encode(),0x80000200,2,2),p
        finally:cl(h)
        h=opened(candidate)
        try:
            check=audit/'member.bin'
            for entry in z.infolist():
                local=out/entry.filename
                expected=zlib.crc32(local.read_bytes()) if local.is_file() else entry.CRC
                assert extract(h,entry.filename.replace('/','\\').encode(),str(check),0),entry.filename
                assert zlib.crc32(check.read_bytes())==expected,entry.filename
            check.unlink()
        finally:cl(h)
        print('Verified',len(members),'archive entries and',len(files),'modified members.',flush=True)
if __name__=='__main__':build()

