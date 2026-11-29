from grip_album import *
def install():
    hd=(G/'verified.sha256').read_text();assert hd==digest(release)
    baseproof=json.loads((P/'playtest.json').read_text());grips=json.loads((G/'playtest.json').read_text())
    assert set(baseproof)==set(profiles) and set(grips)==set(roster)
    assert all(v['model']==digest(models/(k+'.mdx')) for k,v in grips.items())
    text=(G/'guide.html').read_text(encoding='utf8');HTMLParser().feed(text)
    assert all('<summary>'+escape(label(raw))+'</summary>' in text for raw in roster)
    assert '183 gallery entries' in text and 'Grip view' in text and 'Sixfold Slash of Light' in text
    assert digest(active) in (digest(seed),hd),'Installed map changed during this build'
    assert digest(guide) in ((P/'guide.seed').read_text(),digest(G/'guide.html')),'Guide changed during this build'
    if digest(active)!=hd:atomic(release,active)
    assert hd==digest(active)
    atomic(G/'guide.html',guide)
    atomic(G/'Weapon fittings.jpg',guide.parent/'Weapon fittings.jpg')
    atomic(G/'New World cast.jpg',guide.parent/'New World cast.jpg')
    for plate in ('Household lineup.jpg','Model comparison.jpg'):atomic(G/plate,guide.parent/plate)
    for d in (P,D,G):(d/'installed.sha256').write_text(hd)
    print(active,active.stat().st_size,hd)
if __name__=='__main__':install()

