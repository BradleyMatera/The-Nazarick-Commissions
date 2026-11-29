"""Art direction for the eight personal commands on each officer's two signature folios."""
# Each row follows the Q/W/E/R order on the first and last folios.
DESIGN = """
ward wing sweep ward escort sweep bind wall
track drive lash leaf leaf track pressure pack
rift rift wall rock veil bind rift grove
duel ice four draw draw hook ward draw
pressure flame gate claw wing claw seal flame
lunge blood drain duel mist blood veil lunge
escort palm mend drive lens escort pressure palm
lens mark veil gate veil seal escort echo
palm hook wall escort drive palm ward drive
lens track ward mend veil calm mend sweep
mark bolt double bolt veil lens bolt storm
sight tracer volley veil sight track tracer volley
coil coil drain pool lens pool pool mist
swarm hook shell web swarm web pack claw
wing mark bind halo mark rally wing halo
rock rift wall rift lens wall rift rock
seal gate halo dawn seal ward rally dawn
lens track ward thread mark lens veil ward
escort mend cleanse shelter shelter escort cleanse track
lens shelter escort calm lens escort calm store
lens bind needle lens seal lens bind needle
swarm pack cage swarm track ward swarm drain
pool coil rift shell track bind shell flame
rally echo veil echo seal escort halo echo
sweep palm track duel lens hook wall sweep
track drive claw rally track track claw bind
veil track leaf bolt lens veil lash bolt
duel palm hook sweep duel drive hook palm
ice lens lunge ward lens ward ice draw
grove mend mend lens grove rally cleanse halo
rally escort ward drive rally escort hook draw
horn rally escort pack shelter escort store ward
vial vial cleanse store store vial cleanse vial
mark escort track calm mark escort mend track
shelter escort mend store shelter rally calm store
lens sever volley mark lens sever ward volley
mark rift shell sweep sight drive burst draw
script script escort mark lens script mend sever
swarm cage coil drain track nest bind rift
store vial calm mark calm store vial calm
flame calm store store store shelter rally calm
mark wall lunge escort track escort bind ward
track track escort horn lens mark escort store
mark shelter escort store lens mark seal store
""".strip().splitlines()
PALETTES = """
8659af c7a2e7
8b9c55 d9dc92
90754c dac68c
56a7c6 b8efff
b44c39 ffc58e
9a2548 fba7bb
a99973 f5e3b1
98794f e1ca95
778da8 d3e8fb
748c61 c6e8aa
7589d9 d8dcff
b08b50 ffe5a2
87ad5b d7ec9b
aa6252 ebb88c
a594b5 f7d6fa
8a7866 dfc5a0
b8924a fbe2a9
916d83 d8b8cf
81a391 e1f8d9
928971 decdad
916383 eac1d7
9a7951 d9bc8b
b75a31 ffd076
947daa e6c8e3
9a8459 dec79b
82909a d1dde1
759664 c2dc9c
a88a5f e6cda4
629bbc c2edff
81a785 d2edd0
8f9576 e5dfaf
af945b f1d392
9d77a7 e9c4ed
9c916b e5d4a4
a19888 e3d9c9
7785bd d8dcff
a64e61 f9b0b5
8c85a8 dfcdec
8a8056 d2c38c
a98763 f0d0a1
a67f51 f7d398
8e8b64 d9d0a6
849869 d3dfa0
a47977 e5c7ba
""".strip().splitlines()
assert len(DESIGN)==len(PALETTES)==44 and all(len(x.split())==8 for x in DESIGN)
