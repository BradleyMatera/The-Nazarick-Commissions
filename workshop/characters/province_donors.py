from native_source import get,S
sets={'wyrm':['undead/FrostWyrm/FrostWyrm'],'skeleton':['undead/Skeleton/Skeleton','creeps/SkeletonWarrior/SkeletonWarrior'],'skeletonarcher':['creeps/SkeletonArcher/SkeletonArcher','undead/SkeletonArcher/SkeletonArcher'],'horse':['critters/Horse/Horse','human/PackHorse/PackHorse','critters/PackHorse/PackHorse'],'flame':['creeps/FireLord/FireLord','creeps/LavaSpawn/LavaSpawn','other/FireLord/FireLord'],'stag':['critters/BlackStagMale/BlackStagMale','critters/BlackStagMale/BlackStagMale0'],'tree':['nightelf/Ent/Ent','nightelf/Ent/Ent1','nightelf/AncientOfWar/AncientOfWar'],'skull':['undead/Shade/Shade']}
for short,paths in sets.items():
 for path in paths:
  blob=get('war3.w3mod:_hd.w3mod:units\\'+path.replace('/','\\')+'.mdx')
  if blob:(S/'references'/(short+'.mdx')).write_bytes(blob);print(short,path,len(blob));break
 else:print('Missing',short)

