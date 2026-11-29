from citizens import art
# Preserve the original map's hero handles, factions, levels and revival triggers.
lines="""gg_unit_Hjai_0001|6|Tina of Blue Rose|nass|Blue Rose's scout and one of the twin assassins.|Twin-blade flurry,six,1210,8|Scout the roofline,reveal,1450,14
gg_unit_Hapm_0007|6|Tia of Blue Rose|nass|Tina's sister works from the other side of the royal streets.|Pinning blade,slow,1050,8|Shadow intercept,ward,1240,11
gg_unit_Hart_0008|6|Vesture Kloff Di Laufen|Harf|Gazef's retired instructor maintains a royal training yard.|Veteran's counter,strike,1750,7|Master's guard,field,1650,12
gg_unit_Hhkl_0009|3|Royal vanguard lieutenant|hcth|An original lieutenant keeps Gazef's pickets supplied.|Picket rally,guard,1250,14|Advance in ranks,ward,1020,8
gg_unit_Hvwd_0010|5|Imina of Foresight|nhea|The half-elf archer covers Foresight's field work.|Covering shot,shot,1220,6|Pin the pursuit,slow,840,9
gg_unit_Ewrd_0011|1|Guild field marshal|hcth|An original officer coordinates patrols outside E-Rantel.|Issue escort orders,guard,1400,14|Clear the road,fan,920,8
gg_unit_Eill_0012|1|Moknach|hhes|An adventurer from Rainbow stands watch on the guild road.|Adventurer's riposte,strike,1320,7|Cover the company,ward,1200,9
gg_unit_Hpal_0013|5|Roberdyck Goltron|Hpal|Foresight's cleric tends his companions before the expedition.|Cleric's cure,heal,1520,8|Divine protection,ward,1620,11
gg_unit_Hblm_0014|1|Ainzach|hcth|The guildmaster mediates contracts between travelers and adventurers.|Guild warrant,supply,3,30|Contract escort,guard,1200,14
gg_unit_Hamg_0015|1|Theo Rakesheer|Hamg|E-Rantel's magic guild examines field reports and magical residue.|Arcane examination,reveal,1500,14|Guild missiles,volley,1380,8
gg_unit_Orex_0006|2|Gu, the Giant of the East|ntrt|The troll ruler threatens the eastern forest.|Troll recovery,heal,1730,9|Clearing smash,fan,1450,9
gg_unit_Odrt_0016|2|Ryraryus, Demon Snake of the West|nhyd|The forest serpent relies on concealment and surprise.|Serpent ambush,slow,1060,7|Forest sight,reveal,1350,15
gg_unit_Othr_0017|2|Eastern forest pack leader|nogr|An original forest captain leads a displaced hunting party.|Pack cry,guard,1200,14|Crushing charge,strike,1130,7
gg_unit_E004_0115|12|Border Champion|Hvwd|The Dragon Kingdom's original border champion defends the refugee route.|Frontier volley,volley,1450,7|Refugee shield,ward,1500,10
gg_unit_Hlgr_0003|5|Nimble Arc Dale Anoch|hkni|One of the empire's Four Knights serves at the muster.|Knight's advance,strike,1420,7|Muster signal,guard,1250,14
gg_unit_Hlgr_0311|5|Leinas Rockbruise|esen|The imperial knight known as Heavy Explosion takes the forward line.|Heavy impact,fan,1490,9|Hold the line,field,1230,11
gg_unit_Hlgr_0313|5|Nazami Enec|hcth|The imperial knight known as The Immovable protects the delegation.|Immovable defense,ward,2200,10|Shield counter,strike,975,6
gg_unit_Hlgr_0314|5|Imperial academy adjutant|Hblm|An original imperial adjutant coordinates between the academy and knights.|Academy barrage,volley,1100,7|Mana distribution,mana,450,11"""
def registry(script):
 import re
 out=[];refs={}
 for row in lines.splitlines():
  ref,r,n,b,job,a,c=row.split('|');refs[29+len(out)]=ref;out.append((int(r),n,b,job,art(a),art(c)))
 clan=re.search(r'function CreateUnitsForPlayer4 takes.*?endfunction',script,re.S)[0]
 specs={'Obla':('Palisade blade','ohun','Crosscut,six,810,7','Guard stance,field,890,11'),'Ofar':('Goblin outrider','orai','Trail flare,reveal,1300,15','Wolf rider snare,slow,670,9'),'Ogld':('Gate shield','ogru','Palisade brace,ward,1160,10','Shield rush,strike,790,7'),'Othr':('Goblin field adept','oshm','Watch fire,volley,715,7','Field poultice,heal,880,11')}
 counts={}
 for raw,x,y in re.findall(r"set u = CreateUnit\( p, '(\w{4})', (-?[\d.]+), (-?[\d.]+)",clan):
  if raw not in specs:continue
  n,b,a,c=specs[raw];counts[raw]=counts.get(raw,0)+1
  refs[29+len(out)]=(raw,float(x),float(y))
  out.append((0,n+' '+str(counts[raw]),b,'A member of the original Carne garrison, attached to the village watch.',art(a),art(c)))
 return out,refs

