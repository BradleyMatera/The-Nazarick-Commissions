# IDs, rules and descriptions used by both Object Editor and the runtime.
books=[
('Death magic',[
('Grasp Heart','DeathCoil',1,5,'Execute one living foe. A death-immune target instead takes 8,000 damage.'),
('Cry of the Banshee','HowlOfTerror',0,12,'A death cry sweeps a 750-radius circle around Ainz.'),
('True Death','DeathPact',1,9,'Pronounce death on one foe. During Time Stop the verdict waits for time to resume.'),
('The Goal of All Life Is Death','DeathAndDecay',0,32,'Prime the next death spell for 15 seconds. Its victims die after a twelve-second countdown, even through death resistance.')]),
('Destruction',[
('Reality Slash','VorpalBlades',2,4,'Cut across 1,100 range. Three overlapping cuts can strike a large target more than once.'),
('Vermilion Nova','BreathOfFire',1,5,'Engulf a single enemy in fire for three successive bursts.'),
('Chain Dragon Lightning','ChainLightning',1,7,'Lightning leaps between up to eight distinct enemies in a 700 radius per jump.'),
('Nuclear Blast','Infernal',2,16,'A warning circle erupts in two expanding shock fronts, reaching 1,250 radius.')]),
('Super-tier',[
('Fallen Down','Starfall',2,18,'Inscribe a 950-radius seal. After two seconds a column of light deals 28,000 damage.'),
('Ia Shub-Niggurath','DeathAndDecay',2,24,'Sacrifice living enemies within 1,800. Every eight sacrifices call another Dark Young, starting with the first, up to five.'),
('Creation','Brilliance',2,15,'Invoke the frozen lake. Enemies entering a 900-radius field are held in ice during three successive pulses.'),
('Pantheon','Resurrection',2,24,'Call six high angels to hold the chosen ground for 45 seconds.')]),
('Space and time',[
('Time Stop','Slow',0,22,'Freeze enemies within 1,400 for six seconds. Damage from the grimoire waits until time resumes.'),
('Greater Teleportation','Blink',2,2,'Move Ainz to any reachable point on the battlefield.'),
('Gate','MassTeleport',2,8,'Transfer Ainz and nearby mobile allies to the destination.'),
('Black Hole','DarkSummoning',2,12,'A singularity draws enemies inward on three pulses, then collapses.')]),
('Necromancy',[
('Create Middle Tier Undead','SkeletonWarrior',2,4,'Raise a permanent Death Knight at the chosen point.'),
('Create High Tier Undead','FrostWyrm',2,10,'Raise a Doom Lord and two Death Warriors.'),
('Summon Undead 10th','AnimateDead',2,12,'Call an Elemental Skull for 60 seconds. Its magical attack supports the front line.'),
('Negative Burst','UnholyAura',0,5,'Release negative energy. Harm enemies and restore nearby allied undead, including Ainz.')]),
('Battle magic',[
('Triplet Maximize Magic Arrow','SearingArrows',1,3,'Hit one enemy with three staggered magic bolts.'),
('Dragon Lightning','ChainLightning',1,3,'Strike a target with lightning. Nearby foes suffer the discharge.'),
('Gravity Maelstrom','Cyclone',2,9,'Crush a wide area and drag survivors toward the center.'),
('Call Greater Thunder','Monsoon',2,8,'Three thunderbolts strike the chosen ground in succession.')]),
('Body and defenses',[
('Perfect Warrior','Avatar',0,10,'Assume Momon’s armored form for 20 seconds. Gain 3,200 bonus attack damage and lose access to grimoire magic until the form ends.'),
('Body of Effulgent Beryl','Devotion',0,9,'Negate the next incoming attack within 18 seconds.'),
('Greater Hardening','StoneForm',0,12,'Reduce incoming damage by 75 percent for 15 seconds.'),
('Life Essence','Heal',1,2,'Read a unit’s current and maximum life and mana, including a hostile unit.')]),
('Field command',[
('Greater Lethal','DeathCoil',1,4,'Flood one allied undead with negative energy, restoring 12,000 life.'),
('Summon Greater Elemental','SummonWaterElemental',2,9,'Call a Primal Fire Elemental for 45 seconds.'),
('Shark Cyclone','Tornado',2,11,'A roaming storm tears through three positions toward the chosen point.'),
('Wall of Skeleton','RaiseDead',2,7,'Raise a curved barricade of seven skeletal guards for 24 seconds.')])]
guard=[
('N000','Black Guard','Defend',0,9,'Shield nearby allies against the next 2,400 damage for eight seconds.'),
('E000','Beast Tamer','SpiritWolf',2,10,'Call two hunting beasts to the marked ground for 35 seconds.'),
('E001','Forest Pulse','Tranquility',2,9,'Restore allies in the circle twice, with a second pulse after two seconds.'),
('N001','Glacial Cleave','FrostNova',2,6,'Send three overlapping bursts of frost down a line.'),
('E002','Hellfire Mantle','ImmolationOn',2,8,'Brand an area with three increasingly wide blasts of hellfire.'),
('E003','Spuit Lance','VampiricAura',2,7,'Lunge to the point, strike nearby foes and recover life per enemy struck.'),
('H000','Iron Fist','StormHammer',2,4,'Strike enemies in a narrow line with overlapping shock waves.'),
('H001','Borrowed Formula','MirrorImage',2,7,'Echo the most recent glacial cleave, hellfire mantle or reality slash. Defaults to a glacial cleave.')]
maids=[('Yuri Alpha','Hpal','HeroPaladin','Iron Palm','WarStomp'),('Lupusregina Beta','oshm','Shaman','Battlefield Triage','HealingWave'),('Narberal Gamma','hsor','Sorceress','Twin Dragon Lightning','ChainLightning'),('CZ2128 Delta','hrif','Rifleman','Precision Shot','Marksmanship'),('Solution Epsilon','nass','Assassin','Corrosive Embrace','EnvenomedSpear'),('Entoma Vasilissa Zeta','ucry','CryptFiend','Insect Swarm','LocustSwarm')]
# Named reinforcements and formations. Parent rawcodes supply animated, in-engine models.
extras=[
('NZ01','Victim','ewsp','Wisp','Aerial sentinel','Afae'),('NZ02','Gargantua','nggr','GraniteGolem','Siege colossus','ACtb'),('NZ03','Aureole Omega','hmpr','Priest','Sanctuary attendant','Ahea'),('NZ04','Nigredo','uban','Banshee','Divination and curses','Acrs'),('NZ05','Pestonya Shortcake Wanko','hdhw','DragonHawk','Field healer','Ahea'),('NZ06','Eclair Ecleir Eicler','npng','Penguin','Steward of the Ninth Floor',''),('NZ07','Neuronist Painkill','nmed','Medivh','Interrogator','ACcb'),('NZ08','Kyouhukou','ucry','CryptFiend','Swarm keeper','AUls'),('NZ09','Guren','ninf','Infernal','Lava guardian','ANpi'),('NZ10','Pulcinella','opri','WitchDoctor','Demonic support','Ahea'),('NZ11','Hamsuke','ngrk','MudGolem','Forest beast','ACtb'),('NZ12','Fenn','owar','DireWolf','Pack hunter','ACct'),('NZ13','Quadracile','nadr','AzureDragon','Aerial beast','ACbf'),('NZ14','Zenberu Gugu','nmyr','NagaMyrmidon','Lizardman vanguard','ACct'),('NZ15','Zaryusu Shasha','nmyr','NagaMyrmidon','Frost Pain wielder','ACcb'),('NZ16','Crusch Lulu','nnsw','NagaSeaWitch','Tribal priestess','Ahea'),('NZ17','Shasuryu Shasha','nnrg','NagaRoyalGuard','Tribal champion','ACtb'),('NZ18','Enri Emmot','nvlw','VillagerWoman','Goblin commander','AOae'),('NZ19','Nfirea Bareare','hmpr','Priest','Village apothecary','Ahea'),('NZ20','Nemu Emmot','nvk2','VillagerKid','Village civilian',''),('NZ21','Nabe / Narberal','hsor','Sorceress','Adventurer disguise','AOcl'),('NZ22','Tsuare','nvlw','VillagerWoman','Nazarick attendant','Ahea'),('NZ23','Gondo Firebeard','hmtt','SteamTank','Dwarven ally',''),('NZ24','Fluder Paradyne','hnec','Necromancer','Imperial arcane caster','AOcl')]
troops=[
('nzD1','Death Knight','uabo','Abomination',12000,660,'Aap1'),('nzD2','Death Warrior','uske','SkeletonWarrior',7200,520,'ACct'),('nzD3','Elder Lich','unec','Necromancer',4800,420,'ACcb'),('nzD4','Death Archer','nska','SkeletonArcher',4200,385,''),('nzD5','Soul Eater','ubsp','Destroyer',9800,570,'ACav'),('nzD6','Doom Lord','nbal','DoomGuard',22000,1150,'ACtb'),('nzD7','Elemental Skull','ugho','Ghoul',6200,600,'ACcb'),('nzD8','Dark Young','efon','Ent',48000,3500,'Awrs'),('nzD9','High Angel','nrog','Rogue',7200,510,'Ahea'),('nzDA','Primal Fire Elemental','nlv1','LavaSpawn',10000,650,'ANpi'),('nzDB','Skeletal Bulwark','uske','SkeletonWarrior',6600,200,''),('nzDC','Shadow Demon','nsat','Satyr',6000,440,'ACev'),('nzDD','Goblin Trooper','ngna','Gnoll',1800,190,''),('nzDE','Goblin Archer','ncea','CentaurArcher',1300,175,''),('nzDF','Frost Hunting Beast','osw3','SpiritWolf',5400,450,'ACct')]
foes=[('nzB1','Nigun Grid Luin','hmpr','Priest',42000,900,'Ahea'),('nzB2','Clementine','nass','Assassin',40000,1500,'ACev'),('nzB3','Khajiit Dale Badantel','unec','Necromancer',34000,700,'ACcb'),('nzB4','Shalltear Bloodfallen','Uvng','HeroDreadLord',110000,2400,'AUav'),('nzB5','Zaryusu Shasha','nmyr','NagaMyrmidon',24000,900,'ACcb'),('nzB6','Jaldabaoth (staged raid)','nbal','DoomGuard',78000,1800,'ANpi'),('nzB7','Royal Army Captain','hkni','Knight',32000,1100,'ACct'),('nzB8','Dominion Authority','nrog','Rogue',26000,800,''),('nzB9','Skeletal Dragon','ubdr','FrostWyrm',16000,650,'')]
# Robust Warcraft III rawcodes for base units.
extras=[(a,n,{'hnec':'unec','opri':'odoc','ngrk':'nwlg','hdhw':'hmpr'}.get(p,p),ic,role,ab) for a,n,p,ic,role,ab in extras if a not in ('NZ21','NZ23')]

