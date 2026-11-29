from pathlib import Path
p=Path(__file__).with_name('house_guide.py');s=p.read_text()
s=s.replace(" roster.save(H/'Household lineup.jpg',quality=94)",''' troop=C/'HouseholdService/92_stand.png';roster.paste(ImageOps.fit(art(troop),(247,183)),(250,5*215));tag(dr,(256,5*215+185),'Nazarick Maid',small)
 roster.save(H/'Household lineup.jpg',quality=94)''').replace('The 26 household officers, photographed in game.','The 26 named officers and the Nazarick Maid, photographed in game.')
s=s.replace("rig={'kid':","rig={'woman':'Villager Woman','kid':")
p.write_text(s)
p=p.with_name('house_accept.py');s=p.read_text().replace(" assert 'Cocytus' in payload"," maid,walk=payload('HouseholdService','maid').split(' / ');assert int(maid)==int.from_bytes(b'E005','big') and float(walk)>10\n assert 'Cocytus' in payload");p.write_text(s)

