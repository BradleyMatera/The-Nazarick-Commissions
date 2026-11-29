from pathlib import Path
w=Path(__file__).parent
def edit(f,old,new):
 p=w/f;s=p.read_text(encoding='utf8');assert s.count(old)==1,(f,old[:80]);p.write_text(s.replace(old,new),encoding='utf8')
edit('books.py','from html import escape as E','from html import escape as E\nfrom plain import plain_tip,tactic')
edit('books.py','    return \'<article class="spell"', '''    easy=plain_tip(tip);use=tactic(tip,q['anam'],typ,target)
    how='Press '+q['ahky']+' or click the skill. '+(target[:1].upper()+target[1:]+'.' if typ else 'It starts right away.')
    extra='<p class="use"><b>Try it.</b> '+E(use)+'</p>' if use else ''
    info='<p><b>How to use it.</b> '+E(how)+'</p>'+extra
    stats='<details class="exact"><summary>Game card and numbers</summary><p>'+E(tip)+'</p><small>'+E(' · '.join(facts))+'</small></details>'
    return '<article class="spell"''')
edit('books.py',"E(tip)+'</p><small>'+E(' · '.join(facts))+'</small></article>'","E(easy)+'</p>'+info+'<small>'+E(facts[1])+'</small>'+stats+'</article>'")
edit('make.py','from reference import commands,trouble','from reference import commands,trouble\nimport wiki,plain,people,places')
edit('make.py',"""p(f'Find this gate with {cmd("-borough "+str(num))}.')""","""p(E(places.walks[num-1]))+p(f'Find this gate with {cmd("-borough "+str(num))}.')""")
edit('make.py',"chapter('start','Getting started'",'''chapter('start','Getting started' '' '.replace' '' ''') if False else None
edit('make.py',"L.start)\nchapter('controls'",'''p('New to Warcraft? Ainz is the person you control. The little map in the bottom corner shows the world. Click a character to choose them. Right-click the ground to tell them where to go. You can start with one short trip.')+p('To open the map, go to Warcraft III’s custom games and choose <b>Overlord - The Nazarick Commissions</b> in the Download folder. If it is already open in World Editor, use <b>Test Map</b>. Once you see Ainz and the small map, begin below.')+L.start+p(link('screen-walk','See all five pictures of the Carne order →'))+cards([('lore','New to Overlord?','Meet Ainz and find out why Carne matters.'),('anime-wiki','Watch the story unfold','Explore the first three seasons in pictures.')]))
chapter('lore','The Overlord wiki','What is Overlord?','Meet the ruler of Nazarick and the people who live beyond its gates.',wiki.intro)
chapter('anime-wiki','The Overlord wiki','The anime in pictures','Explore twelve turning points from the first three seasons.',wiki.timeline())
chapter('people-wiki','The Overlord wiki','Who’s who','Meet the guardians, maids, villagers, and rulers.',wiki.people())
chapter('places-wiki','The Overlord wiki','Kingdoms and places','Find out who lives where and why each place matters.',wiki.places_wiki())
chapter('screen-walk','Getting started','Send a guardian in pictures','Follow Cocytus from the town menu to his first visit.',wiki.picture_lesson())
chapter('controls' ''')
edit('make.py','L.controls)','L.controls+plain.order_figure()+plain.quiz())')
edit('make.py','L.towns+html(town_extra)','L.towns+plain.gate_diagram()+plain.clock_diagram()+html(town_extra)')
edit('make.py',"p('<b>Field specialty</b> · '+E(job))","p(E(people.profiles[num-1]))+p('<b>What this person does on a job</b> · '+E(job))")
edit('make.py',"st=body('play');episodes=",'''st=body('play')
for ix,entry in enumerate([a for a in st if a.name=='details'],1):
    entry['id']='episode-'+str(ix)
    entry.append(BS(p(link('arc-'+str(ix),'See the anime still and learn why this scene matters.')),'html.parser'))
episodes=''')
edit('make.py',"str(st[-1])","str(st[-1])")
edit('make.py',"L.districts+html([e for e in body('orders') if e.name in ('ol','p')])","L.districts+head('Three orders you can try')+html([e for e in body('orders') if e.name in ('ol','p')])+head('What people remember')+html(direct(s.find('h2',string='What the kingdoms remember')))")
edit('make.py','    for ix,(k,g,title,sub,c) in enumerate(sections):',"""    order=['start','screen-walk','controls','lore','anime-wiki','people-wiki','places-wiki','magic','ainz-books','court','officers','story','travel','towns','districts','trade','residents','regions','field','tomb','sanctum','gallery','command-list','help']
    sections.sort(key=lambda item:order.index(item[0]))
    assert len(sections)==len(order)
    for ix,(k,g,title,sub,c) in enumerate(sections):""")
edit('make.py',"The Nazarick Commissions | Player’s field guide","The Nazarick Commissions | Field guide and Overlord wiki")
edit('make.py','<p>Player’s field guide</p>','<p>Player’s field guide &amp; Overlord wiki</p>')

