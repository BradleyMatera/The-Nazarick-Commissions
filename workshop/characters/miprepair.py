from nativeforge import *
import subprocess,shutil
from PIL import Image
texconv=A/'texconv.exe'
def repair():
 scratch=A/'mips';scratch.mkdir(exist_ok=True)
 for p in list(F.glob('N*.dds'))+list(F.glob('Surface*.dds')):
  source=F/('B'+p.name[4:]) if p.name.startswith('N') else None
  inp=scratch/(p.stem+'.png');Image.open(p).save(inp)
  subprocess.run([str(texconv),'-nologo','-y','-f',('BC1_UNORM' if source is not None and source.read_bytes()[84:88]==b'DXT1' else 'BC3_UNORM'),'-m','0','-o',str(scratch),str(inp)],check=True,stdout=subprocess.DEVNULL)
  out=(scratch/p.name).read_bytes()
  if source is not None:
   h=source.read_bytes()[:128];assert h[84:88] in (b'DXT5',b'DXT1') and len(out)==source.stat().st_size,(len(out),source.stat().st_size);out=h+out[128:]
  p.write_bytes(out)
if __name__=='__main__':repair()

