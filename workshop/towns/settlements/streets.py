from plan import *
# Each visit resolves through the existing district dispatch. The three stances determine
# where the town watch and the two civilian groups actually go.
city={
0:('Carne Village',[(180,300),(660,-640),(-590,540),(-930,-510)],['nzDD','wC14','wC13'],['Enri’s gate watch','Potion-garden apprentice','Grain carrier'],1,'A field hand sets herb bundles beside the well.','The watch draws the villagers behind the palisade.','Carne opens its herb stores.'),
1:('E-Rantel',[(410,-320),(1340,-980),(-1140,1240),(880,750)],['hfoo','wC01','wC07'],['Outer-ring watch','Guild quest runner','Cemetery keeper'],3,'The guild pins fresh requests on the board.','The outer watch inspects the road and the guild draws its runners inside.','The guild opens its mana stores.'),
6:('Re-Estize royal capital',[(485,840),(-740,850),(710,-1110),(-970,-720)],['hfoo','wC11','wC06'],['Palace gate escort','Blue Rose messenger','Shelter provisioner'],16,'A palace courier brings the day’s petitions to Blue Rose.','The palace posts a cordon while the lower ward moves families to shelter.','The relief office shares its warehouse intelligence.')}
visits={
0:{1:(1,'Enri sends a delegation to the well to hear the Overseer’s terms.'),2:(2,'Jugem posts scouts on the forest road when Aura offers to range ahead.'),3:(1,'The field hands bring Mare to the furrows to shore up the harvest lanes.'),4:(2,'The goblins muster for a drill while the farmers give Cocytus room.'),5:(3,'The horn watch doubles. No one takes the horn or the children outside to meet Demiurge.'),6:(3,'The sentries usher the herb gatherers indoors at the sight of Shalltear.'),7:(1,'The elders bring their injured to the common for Sebas.'),10:(1,'The watch recognizes Lupusregina. The herb runners come out to meet her.'),11:(2,'Brita asks the unfamiliar caster to wait while a runner goes to the village chief.')},
1:{1:(2,'The gate captain insists on papers before receiving Albedo in the inner ward.'),2:(2,'The guild sends its runner ahead of Aura to the cemetery patrol.'),3:(1,'The watch shows Mare the cracked paving along the burial road.'),4:(2,'Cocytus draws a watch escort. The guild holds the east gate clear for his passage.'),5:(3,'The cemetery keeper bars the burial road and the guild calls its runners back.'),6:(3,'Reports of a vampire bring the cemetery watch to the gate before sunset.'),7:(1,'Wounded caravan hands line up outside the guild to see Sebas.'),10:(2,'The apothecaries send a runner to identify the visitor and prepare clean draught bottles.'),11:(1,'The guild recognizes Nabe of Darkness. A runner brings the graveyard notices straight to her.')},
6:{1:(2,'The palace demands an audience under escort. Lower-ward petitioners wait at the steps.'),2:(2,'Blue Rose assigns a courier to take Aura past the canal lookouts.'),3:(1,'The market porters show Mare the damaged approach to the relief cloister.'),4:(2,'Climb sets an honor guard on the palace road while Blue Rose observes the warrior.'),5:(3,'Lookouts clear the canal depot. The shelter ward sounds the demon alarm.'),6:(3,'Blue Rose sends a messenger to the palace and the relief doors close behind the families.'),7:(1,'Climb’s escort brings Sebas to the shelter; a courier carries word to Blue Rose.'),10:(1,'The relief office asks Lupusregina to receive patients beneath the cloister.'),11:(2,'Blue Rose asks for news of Momon while a courier checks the canal warehouses.')}}
from visitors import extend as add_visitors
add_visitors(visits)
service=['herb stores','guild mana stores','warehouse intelligence']
def literal(s):return '"'+s.replace('’',"'").replace('"',"'")+'"'
def geometry():
 import re
 tile=(inputs/'war3map.wpm').read_bytes();grid=np.frombuffer(tile[16:],np.uint8).reshape(1920,1920)
 pts={}
 for r,(_,targets,*_) in city.items():
  for j,(dx,dy) in enumerate(targets):
   x,y=centers[r];cx,cy=x+dx,y+dy
   for dist in range(0,640,32):
    good=False
    for a in range(12):
     wx,wy=round(cx+dist*math.cos(a*math.tau/12)),round(cy+dist*math.sin(a*math.tau/12))
     ix,iy=(wx+30720)//32,(wy+30720)//32
     if not np.any(grid[iy-2:iy+3,ix-2:ix+3]&2):pts[r,j]=(wx,wy);good=True;break
    if good:break
   assert (r,j) in pts
 return pts
