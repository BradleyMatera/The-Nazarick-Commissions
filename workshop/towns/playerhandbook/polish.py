from pathlib import Path
w=Path(__file__).parent
def edit(f,key,new):
 p=w/f;s=p.read_text(encoding='utf8');assert s.count(key)==1,key;p.write_text(s.replace(key,new),encoding='utf8')
edit('make.py','s=soup()','s=soup()\nimport cityspeech\ncity_count=cityspeech.improve(s)\nassert city_count>100,city_count')
edit('make.py','<meta name="viewport"', '<link rel="icon" href="data:,"><meta name="viewport"')
edit('make.py','<h2>Your first game</h2>', '<h2>Your first game</h2>')
edit('make.py',"L.court+p(link('officers'","L.court+head('Watch three officers work as a team')+p('Call Fenn, Zaryusu Shasha, and Nfirea Bareare. Have them stand near Ainz, then type <code>-escort</code>. Fenn can mark one enemy with <b>Scent the Prey</b>. Zaryusu can attack that marked enemy with <b>Frost Pain Lunge</b>. Nfirea can use <b>Emergency Dose</b> when a friend loses a lot of health. A mark is a signal that tells the team which enemy to focus on.')+p(link('officers'")
edit('make.py',"L.market+head('Where to buy and deliver cargo')","L.market+head('Try a shipment with a real buyer')+p('Start in '+marketrows[0][0]+'. Check its store with <code>-talk</code>. Choose <b>Collect '+marketrows[1][0]+'</b> if it can spare a load. Travel to '+next(marketrows[0][n] for n in range(1,15) if marketrows[2][n]==marketrows[1][0])+', which asks for this cargo. Talk to that council and pick <b>Deliver '+marketrows[1][0]+'</b>. Now you have helped both ends of the trade route.')+head('Where to buy and deliver cargo')")
edit('make.py','L.operations+html(x for x in regional[3]',"""L.operations+note('Example: You send a guardian to help Slane. The report comes in. The guardian is at full health. When you try to use the healing beds, the workers keep the supplies. Nobody needs care yet. That is a successful check, even though the number of stores stays the same.')+html(x for x in regional[3]""")
edit('make.py','L.districts+head(','''L.districts+head('Words you will see on job reports')+p('A <b>scout</b> goes ahead to look for danger. A <b>quartermaster</b> looks after supplies. A <b>drillmaster</b> trains troops. A <b>cordon</b> is a line of guards that limits where people can go. If a report says <b>interdiction</b>, someone is trying to stop a group or its supplies from getting through. A <b>palisade</b> is a tall wooden fence.')+head(''')
edit('make.py',"L.travel+html(","L.travel+head('Three different places with numbers')+p('Town 26 is Sea City. Town 28 is the Dragon Kingdom gate across the water. The Dragon Kingdom is also district 13. Type <code>-visit 13</code> to reach the district. Then use <code>-borough 28</code> to mark the right gate. Walk Ainz to the mark. Type <code>-ferry</code> to cross. To come back, stand near the island gate and use the same command.')+html(")
edit('wiki.py','A strong spell can clear the road, but the family still needs someone to walk beside them.','A strong spell can clear the road. The family still needs someone to walk beside them.')
edit('plain.py','A foe that resists instant death still takes a hit.','An enemy that resists instant death still takes damage.')
edit('wiki.py',"x=p('Start with a group.", "x=p('Start with a group.")

