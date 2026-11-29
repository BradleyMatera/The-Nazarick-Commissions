from pathlib import Path
for name in ['company_build.py','company_design.py']:
 p=Path(name);lines=p.read_text(encoding='utf8').splitlines()
 for i,l in enumerate(lines):
  if any(k in l for k in ['bodyguard','packorder',"name=='hound'",'local real shield','ranged={']):lines[i]=l.replace(chr(92)*2,chr(92))
 p.write_text('\n'.join(lines)+'\n',encoding='utf8')

