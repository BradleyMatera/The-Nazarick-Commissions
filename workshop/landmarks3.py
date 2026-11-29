from courtlib import *
from regions3 import sites
from frontier3 import lookup
from copy import deepcopy
# Each position is measured from the district square and kept clear of the central gate.
marks=[
(0,-1460,690,'Bareare workshop','ngme','Apothecary','Draw a field potion. Restore 3,000 life and 1,000 mana to Ainz and one store to Carne.'),
(0,1450,-620,'Goblin palisade','owtw','Company quartermaster','Three goblin sentries join Ainz for 35 seconds.'),
(1,-1860,-1090,'E-Rantel cemetery','ugrv','Cemetery keeper','Raise four skeletal guards for 32 seconds. Gravebreaking raises regional alarm by 12.'),
(1,590,1110,'Adventurers Guild','ntav','Guild clerk','Accept a bounty on a bandit in the eastern outskirts. Defeat the marked target with Nazarick to earn 450 gold and reduce alarm.'),
(2,-1390,830,'Hamsuke’s hunting ground','nmer','Forest tracker','The tracker scouts two nearby clearings for 25 seconds.'),
(4,1110,-370,'Green Claw settlement','otto','Green Claw fisher','Add four fish stores to the local market and improve relations by three.'),
(4,-980,680,'Red Eye refuge','nfoh','Red Eye healer','The healer restores 3,000 life to Ainz and nearby allies.'),
(5,-1050,610,'Imperial magic academy','hars','Academy examiner','Donate two local stores for a 20-second arcane ward around the sovereign.'),
(5,1470,520,'Imperial arena','nmer','Arena master','Challenge a champion of the arena. A victory earns 450 gold and local favor.'),
(6,-1340,600,'Royal palace','hcas','Royal chamberlain','Deliver a petition. When the capital welcomes Nazarick, the hearing also improves relations in E-Rantel.'),
(6,940,-1370,'Warehouse district','nmrk','Warehouse factor','Move three stores to E-Rantel. The frontier gains supplies and the capital records the requisition.'),
(7,0,1530,'Surface mausoleum','unpl','Tomb steward','Recover 2,000 mana and recall the Guardian Overseer to Ainz.'),
(10,980,-580,'Dwarven forge','hbla','Forge master','Spend two stores to ward all nearby allies against 3,000 damage for eight seconds.')]
def objects():
 ut=parse((out/'war3map.w3u').read_bytes())
 for j,(_,_,_,name,parent,who,desc) in enumerate(marks):
  raw='LN'+str(j).zfill(2);row=(parent,raw,[]);ut[1].append(row)
  for field,t,v in [('unam',3,name),('utip',3,name),('utub',3,who+'. '+desc),('uabi',3,'Avul'),('usca',1,.85 if parent in ('hcas','unpl') else .96)]:patchrow(row,field,t,v)
 # A goblin company includes an actual temporary goblin officer.
 base=next(r for r in ut[1] if r[1]=='nzDD');row=(base[0],'GSer',deepcopy(base[2]));ut[1].append(row);patchrow(row,'unam',3,'Goblin Sergeant');patchrow(row,'usca',1,1.13);patchrow(row,'utub',3,'A goblin company officer summoned by the horn.')
 emit('war3map.w3u',pack(ut))
