from depthdata import *
def objects():
 u=parse(read('war3map.w3u'));a=parse(read('war3map.w3a'),True);am={r[1]:r for r in a[1]}
 def unit(parent,raw,fields):
  row=(parent,raw,[]);u[1].append(row)
  for k,t,v in fields:patchrow(row,k,t,v)
 for j,n in enumerate(stations):
  unit('nvil',f'Dh0{j}',[('unam',3,n),('utip',3,n),('utub',3,rooms[j]+'. Select this landmark near Ainz for floor activities.'),('umdl',3,f'Depths\\Hall{j}.mdx'),('uico',3,icon(j)),('uabi',3,'Avul'),('umvs',0,0),('usca',1,1.45),('ucol',2,32.)])
 for j,n in enumerate(['Rimeglass Sentinel','Cinder Effigy','Gilded Custodian']):
  unit('nggr',f'Dw0{j}',[('unam',3,n),('utip',3,n),('umdl',3,f'Depths\\Warden{j}.mdx'),('uico',3,icon([2,4,7][j])),('uabi',3,''),('usca',1,1.55),('uhpm',0,85000+50000*j),('ua1b',0,2400+900*j),('umvs',0,245+20*j)])
 for j,(n,shape,cd,desc) in enumerate(spells):
  k=j%4;p,_,mods=am[{'point':'Az13','foe':'Az00'}[shape]];r=p,raws[j],deepcopy(mods);a[1].append(r)
  order=(['flamestrike','blizzard','shockwave','rainoffire'] if shape=='point' else ['acidbomb','thunderbolt','doom','chainlightning'])[k]
  for field,t,val,l,ptr in [('anam',3,n,0,0),('ahky',3,'QWER'[k],0,0),('abpx',0,k,0,0),('Ncl6',3,order,1,6),('acdn',2,float(cd),1,0),('aran',2,4800. if j==7 else 1800.,1,0),('atp1',3,n+' ['+'QWER'[k]+']',1,0),('aub1',3,desc+f'|n|cffffd277{cd} sec recovery|r',1,0),('aart',3,icon(j+8),0,0)]:patchrow(r,field,t,val,l,ptr)
 write('war3map.w3u',pack(u));write('war3map.w3a',pack(a,True))
