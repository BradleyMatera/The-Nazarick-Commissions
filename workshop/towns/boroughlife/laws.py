from realm import *
# A named local interest and a named grievance distinguish neighboring towns under the same crown.
localpairs=[(7,5),(36,5),(11,6),(10,6),(1,0),(19,22),(7,21),(12,5),(2,22),(9,21),(7,39),(16,6),(40,23),(33,22),(4,23),(2,22),(16,23),(38,21),(36,5),(12,39),(19,21),(32,22),(4,5),(30,23),(29,6),(12,23),(8,21),(7,39),(8,21),(2,22),(25,5),(4,21),(28,39),(2,16),(3,23),(18,23),(38,23),(19,22),(30,23),(42,21),(14,23),(16,21),(42,5),(31,23),(33,22),(25,23),(29,6),(4,21),(43,21),(3,23)]
assert len(localpairs)==N
traits=['','requests an audience under the seal of Nazarick','offers to scout the approaches','offers to tend exhausted soil','asks to inspect the honor guard','asks for a precise roll of the households','requests entry after sundown','offers protection to the people waiting outside','requests to inspect the charter records','organizes a first-aid detail','offers to see the wounded','offers to clear the supply road','checks the sightlines from the gate','presents sealed samples from the household','asks to examine the stores for vermin','offers a watch at the threshold','offers to raise the heaviest timbers','offers to secure the passage','asks after families who failed to return','offers to staff the infirmary','asks to see the steward responsible for cleaning','demands a private interview with the watch','offers an inspection of the cellars','offers to tend the furnaces','asks for an audience in the square','offers to lead a forest patrol','asks to survey the approach trail','offers a heavy escort for the wagons','asks who commands the local warriors','offers to inspect the stocked waters','offers a blessing at the waterline','offers to mediate a clan meeting','offers to organize a village muster','asks to examine the local crop','brings news from the village children','offers to help the shelter steward','requests access to the local scholars','offers to stand over the outer works','asks to review the tally books','requests a secure place beneath the ward','asks to inspect the public kitchens','offers to prepare a meal from the harvest','offers to drill the sentries','asks where displaced families can camp','asks who underwrites the market']
# No culture treats hostility as a random die roll.
trust={
'royal':(1,7,9,11,19,32,33,35,40,41),'imperial':(1,4,8,12,16,36,38),'timber':(2,3,7,10,25,32,33,34,42,43),
'tomb':tuple(range(1,45)),'temple':(7,9,17,19,30,35),'holy':(4,7,9,19,32,40,41),'port':(2,7,12,19,29,30,38,40,41),
'dwarf':(3,4,12,16,23,38,41),'reed':(3,4,7,28,29,30,31,33),'council':(1,7,8,17,31,36,38,44),
'dragon':(1,4,7,16,19,28,42),'rider':(2,4,12,25,26,27,42),'giant':(4,16,23,25,27,28),
'horn':(4,16,25,27,28,31,42),'hide':(2,7,25,28,32,42,43),'grove':(2,3,7,17,18,25,30,33),
'cavern':(3,14,16,18,22,39),'desert':(2,3,7,19,30,33,38,41)}
def stance(n,o):
 _,_,c,*_=regions[n-1];friend,feared=localpairs[n-1]
 if o==friend or c=='tomb':return 1
 if o==feared or (o in (5,6,21,22,39) and c in ('royal','holy','temple','port','timber','grove','reed')):return 3
 return 1 if o in trust[c] else 2
looks={'royal':('sE27','wC00','wC06'),'imperial':('sE26','wC00','wC05'),'timber':('sE18','wC14','wC00'),'tomb':('uaco','uaco','nmed'),'temple':('sE28','wC14','wC08'),'holy':('hfoo','wC14','wC08'),'port':('wC02','wC04','wC09'),'dwarf':('hrif','hmpr','hrif'),'reed':('sE14','wC04','sE15'),'council':('wC02','wC14','wC11'),'dragon':('hfoo','wC12','wC03'),'rider':('orai','opeo','ogru'),'giant':('nftr','nftb','nftr'),'horn':('otau','otau','ospw'),'hide':('ogru','opeo','ospw'),'grove':('earc','edry','esen'),'cavern':('ucry','nzsp','ucry'),'desert':('wC02','wC12','wC06')}

