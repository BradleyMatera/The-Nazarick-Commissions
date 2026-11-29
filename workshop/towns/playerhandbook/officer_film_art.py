"""Rebuild just the officer impact meshes and their dedicated light textures."""
from finish_spell_library import *
from officer_signatures import DESIGN,PALETTES
from books import fun
folder=work/'officer-film';patchdir=folder/'patch';patchdir.mkdir(exist_ok=True)
def writefile(path,data):
    f=patchdir/path;f.parent.mkdir(parents=True,exist_ok=True);f.write_bytes(data);return f
def build_art():
    specs=[]
    with ZipFile(dist/'World-Editor-Sources.zip') as z:
        for a,row in enumerate(DESIGN,1):
            s=fun('CompanyArt'+str(a-1))
            paths=re.findall(r'set fx="(Cast\\\\[^"]+\.mdx)"',s);assert len(paths)==8
            for i,(path,kind) in enumerate(zip(paths,row.split(),strict=True)):
                path=path.replace('\\\\','/');writefile(path,z.read(path))
                specs.append(dict(name=path,kind=kind,actor=a,slot=i))
            raw=paths[0].split('\\')[-1][:-6];tex='Cast/'+raw+'Light.blp';assert tex in z.namelist()
            # Additive blending in Warcraft uses black for transparency. Separate the bright center
            # from a wider, colored falloff and taper both ends of the stroke.
            y,x=np.mgrid[0:128,0:192];u=x/191*2-1;t=y/127
            co,hot=(np.array(list(bytes.fromhex(c))) for c in PALETTES[a-1].split())
            edge=np.exp(-5.9*u*u)*(0.66+0.34*np.sin(np.pi*t))
            core=np.exp(-31.*u*u)*(0.48+0.38*np.sin(np.pi*t))
            grain=.96+.04*np.sin(19*t+6*u+a)*np.cos(27*t-4*u)
            rgb=np.clip((edge[:,:,None]*co+(hot-co)*core[:,:,None])*grain[:,:,None],0,255)
            writefile(tex,blp_mips(Image.fromarray(rgb.astype('uint8')).resize((256,128),Image.Resampling.LANCZOS)))
    manifest=folder/'design.json';manifest.write_text(json.dumps(specs))
    subprocess.run(['node',str(work/'officer_signatures.cjs'),str(patchdir),str(manifest)],check=True)
    print(f'{len(specs)} distinct cast files, {len(DESIGN)} two-color light textures',flush=True)
if __name__=='__main__':build_art()
