from spell_artwork import *
from collections import Counter
import base64,hashlib
def check_guide():
    guide_soup=BS((work/'cast-guide.html').read_bytes().decode(),'lxml')
    decoded=set();formats=Counter()
    for el in guide_soup.select('img'):
        uri=el.get('src')
        if not uri and el.has_attr('data-copy'):uri=guide_soup.find(id=el['data-copy']).get('src')
        if not uri or not uri.startswith('data:image/'):continue
        b=base64.b64decode(uri.partition(',')[2]);sha=hashlib.sha256(b).digest()
        if sha in decoded:continue
        with Image.open(BytesIO(b)) as img:
            assert min(img.size)>0;img.load();formats[img.format]+=1
        decoded.add(sha)
    assert len(guide_soup.select('article.spell .spell-icon'))==2172
    assert len(decoded)>70
    print('Decoded',len(decoded),'distinct guide illustrations',dict(formats))
def check_objects():
    with ZipFile(dist/'World-Editor-Sources.zip') as z:
        for name,ability in [('war3map.w3a',True),('war3map.w3u',False)]:
            base=parse(z.read(name),ability);after=parse((out/name).read_bytes(),ability)
            assert len(base)==len(after)
            changes=Counter()
            for aa,bb in zip(base,after):
                assert len(aa)==len(bb)
                for a,b in zip(aa,bb):
                    assert a[:2]==b[:2]
                    def fields(r):return {f[:4]:f[4:] for f in r[2]}
                    p,q=fields(a),fields(b);assert p.keys()==q.keys(),a[:2]
                    for field in p:
                        if p[field]!=q[field]:
                            assert field[0]==('aart' if ability else 'umdl')
                            changes[field[0]]+=1
            print(name,dict(changes),'field values changed')
if __name__=='__main__':check_objects();check_guide()

