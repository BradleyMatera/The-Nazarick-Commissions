"""Audit the shipped map archive, including effective unit and ability art references."""
from release_paths import *
from collections import Counter,defaultdict
from zipfile import ZipFile
from struct import unpack_from
from functools import lru_cache
from io import BytesIO
from common import Image
import struct
sys.path.insert(0,str(root/'characters'))
from native_source import get as game_asset
out=work/'visual-audit'
out.mkdir(exist_ok=True)
def norm(p):
    return p.strip().replace('\\','/').lower()
def cname(b):
    return b.partition(b'\0')[0].decode('utf8','replace')
def run():
    with ZipFile(dist/'World-Editor-Sources.zip') as z:
        names={norm(p):p for p in z.namelist()}
        @lru_cache(maxsize=None)
        def exists(ref):
            p=norm(ref)
            variants=[p]
            if p.endswith('.blp'): variants.append(p[:-4]+'.dds')
            if p.endswith('.mdl'): variants.append(p[:-4]+'.mdx')
            if p.endswith('.mdx'): variants.append(p[:-4]+'.mdl')
            if any(v in names for v in variants):return 'map'
            for v in variants:
                for prefix in ('war3.w3mod:','war3.w3mod:_hd.w3mod:'):
                    if game_asset(prefix+v.replace('/','\\')):return 'game'
            return 'unresolved'
        report={'models':{},'textures':{},'assets_to_review':defaultdict(list),'abilities':{},'characters':{}}
        def reference(raw,field,path):
            if not path or path in ('_','-'):return
            if exists(path)=='unresolved':report['assets_to_review'][path].append(raw+':'+field)
        for key,p in names.items():
            if key.endswith('.mdx'):
                b=z.read(p);assert b[:4]==b'MDLX',p
                chunks={};pos=4
                while pos<len(b):
                    tag=b[pos:pos+4].decode('ascii');size=unpack_from('<I',b,pos+4)[0]
                    assert pos+8+size<=len(b),(p,tag)
                    chunks[tag]=b[pos+8:pos+8+size];pos+=size+8
                seq=chunks.get('SEQS',b'');assert len(seq)%132==0,p
                seqs=[(cname(seq[i:i+80]),*unpack_from('<II',seq,i+80)) for i in range(0,len(seq),132)]
                assert all(a<=b for _,a,b in seqs),p
                tx=chunks.get('TEXS',b'');assert len(tx)%268==0,p
                tex=[cname(tx[i+4:i+264]) for i in range(0,len(tx),268)]
                for t in tex:
                    if t:reference(p,'texture',t)
                report['models'][p]={'sequences':seqs,'textures':tex,'emitters':any(t in chunks for t in ('PRE2','PREM','RIBB','CORN')),'mesh':bool(chunks.get('GEOS')),'bones':bool(chunks.get('BONE'))}
            elif key.endswith(('.blp','.dds','.tga','.jpg','.png')):
                b=z.read(p)
                if b[:4]==b'BLP1':
                    w,h=unpack_from('<II',b,12);off=unpack_from('<16I',b,28);sz=unpack_from('<16I',b,92)
                    assert all((n==0 and not a) or (a>0 and a+n<=len(b)) for a,n in zip(off,sz)),p
                    mip=sum(n>0 for n in sz)
                elif b[:4]==b'DDS ':
                    h,w=unpack_from('<II',b,12);mip=unpack_from('<I',b,28)[0]
                else:
                    with Image.open(BytesIO(b)) as img:w,h=img.size;img.load()
                    mip=None
                assert w>0 and h>0,p
                report['textures'][p]=[w,h,mip]
        def fields(row):return {m[0]:m[4] for m in row[2]}
        for row in parse(z.read('war3map.w3a'),True)[1]:
            raw=row[1];q=fields(row)
            entry={'name':q.get('anam',raw),'animation':q.get('aani','(inherited)'),'target':q.get('Ncl2'),'icon':q.get('aart','')}
            report['abilities'][raw]=entry
            for field in ('aart','acat','atat','aeat','asat','amat','alig'):
                for t in str(q.get(field,'')).split(','):
                    if '.' in t:reference(raw,field,t)
            icon=entry['icon']
            if icon and norm(icon) in names and '/commandbuttons/' in norm(icon):
                reference(raw,'disabled',icon.replace('CommandButtons','CommandButtonsDisabled').replace('\\BTN','\\DISBTN'))
        for row in parse(z.read('war3map.w3u'))[1]:
            raw=row[1];q=fields(row);report['characters'][raw]={'name':q.get('unam',raw),'model':q.get('umdl','(inherited)'),'icon':q.get('uico','(inherited)')}
            for field in ('umdl','uico','ua1m','ua2m'):
                t=q.get(field,'')
                if isinstance(t,str) and '.' in t:reference(raw,field,t)
        script=z.read('war3map.j').decode('utf8')
        for path in set(re.findall(r'"([^"\r\n]+[.](?:mdl|mdx|blp|dds|tga))"',script,re.I)):
            if chr(92) in path:reference('war3map.j','literal',path.replace(chr(92)*2,chr(92)))
        for path,users in report['assets_to_review'].items():report['assets_to_review'][path]=sorted(set(users))
        (out/'inventory.json').write_text(json.dumps(report,ensure_ascii=False),encoding='utf8')
        print({k:len(v) for k,v in report.items()})
        for p,users in list(report['assets_to_review'].items())[:30]:print(p,users[:2])
        for p in ('House/N001.mdx','Cast/N001.mdx','CourtFX/V00.mdx'):
            if p in report['models']:print(p,[r[0] for r in report['models'][p]['sequences']][:42])
if __name__=='__main__': run()

