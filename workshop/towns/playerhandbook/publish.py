from source import *
import os,tempfile
if __name__=='__main__':
    assert digest(guide)==digest(work/'original.html'),'Guide changed since the source copy was taken'
    assert digest(active)==(town/'boroughlife/installed.sha256').read_text().strip(),'Installed map changed since the source check'
    candidate=work/'finished.html';h=digest(candidate)
    with tempfile.NamedTemporaryFile(dir=guide.parent,prefix='field-guide-',suffix='.tmp',delete=False) as t:target=Path(t.name)
    try:
        shutil.copyfile(candidate,target);assert digest(target)==h
        os.replace(target,guide)
    finally:target.unlink(missing_ok=True)
    assert digest(guide)==h
    print('Published verified guide',guide,h)

