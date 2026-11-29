import re
from html import escape as E
# Teach the player how to use a spell before giving the exact lines printed by Warcraft.
def plain_tip(t):
    pairs=[
    (r'\bExecute one living foe','Defeat one living enemy at once'),(r'\bdeath-immune target','target that can resist instant death'),(r'\bfoes?\b',lambda m:'enemies' if m[0].lower()=='foes' else 'enemy'),
    (r'\bPrime the next death spell','Get your next death spell ready'),(r'\bInscribe a ([\d,]+)-radius seal','Draw a magic circle with a radius of '+r'\1'),(r'\bClose to melee range','Move close enough to hit by hand'),(r'\bmelee range\b','close range'),(r'(?i)\bremovable negative buffs\b','harmful effects that magic can remove'),(r'\bnegative buffs\b','harmful effects'),(r'\bbase weapon damage\b','normal weapon damage'),(r'\bbase attack damage\b','normal attack damage'),(r'\bnonhero\b','non-hero'),(r'\bstaggered intervals\b','different times'),(r'\bsuccessive bursts\b','bursts in a row'),(r'\brestore (\d[\d,]*) life\b',r'give back \1 health'),(r'\brestoring (\d[\d,]*) life\b',r'giving back \1 health'),(r'\bthe caster\b','the person using the skill'),(r'\binto attacking you\b','so they attack you'),(r'\bProvoke nearby troops within (\d+) so they attack you','Make troops within '+r'\1'+' attack you'),(r'\bsnare\b','trap'),(r'(?i)\bimmobilize\b','stop'),(r'\b(?:[Pp])ermanently claim\b','Take control of'),(r'\bself sustain\b','stay alive'),(r'(?<=\d)s\b',' seconds'),(r'\bA death cry sweeps a 750-radius circle around Ainz\.','Ainz lets out a deadly cry. It spreads 750 units in all directions around him.'),(r'\bthree overlapping cuts\b','three cuts that cross the same space')]
    for a,b in pairs:t=re.sub(a,b,t)
    return t[:1].upper()+t[1:]
def tactic(t,name,typ,aim):
    l=t.lower()
    if name=='Grasp Heart':return 'Pick one living enemy. An enemy that resists instant death still takes damage.'
    if name=='Time Stop':return 'Use this when enemies are close to Ainz. They freeze in place. Damage from his book lands when time starts again.'
    if name=='Fireball':return 'Aim at the ground in the middle of a group. Enemies can move during the short wait before it lands.'
    if name=='Perfect Warrior':return 'Choose this when you want to fight in armor. Plan ahead because Ainz gives up his book magic for a short time.'
    if name=='Message':return 'Use it when you want local news without walking up to the council.'
    if 'inspect' in l:return 'Use it to learn about someone before you decide what to do next.'
    if any(v in l for v in ('reveal','lookout','scout the','sight radius')):return 'Use it to see what is ahead before your party goes there.'
    if 'damage that gets through' in l:return 'Use this on a friend who is about to take a heavy hit. Watch both health bars afterward.'
    if any(v in l for v in ('restore','heal','recovery magic')) and ('life' in l or 'heal' in l or 'health' in l):return 'Look for a friend whose health bar has dropped. Check the target rules below before you use it.'
    if any(v in l for v in ('shield','ward against','brace against','absorb the next','negate the next')):return 'Use it just before an enemy lands a hit. The shield has a limit and lasts only a short time.'
    if 'reveal' not in l and ('vision' in l or 'invisib' in l):return 'Try it before you cross dangerous ground. Read the effect to see who can still see you.'
    if any(v in l for v in ('slow','hold enemies','snare','kneel','stun','freeze enemies','root ')):return 'Use it to buy time when an enemy is moving into reach. Your team can act while the target struggles.'
    if any(v in l for v in ('summon','skeleton','call four','call a ','call two','goblin infantry','guards for','guard for')):return 'Check how long your helpers stay. Use the skill when you have time for them to reach the fight.' if any(v in l for v in ('summon','call ','raise ','guards for','guard for')) else ''
    if 'mark this target' in l or 'mark an enemy' in l:return 'Pick the enemy your group should focus on. A teammate may be able to use the mark.'
    if ('strike' in l or 'damage' in l or 'blast' in l or 'hit' in l) and ('radius' in l or 'circle' in l or 'nearby enemies' in l):return 'Look for enemies standing close together so the same attack can reach more than one.'
    if 'store' in l or 'supplies to' in l:return 'Try it in a district that needs supplies. Check the district report before and after.'
    return ''
def order_figure():
    return '''<figure class="order-demo"><figcaption>Read this order from left to right</figcaption><div><span><code>-envoy</code>Send a person</span><span><code>7</code>Sebas</span><span><code>8</code>Re-Robel</span><span><code>aid</code>Help the town</span></div><p>You are telling Sebas to go help the people of Re-Robel.</p></figure>'''
def quiz():
    return '''<h3>Can you read this order?</h3><p>You want Lupusregina to help at Carne’s gate while Ainz stays home. Pick the order you would type.</p><div class="quiz"><details><summary><code>-visit 1</code></summary><p>This sends Ainz himself to the Carne district. Look for the order that starts by sending an officer to one town.</p></details><details><summary><code>-envoy 10 4 aid</code></summary><p>Yes. The first number is Lupusregina. The second is Carne’s town number. The last word tells her to help.</p></details><details><summary><code>-recall 10</code></summary><p>This brings Lupusregina back after a job. It is the order to use when you want her home again.</p></details></div>'''
def clock_diagram():
    return '''<figure class="order-demo"><figcaption>A day at a town gate · game clock</figcaption><div><span><b>5 AM</b>The watch goes out. Farm work starts.</span><span><b>11 AM</b>Workers head to the market and farm.</span><span><b>4 PM</b>Goods go into storage.</span><span><b>8 PM</b>Families go home. The watch stays out.</span></div></figure>'''
def gate_diagram():
    states=[('25','Ordinary day','The watch goes about its work.'),('75','Welcome','A steward comes to meet the visitor.'),('0','Paper check','A clerk checks the order.'),('-42','Fear','Families head indoors.'),('-85','Levy','The visitor demands supplies.'),('45','Warning','The arm moves. A nearby town sent word.')]
    return '<figure class="signal-key"><figcaption>Look at the small arm on the gate tower</figcaption><div>'+''.join('<div><i aria-hidden="true" style="--angle:'+str(-int(a))+'deg"></i><b>'+b+'</b><span>'+c+'</span></div>' for a,b,c in states)+'</div></figure>'

