from spell_artwork import *
from collections import Counter
import subprocess
def run():
    models=audit/'mesh-scan';models.mkdir(exist_ok=True)
    rows=[];formats=Counter();issues=[]
    with ZipFile(dist/'World-Editor-Sources.zip') as z:
        names=set(z.namelist())
        if (audit/'final-files.txt').exists():names.update((audit/'final-files.txt').read_text().replace('\\','/').splitlines())
        for name in sorted(names):
            ext=Path(name).suffix.lower()
            if ext not in ('.mdx','.blp','.tga','.dds','.png','.jpg'):continue
            p=audit/'finaldelta'/name
            b=p.read_bytes() if p.exists() else z.read(name)
            if ext=='.mdx':
                (models/(str(len(rows))+'.mdx')).write_bytes(b);rows.append(name);continue
            try:
                if b.startswith(b'BLP1') and unpack_from('<I',b,4)[0]==1:im=read_blp(b)
                else:im=Image.open(BytesIO(b))
                im.load()
                # Read and resample the actual pixel data, including compressed DDS and TGA.
                im.convert('RGB').resize((16,16),Image.Resampling.BOX).getextrema()
                formats[ext]+=1
            except Exception as e:issues.append((name,str(e)))
    (audit/'models.json').write_text(json.dumps(rows))
    (audit/'pixels.json').write_text(json.dumps({'decoded':formats,'issues':issues},indent=2))
    print('Decoded image resources',dict(formats),'issues',issues[:6],len(issues),flush=True)
    subprocess.run(['node','--max-old-space-size=4096',str(work/'geometry_audit.cjs'),str(models),str(audit/'models.json'),str(audit/'geometry.json')],check=True)
if __name__=='__main__':run()

