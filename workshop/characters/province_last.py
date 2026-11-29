from province_album import *
from house_accept import logs
tag='ProvincialFinalCast'
assert payload(tag,'done')=='131 completed'
batch=['sE29','sE30',*reserve]
for n,raw in enumerate((P/(tag+'.order')).read_text().splitlines()):
 rc=int.from_bytes(raw.encode(),'big');result=[int(x) for x in payload(tag,'actor'+str(n)).split('/')]
 snaps=[C/tag/(str(2*n+side)+'_'+action+'.png') for side in (0,1) for action in ('stand','cast')]
 if result[:3]!=[rc,rc,2] or float(payload(tag,'walk'+str(n)))<=5 or not all(p.is_file() for p in snaps):
  print('Repeating',raw,result,flush=True);batch.append(raw)
import runpy
sys.argv=['province_trial','ProvincialFinalWorld',*dict.fromkeys(batch)];runpy.run_path(str(C/'province_trial.py'),run_name='__main__')

