from courtlib import *
from copy import deepcopy
types.update({
 'echo':('self',32,18,'Create a physical fighting double for {p} seconds. Its copied weapon deals 75% base damage.'),
 'mantra':('point',20,5,'Compel ordinary enemy troops below level 8 in a 520 radius to kneel for {p} seconds. Heroes and structures resist.'),
 'copy':('ally',18,15,'Assume a named ally’s appearance for {p} seconds and gain 80% of its base weapon damage. The caster retains treasury techniques.'),
 'goblin':('point',24,5,'Rally {p} goblin infantry and a leader for 35 seconds.'),
 'mark':('any',2,0,'Inspect this unit’s health and mana. Residents identify their home and local council mood.'),
 'walk':('point',2,0,'Travel on foot to the marked ground.'),
 'watch':('point',10,10,'Establish a lookout at the point. Reveal a 1,200 radius for {p} seconds.'),
 'patrol':('point',3,0,'Patrol between the present position and the marked point.'),
 'cover':('ally',9,800,'Shield one ally against {p} damage for eight seconds.'),
 'rescue':('ally',12,600,'Move to an ally within range and restore {p} life.'),
 'brace':('self',10,1800,'Brace against the next {p} damage for eight seconds.'),
 'return':('self',2,0,'Walk back to the current position of Ainz.'),
 'fieldkit':('ally',9,600,'Restore {p} life to a single ally using supplies.'),
 'push':('foe',9,900,'Strike for {p} and drive a non-building target 260 range away.'),
 })
