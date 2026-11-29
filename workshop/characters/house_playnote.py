from house_accept import *
from release import atomic
from html import escape
from pathlib import Path
def finish():
 t=payload('HouseholdService','team').split(' / ');assert t[:2]==['1','1'] and float(t[2])>0
 acts=payload('HouseholdService','actions');assert all(v in acts for v in ['Scent the Prey','Frost Pain Lunge','Emergency Dose'])
 p=H/'field-guide.html';assert digest(guide)==digest(p)
 old=p.read_text(encoding='utf8');needle='Your explicit target order takes priority.</p>';addition='<p><strong>Try the three-officer escort.</strong> Open <code>-summon</code> and bring Fenn, Zaryusu Shasha and Nfirea Bareare to Ainz. Enter <code>-escort</code> with all three nearby and engage a hostile. Fenn can open with <em>Scent the Prey</em>, Zaryusu can spend the mark with <em>Frost Pain Lunge</em>, and Nfirea can use <em>Emergency Dose</em> on a badly hurt ally. These three actions occurred together in a live test. <code>-standdown</code> ends the escort.</p>'
 assert old.count(needle)==1;p.write_text(old.replace(needle,needle+addition),encoding='utf8');atomic(p,guide)
if __name__=='__main__':finish()

