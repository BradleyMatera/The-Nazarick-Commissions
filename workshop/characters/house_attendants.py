from pathlib import Path
c=Path(__file__).parent
p=c/'house_patterns.py';s=p.read_text().replace("def kit(raw,lod):", """PAT['NZ22']=('woman','302a30','d8b573','685348','b79158',1.,'Attendant')
maid_troop=('woman','252a37','46362d','4d5361','a7a7b0',.97,'Houseguard')
def kit(raw,lod):""").replace("or role=='Hound'","or role in ('Hound','Attendant','Houseguard')")
s=s.replace(" elif role=='Gauntlet':",""" elif role=='Attendant':
  # Cupped woven work basket with an arched handle attached to the wrist.
  center=hand+[2,1,-12]
  for tier in range(5):
   pts=[center+[6.2*math.cos(a),4.9*math.sin(a),tier*.95] for a in np.linspace(0,tau,25)];tube(pts,[.65]*len(pts),rh,3)
  for j in range(12):
   a=j*tau/12;v=center+[6.2*math.cos(a),4.9*math.sin(a),0];tube([v,v+[0,0,4.4]],[.55,.55],rh,2)
  pts=[center+[6.2*math.cos(a),0,4.4+8.7*math.sin(a)] for a in np.linspace(0,math.pi,17)];tube(pts,[.78]*len(pts),rh,3)
  for sg in [-1,1]:
   v=hp+[-4.4,sg*4.,5];tube([v,v+[-1.3,sg*3,-1],v+[-2.6,sg*3.5,-4.5]],[1.2,2.4,.3],head,0,.5)
 elif role=='Houseguard':
  for joint in (rh,lh):
   h=p(joint);orb(h,[3.35,3.3,3.7],joint,2);tube([h,h+[4,0,5],h+[9,0,14]],[.9,2.0,.07],joint,3,.34)
 elif role=='Gauntlet':""")
p.write_text(s)
p=c/'house_motion.py';s=p.read_text().replace("def qmul(a,b):","poses['NZ22']=('Offering hand','Sheltering gesture',(21,-32,24,8))\ndef qmul(a,b):");p.write_text(s)
p=c/'house_archive.py';s=p.read_text().replace(" if final:\n  # Keep", """ if final:
  # The unnamed household battle maid has a stock WC3 unit type of her own.
  troop='E005';female=assets/(troop+'.mdx');imports['House\\\\E005.mdx']=female
  patchrow(by[troop],'umdl',3,'House\\\\E005.mdx');patchrow(by[troop],'usca',1,.97)
  for j in range(0,len(dict(chunks(female.read_bytes()))[b'TEXS']),268):
   name=dict(chunks(female.read_bytes()))[b'TEXS'][j+4:j+264].split(bytes(1),1)[0].decode()
   if name.startswith('House'+chr(92)):imports[name]=assets/name.split(chr(92))[1]
  # Keep""".replace('House\\E005','House\\\\E005'))
p.write_text(s)
p=c/'house_accept.py';s=p.read_text().replace("('HouseholdDress',raws)","('HouseholdDress',raws[:-1]),('HouseholdService',['NZ22'])").replace("25 visual/movement","26 visual/movement");p.write_text(s)
p=c/'house_guide.py';s=p.read_text().replace("'N000':'A horned","'NZ22':'Tsuare wears a household apron and carries a woven work basket. Her gestures accompany her existing support skills.',\n'N000':'A horned").replace("5*215","6*215").replace("'H000':2}.get(raw,j)","'H000':2,'NZ22':0}.get(raw,j)").replace("else 'HouseholdDress');files","else 'HouseholdService' if raw=='NZ22' else 'HouseholdDress');files").replace('25 officers','26 officers').replace('25 household','26 household').replace('len(cards)==25','len(cards)==26').replace('Each fit carries','The unnamed Nazarick Maid also has her own uniform and paired blades. Each fit carries').replace('Supporting figures with','Tsuare’s place in the household follows the second season. <a href="https://www.youtube.com/watch?v=M2mNqEBRCMY">Crunchyroll’s New Maid scene</a>. Supporting figures with')
p.write_text(s)

