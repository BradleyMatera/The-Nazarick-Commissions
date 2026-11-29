import results
from laws import *
from handbook import handbook
from PIL import ImageStat
import tempfile,os
def check():
    proof=json.loads((work/'audit.json').read_text())
    assert proof['sha256']==sha(candidate)
    reports=[]
    for tag,finish in [('WardCircuitA','done'),('WardCircuitB','base')]:
        results.tag=tag;read=results.read
        bad,maxerr,gatebad,maxgate=results.routes()
        assert not bad and not gatebad,(bad,gatebad)
        for n,region in enumerate(regions,1):
            assert read('town'+str(n))==f'{n*88}|0',(tag,n,read('town'+str(n)))
            for phase,seq in enumerate(((7,3,4),(4,2,3),(0,4,6),(0,5,6))):
                arrivals=read(f'shift{phase}_{n}').split(';')[:3]
                for j,item in enumerate(arrivals):
                    stop,distance,skin=map(int,item.split(','))
                    name=looks[region[2]][j];name='nspg' if name=='nzsp' else name
                    assert stop==seq[j] and skin==int.from_bytes(name.encode(),'big'),(tag,n,j,stop,skin)
        done=read(finish).split('|');assert done[:4]==['350','0','4400','0'] and math.hypot(float(done[4]),float(done[5]))<128.,(tag,done)
        assert read('circuit')=='4|0' and read('parallel')=='2|3|5|5'
        assert read('levy')=='1|4|-1|5' and read('aid')=='1|5|0|0',(tag,read('levy'),read('aid'))
        reports.append(dict(tag=tag,route_max=maxerr,gate_max=maxgate))
    assert read('return')==read('outbound')==read('chart')=='1' and read('done')=='complete'
    for k in (101,102,103):
        f=root/'characters'/results.tag/f'{k}_stand.png'
        im=Image.open(f).convert('RGB');assert max(ImageStat.Stat(im.crop((210,108,660,347))).stddev)>12
    handbook();proof['runs']=reports;(work/'verified.json').write_text(json.dumps(proof));print(proof)
def atomic(source,dest):
    with tempfile.NamedTemporaryFile(dir=dest.parent,delete=False) as t:p=Path(t.name)
    try:shutil.copyfile(source,p);assert sha(source)==sha(p);os.replace(p,dest)
    finally:p.unlink(missing_ok=True)
def install():
    wanted=json.loads((work/'verified.json').read_text())['sha256']
    assert sha(candidate)==wanted and sha(active)==(work/'seed').read_text() and sha(guide)==(work/'guide.seed').read_text()
    atomic(candidate,active);atomic(work/'guide.html',guide)
    for name in ('Town charters.jpg','Towns in play.jpg'):atomic(work/name,guide.parent/name)
    assert sha(active)==wanted
    for dest in (work/'installed.sha256',work.parent/'installed.sha256'):dest.write_text(wanted)
if __name__=='__main__':install() if 'install' in sys.argv else check()