books.extend([
('Control and concealment',[
('Fly','StormCrow',0,9,'Fly above terrain for 20 seconds. Land on open ground when the spell ends.'),
('Perfect Unknowable','WindWalkOn',0,12,'Vanish for 16 seconds. An attack breaks concealment.'),
('Hold of Ribs','EnsNare',1,6,'Immobilize one enemy inside a cage of bones for four seconds.'),
('Energy Drain','LifeDrain',1,6,'Drain up to 5,000 life and 1,000 mana from an enemy and transfer them to Ainz.')]),
('Traps and auras',[
('Explode Mine','GoblinLandMine',2,5,'Place a timed mine. After three seconds the blast hits enemies within 460.'),
('Wall of Protection from Arrows','Defend',0,10,'For ten seconds, block attacks from enemies standing more than 260 range away.'),
('Despair Aura V','DeathAndDecay',0,15,'Radiate death three times over six seconds. Nearby living foes can be slain by each pulse.'),
('Greater Rejection','DispelMagic',1,5,'Banish a summoned enemy. Other foes lose active magical buffs.')])])
extras.extend([
('NZ25','Rubedo','narg','GolemStatue','Sealed combat guardian','ACct'),('NZ26','Titus Annaeus Secundus','unec','Necromancer','Librarian of Ashurbanipal','ACcb'),('NZ27','Gashokukochuuou','ucry','CryptFiend','Nazarick area guardian','ACct'),('NZ28','Sous-Chef','nrat','Rat','Ninth Floor kitchen staff',''),('NZ29','Head Chef Shihoutu Tokitu','odoc','WitchDoctor','Ninth Floor kitchen staff','Ahea'),('NZ30','Ainzach','hfoo','Footman','Adventurers Guild liaison','Adef'),('NZ31','Jugem','nftb','ForestTroll','Goblin troop leader','ACct'),('NZ32','Agu','ngna','Gnoll','Goblin scout',''),('NZ33','Hilma Cygnaeus','hsor','Sorceress','Eight Fingers contact','Acrs'),('NZ34','Lakyus Alvein Dale Aindra','Hpal','HeroPaladin','Independent Blue Rose captain','AHhb')])
# Lakyus is independent and appears at the royal encampment.
extras=[x for x in extras if x[0] not in ('NZ30','NZ34')]

