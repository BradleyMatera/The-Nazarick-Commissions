from depthbuild import *
import sys
variant=sys.argv[1];target=root/f'NewWorldQA-{variant}.w3x';shutil.copyfile(previous,target)
allfiles={str(p.relative_to(work)):p for p in work.rglob('*') if p.is_file()}
terrain={'war3map.w3e','war3map.w3i','war3map.doo','war3map.wpm','war3map.shd','war3map.mmp','war3map.w3r'}
if variant=='dtterrain':files={n:p for n,p in allfiles.items() if n in terrain}
elif variant=='dtcontent':files={n:p for n,p in allfiles.items() if n not in terrain}
elif variant=='dtdims':files={n:p for n,p in allfiles.items() if n in ('war3map.w3e','war3map.w3i','war3map.wpm','war3map.shd')}
elif variant=='dtdood':files={n:p for n,p in allfiles.items() if n in ('war3map.doo','war3map.w3r')}
else:raise ValueError(variant)
s=files.get('war3map.j',out/'war3map.j').read_text(encoding='utf8')
j=jf('DepthCheckBoot','nothing',r'''call PreloadGenClear()
call PreloadGenStart()
call Preload("boot")
call PreloadGenEnd("NazarickTests\\NAME_boot.txt")'''.replace('NAME',variant))
s=s.replace('function main takes',j+'function main takes').replace('    call RunInitializationTriggers(  )','    call RunInitializationTriggers(  )\n    call TimerStart(CreateTimer(),.1,false,function DepthCheckBoot)')
p=depth/(variant+'.j');p.write_bytes(enc(s));files['war3map.j']=p
h=opened(target,False)
for n,p in files.items():assert add(h,str(p),n.encode(),0x80000200,2,2)
assert cl(h)

