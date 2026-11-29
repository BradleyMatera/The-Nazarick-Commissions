from pathlib import Path
import sys,math,struct,json,re,hashlib,shutil,subprocess,random
work=Path(__file__).resolve().parent;survey=work.parent/'surveyworld'
sys.path.insert(0,str(survey))
from geography import mapped,places,sites,active,guide,opened,extractone,cl,add,Image,ImageDraw,ImageFont,np,enc,i,z,compilej,parse,pack,patchrow,sha,root,cKDTree,label,distance_transform_edt
from scipy.ndimage import gaussian_filter,minimum_filter
src=work/'input';out=work/'out';art=out/'Townscape';candidate=work/'wards-final.tmp'
for f in (src,art):f.mkdir(exist_ok=True,parents=True)
def prime():
 h=opened(active)
 try:
  for n in ['(listfile)','war3map.w3e','war3map.wpm','war3map.doo','war3map.j','war3mapUnits.doo','war3map.wct','war3map.w3u','war3map.imp','war3mapMap.blp']:extractone(h,n,src/n)
 finally:cl(h)
 (work/'seed').write_text(sha(active));(work/'guide.seed').write_text(sha(guide))
# Name, parent commission (zero-based), vernacular, local gate name, street, production, resident trades.
lines="""Re-Estize|6|royal|Petitioners' Arch|Printer's Row|royal kitchen orchard|herald;pear grafter;petition clerk
Arwintar|5|imperial|Copper Measure Gate|Registry Steps|academy physic beds|imperial examiner;herb tender;tablet courier
E-Rantel|1|royal|Carters' Wicket|Weighhouse Street|malt barley|toll sergeant;maltster;grain factor
Carne|0|timber|East Croft Gate|Horncall Lane|herbs and rye|goblin sentry;herb gatherer;village brewer
Nazarick|7|tomb|Ivory Service Arch|Stewards' Walk|alchemical shade beds|threshold custodian;fungus gardener;pantry steward
Silksuntecks|8|temple|Pilgrims' Lamp|Processional Way|incense beds|vigil cantor;incense grower;shrine steward
Hoburns|9|holy|Pilots' Arch|Salt Procession|salt hay|harbor reeve;hay cutter;bread steward
Re-Robel|6|port|Tide Gate|Chandlers' Quay|fish pens|harbor pilot;net keeper;chandler
Re-Uroval|6|port|North Sound Gate|Beacon Street|smokehouse fishery|beacon watch;fish smoker;quay cooper
E-Asenal|6|royal|Sheavers' Gate|Fullers' Lane|flax strips|cloth warden;flax puller;fuller
Re-Beauleuror|6|royal|Vintners' Arch|Coopers' Row|terraced fruit|vintner's reeve;fruit picker;cask cooper
Re-Blumrushur|6|royal|Packhorse Gate|Fodder Lane|fodder oats|caravan lookout;oat cutter;packmaster
E-Raevel|6|royal|West Mill Gate|Millrace Street|bread wheat|mill watch;reaper;miller
E-Pespel|6|timber|Cider Gate|Press Lane|cider orchard|road bailiff;apple grafter;press keeper
Feo Jera|10|dwarf|Anvil Threshold|Foundry Stair|cellar mushrooms|hall sentinel;spore keeper;ingot tallyman
Feo Teiwaz|10|dwarf|Cairn Gate|Surveyors' Stair|lamplit fungus|pass scout;cellar tender;stone surveyor
Feo Berkana|10|dwarf|Kiln Mouth|Charcoal Walk|root terraces|kiln watch;root grower;charcoal burner
Feo Raizo|10|dwarf|Slate Gate|Ore Exchange|cave caps|tunnel guard;cap harvester;ore assayer
Imperial Castrum|5|imperial|Eagle Barbican|Remount Street|garrison fodder|standard bearer;fodder cutter;remount clerk
Prart|9|port|Chain Quay|Sailmakers' Row|shellfish beds|chain tender;shellfish keeper;sailmaker
Kalinsha|9|holy|Lantern Barbican|Hospice Way|medicinal herbs|hospice guard;physic gardener;infirmarer
Debone|9|timber|Threshers' Gate|Wagon Lane|rye plots|bridge reeve;rye farmer;wheelwright
Loyts|9|holy|Wall Wicket|Masons' Street|garrison grain|wall captain;grain steward;stone dresser
Rimun|9|port|Driftwood Gate|Netmenders' Row|tidal fishery|shore watch;net mender;salter
Crescent Lake|14|reed|Sickle Reed Gate|Ferry Walk|reed fish ponds|ferry lookout;pond keeper;reed weaver
Sea City|12|port|Outer Pier Gate|Lantern Boardwalk|floating net pens|tide caller;fish pen tender;lamp lighter
Argland Council State|11|council|Accord Gate|Speakers' Crescent|council orchard|council usher;orchard keeper;petition runner
Dragon Kingdom|12|dragon|Scale Gate|Refuge Road|border fodder|frontier sergeant;muster herder;refuge steward
Karsanas City State Alliance|5|council|Many Seals Gate|Factors' Exchange|market olives|seal inspector;olive keeper;coin weigher
Land of the Equestrian King|5|rider|Horsehair Gate|Remount Circuit|pasture paddocks|mounted lookout;horse breeder;saddler
Troll Kingdom|2|giant|Stonejaw Gate|Hearth Walk|upland roots|stone sentry;root digger;hearth keeper
Great Minotaur Nation|12|horn|Bronze Horn Gate|Drovers' Crescent|cattle paddocks|horn bearer;cattle drover;tanner
Beastman Country|12|hide|Hide Banner Gate|Trail Market|grazing pens|trail sentry;herd keeper;hide dresser
Wyvern Rider Tribes|12|rider|Eyrie Gate|Roost Stair|remount paddocks|aerie lookout;feed keeper;harness maker
Elf Kingdom|14|grove|Bough Gate|Canopy Walk|shade orchard|canopy watcher;fruit gatherer;bowyer
Dark Elf Country|14|grove|Moonwood Gate|Dyers' Walk|shade dye beds|night runner;dye tender;cloth dyer
Dark Dwarf Country|13|dwarf|Soot Gate|Basalt Stair|deep mushrooms|stone watcher;spore grower;smelter
Bafolk|13|hide|Fleece Gate|Shearing Lane|upland pasture|flock sentry;shepherd;wool sorter
Puri Uns|13|reed|Reed Knot Gate|Basket Walk|reed gardens|bank watcher;reed cutter;basket maker
Srasch|13|hide|Ridge Gate|Drying Lane|root plots|ridge sentry;root planter;hide scraper
Zerns|13|cavern|Spiral Threshold|Burrow Walk|spore beds|burrow sentinel;spore tender;resin worker
Stone Eaters|13|giant|Split Crag Gate|Quarry Steps|terraced roots|quarry watch;terrace keeper;stone grader
Orcs|13|horn|Boar Gate|Smiths' Track|boar paddocks|stockade guard;boar herder;forge keeper
Vah Uns|13|reed|Woven Arch|Rush Walk|pond beds|shore scout;pond tender;mat weaver
Dolor Desert|13|desert|Well Gate|Caravan Street|irrigated palms|well guard;date grower;water seller
Great Forest of Tob|2|timber|Herb Trail Gate|Foragers' Walk|woodland herb beds|trail watcher;herb picker;basket carrier
Great Lake villages|4|reed|Reed Spear Gate|Fishing Walk|stocked fish ponds|clan lookout;fish breeder;canoe keeper
Katze Plains|3|imperial|Picket Gate|Sutlers' Road|fodder allotments|picket rider;oat cutter;supply factor
Abelion Hills|13|hide|Hill Moot Gate|Moot Road|hill pasture|moot caller;hill herder;pack trader
Great Forest of Evasha|14|grove|Leaf Gate|Seed Walk|forest nursery|grove watcher;seed keeper;woodcarver"""
regions=[v.split('|') for v in lines.splitlines()]
extra=[(1060,582),(2650,1692),(2690,967),(2820,652),(3020,1030),(3180,1460),(3095,1760),(2685,1409),(1550,1915),(1524,1584),(1290,1608),(1260,1342),(1515,1327),(1070,1408),(1420,1484),(1625,1440),(1120,1550),(1130,1728),(1790,2180),(1810,1087),(1814,1013),(2055,1340),(1260,1430),(1600,1980)]
assert len(regions)==26+len(extra)
capital=json.loads((survey/'settlements.json').read_text())['arrivals']
refs=list(places.values())+extra
anchors=[capital[n] for n in places]+[list(map(round,mapped(p))) for p in extra]
for ix,r in [(27,11),(28,12),(46,2),(47,4),(48,3),(49,13),(50,14)]:anchors[ix-1]=list(sites[r][1:3])
N=len(regions)
if __name__=='__main__':prime();print(N,(work/'seed').read_text())