def data():
 pts=geometry();out=[]
 for r,(label,_,raws,roles,contact,idle,alarm,openmsg) in city.items():
  b=-23100-r;st=[]
  def save(typ,key,v):st.append(f'call Save{typ}(udg_NzLedger,{b},{key},{v})')
  for j in range(4):
   x,y=pts[r,j];save('Real',10+j,str(x)+'.');save('Real',14+j,str(y)+'.')
  for j in range(3):
   x,y=pts[r,j];st.extend([f"set u=CreateUnit(Player(PLAYER_NEUTRAL_PASSIVE),'{raws[j]}',{x}.,{y}.,260.)",f'call BlzSetUnitName(u,{literal(roles[j])})','call SetUnitInvulnerable(u,true)','call SetUnitAcquireRange(u,0.)',f'call SaveUnitHandle(udg_NzLedger,{b},{j},u)'])
  save('Integer',30,contact);save('Str',32,literal(idle));save('Str',33,literal(alarm));save('Str',34,literal(openmsg))
  for idx,(stance,line) in visits[r].items():save('Integer',100+idx,stance);save('Str',200+idx,literal(line))
  out.append('function StreetSeed'+str(r)+' takes nothing returns nothing\nlocal unit u\n'+'\n'.join(st)+'\nset u=null\nendfunction\n')
 return ''.join(out)
