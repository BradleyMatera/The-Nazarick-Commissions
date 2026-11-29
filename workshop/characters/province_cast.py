from house_archive import *
P=C/'atelier/provinces';P.mkdir(exist_ok=True);out=P/'assets';out.mkdir(exist_ok=True)
catalog=json.loads((C/'sanctum/catalog.json').read_text());index={v['raw']:v for v in rows};registry={v['raw']:v for v in catalog}
# Unit, donor, silhouette, implement, garment, hair or hide, secondary and metal.
profiles={}
def register(raw,data):
 rig,cut,gear,cloth,hair,accent,metal=data.split();profiles[raw]=(rig,cut,gear,cloth,hair,accent,metal)
court="""NZ10 villager jester bells 552447 e5c885 993858 e2bb57
NZ11 bear hamster tail 978c76 c4bca9 9c856c ebd8bc
NZ12 wolf wolf fang 59646b 949796 3f4748 b5ac92
NZ13 hydra chameleon tongue 558a66 8fba78 62a17b c1ae64
NZ14 murloc scale heavyarm 486046 536747 636749 b68e4b
NZ15 murloc scale frostblade 343f36 34463b 73b8cb bce8ef
NZ16 murloc feather reed e4d6bf e9e2d6 a86853 c49c66
NZ17 murloc crest greatsword 435344 4d5c46 656b4c b9a579
NZ18 woman braid horn 6f6752 936638 647344 d6b074
NZ19 villager fringe flask 4f6856 d8ad60 708367 cab294
NZ20 kid ribbon flowers 95674c 9b693e a4614d d2b780
NZ24 priest beard orb 51476b d6d1c7 735b88 b9a273
NZ26 acolyte scholar book 4c3d4b ab8665 74614d c8ad78
NZ28 kobold chef shaker 867c6b 927353 887667 b6a47f
NZ29 myrmidon chef cleaver 69615c 658085 687a76 c7c8b8
NZ31 guard goblin buckler 4d6249 68844f 885a3b b49b69
NZ32 guard goblin trail 425d43 748455 64784c beaa70
NZ33 woman curls jewel 503643 e5cc90 743e58 d5b35f"""
for line in court.splitlines():raw,info=line.split(' ',1);register(raw,info)
city="""guard braid sword 79433a a44d32 88654f c6a783
guard goblin spear 576647 6c8654 786343 b8a269
woman bun vial 685468 b5b3ad 7e5c76 c3ad90
captain crop shield 566461 a1855b 5e7468 b7bdb7
villager bob staff 565349 a58665 71644e bba077
peasant beard staff 605846 775b43 786d50 b09066
villager crop bow 576244 b28a55 5c754f b39866
peasant hood herbs 4d6653 8a785d 74835a b49b6d
arthas crop greatsword 657981 372f2a 374c61 bec8c5
villager loose katana 474d62 5476b7 535e8b c6babc
murloc crest reed 61744b 748658 7f7954 c4aa7c
archmage mane scepter 892f35 dcb454 98393d e3bf62
captain beard greatsword 4c5964 644739 4b5e76 c9a654
woman bob staff 647389 e5cf95 7692a8 c7a991
guard crop twin 645747 a99b7c 745b43 b5ab90
footman crop sword c9c7b5 d3bf8c e2dfcc c9ad71
jaina braid greatsword 808da5 dcc376 4e658c b9a0d6
woman mask crystal 8c353c d0bd86 9c333d e6dcca
paladin cropped hammer 633f49 ab5e4f 905963 b8b3ad
woman mane crown 5273a1 e7c670 789bc2 e6c471
acolyte hood lantern 514956 705340 675c6b c9a876
priest scholar book 75717d a58f70 837686 cdb580
priest hood staff 555963 9f9783 71717c baa47d
peasant cap pick 5d625b 8f7760 6a765d b7a78a
archmage scholar scepter 555670 92816e 6c6686 bca074
archer hood bow 446453 857657 567661 bbaf83
peasant cap grain 79664e 8d7960 8e7e54 b5aa7d
woman braid herbs 63795e 82674a 809465 c3aa7d
woman ninja twin 494553 5e4d3c 433c51 a2a0ad
woman ninja twin 504e5a 665440 575063 c3b7bd
uther beard sword 79716d d7cec0 884d49 c5a377
captain helm lance 535f6b 8c7356 705852 bdaf80
archer ears bow 526754 7a514e 84495e c5b28c
captain crop sword 555e68 756249 697f82 b8a17b
guard beard sword 785a4a 856244 735448 b6a88d
paladin beard mace 6a6970 815b47 746966 c7b28e
villager beard seal 6b5146 785940 665247 c69d60
priest scholar staff 514c6d a49785 6e6181 bda076
ogre giant club 6a5041 74563e 795b47 c19966
hydra serpent fang 514658 6d5e76 75607c c2a284
satyr beast axe 4d614a 6e6347 57684d b59b72
captain helm lance 5f645a 78664e 567168 b8a37d
captain crop lance 737783 d2b585 536682 c9b584
jaina veil lance 56546a c4ac77 705263 bda88b
guard crop sword 685c61 54453e 685567 b59b76
priest scholar book 5b5472 84755f 766688 c2aa7e"""
for n,line in enumerate(city.splitlines(),1):register('tU%02d'%n,line)
def uniform(raw,rig,style,gear,n,green=False):
 cloths=('6d674e','5a6150','666756','545d4c','77624e') if green else ('5e6871','676f76','596478','70665c','636f66')
 register(raw,' '.join((rig,style,gear,cloths[n%5],'789354' if green else ('8c745d','715f53','9c8765')[n%3],('60754b','816448','586954','756d50')[n%4],('b0a07d','c7b99b','9a9e94')[n%3])))