special={
0:'Damage Transference:cover|Black Wing Intercept:rescue|Ginnungagap Sweep:line|Hermes Trismegistus:brace',
1:'Fenrir Hunt:wolf|Whip of the Beast Tamer:line|Breath of Fear:mantra|Hunter’s Senses:watch',
2:'Earth Surge:line|Earthquake:field|Forest Shelter:fieldheal|Woodland Entanglement:root',
3:'God Slaying Emperor Blade:line|Frost Aura:field|Four-Armed Onslaught:double|Warrior’s Challenge:execute',
4:'Command Mantra:mantra|Demon Aspect Claws:double|Hellfire Wall:field|Infernal Summons:guards',
5:'Spuit Lance:siphon|Einherjar:echo|Negative Impact Shield:brace|Purifying Javelin:dart',
6:'Iron Fist:double|Martial Intercept:rescue|Pressure Point:push|Healing Ki:cleanse',
7:'Doppelgänger Form:copy|Treasury Appraisal:mark|Counterfeit Presence:veil|Treasury Guard:guards',
8:'Iron Fist:double|Dullahan Guard:brace|Shoulder Throw:push|Squad Intercept:rescue',
9:'Healing Magic:heal|Wolfskin Pursuit:step|Battle-Cleric’s Mace:push|Recovery Magic:cleanse',
10:'Twin Maximize Magic Chain Dragon Lightning:chain|Lightning:dart|Electrosphere:field|Invisibility:veil',
11:'Spellgun Snipe:dart|Spellgun Burst:double|Optical Camouflage:veil|Suppressing Fire:rain',
12:'Absorb Prey:siphon|Acid Digestion:bleed|Slime Body:brace|Acid Spray:line',
13:'Bullet Bug:dart|Blade Bug:double|Shield Bug:brace|Spider Talisman:root',
31:'Goblin General’s Horn:goblin|Village Defense:cover|Field Kitchen:camp|Village Council:relief',
33:'Village Path:walk|Lookout Signal:watch|Shared Supper:fieldkit|Carne Welcome:relief',
34:'Household Stores:camp|Quiet Errand:walk|Clean Bandages:fieldkit|Household Appeal:relief'}
rolelist={'vanguard':('Bulwark','Duelist'),'ranger':('Wild Hunt','Artillery'),'druid':('Stone','Restoration'),'ice':('Frost','Duelist'),'demon':('Fire','Command'),'vampire':('Grave','Duelist'),'martial':('Unarmed','Protection'),'illusion':('Performance','Command'),'mage':('Tempest','Arcana'),'medic':('Restoration','Protection'),'gunner':('Artillery','Firearms'),'poison':('Corrosion','Infiltration'),'hive':('Swarm','Silk'),'beast':('Beastcraft','Pursuit'),'steward':('Household','Commerce'),'chief':('Command','Warband'),'scholar':('Divination','Arcana')}
schools.update({'Unarmed':'Palm Strike:push|Bone Breaker:double|Sweeping Kick:slam|Finishing Blow:execute','Protection':'Take Cover:cover|Guard Stance:brace|Rush to Aid:rescue|Read Injuries:mark','Firearms':'Raking Burst:line|Full Auto:rain|Spotter:watch|Heavy Round:push','Corrosion':'Solvent Splash:field|Etch Armor:bleed|Corrosive Spit:dart|Consume:siphon','Infiltration':'Survey Mark:mark|Concealment:veil|Intercept:step|Tail Suspect:patrol','Silk':'Binding Thread:root|Insect Screen:swarm|Barbed Filament:line|Web Watch:watch','Pursuit':'Rushing Claws:double|Shoulder Charge:push|Track Quarry:watch|Maul:bleed','Household':'Prepare Stores:camp|Tend Wounds:fieldkit|Market Errand:walk|Send Provisions:relief','Warband':'Shield Bash:push|Call Sentries:guards|Shield Line:cover|Hold Ground:brace','Navigation':'Walk to Landmark:walk|Patrol the Road:patrol|Establish Lookout:watch|Return to Ainz:return','Expedition':'Read the Room:mark|Treat a Wound:fieldkit|Set up Camp:camp|Deliver Relief:relief','Service':'Find the Wounded:mark|Escort Home:return|Distribute Rations:fieldkit|Council News:report','Apothecary':'Healing Tincture:fieldkit|Mana Draught:mana|Remedy:cleanse|Herbal Cache:camp','Goblin Tactics':'Blunt Arrow:push|Goblin Reinforcements:goblin|Goblin Lookout:watch|Shield Bearers:cover','Field Command':'Muster Patrol:guards|Camp Defense:cover|Reconnaissance:watch|Field Dressings:fieldkit','Supply':'Count Stores:report|Set up Stove:camp|Bring a Meal:fieldkit|Donate Provisions:relief','Ice Sword':'Frost Pain Thrust:dart|Icy Burst:field|Cold Blade:line|Sword Guard:brace','Fangs':'Tail Sweep:slam|Fang Combination:double|Hunting Lunge:step|Hold Prey:root','Treasury':'Audit:mark|Vaultward:ward|Borrowed Face:copy|Secure the Passage:guards'})
override={0:('Bulwark','Protection'),4:('Fire','Field Command'),7:('Treasury','Performance'),9:('Restoration','Unarmed'),10:('Tempest','Arcana'),18:('Restoration','Household'),19:('Household','Service'),24:('Fangs','Pursuit'),25:('Fangs','Pursuit'),27:('Unarmed','Warband'),28:('Ice Sword','Duelist'),29:('Restoration','Protection'),31:('Goblin Tactics','Field Command'),32:('Apothecary','Household'),33:('Household','Service'),34:('Household','Service'),36:('Bulwark','Unarmed'),39:('Supply','Household'),40:('Supply','Service'),41:('Warband','Goblin Tactics'),42:('Artillery','Goblin Tactics'),43:('Commerce','Infiltration')}
# 6 pages of duties/techniques plus four alternative casting and command preparations. Counterpart cooldowns share a family.
abilities={};aliases={}
def entry(name,mech,slot,mode,scale,rawid=None):
 target,cd,p,desc=types[mech];base=(name,mech,slot,scale);key=base+(mode,)
 if key in aliases:return aliases[key]
 idx=len(abilities);raw='C'+''.join('0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ'[(idx//d)%36] for d in (1296,36,1));aliases[key]=raw
 if p>=500 and mech!='haste':p=max(60,int(round(p*scale/25)*25))
 rang=1450 if target!='self' else 0
 if mode=='reach':rang=2000 if target!='self' else 0;cd=max(3,math.ceil(cd*1.35));name+=' · Deliberate';p=int(round(p*1.25)) if p and mech not in ('haste',) else p
 if mode=='quick':cd=max(1,round(cd*.65));rang=1000 if target!='self' else 0;name+=' · Quick';p=max(1,int(p*.8)) if p and mech not in ('haste',) else p
 text=desc.format(p=p).replace('1,500',f'{rang:,}')
 abilities[raw]=dict(id=raw,name=name,mech=mech,target=target,cd=cd,p=p,desc=text,slot=slot,range=rang,family=aliases.get(base+('normal',),raw))
 return raw
for j,m in enumerate(members):
 arche,_,sign=personal[j];r1,r2=override.get(j,rolelist[arche]);scl=.23 if j in [19,31,32,33,34,39,40,43] else .64 if j in [27,28,29,30,41,42] else 1.0
 fields=[('Personal arts',special.get(j,sign)),(r1,schools[r1]),(r2,schools[r2]),('Navigation',schools['Navigation']),('Expedition',schools['Expedition']),('Local service',schools['Service'])]
 m['pages']=[]
 for z,(title,items) in enumerate(fields+[fields[0],fields[1],fields[0],fields[2]]):
  mode='normal' if z<6 else 'reach' if z<8 else 'quick'
  m['pages'].append((title+(' / Deliberate' if mode=='reach' else ' / Quick' if mode=='quick' else ''),[entry(n,me,k,mode,scl) for k,(n,me) in enumerate(decode(items))]))
def objects():
 a=parse(source('war3map.w3a'),True);u=parse(source('war3map.w3u'));am={r[1]:r for r in a[1]};um={r[1]:r for r in u[1]}
 shapes={'foe':'Az00','point':'Az13','self':'Az01','any':'Az63','ally':'Az70'}
 orders={'point':['flamestrike','blizzard','shockwave','rainoffire'],'self':['thunderclap','roar','howlofterror','fanofknives'],'unit':['acidbomb','thunderbolt','doom','chainlightning']}
 arts=['Az00','Az11','Az22','Az33','Az40','Az51','Az62','Az73','Az80','Az91']
 for i,(raw,d) in enumerate(abilities.items()):
  k=d['slot'];shape=d['target'];baseid=shapes[shape];p,_,mods=am[baseid];row=p,raw,deepcopy(mods);a[1].append(row)
  for key,t,val,lv,ptr in [('anam',3,d['name'],0,0),('atp1',3,d['name']+' ['+'QWER'[k]+']',1,0),('aub1',3,d['desc']+f"|n|cffffd277{d['cd']} sec recovery"+(f" | {d['range']} range" if d['range'] else '')+'|r',1,0),('Ncl6',3,orders[shape if shape in orders else 'unit'][k],1,6),('abpx',0,k,0,0),('ahky',3,'QWER'[k],0,0),('acdn',2,float(d['cd']),1,0),('aran',2,float(d['range'] or 1000),1,0),('aart',3,'ReplaceableTextures\\CommandButtons\\BTN'+arts[list(types).index(d['mech'])%len(arts)]+'.blp',0,0)]:patchrow(row,key,t,val,lv,ptr)
 p,_,mods=am['AzBK'];row=p,'CFlb',deepcopy(mods);a[1].append(row)
 for key,t,val,lv in [('anam',3,'Character folio',0),('atp1',3,'Character folio [B]',1),('aub1',3,'Equip four skills from this character’s ten pages. Related preparations share recovery.',1)]:patchrow(row,key,t,val,lv)
 ids=['U000']+[m['raw'] for m in members]+['NZMM','nzD8','nzD7']
 for j,raw in enumerate(ids):
  row=um[raw]
  for k,t,v in [('umdl',3,'Court\\'+raw+'.mdx'),('usca',1,1.38 if j in (4,16,46) else 1.14 if j==0 else 1.),('uico',3,'ReplaceableTextures\\CommandButtons\\BTNCourt'+raw+'.blp'),('uclr',0,255),('uclg',0,255),('uclb',0,255)]:patchrow(row,k,t,v)
  if 0<j<45:
   m=members[j-1];patchrow(row,'uhab',3,'');patchrow(row,'uabi',3,('AInv,' if row[0][0].isupper() else '')+'CFlb,'+','.join(m['pages'][0][1]));patchrow(row,'utub',3,m['role']+'. Open the character folio with B.');patchrow(row,'ucpt',2,.20)
 emit('war3map.w3u',pack(u));emit('war3map.w3a',pack(a,True))

