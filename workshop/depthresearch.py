from depthdata import *
def inspect(path):
 h=opened(path);names=set();ls=depth/'reference-list.tmp';im=depth/'reference-imports.tmp'
 a=extract(h,b'(listfile)',str(ls),0)
 if a:names.update(ls.read_bytes().decode('latin1').lower().splitlines())
 b=extract(h,b'war3map.imp',str(im),0)
 if b:
  for rec in im.read_bytes()[8:].split(b'\0'):
   if rec:names.add(rec[1:].decode('latin1').lower())
 # Treat default import aliases as one listed asset, irrespective of directory prefix.
 norm=set(n.replace('/','\\').removeprefix('war3mapimported\\') for n in names)
 count=lambda ext:sum(s.endswith(ext) for s in norm)
 print(path.name, f'{path.stat().st_size/1048576:.2f}',a,b,count(('.mdx','.mdl')),count(('.blp','.tga','.dds')))
 if extract(h,b'war3map.wts',str(ls),0):
  strings=re.findall(r'\{\s*([^{}]{4,95}?)\s*\}',ls.read_bytes().decode('utf8','ignore'));pattern='(job|hospital|workshop|chamber|saga|duel|tournament|temple|shop|arena|training|market)'
  print('   ',[s.strip() for s in strings if re.search(pattern,s,re.I)][:13])
 cl(h)
for n in ['AngelArenaAllstars2.2.1b.w3x','DBZ Tribute Elite 2.3.1t.w3x','DBZ_Tribute_Elite_v2.1ly_slk.w3x','Loap Medieval Times v8.5.w3x']:inspect(src.with_name(n))

