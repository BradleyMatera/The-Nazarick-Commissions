from common import *
import tempfile
def chunks(h,n,p):
 if not extract(h,n.encode(),str(p),0):return b''
 return p.read_bytes()
def inventory(h,p):
 manifest={n.lower() for n in chunks(h,'(listfile)',p).decode().splitlines()}
 script=chunks(h,'war3map.j',p).decode('utf8',errors='replace')
 funcs=set(re.findall(r'^function (\w+) takes',script,re.M))
 objects={}
 for file,level in [('war3map.w3u',False),('war3map.w3a',True),('war3map.w3t',False),('war3map.w3b',False),('war3map.w3d',True)]:
  data=chunks(h,file,p)
  objects[file]=set(r[1] for r in parse(data,level)[1]) if data else set()
 return manifest,funcs,objects
if __name__=='__main__':
 with tempfile.TemporaryDirectory() as tmp:
  scratch=Path(tmp)/'member';h=opened(D/'install.tmp');now,functions,objs=inventory(h,scratch);cl(h)
  archives=sorted(maps.glob('Overlord - *.w3x'))+[maps/'Great Tomp of Nazarick v1.4.w3x']
  result={}
  for arc in archives:
   h=opened(arc);names,fns,old=inventory(h,scratch);cl(h)
   result[arc.name]={'sha256':digest(arc),'missingFiles':sorted(names-now),'missingFunctions':sorted(fns-functions),'missingIds':{key:sorted(rows-objs[key]) for key,rows in old.items() if rows-objs[key]}}
   print(arc.name,len(names),len(fns),len(names-now),len(fns-functions),result[arc.name]['missingIds'])
  (D/'preservation.json').write_text(json.dumps(result,indent=2))

