from pathlib import Path
d=Path(__file__).parent
f=d/'editor.ps1';s=f.read_text()
s=s.replace("""if($win.MainWindowTitle -notlike '*The Nazarick Commissions.w3x]*' -or $win.MainWindowTitle.Contains('*'))""","""$known=(Get-Content towns/preservation.json -Raw | ConvertFrom-Json).PSObject.Properties.Name
 $caption=$win.MainWindowTitle
 $name=if($caption -match '\\[([^\\]]+)\\]$'){[IO.Path]::GetFileName($matches[1])}else{''}
 if($name -notin $known -or $caption.Contains('*'))""")
f.write_text(s)
f=d/'build.py';s=f.read_text().replace("temp=D/'install.tmp';assert digest(active)==sig\n shutil.copyfile(active,temp)","temp=D/'install.tmp';baseline=root/'council'/active.name;assert digest(baseline)==sig\n shutil.copyfile(baseline,temp)")
f.write_text(s)
f=d/'regression.py';s=f.read_text().replace("# Once the old commission",'''source=source.replace('from charter_build import *',"""from common import *
out=root/'council'
def replace(s,a,b):
 assert a in s,a
 return s.replace(a,b,1)
def changefn(s,name,a,b):
 start=s.index('function '+name+' takes')
 stop=s.index('endfunction',start)
 return s[:start]+replace(s[start:stop],a,b)+s[stop:]
""")
# Once the old commission''');f.write_text(s)

