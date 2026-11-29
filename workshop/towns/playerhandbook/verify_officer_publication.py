from release_paths import *
import subprocess, urllib.request
revision=subprocess.check_output(['git','-c','safe.directory='+repo.as_posix(),'-C',str(repo),'rev-parse','HEAD'],text=True).strip()
domain='https://bradleymatera.github.io/The-Nazarick-Commissions/guide/officer-films/'
for a in (1,4,12,31,44):
    n=f'officer-{a:02}.mp4'
    path=site/'guide/officer-films'/n
    req=urllib.request.Request(domain+n+'?revision='+revision,headers={'Range':'bytes=0-63','Accept-Encoding':'identity'})
    with path.open('rb') as local:expected=local.read(64)
    with urllib.request.urlopen(req,timeout=60) as r:
        data=r.read(64)
        assert data[4:8]==b'ftyp' and data==expected
        if r.status==206:assert r.headers['Content-Range']==f'bytes 0-63/{path.stat().st_size}'
        else:assert r.status==200 and int(r.headers['Content-Length'])==path.stat().st_size
for n in ('officer-04.jpg','yuri-comparison.jpg','gargantua-comparison.jpg'):
    with urllib.request.urlopen(domain+n+'?revision='+revision,timeout=60) as r:
        assert r.read()==(site/'guide/officer-films'/n).read_bytes()
print('Live Pages returned matching video headers and sizes, plus matching guide pictures.')
