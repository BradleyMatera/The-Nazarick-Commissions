from finish_spell_library import *
def repair(z):
    before=z.read('war3map.j');data=before.decode()
    slash=chr(92)*2
    fixes={
        slash.join(['Abilities','Spells','NightElf','Sentinel','SentinelMissile.mdl']):slash.join(['Abilities','Weapons','SentinelMissile','SentinelMissile.mdl']),
        slash.join(['ReplaceableTextures','CommandButtons','BTNMap.blp']):slash.join(['ReplaceableTextures','CommandButtons','BTNArt21.blp']),
        (slash*2).join(['ReplaceableTextures','CommandButtons','BTNTownHall.blp']):slash.join(['ReplaceableTextures','CommandButtons','BTNTownHall.blp'])
    }
    for old,new in fixes.items():
        assert data.count(old)>0,repr(old)
        data=data.replace(old,new)
    b=data.encode();write('war3map.j',b);compilej(delta/'war3map.j')
    w=z.read('war3map.wct');pos=w.index(b'function NzSay ')-4
    def body(js):return js[js.index(b'function NzSay '):js.index(b'function InitCustomTriggers ')].strip()+b'\0'
    assert w[pos+4:]==body(before);sg=body(b);write('war3map.wct',w[:pos]+struct.pack('<I',len(sg))+sg)
    return {n:delta/n for n in ('war3map.j','war3map.wct')}

