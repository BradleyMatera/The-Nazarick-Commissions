"""Choose elemental presentation from a skill's stated effect, leaving utility actions literal."""
import re
SCHOOLS=[
    ('frost',r'frost|glaci|icy|\bice|freez|frozen|blizzard|snow|rime|winter|cold', (164,218,255)),
    ('ember',r'flame|cinder|magma|lava|pyre|inferno|infernal|hellfire|hell flame|fire|ember|scorch|burning|molten', (255,143,83)),
    ('grave',r'death|undead|tomb|crypt|soul|bone|skeleton|negative|grave|ossuar|spectr|wraith|despair|lifeless|blood', (212,154,240)),
    ('storm',r'lightning|thunder|current|voltaic|electric|storm|shock bolt|conductor|voltage', (157,195,255)),
    ('sun',r'radian|holy|sacred|bless|celestial|angel|scripture|divine|judg|benediction|sanctif|luminous', (255,232,162)),
    ('grove',r'grove|forest|thorn|briar|leaf|leaves|bloom|entangl|reed|woodland|roots|vine|earth|bark|seed|thicket', (160,226,161))]
MOTIFS={'ward':0,'cover':0,'brace':13,'root':1,'slam':2,'field':14,'heal':3,'fieldheal':3,'cleanse':3,'renew':3,'dart':4,'line':5,'execute':6,'chain':7,'step':8,'rain':9,'pull':10,'siphon':10,'wolf':11,'guards':11,'bones':11,'swarm':11,'echo':11,'veil':12,'haste':8,'dispel':6,'double':5,'bleed':5,'push':2,'mantra':15,'rescue':0,'mana':3}
def classify(name):
    for i,(_,pattern,_) in enumerate(SCHOOLS):
        if re.search(pattern,name,re.I):return i
    return -1

