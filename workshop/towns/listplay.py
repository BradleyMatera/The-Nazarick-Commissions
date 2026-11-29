from common import *
for p in sorted(maps.parent.rglob('*')):
 if not p.is_file() or p.suffix.lower() not in ('.w3m','.w3x','.w3n'):continue
 with p.open('rb') as f:b=f.read(512)
 label=b[8:].split(b'\0',1)[0].decode('cp1252',errors='replace')
 if re.search('overlord|nazarick|great tomp',label+' '+p.name,re.I):
  print(p.relative_to(maps.parent), '|',label[:80])

