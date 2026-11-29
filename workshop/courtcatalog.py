from catalog import guard,maids,extras,books
import math
roster=[('N000','Albedo'),('E000','Aura Bella Fiora'),('E001','Mare Bello Fiore'),('N001','Cocytus'),('E002','Demiurge'),('E003','Shalltear Bloodfallen'),('H000','Sebas Tian'),('H001',"Pandora's Actor")]+[(f'EM0{j}',m[0]) for j,m in enumerate(maids)]+[(a,n) for a,n,*_ in extras]
# School techniques use gameplay verbs; their radius, potency, timing and cooldown are authoritative in the codex and object tooltips.
schools={
'Bulwark':'Shield Wall:ward|Hold the Crossing:root|Shieldbreaker:slam|Cover the Wounded:heal',
'Duelist':'Opening Cut:dart|Riposte Ward:ward|Crosscut:line|Finishing Thrust:execute',
'Frost':'Hoarfrost Lance:dart|Frozen Ground:root|Glacier Front:line|Cold Sanctuary:ward',
'Tempest':'Storm Fork:chain|Wind Step:step|Thunderhead:rain|Gale Funnel:pull',
'Wild Hunt':'Pack Call:wolf|Tracker’s Bolt:dart|Pin the Quarry:root|Pack Surge:haste',
'Restoration':'Triage Circle:heal|Restore Reserves:mana|Cleansing Touch:cleanse|Second Wind:renew',
'Shadow':'Veiled Step:step|Siphon:siphon|Nightfall:veil|Umbral Grasp:pull',
'Fire':'Cinder Lance:dart|Scorching Trail:line|Falling Embers:rain|Furnace Ring:field',
'Command':'Rally the Line:haste|Set the Watch:scout|Reserve Company:guards|Field Hospital:heal',
'Divination':'Read Vital Signs:read|Watchtower Beacon:scout|Break Enchantment:dispel|Return Route:home',
'Beastcraft':'Predator Rush:line|Howling Pack:wolf|Raking Talon:bleed|Den Refuge:renew',
'Fieldcraft':'Forward Camp:camp|Signal Flare:scout|Field Rations:renew|Pathfinder’s Step:step',
'Alchemy':'Caustic Flask:bleed|Restorative Draught:heal|Essence Distillate:mana|Purging Salt:cleanse',
'Sanctuary':'Hallowed Ground:fieldheal|Guardian Seal:ward|Break the Curse:dispel|Sanctuary Bell:renew',
'Artillery':'Long Shot:dart|Ranging Volley:rain|Penetrating Shot:line|Anchor Target:root',
'Grave':'Bone Guard:bones|Grave Chill:field|Steal Vitality:siphon|Death Sentence:execute',
'Swarm':'Brood Call:swarm|Venom Bite:bleed|Chitin Carapace:ward|Swarm Collapse:pull',
'Stone':'Stone Spire:dart|Seismic Wake:line|Shelter the Line:ward|Fault Line:slam',
'Arcana':'Arcane Missile:dart|Twin Echo:double|Mana Spring:mana|Sever the Weave:dispel',
'Commerce':'Supply Cache:camp|Hire Escorts:guards|Relief Caravan:relief|Read the Market:report',
'Stewardship':'Ring the Bell:scout|Welcome Table:fieldheal|Emergency Retreat:home|Distribute Stores:relief',
'Marsh':'Flood Tide:pull|Reed Ambush:dart|Riverward:ward|Spawning Pool:fieldheal',
'Performance':'Misdirection:veil|Encore:double|Company Rhythm:haste|Curtain Call:step'}
types={
'ward':('self',12,2200,'Nearby allies share a {p}-point barrier each for 8 seconds.'),
'root':('point',10,3,'Hold enemies in a 340-radius circle for {p} seconds.'),
'slam':('self',8,2600,'Strike enemies within 420 for {p} damage.'),
'heal':('point',8,2800,'Restore {p} life to each allied unit within 450.'),
'dart':('foe',4,3400,'Deal {p} damage to one enemy up to 1,500 range away.'),
'line':('point',7,1650,'Three overlapping bursts travel 900 range. Each deals {p} damage.'),
'execute':('foe',14,6500,'Execute an enemy below 25% health. Otherwise deal {p} damage.'),
'chain':('foe',9,4,'Lightning leaps to as many as {p} different enemies, weakening with each jump.'),
'step':('point',6,0,'Step onto open ground within 1,500 range.'),
'rain':('point',10,1300,'Three strikes hit a 420-radius circle over 1.4 seconds, each for {p} damage.'),
'pull':('point',10,2100,'Pull enemies halfway toward the center within 520 and deal {p} damage.'),
'wolf':('point',18,2,'Call {p} hunting beasts for 28 seconds.'),
'haste':('self',16,480,'Grant nearby allies up to {p} movement speed for 7 seconds.'),
'mana':('point',9,1200,'Restore {p} mana to every allied unit within 480.'),
'cleanse':('ally',7,2600,'Remove negative buffs and restore {p} life to one ally.'),
'renew':('self',12,1550,'Restore {p} life to nearby allies now and again after two seconds.'),
'siphon':('foe',8,3000,'Drain up to {p} life from one enemy and heal the caster by the amount drawn.'),
'veil':('self',14,8,'Become invisible for {p} seconds.'),
'field':('point',12,1350,'Three expanding pulses deal {p} damage each, reaching 600 radius.'),
'scout':('point',12,14,'Reveal a 1,200-radius area for {p} seconds.'),
'guards':('point',22,3,'Call {p} temporary guards for 30 seconds.'),
'read':('any',1,0,'Read the target’s life and mana. Local residents also reveal their current concerns.'),
'dispel':('any',7,1800,'Strip magical buffs from a foe or negative buffs from an ally. Summoned enemies also take {p} damage.'),
'home':('self',14,0,'Return this companion to Ainz at the edge of his formation.'),
'bleed':('foe',8,1150,'Three pulses deal {p} damage each to the same target.'),
'camp':('point',20,4,'Place a field cache with {p} healing pulses over six seconds.'),
'fieldheal':('point',14,1000,'A restorative circle pulses three times, healing allies for {p} each time.'),
'bones':('point',18,3,'Raise {p} skeletal bulwarks for 28 seconds.'),
'swarm':('point',16,4,'Release {p} carrion beetles for 25 seconds.'),
'double':('foe',6,2100,'Strike one foe twice, dealing {p} damage per hit.'),
'relief':('self',25,8,'Send local relief to the nearest settlement. Reduce regional alarm by {p} points.'),
'report':('self',2,0,'Read all settlement attitudes and the completed convoy count.')}
profiles={
'vanguard':'Bulwark,Duelist,Command,Stone,Fieldcraft,Sanctuary,Restoration,Divination,Arcana',
'ranger':'Wild Hunt,Artillery,Beastcraft,Tempest,Fieldcraft,Command,Divination,Restoration,Shadow',
'druid':'Stone,Restoration,Wild Hunt,Marsh,Sanctuary,Fieldcraft,Command,Divination,Arcana',
'ice':'Frost,Duelist,Bulwark,Command,Marsh,Stone,Tempest,Fieldcraft,Sanctuary',
'demon':'Fire,Shadow,Command,Arcana,Grave,Performance,Divination,Fieldcraft,Commerce',
'vampire':'Grave,Duelist,Shadow,Bulwark,Restoration,Divination,Arcana,Command,Tempest',
'martial':'Duelist,Bulwark,Restoration,Fieldcraft,Sanctuary,Command,Shadow,Divination,Stewardship',
'illusion':'Performance,Arcana,Shadow,Commerce,Divination,Command,Artillery,Stewardship,Fieldcraft',
'mage':'Tempest,Arcana,Divination,Shadow,Fire,Frost,Fieldcraft,Sanctuary,Restoration',
'medic':'Restoration,Sanctuary,Alchemy,Stewardship,Fieldcraft,Command,Divination,Marsh,Arcana',
'gunner':'Artillery,Fieldcraft,Shadow,Tempest,Alchemy,Command,Divination,Bulwark,Stone',
'poison':'Alchemy,Shadow,Swarm,Duelist,Fieldcraft,Divination,Restoration,Marsh,Performance',
'hive':'Swarm,Wild Hunt,Shadow,Grave,Fieldcraft,Command,Alchemy,Divination,Bulwark',
'beast':'Beastcraft,Wild Hunt,Fieldcraft,Stone,Command,Bulwark,Marsh,Tempest,Restoration',
'steward':'Stewardship,Commerce,Fieldcraft,Restoration,Command,Sanctuary,Divination,Alchemy,Performance',
'chief':'Marsh,Command,Duelist,Bulwark,Wild Hunt,Restoration,Fieldcraft,Stone,Stewardship',
'scholar':'Divination,Arcana,Alchemy,Commerce,Stewardship,Restoration,Shadow,Fieldcraft,Sanctuary'}
personal=[
('vanguard','Guardian Overseer','Aegis of the Throne:ward|Black Wing Intercept:step|Ginnungagap Arc:line|Hold Nazarick:guards'),
('ranger','Beast Tamer','Fenrir’s Call:wolf|Twin-Tree Volley:rain|Prey Scent:scout|Strider’s Signal:haste'),
('druid','Sixth Floor Druid','Earth Surge:line|Root Cathedral:root|Sheltering Grove:fieldheal|Forest Renewal:renew'),
('ice','Glacier Marshal','Fourfold Edge:double|Frozen Reach:root|Glacial Carapace:ward|Warrior’s Judgment:execute'),
('demon','Infernal Strategist','Hellfire Script:field|Hellhound Detail:wolf|Contract of Ash:bleed|Infernal Counsel:report'),
('vampire','Blood Valkyrie','Spuit Lance Thrust:siphon|Einherjar Escort:guards|Vermilion Pursuit:step|Blood Frenzy:haste'),
('martial','Steel Butler','Dragon Palm:slam|Flash Step:step|Merciful Hand:cleanse|Guardian of the Weak:ward'),
('illusion','Treasury Guardian','Borrowed Cadence:double|Seal the Treasury:ward|Counterfeit Presence:veil|Appraise Relic:read'),
('martial','Pleiades Captain','Iron Discipline:slam|Dullahan Guard:ward|Squad Rotation:haste|Captain’s Orders:guards'),
('medic','Battlefield Cleric','Moonlit Triage:fieldheal|Wolfskin Sprint:haste|Cruel Mercy:siphon|Moon Salve:cleanse'),
('mage','Lightning Caster','Twin Dragon Arc:chain|Maid’s Rebuff:dispel|Violet Lance:dart|Thunder Cage:root'),
('gunner','Automaton Sniper','Silent Shot:dart|Burst Fire:double|Rangefinder:scout|Suppressive Fire:rain'),
('poison','Predatory Slime','Caustic Embrace:bleed|Absorb Prey:siphon|Liquid Step:step|Dissolve Ward:dispel'),
('hive','Insect Adept','Needle Swarm:rain|Lip Bug Scout:scout|Brood Screen:swarm|Silken Snare:root'),
('medic','Sacrificial Sentinel','Martyr’s Seal:root|Last Benediction:ward|Halo of Mercy:renew|Watch the Eighth:scout'),
('vanguard','Siege Colossus','Siege Fist:slam|Thrown Monolith:dart|Stone Rampart:ward|Fortress Breaker:line'),
('medic','Sanctuary Keeper','Cherry Blossom Ward:ward|Shrine Offering:fieldheal|Sanctuary Passage:home|Sacred Thread:cleanse'),
('scholar','Diviner','Cradle Vision:scout|Sister’s Warning:ward|Unmask Intent:read|Red Thread:root'),
('medic','Merciful Healer','Household Grace:heal|Sanctuary Kitchen:camp|Protect the Innocent:ward|Dogged Rescue:step'),
('steward','Assistant Butler','Perfect Reception:relief|Clean Passage:cleanse|Service Bell:guards|Polished Silver:read'),
('poison','Examiner','Truth Needle:bleed|Nerve Lock:root|Vital Examination:read|Essence Sample:siphon'),
('hive','Black Capsule King','Royal Brood:swarm|Black Tide:field|Carapace Court:ward|Underfloor Passage:step'),
('demon','Lava Guardian','Magma Basin:field|Lava Spout:dart|Molten Grasp:pull|Obsidian Shell:ward'),
('illusion','Masked Demon','False Finale:veil|Harlequin Step:step|Cruel Refrain:double|Stage Curtain:ward'),
('beast','Forest King','Tail Sweep:slam|Forest King’s Roar:haste|Burrow Step:step|Wild Nose:scout'),
('beast','Hunting Wolf','Pack Howl:wolf|Silver Fang:bleed|Moonlit Trail:scout|Alpha Rush:line'),
('mage','Guardian Dragon','Wing Buffet:pull|Azure Breath:line|Aerial Sweep:scout|Scale Ward:ward'),
('chief','Lizardman Vanguard','Heavy Fist:slam|River Challenge:execute|Marsh Charge:line|Hide Shield:ward'),
('ice','Frost Pain Bearer','Frost Pain Arc:line|Iceburst:field|Stillwater Stance:ward|Hunter’s Finish:execute'),
('medic','White Scale Priest','Marsh Blessing:fieldheal|White Scale Cure:cleanse|Healing Reeds:camp|Water Scrying:scout'),
('chief','Tribal Chieftain','Chief’s Roar:haste|Tribal Muster:guards|Jawbreaker:double|Council Fires:relief'),
('chief','Goblin Commander','Goblin Horn:guards|Village Defense:ward|Field Kitchen:camp|Village Council:relief'),
('medic','Apothecary','Purple Potion:heal|Distilled Mana:mana|Herb Runner:step|Emergency Antidote:cleanse'),
('steward','Village Guide','Safe Shortcut:step|Shelter Bell:guards|Village Supper:renew|Carne Welcome:relief'),
('steward','Household Attendant','Safe House:camp|Quiet Errand:veil|Fresh Linen:cleanse|Household Appeal:relief'),
('mage','Imperial Scholar','Arcane Appraisal:read|Sixfold Salvo:rain|Mana Condenser:mana|Spell Sever:dispel'),
('vanguard','Sealed Guardian','Crimson Impact:slam|Sealed Core:ward|Pursuit Vector:step|Final Command:execute'),
('scholar','Tomb Librarian','Catalogue Weakness:read|Grave Marginalia:bones|Forbidden Index:dispel|Archivist’s Reserve:mana'),
('hive','Hive Guardian','Hatchery Wave:swarm|Larder Spines:line|Nest Trap:root|Brood Harvest:siphon'),
('steward','Sous-Chef','Field Stove:camp|Hearty Broth:fieldheal|Pepper Cloud:veil|Mise en Place:haste'),
('steward','Head Chef','Banquet Service:renew|Kitchen Brigade:guards|Restorative Feast:fieldheal|Provision the March:relief'),
('chief','Goblin Captain','Company Horn:guards|Shield Line:ward|Marching Order:haste|Captain’s Jab:dart'),
('ranger','Goblin Scout','Hidden Trail:step|Scout’s Signal:scout|Tripwire:root|Ambush Shot:dart'),
('illusion','Eight Fingers Broker','Underworld Contacts:scout|Paid Escort:guards|Silent Agreement:relief|Vanishing Act:veil')]
def base36(n):return '0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ'[n//36]+'0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ'[n%36]
def decode(line):return [u.split(':') for u in line.split('|')]
skills={};schoolids={}
def register(raw,name,mech,seed,personal=False):
 t,cd,p,desc=types[mech]
 if p>=1000:p=int(round(p*(1+(seed%5)*.055+(.25 if personal else 0))/25)*25)
 if personal and mech in ('chain','swarm','guards'):p+=1
 skills[raw]=dict(id=raw,name=name,mech=mech,target=t,cd=cd,p=p,desc=desc.format(p=p))
for j,(school,listing) in enumerate(schools.items()):
 schoolids[school]=[]
 for k,(name,mech) in enumerate(decode(listing)):
  raw='Cs'+base36(j*4+k);register(raw,name,mech,j+k);schoolids[school].append(raw)
members=[]
for j,((uid,name),(archetype,role,sign)) in enumerate(zip(roster,personal,strict=True)):
 first=[]
 for k,(title,mech) in enumerate(decode(sign)):
  raw='Cp'+base36(j*4+k);register(raw,title,mech,j+k,True);first.append(raw)
 pages=[('Signature arts',first)]+[(n,schoolids[n]) for n in profiles[archetype].split(',')]
 assert len(pages)==10 and len(set(x for n,page in pages for x in page))==40
 members.append(dict(raw=uid,name=name,role=role,archetype=archetype,pages=pages))

