from common import *
tag=sys.argv[1];test=root/('NewWorldQA-'+tag+'.w3x')
s=(stage/'war3map.j').read_text(encoding='utf8').replace('function main takes',(D/'check.j').read_text().replace('TAG',tag)+'\nfunction main takes')
s=s.replace('    call RunInitializationTriggers(  )','    call RunInitializationTriggers(  )\n    call TimerStart(CreateTimer(),.80,true,function TSRun)')
j=D/'qa.j';j.write_bytes(enc(s));compilej(j);shutil.copyfile(D/'install.tmp',test);h=opened(test,False);assert add(h,str(j),b'war3map.j',0x80000200,2,2);assert cl(h)

