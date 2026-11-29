from pathlib import Path
w=Path(__file__).parent;p=w/'make.py';s=p.read_text(encoding='utf8')
s=s.replace('import cityspeech\ncity_count=', 'import cityspeech,older\nolder.simplify(s)\ncity_count=')
s=s.replace('html(san[idx:]))',"""head('How to read the pictures')+p('Each row shows what the same character looks like while standing, walking, attacking, or casting. Look at the hands first. A sword should turn with the hand that holds it. Then look at the feet and shoulders as the body moves. In the Sanctum, use <b>Grip view</b> to look from the side. Press <b>Full view</b> to step back.')+p('A <b>rig</b> is the hidden frame that makes a 3D character move. Its moving parts are called bones, even on a suit of armor. A <b>mesh</b> is the outer shape you see. It is made of tiny triangles. You can use the picture and spell names without knowing how many triangles a model has.')+html(san[idx:]))""")
p.write_text(s,encoding='utf8')

