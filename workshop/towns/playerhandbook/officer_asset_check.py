from officer_film_art import *
from officer_hand_actions import GESTURES
import tempfile
from common import parse
def run():
    models=sorted(patchdir.rglob('*.mdx'))
    textures=sorted(patchdir.rglob('*.blp'))
    rows=[x.relative_to(patchdir).as_posix() for x in models]
    with tempfile.TemporaryDirectory(dir=folder) as scratch:
        temp=Path(scratch)
        for i,p in enumerate(models):os.link(p,temp/f'{i}.mdx')
        manifest=temp/'list.json';manifest.write_text(json.dumps(rows))
        result=folder/'geometry.json'
        subprocess.run(['node',str(work/'geometry_audit.cjs'),str(temp),str(manifest),str(result)],check=True)
        metrics=json.loads(result.read_text());assert not metrics['bad']
    for p in textures:
        im=read_blp(p.read_bytes());im.load()
        assert im.size==(256,128) and im.getextrema()[0][1]>80,p
    from check_officer_grips import gb
    for raw in GESTURES:
        src=dict(gb.chunks((patchdir/'House'/f'{raw}.mdx').read_bytes()))
        spans={struct.unpack_from('<II',src[b'SEQS'],i*132+80) for i in (8,9,10,17,18)};assert len(spans)==3
        rotations=gb.support if hasattr(gb,'support') else None
        nodes=__import__('grip_support').decode(src[b'BONE'])
        for lo,hi in spans:
            joints=0
            for _,_,_,tracks in nodes.values():
                if b'KGRT' not in tracks:continue
                ts,vals,*_=tracks[b'KGRT'];m=(ts>=lo)&(ts<=hi)
                if m.sum()>=12 and np.ptp(vals[m],axis=0).max()>.03:joints+=1
            assert joints>=5,(raw,lo,joints)
    print('Finished',len(models),'mesh files,',len(textures),'dedicated textures, and three keyed actions on each of',len(GESTURES),'native rigs.')
if __name__=='__main__':run()
