# Coordinates are strategic-scale adaptations of the pre-conquest New World.
sites=[
('Carne Village',1600,2400,'Re-Estize frontier','grain','Granaries','herbs'),
('E-Rantel',-4100,-3400,'Re-Estize Kingdom','iron','Fortifications','grain'),
('Great Forest of Tob',600,8500,'Forest clans','timber','Wayfinding','iron'),
('Katze Plains',8400,-7200,'Contested marches','salvage','Fieldworks','grain'),
('Great Lake wetlands',2500,13800,'Lizardman tribes','fish','Reed boats','timber'),
('Arwintar',17700,8800,'Baharuth Empire','arcana','Imperial academies','iron'),
('Re-Estize',-15100,8600,'Re-Estize Kingdom','grain','Royal roads','iron'),
('Nazarick',5200,1900,'Great Tomb of Nazarick','relics','Gatecraft','arcana'),
('Slane Theocracy',300,-17900,'Slane Theocracy','incense','Temples','grain'),
('Roble Holy Kingdom',-21800,-8300,'Roble Holy Kingdom','salt','Harbors','timber'),
('Azerlisia highlands',6900,21300,'Dwarven holds','iron','Runecraft','grain'),
('Argland Council State',-17000,20900,'Argland Council State','crystal','Mountain roads','fish'),
('Dragon Kingdom',19600,-16100,'Dragon Kingdom','livestock','Frontier forts','iron'),
('Abelion Hills',-12300,-11300,'Abelion clans','hides','Hill trails','salt'),
('Great Forest of Evasha',7800,-21400,'Elven forest','herbs','Forest paths','incense')]
routes=[(0,1),(0,2),(0,7),(1,6),(1,3),(1,8),(2,4),(3,5),(3,12),(4,10),(5,10),(6,11),(6,9),(8,13),(8,14),(9,13),(10,11),(12,14)]
roadpaths=[[(sites[a][1],sites[a][2]),*mid,(sites[b][1],sites[b][2])] for (a,b),mid in zip(routes,[
[(-200,500),(-1600,-800)],[(600,4300),(-300,6500)],[(3300,2700)], [(-7300,-700),(-9300,3100),(-12000,4900)],[(0,-4700),(4100,-4300)], [(-5100,-7500),(-2800,-12900)],[(1200,10600),(3100,11700)],[(11100,-3300),(13100,1300),(15100,4000)],[(11800,-10200),(15100,-11100)],[(4900,15300),(6900,17300)],[(14400,13600),(11100,15800),(8400,19000)],[(-15300,12400),(-17700,16900)],[(-16800,4200),(-18000,600),(-20000,-4300)],[(-3500,-16200),(-8100,-15100) ],[(4100,-18600),(5800,-20200)],[(-18800,-9000),(-16100,-8900)],[(5000,24000),(2000,24800),(-2900,24700),(-7600,24000),(-12800,22700)],[(17300,-19000),(12700,-19200)]],strict=True)]

