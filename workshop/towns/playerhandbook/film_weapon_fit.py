"""Fit both hands to the weapon during the additional combat sequences used by the folio."""
from officer_film_art import *
import sys
sys.path.insert(0,str(root/'characters'))
import grip_support as fitting
def refit():
    with ZipFile(dist/'World-Editor-Sources.zip') as z:
        for raw in ('EM03','NZ17'):
            path='House/'+raw+'.mdx';model=dict(fitting.chunks(z.read(path)));seq=model[b'SEQS']
            interval=lambda i:struct.unpack_from('<II',seq,132*i+80)
            fitted={interval(i) for i in (0,1,2,17,18)}
            requested=[]
            for i in (3,8,9,10,11,12,13,14,15):
                if interval(i) not in fitted:
                    fitted.add(interval(i));requested.append(i)
            if raw=='EM03':requested.extend((17,18))
            if not requested:continue
            rig,gear=fitting.roster[raw]
            stats=fitting.support(model,rig,raw,gear,requested,rifle_cycle=(raw=='EM03'))
            assert stats['frames']>0 and stats['maximumReachError']<1.2,(raw,stats)
            out=b'MDLX'+b''.join(k+struct.pack('<I',len(buf))+buf for k,buf in model.items())
            assert dict(fitting.chunks(z.read(path)))[b'SEQS']==dict(fitting.chunks(out))[b'SEQS']
            writefile(path,out);print(raw,requested,stats,flush=True)
if __name__=='__main__':refit()
