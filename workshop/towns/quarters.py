# Quarter name, center offsets, street bearing, major landmark and street frontage.
data="""Village common|0,0,8|GardenWell|Croft Croft Apothecary;Goblin watch|820,-660,17|Lookout|Palisade Steading Croft;Northern windmill|-990,1020,-8|Windmill|Steading Croft DryingRack;Harvest lanes|-1040,-570,35|Steading|Croft Steading
Adventurers' Ward|350,-310,15|Guildhall|Alehouse Merchant Burgess;Cemetery ward|-1500,1190,32|Crypt|Ossuary Sepulchre;Apothecaries' Row|1010,860,-28|Apothecary|Burgess Merchant Apothecary;Caravan gate|1620,-1180,39|RoyalGate|Storehouse Alehouse MarketStall;Inner citadel|-740,-620,45|Keep|Barracks Burgess
Hunter's verge|-320,-420,-22|ClanLodge|HallOfRoots DryingRack;Wise King's clearing|780,680,30|Waystone|GardenWell ClanLodge;Forest refugees|-1380,1180,-36|RoundTent|RoundTent DryingRack
Royal lines|-1180,-420,10|Pavilion|Pavilion RoundTent Barracks;Imperial lines|1410,720,-32|Watchtower|Pavilion RoundTent;Burial ridge|-330,1330,40|Ossuary|Waystone Crypt;Muster crossing|420,-1280,12|Storehouse|RoundTent DryingRack
Reed council|60,-40,12|ReedHall|ReedHut Quay ReedHut;Red Eye shore|-1050,620,-30|ReedHall|ReedHut DryingRack Quay;Tribal landing|1170,-720,25|Quay|ReedHut ReedHut DryingRack;Warriors' jetty|770,1100,7|Lookout|Quay ReedHall
Imperial court|70,940,0|Keep|Palazzo CountingHouse;Academy cloisters|-1250,260,0|Academy|Cloister Cloister Palazzo;Arena terraces|1300,280,90|ImperialStand|ImperialStand Pavilion;Trading boulevard|130,-1170,0|CountingHouse|Merchant MarketStall Palazzo;Knights' barracks|-1450,-1120,0|Barracks|Barracks Storehouse
Palace hill|-940,990,6|Keep|Palazzo Cloister;Blue Rose quarter|560,870,-15|Guildhall|Burgess Alehouse Merchant;Canal warehouses|800,-1240,36|Storehouse|Storehouse Quay Alehouse;Shelter streets|-1050,-740,23|Cloister|Croft Alehouse Burgess;King's market|1440,220,-17|CountingHouse|MarketStall Merchant Burgess
Surface mausoleum|0,510,0|BlackBasilica|TombPylon Sepulchre;Burial garden|-700,-380,33|Crypt|Waystone Ossuary;Processional gate|720,-700,-30|RoyalGate|TombPylon Waystone
Scripture chapterhouse|0,600,0|Shrine|Cloister Watchtower;Pilgrims' stair|-880,-540,15|Cloister|Croft MarketStall;Border sanctuary|1150,-390,-20|Shrine|Barracks Alehouse
Western wall|-950,970,23|RoyalGate|Watchtower Barracks;Salt harbor|850,-660,-18|Quay|Storehouse CountingHouse Quay;Hospice lane|-490,-400,0|Cloister|Croft Merchant
High pass|0,620,-23|Beacon|Lookout Storehouse;Porters' rest|-990,-460,18|Alehouse|Steading DryingRack;Pack station|1000,-490,-25|Storehouse|ClanLodge Croft
Council terraces|-550,790,-17|Palazzo|Shrine Cloister;Witness square|930,100,35|CountingHouse|Merchant MarketStall;Mountain road|-710,-860,33|Beacon|ClanLodge Storehouse
Frontier keep|100,700,8|Keep|Barracks Watchtower;Refugee quarter|-880,-420,23|RoundTent|Croft RoundTent DryingRack;Cattle market|1020,-540,-12|MarketStall|Steading Storehouse
Hill moot|-330,720,-21|ClanLodge|RoundTent Waystone;Granary road|960,-420,29|Steading|DryingRack ClanLodge;Ridge shelters|-860,-610,19|RoundTent|ClanLodge Lookout
Canopy court|-180,690,-19|HallOfRoots|HallOfRoots ReedHut;Herbalists' path|820,-640,41|Apothecary|ReedHut DryingRack;Forest watch|-940,-490,-31|Lookout|ClanLodge Waystone"""
def decode(t):
 n,xy,b,h=t.split('|');x,y,a=map(int,xy.split(','));return n,x,y,a,b,h.split()
quarters=[[decode(t) for t in row.split(';')] for row in data.splitlines()]
edge=[decode("Westwatch ferry|-28830,-8650,0|Quay|Storehouse Croft Beacon"),decode("Eastwatch relay|28900,-15050,-20|Beacon|Storehouse Lookout Pavilion")]

