from pathlib import Path
p=Path('retinue/voices.tsv');text=p.read_text(encoding='utf8')
add={
'Carne Village':["33|-|The apothecary is back. Fetch the injured from the palisade.","43|-|Agu knows the forest paths. The watch will hear the scouts."],
'E-Rantel':["11|-|Nabe of Darkness. An adventurer at the gate can speak for this party.","13|+|That visitor keeps drawing people away from the crowd. Bring the watch.","25|-|The Wise King is with the adventurers. Open the outer yard."],
'Great Forest of Tob':["26|-|The great wolf carries the scent of the forest. The hunters signal a clear path.","22|+|Insects on the game trails. Get the provisions off the ground."],
'Katze Plains':["12|-|A sharpshooter on the ridge. Mark a clear field of fire for the convoy."],
'Great Lake wetlands':["31|-|The Green Claw chief has come. Bring the council together."],
'Arwintar':["11|-|An adventuring caster. Send an academy observer to the gate.","17|-|A shrine keeper accompanies the delegation. Prepare a quiet chamber."],
'Re-Estize':["9|-|An armored maid has taken the front rank. Let her escort the petitioners.","24|+|The masked visitor has drawn a crowd. Keep the palace passage clear."],
'Nazarick':["20|-|The assistant butler is making his rounds. Clear the reception hall.","38|-|The librarian requires a record of the visit. Fetch the household register.","40|-|The bar has sent a steward. Bring the serving staff forward."],
'Slane Theocracy':["37|+|The sealed warrior carries an unfamiliar power. Move the procession off the street."],
'Roble Holy Kingdom':["18|+|A stranger watches behind a veil. Take the children back to the hospice.","41|-|The kitchens can feed the refugees. Clear the way to the storehouse."],
'Azerlisia highlands':["21|+|There are too many eyes on the injured miners. Keep the examiner outside."],
'Argland Council State':["15|+|The winged herald is unfamiliar. Request the council guard."],
'Dragon Kingdom':["12|-|A marksman for the watchtowers. Show the escort the threatened road."],
'Abelion Hills':["39|+|Something follows beneath the soil. Clear the low huts before the party passes."],
}
lines=[]
for l in text.splitlines():
 if '|' not in l:
  if lines:lines.extend(add.get(region,[]))
  region=l
 lines.append(l)
lines.extend(add.get(region,[]));p.write_text('\n'.join(lines)+'\n',encoding='utf8')
from collections import Counter
ns=Counter(int(l.split('|')[0]) for l in lines if '|' in l)
print('Unrecognized members',set(range(1,45))-ns.keys())

