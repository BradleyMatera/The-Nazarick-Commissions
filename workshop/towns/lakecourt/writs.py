# What is disputed by the named officer's requisition at the two very different courts.
text="""The chancery demands a countersignature before releasing troops to Albedo.|The elders demand that the Overseer name the families who will be fed in return.
The remount master refuses to surrender breeding stock to Aura.|The trackers ask Aura to spare the nesting grounds when she takes scouts.
Surveyors ask Mare to mark which roads his levy will strip of labour.|Reed cutters ask Mare to leave enough hands to brace the flood banks.
Baziwood insists that Cocytus take volunteers through the muster gate.|The veterans ask Cocytus to hear their challenge before taking fighters.
The ministers hide their informants before Demiurge takes the witness roll.|The elders keep the hatchlings' names out of Demiurge's hearing.
The night watch bars the blood stores to Shalltear's retinue.|The fishers refuse to count the wounded among Shalltear's recruits.
The hospital asks Sebas to leave one orderly with every ward.|The healers ask Sebas to excuse the injured from the muster.
The seal keeper compares the envoy's requisition against the original writ.|A second witness must identify Pandora's Actor before the levy is counted.
The workers ask Yuri to list who will finish unloading their winter wagons.|The carriers ask Yuri to leave the brood baskets staffed.
The surgeons ask Lupusregina to sign for every bandage taken.|The families ask Lupusregina to keep their fever cases off the boats.
The workers appeal to Nabe's standing with adventurers before handing over their escort.|The council asks Nabe whether Momon will guarantee the travellers' return.
The arsenal clerk demands a receipt from CZ for every crate of shot.|The scouts ask CZ to leave lookouts on both approaches.
The customs clerk unseals Solution's coach before loading the levy.|The storekeeper insists on seeing what goes into Solution's covered baggage.
The guards seal the pantry passages ahead of Entoma's party.|The elders seal the smoked catch before Entoma enters the store.
The clerk requires a written interpreter's account for Victim's requisition.|A speaker repeats Victim's terms aloud before any family gives up its stores.
Engineer officers stop the giant short of the supply arcade.|The crews tie off the breeding pens before Gargantua reaches the shallows.
The protocol office asks Aureole for a second seal on the requisition.|The keepers bind Aureole's terms into the village oath record.
The hospital clerk keeps its family rolls closed to Nigredo's requisition.|The nursery keepers insist that Nigredo hear the parents' petition first.
The infirmary appeals to Pestonya to leave its last course of medicine.|The village asks Pestonya to keep one healer on each bank.
The household steward will release Eclair's requisition only against an inventory.|The elders make Eclair count the baskets beside their owners.
The witness registrar hides protected names from Neuronist's collectors.|The children and the families of prisoners are taken off Neuronist's roll.
Granary guards count the sealed jars outside Kyouhukou's company.|The keepers seal the fry feed against Kyouhukou's retinue.
The fire watch forbids Guren's collectors from entering the oil store.|The elders keep Guren's levy away from the dry reed bundles.
The clerk calls an unmasked witness to Pulcinella's terms.|A named witness must speak Pulcinella's terms at the council mat.
The chief groom weighs the fodder requisition for Hamsuke himself.|The fishers insist Hamsuke's handlers leave the breeding catch untouched.
The border office holds Fenn's wagons until the destination is entered.|The trail guide asks Fenn to name the return route for the porters.
The marshal puts Quadracile's supplies into individually sealed loads.|The carriers have Quadracile's loads measured against a full ferry.
The knights demand a formal muster before Zenberu takes imperial fighters.|The camps ask Zenberu to call for challengers before counting conscripts.
The grain office insists that Zaryusu leave a receipt for the frontier ration wagons.|The farmers ask Zaryusu how they will feed the fry after the levy.
The academy refuses to surrender the patients' remedies to Crusch's requisition.|The healers ask Crusch to set aside medicines for the surviving families.
The court asks the visiting chief whose oath binds the men he takes.|The speakers require Shasuryu to put the levy before the allied elders.
The clerk records Carne's chief by name before releasing frontier grain.|The village asks Enri to match every fish basket with a pledge of grain.
The dispensary weighs Nfirea's allotment against the patients' reserve.|The keepers ask Nfirea to identify the medicinal reeds that must stay.
The chamberlain demands an adult guarantor for Nemu's writ.|The families take Nemu to an elder and demand a grown witness to the levy.
The relief registrar excuses sheltered families from Tsuare's roll.|The village asks Tsuare to speak for the families who cannot send a worker.
The academy protests when its own master requisitions the pupils' field instruments.|The keepers require Fluder to leave their medicine samples at the shore.
The marshal moves civilians off the road before Rubedo takes the muster.|The guards empty the crossing before Rubedo's company advances.
The archivists copy every volume before Titus's requisition is filled.|The speakers ask Titus to copy the tally instead of taking the only record.
The granary captain counts Gashokukochuuou's allotment outside the sealed store.|The elders keep the insect visitor's collectors outside the food screens.
The field kitchens reserve the recruits' next meal before serving the sous-chef's levy.|The cooks ask the sous-chef to leave enough fish for the next communal meal.
The imperial steward sets aside the infirmary ration before filling the head chef's order.|The council asks the head chef to count winter meals before taking the catch.
The muster office demands Jugem leave a gate watch before collecting auxiliaries.|The hunters ask Jugem to leave a night watch at every landing.
The frontier sentries mark the return route on Agu's porter writ.|The scouts ask Agu who will watch the forest path after the levy.
The tax assessors impound Hilma's private books before honouring her requisition.|The families demand open weights and a named witness for every basket Hilma takes."""
writs={i:s.split('|') for i,s in enumerate(text.splitlines(),1)}
assert len(writs)==44 and all(len(s)==2 for s in writs.values())

