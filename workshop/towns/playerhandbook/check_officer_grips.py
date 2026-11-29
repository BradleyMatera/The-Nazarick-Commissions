"""Check the shipped hand-fitted meshes on each model and each level of detail."""
from officer_film_art import *
import sys
sys.path.insert(0,str(root/'characters'))
import grip_build as gb
def inspect():
    roster=re.findall(r"return '([^']+)'",fun('NzUnitId'))[1:45];names=re.findall(r'return "([^"]+)"',fun('NzName'))[1:45]
    data=json.loads((audit/'inventory.json').read_text())['characters']
    result=[]
    with ZipFile(dist/'World-Editor-Sources.zip') as z:
        for a,(raw,name) in enumerate(zip(roster,names,strict=True),1):
            path=data[raw]['model'].replace('\\','/')
            d={'officer':a,'name':name,'model':path};result.append(d)
            packed=(patchdir/path).read_bytes() if (patchdir/path).exists() else z.read(path)
            if raw not in gb.roster:
                d['fitting']='No separate palm-fitted prop';continue
            rig,gear=gb.roster[raw];d['fitting']=gear;d['hands']={}
            src=dict(gb.chunks(packed));geos=[r for r in gb.entries(src[b'GEOS']) if b'Palm-fitted' in r]
            assert len(geos)==4,(raw,len(geos))
            for side,_ in gb.weapons(raw,gear):
                if side in d['hands']:continue
                hand=gb.grip(rig,side);samples=[]
                for rec in geos:
                    v=gb.part(rec,b'VRTX','<f4',3)
                    skin=gb.node_skin(rec)
                    weights=np.where(skin[:,:4]==hand['hand'],skin[:,4:],0).sum(axis=1)
                    assert np.all(skin[:,4:].sum(axis=1)==255),(raw,side)
                    held=v[weights==255]
                    assert len(held)>0,(raw,side)
                    distances=np.linalg.norm(held-hand['origin'],axis=1)
                    samples.append(round(float(distances.min()),3))
                d['hands'][side]=samples
                assert max(samples)<max(5.,5.5*hand['r']),(raw,side,samples,hand['r'])
    (folder/'grips.json').write_text(json.dumps(result,indent=1),encoding='utf8')
    print('Checked',len(result),'officers;',sum('hands' in d for d in result),'fitted models at four detail levels.',flush=True)
if __name__=='__main__':inspect()
