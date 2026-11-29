from common import *
tag='chronRetest'
s=(D/'rosterproof.j').read_text().replace('chronRoster_',tag+'_')
units=[int(v) for v in sys.argv[1:]]
assert all(19<=i<=44 for i in units)
start=s.index('function EXRun takes');end=s.index('endfunction',start)
fn=s[start:end];fn=fn.replace('local integer idx=19+tick/6','local integer idx=0')
entries='\n'.join(('if' if k==0 else 'elseif')+' tick/6=='+str(k)+' then\n        set idx='+str(j) for k,j in enumerate(units))+'\n    else\n        call EXLog("complete","Retests completed")\n        call PauseTimer(GetExpiredTimer())\n        return\n    endif'
key='    call SaveInteger(udg_NzLedger,-9759,0,tick+1)';assert key in fn;fn=fn.replace(key,entries+'\n'+key)
s=s[:start]+fn+s[end:];s=s.replace('1.65,true,function ESRun','1.35,true,function EXRun')
p=D/'focused.j';p.write_bytes(enc(s));compilej(p);target=root/('NewWorldQA-'+tag+'.w3x');shutil.copyfile(D/'install.tmp',target);h=opened(target,False);assert add(h,str(p),b'war3map.j',0x80000200,2,2);assert cl(h)