def icon(j):return f'ReplaceableTextures\\CommandButtons\\BTNDepth{j}.blp'
def apply(s):
 def insert(before,js):
  nonlocal s
  k='function '+before+' takes';assert s.count(k)==1;s=s.replace(k,js+k)
 s=s.replace('27648.-GetCameraMargin(CAMERA_MARGIN_TOP)','31744.-GetCameraMargin(CAMERA_MARGIN_TOP)')
 insert('NzRegion',jf('DepthFloor','real x, real y','if y<28850. or y>31950. or x < -28200. or x>28200. then\n    return -1\nendif\nreturn IMinBJ(7,IMaxBJ(0,R2I((x+28672.)/7168.)))','integer'))
 s=s.replace('local real best=7200.*7200.\n    loop','local real best=7200.*7200.\n    if y>28672 then\n        return -1\n    endif\n    loop')
 for j,raw in enumerate(raws):
  for fn,decl,cond,ans in [('NzRaw','integer i returns integer',f'i=={52+j}',repr(raw)),('NzCooldown','integer id returns real','id=='+repr(raw),str(spells[j][2])+'.')]:
   sig=f'function {fn} takes {decl}\n';s=s.replace(sig,sig+f'    if {cond} then\n        return {ans}\n    endif\n')
 s=s.replace('call NzButton(d,"Previous pages",1)','call NzButton(d,"Tomb invocations",113)\n        call NzButton(d,"Tomb covenants",114)\n        call NzButton(d,"Previous pages",1)').replace('pages IX - XIII','pages IX - XV').replace('a<113 then','a<115 then').replace('page<=13 then','page<=15 then').replace('-book 13 to switch','-book 15 to switch')
 native=lookup('DepthName',[q(n) for n in rooms],'string')+jf('DepthX','integer floor','return -25088.+7168.*floor','real')+jf('DepthHere','nothing','return DepthFloor(GetUnitX(gg_unit_U000_0163),GetUnitY(gg_unit_U000_0163))','integer')
 native+=jf('DepthNear','integer floor','return floor>=0 and DepthHere()==floor and IsUnitInRangeXY(gg_unit_U000_0163,DepthX(floor),30812.,1250.)','boolean')
 native+=jf('DepthTravel','integer floor',r'''local unit c=gg_unit_U000_0163
if GetWidgetLife(c)<=.405 then
    call NzSay("Revive Ainz with -ainz first.")
elseif floor<0 then
    call NzGate(c,5200.,1900.,true)
    call NzSay("Nazarick surface mausoleum.")
else
    call NzGate(c,DepthX(floor)-460.,30092.,true)
    call NzSay(DepthName(floor)+" | Select the floor landmark, or type -floor for activities.")
endif
set c=null''')+jf('DepthLedger','nothing','call NzSay("Treasury seals: "+I2S(LoadInteger(udg_NzLedger,-7300,0))+" | Contracts: "+I2S(LoadInteger(udg_NzLedger,-7300,1))+" | Trials: "+I2S(LoadInteger(udg_NzLedger,-7300,2)))')
 native+=jf('DepthCredit','integer amount','call SaveInteger(udg_NzLedger,-7300,0,LoadInteger(udg_NzLedger,-7300,0)+amount)\ncall DepthLedger()')
 native+=jf('DepthWork','nothing',r'''local integer job=LoadInteger(udg_NzLedger,-7300,3)
local integer floor=DepthHere()
local unit c=gg_unit_U000_0163
if job==0 then
    if not DepthNear(floor) or (floor!=0 and floor!=1 and floor!=5) then
        call NzSay("Take a commission at the ossuary lectern, pearl cistern or household desk.")
        return
    endif
    if floor==0 then
        set job=1
    elseif floor==1 then
        set job=2
    else
        set job=3
    endif
    call SaveInteger(udg_NzLedger,-7300,3,job)
    call NzSay("Commission accepted. Use -work at the destination.")
elseif (job==1 and DepthNear(7)) or (job==2 and DepthNear(4)) or (job==3 and IsUnitInRangeXY(c,1600.,2400.,1150.)) then
    call SaveInteger(udg_NzLedger,-7300,3,0)
    call SaveInteger(udg_NzLedger,-7300,1,1+LoadInteger(udg_NzLedger,-7300,1))
    if job==3 then
        call SaveInteger(udg_NzLedger,50,31,IMinBJ(99,LoadInteger(udg_NzLedger,50,31)+4))
        call NzOpinion(0,-8)
    elseif job==2 then
        call SaveInteger(udg_NzLedger,57,31,IMinBJ(99,LoadInteger(udg_NzLedger,57,31)+3))
    endif
    call SetPlayerState(Player(5),PLAYER_STATE_RESOURCE_GOLD,GetPlayerState(Player(5),PLAYER_STATE_RESOURCE_GOLD)+300)
    call NzSay("Delivery received. The household pays 300 gold and one treasury seal.")
    call DepthCredit(1)
    return
endif
if job==1 then
    call NzSay("Carry the funerary register to the reliquary vault in the Treasury.")
elseif job==2 then
    call NzSay("Carry the cooling pearls to the cinder furnace on Floor VII.")
else
    call NzSay("Carry household provisions to Carne Village square on the surface.")
endif
set c=null''')
 native+=jf('DepthRedeem','nothing',r'''if not DepthNear(7) then
    call NzSay("Redeem seals at the Treasury reliquary.")
elseif LoadInteger(udg_NzLedger,-7300,0)<2 then
    call NzSay("A permanent household retinue costs two treasury seals.")
else
    call NzFormation(Player(5),'nzD1',2,DepthX(7)-220.,30120.,110.,0.)
    call NzFormation(Player(5),'nzD4',4,DepthX(7)-220.,30120.,190.,0.)
    call NzSay("Two Death Knights and four archers answer the treasury warrant.")
    call DepthCredit(-2)
endif''')
 native+=jf('DepthBeacon','integer i','if i==0 then\n    return DepthX(3)-1790.\nelseif i==1 then\n    return DepthX(3)+1450.\nendif\nreturn DepthX(3)+120.','real')+jf('DepthBeaconY','integer i','if i==1 then\n    return 29760.\nendif\nreturn 30350.','real')
 native+=jf('DepthDrill','nothing',r'''if DepthHere()!=3 then
    call NzSay("The route drill begins in the Forest Amphitheater.")
elseif LoadInteger(udg_NzLedger,-7300,4)>0 then
    call NzSay("Follow the gold ping to the next beacon.")
else
    call SaveInteger(udg_NzLedger,-7300,4,1)
    call SaveReal(udg_NzLedger,-7300,5,NzClock()+38.)
    call PingMinimapEx(DepthBeacon(0),DepthBeaconY(0),5.,255,210,50,true)
    call NzSay("Reach three beacons in order within 38 seconds. Movement magic is allowed.")
endif''')
 native+=jf('DepthTrial','integer stage',r'''local integer f=DepthHere()
local integer raw='Dw00'
local unit u
if f!=3 then
    call NzSay("Start training duels in the Forest Amphitheater.")
elseif LoadUnitHandle(udg_NzLedger,-7300,6)!=null then
    call NzSay("One duel is already active.")
else
    if stage==1 then
        set raw='Dw01'
    elseif stage==2 then
        set raw='Dw02'
    endif
    set u=CreateUnit(Player(PLAYER_NEUTRAL_AGGRESSIVE),raw,DepthX(3)+1150.,30272.,180.)
    call SetUnitCreepGuard(u,false)
    call RemoveGuardPosition(u)
    call SaveUnitHandle(udg_NzLedger,-7300,6,u)
    call SaveInteger(udg_NzLedger,-7300,7,stage)
    call SaveReal(udg_NzLedger,-7300,8,NzClock()+3.)
    call SaveBoolean(udg_NzLedger,-7300,9,false)
    call IssueTargetOrder(u,"attack",gg_unit_U000_0163)
    call NzSay(GetUnitName(u)+" enters the ring. Move away from its marked strike.")
endif
set u=null''')
 native+=jf('DepthVictorious','nothing',r'''local unit u=GetTriggerUnit()
if u==LoadUnitHandle(udg_NzLedger,-7300,6) then
    call RemoveSavedHandle(udg_NzLedger,-7300,6)
    if GetKillingUnit()!=null and GetOwningPlayer(GetKillingUnit())==Player(5) and DepthHere()==3 then
        call SaveInteger(udg_NzLedger,-7300,2,1+LoadInteger(udg_NzLedger,-7300,2))
        call NzSay("The trial is recorded in the Treasury.")
        call DepthCredit(1+LoadInteger(udg_NzLedger,-7300,7))
    endif
endif
set u=null''')
 native+=jf('DepthPulse','nothing',r'''local integer mark=LoadInteger(udg_NzLedger,-7300,4)
local integer rank=LoadInteger(udg_NzLedger,-7300,7)
local unit c=gg_unit_U000_0163
local unit u=LoadUnitHandle(udg_NzLedger,-7300,6)
local real x
local real y
if mark>0 then
    if DepthHere()!=3 or GetWidgetLife(c)<=.405 or NzClock()>LoadReal(udg_NzLedger,-7300,5) then
        call SaveInteger(udg_NzLedger,-7300,4,0)
        call NzSay("The route drill ended. You may retry.")
    elseif IsUnitInRangeXY(c,DepthBeacon(mark-1),DepthBeaconY(mark-1),290.) then
        if mark==3 then
            call SaveInteger(udg_NzLedger,-7300,4,0)
            call NzSay("Route drill complete. One treasury seal awarded.")
            call DepthCredit(1)
        else
            call SaveInteger(udg_NzLedger,-7300,4,mark+1)
            call PingMinimapEx(DepthBeacon(mark),DepthBeaconY(mark),6.,255,210,50,true)
        endif
    endif
endif
if u!=null then
    if DepthHere()!=3 or GetWidgetLife(c)<=.405 then
        call RemoveSavedHandle(udg_NzLedger,-7300,6)
        call RemoveUnit(u)
        call NzSay("The challenger withdrew. The ring is open again.")
    elseif NzClock()>=LoadReal(udg_NzLedger,-7300,8) then
        if not LoadBoolean(udg_NzLedger,-7300,9) then
            set x=GetUnitX(c)
            set y=GetUnitY(c)
            call SaveReal(udg_NzLedger,-7300,10,x)
            call SaveReal(udg_NzLedger,-7300,11,y)
            call NzSeal(x,y,430.+rank*80.,2.,255,110,60)
            call SaveBoolean(udg_NzLedger,-7300,9,true)
            call SaveReal(udg_NzLedger,-7300,8,NzClock()+2.)
        else
            set x=LoadReal(udg_NzLedger,-7300,10)
            set y=LoadReal(udg_NzLedger,-7300,11)
            call NzFx("Depths\\Art2.mdx",x,y,2.)
            call NzArea(u,x,y,430.+rank*80.,8000.+rank*4500.,0)
            if rank==0 then
                call NzArea(u,x,y,430.,1.5,2)
            elseif rank==1 then
                call NzQueue(u,null,x,y,510.,4000.,0,"Depths\\Art2.mdx",2.,1.)
            else
                call NzArea(u,GetUnitX(u),GetUnitY(u),260.,4500.,1)
            endif
            call SaveBoolean(udg_NzLedger,-7300,9,false)
            call SaveReal(udg_NzLedger,-7300,8,NzClock()+4.)
        endif
    endif
endif
set u=null
set c=null''')
 native+=jf('DepthMenu','integer page',r'''local dialog d=LoadDialogHandle(udg_NzLedger,0,30)
local integer f=DepthHere()
local integer j=0
call DialogClear(d)
call FlushChildHashtable(udg_NzLedger,7)
if page==0 then
    call DialogSetMessage(d,"Ring of Ainz Ooal Gown")
    loop
        exitwhen j==8
        call NzButton(d,DepthName(j),2400+j)
        set j=j+1
    endloop
    call NzButton(d,"Surface mausoleum",2410)
elseif page==1 then
    call DialogSetMessage(d,DepthName(f)+" | Floor activities")
    if f==3 then
        call NzButton(d,"Beacon route drill",2420)
        call NzButton(d,"Duel the Rimeglass Sentinel",2430)
        call NzButton(d,"Duel the Cinder Effigy",2431)
        call NzButton(d,"Duel the Gilded Custodian",2432)
    elseif f==7 then
        call NzButton(d,"File the funerary register",2421)
        call NzButton(d,"Redeem a retinue warrant",2422)
    elseif f==6 then
        call NzButton(d,"Assemble the court",500)
        call NzButton(d,"Review the Treasury",2423)
    elseif f==2 then
        call NzButton(d,"Test the frost ward",2424)
    else
        call NzButton(d,"Household commission",2421)
    endif
    call NzButton(d,"Ring destinations",2411)
    call NzButton(d,"Return to the surface",2410)
endif
call NzButton(d,"Close",0)
call DialogDisplay(Player(5),d,true)
set d=null''')
 native+=jf('DepthAction','integer a',r'''if a>=2400 and a<2408 then
    call DepthTravel(a-2400)
elseif a==2410 then
    call DepthTravel(-1)
elseif a==2411 then
    call DepthMenu(0)
elseif a==2420 then
    call DepthDrill()
elseif a==2421 then
    call DepthWork()
elseif a==2422 then
    call DepthRedeem()
elseif a==2423 then
    call DepthLedger()
elseif a==2424 and DepthNear(2) then
    call NzArea(gg_unit_U000_0163,GetUnitX(gg_unit_U000_0163),GetUnitY(gg_unit_U000_0163),640.,8000.,7)
    call NzSay("The prison ward shields nearby allies against 8,000 damage for eight seconds.")
elseif a>=2430 and a<=2432 then
    call DepthTrial(a-2430)
endif''')
 native+=jf('DepthSeed','nothing','local trigger t=CreateTrigger()\nlocal unit u\n'+'\n'.join(f"set u=CreateUnit(Player(PLAYER_NEUTRAL_PASSIVE),'Dh0{j}',{cx(j)}.,30812.,270.)\ncall SaveInteger(udg_NzLedger,GetHandleId(u),1678,{j+1})\ncall SaveUnitHandle(udg_NzLedger,-7301,{j},u)" for j in range(8))+'\ncall TriggerRegisterAnyUnitEventBJ(t,EVENT_PLAYER_UNIT_DEATH)\ncall TriggerAddAction(t,function DepthVictorious)\ncall TimerStart(CreateTimer(),.5,true,function DepthPulse)\nset t=null\nset u=null')
 insert('NzClick',native)
 s=s.replace('if a>=1100 and a<1113 then','if a>=2400 and a<=2432 then\n        call DepthAction(a)\n    elseif a>=1100 and a<1113 then').replace('if s=="-sites" then','if s=="-tomb" then\n        call DepthMenu(0)\n    elseif s=="-floor" and DepthHere()>=0 then\n        call DepthMenu(1)\n    elseif s=="-work" then\n        call DepthWork()\n    elseif s=="-return" then\n        call DepthTravel(-1)\n    elseif s=="-seals" then\n        call DepthLedger()\n    elseif s=="-sites" then')
 s=s.replace('if LoadInteger(udg_NzLedger,GetHandleId(u),668)>0 then','if LoadInteger(udg_NzLedger,GetHandleId(u),1678)>0 and DepthNear(LoadInteger(udg_NzLedger,GetHandleId(u),1678)-1) then\n        call DepthMenu(1)\n    elseif GetUnitTypeId(u)=='+repr('LN11')+' and IsUnitInRange(gg_unit_U000_0163,u,1200.) then\n        call DepthMenu(0)\n    elseif LoadInteger(udg_NzLedger,GetHandleId(u),668)>0 then')
 # Existing mausoleum keeps its attendant available through the floor menu as well.
 s=s.replace('call NzButton(d,"Surface mausoleum",2410)','call NzButton(d,"Surface mausoleum",2410)')
 s=s.replace('call NzSeedWorld()','call NzSeedWorld()\n    call DepthSeed()\n    call CreateQuestBJ(bj_QUESTTYPE_OPT_DISCOVERED,"Inside the Great Tomb","Use -tomb for eight destinations and -floor for local activities. Try the route drill and the optional floor guardians in the forest amphitheater. Begin household commissions at the ossuary, cistern or apartments. -work handles pickup and delivery, -seals shows rewards, and -return brings the party back to the surface.","ReplaceableTextures\\\\CommandButtons\\\\BTNDepth7.blp")')
 lines=[]
 for j,(name,shape,cd,desc) in enumerate(spells):
  fx=q(f'Depths\\Art{j}.mdx');effect=[
   'set i=0\nloop\n    exitwhen i==3\n    call NzQueue(c,u,x,y,0.,2900.,0,FX,1.2,.1+i*.5)\n    set i=i+1\nendloop',
   'call NzArea(c,x,y,480.,3.,2)\ncall NzQueue(c,null,x,y,480.,7400.,0,FX,2.2,1.5)',
   'set i=0\nloop\n    exitwhen i==6\n    call NzQueue(c,null,x+230*Cos(i*1.047),y+230*Sin(i*1.047),330.,3200.,0,FX,1.6,i*.24+.02)\n    set i=i+1\nendloop',
   'call NzLine(c,x,y,1800.,265.,4200.,FX)',
   "call NzArea(c,x,y,460.,4.,2)\ncall NzFormation(GetOwningPlayer(c),'nzDB',6,x,y,210.,24.)",
   'set i=0\nloop\n    exitwhen i==3\n    call NzQueue(c,null,x,y,650.,3200.,1,FX,1.5,.05+i*1.25)\n    set i=i+1\nendloop',
   'call NzFreeze(u,4.)\ncall NzQueue(c,u,x,y,0.,9000.,0,FX,1.5,4.)',
   'if not IsTerrainPathable(x,y,PATHING_TYPE_WALKABILITY) and DepthFloor(x,y)==DepthHere() then\n    call NzGate(c,x,y,true)\n    call NzArea(c,x,y,700.,6000.,7)\nelse\n    call NzSay("Choose open ground on the same floor.")\nendif'][j]
  lines.append(('if' if j==0 else 'elseif')+' id=='+repr(raws[j])+' then\n        call NzFx('+fx+',x,y,1.65)\n        '+effect.replace('FX',fx).replace('\n','\n        '))
 s=s.replace("    if id=='AX00' then\n        call NzQueue",'    '+'\n    '.join(lines)+"\n    elseif id=='AX00' then\n        call NzQueue")
 return s


