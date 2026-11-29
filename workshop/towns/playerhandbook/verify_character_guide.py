from source import *
from collections import Counter
s=BS((work/'cast-guide.html').read_bytes().decode(),'lxml')
ids=Counter(a['id'] for a in s.select('[id]'));assert not [i for i,n in ids.items() if n!=1]
bad=[a['href'] for a in s.select('a[href^="#"]') if a['href'][1:] not in ids and not a['href'].startswith('#find=')];assert not bad,bad[:20]
assert len(s.select('.character-page'))==349 and len(s.select('#character-wiki .who-list li'))==349
assert len(s.select('article.spell'))==2172
assert all(s.find(id=x['data-copy']).get('src','').startswith('data:image/') for x in s.select('img[data-copy]'))
print('349 wiki pages; 2172 original spell cards; all fragment links and picture references resolved')

