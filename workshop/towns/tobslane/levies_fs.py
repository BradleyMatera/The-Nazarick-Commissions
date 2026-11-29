rows="""Keep the nursery paths off Albedo's requisition map.|The Overseer's signature cannot supersede the ward's seal.
Aura may count the pack animals while the nursing beasts stay under cover.|The handlers will release no mounts to the elf's pack.
Mark the ground Mare needs and spare the roots beneath the huts.|The earthworks must leave a passage for the patient litters.
Cocytus may call for volunteers after the wounded have eaten.|The guard records each spear surrendered to the frost warrior.
Demiurge gets a tally of sacks with no family names attached.|The examiner declines his offer to collect the debt in persons.
Count our hides from the far side of the blood trail, Shalltear.|The vampire's levy goes into the incident register under guard.
Ask Sebas to carry an old man's share across the ford.|The butler may carry supplies after the infirm have taken their portion.
Only one seal counts even if the envoy returns with another face.|The disguised envoy must repeat the countersign before every issue.
Let Yuri record which apprentices have already stood watch.|The head maid receives the muster roll with the minors struck out.
Lupusregina must leave our last healer's satchel behind.|The healer signs for bandages in front of two sisters.
Tell Nabe the storm destroyed half the iron traps she wants.|The lightning caster's receipt excludes the chapel's copper rods.
CZ can take practice stakes once the sentries move the live ones.|The gunner's issue omits the last reserve of shield plates.
Glass jars only for Solution; the drinking skins stay here.|The quartermaster checks the acid seals before handing over any tin.
Keep Entoma's collectors away from the brood baskets.|The insect maid's bundles are counted outside the ward.
Victim travels by litter; those bearers cannot carry the levy too.|Four carriers are struck off the levy to keep the fragile envoy safe.
Mark a route for Gargantua before asking us to haul a stone.|The golem's levy leaves the foundations and gate piers untouched.
Ask Aureole for a receipt at both ends of each vanished load.|Each relay chest requires a matching dispatch and arrival seal.
Nigredo may search for the missing; she may not list their hiding places.|The diviner is offered totals with the witnesses' names removed.
Let Pestonya reserve the children's supper before anything leaves.|The healer's ration order reserves milk for the fever ward.
Count Eclair's allotment after the bedding has been cleaned.|The household envoy signs for linen only after the beds are changed.
The questioner can take the rope and leave our prisoners alone.|The clerk excludes detainees from Neuronist's requisition.
Move the swarm off our grain before weighing a single sack.|The grain is sealed before the insect lord's tally begins.
Give Guren only greenwood from the firebreak.|The stores issue stone equipment outside the heat boundary.
The painted visitor gets no names from the children's tents.|The lists for Pulcinella omit the youngest dependants.
Leave the Wise King's boundary offerings where the trackers placed them.|The great beast's forage comes from the outer field alone.
Fenn can follow the missing pack; those hounds stay on the trail.|The tracker receives scent cloths while the patrol dogs remain on duty.
Keep Quadracile's high lookouts above the families on the march.|The watch keeps its last roof lookout during the requisition.
Zenberu may take challenge stakes, never the last fish spear.|The lizard fighter signs for practice arms in the outer yard.
Let Zaryusu choose carriers who can still meet the next fishing tide.|Frost Pain remains sheathed while the scales are read.
Crusch must leave enough medicine for one bad fever night.|The priestess receives sealed herbs after the dispensary sets its reserve.
Ask Shasuryu which chiefs have already sent their quota.|The tribal seal is witnessed before any grain crosses the gate.
Enri hears each family before the horn calls a muster.|The chief's horn stays silent while the porter counts her wagons.
Nfirea gets alternate leaves so the root beds can regrow.|The apothecary weighs out medicine by dose and keeps the last bottle.
An adult will countersign before Nemu carries so much as a blanket.|The child is excused from witnessing a compulsory requisition.
Tsuare can take clean linen without being made to name a debtor.|The porter takes Tsuare's mark in private.
Fluder may copy the trail chart without its shelter marks.|The imperial scholar receives duplicates with the inner seals blank.
Clear a lane for Rubedo before bringing out a single porter.|The reserve stays behind the gates until Rubedo clears the steps.
Titus can balance his loads against the winter ledger.|A second accountant verifies Titus's totals before release.
Keep the brood outside while the families seal the food baskets.|The nest's requisition is delivered in closed jars at the wall.
The Sous-Chef can requisition stock after the night broth is poured.|A kitchen witness leaves a full pot for the evening ward.
Let the head chef choose a cut from each beast instead of taking the herd.|The ovens must feed the hospice before filling the head chef's train.
Jugem can hear the objections under the old watch standard.|The goblin sergeant's issue is counted a file at a time.
Agu knows which huts lost everything; omit those huts from the roll.|Agu's escort carries the load allotted to the youngest refugees.
We want the weight of Hilma's loan written beside its price.|The auditors insist that every debt in Hilma's contract has a named creditor."""
levies=dict(enumerate((r.split('|') for r in rows.splitlines()),1));assert len(levies)==44
actions=['The goblin families pull the trail ladder up.','The ridge guard closes the challenge ring.','The listeners cover the lower tunnel.','The sisters shut the patients’ gate.','The reserve forms ranks outside the circle.','The custodians bar the reading room.']

