# Wardrobe notes for the New World. Hair, main cloth, lining, metalwork, equipment and hair silhouette.
profiles="""red leather pine bronze sword braid
moss brown clay iron spear goblin
auburn plum sage linen vial bun
brown steel teal brass sword crop
brown blue ivory brown staff bob
grey green moss bronze staff beard
gold moss ochre brown bow loose
umber green gold bronze herbs hood
black steel navy gold sword crop
blue azure white steel katana loose
moss olive ochre bronze spear lizard
gold crimson ivory gold scepter mane
brown steel blue brass sword beard
gold navy cream gold staff bob
wheat brown teal bronze twin crop
gold ivory sky gold sword crop
gold plum lilac black greatsword mane
wheat wine black ivory crystal hood
auburn red brown steel hammer crop
gold cream sky gold crown mane
black charcoal blue brass lantern crop
wheat ivory navy gold book hood
ash bone olive bronze staff hood
umber umber pine bronze pick braid
grey navy cream brass scepter beard
brown pine red iron bow hood
ash ochre brown brass grain beard
moss sage cream brown herbs braid
gold lilac black steel twin bob
gold indigo black steel twin braid
grey steel plum gold sword beard
brown steel crimson brass lance crop
violet pine leather bronze bow elf
black navy wine iron sword crop
brown azure charcoal bronze sword loose
brown ivory purple steel mace beard
grey brown ochre ivory seal beard
ash blue plum steel staff beard
moss olive red iron club troll
teal teal green gold fang serpent
ash brown moss bronze axe troll
black maroon steel gold lance crop
wheat crimson cream gold lance crop
gold navy silver brass lance veil
ash cobalt plum brass sword crop
brown indigo red gold book bob"""
color=dict(red='a93935',leather='84452c',pine='364e3b',bronze='b3864e',moss='667a4c',brown='584034',clay='9d6041',iron='737d85',auburn='884431',plum='71476e',sage='668479',linen='d6c49f',steel='a5b2c1',teal='387b83',brass='cca857',blue='364e98',ivory='f0e4d3',grey='a5a59b',green='507145',gold='eac063',ochre='a17e44',umber='634a3d',black='211e30',navy='293957',azure='536ea0',white='f2ece4',olive='677253',crimson='943341',cream='ede0ba',wheat='c4a06b',sky='91bcdb',lilac='aa92c1',wine='82354a',charcoal='3d3b46',ash='aaa49a',bone='cfbd96',purple='715782',silver='cad6dd',indigo='53527d',maroon='84364b',cobalt='345b83',violet='8b639e')
wards=[r.split() for r in profiles.splitlines()]
for j in range(47,61):
 gear='blade' if j<=51 else 'rider' if j<=54 else 'shield' if j<=56 else 'staff'
 wards.append([['moss','olive','pine'][j%3],['leather','brown','pine','ochre'][j%4],['wine','olive','clay'][j%3],'bronze',gear,'goblin'])
assert len(wards)==60
face_tiles={9:0,10:1,16:2,20:3,17:4,18:5,19:6,12:7,1:8,3:9,14:10,33:11}

