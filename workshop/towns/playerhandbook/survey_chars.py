from books import *
s=BS((work/'finished.html').read_text(encoding='utf8'),'lxml')
cat=json.loads((root/'characters/sanctum/catalog.json').read_text(encoding='utf8'))
if __name__=='__main__':
 print([(k,v) for k,v in names.items()][:4]);print([(k,f.get('id'),f.name) for k in ('gallery','residents','towns','officers','chapters') if (f:=s.find(id=k))])
 for sid in ['gallery','residents','towns','officer-1','start','sanctum']:
  f=s.find(id=sid)
  if f:print(sid,' '.join(f.stripped_strings)[:1750],[(a.name,a.get('id'),a.get('class')) for a in f.select('details,h4,img')[:6]])
 print('LIST',[(i,r['name']) for i,r in enumerate(cat)])
 for x in BS((work/'people-site1.tmp').read_bytes().decode(),'lxml').select('.charaprof-set'):print(x['id'],x.select_one('.entry-title').find(string=True).strip(),end=' / ')
 print()

