from grip_verify import *
def update(raws):
    assert release.resolve().parent==G.resolve() and release.resolve()!=active.resolve()
    if '--staged' in raws:
        raws.remove('--staged')
        assert 'p156' in (G/'war3map.j').read_text(encoding='utf8')
    else:assert digest(release)==(G/'verified.sha256').read_text().strip()
    changed=json.loads((G/'changed.json').read_text())
    h=opened(release,False)
    try:
        for raw in raws:
            p=models/(raw+'.mdx')
            for key in ([base_path(raw),'Forge\\N001.mdx'] if raw=='N001' else [base_path(raw)]):
                assert str(p)==changed[key] and add(h,str(p),key.encode(),0x80000200,2,2),raw
    finally:cl(h)
    verify()
if __name__=='__main__':update(sys.argv[1:])

