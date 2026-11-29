# District, character, animated model base, role, two usable arts (effect, strength, cooldown).
data="""0|Brita|earc|An adventurer who chose a place on Carne's watch.|Watch bow,shot,780,5|Frontier first aid,heal,650,12
0|Goblin watch sergeant|ohun|An original officer of the village watch under Jugem.|Gate volley,fan,530,8|Raise the watch,guard,950,13
1|Lizie Bareare|hsor|The potion maker serves E-Rantel's adventurers.|Restorative draught,heal,1700,9|Alchemist's tonic,mana,440,12
1|Peter Mauk|hfoo|The leader of Swords of Darkness takes the front line.|Shield intercept,ward,1350,9|Swords of Darkness advance,strike,940,6
1|Ninya|hsor|The Swords of Darkness rely on their young magic caster.|Magic Arrow,volley,1000,6|Field divination,reveal,1000,17
1|Dyne Woodwonder|edot|The party's druid watches the cemetery road.|Druid's cure,heal,1100,8|Root snare,slow,530,8
1|Lukrut Volve|earc|The ranger tracks movement beyond the guild gate.|Ranger's shot,shot,930,5|Track the trail,reveal,1400,16
2|Forest trail keeper|nhea|An original guide for displaced forest families.|Trail signs,reveal,1500,15|Herbal poultice,heal,640,10
3|Gazef Stronoff|Hpal|The royal Warrior Captain stands with his men at the muster.|Sixfold Slash of Light,six,1900,9|Fortress,ward,2300,14
3|Brain Unglaus|Obla|The swordsman who faced Shalltear holds the approaches to the capital.|Field,field,1450,10|God Flash,strike,1200,6
4|Green Claw reed speaker|nmrm|An original tribal speaker keeps boats ready for the council.|Healing reeds,heal,970,8|Reed-bank ambush,slow,770,10
5|Jircniv Rune Farlord El Nix|hkni|The Bloody Emperor directs his knights from Arwintar.|Imperial summons,guard,1300,14|Chancellery writ,supply,3,30
5|Baziwood Peshmel|hkni|The leader of the empire's Four Knights guards the court.|Imperial intercept,ward,1650,9|Knight's counter,strike,1500,7
5|Arche Eeb Rile Furt|hsor|Foresight's magic caster can read an opponent's magical strength.|Arche's magic sight,reveal,1800,14|Magic Arrow barrage,volley,1350,7
5|Hekkeran Termite|hfoo|Foresight's leader fights with paired blades.|Paired-blade assault,six,1210,7|Cover the retreat,ward,1100,10
6|Climb|hfoo|Renner's bodyguard trains in the royal streets.|Limit Breaker,field,1250,12|Guard the princess,ward,1350,8
6|Lakyus Alvein Dale Aindra|Hpal|Blue Rose's leader carries the demonic blade Kilineiram.|Kilineiram,strike,1550,7|Blue Rose restoration,heal,1650,10
6|Evileye|Ulic|Blue Rose's masked caster fights with crystal magic.|Crystal Dagger,volley,1720,7|Crystal Wall,ward,2000,11
6|Gagaran|Hmkg|Blue Rose's armored warrior holds the front line.|Hammer shock,fan,1140,8|Hold the alley,field,1450,11
6|Renner Theiere Chardelon|hsor|The Golden Princess directs the capital's relief households.|Open the shelters,heal,1050,12|Royal relief writ,supply,3,30
7|Surface gate attendant|uaco|An original tomb servant keeps watch above the first floor.|Gate ward,ward,1600,10|Watcher's lantern,reveal,1380,15
8|Scripture field chaplain|hmpr|An original chaplain serves the Theocracy's surviving detachments.|Scripture radiance,volley,1220,8|Sanctuary prayer,heal,1250,11
9|Western wall prior|hmpr|An original prior tends the hospice on the western wall.|Hospice bell,heal,1500,10|Sanctified escort,guard,1100,14
10|Pass surveyor|hrif|An original mountain guide maintains the winter road.|Survey flare,reveal,1700,14|Rockfall volley,fan,850,10
11|Council arbiter|edot|An original arbiter protects the Council State's neutral witnesses.|Witness protection,ward,1600,10|Safe passage,guard,900,14
12|Border warden|hkni|An original frontier officer keeps refugees and livestock together.|Mounted relief,heal,950,10|March lances,shot,1100,7
13|Hill granary speaker|oshm|An original clan speaker manages the hillside stores.|Grain compact,supply,3,28|Ridge ambush,slow,980,9
14|Canopy herbalist|edry|An original woodland keeper tends the old crossing.|Canopy remedy,heal,1250,8|Entangling thicket,slow,960,10"""
def art(v):
 n,m,p,c=v.split(',');return n,m,int(p),int(c)
people=[]
for row in data.splitlines():
 r,n,b,j,a,c=row.split('|');people.append((int(r),n,b,j,art(a),art(c)))

