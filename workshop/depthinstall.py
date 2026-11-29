from depthdata import depth,previous,hashlib
from pathlib import Path
from tempfile import NamedTemporaryFile
import shutil,os,re
world=previous.parents[2]
proof=(world/'CustomMapData/NazarickTests/depthsC_final.txt').read_text()
assert re.search(r'Misses "\s*\)',proof),proof
guide=world/'Overlord - Depths of Nazarick'
guide.mkdir(exist_ok=True)
def deliver(source,to):
    digest=lambda file:hashlib.sha256(file.read_bytes()).hexdigest()
    if to.exists():
        assert digest(to)==digest(source),str(to)
    else:
        with NamedTemporaryFile(dir=to.parent,delete=False) as staging:
            with source.open('rb') as file:shutil.copyfileobj(file,staging)
        candidate=Path(staging.name)
        assert digest(candidate)==digest(source)
        os.replace(candidate,to)
    print(to,to.stat().st_size,digest(to))
for name in ['Great Tomb floor directory.png','Depths of Nazarick Field Guide.html']:
    deliver(depth/name,guide/name)
deliver(depth/'Depths.w3x',previous.with_name('Overlord - Depths of Nazarick.w3x'))

