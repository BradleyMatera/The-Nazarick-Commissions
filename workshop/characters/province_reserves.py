# These are catalogue units summoned by another actor or encountered inside a
# dungeon. They live outside the court roster and district registries.
data="""NZMM arthas helm greatsword 282d34 343b44 222831 b8ac85
nzD1 captain helm greatsword 353c40 3f4649 41494b 957b62
nzD2 skeleton bones twin 595046 ccbba2 657075 b5a78f
nzD3 lich undead staff 5d4255 cbbba5 483245 bf9c68
nzD4 skeletonarcher bones bow 5a5243 d6c9ac 686153 bfa57b
nzD5 horse soul fang 45463e 857962 363534 cbbb96
nzD6 dreadlord helm greatsword 42393d 655157 4e4a52 b8a393
nzD7 skull skull orb 77776d dcd2b5 85838b 89afc3
nzD8 tree roots tendril 423d38 494339 342b28 9b9781
nzD9 captain halo scepter d9d6bd 90816e d2cdb6 dbc276
nzDA flame molten orb 804c2d db7837 d89551 ecc582
nzDB skeleton bones shield 575b59 c7b9a3 67695a 9e957a
nzDC dreadlord shade claw 292932 5e5461 3d3644 86758b
nzDD guard goblin spear 5a664d 79905b 76724f a9a07b
nzDE guard goblin bow 5d6353 809656 5d6850 a48e69
nzDF wolf wolf fang 869ba4 bed2d2 77929c c1dedc
nzB8 captain halo scepter e4d9c2 aca18b c3ac70 eddb99
nzB9 wyrm bones fang a69c87 cfc6a5 8b8577 dad3b6
Dw00 golem crystal fists 657b8f b0cddc 637b8c b9e4f1
Dw01 golem molten fists 5a463c 805d48 a14f35 ed9d55
Dw02 golem filigree fists 807456 b3a06c 5c5a50 d5b964
rvOF stag offering antler 4e4343 68564f 4b4240 b79692
rvEC sylvanas valkyrie lance 9b8497 cabec3 886276 bcb9cb
E006 skull shade orb 657381 c1d0d5 88999e b7d2d9"""
reserve={r:tuple(info.split()) for r,info in (row.split(' ',1) for row in data.splitlines())}
actions="""NZMM|Twin greatswords:cross|Dark Warrior advance:step
nzD1|Tower shield:ward|Black blade cleave:impact
nzD2|Paired death blades:cross|Vanguard rush:step
nzD3|Negative energy bolt:drain|Raise a skeleton:uske
nzD4|Grave volley:shot|Binding arrow:ice
nzD5|Living essence:drain|Hoof charge:step
nzD6|Executioner's sweep:cross|Dread armor:ward
nzD7|Elemental barrage:shot|Elemental ward:ward
nzD8|Trampling stride:impact|Searching tendrils:drain
nzD9|Sacred light:heal|Sword of judgment:shot
nzDA|Searing path:fire|Eruption:impact
nzDB|Bone barricade:ward|Shield edge:cross
nzDC|Slip into shadow:veil|Shadow claws:cross
nzDD|Shield the file:ward|Spearhead:step
nzDE|Carne bow volley:shot|Covering arrow:ice
nzDF|Frost fang:ice|Pack pounce:step
nzB8|Holy Smite:shot|Angelic aegis:ward
nzB9|Skeletal jaws:cross|Wing buffet:impact
Dw00|Rimeglass splinters:ice|Glacier ward:ward
Dw01|Cinder trail:fire|Searing impact:impact
Dw02|Gilded guard:ward|Custodian's fist:impact
rvEC|Spectral lance:step|Blood-red riposte:cross
E006|Spectral passage:veil|Spirit chill:ice"""