runtime=r'''
function StreetCity takes integer r returns boolean
    return r==0 or r==1 or r==6
endfunction
function StreetTraffic takes integer r,integer stance returns nothing
    local integer b=-23100-r
    local integer j=0
    local integer stop
    local unit u
    loop
        exitwhen j>=3
        set u=LoadUnitHandle(udg_NzLedger,b,j)
        if stance==1 then
            set stop=IntegerTertiaryOp(j==0,1,0)
        elseif stance==2 then
            set stop=IntegerTertiaryOp(j==2,3,1)
        elseif stance==3 then
            set stop=IntegerTertiaryOp(j==0,1,3)
        else
            set stop=ModuloInteger(j+LoadInteger(udg_NzLedger,b,29),4)
        endif
        call SaveInteger(udg_NzLedger,b,40+j,stop)
        call DCOrderMove(u,LoadReal(udg_NzLedger,b,10+stop)+I2R(j-1)*34.,LoadReal(udg_NzLedger,b,14+stop)+I2R(j)*22.)
        set j=j+1
    endloop
    set u=null
endfunction
function StreetArrive takes integer r,integer i,boolean levy returns nothing
    local integer b=-23100-r
    local integer stance=LoadInteger(udg_NzLedger,b,100+i)
    local string line=LoadStr(udg_NzLedger,b,200+i)
    local unit speaker
    if not StreetCity(r) then
        return
    endif
    if stance==0 then
        set stance=2
        set line=LoadStr(udg_NzLedger,b,32)
    endif
    if levy then
        set stance=3
        set line=line+" Levy orders follow. "+LoadStr(udg_NzLedger,b,33)
    elseif LoadInteger(udg_NzLedger,b,25)<0 and stance==1 then
        set stance=2
        set line=line+" After the last levy, an escort must witness the delivery."
    endif
    set speaker=LoadUnitHandle(udg_NzLedger,-12000,LoadInteger(udg_NzLedger,b,30))
    call SetUnitFacingToFaceUnitTimed(speaker,LoadUnitHandle(udg_NzLedger,4,i),.35)
    call SetUnitAnimation(speaker,"stand talk")
    call QueueUnitAnimation(speaker,"stand")
    call SaveInteger(udg_NzLedger,b,21,stance)
    call SaveInteger(udg_NzLedger,b,22,i)
    call SaveStr(udg_NzLedger,b,23,line)
    call StreetTraffic(r,stance)
    call NzSay(NzRegionName(r)+" | "+line)
    set speaker=null
endfunction
function StreetOutcome takes integer r,boolean levy returns nothing
    local integer b=-23100-r
    if not StreetCity(r) then
        return
    endif
    if levy then
        call SaveInteger(udg_NzLedger,b,25,-1)
        call NzSay(NzRegionName(r)+" | The public counter closes after the levy.")
    else
        call SaveInteger(udg_NzLedger,b,25,1)
        call NzSay(LoadStr(udg_NzLedger,b,34))
    endif
endfunction
function StreetDepart takes integer r returns nothing
    local integer b=-23100-r
    if StreetCity(r) then
        call RemoveSavedInteger(udg_NzLedger,b,22)
        call SaveInteger(udg_NzLedger,b,21,0)
        call StreetTraffic(r,0)
    endif
endfunction
function StreetRhythm takes nothing returns nothing
    local integer n=0
    local integer r
    local integer b
    loop
        exitwhen n>=3
        set r=IntegerTertiaryOp(n==2,6,n)
        set b=-23100-r
        if LoadInteger(udg_NzLedger,b,22)==0 then
            call SaveInteger(udg_NzLedger,b,29,ModuloInteger(LoadInteger(udg_NzLedger,b,29)+1,4))
            call StreetTraffic(r,0)
        endif
        set n=n+1
    endloop
endfunction
function StreetReport takes integer r returns nothing
    local integer b=-23100-r
    local integer i=LoadInteger(udg_NzLedger,b,22)
    local string s=LoadStr(udg_NzLedger,b,23)
    if s==null or s=="" then
        set s=LoadStr(udg_NzLedger,b,32)
    endif
    if i>0 then
        call NzSay(NzRegionName(r)+" | On assignment: "+NzName(i)+". "+s)
    else
        call NzSay(NzRegionName(r)+" | Regular street rounds. Last report: "+s)
    endif
    if LoadInteger(udg_NzLedger,b,25)>0 then
        call NzSay(LoadStr(udg_NzLedger,b,34)+" Bring Ainz to the district office and use -provisions "+I2S(r+1)+".")
    else
        call NzSay("The public counter is closed. Finish an aid commission to open it.")
    endif
endfunction
function StreetSupply takes integer r returns nothing
    local integer b=-23100-r
    local unit king=gg_unit_U000_0163
    local unit post=LoadUnitHandle(udg_NzLedger,DCKey(r),0)
    local unit u
    local group g
    if LoadInteger(udg_NzLedger,b,25)<=0 then
        call NzSay("The district needs a completed aid commission first.")
    elseif GetWidgetLife(king)<=.405 or not IsUnitInRange(king,post,750.) then
        call NzSay("Bring Ainz to the district commission office.")
    elseif NzClock()<LoadReal(udg_NzLedger,b,27) then
        call NzSay("The counter is restocking.")
    else
        call SaveReal(udg_NzLedger,b,27,NzClock()+65.)
        if r==6 then
            call UnitShareVision(LoadUnitHandle(udg_NzLedger,b,2),Player(5),true)
            call DestroyFogModifier(null)
            call SaveReal(udg_NzLedger,b,28,NzClock()+48.)
        else
            set g=CreateGroup()
            call GroupEnumUnitsInRange(g,GetUnitX(king),GetUnitY(king),670.,null)
            loop
                set u=FirstOfGroup(g)
                exitwhen u==null
                call GroupRemoveUnit(g,u)
                if GetOwningPlayer(u)==Player(5) and GetWidgetLife(u)>.405 and not IsUnitType(u,UNIT_TYPE_STRUCTURE) then
                    if r==0 then
                        call SetWidgetLife(u,GetWidgetLife(u)+.25*BlzGetUnitMaxHP(u))
                    else
                        call SetUnitState(u,UNIT_STATE_MANA,GetUnitState(u,UNIT_STATE_MANA)+.30*GetUnitState(u,UNIT_STATE_MAX_MANA))
                    endif
                endif
            endloop
            call DestroyGroup(g)
        endif
        call NzSay(LoadStr(udg_NzLedger,b,34))
    endif
    set g=null
    set u=null
    set post=null
    set king=null
endfunction
'''
# Blight and campaign fog remain untouched. A timed reveal of the canal district is local
# to the recipient; Warcraft owns and destroys the temporary modifier.
runtime=runtime.replace('call UnitShareVision(LoadUnitHandle(udg_NzLedger,b,2),Player(5),true)\n            call DestroyFogModifier(null)\n            call SaveReal(udg_NzLedger,b,28,NzClock()+48.)','call SaveFogModifierHandle(udg_NzLedger,b,28,CreateFogModifierRadius(Player(5),FOG_OF_WAR_VISIBLE,LoadReal(udg_NzLedger,b,12),LoadReal(udg_NzLedger,b,16),1250.,true,false))\n            call FogModifierStart(LoadFogModifierHandle(udg_NzLedger,b,28))\n            call TimerStart(CreateTimer(),48.,false,function StreetIntelEnd)')
runtime=runtime.replace('function StreetSupply takes','''function StreetIntelEnd takes nothing returns nothing
    local fogmodifier f=LoadFogModifierHandle(udg_NzLedger,-23106,28)
    call FogModifierStop(f)
    call DestroyFogModifier(f)
    call RemoveSavedHandle(udg_NzLedger,-23106,28)
    call DestroyTimer(GetExpiredTimer())
    set f=null
endfunction
function StreetSupply takes''')

