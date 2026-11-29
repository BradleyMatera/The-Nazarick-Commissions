from base_fw import *
p=base/'album_fw.py';s=p.read_text()
needle=" p+=['</tbody></table><details><summary>Field portraits and the six supply posts</summary>']"
repl=""" p.append('</tbody></table><p>The porters keep the store when Carne is full, the patient is already healed, the officer has no missing mana, or a ward of at least 1,400 is still active.</p>')
 p.append('<details><summary>How to read the signal arm</summary><p>These are the four signals at the challenge gong in the eastern forest.</p>')
 for j,state in enumerate(('Off duty · bare crossbar','Welcome · teal','Escort · amber','Cordon · red')):
  p.append(f'<figure><img style="max-width:100%;height:auto" src="{embed(frame(tag,40+j,"stand"))}" alt="{escape(state)}"><figcaption>{escape(state)}</figcaption></figure>')
 p.append('</details><details><summary>Field portraits and the six supply posts</summary>')"""
assert s.count(needle)==1;s=s.replace(needle,repl);p.write_text(s)

