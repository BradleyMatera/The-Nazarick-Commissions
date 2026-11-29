from pathlib import Path
c=Path(__file__).parent
p=c/'house_archive.py';s=p.read_text();s=s.replace('def prime():','''baseline=C/'sanctum/workspace.tmp'
def approved_input():
 current=digest(active)
 return current==marker.read_text().strip() or ((H/'installed.sha256').exists() and current==(H/'installed.sha256').read_text().strip())
def prime():''').replace("assert marker.read_text()==current,'Installed map changed before project assets were rebuilt'","assert approved_input() and digest(baseline)==marker.read_text().strip(),'Installed map or archived starting map changed outside the workbench'").replace("shutil.copyfile(active,dest)","shutil.copyfile(baseline,dest)");p.write_text(s)
p=c/'house_verify.py';s=p.read_text().replace('orig=opened(active);','orig=opened(baseline);');p.write_text(s)
p=c/'house_accept.py';s=p.read_text().replace("assert digest(active)==(native_at/'original.sha256').read_text().strip(),","assert approved_input(),");p.write_text(s)