def apply(s):
 defs=lookup('PlaceName','integer i','string',[q(a[3]) for a in marks],'""')+lookup('PlaceHome','integer i','integer',[str(a[0]) for a in marks],'-1')
 for name,ix in [('PlaceX',1),('PlaceY',2)]:defs+=lookup(name,'integer i','real',[str(sites[a[0]][ix]+a[ix])+'.' for a in marks],'0.')
 defs+=jf('PlaceSeed','integer r','local unit u\n'+'\n'.join('if r=='+str(a[0])+f" then\n    set u=CreateUnit(Player(PLAYER_NEUTRAL_PASSIVE),'LN{j:02d}',PlaceX({j}),PlaceY({j}),270.)\n    call SaveInteger(udg_NzLedger,GetHandleId(u),668,{j+1})\n    call SaveUnitHandle(udg_NzLedger,667,{j},u)\nendif" for j,a in enumerate(marks))+'\nset u=null')
 s=s.replace('function WorldFound takes',defs+'function WorldFound takes').replace('call SaveInteger(udg_NzLedger,0,581,r+1)','call PlaceSeed(r)\n    call SaveInteger(udg_NzLedger,0,581,r+1)')
 s=s.replace("call NzRaise(GetOwningPlayer(c),'nzDE',x,y,35.)","call NzRaise(GetOwningPlayer(c),'GSer',x,y,35.)").replace("GetUnitTypeId(c)=='NZ0S'","GetUnitTypeId(c)=='NZ31'")
 # Faction dispatches use their canonical summons. The horn sergeant is a separate unit so Jugem stays unique.
 s=s.replace('function NzClick takes',jf('PlaceList','nothing','''local integer i=0
local integer r=NzRegion(GetUnitX(gg_unit_U000_0163),GetUnitY(gg_unit_U000_0163))
local boolean found=false
loop
    exitwhen i>=13
    if r==PlaceHome(i) then
        call NzSay(PlaceName(i)+" is marked on your minimap. Approach and select its building.")
        call PingMinimapEx(PlaceX(i),PlaceY(i),7.,255,208,100,false)
        set found=true
    endif
    set i=i+1
endloop
if not found then
    call NzSay("The council in the square handles local business.")
endif''')+jf('PlaceVisit','integer i, boolean confirm',r'''local unit a=gg_unit_U000_0163
local unit u=LoadUnitHandle(udg_NzLedger,667,i)
local integer r=PlaceHome(i)
local integer k=50+r
local integer stock=LoadInteger(udg_NzLedger,k,31)
local dialog d=LoadDialogHandle(udg_NzLedger,0,30)
local real x=GetUnitX(a)
local real y=GetUnitY(a)
if not IsUnitInRange(a,u,850.) then
    call NzSay("Bring Ainz within 850 range of "+PlaceName(i)+".")
elseif not confirm then
    call DialogClear(d)
    call FlushChildHashtable(udg_NzLedger,7)
    call DialogSetMessage(d,PlaceName(i))
    call NzButton(d,"Speak with the attendant",1100+i)
    call NzButton(d,"Leave",0)
    call DialogDisplay(Player(5),d,true)
elseif NzClock()<LoadReal(udg_NzLedger,667,100+i) then
    call NzSay("The attendant is still preparing. Return shortly.")
else
    if (i==7 or i==10 or i==12) and stock<3 then
        call NzSay("The district needs at least three stores to offer this service.")
        return
    endif
    call SaveReal(udg_NzLedger,667,100+i,NzClock()+60.)
    if i==0 then
        call SetWidgetLife(a,GetWidgetLife(a)+3000.)
        call SetUnitState(a,UNIT_STATE_MANA,GetUnitState(a,UNIT_STATE_MANA)+1000.)
        call SaveInteger(udg_NzLedger,k,31,IMinBJ(99,stock+1))
    elseif i==1 then
        call NzFormation(Player(5),'nzDD',3,x,y,180.,35.)
    elseif i==2 then
        call NzFormation(Player(5),'nzDB',4,x,y,175.,32.)
        call NzOpinion(r,12)
    elseif i==3 or i==8 then
        set u=LoadUnitHandle(udg_NzLedger,667,200+i)
        if GetWidgetLife(u)<=.405 then
            if i==3 then
                set u=CreateUnit(Player(PLAYER_NEUTRAL_AGGRESSIVE),'nban',NzRegionX(r)+2200,NzRegionY(r)+530,180.)
            else
                set u=CreateUnit(Player(PLAYER_NEUTRAL_AGGRESSIVE),'hkni',PlaceX(i)+380.,PlaceY(i),180.)
            endif
            call SaveUnitHandle(udg_NzLedger,667,200+i,u)
            call SaveInteger(udg_NzLedger,GetHandleId(u),669,r+1)
        endif
        call PingMinimapEx(GetUnitX(u),GetUnitY(u),8.,255,60,60,true)
    elseif i==4 then
        call CourtTemp(a,0,25.,x+900,y+460)
        call CourtTemp(a,0,25.,x-800,y+820)
    elseif i==5 then
        call SaveInteger(udg_NzLedger,k,31,IMinBJ(99,stock+4))
        call NzOpinion(r,-3)
    elseif i==6 then
        call NzArea(a,x,y,700.,3000.,1)
    elseif i==7 then
        call SaveInteger(udg_NzLedger,k,31,stock-2)
        call SaveReal(udg_NzLedger,GetHandleId(a),8,NzClock()+20.)
        call SaveReal(udg_NzLedger,GetHandleId(a),9,9000.)
    elseif i==9 then
        call NzOpinion(r,-5)
        if NzMood(r)=="welcoming" then
            call NzOpinion(1,-12)
        endif
    elseif i==10 then
        call SaveInteger(udg_NzLedger,k,31,stock-3)
        call SaveInteger(udg_NzLedger,51,31,IMinBJ(99,LoadInteger(udg_NzLedger,51,31)+3))
        call NzOpinion(r,3)
    elseif i==11 then
        call SetUnitState(a,UNIT_STATE_MANA,GetUnitState(a,UNIT_STATE_MANA)+2000.)
        call NzRecall(1,false)
    elseif i==12 then
        call SaveInteger(udg_NzLedger,k,31,stock-2)
        call NzArea(a,x,y,560.,3000.,7)
    endif
    MESSAGES
endif
set d=null
set u=null
set a=null'''.replace('MESSAGES','\n'.join(('if' if j==0 else 'elseif')+f' i=={j} then\n        call NzSay('+q(a[5]+': '+a[6])+')' for j,a in enumerate(marks))+'\n    endif'))+'function NzClick takes')
 s=s.replace('if a>=1000 and','if a>=1100 and a<1113 then\n        call PlaceVisit(a-1100,true)\n    elseif a>=1000 and').replace('if s=="-talk" then','if s=="-sites" then\n        call PlaceList()\n    elseif s=="-talk" then')
 s=s.replace('if LoadInteger(udg_NzLedger,GetHandleId(u),588)>0 and','if LoadInteger(udg_NzLedger,GetHandleId(u),668)>0 then\n        call PlaceVisit(LoadInteger(udg_NzLedger,GetHandleId(u),668)-1,false)\n    elseif LoadInteger(udg_NzLedger,GetHandleId(u),588)>0 and')
 s=s.replace('if r>=0 and killer!=null and GetOwningPlayer(killer)==Player(5) then','''if LoadInteger(udg_NzLedger,GetHandleId(u),669)>0 and killer!=null and GetOwningPlayer(killer)==Player(5) then
        call NzOpinion(LoadInteger(udg_NzLedger,GetHandleId(u),669)-1,-10)
        call SetPlayerState(Player(5),PLAYER_STATE_RESOURCE_GOLD,GetPlayerState(Player(5),PLAYER_STATE_RESOURCE_GOLD)+450)
        call RemoveSavedInteger(udg_NzLedger,GetHandleId(u),669)
        call NzSay("The contract is fulfilled. Your treasury receives 450 gold.")
    endif
    if r>=0 and killer!=null and GetOwningPlayer(killer)==Player(5) then''')
 s=s.replace('select a resident or type -talk.','select a resident or type -talk. Use -sites to find named landmarks.')
 return s

