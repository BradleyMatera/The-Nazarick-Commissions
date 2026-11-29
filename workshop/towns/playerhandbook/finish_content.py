from pathlib import Path
w=Path(__file__).parent
p=w/'make.py';s=p.read_text(encoding='utf8').replace('import wiki,plain,people,places','import wiki,plain,people,places,wiki_extra')
s=s.replace("wiki.intro)","wiki.intro+wiki_extra.lore_words())").replace("wiki.people())","wiki.people()+wiki_extra.extra_people())").replace("L.controls+plain.order_figure()","wiki_extra.screen_key()+L.controls+plain.order_figure()")
s=s.replace("st=body('play')","st=body('play')\nrelated=wiki_extra.related()")
s=s.replace("entry['id']='episode-'+str(ix)","entry['id']='episode-'+str(ix)\n    r=related[ix-1];entry.append(BS(p('Related places and people · '+link(r[0],r[1])+' · '+link(r[2],r[3])),'html.parser'))")
s=s.replace('group','group') # retain the navigation group names from the map guide
p.write_text(s,encoding='utf8')
p=w/'style.css';s=p.read_text(encoding='utf8')+'''
.game-key{position:relative;max-width:100%;line-height:0}.game-key i{display:grid;place-items:center;position:absolute;transform:translate(-50%,-50%);border-radius:50%;background:#fee9ad;color:#2a392d;border:2px solid #314f41;width:29px;height:29px;font:bold 17px/1 "Segoe UI",sans-serif;box-shadow:0 1px 4px #171d15}
''';p.write_text(s,encoding='utf8')

