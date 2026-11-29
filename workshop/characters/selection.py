# Character-specific animation and costume foundations. Bodies, hair, face finish, gear and insignia are adapted per character.
court_rigs='woman archer priest cryptlord archmage jaina villager captain footman priestess jaina rifle sorceress warden angel golem woman woman wolf penguin acolyte spider golem villager bear wolf hydra naga naga naga naga woman villager kid woman archmage warden lich spider peasant ogre goblin murloc woman'.split()
court_rigs[9]='woman';court_rigs[10]='jaina';court_rigs[8]='warden';court_rigs[11]='archer';court_rigs[18]='woman';court_rigs[39]='peasant'
city_rigs='archer murloc woman captain archmage druid archer villager captain blademaster murloc archmage paladin jaina guard footman warden jaina footman woman acolyte priest priest villager archmage archer villager woman archer archer paladin captain archer captain guard priest villager archmage ogre hydra ogre captain captain warden captain priest'.split()
city_rigs+=['murloc']*5+['rider']*3+['murloc']*2+['kobold']*4
scene_rigs=['priest','warden','acolyte','archmage']
worker_rigs='peasant villager archer peasant murloc villager peasant acolyte priest villager peasant villager peasant kobold woman'.split()
assert len(court_rigs)==44 and len(city_rigs)==60 and len(worker_rigs)==15
female_court={0,1,5,8,9,10,11,12,13,16,17,18,29,31,33,34,36,43}
female_city={1,3,5,14,17,18,19,20,28,29,30,33,44}