for n in range(47,61):
 rig,cut,gear=('guard','goblin','sword') if n<52 else ('rider','rider','lance') if n<55 else ('guard','goblin','shield') if n<57 else ('guard','goblin','staff')
 uniform('tU%02d'%n,rig,cut,gear,n,True)
extra="""nzB1 priest scholar scepter 8b8175 c0b18c 696b80 c4a562
nzB2 woman tags twin 5b5044 d3b35c 9b7543 c7a359
nzB3 acolyte bald orb 534153 a6a290 705572 c38285
nzB6 archmage demon mask 7a282d 312b36 983238 e0b46b
sE00 uther crown scepter 913c47 ccc0a3 855467 d8bb70
sE01 villager prince seal 77648b c5a45d 815c75 d7b75d
sE02 arthas prince sword 73404b bf8e4e 92464a cfad6b
sE03 villager noble seal 52545f 54473e 71515d c2a579
sE04 uther noble greatsword 78564e 8a6c55 83544c b4a075
sE05 villager tattoo fists 645044 302e2c 714940 b0a38b
sE06 villager loose twin 515263 604e47 60627b b0a8ab
sE07 woman loose twin 554b56 52423a 755463 c1ab74
sE08 lich undead staff 555362 b0a695 676073 c7af81
sE09 guard crop sword 6d5d4e 5f4c42 7f694b bea77b
sE10 villager crop rapier 5b5d66 aa8b5a 706779 b8b2a5
sE11 villager noble jewel 655867 715747 7c6078 c1a16a
sE12 lich undead orb 76536d c5baa1 715669 b5a672
sE13 murloc bones spear 837f70 c9c1a2 8f826a b2a991
sE14 murloc scale spear 596c45 66794c 65754f ac9b70
sE15 murloc feather reed 774b47 9f705d 895952 c3a575
sE16 hydra hydra fang 647469 7c8d7c 647a69 bdab82
sE29 angel halo sword d8c6a4 e9d8b4 d3ac63 f1d080
sE30 angel halo scepter ded7c5 e8ddc5 c5a75e e4bd67
sE32 murloc crest mace 635c53 77705d 79634d b8a887
sE33 captain helm sword 53555e 766859 855a59 bca477"""
for line in extra.splitlines():raw,info=line.split(' ',1);register(raw,info)
for n,gear in zip(list(range(17,29))+[31],['book','shield','mace','lance','spear','staff','twin','axe','bow','lance','spear','book','sword']):
 uniform('sE%02d'%n,'rider' if n in (20,21) else 'guard' if n<=25 else 'captain' if n in (26,31) else 'priest' if n==28 else 'footman','rider' if n in (20,21) else 'goblin' if n<=25 else 'helm' if n!=28 else 'scholar',gear,n,n<=25)
for n,(rig,gear) in enumerate(zip('peasant villager villager peasant murloc woman peasant acolyte priest peasant villager woman peasant peasant woman'.split(),'grain seal bow book spear scroll sack herbs book sack trail scroll staff grain herbs'.split())):uniform('wC%02d'%n,rig,('cap','crop','hood')[n%3],gear,n)
def group(raw):return 'creature' if raw=='rvOF' else index[raw]['group'] if raw in index else 'worker' if raw.startswith('wC') else 'register'
def name(raw):return (index.get(raw) or registry[raw])['name']


from province_design import revisions
profiles.update(revisions)

from province_reserves import reserve
profiles.update(reserve)
